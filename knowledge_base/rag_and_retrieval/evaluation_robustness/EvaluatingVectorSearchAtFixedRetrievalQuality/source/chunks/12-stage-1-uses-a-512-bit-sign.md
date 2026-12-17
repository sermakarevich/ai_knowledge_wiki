# Stage 1 uses a 512-bit sign

Stage 1 uses a 512-bit sign code of the first 512 dimensions (L2-normalised before the sign), searched by
Hamming distance, either by a walk on an HNSW graph [27] built over the codes ( _M_ = 64, _ef_ construction = 800,
single-threaded build) or by an exact scan of all codes. The production code scans up to 150,000 vectors and
walks above that (a fixed cap, so that rankings do not depend on the machine). In the pipeline comparison
our cascade therefore scans on GCSN-7k, GCSN-20k, AdvTest, FiQA and GCSN-140k, and walks on Quora
and GCSN-1M. In the generator comparison both generators run on every set up to the cap; above it, only
the walk exists. The Hamming kernels use AVX-512 `VPOPCNTDQ` where the CPU has it (Intel and AMD here),
AVX2 otherwise, and NEON on ARM.

**Kernel** **tuning.** A short kernel-tuning phase ended before the dev selection and kept three changes: int8
rows mapped from the index file (487 MB less anonymous memory at 1M, same speed), the code and int8
widths as build parameters, and the AVX-512 Hamming path. That path returns byte-identical result lists
and cut GCSN-140k scan time on AMD from 287 to 279 _µ_ s and the 1M walk from 270 to 242 _µ_ s (dev, three
interleaved rounds). Two other candidate changes gave no gain and were dropped. Result lists on ARM are
byte-identical to x86.

**The** **knob** **and** **the** **stage-1** **floor.** In the pipeline comparison the production entry point runs with _k_ = _kv_
results and one knob: the stage-1 candidate count _S_ 1, with the walk’s starting effort _ef_ = max( _S_ 1 _,_ 50). The
grid includes values of _S_ 1 below the product’s own floor for _k_, min(400 _,_ 1 _._ 5 max(40 _,_ 10 _k_ )), which a bench-only
setting allows: 52 of our 73 frozen points at _f_ = 0 _._ 99 (counted per CPU, set and model) use such a value,
so they are configurations the shipped product does not run. The shipped default ( _S_ 1 = 400) has no row
of its own in the main study (Appendix F gives it for Quora and GCSN-1M). The cascade runs in Node.js
through a native addon; the timer is inside the same process, around the call, which includes the product’s
orchestration and metadata reads. The walk adapts its effort per query: after the greedy descent it scales _ef_
by 0.6 or 1.5 from the quality of the entry point and may stop early; _ef_ is the starting value.

**B.7** **Libraries:** **builds** **and** **interfaces**

All libraries except ScaNN, which runs from its published Python wheel, are built from pinned sources with
`-O3` `-march=native` on each machine. FAISS runs at its widest SIMD level for the CPU, hnswlib is also built

with `-ffast-math`, and DiskANN uses its AVX2 kernels on every x86 CPU. The versions are FAISS [8] v1.15.1,
USearch [42] v2.26.4, hnswlib [28] at a pinned commit, DiskANN [17] at a pinned commit, Intel SVS [1, 38]
v0.4.0 (LVQ and LeanVec run on Intel only) and ScaNN [13, 36] 1.4.2 (Python wheel; on ARM in a CPython
3.9 environment, the only aarch64 build). DiskANN has no ARM build. ScaNN is timed through its Python
binding. The binding and wrapper add a fixed cost per query, which we measured with a one-vector index
( `py_overhead.py`, 200,000 calls, pinned): 1.8 _µ_ s on Intel, 1.7 _µ_ s on AMD and 2.7 _µ_ s on Graviton4 (median

per call, less the cost of the timer itself). We do not subtract it. Table 12 lists every family with its build grid.

25

Table 12: **Every** **library** **family,** **with** **its** **build** **grid.** _n_ = vectors; IVF lists ~~_[√]_~~ _n_ and 4 ~~_[√]_~~ _n_ . HNSW builds:
_M_ _∈{_ 16 _,_ 32 _,_ 64 _}_, _ef_ construction _∈{_ 200 _,_ 800 _}_ . The identifier is the name in the release.

