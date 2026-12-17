> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]

# Expert Analysis: Evaluating Vector Search at Fixed Retrieval Quality: A Cross-Architecture CPU Benchmark of ANN Libraries

The strongest contribution is not sweet-ANN itself but a stricter comparison method: fix the share
of exact-search ranking quality first, freeze settings, then measure speed on fresh queries.

## Claims vs. evidence

| Claim | Evidence | Expert reading |
|---|---|---|
| Recall gates misjudge quality | Proposition 2; 9/22 sweet-ANN points at recall 0.78–0.9 keep 99% quality | Convincing direction; proof shows possibility, not prevalence/mechanism |
| Faster at 0.5M–1M vectors | Replication: 6/6 latency tests, 1.45–2.83×, geometric mean 2.25× | Strong only for single-query, single-core, warm-cache, one model, 3 cloud CPUs |
| Faster *and* not worse | Joint claim in only 3/6 replication pairs, all MS MARCO | CQADupStack speed is shown at retained quality not established at 99% |
| Advantage grows with size | Large 1.97×, middle 0.96×, small code 0.77×, overall 1.07× (73 cells) | Exploratory; size confounded with set, model, and returned-list size |
| Binary walk wins algorithmically | Equal settings: FAISS/USearch binary HNSW 1.6–4.7× slower; far fewer instructions/branch misses | Mostly implementation, not algorithm — largely as authors admit |
| Generator best whenever it keeps quality | 34/34 cells at C=400/H=100; at C≤200 only libraries keep 99% in 96/315 cells | True at generous budgets, false as a universal claim |

- **Recall:** Proposition 2 proves any recall gate >0.1 to 0.9 (k=10) can reject a quality-meeting
  list and accept a missing one. Empirically the dramatic code-set gap (14/58 points <0.9 recall
  keeping 99%; 6 library points ≥0.9 missing it) shrinks on fresh sets: none meeting 99% is <0.9,
  yet a 0.9 gate admits 32/60 failures and a 0.95 gate rejects 31/26 successes. Protocol survives; magnitude does not replicate.
- **Speed vs quality:** The pre-registered, Holm-corrected replication passes latency 6/6 and a
  post hoc preloaded rerun passes 6/6 at 1.41–2.75×. But quality non-inferiority fails on all three
  CQADupStack CPUs (difference −0.0010 to 0.0000 nDCG@10; retained 0.9910 point / 0.9867 bound).
- **Boundary fragility:** Selecting the fastest dev point passing a 97.5% lower bound selects at the
  edge. On held-out data only 33/73 sweet-ANN points (45%) and 588/973 library points (60%) still
  meet 99% by the bound. Honest reporting, but "selected at 99%" ≠ "guaranteed 99% in production."
- **Size pattern:** Large-set mean is 1.97× with the final statistic, 1.33× with the first reporting
  script's statistic (replaced after seeing the authors' own slow rounds). All main-study latency is exploratory.
- **Mechanism:** On MS MARCO ours computes *more* distances than FAISS (27,664 vs 25,127/query) with
  53–75 vs 192–198 instructions/distance and 10–18× fewer branch misses. Bucket queues are ~15% of
  the log-scale gap (M3 Max); transplanting authors' SIMD kernels erases the shared-stage gap, yet
  the fastest 99%-keeping library generator still takes 3.0–5.0× as long. Counters do not apportion the rest.
- **Generator caveat:** The shared-stage comparison initially ran authors' SIMD kernels vs scalar
  library code, with denser graphs (M=64 vs 32), adaptive effort, and huge pages on one side only.

## Genuinely new vs. repackaged

- **New (narrow but real):** the combined protocol — dev selection by cluster-bootstrap lower bound,
  SHA-256 freeze, no reselection on held-out data, pre-registered fresh-set replication, single-query
  latency over 16 families from six libraries. VecDBLens already fixed quality share; none combined all this.
- **Useful:** the two-level design (shared-stage generator test vs own-pipeline test) plus Lemma 1's
  admission ceiling separates candidate quality from rescoring implementation speed.
- **Useful:** equal-settings mechanism attribution (same codes/build/effort, kernel transplants,
  hardware counters) is the most exportable method in the paper.
- **Repackaged:** fixed-quality benchmarking (VecDBLens), recall scepticism (Iceberg, Lin, semantic
  recall), and the binary→int8→float16 cascade (Lucene BBQ, Qdrant, Weaviate). Authors concede no new method.
- **Incremental:** bucket queues over 513 Hamming values, adaptive effort, and SIMD engineering —
  real but measured at a minority of the gap. Lemma 1 and Proposition 2 are clarifying, trivial constructions.

## Weaknesses and blind spots

- **Conflict and provenance:** Author 1 wrote sweet-ANN; author 2 supervises him, manages funder
  PanonIT, and is his father. Freezing reduces bias, cannot remove it. Pre-registration rests on the
  authors' own GitHub timestamps (no external registry; later history rewrite changed commit IDs).
- **Exploratory core:** Main-study reporting scripts postdate the freeze; statistic and headline-library
  rules changed after held-out results. Code sets are worse: defaults were pre-tuned on GCSN-7k
  queries including held-out ones, and dev/held-out queries share repositories. No code set is in the replication.
- **Artefacts moving ratios ≥1.2×:** one latency pass depends on the page-fault rule (restoring the
  dropped block: 2.00×, p=0.051, fail); CQADupStack libraries sat at grid-floor effort 50 (effort 40
  is 1.18–1.21× faster, still at 99%); FAISS binary flat used slow default heap top-k (counting=1.77× faster).
