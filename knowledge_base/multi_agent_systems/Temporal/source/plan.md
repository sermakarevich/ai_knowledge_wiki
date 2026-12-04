# Plan — temporalio/temporal (Codebase)

Source: https://github.com/temporalio/temporal
Kind: repo → Type: Codebase

Codebase track: one wiki page per macro component, overview first, ordered by structural importance.

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-overview | 01-overview.md | Repo purpose, durable execution platform, architecture, pinned commit |
| 02-claude | 02-claude.md | `.claude/` agent assistant configuration for the repo |
| 03-cursor | 03-cursor.md | `.cursor/` editor assistant rules and project context |
| 04-github | 04-github.md | `.github/` CI workflows, issue templates, repo automation |
| 05-api | 05-api.md | `api/` public API surface, workflow/service interfaces |
| 06-chasm | 06-chasm.md | `chasm/` durable state-component framework, state machine runtime |
| 07-client | 07-client.md | `client/` server-side client, connection and request handling |
| 08-cmd | 08-cmd.md | `cmd/` server binary entrypoints and process bootstrap |
| 09-common | 09-common.md | `common/` shared libraries, utilities, persistence helpers |
| 10-config | 10-config.md | `config/` static and dynamic configuration, defaults |
| 11-develop | 11-develop.md | `develop/` local-development helpers and scripts |
| 12-docker | 12-docker.md | `docker/` container build and self-hosted deployment setup |
| 13-docs | 13-docs.md | `docs/` operator and developer guides, design notes |
| 14-nexusworkflowref | 14-nexusworkflowref.md | `nexusworkflowref/` Nexus cross-namespace workflow references |
| 15-proto | 15-proto.md | `proto/` protobuf contracts, service and persistence schemas |
| 16-schema | 16-schema.md | `schema/` database schemas, versioned migrations |
| 17-service | 17-service.md | `service/` core server services — frontend, history, matching, worker |
| 18-temporal | 18-temporal.md | `temporal/` top-level server package, wiring and exports |
| 19-temporaltest | 19-temporaltest.md | `temporaltest/` test server framework and harnesses |
| 20-tests | 20-tests.md | `tests/` functional and integration test suites |
| 21-tools | 21-tools.md | `tools/` admin, migration, and operator tooling |
| 22-top-level-files | 22-top-level-files.md | Root build files, license, configs, repo-level entry points |
