> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Vector-augmented queries and local vector indexes (DuckIR)
**In one sentence:** No single filter strategy wins across selectivities, so DuckIR aligns one local IVF index per row group with the storage and parallelism unit to fuse filtering and search, gain drift resilience and row-group pruning, and accept probing overhead on unfiltered search.
## Key points
- Traditional predicates combine with vector search via pre-filtering, post-filtering, in-filtering, or specialized hybrid indexes, and no single approach wins across selectivities.
- Post-filtering and in-filtering degrade or fail on highly selective predicates, while pre-filtering handles highly selective predicates but must evaluate the predicate on all rows, a cost that can exceed a vector index scan in tuple-at-a-time systems.
- DuckIR creates one local IVF index per row group, bundled into a single logical database index created with a `CREATE INDEX` statement, aligning the index with the storage and parallelism unit of the system.
- Local construction is embarrassingly parallel and streaming: each thread clusters the row group it just ingested without synchronization, appending new row groups never touches existing local index states, and only one row group needs to be in memory at a time.
- Drift is handled per row group: a global partitioning must be retrained over all *n* vectors when the distribution shifts, while each new row group of ∼120K consecutive vectors gets centroids fitted to its own distribution, eliminating the degradation cliff that forces global rebuilds.
- Local indexes fuse filtering and search — a thread filters its row group and immediately searches its local index, pushing candidates into a shared top-*k* heap — and extend zone-map row-group skipping to vector search so a pruned row group's index is never consulted.
- The cost is probing overhead on unfiltered search: up to 60% lower single-threaded throughput than a global baseline on 1M-vector datasets, with unfiltered work growing linearly in the number of row groups versus ∼√*n* for a global IVF.
- DuckIR's filtered scan is intertwined rather than strictly pre-filtered: when >20% of rows survive, the kernel computes distances over all vectors in a probed cluster and applies the selection bitmask with adaptive dimension pruning, preserving PDX's sequential, SIMD-friendly access pattern.
---
## Vector-augmented queries

Traditional predicates can be combined with vector search through different strategies:

| Strategy | Mechanism | Behaviour noted in the chunk |
|---|---|---|
| Pre-filtering | Evaluate the predicate first, then search only the surviving vectors | Can handle highly selective predicates, but incurs the cost of evaluating the predicate on all rows |
| Post-filtering | Vector search first, then filter the top-*k* results | Degrades or fails on highly selective predicates |
| In-filtering | Filter during index traversal | Degrades or fails on highly selective predicates |
| Specialized hybrid indexes | Hybrid indexes designed for specific attributes and types [10,28] | — |

No single approach wins across selectivities [12]. The pre-filtering cost can exceed that of a vector index scan, particularly in systems that do tuple-at-a-time processing [23]; however, an analytical engine that uses vectorized evaluation of filters and zone maps can significantly reduce this cost. JOINs can also be vector-augmented [38], for example a LATERAL JOIN between two tables based on the similarity of their embeddings.

## 3 Local Vector Indexes

> "The core design decision of DuckIR is to align the index with the storage and parallelism unit of the system. We do so by creating one local IVF index per row group (Figure 1), bundled into a single logical database index created with a CREATE INDEX statement."

In Section 5, the authors compare this approach with a *global* IVF over all vectors, integrated through the same pre-filtering pipeline.

![Figure 1](images/source-p4-1.png)

### Construction becomes part of ingestion

*k*-means clustering with Lloyd's algorithm costs *O*(*ncd*) for *n* *d*-dimensional vectors and *c* clusters. A global index conventionally uses *c* ≈ √*n* clusters [7], while a local index clusters each row group independently with *c′* ≪ *c* per group. This process is *embarrassingly parallel*: each thread clusters the row group it just ingested without synchronization. Freshly loaded data can therefore be indexed while it streams in, appending new row groups never touches existing local index states, and index construction can go beyond memory, as only one row group needs to be in memory at a time.

The trade-off is metadata: many small indexes store more centroids in total. In 113M × 1024 embeddings, index overhead grows from ∼0.01% to ∼0.1% of the data size.

### Drift resilience

When the embedding distribution shifts over time (e.g., new topics in a document corpus), a global partitioning degrades and must be retrained over all *n* vectors [26,39]. Local indexes naturally handle drift between row groups, as each new row group gets centroids fitted to its own distribution. Drift occurring *within* one row group of ∼120K consecutive vectors is handled by that group's own clustering. As a result, the degradation cliff that forces global rebuilds is eliminated since local index quality stays stable.

In columnar stores, row groups are usually immutable and appends create new row groups. Infrequent compaction of deleted rows rewrites the few most empty row groups, which triggers re-indexing of that data only — cheap thanks to SuperKMeans.

### Intra-query parallelism

In traditional pre-filtering, vector search starts only after the predicate has been evaluated for every tuple, and in PostgreSQL predicate evaluation is a bottleneck of filtered VSS queries [23]. With local indexes, filtering and index search *fuse*: a thread filters its row group and immediately searches its local index, pushing candidates into a shared top-*k* heap (Figure 1). Vector search thereby inherits morsel-driven parallelism.

### Row group pruning

DuckDB already skips row groups whose zone maps prove that no row can satisfy the predicate. Local indexes extend this skipping to vector search so that a pruned row group's index is never even consulted. This is especially useful when the filter attribute correlates with insertion order (e.g., time, identifiers, and categories) — the same correlation that makes zone maps effective — and in these scenarios selective queries touch only a few local indexes. The same mechanism sets the ground for out-of-core processing, as a thread only needs one row group's vectors and index in memory at a time.

### The cost: probing overhead

