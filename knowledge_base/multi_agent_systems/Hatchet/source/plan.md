# Plan — hatchet-dev/hatchet (Codebase)

Source: https://github.com/hatchet-dev/hatchet
Kind: repo → Type: Codebase

Codebase track: one wiki page per macro component, overview first, ordered by structural importance.

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-overview | 01-overview.md | Repo purpose, orchestration engine for tasks/agents/workflows, top-level layout |
| 13-pkg | 02-pkg.md | Core `pkg/` libraries — runtime, queueing, scheduling building blocks |
| 12-internal | 03-internal.md | `internal/` server internals and service implementations |
| 05-api | 04-api.md | `api/` generated server surface and REST handlers |
| 06-api-contracts | 05-api-contracts.md | `api-contracts/` shared API schemas and contracts |
| 07-cmd | 06-cmd.md | `cmd/` service entrypoints, CLI, and runnable binaries |
| 15-sql | 07-sql.md | `sql/` Postgres durability schema and migrations |
| 14-sdks | 08-sdks.md | `sdks/` Python/TypeScript/Go/Ruby worker clients |
| 10-frontend | 09-frontend.md | `frontend/` real-time monitoring UI and dashboards |
| 09-examples | 10-examples.md | `examples/` end-to-end workflow and agent demos |
| 11-hack | 11-hack.md | `hack/` dev scripts and local tooling |
| 04-github | 12-github.md | `.github/` CI workflows, templates, repo automation |
| 02-claude | 13-claude.md | `.claude/` agent configuration and assistant rules |
| 03-cursor | 14-cursor.md | `.cursor/` editor configuration and assistant rules |
| 08-contributing | 15-contributing.md | `contributing/` contribution guide entry point |
| 16-top-level-files | 16-top-level-files.md | Root config, Docker/Taskfile builds, license, changelog |
