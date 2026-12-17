# Rethinking Vector Search in Databases with Local Indexes
Source: https://arxiv.org/pdf/2612.21906
Kind: pdf
Fetched: 2026-12-17T09:15:25.327509+00:00
Tool: pdfparse

## **Rethinking Vector Search in Databases with Local Indexes**



Leonardo Kuffo

CWI
Amsterdam, The Netherlands

[lxkr@cwi.nl](mailto:lxkr@cwi.nl)


**Abstract**



Simon van Noort

CWI
Amsterdam, The Netherlands

[simonvannoort@gmail.com](mailto:simonvannoort@gmail.com)



Peter Boncz

CWI
Amsterdam, The Netherlands

[boncz@cwi.nl](mailto:boncz@cwi.nl)



We propose to rethink vector indexing in databases by adapting
vector storage and lookup to the facilities of a DBMS, rather than
bolting a vector library onto it. Concretely, we introduce DuckIR—
a deep database integration of PDX vector indexing in DuckDB
that creates one _local index_ per DuckDB row group. Doing so defeats many standing vector search problems: it achieves efficient
ingestion at any scale, resilience against distribution drift, parallelism of all operations via row groups, and efficient execution of
queries that contain both database and vector predicates. We finally argue that the idea of local indexes could also work for other
data (e.g., text, geo) and could facilitate indexing in Data Lakes.
We open-source DuckIR as a DuckDB community extension at:
[https://github.com/cwida/DuckIR](https://github.com/cwida/DuckIR)


**1** **Introduction**


Vector similarity search (VSS) has become a fundamental workload in data systems of the AI era [27]. In response, virtually every
relational DBMS has become _vector-extended_ . For instance, PostgreSQL via pgvector [15], DuckDB via its VSS extension [8], and
many other commercial systems [29,37]. However, the dominant
integration approach is to _bolt_ _on_ _a_ _vector_ _index_ to the database
(using libraries like USearch [35] or Faiss [7]) by wrapping it behind a CREATE INDEX statement and adapting the system to fit the
index [8,22,29]. Consequently, the index itself remains a decoupled
monolithic, opaque blob that is largely unaware of the database
around it. We identify four problems with this approach:


**Architectural mismatch.** A monolithic index is ignorant of the
storage layout, parallelism model [20], buffer management, and
transactional semantics of its database host. Specifically, database
DML requires concurrency control, isolation, and alignment with
the persistence mechanism of its transaction model. These requirements typically cannot be met by a bolted-on vector library.


**Ingestion** **cost.** The de facto index type for these integrations
is a graph-based vector index (e.g., HNSW [24], DiskANN [10]).
However, these indexes consume memory proportional to their
edge structure and are expensive to build, taking hours for large
datasets [2]. This makes them a poor fit for analytical DBMS, where
large batches of new data arrive continuously and users expect
queries to incorporate them quickly.


**Drift.** The distribution of newly inserted vectors can diverge from
the one on which the index was built [13,26,39]. In the case of


This paper is published under the Creative Commons Attribution 4.0 International
(CC-BY 4.0) license. Authors reserve their rights to disseminate the work on their
personal and corporate Web sites with the appropriate attribution, provided that you
attribute the original work to the authors and CIDR 2027. 17th Annual Conference
on Innovative Data Systems Research (CIDR ’27). January 24-27, Amsterdam, The
Netherlands.



![](../images/source-p1-1.png)

**Figure 1: Local vector indexes: each row group carries its own**
**IVF** **index.** **A** **thread** **evaluates** **the** **pushed-down** **predicate**
**on its row group and immediately searches that row group’s**
**index or skips it entirely when no rows survive (row group 2).**
**Adaptive scan order can intertwine predicate evaluation with**
**vector pruning strategies (PDX). All threads share one con-**
**current top-** _𝑘_ **heap.**


partition-based indexes (e.g., IVF [7]), the centroids that were trained
on early vectors might not represent newer incoming vectors. Similarly, in graph indexes, entry points and edges become stale, while
deletions accumulate as tombstones. Systems therefore perform
regular _full index rebuilds_ which would take the system offline, but
as this is usually not acceptable, they require duplicating resources
to do this in the background. Alternatively, indexes must incorporate incremental maintenance mechanisms that carry execution,
storage, and tuning cost [26,33,39].


**Filtered search.** SQL makes it trivial to combine a top- _𝑘_ vector
similarity search with arbitrary WHERE predicates. These so-called
_hybrid_ queries can be highly selective [12,23]. Two strategies might
be pursued. _Post_ -filtering (i.e., run the index search, then filter)
can fail to produce results on predicates that filter out most rows.
On the other hand, _pre_ -filtering (filter first, then somehow run
the vector search) can only start probing the vector index after
knowing all qualifying rowids, since the search in the vector index
will encounter rowids from all over a table [23]. This imposes a
hard barrier between database execution and index search.


We argue that these are not four independent issues but one:
_the vector index is designed against the database instead of with it_ .
Our solution is to revamp the design of vector indexes. Instead of
maintaining one global index for all vectors, we propose having one
**local index** per _row group_ (Figure 1). A _row group_ is a horizontal
partition of roughly 120K rows that column stores like DuckDB (but
also file formats like Parquet and Lance) already use as their unit of
storage, compression, statistics, and _morsel-driven_ parallelism. Some

CIDR’27, January 24-27, 2027, Amsterdam, The Netherlands Kuffo et al.



native vector systems shard indexes by storage segment for scaleout [4,36]. We take this idea a step further for analytical DBMSs by
treating the index as _per-block metadata_ built alongside ingestion,
pruned with zone maps, searched with morsels, and intertwined
with relational predicate evaluation.

At first glance, a per-row-group local index may seem inefficient,
since many small indexes require probing more partitions than a
single global index to achieve a specific level of _recall_ . However, two
advances help address this: the PDX data layout [18], along with
its dimension-pruning distance kernels, makes probing a cluster
cheap. PDX combined with the SuperKMeans clustering library [17]
made partition-based index search competitive with graph-based
ones while significantly reducing construction costs. This enables
indexing every row group ingested without significant delay. The
compound architectural benefits for data systems are:


- **Parallel** **and** **incremental** **ingestion.** In analytical systems,
row groups are ingested in parallel. Using local vector indexes,
each thread indexes and quantizes its own row group, effectively
integrating index construction into the data ingestion pipeline.

- **Out-of-core execution.** Local indexes are built and searched
one at a time, enabling out-of-core execution regardless of data
size, as row groups contain a fixed amount of data.

- **Drift resilience.** In columnar stores, a row group tends to be
written once and never changed (update=delete+insert; deletes
go into an external bitmap). As new vector embeddings with
potential drift are inserted, they land in new row groups whose
local indexes fit the shifted distribution. As a result, regular
expensive global rebuilds to combat drift are no longer necessary.

- **Intertwined filtered vector search.** Analytical databases pushdown predicates into scans where they are efficiently evaluated
using vectorized execution [3]. Depending on predicate selectivity, we can adapt the execution order and intertwine PDX-based
pruning with predicate evaluation. Also, using min/max zone
maps on structural predicates, we can sometimes prune row
groups such that a local index search is skipped entirely.

- **Lake-Friendly.** Row groups are the natural unit for intra-query
parallelism, out-of-core processing, and (eventually) data lakes,
where per-row-group index metadata can travel with immutable
files. We believe our local index design can extend to columnar
file formats (Vortex, Lance, FastLanes), data lakes (Delta/Iceberg,
DuckLake), and other index types (text, geo).


We built this architecture as **DuckIR** [1], an open-source DuckDB
extension, and report on its design and evaluation. DuckIR constructs indexes up to 30× faster than DuckDB’s HNSW-based VSS
extension using 30–50% less memory (up to 87% less with quantization), delivers competitive unfiltered search throughput, and
dominates on highly selective filtered queries, where many SOTA
approaches for filtered search fail [12]. DuckIR is fully integrated
with DuckDB’s query execution, predicate pushdown, out-of-core
query processing, checkpoints, and crash recovery. DuckIR is available as a DuckDB community extension [2] .


[1https://github.com/cwida/DuckIR](https://github.com/cwida/DuckIR)
[2https://duckdb.org/community_extensions/extensions/duckir](https://duckdb.org/community_extensions/extensions/duckir)



**2** **Background**


**Partition** **vs.** **graph** **indexes.** Approximate VSS indexes avoid
computing the distance from the query to every vector in the collection by routing queries to their nearest neighbors. Search _quality_
is measured with _recall_ : the proportion of retrieved neighbors that
are true nearest neighbors of the query. Graph-based indexes such
as HNSW [24] greedily traverse a hierarchical proximity graph.
Graph indexes deliver the highest search throughput but are slow
to build, expensive to update, and memory-hungry [2]. On the other
hand, partition-based indexes such as IVF [7] cluster the vectors
(with _𝑘_ -means) into partitions represented by centroids. In IVF,
a search first ranks centroids by their distance to the query and
probes only the n_probe closest partitions. IVF indexes are faster
to build and update while consuming far less memory than graph
indexes. However, they suffer from lower query throughput [7].


**PDX and SuperKMeans.** Recently, partition-based indexes have
become competitive with graph-based ones in query throughput [13,
18]. PDX [18] is a data layout that stores the vectors of a partition
in a column-major, per-dimension layout, enabling _dimension prun-_
_ing_ within a SIMD-friendly distance-calculation kernel. The idea
behind dimension pruning is to abort a distance calculation for a
vector as soon as its partial distance is deemed unlikely to reach the
current top- _𝑘_ . On the other hand, SuperKMeans [17] accelerates
the creation of IVF indexes ( _𝑘_ -means clustering) by also using PDX
and pruning, exploiting highly optimized matrix multiplication
(GEMM) kernels. Together, they make IVF competitive with HNSW
search at over 50× lower construction cost. Furthermore, scalar
quantization to 8-bit integers (SQ8) shrinks vectors 4× and speeds
up SIMD kernels, at a small recall cost. SAQ compresses vectors 8×
by dynamically allocating bits, assigning wider bit-widths to more
important dimensions [21]. SAQ is the SOTA in terms of recall vs.
compression [14]. In DuckIR, we have made SAQ competitive in
scan speed by adapting it to work with PDX’s pruning.


**DuckDB execution and storage.** DuckDB [31] organizes tables
into _row_ _groups_ of up to 122 880 rows. Within each row group,
data is stored in a columnar fashion, with min-max statistics (zone
maps) per column. In DuckDB, query execution uses morsel-driven
parallelism [20], where the row group serves as the morsel: each row
group is processed by exactly one thread (a property our operators
exploit), in vectorized chunks of 2048 rows.


**Vector-augmented queries.** Traditional predicates can be combined with vector search through different strategies: _pre-filtering_
(evaluate the predicate first, then search only the surviving vectors), _post-filtering_ (vector search first, then filter the top- _𝑘_ results),
_in-filtering_ (filter during index traversal), or by utilizing specialized
hybrid indexes designed for specific attributes and types [10,28]. No
single approach wins across selectivities [12]. Post- and in-filtering
degrade or fail on highly selective predicates. Pre-filtering can handle highly selective predicates but incurs the cost of evaluating the
predicate on all rows. This cost can exceed that of a vector index
scan, particularly in systems that do tuple-at-a-time processing [23].
However, an analytical engine that uses vectorized evaluation of
filters and zone maps can significantly reduce this cost. JOINs can
also be vector-augmented [38] (e.g., a LATERAL JOIN between two
tables based on the similarity of their embeddings).

Rethinking Vector Search in Databases with Local Indexes CIDR’27, January 24-27, 2027, Amsterdam, The Netherlands



**3** **Local Vector Indexes**


The core design decision of DuckIR is to align the index with the
storage and parallelism unit of the system. We do so by creating
one local IVF index per row group (Figure 1), bundled into a single
logical database index created with a CREATE INDEX statement.
In Section 5, we compare our approach with a _global_ IVF over all
vectors, integrated through the same pre-filtering pipeline. We now
examine the advantages and limitations of local indexes.


**Construction becomes part of ingestion.** _𝑘_ -means clustering
with Lloyd’s algorithm costs _𝑂_ ( _𝑛𝑐𝑑_ ) for _𝑛𝑑_ -dimensional vectors
and _𝑐_ clusters. A global index conventionally uses _𝑐_ ≈ ~~[√]~~ _𝑛_ clusters [7], while a local index clusters each row group independently
with a _𝑐_ [′] ≪ _𝑐_ per group. This process is _embarrassingly parallel_,
as each thread clusters the row group it just ingested without synchronization. This means that freshly loaded data can be indexed
while it streams in, and appending new row groups never touches
existing local index states. Additionally, index construction can go
beyond memory, as only one row group needs to be in memory
at a time. Note that many small indexes will store more centroids
in total, resulting in larger metadata. In 113M × 1024 embeddings,
index overhead grows from ∼0.01% to ∼0.1% of the data size.


**Drift** **resilience.** When the embedding distribution shifts over
time (e.g., new topics in a document corpus), a global partitioning
degrades and must be retrained over all _𝑛_ vectors [26,39]. Local
indexes naturally handle drift between row groups, as each new
row group gets centroids fitted to its own distribution. Furthermore, drift occurring within one row group of ∼120K consecutive
vectors is handled by that group’s own clustering. As a result, the
degradation cliff that forces global rebuilds is eliminated since the
local index quality stays stable. Note that in columnar stores, row
groups are usually immutable and appends create new row groups.
Infrequent compaction of deleted rows rewrites the few most empty
row groups, which triggers re-indexing of that data only (cheap
thanks to SuperKMeans).


**Intra-query parallelism.** In traditional pre-filtering, vector search
starts only after the predicate has been evaluated for every tuple.
In PostgreSQL, predicate evaluation is a bottleneck of filtered VSS
queries [23]. With local indexes, filtering and index search _fuse_ . A
thread filters its row group and immediately searches its local index,
pushing candidates into a shared top- _𝑘_ heap (Figure 1). As a result,
vector search inherits morsel-driven parallelism.


**Row group pruning.** DuckDB already skips row groups whose
zone maps prove that no row can satisfy the predicate. Local indexes
extend this skipping to vector search so that a pruned row group’s
index is never even consulted. This is especially useful when the
filter attribute correlates with insertion order (e.g., time, identifiers,
and categories), which is common in practice and the same correlation that makes zone maps effective. In these scenarios, selective
queries touch only a few local indexes. The same mechanism sets
the ground for out-of-core processing as a thread only needs one
row group’s vectors and index in memory at a time.


**The cost: probing overhead.** Our design hurts the performance
of unfiltered search. If vectors are distributed identically across row
groups, a local search must probe n_probe clusters in _every_ row



group to approach the recall of a global index from n_probe probes
total. This is because nearby vectors that a global index would
co-locate in one cluster are scattered across row groups. In singlethreaded experiments, we measured up to 60% lower throughput
than the global baseline on 1M-vector datasets (Section 5). Asymptotically, however, unfiltered query work grows _linearly_ in the
number of row groups, versus ∼ ~~[√]~~ _𝑛_ for a global IVF. At 1B vectors,
ranking the centroids of all ∼8,100 row groups alone costs millions
of distance computations. Filtered and time-correlated workloads
sidestep this via pruning. Unfiltered workloads in distributed cloud
platforms (e.g., MotherDuck, DuckDB Scales) can distribute a single
query’s work across workers, with each worker processing one or
more row groups. For single-node settings, a natural fix is to create
hierarchy through a coarse global index over all local centroids that
ranks row groups and lets the search probe them lazily (best-first)
while keeping construction, maintenance, and storage strictly local. This two-level design is our path to lakehouse scale without
returning to global indexing (ongoing work).


**4** **DuckIR**


DuckIR is a C++ DuckDB community extension built on the PDX [18]
and SuperKMeans [17] libraries. [3] It registers an index type and three
physical operators (index creation, index scan, and index join). Users
keep DuckDB’s existing VSS syntax: after CREATE INDEX i ON t
USING DuckIR(emb), a query with the shape: SELECT ... ORDER
BY array_distance(emb, $q) LIMIT k; with or without a WHERE
clause, is rewritten by our optimizer rules from an exact-search
plan into an index scan.


**Index creation.** The creation operator implements DuckDB’s parallel Sink interface. Each thread buffers the rowid and embedding
chunks of its current row group. When all the chunks of the row
group arrive, it clusters the buffered row group with SuperKMeans,
assigns vectors to clusters, optionally quantizes the vectors (8-bit
SQ or 4-bit SAQ), and lays the clusters out in the PDX layout. This
pipeline exploits the one-thread-per-row-group guarantee. Finally,
Finalize registers the local IVFs as one logical DuckDB index.


**Filtered** **search.** The filtered index scan implements Sink and
Source. The pushed-down predicate is evaluated by DuckDB’s normal scan (parallel, zone-map-accelerated), which feeds surviving
rowids into our Sink. Once a thread has collected all survivors of
a row group, it builds a selection bitmask, ranks that row group’s
centroids against the query, and probes its n_probe best clusters.
Clusters or whole row groups without surviving rows are skipped.
All threads share one top- _𝑘_ heap whose current _𝑘_ -th distance also
serves as the global pruning threshold for PDX’s dimension pruning
kernels. Because highly selective filters may leave the heap with
fewer than _𝑘_ results after the initial probes, an _iteration_ _mecha-_
_nism_ in Finalize schedules additional probe rounds until either
the heap holds _𝑘_ results or all clusters have been probed. This
guarantees _𝑘_ results whenever they exist and spares users from
hand-tuning n_probe per query. Finally, Source fetches the projected columns for the winning rowids via DuckDB’s storage API
(late materialization inside the operator).


[3https://github.com/cwida/PDX, https://github.com/cwida/SuperKMeans](https://github.com/cwida/PDX)

CIDR’27, January 24-27, 2027, Amsterdam, The Netherlands Kuffo et al.



**Intertwined,** **not** **strictly** **pre-filtered.** Although we evaluate
predicates first, the integration is not textbook pre-filtering. Skipping filtered-out vectors via branching when _>_ 20% of rows survive
would break the sequential, SIMD-friendly access pattern PDX
depends on [18]. When _>_ 20% of rows survive, the kernel starts
distance calculation over all vectors in a probed cluster and applies
the selection bitmask together with adaptive dimension pruning
(Figure 1), resulting in a search whose work adapts to the filter’s
selectivity. The top- _𝑘_ threshold tightens as neighbors are found, so
far-away vectors are abandoned after a few dimensions.


**Maintenance.** Local indexes are maintained alongside the DuckDB
table they index using the LIRE protocol from SPFresh [39]. Each
local index remains synchronized with DuckDB’s physical row
groups. Thanks to local indexes, maintenance is cheap, as only one
row group (i.e., the trailing one) receives new rows. This allows
DuckIR to keep only the trailing row group RAM resident. As a
result, insertion speed remains constant, even in collections larger
than memory. However, bookkeeping mirrors of DuckDB’s physical
row groups is not trivial. Our index is a BoundIndex, meaning it is
tied to table maintenance operations via hooks. The Insert hook
runs on commit and provides our API with the rowids that were
committed. However, it does not tell us _which_ physical rowgroup
the rowid will fall into. To address this, we only buffer rowids on
Insert. The next lookup to the index triggers a synchronization
step (Sync) that materializes the vectors of the buffered rowids into
the local indexes’ mirrors, now that we know their physical row
groups. On the other hand, in the Delete hook, we register these
as tombstones in each local index, which our pruning kernels also
skip adaptively. The local index layout is compacted only when 10%
of a row group’s rows are deleted. In the (rare) case when DuckDB
merges row groups, only the affected local indexes are rebuilt.


**Transactions and concurrency control.** DuckIR supports concurrent writers and readers and leaves transaction management
to DuckDB. The table remains the single source of truth under
DuckDB’s MVCC, while the vector index holds only the latest committed version of the data. Within the index, a readers-writer lock
is held in shared mode by searches and in exclusive mode by Sync,
which reads the table as of the latest commit. Note that changes of
running or rolled-back transactions never reach the vector index
because DuckDB invokes the Insert and Delete hooks at commit
time. This results in a transaction not finding its own uncommitted inserts (limitation). Another limitation of our design is that
snapshot visibility is enforced only after the vector search, when
the operator fetches the top- _𝑘_ rowids through the querying transaction, which discards the rows it cannot see. As a consequence,
fewer than _𝑘_ rows might be returned. Nevertheless, our strategy
of buffering rowids on Insert into a concurrent buffer paves the
way for a multi-versioned index that provides snapshot isolation
(ongoing work).


**Persistence.** DuckDB’s BufferManager persists and reads data
from secondary storage in fixed-size blocks (256 KiB by default).
Before reading, blocks are pinned in memory, guaranteeing they are
not evicted. Unpinning a block allows the DuckDB buffer manager
to evict it under memory pressure using a Least Recently Unpinned
policy across all blocks.



![](../images/source-p4-1.png)

**Figure 2: Each local index (one per row group) is serialized**
**as one byte stream and cut into fixed-size segments (** _𝑆𝑖_ **), two**
**per DuckDB block (** _𝐵𝑖_ **), each pointing to the next. A directory**
**chain records each local index’s segments. Binding the index**
**reads only the directory and each local index’s RAM resident**
**data. Vector queries read clusters (** _𝐶𝑖_ **) on demand into buffers**
**that DuckDB can evict.**


DuckIR adheres to DuckDB BufferManager by storing its index
in DuckDB blocks. Each local index (one per row group) is serialized
into a chain of fixed-size segments (two segments per block), each
pointing to the next. A segment is half a block because of limitations
in DuckDB’s index storage allocator. A directory chain acts as the
index’s entry point, recording each local index’s row range and
every segment in its chain. Figure 2 presents this storage layout,
inspired by the official DuckDB VSS extension. When the index is
bound, DuckIR loads only the data that must remain RAM resident:
row-to-cluster mapping and centroids. This RAM resident data
counts toward DuckDB’s memory limit, but it cannot be evicted
(ongoing work).

DuckDB’s checkpoints persist on disk only the blocks of local
indexes that changed since the last checkpoint. When a checkpoint
merges or drops row groups, we drop and rebuild only the affected
local indexes. On a crash, DuckIR performs WAL recovery and
reconciles its mirrors with DuckDB’s physical row groups.


**Out-of-core.** During ingestion, available memory determines how
many row groups can be indexed concurrently, with each row group
requiring memory proportional to its size. Thus, memory requirements are bounded by the size of a single row group. During search,
clusters are paged and pinned individually as needed (Figure 2) and
spilled under memory pressure. We incorporate three techniques to
leverage the relatively large block size of DuckDB (256 KiB) when
doing out-of-core vector search queries: i) clusters are organized
in nearest-neighbor order [11], so that a single fetch from storage
brings clusters that are potentially needed together for a query.
ii) We maintain an in-memory tiered cache of “hot” clusters using DuckDB’s eviction queues. Hot clusters are clusters that are
frequently queried in the current workload–a common behavior
in vector search workloads [26]. iii) We minimize the number of
clusters fetched by using 1-bit RaBitQ sketches [11].

DuckDB exposes 6 queues for block eviction in managed buffers.
When a block is unpinned, its buffer is added to a default queue, but
its creator can place it in any of the 6 queues. Each queue works
under a Least Recently Unpinned eviction policy. Therefore, if a
block is placed in the 1st eviction queue, DuckDB will only evict
it after having evicted all blocks in the lower queues. This lets us
design a tiered cache, in which clusters that we detect as "hot" based
on their use frequency are placed in a higher eviction queue.

Rethinking Vector Search in Databases with Local Indexes CIDR’27, January 24-27, 2027, Amsterdam, The Netherlands



**Table 1: Vector embedding datasets used for evaluation**
**Name** **Embeddings** **Model** **# Vectors** **Dim.** **Size (GiB)** ↑
Cohere113M [6] Text EmbedV3 [6] 113,522,427 1024 432.97


Cohere6M [6] Text EmbedV3 [6] 6,021,120 768 17.23
arXiv [12] Text StellaENV5 [40] 1,200,000 1024 4.58
Agnews [25] Text MXBAI 769,382 1024 2.93
OpenAI [30] Text OpenAI 500,000 1536 2.86
Cohere1M [6] Text EmbedV3 1,000,000 768 2.86
SIFT5M Image SIFT 4,999,000 128 2.38


Keeping 1-bit RaBitQ codes for every vector helps us determine
with high confidence whether any vector within a cluster can qualify as a nearest neighbor in a (filtered) search [11], allowing us to
prune the entire cluster. Evaluation of sketches is also intertwined
with tombstones. Sketches reside in secondary storage and use a
tiered cache (hot vs. cold) using DuckDB’s eviction queues. Under
memory pressure, our tiered cache design makes DuckDB evict data
in this order: cold clusters (evicted first), hot clusters, cold sketches,
hot sketches (evicted last). Note that PDX-pruning kernels are as
fast as probing the 1-bit sketches, so the sketches are only used
when the vectors live in secondary storage.


**5** **Evaluation**


We run experiments on a Zen 4 CPU (Ryzen 9 7900, 3.7 GHz, 12 cores,
64 GiB RAM) on the datasets presented in Table 1. We compare
DuckIR (local indexes and the global IVF baseline) to DuckDB’s exact search, DuckDB-VSS (HNSW), and PostgreSQL pgvector (HNSW
and IVF), all in-memory. DuckDB exact search performs a bruteforce scan of all vectors in the collection and thus achieves perfect recall. IVF competitors use identical clusters counts (following

_𝑛_
pgvector’s advice of 1000 [clusters up to 1M rows, and] ~~[√]~~ _[𝑛]_ [above 1M),]
and the HNSW competitors use identical construction parameters
(M=16 and ef_construction=128). We report serial throughput
(QPS: queries-per-second) versus _recall@10_ over 1000 queries per
point. _Recall@k_ measures the proportion of true nearest neighbors
(i.e., the ground truth computed with exact search) retrieved among
the top- _𝑘_ results. In IVF indexes, _recall_ can be tuned by varying
the number of clusters probed (n_probe) during search. Similarly,
in HNSW, the ef_search parameter tunes _recall_ . Our benchmarks
extend VectorDBBench and are open-source [4] .


**5.1** **Ingestion speed and memory footprint**


Table 2 shows the index construction time for DuckIR against its
competitors (in seconds). In this experiment, we used all the available threads. The results show that local indexes are 11–33× faster
to build than DuckDB-VSS HNSW. Our biggest dataset (Cohere6M)
is indexed in just 48 seconds versus 18 _minutes_ for HNSW. In all
cases, pgvector HNSW index construction is the slowest. In terms
of memory footprint, the memory overhead of DuckDB-VSS HNSW
in Cohere6M and SIFT5M is more than the size of the vectors themselves. In contrast, DuckIR overhead is at most 2% of the size of the
vectors.


[4github.com/noorts/vss-benchmarks, github.com/noorts/vectordbbench](https://github.com/Noorts/vss-benchmarks)



**Table 2: Index construction time in seconds across datasets.**
**Local indexes outperform all competitors, being up to 33** ×
**faster than DuckDB VSS HNSW (speedup in parentheses). An**
× **indicates that index creation started spilling to disk.**



**5.2** **Unfiltered search**


Figure 3 shows the QPS–recall tradeoff of competitors across datasets
for single-threaded, unfiltered search. DuckIR global IVF _matches or_
_beats_ HNSW variants in most datasets, confirming that PDX-based
IVF closes the gap between IVF and HNSW search speed. On the
other hand, local indexes fall behind the global baseline because
they incur the overhead of probing more clusters, resulting in 10–
60% lower QPS than global IVF at 90% recall. However, we believe
that the data-management advantages of local indexes outweigh
this throughput penalty. Local indexes match or approach HNSW
throughput at recall up to ∼95%. Finally, DuckDB’s exact search
is slower than 1 QPS across datasets, showing the importance of
indexes for high query throughput.


**5.3** **Filtered search**


Figure 4 sweeps the selectivity of a filter with predicates on a column
with a _shuffled_ attribute. A shuffled attribute forces zero correlation
between the filter and insertion order, which is the worst case for
zone maps and row group pruning. pgvector HNSW is the fastest
when 50% of rows pass (2–3× faster at ∼90% recall). However, its
_performance_ degrades with fewer rows passing. DuckDB HNSW
post-filtering _recall_ degrades heavily as fewer rows pass, because it
returns fewer than _𝑘_ rows (post-filtering: the predicate is evaluated
only after the vector search). On the other hand, when half or more
of the rows pass, its pre-filtering mode performance falls behind all
other competitors by one to two orders of magnitude (3–10 QPS)
due to backtracking the HNSW graph. DuckIR delivers ∼500 QPS at
90% recall when 1% of rows pass and still ∼250 QPS when 99% pass.
The pre-filtering penalty on non-selective queries stays moderate
thanks to the intertwined PDX pruning kernel that adapts its work
to selectivity (Figure 1). Note that DuckIR knows the predicate
selectivity of every cluster before starting the vector search on each
local index. In future work, we can leverage this information to
switch between search strategies on a per-cluster basis.


**Row group pruning.** Figure 5 shows how local indexes compare
against the global IVF baseline in Cohere6M (i.e., 49 DuckDB row
groups) when creating the _same_ total number of IVF clusters (23 520).
For this experiment, we use range predicates on insertion-ordered
data where the predicate correlates with row groups (as for timepartitioned data). On selective queries (≤1% pass), local indexes
prune nearly all row groups, achieving 5–6× faster queries than the
global index, reaching _1000 QPS at 99.9% recall on a single thread_,
demonstrating the effectiveness of sharing the storage layout with
robust skipping infrastructure the database already has (zone maps).



**DuckDB** **pgvector** **pgvector** **DuckIR** **DuckIR**

**HNSW** **HNSW** **IVF** **Global IVF** **Local Indexes**

**Cohere6M** 1104.9 × × 94.5 **48.2 (23** × **faster)**
**arXiv** 134.7 188.8 47.5 28.3 **9.9 (14** × **faster)**
**Agnews** 101.0 150.8 26.8 18.3 **8.2 (12** × **faster)**
**OpenAI** 115.4 144.6 19.8 25.2 **11.0 (11** × **faster)**
**Cohere1M** 135.8 162.8 31.4 15.1 **6.5 (21** × **faster)**
**SIFT5M** 223.9 375.3 58.1 7.3 **6.7 (33** × **faster)**



**DuckDB**

**HNSW**



**pgvector**



**HNSW**



**pgvector**



**DuckIR**
**Global IVF**



**IVF**

CIDR’27, January 24-27, 2027, Amsterdam, The Netherlands Kuffo et al.


**Local indexes incur the overhead of probing many smaller indexes. On the other hand, pgvector IVF search performance lags.**
_**Cohere6M shows no show results for pgvector because index construction did not finish**_ **.**


**5.4** **Query Profiling**


Figure 6 shows how each system spends its query time on filtered
searches with range predicates in the Cohere1M dataset. Notably,
DuckDB’s query planner overhead (i.e., parser, binder, and query optimizer) imposes a cap of around 2000 QPS. This overhead increases
with dimensionality. For instance, in OpenAI (1536 dimensions), the
overhead is around 0.75ms per query (capping QPS at ≈1300). At
0.1% selectivity, DuckDB’s vectorized filtered scan (accelerated by
row group pruning) is 70× faster than PostgreSQL’s which works
tuple-at-a-time. Our rowids-to-cluster mapping phase grows with
rows passing the filter. Optimizing this phase is ongoing work. In
DuckDB, “Other” is mostly pipeline setup, while in PostgreSQL it
is allocating and freeing the index scan’s structures.

In terms of index construction, 75% of the time is spent on _𝑘_                                     means, 18% on materializing the index, and 8% on vectors preprocessing (rotation and normalization). In ongoing work, we reduce
the time spent clustering by running k-means on quantized vectors [16].



![](../images/source-p6-1.png)

![](../images/source-p6-2.png)

**different levels of selectivity (0.1%, 1%, 10%, and 50% of rows**
**pass) on shuffled data (i.e., the filter has zero correlation to**
**insertion** **order).** **DuckDB-VSS** **HNSW** **degrades** **with** **selec-**
**tivity due to post-filtering, while pre-filtering degrades per-**
**formance due to graph backtracking. Local indexes achieve**
**similar performance to global IVF. pgvector HNSW filtered**
**search performance degrades when very few rows pass the**
**filter** **because** **its** **iterative** **mechanism** **must** **find** **at** **least** _𝑘_
**results.**


**threaded** **filtered** **search** **with** **range** **filters** **that** **follow** **in-**
**sertion order in the Cohere6M dataset. Local indexes avoid**
**probing indexes pruned by the predicate, improving perfor-**
**mance on highly selective queries.**



![](../images/source-p6-3.png)

**in the Cohere1M dataset. DuckDB’s query planner overhead**
**dominates in DuckIR. However, DuckDB’s vectorized filtered**
**scan is 70** × **faster than PostgreSQL when 0.1% of tuples pass.**


**5.5** **Insertions**


Figure 7 shows single-threaded performance for a stream of insertions on an index built with 10% of the data. The remaining 90% is
inserted in batches of 10 000 rows. Remarkably, DuckIR achieves
orders of magnitude higher insertion throughput, reaching up to
250 000 rows per second on the SIFT dataset and 12 000 in the Cohere1M dataset. More importantly, DuckIR’s ingestion performance
does not degrade with data size, thanks to local indexes. Figure 8
shows this holds even on the Cohere113M dataset, with 432 GiB
of embeddings. In this large-scale experiment, we build the index
with 50% of the data and SQ8 quantization.



![](../images/source-p6-4.png)

Rethinking Vector Search in Databases with Local Indexes CIDR’27, January 24-27, 2027, Amsterdam, The Netherlands



![](../images/source-p7-1.png)

**DuckIR after one row group is full and is one to two orders of**
**magnitude higher than DuckDB HNSW and pgvector HNSW.**
**The spikes in DuckIR reflect insertion performance when a**
**new DuckDB row group starts.**


**threaded) remains high, even when memory is saturated.**


**5.6** **Scaling**


Figure 9 shows DuckIR performance as the number of threads
increases. DuckIR scaling is not linear with respect to DuckDB
threads. This is because all searches are bounded by query planner
overhead. In filtered search, the degree of parallelism depends on
how many row groups satisfy the predicate. As a result, a random
filter whose qualifying rows are from all row groups scales better
than a range filter, whose qualifying row groups are, in the case
of the experiment, fewer than the available threads (i.e., at 10%
rows passing, a range filter explores 5 row groups in both datasets).
For insertions, we measure DuckDB’s parallel INSERT on the table
slowing down with more threads, while DuckIR’s Sync, which
materializes vectors into the vector index, scales 3× with 4 threads.
Improving DuckIR’s scaling is ongoing work.


**5.7** **Quantization Schemes (SAQ-PDX)**


Figure 10 shows the performance curves of our three quantization
methods in DuckIR: Raw (32 bits), SQ8 (scalar quantization of 8
bits), and SAQ-PDX (SAQ quantization of 4 bits accelerated with
PDX’s pruning kernels). Vector quantization reduces data size and
accelerates all queries. Remarkably, SAQ-PDX is as fast as PDX’s
optimized SQ8 distance kernels, while using 2× less data, giving
the best tradeoff among data size, quality, and speed. Figure 11



![](../images/source-p7-2.png)

**threads.** **The** **query** **planner** **overhead** **bounds** **all** **searches.**
**Filtered search cannot parallelize more than the number of**
**row groups that qualify the predicate. Insertions scale the**
**worst because DuckDB’s parallel INSERT on the table slows**
**down as more threads are added.**


compares SAQ-PDX with other quantization techniques in an inmemory IVF index as standalone libraries (without any overhead
from a data system). We compare SAQ-PDX against SAQ (4-bit),
RaBitQ (4-bit), and Raw-PDX as a baseline. For SAQ, we used the
original author’s implementation, and for RaBitQ, we used the
RaBitQ-Library [5] . At recall _<_ 0.95, RaBitQ takes the upper hand.
This is because SAQ’s preprocessing is more expensive than RaBitQ’s, which is proportionally more costly when scanning less
data. However, at higher recall levels, SAQ-PDX wins the data size,
quality, and speed tradeoff, achieving higher recall than RaBitQ.


**Limitations of SAQ.** SAQ is data-dependent, which puts it at a disadvantage compared with RaBitQ when handling drift. In DuckIR,
SAQ circumvents this by using local indexes. However, this requires
transforming the query independently for each local index it must
probe, resulting in query latencies dominated by preprocessing,
which is more expensive in SAQ than in RaBitQ. Both methods
pose challenges for index maintenance. This is because vectors are
encoded as residuals relative to their cluster centroid, requiring
intra-cluster movement to access the raw vectors for re-encoding.
This is inefficient in DuckDB, where the smallest fetching unit from
secondary storage is 256 KiB. This relatively large block size also
inhibits the use of the classic 1-bit RaBitQ estimation followed by
full-precision reranking used in other vector systems [11,34]. This
is because the reranking stage requires random access to vectors
scattered across the table, each requiring fetching the entire vector
block (256 KiB). We have also observed degraded SAQ performance
at dimensionalities _<_ 256. For these reasons, DuckIR currently defaults to SQ8, as we are still evaluating which quantization method
best fits its lightweight ingestion and maintenance.


[5https://github.com/VectorDB-NTU/RaBitQ-Library](https://github.com/VectorDB-NTU/RaBitQ-Library)



![](../images/source-p7-3.png)

CIDR’27, January 24-27, 2027, Amsterdam, The Netherlands Kuffo et al.


**6** **Demonstration**



![](../images/source-p8-1.png)

**SQ8 and SAQ-PDX reduce data size and accelerate queries.**


**methods in an in-memory IVF index outside of a data system.**
**SAQ-PDX takes the upper hand at higher recall levels.**


**Table 3: Ablation study of DuckIR on Cohere113M under dif-**
**ferent memory budgets. DuckIR index build degrades grace-**
**fully** **as** **memory** **budget** **decreases.** **1-bit** **RaBitQ** **sketches**
**contribute the most to high performance.** ↓ **indicates slow-**
**down relative to the search with all optimizations enabled.**

**No cap** **32 GiB** **16 GiB** **8 GiB**



![](../images/source-p8-2.png)

**SQ8**
**PDX**


**SAQ**
**PDX**



Index Build (s) 1052 1068 1133 1721
Unfiltered Search (ms) 28 30 145 348

- NO storage order 29 31 (1.02x ↓) 160 (1.1x ↓) 368 (1.06x ↓)

- NO tiered cache 28 40 (1.3x ↓) 289 (2.0x ↓) 625 (1.8x ↓)

- NO sketches 628 (22.2x ↓) 917 (30.2x ↓) 1408 (9.7x ↓) 1790 (5.1x ↓)

- NO optimizations 1396 (49.2x ↓) 1677 (55.2x ↓) 1981 (13.6x ↓) 2178 (6.3x ↓)

Index Build (s) 896 891 909 1443
Unfiltered Search (ms) 27 28 142 346

- NO storage order 27 28 149 (1.05x ↓) 367 (1.06x ↓)

- NO tiered cache 27 28 254 (1.8x ↓) 610 (1.8x ↓)

- NO sketches 263 (9.8x ↓) 379 (13.6x ↓) 687 (4.8x ↓) 1043 (3.0x ↓)

- NO optimizations 468 (17.4x ↓) 756 (27.0x ↓) 1164 (8.2x ↓) 1400 (4.0x ↓)



**5.8** **Out-of-core**


Table 3 shows an ablation study of the three techniques proposed
in Section 4 to accelerate queries when the vector index does not
fit in memory (i.e., cluster storage order, cluster’s tiered cache with
DuckDB’s eviction queues, and 1-bit RaBitQ sketches). For this
experiment, we used the Cohere113M dataset (113.5M × 1024) under
different memory budgets. Index build time degrades gracefully
when the index no longer fits in memory, thanks to local indexes.
We present the p50 latency of unfiltered search when running
1,000 queries ( _𝑘_ =10, _𝑛_ _ _𝑝𝑟𝑜𝑏𝑒_ =24, 12 threads). 1-bit RaBitQ sketches
contribute the most to high performance. However, at an 8 GiB
budget, the sketches also spill to disk, reducing their gains. Using
a tiered cache helps only when data starts spilling to disk and it
accelerates queries up to 2×. Our design with DuckDB eviction
queues first evicts DuckDB blocks containing infrequently accessed
clusters under memory pressure, rather than the default policy.
Finally, the enhanced storage order brings modest improvements,
simply because the default cluster order returned by SuperKMeans,
used as a baseline, already preserves some spatial cohesiveness.



We will showcase DuckIR live with pre-recorded runs aligned to
the paper’s claims. For this, we are going to use the Cohere6M
dataset preloaded in a DuckDB table. **Experiment 1: Indexing**
**speed.** We race CREATE INDEX in DuckIR against DuckDB VSS’
HNSW. In the demonstration, DuckIR finishes in seconds while
HNSW takes minutes. Next, we issue a bulk INSERT that creates
additional row groups and show that only the new row groups
are clustered. **Experiment 2: Filtered search.** We issue 2 hybrid
queries combining vector search with i) a date range predicate
(≈5% selectivity) and ii) a categorical equality predicate ( _<_ 1%
selectivity). After the queries execute, we show the number of row
groups pruned by zone maps and partitions skipped. Finally, we
run the same queries with DuckDB VSS HNSW, which results in
incomplete results (post-filtering) or slow queries (pre-filtering).


