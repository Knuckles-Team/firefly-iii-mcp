"""The served effect closure of the Firefly III connector.

Two rows of ``CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT`` are bound here:

- R005: every read tool returning configuration or credential-capable data
  has a closed named output model; value-bearing tools are destructive.
  The two served configuration reads are value-bearing — the pinned API
  specification types ``Configuration.value`` as the free-form
  ``PolymorphicProperty``, a general configuration key-value store that can
  hold credential material — so a closed model over it would be hollow and
  the connector declares both reads destructive instead: declared on their
  Api methods, served destructive with the ``confirm`` argument armed, and
  returning their real upstream content behind the confirmation gate.
- R006: every write tool is explicitly declared destructive and every
  served tool carries the effect its Api method declares. The enumeration
  covers every served tool of the live server: the served annotations
  follow each tool's Api declaration, every write-verb Api method carries
  the explicit declaration, and a served tool that resolves to no Api
  method or that contradicts its declaration fails the test.

The served surface is measured over the live server: a tool whose served
annotations drift from its Api declarations fails these tests.
"""

from __future__ import annotations

import asyncio
import importlib
import inspect
import json
import pkgutil
import secrets
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from scion_sdk.connector import build_server
from scion_sdk.mcp.destructive import is_declared_destructive
from scion_sdk.mcp.method_tools import operation_verb

PACKAGE = "firefly_iii_mcp"

#: The HTTP verbs whose operations the served surface treats as writes.
WRITE_VERBS = frozenset({"POST", "PUT", "PATCH", "DELETE"})

#: The value-bearing configuration reads the test pins (R005): the served
#: configuration reads of GET /v1/configuration and
#: GET /v1/configuration/{name}, whose free-form value can hold credential
#: material. The mechanism module must declare exactly these.
VALUE_BEARING_READS = frozenset(
    {
        "get_configuration",
        "get_single_configuration",
    }
)

#: The GET reads the fleet gate classifies as writes that the test pins
#: (R006): the name-token reads and the read whose served name the gate's
#: method binding suffix-matches the POST primary_currency method. The
#: mechanism module must declare exactly these.
GATE_FORCED_READS = frozenset(
    {
        "get_link_type",
        "get_primary_currency",
        "get_transaction_link",
    }
)


def _api_methods() -> dict[str, Any]:
    """Every public method the generated Api clients define, keyed by name."""
    import firefly_iii_mcp.api as api_package

    methods: dict[str, Any] = {}
    for info in pkgutil.iter_modules(api_package.__path__):
        module = importlib.import_module(f"firefly_iii_mcp.api.{info.name}")
        for _class_name, cls in inspect.getmembers(module, inspect.isclass):
            if cls.__module__ != module.__name__:
                continue
            for method_name, member in vars(cls).items():
                if callable(member) and not method_name.startswith("_"):
                    methods.setdefault(method_name, member)
    return methods


@pytest.fixture(scope="module")
def served() -> dict[str, Any]:
    """The canonical served surface of the connector, built once."""
    _, mcp = build_server(
        PACKAGE, command_args=["--transport", "stdio", "--auth-type", "none"]
    )

    async def listed() -> dict[str, Any]:
        return {tool.name: tool for tool in await mcp.list_tools()}

    return asyncio.run(listed())


# spec: CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006
def test_every_write_verb_api_method_carries_the_explicit_declaration() -> None:
    """The verb-keyed import-time loop declares every write-verb Api method.

    The enumeration fails for an undeclared tool: a write-verb method the
    loop does not declare is listed here and refuses the test.
    """
    from firefly_iii_mcp import tool_effects

    methods = _api_methods()
    writes = sorted(
        name
        for name, method in methods.items()
        if operation_verb(method) in WRITE_VERBS
    )
    assert writes, "no write-verb Api method found"
    undeclared = [name for name in writes if not is_declared_destructive(methods[name])]
    assert undeclared == [], f"undeclared write-verb methods: {undeclared}"
    declared = [
        name
        for name, method in methods.items()
        if is_declared_destructive(method) and operation_verb(method) not in WRITE_VERBS
    ]
    documented = sorted(
        tool_effects.VALUE_BEARING_READ_METHODS | tool_effects.GATE_FORCED_READ_METHODS
    )
    assert sorted(declared) == documented, (
        f"the declared GET reads drifted from the declaration tables: "
        f"{sorted(declared)} vs {documented}"
    )


