# CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US2] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R002 Surface completeness.
- [ ] T003 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R003.1 Regenerate the client and the served surface from the pinned Firefly III API specification so the 31 unbound operations are served; bound test `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned).
- [ ] T004 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R003.2 Regenerate the client and the served surface from the pinned Firefly III API specification so the 2 method-mismatched bindings match the specification's methods; bound test `tests/test_surface_contracts.py::test_method_mismatches_are_reconciled` (planned).
- [ ] T005 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R004 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T006 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R005 Declare the value-bearing configuration reads destructive with their real content and bind the enumeration test; bound test `tests/test_served_effects.py::test_value_bearing_reads_are_declared_and_served_destructive` (planned).
- [ ] T007 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006 Declare every write tool destructive at import time, serve every served annotation from the Api declaration and bind the enumeration test; bound test `tests/test_served_effects.py::test_every_served_tool_matches_its_declared_effect` (planned).
- [ ] T015 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010.1 Spend of named categories in one period
- [ ] T016 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010.2 Book one purchase once
- [ ] T017 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010.3 The bookkeeper prompt covers the household purchase
- [ ] T008 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.1 The strategist holds read tools only.
- [ ] T009 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.2 Every recommendation is educational and is never presented as financial advice.
- [ ] T010 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.3 Every figure comes from a named tool result and period.
- [ ] T011 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.4 Ledger content stays in the answer.
- [ ] T012 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.5 The strategist is a declared role with its own link.
- [ ] T013 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R018 Each role asks for approval of every write it lists.
- [ ] T014 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R019 A read with a write word in its name is served as a read.
