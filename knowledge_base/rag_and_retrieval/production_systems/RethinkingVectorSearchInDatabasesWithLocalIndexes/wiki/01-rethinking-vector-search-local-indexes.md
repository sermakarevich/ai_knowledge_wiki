> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Rethinking Vector Search in Databases with Local Indexes

**In one sentence:** Instead of bolting a monolithic vector library onto a DBMS, DuckIR adapts vector storage and lookup to DBMS facilities by building one PDX-based local IVF index per DuckDB row group, which simultaneously addresses ingestion cost, distribution drift, parallelism, and hybrid database-plus-vector queries.

## Key points

- The dominant integration approach bolts a vector index library such as USearch or Faiss onto the database behind a `CREATE INDEX` statement, leaving the index a "decoupled monolithic, opaque blob that is largely unaware of the database around it."
- The authors argue the four standing problems — architectural mismatch, ingestion cost, drift, and filtered search — are one problem: "the vector index is designed against the database instead of with it."
- The proposed alternative is one local index per row group, where a row group is a horizontal partition of roughly 120K rows that column stores such as DuckDB, Parquet, and Lance already use as their unit of storage, compression, statistics, and morsel-driven parallelism.
- Local indexes make ingestion parallel and incremental: each thread indexes and quantizes its own row group, and because row groups have fixed size, local indexes are built and searched one at a time for out-of-core execution regardless of data size.
- Drift resilience comes from columnar write-once row groups: new embeddings land in new row groups whose local indexes fit the shifted distribution, so "regular expensive global rebuilds to combat drift are no longer necessary."
- Filtered search is intertwined with scan execution: predicate selectivity adapts the execution order between PDX pruning and predicate evaluation, and min/max zone maps can prune a row group so its local index search is skipped entirely.
- PDX's dimension-pruning kernels plus SuperKMeans clustering make partition-based (IVF) search competitive with graph-based search at over 50× lower construction cost, which is what makes indexing every ingested row group feasible.
- DuckIR, the open-source DuckDB community extension implementing this design, constructs indexes up to 30× faster than DuckDB's HNSW-based VSS extension using 30–50% less memory (up to 87% less with quantization), delivers competitive unfiltered throughput, and dominates on highly selective filtered queries.

---

## The bolted-on index and its four problems

Vector similarity search (VSS) has become a fundamental workload in data systems of the AI era, and virtually every relational DBMS has become _vector-extended_ — PostgreSQL via pgvector, DuckDB via its VSS extension, and many commercial systems. But the dominant approach wraps external libraries (USearch, Faiss) behind `CREATE INDEX` and adapts the system to fit the index. The paper identifies four problems:

| Problem | Mechanism | Consequence |
|---|---|---|
| **Architectural mismatch** | A monolithic index is ignorant of the storage layout, parallelism model, buffer management, and transactional semantics of its host; database DML requires concurrency control, isolation, and alignment with the transaction persistence model | Requirements "typically cannot be met by a bolted-on vector library" |
| **Ingestion cost** | De facto graph indexes (HNSW, DiskANN) consume memory proportional to their edge structure and are expensive to build, "taking hours for large datasets" | Poor fit for analytical DBMSs where large batches arrive continuously and queries must incorporate them quickly |
| **Drift** | New vectors diverge from the built distribution: IVF centroids go stale, graph entry points and edges go stale, deletions accumulate as tombstones | Regular full index rebuilds (which would take the system offline), duplicated background resources, or incremental maintenance with execution, storage, and tuning cost |
| **Filtered search** | SQL trivially combines top-$k$ vector search with arbitrary `WHERE` predicates into highly selective _hybrid_ queries | Post-filtering "can fail to produce results" when most rows are filtered out; pre-filtering imposes "a hard barrier" because the index search encounters rowids from all over a table and can only start after all qualifying rowids are known |

> "We argue that these are not four independent issues but one: _the vector index is designed against the database instead of with it_."

For partition-based indexes specifically: "the centroids that were trained on early vectors might not represent newer incoming vectors."

## One local index per row group

Instead of one global index for all vectors, the paper proposes one **local index** per _row group_ (Figure 1). A row group is "a horizontal partition of roughly 120K rows that column stores like DuckDB (but also file formats like Parquet and Lance) already use as their unit of storage, compression, statistics, and _morsel-driven_ parallelism." Native vector systems already shard indexes by storage segment for scale-out; the paper takes this further for analytical DBMSs "by treating the index as _per-block metadata_ built alongside ingestion, pruned with zone maps, searched with morsels, and intertwined with relational predicate evaluation."

