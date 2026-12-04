---
type: index
title: temporalio/temporal
description: Durable execution server — event-sourced workflows, CHASM components, sharded history and partitioned matching
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T05:03:00Z
sources:
  - id: original
    resource: https://github.com/temporalio/temporal
  - id: local-copy
    resource: source/source.md
tags: [durable-execution, workflow-engine, chasm, task-dispatch]
---
# temporalio/temporal

Temporal is a durable execution platform: the server persists Workflow event history and replays it so crashes, deploys, and network faults do not lose progress. This folder distills the server repository — its four services, CHASM component framework, persistence schemas, and operator tooling. Start with the summary, then the digest, then the wiki pages for per-component detail.

## How to work through this

1. Read the [summary](summary.md) (~2 min) for the architecture, pipeline, and key files.
2. Read the [digest](digest.md) (~10 min) for per-component key points with file:line evidence.
3. Work through the wiki pages in order for full component detail, then test yourself with [questions](questions.md) and check [critical_thinking](critical_thinking.md).

## Read This Folder

- [summary](summary.md) — technical analysis: overview, architecture, pipeline, key files, dependencies, CLI, extensibility, limitations.
- [digest](digest.md) — per-component key points with file:line citations plus the system in five moves.
- [explainer](explainer.md) — plain-language explanation of durable execution and the repo layout.
- [critical_thinking](critical_thinking.md) — claims vs. evidence and limits of the in-repo analysis.
- [questions](questions.md) — retrieval practice: 20 questions covering all 22 wiki pages.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Durable execution platform, Cadence fork, server-only repo, local dev and CLI operation |
| [02](wiki/02-claude.md) | `.claude` review skill: read-only tools, delegates to Copilot instructions |
| [03](wiki/03-cursor.md) | `.cursor` review rule for Go files, opt-in, delegates to Copilot instructions |
| [04](wiki/04-github.md) | CI/automation: lint, coverage, ownership, templates, actions, test and release workflows |
| [05](wiki/05-api.md) | Generated protobuf/gRPC contracts, Admin/History/Matching RPCs, mock clients |
| [06](wiki/06-chasm.md) | CHASM state-component framework: trees, engine, refs, pure vs side-effect tasks |
| [07](wiki/07-client.md) | Server-side gRPC clients: timeouts, metrics, retries, shard and partition routing |
| [08](wiki/08-cmd.md) | Server binary entrypoint, main shims, dependency checks, code generators |
| [09](wiki/09-common.md) | Shared libraries: activity options, archivers, auth, cache, config, clocks |
| [10](wiki/10-config.md) | Static YAML, Docker template, dynamic config, JWT test auth |
| [11](wiki/11-develop.md) | Local dev helpers: buf breaking checks, compose stacks, CI memory monitoring |
| [12](wiki/12-docker.md) | Container builds, env-templated config, server and admin-tools images |
| [13](wiki/13-docs.md) | Developer/operator docs: architecture, admin ops, dev setup, d2 diagrams |
| [14](wiki/14-nexusworkflowref.md) | Nexus completion-token conversion between HSM and CHASM forms |
| [15](wiki/15-proto.md) | Internal protobuf contracts: admin, history, matching, persistence, replication, enums |
| [16](wiki/16-schema.md) | Versioned DB schemas and migrations for Cassandra, SQL, SQLite, Elasticsearch |
| [17](wiki/17-service.md) | Four runtime roles: frontend gateway, history state, matching dispatch, worker background |
| [18](wiki/18-temporal.md) | Top-level bootstrapper: Fx wiring, service start order, cluster metadata |
| [19](wiki/19-temporaltest.md) | Ephemeral SQLite test server for `go test` end-to-end tests |
| [20](wiki/20-tests.md) | Functional test bed: suites, testcore harness, XDC/NDC replication |
| [21](wiki/21-tools.md) | Operator/dev CLIs: schema tools, tdbg debugger, CI and flake pipeline |
| [22](wiki/22-top-level-files.md) | Root files: Docker context, GoReleaser builds, agent workflow, pinned deps |

## Original Source

- Upstream: [temporalio/temporal](https://github.com/temporalio/temporal)
- Local copy: [source/source.md](source/source.md)
