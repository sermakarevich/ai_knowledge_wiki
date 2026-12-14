---
type: index
title: 'Query2doc: Query Expansion with Large Language Models'
description: Folder guide to query2doc few-shot pseudo-document query expansion for sparse and dense retrieval with BM25 and DPR/SimLM/E5 results.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-14T12:11:07Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2303.07678
  - id: local-copy
    resource: source/source.md
tags: [query-expansion, sparse-retrieval, dense-retrieval, llm-prompting]
---

# **Query2doc: Query Expansion with Large Language Models**

This folder distills Wang et al. (arXiv:2303.07678) on expanding queries with LLM-generated pseudo-documents. The core result: few-shot prompting plus query-dominant concatenation lifts BM25 by 3-15 points with no fine-tuning and gives smaller consistent gains for DPR, SimLM, and E5, at the cost of LLM latency and occasional factual errors.

## How to work through this

- summary (~2 min): start here for the TL;DR, problem, and key numbers.
- beginner (~5 min): plain-language walkthrough of writing a passage before search.
- intermediate (~10 min): problem, ideas, sparse and dense concatenation, evidence, and how to apply it.
- expert (~10 min): claims vs. evidence, new vs. repackaged, weaknesses, and applicability.
- wiki pages: chunk-level notes in order for method and main results, analysis, and implementation plus appendices.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and limitations.
- [Beginner](beginner.md) — plain-steps explanation of query expansion with generated passages.
- [Intermediate](intermediate.md) — lexical gap, few-shot generation, sparse and dense joins, and evidence.
- [Expert](expert.md) — claims vs. evidence, novelty, blind spots, and verdict.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-query2doc-overview.md) | Abstract through Section 4 opening; few-shot generation, sparse and dense concatenation, PRF comparison, setup, Tables 1-2 main and zero-shot results |
| [02](wiki/02-experimental-results-and-analysis.md) | Table 3 model-scale results, Figure 2 data-scale analysis, Table 4 concatenation ablation, Table 5 cases, related work, conclusion, Table 6 latency |
| [03](wiki/03-implementation-details-and-appendix.md) | Table 7 dense hyperparameters, prompting setup and API budget, GPT-4 clarification fix, iterative self-rewrite, variance, prompts and generation examples |

## Original Source

- arXiv: [**Query2doc: Query Expansion with Large Language Models**](https://arxiv.org/abs/2303.07678)
- Local copy: [source/source.md](source/source.md)
