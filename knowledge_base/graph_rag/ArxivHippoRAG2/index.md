---
type: index
title: "From RAG to Memory: Non-Parametric Continual Learning for Large Language Models"
description: "Folder index for HippoRAG 2 (Gutierrez et al., 2025): RAG reframed as non-parametric continual learning across factual memory, sense-making, and associativity."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T16:06:54Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2502.14802
  - id: local-copy
    resource: source/source.md
tags: [retrieval-augmented-generation, knowledge-graphs, continual-learning, personalized-pagerank]
---

# From RAG to Memory: Non-Parametric Continual Learning for Large Language Models

This folder distills Gutierrez et al. (2025), which reframes retrieval-augmented generation as non-parametric continual learning and introduces HippoRAG 2. HippoRAG 2 joins phrase-level concepts with passage-level context in an OpenIE knowledge graph and retrieves via query-to-triple linking, LLM recognition-memory filtering, and Personalized PageRank. Start with the summary and digest below, then go deep in the numbered wiki pages.

## How to work through this

1. Read [summary.md](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings.
2. Read [digest.md](digest.md) (~10 min) for the full argument in thirteen verbatim chunks.
3. Work through the [wiki pages](wiki/01-overview-from-rag-to-memory.md) in order for evidence, numbers, and appendices, testing yourself with [questions.md](questions.md).

## Read This Folder

- [Summary](summary.md) — human-readable TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — thirteen verbatim chunks covering the whole paper, fastest full pass.
- [Explainer](explainer.md) — plain-language walkthrough of the paper's question and answer.
- [Critical thinking](critical_thinking.md) — claims versus evidence and where to push back.
- [Questions](questions.md) — retrieval practice, at least one question per wiki page plus a synthesis case.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-overview-from-rag-to-memory.md) — From RAG to Memory: Non-Parametric Continual Learning | Paper thesis: RAG as continual learning across factual memory, sense-making, associativity |
| [02](wiki/02-related-work-and-hipporag-foundations.md) — Related Work and HippoRAG Foundations | Continual-learning approaches, HippoRAG PPR backbone, prior methods' failure modes |
| [03](wiki/03-offline-indexing-openie-graph.md) — Offline Indexing: OpenIE Graph | OpenIE extraction, synonym edges, phrase plus passage nodes |
| [04](wiki/04-online-retrieval-triple-filtering.md) — Online Retrieval: Triple Filtering and PPR | Query-to-triple linking, LLM recognition filtering, joint PPR seeding and ranking |
| [05](wiki/05-datasets-and-experimental-setup.md) — Datasets and Experimental Setup | NQ/PopQA, multi-hop sets, NarrativeQA, recall@5 and F1, implementation stack |
| [06](wiki/06-qa-and-retrieval-results.md) — QA and Retrieval Results | Headline F1 and Recall@5 gains over NV-Embed-v2 and structure-augmented baselines |
| [07](wiki/07-ablations-and-continual-learning.md) — Robustness, Qualitative Analysis, Conclusion | Cross-retriever robustness, continual-learning curves, worked single/multi-hop examples |
| [08](wiki/08-references-a-m.md) — References A–M | Bibliography slice: Llama 3, memory, editing, GraphRAG/LightRAG, HippoRAG, dense retrieval |
| [09](wiki/09-references-n-z-proceedings.md) — References N–Z | Bibliography slice: continual learning, embeddings, serving, PyTorch, proceedings |
| [10](wiki/10-references-sigir-and-retrieval-methods.md) — References Tail and Appendices A–E | Bibliography tail, appendices roadmap, prompts, pipeline, extended results, error analysis |
| [11](wiki/11-appendix-worked-multihop-example.md) — Appendix Worked Multi-hop Example | Triple-filtering examples, Erik Hort PPR pipeline, Table 8 scores, cost tradeoffs |
| [12](wiki/12-appendix-kg-stats-and-extra-results.md) — Appendix: KG Stats and Extra Results | Extended QA scores, KG sizes, failure cases, indexing/QA cost, PPR hyperparameters |
| [13](wiki/13-appendix-implementation-details.md) — Appendix Implementation Details | Baseline stack and hyperparameters for dense, BM25, GraphRAG, and LightRAG comparison |

## Original Source

- arXiv: [From RAG to Memory: Non-Parametric Continual Learning for Large Language Models](https://arxiv.org/abs/2502.14802)
- Local copy: [source/source.md](source/source.md)
