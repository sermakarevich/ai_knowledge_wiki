---
type: index
title: "Shopping Queries Dataset: A Large-Scale ESCI Benchmark for Improving Product Search"
description: "Index for the Shopping Queries Dataset folder: multilingual ESCI product-search benchmark with 130K queries, 2.6M judgements, and three KDD Cup'22 tasks."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-14T13:03:32Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2206.06588
  - id: local-copy
    resource: source/source.md
tags: [product-search, esci-relevance, multilingual-retrieval, benchmarking]
---

# Shopping Queries Dataset: A Large-Scale ESCI Benchmark for Improving Product Search

This folder distills the Shopping Queries Dataset paper into staged notes and wiki pages. It covers the 130K-query multilingual ESCI collection, the Exact–Substitute–Complement–Irrelevant scheme, and the three KDD Cup'22 ranking and classification tasks. Start with the summary, then go deeper as needed.

## How to work through this

Read [Summary](summary.md) (~2 min) for the TL;DR and key findings, then [Beginner](beginner.md) (~5 min) for plain-words intuition, then [Intermediate](intermediate.md) (~10 min) for mechanisms and evidence, then [Expert](expert.md) (~10 min) for critical appraisal, then the wiki pages below for section-level detail.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [Beginner](beginner.md) — plain-words intro to queries, ESCI marks, and the three tests.
- [Intermediate](intermediate.md) — problem, ESCI design, sampling, tasks, metrics, and evidence.
- [Expert](expert.md) — claims vs. evidence, novelty, weaknesses, and applicability verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01 — Shopping Queries Dataset Overview](wiki/01-shopping-queries-dataset-overview.md) | Dataset scale, ESCI classes, multilingual splits, and hard-query sampling |
| [02 — Annotation Protocol and Judgements](wiki/02-annotation-protocol-and-judgements.md) | Annotation protocol, audit agreement, product fields, splits, tasks, and baseline models |
| [03 — Task 1 Baselines and Results](wiki/03-task-1-baselines-and-results.md) | Ranking and classification baselines, nDCG and F1 results, and conclusion |

## Original Source

- arXiv: [Shopping Queries Dataset: A Large-Scale ESCI Benchmark for Improving Product Search](https://arxiv.org/abs/2206.06588)
- Local copy: [source/source.md](source/source.md)
