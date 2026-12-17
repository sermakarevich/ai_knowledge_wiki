---
type: index
title: "SpreadRAG: Evidence Spread as a Difficulty Axis for Multi-Evidence Retrieval"
description: "Folder index for SpreadRAG, a controlled Wikipedia stress test showing that multi-evidence retrieval degrades as required gold passages spread farther apart in embedding space, with summary, beginner, intermediate and expert readings and wiki pages covering the evidence-spread problem, its formulation and computation, spread-recall results across benchmarks and retrievers, interventions, downstream generation and appendix material."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:57:59Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.14861
  - id: local-copy
    resource: source/source.md
tags:
  - retrieval-augmented-generation
  - evidence-spread
  - multi-evidence-retrieval
  - dense-retrieval
  - query-decomposition
---

# SpreadRAG: Evidence Spread as a Difficulty Axis for Multi-Evidence Retrieval

SpreadRAG defines evidence spread — the minimum angular radius needed for one query vector to cover all required gold passages — and shows that retrieval recall falls as spread rises, even at fixed evidence count, much more steeply for dense single-vector retrievers than for sparse BM25/SPLADE and more sharply as the distractor corpus grows. The folder moves from a two-minute summary to plain-words and engineering explanations, then to a critical expert assessment, and finally to seven wiki pages that decompose the problem, formulation, evidence, interventions and appendices in order.

## How to work through this (summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages)

Start with [summary](summary.md) for the whole story, then [beginner](beginner.md) for the plain-words walkthrough, [intermediate](intermediate.md) for the mechanisms and evidence in detail, and [expert](expert.md) for claims versus evidence, limitations, and applicability. Use the wiki pages below to dig into each part of the paper in order.

## Read This Folder

- [Summary](summary.md) — Two-minute overview with a human-readable TL;DR and a technical TL;DR: why multi-evidence retrieval fails as gold passages become more dispersed, evidence spread as the minimum angular radius of a spherical cap, the controlled SpreadRAG stress test (31,089 audited queries over 369,281 passages requiring 2–7 passages from distinct articles), distractor-growth and alignment-gap diagnostics, and the finding that query decomposition helps high-spread cases far more than reranking or fine-tuning.
- [Beginner](beginner.md) — Plain-language walkthrough defining every technical term it uses inline and in its jargon decoder, including passage, query, gold passage, vector, evidence spread, dense single-vector search, sparse search, distractor, Recall@K, reranking, fine-tuning and query decomposition. It explains the construction in plain steps and takeaways such as dense recall falling from 0.931 to 0.228 versus BM25 falling from 0.755 to 0.492, and seven smaller searches raising hard-case success to 0.628 versus 0.236 for one search.
- [Intermediate](intermediate.md) — Explanation for a working engineer: multi-evidence retrieval as set coverage under a limited top-K budget, how evidence spread is computed per encoder, how SpreadRAG fixes geometry before query wording and discards (never repairs) invalid queries, and the evidence on dense versus sparse sensitivity, distractor growth from 20K to 369K passages, alignment gaps, decomposition versus reranking and fine-tuning, and downstream failures appearing mainly as omitted claims.
- [Expert](expert.md) — Critical assessment of claims versus evidence: spread predicting failure at fixed evidence count across encoders and benchmarks, what is genuinely new (the gold-set geometry axis, construction order and two-sided audit discipline) versus repackaged mathematics and remedies, weaknesses including oracle-only spread, synthetic-query and judge circularity, no compute-matched decomposition and no late-interaction baseline, applicability to RAG evaluation, agentic systems and the Elisity data platform, and a verdict favouring a bounded trial.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-evidence-spread-problem.md) | Title, abstract, introduction, related work and the start of problem formulation (equations 1–2): multi-evidence retrieval as set coverage within a limited top-K budget, why one query vector struggles when required passages represent distinct facets, the definition of evidence spread, why existing multi-hop benchmarks give limited resolution in the high-spread regime, and SpreadRAG by the numbers (31,089 audited queries, 369,281 passages, 2–7 passages per query). |
| [02](wiki/02-evidence-spread-formulation-and-computation.md) | Formulation and computation of evidence spread (equations 2–7): the minimum enclosing spherical cap and its centre via the minimum-norm point in the convex hull, the near-zero fallback optimisation, the connection to top-K retrieval, and constructing SpreadRAG in Steps 1–3 — spread-controlled passage selection (69,459 provisional sets), multi-hop query generation and two-sided validation leaving 31,089 queries — plus the experimental setup and the start of the spread–recall analysis. |
| [03](wiki/03-spread-recall-across-benchmarks-and-retrievers.md) | Recall declining with spread at fixed evidence count, dense versus sparse retrievers (Figure 6; dense Recall@20 drops 0.48–0.70 versus 0.22–0.26 for sparse), distractor growth amplifying the loss from 5% to 52% (Figure 7), interventions — query decomposition and reranking (Table 1) and fine-tuning (Figure 8) — the impact of missing evidence on answer generation as omitted claims (Table 2), and the opening of the conclusion. |
| [04](wiki/04-interventions-downstream-generation-and-conclusion.md) | The conclusion proper (recall declines with spread even at fixed evidence count, more steeply for dense retrievers; decomposition helps, reranking and fine-tuning are limited, distractor growth worsens the bottleneck, and missing passages account for most omitted claims), acknowledgments, the 39-entry references, and the opening of the appendix section on additional retrieval results listing the encoders evaluated. |
| [05](wiki/05-appendix-additional-retrieval-results.md) | Appendix additional retrieval results: exact scoring of the full SpreadRAG corpus, cross-model robustness in native embedding spaces across eight encoders (Table 3; Recall@20 drops 0.497–0.733) and cross-model spread agreement (Figure 9), benchmark coverage (Figure 10), metric-level retrieval results (Figures 11–16), benchmark-construction details including the query-generation prompt and false-negative/false-positive judges, qualitative examples (Tables 4–7), and the start of answer-generation and claim-coverage details. |
| [06](wiki/06-appendix-query-generation-using-passages.md) | Appendix continuation: passage-only versus Closed Book generation instructions, required-claim extraction and Qwen-judged soft coverage evaluation, evidence spread and query alignment (alignment gap Δq; Recall@20 still falls 99.6% → 28.6% between lowest and highest spread quintiles within a comparable alignment band), appendix Figures 10–16 across native encoders, and the Table 4 worked example with the start of the next example. |
| [07](wiki/07-appendix-evidence-examples-and-local-search.md) | Final appendix evidence examples: local search on a cycle cutset (Table 5, m = 2, two uses of cutsets in constraint satisfaction), three developments in early computing from Alan Kotok, time-sharing and Starkweather (Table 6, m = 3), and three views of probability and certainty — fuzzy probabilistic logic, Bayesian hypothesis assignment and Jeffrey's radical probabilism (Table 7, m = 3). |

## Original Source

- Original paper: [SpreadRAG: Evidence Spread as a Difficulty Axis for Multi-Evidence Retrieval](https://arxiv.org/pdf/2612.14861) (arXiv).
- Local copy: [source/source.md](source/source.md).
