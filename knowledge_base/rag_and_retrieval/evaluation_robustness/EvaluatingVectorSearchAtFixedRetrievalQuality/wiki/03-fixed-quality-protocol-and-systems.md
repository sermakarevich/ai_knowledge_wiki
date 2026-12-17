> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 3 Fixed-quality protocol and systems
**In one sentence:** Every system is compared at the fastest configuration that, on dev queries, provably retains a fixed fraction — mainly 99% — of exact float32 search quality, with that configuration frozen before held-out queries are timed.

## Key points
- A configuration "meets" fraction *f* only if the one-sided 97.5% lower bound *L*(*d̄*) from a 10,000-resample cluster bootstrap is ≥ 0, where *dq* = *Q*sys,*q* − *f*·*Q*exact,*q* and *d̄* is its mean over queries; the main fraction is *f* = 0.99, with 0.98 and 0.995 also reported.
- Queries are split once into 60% dev / 40% held-out (seed 42); each system's operating point is its fastest dev configuration meeting *f*, then frozen with the SHA-256 of every harness file, plan and point file before any held-out query runs.
- Timing runs one process per system/build/round, single-threaded and pinned to one core on Linux, from the query vector in memory to the retained vector list, after a 500-query dev warm-up, with held-out queries each timed once in permuted order.
- The timed call is the production entry point, including JavaScript orchestration and metadata reads: native calls are 55–94% of query time in the main study and 80% (median) in the replication.
- Latency is the median over rounds of the per-round median per-query time; ratios are always *library time / our time*, so a ratio above 1 means the cascade is faster, and "faster" means the whole bootstrap 95% interval lies above 1.
- The sweet-ANN cascade has three stages over three stored forms of each vector: 512-bit sign codes of the first 512 dimensions (Hamming), int8 vectors over the same 512 dimensions, and float16 full 768-dimensional vectors for rescoring.
- Stages 2 and 3 can only score, prune and reorder what stage 1 admits, so stage-1 admission sets a ceiling on retrieval quality that no rescoring can raise (Lemma 1).
- The comparison covers 16 index families from six libraries plus exact FAISS float32 as the latency reference, seven main-study sets of 6,918 to 1,004,739 vectors, and five CPUs, in two comparisons: a shared-stage generator comparison and each library's own pipeline at the same retained quality.

---
## 3.1 The protocol

The protocol compares every system at its fastest configuration that keeps a fixed share of the retrieval quality of exact search. That configuration is chosen on dev queries and frozen before any held-out query runs.

**Retained retrieval quality.** For a query *q*, let *Q*sys,*q* be MRR@10 (code sets) or nDCG@10 (BEIR sets) of a system's final document ranking, and *Q*exact,*q* the same measure for exact float32 search over the same vectors. For a fraction *f*:

> *dq* = *Q*sys,*q* − *f*·*Q*exact,*q*

Let *d̄* be the mean of *dq* over the queries. A configuration *meets* *f* when *L*(*d̄*) ≥ 0, where *L* is the one-sided 97.5% lower bound of *d̄* from a cluster bootstrap with 10,000 resamples. The main fraction is *f* = 0.99; the main study also reports 0.98 and 0.995 (Appendix D).

**Selection and freeze.** Queries are split once into dev (60%) and held-out (40%), seed 42. On dev queries only, the operating point of a system *s* with declared grid Θ*s* is its fastest configuration that meets *f*:

> *θ\**s*(*f*) = arg minθ∈Θs *Ts*(θ) subject to *L*(*d̄*(θ)) ≥ 0

where *Ts*(θ) is the median query time of one timed dev round and *d̄*(θ) is computed on dev queries. The points are frozen, with the SHA-256 of every harness file, plan and point file, before any held-out query runs. Held-out results report each frozen point once and test again whether it meets *f*, by the point estimate and by the bound. Appendix B.5 gives the freeze and its repair history, and Appendix A every departure from the plan.

**Timing.** One process runs one system, build and round. It loads a serialised index, warms up on 500 dev queries and then times every held-out query once, in a permuted order. The timer runs from the query vector in memory to the retained vector list. The mapping to documents and the quality computation run afterwards, in shared code. Every system runs single-threaded, pinned to one core on Linux. The index files are read once before each job, so that the page cache is warm for every system. Our timed call is the production entry point, which also runs JavaScript orchestration and metadata reads. Its native calls take 55–94% of our query time in the main study and 80% (median) in the replication.

> "The JavaScript part is part of the tested implementation, so our timed call measures the product as deployed, not the native method alone."

