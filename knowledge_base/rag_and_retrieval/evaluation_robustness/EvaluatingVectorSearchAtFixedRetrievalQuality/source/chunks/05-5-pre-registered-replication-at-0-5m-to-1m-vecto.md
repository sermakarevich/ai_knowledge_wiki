# **5 Pre-registered replication at 0.5M to 1M vectors**

### **5 Pre-registered replication at 0.5M to 1M vectors**


The hypothesis of the replication came from the exploratory main study (Section 7): on its large sets our
cascade was faster than the dev-fastest library, and on its small code sets it was slower. We tested the large-set
pattern once, on two sets that no earlier step used, with a corrected harness and rules written before any
replication data existed. The plan and its analysis scripts were public on GitHub at commit `32d04b0b` before
the first replication timing job, and the selections were frozen with file hashes before any held-out job of each
CPU type (Appendix B.10).


**5.1** **Design**


**Sets** **and** **systems.** CQADupStack merges the BEIR forums into one corpus. MS MARCO is a seeded
sample of 1M passages that contains every passage judged for any BEIR dev query (Table 3, Appendix B.10).
Both have one vector per document from bge-base-en-v1.5 and _kv_ = 10. [1] Ours is the production cascade,
which walks on both sets, at stage-1 sizes that the product itself runs. Each library family that runs on the
CPU has one build, the build most often frozen for that family in the main study. Every family sweeps its
effort ( _ef_, DiskANN _L_ or the SVS search window) on the same 11-value grid as our _S_ 1, from 50 to 3,000. No
system was tuned on these sets.


**Harness** **corrections.** Library timers compute only the query forms that the family uses. Each job pre-reads
only the files it opens. Each plan file holds every system of one set and round, and it runs on one instance in
a seeded random order. A job with more than 1,000 major page faults in its timed pass runs once more. It is


1The plan applies the self-match rule of Quora to any query id that is also a corpus id. On MS MARCO it removed one
passage for 814 of the 6,980 queries, for every system and for exact search. None of these passages is relevant to its query, and
with the rule off no top-10 list, selection or test result changes (Appendix H).


7

Table 4: **Six** **of** **six** **latency** **tests** **pass,** **also** **preloaded.** Replication, held-out, _f_ = 0 _._ 99, bge-base-en-v1.5, one
query at a time on one core. Library: the dev-fastest library and its frozen effort. Ratio: library time / our time,
geometric mean over six instances, paired bootstrap interval; _p_ : one-sided _t_ -test; Holm over the six tests. Preloaded:
the post hoc rerun. Retained: share of exact nDCG@10 above its one-sided 97.5% bound (descriptive). Non-inf.: the
pre-registered quality test after Holm.


Pre-registered latency Retained


CPU Set Library (effort) _S_ 1 Ratio _p_ Holm Preloaded Ours Library Non-inf.


Intel CQADupStack SVS Vamana LVQ (window 50) 200 1.45 pass 1.41 0.9935

[1.42, 1.47] [2] _[.]_ [5] _[ ×]_ [ 10] _[−]_ [7] [1.37, 1.44] _≥_ [0.9910] 0.9867 _≥_ 0.9899 [fail]



Intel MS MARCO SVS Vamana LVQ (window 150) 400 2.81 pass 2.64

[2.71, 2.94] [4] _[.]_ [7] _[ ×]_ [ 10] _[−]_ [8] [2.59, 2.70] _≥_ [0.9981] 0.9958

AMD CQADupStack FAISS HNSW-SQ8 (ef 50, refine 2) 200 2.13 [pass] 2.12

[2.12, 2.14] [1] _[.]_ [2] _[ ×]_ [ 10] _[−]_ [11] [2.10, 2.14] _≥_ [0.9910] 0.9867

AMD MS MARCO FAISS HNSW-SQ8 (ef 100, refine 2) 400 2.83 [pass] 2.75

[2.78, 2.87] [5] _[.]_ [3] _[ ×]_ [ 10] _[−]_ [10] [2.73, 2.78] _≥_ [0.9981] 0.9958

