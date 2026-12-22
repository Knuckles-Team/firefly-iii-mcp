# CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

`pyproject.toml` declares `firefly-iii-mcp` as the connector identity. `create_mcp_server` resolves the packaged content of `firefly_iii_mcp` from it.

## Technical Context

- **Language/Version**: Python 3.14 (floor 3.12)
- **Primary Dependencies**: scion-sdk, fastmcp
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest; the proof level each row names
- **Target Platform**: Linux containers
- **Project Type**: connector (MCP server)
- **Performance Goals**: N/A
- **Constraints**: one tool per API operation; shared capabilities come from the SDK
- **Scale/Scope**: five prompts, about 230 served tools

## Constitution Check

- One owner per concept: pass. The connector owns one external system's calls, mappings and tools only.
- Connectors depend on the SDK and are called through arbora: pass.
- No ratchets: pass. The rows add no suppression.

## Project Structure

```text
pyproject.toml  existing
firefly_iii_mcp/__init__.py  existing
```

## Phase 0: Research

See [research.md](research.md). Each row names the code it touches.

## Phase 1: Design

The rows are delivered in place; the caller chains are below.

- **Owner:** this connector owns the strategist's prompt, its role entry and its link. The SDK owns the coverage rules and the command. The hub owns the published use case.
- **Cohesion:** the strategist is one prompt file, one `BusinessRole` and one `SurfaceLink`, in the files that hold the other four agents.
- **Dependency direction:** the connector depends on the SDK only. The hub and arbora read what the server serves.
- **Interface depth:** none. No public function is added.
- **Special cases:** none. The read rule is the SDK's analyst rule, and `GATE_FORCED_READ_METHODS` is deleted.
- **State:** none. No ledger value is stored outside the ledger.
- **Environment:** the existing ledger address and credential; nothing new.

### Food spend and purchase bookings serve the household (CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010)

- **Owner:** this connector; the change sits in `firefly_iii_mcp/household_tools.py` (new).
- **Cohesion:** one module, two thin tools, no state.
- **Dependency direction:** The tools call the client methods, and the client calls the SDK transport. Nothing imports another connector.
- **Interface depth:** 3 rows, each with one small tool contract or one packaged file. Call sites: the served tools and their tests.
- **Special cases:** None beyond the typed refusals of the rows.
- **State:** None. The upstream system holds every record.
- **Environment:** Offline tests with recorded answers; one live read needs the settings of the connector.

## Phase 2: Task approach

`tasks.md` holds one task line per row, producer first.

The tasks of `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010` follow the row order: declaration first, tools next, the packaged prompt last.

## Complexity Tracking

None. The constitution check passed.

## Build contract

The repository pre-commit hooks apply: `ruff-format`, `connector-standard`, `secrets`, `tests-fast`. Each row names its proving test. No suppression and no duplicate implementation.

## Production caller chain

1. `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R001`: the `firefly-iii-mcp = scion_sdk.cli:serve` console script in `pyproject.toml` -> entry point `firefly_iii_mcp:connector` (`firefly_iii_mcp/__init__.py` line 60) -> SDK-built server serving the packaged `firefly_iii_mcp/skills` and `ontology` content.
2. `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R002`: the `scion_sdk.connector` entry point `firefly-iii-mcp` resolves to `firefly_iii_mcp/__init__.py::connector`, which serves `firefly_iii_mcp/ontology/firefly.ttl`, `firefly_iii_mcp/prompts` and the declarations of `firefly_iii_mcp/connector_contracts.py`.

3. `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017`: MCP `prompts/get` -> the SDK prompt loader -> `firefly_iii_mcp/prompts/firefly-iii-financial-strategist.json` -> the read tools of its list.

The rows of `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010` start at the host call, reach the served tool and end at the client method that each row names.
## Cross-repo seams

- The SDK's agent findings and coverage command (`SCION-CONNECTOR-CONTROL-R961.2`). Contract: [contracts/agent-coverage.md](contracts/agent-coverage.md).
- The effects gate (`PIPE-GATES-R135`). Contract: [contracts/effect-classification.md](contracts/effect-classification.md).
- Contract — shared vocabulary, roles and write rules: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010.1`. Contract: [household-and-outreach-seam.md](contracts/household-and-outreach-seam.md).
- Seam: the surface aggregator read (PIPE-GATES-R014.17): `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R004`. Contract: [surface-aggregator-read.md](contracts/surface-aggregator-read.md).
The cited owner rows are library capabilities the connector calls in process; spec.md names them.
