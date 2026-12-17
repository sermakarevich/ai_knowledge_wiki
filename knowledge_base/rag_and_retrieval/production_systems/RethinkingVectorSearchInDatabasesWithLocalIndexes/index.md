---
type: index
title: "Rethinking Vector Search in Databases with Local Indexes"
description: "Index for a paper proposing DuckIR, which replaces a monolithic vector index with one small PDX-based local IVF index per DuckDB row group, trading somewhat slower unfiltered search for much faster ingestion-time builds, drift resilience, row-group pruning, and strong filtered search."
generated:
  by: claude/muse-ember-1.1
  at: 2026-12-17T09:58:08Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.21906
  - id: local-copy
    resource: source/source.md
tags:
  - vector-search
  - local-indexes
  - duckdb
  - filtered-search
  - lakehouse
---

# Rethinking Vector Search in Databases with Local Indexes

This folder works through Kuffo, van Noort, and Boncz's argument that a database should not bolt a monolithic vector library onto its storage layer, but instead build one small local index for each chunk of stored data. The proposed design, DuckIR, puts a PDX-based IVF index on every DuckDB row group, so indexes are built during ingestion, new row groups fit new data distributions without global rebuilds, and searches can skip row groups that a condition rules out. The pages below separate that claim's strong evidence on build cost and filtered search from its honest cost on unfiltered search, and trace the paper section by section in the wiki.

## How to work through this (summary ~2 min → beginner ~5 min → intermediate ~10 min → expert ~10 min → wiki pages)

Start with [summary](summary.md) for the whole story, then [beginner](beginner.md) for plain-words definitions, [intermediate](intermediate.md) for the mechanisms and evidence in detail, and [expert](expert.md) for claims versus evidence, limitations, and applicability. Use the wiki pages below to dig into each part of the paper.

## Read This Folder

