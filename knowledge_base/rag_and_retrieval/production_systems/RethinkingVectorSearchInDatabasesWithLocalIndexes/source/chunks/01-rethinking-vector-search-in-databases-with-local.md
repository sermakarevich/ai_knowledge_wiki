# **Rethinking Vector Search in Databases with Local Indexes**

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
