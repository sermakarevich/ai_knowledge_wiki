> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Rethinking Vector Search in Databases with Local Indexes

Scoped to the provided summary and wiki only: the numbers below are cross-checked where build, filtered-search, insertion, scaling, quantization, and out-of-core results are reported in more than one place, and claims that appear only as future work are treated as such.

## Claims vs. evidence

### Build cost and memory: strong, but against a narrow baseline

- The headline build advantage is real within the test setup: DuckIR local indexes build 11–33× faster than DuckDB-VSS HNSW, e.g. Cohere6M in 48.2s vs 1,104.9s, using all threads on a 12-core Ryzen 9 / 64 GiB machine.
- Memory overhead is likewise stark: at most ~2% of vector size for DuckIR vs HNSW overhead exceeding the vector size itself on Cohere6M and SIFT5M; the introduction's 30–50% less overall and up to 87% less with quantization need reconciling with that 2% figure before quoting either in procurement.
- The comparison does not include DiskANN, a tuned standalone library, or a dedicated vector database; pgvector HNSW is slowest and spills on Cohere6M, and DuckDB-VSS/USearch HNSW is a plausible strawman for build time, so "IVF now beats graphs" is stronger than "DuckIR beats these integrated HNSW extensions."
- The authors' own global IVF built in 94.5s on Cohere6M, only ~2× slower than local indexes, showing most of the gain is PDX/SuperKMeans IVF vs HNSW, not locality itself; locality's unique wins are elsewhere.

### Unfiltered search: competitive, not superior

- Single-threaded local indexes run 10–60% lower QPS than the authors' global IVF at 90% recall, because they must probe `n_probe` clusters in every row group; they only match or approach HNSW throughput up to roughly 95% recall.
- This confirms the narrower claim that PDX-based IVF closes much of the gap to HNSW — the global IVF matches or beats HNSW in most datasets — but it refutes any reading that local indexes are faster for plain top-k.
- Asymptotic work grows linearly in the number of row groups vs ~√n for global IVF; at 1B vectors (~8,100 row groups) centroid ranking alone costs millions of distance computations, and the proposed two-level global-over-local-centroids hierarchy that would fix this is explicitly ongoing, unevaluated work.

### Filtered search and pruning: the strongest evidence, with a selectivity caveat

- On shuffled attributes (worst case for zone maps), DuckIR holds ~500 QPS at 90% recall at 1% selectivity and ~250 QPS at 99%; DuckDB-VSS post-filtering returns fewer than k and pre-filtering falls to 3–10 QPS from graph backtracking, 1–2 orders slower.
- That dominance is not universal: pgvector HNSW is 2–3× faster when ~50% of rows pass at ~90% recall, so DuckIR's intertwined scan wins at high selectivity and under host-engine failure modes, not at every selectivity.
- Row-group pruning is demonstrated under its ideal condition — range predicates correlated with insertion order on Cohere6M, 49 row groups, equal total clusters (23,520) — giving 5–6× over global IVF and 1,000 QPS at 99.9% recall single-threaded; shuffled/random filters get no such benefit, and real benefit depends entirely on data layout correlation.
- The >20%-survivors intertwined mode and the Finalize extra-probe rounds guaranteeing k results are credible mechanisms, but the per-cluster selectivity-based strategy switch is future work, and the 20% threshold is presented as a heuristic, not a tuned cost model.

### Ingestion, drift, and out-of-core: good trends, partial proof

- Insertion throughput (up to 250k rows/s on 128-dim SIFT, 12k/s on Cohere1M) not degrading with size, including on 432 GiB Cohere113M, is consistent with the per-row-group design; absolute rates are batch/single-thread-stream measurements and will not transfer naively to high-dimension or OLTP workloads.
- Drift handling is argued from immutability, not measured with a drifted stream benchmark: new row groups refit centroids, but drift within a shuffled/interleaved 120k row group, tombstone accumulation, and compaction (only at 10% deletions) are not quantified against SPFresh/Quake.
- Out-of-core ablation on Cohere113M supports graceful degradation at an 8 GiB budget (build 1,052s → 1,721s, search 28ms → 348ms), but the gains are concentrated: removing 1-bit RaBitQ sketches costs up to ~30×, tiered cache up to ~2× only once spilling, storage order only ~1.02–1.1× — i.e. sketches, not locality, do most of the work out of core.
- Quantization results are internally conflicted: SAQ-PDX (4-bit) is as fast as SQ8 with 2× less data and beats RaBitQ above 0.95 recall, yet DuckIR defaults to SQ8 because SAQ needs a per-local-index query transform, residual encoding complicates maintenance at 256 KiB blocks, and it degrades below 256 dimensions.

