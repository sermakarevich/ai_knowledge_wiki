> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evaluation: threaded filtered search, insertions, scaling, and quantization
**In one sentence:** Local per-row-group indexes let DuckIR skip predicate-pruned row groups, sustain high insertion throughput, and degrade gracefully out of core, while query-planner overhead, the number of qualifying row groups, and quantization preprocessing bound its further scaling.

## Key points
- For threaded filtered search with range filters that follow insertion order in the Cohere6M dataset, local indexes avoid probing indexes pruned by the predicate, improving performance on highly selective queries.
- In the Cohere1M dataset, DuckDB's query planner overhead dominates in DuckIR, but DuckDB's vectorized filtered scan is 70× faster than PostgreSQL when 0.1% of tuples pass.
- DuckIR insertion throughput does not degrade with data size thanks to local indexes, reaching up to 250 000 rows per second on SIFT and 12 000 rows per second on Cohere1M, and holding even on the 432 GiB Cohere113M dataset.
- DuckIR scaling is not linear in the number of DuckDB threads because searches are bounded by query-planner overhead and filtered parallelism is limited to the row groups satisfying the predicate — at 10% rows passing, a range filter explores only 5 row groups in both datasets.
- SAQ-PDX (4-bit SAQ accelerated with PDX pruning kernels) is as fast as PDX's optimized SQ8 distance kernels while using 2× less data, giving the best tradeoff among data size, quality, and speed in DuckIR.
- Outside a data system, at recall < 0.95 RaBitQ takes the upper hand because SAQ preprocessing is more expensive, but at higher recall SAQ-PDX wins the tradeoff and achieves higher recall than RaBitQ.
- On Cohere113M out of core, 1-bit RaBitQ sketches contribute the most to high performance, a tiered cache helps only once data starts spilling to disk (accelerating queries up to 2×), and enhanced storage order brings only modest improvements.

---
## Threaded filtered search with range filters

For threaded filtered search with range filters that follow insertion order in the Cohere6M dataset, local indexes avoid probing indexes pruned by the predicate, improving performance on highly selective queries.

![Threaded filtered search with range filters in Cohere6M](images/source-p6-3.png)

In the Cohere1M dataset, DuckDB's query planner overhead dominates in DuckIR. However, DuckDB's vectorized filtered scan is 70× faster than PostgreSQL when 0.1% of tuples pass.

## 5.5 Insertions

Figure 7 shows single-threaded performance for a stream of insertions on an index built with 10% of the data. The remaining 90% is inserted in batches of 10 000 rows.

> "Remarkably, DuckIR achieves orders of magnitude higher insertion throughput, reaching up to 250 000 rows per second on the SIFT dataset and 12 000 in the Cohere1M dataset. More importantly, DuckIR’s ingestion performance does not degrade with data size, thanks to local indexes."

![Insertion throughput on an index built with 10% of the data](images/source-p6-4.png)

Figure 8 shows this holds even on the Cohere113M dataset, with 432 GiB of embeddings. In this large-scale experiment, the index is built with 50% of the data and SQ8 quantization. The caption fragment notes throughput after one row group is full is one to two orders of magnitude higher than DuckDB HNSW and pgvector HNSW, and that the spikes in DuckIR reflect insertion performance when a new DuckDB row group starts.

![Insertion throughput on Cohere113M](images/source-p7-1.png)

## 5.6 Scaling

Figure 9 shows DuckIR performance as the number of threads increases. DuckIR scaling is not linear with respect to DuckDB threads, because all searches are bounded by query planner overhead. In filtered search, the degree of parallelism depends on how many row groups satisfy the predicate. As a result, a random filter whose qualifying rows are from all row groups scales better than a range filter, whose qualifying row groups are, in the experiment, fewer than the available threads (i.e., at 10% rows passing, a range filter explores 5 row groups in both datasets).

For insertions, DuckDB's parallel INSERT on the table slows down with more threads, while DuckIR's Sync, which materializes vectors into the vector index, scales 3× with 4 threads. Improving DuckIR's scaling is ongoing work.

![DuckIR performance as the number of threads increases](images/source-p7-2.png)

## 5.7 Quantization Schemes (SAQ-PDX)