- [Summary](summary.md) — Two-minute overview: the mismatch of a bolted-on monolithic index, the six main ideas (one local index per row group, ingestion-time drift-resilient construction, cheap partition search through PDX and SuperKMeans, fused filtered search with zone-map row-group pruning, block-chained persistence with tiered out-of-core paging, and local indexes as a general lakehouse pattern), the key findings (11–33× faster builds than DuckDB's HNSW-based VSS extension at at most 2% memory overhead, competitive unfiltered throughput at 10–60% below a global IVF baseline at 90% recall, and dominance on selective filtered queries), suggestions for a two-level hierarchy and future work, and authors and institutions (CWI, CIDR '27).
- [Beginner](beginner.md) — Plain-language walkthrough defining every term it uses in plain words, inline and in its jargon decoder: vector, embedding, distance, query vector, index, row group, local index, DuckIR, DuckDB, graph index, HNSW, condition, thread, parallel work, cluster, centroid, SuperKMeans, PDX layout, quantization, IVF, zone map, sidecar file, data file format, transaction, uncommitted, recall, selectivity, and RAM. It walks through building and using the small indexes step by step, skipping row groups a zone map rules out, and sorting the tests' wins (11–33× faster builds, at most 2% extra memory, fast searches with a condition) from their costs (10–60% slower unfiltered search at 90% recall, and searches that can still miss a transaction's own uncommitted rows).
- [Intermediate](intermediate.md) — Explanation for a working engineer: why a bolted-on global index hurts ingestion, drift, and filtered search; the six main ideas in working terms; how DuckIR keeps DuckDB's `CREATE INDEX` syntax while building per-row-group indexes in parallel, searching through a shared top-$k$ heap with intertwined predicate evaluation, maintaining indexes with the LIRE protocol, and persisting them as chained half-block segments; the full evidence on construction, insertion, unfiltered and filtered search, planner-overhead scaling limits, quantization (SQ8 versus SAQ-PDX), and out-of-core ablations; and when to adopt the local shape instead of a global IVF or HNSW index.
- [Expert](expert.md) — Critical assessment scoped to the summary and wiki: build-cost and memory claims are strong but against a narrow integrated-HNSW baseline rather than DiskANN or a dedicated vector database; unfiltered search is competitive, not superior, and grows linearly in row-group count; filtered search and row-group pruning are the strongest evidence, with a selectivity caveat at about 50% passing; ingestion, drift, and out-of-core results are good trends with partial proof; and what is genuinely new (row group as index unit, fused scan and search) versus repackaged (IVF, PDX, SuperKMeans, quantization, LIRE, zone maps), plus weaknesses, applicability, and a verdict to trial the design where its assumptions hold rather than standardise on it yet.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-rethinking-vector-search-local-indexes.md) | Abstract, §1 Introduction, and the opening of §2 Background ("Partition vs. graph indexes," "PDX and SuperKMeans," and "DuckDB execution and storage"): the bolted-on index and its four problems (architectural mismatch, ingestion cost, drift, and filtered search) as one problem, one local index per roughly 120K-row row group, its claimed compound benefits, and DuckIR's headline results (up to 30× faster construction than DuckDB's HNSW-based VSS extension with 30–50% less memory, up to 87% less with quantization). |
| [02](wiki/02-vector-augmented-queries-and-background.md) | Vector-augmented queries (end of §2), §3 Local Vector Indexes, and §4 DuckIR through Persistence: why no filter strategy (pre-filtering, post-filtering, in-filtering, or specialized hybrid indexes) wins across selectivities, ingestion-time parallel construction, drift resilience per row group, fused filtering and search with zone-map row-group pruning, the probing-overhead cost on unfiltered search, DuckIR's creation and intertwined filtered search (including maintenance and transaction limitations), and persistence. |
| [03](wiki/03-duckir-design-persistence-out-of-core.md) | Figure 2 storage layout, persistence and maintenance, and out-of-core discussion preceding §5, Table 1 datasets, and §5 Evaluation setup through §5.4 Query Profiling: local indexes as chained half-block segments behind a directory chain with only mappings and centroids permanently in RAM, checkpoints and crash recovery, nearest-neighbour cluster order, a tiered hot-cluster cache, and 1-bit RaBitQ sketches, plus ingestion speed and memory footprint (11–33× faster than DuckDB-VSS HNSW at at most 2% overhead), unfiltered search (10–60% below global IVF at 90% recall), filtered search, row-group pruning (5–6× faster on selective insertion-ordered predicates), and profiling. |
| [04](wiki/04-evaluation-filtered-search-scaling.md) | Section 5 (threaded filtered search fragment) through 5.5 Insertions, 5.6 Scaling, 5.7 Quantization Schemes (SAQ-PDX), 5.8 Out-of-core (Table 3), §6 Demonstration, §7 Beyond DuckIR: Local Indexes for Data Lakes and More, and §8 Related Work (partial): insertion throughput that does not degrade with data size, planner-overhead and qualifying-row-group scaling limits, SAQ-PDX versus SQ8 and RaBitQ trade-offs, the Cohere113M out-of-core ablation, the live demonstration plan, and the lakehouse generalisation to per-file local indexes for other formats and modalities. |
| [05](wiki/05-related-work-conclusion-lakehouses.md) | Tail of related work on updatable global indexes and filtered search (SPFresh [39], Quake [26], specialized hybrid indexes [10, 28], cost-model strategy selection [37], and predicate-agnostic alignment [5, 22]), §9 Conclusion on DuckIR, and References [1]–[41]: local indexes sidestep the global-index maintenance challenge, the deeply integrated PDX index intertwines pushed-down SQL predicates down to skipping whole row groups via zone maps, and the pattern's claimed generalisation to file formats, data lakes, and other search modalities. |

## Original Source

- Original paper: [Rethinking Vector Search in Databases with Local Indexes](https://arxiv.org/pdf/2612.21906) (arXiv).
- Local copy: [source/source.md](source/source.md).
