---
type: index
title: "Eval Driven Development: What it is, how to do it right, and real examples to learn from | DeepEval - The LLM Evaluation Framework"
description: "Folder index for the DeepEval Eval Driven Development guide: evals-first workflow with ~100 goldens and 3-5 metrics, plus agent and RAG examples."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-13T07:56:21Z
sources:
  - id: original
    resource: https://deepeval.com/blog/eval-driven-development
  - id: local-copy
    resource: source/source.md
tags: [eval-driven-development, llm-evaluation, deepeval, ai-agents, rag]
---
# Eval Driven Development: What it is, how to do it right, and real examples to learn from | DeepEval - The LLM Evaluation Framework

This folder distills the DeepEval guide to Eval Driven Development (EDD): define what good looks like first, then build toward it. Start with the summary for the core loop, use the digest for verbatim key points, then go deep in the wiki pages for the agent and RAG code patterns.

## How to work through this

1. Read [summary.md](summary.md) (~2 min) for the TL;DR, main ideas, and recommendations.
2. Read [digest.md](digest.md) (~10 min) for verbatim key points per section and the five-move argument.
3. Work through the [wiki pages](wiki/01-eval-driven-development-overview.md) one by one for full detail with quotes and code, then test yourself with [questions.md](questions.md).

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, findings, and suggestions.
- [Digest](digest.md) — verbatim key points per section plus the argument in five moves.
- [Explainer](explainer.md) — plain-language version: what EDD is, why it matters, how it works, and where to use it.
- [Critical thinking](critical_thinking.md) — strengths, limits, and what to check before trusting the claims.
- [Questions](questions.md) — retrieval practice questions with answers covering every wiki page.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-eval-driven-development-overview.md) | EDD overview: top-down loop, EDD vs TDD, 100-golden rule, metrics as moat, harness dimensions |
| [02](wiki/02-ai-agents-example.md) | Example 1: AI agents — load goldens, instrument per framework, evaluate with TaskCompletionMetric |
| [03](wiki/03-rag-pipelines-example.md) | Example 2: RAG pipelines — score against retrieval_context with relevancy and faithfulness |

## Original Source

- Original article: https://deepeval.com/blog/eval-driven-development
- Local copy: [source/source.md](source/source.md)
