---
type: index
title: Benchmarking Retrieval Strategies for Biomedical RAG
description: Folder index for Bal and Puhan (2026) controlled comparison of five retrieval strategies on BioASQ biomedical QA with DeepEval scoring.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T05:41:38Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2605.02520
  - id: local-copy
    resource: source/source.md
tags: [biomedical-RAG, retrieval-strategies, BioASQ, cross-encoder-reranking]
---
# Benchmarking Retrieval Strategies for Biomedical RAG

This folder distils Bal and Puhan's controlled benchmark of five retrieval strategies inside a fixed biomedical RAG pipeline on 250 BioASQ questions. Cross-Encoder Reranking leads on precision and composite score while plain Dense Search leads recall, and added complexity generally hurts at this scale. Use the paths below to go from 2-minute overview to full evidence.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR and key findings, then read [digest](digest.md) (~10 min) for the 5-section verbatim argument in order. Then work through the [01](wiki/01-overview-controlled-comparison.md) wiki pages in order, test yourself with [questions](questions.md), and check [critical_thinking](critical_thinking.md) for what is solid versus confounded.

## Read This Folder

- [summary](summary.md) — TL;DR, problem, ideas, findings, future directions.
- [digest](digest.md) — 5-section digest with verbatim key points and five-move argument.
- [explainer](explainer.md) — plain-language explainer with jargon decoder.
- [critical_thinking](critical_thinking.md) — claims vs evidence, weaknesses, applicability, verdict.
- [questions](questions.md) — Q1–Q10 retrieval practice, one per wiki page.
- [x_post](x_post.md) — the draft post for X about this source, plus long version and reply.

## Wiki table

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview-controlled-comparison.md) | Controlled five-strategy comparison, abstract, introduction, related work |
| [02](wiki/02-pipeline-dataset-chunking.md) | Pipeline, rag-mini-bioasq dataset, 512-token chunking, embeddings, ChromaDB, k=10 strategies, generation prompt, DeepEval framework |
| [03](wiki/03-strategies-generation-evaluation.md) | Per-metric scores Table 2, rankings, precision-recall-faithfulness-relevancy tradeoffs, n=250 |
| [04](wiki/04-results-discussion-guidance.md) | Discussion of why reranking wins, multi-query and hybrid failure modes, no-context ablation, practitioner guidance, limitations |
| [05](wiki/05-limitations-conclusion.md) | Future work directions, reproducibility artifacts, acknowledgements |

## Original Source

- arXiv: [Benchmarking Retrieval Strategies for Biomedical RAG](https://arxiv.org/abs/2605.02520)
- Local copy: [source/source.md](source/source.md)
