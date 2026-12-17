> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Pre-registered replication at 0.5M to 1M vectors
**In one sentence:** In a pre-registered replication on two unseen large sets (CQADupStack and MS MARCO, 0.5M–1M vectors) the production cascade beat the dev-fastest library on latency in six of six Holm-corrected tests (ratios 1.45–2.83×, geometric mean 2.25×), but it was non-inferior on quality in only three of six pairs — all on MS MARCO — and one latency pass depends on the page-fault rule.
## Key points
- The replication tested, once, the exploratory large-set pattern from Section 7 — cascade faster on large sets, slower on small code sets — on two sets no earlier step used, with a corrected harness and rules written before any replication data existed; the plan and analysis scripts were public on GitHub at commit `32d04b0b` before the first replication timing job, and selections were frozen with file hashes before any held-out job of each CPU type.
- Sets and systems: CQADupStack merges the BEIR forums into one corpus; MS MARCO is a seeded sample of 1M passages containing every passage judged for any BEIR dev query; both have one vector per document from bge-base-en-v1.5 and _k_ = 10, each library family that runs on the CPU has the one build most often frozen for that family in the main study, every family sweeps effort on the same 11-value grid as _S_1 from 50 to 3,000, and no system was tuned on these sets.
- Selection and tests: on dev, each system's point is its fastest configuration meeting _f_ = 0.99 by the bound (latency = median of three dev rounds); held-out, each CPU type ran six fresh instances with two blocks each, latency was tested by a one-sided _t_-test (5 df) over the six instance means of log(library time / our time), quality by a relative-margin non-inferiority test, _H_0: mean(_Q_ours − _Q_library + 0.005 _Q_exact) ≤ 0 at one-sided 0.025, and each family of six tests was Holm-corrected at 0.025.
- Latency result (§5.3, Table 4, Figure 4): the cascade was faster in all six pre-registered tests and all six pass after Holm, with ratios from 1.45 to 2.83 and a geometric mean of 2.25 over the six tests, holding for 0.5M to 1M vectors, one model, three cloud CPUs, one query at a time and one thread; at the 99th percentile the geometric mean ratio is 1.65 with the fault rule applied.
- Quality result (§5.5): non-inferiority to the dev-fastest library passed on MS MARCO on all three CPUs and failed on CQADupStack on all three, so the joint claim “faster and not worse” holds in three of six pairs, all on MS MARCO; on CQADupStack the mean quality difference is between −0.0010 and 0.0000 nDCG@10, and retention on CQADupStack (point estimate 0.9910, bound 0.9867) does not establish 99% of exact quality by the bound.
- Page-fault rule (§5.4): our index memory-maps its int8 rows and float16 vectors while libraries read indexes into anonymous memory, and a job with more than 1,000 major page faults in its timed pass runs once more (invalid if the rerun also exceeds 1,000, block then dropped); in practice the rule only ever reran or dropped our jobs — every job over the limit was ours, on MS MARCO — and the one dropped block (AMD, MS MARCO, block 3) is load-bearing: put back, that ratio falls to 2.00 with one-sided _p_ = 0.051 and would not pass.
- Preloaded rerun and grid floor: a post hoc rerun with our index preloaded into anonymous memory (`SS_HNSW_PRELOAD=1`, about 2 GB at 1M vectors, query 5.4% slower geometric mean) passes all six latency tests at ratios 1.41–2.75 (geometric mean 2.17) with all 72 blocks kept and no fault rerun, but stays off by default; separately, a post hoc dev sweep below the grid floor (effort 40, 1.18–1.21× faster than effort 50) would reduce the CQADupStack ratios on AMD and Graviton4 to 1.77 and 1.80 instead of 2.13 and 2.15, overstating our advantage by about 1.2× while leaving us faster.
---
## 5.1 Design

> “The hypothesis of the replication came from the exploratory main study (Section 7): on its large sets our cascade was faster than the dev-fastest library, and on its small code sets it was slower. We tested the large-set pattern once, on two sets that no earlier step used, with a corrected harness and rules written before any replication data existed.”

> “The plan and its analysis scripts were public on GitHub at commit `32d04b0b` before the first replication timing job, and the selections were frozen with file hashes before any held-out job of each CPU type (Appendix B.10).”

**Sets and systems.** CQADupStack merges the BEIR forums into one corpus. MS MARCO is a seeded sample of 1M passages that contains every passage judged for any BEIR dev query (Table 3, Appendix B.10). Both have one vector per document from bge-base-en-v1.5 and _k_ = 10. Ours is the production cascade, which walks on both sets, at stage-1 sizes that the product itself runs. Each library family that runs on the CPU has one build, the build most often frozen for that family in the main study. Every family sweeps its effort (_ef_, DiskANN _L_ or the SVS search window) on the same 11-value grid as our _S_1, from 50 to 3,000. No system was tuned on these sets.

Footnote 1: the plan applies the self-match rule of Quora to any query id that is also a corpus id; on MS MARCO it removed one passage for 814 of the 6,980 queries, for every system and for exact search, none of these passages is relevant to its query, and with the rule off no top-10 list, selection or test result changes (Appendix H).

