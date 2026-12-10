---
type: index
title: castorini/docTTTTTquery
description: Index-time document expansion with doc2query-T5 predicted queries for BM25 retrieval on MS MARCO.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T08:21:00Z
sources:
  - id: original
    resource: https://github.com/castorini/docTTTTTquery
  - id: local-copy
    resource: source/source.md
tags: [document-expansion, BM25, MS-MARCO, T5]
---
# castorini/docTTTTTquery

docTTTTTquery trains a T5 model to predict questions each document might answer and appends them to the document before indexing. Plain BM25 over the expanded collection jumps from 18.6 to 27.2 MRR@10 on MS MARCO passage ranking at nearly unchanged latency (55 ms to 64 ms). This folder collects the summary, digest, wiki pages, and analysis for reproducing that index-time expansion pipeline.

## How to work through this

Start with [summary](summary.md) (~2 min) for the problem, pipeline, and key numbers. Then read [digest](digest.md) (~10 min) for the per-component key points and the five-move system view. Then go deep into the wiki pages in order for converters, v1/v2 augmentation scripts, and reproduction commands.

## Read This Folder

- [summary](summary.md) — technical overview, architecture, files, and gotchas.
- [digest](digest.md) — per-page key points plus the system in five moves.
- [explainer](explainer.md) — plain-language version of the idea and pipeline.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, weaknesses, and adoption verdict.
- [questions](questions.md) — retrieval-practice questions covering every wiki page.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Repo-level README: expansion idea, MS MARCO passage leaderboard, data and model artifacts, Anserini reproduction, PyTorch T5 inference |
| [02](wiki/02-msmarco-v1.md) | `msmarco-v1/augment_corpus.py` single-process v1 corpus augmentation |
| [03](wiki/03-msmarco-v2.md) | `msmarco-v2/augment_corpus.py` multiprocess v2 augmentation with sharding and gap-fill |
| [04](wiki/04-top-level-files.md) | Top-level converters, `.gitignore`, and `requirements.txt` |

## Original Source

- Upstream repo: [castorini/docTTTTTquery](https://github.com/castorini/docTTTTTquery)
- Local copy: [source](source/source.md)
