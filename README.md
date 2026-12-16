# Firefly III MCP
**Narrated overview:** [watch the video (about a minute)](https://github.com/Knuckles-Team/firefly-iii-mcp/releases/download/video-0.1.0/final.mp4) ·
[poster frame](https://github.com/Knuckles-Team/firefly-iii-mcp/releases/download/video-0.1.0/poster.png)

## CLI or API | MCP

![PyPI - Version](https://img.shields.io/pypi/v/firefly-iii-mcp)
![MCP Server](https://badge.mcpx.dev?type=server 'MCP Server')
![PyPI - Downloads](https://img.shields.io/pypi/dd/firefly-iii-mcp)
![GitHub Repo stars](https://img.shields.io/github/stars/Knuckles-Team/firefly-iii-mcp)
![GitHub forks](https://img.shields.io/github/forks/Knuckles-Team/firefly-iii-mcp)
![GitHub contributors](https://img.shields.io/github/contributors/Knuckles-Team/firefly-iii-mcp)
![PyPI - License](https://img.shields.io/pypi/l/firefly-iii-mcp)
![GitHub](https://img.shields.io/github/license/Knuckles-Team/firefly-iii-mcp)
![GitHub last commit (by committer)](https://img.shields.io/github/last-commit/Knuckles-Team/firefly-iii-mcp)
![GitHub pull requests](https://img.shields.io/github/issues-pr/Knuckles-Team/firefly-iii-mcp)
![GitHub closed pull requests](https://img.shields.io/github/issues-pr-closed/Knuckles-Team/firefly-iii-mcp)
![GitHub issues](https://img.shields.io/github/issues/Knuckles-Team/firefly-iii-mcp)
![GitHub top language](https://img.shields.io/github/languages/top/Knuckles-Team/firefly-iii-mcp)
![GitHub language count](https://img.shields.io/github/languages/count/Knuckles-Team/firefly-iii-mcp)
![GitHub repo size](https://img.shields.io/github/repo-size/Knuckles-Team/firefly-iii-mcp)
![GitHub repo file count (file type)](https://img.shields.io/github/directory-file-count/Knuckles-Team/firefly-iii-mcp)
![PyPI - Wheel](https://img.shields.io/pypi/wheel/firefly-iii-mcp)
![PyPI - Implementation](https://img.shields.io/pypi/implementation/firefly-iii-mcp)

> **Documentation** — Installation, deployment, and usage across the API, CLI, MCP,
> and A2A agent interfaces are maintained in the
> [official documentation](https://knuckles-team.github.io/firefly-iii-mcp/).

---

## Overview

**Firefly III MCP MCP Server + A2A Agent**

Firefly III API + MCP Server + A2A Agent — personal finance manager

This repository is actively maintained - Contributions are welcome!

---

## Key Features

- **Action-routed MCP tools** — each domain is exposed as a single MCP tool that routes
  to multiple underlying operations via an `action` argument, keeping the tool surface small.
- **Two interfaces, one package** — use it as a Python **API client**, an **MCP server**
  (`stdio` / `streamable-http` / `sse`).
- **`scion-sdk` native** — built on the shared framework (auth, action router,
  telemetry, governance) for fleet consistency.
- **Verified transport profiles** — outbound HTTP uses AgentConfig-backed TLS trust;
  peer and hostname verification cannot be disabled by this connector.
- **Governed graph inputs** — ships one complete skill, a neutral ontology, and
  source presets without packaging an instance URL, custom schema, or credential.
- **Per-tool toggles** — enable or disable each tool domain with environment switches.
- **Enterprise-ready** — OTEL/Langfuse telemetry and optional Eunomia access governance.

---

## MCP

> **Install the MCP-only `[mcp]` extra.** All MCP examples below install
> `firefly-iii-mcp[mcp]` — the MCP-server extra that adds the FastMCP / FastAPI
> tooling (`scion-sdk`) to the shared base. The integrated Pydantic-AI
> and UI runtime is separate, while full medulla remains mandatory.
> (see [Installation](#installation)).

### MCP Configuration Examples

<!-- MCP-CONFIG-EXAMPLES:START -->

> **Install the connector-focused `[mcp]` extra.** Examples use `firefly-iii-mcp[mcp]` to add
> FastMCP / FastAPI through `scion-sdk`; the required Scion SDK core
> still carries `medulla[full]`. The `[agent-runtime]` extra additionally
> enables model orchestration.

#### stdio Transport (local IDEs — Cursor, Claude Desktop, VS Code)

```json
{
  "mcpServers": {
    "firefly-iii-mcp": {
      "command": "uvx",
      "args": [
        "--from",
        "firefly-iii-mcp[mcp]",
        "firefly-iii-mcp"
      ],
      "env": {
        "MCP_TOOL_MODE": "intent",
        "ABOUTTOOL": "True",
        "ACCOUNTSTOOL": "True",
        "ATTACHMENTSTOOL": "True",
        "AUTOCOMPLETETOOL": "True",
        "AVAILABLE_BUDGETSTOOL": "True",
        "BILLSTOOL": "True",
        "BUDGETSTOOL": "True",
        "CATEGORIESTOOL": "True",
        "CHARTSTOOL": "True",
        "CONFIGURATIONTOOL": "True",
        "CURRENCIESTOOL": "True",
        "CURRENCY_EXCHANGE_RATESTOOL": "True",
        "DATATOOL": "True",
        "INSIGHTTOOL": "True",
        "LINKSTOOL": "True",
        "OBJECT_GROUPSTOOL": "True",
        "PIGGY_BANKSTOOL": "True",
        "PREFERENCESTOOL": "True",
        "RECURRENCESTOOL": "True",
        "RULESTOOL": "True",
        "RULE_GROUPSTOOL": "True",
        "SEARCHTOOL": "True",
        "SUMMARYTOOL": "True",
        "TAGSTOOL": "True",
        "TRANSACTIONSTOOL": "True",
        "USERSTOOL": "True",
        "USER_GROUPSTOOL": "True",
        "WEBHOOKSTOOL": "True"
      }
    }
  }
}
```

Runtime references require an alias-aware launcher such as Arbora. Other
launchers must omit those entries and inject the resolved values through their
own runtime secret boundary.

#### Streamable-HTTP Transport (networked / production)

```json
{
  "mcpServers": {
    "firefly-iii-mcp": {
      "command": "uvx",
      "args": [
        "--from",
        "firefly-iii-mcp[mcp]",
        "firefly-iii-mcp",
        "--transport",
        "streamable-http",
        "--port",
        "8000"
      ],
      "env": {
        "TRANSPORT": "streamable-http",
        "HOST": "127.0.0.1",
        "PORT": "8000",
        "MCP_TOOL_MODE": "intent",
        "ABOUTTOOL": "True",
        "ACCOUNTSTOOL": "True",
        "ATTACHMENTSTOOL": "True",
        "AUTOCOMPLETETOOL": "True",
        "AVAILABLE_BUDGETSTOOL": "True",
        "BILLSTOOL": "True",
        "BUDGETSTOOL": "True",
        "CATEGORIESTOOL": "True",
        "CHARTSTOOL": "True",
        "CONFIGURATIONTOOL": "True",
        "CURRENCIESTOOL": "True",
        "CURRENCY_EXCHANGE_RATESTOOL": "True",
        "DATATOOL": "True",
        "INSIGHTTOOL": "True",
        "LINKSTOOL": "True",
        "OBJECT_GROUPSTOOL": "True",
        "PIGGY_BANKSTOOL": "True",
        "PREFERENCESTOOL": "True",
        "RECURRENCESTOOL": "True",
        "RULESTOOL": "True",
        "RULE_GROUPSTOOL": "True",
        "SEARCHTOOL": "True",
        "SUMMARYTOOL": "True",
        "TAGSTOOL": "True",
        "TRANSACTIONSTOOL": "True",
        "USERSTOOL": "True",
        "USER_GROUPSTOOL": "True",
        "WEBHOOKSTOOL": "True"
      }
    }
  }
}
```

Alternatively, connect to a pre-deployed Streamable-HTTP instance by `url`:

```json
{
  "mcpServers": {
    "firefly-iii-mcp": {
      "url": "http://localhost:8000/firefly-iii-mcp/mcp"
    }
  }
}
```

Run a reviewed container image as a least-privilege stdio child (no
listener or published port):

```bash
docker run -i --rm \
  --read-only \
  --cap-drop=ALL \
  --security-opt=no-new-privileges \
  --pids-limit=256 \
  --tmpfs /tmp:rw,noexec,nosuid,nodev,size=64m \
  -e TRANSPORT=stdio \
  -e MCP_TOOL_MODE=intent \
  -e ABOUTTOOL=True \
  -e ACCOUNTSTOOL=True \
  -e ATTACHMENTSTOOL=True \
  -e AUTOCOMPLETETOOL=True \
  -e AVAILABLE_BUDGETSTOOL=True \
  -e BILLSTOOL=True \
  -e BUDGETSTOOL=True \
  -e CATEGORIESTOOL=True \
  -e CHARTSTOOL=True \
  -e CONFIGURATIONTOOL=True \
  -e CURRENCIESTOOL=True \
  -e CURRENCY_EXCHANGE_RATESTOOL=True \
  -e DATATOOL=True \
  -e INSIGHTTOOL=True \
  -e LINKSTOOL=True \
  -e OBJECT_GROUPSTOOL=True \
  -e PIGGY_BANKSTOOL=True \
  -e PREFERENCESTOOL=True \
  -e RECURRENCESTOOL=True \
  -e RULESTOOL=True \
  -e RULE_GROUPSTOOL=True \
  -e SEARCHTOOL=True \
  -e SUMMARYTOOL=True \
  -e TAGSTOOL=True \
  -e TRANSACTIONSTOOL=True \
  -e USERSTOOL=True \
  -e USER_GROUPSTOOL=True \
  -e WEBHOOKSTOOL=True \
  registry.example.invalid/firefly-iii-mcp@sha256:<digest> firefly-iii-mcp
```

For containerized network HTTP, supply an authenticated TLS ingress (or
direct server TLS), exact `MCP_ALLOWED_HOSTS`, and an exact trusted-proxy
CIDR policy through the operator-owned deployment profile. The generator
does not emit an unauthenticated non-loopback listener.

_Auto-generated from the code-read env surface (`MCP_TOOL_MODE` + package vars) — do not edit._
<!-- MCP-CONFIG-EXAMPLES:END -->

<!-- BEGIN GENERATED: additional-deployment-options -->
### Additional Deployment Options

`firefly-iii-mcp` can run as a local stdio process or container, or behind a remote
network boundary. The
[Deployment guide](https://knuckles-team.github.io/firefly-iii-mcp/deployment/) carries
the detailed transport contract.

- **Local container** — launch a reviewed immutable image as a least-privilege
  stdio child with no listener or published port.
- **Remote URL** — connect through an operator-supplied authenticated HTTPS
  ingress. Keep its URL, outbound identity references, trust profile, and exact
  `MCP_ALLOWED_HOSTS` in `AgentConfig`.
<!-- END GENERATED: additional-deployment-options -->

### Available MCP Tools

One typed tool per Firefly III operation, named `firefly_iii_<operation>` (230 tools). Each takes the path argument `id` (or `code`), a `data` body object and/or a `params` query object. No tool takes an `action`.

| Task | Tools |
|------|-------|
| administer users and groups | `firefly_iii_delete_object_group`, `firefly_iii_delete_user`, `firefly_iii_get_current_user`, `firefly_iii_get_object_group`, `firefly_iii_get_user`, `firefly_iii_get_user_group`, `firefly_iii_list_object_groups`, `firefly_iii_list_user`, `firefly_iii_list_user_groups`, `firefly_iii_store_user`, `firefly_iii_update_object_group`, `firefly_iii_update_user`, `firefly_iii_update_user_group` |
| analyse spending and income | `firefly_iii_get_basic_summary`, `firefly_iii_get_chart_account_overview`, `firefly_iii_get_chart_balance`, `firefly_iii_get_chart_budget_overview`, `firefly_iii_get_chart_category_overview`, `firefly_iii_insight_expense_asset`, `firefly_iii_insight_expense_bill`, `firefly_iii_insight_expense_budget`, `firefly_iii_insight_expense_category`, `firefly_iii_insight_expense_expense`, `firefly_iii_insight_expense_no_bill`, `firefly_iii_insight_expense_no_budget`, `firefly_iii_insight_expense_no_category`, `firefly_iii_insight_expense_no_tag`, `firefly_iii_insight_expense_tag`, `firefly_iii_insight_expense_total`, `firefly_iii_insight_income_asset`, `firefly_iii_insight_income_category`, `firefly_iii_insight_income_no_category`, `firefly_iii_insight_income_no_tag`, `firefly_iii_insight_income_revenue`, `firefly_iii_insight_income_tag`, `firefly_iii_insight_income_total`, `firefly_iii_insight_transfer_category`, `firefly_iii_insight_transfer_no_category`, `firefly_iii_insight_transfer_no_tag`, `firefly_iii_insight_transfer_tag`, `firefly_iii_insight_transfer_total`, `firefly_iii_insight_transfers` |
| automate with rules | `firefly_iii_delete_rule`, `firefly_iii_delete_rule_group`, `firefly_iii_fire_rule`, `firefly_iii_fire_rule_group`, `firefly_iii_get_rule`, `firefly_iii_get_rule_group`, `firefly_iii_list_rule`, `firefly_iii_list_rule_by_bill`, `firefly_iii_list_rule_by_currency`, `firefly_iii_list_rule_by_group`, `firefly_iii_list_rule_group`, `firefly_iii_store_rule`, `firefly_iii_store_rule_group`, `firefly_iii_test_rule`, `firefly_iii_test_rule_group`, `firefly_iii_update_rule`, `firefly_iii_update_rule_group` |
| configure instance | `firefly_iii_get_about`, `firefly_iii_get_configuration`, `firefly_iii_get_cron`, `firefly_iii_get_preference`, `firefly_iii_get_single_configuration`, `firefly_iii_list_preference`, `firefly_iii_set_configuration`, `firefly_iii_store_preference`, `firefly_iii_update_preference` |
| export and purge data | `firefly_iii_destroy_data`, `firefly_iii_export_accounts`, `firefly_iii_export_bills`, `firefly_iii_export_budgets`, `firefly_iii_export_categories`, `firefly_iii_export_piggies`, `firefly_iii_export_recurring`, `firefly_iii_export_rules`, `firefly_iii_export_tags`, `firefly_iii_export_transactions`, `firefly_iii_purge_data` |
| find records | `firefly_iii_get_accounts_ac`, `firefly_iii_get_bills_ac`, `firefly_iii_get_budgets_ac`, `firefly_iii_get_categories_ac`, `firefly_iii_get_currencies_ac`, `firefly_iii_get_currencies_code_ac`, `firefly_iii_get_object_groups_ac`, `firefly_iii_get_piggies_ac`, `firefly_iii_get_piggies_balance_ac`, `firefly_iii_get_recurring_ac`, `firefly_iii_get_rule_groups_ac`, `firefly_iii_get_rules_ac`, `firefly_iii_get_subscriptions_ac`, `firefly_iii_get_tag_ac`, `firefly_iii_get_transaction_types_ac`, `firefly_iii_get_transactions_ac`, `firefly_iii_get_transactions_idac`, `firefly_iii_search_accounts`, `firefly_iii_search_transactions` |
| manage accounts | `firefly_iii_delete_account`, `firefly_iii_get_account`, `firefly_iii_list_account`, `firefly_iii_list_account_by_currency`, `firefly_iii_store_account`, `firefly_iii_update_account` |
| manage attachments | `firefly_iii_delete_attachment`, `firefly_iii_download_attachment`, `firefly_iii_get_attachment`, `firefly_iii_list_attachment`, `firefly_iii_list_attachment_by_account`, `firefly_iii_list_attachment_by_bill`, `firefly_iii_list_attachment_by_budget`, `firefly_iii_list_attachment_by_category`, `firefly_iii_list_attachment_by_piggy_bank`, `firefly_iii_list_attachment_by_tag`, `firefly_iii_list_attachment_by_transaction`, `firefly_iii_store_attachment`, `firefly_iii_update_attachment`, `firefly_iii_upload_attachment` |
| manage bills | `firefly_iii_delete_bill`, `firefly_iii_get_bill`, `firefly_iii_list_bill`, `firefly_iii_list_bill_by_currency`, `firefly_iii_list_bill_by_object_group`, `firefly_iii_store_bill`, `firefly_iii_update_bill` |
| manage budgets | `firefly_iii_delete_budget`, `firefly_iii_delete_budget_limit`, `firefly_iii_get_available_budget`, `firefly_iii_get_budget`, `firefly_iii_get_budget_limit`, `firefly_iii_list_available_budget_by_currency`, `firefly_iii_list_available_budgets`, `firefly_iii_list_budget`, `firefly_iii_list_budget_limit`, `firefly_iii_list_budget_limit_by_budget`, `firefly_iii_list_budget_limit_by_currency`, `firefly_iii_store_budget`, `firefly_iii_store_budget_limit`, `firefly_iii_update_budget`, `firefly_iii_update_budget_limit` |
| manage categories | `firefly_iii_delete_category`, `firefly_iii_get_category`, `firefly_iii_list_category`, `firefly_iii_store_category`, `firefly_iii_update_category` |
| manage currencies | `firefly_iii_delete_currency`, `firefly_iii_delete_specific_currency_exchange_rate`, `firefly_iii_delete_specific_currency_exchange_rate_on_date`, `firefly_iii_delete_specific_currency_exchange_rates`, `firefly_iii_disable_currency`, `firefly_iii_enable_currency`, `firefly_iii_get_currency`, `firefly_iii_get_primary_currency`, `firefly_iii_list_currency`, `firefly_iii_list_currency_exchange_rates`, `firefly_iii_list_specific_currency_exchange_rate`, `firefly_iii_list_specific_currency_exchange_rate_on_date`, `firefly_iii_list_specific_currency_exchange_rates`, `firefly_iii_primary_currency`, `firefly_iii_store_currency`, `firefly_iii_store_currency_exchange_rate`, `firefly_iii_store_currency_exchange_rates_by_date`, `firefly_iii_store_currency_exchange_rates_by_pair`, `firefly_iii_update_currency`, `firefly_iii_update_currency_exchange_rate`, `firefly_iii_update_currency_exchange_rate_by_date` |
| manage recurring transactions | `firefly_iii_delete_recurrence`, `firefly_iii_get_recurrence`, `firefly_iii_list_recurrence`, `firefly_iii_list_recurrence_by_currency`, `firefly_iii_list_transaction_by_recurrence`, `firefly_iii_store_recurrence`, `firefly_iii_trigger_recurrence_recurrence`, `firefly_iii_update_recurrence` |
| manage savings goals | `firefly_iii_delete_piggy_bank`, `firefly_iii_get_piggy_bank`, `firefly_iii_list_event_by_piggy_bank`, `firefly_iii_list_piggy_bank`, `firefly_iii_list_piggy_bank_by_account`, `firefly_iii_list_piggy_bank_by_object_group`, `firefly_iii_store_piggy_bank`, `firefly_iii_update_piggy_bank` |
| manage tags | `firefly_iii_delete_tag`, `firefly_iii_get_tag`, `firefly_iii_list_tag`, `firefly_iii_store_tag`, `firefly_iii_update_tag` |
| manage webhooks | `firefly_iii_delete_webhook`, `firefly_iii_delete_webhook_message`, `firefly_iii_delete_webhook_message_attempt`, `firefly_iii_get_single_webhook_message`, `firefly_iii_get_single_webhook_message_attempt`, `firefly_iii_get_webhook`, `firefly_iii_get_webhook_message_attempts`, `firefly_iii_get_webhook_messages`, `firefly_iii_list_webhook`, `firefly_iii_store_webhook`, `firefly_iii_submit_webhook`, `firefly_iii_trigger_transaction_webhook`, `firefly_iii_update_webhook` |
| record transactions | `firefly_iii_bulk_update_transactions`, `firefly_iii_delete_link_type`, `firefly_iii_delete_transaction`, `firefly_iii_delete_transaction_journal`, `firefly_iii_delete_transaction_link`, `firefly_iii_finish_batch`, `firefly_iii_get_link_type`, `firefly_iii_get_transaction`, `firefly_iii_get_transaction_by_journal`, `firefly_iii_get_transaction_link`, `firefly_iii_list_event_by_transaction`, `firefly_iii_list_link_type`, `firefly_iii_list_links_by_journal`, `firefly_iii_list_transaction`, `firefly_iii_list_transaction_by_account`, `firefly_iii_list_transaction_by_bill`, `firefly_iii_list_transaction_by_budget`, `firefly_iii_list_transaction_by_budget_limit`, `firefly_iii_list_transaction_by_category`, `firefly_iii_list_transaction_by_currency`, `firefly_iii_list_transaction_by_link_type`, `firefly_iii_list_transaction_by_tag`, `firefly_iii_list_transaction_link`, `firefly_iii_list_transaction_without_budget`, `firefly_iii_store_link_type`, `firefly_iii_store_transaction`, `firefly_iii_store_transaction_link`, `firefly_iii_update_link_type`, `firefly_iii_update_transaction`, `firefly_iii_update_transaction_link` |

---

## Environment Variables

<!-- ENV-VARS-TABLE:START -->

#### Package environment variables

| Variable | Example | Description |
|----------|---------|-------------|
| `HOST` | `127.0.0.1` |  |
| `PORT` | `8000` |  |
| `TRANSPORT` | `stdio` | options: stdio, streamable-http, sse |
| `ENABLE_OTEL` | `False` |  |
| `OTEL_EXPORTER_OTLP_HEADERS_REF` | `secret://telemetry/headers` | OTEL_EXPORTER_OTLP_ENDPOINT is supplied at runtime. |
| `OTEL_EXPORTER_OTLP_PROTOCOL` | `http/protobuf` |  |
| `EUNOMIA_TYPE` | `none` | options: none, embedded, remote |
| `MCP_TOOL_MODE` | `condensed` |  |
| `ABOUTTOOL` | `True` |  |
| `ACCOUNTSTOOL` | `True` |  |
| `ATTACHMENTSTOOL` | `True` |  |
| `AUTOCOMPLETETOOL` | `True` |  |
| `AVAILABLE_BUDGETSTOOL` | `True` |  |
| `BILLSTOOL` | `True` |  |
| `BUDGETSTOOL` | `True` |  |
| `CATEGORIESTOOL` | `True` |  |
| `CHARTSTOOL` | `True` |  |
| `CONFIGURATIONTOOL` | `True` |  |
| `CURRENCIESTOOL` | `True` |  |
| `CURRENCY_EXCHANGE_RATESTOOL` | `True` |  |
| `DATATOOL` | `True` |  |
| `INSIGHTTOOL` | `True` |  |
| `LINKSTOOL` | `True` |  |
| `OBJECT_GROUPSTOOL` | `True` |  |
| `PIGGY_BANKSTOOL` | `True` |  |
| `PREFERENCESTOOL` | `True` |  |
| `RECURRENCESTOOL` | `True` |  |
| `RULE_GROUPSTOOL` | `True` |  |
| `RULESTOOL` | `True` |  |
| `SEARCHTOOL` | `True` |  |
| `SUMMARYTOOL` | `True` |  |
| `TAGSTOOL` | `True` |  |
| `TRANSACTIONSTOOL` | `True` |  |
| `USER_GROUPSTOOL` | `True` |  |
| `USERSTOOL` | `True` |  |
| `WEBHOOKSTOOL` | `True` |  |

#### Inherited scion-sdk variables (apply to every connector)

| Variable | Example | Description |
|----------|---------|-------------|
| `MCP_ENABLED_TOOLS` | — | Comma-separated tool allow-list |
| `MCP_DISABLED_TOOLS` | — | Comma-separated tool deny-list |
| `MCP_ENABLED_TAGS` | — | Comma-separated tag allow-list |
| `MCP_DISABLED_TAGS` | — | Comma-separated tag deny-list |
| `EUNOMIA_POLICY_FILE` | `mcp_policies.json` | Embedded Eunomia policy file |
| `EUNOMIA_REMOTE_URL` | — | Remote Eunomia authorization server URL |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | — | OTLP collector endpoint |
| `MCP_CLIENT_AUTH` | — | Outbound MCP child auth: `oidc-client-credentials` \| `basic` \| `none` |
| `OIDC_CLIENT_ID` | — | OIDC client id (service-account auth) |
| `OIDC_CLIENT_SECRET_REF` | `secret://identity/oidc-client-secret` | Runtime secret reference for the OIDC service account |
| `MCP_BASIC_AUTH_USERNAME` | — | HTTP Basic username (`MCP_CLIENT_AUTH=basic`) |
| `MCP_BASIC_AUTH_PASSWORD_REF` | `secret://identity/mcp-basic-password` | Runtime secret reference for HTTP Basic auth (`MCP_CLIENT_AUTH=basic`) |
| `DEBUG` | `False` | Verbose logging |
| `PYTHONUNBUFFERED` | `1` | Unbuffered stdout (recommended in containers) |
| `MCP_URL` | `http://localhost:8000/mcp` | URL of the MCP server the agent connects to |
| `PROVIDER` | `openai` | LLM provider for the agent |
| `MODEL_ID` | `gpt-4o` | Model id for the agent |
| `ENABLE_WEB_UI` | `True` | Serve the AG-UI web interface |

_36 package + 18 inherited variable(s). Auto-generated from `.env.example` + the shared scion-sdk set — do not edit._
<!-- ENV-VARS-TABLE:END -->

---

## Installation

Pick the extra that matches what the operator want to run:

| Extra | Installs | Use when |
|-------|----------|----------|
| `firefly-iii-mcp[mcp]` | MCP server (`scion-sdk`) plus the mandatory full medulla base runtime | The operator run the **MCP server** |
| `firefly-iii-mcp[all]` | MCP + test tooling | Development |

### Install with `uvx` (no install — run on demand)

```bash
uvx --from "firefly-iii-mcp[mcp]" firefly-iii-mcp      # MCP server
```

### Install with `pip` / `uv`

```bash
# MCP server only (recommended for tool hosting)
uv pip install "firefly-iii-mcp[mcp]"

# Everything (development)
uv pip install "firefly-iii-mcp[all]"      # or: python -m pip install "firefly-iii-mcp[all]"
```

### Container images (`:mcp`)

One multi-stage `docker/Dockerfile` builds the MCP-only image (`--target mcp`):

| Image tag | Build target | Contents | Entrypoint |
|-----------|--------------|----------|------------|
| `firefly-iii-mcp:mcp` | `--target mcp` | MCP server plus the mandatory full medulla base dependency | `firefly-iii-mcp` |

```bash
docker build --target mcp -t firefly-iii-mcp:mcp -f docker/Dockerfile .
```

agent (`immutable agent digest`) with a co-located `:mcp` sidecar.

### Knowledge-graph database (`medulla`)

Every install receives `medulla[full]` through the current Scion SDK base
dependency. The connector does not open an insecure engine listener or silently select a
machine-specific engine. Deployment topology and identity are resolved by AgentConfig. For a
shared production authority, follow the
[medulla deployment guide](https://knuckles-team.github.io/medulla/deployment/).

### Console scripts

After installation the following entry points are available on the operator's `PATH`:

| Command | Description |
|---------|-------------|
| `firefly-iii-mcp` | Start the MCP server |


```bash
python -m pip install firefly-iii-mcp
```

---

## Usage

### As a Python API client

```python
from firefly_iii_mcp.auth import get_client

client = get_client()
try:
    print(client.get_about())
finally:
    client.close()
```

### As an MCP server (CLI)

```bash
# Local stdio (for IDEs)
firefly-iii-mcp

# Networked streamable-http
firefly-iii-mcp --transport streamable-http --host 127.0.0.1 --port 8000
```

### Calling an MCP tool

Tools are action-routed — pass an `action` plus a JSON `params_json` string:

```json
{
  "tool": "about_operations",
  "arguments": {
    "action": "get_about",
    "params_json": "{}"
  }
}
```

---

## Documentation

Full documentation is published to the GitHub Pages site and mirrored under `docs/`:

- [Documentation site](https://knuckles-team.github.io/firefly-iii-mcp/)
- [Overview](docs/overview.md)
- [Installation](docs/installation.md)
- [Configuration, Trust, and Privacy](docs/configuration.md)
- [Usage](docs/usage.md)
- [Deployment](docs/deployment.md)
- [Platform](docs/platform.md)
- [Concept Registry](docs/concepts.md)

---

## Repository Owners

<img width="100%" height="180em" src="https://github-readme-stats.vercel.app/api?username=example&show_icons=true&hide_border=true&&count_private=true&include_all_commits=true" />

![GitHub followers](https://img.shields.io/github/followers/example)
![GitHub User's stars](https://img.shields.io/github/stars/example)

---

## Contribute

Contributions are welcome! Please ensure code quality by running local checks before submitting pull requests:
- Format code using `ruff format .`
- Lint code using `ruff check .`
- Validate type-safety with `mypy .`
- Run test suites using `pytest`

<!-- GOVERNED-CAPABILITY:START -->
## Governed capability contract

This package owns the complete release-generated schema-v2 capability bundle:
`connector_manifest.yml`, exact local MCP schema fingerprints, the neutral finance
ontology, SHACL shapes, source mappings and fixtures, the migration ledger, and an
offline source attestation. Release tooling derives and signs these artifacts from the
current sources; they are not hand-authored and do not claim external-live
certification.

Runtime endpoints, credentials, certificate trust, identity, tenant/ACL policy,
retention, and observability destinations are deployment inputs and are never packaged
values. See [Configuration, trust, and privacy](docs/configuration.md) before enabling
a network transport, Arbora delegation, source synchronization, or trace export.
<!-- GOVERNED-CAPABILITY:END -->