Graviton4 CQADupStack FAISS HNSW float32 (ef 50) 200 2.15 pass 2.07

[2.09, 2.23] [5] _[.]_ [8] _[ ×]_ [ 10] _[−]_ [8] [2.04, 2.11] _≥_ [0.9910] 0.9867

Graviton4 MS MARCO FAISS binary HNSW (ef 300, refine 200) 400 2.43 [pass] 2.36

[2.40, 2.47] [6] _[.]_ [7] _[ ×]_ [ 10] _[−]_ [10] [2.31, 2.41] _≥_ [0.9981] 0.9958



0.9950
_≥_ [0.9981] 0.9958 _≥_ 0.9916 [pass]



0.9909
_≥_ [0.9910] 0.9867 _≥_ 0.9866 [fail]



0.9972
_≥_ [0.9981] 0.9958 _≥_ 0.9946 [pass]



0.9912
_≥_ [0.9910] 0.9867 _≥_ 0.9870 [fail]



0.9956
_≥_ [0.9981] 0.9958 _≥_ 0.9924 [pass]



invalid if the rerun also exceeds 1,000, and its block is then dropped. This _fault_ _rule_ applies to every system
alike.


**Selection** **and** **tests.** On dev, each system’s point is its fastest configuration that meets _f_ = 0 _._ 99 by
the bound, with latency the median of three dev rounds. The library of each test is the dev-fastest library.
Held-out, each CPU type ran six fresh instances with two blocks each. The latency test is a one-sided
_t_ -test (5 degrees of freedom) over the six instance means of log(library time / our time). The quality test
is non-inferiority with a relative margin: _H_ 0: mean( _Q_ ours _−_ _Q_ library + 0 _._ 005 _Q_ exact) _≤_ 0, one-sided at 0.025,
bootstrapped jointly over queries. Each family of six tests is Holm-corrected at 0.025. A pair counts as “faster
and not worse” only if both tests pass. Whether a system keeps 99% of exact quality is a separate, descriptive
question.


**5.2** **Frozen** **points** **and** **the** **grid** **floor**


Table 4 lists the six frozen pairs with every result. The dev-fastest library differs by CPU: SVS Vamana LVQ
on Intel, FAISS HNSW-SQ8 on AMD, and on Graviton4 FAISS HNSW float32 (CQADupStack) and FAISS
binary HNSW (MS MARCO). Only one of the six is a binary HNSW. On MS MARCO our frozen point is the
product’s shipped default ( _S_ 1 = 400). Figure 3 shows every dev configuration as a quality–latency curve per
system.

On CQADupStack all three dev-fastest libraries sat at the lowest effort of the shared grid (ef or window 50).
A post hoc dev sweep below the grid ran efforts 10 to 50, three rounds on one fresh instance per CPU type,
with our frozen point in the same run. Effort 40 still meets _f_ = 0 _._ 99 for the FAISS HNSW, HNSW-SQ8 and
USearch float16 graphs and is 1.18–1.21 _×_ faster than effort 50. Effort 30 does not meet it, and SVS LVQ has
no qualifying window below 50, so the dev-fastest library would not change on any CPU. Dividing the held-out
ratio by the library’s dev gain gives CQADupStack ratios of 1.77 on AMD and 1.80 on Graviton4, instead
of 2.13 and 2.15, and leaves Intel at 1.45. The pre-registered CQADupStack ratios on AMD and Graviton4
therefore overstate our advantage by about 1.2 _×_, and ours stays faster. This adjustment is descriptive; the
tests use the frozen points.


**5.3** **Latency:** **six** **of** **six**


Our cascade was faster than the dev-fastest library in all six pre-registered latency tests, and all of them pass
after Holm (Table 4, Figure 4). The ratios range from 1.45 to 2.83, with a geometric mean of 2.25 over the six
tests. The result holds for 0.5M to 1M vectors, one model, three cloud CPUs, one query at a time and one
thread. At the 99th percentile the geometric mean ratio is 1.65, with the fault rule applied, so our tail was
also shorter here than the library’s.