Figure 10 shows the performance curves of three quantization methods in DuckIR: Raw (32 bits), SQ8 (scalar quantization of 8 bits), and SAQ-PDX (SAQ quantization of 4 bits accelerated with PDX's pruning kernels). Vector quantization reduces data size and accelerates all queries.

> "Remarkably, SAQ-PDX is as fast as PDX’s optimized SQ8 distance kernels, while using 2× less data, giving the best tradeoff among data size, quality, and speed."

![Quantization methods in DuckIR: Raw, SQ8, and SAQ-PDX](images/source-p7-3.png)

Figure 11 compares SAQ-PDX with other quantization techniques in an in-memory IVF index as standalone libraries (without any overhead from a data system): SAQ (4-bit), RaBitQ (4-bit), and Raw-PDX as a baseline. For SAQ, the original author's implementation was used, and for RaBitQ, the RaBitQ-Library. At recall < 0.95, RaBitQ takes the upper hand, because SAQ's preprocessing is more expensive than RaBitQ's, which is proportionally more costly when scanning less data. However, at higher recall levels, SAQ-PDX wins the data size, quality, and speed tradeoff, achieving higher recall than RaBitQ.

![SAQ-PDX compared with other quantization techniques in an in-memory IVF index](images/source-p8-1.png)

### Limitations of SAQ

SAQ is data-dependent, which puts it at a disadvantage compared with RaBitQ when handling drift. In DuckIR, SAQ circumvents this by using local indexes. However, this requires transforming the query independently for each local index it must probe, resulting in query latencies dominated by preprocessing, which is more expensive in SAQ than in RaBitQ.

Both methods pose challenges for index maintenance, because vectors are encoded as residuals relative to their cluster centroid, requiring intra-cluster movement to access the raw vectors for re-encoding. This is inefficient in DuckDB, where the smallest fetching unit from secondary storage is 256 KiB. This relatively large block size also inhibits the use of the classic 1-bit RaBitQ estimation followed by full-precision reranking used in other vector systems, because the reranking stage requires random access to vectors scattered across the table, each requiring fetching the entire vector block (256 KiB). Degraded SAQ performance was also observed at dimensionalities < 256. For these reasons, DuckIR currently defaults to SQ8, as the authors are still evaluating which quantization method best fits its lightweight ingestion and maintenance.

## 5.8 Out-of-core

Table 3 is an ablation study of the three techniques proposed in Section 4 to accelerate queries when the vector index does not fit in memory: cluster storage order, the cluster's tiered cache with DuckDB's eviction queues, and 1-bit RaBitQ sketches. The experiment used the Cohere113M dataset (113.5M × 1024) under different memory budgets, and presents the p50 latency of unfiltered search when running 1,000 queries (k = 10, n_probe = 24, 12 threads). Index build time degrades gracefully when the index no longer fits in memory, thanks to local indexes.

> "1-bit RaBitQ sketches contribute the most to high performance. However, at an 8 GiB budget, the sketches also spill to disk, reducing their gains."

Using a tiered cache helps only when data starts spilling to disk and accelerates queries up to 2×. The design with DuckDB eviction queues first evicts DuckDB blocks containing infrequently accessed clusters under memory pressure, rather than the default policy. The enhanced storage order brings modest improvements, simply because the default cluster order returned by SuperKMeans, used as a baseline, already preserves some spatial cohesiveness.

**Table 3: Ablation study of DuckIR on Cohere113M under different memory budgets.** ↓ indicates slowdown relative to the search with all optimizations enabled.

SQ8 + PDX:

|  | No cap | 32 GiB | 16 GiB | 8 GiB |
|---|---|---|---|---|
| Index Build (s) | 1052 | 1068 | 1133 | 1721 |
| Unfiltered Search (ms) | 28 | 30 | 145 | 348 |
| - NO storage order | 29 | 31 (1.02x ↓) | 160 (1.1x ↓) | 368 (1.06x ↓) |
| - NO tiered cache | 28 | 40 (1.3x ↓) | 289 (2.0x ↓) | 625 (1.8x ↓) |
| - NO sketches | 628 (22.2x ↓) | 917 (30.2x ↓) | 1408 (9.7x ↓) | 1790 (5.1x ↓) |
| - NO optimizations | 1396 (49.2x ↓) | 1677 (55.2x ↓) | 1981 (13.6x ↓) | 2178 (6.3x ↓) |

SAQ + PDX:

|  | No cap | 32 GiB | 16 GiB | 8 GiB |
|---|---|---|---|---|
| Index Build (s) | 896 | 891 | 909 | 1443 |
| Unfiltered Search (ms) | 27 | 28 | 142 | 346 |
| - NO storage order | 27 | 28 | 149 (1.05x ↓) | 367 (1.06x ↓) |
| - NO tiered cache | 27 | 28 | 254 (1.8x ↓) | 610 (1.8x ↓) |
| - NO sketches | 263 (9.8x ↓) | 379 (13.6x ↓) | 687 (4.8x ↓) | 1043 (3.0x ↓) |
| - NO optimizations | 468 (17.4x ↓) | 756 (27.0x ↓) | 1164 (8.2x ↓) | 1400 (4.0x ↓) |

## 6 Demonstration

The authors will showcase DuckIR live with pre-recorded runs aligned to the paper's claims, using the Cohere6M dataset preloaded in a DuckDB table.

- **Experiment 1: Indexing speed.** CREATE INDEX in DuckIR is raced against DuckDB VSS' HNSW. DuckIR finishes in seconds while HNSW takes minutes. Next, a bulk INSERT creates additional row groups and shows that only the new row groups are clustered.
- **Experiment 2: Filtered search.** Two hybrid queries combine vector search with i) a date range predicate (≈5% selectivity) and ii) a categorical equality predicate (< 1% selectivity). After the queries execute, the number of row groups pruned by zone maps and partitions skipped is shown. The same queries run with DuckDB VSS HNSW result in incomplete results (post-filtering) or slow queries (pre-filtering).

