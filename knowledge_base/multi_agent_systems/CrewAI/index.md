---
type: index
title: crewAIInc/crewAI — Research Index
description: Orientation and file map for the CrewAI multi-agent framework research (Crews plus Flows, packages, docs, and operations).
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T10:33:57Z
sources:
  - id: original
    resource: https://github.com/crewAIInc/crewAI
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, llm-orchestration, python-framework, event-driven-flows]
---
# crewAIInc/crewAI

CrewAI is an open-source Python framework for production multi-agent workflows, pairing autonomous role-based Crews with deterministic event-driven Flows. This folder distills the repository into a summary, digest, plain-language explainer, critical analysis, retrieval questions, and per-component wiki pages. Start here to find the fastest path to any detail.

## How to work through this

1. Read [summary](summary.md) first (~2 min) for the architecture, pipeline, files, and gotchas.
2. Then read [digest](digest.md) (~10 min) for the six component briefs plus the five-move system view.
3. Then go deep in the wiki pages in order (01 → 06), using [questions](questions.md) to check recall and [explainer](explainer.md) for a non-technical version.

## Read This Folder

- [Summary](summary.md) — technical analysis (v1.15.25): architecture, Crews/Tasks/Flows, LLM integration, pipeline, files, CLI, extensibility, limitations.
- [Digest](digest.md) — six verbatim component briefs plus the system in five moves.
- [Explainer](explainer.md) — plain-language version: what CrewAI is, why it matters, how it works, where to use it, jargon decoder.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, new vs. repackaged, weaknesses, applicability, verdict (trial).
- [Questions](questions.md) — 11 retrieval prompts with answers covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source (post, long version, reply, angle).

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Product promise: Crews vs. Flows positioning, AMP Suite, AI skills, install and JSON-first crew scaffolding |
| [02](wiki/02-lib.md) | The five `lib/` packages: Agent/Crew/Task runtime, Flow DSL, LLM facade, memory/knowledge/RAG, tools, events, A2A/MCP/skills, crewai-core, CLI, tools, files |
| [03](wiki/03-docs.md) | Versioned localized Mintlify corpus: entry pages, AMP REST/OpenAPI contract, concepts, guides/learn, tool catalog, MCP/observability, changelog and snapshots |
| [04](wiki/04-github.md) | Contributor rules, issue/PR templates, security policy, CI gates, PR hygiene, releases, dependency scanning |
| [05](wiki/05-scripts.md) | Standalone runners: PDF-input debugging, docs freeze/migration, Firecrawl-backed Flow tracing demo |
| [06](wiki/06-top-level-files.md) | Monorepo conventions: editorconfig, test env, ignores, pre-commit, pytest bootstrap, docs-translation rules |

## Original Source

- Upstream: <https://github.com/crewAIInc/crewAI>
- Local copy: [source/source.md](source/source.md)
