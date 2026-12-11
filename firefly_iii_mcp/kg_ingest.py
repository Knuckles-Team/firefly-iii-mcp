"""Native medulla ingestion for Firefly III records (typed graph nodes).

CONCEPT:AU-KG.ingest.enterprise-source-extractor. This is the record-source twin of
media-downloader's blob ingestion: the package natively pushes its personal-finance
data into the ONE medulla knowledge graph as **typed OWL nodes**
(``:Account``, ``:Transaction``, ``:Budget``, ``:Category``, ``:Bill``, ``:PiggyBank``,
``:Tag``, ``:Currency``) plus links, through the ``scion_sdk.ingest`` facade
— the one connector write path; there is no self-contained fallback transaction here.

The MCP tool surface exposes these as best-effort tools that must never raise on an
unreachable/misconfigured KG stack, so ``ingest_entities``/``ingest_documents`` stay
**best-effort**: they return ``None`` (never raise) for empty input or when the SDK
reports :class:`IngestError`/:class:`IngestUnavailableError` (no reachable engine, or a
malformed record). Node ids follow ``firefly:<class>:<externalId>`` and each
``node_type`` matches a class federated by ``firefly_iii_mcp.ontology``.
"""

from __future__ import annotations

import hashlib
import logging
from pathlib import Path
from typing import Any

from scion_sdk.ingest import (
    ChangeSet,
    ContractSource,
    Entity,
    IngestError,
    IngestUnavailableError,
    KnowledgeIngest,
    Relationship,
    current_ingest,
)

logger = logging.getLogger("firefly_iii_mcp.kg")

#: The local declaration the engine must have accepted: the connector's mappings.
_DECLARATION = Path(__file__).parent / "ontology" / "mappings" / "source.yaml"

#: The contract every binding of this connector runs under; its digest is the
#: SHA-256 of the shipped mapping declaration, so a changed declaration is
#: refused (``contract_not_accepted``) until the engine accepts the new one.
CONTRACT = ContractSource(digest=hashlib.sha256(_DECLARATION.read_bytes()).hexdigest())

_ENTITY_BINDING = CONTRACT.bind("firefly-iii-mcp", "firefly")
_DOCUMENT_BINDING = CONTRACT.bind("firefly-iii-mcp", "firefly-documents")


def _to_entity(record: dict[str, Any]) -> Entity:
    return Entity(
        id=record.get("id"),
        node_type=record.get("node_type"),
        properties={k: v for k, v in record.items() if k not in ("id", "node_type")},
    )


def _to_relationship(record: dict[str, Any]) -> Relationship:
    props = {
        k: v for k, v in record.items() if k not in ("source", "target", "relationship")
    }
    return Relationship(
        source=record["source"],
        target=record["target"],
        relationship=record["relationship"],
        properties=props or None,
    )


async def ingest_entities(
    entities: list[dict[str, Any]],
    relationships: list[dict[str, Any]] | None = None,
    *,
    ingest: KnowledgeIngest | None = None,
) -> dict[str, int] | None:
    """Write typed OWL nodes (+ edges) into medulla. Best-effort, never raises.

    ``entities``: ``[{"id":..., "node_type":<owl:Class>, ...props}]``.
    ``relationships``: ``[{"source":id, "target":id, "relationship":<link>}]``.
    Returns ``{"nodes":n, "edges":m}`` or ``None`` (empty input / no reachable engine /
    malformed record). ``ingest`` may be injected (tests); otherwise the
    process-installed knowledge-ingest service is resolved on demand.
    """
    if not entities:
        return None
    change_set = ChangeSet(
        entities=tuple(_to_entity(e) for e in entities),
        relationships=tuple(_to_relationship(r) for r in relationships or ()),
    )
    try:
        service = ingest if ingest is not None else current_ingest()
        receipt = await service.submit(_ENTITY_BINDING, change_set)
        return {"nodes": receipt.affected_count, "edges": receipt.relationship_count}
    except (IngestError, IngestUnavailableError) as exc:
        logger.debug("KG ingest unavailable/failed: %s", exc)
        return None


async def ingest_documents(
    docs: list[dict[str, Any]],
    *,
    ingest: KnowledgeIngest | None = None,
) -> dict[str, int] | None:
    """Write text records as ``:Document`` nodes (semantic-search fodder). Best-effort.

    Each doc: ``{"id":..., "text":..., "title"?:..., "source_uri"?:..., ...props}``.
    Returns ``{"nodes":n, "edges":0}`` or ``None``.
    """
    docs = [
        d for d in (docs or []) if d.get("id") and (d.get("text") or d.get("content"))
    ]
    if not docs:
        return None
    change_set = ChangeSet(
        entities=tuple(
            Entity(
                id=d["id"],
                node_type="Document",
                properties={
                    "text": d.get("text") or d.get("content"),
                    **{
                        k: v for k, v in d.items() if k not in ("id", "text", "content")
                    },
                },
            )
            for d in docs
        ),
    )
    try:
        service = ingest if ingest is not None else current_ingest()
        receipt = await service.submit(_DOCUMENT_BINDING, change_set)
        return {"nodes": receipt.affected_count, "edges": receipt.relationship_count}
    except (IngestError, IngestUnavailableError) as exc:
        logger.debug("KG ingest unavailable/failed: %s", exc)
        return None