**7** **Beyond DuckIR: Local Indexes**
**for Data Lakes and More**


In this work, we chose to implement our ideas in DuckDB. However,
we believe any storage organized in immutable files with horizontal
chunks can carry local indexes. For instance, Parquet row groups,
Lance fragments [19], Vortex or FastLanes chunks [1]. Note that
a local vector index is small, only consisting of centroids, assignments, and optionally aggressively quantized vectors (e.g., 1-bit
RabitQ [9], 4-bit SAQ-PDX). Hereby, local indexes can be embedded in the file itself next to the zone maps. Alternatively, the local
index can be stored as a sidecar file referenced by the lakehouse
catalog metadata (Iceberg, Delta, DuckLake [32]). Because the data
files are immutable, the local index that enables vector search is
too. Hereby, avoiding protocol invalidation, maintenance overhead,
and drift. Compaction of files might happen, triggering rewrites of
files. However, with local indexes, these vectors can be indexed at
ingestion speed. This sketches a serverless lakehouse VSS architecture where _any_ engine that reads the format gets indexes that can
do efficient (un)filtered vector search and row group pruning (e.g.,
via min-max metadata [41]) as file skipping.

The same argument applies beyond vectors. For instance, perrow-group text indexes (posting lists with corpus statistics merged
at query time) and geo indexes (per-row-group R-trees or S2/H3
sketches) share every property we exploited: build-on-ingest, immutability, pruning, and parallel merge of small per-group results.
Remarkably, local indexing is a general pattern for attaching _search_
to columnar storage using the index as block metadata, _rather than_
_an external library or a second specialized database bolted to the side_ .


