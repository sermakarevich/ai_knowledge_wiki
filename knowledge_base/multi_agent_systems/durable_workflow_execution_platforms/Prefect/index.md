---
type: index
title: PrefectHQ/prefect — Folder Index
description: Index for the Prefect workflow-orchestration research folder: summary, digest, wiki pages, and analysis files.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T05:46:00Z
sources:
  - id: original
    resource: https://github.com/PrefectHQ/prefect
  - id: local-copy
    resource: source/source.md
tags: [workflow-orchestration, data-pipelines, python, deployments]
---

# PrefectHQ/prefect

Prefect is a Python workflow-orchestration framework that turns `@flow`/`@task`-decorated scripts into scheduled, retried, observable production pipelines. This folder holds a layered analysis: a fast summary, a verbatim digest of 20 wiki pages, plus explainer, critical analysis, retrieval questions, and a draft X post.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the technical overview, architecture, lifecycle, and verdict.
2. Read [digest](digest.md) (~10 min) for the per-component key points with source line citations.
3. Go deep into the [wiki pages](#wiki) below for one component at a time, then use [questions](questions.md) for retrieval practice and [critical_thinking](critical_thinking.md) for claims-vs-evidence analysis.

## Read This Folder

- [summary](summary.md) — Technical analysis: overview, architecture, flow abstraction, lifecycle, key files, CLI, extensibility, limitations, comparisons.
- [digest](digest.md) — Per-component digest with one-sentence summaries and verbatim key points for all 20 wiki pages.
- [explainer](explainer.md) — Plain-language explainer: what Prefect is, why it matters, how it works, where to use it, jargon decoder.
- [critical_thinking](critical_thinking.md) — Critical analysis: claims vs. evidence, new vs. repackaged, weaknesses, applicability, verdict.
- [questions](questions.md) — 20 retrieval questions with answers, one per wiki page.
- [x_post](x_post.md) — The draft post for X about this source, with long version, reply, and angle notes.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview: `@flow`/`@task` scripts to scheduled, observable production workflows |
| [02](wiki/02-src.md) | `src/`: Flow/Task/state/engine/client/server runtime plus integrations |
| [03](wiki/03-client.md) | `client/`: `prefect-client` stripped-subset build and CLI stub |
| [04](wiki/04-schemas.md) | `schemas/`: `prefect.yaml` deployment and settings JSON-Schema contracts |
| [05](wiki/05-examples.md) | `examples/`: ETL, assets, concurrency, approvals, and AI-agent patterns |
| [06](wiki/06-docs.md) | `docs/`: Mintlify site, generated-vs-authored split, tested examples |
| [07](wiki/07-tests.md) | `tests/`: pytest harness, fixtures, determinism, database isolation |
| [08](wiki/08-integration-tests.md) | `integration-tests/`: live-server end-to-end orchestration tests |
| [09](wiki/09-ui-v2.md) | `ui-v2/`: React + TypeScript rewrite of the Prefect web UI |
| [10](wiki/10-ui.md) | `ui/`: legacy Vue 3 server frontend, routing, and API access |
| [11](wiki/11-scripts.md) | `scripts/`: release, docs-generation, CI-guard, and dev helpers |
| [12](wiki/12-benches.md) | `benches/`: flow/task, import, CLI, and query benchmark harnesses |
| [13](wiki/13-load-testing.md) | `load_testing/`: manual server-performance and Postgres telemetry harness |
| [14](wiki/14-plans.md) | `plans/`: design docs for dbt, SDKs, CLI, Runner, and BuildKit futures |
| [15](wiki/15-formal.md) | `formal/`: TLA+ safety model of deployment-concurrency leases |
| [16](wiki/16-github.md) | `.github/`: governance, issue/PR automation, CI/CD and publishing |
| [17](wiki/17-claude.md) | `.claude/`: slash command, session hook, and four agent skills |
| [18](wiki/18-tools.md) | `tools/`: build-time version and analytics metadata generation |
| [19](wiki/19-assets.md) | `assets/`: block/worker logo mapping and image validation |
| [20](wiki/20-top-level-files.md) | Top-level files: build, packaging, lint, and security contracts |

## Original Source

- Upstream repository: [PrefectHQ/prefect](https://github.com/PrefectHQ/prefect)
- Local copy: [source](source/source.md)
