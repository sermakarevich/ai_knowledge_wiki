---
type: index
title: 'Auctus: A Dataset Search Engine for Data Discovery and Augmentation'
description: Folder guide to Auctus, a content-based dataset search engine with spatial, temporal, join, and union queries plus configurable augmentation materialization.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-14T12:12:02Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2102.05716
  - id: local-copy
    resource: source/source.md
tags: [dataset-search, data-discovery, data-augmentation, spatial-temporal-search]
---

# **Auctus: A Dataset Search Engine for** **Data Discovery and Augmentation**

This folder distills Castelo et al. (https://arxiv.org/abs/2102.05716) on Auctus, an open-source dataset search engine. The core idea: profile actual table contents into Elasticsearch-indexed summaries so users can combine keyword, spatial, temporal, join, and union queries, preview results, and materialize augmented tables.

## How to work through this

- summary (~2 min): start here for the TL;DR, problem, ideas, and findings.
- beginner (~5 min): plain-language walkthrough of profiling, searching, previewing, and combining tables.
- intermediate (~10 min): problem, profiling and indexing, multi-constraint and integration queries, evidence, and how to apply it.
- expert (~10 min): claims vs. evidence, new vs. repackaged, weaknesses, and applicability.
- wiki pages: chunk-level notes in order for overview, interface and use cases, and references.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [Beginner](beginner.md) — plain-steps explanation of collecting, profiling, searching, and downloading tables.
- [Intermediate](intermediate.md) — content-based profiling, query model, sense-making, augmentation, and evidence.
- [Expert](expert.md) — claims vs. evidence, novelty, blind spots, and verdict.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-auctus-overview-data-discovery-augmentation.md) | Abstract through §1 Introduction and §2.1 Auctus Architecture plus opening of §2.2 Auctus User Interface |
| [02](wiki/02-auctus-system-components-user-interface.md) | Figure 3 interface: search filters, result presentation, augmentation interface, upload curation, scalability and APIs, and use cases |
| [03](wiki/03-building-search-engine-for-datasets.md) | References [18]–[27] only; placeholder with no substantive claims |

## Original Source

- arXiv: [**Auctus: A Dataset Search Engine for** **Data Discovery and Augmentation**](https://arxiv.org/abs/2102.05716)
- Local copy: [source/source.md](source/source.md)