**Rounds and ratios.** Each held-out job of the main study runs in *R* rounds, mostly on different machine instances; *R* per CPU comes from A/A runs (Appendix B.3). The latency of a point is the median over rounds of the per-round median per-query time. A ratio is always *library time divided by our time*, so a ratio above 1 means that our cascade is faster. Its 95% interval comes from a bootstrap over rounds. "Faster" means that the whole interval lies above 1, unless we say "by point estimate". The replication uses instances as its unit instead (Section 5).

**Units and notation.** *Configuration*: one build and search setting of a system. *Point* (operating point): the configuration frozen for one system, set, model and fraction. *Family*: one index type of one library, such as FAISS HNSW-SQ8. *Cell*: one CPU, set and model at one fraction; the unit of the main-study tables. *Pair*: our point and the point of the dev-fastest library in one cell. *Round*: one timed pass of a point over the held-out queries. *Instance*: one cloud machine; the unit of the replication. *Block*: in the replication, one timed pass of every system of a test on one instance.

*f*: the retained fraction of exact quality (0.99 unless stated). *S*1: the stage-1 candidate count of our cascade, its one search knob. *C*, *H*: the budget of the generator comparison; the generator returns *C* candidates, and the int8 screen keeps the best *H* for rescoring. *kv*: the number of vectors each system returns, fixed per set and model so that the exact list holds 10 documents. *ef*: the search effort of a graph walk.

## 3.2 The cascade

Our system, sweet-ANN [35], stores three forms of each vector (Figure 2). Stage 1 searches 512-bit sign codes of the first 512 dimensions by Hamming distance. It either walks an HNSW graph [27] built over the codes (*M* = 64, *ef* construction = 800) or scans all codes exactly; the product scans up to 150,000 vectors and walks above that. Stage 2 scores the stage-1 candidates with an int8 dot product over the same 512 dimensions. Stage 3 rescores the best candidates with the full 768-dimensional vector, stored as float16.

In the pipeline comparison, the one knob is *S*1, and the walk starts at *ef* = max(*S*1, 50) and adapts its effort per query. The cascade runs in Node.js through a native addon with Hamming kernels for AVX-512, AVX2 and NEON. In the main study the *S*1 grid includes values below the product's own floor, which 52 of our 73 frozen points at *f* = 0.99 use; the replication uses only values that the product runs (Appendix B.6).

Figure 2 separates the two comparisons sharing this cascade: the generator comparison swaps only the stage-1 generator and keeps the screen and the rescoring fixed, while the pipeline comparison times each library's own search, down to its *kv* retained vectors, against our whole cascade.

Stages 2 and 3 only score, prune and reorder what stage 1 admits. This sets a ceiling on retrieval quality that no rescoring can raise.

**Lemma 1 (Admission ceiling).** For a query *q*, let *Aq* be the set of documents with at least one vector among the stage-1 candidates, and let *Q*∗*q*(*Aq*) be the largest value of *Q* over all rankings of documents from *Aq*. Then *Q*sys,*q* ≤ *Q*∗*q*(*Aq*). If *q* has a single relevant document *rq*, then *Q*sys,*q* ≤ **1**[*rq* ∈ *Aq*], so the mean of *Q*sys over the queries is at most the share of queries whose relevant document stage 1 admits.

*Proof.* Stage 2 scores only the stage-1 candidates, and stage 3 rescores only the candidates that stage 2 keeps. The final ranking therefore holds only documents from *Aq*, and its quality is at most the best quality of any ranking of *Aq*. With a single relevant document, MRR@10 and nDCG@10 are at most 1, and both are 0 when that document is not in the ranking.

The lemma separates the two ways in which the cascade can lose quality: stage 1 can fail to admit a relevant document, and stages 2 and 3 can rank an admitted one too low. Section 6.3 measures the first part alone.

## 3.3 Libraries, sets and machines

**Libraries.** We compare 16 index families from six libraries (Table 2), with exact float32 search in FAISS as the latency reference. All libraries except ScaNN are built from pinned sources with `-O3` `-march=native` on each machine and called through their C++ API. ScaNN runs from its published Python wheel through its Python binding, and we do not subtract its fixed overhead of 1.7–2.7 µs per query (Appendix B.7). SVS LVQ and LeanVec run on Intel only, DiskANN has no ARM build, and ScaNN has no macOS wheel.

Table 2: **Sixteen index families from six libraries.** Compact list; Table 12 adds the build grids and the identifiers of the release. "Refine": the candidates are rescored with the float32 originals.