The design hurts unfiltered search. If vectors are distributed identically across row groups, a local search must probe *n_probe* clusters in *every* row group to approach the recall of a global index from *n_probe* probes total, because nearby vectors that a global index would co-locate in one cluster are scattered across row groups. In single-threaded experiments, up to 60% lower throughput than the global baseline was measured on 1M-vector datasets (Section 5).

Asymptotically, unfiltered query work grows *linearly* in the number of row groups, versus ∼√*n* for a global IVF. At 1B vectors, ranking the centroids of all ∼8,100 row groups alone costs millions of distance computations. Filtered and time-correlated workloads sidestep this via pruning. Unfiltered workloads in distributed cloud platforms (e.g., MotherDuck, DuckDB Scales) can distribute a single query's work across workers, with each worker processing one or more row groups. For single-node settings, a natural fix is a hierarchy through a coarse global index over all local centroids that ranks row groups and lets the search probe them lazily (best-first) while keeping construction, maintenance, and storage strictly local — a two-level design described as ongoing work and the path to lakehouse scale without returning to global indexing.

## 4 DuckIR

DuckIR is a C++ DuckDB community extension built on the PDX [18] and SuperKMeans [17] libraries. It registers an index type and three physical operators (index creation, index scan, and index join). Users keep DuckDB's existing VSS syntax: after `CREATE INDEX i ON t USING DuckIR(emb)`, a query of the shape `SELECT ... ORDER BY array_distance(emb, $q) LIMIT k;` — with or without a `WHERE` clause — is rewritten by the optimizer rules from an exact-search plan into an index scan.

### Index creation

The creation operator implements DuckDB's parallel Sink interface. Each thread buffers the rowid and embedding chunks of its current row group. When all the chunks of the row group arrive, it clusters the buffered row group with SuperKMeans, assigns vectors to clusters, optionally quantizes the vectors (8-bit SQ or 4-bit SAQ), and lays the clusters out in the PDX layout. This pipeline exploits the one-thread-per-row-group guarantee. Finally, Finalize registers the local IVFs as one logical DuckDB index.

### Filtered search

The filtered index scan implements Sink and Source. The pushed-down predicate is evaluated by DuckDB's normal scan (parallel, zone-map-accelerated), which feeds surviving rowids into DuckIR's Sink. Once a thread has collected all survivors of a row group, it builds a selection bitmask, ranks that row group's centroids against the query, and probes its *n_probe* best clusters. Clusters or whole row groups without surviving rows are skipped. All threads share one top-*k* heap whose current *k*-th distance also serves as the global pruning threshold for PDX's dimension pruning kernels.

Because highly selective filters may leave the heap with fewer than *k* results after the initial probes, an *iteration mechanism* in Finalize schedules additional probe rounds until either the heap holds *k* results or all clusters have been probed. This guarantees *k* results whenever they exist and spares users from hand-tuning *n_probe* per query. Finally, Source fetches the projected columns for the winning rowids via DuckDB's storage API (late materialization inside the operator).

### Intertwined, not strictly pre-filtered

Although predicates are evaluated first, the integration is not textbook pre-filtering. Skipping filtered-out vectors via branching when >20% of rows survive would break the sequential, SIMD-friendly access pattern PDX depends on [18]. When >20% of rows survive, the kernel starts distance calculation over all vectors in a probed cluster and applies the selection bitmask together with adaptive dimension pruning (Figure 1), resulting in a search whose work adapts to the filter's selectivity. The top-*k* threshold tightens as neighbors are found, so far-away vectors are abandoned after a few dimensions.

### Maintenance

Local indexes are maintained alongside the DuckDB table they index using the LIRE protocol from SPFresh [39]. Each local index remains synchronized with DuckDB's physical row groups. Maintenance is cheap because only one row group (the trailing one) receives new rows, allowing DuckIR to keep only the trailing row group RAM resident; insertion speed therefore remains constant, even in collections larger than memory.

Bookkeeping, however, mirrors DuckDB's physical row groups and is not trivial. DuckIR's index is a `BoundIndex`, tied to table maintenance operations via hooks. The Insert hook runs on commit and provides the rowids that were committed, but does not tell which physical row group a rowid will fall into. DuckIR therefore only buffers rowids on Insert; the next lookup to the index triggers a synchronization step (Sync) that materializes the vectors of the buffered rowids into the local indexes' mirrors once their physical row groups are known. In the Delete hook, deletions are registered as tombstones in each local index, which the pruning kernels also skip adaptively. The local index layout is compacted only when 10% of a row group's rows are deleted. In the (rare) case when DuckDB merges row groups, only the affected local indexes are rebuilt.

### Transactions and concurrency control

DuckIR supports concurrent writers and readers and leaves transaction management to DuckDB. The table remains the single source of truth under DuckDB's MVCC, while the vector index holds only the latest committed version of the data. Within the index, a readers-writer lock is held in shared mode by searches and in exclusive mode by Sync, which reads the table as of the latest commit. Changes of running or rolled-back transactions never reach the vector index because DuckDB invokes the Insert and Delete hooks at commit time.

Two limitations follow. A transaction does not find its own uncommitted inserts. And snapshot visibility is enforced only after the vector search, when the operator fetches the top-*k* rowids through the querying transaction, which discards rows it cannot see — so fewer than *k* rows might be returned. Buffering rowids on Insert into a concurrent buffer paves the way for a multi-versioned index that provides snapshot isolation (ongoing work).

### Persistence

DuckDB's BufferManager persists and reads data from secondary storage in fixed-size blocks (256 KiB by default). Before reading, blocks are pinned in memory, guaranteeing they are not evicted. Unpinning a block allows the DuckDB buffer manager to evict it under memory pressure using a Least Recently Unpinned policy across all blocks.

**Covers:** Vector-augmented queries (end of §2); §3 Local Vector Indexes; §4 DuckIR through Persistence.
