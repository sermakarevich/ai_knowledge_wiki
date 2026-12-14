---
type: index
title: Semantics-aware Dataset Discovery from Data Lakes with Contextualized Column-based Representation Learning
description: Folder index for the Starmie paper on unsupervised, contextualized column embeddings for table union search in data lakes.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-14T13:04:25Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2210.01922
  - id: local-copy
    resource: source/source.md
tags:
  - data-lakes
  - table-union-search
  - contrastive-learning
  - contextualized-embeddings
---

# Semantics-aware Dataset Discovery from Data Lakes with Contextualized Column-based Representation Learning

Starmie learns unsupervised, context-aware column embeddings from pre-trained language models to find unionable tables in large data lakes. It pairs table-level contrastive pre-training with thresholded bipartite matching and HNSW-indexed filter-and-verification search. This folder distills the paper from a 2-minute summary to full expert analysis and page-by-page wiki notes.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR and key findings, then read [beginner](beginner.md) (~5 min) for plain-words intuition. Continue with [intermediate](intermediate.md) (~10 min) for methods and evidence, then [expert](expert.md) (~10 min) for claims-vs-evidence and weaknesses. Finish with the wiki pages in order for section-by-section detail.

## Read This Folder

- [Summary](summary.md) — human-readable and technical TL;DR, problem, ideas, findings, and future directions.
- [Beginner](beginner.md) — plain-words explanation of tables, unionability, Starmie, and takeaways with jargon decoder.
- [Intermediate](intermediate.md) — problem setup, five main ideas, offline/online workflow, benchmark evidence, and how to apply it.
- [Expert](expert.md) — claims vs. evidence, novelty, blind spots, applicability, and trial verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-starmie-overview-and-introduction.md) | Starmie overview, table union search definition, prior work, and claimed contributions |
| [02](wiki/02-motivation-example-and-challenges.md) | Travel-expense vs. bird-observation example and two challenges for column semantics and table context |
| [03](wiki/03-contrastive-learning-and-multi-column-encoder.md) | SimCLR contrastive loss, multi-column Transformer, augmentation operators, and TF-IDF preprocessing |
| [04](wiki/04-table-unionability-and-query-processing.md) | Thresholded bipartite matching score and filter-and-verification search with LSH/HNSW and LB/UB pruning |
| [05](wiki/05-experiment-setup-benchmarks-and-metrics.md) | Benchmarks, MAP/P/R metrics, baselines, sampling and augmentation settings, and main effectiveness results |
| [06](wiki/06-effectiveness-results-and-analysis.md) | Negative-class ablations, Table 5 design-choice trade-offs, preprocessing cost, and verification pruning gains |
| [07](wiki/07-efficiency-scalability-and-indexing.md) | SANTOS Large and 50M-table WDC scalability, memory overhead, and ML rating-prediction case study |
| [08](wiki/08-case-studies-and-generalization.md) | Unsupervised column clustering, related work on discovery and table representation, and conclusion |
| [09](wiki/09-references.md) | References 36–59 and appendix ablations on augmentation, sampling, effectiveness, and efficiency |
| [10](wiki/10-appendix-scalability-details.md) | Scalability details: HNSW vs. LSH vs. Pruning vs. Linear as k grows to 60 |
| [11](wiki/11-appendix-effectiveness-figures.md) | Appendix Figures 14–16 bins and captions for TUS Small, TUS Large, and WDC scalability |
| [12](wiki/12-appendix-preprocessing-and-augmentation.md) | Finer-grained discovered clusters, Table 10 purity, and full Table 11 ML results with de-duplicated left-join |

## Original Source

- arXiv: [Semantics-aware Dataset Discovery from Data Lakes with Contextualized Column-based Representation Learning](https://arxiv.org/abs/2210.01922)
- Local copy: [source/source.md](source/source.md)