| Family | Library | Index and search |
|---|---|---|
| binary flat | FAISS | exact Hamming scan of 512-bit codes, refine |
| binary HNSW | FAISS, USearch | HNSW on 512-bit (FAISS) or 1-bit (USearch) codes, refine |
| HNSW float32 | FAISS, hnswlib | HNSW on float32 vectors |
| HNSW-SQ8 | FAISS | HNSW on 8-bit scalar-quantised vectors, refine |
| HNSW float16, int8 | USearch | HNSW on float16 or int8 vectors |
| IVF-PQ fast scan | FAISS | IVF with 4-bit product quantisation, refine |
| RaBitQ flat, IVF, HNSW | FAISS | RaBitQ codes [11] in a flat, IVF or HNSW index, refine |
| Vamana | DiskANN in-memory | Vamana graph |
| Vamana LVQ, LeanVec | SVS | Vamana with LVQ or LeanVec compression (Intel only) |
| ScaNN | ScaNN | brute force, asymmetric hashing, or tree with asymmetric hashing, with and without SOAR |
| exact | FAISS | exact float32 inner product (the latency reference) |

**Sets and models.** The main study uses seven sets, each embedded with three 768-dimensional models: CodeRankEmbed [37], jina-embeddings-v2-base-code [12] and bge-base-en-v1.5 [46] (Table 3). Five are code search: four sizes of one query set from the CodeSearchNet test splits in six languages [16] (GCSN-7k to GCSN-1M, GCSN being our internal name; the larger corpora add distractor functions) and AdvTest [26]. Two are BEIR sets [39], FiQA and Quora. The replication adds two BEIR sets, CQADupStack and a 1M-passage sample of MS MARCO, embedded with bge-base-en-v1.5 only. One shared function maps each system's retained vectors to documents and computes the quality (Appendix B.1).

Table 3: **Seven main-study sets of 7k to 1M vectors.** Below the rule: the two replication sets. Queries: dev / held-out, split 60/40 with seed 42. The four GCSN sets share one query set. Table 10 adds document counts and the bootstrap clusters.

| Set | Study | Kind | Vectors | Queries | Metric |
|---|---|---|---|---|---|
| GCSN-7k | main | code | 6,918 | 3,600 / 2,400 | MRR@10 |
| GCSN-20k | main | code | 20,000 | 3,600 / 2,400 | MRR@10 |
| AdvTest | main | code | 21,731 | 1,800 / 1,200 | MRR@10 |
| FiQA | main | BEIR | 57,638 | 389 / 259 | nDCG@10 |
| GCSN-140k | main | code | 140,449 | 3,600 / 2,400 | MRR@10 |
| Quora | main | BEIR | 522,931 | 6,000 / 4,000 | nDCG@10 |
| GCSN-1M | main | code | 1,004,739 | 3,600 / 2,400 | MRR@10 |
| CQADupStack | replication | BEIR | 457,199 | 7,887 / 5,258 | nDCG@10 |
| MS MARCO | replication | BEIR | 1,000,000 | 4,188 / 2,792 | nDCG@10 |

**Machines.** We time on five CPUs. Intel Xeon 6975P-C (Granite Rapids), AMD EPYC 9R45 (Zen 5) and AWS Graviton4 are AWS instances and run the full grid. An AMD EPYC Milan VM and an Apple M3 Max laptop run a reduced grid with the operating points of AMD and Graviton4 (Appendix B.4). In the text we call them Intel, AMD, Graviton4, EPYC Milan VM and M3 Max.

## 3.4 Two comparisons

The main study runs two comparisons (Figure 2). The *generator* comparison asks which candidate generator works best when everything after generation is the same. Each generator returns its top *C* vector ids, and one shared path scores them with the int8 dot product, keeps the best *H* and rescores those with the float16 vectors. Its grid declares *C* ∈ {100, 200, 400, 1000} and *H* ∈ {50, 100} plus *H* = *C*, and nothing is selected per generator. The shared stages are equal in output but not in speed: our addon runs SIMD kernels, the libraries' shared path scalar code. Section 6 removes this difference by measurement.

The *pipeline* comparison asks how fast each library's own search is at the same retained quality. Each library returns its top *kv* vectors, with one shared refine routine where a family refines, and every system is selected on dev at *f*. The replication repeats only the pipeline comparison, at *f* = 0.99. Appendix B.9 lists how both comparisons depart from a production deployment, in directions that favour either side.

**Covers:** Section 3, "Fixed-quality protocol and systems" (§3.1–3.4)
