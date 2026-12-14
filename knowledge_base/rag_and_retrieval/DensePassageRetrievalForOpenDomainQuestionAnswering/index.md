---
type: index
title: Dense Passage Retrieval for Open-Domain Question Answering
description: Index for the DPR paper showing dense dual-encoder retrieval alone beats BM25 and lifts end-to-end open-domain QA
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-14T12:09:32Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2004.04906
  - id: local-copy
    resource: source/source.md
tags: [dense-retrieval, open-domain-qa, passage-retrieval, bert]
---

# Dense Passage Retrieval for Open-Domain Question Answering

This folder distils Karpukhin et al.'s Dense Passage Retrieval paper, which shows a simple BERT dual-encoder trained on question-passage pairs can beat BM25 by 9-19 points and set new end-to-end QA state of the art. The core recipe is in-batch negatives plus one BM25 hard negative with offline FAISS search. Use the paths below to go from 2-minute overview to full evidence.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR and key findings, then read [beginner](beginner.md) (~5 min) for plain-language concepts, then [intermediate](intermediate.md) (~10 min) for the dual-encoder, training, and evidence, then [expert](expert.md) (~10 min) for claims vs evidence and weaknesses. Then work through the [01](wiki/01-dense-passage-retrieval-overview.md) to [06](wiki/06-retrieved-passage-examples.md) wiki pages in order for chunk-level detail.

## Read This Folder

- [summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [beginner](beginner.md) — plain-language explainer with jargon decoder.
- [intermediate](intermediate.md) — problem, main ideas, how it works, evidence, how to apply it.
- [expert](expert.md) — claims vs evidence, new vs repackaged, weaknesses, applicability, verdict.

## Wiki table

| Page | Covers |
| --- | --- |
| [01](wiki/01-dense-passage-retrieval-overview.md) | Abstract, introduction, problem formulation, dual-encoder overview with FAISS |
| [02](wiki/02-positive-and-negative-passages.md) | Negative types, in-batch negatives and loss, Wikipedia setup, main retrieval results |
| [03](wiki/03-sample-efficiency.md) | Sample efficiency, training ablations, generalization, runtime, end-to-end QA results |
| [04](wiki/04-retriever-accuracy-and-qa.md) | Retriever accuracy vs QA, Multi vs Single training, pipeline vs joint training, conclusion |
| [05](wiki/05-related-work-and-references.md) | Distant supervision, similarity and loss, qualitative analysis, joint training, references |
| [06](wiki/06-retrieved-passage-examples.md) | Table 7 BM25 vs DPR passage examples and joint-training fragment |

## Original Source

- arXiv: [Dense Passage Retrieval for Open-Domain Question Answering](https://arxiv.org/abs/2004.04906)
- Local copy: [source/source.md](source/source.md)
