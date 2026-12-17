# CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.finance.firefly-iii-mcp — firefly-iii-mcp

Owner: firefly-iii-mcp. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `firefly-iii-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `firefly-iii-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.

### User Story 2 - The connector surface is complete (Priority: P2)

Agents rely on `firefly-iii-mcp` declaring its whole surface: an ontology that rolls up to the core ontology, and tool-use contracts, links and prompts that name every typed tool.

**Acceptance Scenarios**:

1. **Given** the connector is built from the default branch, **When** the behaviour of row `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R002` (surface completeness) is exercised, **Then** every ontology class reaches a core class, and every served tool is in a contract, a link and an agent prompt.

### Edge Cases

- If `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.
- If `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R002` is not met, its proving test fails: surface completeness.

## Requirements

- **FR-001**: Default content. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R001`.
- **FR-002**: Surface completeness. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R002`.
- **FR-003**: Bookkeeper agent: book every movement of money once, correctly and to the right accounts. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R005`.
- **FR-004**: Budget planner agent: keep spending plans current and show where money goes. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006`.
- **FR-005**: Finance administrator agent: keep automation, access and data lifecycle controlled and reviewable. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R007`.
- **FR-006**: Firefly III operator agent: keep the ledger correct and report on it without exposing sensitive data. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R008`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R001`.
- **SC-002**: The surface audit reports no gap for the ontology, contracts, links and prompts. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R002`.
- **SC-003**: The prompt `firefly-iii-bookkeeper` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R005`.
- **SC-004**: The prompt `firefly-iii-budget-planner` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006`.
- **SC-005**: The prompt `firefly-iii-finance-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R007`.
- **SC-006**: The prompt `firefly-iii-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R008`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R005` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The firefly-iii-mcp connector's served record classes join with the classes other fleet connectors serve through the identities below. Each competency question joins a class this connector serves with a declared core class the fleet's queries read.

### CQ-1 Which served account records reference a person through the heldBy link?

- Join keys: the served account identity and the person it references through heldBy.
- OWL: :Account :heldBy core:Person.
- SHACL: every served account that follows heldBy resolves to a declared core:Person.
- UQL: SELECT ?d ?c WHERE { ?d a firefly:Account ; firefly:heldBy ?c . ?c a core:Person }.

### CQ-2 Which served account records do the fleet's account queries cover?

- Join keys: the served account identity to the account catalog it rolls up onto.
- OWL: :Account rdfs:subClassOf core:Account.
- SHACL: every served account resolves to its declared core:Account parent.
- UQL: SELECT ?x WHERE { ?x a firefly:Account }.

### CQ-3 Which served transaction records do the fleet's ledger transaction queries cover?

- Join keys: the served transaction identity to the ledger transaction catalog it rolls up onto.
- OWL: :Transaction rdfs:subClassOf core:LedgerTransaction.
- SHACL: every served transaction resolves to its declared core:LedgerTransaction parent.
- UQL: SELECT ?x WHERE { ?x a firefly:Transaction }.
