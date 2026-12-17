> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Rethinking Vector Search in Databases with Local Indexes — Intermediate

This page is the working-engineer view of DuckIR, the DuckDB extension described in the paper. It explains why the usual way of adding vector search to a database
causes trouble, how building a small index for each piece of stored data avoids much of that trouble, what the measurements show and do not show, and when the
approach is worth adopting. The basic trade-off to keep in mind is construction and filtering versus plain unfiltered search speed: local indexes are much cheaper to
build and maintain and much stronger on selective filtered queries than a single graph index, but they pay a probing cost on unfiltered queries that a single global
partition index does not pay.

## The problem

Most relational databases now offer vector similarity search by wrapping an external library such as USearch or Faiss, or a graph index such as HNSW, behind `CREATE
INDEX`. The resulting index is a monolithic opaque blob that knows little about the host database's storage layout, its parallel execution model, its buffer
management, or its transaction rules. The authors' central claim is that the four familiar problems — architectural mismatch, expensive ingestion, drift, and
filtered search — are really this single mismatch: the index is designed against the database instead of with it.

Ingestion is the first symptom. Graph indexes such as HNSW and DiskANN consume memory in proportion to their edge structure and can take hours to build on large
collections, whereas an analytical database receives large batches continuously and needs new rows searchable quickly. A global graph index also fights the host on
updates and transactions, because deletions accumulate as tombstones and the graph's entry points and edges go stale as new vectors arrive.

Drift is the second symptom, and it hits partition indexes too. An IVF index divides vectors into clusters represented by centroids trained on early data. When new
embeddings come from a shifted distribution — new topics in a document corpus, for example — those centroids no longer represent the new vectors well. The standard
remedy is to retrain over all vectors and rebuild the global index, which would take the system offline, duplicate background resources, or demand incremental
maintenance with its own execution, storage, and tuning costs.

Filtered, or hybrid, search is the third symptom. Real queries combine `WHERE` predicates with top-$k$ vector search, and no single strategy wins at every
selectivity. Post-filtering searches first and filters afterwards, so it can return fewer than $k$ rows when most rows are filtered out. Pre-filtering evaluates the
predicate everywhere first, but then search can only start after all qualifying rowids are known; in tuple-at-a-time systems that predicate cost can exceed the cost
of the vector scan itself, and in a graph index it triggers expensive backtracking. In-filtering and specialized hybrid indexes help in places, but none of them
covers the whole selectivity range. The problem underneath all of this is that a bolted-on index cannot use the host engine's vectorized predicate evaluation, zone
maps, and morsel parallelism, because it was never designed to share them.

## Main ideas

1. **One local index per row group.** Instead of one global index over the whole table, DuckIR builds one small PDX-based IVF index for each DuckDB row group, the
   horizontal chunk of roughly 120,000 consecutive rows that column stores already use as their unit of storage, compression, statistics, and parallel execution.
   Compared with a global index that must be trained over all $n$ vectors, each local index is trained only over its own row group. All the local indexes are bundled
   into a single logical index created by one `CREATE INDEX` statement, and each worker thread searches the local index of the row group it is currently processing,
   pushing candidates into one shared concurrent top-$k$ heap. The index stops being a separate monolith and becomes per-block metadata built alongside ingestion.

2. **Ingestion-time, drift-resilient construction.** In a columnar store a row group is written once and never changed in place: an update is a delete plus an
   insert, with deletes recorded in an external bitmap. New embeddings therefore land in new row groups, and each new row group gets a local index whose centroids
   are fitted to its own distribution rather than to the table's history. Compared with a global partition that must be retrained over all $n$ vectors when the
   distribution shifts, appending a row group never touches existing local indexes, and infrequent compaction re-indexes only the emptiest row groups. Because every
   row group has the same fixed size, only one row group needs to fit in memory at a time during ingestion, so construction works out of core regardless of total
   data size.

3. **Cheap partition search through PDX and SuperKMeans.** The obvious objection to local indexes is that reaching a given recall requires probing clusters in every
   row group, where a global index probes clusters in only one place. DuckIR answers it by making partition search cheap enough that indexing every row group is
   affordable. PDX stores a partition's vectors in a column-major, per-dimension layout, and its SIMD-friendly kernel abandons a distance calculation as soon as the
   partial distance is unlikely to reach the current top-$k$. SuperKMeans accelerates the $k$-means clustering that creates IVF partitions, using PDX pruning and
   optimized matrix multiplication. Together they make IVF search competitive with HNSW search at a construction cost far below the graph index, which is what makes
   build-on-ingest feasible at all.

