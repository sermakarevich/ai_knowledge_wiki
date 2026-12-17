# **C Power of the primary comparisons**

**Set** **construction.** _CQADupStack_ : all 12 BEIR forums merged into one corpus of 457,199 documents (ids
prefixed by forum, relevance only within a forum), 13,145 queries split 60/40 (seed 42) _within_ _each_ _forum_, so
both splits hold every forum: 7,887 dev and 5,258 held-out queries. _MS_ _MARCO_ _1M_ : every passage judged
for any of the 6,980 BEIR dev queries (7,433 passages), plus a seeded uniform sample (Fisher–Yates, seed 42,
over the sorted ids) of the other 8,834,390 passages, 1,000,000 passages in all; the 6,980 queries split 4,188 dev
and 2,792 held-out. One vector per document, embedded with bge-base-en-v1.5 (pinned revision); _kv_ = 10 on
both sets.

**Frozen** **points** **with** **dev** **latency.** Table 13 lists the frozen points of the six tests with the dev latency
that selected them.

**Full** **replication** **tables.** Table 4 in Section 5 merges the three tables below: the pre-registered latency
tests with their block counts and medians (Table 14), the quality tests with the exact quality, the difference
to the library and the margin (Table 15), and the post hoc rerun with our index preloaded (Table 16).

**B.11** **Reproduction**

**One** **entry** **point.** `reproduce.sh` `DATA` `RES` checks each of the five freeze records against the commit that
wrote it, runs every analysis script in order (main study, post-freeze, replication and the post hoc checks) and
builds this PDF:

```
bash reproduce.sh DATA RES

```

27

Table 14: **All** **six** **pre-registered** **latency** **tests** **pass.** Replication, held-out, latency. Inst.: instances; Blocks: blocks
kept (2 per instance). Ours and Library: median over blocks of the per-block median, _µ_ s. Ratio: geometric mean over
instances of library / ours, with a paired bootstrap interval over instances. _p_ : one-sided _t_ -test, 5 degrees of freedom;
Holm over the 6 tests at 0.025.

CPU Set Library Inst. Blocks Ours _µ_ s Library _µ_ s Ratio _p_ Holm

Intel CQADupStack SVS Vamana LVQ 6 12 182 260 1.45 2 _._ 5 _×_ 10 _[−]_ [7] pass

[1.42, 1.47]

Intel MS MARCO SVS Vamana LVQ 6 12 310 857 2.81 4 _._ 7 _×_ 10 _[−]_ [8] pass

[2.71, 2.94]

AMD CQADupStack FAISS HNSW-SQ8 6 12 128 273 2.13 1 _._ 2 _×_ 10 _[−]_ [11] pass

[2.12, 2.14]

AMD MS MARCO FAISS HNSW-SQ8 6 11 189 533 2.83 5 _._ 3 _×_ 10 _[−]_ [10] pass

[2.78, 2.87]

Graviton4 CQADupStack FAISS HNSW float32 6 12 286 607 2.15 5 _._ 8 _×_ 10 _[−]_ [8] pass

[2.09, 2.23]

Graviton4 MS MARCO FAISS binary HNSW 6 12 475 1158 2.43 6 _._ 7 _×_ 10 _[−]_ [10] pass

[2.40, 2.47]

Table 15: **Non-inferior** **on** **MS** **MARCO,** **not** **on** **CQADupStack.** Replication, held-out, quality. Exact: mean
nDCG@10 of exact search. Retained: mean( _Q_ sys) / mean( _Q_ exact), with the one-sided 97.5% bound of the selection
rule on the same scale in brackets (at least 0.99 means the point meets _f_ by the bound; descriptive, computed after
the held-out run). Diff: mean of per-query ( _Q_ ours _−_ _Q_ library) and its one-sided 97.5% lower bound. Margin: _−_ 0 _._ 005
mean( _Q_ exact). _p_ and Holm: the pre-registered non-inferiority test.

CPU Set Exact Retained, ours Retained, library Diff Lower Margin _p_ Holm

Intel CQADupStack 0.4171 0.9910 [0.9867] 0.9935 [0.9899] -0.0010 -0.0031 -0.0021 0.1584 fail
Intel MS MARCO 0.7033 0.9981 [0.9958] 0.9950 [0.9916] +0.0021 -0.0003 -0.0035 _<_ 10 _[−]_ [4] pass
AMD CQADupStack 0.4171 0.9910 [0.9867] 0.9909 [0.9866] +0.0000 -0.0020 -0.0021 0.0207 fail
AMD MS MARCO 0.7033 0.9981 [0.9958] 0.9972 [0.9946] +0.0006 -0.0016 -0.0035 2 _._ 0 _×_ 10 _[−]_ [4] pass
Graviton4 CQADupStack 0.4171 0.9910 [0.9867] 0.9912 [0.9870] -0.0001 -0.0022 -0.0021 0.0283 fail
Graviton4 MS MARCO 0.7033 0.9981 [0.9958] 0.9956 [0.9924] +0.0017 +0.0003 -0.0035 _<_ 10 _[−]_ [4] pass

Table 16: **Preloaded:** **six** **of** **six** **pass,** **no** **fault** **rerun.** Post hoc: the six replication latency tests with our index
preloaded into anonymous memory, held-out, same plans and test as Table 14. Before: the pre-registered ratio. Faults:
jobs rerun by the fault rule.

