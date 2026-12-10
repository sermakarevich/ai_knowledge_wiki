# Plan — inngest/inngest (Codebase)

Source: https://github.com/inngest/inngest
Kind: repo → Type: Codebase

Codebase track: one wiki page per macro component, overview first, ordered by structural importance.

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-overview | 01-overview.md | Repo purpose, durable step-functions platform, README, architecture, pinned commit |
| 02-devcontainer | 02-devcontainer.md | `.devcontainer/` local development container setup |
| 03-github | 03-github.md | `.github/` CI workflows, issue templates, repo automation |
| 04-cmd | 04-cmd.md | `cmd/` server and CLI entrypoints, process bootstrap |
| 05-docs | 05-docs.md | `docs/` developer and operator guides, design notes |
| 06-internal | 06-internal.md | `internal/` private shared code and internals |
| 07-npm | 07-npm.md | `npm/` Node packaging and publishing helpers |
| 08-pkg | 08-pkg.md | `pkg/` core Go packages — execution engine, queueing, state |
| 09-proto | 09-proto.md | `proto/` protobuf/gRPC contracts and generated code |
| 10-scripts | 10-scripts.md | `scripts/` build, release, and maintenance scripts |
| 11-tests | 11-tests.md | `tests/` integration and end-to-end test suites and fixtures |
| 12-tools | 12-tools.md | `tools/` developer, admin, and operator tooling |
| 13-ui | 13-ui.md | `ui/` dashboard web frontend application |
| 14-vendor | 14-vendor.md | `vendor/` vendored Go dependencies (reference only) |
| 15-top-level-files | 15-top-level-files.md | Root build files, go.mod, configs, license, repo-level entry points |