4. **Fused, intertwined filtered search with row-group pruning.** In a traditional pre-filtering design, vector search waits until the predicate has been evaluated
   for the whole table. In DuckIR the pushed-down predicate is evaluated by DuckDB's normal vectorized scan, and as soon as a thread has collected the survivors of
   its row group it ranks that group's centroids and probes its best clusters, skipping clusters and whole row groups with no survivors. Zone maps can prune a row
   group before its local index is consulted at all, which matters most when the filter attribute correlates with insertion order, such as time, identifiers, or
   categories. The design is intertwined rather than textbook pre-filtering: when more than a small minority of rows survive, the kernel computes distances over all
   vectors in a probed cluster and applies the selection bitmask instead of branching per row, preserving PDX's sequential access pattern. Extra probe rounds in
   Finalize guarantee $k$ results whenever $k$ qualifying rows exist, compared with post-filtering, which can return fewer than $k$ rows under selective predicates.

5. **Block-chained persistence with tiered out-of-core paging.** Each local index is serialized as one byte stream cut into fixed-size segments, two per DuckDB
   block, chained by next-pointers and recorded in a directory chain that also stores each index's row range. Binding an index loads only the directory plus the
   row-to-cluster mapping and centroids, which must stay in RAM; vector queries then read clusters on demand into evictable buffers. Checkpoints persist only changed
   blocks, and row-group merges or drops rebuild only the affected local indexes, compared with a global index, where any such change complicates the whole
   structure. Out-of-core search combines nearest-neighbor cluster storage order, a tiered cache of hot clusters built on DuckDB's eviction queues, and 1-bit RaBitQ
   sketches (one bit per vector, far smaller than a full vector) that prune clusters without fetching them from disk.

6. **Local indexes as a general lakehouse pattern.** Because per-row-group metadata is small — centroids, cluster assignments, and optionally aggressively quantized
   vectors — it can travel with immutable files such as Parquet, Lance, Vortex, or FastLanes, embedded next to zone maps or stored as a sidecar referenced by an
   Iceberg, Delta, or DuckLake catalog. Any engine reading the format then gains filtered and unfiltered search plus file skipping, without protocol invalidation,
   global rebuilds, or drift. The authors argue the same build-on-ingest, immutability, pruning, and parallel-merge properties extend to per-row-group text indexes
   and geo indexes, making local indexing a general pattern for attaching search to columnar storage rather than bolting on a second specialized database.

## How it works

