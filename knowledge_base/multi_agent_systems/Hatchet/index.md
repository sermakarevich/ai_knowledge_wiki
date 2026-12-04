---
type: index
title: hatchet-dev/hatchet
description: Self-hostable orchestration engine for background tasks, AI agents, and durable workflows with Postgres durability
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T05:03:10Z
sources:
  - id: original
    resource: https://github.com/hatchet-dev/hatchet
  - id: local-copy
    resource: source/source.md
tags: [workflow-orchestration, durable-execution, task-queue, multi-agent-systems, self-hosting]
---

# hatchet-dev/hatchet

Hatchet is a self-hostable orchestration engine for background tasks, AI agents, and durable workflows, using Postgres as the durability layer for runtime and observability. Start with the summary for the big picture, then use the digest and wiki pages to go deeper into the engine, APIs, SDKs, and operations.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the overview, architecture, and key trade-offs.
2. Read [digest](digest.md) (~10 min) for per-component key points with source line references.
3. Work through the wiki pages in order via the table below for full detail.

## Read This Folder

- [summary](summary.md) — technical overview and architecture (~2 min).
- [digest](digest.md) — per-component key points with citations (~10 min).
- [explainer](explainer.md) — plain-language explainer of what Hatchet does.
- [critical_thinking](critical_thinking.md) — critical analysis and trade-offs.
- [questions](questions.md) — retrieval practice questions with answers.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview — self-hostable engine for background tasks, agents, durable workflows |
| [02](wiki/02-pkg.md) | pkg — shared Go libraries: analytics, auth, config, repository, scheduling, workers |
| [03](wiki/03-internal.md) | internal — engine internals: CEL, msgqueue, dispatcher, scheduler, controllers |
| [04](wiki/04-api.md) | api — Echo REST control plane with authn/authz and OpenAPI strict handlers |
| [05](wiki/05-api-contracts.md) | api-contracts — gRPC and OpenAPI source of truth for all API shapes |
| [06](wiki/06-cmd.md) | cmd — runnable binaries: admin, api, cli, engine, lite, loadtest, migrate |
| [07](wiki/07-sql.md) | sql — Postgres durability layer: migrations, v0, v1-core, v1-OLAP schemas |
| [08](wiki/08-sdks.md) | sdks — Go, Python, TypeScript, Ruby worker/client SDKs and durable execution |
| [09](wiki/09-frontend.md) | frontend — React dashboard, docs site, snippet generator, VS Code extension |
| [10](wiki/10-examples.md) | examples — 588-file four-SDK demo tree for workflows, scheduling, agents |
| [11](wiki/11-hack.md) | hack — dev/CI toolbox: maintenance tools, samplers, bootstrapping, codegen |
| [12](wiki/12-github.md) | .github — issue/PR templates, bots, and CI/release workflows |
| [13](wiki/13-claude.md) | .claude — Claude agent skills for TUI views and SDK reference docs |
| [14](wiki/14-cursor.md) | .cursor — Cursor editor rules for comments, logging, docs, Taskfile, e2e |
| [15](wiki/15-server-config.md) | server config — how to add a new server configuration option end-to-end |
| [16](wiki/16-top-level-files.md) | top-level files — style, lint, commit gates, version pins, Taskfile orchestration |

## Original Source

- Upstream: [hatchet-dev/hatchet](https://github.com/hatchet-dev/hatchet)
- Local copy: [source](source/source.md)
