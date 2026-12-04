---
type: index
title: Production-ready agents with the OpenAI Agents SDK + Temporal | Temporal
description: Folder index for the Temporal announcement on durable OpenAI Agents SDK execution: summary, digest, explainer, critical thinking, questions, X post, and wiki pages.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T12:20:12Z
sources:
  - id: original
    resource: https://temporal.io/blog/announcing-openai-agents-sdk-integration
  - id: local-copy
    resource: source/source.md
tags: [openai-agents-sdk, temporal, durable-execution, multi-agent-systems]
---

# Production-ready agents with the OpenAI Agents SDK + Temporal | Temporal

This folder distills the Temporal announcement of its joint integration with OpenAI, which runs OpenAI Agents SDK agents inside Temporal Workflows so every agent invocation executes as an Activity. Start with the summary for the announcement in two minutes, use the digest for verbatim key points in ten, then dive into the two wiki pages for the SDK primitives and the durable-scale mechanism.

## How to work through this

1. Read [summary](summary.md) first (~2 min) for the technical overview: problem, integration mechanism, and examples.
2. Read [digest](digest.md) next (~10 min) for verbatim key points per wiki page, in wiki order, plus the argument in five moves.
3. Dive into the [wiki pages](#wiki) as needed, then check [critical thinking](critical_thinking.md), [questions](questions.md), and the [X post draft](x_post.md).

## Read This Folder

- [summary](summary.md) — technical TL;DR: durable execution for Agents SDK agents, Workflow plus Activity separation, Runner integration, and examples.
- [digest](digest.md) — per-wiki-page key points in wiki order, plus the argument in five moves.
- [explainer](explainer.md) — plain-language explainer: what the integration is, why it matters, how it works, where to use it.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict (trial).
- [questions](questions.md) — retrieval practice: one question per wiki page plus an evaluation question.
- [x_post](x_post.md) — the draft post for X about this source, with long version and angle notes.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-production-ready-openai-agents-sdk-temporal.md) | Announcement, Agents SDK primitives (agents, handoffs, guardrails, sessions), Temporal primitives (workflows, activities, updates, queries) |
| [02](wiki/02-durable-scalable-agents.md) | Workflow plus Activity integration via Runner subclass, haiku and deep-research demos, horizontal scale, getting started |

## Original Source

- Upstream: https://temporal.io/blog/announcing-openai-agents-sdk-integration
- Local copy: [source/source.md](source/source.md)