**8** **Related Work**


Systems that use a variant of local indexes are Lance (with its
independent segment models) [19] and SingleStore-V [4], which
create a vector index per ingested segment. SingleStore’s vector
API is pluggable; hence, the vector library remains somewhat of
a black box, creating architectural mismatches between host and
index—which, e.g., have different fine-grained I/O- (if any) and
transactional models. It uses pgvector-like post-filtering and also
benefits from segment pruning via min/max zone maps, though over
time it merges segment indexes back into a global LSM tree. On the
other hand, Lance’s mode most similar to DuckIR (i.e., independent

Rethinking Vector Search in Databases with Local Indexes CIDR’27, January 24-27, 2027, Amsterdam, The Netherlands



segment models) treats each index as an independent monolith,
without fully pushing down predicates to the vector search. In
contrast, DuckIR fully skips a local index if a predicate can prune
its row group. Furthermore, the heap built during a search shares
each local index’s search state, improving the speed of all parallel
searches. Lance integrates a vector index with data files and is the
closest in spirit to our vision of local indexes in lakehouses.

There has been research on making global indexes updatable
without degrading search quality and being adaptive to drift (e.g.,
SPFresh [39], Quake [26]). We fully sidestep the maintenance challenge thanks to local indexes. On the other hand, filtered-search
research largely relies on building specialized hybrid indexes [10,28]
or picks strategies by cost model [37]. In contrast, we exploit the
host database vectorized engine to be predicate-agnostic, aligning
with [5,22].


