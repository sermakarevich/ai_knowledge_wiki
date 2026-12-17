> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# Evaluating Vector Search at Fixed Retrieval Quality: A Cross-Architecture CPU Benchmark of ANN Libraries — Intermediate

## The problem

A working system usually cannot check every vector exactly when a collection grows from
thousands to roughly a million vectors, so it uses an approximate shortcut: a graph walk, a
quantised scan, a partition, or cheap binary codes followed by fuller rescoring. The engineer's
question is which shortcut answers one query fastest on one CPU core next to the application,
while leaving the final ranking still useful. Most ANN benchmarks answer a different question,
ranking systems by recall against the exact neighbours and by throughput, even though the user
never sees those exact neighbours. The user sees a document ranking after candidate generation,
screening, rescoring, and mapping vectors back to documents, so a system can keep many exact
neighbours yet rank the relevant document too low, and can drop irrelevant exact neighbours
while keeping the relevant document first. This paper therefore fixes retained share of
exact-search ranking quality — MRR@10 on code sets, nDCG@10 on BEIR sets, each against exact
float32 search on the same vectors — rather than a recall target, and it tests the authors' own
sweet-ANN cascade under rules designed to limit self-preference: choose on development queries,
freeze with file hashes, then time on fresh held-out queries and report slips instead of
silently reselecting. VecDBLens had already fixed a share of exact quality and compared
throughput, but without development selection by a confidence bound, a hashed freeze, a
fresh-data test, or single-query CPU latency across libraries; this paper adds those steps
across 16 index families from 6 libraries — FAISS, USearch, hnswlib, ScaNN, DiskANN, and Intel
SVS — rather than for one vendor's index alone.

## Main ideas

1. **Fixed retained-quality operating point** — Every system runs at its fastest declared
   configuration keeping a fixed fraction, mainly 99% of exact MRR@10 or nDCG@10, where
   meeting the fraction needs the one-sided 97.5% bootstrap lower bound on the mean
   per-query difference from that target to be at least 0 on development queries; 98% and
   99.5% are also reported against the 99% headline, so the speed price of a stricter demand
   is visible.
2. **Development selection, hashed freeze, and fresh-data testing** — Queries
   split once into 60% development and 40% held-out, points are chosen on development
   queries only and frozen with SHA-256 hashes before any held-out query runs, which
   guarantees nothing for new queries and instead reports held-out retention, including
   boundary points that slip below 99% by the bound, as an outcome.
3. **Pre-registered
   replication on unseen large sets** — The exploratory large-set pattern is tested once,
   with rules published before replication data existed, on two fresh BEIR sets across 3
   cloud CPUs, with latency over fresh instances and quality by a pre-registered
   non-inferiority test; a pair succeeds only when it is both faster than the
   development-fastest library and not worse than that library by more than the declared
   margin.
4. **Two-level comparison with an admission ceiling** — A generator comparison
   feeds every generator through the same int8 screen and float16 rescoring, so quality
   traces to candidates admitted, while a pipeline comparison lets each library run its own
   search at the same retained quality; later stages can only reorder what stage 1 admits,
   so a relevant document never admitted caps final quality.
5. **Equal-settings mechanism
   attribution** — Binary walks are compared at the same codes, graph build, and search
   effort, bucket queues are swapped for heaps and scalar shared stages for common SIMD
   kernels, and instructions, cycles, and branch misses per distance are read against
   distance counts, because a speed gap is not automatically an algorithmic advantage; the
   cascade itself follows the established binary-code-plus-rescoring recipe used by Lucene
   BBQ, Qdrant, and Weaviate, rather than claiming a new method.

## How it works

For each query, system quality minus the target fraction times exact quality gives a per-query
difference; a configuration meets the fraction only if a 10,000-resample cluster bootstrap on
development queries, rather than a single point estimate, puts the one-sided 97.5% lower bound
of the mean difference at or above 0. That bound matters because a point estimate can sit above
99% while its bound does not, and the paper reports both held-out readings against the 99%
target instead of hiding the gap. Timing is one query at a time on 1 pinned core, rather than
batched or multi-threaded search, from the query vector in memory to the retained vector list,
after a development warm-up separate from the timed held-out queries. The cascade's timed call
is its production entry point, so JavaScript orchestration and metadata reads count against it,
whereas libraries return ids and scores only; native calls were 55–94% of cascade query time in
the main study against the rest outside native code, and 80% at the median in the replication
against the remaining 20% outside native code. Every latency ratio is library time divided by
cascade time, so a ratio above 1 means faster than that library and below 1 means slower than
that library. The cascade stores three forms of each 768-dimensional vector: 512-bit sign codes
of the first 512 dimensions for Hamming search, int8 vectors over those same 512 dimensions for
screening, and full 768-dimensional float16 vectors for rescoring. Stage 1 exact-scans the
codes up to 150,000 vectors and walks an HNSW graph above that 150,000 threshold; stage 2
screens candidates by int8 dot products over 512 dimensions against the 768 dimensions used in
stage 3; stage 3 rescoring can only reorder stage-1 admissions, which is the admission ceiling
in action. In the generator comparison every generator returns a fixed candidate budget into
one shared screen and rescoring path, isolating admission quality; in the pipeline comparison
each of the 16 families returns its own top vectors at the same retained quality, measuring
deployed search shape rather than generation alone.

