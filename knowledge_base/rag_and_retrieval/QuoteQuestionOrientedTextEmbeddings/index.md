---
type: index
title: 'QuOTE: Question-Oriented Text Embeddings'
description: Folder index for QuOTE question-augmented retrieval indexing with entry points and wiki map.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-10-17T08:16:05Z'
sources:
- id: original
  resource: https://arxiv.org/abs/2502.10976
- id: local-copy
  resource: source/source.md
tags: [rag, retrieval, question-generation, embeddings]
---
# QuOTE: Question-Oriented Text Embeddings

QuOTE shifts hypothetical-text generation to index time: an LLM writes multiple questions per chunk and each question-plus-chunk pair is embedded separately. At query time the system over-retrieves top-k x M candidates and deduplicates to top-k distinct chunks. Start with the summary, then the digest, then the wiki pages for methods, results, and costs.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings.
2. Read [digest](digest.md) (~10 min) for the eight wiki-page summaries and the five-move argument.
3. Deep-dive the wiki pages in order via the table below, then check [explainer](explainer.md), [critical_thinking](critical_thinking.md), and [questions](questions.md).

## Read This Folder

- [summary](summary.md) — TL;DR, problem and motivation, ideas, findings, futures.
- [digest](digest.md) — Verbatim-per-bullet condensation of all eight wiki pages.
- [explainer](explainer.md) — Plain-language walkthrough of the method and results.
- [critical_thinking](critical_thinking.md) — Claims vs evidence, novelty, weaknesses, verdict.
- [questions](questions.md) — Retrieval practice questions covering every wiki page.
- [x_post](x_post.md) — The draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview-and-contributions.md) QuOTE: Question-Oriented Text Embeddings — Overview and Contributions | Abstract, contributions, Figure 1 overview |
| [02](wiki/02-related-work.md) Related Work on Retrievers, Rerankers, HyDE, and Asymmetric QA | Dense/sparse, rerankers, ANN vs exact, HyDE, asymmetric QA |
| [03](wiki/03-quote-method-index-and-retrieval.md) QuOTE Method: Index Building and Retrieval | Algorithms 1–2, question generation, embedding, over-retrieve and deduplicate |
| [04](wiki/04-datasets-and-corpus-setup.md) Benchmark Datasets and Corpus Setup | NQ/SQuAD/MultiHop-RAG selection, rejections, C@k/T@k/Full@k |
| [05](wiki/05-evaluation-metrics-and-prompts.md) Evaluation Metrics and Prompt Templates for Question Generation | Part@k, seven evaluation questions, Basic vs Complex prompts |
| [06](wiki/06-retrieval-results-across-models.md) Retrieval Results Across Datasets, Embedding Models, and Question Counts | SQuAD/NQ/MultiHop gains, question counts, embedding models, HyDE comparison |
| [07](wiki/07-deduplication-cost-and-model-analysis.md) Deduplication Cost and Cheaper Generator Models | Deduplication cost, latency vs HyDE, cheap generators, context density |
| [08](wiki/08-limitations-and-future-work.md) Limitations and Future Work | Feedback-driven updates, prompt optimization, hybrid indexing, scaling laws |

## Original Source

- arXiv: [QuOTE: Question-Oriented Text Embeddings](https://arxiv.org/abs/2502.10976)
- Local copy: [source](source/source.md)
