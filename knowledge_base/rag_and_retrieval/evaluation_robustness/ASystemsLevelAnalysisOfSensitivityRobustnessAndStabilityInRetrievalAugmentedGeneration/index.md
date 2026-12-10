---
type: folder-index
title: A Systems-Level Analysis of Sensitivity, Robustness, and Stability in Retrieval-Augmented Generation
description: Folder index for a 56-run systems study of RAG sensitivity, robustness, and stability, covering the retrieval-generation mismatch and multi-stage failure analysis.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T05:41:33Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2606.28337
  - id: local-copy
    resource: source/source.md
tags: [rag, retrieval, robustness, evaluation]
---

# A Systems-Level Analysis of Sensitivity, Robustness, and Stability in Retrieval-Augmented Generation

This folder distills a controlled 56-run study of a fixed chunk-retrieve-rerank-pack-generate RAG pipeline on 500 questions. Its central result is a retrieval-generation mismatch: broader retrieval improves coverage while answer quality peaks at moderate depth and then declines. Use the notes below to trace that claim from summary to evidence to critique.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, key findings, and practical takeaways.
2. Then read [digest](digest.md) (~10 min) for the section-by-section argument in five moves, with verbatim key points per wiki page.
3. Then go deep in the wiki pages in order (01–07), using [questions](questions.md) for retrieval practice and [critical_thinking](critical_thinking.md) to weigh claims against evidence.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, main ideas, key findings, and future directions.
- [Digest](digest.md) — condensed per-section key points plus the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough with analogy, pipeline, and jargon decoder.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, and verdict.
- [Questions](questions.md) — ten retrieval-practice Q&As covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source, with long version and reply.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-systems-level-analysis-overview.md) | Framing of RAG as a multi-stage reliability problem, RQ1–RQ3, and the 56-run / 500-question testbed |
| [02](wiki/02-related-work.md) | Related work on RAG, dense retrieval and reranking, robustness, context utilization, and stability |
| [03](wiki/03-pipeline-methodology-and-evaluation.md) | Chunk–retrieve–rerank–pack–generate pipeline, ~452-token budget, FLAN-T5 setup, metrics, and run design |
| [04](wiki/04-sensitivity-and-robustness-results.md) | Sensitivity and robustness results: best-EM region, mismatch case, noise degradation, stability, failure modes |
| [05](wiki/05-discussion-mismatch-and-tradeoffs.md) | Discussion of retrieval-generation mismatch, context overload, cost, stability, and reranking limits |
| [06](wiki/06-recommendations-limitations-conclusion.md) | Recommendations, validity threats, conclusion, and appendix pointers |
| [07](wiki/07-appendix-run-configs.md) | Appendix run configurations: representative runs, noise anchors, and stability groups |

## Original Source

- arXiv: [A Systems-Level Analysis of Sensitivity, Robustness, and Stability in Retrieval-Augmented Generation](https://arxiv.org/abs/2606.28337)
- Local copy: [source/source.md](source/source.md)