**9** **Conclusion**


We argue that vector search does not have to be a foreign body
inside a database. We introduce DuckIR, a DuckDB extension that
creates one local vector index per row group and integrates PDX
vector search into the system. Local indexes makes vector indexing
as cheap as ingestion (thanks to SuperKMeans), resilient to distribution drift and parallelizable. Furthermore, the deeply integrated
PDX index perfectly fits filtered vector search as it can intertwine arbitrary pushed-down SQL predicates inside its pruning mechanism,
down to skipping whole row groups via zone maps. Remarkably,
local indexes keep search performance competitive with heavier
graph-based indexes thanks to the raw speed of PDX. We think the
local-index pattern generalizes to file formats, data lakes, and other
search modalities.


**References**


[1] Azim Afroozeh and Peter Boncz. 2023. The fastlanes compression layout: De
coding> 100 billion integers per second with scalar code. _PVLDB_ 16, 9 (2023),
2132–2144.

[2] Ilias Azizi, Karima Echihabi, and Themis Palpanas. 2025. Graph-based vector

search: An experimental evaluation of the state-of-the-art. _Proc. SIGMOD_ 3, 1.

[3] Peter Boncz, Marcin Zukowski, and Niels Nes. 2005. MonetDB/X100: Hyper
Pipelining Query Execution. In _Proc. CIDR_ .

