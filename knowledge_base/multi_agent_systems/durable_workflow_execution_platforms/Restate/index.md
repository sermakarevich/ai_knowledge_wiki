---
type: index
title: restatedev/restate
description: Durable-execution runtime in Rust with journaled invocations, Bifrost log, and versioned SDK protocol.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T05:26:34Z
sources:
  - id: original
    resource: https://github.com/restatedev/restate
  - id: local-copy
    resource: source/source.md
tags: [durable-execution, workflows, distributed-systems, rust]
---

# restatedev/restate

Restate is a distributed durable-execution runtime in Rust that journals each invocation's steps plus key/value state so crashes resume instead of restart. Start with the summary for the architecture and primitives, then use the digest and wiki pages to drill into the protocol, crates, and operator surfaces.

## How to work through this

Read [summary](summary.md) first (~2 min) for the overview, architecture, and key files, then [digest](digest.md) (~10 min) for per-component evidence with file:line citations, then the wiki pages below for full detail per component.

## Read This Folder

- [summary](summary.md) — technical analysis: architecture, lifecycle, files, CLI, limits.
- [digest](digest.md) — 21 condensed per-component briefs with verbatim evidence lines.
- [explainer](explainer.md) — plain-language version: what it is, why it matters, how it works.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, blind spots, verdict (trial).
- [questions](questions.md) — 20 retrieval questions covering all 21 wiki pages.
- [x_post](x_post.md) — draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Restate is a distributed durable-execution platform that provides resilient building blocks for agents, workflows, orchestration, event processing, and async tasks. |
| [02](wiki/02-crates.md) | `crates/` is the core Rust workspace (1092 source files) implementing the runtime, durable log, invocation/worker, storage, ingress, and admin layers. |
| [03](wiki/03-server.md) | The `server/` crate is the `restate-server` binary bootstrap that parses CLI/config, initializes tracing, TaskCenter, RocksDB, telemetry and signals, then creates and starts a `restate-node::Node`. |
| [04](wiki/04-service-protocol.md) | The `service-protocol/` component is the versioned SDK contract defining the Restate invocation protocol (protobuf frames) and the endpoint discovery manifest (JSON schema). |
| [05](wiki/05-cli.md) | The `cli/` component is the `restate` command-line client that manages and inspects a Restate server (deployments, services, invocations, state, SQL introspection, rules, vqueues, Kafka, cloud) over the admin API. |
| [06](wiki/06-tools.md) | `tools/` collects the offline admin, diagnostic, load-benchmark and developer-codegen binaries that operate on Restate's log, storage and protocol layers without running a full cluster. |
| [07](wiki/07-docs.md) | The `docs/` component is the developer-documentation tree (`docs/dev/`) covering build/CI, local development, Rust and bilrost guidelines, the DataFusion query engine, debugging/profiling, and the release and release-testing processes. |
| [08](wiki/08-monitoring.md) | The monitoring component provides two linked Grafana dashboards backed by Prometheus scrapes of the Restate Server `/metrics` endpoint for cluster health and deep internals troubleshooting. |
| [09](wiki/09-docker.md) | The `docker/` component defines multi-stage, multi-arch Docker builds that compile the `restate-server`, `restate` CLI, `restatectl` (and `restate-doctor`) Rust binaries and package them into minimal `debian:trixie-slim` (or Fedora) runtime images. |
| [10](wiki/10-charts.md) | The `charts/` component packages Restate as a Helm chart (`restate-helm`) that deploys a single-node StatefulSet by default and a 3-node replicated cluster via override values. |
| [11](wiki/11-benchmarks.md) | The `benchmarks/` crate spins up a local Restate node plus mock service endpoint and drives `Counter/add` load through Criterion to measure sequential and parallel ingress throughput. |
| [12](wiki/12-lite.md) | `lite/` packages a single-node embedded Restate runtime (`restate-lite`) with fixed single-partition local defaults that can be created, inspected, and stopped from in-process Rust code. |
| [13](wiki/13-npm.md) | The `npm/` component packages the prebuilt Restate binaries (`restate`, `restate-server`, `restatectl`) as platform-specific npm distributions fronted by tiny Node.js launcher shims. |
| [14](wiki/14-scripts.md) | `scripts/` in this chunk is the `scripts/loadtest-environment/` CDK project that provisions a reproducible AWS EC2 testbed plus reference configs and `wrk` drivers for Restate performance testing. |
| [15](wiki/15-util.md) | `util/` is the shared Rust helper layer providing typed byte counts, durations, compact/interned/validated strings, and dependency-free pseudo-random utilities used across Restate crates. |
| [16](wiki/16-workspace-hack.md) | The `workspace-hack` crate is a publish-disabled stub package whose generated `Cargo.toml` unifies workspace dependency features via `cargo hakari` to speed up builds. |
| [17](wiki/17-top-level-files.md) | The repository root defines build, lint, supply-chain, release, and agent-workflow defaults through eleven top-level config and instruction files. |
| [18](wiki/18-release-notes.md) | The `release-notes/` directory documents Restate's user-facing release process and version history through per-change `unreleased/` notes consolidated into per-version `vX.Y.Z.md` files. |
| [19](wiki/19-github.md) | The `.github` component defines all CI, Docker, release, and repo-automation workflows for Restate, building and testing Rust, publishing Docker/npm/Homebrew/Helm artifacts, and running scheduled checks. |
| [20](wiki/20-cargo.md) | The `.cargo` component centralizes Cargo build behavior for the Restate workspace via `.cargo/config.toml`, fixing test threading, vergen fallbacks, an `xtask` alias, and global plus per-target `rustflags`. |
| [21](wiki/21-config.md) | The `.config/` directory holds tooling defaults for `cargo hakari` dependency unification and `cargo nextest` test timeouts. |

## Original Source

- Upstream: [restatedev/restate](https://github.com/restatedev/restate)
- Local copy: [source/source.md](source/source.md)
