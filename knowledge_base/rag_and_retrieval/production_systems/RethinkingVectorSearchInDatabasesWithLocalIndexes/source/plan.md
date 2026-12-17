# Plan — Rethinking Vector Search in Databases with Local Indexes

Source: https://arxiv.org/pdf/2612.21906
Kind: pdf
Type: Paper
Research dir: /Users/sergii_makarevych/ai/knowledge/research/RethinkingVectorSearchInDatabasesWithLocalIndexes
Slug: RethinkingVectorSearchInDatabasesWithLocalIndexes

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-rethinking-vector-search-in-databases-with-local | 01-rethinking-vector-search-local-indexes.md | Introduction: problems with bolted-on vector indexes and the local-index-per-row-group idea behind DuckIR. |
| 02-vector-augmented-queries-traditional-predicates | 02-vector-augmented-queries-and-background.md | Vector-augmented queries, partition vs. graph indexes, PDX and SuperKMeans, and DuckDB row-group execution. |
| 03-figure-2-each-local-index-one | 03-duckir-design-persistence-out-of-core.md | DuckIR design, Figure 2 storage layout, maintenance, transactions, persistence, and out-of-core execution. |
| 04-threaded-filtered-search-with-range-filters | 04-evaluation-filtered-search-scaling.md | Evaluation: ingestion, unfiltered and threaded filtered search with range filters, profiling, insertions, scaling, and quantization. |
| 05-there-has-been-research-on-making | 05-related-work-conclusion-lakehouses.md | Related work on updatable and filtered indexes, generalization to data lakes, and conclusion. |
