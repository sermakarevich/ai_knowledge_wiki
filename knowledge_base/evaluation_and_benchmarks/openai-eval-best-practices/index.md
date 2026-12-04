---
type: index
title: Evaluation best practices | OpenAI API
description: Folder index for OpenAI's eval-driven development guide — structured evals, workflow, architecture placement, judges, and edge cases.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-13T07:38:15Z
sources:
  - id: original
    resource: https://platform.openai.com/docs/guides/evaluation-best-practices
  - id: local-copy
    resource: source/source.md
tags: [evals, llm-evaluation, eval-driven-development, ai-agents]
---

# Evaluation best practices | OpenAI API

This folder distills OpenAI's practical guide to eval-driven development for nondeterministic LLM applications. It covers the eval loop (objective, dataset, metrics, compare, continuous evaluation), where to place evals across single-turn, workflow, single-agent, and multi-agent architectures, and how to combine metric, human, and LLM judges.

## How to work through this

- Start with [summary](summary.md) (~2 min) for the TL;DR and main ideas.
- Then read [digest](digest.md) (~10 min) for verbatim key points chunk by chunk plus the argument in five moves.
- Then go deep in the [wiki pages](#wiki-table) for full detail, use [explainer](explainer.md) for plain-language background, [critical_thinking](critical_thinking.md) for claims vs. evidence, and [questions](questions.md) for retrieval practice.

## Read This Folder

- [summary](summary.md) — human-readable TL;DR, problem, main ideas, findings, and suggestions.
- [digest](digest.md) — verbatim key lines per chunk plus the argument in five moves.
- [explainer](explainer.md) — plain-language guide: what evals are, why they matter, and how the loop works.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, new vs. repackaged, blind spots, applicability, and verdict.
- [questions](questions.md) — retrieval-practice questions with answers covering every wiki page.

## Wiki table

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-search-the-api-docs.md) | API-docs search/nav boilerplate captured in the fetch (titles, suggested links); no eval substance. |
| [02](wiki/02-community.md) | Intro, what-are-evals, five-part eval workflow with transcript-summarization and docs-Q&A targets, and single-turn/workflow architectures. |
| [03](wiki/03-single-agent-architectures.md) | Single-agent tool-selection and data-precision evals, multi-agent handoffs, metric/human/LLM-judge evaluators, edge cases, and using evals to improve. |

## Original Source

- Upstream: [Evaluation best practices | OpenAI API](https://platform.openai.com/docs/guides/evaluation-best-practices)
- Local copy: [source/source.md](source/source.md)