## Evidence

Recall fails against the quality target in both directions. By construction at k=10, any recall
gate from just above 0.1 up to 0.9 can reject a list meeting the target and accept one missing
it, because recall counts exact neighbours kept while quality depends only on where relevant
documents land. On exploratory code sets, 9 of the cascade's 22 distinct points had recall@10
of 0.78–0.9 yet kept at least 99% of exact quality on held-out queries, against a 0.9 gate that
would have rejected all 9 qualifying points. Across 58 distinct frozen points for cascade and
development-fastest libraries, 14 below 0.9 recall kept 99% against the gate, while 6 library
points at or above 0.9 missed 99% on held-out queries against the same gate. On the fresh
replication sets no 99%-by-the-bound configuration fell below 0.9 recall, unlike those code
points, yet a 0.9 gate still admitted 32 missed-target configurations on CQADupStack and 60 on
MS MARCO against the 99% demand, and a 0.95 gate still rejected 31 on CQADupStack and 26 on MS
MARCO that met 99% against that demand.

In the pre-registered replication the cascade beat the development-fastest library on latency
in all 6 tests — 3 CPUs × 2 sets, 457,199 vectors on CQADupStack and 1,000,000 on MS MARCO —
with library-to-cascade ratios of 1.45–2.83× and a geometric mean of 2.25× against parity at
1.0. Faster-and-non-inferior together held in only 3 of 6 pairs, all on MS MARCO against the 3
CQADupStack pairs, where the mean difference to the library was −0.0010 to 0.0000 nDCG@10
against that library and retained share was 0.9910 by point estimate with a 0.9867 bound
against the 0.99 target, established by neither system there; on MS MARCO retained share was
0.9981 with a 0.9958 bound against the same 0.99 target. One latency pass depends on the
page-fault rule: restoring the single dropped block drops the AMD MS MARCO ratio to 2.00× from
2.83× against parity, with p=0.051 against the corrected threshold the other tests met.
Preloading the index post hoc still passed 6 of 6 tests at 1.41–2.75× against parity, compared
with the pre-registered 1.45–2.83× range, although preloading made queries 5.4% slower in
geometric mean against the mapped form and took roughly 2 GB at 1M vectors against the lazy
mapping's deferred reads. The CQADupStack libraries also sat at grid-floor effort 50, where
effort 40 was 1.18–1.21× faster for the library against effort 50, which would cut the AMD and
Graviton4 ratios to 1.77× and 1.80× from 2.13× and 2.15× against parity, overstating the
advantage by about 1.2× while leaving the cascade ahead.

The exploratory main study — 7 sets, 6,918 to 1,004,739 vectors, 3 embedding models, 5 CPUs —
is size-dependent and confounded, not a pure size law: faster in 13 of 21 large-set cells than
the development-fastest library at a 1.97 geometric-mean ratio against parity, mixed on middle
sets at 0.96 against parity, and slower in 23 of 33 small code-set cells at 0.77 against
parity, for 1.07 overall over 73 cells against parity; under the first statistic, mean of log
round medians, the large-set mean would be 1.33× rather than 1.97× against parity, showing
statistic sensitivity. At the headline generator budget of 400 candidates screened to 100, a
cascade generator was fastest in 34 of 34 cells among 99%-keepers against the next generator at
1.5–6.4× its time, but at budgets ≤200 only library generators kept 99% in 96 of 315 cells
against the cascade's failure there, mostly float32 graphs. Main-study quality non-inferiority
passed in 12 of 13 confirmatory pairs against the development-fastest library after Holm
correction, failing only FiQA with bge-base-en-v1.5 on Intel against that library, while
held-out retention by the bound held for only 33 of 73 cascade points against the 99% target,
compared with 588 of 973 library points against the same target — boundary selection slips on
fresh data for both sides.

