---
type: index
title: 'Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings'
description: 'Index for HyPE (Hypothetical Prompt Embeddings): offline question-question retrieval for RAG, with summary, digest, wiki, and practice materials.'
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-10-17T08:15:50Z'
sources:
  - id: original
    resource: https://arxiv.org/abs/2607.29402
  - id: local-copy
    resource: source/source.md
tags:
  - rag
  - dense-retrieval
  - hypothetical-prompts
  - question-matching
---

# Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings

Hypothetical Prompt Embeddings (HyPE) moves hypothetical-content generation from query time to indexing time, storing embeddings of precomputed questions per chunk so RAG retrieval becomes question-to-question search. Evaluated against Naive RAG and HyDE on six datasets, it reports up to +42pp context precision and +45pp claim recall with no query-time LLM calls. This folder collects the summary, digest, wiki breakdown, and practice materials for the paper.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and headline numbers.
2. Then read [digest](digest.md) (~10 min) for the section-by-section argument in five moves, with verbatim key points per wiki page.
3. Then go deep into the [wiki pages](#wiki) below, test yourself with [questions](questions.md), check the [critical analysis](critical_thinking.md), and skim the [plain-language explainer](explainer.md) and [X post draft](x_post.md) as needed.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — ten-minute section-by-section digest with the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough of the question-answer gap and HyPE.
- [Critical thinking](critical_thinking.md) — claims-versus-evidence analysis and limits.
- [Questions](questions.md) — retrieval-practice questions with answers covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-paper-header-abstract-and-introduction.md) | Paper header, abstract, and introduction: RAG style gap, HyDE query-time cost, HyPE question-question idea, headline gains |
| [02](wiki/02-hype-concept-and-contributions.md) | HyPE concept and contributions: offline hypothetical questions, comparison plan, lexical-conceptual gap |
| [03](wiki/03-hype-framework-illustration.md) | Framework illustration: RAG grounding, Figure 1, index E of question embeddings, equal weighting |
| [04](wiki/04-methodology-indexing-and-retrieval.md) | Methodology: offline indexing cost, two-step online ANN retrieval, Table 1 pipeline framing |
| [05](wiki/05-experiment-setup-datasets-and-metrics.md) | Experiment setup: bge-m3 and Mistral-NeMo, k in {1, 3, 5, 10}, precision and recall definitions |
| [06](wiki/06-retrieval-results-precision-and-recall.md) | Retrieval results: context precision and claim recall across k, Figures 4-5, Table 3 numbers |
| [07](wiki/07-generator-metrics-and-distance-comparison.md) | Generator metrics and distance comparison: Table 4 aggregates, Figure 6 metric invariance, Wilcoxon tests, MS MARCO outlier |
| [08](wiki/08-overall-f1-scores-and-results-table.md) | Overall F1 and results table: Figure 8 F1 bars, Table 5 statistics, drop-in combinable framing |
| [09](wiki/09-discussion-conclusion-and-future-work.md) | Discussion, conclusion, and future work: chunk-size tension, multilingual validation, efficiency outlook |

## Original Source

- arXiv: [Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings](https://arxiv.org/abs/2607.29402)
- Local copy: [source/source.md](source/source.md)
