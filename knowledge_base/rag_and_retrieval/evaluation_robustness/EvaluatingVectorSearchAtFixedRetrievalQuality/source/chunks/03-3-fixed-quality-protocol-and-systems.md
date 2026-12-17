# **3 Fixed-quality protocol and systems**

### **3 Fixed-quality protocol and systems**

The protocol compares every system at its fastest configuration that keeps a fixed share of the retrieval quality
of exact search. That configuration is chosen on dev queries and frozen before any held-out query runs.


**3.1** **The** **protocol**


**Retained** **retrieval** **quality.** For a query _q_, let _Q_ sys _,q_ be MRR@10 (code sets) or nDCG@10 (BEIR sets)
of a system’s final document ranking, and _Q_ exact _,q_ the same measure for exact float32 search over the same
vectors. For a fraction _f_, let

_dq_ = _Q_ sys _,q −_ _f Q_ exact _,q,_

and let _d_ [¯] be the mean of _dq_ over the queries. A configuration _meets_ _f_ when _L_ ( _d_ [¯] ) _≥_ 0, where _L_ is the one-sided
97.5% lower bound of _d_ [¯] from a cluster bootstrap with 10,000 resamples. The main fraction is _f_ = 0 _._ 99; the
main study also reports 0.98 and 0.995 (Appendix D).


**Selection** **and** **freeze.** Queries are split once into dev (60%) and held-out (40%), seed 42. On dev queries
only, the operating point of a system _s_ with declared grid Θ _s_ is its fastest configuration that meets _f_ :



_θ_ _[∗]_



_≥_ 0 _,_



)︁



_s_ [(] _[f]_ [) = arg min]



_Ts_ ( _θ_ ) subject to _L_



