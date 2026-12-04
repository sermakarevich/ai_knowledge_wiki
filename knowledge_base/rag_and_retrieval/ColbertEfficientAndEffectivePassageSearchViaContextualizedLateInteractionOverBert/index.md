---
type: index
title: 'ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT'
description: Folder index for the ColBERT paper — summary, digest, wiki pages, explainer, critical thinking, questions, and X post.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-10-17T08:37:29Z'
sources:
- id: original
  resource: https://arxiv.org/abs/2004.12832
- id: local-copy
  resource: source/source.md
tags:
- late-interaction
- passage-ranking
- efficient-retrieval
- BERT
---

# ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT

ColBERT encodes queries and documents separately with BERT and scores them with a cheap MaxSim late-interaction sum. This folder traces that idea from a 2-minute summary through a digest of per-chunk claims to nine wiki pages with evidence, numbers, and ablations. Use it to see how ColBERT keeps BERT-level quality while enabling offline indexing and full-collection retrieval.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, findings, and outlook.
2. Read [digest](digest.md) (~10 min) for the one-sentence claim plus key points of each chunk in order.
3. Go deep in the wiki pages in order (01 to 09), then test yourself with [questions](questions.md) and the [explainer](explainer.md) and [critical thinking](critical_thinking.md) notes.

## Read This Folder

- [Summary](summary.md) — human-readable TL;DR, problem and motivation, main ideas, key findings, and future directions.
- [Digest](digest.md) — one-sentence claim plus key points per chunk, in order, with the five-move argument.
- [Explainer](explainer.md) — longer walkthrough of the paper's argument.
- [Critical thinking](critical_thinking.md) — strengths, limits, and open questions.
- [Questions](questions.md) — retrieval-practice questions with answers, one or more per wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-colbert-efficient-and-effective-passage-search.md) | Paper header and abstract fragment; what is and is not recoverable from the garbled chunk |
| [02](wiki/02-0-15-0-20-0-25-0-30-0-35-0-40.md) | Late-interaction motivation, Figure 1 effectiveness-latency setup, and Figure 2 matching paradigms |
| [03](wiki/03-other-methods-including-colbert-full-retrieval.md) | BERT cost tradeoff, NLU-augmented BM25, late-interaction proposal, contributions, and full-retrieval claims |
| [04](wiki/04-offline-indexing-query-encoder-fq-document.md) | Related work, ColBERT framework overview, MaxSim interaction, query encoder, and document encoder |
| [05](wiki/05-3-2-query-document-encoders-prior.md) | Shared-BERT encoders with [Q]/[D] markers, Equations (1)-(3), MaxSim scoring, and pairwise training loss |
| [06](wiki/06-table-1-re-ranking-results-on-ms.md) | Table 1 MS MARCO re-ranking results, Table 2 caption fragment, and Section 4.2 quality-cost discussion |
| [07](wiki/07-million-flops-log-scale-109-bert-base.md) | Figure 4 FLOPs versus MRR@10 by re-ranking depth, plus full-retrieval and TREC CAR fragments |
| [08](wiki/08-4-4-ablation-studies-4-5-indexing-throughput.md) | Ablation and indexing-throughput section headers and framing; no complete results in chunk |
| [09](wiki/09-colbert-without-query-augmentation-5-layer-c.md) | Ablations [A]-[C], end-to-end [F], Table 4 space footprint, indexing throughput, and conclusions |

## Original Source

- arXiv: [ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT](https://arxiv.org/abs/2004.12832)
- Local copy: [source/source.md](source/source.md)