## 7 Beyond DuckIR: Local Indexes for Data Lakes and More

The ideas were implemented in DuckDB, but any storage organized in immutable files with horizontal chunks can carry local indexes — for instance, Parquet row groups, Lance fragments, Vortex or FastLanes chunks. A local vector index is small, only consisting of centroids, assignments, and optionally aggressively quantized vectors (e.g., 1-bit RaBitQ, 4-bit SAQ-PDX). It can be embedded in the file itself next to the zone maps, or stored as a sidecar file referenced by the lakehouse catalog metadata (Iceberg, Delta, DuckLake). Because the data files are immutable, the local index that enables vector search is too, avoiding protocol invalidation, maintenance overhead, and drift. Compaction might trigger rewrites of files, but with local indexes these vectors can be indexed at ingestion speed. This sketches a serverless lakehouse VSS architecture where any engine that reads the format gets indexes that can do efficient (un)filtered vector search and row group pruning (e.g., via min-max metadata) as file skipping.

The same argument applies beyond vectors: per-row-group text indexes (posting lists with corpus statistics merged at query time) and geo indexes (per-row-group R-trees or S2/H3 sketches) share every property exploited — build-on-ingest, immutability, pruning, and parallel merge of small per-group results.

> "local indexing is a general pattern for attaching _search_ to columnar storage using the index as block metadata, _rather than_ _an external library or a second specialized database bolted to the side_."

## 8 Related Work

Systems that use a variant of local indexes are Lance (with its independent segment models) and SingleStore-V, which create a vector index per ingested segment. SingleStore's vector API is pluggable; hence, the vector library remains somewhat of a black box, creating architectural mismatches between host and index — which, e.g., have different fine-grained I/O- (if any) and transactional models. It uses pgvector-like post-filtering and also benefits from segment pruning via min/max zone maps, though over time it merges segment indexes back into a global LSM tree.

Lance's mode most similar to DuckIR (i.e., independent segment models) treats each index as an independent monolith, without fully pushing down predicates to the vector search. In contrast, DuckIR fully skips a local index if a predicate can prune its row group. Furthermore, the heap built during a search shares each local index's search state, improving the speed of all parallel searches. Lance integrates a vector index with data files and is the closest in spirit to the vision of local indexes in lakehouses.

**Covers:** Section 5 (threaded filtered search fragment) through 5.5 Insertions, 5.6 Scaling, 5.7 Quantization Schemes (SAQ-PDX), 5.8 Out-of-core (Table 3), 6 Demonstration, 7 Beyond DuckIR: Local Indexes for Data Lakes and More, and 8 Related Work (partial) — evaluation: ingestion, unfiltered and threaded filtered search with range filters, profiling, insertions, scaling, and quantization.
