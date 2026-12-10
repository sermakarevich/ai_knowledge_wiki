---
type: index
title: hatchet-dev/hatchet
description: Folder index for the hatchet-dev/hatchet research folder: summary, digest, explainer, critical thinking, questions, X post, and wiki pages.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T11:04:16Z
sources:
  - id: original
    resource: https://github.com/hatchet-dev/hatchet
  - id: local-copy
    resource: source/source.md
tags: [task-orchestration, durable-execution, background-jobs, postgres]
---

# hatchet-dev/hatchet

Hatchet is a Postgres-backed task orchestration engine covering queues, DAG workflows, and durable execution with scheduling controls and observability. This folder holds distilled research notes on the repository: start with the summary, go deeper with the digest and wiki pages, then test yourself with questions. The critical thinking note ends with a trial verdict for durable agent and pipeline use.

## How to work through this

1. Read [summary](summary.md) first (~2 min) for the technical overview: architecture, pipeline, key files, and tradeoffs.
2. Read [digest](digest.md) next (~10 min) for verbatim key points per component, in wiki order.

## Read This Folder

- [summary](summary.md) — technical analysis: overview, architecture, pipeline, key files, CLI, limitations, comparisons.
- [digest](digest.md) — per-component key points in wiki order, plus the system in five moves.
- [explainer](explainer.md) — plain-language explainer: what Hatchet is, why it matters, how it works, where to use it.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict (trial).
- [questions](questions.md) — retrieval practice: one question per wiki page plus an evaluation question.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview: engine purpose, task/workflow primitives, scale controls, observability, Cloud |
| [02](wiki/02-claude.md) | .claude: TUI-view and SDK-reference-docs agent skills |
| [03](wiki/03-cursor.md) | .cursor: comment, logging, docs-snippet, and Taskfile conventions |
| [04](wiki/04-github.md) | .github: issue templates, Dependabot, labeler, CI, releases, hygiene automation |
| [05](wiki/05-api.md) | api: Echo v1 server authn/authz, RBAC, payload gating, routing, populator |
| [06](wiki/06-api-contracts.md) | api-contracts: dispatcher/events/durable/operator gRPC and OpenAPI REST contracts |
| [07](wiki/07-cmd.md) | cmd: admin, api, engine, CLI, lite, loadtest, migrate, staticfileserver binaries |
| [08](wiki/08-contributing.md) | contributing: three-step server-config workflow (pkg/config struct, BindAllEnv, docs table) |
| [09](wiki/09-examples.md) | Examples: four-SDK runnable cookbook, lifecycle, DAGs, triggers, agent patterns |
| [10](wiki/10-frontend.md) | Frontend: dashboard SPA, docs site, snippet generator, VS Code DAG extension |
| [11](wiki/11-hack.md) | hack: ops tools, CI guards, load-test forensics, dev scripts, codegen |
| [12](wiki/12-internal.md) | internal: CEL, message queues, pub/sub backends, services, controllers, utils |
| [13](wiki/13-pkg.md) | pkg: analytics, auth, encryption, repository, scheduling, operator, telemetry |
| [14](wiki/14-sdks.md) | sdks: Go/TS/Python/Ruby clients, workers, batch, eviction, version gating |
| [15](wiki/15-sql.md) | sql: Atlas-to-Goose converter, sqlc stubs, v0 / v1-core / v1-olap schemas |
| [16](wiki/16-top-level-files.md) | top-level-files: formatting, lint, commits, local runtime, repo policy |

## Original Source

- Upstream: https://github.com/hatchet-dev/hatchet
- Local copy: [source/source.md](source/source.md)
