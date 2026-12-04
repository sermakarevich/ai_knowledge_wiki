---
type: folder-index
title: "HiChunk: Evaluating and Enhancing Retrieval-Augmented Generation with Hierarchical Chunking"
description: "Index for the HiChunk paper folder: evidence-dense HiCBench benchmark and hierarchical HiChunk chunking with Auto-Merge retrieval."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-17T05:36:42Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2509.11552
  - id: local-copy
    resource: source/source.md
tags: [rag, chunking, hierarchical-retrieval, benchmarks]
---

# HiChunk: Evaluating and Enhancing Retrieval-Augmented Generation with Hierarchical Chunking

This folder distills the HiChunk paper (Tencent Youtu Lab, arXiv:2509.11552), which argues sparse-evidence benchmarks hide chunking quality and proposes the evidence-dense HiCBench plus a hierarchical chunker with query-adaptive Auto-Merge retrieval. Start with the summary for the two-minute picture, then use the digest and wiki pages for method details, evaluation numbers, and appendix prompts.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, main ideas, and key findings.
2. Read [digest](digest.md) (~10 min) for the section-by-section argument in seven moves plus the five-move arc.
3. Go deep in the [wiki pages](#wiki) below in order, then test yourself with [questions](questions.md) and read [critical_thinking](critical_thinking.md) for claims versus evidence.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, findings, future directions.
- [Digest](digest.md) — seven wiki-section condensations plus the argument in five moves.
- [Explainer](explainer.md) — plain-language version of HiCBench and HiChunk.
- [Critical thinking](critical_thinking.md) — claims versus evidence, caveats, and open questions.
- [Questions](questions.md) — ten retrieval-practice Q&As covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-hichunk-overview.md) | Overview: evidence sparsity (Table 1, Figure 1) and HiCBench/HiChunk contributions |
| [02](wiki/02-rag-chunking-related-work.md) | Related work: flat chunkers and benchmarks, HiCBench T0/T1/T2 construction |
| [03](wiki/03-hichunk-methodology.md) | Methodology: iterative inference, Auto-Merge retrieval, datasets and settings |
| [04](wiki/04-rag-pipeline-evaluation.md) | Evaluation: chunking accuracy (Table 3), RAG pipeline (Table 4), token budgets |
| [05](wiki/05-hierarchical-level-and-cost.md) | Ablation: maximum hierarchy depth L1–L4/LA on HiCBench evidence recall |
| [06](wiki/06-references-and-closing.md) | References [17]–[34], LongBench appendix, recall curves, Listing A1 prompt |
| [07](wiki/07-appendix-qa-prompts.md) | Appendix prompts: Listings A2 (QA), A3 (evidence), A4 (segmentation) |

## Original Source

- arXiv: [HiChunk: Evaluating and Enhancing Retrieval-Augmented Generation with Hierarchical Chunking](https://arxiv.org/abs/2509.11552)
- Local copy: [source/source.md](source/source.md)
