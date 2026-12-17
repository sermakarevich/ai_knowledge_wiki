# **Vector-augmented queries.** Traditional predicates can be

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
