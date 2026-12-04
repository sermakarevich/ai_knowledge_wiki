---
type: index
title: Document Expansion by Query Prediction
description: Folder index for Nogueira et al. doc2query — pre-index document expansion by query prediction for faster term-based retrieval.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T08:23:34Z
sources:
  - id: original
    resource: https://arxiv.org/abs/1904.08375
  - id: local-copy
    resource: source/source.md
tags: [document-expansion, doc2query, retrieval, BM25]
---
# Document Expansion by Query Prediction

This folder distills Nogueira, Yang, Lin, and Cho's doc2query paper, which appends predicted queries to each document before indexing to fix vocabulary mismatch. Start with the summary for the core idea, then use the digest and wiki pages for method, results, and appendices. No slow neural inference runs at query time unless you add an optional BERT re-ranker.

## How to work through this

- Summary (~2 min): read [summary.md](summary.md) for the TL;DR, problem, ideas, and findings.
- Digest (~10 min): read [digest.md](digest.md) for the argument in order plus the five-move overview.
- Wiki pages: work through [01](wiki/01-document-expansion-by-query-prediction-rodrigo.md), [02](wiki/02-1-also-presents-another-major-advantage.md), [03](wiki/03-3-input-document-july-is-the.md), and [04](wiki/04-acknowledgments-angela-fan-mike-lewis-and.md) for verbatim evidence, tables, and training details.

## Read This Folder

- [Summary](summary.md) — human TL;DR, technical TL;DR, problem, ideas, findings, and authors.
- [Digest](digest.md) — ordered digest of all four wiki chunks plus the argument in five moves.
- [Explainer](explainer.md) — plain-language explainer with examples, trade-offs, and jargon decoder.
- [Critical thinking](critical_thinking.md) — claims versus evidence, novelty, weaknesses, and applicability.
- [Questions](questions.md) — retrieval-practice questions Q1–Q7 covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source, with long version and reply.

## Wiki table

| Page | Covers |
| --- | --- |
| [01](wiki/01-document-expansion-by-query-prediction-rodrigo.md) | Abstract, Figure 1 pipeline, and introduction: doc2query overview and vocabulary mismatch |
| [02](wiki/02-1-also-presents-another-major-advantage.md) | Pre-index expansion advantage, related work, doc2query method, and experimental setup with Table 1 |
| [03](wiki/03-3-input-document-july-is-the.md) | Results analysis: Table 2 examples, copy versus new-word ablation, recall gain, RM3 contrast, latency |
| [04](wiki/04-acknowledgments-angela-fan-mike-lewis-and.md) | Appendix A training details and Appendix B decoding schemes with Figure 2, plus references and acknowledgments |

## Original Source

- arXiv: [Document Expansion by Query Prediction](https://arxiv.org/abs/1904.08375)
- Local copy: [source/source.md](source/source.md)
