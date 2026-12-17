# CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US2] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R002 Surface completeness.
- [ ] T003 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R003.1 Regenerate the client and the served surface from the pinned Firefly III API specification so the 31 unbound operations are served; bound test `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned).
- [ ] T004 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R003.2 Regenerate the client and the served surface from the pinned Firefly III API specification so the 2 method-mismatched bindings match the specification's methods; bound test `tests/test_surface_contracts.py::test_method_mismatches_are_reconciled` (planned).
- [ ] T005 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R004 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T006 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R005 Bookkeeper agent: book every movement of money once, correctly and to the right accounts.
- [ ] T007 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006 Budget planner agent: keep spending plans current and show where money goes.
- [ ] T008 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R007 Finance administrator agent: keep automation, access and data lifecycle controlled and reviewable.
- [ ] T009 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R008 Firefly III operator agent: keep the ledger correct and report on it without exposing sensitive data.
- [ ] T010 [US1] CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R009 The connector declares what it provides to the core.
