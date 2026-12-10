---
type: index
title: langchain-ai/langgraphjs
description: Stateful agent orchestration in TypeScript — StateGraph, Pregel runtime, checkpoints, and deploy tooling
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T10:17:20Z
sources:
  - id: original
    resource: https://github.com/langchain-ai/langgraphjs
  - id: local-copy
    resource: source/source.md
tags: [langgraph, agents, orchestration, checkpointing]
---
# langchain-ai/langgraphjs

LangGraph.js is a low-level TypeScript framework for building controllable, stateful, long-running agents as checkpointed graphs. This folder distills the repo into a fast summary, a verbatim digest, and eleven wiki pages covering runtime, docs, examples, tooling, and automation.

Start with the summary for the big picture, then use the digest and wiki pages for evidence-backed detail.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the technical overview, architecture, and pipeline.
2. Read [digest](digest.md) (~10 min) for verbatim key points per wiki page plus the five-move synthesis.
3. Deep-dive into the [wiki pages](wiki/01-overview.md) as needed, then test yourself with [questions](questions.md) and read the [critical analysis](critical_thinking.md) and [plain-language explainer](explainer.md).

## Read This Folder

- [summary](summary.md) — technical overview, architecture, pipeline, files, dependencies, CLI.
- [digest](digest.md) — verbatim key points per wiki page plus the system in five moves.
- [explainer](explainer.md) — plain-language introduction to LangGraph.js concepts.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, strengths, limits, and open questions.
- [questions](questions.md) — retrieval-practice questions with answers covering every wiki page.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-overview.md) | Overview — positioning, install, durable execution, memory, repo layout |
| [02](wiki/02-libs.md) | Libs — graph runtime, checkpoints, stores, prebuilt/supervisor/swarm, SDK/API/CLI |
| [03](wiki/03-docs.md) | Docs — MkDocs build, notebooks, redirects, agent guides, publishing |
| [04](wiki/04-examples.md) | Examples — notebooks, how-tos, SQL agent, streaming, UI frontends |
| [05](wiki/05-internal.md) | Internal — bench suite and Docker export-compatibility matrix |
| [06](wiki/06-top-level-files.md) | Top-level files — pnpm/turbo/TS/lint/supply-chain monorepo config |
| [07](wiki/07-scripts.md) | Scripts — notebook runner and Deno/npm dep-sync validator |
| [08](wiki/08-github.md) | GitHub — issue intake, CI, Dependabot, release and test workflows |
| [09](wiki/09-changeset.md) | Changeset — changesets versioning and publishing config |
| [10](wiki/10-devcontainer.md) | Devcontainer — Node.js/TypeScript dev-container image |
| [11](wiki/11-yarn.md) | Yarn — TypeDoc renderer patch for API docs |

## Original Source

- Upstream: [langchain-ai/langgraphjs](https://github.com/langchain-ai/langgraphjs)
- Local copy: [source/source.md](source/source.md)
