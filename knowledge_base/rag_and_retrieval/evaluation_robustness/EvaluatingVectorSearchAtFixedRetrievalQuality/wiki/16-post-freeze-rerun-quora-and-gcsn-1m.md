> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# F Post-freeze rerun on Quora and GCSN-1M, and the slow rounds
**In one sentence:** At _f_ = 0.99 the post-freeze rerun on Quora and GCSN-1M has the frozen cascade faster by point estimate in 13 of 15 cells (geometric-mean ratio 1.72), while its rare slow rounds cluster on a few instances and every post-freeze slow round carries at least 12,306 major page faults.
## Key points
- A round is slow when "its median exceeds 3 × the fastest round of the same point"; by that definition 404 of 14,902 timed rounds (2.7%) in the main study are slow, all on Quora and GCSN-1M and some by a factor of several hundred, while none of the 95,040 library rounds is.
- In the post-freeze runs the cascade has 43 slow rounds in 852 and the libraries 0 in 2516; every slow cascade round has at least 12,306 major page faults in its timed pass (median 72,136), against a median of 0 in the other rounds.
- Stage clocks in the generator comparison place the extra time of 12 of 16 slow rounds in full-vector rescoring (the float16 vector file) and of the other 4 in the int8 screen (the int8 rows); "the generator is never the slow stage."
- The source of the main-study tail (Section 7.4) is not established: the JavaScript part of the timed call (native calls take a median of 67% of it) and the page cache are candidates that "we did not test."
- The pipeline rerun at _f_ = 0.99, Quora and GCSN-1M, compares the frozen point against the library fastest on dev: the geometric mean of the ratio over the 15 cells is 1.72, with ours faster by point estimate in 13 cells (Table 27).
- The cascade's native calls take 55–94% of its timed query (median 67%); the rest is JavaScript orchestration and metadata reads.
- The shipped default (_S_1 = 400) takes 0.2–2.6 × the time of the frozen point — more where the frozen point uses a smaller _S_1 (below the product floor), less only on GCSN-1M with bge, where the frozen point uses _S_1 = 2000 or 3000 and the default retains only 0.9712 of exact quality, below _f_ = 0.99.
- In the appended code ablation (Table 28), at _C_ = 400 the 768-bit codes meet _f_ = 0.99 in 20 of 21 cells (sign or rotation), against 16 of 21 for the 512-bit versions.

---
## Slow rounds in the main study
Counting a round as slow when its median exceeds 3 × the fastest round of the same point:

- 404 of 14,902 timed rounds (2.7%) are slow, all on Quora and GCSN-1M, some by a factor of several hundred; none of the 95,040 library rounds is slow.
- The slow rounds cluster on a few machine instances.
- Every record of the post-freeze runs counts the major page faults of its timed pass. The cascade had 43 slow rounds in 852; the libraries 0 in 2516.
- Every slow round of the cascade had at least 12,306 major page faults in its timed pass (median 72,136), against a median of 0 in the other rounds.
- In the generator comparison, stage clocks place the extra time of 12 of the 16 slow rounds in the full-vector rescoring (the float16 vector file) and of the other 4 in the int8 screen (the int8 rows); the generator is never the slow stage. Section 5.4 gives the mechanism.

## The main-study tail
The source of the main-study tail (Section 7.4) is not established. The JavaScript part of the timed call (the native calls take a median of 67% of it) and the page cache are candidates that were not tested.

## The pipeline rerun
On Quora and GCSN-1M the frozen point and the library fastest on dev were rerun at _f_ = 0.99, with the CPU's _R_ rounds (Table 27). The geometric mean of the ratio over the 15 cells is 1.72 (ours faster by point estimate in 13). The native calls of the cascade take 55–94% of its timed query (median 67%); the rest is JavaScript orchestration and metadata reads.

The shipped default (_S_1 = 400) takes 0.2–2.6 × the time of the frozen point: more where the frozen point uses a smaller _S_1 (below the product floor), less on GCSN-1M with bge, where the frozen point uses _S_1 = 2000 or 3000 and the default retains only 0.9712 of exact quality, below _f_ = 0.99.

Table 27: "The large-set pattern holds in a rerun with page-fault counts." Post-freeze pipeline comparison, held-out, _f_ = 0.99, Quora and GCSN-1M: library / our latency of the rerun (median over rounds, 95% bootstrap interval), our slow rounds, the native share of our time, and our shipped default (_S_1 = 400) as time relative to our frozen point / retained share.