**5.4** **Page** **faults,** **the** **fault** **rule** **and** **the** **preloaded** **rerun**


Our index memory-maps its int8 rows and float16 vectors, while the libraries read their indexes into anonymous
memory. The pre-read before each job loads our files into the page cache, but the operating system can evict
pages again before or during the timed pass, which then reads them back from disk. A server whose index
shares the page cache with other I/O can see the same effect. The post-freeze runs of the main study show


8

AMD, CQADupStack

|Col1|ot<br>FA<br>sw|her librar<br>ISS HNS<br>eet-ANN|ies<br>W-SQ8 (de|v-fastest)|
|---|---|---|---|---|
||||||



0.95 0.96 0.97 0.98 0.99 1.00


AMD, MS MARCO

|Col1|ot<br>FA<br>sw|her librar<br>ISS HNS<br>eet-ANN|ies<br>W-SQ8 (de|v-fastest)|
|---|---|---|---|---|
||||||



0.95 0.96 0.97 0.98 0.99 1.00



Graviton4, CQADupStack

|Col1|ot<br>FA<br>sw|her librar<br>ISS HNS<br>eet-ANN|ies<br>W float32|(dev-fastest)|
|---|---|---|---|---|
||||||



0.95 0.96 0.97 0.98 0.99 1.00


Graviton4, MS MARCO

|Col1|ot<br>FA<br>sw|her librar<br>ISS binar<br>eet-ANN|ies<br>y HNSW (|dev-fastest)|
|---|---|---|---|---|
||||||



0.95 0.96 0.97 0.98 0.99 1.00



10 [4]


10 [3]


10 [2]


10 [4]


10 [3]


10 [2]



Intel, CQADupStack

|Col1|ot<br>sw<br>SV|her librar<br>eet-ANN<br>S Vaman|ies<br>a LVQ (d|ev-fastest)|
|---|---|---|---|---|
||||||



0.95 0.96 0.97 0.98 0.99 1.00


Intel, MS MARCO

|Col1|ot<br>sw<br>SV|her librar<br>eet-ANN<br>S Vaman|ies<br>a LVQ (d|ev-fastest)|
|---|---|---|---|---|
||||||



0.95 0.96 0.97 0.98 0.99 1.00



dev retained share of exact nDCG@10 (dotted: 0.99)


Figure 3: **At** **0.99** **retained,** **our** **curve** **is** **fastest** **in** **all** **six** **panels.** Replication, dev queries: for each system, the
fastest dev configuration at or above each retained share of exact nDCG@10 (median of three dev rounds), from 0.95.
Blue: ours; brown: the dev-fastest library; grey: the other library families. Dotted: _f_ = 0 _._ 99. Our curve starts at the
product’s stage-1 floor, the libraries’ curves at the bottom of the shared effort grid.


Intel, CQADupStack: SVS Vamana LVQ


Intel, MS MARCO: SVS Vamana LVQ


AMD, CQADupStack: FAISS HNSW-SQ8



AMD, MS MARCO: FAISS HNSW-SQ8


Graviton4, CQADupStack: FAISS HNSW float32


Graviton4, MS MARCO: FAISS binary HNSW



|Col1|Col2|Col3|pre-registere<br>preloaded (p|d<br>ost hoc)|
|---|---|---|---|---|
||||||
||||||
||||||
||||||
||||||
||||||


1 1.5 2 3

library time / sweet-ANN time (log scale)



Figure 4: **Six** **of** **six,** **with** **and** **without** **the** **fault** **rule.** Replication, held-out: library time / our time per CPU
and set, with the 95% paired bootstrap interval over the six instances. Filled: the pre-registered tests; open: the post
hoc rerun with our index preloaded into memory. Dotted: parity. Right of it, ours is faster.


