# Plan — restatedev/restate (Codebase)

Source: https://github.com/restatedev/restate
Kind: repo → Type: Codebase

Codebase track: one wiki page per macro component, overview first, ordered by structural importance.

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-overview | 01-overview.md | Repo purpose, resilient/durable-execution platform, architecture, pinned commit |
| 08-crates | 02-crates.md | Core Rust workspace — runtime, storage, invocation, ingress and worker crates |
| 16-server | 03-server.md | `server/` binary bootstrap, node wiring and service startup |
| 17-service-protocol | 04-service-protocol.md | `service-protocol/` SDK contract, invocation protocol and message schemas |
| 07-cli | 05-cli.md | `cli/` command-line client for deploying and managing services |
| 18-tools | 06-tools.md | `tools/` admin, load-testing and developer utilities |
| 10-docs | 07-docs.md | `docs/` operator and developer guides, design notes |
| 12-monitoring | 08-monitoring.md | `monitoring/` metrics, dashboards and observability setup |
| 09-docker | 09-docker.md | `docker/` container builds and self-hosted deployment setup |
| 06-charts | 10-charts.md | `charts/` Helm charts for Kubernetes deployment |
| 05-benchmarks | 11-benchmarks.md | `benchmarks/` performance harnesses and load scenarios |
| 11-lite | 12-lite.md | `lite/` lightweight/embedded distribution and its packaging |
| 13-npm | 13-npm.md | `npm/` Node packaging and distribution shims |
| 15-scripts | 14-scripts.md | `scripts/` build, release and developer automation scripts |
| 19-util | 15-util.md | `util/` shared helpers and cross-cutting utilities |
| 20-workspace-hack | 16-workspace-hack.md | `workspace-hack/` Cargo workspace dependency unification hack |
| 21-top-level-files | 17-top-level-files.md | Root manifests, Docker/CI configs, license and changelog |
| 14-release-notes | 18-release-notes.md | `release-notes/` version history and breaking-change log |
| 04-github | 19-github.md | `.github/` CI workflows, issue templates and repo automation |
| 02-cargo | 20-cargo.md | `.cargo/` Cargo build profiles, aliases and registry config |
| 03-config | 21-config.md | `.config/` editor and tooling configuration defaults |