### Scaling and latency: headlines are mostly single-threaded

- DuckDB planner overhead caps throughput near ~2,000 QPS (≈1,300 QPS at 1536 dimensions, ~0.75ms/query), so index-level QPS gains do not translate linearly into threaded serving throughput.
- Filtered parallelism is bounded by qualifying row groups — at 10% range selectivity only 5 row groups are explored — so more threads often idle on exactly the selective queries DuckIR is best at.
- Out-of-core results report p50 latency only; p95/p99, concurrent-writer contention under the Sync exclusive lock, and latency variance from Finalize's extra probe rounds are unreported.

## Genuinely new vs. repackaged

- **Genuinely new as a system design:** making DuckDB's row group — storage, zone-map, compression, and morsel-parallelism unit — the index unit, bundled as one logical `CREATE INDEX`; fusing predicate evaluation, shared top-k heap threshold, PDX dimension pruning, and zone-map skipping in one scan; and the LIRE-style Sync/hook machinery, half-block chained persistence, and tiered-eviction paging that make it a real DuckDB extension rather than a sketch.
- **The reframing is the contribution:** "the index is designed against the database instead of with it" converts four separate problems (build, drift, parallelism, filtering) into one alignment decision, and the lakehouse generalization — centroids/assignments/sketches as per-file metadata or catalog sidecars next to zone maps — is a valuable architectural argument.
- **Repackaged components:** IVF itself, PDX dimension-pruning kernels [18], SuperKMeans [17], SQ8/SAQ/RaBitQ quantization, SPFresh's LIRE protocol, DuckDB zone maps and buffer-manager eviction queues are all prior work; PDX and SuperKMeans carry most of the measured speed.
- **Precedent acknowledged in the paper:** Lance independent segment models and SingleStore-V already build per-segment indexes; DuckIR's delta is deeper predicate pushdown (skip the whole local index), shared heap state across segments, and full host integration — incremental systems novelty, not a new search algorithm.
- **Not yet demonstrated:** the two-level centroid hierarchy, per-cluster strategy switching, MVCC index, pageable RAM-resident metadata, and the lakehouse/text/geo generalizations are proposals; nothing in the evaluation validates them.

## Weaknesses and blind spots