Family Identifier Library Index and search

FAISS exact `faiss_exact` FAISS exact float32 inner product (the latency reference)
FAISS binary flat `faiss_bin_flat` FAISS exact Hamming scan of 512-bit codes, float
rescoring of a refine pool
FAISS binary HNSW `faiss_bin_hnsw` FAISS HNSW on 512-bit codes, refine pool rescored in
float
FAISS HNSW float32 `faiss_hnsw_flat` FAISS HNSW on float32
FAISS HNSW-SQ8 `faiss_hnsw_sq8` FAISS HNSW on 8-bit scalar-quantised vectors, float
refine
FAISS IVF-PQ fast scan `faiss_ivfpq_fs` FAISS IVF with 4-bit PQ fast scan, float refine
FAISS RaBitQ `faiss_rabitq_flat/ivf/hnsw` FAISS RaBitQ [11] codes, flat, IVF or HNSW, float
refine
hnswlib `hnswlib_f32` hnswlib HNSW on float32
USearch float16, int8 `usearch_f16/i8` USearch HNSW on float16 or int8 vectors
USearch binary HNSW `usearch_b1_rescore` USearch HNSW on 1-bit codes, float rescoring of a refine
pool
DiskANN Vamana `diskann_vamana` DiskANN in-memory Vamana graph, _R_ _∈{_ 32 _,_ 64 _,_ 96 _}_,
_L ∈{_ 100 _,_ 200 _}_
SVS Vamana LVQ, LeanVec `svs_vamana_lvq/leanvec` SVS Vamana with LVQ or LeanVec compression (Intel only)
ScaNN `scann` ScaNN brute force ( _n <_ 20k), asymmetric hashing ( _n <_
100k), tree + AH with and without SOAR

**B.8** **Generator** **comparison:** **grid** **and** **efforts**

Each generator returns its top _C_ vector ids. One shared C++ path then (1) scores all _C_ with the int8 dot
product and keeps the best _H_ (stable sort; ties keep the generator order), and (2) rescores those _H_ with
the full float16 vectors in float64 and orders them. _H_ = _C_ is the arm without int8 filtering (the int8 scores
are still computed and sorted). The budget grid is declared: _C_ _∈{_ 100 _,_ 200 _,_ 400 _,_ 1000 _}_, _H_ _∈{_ 50 _,_ 100 _}_ with
_C_ _≥_ _H_, plus _H_ = _C_ . Every generator runs at two efforts per budget: the smallest effort that returns _C_
candidates ( _ef_ = _C_ for graphs) or, for partitions, _⌈_ 3 _C n_ list _/n⌉_ lists (about 3 _C_ vectors probed), and twice
that. The partition efforts are small. A partition generator returns _C_ candidates but not necessarily good
ones, so its quality in this comparison reflects the effort rule, not the best quality of the method. For our
walk, _ef_ is the starting value of its adaptive rule. Nothing is selected per generator; we report every effort at
every budget. The library graphs of the generator comparison are built once per set and model at the middle
of their build grids ( _M_ = 32, _ef_ construction = 800 for HNSW graphs; _R_ = 64, _L_ = 200 for DiskANN; _[√]_ _n_ lists
for IVF). Ours uses its production build ( _M_ = 64, _ef_ construction = 800). The generators are our walk, our
scan, FAISS binary HNSW and binary flat, USearch binary HNSW, hnswlib and FAISS HNSW on float32,
FAISS RaBitQ (flat and IVF), ScaNN and DiskANN.

**What** **is** **common** **and** **what** **is** **not.** The screen and the rescoring are common in their _output_ : our two
generators run the same steps through our addon kernels, and the shared C++ path gives bit-identical retained
lists to the addon on every dev set, on x86 and ARM. They are not common in _speed_ . The libraries’ path uses
a scalar int8 dot product and a software float16 decoder; our addon uses SIMD kernels with hardware float16
conversion. In addition, our walk uses a denser graph ( _M_ = 64 against 32), adapts its effort per query, and
is the only process that asks for transparent huge pages. The main-study generator comparison therefore
measures each generator _with_ _its_ _own_ _implementation_ _of_ _the_ _shared_ _steps_ . It runs our generators through the
addon and the shared steps in both C++ and the addon, with bit-identical lists, so the generator times include
the language boundary of each system. Appendix E gives the ratios with the rescoring difference removed by
an estimate. The post-freeze equal-settings runs and the post hoc common-kernel runs of Section 6 remove
these differences by measurement.

