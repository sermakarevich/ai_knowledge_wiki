---
type: index
title: 'SPLADE v2: Sparse Lexical and Expansion Model for Information Retrieval'
description: Folder guide to SPLADE v2 on max-pooling sparse expansion, document-only encoding, and distillation with harder negatives for efficient first-stage retrieval.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-14T12:10:30Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2109.10086
  - id: local-copy
    resource: source/source.md
tags: [sparse-retrieval, query-expansion, distillation, efficiency]
---

# **SPLADE v2: Sparse Lexical and Expansion Model for** **Information Retrieval**

This folder distills arXiv:2109.10086 on improving learned sparse retrieval with inverted-index efficiency. The core result: max pooling over MLM logits plus document-only encoding and cross-encoder distillation with harder negatives lifts MS MARCO and TREC DL 2019 accuracy and leads zero-shot BEIR while keeping sparsity-controlled efficiency.

## How to work through this

- summary (~2 min): start here for the TL;DR, problem, and key numbers.
- beginner (~5 min): plain-language walkthrough of scoring, max pooling, document-only form, and distillation.
- intermediate (~10 min): problem, ideas, pooling and training mechanics, evidence, and how to apply it.
- expert (~10 min): claims vs. evidence, new vs. repackaged, weaknesses, and applicability.
- wiki pages: chunk-level notes in order for model and results plus FLOPS, BEIR, and conclusion.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and limitations.
- [Beginner](beginner.md) — plain-steps explanation of expansion, pooling, and teacher-guided training.
- [Intermediate](intermediate.md) — retrieval tension, max pooling, document-only serving, distillation, and evidence.
- [Expert](expert.md) — claims vs. evidence, novelty, blind spots, and verdict.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-splade-v2-overview.md) | Abstract through §4.3; SPLADE formulation, max pooling, SPLADE-doc, distillation, MS MARCO and TREC setup and Table 1 |
| [02](wiki/02-flops-regularization.md) | FLOPS efficiency-effectiveness trade-off, Figure 2 document length, Table 2 BEIR zero-shot NDCG@10, and §5 Conclusion |

## Original Source

- arXiv: [SPLADE v2: Sparse Lexical and Expansion Model for Information Retrieval](https://arxiv.org/abs/2109.10086)
- Local copy: [source/source.md](source/source.md)