| CPU | Set | Model | Library | Ratio | Slow | Native | Default |
|---|---|---|---|---|---|---|---|
| AMD | GCSN-1M | bge | FAISS HNSW-SQ8 | 2.17 [2.09, 2.25] | 0 | 0.92 | 0.35 / 0.9712 |
| AMD | GCSN-1M | jina | FAISS HNSW-SQ8 | 2.47 [2.40, 2.51] | 1 | 0.66 | 1.52 / 0.9989 |
| AMD | Quora | CRE | USearch binary HNSW | 2.79 [0.05, 2.82] | 2 | 0.59 | 2.55 / 0.9996 |
| AMD | Quora | bge | FAISS RaBitQ-HNSW | 1.22 [0.04, 1.25] | 3 | 0.55 | 2.42 / 0.9999 |
| AMD | Quora | jina | FAISS binary HNSW | 3.13 [0.04, 3.23] | 3 | 0.61 | 1.90 / 0.9987 |
| Graviton4 | GCSN-1M | bge | FAISS HNSW float32 | 1.90 [1.89, 1.91] | 0 | 0.92 | 0.35 / 0.9712 |
| Graviton4 | GCSN-1M | jina | USearch binary HNSW | 2.12 [1.56, 2.51] | 0 | 0.74 | 1.62 / 0.9989 |
| Graviton4 | Quora | CRE | FAISS binary HNSW | 1.56 [0.02, 2.06] | 2 | 0.66 | 2.65 / 0.9996 |
| Graviton4 | Quora | bge | FAISS binary HNSW | **0.74** [0.01, 0.86] | 1 | 0.62 | 2.28 / 0.9999 |
| Graviton4 | Quora | jina | FAISS binary HNSW | 1.92 [1.55, 2.41] | 0 | 0.67 | 1.84 / 0.9987 |
| Intel | GCSN-1M | bge | FAISS HNSW float32 | 2.23 [1.85, 2.99] | 0 | 0.94 | 0.24 / 0.9712 |
| Intel | GCSN-1M | jina | USearch binary HNSW | 1.32 [0.03, 2.35] | 1 | 0.67 | 1.43 / 0.9989 |
| Intel | Quora | CRE | USearch binary HNSW | 1.70 [1.63, 1.81] | 0 | 0.61 | 2.42 / 0.9996 |
| Intel | Quora | bge | SVS Vamana LeanVec | **0.59** [0.58, 0.61] | 0 | 0.59 | 2.24 / 0.9999 |
| Intel | Quora | jina | FAISS binary HNSW | 2.31 [2.17, 2.65] | 0 | 0.63 | 1.76 / 0.9987 |

## G Code ablation
Table 28 gives the post hoc code ablation of Section 6.3 at every budget.

Table 28: "768-bit codes meet 99% at smaller budgets in more cells." Post hoc code ablation, held-out, exact Hamming scan then float32 rescoring of all _C_ candidates: cells (of 21 set–model pairs) that meet _f_ = 0.99 by the bound, and in brackets the lowest retained share over the cells. Quality only; not timed.

| _C_ | sign, first 512 (ours) | sign, all 768 | rotation, first 512 | rotation, all 768 |
|---|---|---|---|---|
| 100 | 9 (0.932) | 16 (0.981) | 10 (0.945) | 15 (0.980) |
| 200 | 13 (0.970) | 17 (0.988) | 11 (0.967) | 16 (0.980) |
| 400 | 16 (0.982) | 20 (0.996) | 16 (0.982) | 20 (0.994) |

## H Float16 refine, Hamming ties, recall at document level and the self-match check

### Float16 refine for the libraries
The refining dev-fastest libraries of the replication (FAISS HNSW-SQ8 on AMD, FAISS binary HNSW on Graviton4) ran their frozen points with the float16 rows instead of the float32 originals in the refine step (3 cases, held-out, post hoc). Their time changed by a factor of 1.00–1.03 and their retained share by at most 0.0002. In these cases the refine representation does not account for the pipeline results.

### Hamming ties (dev only)
Sign codes produce many equal Hamming distances. On GCSN-7k dev with CodeRankEmbed, the run of tied candidates crosses the stage-1 cut at _C_ = 400 on 97.8% of queries. Changing the order inside tie runs changes the retained candidate set on about 28% of queries, the top-10 documents on about 1.6%, and MRR@10 by at most 0.0001 over 5 random tie orders. This analysis ran on dev before the freeze, with vectors from an earlier embedding run of the same model.

### Recall at document level
On the code sets several vectors map to one document, so vector-level recall could understate how well the top-10 documents agree. Document-level recall@10 (the top-10 documents against the exact top-10 documents) gives the same picture as vector-level recall: 9 of 22 distinct points of ours fall below 0.9, the lowest at 0.78. The vector-to-document mapping therefore does not account for the gap between recall and retrieval quality. A second candidate — that a near neighbour that is not relevant can be replaced by another without changing MRR@10 or nDCG@10 — was not measured. Kuffo et al. [21] find that queries with few relevant documents among their nearest neighbours are common in embedding sets, which makes this candidate plausible. The cause of the gap is not established.

### The self-match check
The replication plan applies the self-match rule of Quora to any query id that is also a corpus id. MS MARCO query and passage ids share one number range, so for 814 of the 6,980 queries the rule removed the passage whose id equals the query id, for every system and for exact search. None of these passages is relevant to its query, but the rule was meant for Quora and has no purpose here. A post hoc check with the rule off changes no top-10 list of any frozen point (0 of the held-out lists), no exact-search quality, no dev selection or library, and no test result.

**Covers:** Appendix F "Post-freeze rerun on Quora and GCSN-1M, and the slow rounds" (slow rounds in the main study, the main-study tail, and the pipeline rerun with Table 27), plus the chunk's appended Appendix G "Code ablation" (Table 28) and Appendix H "Float16 refine, Hamming ties, recall at document level and the self-match check."
