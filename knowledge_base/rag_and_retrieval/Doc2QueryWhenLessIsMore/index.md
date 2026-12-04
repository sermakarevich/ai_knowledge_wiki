---
type: index
title: 'Doc2Query--: When Less is More'
description: Index for Doc2Query-- paper showing relevance-filtered document expansion improves effectiveness while shrinking index size and latency
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T08:14:52Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2301.03266
  - id: local-copy
    resource: source/source.md
tags: [document-expansion, Doc2Query, BM25, MS-MARCO]
---

# Doc2Query--: When Less is More

This folder distils Gospodinov et al.'s Doc2Query--, which adds relevance-model filtering to Doc2Query document expansion. The core result is that generating 80 queries per passage and keeping only the top 30% improves retrieval effectiveness by up to 16% while cutting index size by 33% and mean query time by 23%. Use the paths below to go from 2-minute overview to full evidence.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings, then read [digest](digest.md) (~10 min) for the 3-chunk argument in order. Then work through the wiki pages in order, test yourself with [questions](questions.md), and check [critical_thinking](critical_thinking.md) for what is solid versus limited.

## Read This Folder

- [summary](summary.md) — TL;DR, problem, ideas, findings, future directions.
- [digest](digest.md) — 3-chunk digest with verbatim key points and five-move argument.
- [explainer](explainer.md) — plain-language explainer with jargon decoder.
- [critical_thinking](critical_thinking.md) — claims vs evidence, weaknesses, applicability, verdict.
- [questions](questions.md) — Q1–Q7 retrieval practice covering every wiki page.
- [x_post](x_post.md) — the draft post for X about this source, plus long version and reply.

## Wiki table

| Page | Covers |
| --- | --- |
| [01](wiki/01-doc2query-when-less-is-more-mitko.md) | Doc2Query mechanism, hallucination evidence, and Doc2Query-- filtering motivation |
| [02](wiki/02-relevance-the-relevance-scoring-function-is.md) | Relevance scoring rule, experimental setup, and effectiveness-efficiency results |
| [03](wiki/03-this-work-demonstrated-that-there-are.md) | Conclusion, future work, and acknowledgements |

## Original Source

- arXiv: [Doc2Query--: When Less is More](https://arxiv.org/abs/2301.03266)
- Local copy: [source/source.md](source/source.md)
