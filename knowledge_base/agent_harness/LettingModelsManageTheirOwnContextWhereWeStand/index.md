---
type: Index
title: 'Letting Models Manage Their Own Context: Where We Stand'
description: Index of the distilled folder for the NVIDIA technical report "Letting Models Manage Their Own Context: Where We Stand" (arXiv 2611.34147), comparing harness-driven vs model-driven context compaction.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:40:13Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2611.34147
  - id: local-copy
    resource: source/source.md
tags: [context-management, ai-agents, kv-cache, benchmark-evaluation]
---

# Letting Models Manage Their Own Context: Where We Stand

This folder distills the NVIDIA technical report on letting agents manage their own context via NOOA's context API instead of fixed harness rules. Model-driven compaction wins most clearly on document research at tight budgets, timing guidance proves load-bearing, and suffix KV-cache reuse trims serving cost.

## How to work through this

1. Read the [summary](summary.md) (about 2 minutes) for the problem, ideas, and headline findings.
2. Read the [beginner](beginner.md) (about 5 minutes) for a plain-language walkthrough of both methods.
3. Read the [intermediate](intermediate.md) (about 10 minutes) for the API, experimental lens, and how to apply it.
4. Read the [expert](expert.md) (about 10 minutes) for claims vs evidence, novelty, and weaknesses.
5. Open the wiki pages below for figure-level detail on any topic.

## Read This Folder

- [summary](summary.md): short overview of the report
- [beginner](beginner.md): plain-language explanation
- [intermediate](intermediate.md): problem, mechanism, evidence, and application guidance
- [expert](expert.md): critical analysis of claims, novelty, weaknesses, and verdict
- [x_post](x_post.md): draft post for X about this source

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-technical-report-letting-models-manage-their-own-context.md) | Report header, abstract, intro, harness-driven vs model-driven, NOOA collapse API, experimental setup |
| [02](wiki/02-score-vs-context-budget-officeqa-mlebench.md) | Score vs context budget on OfficeQA Pro v2 and MLE-bench Lite, API adoption and behavior differences |
| [03](wiki/03-compression-factor-and-compaction-behavior.md) | Compression factor, re-retrieval, first-warning behavior, context anxiety and timing ablation, Kimi token savings |
| [04](wiki/04-task-score-vs-token-usage.md) | Score vs token usage frontiers, why compaction forces recomputation, prefill/reward fragment |
| [05](wiki/05-suffix-kv-reuse-prefill-savings.md) | Suffix KV-cache reuse setup, prefill savings, why OfficeQA Pro saves most, limits |
| [06](wiki/06-references-appendix.md) | Trailing references/appendix fragment (no usable content) |

## Original Source

- Paper: [https://arxiv.org/pdf/2611.34147](https://arxiv.org/pdf/2611.34147)
- Local copy: [source/source.md](source/source.md)