# spec: CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006
def test_every_served_tool_matches_its_declared_effect(
    served: dict[str, Any],
) -> None:
    """Every served tool carries the effect its Api method declares.

    A tool is served destructive iff its Api method passes
    ``is_declared_destructive`` — a declared write verb or an explicit
    declaration — and read-only otherwise. The served tool name never
    overrides the declaration: a tool whose annotations contradict its Api
    method, a write-verb tool served undeclared, or a served tool that
    resolves to no Api method fails this enumeration.
    """
    from firefly_iii_mcp import tool_effects

    methods = _api_methods()
    assert tool_effects.VALUE_BEARING_READ_METHODS == VALUE_BEARING_READS, (
        f"the value-bearing declaration table drifted from the pinned reads: "
        f"{sorted(tool_effects.VALUE_BEARING_READ_METHODS)} vs {sorted(VALUE_BEARING_READS)}"
    )
    assert tool_effects.GATE_FORCED_READ_METHODS == GATE_FORCED_READS, (
        f"the gate-forced declaration table drifted from the pinned reads: "
        f"{sorted(tool_effects.GATE_FORCED_READ_METHODS)} vs {sorted(GATE_FORCED_READS)}"
    )
    documented = VALUE_BEARING_READS | GATE_FORCED_READS
    for name in sorted(GATE_FORCED_READS):
        assert name in methods, f"the gate-forced table names a missing method: {name}"
        assert operation_verb(methods[name]) == "GET", (
            f"{name}: the gate-forced read is not a GET operation"
        )
        assert is_declared_destructive(methods[name]), (
            f"{name}: the gate-forced read carries no explicit declaration"
        )
    for name, tool in sorted(served.items()):
        dispatched = tool_effects.served_tool_methods(name, methods)
        assert dispatched, f"{name}: the served tool resolves to no Api method"
        method = dispatched[0]
        declared = is_declared_destructive(method)
        verb = operation_verb(method)
        if verb in WRITE_VERBS:
            assert declared, (
                f"{name}: a {verb}-verb tool is served without the explicit declaration"
            )
        if declared:
            assert (
                verb in WRITE_VERBS or name.removeprefix("firefly_iii_") in documented
            ), (
                f"{name}: a declared method is neither a write verb nor a "
                "documented table read"
            )
        annotations = tool.annotations
        assert annotations is not None, f"{name}: no declared effect"
        assert annotations.destructive_hint is declared, (
            f"{name}: served destructive is {annotations.destructive_hint}, "
            f"its Api declaration is {declared}"
        )
        assert annotations.read_only_hint is not declared, (
            f"{name}: the served read-only hint contradicts the declaration"
        )


# spec: CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R005
def test_value_bearing_reads_are_declared_and_served_destructive(
    served: dict[str, Any],
) -> None:
    """Both configuration reads are declared and served destructive.

    The pinned API specification types ``Configuration.value`` as the
    free-form ``PolymorphicProperty``, so a closed model over it would
    constrain no field it actually narrows. The reads are declared
    destructive instead: the served tool carries ``destructive_hint`` true,
    ``read_only_hint`` false and the ``confirm`` argument that arms the
    runtime confirmation gate for clients that cannot be prompted.
    """
    methods = _api_methods()
    for name in sorted(VALUE_BEARING_READS):
        assert name in methods, (
            f"the value-bearing table names a missing method: {name}"
        )
        assert operation_verb(methods[name]) == "GET", (
            f"{name}: the value-bearing read is not a GET operation"
        )
        assert is_declared_destructive(methods[name]), (
            f"{name}: the value-bearing read carries no explicit declaration"
        )
        tool = served[f"firefly_iii_{name}"]
        annotations = tool.annotations
        assert annotations is not None, f"{name}: no declared effect"
        assert annotations.destructive_hint is True, (
            f"{name}: the value-bearing read is served destructive "
            f"{annotations.destructive_hint}"
        )
        assert annotations.read_only_hint is False, (
            f"{name}: the value-bearing read is served read-only"
        )
        schema = tool.parameters or {}
        assert "confirm" in (schema.get("properties") or {}), (
            f"{name}: the served tool arms no confirmation argument"
        )


# spec: CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R005
def test_value_bearing_reads_return_real_content_behind_the_confirmation_gate() -> None:
    """A run-time-minted secret-like value leaves only behind the confirmation gate.

    The connector chose the destructive branch over a closed model: the
    configuration reads return their real upstream content — the free-form
    ``value`` rides through unchanged, secret-like keys included — and the
    protection is the declaration: the served tool is destructive with the
    ``confirm`` argument armed, so the gateway asks the live caller before
    the content leaves. A hollow model that silently narrowed the body
    would fail the content assertion here.
    """
    from firefly_iii_mcp.api.api_client_configuration import ApiClientConfiguration

    poison = secrets.token_hex(16)
    client = ApiClientConfiguration(
        base_url="https://firefly.example.invalid",
        token=secrets.token_hex(16),
    )
    listed = {
        "data": [
            {
                "title": "site_owner_email",
                "value": "owner@example.invalid",
                "editable": False,
            },
            {
                "title": "verification_service",
                "value": {"api_token": poison, "password": poison},
                "editable": True,
            },
        ]
    }
    single = {
        "title": "verification_service",
        "value": {"webhook_secret": poison},
        "editable": True,
    }

    response = MagicMock()
    response.json.return_value = listed
    with patch.object(client.session, "request", return_value=response):
        out = client.get_configuration()
    assert out == listed
    assert poison in json.dumps(out), (
        "the configuration read did not return its real content"
    )

    response = MagicMock()
    response.json.return_value = single
    with patch.object(client.session, "request", return_value=response):
        out = client.get_single_configuration(name="verification_service")
    assert out == single
    assert poison in json.dumps(out), (
        "the configuration read did not return its real content"
    )

    assert is_declared_destructive(ApiClientConfiguration.get_configuration)
    assert is_declared_destructive(ApiClientConfiguration.get_single_configuration)
    client.close()
