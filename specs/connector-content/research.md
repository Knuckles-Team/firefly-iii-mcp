# CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT — Research

Governing spec: [spec.md](spec.md).

- Category insight: `firefly_iii_mcp/api/api_client_insight.py:45` (`insight_expense_category`).
- Booking: `firefly_iii_mcp/api/api_client_transactions.py:47` (`store_transaction`).
## Grounding

- `firefly_iii_mcp/prompts/firefly-iii-financial-strategist.json` holds the strategist: 73 tools, no approval, `business_role` `financial-strategist`, four `never` lines and three outputs.
- `firefly_iii_mcp/connector_contracts.py:1994` holds `ROLES` with three roles. The strategist's role is not one of them, and no `SurfaceLink` names its prompt.
- `firefly_iii_mcp/tool_effects.py` declares three GET reads destructive in `GATE_FORCED_READ_METHODS`, and its comment gives the gate's name rule as the reason.
- Tools and approvals per prompt: operator 230 and 29, finance administrator 113 and 15, bookkeeper 98 and 12, budget planner 88 and 6, strategist 73 and 0.

- A-1: The service searches a transaction by its external id. Status: decided D-2. Decision: the test of `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010.2` records the search answer of the pinned service version; without a result the tool lists the transactions of that day and compares.
## Assumptions

- A-1: The strategist's list holds only served reads. Status: decided D-1. Decision: the test asks the built server and trusts no name.
- A-2: Three full months are enough for a spending average. Status: decided D-2. Decision: the number is one sentence in the prompt.

- crud: n/a: the connector stores no record
- consumers: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010.3`
- config: n/a: no new setting
- docs: n/a: the tool descriptions and the README table document the tools
- observability: n/a: the SDK records each call without its values
- security-privacy: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010.1`
- performance: n/a: bounded pages under the SDK limits
- deploy: n/a: a connector release carries it
- non-goals: n/a: the connector starts no payment
## Gap sweep

- Money movement: closed by `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.1`. The list has no write tool, so no instruction can start one.
- A person who relies on the answer as advice: closed by `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.2`.
- An invented rate or price: closed by `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.3`.
- Finances in telemetry: closed by `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.4`.

- same-repo: none found
- cross-repo-index: none found
- constitution: none found
- ecosystem-boundaries: none found
## Contradictions

- same-repo: C-1: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006` declares three reads destructive because of the gate's name rule, and the SDK takes an effect from the verb. Resolution: decided D-3 with `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R019`, which lands after the gate change.

- D-1: Totals are enough for the household question, so no transaction text leaves the connector.
- D-2: The digest of the receipt is the idempotency key.
- D-3: Design of `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010`: one module, two thin tools, no state.
## Alternatives

- One planner with reads and budget writes. Rejected: a reviewer that can write needs approvals, and the person cannot trust that a question changes nothing.
- A disclaimer added by the server to each tool result. Rejected: a tool result is data and gives no recommendation; the statement belongs to the answer.
- A live market price feed for holdings. Rejected here: a price belongs to the connector of an exchange or a market source, and the strategist states the ledger's value and its date.

- One tool that returns all transactions of a category. Rejected: it exposes every purchase to answer one total.
## Decisions

- D-1: The strategist is an analyst in the SDK's sense, so `ANALYST_HOLDS_WRITE` guards it.
- D-2: Fewer than three full months of transactions give no spending average.
- D-3: An effect follows the verb, except for a read that can return a credential.
- D-4 (2026-12-21): Derived prompts, the coverage table and the drafts are packed at the wheel build and never committed. The four written prompts stay, because a written prompt replaces the derived role of the same name.
- D-5 (2026-12-21): Confirmed: the strategist never holds a write tool, and three full months of transactions are the least for a spending average.

- Author: spec group home
- Reviewer: pending
## Review

- Author: the specification author of this change.
- Reviewer: pending; an independent review has not been done.
