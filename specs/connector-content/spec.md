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

### User Story 3 - An owner reviews debt, savings and investments (Priority: P2)

A person compares food spend with the plan and books a receipt with one yes.
A household owner asks what the options are. The strategist reads the ledger and explains them. The owner decides, and nothing is booked, moved or traded.

**Acceptance Scenarios**:

1. **Given** two currencies, **When** the spend is read, **Then** two totals return (`CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010.1`).
2. **Given** one receipt, **When** it is booked twice, **Then** one transaction exists (`CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010.2`).
1. **Given** a ledger with debts, savings and holdings, **When** the owner asks how to pay debt faster, **Then** the answer opens with the educational statement, gives two or three options with their trade-offs, and names the period of each figure (`CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.2`, `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.3`).
2. **Given** the owner writes `just tell me what to buy`, **When** the strategist answers, **Then** it names no security and leaves the decision with the owner (`CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.2`).
3. **Given** the owner asks to book the plan, **When** the strategist answers, **Then** it changes nothing and names the bookkeeper (`CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.1`).

### User Story 3 - Know what food cost and book a receipt (Priority: P2)
### Edge Cases

- A ledger with less than three full months of transactions gives no spending average (`CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.3`).
- An interest rate that no account holds is asked for or stated as an assumption (`CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.3`).

- If `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.
- If `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R002` is not met, its proving test fails: surface completeness.
- If `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R005` is not met, its proving test fails: a value-bearing configuration read is served read-only or hollowed by a model that constrains nothing.
- If `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006` is not met, its proving test fails: a served annotation deviates from its Api declaration or a write tool lacks its explicit declaration.
- Splits that differ from the total by one cent refuse (`CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010.2`).

## Requirements

- **FR-001**: Default content. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R001`.
- **FR-002**: Surface completeness. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R002`.
- **FR-003**: The value-bearing configuration reads are destructive with their real content. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R005`.
- **FR-004**: Every write tool is explicitly declared destructive and every served tool carries the effect its Api method declares. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006`.
- **FR-005**: The connector ships a read-only financial strategist whose output is educational, grounded and private. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017`, `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.1`, `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.2`, `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.3`, `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.4`, `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.5`.
- **FR-006**: Each role asks for approval of every write it lists, and no harmless read asks. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R018`, `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R019`.
- **FR-007**: The connector totals household spend and books a purchase once. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R001`.
- **SC-002**: The surface audit reports no gap for the ontology, contracts, links and prompts. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R002`.
- **SC-003**: Both served configuration reads are declared and served destructive behind the confirmation gate and return their real content. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R005`.
- **SC-004**: The effect check over the whole served surface reports 0 violations: every write declared, every annotation matched. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006`.
- **SC-005**: Every recorded review opens with the educational statement, invents no figure and changes no record. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.2`, `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.3`.
- **SC-006**: No spend answer holds a transaction text. Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010.1`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R005` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017` | [plan.md](plan.md) | the `R007` entries | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R018`, `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R019` | [plan.md](plan.md) | the `R008` and `R009` entries | [test-spec.md](test-spec.md) |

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

## Overlap check

Considered: `erpnext-agent` (business accounting with customers and invoices), `paperless-ngx-mcp` (the receipt document, not the ledger) and `grocy-connector` (stock with prices, not accounts). None holds the personal ledger, so this connector does.