DuckIR is a C++ DuckDB community extension built on the PDX and SuperKMeans libraries, and it keeps DuckDB's existing vector-search syntax: after `CREATE INDEX i ON
t USING DuckIR(emb)`, a query of the form `SELECT ... ORDER BY array_distance(emb, $q) LIMIT k`, with or without a `WHERE` clause, is rewritten from an exact-search
plan into an index scan. The extension registers an index type and three physical operators for index creation, index scan, and index join.

Creation follows DuckDB's parallel Sink interface. Each thread buffers the rowid and embedding chunks of its current row group — the same row group the storage layer
just wrote, since a DuckDB row group is processed by exactly one thread in vectorized chunks. When the row group is complete, the thread clusters it with
SuperKMeans, assigns vectors to clusters, optionally quantizes them with 8-bit scalar quantization or 4-bit SAQ (both narrower than the raw vectors they replace),
and lays the clusters out in PDX layout. Finalize then registers all the local IVFs as one logical DuckDB index. No thread waits for any other, and freshly loaded
data is indexed while it streams in rather than after a separate bulk build.

Search mirrors that structure. DuckDB's normal scan evaluates the pushed-down predicate, accelerated by zone maps, and feeds surviving rowids to DuckIR. Once a
thread has the survivors of its row group, it builds a selection bitmask, ranks the group's centroids against the query, and probes its $n_{probe}$ best clusters,
pushing candidates into the shared top-$k$ heap. That heap's current $k$-th distance doubles as the global pruning threshold for PDX's dimension pruning, so every
thread's discoveries tighten every other thread's work. If selective filtering leaves the heap short of $k$ results, Finalize schedules further probe rounds until
the heap holds $k$ results or all clusters have been probed. Source then fetches the projected columns for the winning rowids through DuckDB's storage API, so
columns the query does not need are never materialized during search.

Maintenance uses the LIRE protocol from SPFresh to keep each local index synchronized with DuckDB's physical row groups. Only the trailing row group receives new
rows, so DuckIR keeps only that group RAM resident and insertion speed stays constant as the table grows. The bookkeeping is subtle: DuckDB's Insert hook fires at
commit but does not say which physical row group a rowid will land in, so DuckIR merely buffers rowids on insert and synchronizes them into the right local index on
the next lookup. Deletes are registered as tombstones that the pruning kernels skip, compaction happens only when deletions reach a tenth of a row group, and a
row-group merge rebuilds only the affected local indexes.

Persistence and out-of-core execution build on the same alignment. Each local index is a chain of half-block segments, two per DuckDB block, reachable from a
directory chain; binding loads only that directory plus the mapping and centroids, while clusters are paged in on demand. Checkpoints write only changed blocks, and
crash recovery replays the write-ahead log and reconciles the index mirrors with the physical row groups. For data larger than memory, clusters are stored in
nearest-neighbor order so one fetch brings likely-needed clusters together, hot clusters sit in higher eviction queues ahead of cold ones, and 1-bit RaBitQ sketches
(one bit per vector, far smaller than a full vector) let the engine skip fetching a cluster that cannot contain a match — sketches are used only out of core, because
in memory the PDX kernel probes just as fast.

Two transaction limitations follow from the design and matter in production. A transaction does not find its own uncommitted inserts, because hooks fire at commit
and the index holds only the latest committed version. Snapshot visibility is enforced only after search, when winning rowids are fetched under the querying
transaction, so a query can return fewer than $k$ rows if some winners are invisible to its snapshot. Buffering rowids on insert toward a multi-versioned index is
described as ongoing work, as is making the RAM-resident mapping and centroids pageable instead of counting against DuckDB's memory limit without being evictable.

## Evidence

All measurements compare DuckIR local indexes against DuckDB's HNSW-based VSS extension, pgvector's HNSW and IVF indexes, DuckDB exact search, and DuckIR's own
global IVF baseline running through the same PDX pipeline, on collections including Cohere6M, Cohere1M, SIFT5M, and Cohere113M, whose 432 GiB of embeddings exceed
the test machine's memory unlike the smaller in-memory collections. Construction used all available threads, while search figures are single-threaded queries per
second at matched recall unless stated otherwise, so the local-versus-global contrast isolates the effect of splitting the index per row group.

Construction is where the local design wins most clearly. Local indexes build 11–33× faster than DuckDB-VSS HNSW across the tested datasets: on Cohere6M, DuckIR
local indexes finished in 48.2 seconds compared with 1,104.9 seconds for DuckDB HNSW, and compared with 94.5 seconds for DuckIR's own global IVF, while on SIFT5M the
local build took 6.7 seconds compared with 223.9 seconds for DuckDB HNSW. Memory overhead tells the same story: DuckIR's overhead is at most 2% of the vector size,
whereas DuckDB-VSS HNSW overhead exceeds the full vector size on both Cohere6M and SIFT5M; the introduction likewise reports 30–50% less memory overall than the HNSW
extension, and up to 87% less with quantization. The price of many small indexes is more total centroids: on 113M × 1024 embeddings the metadata overhead grows from
roughly 0.01% of data size for a global layout to roughly 0.1% for local indexes, a tenfold relative increase that stays small in absolute terms compared with the
graph overhead it replaces.

Insertion throughput shows the same independence from total size. DuckIR reaches up to 250,000 rows per second on SIFT5M and 12,000 rows per second on Cohere1M, and
that rate does not degrade as the built fraction grows, compared with global HNSW insertion, which slows as the graph grows. On Cohere113M, throughput after the
first row group fills is one to two orders of magnitude higher than DuckDB HNSW and pgvector HNSW insertion into the same growing collection.

Unfiltered search is the honest cost. Local indexes run 10–60% lower single-threaded queries per second than the global IVF baseline at 90% recall, because a local
search must probe its $n_{probe}$ best clusters in every row group whereas the global index probes $n_{probe}$ clusters in total; asymptotically, unfiltered work
grows linearly in the number of row groups for local indexes versus roughly the square root of $n$ for a global IVF. Even so, local indexes match or approach HNSW
throughput at recall up to about 95% compared with the HNSW variants, and DuckIR's global IVF matches or beats those HNSW variants in most datasets, which is the
evidence that PDX-based partition search has closed the historical gap to graph search.

Filtered search reverses the picture. On shuffled data, where the filter has zero correlation with insertion order and zone maps cannot help — the worst case for
this design — DuckIR still delivers roughly 500 queries per second at 90% recall when 1% of rows pass the filter, and about 250 queries per second at the same recall
when 99% pass, compared with DuckDB HNSW post-filtering, which returns fewer than $k$ rows as selectivity tightens, and DuckDB HNSW pre-filtering, which falls one to
two orders of magnitude behind at 3–10 queries per second when half or more of rows pass, because of graph backtracking. The exception is non-selective search at 50%
passing, where pgvector HNSW is the fastest competitor, running 2–3× faster at roughly 90% recall than the DuckIR figures quoted here. Where the filter attribute
follows insertion order, zone-map pruning widens the gap: on Cohere6M with 49 row groups and the same total cluster count as the global baseline, selective range
predicates passing at most 1% of rows make local indexes 5–6× faster than the global index, reaching 1,000 queries per second at 99.9% recall on a single thread
compared with the global index at matched recall.

Profiling and scaling results qualify those gains. DuckDB's query planner overhead caps throughput at roughly 2,000 queries per second overall, tighter at about
1,300 queries per second for the 1,536-dimension OpenAI dataset than for lower-dimensional collections, because planner cost grows with dimensionality. At 0.1%
selectivity, DuckDB's vectorized filtered scan runs 70× faster than PostgreSQL's tuple-at-a-time scan under the same predicate. Filtered parallelism is bounded by
qualifying row groups: at 10% selectivity a range filter explores only 5 row groups in both tested datasets, fewer than the available threads, whereas a random
filter touching all row groups scales better. In construction, 75% of the time goes to $k$-means compared with 18% materializing the index and 8% preprocessing
vectors, which is why running $k$-means on quantized vectors is an active direction.

Quantization and out-of-core results point to the practical defaults. 8-bit scalar quantization shrinks vectors 4× compared with raw 32-bit storage, and SAQ-PDX at 4
bits matches the speed of PDX's optimized 8-bit kernels while using 2× less data than the 8-bit scheme, giving the best size–quality–speed trade-off measured inside
DuckIR; outside the database, at recall below 0.95 the 4-bit RaBitQ baseline takes the upper hand over SAQ-PDX because SAQ preprocessing costs more, whereas above
0.95 SAQ-PDX achieves higher recall than RaBitQ. DuckIR still defaults to the 8-bit scheme, because SAQ is data-dependent and must transform the query separately for
each probed local index. On Cohere113M out of core, removing the 1-bit RaBitQ sketches slows unfiltered search by up to about 30× compared with sketches enabled,
removing the tiered cache slows it by up to 2× compared with the cache active once data spills to disk, and removing the enhanced storage order costs only about 1.1×
compared with the default order, while build time at an 8 GiB memory budget degrades gracefully to 1,721 seconds compared with 1,052 seconds with no memory cap for
the same 8-bit configuration.

## How to apply it

Treat DuckIR as the default shape for vector search inside an analytical database that receives continuous batches, rather than as a faster drop-in replacement for a
global index. If your workload is mostly unfiltered top-$k$ search over a static collection that rarely changes, a global IVF or HNSW index still wins on raw
throughput: the local design pays 10–60% lower unfiltered queries per second than global IVF at 90% recall, and at very large vector counts that probing overhead
grows linearly in row-group count while a global IVF grows far more slowly. The proposed remedy — a coarse global index over local centroids that ranks row groups
and probes them lazily in best-first order, keeping construction and storage local — is described as ongoing work, so check its maturity before betting an
unfiltered-heavy design on it.

Adopt local indexes first where the pain is ingestion, drift, or filtering. If new embeddings arrive continuously, if the embedding distribution shifts over time, or
if queries combine vector search with selective predicates on time, category, or identifier columns that correlate with insertion order, the local design removes
rebuilds, keeps insertion throughput independent of collection size, and lets zone maps skip whole row groups before any vector work happens. That is also the
profile where the evidence is strongest: construction tens of times faster than HNSW at a fraction of the memory, and filtered throughput holding up from 1% passing
rows to 99% passing rows where post-filtering fails outright and pre-filtering falls one to two orders of magnitude behind.

In implementation terms, keep the index attached to the storage unit your engine already trusts. Build the local index inside ingestion so each worker finishes its
own row group without synchronization, store only centroids, assignments, and compact quantized vectors as per-group metadata, and let the shared top-$k$ heap and
the host scan handle parallelism and filtering. Expect to tune $n_{probe}$ per row group rather than globally, since Finalize's extra probe rounds only compensate
after the first pass. Budget memory for the RAM-resident mapping and centroids, which currently cannot be evicted, and verify the transaction semantics against your
requirements: a query may miss its own uncommitted inserts and may return fewer than $k$ visible rows under snapshot isolation, so applications needing strict
snapshot results should filter and refill in the application layer until the multi-versioned index lands.

Finally, project the pattern beyond DuckDB before committing to a second specialized vector database. If your lakehouse files are immutable and chunked — Parquet row
groups, Lance fragments, or similar — per-chunk metadata can travel with the files or sit beside them in the catalog, giving every reading engine search and file
skipping at ingestion speed and without drift. The same reasoning extends to per-chunk text and geo indexes, so the durable lesson for a working engineer is narrower
than any one extension: align the index with the storage and parallelism unit you already have, make partition search cheap enough to build on ingest, and let the
database's own pruning and execution machinery do the filtering work. That is the design to copy, whether or not DuckIR itself is the implementation you ship.