- **Harness, not production:** common library refine, unneeded query conversion in library timers,
  ScaNN Python overhead (1.7–2.7 µs) not subtracted, float32 vs float16 refine mismatch, and the
  cascade timed through Node.js/SQLite orchestration (native code only 55–94% of its time). Biases both ways.
- **Tuning asymmetry both ways:** libraries get up to 84 dev configs vs 11 for the cascade, yet the
  cascade's defaults were pre-tuned outside the study and 52/73 frozen points are bench-only settings
  below the shipped product floor. The shipped product is mostly not what was benchmarked.
- **Narrow scope:** ≤1M vectors, 768 dims, one query/one core, warm cache, VMs only (bare-metal TLB
  untested), M3 Max unpinned, one build (seed 42). No batching/multithreading/shared-index throughput
  (where FAISS flat/IVF gain most), and no Lucene BBQ/Qdrant/Weaviate — the closest production relatives.
- **Unjustified truncation:** 512-bit codes use the first 512 of 768 dims though no model reports
  nested-dimension training. Post hoc 768-bit codes meet 99% at C=100 in 16/21 cells vs 9/21, but
  were never timed (+50% code memory/Hamming). The shipped design point looks suboptimal.
- **Operational costs:** 3.8 GiB resident at 1M vectors (>15/16 library points), 5.6 h single-threaded
  build (15.7 GB peak), main-study p99 ratio 0.55 vs 1.07 at median. Cold-start compares lazy mmap
  vs eager loading — authors rightly draw no conclusion.
- **Page-cache hazard:** 404/14,902 cascade rounds slow (all Quora/GCSN-1M; ≥12,306 major faults each)
  vs 0/95,040 library rounds. On shared/laptop systems the default mmap mode can silently forfeit
  the win; preload fixes it at ~2 GB/1M and +5.4% query time, and stays off by default.
- **Margins and unknowns:** "Non-inferior" (δ=0.005 absolute, or 0.5% relative in replication) never
  means "keeps 99% of exact"; FiQA (259 queries) is underpowered; Holm over CPU-repeated pairs is
  conservative. Causes of recall–quality divergence, small-corpus losses, and tail latency are
  explicitly unestablished. Updates, deletes, filtering/permissions, and drift are untested.

## Applicability

Use the protocol broadly, sweet-ANN narrowly: 0.5M–1M vectors, single-query/one-core, warm/resident
index, 768-dim embeddings, candidate budgets (~200–400) that admit relevant documents.

**Relevance to my work**

- **AI/ML engineering:** Replace recall gates with retained MRR/nDCG: select fastest config meeting
  the target fraction on dev by clustered lower bound, freeze with hashes, report held-out retention
  by bound. Cluster splits by repo/user/session to expose leakage.
- **AI/ML engineering:** Keep boring baselines — exact scan and FAISS binary flat with counting top-k.
  Below ~140k vectors they beat the cascade here; most internal corpora may need nothing fancier.
- **AI/ML engineering:** Report the frontier, not a point: f=0.98/0.99/0.995 (libraries gain as f
  loosens: 0.82×/1.04×/1.13×), p99 latency, RSS, build time, and cache behaviour alongside medians.
- **Agentic systems:** Lemma 1 governs tool/memory retrieval: rerankers cannot recover unadmitted
  items. Measure admission of *relevant* items separately and spend candidate budget there.
- **Agentic systems:** Don't copy f=0.99: one missed top-1 can fail a task while nDCG barely moves.
  Derive the fraction (and margin) from downstream task success/error cost, measured end-to-end.
- **Agentic systems:** Interactive loops benefit from single-query speed, but agents share one index
  concurrently and evict its pages. Re-test under concurrency/cache pressure and batched tool calls.
- **Elisity data platform:** The scale (0.5M–1M, one core) plausibly matches edge/appliance serving,
  but re-measure at Elisity's dimensionality, update rate, and hardware; no extrapolation is licensed.
- **Elisity data platform:** Price the lifecycle: 5.6 h builds and 3.8 GiB residence bite if tenants/
  policies churn indexes. Test rebuild/incremental update and multi-tenant memory before any trial.
- **Elisity data platform:** Filtering is the untested centre: tenant/device/policy filters can
  dominate candidate generation and break admission. Evaluate filtered, permission-isolated search
  with tenant-clustered splits before drawing product conclusions.

## What this changes

- **Target metric:** Retained final-ranking quality, not recall@k, is now the defensible gate for
  index selection; recall remains a diagnostic.
- **House standard:** Dev-bound selection + hashed freeze + fresh-data replication is cheap insurance
  against a wrong vector-platform choice; adopt it for internal evaluations.
- **Claim audit:** Demand equal distance counts, shared-kernel fairness, grid floors/tuning budgets,
  cache state, and tail latency behind any speed ratio — each moved results ≥1.2× here.
- **Architecture:** Binary cascade is a proven contender for warm single-query search at 0.5M–1M;
  small corpora, small budgets, cold/shared caches, and batched throughput favour simpler library pipelines.
- **Engineering lesson:** Branch-free filtering, batched neighbour scoring, finite-value buckets, and
  SIMD kernels — plus fixing library defaults like heap top-k — are worth more than new algorithms.
- **Open agenda:** Independent replication, Lucene BBQ/Qdrant/Weaviate, bare metal, batching/threads,
  multiple build seeds, and filtered/update-heavy workloads are the decisive missing measurements.

## Verdict

Adopt the fixed-retained-quality, freeze-then-test protocol now. Trial sweet-ANN only as a shadow
candidate for warm, single-query, 0.5M–1M serving, behind our own frozen benchmark covering tail
latency, memory, build cost, cache pressure, and filtered search. Do not displace FAISS/USearch-class
libraries on this evidence: CQADupStack quality, grid-floor inflation, and untested production relatives remain open.

**trial**