(︁ _d_ ¯( _θ_ )



_θ∈_ Θ _s_



where _Ts_ ( _θ_ ) is the median query time of one timed dev round and _d_ [¯] ( _θ_ ) is computed on dev queries. The
points are frozen, with the SHA-256 of every harness file, plan and point file, before any held-out query runs.
Held-out results report each frozen point once and test again whether it meets _f_, by the point estimate and
by the bound. Appendix B.5 gives the freeze and its repair history, and Appendix A every departure from the
plan.


**Timing.** One process runs one system, build and round. It loads a serialised index, warms up on 500 dev
queries and then times every held-out query once, in a permuted order. The timer runs from the query vector
in memory to the retained vector list. The mapping to documents and the quality computation run afterwards,
in shared code. Every system runs single-threaded, pinned to one core on Linux. The index files are read
once before each job, so that the page cache is warm for every system. Our timed call is the production
entry point, which also runs JavaScript orchestration and metadata reads. Its native calls take 55–94% of our
query time in the main study and 80% (median) in the replication. The JavaScript part is part of the tested
implementation, so our timed call measures the product as deployed, not the native method alone.


**Rounds** **and** **ratios.** Each held-out job of the main study runs in _R_ rounds, mostly on different machine
instances; _R_ per CPU comes from A/A runs (Appendix B.3). The latency of a point is the median over
rounds of the per-round median per-query time. A ratio is always _library_ _time_ _divided_ _by_ _our_ _time_, so a ratio
above 1 means that our cascade is faster. Its 95% interval comes from a bootstrap over rounds. “Faster”
means that the whole interval lies above 1, unless we say “by point estimate”. The replication uses instances
as its unit instead (Section 5).


**Units** **and** **notation.** _Configuration_ : one build and search setting of a system. _Point_ (operating point): the
configuration frozen for one system, set, model and fraction. _Family_ : one index type of one library, such as FAISS
HNSW-SQ8. _Cell_ : one CPU, set and model at one fraction; the unit of the main-study tables. _Pair_ : our point
and the point of the dev-fastest library in one cell. _Round_ : one timed pass of a point over the held-out queries.
_Instance_ : one cloud machine; the unit of the replication. _Block_ : in the replication, one timed pass of every system
of a test on one instance.

_f_ : the retained fraction of exact quality (0.99 unless stated). _S_ 1: the stage-1 candidate count of our cascade, its
one search knob. _C_, _H_ : the budget of the generator comparison; the generator returns _C_ candidates, and the int8
screen keeps the best _H_ for rescoring. _kv_ : the number of vectors each system returns, fixed per set and model so
that the exact list holds 10 documents. _ef_ : the search effort of a graph walk.


**3.2** **The** **cascade**


Our system, sweet-ANN [35], stores three forms of each vector (Figure 2). Stage 1 searches 512-bit sign codes
of the first 512 dimensions by Hamming distance. It either walks an HNSW graph [27] built over the codes
( _M_ = 64, _ef_ construction = 800) or scans all codes exactly; the product scans up to 150,000 vectors and walks

above that. Stage 2 scores the stage-1 candidates with an int8 dot product over the same 512 dimensions.
Stage 3 rescores the best candidates with the full 768-dimensional vector, stored as float16. In the pipeline


4

pipeline comparison: each system's own search, timed from the query vector to _kv_ vectors





documents
shared evaluation,

outside the timer











generator comparison:
swaps this stage (top _C_ )



generator comparison: one shared
screen and rescoring for every generator



Figure 2: **One** **cascade,** **two** **comparisons.** Our three stages: a Hamming walk or scan over 512-bit sign codes
returns candidates, an int8 screen keeps the best of them, and float16 vectors rescore those. The generator comparison
swaps only the stage-1 generator and keeps the screen and the rescoring fixed. The pipeline comparison times each
library’s own search, down to its _kv_ retained vectors, against our whole cascade.


Table 2: **Sixteen** **index** **families** **from** **six** **libraries.** Compact list; Table 12 adds the build grids and the identifiers
of the release. “Refine”: the candidates are rescored with the float32 originals.


Family Library Index and search


binary flat FAISS exact Hamming scan of 512-bit codes, refine
binary HNSW FAISS, USearch HNSW on 512-bit (FAISS) or 1-bit (USearch) codes, refine
HNSW float32 FAISS, hnswlib HNSW on float32 vectors
HNSW-SQ8 FAISS HNSW on 8-bit scalar-quantised vectors, refine
HNSW float16, int8 USearch HNSW on float16 or int8 vectors
IVF-PQ fast scan FAISS IVF with 4-bit product quantisation, refine
RaBitQ flat, IVF, HNSW FAISS RaBitQ codes [11] in a flat, IVF or HNSW index, refine
Vamana DiskANN in-memory Vamana graph
Vamana LVQ, LeanVec SVS Vamana with LVQ or LeanVec compression (Intel only)
ScaNN ScaNN brute force, asymmetric hashing, or tree with asymmetric hashing, with and
without SOAR


exact FAISS exact float32 inner product (the latency reference)


comparison the one knob is _S_ 1, and the walk starts at _ef_ = max( _S_ 1 _,_ 50) and adapts its effort per query. The
cascade runs in Node.js through a native addon with Hamming kernels for AVX-512, AVX2 and NEON. In
the main study the _S_ 1 grid includes values below the product’s own floor, which 52 of our 73 frozen points at
_f_ = 0 _._ 99 use; the replication uses only values that the product runs (Appendix B.6).

Stages 2 and 3 only score, prune and reorder what stage 1 admits. This sets a ceiling on retrieval quality
that no rescoring can raise.


**Lemma** **1** (Admission ceiling) **.** _For_ _a_ _query_ _q,_ _let_ _Aq_ _be_ _the_ _set_ _of_ _documents_ _with_ _at_ _least_ _one_ _vector_ _among_
_the_ _stage-1_ _candidates,_ _and_ _let_ _Q_ _[∗]_ _q_ [(] _[A][q]_ [)] _[be]_ _[the]_ _[largest]_ _[value]_ _[of]_ _[Q]_ _[over]_ _[all]_ _[rankings]_ _[of]_ _[documents]_ _[from]_ _[A][q][.]_ _[Then]_

_Qsys,q_ _≤_ _Q_ _[∗]_ _q_ [(] _[A][q]_ [)] _[.]_ _[If]_ _[q]_ _[has]_ _[a]_ _[single]_ _[relevant]_ _[document]_ _[r][q][,]_ _[then]_ _[Q][sys][,q]_ _[≤]_ **[1]** [[] _[r][q]_ _[∈]_ _[A][q]_ []] _[,]_ _[so]_ _[the]_ _[mean]_ _[of]_ _[Q][sys]_ _[over]_

_the_ _queries_ _is_ _at_ _most_ _the_ _share_ _of_ _queries_ _whose_ _relevant_ _document_ _stage_ _1_ _admits._


_Proof._ Stage 2 scores only the stage-1 candidates, and stage 3 rescores only the candidates that stage 2 keeps.
The final ranking therefore holds only documents from _Aq_, and its quality is at most the best quality of any
ranking of _Aq_ . With a single relevant document, MRR@10 and nDCG@10 are at most 1, and both are 0 when
that document is not in the ranking.


The lemma separates the two ways in which the cascade can lose quality: stage 1 can fail to admit a
relevant document, and stages 2 and 3 can rank an admitted one too low. Section 6.3 measures the first part
alone.


**3.3** **Libraries,** **sets** **and** **machines**


**Libraries.** We compare 16 index families from six libraries (Table 2), with exact float32 search in FAISS as
the latency reference. All libraries except ScaNN are built from pinned sources with `-O3` `-march=native` on
each machine and called through their C++ API. ScaNN runs from its published Python wheel through its
Python binding, and we do not subtract its fixed overhead of 1.7–2.7 _µ_ s per query (Appendix B.7). SVS LVQ
and LeanVec run on Intel only, DiskANN has no ARM build, and ScaNN has no macOS wheel.


5

Table 3: **Seven** **main-study** **sets** **of** **7k** **to** **1M** **vectors.** Below the rule: the two replication sets. Queries: dev /
held-out, split 60/40 with seed 42. The four GCSN sets share one query set. Table 10 adds document counts and the
bootstrap clusters.


Set Study Kind Vectors Queries Metric


GCSN-7k main code 6,918 3,600 / 2,400 MRR@10
GCSN-20k main code 20,000 3,600 / 2,400 MRR@10
AdvTest main code 21,731 1,800 / 1,200 MRR@10
FiQA main BEIR 57,638 389 / 259 nDCG@10
GCSN-140k main code 140,449 3,600 / 2,400 MRR@10
Quora main BEIR 522,931 6,000 / 4,000 nDCG@10
GCSN-1M main code 1,004,739 3,600 / 2,400 MRR@10


CQADupStack replication BEIR 457,199 7,887 / 5,258 nDCG@10
MS MARCO replication BEIR 1,000,000 4,188 / 2,792 nDCG@10


**Sets** **and** **models.** The main study uses seven sets, each embedded with three 768-dimensional models:
CodeRankEmbed [37], jina-embeddings-v2-base-code [12] and bge-base-en-v1.5 [46] (Table 3). Five are code
search: four sizes of one query set from the CodeSearchNet test splits in six languages [16] (GCSN-7k to
GCSN-1M, GCSN being our internal name; the larger corpora add distractor functions) and AdvTest [26]. Two
are BEIR sets [39], FiQA and Quora. The replication adds two BEIR sets, CQADupStack and a 1M-passage
sample of MS MARCO, embedded with bge-base-en-v1.5 only. One shared function maps each system’s
retained vectors to documents and computes the quality (Appendix B.1).


**Machines.** We time on five CPUs. Intel Xeon 6975P-C (Granite Rapids), AMD EPYC 9R45 (Zen 5) and
AWS Graviton4 are AWS instances and run the full grid. An AMD EPYC Milan VM and an Apple M3 Max
laptop run a reduced grid with the operating points of AMD and Graviton4 (Appendix B.4). In the text we
call them Intel, AMD, Graviton4, EPYC Milan VM and M3 Max.


**3.4** **Two** **comparisons**


The main study runs two comparisons (Figure 2). The _generator_ _comparison_ asks which candidate generator
works best when everything after generation is the same. Each generator returns its top _C_ vector ids, and
one shared path scores them with the int8 dot product, keeps the best _H_ and rescores those with the float16
vectors. Its grid declares _C_ _∈{_ 100 _,_ 200 _,_ 400 _,_ 1000 _}_ and _H_ _∈{_ 50 _,_ 100 _}_ plus _H_ = _C_, and nothing is selected
per generator. The shared stages are equal in output but not in speed: our addon runs SIMD kernels, the
libraries’ shared path scalar code. Section 6 removes this difference by measurement.

The _pipeline_ _comparison_ asks how fast each library’s own search is at the same retained quality. Each
library returns its top _kv_ vectors, with one shared refine routine where a family refines, and every system is
selected on dev at _f_ . The replication repeats only the pipeline comparison, at _f_ = 0 _._ 99. Appendix B.9 lists
how both comparisons depart from a production deployment, in directions that favour either side.
