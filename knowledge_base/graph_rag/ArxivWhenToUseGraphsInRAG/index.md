---
type: index
title: "When to use Graphs in RAG: A Comprehensive Analysis for Graph Retrieval-Augmented Generation"
description: "Folder index for arXiv:2506.05690 (ICLR 2026): GraphRAG-Bench benchmark on when graph structures help RAG, with summary, digest, wiki pages, and study aids."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T16:07:38Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2506.05690
  - id: local-copy
    resource: source/source.md
tags: [graphrag, retrieval-augmented-generation, benchmarking, complex-reasoning]
---

# When to use Graphs in RAG: A Comprehensive Analysis for Graph Retrieval-Augmented Generation

This folder distills the ICLR 2026 paper (arXiv:2506.05690) that asks when graph structures measurably help RAG and answers it with GraphRAG-Bench, a 4,076-question benchmark over NCCN medical guidelines and Gutenberg novels. The headline result is a crossover: plain RAG matches or beats GraphRAG on simple fact retrieval, while GraphRAG leads on complex reasoning, summarization, and faithful creative generation — at higher token and build cost. Start with the summary, then the digest, then the wiki pages for evidence-level detail.

## How to work through this

1. Read [summary.md](summary.md) (~2 min) for the TL;DR, key findings, and design recommendations.
2. Read [digest.md](digest.md) (~10 min) for the section-by-section argument in five moves plus per-wiki key points.
3. Work through the wiki pages in order (table below) for full evidence, tables, and metrics.
4. Use [questions.md](questions.md) for retrieval practice (Q1–Q13 per wiki page plus a synthesis Q14), [explainer.md](explainer.md) for the plain-language version, and [critical_thinking.md](critical_thinking.md) for strengths and limits.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — 13-section condensed pass over every wiki page plus the argument in five moves.
- [Explainer](explainer.md) — plain-language version: what the paper asks, why it matters, how it works, where to use it.
- [Critical thinking](critical_thinking.md) — critical analysis of claims, evidence strength, and open questions.
- [Questions](questions.md) — retrieval practice with answers (one question per wiki page plus synthesis).
- [X post draft](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-introduction-and-paper-framing.md) | Paper framing: central question, reported GraphRAG-vs-RAG paradox, GraphRAG-Bench proposal |
| [02](wiki/02-naive-rag-and-implicit-knowledge.md) | Naive RAG vs GraphRAG pipelines, implicit knowledge gap, benchmark motivation |
| [03](wiki/03-task-taxonomy-and-examples.md) | Four-level task taxonomy, dual-density corpora, stage-specific graph metrics |
| [04](wiki/04-generation-evaluation-results.md) | Table 3 generation results with GPT-4o-mini and the precision-coverage trade-off |
| [05](wiki/05-graphrag-variants-comparison.md) | Index-graph density vs prompt-token cost across GraphRAG variants |
| [06](wiki/06-references-and-related-work-slice.md) | Bibliography slice (Hong through Zhou) plus appendix contents |
| [07](wiki/07-experiments-generation-accuracy.md) | Section 4/Appendix contents, FAQs A.1–A.7, Table 8 complexity statistics |
| [08](wiki/08-contributions-and-conclusion.md) | Contributions, three design recommendations, Table 9, benchmark construction |
| [09](wiki/09-task-categories-fact-reasoning-summarization.md) | Question construction and validation, recall/relevance and Qwen2.5-14B scores |
| [10](wiki/10-methodology-and-experimental-setup.md) | Law/finance extension recipes, corpus statistics, retrieval and generation metrics |
| [11](wiki/11-back-matter-and-venue-note.md) | Metric definitions and scaling experiments: indexing cost, LLM size, corpus size |
| [12](wiki/12-implementation-details-appendix.md) | Table 18 implementation details: shared settings and per-framework configs |
| [13](wiki/13-naive-rag-baselines-and-foundations.md) | Naive RAG foundations, three structural limitations, stated scope limits |

## Original Source

- arXiv: [When to use Graphs in RAG: A Comprehensive Analysis for Graph Retrieval-Augmented Generation](https://arxiv.org/abs/2506.05690)
- Local copy: [source/source.md](source/source.md)
