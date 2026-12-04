---
type: index
title: "Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion"
description: "Folder index for Doc2Query++ (arXiv:2510.09557): topic-coverage document expansion with BERTopic-guided query generation and Dual-Index Fusion for sparse and dense retrieval."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T08:38:41Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2510.09557
  - id: local-copy
    resource: source/source.md
tags: [document-expansion, dense-retrieval, topic-modeling, query-generation]
---
# Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion

Doc2Query++ fixes narrow, redundant document expansion by inferring per-document latent topics and guiding an LLM to generate queries that cover all of them. It balances topic-novel and document-grounded keywords, then keeps dense retrieval clean by scoring text and queries in separate indices. Start with the summary for the gist, use the digest for the full argument, then go deep in the wiki pages.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the problem, ideas, and findings.
2. Read [digest](digest.md) (~10 min) for the full section-by-section argument in eleven moves.
3. Go deep in the wiki pages below for evidence, numbers, prompts, and figures, then test yourself in questions.

## Read This Folder

- [summary](summary.md) — short TL;DR, problem, ideas, findings.
- [digest](digest.md) — eleven-section digest of the whole paper.
- [explainer](explainer.md) — plain-language explainer.
- [critical_thinking](critical_thinking.md) — claims vs. evidence analysis.
- [questions](questions.md) — retrieval practice with one question per wiki page.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-doc2query-plusplus-overview.md) | Overview: vocabulary mismatch, Doc2Query limits, topic-coverage fix with Dual-Index Fusion |
| [02](wiki/02-topic-coverage-example.md) | Motivating UK student-loan example: narrow baselines vs. topic-covering queries |
| [03](wiki/03-related-work-query-generation.md) | Related work: InPars, Promptagator, pairwise negatives, CCQGen fixed-taxonomy limit |
| [04](wiki/04-topic-modeling-keyword-selection.md) | BERTopic sentence topics plus hybrid KeyBERT keyword selection with LLM filtering |
| [05](wiki/05-query-generation-dual-index-fusion.md) | Batched multi-query generation and Dual-Index Fusion scoring S(d) = (1-α)St(d) + αSq(d) |
| [06](wiki/06-experimental-setup.md) | BEIR setup: BM25/Contriever config, metrics, baselines, 30 queries per document |
| [07](wiki/07-ablation-results.md) | Ablations: F to F+K to full gains, topic recall, keyword-source comparison |
| [08](wiki/08-retrieval-performance-figure.md) | Query quantity vs. coverage: 30 coverage-aware queries beat 100 naive queries |
| [09](wiki/09-discussion-conclusion.md) | Discussion fragment and references [1]–[47] note |
| [10](wiki/10-references.md) | References [48]–[53] and Appendix A.1–A.2 topic and keyword prompts |
| [11](wiki/11-appendix-figures.md) | Fusion-weight figure and full A.3 topic-coverage generation prompt with example |

## Original Source

- arXiv: [Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion](https://arxiv.org/abs/2510.09557)
- Local copy: [source/source.md](source/source.md)