**B.9** **Pipeline** **comparison:** **departures** **from** **a** **production** **deployment**

In the pipeline comparison each library uses its own search and returns its top _kv_ vectors. This is not each
library “as shipped”: the refine step, the query conversion and our own timed call all depart from a production
deployment, as listed next, and some departures favour one side and some the other. Where a configuration
refines (FAISS binary and quantised indexes, USearch binary HNSW), the refine step is one routine of our
harness for all of them: inner products with the float32 originals and a partial sort, not each library’s own
refine class. The library timer also includes one conversion of the query into the binary, int8 and float64 forms

26

Table 13: **The** **replication’s** **frozen** **points,** **with** **dev** **latency.** Dev, _f_ = 0 _._ 99. Effort: stage-1 size _S_ 1 for ours; _ef_,
or the SVS search window, for the library. Dev latency is the median of three rounds.

CPU Set Library (build) Effort Ours _S_ 1 Library dev _µ_ s Ours dev _µ_ s

Intel CQADupStack SVS Vamana LVQ (degree 64) window 50 200 237 164
Intel MS MARCO SVS Vamana LVQ (degree 64) window 150 400 746 257
AMD CQADupStack FAISS HNSW-SQ8 ( _M_ 64, efC 800) ef 50, refine 2 200 268 127
AMD MS MARCO FAISS HNSW-SQ8 ( _M_ 64, efC 800) ef 100, refine 2 400 544 190
Graviton4 CQADupStack FAISS HNSW float32 ( _M_ 64, efC 800) ef 50 200 605 296
Graviton4 MS MARCO FAISS binary HNSW ( _M_ 64, efC 800) ef 300, refine 200 400 1038 425

that the generator comparison needs, also for systems that do not use them. This adds a small fixed cost
to every library query, which we did not measure separately (the replication removes it, Section 5). The
refine uses float32 originals, while our cascade rescores with float16 vectors. A float16 refine for FAISS and a
rescoring USearch int8 variant exist but were not in the grid (a post hoc float16 refine check is in Section 6.3).
Our timed call, in turn, includes JavaScript orchestration and metadata reads that the libraries do not do.
_kv_ is fixed per set and model on dev: the smallest number of vectors at which the exact vector list holds 10
distinct documents for at least 99.9% of dev queries (Quora systems return _kv_ + 1 for the self-match). It
ranges from 10 (BEIR) to 143 (GCSN-7k with bge-base-en-v1.5). Each family’s dev grid sweeps its search
effort (and refine depth where it has one). The operating point at each fraction is the fastest point that meets
it on dev. The pipeline comparison asks: tuned on the same dev queries, how fast is each library’s search at
the same retained quality, inside this harness?

**B.10** **Replication:** **plan** **record** **and** **set** **construction**

**Plan** **record.** The plan, `REPLICATION_PLAN.md`, was committed at `32d04b0b` (2026-10-19, 00:06 CEST)
together with the analysis scripts. It was on the public GitHub repository by 00:18 CEST, five hours before
the first replication timing job (05:26 CEST). The plan was not filed with an external registry, so the commit
and push times are the record. Two independent pre-run reviews were applied to it before the first timing run
( `518921fe` ), and the git history records every change. The dev selections and held-out plans were frozen with

file hashes in `REPFREEZE.json` before any held-out job of the CPU type ran ( `b2c16aba` for AMD, `08678b52`
for Intel and Graviton4). The held-out analysis ( `rep_analyze.py` ) ran once, unchanged. A rewrite of the
repository’s history on 4 November 2026 gave every commit cited in this paper a new identifier with the
same file tree and commit time. At the time of the runs the replication commits above were `6e4f9c42`,
`804439f0`, `74e8c4b5`, `6199b3a4` and `4740606a`, and the main-study commits of Appendix B.5 were `4a0d8842`
and `f57533b0` ; the freeze records name `4a0d8842` .
