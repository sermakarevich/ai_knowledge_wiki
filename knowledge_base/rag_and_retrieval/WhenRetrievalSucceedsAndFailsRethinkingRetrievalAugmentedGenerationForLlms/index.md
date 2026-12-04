---
type: index
title: When Retrieval Succeeds and Fails: Rethinking Retrieval-Augmented Generation for LLMs
description: Folder index for the survey paper rethinking RAG in the era of strong LLMs — its recall-plus-precision mission, four-module architecture, four failure areas, and three durable application classes.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T05:39:35Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2510.09106
  - id: local-copy
    resource: source/source.md
tags: [rag, retrieval, llm-grounding, long-context]
---

# When Retrieval Succeeds and Fails: Rethinking Retrieval-Augmented Generation for LLMs

This folder distills a position and survey paper that rethinks retrieval-augmented generation now that models like DeepSeek-R1 and Qwen-3 make retrieval look less obviously necessary. Its thesis: retrieval should be gated on model uncertainty, built for high recall plus high precision, and kept for knowledge-intensive, private, and real-time tasks where models alone fall short. Use this index to navigate the summary, digest, explainer, and wiki pages in order.

## How to work through this

- Start with [summary](summary.md) (~2 min) for the TL;DR, problem, main ideas, and findings.
- Then read [digest](digest.md) (~10 min) for the five chunk digests plus the argument in five moves.
- Then go deep in wiki order: [01](wiki/01-overview-mission.md) → [02](wiki/02-rag-architecture-modules.md) → [03](wiki/03-challenges-long-context.md) → [04](wiki/04-applications-conclusion-references.md) → [05](wiki/05-references-tail.md).
- Use [explainer](explainer.md) for the plain-language version, [critical_thinking](critical_thinking.md) for claims-vs-evidence scrutiny, and [questions](questions.md) for retrieval practice.

## Read This Folder

- [Summary](summary.md) — human-readable TL;DR, problem, main ideas, findings, and future directions.
- [Digest](digest.md) — per-chunk digests with verbatim one-sentence takeaways and key points, plus the argument in five moves.
- [Explainer](explainer.md) — plain-language walkthrough: what RAG is, why selective retrieval matters, how the four modules work, and where it applies.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, what is new vs. repackaged, blind spots, applicability, and verdict.
- [Questions](questions.md) — ten retrieval-practice questions with answers covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source, with long version and reply.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview-mission.md) | Overview and mission of RAG: abstract, introduction, and the high-recall plus high-precision mission (through Section 2.1). |
| [02](wiki/02-rag-architecture-modules.md) | RAG architecture modules: indexing (chunking vs. knowledge graphs), three-step retrieval, generation, orchestration, and when-to-retrieve gating. |
| [03](wiki/03-challenges-long-context.md) | Core challenges (complex reasoning, unverified sources, ICL-vs-memory mechanisms), RAG vs. long-context LLMs, applications, and conclusion. |
| [04](wiki/04-applications-conclusion-references.md) | First references block (Cuconasu et al. 2024 through Maynez et al. 2020); no applications or conclusion prose in this chunk. |
| [05](wiki/05-references-tail.md) | References tail: remaining bibliography entries from Nato and Bilotta through Zhou et al. (printed pp. 10–11). |

## Original Source

- arXiv: [2510.09106](https://arxiv.org/abs/2510.09106)
- Local copy: [source.md](source/source.md)