![Figure 1: Local vector indexes — each row group carries its own IVF index; a thread evaluates the pushed-down predicate on its row group and immediately searches that row group's index or skips it entirely when no rows survive (row group 2); all threads share one concurrent top-k heap](images/source-p1-1.png)

The obvious objection — many small indexes must probe more partitions than one global index to reach a specific _recall_ — is answered by PDX and SuperKMeans (below): PDX's dimension-pruning distance kernels make probing a cluster cheap, and together they "made partition-based index search competitive with graph-based ones while significantly reducing construction costs," enabling indexing of every ingested row group "without significant delay."

The claimed compound benefits:

- **Parallel and incremental ingestion.** Row groups are ingested in parallel; each thread indexes and quantizes its own row group, integrating index construction into the ingestion pipeline.
- **Out-of-core execution.** Local indexes are built and searched one at a time, enabling out-of-core execution "regardless of data size, as row groups contain a fixed amount of data."
- **Drift resilience.** In columnar stores a row group is written once and never changed (update = delete + insert; deletes go into an external bitmap). Drifted embeddings land in new row groups whose local indexes fit the new distribution.
- **Intertwined filtered vector search.** Analytical databases push predicates into scans evaluated with vectorized execution; execution order adapts to predicate selectivity, intertwining PDX-based pruning with predicate evaluation, and min/max zone maps on structural predicates can prune row groups so a local index search is skipped entirely.
- **Lake-friendly.** Per-row-group index metadata can travel with immutable files; the design is argued to extend to columnar formats (Vortex, Lance, FastLanes), data lakes (Delta/Iceberg, DuckLake), and other index types (text, geo).

## DuckIR: the claimed results

The architecture is implemented as **DuckIR**, an open-source DuckDB extension (https://github.com/cwida/DuckIR). The introduction reports:

- Index construction up to **30× faster** than DuckDB's HNSW-based VSS extension;
- **30–50% less memory**, and **up to 87% less with quantization**;
- **Competitive unfiltered** search throughput;
- **Dominates on highly selective filtered queries**, "where many SOTA approaches for filtered search fail";
- Full integration with DuckDB's query execution, predicate pushdown, out-of-core query processing, checkpoints, and crash recovery.

The abstract frames the general claim: "We finally argue that the idea of local indexes could also work for other data (e.g., text, geo) and could facilitate indexing in Data Lakes."

## Background: partition vs. graph indexes, PDX, and DuckDB row groups

**Partition vs. graph indexes.** Search _quality_ is measured with _recall_: "the proportion of retrieved neighbors that are true nearest neighbors of the query." Graph-based indexes such as HNSW greedily traverse a hierarchical proximity graph and "deliver the highest search throughput but are slow to build, expensive to update, and memory-hungry." Partition-based indexes such as IVF cluster vectors with $k$-means into partitions represented by centroids; a search ranks centroids by distance to the query and probes only the `n_probe` closest partitions. IVF indexes are "faster to build and update while consuming far less memory than graph indexes" but historically "suffer from lower query throughput."

**PDX and SuperKMeans.** PDX stores a partition's vectors in a column-major, per-dimension layout enabling _dimension pruning_ in a SIMD-friendly kernel: abort a distance calculation "as soon as its partial distance is deemed unlikely to reach the current top-$k$." SuperKMeans accelerates IVF creation ($k$-means clustering) using PDX pruning and optimized matrix multiplication (GEMM) kernels. "Together, they make IVF competitive with HNSW search at over 50× lower construction cost." Quantization options quantified in the chunk:

| Scheme | Compression | Notes |
|---|---|---|
| SQ8 (scalar quantization to 8-bit integers) | shrinks vectors 4× | Speeds up SIMD kernels "at a small recall cost" |
| SAQ | compresses vectors 8× | Dynamically allocates bits, wider bit-widths to more important dimensions; "the SOTA in terms of recall vs. compression"; DuckIR adapts SAQ to PDX pruning to make it competitive in scan speed |

**DuckDB execution and storage.** DuckDB organizes tables into row groups of up to **122,880 rows**, stored columnarly with min-max statistics (zone maps) per column. Query execution uses morsel-driven parallelism where the row group is the morsel: "each row group is processed by exactly one thread (a property our operators exploit), in vectorized chunks of 2048 rows." This is the execution unit the local-index design aligns with — one thread per row group, its own local index, and one shared concurrent top-$k$ heap (Figure 1 caption).

**Covers:** Abstract, §1 Introduction, and the opening of §2 Background ("Partition vs. graph indexes," "PDX and SuperKMeans," and "DuckDB execution and storage") — Kuffo, van Noort & Boncz (CWI), CIDR '27.