CPU Set Library Before Blocks Ours _µ_ s Library _µ_ s Ratio _p_ Holm Faults

Intel CQADupStack SVS Vamana LVQ 1.45 12 199 283 1.41 7 _._ 1 _×_ 10 _[−]_ [7] pass 0

[1.37, 1.44]

Intel MS MARCO SVS Vamana LVQ 2.81 12 333 866 2.64 2 _._ 9 _×_ 10 _[−]_ [9] pass 0

[2.59, 2.70]

AMD CQADupStack FAISS HNSW-SQ8 2.13 12 125 265 2.12 3 _._ 4 _×_ 10 _[−]_ [10] pass 0

[2.10, 2.14]

AMD MS MARCO FAISS HNSW-SQ8 2.83 12 192 526 2.75 5 _._ 2 _×_ 10 _[−]_ [11] pass 0

[2.73, 2.78]

Graviton4 CQADupStack FAISS HNSW float32 2.15 12 310 633 2.07 4 _._ 2 _×_ 10 _[−]_ [9] pass 0

[2.04, 2.11]

Graviton4 MS MARCO FAISS binary HNSW 2.43 12 514 1208 2.36 7 _._ 0 _×_ 10 _[−]_ [9] pass 0

[2.31, 2.41]

It needs only the released files and a Python environment from the pinned lock file; it reruns no timing.
`check_complete.py` confirms that every planned held-out job has a complete record (103,392 jobs of the
main study on the three AWS CPUs).

**Adding** **a system.** A new system needs one adapter with the common interface ( `adapters/common.h` : build,
load, search, and return vector ids with scores), its build and search grids in `grid.py`, and a run of the dev plans;
the selection and analysis scripts need no change. The FAISS adapters ( `adapters/faiss_adapters.cpp` ) are
the worked example.

**Rerunning** **timings.** `aws/` holds the launch and run scripts for the cloud machines (account values
in a file that is not in the repository), and `make_local_plans.py` makes plans for one local machine.
`laptop_example.sh` `DATA` `ROOT` is the smallest complete run: it builds our index, FAISS binary flat and
exact search for GCSN-7k with CodeRankEmbed, times them on dev queries in three rounds and prints
latency and retained quality. On the M3 Max it took 23 s of wall time after the one-time build of the libraries
and the addon. It reports 25 _µ_ s per query for FAISS binary flat, 46 _µ_ s for our frozen point, 85 _µ_ s for our
shipped default and 326 _µ_ s for exact search, the small-set pattern of Section 7.2.

28

Table 17: **Power** **at** **a** **true** **difference** **of** **0** **is** **0.59** **to** **1.00.** The 15 primary pairs, fixed on dev before the freeze:
our time and the library’s at _f_ = 0 _._ 99 on dev, held-out cluster count, the cluster-bootstrap standard error of the mean
quality difference scaled to held-out, and the power at a true difference of 0 for _δ_ = 0 _._ 005 (analytic and by simulation,
2,000 draws). A pair below 0.8 is descriptive.

CPU Set Model Library Ours _µ_ s Library _µ_ s Clusters SE Power Power (sim)

Intel FiQA bge SVS Vamana LeanVec 271 235 259 0.0015 0.92 0.83
Intel FiQA jina SVS Vamana LVQ 295 121 259 0.0001 1.00 1.00
Intel Quora CRE USearch binary HNSW 115 233 4000 0.0010 1.00 1.00
Intel Quora bge SVS Vamana LeanVec 88 49 4000 0.0012 0.99 1.00
Intel Quora jina FAISS binary HNSW 105 242 4000 0.0009 1.00 1.00
AMD FiQA bge FAISS IVF-PQ fast scan 162 108 259 0.0023 0.59 0.62
AMD FiQA jina hnswlib 217 155 259 0.0012 0.98 0.84
AMD Quora CRE USearch binary HNSW 72 200 4000 0.0010 1.00 1.00
AMD Quora bge FAISS RaBitQ-HNSW 65 83 4000 0.0014 0.96 0.98
AMD Quora jina FAISS binary HNSW 78 250 4000 0.0009 1.00 1.00
Graviton4 FiQA bge FAISS IVF-PQ fast scan 266 323 259 0.0019 0.74 0.75
Graviton4 FiQA jina FAISS HNSW float32 314 526 259 0.0003 1.00 1.00
Graviton4 Quora CRE FAISS binary HNSW 160 268 4000 0.0010 1.00 1.00
Graviton4 Quora bge FAISS binary HNSW 144 97 4000 0.0010 1.00 1.00
Graviton4 Quora jina FAISS binary HNSW 176 323 4000 0.0009 1.00 1.00

### **C Power of the primary comparisons**


Table 17 gives the power of each primary pair. Some pairs repeat one quality comparison, because our result
lists are byte-identical on every CPU and the library’s frozen configuration is often the same on two or three
CPUs (Quora with jina against FAISS binary HNSW on all three CPUs; Quora with CodeRankEmbed against
USearch binary HNSW on Intel and AMD). The family therefore holds fewer distinct quality tests than pairs,
and Holm over the pairs is conservative for them.
