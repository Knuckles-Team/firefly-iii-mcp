# CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT — Quickstart

Governing spec: [spec.md](spec.md).

## Scenario: the served surface accounts for the whole Firefly III API

Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R003` to
`CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R003.2`.

```bash
pytest tests/test_surface_contracts.py
```

Expected: every test passes (planned: the regenerating change adds
`tests/test_surface_contracts.py`; the scenario is red until then). The
client's `(verb, path)` set covers the pinned Firefly III API
specification, every operation is served by exactly one typed tool with
its contract, link and location, and a second generation pass is
byte-identical to the committed surface.

## Food spend and purchase bookings serve the household
## Scenario: a strategy review that changes nothing

The planned tests of `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R010` run with recorded answers:
Rows: `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.1` to `CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R017.5`.

```sh
uv run pytest tests/test_household_booking.py tests/test_household_spend.py
```
Run `pytest tests/test_financial_strategist.py`. Expected: every listed tool is a read, each recorded answer opens with the educational statement, and no ledger value is in a log or span.
