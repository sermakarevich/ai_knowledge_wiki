---
type: index
title: "Efficient Exact-Product Grocery Retrieval with Catalog-Preserving Query Adaptation"
description: "Folder index for a paper on exact-product grocery retrieval that freezes clean catalog embeddings and adapts only the shopper-query pathway, with summary, beginner, intermediate and expert readings and wiki pages covering the method, persistent-catalog results, limitations, references and supplementary material."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:52:47Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.20326
  - id: local-copy
    resource: source/source.md
tags:
  - grocery-retrieval
  - image-retrieval
  - catalog-preservation
  - query-adaptation
---

# Efficient Exact-Product Grocery Retrieval with Catalog-Preserving Query Adaptation

This folder distils a paper on finding the exact grocery product a shopper photographed, even when near-identical packages differ only in size, flavor, or recipe. Its central idea is to freeze the clean catalog pictures and adapt only the messy shopper-photo side, so updating the search model does not force every catalog embedding to be rebuilt. Start with the summary, then follow the beginner-to-expert path and use the wiki pages for section-by-section detail.

## How to work through this (summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages)

Read in order: the summary for the whole argument in two minutes, the beginner page for a plain-words walkthrough in about five minutes, the intermediate page for the mechanisms and headline numbers in about ten minutes, and the expert page for a claim-by-claim appraisal in about ten minutes. Use the wiki pages afterwards to inspect the underlying sections, tables, figures, and references.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, main ideas, key findings, future directions, and authors.
- [Beginner](beginner.md) — plain-words explanation with every technical term defined inline and in a jargon decoder.
- [Intermediate](intermediate.md) — the problem, main ideas, how it works, evidence, and how an engineer would apply it.
- [Expert](expert.md) — claims checked against evidence, what is genuinely new, weaknesses, applicability, and verdict.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-exact-product-grocery-retrieval-overview.md) | Title and author block, abstract, §1 Introduction (problem framing, catalog-migration cost, frozen-catalog asymmetric retrieval design, headline results, corpus and benchmark, contributions), and the beginning of §2 Related Work on exact-product recognition in retail and representation and contrastive learning for retrieval. |
| [02](wiki/02-compatible-asymmetric-representations-and-method.md) | Related work on compatible and asymmetric representations and on efficient retrieval and VLM reranking; §3 Method (overview and problem formulation, pretrained representation selection, lightweight query adaptation with a fixed catalog, catalog-space hard negatives, optimization and persistent-index inference); and §4.1 Experimental Setup. |
| [03](wiki/03-open-set-retrieval-persistent-catalog-results.md) | §4.2 Open-Set Retrieval with a Persistent Catalog through §4.3 Serving Efficiency and Catalog Evolution and §4.4 Design Analysis of Catalog Persistence and Rank-One Discrimination, plus the opening of §5 Discussion. |
| [04](wiki/04-limitations-and-conclusion.md) | Discussion, limitations, future work, and §6 Conclusion, followed by the start of the references. |
| [05](wiki/05-references-continuation.md) | Tail of the references list only: the end of one entry followed by references [42] and [43]. |
| [06](wiki/06-supplementary-material.md) | Supplementary Material S1–S10 (Tables S1–S9, Figures S1–S3): dataset construction and open-set evaluation, implementation details, catalog persistence and local exact-PID discrimination, additional retrieval neighborhoods, residual failures and the appearance-only limit, additional-retailer evaluations, serving and catalog-maintenance measurements, optional VLM refinement, multi-object shelf query shift, and the public catalog-growth check. |

## Original Source

- Original paper: [arXiv:2612.20326](https://arxiv.org/pdf/2612.20326)
- Local copy: [source/source.md](source/source.md)
