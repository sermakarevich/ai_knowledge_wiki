---
type: index
title: A Declarative Language for Building And Orchestrating LLM-Powered Agent Workflows
description: Folder index for the PayPal declarative agent-workflow DSL paper — summary, digest, wiki pages, and analysis.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T11:23:30Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2512.19769
  - id: local-copy
    resource: source/source.md
tags:
  - declarative-workflows
  - llm-agents
  - orchestration
  - enterprise-ai
---

# A Declarative Language for Building And Orchestrating LLM-Powered Agent Workflows

This folder distills the paper's declarative pipeline DSL and execution engine for production LLM agents, validated on PayPal e-commerce workflows. It separates agent workflow specification from implementation so the same definition runs across languages and environments. Use this index to navigate from the quick summary to the full digest and detailed wiki pages.

## How to work through this

Start with the summary (~2 min) for the problem, ideas, and results, then read the digest (~10 min) for the full argument in five moves with verbatim key points. Then go deep into the wiki pages in order for sections, Listings, equations, and evaluation details.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [Digest](digest.md) — section-by-section key points plus the argument in five moves.
- [Explainer](explainer.md) — plain-language version: recipe card plus kitchen analogy.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, what's new, weaknesses, verdict.
- [Questions](questions.md) — retrieval practice with one question per wiki page or more.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-declarative-language-overview.md) | Declarative DSL overview, problem statement, contributions, DAG model |
| [02](wiki/02-imperative-limits-and-related-work.md) | Imperative limits, related work, comparison table |
| [03](wiki/03-architecture-executor-and-responses.md) | Architecture, executor, custom functions, responses, grammar |
| [04](wiki/04-dsl-data-manipulation-and-interpolation.md) | Interpolation, branching, serialization, tool orchestration, validation, optimizations, semantics |
| [05](wiki/05-implementation-memory-and-coordination.md) | Multi-agent coordination, memory, decision making, safety, performance, evaluation |
| [06](wiki/06-evaluation-configuration-as-code.md) | Configuration-as-code, trade-offs, limitations, future directions, conclusion |

## Original Source

- [arXiv:2512.19769](https://arxiv.org/abs/2512.19769)
- [Local copy](source/source.md)
