---
type: folder-index
title: "WildGraphBench: Benchmarking GraphRAG with Wild-Source Corpora"
description: "Index to the WildGraphBench distillation: wild-source GraphRAG benchmark with 1,197 questions across single-fact, multi-fact, and summary tasks."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T16:04:01Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2602.02053
  - id: local-copy
    resource: source/source.md
tags: [graphrag, benchmarking, retrieval-augmented-generation, evaluation]
---

# WildGraphBench: Benchmarking GraphRAG with Wild-Source Corpora

WildGraphBench tests GraphRAG systems against long, noisy, heterogeneous web sources instead of short curated passages, using Wikipedia external references as the retrieval corpus and citation-linked statements as ground truth. Its 1,197 questions span single-fact lookup, multi-fact aggregation, and section-level summarization, revealing that graph methods help combine scattered evidence but flat retrieval still wins on broad summarization. Use this folder to go from the two-minute overview to the ten-minute digest to the deep wiki pages.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, findings, and future directions.
2. Then read [digest](digest.md) (~10 min) for the section-by-section distillation plus the argument in five moves.
3. Then go deep in the [wiki pages](#wiki) below, practice with [questions](questions.md), check the [critical analysis](critical_thinking.md), the [plain-language explainer](explainer.md), and the [draft X post](x_post.md).

## Read This Folder

- [Summary](summary.md) — TL;DR and key findings in ~2 minutes.
- [Digest](digest.md) — section-by-section distillation in ~10 minutes.
- [Explainer](explainer.md) — the topic in plain language.
- [Critical thinking](critical_thinking.md) — critical analysis of the paper's claims.
- [Questions](questions.md) — retrieval-practice questions with answers.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-overview-and-motivation.md) | Motivation and overview: wild-source gap, 12-topic design, three question tiers, and the headline graph-vs-flat split |
| [02](wiki/02-benchmark-instances-and-question-types.md) | Benchmark instances and question types: Figure 2 Trump examples, RAG/GraphRAG related work, and three-phase construction |
| [03](wiki/03-construction-and-evaluation.md) | Construction and evaluation: multi-fact and summary question rules, statement-grounded metrics, and Table 2 overall results |
| [04](wiki/04-experiments-and-graph-analysis.md) | Experiments and graph analysis: LightRAG graph statistics, human upper bound, top-k ablation, and conclusions |
| [05](wiki/05-human-performance-ablation-and-conclusion.md) | References, dataset statistics, and per-domain results for Culture through Human Activities (Tables 5–10) |
| [06](wiki/06-per-domain-results-and-appendix.md) | Per-domain results and appendix: Tables 11–17 plus single-fact and multi-fact generation prompts (Figures 6–7) |
| [07](wiki/07-back-matter-and-project-links.md) | Back matter and project links: summary-generation and filtering prompt templates (Figures 8–11) |

## Original Source

- arXiv: [WildGraphBench: Benchmarking GraphRAG with Wild-Source Corpora](https://arxiv.org/abs/2602.02053)
- Local copy: [source/source.md](source/source.md)
