# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.3.9] - 2026-12-03

### Changed
- Require scion-sdk 0.14.1. The server starts under the SDK's served-security profile and its owner-approval check.

## [2.3.8] - 2026-11-12

### Removed
- The unregistered action-routed tool modules (`*_operations`, `firefly_ingest_*`). Every operation is a typed per-operation tool (`firefly_iii_list_account`, `firefly_iii_store_transaction`, ...); graph population goes through the governed source-sync path.

### Changed
- Connector surface: tool-use contracts for all 230 tools, links, data locations, three business roles, an operator prompt and three business-role prompts, ontology moved to the connector namespace with every class rooted in a core class, skills rewritten for the typed tools.
- Require `scion-sdk>=0.11.2,<0.12` and use its `build_http_client`.

## [2.3.7] - 2026-10-30

### Changed
- Require `scion-sdk>=0.6.4,<0.7.0`; `uv.lock` relocked.

## [2.3.5] - 2026-10-26

### Added
- Standard spec-delivery dashboard publication and the firefly-iii-mcp
  development skill with the rapid-delivery contract.

## [2.3.4] - 2026-10-24

### Changed
- Central connector migration: requires `agent-connector-sdk>=0.5.4`; server bootstrap, version, containers, ontology artifacts, security scaffold and pre-commit config are provided centrally.

## [2.3.3] - 2026-10-23

### Changed
- Requires `agent-connector-sdk>=0.4.1`; data sources are declared in code (`connector_sources`).

## [Unreleased]

### Added

- AgentConfig-backed mandatory TLS profiles and a portable configuration/privacy guide.
- One complete Firefly III finance-operations provider skill with UI metadata.
- Connector-owned, instance-neutral accounts, transactions, and budgets source presets.

### Changed

- Migrated the full MCP surface to the current Agent Utilities modules and runtime extras.
- Externalized endpoints, credentials, model selection, trust, and telemetry destinations.

### Removed

- Direct finance-record graph writes and their internal transaction fallback; graph
  synchronization now requires the centrally compiled and approved capability path.
- The legacy API facade and three overlapping provider skills.

## [0.1.0] - 2026-06-22

### Added
- Initial release.
- Modular subfolders for API wrappers (`api/`) and action-routed MCP tools (`mcp/`).
- Material-theme mkdocs documentation site (7 standard pages).
- Full pre-commit quality gate and flat `tests/` structure.