Mechanism checks credit implementation more than fewer distances. At equal codes, build, and
effort, FAISS and USearch binary HNSW took 1.6–4.7× as long as the cascade walk over 84
comparisons against the walk, yet on MS MARCO the cascade computed more distances per query,
27,664 against FAISS's 25,127, while using 53–75 instructions per distance against FAISS's
192–198, with 2.4–3.3× fewer instructions, 10–18× fewer branch misses, and 2.0–4.2× fewer
cycles than FAISS. Swapping bucket queues for heaps slowed the cascade walk 1.23× at fixed
effort and 1.36× under its adaptive rule against the bucket form on the M3 Max, about 15% of
the log-scale gap to FAISS against the remaining gap. Porting common SIMD kernels made shared
stages cost libraries 0.74–1.38× the cascade's stage cost against parity, yet the fastest
99%-keeping library generator still took 3.0–5.0× as long overall against the cascade on
replication sets, and bypassing the int8 screen slowed queries in 36 of 40 cases against the
screened form at equal retained quality. Wider 768-bit codes met 99% by the bound at budget 100
in 16 of 21 cells against 9 of 21 for 512-bit codes, and at budget 400 in 20 of 21 against 16
of 21, but untimed against 512-bit codes and costing 50% more code memory and Hamming work per
candidate against the narrower code. Losses bound the claim against their baselines: slower
than exact FAISS binary scan on 7k–22k code sets against that scan, p99 latency ratio 0.55
against the development-fastest libraries compared with 1.07 at the median against the same
libraries, 404 of 14,902 cascade rounds slow against 0 of 95,040 library rounds, every
post-freeze slow round carrying at least 12,306 major page faults against a median of 0 in
other rounds, 3.8 GiB held at 1M vectors on Intel against more than 15 of 16 library points at
1.1–4.1 GiB, and a 5.6-hour single-threaded build against library builds finishing in less wall
time on 16 threads against its 1 thread, despite grids up to 84 configurations for refine-graph
libraries against 11 for the cascade against that tuning budget.

## How to apply it

Pick the retained-quality fraction your product tolerates first, because loosening the demand
moves the winner: over matched cells the library-to-cascade geometric mean was 0.82 at 98% and
1.13 at 99.5%, against 1.04 at the 99% headline, all against parity, so a looser target helps
libraries relative to the cascade. Split queries once, select on development data with a bound
rather than a point estimate, freeze harness and points with hashes before held-out timing, and
report held-out slips against the target instead of reselecting; then judge final MRR@10 or
nDCG@10 through one shared vector-to-document mapping for every system, keeping recall@10 as a
diagnostic beside quality rather than as a gate. Run a generator comparison to expose admission
failures that rescoring cannot repair, then a pipeline comparison at equal retained quality to
price each library's own search including your language boundary and metadata work against a
library-only call. Before crediting an algorithm, equalise codes, graph build, and effort,
equalise shared-stage kernels, and compare instructions and branch misses per distance against
distance counts, since the cascade won on MS MARCO while computing 27,664 distances against
FAISS's 25,127, by using far fewer instructions per distance than FAISS used. Choose by regime
against your own corpus, not by headline: benchmark a flat binary scan seriously at 7k–22k
vectors, where FAISS binary flat was usually development-fastest against the cascade in most
small cells, and benchmark graph-walk cascades at 0.5M–1M vectors, where the cascade won the
pre-registered tests against then-fastest libraries; neither regime extrapolates beyond 1M
vectors against the untested larger scale. Decide explicitly between a memory-mapped index that
depends on the page cache — 404 slow cascade rounds against 0 library slow rounds above — and a
preloaded index costing about 5.4% more query time and roughly 2 GB at 1M vectors against the
mapped form, and check p99 latency, page faults, resident memory, and build time on your
hardware rather than trusting median wins alone. If small candidate budgets matter, test
768-bit codes against your 512-bit codes, since 768-bit codes raised 99%-by-the-bound cells
from 9 to 16 at budget 100 against the narrower codes, accepting 50% more code memory per
candidate against the 512-bit form. Finally, fill the paper's blind spots yourself before
committing: bare-metal rather than virtualised CPUs against the virtual machines used
throughout, batched or multi-threaded throughput against the 1-query-on-1-core setting timed
here, and production engines such as Lucene BBQ against the libraries tested, since the closest
production relative of the cascade was not compared against any of those library pipelines.
