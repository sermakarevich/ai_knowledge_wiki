---
type: Index
title: receptron/graphai
description: Index of the distilled folder for receptron/graphai, a TypeScript dataflow engine that runs agentic workflows as declarative YAML/JSON graphs with validated references, TaskManager scheduling, and provider-uniform LLM agents plus filter middleware.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T10:23:00Z
sources:
  - id: original
    resource: https://github.com/receptron/graphai
  - id: local-copy
    resource: source/source.md
tags: [dataflow-orchestration, ai-agents, llm-tooling, typescript]
---

# receptron/graphai

GraphAI is an asynchronous dataflow engine for building agentic applications as declarative agent-workflow graphs in YAML or JSON. The `GraphAI` class validates references, schedules `StaticNode`/`ComputedNode` work through a `TaskManager` with global plus per-label concurrency, and executes node functions from built-in agent libraries and per-provider LLM agents wrapped in filter middleware.

## How to work through this

1. Read the [summary](summary.md) (about 2 minutes) for the problem, architecture, and findings.
2. Read the [digest](digest.md) (about 10 minutes) for one-sentence takeaways and key points from every wiki page.
3. Open the wiki pages below for the detail on any topic, then test yourself with [questions](questions.md).

## Read This Folder

- [summary](summary.md): short technical overview of the repository
- [digest](digest.md): key points of all wiki pages in one file
- [explainer](explainer.md): plain-language explanation
- [critical_thinking](critical_thinking.md): strengths, weaknesses and open questions
- [questions](questions.md): retrieval practice questions with answers
- [x_post](x_post.md): draft post for X about this source

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Engine idea, Mulmocast use case, distribution, macro components |
| [02](wiki/02-packages.md) | GraphAI runtime, TaskManager, validators, agent/filter bundles, CLI, lite client |
| [03](wiki/03-agents.md) | Built-in agent library: vanilla, data, input, service, sleeper, Node file agents |
| [04](wiki/04-llm-agents.md) | Per-provider LLM agents, shared contract, streaming via filters, tool loops |
| [05](wiki/05-agent-filters.md) | Filter middleware: caching, HTTP offload, validation, streaming, step runner |
| [06](wiki/06-docs.md) | VitePress site, sidebars, guides, generated agent catalog, examples |
| [07](wiki/07-config.md) | Shared ESLint and TypeScript base configurations |
| [08](wiki/08-src.md) | Doc-generation scripts: markdown template expansion, agent-doc generation |
| [09](wiki/09-plans.md) | Planning notes: publish flow, per-label concurrency, docs 404, LLM input schema |
| [10](wiki/10-top-level-files.md) | Ignore rules, formatter, GraphAI API doc, setup and contribution rules |
| [11](wiki/11-github.md) | GitHub Actions: Update Build regeneration, Node.js CI matrix |
| [12](wiki/12-memo.md) | Static-node value/update flow at init and loop time |

## Original Source

- Repository: [https://github.com/receptron/graphai](https://github.com/receptron/graphai)
- Local copy: [source/source.md](source/source.md)
