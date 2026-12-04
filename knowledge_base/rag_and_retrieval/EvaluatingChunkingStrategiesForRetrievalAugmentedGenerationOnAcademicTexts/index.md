---
type: folder-index
title: "Evaluating Chunking Strategies for Retrieval-Augmented Generation on Academic Texts"
description: "Index for the chunking-strategies RAG paper folder: fixed-size vs recursive vs cluster-based semantic chunking on thirteen theses, RAGAs Context F1 and Answer Quality Score results."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T05:38:02Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2607.01852
  - id: local-copy
    resource: source/source.md
tags: [rag, chunking, ragas-evaluation, academic-texts]
---

# Evaluating Chunking Strategies for Retrieval-Augmented Generation on Academic Texts

This folder distills the Kreileder et al. paper (Deggendorf Institute of Technology, arXiv:2607.01852), which compares fixed-size, recursive, and cluster-based semantic chunking for RAG over thirteen long academic theses. Under the tested setup (llama3.2:3b generator, deepseek-r1:8b evaluator, all-MiniLM-L6-v2 embedder), cluster-based chunking did not beat simpler strategies while RAGAs faithfulness failed in 44% of runs. Start with the summary for the two-minute picture, then use the digest and wiki pages for hyperparameters, Context F1 and AQS numbers, and reliability caveats.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, main ideas, and key findings.
2. Read [digest](digest.md) (~10 min) for the verbatim per-page key points plus the argument in five moves.
3. Go deep in the [wiki pages](#wiki) below in order, then test yourself with [questions](questions.md) and read [critical_thinking](critical_thinking.md) for claims versus evidence.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, findings, future directions.
- [Digest](digest.md) — verbatim key points per wiki page plus the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough of the three chunkers, RAGAs setup, and results.
- [Critical thinking](critical_thinking.md) — claims versus evidence, novelty, weaknesses, applicability, verdict.
- [Questions](questions.md) — seven retrieval-practice Q&As covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-overview-contributions.md) | Overview and contributions: RAG pipeline, fixed-size (150 words/overlap 15) vs recursive vs cluster-based chunking, AQS proposal, Fig. 1 |
| [02](wiki/02-chunking-strategies-ragas-setup.md) | Cluster-based hyperparameters (λ=0.25, τ=0.5, MiniLM encoder) and RAGAs setup: Context F1 and Answer Quality Score |
| [03](wiki/03-dataset-tfidf-context-f1.md) | Dataset (13 theses), TF-IDF bigram similarity, evaluation pipeline (Fig. 3), Context F1 results (Fig. 5) |
| [04](wiki/04-aqs-results-conclusion.md) | AQS results (Fig. 6), conclusion on chunking trade-offs, future work, and references |

## Original Source

- arXiv: [Evaluating Chunking Strategies for Retrieval-Augmented Generation on Academic Texts](https://arxiv.org/abs/2607.01852)
- Local copy: [source/source.md](source/source.md)