# --- Firefly-specific record → typed-node mappers -------------------------------


def _attrs(record: dict[str, Any]) -> tuple[str | None, dict[str, Any]]:
    """Unwrap a Firefly JSON:API resource ``{"id":.., "attributes":{..}}``.

    Tolerates already-flattened records (returns them as-is with their ``id``).
    """
    if not isinstance(record, dict):
        return None, {}
    rid = record.get("id")
    attrs = record.get("attributes")
    if isinstance(attrs, dict):
        return (str(rid) if rid is not None else None), attrs
    return (str(rid) if rid is not None else None), record


async def ingest_accounts(
    accounts: list[dict[str, Any]],
    *,
    ingest: KnowledgeIngest | None = None,
) -> dict[str, int] | None:
    """Map Firefly account records → ``:Account`` nodes (+ ``:Currency`` links)."""
    entities: list[dict[str, Any]] = []
    relationships: list[dict[str, Any]] = []
    for rec in accounts or []:
        aid, a = _attrs(rec)
        if aid is None:
            continue
        entities.append(
            {
                "id": f"firefly:account:{aid}",
                "node_type": "Account",
                "name": a.get("name"),
                "accountRole": a.get("account_role") or a.get("type"),
                "accountType": a.get("type"),
                "currentBalance": a.get("current_balance"),
                "iban": a.get("iban"),
                "active": a.get("active"),
                "currencyCode": a.get("currency_code"),
                "updated_at": a.get("updated_at"),
                "externalToolId": aid,
            }
        )
        code = a.get("currency_code")
        if code:
            entities.append(
                {
                    "id": f"firefly:currency:{code}",
                    "node_type": "Currency",
                    "code": code,
                    "symbol": a.get("currency_symbol"),
                }
            )
            relationships.append(
                {
                    "source": f"firefly:account:{aid}",
                    "target": f"firefly:currency:{code}",
                    "relationship": "denominatedIn",
                }
            )
    return await ingest_entities(entities, relationships, ingest=ingest)


# field on the split, target-node-type prefix, relationship name
_TRANSACTION_LINK_FIELDS: tuple[tuple[str, str, str], ...] = (
    ("source_id", "account", "sourceAccount"),
    ("destination_id", "account", "destinationAccount"),
    ("budget_id", "budget", "inBudget"),
    ("category_id", "category", "inCategory"),
)


def _transaction_entity(
    tid: str, a: dict[str, Any], split: dict[str, Any], splits: Any
) -> dict[str, Any]:
    """Map one transaction's summary split to a ``:Transaction`` node."""
    return {
        "id": f"firefly:transaction:{tid}",
        "node_type": "Transaction",
        "description": split.get("description"),
        "transactionType": split.get("type"),
        "amount": split.get("amount"),
        "currencyCode": split.get("currency_code"),
        "date": split.get("date"),
        "splitCount": len(splits) if isinstance(splits, list) else 1,
        "updated_at": a.get("updated_at"),
        "externalToolId": tid,
    }


def _transaction_links(tid: str, split: dict[str, Any]) -> list[dict[str, Any]]:
    """Build the source/destination/budget/category link edges present on a split."""
    relationships: list[dict[str, Any]] = []
    for field, target_prefix, relationship in _TRANSACTION_LINK_FIELDS:
        target = split.get(field)
        if target:
            relationships.append(
                {
                    "source": f"firefly:transaction:{tid}",
                    "target": f"firefly:{target_prefix}:{target}",
                    "relationship": relationship,
                }
            )
    return relationships


async def ingest_transactions(
    transactions: list[dict[str, Any]],
    *,
    ingest: KnowledgeIngest | None = None,
) -> dict[str, int] | None:
    """Map Firefly transaction groups → ``:Transaction`` nodes and their links.

    A Firefly transaction group holds one or more splits (journals) under
    ``attributes.transactions``. The first split supplies the summary fields and the
    source/destination account, budget and category links.
    """
    entities: list[dict[str, Any]] = []
    relationships: list[dict[str, Any]] = []
    for rec in transactions or []:
        tid, a = _attrs(rec)
        if tid is None:
            continue
        splits = a.get("transactions")
        split = splits[0] if isinstance(splits, list) and splits else a
        entities.append(_transaction_entity(tid, a, split, splits))
        relationships.extend(_transaction_links(tid, split))
    return await ingest_entities(entities, relationships, ingest=ingest)


async def ingest_budgets(
    budgets: list[dict[str, Any]],
    *,
    ingest: KnowledgeIngest | None = None,
) -> dict[str, int] | None:
    """Map Firefly budget records → ``:Budget`` nodes."""
    entities: list[dict[str, Any]] = []
    for rec in budgets or []:
        bid, a = _attrs(rec)
        if bid is None:
            continue
        entities.append(
            {
                "id": f"firefly:budget:{bid}",
                "node_type": "Budget",
                "name": a.get("name"),
                "active": a.get("active"),
                "autoBudgetType": a.get("auto_budget_type"),
                "autoBudgetAmount": a.get("auto_budget_amount"),
                "currencyCode": a.get("currency_code"),
                "updated_at": a.get("updated_at"),
                "externalToolId": bid,
            }
        )
    return await ingest_entities(entities, ingest=ingest)
