# Seam: agent coverage and approval lists

Provider: scion-sdk SCION-CONNECTOR-CONTROL-R961.2
Consumer: firefly-iii-mcp CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.1
Provider: scion-sdk SCION-CONNECTOR-CONTROL-R961.2
Consumer: firefly-iii-mcp CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.5
Provider: scion-sdk SCION-CONNECTOR-CONTROL-R961.4
Consumer: firefly-iii-mcp CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R018
Provider: scion-sdk SCION-CONNECTOR-CONTROL-R961.8
Consumer: firefly-iii-mcp CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R018

## Wire shape

`surface_check("firefly_iii_mcp")` returns a list of findings, and an empty list means no gap. `scion-connector agents --migrate` sets the approval lists of the written prompts. The wheel build packs the derived prompts, the coverage table and the use-case drafts below `firefly_iii_mcp/prompts/derived/`. The repository commits none of them.

## Refusal codes

`ANALYST_HOLDS_WRITE`, `AGENT_ROLE_UNDECLARED`, `AGENT_APPROVAL_MISSING` and `AGENT_APPROVAL_STALE` of the SDK.

## Authoritative types

`AgentCoverage` in `scion_sdk/surface_contracts/coverage.py` (new). This repository holds no copy of the rules.

## Test vectors

`tests/test_surface_contracts.py::test_served_surface_has_no_contract_link_or_prompt_gap`.