this directly. Every slow round of ours had at least 12,306 major page faults in its timed pass (median 72,136),
against a median of 0 in our other rounds, and no library round was slow (Appendix F).

In the replication the fault rule was the same for every system in form, but in practice it only ever reran
or dropped our jobs. Every job over the limit was ours, on MS MARCO, where our mapped files are largest.
On the rerun, three of the four timed jobs and all four native-clock jobs passed. Only one block was dropped
(AMD, MS MARCO, block 3: 25,355 and then 50,264 major faults in our timed pass). With that block put

back, the AMD MS MARCO ratio falls to 2.00 and the one-sided _p_ rises to 0.051, which would not pass.
That one pre-registered pass therefore depends on the rule, which treats a job whose index was read from disk
during timing as invalid. Its result describes a server whose index stays in the page cache.

To remove that dependence, we added a product option that reads the int8 rows and the float16 vectors
into anonymous memory at load ( `SS_HNSW_PRELOAD=1` ; result lists byte-identical to the mapped index). We
ran the six tests again with the same plans, seeds and six fresh instances per CPU type, with every job of
ours preloaded. The rerun was planned and frozen with file hashes before it ran ( `POSTHOCFREEZE.json` ), but
it follows the replication results and is post hoc. All six latency tests pass (Table 4, Figure 4; ratios 1.41–2.75,
geometric mean 2.17), with all 72 blocks kept, no fault rerun and no dropped block. The quality tests read the
same lists and give the same results (three of six pass). Preloading made our query 5.4% slower (geometric
mean). At 1M vectors it reads about 2 GB before the first query (int8 rows 0.5 GB, float16 vectors 1.5 GB),
where the mapped index loads lazily. It also keeps that memory anonymous, where the mapping lets the
operating system reclaim pages under memory pressure. The option therefore stays off by default, and the


9

default keeps its dependence on the page cache (Section 7.4).


**Sensitivity** **of** **the** **latency** **result.** Three analyses show how the six pre-registered ratios depend on the
protocol. None of them is confirmatory, and the tests above use the frozen protocol.


 - _Frozen_ _protocol:_ 1.45–2.83 _×_ ; all six tests pass.


 - _Dropped_ _block_ _put_ _back:_ the AMD, MS MARCO ratio falls to 2.00 _×_ with one-sided _p_ = 0 _._ 051, so that
test would not pass.


 - _Grid_ _floor:_ the dev-gain adjustment of Section 5.2 gives 1.77 _×_ (AMD) and 1.80 _×_ (Graviton4) on
CQADupStack instead of 2.13 _×_ and 2.15 _×_ ; descriptive, not a new measurement.


 - _Index_ _preloaded_ _(post_ _hoc_ _rerun):_ 1.41–2.75 _×_ ; all six tests pass (Table 4).


**5.5** **Quality**


**Non-inferiority.** Quality non-inferiority to the dev-fastest library passed on MS MARCO on all three
CPUs and failed on CQADupStack on all three (Table 4). On CQADupStack the mean difference to the
library is between _−_ 0 _._ 0010 and 0 _._ 0000 nDCG@10. On Intel and Graviton4 the lower bound falls below the
margin of _−_ 0 _._ 0021. On AMD it lies just above it (one-sided _p_ = 0 _._ 021), and the test fails only after the Holm
correction over the six tests. The joint claim, faster and not worse than the library by more than 0.5% of
exact quality, holds in three of six pairs, all on MS MARCO.


**Retention.** Whether our point keeps 99% of exact quality is a separate, descriptive question. On MS
MARCO it keeps 0.9981 of exact quality with a bound of 0.9958, so it meets 99% by the bound. On
CQADupStack it keeps 0.9910 by the point estimate with a bound of 0.9867, so it does not meet 99% by
the bound, and neither does any of the three libraries. This pattern is what selection at the boundary leads
to: the fastest configuration that passes on dev sits near the boundary, so fresh data move it either way
(Section 7.3). On CQADupStack the speed advantage is therefore shown at a retained quality that is not

established at 99%.