[4] Cheng Chen, Chenzhe Jin, Yunan Zhang, Sasha Podolsky, Chun Wu, Szu-Po Wang,

Eric Hanson, Zhou Sun, Robert Walzer, and Jianguo Wang. 2024. Singlestore-v:
An integrated vector database system in singlestore. _PVLDB_ 17, 12 (2024).

[5] Yannis Chronis, Helena Caminal, Yannis Papakonstantinou, Fatma Özcan, and

Anastasia Ailamaki. 2025. Filtered vector search: State-of-the-art and research
opportunities. _PVLDB_ 18, 12 (2025), 5488–5492.

[6] Cohere Labs. 2024. TREC-RAG 2024 Corpus (MSMARCO 2.1) - Encoded with

Cohere Embed English v3). [huggingface.co.](https://huggingface.co/datasets/CohereLabs/msmarco-v2.1-embed-english-v3)

[7] Matthijs Douze, Alexandr Guzhva, Chengqi Deng, Jeff Johnson, Gergely Szilvasy,

Pierre-Emmanuel Mazaré, Maria Lomeli, Lucas Hosseini, and Hervé Jégou. 2025.
The faiss library. _IEEE Transactions on Big Data_ (2025).

[8] [Max Gabrielsson. 2025. DuckDB VSS Extension. github.com/duckdb/duckdb-vss.](https://github.com/duckdb/duckdb-vss)

[9] Jianyang Gao and Cheng Long. 2024. RaBitQ: Quantizing High-Dimensional

Vectors with a Theoretical Error Bound for Approximate Nearest Neighbor Search.
_Proc. SIGMOD_ 2, 3 (2024), 1–27.

[10] Siddharth Gollapudi, Neel Karia, Varun Sivashankar, Ravishankar Krishnaswamy,

Nikit Begwani, Swapnil Raz, Yiyong Lin, Yin Zhang, Neelam Mahapatro, Premkumar Srinivasan, et al. 2023. Filtered-diskann: Graph algorithms for approximate
nearest neighbor search with filters. In _Proc. ACM Web Conference_ . 3406–3416.

[11] Yutong Gou, Silu Huang, Yue Wang, Jianjun Chen, and Cheng Long. 2026. Re
moteANN: A Native Vector Search Engine for Cloud Object Storage. _arXiv_
_preprint arXiv:2610.25172_ (2026).

[12] Patrick Iff, Paul Brügger, Marcin Chrapek, David Kochergin, Maciej Besta, and

Torsten Hoefler. 2025. Benchmarking Filtered Approximate Nearest Neighbor
Search Algorithms on Transformer-based Embedding Vectors. _arXiv preprint_
_arXiv:2507.21989_ (2025).




[13] Elias Jääsaari, Ville Hyvönen, Matteo Ceccarello, Teemu Roos, and Martin

Aumüller. 2025. VIBE: Vector Index Benchmark for Embeddings. _arXiv preprint_
_arXiv:2505.17810_ (2025).

[14] Liuchang Jing, Mingyu Yang, Wentao Li, Lei Li, and Wei Wang. [n. d.]. A Survey

of Vector Quantization for Approximate Nearest Neighbor Search. ([n. d.]).

[15] Andrew Kane. 2026. pgvector: Open-Source VSS for PostgreSQL. [github.com.](https://github.com/pgvector/pgvector)

[16] Leonardo Kuffo and Peter Boncz. 2026. Stop Indexing at Full Precision: Revisiting

Clustering for Vector Embeddings. _arXiv preprint arXiv:2608.14648_ (2026).

[17] Leonardo Kuffo, Sven Hepkema, and Peter Boncz. 2026. A Super Fast K-means

for Indexing Vector Embeddings. _arXiv preprint arXiv:2603.20009_ (2026).

[18] Leonardo Kuffo, Elena Krippner, and Peter Boncz. 2025. PDX: A data layout for

vector similarity search. _Proc. SIGMOD_ 3, 3 (2025), 1–26.

[19] LanceDB. 2025. Lance: Modern Columnar Data Format for ML. [github.com.](https://github.com/lancedb/lance)

[20] Viktor Leis, Peter Boncz, Alfons Kemper, and Thomas Neumann. 2014. Morsel
driven parallelism: a NUMA-aware query evaluation framework for the manycore age. In _Proc. SIGMOD_ . 743–754.

[21] Hui Li, Shiyuan Deng, Xiao Yan, Xiangyu Zhi, and James Cheng. 2025. SAQ:

Pushing the limits of vector quantization through code adjustment and dimension
segmentation. _Proceedings of the ACM on Management of Data_ 3, 6 (2025), 1–25.

[22] Jiayi Liu, Yunan Zhang, Chenzhe Jin, Aditya Gupta, Shige Liu, and Jianguo Wang.

2026. Fast Vector Search in PostgreSQL: A Decoupled Approach.. In _CIDR_ .

[23] Duo Lu, Helena Caminal, Manos Chatzakis, Yannis Papakonstantinou, Yannis

Chronis, Vaibhav Jain, and Fatma Özcan. 2026. An in-depth study of filteragnostic vector search on a postgresql database system:[experiments & analysis].
_Proc. SIGMOD_ 4, 3 (2026), 1–26.

[24] Yu A Malkov and Dmitry A Yashunin. 2018. Efficient and robust approximate

nearest neighbor search using hierarchical navigable small world graphs. _IEEE_
_transactions on pattern analysis and machine intelligence_ 42, 4 (2018), 824–836.

[25] Mixedbread AI. 2024. wikipedia-embed-en-2023-11. [huggingface.co.](https://huggingface.co/datasets/mixedbread-ai/wikipedia-embed-en-2023-11)

[26] Jason Mohoney, Devesh Sarda, Mengze Tang, Shihabur Rahman Chowdhury,

Anil Pacaci, Ihab F Ilyas, Theodoros Rekatsinas, and Shivaram Venkataraman.
2025. Quake: adaptive indexing for vector search. In _19th USENIX Symposium on_
_Operating Systems Design and Implementation (OSDI 25)_ . 153–169.

[27] James Jie Pan, Jianguo Wang, and Guoliang Li. 2024. Survey of vector database

management systems: J. Jie et al. _PVLDB_ 33, 5 (2024), 1591–1615.

[28] Liana Patel, Peter Kraft, Carlos Guestrin, and Matei Zaharia. 2024. Acorn: Perfor
mant and predicate-agnostic search over vector embeddings and structured data.
_Proc. SIGMOD_ 2, 3 (2024), 1–27.

[29] Paweł Pery, Felipe Cardeneti Mendes, and Jakub Lazinski. 2025. Building a Low
Latency Vector Search Engine for ScyllaDB. [scylladb.com.](https://www.scylladb.com/2025/10/08/building-a-low-latency-vector-search-engine/) Accessed: 2026-08-04.

[30] Qdrant. 2024. DBpedia with OpenAI text-embedding-3-large. [huggingface.co.](https://huggingface.co/datasets/Qdrant/dbpedia-entities-openai3-text-embedding-3-large-1536-1M)

[31] Mark Raasveldt and Hannes Mühleisen. 2019. DuckDB: An Embeddable Analyti
cal Database. In _Proc. SIGMOD_ . 1981–1984.

[32] Mark Raasveldt and Hannes Mühleisen. 2025. DuckLake: A Simple Integrated

Lakehouse Format. [https://ducklake.select.](https://ducklake.select)

[33] Aditi Singh, Suhas Jayaram Subramanya, Ravishankar Krishnaswamy, and Har
sha Vardhan Simhadri. 2021. Freshdiskann: A fast and accurate graph-based ann
index for streaming similarity search. _arXiv preprint arXiv:2105.09613_ (2021).

[34] Nathan VanBenschoten. 2026. ANN v3: 200ms p99 Query Latency over 100 Billion

Vectors. Accessed: 2026-12-07. [https://turbopuffer.com/blog/ann-v3](https://turbopuffer.com/blog/ann-v3)

[35] Ash Vardanian. 2023. USearch: Smaller & Faster Single-File Similarity Search

Engine. [https://github.com/unum-cloud/usearch.](https://github.com/unum-cloud/usearch)

[36] Jianguo Wang, Xiaomeng Yi, Rentong Guo, Hai Jin, Peng Xu, Shengjun Li, Xi
angyu Wang, Xiangzhou Guo, Chengming Li, Xiaohai Xu, et al. 2021. Milvus: A
purpose-built vector data management system. In _Proc. SIGMOD_ . 2614–2627.

[37] Chuangxian Wei, Bin Wu, Sheng Wang, Renjie Lou, Chaoqun Zhan, Feifei Li, and

Yuanzhe Cai. 2020. AnalyticDB-V: A Hybrid Analytical Engine Towards Query
Fusion for Structured and Unstructured Data. _PVLDB_ 13, 12 (2020), 3152–3165.

[38] Jiadong Xie, Yingfan Liu, and Jeffrey Xu Yu. 2026. Advances of Query Processing

in Vector Databases. _Proceedings of the VLDB Endowment_ 19, 12 (2026), 4893–4899.

[39] Yuming Xu, Hengyu Liang, Jin Li, Shuotao Xu, Qi Chen, Qianxi Zhang, Cheng

Li, Ziyue Yang, Fan Yang, Yuqing Yang, et al. 2023. Spfresh: Incremental in-place
update for billion-scale vector search. In _Proc. SOSP_ . 545–561.

[40] Dun Zhang, Jiacheng Li, Ziyang Zeng, and Fulong Wang. 2024. Jasper and stella:

distillation of sota embedding models. _arXiv preprint arXiv:2412.19048_ (2024).

[41] Andreas Zimmerer, Damien Dam, Jan Kossmann, Juliane Waack, Ismail Oukid,

and Andreas Kipf. 2025. Pruning in Snowflake: Working smarter, not harder. In
_Proc. SIGMOD_ . 757–770.