**Harness corrections.** Library timers compute only the query forms that the family uses. Each job pre-reads only the files it opens. Each plan file holds every system of one set and round, and it runs on one instance in a seeded random order. A job with more than 1,000 major page faults in its timed pass runs once more. It is invalid if the rerun also exceeds 1,000, and its block is then dropped. This _fault rule_ applies to every system alike.

**Selection and tests.** On dev, each system's point is its fastest configuration that meets _f_ = 0.99 by the bound, with latency the median of three dev rounds. The library of each test is the dev-fastest library. Held-out, each CPU type ran six fresh instances with two blocks each. The latency test is a one-sided _t_-test (5 degrees of freedom) over the six instance means of log(library time / our time). The quality test is non-inferiority with a relative margin: _H_0: mean(_Q_ours − _Q_library + 0.005 _Q_exact) ≤ 0, one-sided at 0.025, bootstrapped jointly over queries. Each family of six tests is Holm-corrected at 0.025. A pair counts as “faster and not worse” only if both tests pass. Whether a system keeps 99% of exact quality is a separate, descriptive question.

## 5.2 Frozen points and the grid floor

Table 4 lists the six frozen pairs with every result. The dev-fastest library differs by CPU: SVS Vamana LVQ on Intel, FAISS HNSW-SQ8 on AMD, and on Graviton4 FAISS HNSW float32 (CQADupStack) and FAISS binary HNSW (MS MARCO). Only one of the six is a binary HNSW. On MS MARCO our frozen point is the product's shipped default (_S_1 = 400). Figure 3 shows every dev configuration as a quality–latency curve per system.

Table 4 (condensed; replication, held-out, _f_ = 0.99, bge-base-en-v1.5, one query at a time on one core; ratio = library time / our time, geometric mean over six instances):

| CPU | Set | Library (effort) | _S_1 | Pre-registered ratio [95% paired bootstrap interval] | Preloaded (post hoc) ratio [interval] | Latency Holm | Quality non-inf. | Ours retained (point / bound) |
|---|---|---|---|---|---|---|---|---|
| Intel | CQADupStack | SVS Vamana LVQ (window 50) | 200 | 1.45 [1.42, 1.47] | 1.41 [1.37, 1.44] | pass | fail | 0.9910 / 0.9867 |
| Intel | MS MARCO | SVS Vamana LVQ (window 150) | 400 | 2.81 [2.71, 2.94] | 2.64 [2.59, 2.70] | pass | pass | 0.9981 / 0.9958 |
| AMD | CQADupStack | FAISS HNSW-SQ8 (ef 50, refine 2) | 200 | 2.13 [2.12, 2.14] | 2.12 [2.10, 2.14] | pass | fail | 0.9910 / 0.9867 |
| AMD | MS MARCO | FAISS HNSW-SQ8 (ef 100, refine 2) | 400 | 2.83 [2.78, 2.87] | 2.75 [2.73, 2.78] | pass | pass | 0.9981 / 0.9958 |
| Graviton4 | CQADupStack | FAISS HNSW float32 (ef 50) | 200 | 2.15 [2.09, 2.23] | 2.07 [2.04, 2.11] | pass | fail | 0.9910 / 0.9867 |
| Graviton4 | MS MARCO | FAISS binary HNSW (ef 300, refine 200) | 400 | 2.43 [2.40, 2.47] | 2.36 [2.31, 2.41] | pass | pass | 0.9981 / 0.9958 |

Table 4 captions in the source: “Six of six latency tests pass, also preloaded” — ratio is library time / our time, geometric mean over six instances, paired bootstrap interval; _p_ is a one-sided _t_-test, Holm over the six tests; “Retained: share of exact nDCG@10 above its one-sided 97.5% bound (descriptive). Non-inf.: the pre-registered quality test after Holm.” Figure 3 caption: “At 0.99 retained, our curve is fastest in all six panels” (dev queries, fastest dev configuration at or above each retained share from 0.95; blue: ours; brown: dev-fastest library; grey: other library families; dotted _f_ = 0.99).

On CQADupStack all three dev-fastest libraries sat at the lowest effort of the shared grid (ef or window 50). A post hoc dev sweep below the grid ran efforts 10 to 50, three rounds on one fresh instance per CPU type, with our frozen point in the same run. Effort 40 still meets _f_ = 0.99 for the FAISS HNSW, HNSW-SQ8 and USearch float16 graphs and is 1.18–1.21× faster than effort 50. Effort 30 does not meet it, and SVS LVQ has no qualifying window below 50, so the dev-fastest library would not change on any CPU. Dividing the held-out ratio by the library's dev gain gives CQADupStack ratios of 1.77 on AMD and 1.80 on Graviton4, instead of 2.13 and 2.15, and leaves Intel at 1.45. The pre-registered CQADupStack ratios on AMD and Graviton4 therefore overstate our advantage by about 1.2×, and ours stays faster. This adjustment is descriptive; the tests use the frozen points.

## 5.3 Latency: six of six

