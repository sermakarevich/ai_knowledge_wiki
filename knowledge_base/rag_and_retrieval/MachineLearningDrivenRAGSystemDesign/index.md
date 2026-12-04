---
type: index
title: Machine Learning-Driven RAG System Design
description: Folder index for the Machine Learning-Driven RAG System Design research folder: summary, beginner, intermediate, expert, X post, and wiki pages.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:35:30Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.36150
  - id: local-copy
    resource: source/source.md
tags: [rag, surrogate-modeling, hyperparameter-optimization, chemistry-qa]
---

# Machine Learning-Driven RAG System Design

This folder distills the paper that reframes RAG configuration tuning as a supervised prediction problem over 648 configurations per chemistry domain. Surrogate models reach R2 >= 0.84 in-domain, transfer selectively across domains, and guide optimization over 61,152 candidates in seconds instead of days. Start with the summary, go deeper by level, then use the wiki pages for component detail.

## How to work through this

1. Read [summary](summary.md) first (~2 min) for the TL;DR, problem, ideas, findings, and future directions.
2. Read [beginner](beginner.md) next (~5 min) for the plain-language version: two-part QA system, 648 setups, prediction model, and transfer.
3. Read [intermediate](intermediate.md) next (~10 min) for the pipeline, experimental grid, surrogate training, transfer, and how to apply it.
4. Read [expert](expert.md) next (~10 min) for claims vs. evidence, novelty, weaknesses, applicability, and verdict (trial).
5. Dive into the [wiki pages](#wiki) as needed for figures, tables, implementation, metrics, optimization results, and checklist.

## Read This Folder

- [summary](summary.md) — human-readable and technical TL;DR, problem and motivation, main ideas, key findings, future directions.
- [beginner](beginner.md) — plain-language explainer: what the system is, why it matters, how it works in steps, where to use it, key terms.
- [intermediate](intermediate.md) — problem, main ideas, pipeline and grid, evidence and results, how to apply it, limitations.
- [expert](expert.md) — claims vs. evidence, genuinely new vs. repackaged, weaknesses and blind spots, applicability, verdict (trial).
- [x_post](x_post.md) — the draft post for X about this source, with long version, reply, and angle notes.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-machine-learning-driven-rag-system-design.md) | Paper identity and abstract: title, authors, arXiv ID, surrogate-as-prediction core claim |
| [02](wiki/02-hyperparameter-tuning-in-rag-systems.md) | Related work: heuristics to automated search, 648-config experimental setup |
| [03](wiki/03-chemistry-benchmark-and-corpus-features.md) | Chemistry benchmark: 3 domains, 150 QAs, 648-config space, metrics, corpus features |
| [04](wiki/04-rag-configuration-space-analysis.md) | Figure 2: corpus comparison, interaction networks, cross-domain transfer, Optuna optimization |
| [05](wiki/05-discussion-limited-return-components.md) | Discussion: limited-return components, transferable patterns, two-stage recipe |
| [06](wiki/06-references.md) | References: bibliography refs [7]–[54], tuning frameworks, benchmarks, infrastructure |
| [07](wiki/07-rag-system-implementation.md) | Implementation: ingestion, JinaEmbV3 + Meilisearch + OpenCLIP indexing, hybrid fusion, reranking, grounded generation |
| [08](wiki/08-hardware-requirements-and-setup.md) | Hardware requirements Table 5: 24 GB VRAM, 32 GB RAM, 8 cores, 100 GB SSD |
| [09](wiki/09-corpus-feature-definitions.md) | Corpus features: term/chemical/formula densities, embedding geometry, metrics, 80/20 ML pipeline |
| [10](wiki/10-surrogate-model-performance.md) | Surrogate performance: LOPO stress tests, augmented transfer, Qwen-3-8B extension |
| [11](wiki/11-in-domain-optimization-results.md) | In-domain optimization Tables 13–15: deltas vs baseline, 100% win rate vs random search |
| [12](wiki/12-optimization-results-extended.md) | Extended results Table 16: multi-domain surrogate, transfer tables, fixed-answer examples |
| [13](wiki/13-neurips-checklist-claims.md) | NeurIPS checklist items 1–7: claims, limitations, reproducibility, code/data, error bars |
| [14](wiki/14-neurips-checklist-assumptions.md) | Checklist assumptions, compute resources, ethics, licenses, new assets, LLM use |

## Original Source

- Upstream: https://arxiv.org/abs/2611.36150
- Local copy: [source/source.md](source/source.md)
