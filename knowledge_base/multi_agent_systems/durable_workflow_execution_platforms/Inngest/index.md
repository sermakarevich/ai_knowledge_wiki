---
type: index
title: "inngest/inngest — folder index"
description: "Index to the summary, digest, explainer, analysis, questions, draft post, and 15 wiki pages for inngest/inngest."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T05:07:53Z
sources:
  - id: original
    resource: https://github.com/inngest/inngest
  - id: local-copy
    resource: source/source.md
tags: [durable-execution, event-driven, background-jobs, self-hosted]
---

# inngest/inngest

Inngest is a durable-functions platform: events in over HTTP, retryable step functions out, with queue, state, and scheduling handled by the server. This folder distills the `inngest/inngest` Go server, CLI, protobuf contracts, and UIs into a summary, digest, 15 wiki pages, and retrieval aids. Start with the summary, then the digest, then the wiki pages for depth.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the architecture, pipeline, CLI, and limits in one pass.
2. Read [digest](digest.md) (~10 min) for verbatim key points per component, then the five-move synthesis at the end.
3. Dive into the [wiki pages](#wiki) below for file:line-grounded detail, then test yourself with [questions](questions.md) and the [critical analysis](critical_thinking.md).

## Read This Folder

- [summary](summary.md) — technical analysis: architecture, durable-function model, pipeline, key files, CLI, limits.
- [digest](digest.md) — verbatim key points per wiki page plus the system in five moves.
- [explainer](explainer.md) — plain-language explainer: what Inngest is, why it matters, how it works.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, what is new vs. repackaged, limits and verdict.
- [questions](questions.md) — 16 retrieval questions (Q1–Q15 per wiki page, Q16 synthesis) with answers.
- [x_post](x_post.md) — the draft post for X about this source (post, long version, reply, angle).

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview — durable-functions model, workflow, triggers, SDKs, system topology |
| [02](wiki/02-devcontainer.md) | .devcontainer — reproducible VS Code Go container, Dockerfile and settings |
| [03](wiki/03-github.md) | .github — issue/PR templates, Copilot instructions, 21 CI/E2E/release workflows |
| [04](wiki/04-cmd.md) | cmd — CLI/server entrypoints: dev, start, api, auth, debug, conformance, doctor |
| [05](wiki/05-docs.md) | docs — contributor guides, dev-server architecture, retention, SDK spec, API docs site |
| [06](wiki/06-internal.md) | internal — embedded docs filesystem via internal/embeddocs |
| [07](wiki/07-npm.md) | npm — inngest-cli distribution, postinstall download, platform/arch mapping |
| [08](wiki/08-pkg.md) | pkg — event ingest API, execution engine, queue/state, connect gateway, shared types |
| [09](wiki/09-proto.md) | proto — protobuf/gRPC contracts: API v2, connect, queue, state, constraints, debug |
| [10](wiki/10-scripts.md) | scripts — plan checker, release wrappers, model-price refresh, health gate |
| [11](wiki/11-tests.md) | tests — integration/E2E layer: dev-server harness, API v2, auth, batch suites |
| [12](wiki/12-tools.md) | tools — convert-openapi, model-prices, include codegen, release-notes, schema-dump |
| [13](wiki/13-ui.md) | ui — pnpm/Turborepo frontends: dashboard, dev-server UI, support, shared components |
| [14](wiki/14-vendor.md) | vendor — checked-in Go module dependencies, reference only |
| [15](wiki/15-top-level-files.md) | Top-level files — build, lint, release, codegen, and contribution contracts |

## Original Source

- Upstream: [https://github.com/inngest/inngest](https://github.com/inngest/inngest)
- Local copy: [source/source.md](source/source.md)
