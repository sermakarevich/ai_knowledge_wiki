---
type: index
title: How we built our multi-agent research system \ Anthropic
description: Folder index for Anthropic's multi-agent Research system — orchestrator-worker architecture, prompt engineering and evaluation, and production reliability.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T09:46:47Z
sources:
  - id: original
    resource: https://www.anthropic.com/engineering/multi-agent-research-system
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, research-agents, prompt-engineering, production-reliability]
---

# How we built our multi-agent research system \ Anthropic

Anthropic's Research feature uses a lead agent that plans and spawns parallel subagents to compress vast corpora into cited answers. This folder distills how that orchestrator-worker system works, how prompts and outcome-based evals tame coordination failures, and what it takes to run stateful agents reliably in production. Start with the summary, then go deeper as needed.

## How to work through this

- Start with [Summary](summary.md) (~2 min) for the TL;DR, problem, main ideas, and key findings.
- Read [Digest](digest.md) (~10 min) for the verbatim per-page sentences, key points, and the argument in five moves.
- Go deep in the wiki pages in order (01 → 03) for full detail, then use [Explainer](explainer.md) for plain language, [Critical thinking](critical_thinking.md) for claims vs. evidence, [Questions](questions.md) for retrieval practice, and [X post](x_post.md) for the draft shareable post.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — verbatim per-page sentences and key points plus the argument in five moves.
- [Explainer](explainer.md) — plain-language retelling: newsroom analogy, workflow, when to use it, jargon decoder.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, genuinely new vs. repackaged, weaknesses, applicability, verdict.
- [Questions](questions.md) — retrieval-practice questions with answers covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source, with long version, reply, and angle notes.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-how-we-built-our-multi-agent-research-system.md) | Orchestrator-worker architecture, parallel compression, +90.2% vs single agent, token costs and task fit |
| [02](wiki/02-prompt-engineering-and-evaluations-for-research.md) | Delegation heuristics, effort scaling and parallel tool use, outcome-based evaluation with LLM-as-judge |
| [03](wiki/03-production-reliability-and-engineering-challenge.md) | Durable execution, tracing and privacy-preserving observability, rainbow deployments, sync-execution bottleneck |

## Original Source

- Original article: [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)
- Local copy: [source/source.md](source/source.md)