> “Our cascade was faster than the dev-fastest library in all six pre-registered latency tests, and all of them pass after Holm (Table 4, Figure 4). The ratios range from 1.45 to 2.83, with a geometric mean of 2.25 over the six tests.”

> “The result holds for 0.5M to 1M vectors, one model, three cloud CPUs, one query at a time and one thread. At the 99th percentile the geometric mean ratio is 1.65, with the fault rule applied, so our tail was also shorter here than the library's.”

Figure 4 caption: “Six of six, with and without the fault rule” — library time / our time per CPU and set with the 95% paired bootstrap interval over the six instances; filled: pre-registered tests; open: post hoc rerun with our index preloaded; dotted: parity, right of it ours is faster.

## 5.4 Page faults, the fault rule and the preloaded rerun

Our index memory-maps its int8 rows and float16 vectors, while the libraries read their indexes into anonymous memory. The pre-read before each job loads our files into the page cache, but the operating system can evict pages again before or during the timed pass, which then reads them back from disk. A server whose index shares the page cache with other I/O can see the same effect. The post-freeze runs of the main study show this directly: every slow round of ours had at least 12,306 major page faults in its timed pass (median 72,136), against a median of 0 in our other rounds, and no library round was slow (Appendix F).

In the replication the fault rule was the same for every system in form, but in practice it only ever reran or dropped our jobs. Every job over the limit was ours, on MS MARCO, where our mapped files are largest. On the rerun, three of the four timed jobs and all four native-clock jobs passed. Only one block was dropped (AMD, MS MARCO, block 3: 25,355 and then 50,264 major faults in our timed pass). With that block put back, the AMD MS MARCO ratio falls to 2.00 and the one-sided _p_ rises to 0.051, which would not pass.

> “That one pre-registered pass therefore depends on the rule, which treats a job whose index was read from disk during timing as invalid. Its result describes a server whose index stays in the page cache.”

To remove that dependence, the authors added a product option that reads the int8 rows and the float16 vectors into anonymous memory at load (`SS_HNSW_PRELOAD=1`; result lists byte-identical to the mapped index). They ran the six tests again with the same plans, seeds and six fresh instances per CPU type, with every job of ours preloaded. The rerun was planned and frozen with file hashes before it ran (`POSTHOCFREEZE.json`), but it follows the replication results and is post hoc. All six latency tests pass (Table 4, Figure 4; ratios 1.41–2.75, geometric mean 2.17), with all 72 blocks kept, no fault rerun and no dropped block. The quality tests read the same lists and give the same results (three of six pass). Preloading made our query 5.4% slower (geometric mean). At 1M vectors it reads about 2 GB before the first query (int8 rows 0.5 GB, float16 vectors 1.5 GB), where the mapped index loads lazily. It also keeps that memory anonymous, where the mapping lets the operating system reclaim pages under memory pressure.

> “The option therefore stays off by default, and the default keeps its dependence on the page cache (Section 7.4).”

**Sensitivity of the latency result.** Three analyses show how the six pre-registered ratios depend on the protocol. None of them is confirmatory, and the tests above use the frozen protocol:

- _Frozen protocol:_ 1.45–2.83×; all six tests pass.
- _Dropped block put back:_ the AMD, MS MARCO ratio falls to 2.00× with one-sided _p_ = 0.051, so that test would not pass.
- _Grid floor:_ the dev-gain adjustment of Section 5.2 gives 1.77× (AMD) and 1.80× (Graviton4) on CQADupStack instead of 2.13× and 2.15×; descriptive, not a new measurement.
- _Index preloaded (post hoc rerun):_ 1.41–2.75×; all six tests pass (Table 4).

## 5.5 Quality

**Non-inferiority.** Quality non-inferiority to the dev-fastest library passed on MS MARCO on all three CPUs and failed on CQADupStack on all three (Table 4). On CQADupStack the mean difference to the library is between −0.0010 and 0.0000 nDCG@10. On Intel and Graviton4 the lower bound falls below the margin of −0.0021. On AMD it lies just above it (one-sided _p_ = 0.021), and the test fails only after the Holm correction over the six tests. The joint claim, faster and not worse than the library by more than 0.5% of exact quality, holds in three of six pairs, all on MS MARCO.

**Retention.** Whether our point keeps 99% of exact quality is a separate, descriptive question. On MS MARCO it keeps 0.9981 of exact quality with a bound of 0.9958, so it meets 99% by the bound. On CQADupStack it keeps 0.9910 by the point estimate with a bound of 0.9867, so it does not meet 99% by the bound, and neither does any of the three libraries. This pattern is what selection at the boundary leads to: the fastest configuration that passes on dev sits near the boundary, so fresh data move it either way (Section 7.3).

> “On CQADupStack the speed advantage is therefore shown at a retained quality that is not established at 99%.”

**Covers:** Section 5, “Pre-registered replication at 0.5M to 1M vectors” (5.1 Design, 5.2 Frozen points and the grid floor, 5.3 Latency: six of six, 5.4 Page faults, the fault rule and the preloaded rerun, 5.5 Quality), including Table 4 and Figures 3–4 as captioned in the chunk.