- **Unfiltered scaling is the open wound:** linear-in-row-groups probing makes the design structurally worse precisely for the plain semantic-search case many buyers care about most, and the fix is unbuilt.
- **Correctness gaps for transactional use:** a transaction cannot see its own uncommitted inserts, and snapshot visibility is enforced only after search, so fewer than k visible rows may be returned; this excludes strict read-your-writes / snapshot-isolation serving today.
- **Non-evictable memory:** row-to-cluster mapping and centroids must stay in RAM (counted against DuckDB's limit, currently unevictable), which undermines the out-of-core story for very many row groups and is only promised as future work.
- **Layout dependence:** benefits assume append-mostly, immutable, insertion-ordered columnar data where filters correlate with time/id/category; shuffled, interleaved, frequently updated, or OLTP data (PostgreSQL-style) gets the probing cost without pruning or drift benefits.
- **Evaluation blind spots:** DuckDB-only; single-node; recall@10 over 1,000 queries; mostly single-threaded QPS headlines while planner overhead caps scaling near ~2,000 QPS (≈1,300 QPS at 1536 dims) and filtered parallelism is capped by qualifying row groups (5 row groups at 10% range selectivity); no tail latency, no concurrent-writer contention cost, no crash-recovery fault-injection results, no drift-stream benchmark.
- **Missing competitors:** no Filtered-DiskANN, Acorn, DiskANN, or dedicated vector DB is actually run, despite those being the relevant filtered-search and serving baselines; claims of "dominance" are against integrated HNSW extensions' weakest modes.
- **Maintenance costs understated:** Sync holds an exclusive lock, Insert hooks don't reveal the target row group so materialization is deferred awkwardly, residual codes force intra-cluster movement at 256 KiB granularity, and rebuilding that classic RaBitQ rerank path is blocked by the same block size.
- **Tuning transfer risk:** equal-total-clusters comparisons and pgvector's √n/1,000-cluster recipes may not hold per heterogeneous row group, where recall variance across small local indexes and per-group `n_probe` are unanalysed.

## Applicability

- **Where it fits today:** analytical, append-heavy DuckDB (or similar columnar) workloads with selective hybrid SQL+vector queries, time/category-correlated filters, frequent ingestion, and datasets that must be searchable immediately or out of core.
- **Where to be cautious:** low-latency unfiltered serving, strict transactional visibility, heavily shuffled or update-heavy data, and multi-node scale-out — all either penalised or unproven in the evidence above.

**Relevance to my work**

- **AI/ML engineering:** treat build-time and drift as first-order design variables — per-partition (per source/date/model-version) local IVF refit on ingestion is a cheap pattern for embedding stores that churn, and PDX-style dimension pruning plus SQ8 is the pragmatic default until SAQ's per-partition query transform is solved; benchmark filtered QPS at your real selectivities, not just recall@10 unfiltered.
- **AI/ML engineering:** use the paper's selectivity lesson in pipeline choices — if queries are ≤1–5% selective with correlated predicates, zone-map/row-group pruning can beat a better index algorithm; if filters are shuffled, expect no pruning win and budget for global-IVF probing costs.
- **Agentic systems:** per-segment local indexes map well onto agent memory and RAG corpora partitioned by tenant, session, time, or document collection, where freshness (new memories searchable without a global rebuild) and hard metadata filters matter more than raw unfiltered QPS; but do not rely on DuckIR-style indexes where agents need read-your-own-writes or strict snapshot semantics, and expect <k-after-visibility-filter failures to need a top-up loop.
- **Agentic systems:** for tool/document retrieval over lake files, the sidecar-index vision (centroids + assignments + 1-bit sketches travelling with Parquet/Lance files) would let any reader do filtered search without a separate vector service — worth prototyping on Lance/Parquet segments rather than adopting on faith.
- **Elisity data platform:** if Elisity data lands as immutable, time-ordered columnar files, per-file local indexes as catalog sidecars (Iceberg/Delta/DuckLake-style) are a credible way to add hybrid search and file skipping without bolting on a second specialised database, and regeneration-at-ingestion-speed after compaction avoids drift rebuilds; validate against Elisity's actual filter correlations and file sizes first.
- **Elisity data platform:** the generalisation to per-row-group text and geo indexes is directly relevant to log/event and network-telemetry search patterns, but it is an argument, not a result — treat it as a design template to trial on one dataset with measured pruning hit-rate, not as platform strategy yet.
- **Elisity data platform:** avoid making the local-index pattern the primary serving path for unfiltered, high-QPS semantic lookup inside Elisity until the two-level centroid hierarchy exists and is benchmarked; keep HNSW/global IVF for that class and use local indexes where ingestion, drift, and filtered pruning dominate total cost.

## What this changes

- It shifts the design question from "which index algorithm wins on QPS/recall?" to "what storage unit does the index lifecycle align with?" — build parallelism, drift, out-of-core paging, and filtered pruning all fall out of that one choice.
- It rehabilitates IVF inside databases: with PDX pruning and SuperKMeans, partition search is competitive with HNSW at a fraction of build/memory cost, so the default "HNSW or nothing" for in-database vectors is no longer justified for analytical workloads.
- It reframes filtered search as a storage-layout problem — zone maps and row-group skipping — rather than an index-traversal problem, which favours engines that fuse scan, predicate, and index instead of wrapping a library behind `CREATE INDEX`.
- It weakens the case for a separate specialised vector database in append-mostly, filtered, lakehouse settings, while leaving that case intact for unfiltered low-latency serving, strict transactions, and distributed scale-out.
- Practically, it raises the bar for evaluating vector extensions: report build time, memory overhead, insertion-under-growth, drift behaviour, and filtered QPS across selectivities and layouts — headline unfiltered QPS alone is now an incomplete benchmark.

## Verdict

A convincing systems paper with a genuinely useful alignment idea and strong ingestion/filtered evidence inside DuckDB, but an algorithmically-beaten unfiltered path, unresolved transaction and scaling fixes, and lakehouse claims that are still sketches. Trial it where its assumptions hold; do not standardise on it yet: **trial**
