---
type: Research Article
title: Contextual Retrieval in AI Systems \ Anthropic
description: Anthropic's method of prepending a short Claude-written context to each chunk before embedding and BM25 indexing, plus reranking, which cuts failed retrievals by up to 67%.
generated:
  by: claude/claude-sonnet-5-5
  at: 2026-10-05T05:00:00Z
sources:
  - id: original
    resource: https://www.anthropic.com/news/contextual-retrieval
  - id: local-copy
    resource: source/source.md
tags: [rag, retrieval, reranking, prompt-caching, anthropic]
---

# Contextual Retrieval in AI Systems \ Anthropic

Ordinary RAG cuts documents into chunks that lose their surrounding context, so the right chunk is often not found. Contextual Retrieval has Claude prepend a short, chunk-specific context to each chunk before embedding and BM25 indexing, and prompt caching keeps this cheap. Adding a reranker lowers the failed-retrieval rate by 67% in Anthropic's tests.

## How to work through this

Start with the [summary](summary.md) (about 2 minutes), then read the [digest](digest.md) (about 10 minutes), then open the wiki pages below for detail. Finish with the [questions](questions.md) to test yourself.

## Read This Folder

- [Summary](summary.md): plain-language and technical TL;DR, ideas and findings.
- [Digest](digest.md): one-sentence takeaway and key points per wiki page.
- [Explainer](explainer.md): the ideas explained simply.
- [Critical thinking](critical_thinking.md): strengths, limits and open questions.
- [Questions](questions.md): retrieval practice with answers.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-introducing-contextual-retrieval.md) | Why chunking loses context, Contextual Embeddings and Contextual BM25, the 200,000-token skip-RAG rule, prompt caching cost ($1.02 per million tokens), first results (-35%, -49%) |
| [02](wiki/02-further-boosting-performance-with-reranking.md) | Reranking 150 chunks down to 20, the 67% failure-rate reduction (5.7% → 1.9%), latency and cost trade-off, overall findings |

## Original Source

- Original: [Contextual Retrieval in AI Systems \ Anthropic](https://www.anthropic.com/news/contextual-retrieval)
- Local copy: [source/source.md](source/source.md)
