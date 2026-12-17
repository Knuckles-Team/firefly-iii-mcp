# Firefly III

[Pages](https://knuckles-team.github.io/firefly-iii-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=firefly-iii-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/firefly-iii-mcp)](https://pypi.org/project/firefly-iii-mcp/) [![License](https://img.shields.io/pypi/l/firefly-iii-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/firefly-iii-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/firefly-iii-mcp/actions/workflows/connector.yml)

Track your money in Firefly III: accounts, transactions, budgets, bills, rules and reports.

## What you can ask

- How much did I spend on groceries last month compared with my budget?
- Add a 12.50 coffee expense to my checking account in the Eating Out category.
- Which bills are due soon, and which recurring transactions will run this week?

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Firefly III tools")`. Arbora serves this connector as the fleet server `firefly-iii-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `firefly-iii-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install firefly-iii-mcp
FIREFLY_III_URL=https://firefly.example.com FIREFLY_III_TOKEN=your-personal-access-token firefly-iii-mcp --transport stdio
```

## Example

Returns your accounts with their types and balances; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "firefly-iii-mcp",
        "tool": "firefly_iii_list_account",
        "arguments": {},
    },
)
```

## Tools by purpose

230 tools; 149 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Reports and insights | Read spending, income and transfer insights, charts and the basic summary for a period. | none |
| Autocomplete lookups | Find accounts, bills, budgets, categories, currencies, tags and other items by a few typed letters. | none |
| Webhooks | List, create, change and delete webhooks and read their messages and delivery attempts. | `firefly_iii_delete_webhook`, `firefly_iii_delete_webhook_message`, `firefly_iii_delete_webhook_message_attempt`, `firefly_iii_store_webhook`, `firefly_iii_submit_webhook`, `firefly_iii_trigger_transaction_webhook`, `firefly_iii_update_webhook` |
| Attachments | List, upload, download, change and delete files attached to transactions, accounts, bills and other items. | `firefly_iii_delete_attachment`, `firefly_iii_store_attachment`, `firefly_iii_update_attachment`, `firefly_iii_upload_attachment` |
| Transaction links | Manage link types and the links that tie two transactions together. | `firefly_iii_delete_link_type`, `firefly_iii_delete_transaction_link`, `firefly_iii_store_link_type`, `firefly_iii_store_transaction_link`, `firefly_iii_update_link_type`, `firefly_iii_update_transaction_link` |
| Accounts | List, search, create, change, export and delete accounts. | `firefly_iii_delete_account`, `firefly_iii_store_account`, `firefly_iii_update_account` |
| Rules | List, create, change, test, fire and delete rules and rule groups. | `firefly_iii_delete_rule`, `firefly_iii_delete_rule_group`, `firefly_iii_fire_rule`, `firefly_iii_fire_rule_group`, `firefly_iii_store_rule`, `firefly_iii_store_rule_group`, `firefly_iii_update_rule`, `firefly_iii_update_rule_group` |
| Transactions | List, search, create, change, export and delete transactions, singly or in bulk. | `firefly_iii_bulk_update_transactions`, `firefly_iii_delete_transaction`, `firefly_iii_delete_transaction_journal`, `firefly_iii_finish_batch`, `firefly_iii_store_transaction`, `firefly_iii_update_transaction` |
| Piggy banks and groups | Manage piggy banks, their events, and the groups that organise them and bills. | `firefly_iii_delete_object_group`, `firefly_iii_delete_piggy_bank`, `firefly_iii_store_piggy_bank`, `firefly_iii_update_object_group`, `firefly_iii_update_piggy_bank` |
| Recurring transactions | List, create, change, trigger and delete recurring transactions. | `firefly_iii_delete_recurrence`, `firefly_iii_store_recurrence`, `firefly_iii_trigger_recurrence_recurrence`, `firefly_iii_update_recurrence` |
| Budgets | Manage budgets, spending limits and the amount available to budget. | `firefly_iii_delete_budget`, `firefly_iii_delete_budget_limit`, `firefly_iii_store_budget`, `firefly_iii_store_budget_limit`, `firefly_iii_update_budget`, `firefly_iii_update_budget_limit` |
| Bills | List, create, change, export and delete bills and subscriptions. | `firefly_iii_delete_bill`, `firefly_iii_store_bill`, `firefly_iii_update_bill` |
| Categories | List, create, change, export and delete categories. | `firefly_iii_delete_category`, `firefly_iii_store_category`, `firefly_iii_update_category` |
| Tags | List, create, change, export and delete tags. | `firefly_iii_delete_tag`, `firefly_iii_store_tag`, `firefly_iii_update_tag` |
| Currencies | Manage currencies and their exchange rates, and choose the primary currency. | `firefly_iii_delete_currency`, `firefly_iii_delete_specific_currency_exchange_rate`, `firefly_iii_delete_specific_currency_exchange_rate_on_date`, `firefly_iii_delete_specific_currency_exchange_rates`, `firefly_iii_disable_currency`, `firefly_iii_enable_currency`, `firefly_iii_primary_currency`, `firefly_iii_store_currency`, `firefly_iii_store_currency_exchange_rate`, `firefly_iii_store_currency_exchange_rates_by_date`, `firefly_iii_store_currency_exchange_rates_by_pair`, `firefly_iii_update_currency`, `firefly_iii_update_currency_exchange_rate`, `firefly_iii_update_currency_exchange_rate_by_date` |
| Users | Read and manage users and user groups, including the signed-in user. | `firefly_iii_delete_user`, `firefly_iii_store_user`, `firefly_iii_update_user`, `firefly_iii_update_user_group` |
| System and preferences | Read system information and cron status, read or change preferences and configuration, and purge or destroy data. | `firefly_iii_destroy_data`, `firefly_iii_purge_data`, `firefly_iii_set_configuration`, `firefly_iii_store_preference`, `firefly_iii_update_preference` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `FIREFLY_III_URL` | yes | Address of your Firefly III server. |
| `FIREFLY_III_TOKEN` | yes | A personal access token from your Firefly III profile. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
