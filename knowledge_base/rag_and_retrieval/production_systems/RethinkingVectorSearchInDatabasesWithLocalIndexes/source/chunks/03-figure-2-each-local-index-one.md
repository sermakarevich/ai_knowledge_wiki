# **Figure 2: Each local index (one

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
