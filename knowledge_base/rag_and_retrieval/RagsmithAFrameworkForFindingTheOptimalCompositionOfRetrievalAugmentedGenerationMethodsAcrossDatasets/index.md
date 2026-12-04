---
type: index
title: 'RAGSmith: A Framework for Finding the Optimal Composition of Retrieval-Augmented Generation Methods Across Datasets'
description: Folder index for RAGSmith — genetic search over 46,080 nine-stage RAG pipelines, per-dataset optima, and domain plus question-type results.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T05:40:39Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2511.01386
  - id: local-copy
    resource: source/source.md
tags: [retrieval-augmented-generation, architecture-search, genetic-algorithms, domain-adaptation]
---
# RAGSmith: A Framework for Finding the Optimal Composition of Retrieval-Augmented Generation Methods Across Datasets

This folder distills RAGSmith, a genetic architecture search over 46,080 nine-stage RAG pipelines that finds per-dataset optima beating naive vector-retrieval RAG by 3.8% on average. Start with the summary for the headline claims, use the digest for verbatim key points across all wiki pages, then go deep in the wiki pages for methods, domain results, and references.

## How to work through this

1. Read [summary.md](summary.md) (~2 min) for the TL;DR, problem, ideas, findings, and future directions.
2. Read [digest.md](digest.md) (~10 min) for verbatim per-page key points plus the argument in five moves.
3. Go deep in the wiki pages for full methods, ablations, domain results, and bibliography, then use the explainer, critical thinking, and questions to check understanding.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, ideas, findings, future directions.
- [Digest](digest.md) — verbatim key points per wiki page plus the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough of the nine-stage pipeline and genetic search.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [Questions](questions.md) — retrieval practice with answers linked to wiki pages.
- [X post](x_post.md) — the draft post for X about this source, with long version and reply.

## Wiki

| Page | Covers |
|---|---|
| [01-ragsmith-framework-overview](wiki/01-ragsmith-framework-overview.md) | RAGSmith Framework Overview — nine-stage search space, joint retrieval-plus-generation fitness, +3.8% headline, backbone finding |
| [02-retriever-foundations](wiki/02-retriever-foundations.md) | Retriever Foundations — sparse vs dense vs hybrid retrieval, reranking, ANN indexes, chunking trade-offs |
| [03-query-rewriting-expansion](wiki/03-query-rewriting-expansion.md) | Query Rewriting and Query Expansion — PRF, doc2query, HyDE, conversational rewriting, RePlug |
| [04-reasoning-aware-integration](wiki/04-reasoning-aware-integration.md) | Reasoning-Aware Integration — ReAct, IRCoT, citation and attribution grounding, long-context routing |
| [05-domain-adaptation-strategies](wiki/05-domain-adaptation-strategies.md) | Domain Adaptation Strategies — multilingual, enterprise, biomedical, legal recipes and auto-RAG gaps |
| [06-self-rag-agentic-methods](wiki/06-self-rag-agentic-methods.md) | Self-RAG and Agentic RAG — reflective control tokens vs prompted agents, fixed-architecture gap |
| [07-rag-fusion](wiki/07-rag-fusion.md) | RAG Fusion and Retrieval Pipeline Components — RRF fusion, decomposition, HyDE, hybrid retrieval and reranking |
| [08-relevant-segment-extraction](wiki/08-relevant-segment-extraction.md) | Relevant Segment Extraction — RSE, passage compression, prompt making, fitness objective and experiment setup |
| [09-genetic-search-implementation](wiki/09-genetic-search-implementation.md) | Genetic Search Run and Implementation — 46,080 configs, ~100 evals per run, caching, tuned operators |
| [10-domain-results-medicine](wiki/10-domain-results-medicine.md) | Medicine Domain Results — highest baseline R@5 0.906, modest +1.9% gain, density-matched reranking |
| [11-domain-results-mathematics](wiki/11-domain-results-mathematics.md) | Mathematics Domain Results — +5.1% overall via chunk headers, long-answer gains, question-type patterns |
| [12-conclusion-future-work](wiki/12-conclusion-future-work.md) | Conclusion and Future Work — backbone-and-attachments map, pruning results, cost and reasoning next steps |
| [13-references-part1](wiki/13-references-part1.md) | References Part 1 — bibliography [7]–[56], RAG foundations, retrieval, reranking, reasoning, grounding |
| [14-references-part2](wiki/14-references-part2.md) | References Part 2 — bibliography [57]–[101], domain retrievers, auto-RAG, evaluation, agentic methods |

## Original Source

- Original: https://arxiv.org/abs/2511.01386
- Local copy: [source/source.md](source/source.md)
