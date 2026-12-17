# Evaluating Vector Search at Fixed Retrieval Quality: A Cross-Architecture CPU Benchmark of ANN Libraries
Source: https://arxiv.org/pdf/2612.14076
Kind: pdf
Fetched: 2026-12-17T09:15:02.927863+00:00
Tool: pdfparse

## Evaluating Vector Search at Fixed Retrieval Quality: A Cross-Architecture CPU Benchmark of ANN Libraries

Marko Sladojević [1] and Marko Arsenović [1,*]


1Faculty of Technical Sciences, University of Novi Sad, 21000 Novi Sad, Serbia

*Correspondence: `arsenovic@uns.ac.rs`


**Abstract**


Approximate nearest-neighbour indexes are usually compared at a recall target, although applications
see the retrieval quality of the final ranking; on code search, recall misjudged that quality in both directions
(exploratory). We therefore hold each system to its fastest configuration that keeps 99% of exact-search

MRR@10 or nDCG@10 on development queries by a bootstrap lower bound, frozen before any held-out
query runs; this selects configurations and guarantees nothing for new queries. Our system, sweet-ANN
from the open-source sweet-search engine, finds candidates with binary codes (an exact scan up to 150k
vectors, an HNSW walk above) and rescores them. It is compared with six libraries (FAISS, USearch,
hnswlib, ScaNN, DiskANN and Intel SVS) on five x86 and ARM CPUs, one query at a time on one core.
In a pre-registered replication on two fresh sets of 0.5M and 1M vectors, with one embedding model and
three cloud CPUs, it was faster than the dev-fastest library in all six latency tests under the declared
page-fault rule (1.45–2.83 _×_ ), also with the index preloaded (post hoc). Faster and non-inferior together
held in three of six tests, all on MS MARCO; on CQADupStack neither our system nor the selected
libraries kept 99% by the held-out bound. The harness, frozen configurations and records are released.

### **1 Introduction**


Dense retrieval for code search and question answering often runs on one CPU core, next to the application,
over a corpus of thousands to about a million vectors. At this size every design is practical: an exact scan,
a quantised flat scan, a graph or a partition index. Benchmarks such as ANN-Benchmarks [2] made the
comparison of these designs routine and repeatable, and they rank them by recall against the exact neighbours.
A deployed system, however, rescores the candidates and maps vectors to documents, and its users see the
retrieval quality of the final ranking: how high the relevant documents rank, by MRR@10 or nDCG@10.
Recent work argues that neighbour recall can mislead about that quality [5, 7, 21].

We find that a recall target misjudges retrieval quality in both directions (Figure 1), and we show that at
_k_ = 10 every recall gate between 0.1 and 0.9 can reject a configuration that meets a quality target and accept
one that misses it (Proposition 2). On our code-search sets, 9 of 22 distinct operating points of our cascade
have recall@10 between 0.78 and 0.9, yet keep 99% of the retrieval quality of exact search (exploratory). A
recall gate at 0.9 would reject all of them. On two fresh sets the gap is smaller, but a gate at 0.9 still admits
32 and 60 configurations that miss the quality target, and a gate at 0.95 rejects 31 and 26 configurations that
meet it.

We ask: _at_ _a_ _fixed_ _fraction_ _of_ _the_ _retrieval_ _quality_ _of_ _exact_ _search,_ _which_ _index_ _answers_ _a_ _single_ _query_
_fastest_ _on_ _a_ _CPU,_ _and_ _how_ _does_ _the_ _answer_ _change_ _with_ _corpus_ _size_ _and_ _CPU?_ The system under test is
sweet-ANN, the binary cascade of the open-source code-search engine sweet-search [35]: a 512-bit sign code
of each vector, an exact scan of the codes up to 150,000 vectors and an HNSW graph on them above that,
an int8 screen and float16 rescoring. The method is not new (Section 2). The question is how fast a careful
implementation of it is against the main CPU libraries when all of them are held to the same retrieval quality.
The tool is ours, so we treat the study as a test of our own design and fix its rules in advance.

ANN-Benchmarks and Big-ANN [33] select operating points at a recall target and do not pre-register
them. Iceberg [5] follows the loss through the whole pipeline, and Lin [25] measures retrieval quality inside
Lucene. VecDBLens [50] reports throughput among configurations that keep at least 99% of exact-search
quality measured with relevance labels, so a quality-retention ratio is not new in itself. None of these studies
selects the operating point on dev queries with a confidence bound, freezes it, and tests the comparison on
fresh data.

Each system in our protocol runs at the fastest configuration of its declared grid that keeps a fraction
_f_ = 0 _._ 99 of exact-search MRR@10 or nDCG@10. The configuration is chosen on dev queries with a clusterbootstrap bound and frozen with file hashes before any held-out query runs (Section 3). An exploratory main


1

(b) replication sets, every dev configuration (post hoc)



1.00


0.99


0.98


0.97


0.96


0.95


0.94


0.93


0.92



(a) main study, frozen points, held-out (exploratory)










|Col1|rejected by a recall gate,<br>meets the quality target|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
||sweet-ANN, code set<br>sweet-ANN, BEIR set<br>dev-fastest library, code set<br>dev-fastest library, BEIR set|sweet-ANN, code set<br>sweet-ANN, BEIR set<br>dev-fastest library, code set<br>dev-fastest library, BEIR set|sweet-ANN, code set<br>sweet-ANN, BEIR set<br>dev-fastest library, code set<br>dev-fastest library, BEIR set|passes a recall gate,<br>misses the quality target|passes a recall gate,<br>misses the quality target|
|||||||
|||||||
|||||||
|||||||
|||||||
|||||||
|||||||


|Col1|rejected by a recall gate,<br>meets the quality target|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
||library, meets the target<br>library, misses it<br>sweet-ANN|library, meets the target<br>library, misses it<br>sweet-ANN|library, meets the target<br>library, misses it<br>sweet-ANN|passes<br>misses the|a recall gate,<br>  quality target|
|||||||
|||||||
|||||||
|||||||
|||||||
|||||||
|||||||



0.80 0.85 0.90 0.95 1.00

recall@10 of the retained vectors



0.80 0.85 0.90 0.95 1.00

recall@10 of the retained vectors



Figure 1: **Recall** **misjudges** **retrieval** **quality** **in** **both** **directions.** Recall@10 of the retained vectors against the
retained share of exact retrieval quality, with a recall gate at 0.9 and the quality target at 0.99. Shaded: the gate
rejects configurations that meet the target (top left) or passes configurations that miss it (bottom right). (a) Main
study, held-out, exploratory: the 58 distinct frozen points at _f_ = 0 _._ 99; filled ours, open the dev-fastest libraries; circles
code sets, triangles BEIR sets. (b) Replication sets, dev queries, post hoc: all 480 configurations, marked by meeting
the target by the bound; 64 lie outside the axes, all missing it. The lighter dotted line in (b) is a gate at 0.95.


study on seven sets of 7k to 1M vectors suggested that the cascade is faster on the large ones. We tested that
pattern in a pre-registered replication on two fresh sets of 0.5M and 1M vectors. There the cascade was faster
than the dev-fastest library in all six tests, with one embedding model on three cloud CPUs (1.45–2.83 _×_,
Section 5). It was faster again in all six with the index preloaded into memory, a post hoc rerun that removes
the page-fault rule that one pre-registered pass needed. Quality non-inferiority to that library was established
on MS MARCO and not on CQADupStack, where neither our point nor the selected libraries kept 99% by
the held-out bound; faster and non-inferior together held in three of six tests. In a separate, post hoc analysis
on 7k to 1M vectors, with the same codes and graph-construction parameters, FAISS and USearch binary
HNSW took 1.6–4.7 _×_ as long as our binary walk, which on MS MARCO computes slightly more distances
than FAISS (Section 6). The advantage depends on corpus size: in the exploratory main study the cascade
was faster on the large sets and slower than an exact binary scan in FAISS on the small code sets of 7k to 22k
vectors (Section 7.4).


**Contributions.**


 - A protocol and harness that compare vector indexes at a fixed share of exact retrieval quality, selected
on dev queries with a confidence bound, frozen, and tested on fresh data (Sections 3 and 8.3).


 - Evidence that a recall target misjudges retrieval quality in both directions (Section 4).


 - A confirmatory speed result on 0.5M to 1M vectors (Section 5) and, separately, an equal-settings
comparison of binary HNSW walks (Section 6).


The replication is confirmatory, the main study is exploratory, and the mechanism checks are post hoc. The
code-set results are exploratory also because our production defaults were tuned earlier on the same code
queries. Our stance is that vector indexes should be compared at a fixed share of exact retrieval quality,
chosen on dev data and tested on fresh data, not at a recall target. Implementations should be compared at
equal distance counts before a speed difference is credited to the algorithm.

### **2 Related work**


**ANN** **benchmarks.** ANN-Benchmarks [2] and the Big-ANN competitions [34, 33] compare libraries by
recall against exact neighbours and by throughput, at up to a billion vectors. Experimental studies of graph
indexes [43, 3] compare many graph methods with the same recall metric. Bang for the Buck [20] compares
vector search on cloud CPUs for cost and speed at fixed recall.


**Alternatives** **to** **neighbour** **recall.** Iceberg [5] argues that recall against exact neighbours can mislead
and follows the loss through the whole pipeline, from the embedding onward. Recall What Matters [7] argues
that Recall@ _k_ forces more computation than the application needs and proposes a distance-based alternative


2

Table 1: **Only** **VecDBLens** **also** **fixes** **a** **share** **of** **exact** **quality;** **none** **selects** **on** **dev** **queries** **and** **tests** **on**
**fresh** **data.** What each study targets and compares. “Relevance”: quality measured with relevance labels on the final
document ranking.


Study Quality target Systems and setting



ANN-Benchmarks,
Big-ANN [2, 33]



recall many libraries, throughput, up to 10 [9] vectors



Bang for the Buck [20] recall libraries on cloud CPUs, cost and speed
Semantic Recall [21] recall of relevant indexes tuned for semantic or tolerant recall
neighbours



Iceberg [5] application quality end-to-end evaluation of vector search, from the embedding onward
Lin [25] relevance HNSW and flat indexes inside Lucene, BEIR
VecDBLens [50] relevance, _≥_ 0 _._ 99 of embeddings, indexes and query settings, CPU and GPU
exact dev selection or fresh-data test



VecDBLens [50] relevance, _≥_ 0 _._ 99 of embeddings, indexes and query settings, CPU and GPU throughput; no
exact dev selection or fresh-data test

This paper relevance, fixed 16 index families from six libraries, behind one rescoring procedure and
fraction of exact as library pipelines; single-query latency on five CPUs; dev-only selection,



16 index families from six libraries, behind one rescoring procedure and
as library pipelines; single-query latency on five CPUs; dev-only selection,
hashed freeze, pre-registered replication



without relevance labels. Semantic recall [21] counts only the exact neighbours that are relevant to the query,
so a list is not charged for missing neighbours that are not relevant; tolerant recall approximates it without
relevance labels, and tuning indexes for either measure improved the cost–quality trade-off. We keep standard
recall as a diagnostic and fix a share of the quality of the final ranking instead. Lin [25] compares HNSW and
flat indexes, with and without quantisation, inside Lucene on BEIR, and reports indexing time, query speed
and quality; earlier work argued that one general engine is enough for dense retrieval [45]. VecDBLens [50]
divides the recall of an ANN configuration, measured against relevance labels, by that of flat exact search
under the same embedding, and compares the throughput of configurations that keep at least 99% of it,
across embedding models, indexes and query settings on CPU and GPU. It therefore already fixes a share
of exact-search quality. It does not select configurations on development queries with a confidence bound,
freeze them, or test the comparison on fresh data, and it does not compare single-query CPU latency across
libraries. Table 1 sets our design next to these studies.


**Indexes** **and** **quantisation.** HNSW [27] is the base graph of our cascade and of FAISS HNSW, hnswlib
and USearch. FAISS [19, 8] provides binary, scalar-quantised, product-quantised [18] and RaBitQ [11, 10]
indexes. ScaNN [13] uses anisotropic quantisation; SOAR [36] adds spilled assignments. DiskANN [17] builds
the Vamana graph; SVS adds LVQ and LeanVec compression to it [1, 38]. Search-time methods such as
CRouting [24], Ada-ef [48], DARTH [4] and VSAG [49] improve the recall–speed curve of graph search; none
of them targets a retrieval-quality fraction, and we do not test them.


**Binary** **codes** **with** **rescoring.** Binary codes followed by a full-vector rerank appear in BPR [47], which
learns the hash. The binary-then-int8 rescoring recipe was described for general embedding models in [32],
and binary quantisation with rescoring is standard in engines: Lucene and Elasticsearch BBQ [40], Qdrant [30]
and Weaviate [44]. Our cascade follows this recipe and adds no new method. Our codes use the sign of the
first 512 of 768 dimensions. That truncation suits models trained for nested dimensions, as in Matryoshka
representations [22]. The model cards and papers of our three models [37, 12, 46] describe contrastive training
and do not report nested-dimension training. The truncation is therefore a design choice of the product, which
this study does not justify. A post hoc check compares it with 768-bit codes and with a random rotation
before the sign (Section 6.3).


**Why** **engines** **are** **not** **compared.** Search engines that ship binary quantisation with rescoring add a server
process, a storage layer, inter-process communication and their own threading. They would add network or
inter-process round trips on top of the search, so we compare libraries called in process. Section 8.1 discusses
Lucene BBQ, the closest production relative of our cascade.


**Methodology.** We follow the advice on reporting performance experiments [14] and on measurement
bias [29], and the cloud-measurement guidance of [23, 41]: repeated rounds on several instances, A/A runs to
size the number of rounds, and intervals for every ratio.


3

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

### **4 Recall misjudges retrieval quality**


In the main study and on each replication set, recall@10 and retrieval quality disagree in both directions
(Figure 1). Some configurations with low recall keep the retrieval quality, and some with high recall lose it.

Recall@10 here is the share of the exact top-10 vectors among a system’s top-10 retained vectors.

The two measures count different things. Recall counts how many exact neighbours a list keeps, and
retrieval quality depends only on where the relevant documents land. Proposition 2 shows that this alone
is enough for a recall gate to fail in both directions. Kuffo et al. [21] report the first direction on their sets:
recall charges a list for missing exact neighbours that are not relevant.


**Proposition** **2** (Recall does not decide the quality target) **.** _Let_ _each_ _document_ _have_ _one_ _vector,_ _let_ _each_ _query_
_have_ _a_ _single_ _relevant_ _document,_ _and_ _let_ _exact_ _search_ _rank_ _that_ _document_ _first._ _Let_ _k_ _≥_ 2 _,_ _let_ _the_ _collection_
_hold_ _at_ _least_ 2 _k_ _vectors,_ _and_ _let_ 0 _< f_ _≤_ 1 _._ _Then_ _there_ _are_ _top-k_ _lists_ _with_ _recall@k_ = 1 _/k_ _on_ _every_ _query_ _that_
_meet_ _f_ _,_ _and_ _top-k_ _lists_ _with_ _recall@k_ = ( _k −_ 1) _/k_ _on_ _every_ _query_ _that_ _miss_ _f_ _._ _Hence,_ _for_ _every_ _gate_ _g_ _with_
1 _/k_ _< g_ _≤_ ( _k −_ 1) _/k,_ _the_ _rule_ _“recall@k_ _≥_ _g”_ _rejects_ _a_ _configuration_ _that_ _meets_ _f_ _and_ _accepts_ _one_ _that_ _misses_
_it._


_Proof._ Let _Eq_ be the exact top- _k_ vectors of _q_, with the relevant vector _rq_ first. For the first list, keep _rq_ in
first place and fill the other _k −_ 1 places with vectors outside _Eq_ . Its recall@ _k_ is 1 _/k_, and _Q_ sys _,q_ = _Q_ exact _,q_ = 1


6

for MRR@10 and nDCG@10. For the second list, take the _k −_ 1 vectors of _Eq_ other than _rq_ and one vector
outside _Eq_ . Its recall@ _k_ is ( _k −_ 1) _/k_, and _Q_ sys _,q_ = 0. In both cases _dq_ is the same for every query, so every
bootstrap resample has the same mean and _L_ ( _d_ [¯] ) = _d_ [¯] . The first list gives _d_ [¯] = 1 _−_ _f_ _≥_ 0 and meets _f_ ; the
second gives _d_ [¯] = _−f_ _<_ 0 and misses it. A gate _g_ in the stated range rejects the first list, because 1 _/k_ _< g_,
and accepts the second, because ( _k −_ 1) _/k_ _≥_ _g_ .


With _k_ = 10, every gate from just above 0.1 up to 0.9 can fail in both directions. The proposition says
only what is possible; the measurements below show what happens on our sets.


**Code** **sets:** **low** **recall,** **full** **quality** **(exploratory).** Our result lists are byte-identical on every CPU, so
the 73 CPU–set–model cells of the main study hold 22 distinct operating points of ours. Of these, 9 have
recall@10 between 0.78 and 0.9, and all 9 keep at least 99% of exact retrieval quality on held-out queries by
the point estimate. A recall@10 gate at 0.9 would have rejected every one of them. All of them are code-set
points, so this result inherits the exploratory status of the code sets (Section 8.1). Document-level recall@10,
which compares the top-10 documents instead of the top-10 vectors, gives the same picture: 9 of 22 points fall
below 0.9, the lowest at 0.78 (Appendix H). Over the 58 distinct frozen points of ours and of the dev-fastest
libraries, 14 have recall@10 below 0.9 and keep 99%, and 6, all of libraries, have recall@10 of at least 0.9 and
miss 99% on held-out queries. In the headline cells, recall@10 of our points has a minimum of 0.78 and a
median of 0.92; for the libraries’ points the two values are 0.81 and 0.93.


**Fresh** **sets:** **the** **gap** **is** **smaller** **but** **runs** **both** **ways** **(post** **hoc).** The replication sets have one vector
per document and BEIR labels. We computed recall@10 for every dev configuration of every system on them:
240 on CQADupStack and 240 on MS MARCO. Of these configurations, 157 on CQADupStack and 133 on
MS MARCO meet _f_ = 0 _._ 99 by the bound. None of them has recall@10 below 0.9 (lowest 0.90 and 0.92), so
the large recall gaps of the code sets do not replicate on these two sets. A recall gate still misjudges quality in
both directions. A gate at 0.9 admits 32 configurations on CQADupStack and 60 on MS MARCO that miss
the quality target. A gate at 0.95 rejects 31 and 26 configurations that meet it.


**Consequence.** A recall target is not a reliable stand-in for a retrieval-quality target on these sets, in either
direction. Proposition 2 shows that the disagreement is possible by construction; we did not measure which
mechanism produces it on our sets, and we state no cause. The protocol of Section 3 therefore selects every
system at a share of exact retrieval quality, which the rest of the paper uses.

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

### **6 Why the binary walk is faster**


This section reports a separate, post hoc result about binary HNSW implementations. It is not part of the
replication of Section 5: only one of the six dev-fastest libraries there is a binary HNSW, and the hardware
counters below compare our walk with FAISS binary HNSW only. At equal settings on the same codes, on
sets of 7k to 1M vectors, our walk is faster than FAISS and USearch binary HNSW. On MS MARCO at a
fixed _ef_, FAISS computes slightly fewer distances than our walk but executes more instructions per distance.


**6.1** **Equal** **settings**


On the seven main-study sets (7k to 1M vectors), at equal settings on the same codes, FAISS and USearch
binary HNSW took 1.6–4.7 _×_ as long as our walk to generate candidates (geometric mean 2.7, 84 comparisons).
These runs came after the main study’s held-out run and used its held-out queries on the three AWS CPUs,
with five rounds and one model per set kind. We added per-query clocks around each stage of the generator
comparison at _C_ = 400, _H_ = 100. We also built the four library graph families at our build ( _M_ = 64,
_ef_ construction = 800). Our walk ran at a fixed _ef_, without its adaptive rule, early termination or huge pages.
Each comparison therefore holds the codes, the graph-construction parameters and _ef_ fixed and reads the
generator clock alone. Equal parameters do not make the graphs identical: each library builds its own
graph, and we did not compare their edges. hnswlib and FAISS HNSW walk the same kind of graph with
768-dimensional float32 distances and took 4.8–28.9 _×_ as long (geometric mean 9.2). That gap is mostly the
cost of the distance function, and it buys candidates of higher quality at small budgets (Section 7.1). All 168
library graph comparisons took longer than our walk.


**6.2** **Data** **structures** **and** **counters**


**Queues.** Reading the sources shows two differences in the data structures. Our walk keeps its candidate
and result queues as one bucket per integer Hamming distance (0 to 512); because a 512-bit distance has only
513 values, a push is _O_ (1) and a pop amortised _O_ (1); FAISS and USearch keep binary heaps. Our exact scan
selects the best _C_ from a histogram of the 513 possible distances. FAISS binary flat keeps a binary heap of


10

Table 5: **Similar** **distance** **counts,** **fewer** **instructions.** (a) Generator-time ratios, other system / ours (above 1:
ours is faster). Equal settings: post-freeze, held-out, seven main-study sets, three AWS CPUs, same codes, build and
_ef_ . M3 Max: post hoc, held-out, _C_ = 400; _n_ = sets. (b) `perf` `stat` per query, MS MARCO 1M dev, same codes,
_M_ = 64, fixed _ef_ = 400; cycles and instructions in millions, branch misses in thousands. Ours includes its JavaScript
call and shared stages; FAISS ran with the ported SIMD shared path.


(a) Generator time, ratio to ours


Comparison Setting Geo. mean Range _n_


FAISS and USearch binary HNSW / our walk equal settings 2.7 1.6–4.7 84
hnswlib and FAISS HNSW float32 / our walk equal settings 9.2 4.8–28.9 84
our walk with heaps / with buckets, fixed _ef_ M3 Max 1.23 1.10–1.31 7
our walk with heaps / with buckets, adaptive M3 Max 1.36 1.17–1.55 7
FAISS binary HNSW / our walk with buckets M3 Max 4.00 3.17–4.31 7
FAISS binary HNSW / our walk with heaps M3 Max 3.27 2.65–3.81 7
FAISS binary flat, heap / counting top- _k_ M3 Max 1.77 1.18–2.64 7
FAISS binary flat, counting / our scan M3 Max 1.47 1.31–1.55 7


(b) `perf` `stat` per query


CPU Walk Distances Cycles (M) Instr. (M) Br. misses (k) Instr./distance


Intel ours, fixed _ef_ 27,664 2.08 2.07 3.4 75
Intel FAISS binary HNSW 25,127 4.19 4.87 33.6 194
AMD ours, fixed _ef_ 27,664 1.72 1.48 2.0 53
AMD FAISS binary HNSW 25,127 7.23 4.83 33.2 192
Graviton4 ours, fixed _ef_ 27,664 2.13 1.88 2.2 68
Graviton4 FAISS binary HNSW 25,127 4.21 4.98 39.8 198


size _C_ by default, and its counting variant ( `use_heap` `=` `false` ) was not enabled in our harness. A run on
the M3 Max measured both differences (held-out, _C_ = 400, generator clock, five rounds, every set with one
model per set kind; Table 5a). With binary heaps instead of buckets, our walk takes 1.23 _×_ as long at fixed _ef_
and 1.36 _×_ with its adaptive rule. FAISS binary HNSW at the same build and _ef_ takes 4.00 _×_ as long as our
walk with buckets and still 3.27 _×_ as long as our walk with heaps. On a log scale the queues therefore account
for about 15% of the gap on the M3 Max, and the rest lies elsewhere. For the flat scan, the counting top- _k_ of
FAISS is 1.77 _×_ faster than its default heap, and our scan is still 1.47 _×_ faster than the counting variant. The
pipeline comparison of the main study used the default heap, so it understates what FAISS binary flat can do
on the small sets (Section 7.4).


**Counters.** The hardware counters are consistent with fewer instructions and branch misses per distance
in our walk, not with fewer distances. On MS MARCO dev, with the same codes, _M_ = 64 builds and a
fixed _ef_ = 400, `perf` `stat` counted each process over the full dev split and over one query. Table 5b gives
the difference per query. Our walk computes slightly more Hamming distances than FAISS (27,664 against
25,127 per query). FAISS executes 2.4–3.3 _×_ as many instructions, has 10–18 _×_ as many branch misses and
takes 2.0–4.2 _×_ as many cycles. That is 192–198 instructions per distance against 53–75 for ours, whose count
includes its JavaScript call. Our walk filters visited nodes without branches, scores a whole neighbour list in
one batch and keeps bucket queues. The counters are consistent with these choices, but apart from the queues
they do not measure the share of each one (Appendix K gives a profile).


**6.3** **Shared** **stages** **and** **the** **code** **width**


**Common** **kernels.** With common SIMD kernels in the shared stages, the fastest library generator that
keeps 99% still took 3.0–5.0 _×_ as long as ours in total, on the two replication sets (0.5M and 1M vectors).
In the main study’s generator comparison, the libraries’ scalar shared path had taken 1.6–3.1 _×_ as long as
our SIMD kernels (Appendix E). We ported our SIMD kernels to the libraries’ shared C++ path (int8 dot
products, float16 widening and 16-row float64 dot products, with byte-identical retained lists) and ran the
generator comparison at _C_ = 400 on both replication sets. Our walk ran preloaded with its production
adaptive rule. The library graphs used their replication builds, FAISS binary flat its counting top- _k_, and every
graph an effort of 400 (one instance per CPU type, five rounds; Appendix K). The shared stages then cost the
libraries 0.74–1.38 _×_ what they cost ours, so the kernel gap is gone.


**The** **int8** **screen.** The int8 screen saves time. We added a switch that skips the int8 stage in both harnesses:
no int8 reads and no sort, and every candidate goes to the float16 rescoring in generator order. Without the
screen the query was slower in 36 of 40 system–set–CPU cases, ours by 75–166 _µ_ s, with the same retained
quality. A float16 refine for the libraries changes little: the refining dev-fastest libraries of the replication


11

changed their time by 1.00–1.03 _×_ and their retained share by at most 0.0002 with float16 rows in the refine
step (Appendix H).


**Code** **width.** Wider codes would close most of the small-budget gap of Section 7.1. Our codes take the
sign of the first 512 of 768 dimensions, and none of the three models reports training for nested dimensions
(Section 2). A post hoc check of quality only scanned each code exactly and rescored every candidate with the

float32 cosine, so the code was the only difference: any loss against exact search comes from documents that
the code does not admit, the first part of Lemma 1 (Appendix G). With 768-bit codes, 16 of 21 set–model
cells meet _f_ = 0 _._ 99 by the bound at _C_ = 100, against 9 with our 512-bit codes, and 20 against 16 at _C_ = 400.
The gain is largest for bge-base-en-v1.5 on the code sets and for FiQA. A random orthogonal rotation before
the 512-bit cut does not recover it (10 cells at _C_ = 100), while keeping all dimensions does; one rotation does
not rule out a learned one. A 768-bit code costs 50% more code memory and Hamming work per candidate,
and we did not time it. It is the first change we would test in the product.

### **7 Scale regimes (7k to 1M vectors) and costs**


The main study maps where the cascade is faster across seven sets from 7k to 1M vectors, three models and
five CPUs, and every speed result in it is exploratory. Our production defaults were tuned earlier on the
GCSN-7k code queries, and dev and held-out code queries share repositories. The ratio statistic, the median
over rounds, was chosen after the held-out results were seen: with the mean of log round medians that the first
reporting script used, the large-set geometric mean is 1.33 instead of 1.97 (Appendix A.1). Slow rounds of our
memory-mapped index also widen some intervals (Section 5.4). Only the primary quality tests of Section 7.3
are confirmatory. All numbers are held-out: 2,539 distinct frozen points of the pipeline comparison (3,340
point–fraction rows) and 12,524 rows of the generator comparison, of which 201 repeat the walk above 150k
vectors and are left out.


**7.1** **Generator** **comparison**


Under one shared screen and rescoring, one of our generators is the fastest of those that keep 99% of exact
quality (exploratory, 7k to 1M vectors). At small budgets, however, only float32 graphs keep 99% on some
model–set pairs. At _C_ = 400 and _H_ = 100, with one model per set kind and each generator at its smaller
declared effort, one of our two generators is the fastest in all 34 of 34 CPU–set cells. The next generator takes
1.5–6.4 _×_ as long (geometric mean 3.0; Appendix E). Part of this margin is our faster SIMD implementation
of the shared stages, which Section 6.3 removes by measurement. Over the full grid of 706 cells of CPU,
set, model and budget, whenever one of our generators keeps 99%, it is the fastest that does (0 exceptions).
In 96 of the 315 cells with _C_ _≤_ 200, however, only library generators keep 99%, mostly on code sets with
bge-base-en-v1.5 and on FiQA with CodeRankEmbed. There the float32 graphs of hnswlib and FAISS, whose
candidates come from full-precision distances, keep 99% where our 512-bit sign codes do not. The post hoc
code ablation of Section 6.3 shows that 768-bit codes would close most of this gap.


**7.2** **Pipeline** **comparison** **by** **size** **band**


The advantage depends on corpus size: at _f_ = 0 _._ 99 our cascade is faster than the dev-fastest library in most
large-set cells and slower in most small code-set cells (Table 6, Figure 5; exploratory). On the large sets
(Quora and GCSN-1M, 0.5M to 1M vectors) ours is faster in 13 of 21 cells and slower in 2, with a geometric

mean of 1.97. The dev-fastest libraries there are graph indexes. On the middle sets (FiQA and GCSN-140k)
the result is mixed, with a geometric mean of 0.96. On the small code sets (7k to 22k vectors) ours is slower
in 23 of 33 cells, with a geometric mean of 0.77. The dev-fastest library there is usually FAISS binary flat,
an exact Hamming scan of the same 512-bit codes followed by float refine, in C++. Over all 73 cells the
geometric mean is 1.07. Set size is confounded with set, model and _kv_, so we do not attribute the pattern to
size alone, and the four GCSN sets are four sizes of one query set. As the target loosens, the libraries gain:
over the 65 cells with a pair at all three fractions, the geometric mean is 0.82 at _f_ = 0 _._ 98, 1.04 at 0.99 and
1.13 at 0.995 (Appendix D).


**7.3** **Primary** **quality** **tests**


Quality non-inferiority to the dev-fastest library passed in 12 of the 13 confirmatory pairs after Holm, and
it failed for FiQA with bge-base-en-v1.5 on Intel (Table 7). The 15 primary pairs were fixed on dev: one
per AWS CPU, confirmatory set (Quora, FiQA) and model, at _f_ = 0 _._ 99 in the pipeline comparison. FiQA


12

Table 6: **Faster** **on** **the** **large** **sets,** **slower** **on** **the** **small** **ones.** Main-study pipeline comparison, held-out, _f_ = 0 _._ 99,
every CPU (exploratory). Cells: CPU, set and model. Faster and slower: the whole 95% interval of the ratio library
/ ours lies above or below 1. Geo. mean and range: of the ratio over the cells. Last column: the most frequent

dev-fastest library and its count.


Band Sets Cells Faster Slower Geo. mean Range Most frequent dev-fastest library


large Quora, GCSN-1M 21 13 2 1.97 0.59–5.19 FAISS binary HNSW (8 of 21)
middle FiQA, GCSN- 19 9 9 0.96 0.34–2.53 FAISS IVF-PQ fast scan (7 of 19)
140k

small GCSN-7k, GCSN- 33 10 23 0.77 0.37–2.21 FAISS binary flat (23 of 33)
20k, AdvTest


all seven sets 73 32 34 1.07 0.34–5.19 FAISS binary flat (29 of 73)



AMD (Zen 5)


M3 Max



Graviton4



10 [5]


10 [4]


10 [3]


10 [2]


10 [5]


10 [4]


10 [3]


10 [2]



Intel (Granite Rapids)


EPYC Milan VM



![](../images/source-p13-1.png)

sweet-ANN
dev-fastest library
exact float32
CodeRankEmbed
jina-v2-base-code
bge-base-en-v1.5



![](../images/source-p13-2.png)

![](../images/source-p13-3.png)

![](../images/source-p13-4.png)

![](../images/source-p13-5.png)

Figure 5: **The** **advantage** **depends** **on** **corpus** **size.** Main-study pipeline comparison, held-out, _f_ = 0 _._ 99, per CPU
(exploratory): our cascade (blue), the dev-fastest library (open, brown) and exact float32 search (grey), _µ_ s per query

on a log scale. One column per set, ordered by size and not joined: the sets differ in data, queries, model and _kv_, not
only in size. Marker shape: model. The EPYC Milan VM and the M3 Max run a reduced grid.


with CodeRankEmbed has none, because our cascade did not reach _f_ there on dev. Following the plan,
the 2 pairs whose power on dev was below 0.8 (FiQA with bge-base-en-v1.5 on AMD and Graviton4) are
descriptive (Appendix C). The test uses an absolute margin _δ_ = 0 _._ 005 in MRR@10 or nDCG@10, fixed before
any output-changing work. The FiQA failure has an observed difference of _−_ 0 _._ 0015 on 259 held-out queries.
With exact nDCG@10 between 0.125 and 0.891 over the pairs, _δ_ allows losses of 0.6–4.0% of exact quality. A

pass therefore shows that ours is not much worse than the library, not that either keeps 99% of exact quality;
the “Meets” column answers that question separately. Some pairs repeat one quality comparison, so Holm
over the pairs is conservative (Appendix C). On latency, which is descriptive here, ours is faster in 6 pairs and
slower in 6. Two of the slower pairs compare against a library point that misses _f_ on held-out (FiQA with
jina: SVS LVQ on Intel and hnswlib on AMD), so they are not at matched quality.


**Re-test** **of** **the** **dev** **points.** The fastest configuration that passes on dev sits near the boundary, so fresh
data move it either way. Every frozen point met its fraction on dev by the bound. On held-out queries at
_f_ = 0 _._ 99, all 73 of our points meet it by the point estimate and 33 (45%) by the bound. Of the 973 library
points, 865 (89%) meet it by the point estimate and 588 (60%) by the bound. We report this re-test and do
not re-select.


13

Table 7: **12** **of** **13** **confirmatory** **quality** **tests** **pass;** **FiQA** **fails** **on** **Intel.** Primary pairs, fixed on dev, _f_ = 0 _._ 99,
main-study pipeline comparison, held-out. Ratio: library / our latency (median over rounds, 95% bootstrap interval
over rounds; descriptive). Meets: point estimate / bound, for ours ; the library. Mean diff: mean of per-query quality,
ours _−_ library, and its one-sided 97.5% lower bound; non-inferiority at _δ_ = 0 _._ 005, Holm over the 13 confirmatory pairs;
descr.: power below 0.8 on dev, descriptive.


CPU Set Model Library Ratio Meets Mean diff Lower _p_ Holm


Intel FiQA bge SVS Vamana LeanVec **0.88** yes / no ; yes / yes -0.0015 -0.0066 0.0852 fail

[0.87, 0.91]

Intel FiQA jina SVS Vamana LVQ **0.34** yes / yes ; no / no +0.0039 -0.0001 _<_ 10 _[−]_ [4] pass

[0.33, 0.34]

Intel Quora CRE USearch binary HNSW 1.90 yes / no ; yes / no +0.0019 -0.0005 _<_ 10 _[−]_ [4] pass

[1.46, 2.46]

Intel Quora bge SVS Vamana LeanVec **0.59** yes / yes ; yes / yes +0.0039 +0.0018 _<_ 10 _[−]_ [4] pass

[0.03, 0.68]

Intel Quora jina FAISS binary HNSW 2.42 yes / yes ; yes / yes +0.0008 -0.0009 _<_ 10 _[−]_ [4] pass

[1.98, 3.16]

AMD FiQA bge FAISS IVF-PQ fast scan **0.69** yes / no ; yes / yes -0.0013 -0.0061 0.0650 descr.

[0.68, 0.71]

AMD FiQA jina hnswlib **0.84** yes / yes ; no / no +0.0092 +0.0012 _<_ 10 _[−]_ [4] pass

[0.82, 0.86]

AMD Quora CRE USearch binary HNSW 2.90 yes / no ; yes / no +0.0019 -0.0005 _<_ 10 _[−]_ [4] pass

[2.85, 2.94]

AMD Quora bge FAISS RaBitQ-HNSW 1.24 yes / yes ; no / no +0.0077 +0.0049 _<_ 10 _[−]_ [4] pass

[1.21, 1.31]

AMD Quora jina FAISS binary HNSW 3.22 yes / yes ; yes / yes +0.0008 -0.0009 _<_ 10 _[−]_ [4] pass

[0.71, 3.29]

Graviton4 FiQA bge FAISS IVF-PQ fast scan 1.41 yes / no ; yes / no +0.0005 -0.0048 0.0200 descr.

[1.31, 1.45]

Graviton4 FiQA jina FAISS HNSW float32 1.86 yes / yes ; no / no +0.0023 +0.0000 _<_ 10 _[−]_ [4] pass

[1.78, 1.90]

Graviton4 Quora CRE FAISS binary HNSW 1.56 yes / no ; yes / no +0.0005 -0.0019 _<_ 10 _[−]_ [4] pass

[0.02, 1.82]

Graviton4 Quora bge FAISS binary HNSW **0.75** yes / yes ; yes / yes +0.0035 +0.0014 _<_ 10 _[−]_ [4] pass

[0.11, 0.81]

Graviton4 Quora jina FAISS binary HNSW 2.02 yes / yes ; yes / yes +0.0008 -0.0009 _<_ 10 _[−]_ [4] pass

[0.02, 2.22]


**7.4** **Where** **the** **cascade** **loses**


The losses bound what the results support, so we list all of them here, one per item.


 - **Small** **corpora.** On the small code sets (7k to 22k vectors) the dev-fastest library, usually FAISS
binary flat with its default heap selection (Section 6.2), is faster in 23 of 33 cells, with ratios down to
0.37 (exploratory). At this size the scan is cheap, so a fixed per-query cost decides; which part of ours
dominates, the int8 stage, the JavaScript orchestration or the metadata reads, is not established.


 - **Small** **candidate** **budgets.** In 96 of 315 generator-comparison cells with _C_ _≤_ 200, only library
generators, mostly float32 graphs, keep 99% of exact quality (Section 7.1).


 - **Specific** **libraries** **at** **scale.** On Quora with bge-base-en-v1.5, SVS Vamana LeanVec on Intel and
FAISS binary HNSW on Graviton4 are faster than ours at _f_ = 0 _._ 99, and SVS is also faster on FiQA on
Intel (exploratory; SVS runs on Intel only).


 - **Quality** **on** **FiQA.** Ours has no operating point with CodeRankEmbed at _f_ = 0 _._ 99, non-inferiority with
bge-base-en-v1.5 fails on Intel, and the two other FiQA–bge pairs had too little power to be confirmatory.
With 259 held-out queries, the data do not show a loss larger than _δ_, but they do not exclude one
(Section 7.3).


 - **Quality** **on** **CQADupStack.** In the replication, non-inferiority failed on all three CPUs, and our point
does not meet 99% of exact quality by the bound (Section 5.5).


 - **Memory** **and** **build.** At 1M vectors on Intel our process holds 3.8 GiB, more than 15 of the 16 library
points (1.1–4.1 GiB). Our single-threaded build took 5.6 hours with a peak of 15.7 GB, and every library
build took less wall time on 16 threads (Appendices I and J).


 - **Main-study** **tail** **latency.** Over the main-study cells (7k to 1M vectors), the geometric mean ratio at
the 99th percentile is 0.55, against 1.07 at the median, so our slowest queries are relatively slower than
the libraries’. The cause is not established. In the replication, with the fault rule, the ratio was 1.65.


 - **The** **page** **cache.** With its default memory-mapped index, our cascade depends on the page cache: in
the main study 404 of our 14,902 timed rounds were slow, all on Quora and GCSN-1M, and none of the
95,040 library rounds was. Section 5.4 gives the mechanism and the preload option, which removes the
dependence at 5.4% more query time; on a developer’s laptop, where other programs evict pages, the
mapped default keeps this loss.


 - **The** **grid** **floor.** On CQADupStack the libraries sat at the lowest effort of the shared grid, so the
pre-registered ratios on AMD and Graviton4 overstate our advantage by about 1.2 _×_ (Section 5.2).


14

### **8 Limitations, conclusion and availability**

**8.1** **Limitations**


**What** **the** **results** **cover.** We do not claim the fastest ANN method or equal quality. Every result holds
for the tested sets, models and CPUs, within the declared quality margin, and we make no claim beyond 1M
vectors. All vectors have 768 dimensions, and our codes use the sign of the first 512. A post hoc quality check
shows that 768-bit codes keep 99% of exact quality at smaller budgets in more cells, but we did not time
them (Section 6.3). The confirmatory parts are the 13 quality comparisons of the main study on Quora and
FiQA and the replication on two BEIR text sets with one model. No code set is in the replication, so no
confirmatory claim covers code retrieval.


**The** **code** **sets** **are** **exploratory.** Before this study, the production defaults of our system (stage-1 size,
graph pruning, early stopping) were tuned on GCSN-7k queries, including queries that are held-out here, with
the earlier speed ratio against other libraries as an acceptance check. Dev and held-out code queries also share
most source repositories; the bootstrap resamples repositories, which accounts for this inside a set but not
across sets. The BEIR sets were not used in that tuning.


**Machines** **and** **measurement.** Every Linux machine is a virtual machine, so page sizes, frequency and
neighbour load are not under our control. Instance-to-instance variation is inside the intervals but was not
separated, and results on bare metal can differ, in particular for the graph walks, whose cost depends on
TLB behaviour. The M3 Max runs unpinned, and the EPYC Milan VM and the M3 Max reuse operating
points and run fewer libraries, so their geometric means are not comparable with those of the AWS CPUs.
Every index was built once (seed 42), so variation between independent builds is not measured, and build
cost is indicative only. We time one query at a time on one core: batched search, multi-threaded search
and shared-index throughput are out of scope, and several libraries (FAISS flat scans, IVF) gain more from
batching than graph walks do.


**Interfaces** **and** **configurations.** Each library is used through the interface we wrapped: the C++ API, or
the Python binding for ScaNN. Another interface, another build of the same library, or parameters outside
the declared grids can be faster. We declared the grids before the dev runs and widened two (IVF probes
and ScaNN leaves) on dev, before the freeze, when those families did not reach the fractions. The refining
libraries rescore with float32 originals, while ours uses float16 vectors. A post hoc float16 refine of the refining
replication libraries changed their time by at most 2.8% (Section 6.3), and the rescoring USearch int8 variant
was not tested. The pipeline comparison ran FAISS binary flat with its default heap selection, which is
slower than its counting variant (Section 6.2). A FAISS setting we did not find could close part of the gap of
Section 6; the counting top- _k_ shows that defaults matter, and we will report any correction.


**Engines** **and** **our** **harness.** Search engines that ship binary quantisation with rescoring (Lucene and
Elasticsearch BBQ, Qdrant, Weaviate) are not compared (Section 2). Lucene BBQ could be called in process
through its Java API and is the closest production relative of our cascade; its absence is a limitation of
the comparison. Our system runs in Node.js with a native addon, so our timed call includes the language
boundary and the product’s orchestration.


**Post** **hoc** **rules.** The reporting scripts were written after the freeze, and two of their rules changed after the
held-out results were seen: the ratio statistic and the choice of the headline library (Appendices A.1 and A.3).
Several analyses that the plan asked for did not run (Appendix A.2).


**8.2** **Conclusion**


Held to a fixed share of exact-search retrieval quality, our binary cascade answered single queries on 0.5M
to 1M vectors, where it walks an HNSW graph over its codes, with one model on three cloud CPUs, faster
than the dev-fastest library in all six pre-registered tests. It stayed faster with the index preloaded (post
hoc). Faster and non-inferior together held in three of six tests, all on MS MARCO; on CQADupStack,
non-inferiority was not established, and neither our point nor the selected libraries kept 99% of exact quality
by the held-out bound. Separately, at equal settings on the same codes, FAISS and USearch binary HNSW
took longer than our walk on sets of 7k to 1M vectors, although on MS MARCO our walk computes slightly
more distances than FAISS. In the exploratory main study the advantage depended on corpus size and came
with higher memory use and build time, and a recall target misjudged retrieval quality in both directions
there and on the fresh sets. We therefore suggest comparing vector indexes at a fixed share of exact retrieval


15

quality, chosen on dev data and tested on fresh data, and implementations at equal distance counts before
crediting the algorithm with a speed difference.


**8.3** **Availability**


Everything is in the public repository of sweet-search ( `[https://github.com/mrsladoje/sweet-search](https://github.com/mrsladoje/sweet-search)` ) [35],
under `eval/benchmarks/hnsw-rivals/paper` : the harness, the adapters, the declared grids, the plans, the
frozen operating points, the analysis scripts and five freeze records. `FREEZE.json` holds the main study
(tag `hnsw-rivals-freeze-2026-10-17-v2` ) and `REPFREEZE.json` the replication, whose plan was pushed to

the public repository at commit `32d04b0b` before its first timing job (the push time comes from our own
repository log; we have no external timestamp, so “pre-registered” here means a plan fixed with file hashes
and pushed before any of its data existed); `POSTFREEZE.json`, `MECHFREEZE.json` and `POSTHOCFREEZE.json`
hold the later diagnostics. The release adds the vectors of every set and model whose source licence allows it
(identifiers and the rebuild script for the others, such as the CodeSearchNet functions, whose licences differ

per repository), the splits, the ground truth, every held-out record with its retained lists, and the per-job
timing files. One script, `reproduce.sh`, checks each freeze record and rebuilds every number, table and figure
of this paper from the released records without rerunning any timing (Appendix B.11). The harness, the
adapters and the analysis scripts were written with the help of AI coding assistants (Acknowledgments); the
authors reviewed them, and the adapter tests, quality fixtures and bit-identity checks in the release check
them. The analysis scripts that produced every number are at commit `789cbd53`, and the records are archived
on Zenodo ( `[https://doi.org/10.5281/zenodo.24983322](https://doi.org/10.5281/zenodo.24983322)` ).

### **Declarations**


**Author** **contributions.** Conceptualization, M.S.; methodology, M.S.; software, M.S.; validation, M.S.;
formal analysis, M.S.; investigation, M.S.; data curation, M.S.; writing—original draft preparation, M.S.;
writing—review and editing, M.S. and M.A.; visualization, M.S.; supervision, M.A. Marko Sladojević performed
the full software development and benchmark experiments under the academic supervision of Marko Arsenović.


**Funding.** This research received in-kind and expense support from PanonIT d.o.o., Novi Sad, Serbia, in
the form of computing hardware and payment of coding-agent and API usage expenses incurred in software
development and benchmark evaluations.


**Acknowledgments.** The authors thank PanonIT d.o.o., Novi Sad, Serbia, for supplying computing hardware
and covering the costs of AI-agent use during development and benchmarking. During the preparation of
this study, the authors used AI coding assistants (Anthropic Claude Code with Claude Opus models, and
OpenAI Codex) to help write the software and the analysis scripts, and Anthropic Claude Opus, OpenAI
ChatGPT (GPT-6) and Google Gemini to help draft, review and format the text; all tools were used in their
2026 versions. Every number in the paper is computed from the released raw records by the released scripts.
The authors reviewed and edited all output and take full responsibility for the content of this publication.


**Conflicts** **of** **interest.** M.S. wrote sweet-ANN, one of the tested systems (Section 1); both authors therefore
have an interest in its reported performance. To limit this bias, every system’s configuration was selected
on dev queries only and frozen with file hashes before any held-out query ran, and the replication was
pre-registered before any of its data existed. These steps reduce the bias but cannot remove it. PanonIT d.o.o.
provided material and expense support, as disclosed under Funding and Acknowledgments. M.A. holds a
management position at PanonIT d.o.o., and M.S. is the son of its founder. The authors declare no other
conflicts of interest.

### **References**


[1] Cecilia Aguerrebere, Ishwar Singh Bhati, Mark Hildebrand, Mariano Tepper, and Theodore Willke.

Similarity search in the blink of an eye with compressed indices. _Proceedings_ _of_ _the_ _VLDB_ _Endowment_,
16(11):3433–3446, 2023. `[arXiv:2304.04759](http://arxiv.org/abs/2304.04759)`, `[doi:10.14778/3611479.3611537](https://doi.org/10.14778/3611479.3611537)` .


[2] Martin Aumüller, Erik Bernhardsson, and Alexander Faithfull. ANN-Benchmarks: A benchmarking tool

for approximate nearest neighbor algorithms. _Information_ _Systems_, 87:101374, 2020. `[arXiv:1807.05614](http://arxiv.org/abs/1807.05614)`,
`[doi:10.1016/j.is.2019.02.006](https://doi.org/10.1016/j.is.2019.02.006)` .


16

[3] Ilias Azizi, Karima Echihabi, and Themis Palpanas. Graph-based vector search: An experimental

evaluation of the state-of-the-art. _Proceedings_ _of_ _the_ _ACM_ _on_ _Management_ _of_ _Data_, 3(1):1–31, 2025.
`[doi:10.1145/3709693](https://doi.org/10.1145/3709693)` .


[4] Manos Chatzakis, Yannis Papakonstantinou, and Themis Palpanas. DARTH: Declarative recall through

early termination for approximate nearest neighbor search. _Proceedings_ _of_ _the_ _ACM_ _on_ _Management_ _of_
_Data_, 3(4):1–26, 2025. `[arXiv:2505.19001](http://arxiv.org/abs/2505.19001)`, `[doi:10.1145/3749160](https://doi.org/10.1145/3749160)` .


[5] Tingyang Chen, Cong Fu, Jiahua Wu, Haotian Wu, Hua Fan, Xiangyu Ke, Yunjun Gao, Yabo Ni, and

Anxiang Zeng. Reveal hidden pitfalls and navigate next generation of vector similarity search from
task-centric views. _Proceedings_ _of_ _the_ _ACM_ _on_ _Management_ _of_ _Data_, 4(1):1–25, 2026. `[arXiv:2512.12980](http://arxiv.org/abs/2512.12980)`,
`[doi:10.1145/3786690](https://doi.org/10.1145/3786690)` .


[6] Andor Diera, Abdelhalim Dahou, Lukas Galke, Fabian Karl, Florian Sihler, and Ansgar Scherp. GenCode
SearchNet: A benchmark test suite for evaluating generalization in programming language understanding,
2023. `[arXiv:2311.09707](http://arxiv.org/abs/2311.09707)` .


[7] Dimitris Dimitropoulos and Nikos Mamoulis. ANN search: Recall what matters, 2026. `[arXiv:2606.04522](http://arxiv.org/abs/2606.04522)` .


[8] Matthijs Douze, Alexandr Guzhva, Chengqi Deng, Jeff Johnson, Gergely Szilvasy, Pierre-Emmanuel

Mazaré, Maria Lomeli, Lucas Hosseini, and Hervé Jégou. The Faiss library, 2024. `[arXiv:2401.08281](http://arxiv.org/abs/2401.08281)` .


[9] Bradley Efron and Robert J. Tibshirani. _An_ _Introduction_ _to_ _the_ _Bootstrap_ . Number 57 in Monographs

on Statistics and Applied Probability. Chapman & Hall, 1993.


[10] Jianyang Gao, Yutong Gou, Yuexuan Xu, Yongyi Yang, Cheng Long, and Raymond Chi-Wing Wong.

Practical and asymptotically optimal quantization of high-dimensional vectors in euclidean space for
approximate nearest neighbor search. _Proceedings_ _of_ _the_ _ACM_ _on_ _Management_ _of_ _Data_, 3(3):1–26, 2025.
`[arXiv:2409.09913](http://arxiv.org/abs/2409.09913)`, `[doi:10.1145/3725413](https://doi.org/10.1145/3725413)` .


[11] Jianyang Gao and Cheng Long. RaBitQ: Quantizing high-dimensional vectors with a theoretical error

bound for approximate nearest neighbor search. _Proceedings_ _of_ _the_ _ACM_ _on_ _Management_ _of_ _Data_,
2(3):1–27, 2024. `[arXiv:2405.12497](http://arxiv.org/abs/2405.12497)`, `[doi:10.1145/3654970](https://doi.org/10.1145/3654970)` .


[12] Michael Günther, Jackmin Ong, Isabelle Mohr, Alaeddine Abdessalem, Tanguy Abel, Mohammad Kalim

Akram, Susana Guzman, Georgios Mastrapas, Saba Sturua, Bo Wang, Maximilian Werk, Nan Wang,
and Han Xiao. Jina embeddings 2: 8192-token general-purpose text embeddings for long documents,
2023. `[arXiv:2310.19923](http://arxiv.org/abs/2310.19923)` .


[13] Ruiqi Guo, Philip Sun, Erik Lindgren, Quan Geng, David Simcha, Felix Chern, and Sanjiv Kumar.

Accelerating large-scale inference with anisotropic vector quantization. In _Proceedings_ _of_ _the_ _37th_
_International_ _Conference_ _on_ _Machine_ _Learning_, volume 119 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_,

pages 3887–3896. PMLR, 2020. URL: `[https://proceedings.mlr.press/v119/guo20h.html](https://proceedings.mlr.press/v119/guo20h.html)`, `[arXiv:](http://arxiv.org/abs/1908.10396)`
`[1908.10396](http://arxiv.org/abs/1908.10396)` .


[14] Torsten Hoefler and Roberto Belli. Scientific benchmarking of parallel computing systems: Twelve ways

to tell the masses when reporting performance results. In _Proceedings_ _of_ _the_ _International_ _Conference_
_for_ _High_ _Performance_ _Computing,_ _Networking,_ _Storage_ _and_ _Analysis_ _(SC_ _’15)_, pages 1–12. ACM, 2015.
`[doi:10.1145/2807591.2807644](https://doi.org/10.1145/2807591.2807644)` .


[15] Sture Holm. A simple sequentially rejective multiple test procedure. _Scandinavian_ _Journal_ _of_ _Statistics_,

6(2):65–70, 1979. URL: `[https://www.jstor.org/stable/4615733](https://www.jstor.org/stable/4615733)` .


[16] Hamel Husain, Ho-Hsiang Wu, Tiferet Gazit, Miltiadis Allamanis, and Marc Brockschmidt. CodeSearchNet

challenge: Evaluating the state of semantic code search, 2019. `[arXiv:1909.09436](http://arxiv.org/abs/1909.09436)` .


[17] Suhas Jayaram Subramanya, Devvrit, Rohan Kadekodi, Ravishankar Krishnaswamy, and Harsha Vardhan

Simhadri. DiskANN: Fast accurate billion-point nearest neighbor search on a single node. In _Advances_ _in_
_Neural_ _Information_ _Processing_ _Systems_ _32_ _(NeurIPS_ _2019)_, 2019. URL: `[https://proceedings.neurips.](https://proceedings.neurips.cc/paper/2019/hash/09853c7fb1d3f8ee67a61b6bf4a7f8e6-Abstract.html)`

`[cc/paper/2019/hash/09853c7fb1d3f8ee67a61b6bf4a7f8e6-Abstract.html](https://proceedings.neurips.cc/paper/2019/hash/09853c7fb1d3f8ee67a61b6bf4a7f8e6-Abstract.html)` .


[18] Hervé Jégou, Matthijs Douze, and Cordelia Schmid. Product quantization for nearest neighbor search.

_IEEE_ _Transactions_ _on_ _Pattern_ _Analysis_ _and_ _Machine_ _Intelligence_, 33(1):117–128, 2011. `[doi:10.1109/](https://doi.org/10.1109/TPAMI.2010.57)`
`[TPAMI.2010.57](https://doi.org/10.1109/TPAMI.2010.57)` .


17

[19] Jeff Johnson, Matthijs Douze, and Hervé Jégou. Billion-scale similarity search with GPUs. _IEEE_

_Transactions on Big Data_, 7(3):535–547, 2021. `[arXiv:1702.08734](http://arxiv.org/abs/1702.08734)`, `[doi:10.1109/TBDATA.2019.2921572](https://doi.org/10.1109/TBDATA.2019.2921572)` .


[20] Leonardo Kuffo and Peter Boncz. Bang for the buck: Vector search on cloud CPUs. In _Proceedings_ _of_

_the_ _21st_ _International_ _Workshop_ _on_ _Data_ _Management_ _on_ _New_ _Hardware_ _(DaMoN_ _’25)_, pages 1–8. ACM,

2025. `[arXiv:2505.07621](http://arxiv.org/abs/2505.07621)`, `[doi:10.1145/3736227.3736233](https://doi.org/10.1145/3736227.3736233)` .


[21] Leonardo Kuffo, Ioanna Tsakalidou, Roberta De Viti, Albert Angel, Jiří Iša, and Rastislav Lenhardt.

Semantic recall for vector search. In _Proceedings_ _of_ _the_ _International_ _ACM_ _SIGIR_ _Conference_ _on_ _Research_
_and Development in Information Retrieval (SIGIR ’26)_, pages 3907–3912. ACM, 2026. `[arXiv:2604.20417](http://arxiv.org/abs/2604.20417)`,

`[doi:10.1145/3805712.3809894](https://doi.org/10.1145/3805712.3809894)` .


[22] Aditya Kusupati, Gantavya Bhatt, Aniket Rege, Matthew Wallingford, Aditya Sinha, Vivek Ramanujan,

William Howard-Snyder, Kaifeng Chen, Sham Kakade, Prateek Jain, and Ali Farhadi. Matryoshka

representation learning. In _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_ _(NeurIPS)_, 2022. URL:
`[https://arxiv.org/abs/2205.13147](https://arxiv.org/abs/2205.13147)`, `[arXiv:2205.13147](http://arxiv.org/abs/2205.13147)` .


[23] Philipp Leitner and Jürgen Cito. Patterns in the chaos - a study of performance variation and
predictability in public IaaS clouds. _ACM_ _Transactions_ _on_ _Internet_ _Technology_, 16(3):1–23, 2016.
`[doi:10.1145/2885497](https://doi.org/10.1145/2885497)` .


[24] Zhenxin Li, Shuibing He, Jiahao Guo, Xuechen Zhang, Xian-He Sun, and Gang Chen. CRouting: Reducing

expensive distance calls in graph-based approximate nearest neighbor search, 2025. `[arXiv:2509.00365](http://arxiv.org/abs/2509.00365)` .


[25] Jimmy Lin. Operational advice for dense and sparse retrievers: HNSW, flat, or inverted indexes?

In _Proceedings_ _of_ _the_ _63rd_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_
_6:_ _Industry_ _Track)_, pages 865–872, Vienna, Austria, 2025. Association for Computational Linguistics.
`[arXiv:2409.06464](http://arxiv.org/abs/2409.06464)`, `[doi:10.18653/v1/2025.acl-industry.61](https://doi.org/10.18653/v1/2025.acl-industry.61)` .


[26] Shuai Lu, Daya Guo, Shuo Ren, Junjie Huang, Alexey Svyatkovskiy, Ambrosio Blanco, Colin Clement,

Dawn Drain, Daxin Jiang, Duyu Tang, Ge Li, Lidong Zhou, Linjun Shou, Long Zhou, Michele Tufano,
Ming Gong, Ming Zhou, Nan Duan, Neel Sundaresan, Shao Kun Deng, Shengyu Fu, and Shujie Liu.
CodeXGLUE: A machine learning benchmark dataset for code understanding and generation, 2021.
`[arXiv:2102.04664](http://arxiv.org/abs/2102.04664)` .


[27] Yu. A. Malkov and D. A. Yashunin. Efficient and robust approximate nearest neighbor search using hier
archical navigable small world graphs. _IEEE_ _Transactions_ _on_ _Pattern_ _Analysis_ _and_ _Machine_ _Intelligence_,
42(4):824–836, 2020. `[arXiv:1603.09320](http://arxiv.org/abs/1603.09320)`, `[doi:10.1109/TPAMI.2018.2889473](https://doi.org/10.1109/TPAMI.2018.2889473)` .


[28] Yury A. Malkov et al. hnswlib: Header-only C++/python library for fast approximate nearest neighbors.

Software, `[https://github.com/nmslib/hnswlib](https://github.com/nmslib/hnswlib)`, 2017. Commit ca426729. URL: `[https://github.](https://github.com/nmslib/hnswlib)`
`[com/nmslib/hnswlib](https://github.com/nmslib/hnswlib)` .


[29] Todd Mytkowicz, Amer Diwan, Matthias Hauswirth, and Peter F. Sweeney. Producing wrong data without

doing anything obviously wrong! In _Proceedings_ _of_ _the_ _14th_ _International_ _Conference_ _on_ _Architectural_
_Support_ _for_ _Programming_ _Languages_ _and_ _Operating_ _Systems_ _(ASPLOS_ _XIV)_, pages 265–276. ACM, 2009.
`[doi:10.1145/1508244.1508275](https://doi.org/10.1145/1508244.1508275)` .


[30] Qdrant. Quantization (binary quantization with rescoring). Documentation, `[https://qdrant.tech/](https://qdrant.tech/documentation/guides/quantization/)`

`[documentation/guides/quantization/](https://qdrant.tech/documentation/guides/quantization/)`, 2026. Accessed 2026-10-18.


[31] Tetsuya Sakai. Evaluating evaluation metrics based on the bootstrap. In _Proceedings_ _of_ _the_ _29th_ _Annual_

_International_ _ACM_ _SIGIR_ _Conference_ _on_ _Research_ _and_ _Development_ _in_ _Information_ _Retrieval_, pages

525–532. ACM, 2006. `[doi:10.1145/1148170.1148261](https://doi.org/10.1145/1148170.1148261)` .


[32] Aamir Shakir, Tom Aarsen, and Sean Lee. Binary and scalar embedding quantization for significantly faster

& cheaper retrieval. Hugging Face blog, `[https://huggingface.co/blog/embedding-quantization](https://huggingface.co/blog/embedding-quantization)`,
2024. Published 2024-03-22; accessed 2026-10-18.


[33] Harsha Vardhan Simhadri, Martin Aumüller, Amir Ingber, Matthijs Douze, George Williams, Mag
dalen Dobson Manohar, Dmitry Baranchuk, Edo Liberty, Frank Liu, Ben Landrum, Mazin Karjikar,
Laxman Dhulipala, Meng Chen, Yue Chen, Rui Ma, Kai Zhang, Yuzheng Cai, Jiayang Shi, Yizhuo Chen,
Weiguo Zheng, Zihao Wan, Jie Yin, and Ben Huang. Results of the Big ANN: NeurIPS’23 competition,
2024. `[arXiv:2409.17424](http://arxiv.org/abs/2409.17424)` .


18

[34] Harsha Vardhan Simhadri, George Williams, Martin Aumüller, Matthijs Douze, Artem Babenko, Dmitry

Baranchuk, Qi Chen, Lucas Hosseini, Ravishankar Krishnaswamy, Gopal Srinivasa, Suhas Jayaram
Subramanya, and Jingdong Wang. Results of the NeurIPS’21 challenge on billion-scale approximate
nearest neighbor search. In _NeurIPS_ _2021_ _Competitions_ _and_ _Demonstrations_ _Track_, volume 176 of
_Proceedings_ _of_ _Machine_ _Learning_ _Research_, pages 177–189. PMLR, 2022. URL: `[https://proceedings.](https://proceedings.mlr.press/v176/simhadri22a.html)`

`[mlr.press/v176/simhadri22a.html](https://proceedings.mlr.press/v176/simhadri22a.html)`, `[arXiv:2205.03763](http://arxiv.org/abs/2205.03763)` .


[35] Marko Sladojević. sweet-search: local code search. `[https://github.com/mrsladoje/](https://github.com/mrsladoje/sweet-search)`
`[sweet-search](https://github.com/mrsladoje/sweet-search)`, 2026. Benchmark code in `eval/benchmarks/hnsw-rivals` ; main study: tag
`hnsw-rivals-freeze-2026-10-17-v2` ; replication: commit `08678b52` .


[36] Philip Sun, David Simcha, Dave Dopson, Ruiqi Guo, and Sanjiv Kumar. SOAR: Improved indexing

for approximate nearest neighbor search. In _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_ _36_
_(NeurIPS_ _2023)_, pages 3189–3204, 2023. `[arXiv:2404.00774](http://arxiv.org/abs/2404.00774)`, `[doi:10.52202/075280-0141](https://doi.org/10.52202/075280-0141)` .


[37] Tarun Suresh, Revanth Gangi Reddy, Yifei Xu, Zach Nussbaum, Andriy Mulyar, Brandon Duderstadt,

and Heng Ji. CoRNStack: High-quality contrastive data for better code retrieval and reranking.
In _The_ _Thirteenth_ _International_ _Conference_ _on_ _Learning_ _Representations_ _(ICLR_ _2025)_, 2025. URL:
`[https://openreview.net/forum?id=iyJOUELYir](https://openreview.net/forum?id=iyJOUELYir)`, `[arXiv:2412.01007](http://arxiv.org/abs/2412.01007)` .


[38] Mariano Tepper, Ishwar Singh Bhati, Cecilia Aguerrebere, Mark Hildebrand, and Theodore L. Willke.

LeanVec: Searching vectors faster by making them fit. _Transactions_ _on_ _Machine_ _Learning_ _Research_, 2024.
URL: `[https://openreview.net/forum?id=wczqrpOrIc](https://openreview.net/forum?id=wczqrpOrIc)`, `[arXiv:2312.16335](http://arxiv.org/abs/2312.16335)` .


[39] Nandan Thakur, Nils Reimers, Andreas Rücklé, Abhishek Srivastava, and Iryna Gurevych. BEIR:

A heterogenous benchmark for zero-shot evaluation of information retrieval models. In _Thirty-fifth_
_Conference_ _on_ _Neural_ _Information_ _Processing_ _Systems_ _Datasets_ _and_ _Benchmarks_ _Track_ _(Round_ _2)_, 2021.

URL: `[https://openreview.net/forum?id=wCu6T5xFjeJ](https://openreview.net/forum?id=wCu6T5xFjeJ)`, `[arXiv:2104.08663](http://arxiv.org/abs/2104.08663)` .


[40] Benjamin Trent. Better binary quantization (BBQ) in Lucene and Elasticsearch. Elastic Search Labs blog, `[https://www.elastic.co/search-labs/blog/](https://www.elastic.co/search-labs/blog/better-binary-quantization-lucene-elasticsearch)`
`[better-binary-quantization-lucene-elasticsearch](https://www.elastic.co/search-labs/blog/better-binary-quantization-lucene-elasticsearch)`, 2024. Published 2024-11-11; accessed
2026-10-18.


[41] Alexandru Uta, Alexandru Custura, Dmitry Duplyakin, Ivo Jimenez, Jan Rellermeyer, Carlos Maltzahn,

Robert Ricci, and Alexandru Iosup. Is big data performance reproducible in modern cloud networks? In
_17th_ _USENIX_ _Symposium_ _on_ _Networked_ _Systems_ _Design_ _and_ _Implementation_ _(NSDI_ _20)_, pages 513–527,
Santa Clara, CA, 2020. USENIX Association. URL: `[https://www.usenix.org/conference/nsdi20/](https://www.usenix.org/conference/nsdi20/presentation/uta)`
`[presentation/uta](https://www.usenix.org/conference/nsdi20/presentation/uta)`, `[arXiv:1912.09256](http://arxiv.org/abs/1912.09256)` .


[42] Ash Vardanian. USearch: Smaller & faster similarity search & clustering engine. Software, `[https:](https://github.com/unum-cloud/usearch)`

`[//github.com/unum-cloud/usearch](https://github.com/unum-cloud/usearch)`, 2023. Version v2.26.4 (commit 1e8a1925). URL: `[https://github.](https://github.com/unum-cloud/usearch)`

`[com/unum-cloud/usearch](https://github.com/unum-cloud/usearch)`, `[doi:10.5281/zenodo.7949415](https://doi.org/10.5281/zenodo.7949415)` .


[43] Mengzhao Wang, Xiaoliang Xu, Qiang Yue, and Yuxiang Wang. A comprehensive survey and experimental

comparison of graph-based approximate nearest neighbor search. _Proceedings_ _of_ _the_ _VLDB_ _Endowment_,
14(11):1964–1978, 2021. `[arXiv:2101.12631](http://arxiv.org/abs/2101.12631)`, `[doi:10.14778/3476249.3476255](https://doi.org/10.14778/3476249.3476255)` .


[44] Weaviate. Vector quantization (binary quantization). Documentation, `[https://weaviate.io/](https://weaviate.io/developers/weaviate/concepts/vector-quantization)`
`[developers/weaviate/concepts/vector-quantization](https://weaviate.io/developers/weaviate/concepts/vector-quantization)`, 2026. Accessed 2026-10-18.


[45] Jasper Xian, Tommaso Teofili, Ronak Pradeep, and Jimmy Lin. Vector search with OpenAI embeddings:

Lucene is all you need. In _Proceedings_ _of_ _the_ _17th_ _ACM_ _International_ _Conference_ _on_ _Web_ _Search_ _and_
_Data_ _Mining_ _(WSDM_ _’24)_, pages 1090–1093. ACM, 2024. `[doi:10.1145/3616855.3635691](https://doi.org/10.1145/3616855.3635691)` .


[46] Shitao Xiao, Zheng Liu, Peitian Zhang, Niklas Muennighoff, Defu Lian, and Jian-Yun Nie. C-Pack: Packed

resources for general Chinese embeddings. In _Proceedings of the 47th International ACM SIGIR Conference_
_on_ _Research_ _and_ _Development_ _in_ _Information_ _Retrieval_, pages 641–649. ACM, 2024. `[arXiv:2309.07597](http://arxiv.org/abs/2309.07597)`,

`[doi:10.1145/3626772.3657878](https://doi.org/10.1145/3626772.3657878)` .


[47] Ikuya Yamada, Akari Asai, and Hannaneh Hajishirzi. Efficient passage retrieval with hashing for
open-domain question answering. In _Proceedings_ _of_ _the_ _59th_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_
_Computational_ _Linguistics_ _and_ _the_ _11th_ _International_ _Joint_ _Conference_ _on_ _Natural_ _Language_ _Processing_
_(Volume_ _2:_ _Short_ _Papers)_, pages 979–986. Association for Computational Linguistics, 2021. `[arXiv:](http://arxiv.org/abs/2106.00882)`

`[2106.00882](http://arxiv.org/abs/2106.00882)`, `[doi:10.18653/v1/2021.acl-short.123](https://doi.org/10.18653/v1/2021.acl-short.123)` .


19

[48] Chao Zhang and Renée J. Miller. Distribution-aware exploration for adaptive HNSW search. _Proceedings_

_of_ _the_ _ACM_ _on_ _Management_ _of_ _Data_, 4(1):1–27, 2026. `[arXiv:2512.06636](http://arxiv.org/abs/2512.06636)`, `[doi:10.1145/3786639](https://doi.org/10.1145/3786639)` .


[49] Xiaoyao Zhong, Haotian Li, Jiabao Jin, Mingyu Yang, Deming Chu, Xiangyu Wang, Zhitao Shen, Wei

Jia, George Gu, Yi Xie, Xuemin Lin, Heng Tao Shen, Jingkuan Song, and Peng Cheng. VSAG: An
optimized search framework for graph-based approximate nearest neighbor search. _Proceedings_ _of_ _the_
_VLDB_ _Endowment_, 18(12):5017–5030, 2025. `[arXiv:2503.17911](http://arxiv.org/abs/2503.17911)`, `[doi:10.14778/3750601.3750624](https://doi.org/10.14778/3750601.3750624)` .


[50] Yutong Zhou, Guoxin Kang, Wenxin Zhou, Haoyu He, Yuedong Zhu, Lei Wang, Wanling Gao, Fanda

Fan, and Jianfeng Zhan. VecDBLens: An evaluatology-based framework for vector database diagnosis,
2026. Preprint, v1 of 2026-11-11. `[arXiv:2611.15105](http://arxiv.org/abs/2611.15105)` .

### **A Deviations from the plan**


Tables 8 and 9 list every departure from the pre-registered plans that we know of, with when it happened
relative to the freeze and to the held-out run, and where its effect is reported. Appendix A.1 gives the history
of the main-study ratio statistic, Appendix A.2 the planned analyses that did not run, and Appendix A.3 the
status of the reporting scripts.


**A.1** **The** **ratio** **statistic** **of** **the** **main** **study**


The plan named the ratio of median latencies as the main statistic but did not fix how rounds combine.
The first reporting script, written after the freeze, used the mean over rounds of the log round medians.
We replaced it with the median over rounds _after_ the held-out results showed slow rounds of our cascade
(Section 5.4). The choice is post hoc, so we report both, and every main-study latency ratio is exploratory.

With the mean of logs, the geometric means at _f_ = 0 _._ 99 become 1.33 on the large sets (ours faster by point

estimate in 14 of 21 cells), 0.96 on the middle sets, 0.77 on the small sets and 0.96 overall. With the median
over rounds they are 1.97, 0.96 and 0.77. The large-set advantage is smaller under the statistic we first used.
The difference comes from the slow rounds, which only our cascade has. The median over rounds absorbs a
single slow round, but in 29 of our points (all GCSN-1M, in the generator comparison) at least half of the
rounds are slow, and the reported median is then a slow value (Appendix F).


**A.2** **Planned** **analyses** **that** **did** **not** **run**


Native-only timing, the shipped default and stage clocks ran only after the freeze (Section 6.1, Appendix F).
Tail latencies and recall@10 are computed from the held-out records (Sections 4 and 7.4). The plan also asked
for variation between independent builds, isolated build-cost runs, the first 100 cold queries, the memory split
into anonymous and file-backed pages with the huge-page backing, and dTLB counters; these did not run. In
the main study no arm removes the int8 stage (the _H_ = _C_ arm still computes and sorts the int8 scores); the
post hoc bypass of Section 6.3 measures it on the replication sets.


**A.3** **Status** **of** **the** **reporting** **scripts**


The reporting scripts ( `analyze.py`, `merge_results.py`, `paperlib.py`, `mem_patch.py`, `mktex.py`,
`figures.py` ) were written after the freeze, and two of their rules changed after the held-out results were seen
(the ratio statistic and the choice of the headline library; Table 8). They call the frozen quality and statistics

code. We release them with the data so that every table can be checked against the raw records. The freeze
record covers the harness, plans and set definitions, but also files unrelated to this study, and it does not hold
binary hashes; those are in each machine’s build record.


20

Table 8: **Deviations** **of** **the** **main** **study.** “Before freeze” changes used dev data only.


Deviation When Effect and where reported



Our pipeline-comparison grid
widened ( _S_ 1 = 1500, 2000,
3000), because GCSN-1M
with bge reached 99% only at
the grid’s top

Warm page cache added
before each job; only our
pipeline-comparison and all
generator-comparison dev
jobs rerun

Our pipeline comparison runs
below the product’s stage-1
floor (a bench-only override)
and ties _ef_ to _S_ 1

Freeze record rewritten after
a run-script change

EPYC Milan VM and M3
Max: points borrowed from
the AMD and Graviton4
shortlists; _R_ from their own
A/A runs (10 and 4)

EPYC Milan VM GCSN-1M:
only DiskANN ran (disk full)

2,493 held-out jobs re-run
after a machine time limit
(AMD FiQA–jina, AMD
Quora–jina, Intel GCSN-140k–
bge, Intel GCSN-140k–jina,
Graviton4 GCSN-140k–jina,
Graviton4 FiQA–CRE)

Reporting code written after the freeze:
`analyze.py`, `merge_results.py`,
`paperlib.py`, `mem_patch.py`,
`mktex.py`, `figures.py`

Ratio statistic: median over
rounds with a bootstrap interval; the first reporting script
used the mean of log round
medians (Welch _t_ )

Headline library: first chosen
as the fastest library meeting
_f_ on held-out; now the library
fastest on dev

Memory on Linux read from
the right field; M3 Max memory not reported

Primary pairs with dev power
below 0.8 made descriptive
(the plan’s rule)


Generator comparison: the
shared screen and rescoring
are bit-identical in output but
run in our SIMD kernels for
ours and in a scalar C++
path for the libraries; library
graphs _M_ = 32, ours _M_ = 64

Pipeline comparison: library
refine is one harness routine,
not each library’s own; the library timer includes an unneeded query conversion

Post-freeze experiments:
stage clocks in the generator
comparison, _M_ = 64 library
graphs, our walk with fixed
_ef_, page-fault counts, pipeline
rerun on Quora and GCSN1M with native-only clocks
and the shipped default;
harness changes add clocks
and switches only (record
`POSTFREEZE.json` )



before freeze, after the first dev
sweep



frozen points at these values: GCSN-1M–bge at _f_ = 0 _._ 99 on all AWS CPUs,
GCSN-140k–bge at 0.995, one FiQA point; library effort grids were not widened
(IVF probes and ScaNN leaves were, for coverage)



before freeze library dev selection in the pipeline comparison uses the first sweep; held-out
uses the warm protocol for every system



declared before
freeze


before any heldout job



52 of our 73 frozen points at _f_ = 0 _._ 99 (counted per CPU, set and model) are
configurations the product does not run (Appendix B.6)


file hashes unchanged (commit f9e04955); record at ab48ad61



after freeze secondary rows; not comparable with the AWS geometric means (Section 8.1)


held-out run EPYC Milan VM GCSN-1M left out of all tables



held-out run,
same frozen code


after the held-out
run


changed after the
held-out results
were seen (slow
rounds of ours)


changed after the
held-out results


after the held-out
results


after the held-out
results (the rule
was not applied
at first)

design, before
freeze


design, before
freeze


after the held-out
run



complete records for every planned job (Appendix B.5)


see the next three rows


both reported (Appendix A.1)


dev rule is the plan’s; held-out rule not reported


Appendix I


2 pairs descriptive


ratios with the rescoring difference removed by estimate (Appendix E); measured
in Section 6


Appendix B.9; not measured separately


Sections 5.4 and 6.1, Appendix F, reported apart


21

Table 9: **Deviations** **of** **the** **replication,** **and** **the** **post** **hoc** **analyses.** Continued from Table 8.


Deviation When Effect and where reported



Replication: CQADupStack
files taken from the MTEB
copy on Hugging Face (revisions recorded), because the
BEIR server was too slow

Replication: plan amended after two pre-run reviews (instance as the unit, equal effort grids, fault rule on the
timed pass, joint quality bootstrap, stratified CQADupStack split)

Replication: the first Intel
and Graviton4 dev runs hit a
150-minute machine stop and
were lost; the same dev jobs
ran again in chunks; Intel and
Graviton4 were selected and
frozen after AMD

Replication: the first freeze
commit for Intel and Graviton4 ( `397d2ba4` ) left out the
held-out plan files; machines
started on empty plans (and,
after a cloud API error was
read as “no machines running”, on a second launch) ran
no job and were stopped

Replication: the plan’s selfmatch rule (meant for Quora)
also applies to MS MARCO,
whose query and passage ids
share one number range; for
814 of 6,980 queries one passage is removed for every system and for exact search

Replication: on CQADupStack every dev-fastest library
was frozen at the lowest effort
of the shared grid (50); a plan
issue, not a departure

Replication: retained-share
bounds, the sensitivity with
the dropped block and
the dev quality–latency
curves ( `rep_describe.py`,
`rep_pareto.py` )

Main study: equal-settings ratios split by distance type; recall counted per distinct operating point

Post hoc, after the replication: MS MARCO selfmatch check, document-level
and replication recall, code
ablation (768-bit codes, rotation; quality only), mechanism check on the M3 Max
(bucket queues against heaps,

FAISS counting top- _k_ ; new
search-only FAISS parameter, record `MECHFREEZE.json` ),
CQADupStack dev sweep below the effort grid, laptop example

Post hoc, after the replication
(second set): the six replication tests with the index
preloaded, the generator
comparison with common
SIMD kernels and a true
int8 bypass, float16 refine
for the libraries, `perf` profiles
(record `POSTHOCFREEZE.json` );
new product option
`SS_HNSW_PRELOAD` and benchonly switches

Not run: two build seeds, isolated build-cost runs, first-100
cold queries, page-policy arms,
dTLB counters



before any replication data


before any replication timing


dev phase, before any Intel or
Graviton4 heldout job


before any Intel or Graviton4
held-out job




- Appendix A.2


22



same BEIR data; Section 5


`REPLICATION_PLAN.md` history


Section 5


freeze record completed at `08678b52` ; every held-out job ran from it



in the plan none of the removed passages is relevant to its query; with the rule off no top-10
list, selection or test result changes (Appendix H)


in the plan post hoc sweep below the grid: effort 40 qualifies for two of them, about 1.2 _×_
faster (Section 5)



after the held-out
run


after the replication


after the replication


after the replication



descriptive; the pre-registered tests are unchanged (Section 5)


descriptive (Sections 4 and 6.1)


descriptive (Sections 4, 5, 6.2 and 6.3, Appendix B.11)


descriptive (Sections 5.4, 6.2 and 6.3)

### **B Protocol details**

This appendix holds the details of the protocol that Section 3 states in short form: the sets and the evaluation
unit, the selection rule and the margin, timing and rounds, the machines, the freeze and its repair history,
the build of our cascade and of the libraries, the two comparisons, the record of the replication plan and the
reproduction scripts.


**B.1** **Sets,** **models** **and** **ground** **truth**


Five of the seven main-study sets are code-search sets. Four are built from a six-language subset of the CodeSearchNet test splits [16] (Python, JavaScript, Go, Ruby, Java and PHP, loaded from the `semeru/code-text-*`
mirrors by `eval/download_data.py` ). GCSN is our internal name for this subset; it is not the GenCodeSearchNet benchmark of Diera et al. [6], and the generalisation splits of that benchmark are not used: GCSN-7k
(one vector per function or function chunk), GCSN-20k, GCSN-140k and GCSN-1M (the same queries over

larger corpora; the extra vectors are distractor functions). The fifth is AdvTest from CodeXGLUE [26].
The four sizes of the GCSN queries are scale conditions of one test, not four tests. Two are BEIR sets [39]:
Quora (questions) and FiQA-2018 (passages). Table 10 gives their sizes. Every set is embedded with three
768-dimensional models: CodeRankEmbed [37], jina-embeddings-v2-base-code [12] and bge-base-en-v1.5 [46].
We embedded every set again with every model for this paper, on one GPU, with pinned model revisions (the

model manifests in the release record the revision, prefixes, pooling and precision).


**Ground** **truth.** For every query, the exact ranking scores every stored float32 vector by cosine similarity in
float64. A document scores the maximum over its vectors. Ties go to the lower document id. For Quora,
the document that is the query itself is removed before the cut, for every system. The exact ranking defines
_Q_ exact _,q_, the per-query quality of exact search.


**Evaluation** **unit.** Every system returns its retained vector list with scores. One shared function maps
vectors to documents (maximum score per document, ties by document id), cuts at 10 and computes MRR@10
(code sets) or nDCG@10 (BEIR, graded judgements). Missing ranks count as non-relevant. On held-out

queries (round 0), our cascade returned fewer vectors than requested for 2.0% of its pipeline-comparison lists,
the libraries for none; in the generator comparison, 0.012% of library generator lists and none of ours were
short. We checked this function against `ir_measures` on every set (largest absolute difference _≤_ 10 _[−]_ [9] ).


**B.2** **Quality** **fractions,** **selection** **and** **the** **margin**


We compare systems at a retained retrieval quality: the fraction _f_ _∈{_ 0 _._ 98 _,_ 0 _._ 99 _,_ 0 _._ 995 _}_ of the quality of

exact search on the same queries. For one system and query, _dq_ = _Q_ sys _,q −_ _f Q_ exact _,q_ . A configuration _meets_
_f_ when the one-sided 97.5% lower bound of the mean of _d_ is at least 0. The bound comes from a cluster
bootstrap [9, 31]: 10,000 resamples of clusters (seed 42), one shared index matrix per set and split. On dev
queries only, for every system and fraction, the operating point is the fastest configuration of its declared grid
that meets _f_, judged by one timed round per configuration. Held-out results report each frozen point once,
with two tests of whether it still meets _f_ : the point estimate ( _d_ [¯] _≥_ 0) and the bound.


**Primary** **comparisons** **and** **their** **power.** For each AWS CPU and each confirmatory set (Quora, FiQA)
and model, at _f_ = 0 _._ 99 in the pipeline comparison, we compare ours against the library that was fastest at
that point on dev. The test is quality non-inferiority: _H_ 0: mean(ours _−_ library) _≤−δ_ with _δ_ = 0 _._ 005 in
absolute MRR@10 or nDCG@10, one-sided _α_ = 0 _._ 025, cluster bootstrap. With _B_ = 10 _,_ 000 cluster-bootstrap
means _m_ 1 _, . . ., mB_ of the per-query difference, a pair passes when the 2.5th percentile of the _mb_ exceeds _−δ_,
and the _p_ -value used for the Holm correction is _p_ = (1 + # _{b_ : _mb_ _≤−δ}_ ) _/_ ( _B_ + 1), the share of resamples
at or below the margin. This _p_ is read from the uncentred bootstrap distribution; it is not a null-centred
bootstrap test. _δ_ was fixed before any output-changing work. It is 0.6–4.0% of the exact quality of the set and
model, so it is strictest where exact quality is high. FiQA with CodeRankEmbed has no primary comparison:
on dev, our cascade did not reach _f_ = 0 _._ 99 there. Power at a true difference of 0 was estimated from dev
differences scaled to the held-out cluster count, and checked by simulation; it is 0.59 to 1.00 (analytic; 0.62
lowest by simulation; Appendix C). As the plan requires, a pair with power below 0.8 is reported descriptively.
Holm correction [15] runs over the remaining 13 confirmatory pairs. In the main study only this quality test is
confirmatory; latency ratios are reported with intervals but are descriptive. Code-set results are exploratory:
their queries were examined in earlier work on the same system, and dev and held-out code queries share
repositories.


23

Table 10: **Sets,** **full** **description.** Queries are split once into dev (60%) and held-out (40%), seed 42, stratified by
language for the GCSN sets and by forum for CQADupStack. Clusters are the unit of the bootstrap: the source
repository for the GCSN sets, the query for AdvTest and the BEIR sets.


Set Kind Vectors Documents Dev queries Held-out queries Metric


GCSN-7k code 6,918 6,000 3,600 2,400 MRR@10
GCSN-20k code 20,000 19,082 3,600 2,400 MRR@10
AdvTest code 21,731 19,210 1,800 1,200 MRR@10
GCSN-140k code 140,449 139,531 3,600 2,400 MRR@10
GCSN-1M code 1,004,739 1,003,821 3,600 2,400 MRR@10
FiQA BEIR 57,638 57,638 389 259 nDCG@10
Quora BEIR 522,931 522,931 6,000 4,000 nDCG@10


CQADupStack BEIR 457,199 457,199 7,887 5,258 nDCG@10
MS MARCO BEIR 1,000,000 1,000,000 4,188 2,792 nDCG@10


**B.3** **Timing** **and** **rounds**


One process runs one (system, build, round). It loads the serialised index (no build in the timed process),
warms up on 500 dev queries, then times every held-out query once, in a permuted order (seed 42 + round).
The timer covers the query float vector in memory to the retained vector list: query conversion, candidate
generation, transfer between stages, screens and rescoring. The mapping from vectors to documents runs
afterwards, outside the timer, in the shared evaluation code. In the pipeline comparison, our timed call is the
production search entry point, which also runs its JavaScript orchestration and reads result metadata from its
SQLite store; the libraries return ids and scores only. Text embedding is outside the timer for every system.
Every system runs single-threaded. On the Linux machines each process is pinned to one core. macOS has no
core pinning, so M3 Max jobs run unpinned on an otherwise idle machine. Before each job, the index files
are read once so that the page cache is warm for every system. Transparent huge pages stay at the machine
default ( `madvise` ). Every Linux timing machine recorded its pinning and tuning state with each run.


**Rounds.** Each CPU repeats every held-out job in _R_ rounds. The rounds run in separate plan files in a
shared queue, so one round of a point usually runs on a different machine instance from the next. _R_ comes
from an A/A run on each machine (the same build as two arms, 5 rounds): we chose the smallest _R_ that
gives a 95% half-width of 2% or less for the latency ratio, between 3 and 10. This gave _R_ = 5 (Intel), 10
(AMD), 6 (Graviton4), 10 (EPYC Milan VM) and 4 (M3 Max); the EPYC Milan VM and M3 Max values

come from A/A runs after the freeze. The A/A runs used our cascade only, with both arms in one plan and
so usually on one instance, so they do not include the variation between instances. On AMD the cap of 10
rounds left an expected half-width of about 2.3%, above the 2% target. The reported latency of a point is
the median over rounds of the per-round median per-query time. A ratio is the median over rounds of one
system divided by that of the other. Its 95% interval is the 2.5th–97.5th percentile over 10,000 bootstrap
resamples of the rounds of each system (seed 42). With 4 to 10 rounds the interval is coarse, and one slow
round widens it (Section 5.4). Some intervals span almost two orders of magnitude; such an interval carries
no information about the ratio. The plan named the ratio of median latencies as the main statistic but did
not fix how rounds combine; Appendix A.1 gives the history of that choice.


**B.4** **Machines**


Table 11 lists the five CPUs. The three AWS types run the full grid. The EPYC Milan VM and the
M3 Max are _secondary_ _platforms_ _with_ _a_ _reduced_ _grid_ : the pipeline comparison for one model per set kind
(CodeRankEmbed for code, bge-base-en-v1.5 for BEIR), the generator comparison at one budget ( _C_ = 400,

_H_ = 100), memory and cold start. Their operating points are not selected on these machines: the EPYC
Milan VM uses the frozen points of the AMD type and the M3 Max those of Graviton4. The M3 Max runs
no ScaNN (no macOS wheel), DiskANN or SVS; the EPYC Milan VM runs no SVS LVQ or LeanVec (Intel
only). The EPYC Milan VM has no GCSN-1M results except DiskANN, because its disk cannot hold the
other 1M builds.


**B.5** **Freeze,** **held-out** **discipline** **and** **repair**


Before the freeze we used dev queries only. At the freeze we recorded, in `FREEZE.json`, the SHA-256 of every
harness file, adapter, build script, set definition, split and operating-point file (from the git blobs of the
frozen commit), together with _δ_, the fractions, the bootstrap settings and _R_ . The hashes are those of commit
`f9e04955` . The freeze record was written again at commit `ab48ad61` after a change to the cloud run script


24

Table 11: **Five** **CPUs,** **three** **of** **them** **on** **AWS.** All Linux machines are virtual machines; the M3 Max is a laptop
on mains power. _R_ : rounds per held-out job in the main study.


Name CPU Instance ISA used _R_


Intel Intel Xeon 6975P-C (Granite Rapids) AWS c8i.4xlarge AVX-512 (VPOPCNTDQ) 5
AMD AMD EPYC 9R45 (Zen 5) AWS c8a.4xlarge AVX-512 (VPOPCNTDQ) 10
Graviton4 AWS Graviton4 (Neoverse V2) AWS c8g.4xlarge NEON 6
EPYC Milan VM AMD EPYC Milan (Zen 3) 8-vCPU cloud VM AVX2 10
M3 Max Apple M3 Max laptop, 128 GB NEON 4


(how each machine fetches its builds), before any held-out job ran. Every held-out number in this paper

comes from binaries built from that commit. 2,493 held-out jobs (2.4% of 103,392) were lost when the first
held-out machines reached their hard time limit. We ran them again from the same frozen commit on new
machines, with no change to any plan except the selection of the missing jobs. The script that selects them
( `make_repair.py` ) gained two options after the freeze. It is the only frozen file that differs ( `freeze_check.py` :

1,517 of 1,518 files match), and it does not run on the timing machines, whose code bundle is byte-identical to
the frozen commit plus the repair plans. The reporting script ( `analyze.py` ) was written after the freeze. It
calls the frozen quality and statistics code and applies the rules above; it does not choose any point.


**B.6** **Our** **cascade:** **build,** **kernel** **tuning** **and** **the** **stage-1** **floor**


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

### **D Pipeline comparison per cell**


Tables 18, 19 and 20 give every cell of the main-study pipeline comparison at the three fractions, and Table 21
names the dev-fastest library of each cell at _f_ = 0 _._ 99. All of it is exploratory (Section 7).


**The** **same** **cells** **at** **every** **fraction.** The cells behind each fraction differ, because points exist or meet the
fraction in different cells. Over the 65 cells that have a pair at all three fractions, the geometric mean is 0.82
at _f_ = 0 _._ 98, 1.04 at 0.99 and 1.13 at 0.995: the libraries gain as the target loosens.


**Per** **CPU.** Over all CPUs and sets, the geometric mean of the ratio at _f_ = 0 _._ 99 is 1.07 (73 cells, ours faster
by point estimate in 38). Per CPU it is 0.98 (Intel), 1.11 (AMD), 1.06 (Graviton4), 0.94 (EPYC Milan VM,
reduced grid) and 1.44 (M3 Max, reduced grid). At _f_ = 0 _._ 995 it is 1.13, but that mean leaves out the 11 cells
where ours has no point, and it includes 13 cells where our point misses _f_ on held-out (of 76; the “both meet”
row of Table 20 excludes them). At _f_ = 0 _._ 99 ours has no point in 3 cells (FiQA with CodeRankEmbed).
The four code sets GCSN-7k, GCSN-20k, GCSN-140k and GCSN-1M share one query set, so their cells are
four sizes of one test, not four independent tests; the geometric means are descriptive. On the AWS CPUs
the large sets are mostly faster and the small code sets mostly slower, while some middle cells change sign
between CPUs (FiQA with bge: 0.88 on Intel, 0.69 on AMD, 1.41 on Graviton4).


29

Table 18: **Ratios** **vary** **more** **between** **sets** **than** **between** **CPUs.** Main-study pipeline comparison at _f_ = 0 _._ 99,
held-out, exploratory: latency of the dev-fastest library divided by ours (frozen points), median over rounds, with the
95% bootstrap interval over rounds. Above 1: ours is faster. **Red** : the whole interval is below 1. _[†]_ : our point misses _f_
on held-out (point estimate); _[‡]_ : the library’s point misses it. _[∗]_ : the interval spans more than a factor of 10 and carries
no information. Geometric means: all cells, and cells where both points meet _f_ (counts in brackets).


Set Model Intel AMD Graviton4 EPYC Milan VM M3 Max




_‡_ **0.55**

[0.54, 0.58]




_‡_ **0.52**

[0.50, 0.54]




_‡_ **0.57**

[0.56, 0.58]




_‡_



GCSN-7k CRE **0.53**

[0.50, 0.55]




_‡_ **0.38**

[0.37, 0.41]



GCSN-7k jina **0.50** **0.53** **0.37**

[0.46, 0.52] [0.52, 0.53] [0.36, 0.40]
GCSN-7k bge **0.59** **0.68** **0.44**

[0.53, 0.61] [0.66, 0.70] [0.42, 0.49]
GCSN-20k CRE **0.75** **0.84** **0.64** **0.81** **0.96**

[0.73, 0.76] [0.83, 0.99] [0.62, 0.67] [0.79, 0.83] [0.92, 0.96]
GCSN-20k jina **0.52** **0.63** **0.48**

[0.48, 0.54] [0.63, 0.64] [0.47, 0.48]
GCSN-20k bge 1.31 1.14 1.14

[1.20, 1.42] [1.12, 1.17] [1.08, 1.22]
AdvTest CRE 1.43 1.15 1.38 1.26 2.21

[1.42, 1.47] [1.13, 1.16] [1.37, 1.41] [1.24, 1.28] [2.19, 2.23]
AdvTest jina **0.78** **0.79** **0.72**

[0.77, 0.79] [0.78, 0.80] [0.71, 0.74]
AdvTest bge 1.07 **0.93** 1.36

[1.05, 1.10] [0.92, 0.94] [1.36, 1.39]
FiQA jina **0.34** _‡_ **0.84** _‡_ 1.86 _‡_

[0.33, 0.34] [0.82, 0.86] [1.78, 1.90]

FiQA bge **0.88** **0.69** 1.41 **0.83** 1.61

[0.87, 0.91] [0.68, 0.71] [1.31, 1.45] [0.81, 0.87] [1.57, 1.63]
GCSN-140k CRE **0.92** 1.05 0.87 1.02 1.17

[0.83, 0.96] [1.03, 1.07] [0.73, 1.07] [1.01, 1.03] [1.15, 1.19]
GCSN-140k jina **0.40** _‡_ **0.57** _‡_ **0.86**

[0.40, 0.47] [0.56, 0.58] [0.80, 0.93]




_‡_ **0.84**

[0.82, 0.86]




_‡_ 1.86

[1.78, 1.90]




_‡_



GCSN-140k jina **0.40** _‡_ **0.57** _‡_ **0.86**

[0.40, 0.47] [0.56, 0.58] [0.80, 0.93]

GCSN-140k bge 1.49 1.05 2.53

[1.42, 1.56] [1.01, 1.08] [2.17, 3.04]
Quora CRE 1.90 2.90 1.56 _[∗]_

[1.46, 2.46] [2.85, 2.94] [0.02, 1.82]

Quora jina 2.42 3.22 2.02 _[∗]_

[1.98, 3.16] [0.71, 3.29] [0.02, 2.22]

Quora bge **0.59** _[∗]_ 1.24 _‡_ **0.75**




_‡_ **0.57**

[0.56, 0.58]



Quora bge **0.59** _[∗]_ 1.24 _‡_ **0.75** 1.49 _‡_ 1.08

[0.03, 0.68] [1.21, 1.31] [0.11, 0.81] [1.45, 1.59] [1.05, 1.10]

GCSN-1M CRE 3.76 3.47 2.64 5.19

[3.61, 3.94] [3.42, 3.58] [2.31, 3.00] [4.96, 5.95]
GCSN-1M jina 1.85 _[∗]_ _‡_ 2.41 _[∗]_ 1.92 _[∗]_ _‡_

[0.01, 2.09] [0.03, 2.54] [0.05, 2.21]

GCSN-1M bge 2.18 2.12 1.85

[2.02, 2.30] [1.94, 2.25] [1.63, 2.13]


geomean all 0.98 (20) 1.11 (20) 1.06 (20) 0.94 (6) 1.44 (7)
both meet 1.10 (16) 1.22 (16) 1.05 (17) 0.97 (4) 1.68 (6)


30




_‡_ **0.75** 1.49

[0.11, 0.81] [1.45, 1.59]



**0.59** 1.24

[0.03, 0.68] [1.21, 1.31]




_‡_ 2.41 _[∗]_




_‡_




[0.01, 2.09]



2.41 _[∗]_ 1.92 _[∗]_

[0.03, 2.54] [0.05, 2.21]




[0.05, 2.21]

Table 19: **Ratios** **vary** **more** **between** **sets** **than** **between** **CPUs.** Main-study pipeline comparison at _f_ = 0 _._ 98,
held-out, exploratory: latency of the dev-fastest library divided by ours (frozen points), median over rounds, with the
95% bootstrap interval over rounds. Above 1: ours is faster. **Red** : the whole interval is below 1. _[†]_ : our point misses _f_
on held-out (point estimate); _[‡]_ : the library’s point misses it. _[∗]_ : the interval spans more than a factor of 10 and carries
no information. Geometric means: all cells, and cells where both points meet _f_ (counts in brackets).


Set Model Intel AMD Graviton4 EPYC Milan VM M3 Max



GCSN-7k CRE **0.53** **0.55** **0.38** **0.52** **0.57**

[0.50, 0.55] [0.54, 0.58] [0.37, 0.41] [0.50, 0.54] [0.56, 0.58]
GCSN-7k jina **0.50** **0.53** **0.37**

[0.46, 0.52] [0.52, 0.53] [0.36, 0.40]
GCSN-7k bge **0.77** **0.86** **0.57**

[0.70, 0.81] [0.83, 0.89] [0.54, 0.64]
GCSN-20k CRE **0.55** **0.65** **0.48** **0.61** **0.71**

[0.55, 0.57] [0.64, 0.77] [0.48, 0.51] [0.61, 0.63] [0.69, 0.72]
GCSN-20k jina **0.48** **0.48** **0.48**

[0.45, 0.50] [0.48, 0.48] [0.47, 0.48]
GCSN-20k bge **0.82** **0.90** **0.69**

[0.76, 0.85] [0.90, 0.92] [0.66, 0.74]
AdvTest CRE **0.63** _‡_ **0.80** _‡_ **0.64** _‡_ **0.76** _‡_ **0.95** _‡_

[0.61, 0.65] [0.79, 0.87] [0.63, 0.65] [0.74, 0.77] [0.93, 0.96]




_‡_




_‡_ **0.64**

[0.63, 0.65]




_‡_ **0.95**

[0.93, 0.96]




_‡_ **0.80**

[0.79, 0.87]




_‡_ **0.76**

[0.74, 0.77]



AdvTest jina **0.44** **0.65** **0.72**

[0.44, 0.45] [0.64, 0.66] [0.71, 0.74]
AdvTest bge 1.07 **0.93** 1.36

[1.05, 1.10] [0.92, 0.94] [1.36, 1.39]
FiQA CRE **0.47** _‡_ **0.32** _‡_ **0.75** _‡_

[0.47, 0.49] [0.31, 0.34] [0.68, 0.80]




_‡_ **0.32**

[0.31, 0.34]

_‡_ **0.65**

[0.64, 0.67]




_‡_


_‡_



FiQA jina **0.34**

[0.33, 0.34]




_‡_ **0.75**

[0.68, 0.80]

_‡_ 1.39

[1.33, 1.41]



FiQA bge **0.70** **0.78** 1.25 **0.96** 1.47

[0.68, 0.71] [0.77, 0.81] [1.21, 1.28] [0.95, 0.99] [1.46, 1.47]
GCSN-140k CRE **0.89** 1.01 0.88 **0.97** 1.08

[0.85, 0.91] [1.00, 1.03] [0.72, 1.01] [0.95, 0.98] [1.08, 1.10]
GCSN-140k jina **0.30** **0.38** **0.54**

[0.29, 0.33] [0.37, 0.40] [0.46, 0.57]
GCSN-140k bge 1.41 1.24 1.52

[1.38, 1.43] [1.19, 1.28] [1.28, 1.75]
Quora CRE 1.01 1.83 1.00 _[∗]_

[0.81, 1.27] [1.80, 1.87] [0.01, 1.16]




[0.81, 1.27] [1.80, 1.87] [0.01, 1.16]

Quora jina 1.22 1.74 1.15 _[∗]_

[0.83, 1.52] [1.66, 1.79] [0.01, 1.28]

Quora bge **0.44** _[∗]_ **0.89** **0.57**



Quora bge **0.44** **0.89** **0.57** **0.98** **0.85**

[0.02, 0.55] [0.86, 0.91] [0.09, 0.61] [0.97, 1.00] [0.83, 0.87]
GCSN-1M CRE 2.71 2.83 2.44 4.04

[2.53, 2.93] [2.78, 2.88] [2.11, 2.66] [4.01, 4.13]
GCSN-1M jina 1.44 _[∗]_ 1.88 _[∗]_ 1.18 _[∗]_



1.44 _[∗]_ 1.88 _[∗]_

[0.01, 1.60] [0.02, 1.92]



1.88 _[∗]_ 1.18 _[∗]_

[0.02, 1.92] [0.02, 1.35]




[0.01, 1.60] [0.02, 1.92] [0.02, 1.35]

GCSN-1M bge 2.73 1.78 1.60

[2.54, 2.81] [1.50, 1.90] [1.43, 1.81]



geomean all 0.76 (21) 0.88 (21) 0.84 (21) 0.78 (6) 1.11 (7)
both meet 0.83 (18) 0.95 (18) 0.83 (18) 0.78 (5) 1.14 (6)


31

Table 20: **Ratios** **vary** **more** **between** **sets** **than** **between** **CPUs.** Main-study pipeline comparison at _f_ = 0 _._ 995,
held-out, exploratory: latency of the dev-fastest library divided by ours (frozen points), median over rounds, with the
95% bootstrap interval over rounds. Above 1: ours is faster. **Red** : the whole interval is below 1. _[†]_ : our point misses _f_
on held-out (point estimate); _[‡]_ : the library’s point misses it. _[∗]_ : the interval spans more than a factor of 10 and carries
no information. Geometric means: all cells, and cells where both points meet _f_ (counts in brackets).


Set Model Intel AMD Graviton4 EPYC Milan VM M3 Max



GCSN-7k CRE **0.60** **0.67** **0.45** **0.57** **0.68**

[0.58, 0.63] [0.65, 0.71] [0.44, 0.50] [0.56, 0.58] [0.66, 0.70]
GCSN-7k jina **0.50** **0.53** **0.37**

[0.46, 0.52] [0.52, 0.53] [0.36, 0.40]
GCSN-7k bge **0.86** 1.17 1.28

[0.77, 0.89] [1.14, 1.23] [1.15, 1.44]
GCSN-20k CRE **0.58** _†‡_ **0.67** _†‡_ **0.53** _†‡_ **0.66** _†‡_ **0.78** _†‡_

[0.57, 0.59] [0.66, 0.70] [0.51, 0.55] [0.64, 0.67] [0.76, 0.79]



_†‡_ **0.67**

[0.66, 0.70]



_†‡_ **0.66**

[0.64, 0.67]



_†‡_ **0.53**

[0.51, 0.55]



_†‡_ **0.78**

[0.76, 0.79]



_†‡_



GCSN-20k jina **0.52** **0.63** **0.48**

[0.48, 0.54] [0.63, 0.64] [0.47, 0.48]
GCSN-20k bge 1.18 1.06 0.99

[1.09, 1.29] [1.04, 1.07] [0.93, 1.05]
AdvTest CRE 1.34 _†_ 1.09 _†_ 1.29 _†_

[1.33, 1.37] [1.07, 1.10] [1.27, 1.31]

AdvTest jina **0.66** **0.79** **0.63**

[0.65, 0.67] [0.78, 0.80] [0.62, 0.64]
AdvTest bge **0.91** **0.81** 1.14

[0.89, 0.94] [0.81, 0.86] [1.12, 1.15]
FiQA jina **0.34** _‡_ **0.84** _‡_ 1.86 _‡_

[0.33, 0.34] [0.82, 0.86] [1.78, 1.90]




_†_ 1.09

[1.07, 1.10]




_†_ 1.16

[1.14, 1.17]




_†_ 1.29

[1.27, 1.31]




_†_ 2.05

[2.03, 2.08]




_†_




_‡_ **0.84**

[0.82, 0.86]




_‡_ 1.86

[1.78, 1.90]




_‡_



GCSN-140k CRE 1.09 1.20 1.03 1.24 1.41

[1.05, 1.13] [1.18, 1.21] [0.86, 1.32] [1.22, 1.25] [1.39, 1.43]
GCSN-140k jina **0.61** **0.86** **0.80**

[0.55, 0.68] [0.85, 0.87] [0.75, 0.86]
GCSN-140k bge 1.53 _†_ 1.12 _†_ 2.29 _†_

[1.43, 1.58] [1.11, 1.15] [1.97, 2.82]




_†_ 2.29

[1.97, 2.82]




_†_ 1.12

[1.11, 1.15]




_†_



Quora CRE 2.36 3.65 1.84 _[∗]_

[2.15, 3.61] [3.56, 3.75] [0.07, 2.20]

Quora jina 2.44 2.95 2.25 _[∗]_

[1.86, 3.27] [1.09, 3.03] [0.03, 2.52]

Quora bge 0.90 _[∗]_ 1.72 1.06



Quora bge 0.90 1.72 1.06 1.85 1.45

[0.05, 1.18] [1.68, 1.76] [0.16, 1.15] [1.84, 1.88] [1.42, 1.48]
GCSN-1M CRE 5.40 4.52 3.00 5.32

[5.07, 5.58] [4.40, 4.61] [2.57, 3.37] [5.26, 5.40]
GCSN-1M jina 3.07 _[∗]_ 2.50 _[∗]_ 1.68 _[∗]_



3.07 _[∗]_ 2.50 _[∗]_

[0.02, 3.53] [0.05, 2.66]




[0.08, 1.94]



2.50 _[∗]_ 1.68 _[∗]_

[0.05, 2.66] [0.08, 1.94]



geomean all 1.04 (18) 1.20 (18) 1.08 (18) 1.00 (5) 1.51 (6)
both meet 1.13 (14) 1.30 (14) 1.02 (14) 1.09 (3) 1.65 (4)


Table 21: **The** **dev-fastest** **library** **of** **each** **cell.** The library that was fastest on dev at _f_ = 0 _._ 99, in each cell of
Table 18.


Set Model Intel AMD Graviton4 EPYC Milan VM M3 Max


GCSN-7k CRE FAISS binary flat FAISS binary flat FAISS binary flat FAISS binary flat FAISS binary flat
GCSN-7k jina FAISS binary flat FAISS binary flat FAISS binary flat
GCSN-7k bge FAISS binary flat FAISS binary flat FAISS binary flat
GCSN-20k CRE FAISS binary flat FAISS binary flat FAISS binary flat FAISS binary flat FAISS binary flat
GCSN-20k jina FAISS binary flat FAISS binary flat FAISS binary flat
GCSN-20k bge FAISS IVF-PQ fast scan FAISS IVF-PQ fast scan FAISS binary flat
AdvTest CRE FAISS IVF-PQ fast scan FAISS IVF-PQ fast scan FAISS binary flat FAISS IVF-PQ fast scan FAISS binary flat
AdvTest jina SVS Vamana LeanVec FAISS IVF-PQ fast scan FAISS binary flat
AdvTest bge FAISS IVF-PQ fast scan FAISS IVF-PQ fast scan FAISS IVF-PQ fast scan
FiQA jina SVS Vamana LVQ hnswlib FAISS HNSW float32
FiQA bge SVS Vamana LeanVec FAISS IVF-PQ fast scan FAISS IVF-PQ fast scan FAISS IVF-PQ fast scan FAISS IVF-PQ fast scan
GCSN-140k CRE FAISS binary flat FAISS binary flat FAISS binary flat FAISS binary flat FAISS binary flat
GCSN-140k jina USearch binary HNSW USearch binary HNSW FAISS binary flat
GCSN-140k bge FAISS IVF-PQ fast scan FAISS IVF-PQ fast scan FAISS IVF-PQ fast scan
Quora CRE USearch binary HNSW USearch binary HNSW FAISS binary HNSW
Quora jina FAISS binary HNSW FAISS binary HNSW FAISS binary HNSW
Quora bge SVS Vamana LeanVec FAISS RaBitQ-HNSW FAISS binary HNSW FAISS RaBitQ-HNSW FAISS binary HNSW
GCSN-1M CRE SVS Vamana LVQ FAISS HNSW-SQ8 FAISS binary HNSW FAISS binary HNSW
GCSN-1M jina USearch binary HNSW FAISS HNSW-SQ8 USearch binary HNSW
GCSN-1M bge FAISS HNSW float32 FAISS HNSW-SQ8 FAISS HNSW float32


32

### **E Generator comparison per CPU**

**One** **budget,** **one** **model** **per** **set** **kind.** Figure 6 and Tables 22–26 show the generators at _C_ = 400,
_H_ = 100, each at its smaller declared effort, with CodeRankEmbed on the code sets and bge-base-en-v1.5 on
the BEIR sets. Under the same int8 screen and the same float16 rescoring, retained quality depends on the
generator only through its 400 candidates. In this slice, every graph generator and every flat scan keeps at
least 98.4% of exact quality on every set and CPU (lowest values: our walk 99.3%, our scan 99.7%, FAISS
binary HNSW 98.7%, USearch binary HNSW 98.4%). The two partition generators do not at their smaller
effort: FAISS RaBitQ-IVF keeps 57–92% and ScaNN 23–100% of exact quality. Among the generators that
keep at least 99%, one of our two generators is the fastest in all 34 of 34 (CPU, set) cells, and the next such
generator takes 1.5 to 6.4 _×_ as long (geometric mean 3.0).


**The** **scalar-rescoring** **estimate.** Part of this margin is our faster implementation of the shared steps
(Appendix B.8). From the change in time between _H_ = 50 and _H_ = 1000 at _C_ = 1000, where the candidates

are fixed, one rescored vector costs a median 0.49 _µ_ s in ours and 1.03 _µ_ s in the shared C++ path on Intel
(2.1 _×_ ), 4.1 _×_ on AMD and 2.1 _×_ on Graviton4. With the rescoring difference removed by this per-vector

estimate, on the three AWS CPUs, ours is still the fastest in 21 of 21 cells, and the next generator takes at
least 1.34 _×_ as long (geometric mean 2.33). The int8 screen difference is not removed, so the generator margin
alone is smaller still. The post-freeze stage clocks measure the shared stages directly: they took a median
79 _µ_ s in our implementation and 206 _µ_ s in the libraries’ C++ path on Intel (2.6 _×_ ), 3.1 _×_ on AMD and 1.6 _×_
on Graviton4. The estimated gap is real and of that size. The post hoc runs with common SIMD kernels
remove it (Section 6.3).


**Every** **model,** **budget** **and** **effort.** Over the full grid (706 cells of CPU, set, model and budget in which
at least one generator keeps 99%), whenever one of our generators keeps 99%, it is the fastest generator that
does (0 exceptions). In 123 cells, however, only library generators keep 99%: 96 of the 315 cells with _C_ _≤_ 200,
21 of 202 at _C_ = 400 and 6 of 189 at _C_ = 1000. Most of them pair a code set with bge-base-en-v1.5, or FiQA
with CodeRankEmbed. There the 512-bit sign codes rank the true neighbours too low for a small candidate
budget, and the float32 graphs (hnswlib, FAISS HNSW), whose candidates come from full-precision distances,
keep 99% where ours do not. Across the full grid, the lowest retained quality at _C_ = 400, _H_ = 100 is 95.2%
for our walk, 97.1% for our scan, 94.6% for FAISS binary HNSW, 97.9% for hnswlib and 11.3% for ScaNN.


**Generator** **speed.** Our exact scan is the faster of our two generators up to 22k vectors on every CPU (the
walk takes 1.2–1.6 _×_ as long). On FiQA and GCSN-140k the walk is faster on the x86 CPUs and the M3 Max
(0.6–0.9 of the scan’s time) and slower on Graviton4 (1.4–1.4 _×_ ); above 150k vectors only the walk runs. The

library binary graphs (FAISS binary HNSW, USearch binary HNSW) take 1.9–7.3 _×_ as long as our walk at
the same budget. This compares the generators as built and configured here: graph density, adaptive effort,
page policy and shared-step speed all differ (Appendix B.8). Section 6.1 compares them at equal settings. On
the smallest set, the post-freeze stage clocks show that FAISS binary flat takes 2.8 to 4.9 _×_ as long as our
scan to generate candidates, for the same exact Hamming scan of the same codes, on the three AWS CPUs;
Section 6.2 measures how much of the gap its default heap selection accounts for.


**The** **int8** **screen.** With our walk at _C_ = 400, rescoring all 400 candidates ( _H_ = _C_ ; the int8 scores are still
computed and sorted, but no candidate is removed) takes a median 1.7 _×_ as long as screening to _H_ = 100
(10th–90th percentile 1.3–1.9 over 126 CPU–set–model–effort cells), and retained quality changes by _−_ 0 _._ 0001

to +0 _._ 0001. This measures the cost of rescoring 400 instead of 100 vectors, not the cost of the int8 stage itself,
which no arm of the main study removes; the post hoc bypass of Section 6.3 measures it.
The full grid (every budget and both efforts, every set and model) is in `RESULTS-paper.md` in the release.


33

AMD (Zen 5)


M3 Max



Graviton4


our scan
our walk
FAISS binary flat
FAISS binary HNSW
FAISS HNSW float32
USearch binary HNSW
hnswlib
ScaNN
DiskANN Vamana



10 [4]


10 [3]


10 [2]


10 [4]


10 [3]


10 [2]



Intel (Granite Rapids)


EPYC Milan VM



![](../images/source-p34-1.png)

![](../images/source-p34-2.png)

![](../images/source-p34-3.png)

![](../images/source-p34-4.png)

![](../images/source-p34-5.png)

Figure 6: **Our** **generator** **is** **fastest** **on** **every** **set** **and** **CPU.** Generator comparison, held-out, per CPU: _µ_ s per
query of each generator plus the shared int8 screen and rescoring (each in its own implementation), _C_ = 400, _H_ = 100,
smaller declared effort, one model per set kind. One column per set, ordered by size; the columns are not a scaling
curve. ScaNN and the partition generators keep far less than 99% of exact quality at this effort (Tables 22–26); FAISS
RaBitQ is in the tables only.


Table 22: **Generators** **under** **one** **rescoring** **procedure** **on** **Intel.** Held-out generator comparison: every generator
feeds the same int8 screen and full-vector rescoring at _C_ = 400, _H_ = 100, at its smaller declared effort ( _ef_ = _C_ for
graphs). Cells: _µ_ s per query and, in brackets, retained share of exact quality. One model per set kind (CodeRankEmbed
for code, bge-base-en-v1.5 for BEIR). Empty: the generator does not run on this machine or was not planned there.


Set


GCSN-7k 91 (1.000) 124 (1.000) 255 (1.000) 454 (1.000) 348 (0.996) 949 (1.000) 999 (1.000) 302 (1.000) 225 (0.918) 1046 (1.000) 1074 (1.000)
GCSN-20k 133 (0.998) 168 (0.998) 318 (0.998) 561 (0.998) 442 (0.996) 1207 (1.000) 1220 (1.000) 542 (1.000) 231 (0.798) 586 (1.000) 1477 (1.000)
AdvTest 140 (0.997) 180 (0.997) 330 (0.997) 595 (0.996) 464 (0.990) 1298 (1.000) 1350 (1.000) 577 (1.000) 234 (0.651) 638 (1.000) 1762 (0.999)
FiQA 258 (0.997) 180 (0.999) 469 (0.997) 626 (0.988) 528 (0.997) 1332 (1.000) 1376 (1.000) 1218 (1.000) 260 (0.862) 1437 (1.000) 1615 (1.000)
GCSN-140k 438 (0.998) 257 (0.993) 712 (0.998) 758 (0.988) 690 (0.984) 2386 (0.999) 2258 (0.998) 2731 (1.000) 270 (0.569) 489 (0.234) 3247 (0.998)
Quora 226 (1.000) 1719 (1.000) 923 (1.000) 935 (0.999) 2923 (1.000) 2793 (1.000) 9416 (1.000) 421 (0.902) 669 (0.842) 3139 (1.000)
GCSN-1M 412 (0.996) 3548 (0.998) 1768 (0.987) 1521 (0.990) 4563 (0.998) 4874 (0.999) 37183 (1.000) 560 (0.579) 708 (0.574) 6739 (0.999)


34

Table 23: **Generators** **under** **one** **rescoring** **procedure** **on** **AMD.** Held-out generator comparison: every generator
feeds the same int8 screen and full-vector rescoring at _C_ = 400, _H_ = 100, at its smaller declared effort ( _ef_ = _C_ for
graphs). Cells: _µ_ s per query and, in brackets, retained share of exact quality. One model per set kind (CodeRankEmbed
for code, bge-base-en-v1.5 for BEIR). Empty: the generator does not run on this machine or was not planned there.


Set


GCSN-7k 59 (1.000) 77 (1.000) 214 (1.000) 387 (1.000) 291 (0.996) 645 (1.000) 657 (1.000) 257 (1.000) 185 (0.918) 441 (1.000) 723 (1.000)
GCSN-20k 86 (0.998) 105 (0.998) 259 (0.998) 464 (0.998) 364 (0.996) 1144 (1.000) 1093 (1.000) 418 (1.000) 189 (0.798) 528 (1.000) 1539 (1.000)
AdvTest 91 (0.997) 114 (0.997) 272 (0.997) 492 (0.996) 381 (0.990) 1276 (1.000) 1235 (1.000) 451 (1.000) 193 (0.651) 569 (1.000) 1885 (0.999)
FiQA 160 (0.997) 122 (0.999) 377 (0.997) 529 (0.988) 424 (0.997) 1215 (1.000) 1200 (1.000) 892 (1.000) 231 (0.862) 1037 (1.000) 1594 (1.000)
GCSN-140k 279 (0.998) 167 (0.993) 548 (0.998) 641 (0.988) 610 (0.984) 1631 (0.999) 1540 (0.998) 1814 (1.000) 234 (0.569) 379 (0.234) 2780 (0.998)
Quora 165 (1.000) 1324 (1.000) 1010 (1.000) 885 (0.999) 1798 (1.000) 1712 (1.000) 6048 (1.000) 295 (0.902) 466 (0.842) 2710 (1.000)
GCSN-1M 248 (0.996) 2297 (0.998) 1471 (0.987) 1300 (0.990) 2471 (0.998) 2638 (0.999) 11423 (1.000) 347 (0.579) 516 (0.574) 4966 (0.999)


Table 24: **Generators** **under** **one** **rescoring** **procedure** **on** **Graviton4.** Held-out generator comparison: every
generator feeds the same int8 screen and full-vector rescoring at _C_ = 400, _H_ = 100, at its smaller declared effort
( _ef_ = _C_ for graphs). Cells: _µ_ s per query and, in brackets, retained share of exact quality. One model per set kind
(CodeRankEmbed for code, bge-base-en-v1.5 for BEIR). Empty: the generator does not run on this machine or was

not planned there.


Set


GCSN-7k 129 (1.000) 171 (1.000) 251 (1.000) 572 (1.000) 438 (0.996) 3956 (1.000) 1725 (1.000) 572 (1.000) 341 (0.918) 730 (1.000)
GCSN-20k 158 (0.998) 241 (0.998) 298 (0.998) 676 (0.998) 605 (0.996) 5346 (1.000) 2138 (1.000) 1227 (1.000) 324 (0.798) 598 (1.000)
AdvTest 167 (0.997) 266 (0.997) 308 (0.997) 717 (0.996) 659 (0.990) 5816 (1.000) 2400 (1.000) 1324 (1.000) 320 (0.651) 646 (1.000)
FiQA 248 (0.997) 336 (0.999) 425 (0.997) 892 (0.988) 998 (0.997) 5211 (1.000) 2291 (1.000) 3117 (1.000) 331 (0.862) 1146 (1.000)
GCSN-140k 413 (0.998) 578 (0.993) 617 (0.998) 1079 (0.988) 1468 (0.984) 7674 (0.999) 2948 (0.998) 7149 (1.000) 319 (0.569) 371 (0.234)
Quora 369 (1.000) 1735 (1.000) 1180 (1.000) 1613 (0.999) 7631 (1.000) 3078 (1.000) 25876 (1.000) 377 (0.902) 445 (0.842)
GCSN-1M 674 (0.996) 3151 (0.998) 1418 (0.987) 2089 (0.990) 11496 (0.998) 4741 (0.999) 49422 (1.000) 454 (0.579) 492 (0.574)


Table 25: **Generators** **under** **one** **rescoring** **procedure** **on** **the** **EPYC** **Milan** **VM.** Held-out generator comparison:
every generator feeds the same int8 screen and full-vector rescoring at _C_ = 400, _H_ = 100, at its smaller declared effort
( _ef_ = _C_ for graphs). Cells: _µ_ s per query and, in brackets, retained share of exact quality. One model per set kind
(CodeRankEmbed for code, bge-base-en-v1.5 for BEIR). Empty: the generator does not run on this machine or was

not planned there.


Set


GCSN-7k 81 (1.000) 113 (1.000) 242 (1.000) 493 (1.000) 368 (0.996) 888 (1.000) 861 (1.000) 338 (1.000) 223 (0.918) 485 (1.000) 1010 (1.000)
GCSN-20k 118 (0.998) 152 (0.998) 308 (0.998) 629 (0.998) 515 (0.996) 1795 (1.000) 1401 (1.000) 618 (1.000) 237 (0.798) 547 (1.000) 1917 (1.000)
AdvTest 124 (0.997) 165 (0.997) 325 (0.997) 658 (0.996) 545 (0.990) 1996 (1.000) 1578 (1.000) 665 (1.000) 249 (0.651) 583 (1.000) 2307 (0.999)
FiQA 198 (0.997) 165 (0.999) 453 (0.997) 691 (0.988) 599 (0.997) 1826 (1.000) 1509 (1.000) 1360 (1.000) 277 (0.862) 1123 (1.000) 1884 (1.000)
GCSN-140k 354 (0.998) 246 (0.993) 640 (0.998) 873 (0.988) 898 (0.984) 2659 (0.999) 2006 (0.998) 2862 (1.000) 281 (0.569) 324 (0.234) 3256 (0.998)
Quora 200 (1.000) 1557 (1.000) 1275 (1.000) 1458 (0.999) 2835 (1.000) 2281 (1.000) 9781 (1.000) 327 (0.902) 381 (0.842) 3148 (1.000)


35

Table 26: **Generators** **under** **one** **rescoring** **procedure** **on** **the** **M3** **Max.** Held-out generator comparison: every
generator feeds the same int8 screen and full-vector rescoring at _C_ = 400, _H_ = 100, at its smaller declared effort
( _ef_ = _C_ for graphs). Cells: _µ_ s per query and, in brackets, retained share of exact quality. One model per set kind
(CodeRankEmbed for code, bge-base-en-v1.5 for BEIR). Empty: the generator does not run on this machine or was

not planned there.


Set


GCSN-7k 57 (1.000) 78 (1.000) 190 (1.000) 452 (1.000) 316 (0.996) 832 (1.000) 791 (1.000) 432 (1.000) 241 (0.918)
GCSN-20k 77 (0.998) 104 (0.998) 235 (0.998) 531 (0.998) 397 (0.996) 1705 (1.000) 1258 (1.000) 875 (1.000) 243 (0.798)
AdvTest 80 (0.997) 110 (0.997) 244 (0.997) 544 (0.996) 409 (0.990) 2093 (1.000) 1422 (1.000) 941 (1.000) 241 (0.651)
FiQA 119 (0.997) 105 (0.999) 315 (0.997) 564 (0.988) 422 (0.997) 2152 (1.000) 1449 (1.000) 2071 (1.000) 260 (0.862)
GCSN-140k 203 (0.998) 163 (0.993) 448 (0.998) 657 (0.988) 576 (0.984) 3431 (0.999) 1957 (0.998) 4570 (1.000) 261 (0.569)
Quora 146 (1.000) 972 (1.000) 823 (1.000) 722 (0.999) 3638 (1.000) 2075 (1.000) 16146 (1.000) 314 (0.902)
GCSN-1M 266 (0.996) 1636 (0.998) 1022 (0.987) 1060 (0.990) 5622 (0.998) 3272 (0.999) 30676 (1.000) 382 (0.579)


36

### **F Post-freeze rerun on Quora and GCSN-1M, and the slow rounds**

**Slow** **rounds** **in** **the** **main** **study.** Counting a round as slow when its median exceeds 3 _×_ the fastest round
of the same point, 404 of our 14,902 timed rounds (2.7%) are slow, all on Quora and GCSN-1M, some by a
factor of several hundred; none of the 95,040 library rounds is. The slow rounds cluster on a few machine
instances. Every record of the post-freeze runs counts the major page faults of its timed pass. Our cascade had
43 slow rounds in 852, the libraries 0 in 2516. Every slow round of ours had at least 12,306 major page faults
in its timed pass (median 72,136), against a median of 0 in our other rounds. In the generator comparison the
stage clocks place the extra time of 12 of the 16 slow rounds in the full-vector rescoring (the float16 vector
file) and of the other 4 in the int8 screen (the int8 rows); the generator is never the slow stage. Section 5.4
gives the mechanism.


**The** **main-study** **tail.** The source of the main-study tail (Section 7.4) is not established. The JavaScript
part of our timed call (the native calls take a median of 67% of it) and the page cache are candidates that we
did not test.


**The** **pipeline** **rerun.** On Quora and GCSN-1M we reran our frozen point and the library fastest on dev at
_f_ = 0 _._ 99, with the CPU’s _R_ rounds (Table 27). The geometric mean of the ratio over the 15 cells is 1.72 (ours
faster by point estimate in 13). The native calls of our cascade take 55–94% of its timed query (median 67%);
the rest is JavaScript orchestration and metadata reads. Our shipped default ( _S_ 1 = 400) takes 0.2–2.6 _×_ the
time of our frozen point: more where the frozen point uses a smaller _S_ 1 (below the product floor), less on
GCSN-1M with bge, where the frozen point uses _S_ 1 = 2000 or 3000 and the default retains only 0.9712 of
exact quality, below _f_ = 0 _._ 99.


37

Table 27: **The** **large-set** **pattern** **holds** **in** **a** **rerun** **with** **page-fault** **counts.** Post-freeze pipeline comparison,
held-out, _f_ = 0 _._ 99, Quora and GCSN-1M: library / our latency of the rerun (median over rounds, 95% bootstrap
interval), our slow rounds, the native share of our time, and our shipped default ( _S_ 1 = 400) as time relative to our
frozen point / retained share.


CPU Set Model Library Ratio Slow Native Default


AMD GCSN-1M bge FAISS HNSW-SQ8 2.17 0 0.92 0.35 / 0.9712

[2.09, 2.25]

AMD GCSN-1M jina FAISS HNSW-SQ8 2.47 1 0.66 1.52 / 0.9989

[2.40, 2.51]

AMD Quora CRE USearch binary HNSW 2.79 2 0.59 2.55 / 0.9996

[0.05, 2.82]

AMD Quora bge FAISS RaBitQ-HNSW 1.22 3 0.55 2.42 / 0.9999

[0.04, 1.25]

AMD Quora jina FAISS binary HNSW 3.13 3 0.61 1.90 / 0.9987

[0.04, 3.23]

Graviton4 GCSN-1M bge FAISS HNSW float32 1.90 0 0.92 0.35 / 0.9712

[1.89, 1.91]

Graviton4 GCSN-1M jina USearch binary HNSW 2.12 0 0.74 1.62 / 0.9989

[1.56, 2.51]

Graviton4 Quora CRE FAISS binary HNSW 1.56 2 0.66 2.65 / 0.9996

[0.02, 2.06]

Graviton4 Quora bge FAISS binary HNSW **0.74** 1 0.62 2.28 / 0.9999

[0.01, 0.86]

Graviton4 Quora jina FAISS binary HNSW 1.92 0 0.67 1.84 / 0.9987

[1.55, 2.41]

Intel GCSN-1M bge FAISS HNSW float32 2.23 0 0.94 0.24 / 0.9712

[1.85, 2.99]

Intel GCSN-1M jina USearch binary HNSW 1.32 1 0.67 1.43 / 0.9989

[0.03, 2.35]

Intel Quora CRE USearch binary HNSW 1.70 0 0.61 2.42 / 0.9996

[1.63, 1.81]

Intel Quora bge SVS Vamana LeanVec **0.59** 0 0.59 2.24 / 0.9999

[0.58, 0.61]

Intel Quora jina FAISS binary HNSW 2.31 0 0.63 1.76 / 0.9987

[2.17, 2.65]

### **G Code ablation**


Table 28 gives the post hoc code ablation of Section 6.3 at every budget.


38

Table 28: **768-bit** **codes** **meet** **99%** **at** **smaller** **budgets** **in** **more** **cells.** Post hoc code ablation, held-out, exact
Hamming scan then float32 rescoring of all _C_ candidates: cells (of 21 set–model pairs) that meet _f_ = 0 _._ 99 by the
bound, and in brackets the lowest retained share over the cells. Quality only; not timed.


_C_ sign, first 512 (ours) sign, all 768 rotation, first 512 rotation, all 768


100 9 (0.932) 16 (0.981) 10 (0.945) 15 (0.980)
200 13 (0.970) 17 (0.988) 11 (0.967) 16 (0.980)
400 16 (0.982) 20 (0.996) 16 (0.982) 20 (0.994)

### **H Float16 refine, Hamming ties, recall at document level and the** **self-match check**


**Float16** **refine** **for** **the** **libraries.** The refining dev-fastest libraries of the replication (FAISS HNSW-SQ8
on AMD, FAISS binary HNSW on Graviton4) ran their frozen points with the float16 rows instead of the
float32 originals in the refine step (3 cases, held-out, post hoc). Their time changed by a factor of 1.00–1.03
and their retained share by at most 0.0002. In these cases the refine representation does not account for the
pipeline results.


**Hamming** **ties** **(dev** **only).** Sign codes produce many equal Hamming distances. On GCSN-7k dev with
CodeRankEmbed, the run of tied candidates crosses the stage-1 cut at _C_ = 400 on 97.8% of queries. Changing
the order inside tie runs changes the retained candidate set on about 28% of queries, the top-10 documents on
about 1.6%, and MRR@10 by at most 0.0001 over 5 random tie orders. This analysis ran on dev before the
freeze, with vectors from an earlier embedding run of the same model.


**Recall** **at** **document** **level.** On the code sets several vectors map to one document, so vector-level recall
could understate how well the top-10 documents agree. Document-level recall@10 (the top-10 documents
against the exact top-10 documents) gives the same picture as vector-level recall: 9 of 22 distinct points of
ours fall below 0.9, the lowest at 0.78. The vector-to-document mapping therefore does not account for the
gap between recall and retrieval quality. A second candidate, that a near neighbour that is not relevant can
be replaced by another without changing MRR@10 or nDCG@10, was not measured. Kuffo et al. [21] find
that queries with few relevant documents among their nearest neighbours are common in embedding sets,
which makes this candidate plausible. The cause of the gap is not established.


**The** **self-match** **check.** The replication plan applies the self-match rule of Quora to any query id that is
also a corpus id. MS MARCO query and passage ids share one number range, so for 814 of the 6,980 queries
the rule removed the passage whose id equals the query id, for every system and for exact search. None of
these passages is relevant to its query, but the rule was meant for Quora and has no purpose here. A post hoc
check with the rule off changes no top-10 list of any frozen point (0 of the held-out lists), no exact-search
quality, no dev selection or library, and no test result.

### **I Memory and cold start**


**Method.** Every timed job records the resident set size after loading and after the timed pass (on Linux from
`/proc`, on macOS from the task’s physical footprint as well). A separate _cold_ job per frozen point starts a new

process after the page cache is dropped ( `drop_caches` on Linux, `purge` on macOS) and measures index load
time and the first query. Memory is resident memory after the timed pass: on Linux `Rss` (anonymous and
file-backed pages, so memory-mapped index files count when touched). Libraries that refine with the float32
originals hold them in the harness ( _n ×_ 768 _×_ 4 bytes), as their library would. We do not report memory on
the M3 Max: the library harness reads the float32 originals through temporary buffers, and macOS keeps
those freed pages in the process footprint, which inflates the library numbers there. The same read path
makes the cold start of the refining libraries include a buffered copy of the originals, which a production server
could avoid by mapping them; we report cold start as measured and treat it as indicative.


**Memory** **at** **1M** **vectors.** Table 29 shows memory and cold start at 1M vectors on the Linux machines
(Quora and GCSN-140k in Tables 30 and 31). Our cascade holds the graph, the codes, the int8 rows and

the float16 vectors, memory-mapped from its index files, plus the Node.js runtime: 3.8 GiB on Intel (3.8 on
AMD, 3.8 on Graviton4), more than 15 of the 16 library points on Intel (exact search not counted). Resident
memory also holds harness data (vector keys, id maps, queries and output buffers), different for each harness.


39

Table 29: **Memory** **and** **cold** **start,** **GCSN-1M,** **CodeRankEmbed.** _f_ = 0 _._ 99, pipeline comparison: held-out
latency, retained share, resident memory after the timed pass, and cold start (index load plus the first query after the
page cache is dropped).


CPU System _µ_ s Retained RSS MB Cold ms


Intel ours 432 0.9957 3930 3518
Intel SVS Vamana LVQ 1628 0.9974 1403 5971
Intel FAISS RaBitQ-HNSW 1659 0.9942 3598 21641
Intel SVS Vamana LeanVec 2143 0.9937 1168 4961
Intel FAISS HNSW float32 2282 0.9965 3479 11842
Intel FAISS binary HNSW 2366 0.9946 3559 21514
Intel hnswlib 2467 0.9957 3328 9961
Intel USearch binary HNSW 2553 0.9959 3652 21373
Intel DiskANN Vamana 3221 0.9974 3425 14362
Intel FAISS binary flat 3377 0.9942 3064 19696
Intel USearch int8 3633 0.9936 1131 4114
Intel FAISS HNSW-SQ8 3764 0.9974 4234 23801
Intel USearch float16 4692 0.9945 1867 7297
Intel FAISS IVF-PQ fast scan 4944 0.9940 3088 19813
Intel FAISS RaBitQ-IVF 18992 0.9938 3082 19835
Intel ScaNN 21827 0.9926 3221 13376
Intel FAISS RaBitQ flat 33153 0.9965 3103 19814
Intel FAISS exact 203884 1.0000 2971 10186


AMD ours 268 0.9957 3929 3120
AMD FAISS HNSW-SQ8 927 0.9974 4234 19136
AMD FAISS HNSW float32 1141 0.9965 3479 10692
AMD hnswlib 1195 0.9990 3573 10217
AMD FAISS RaBitQ-HNSW 1304 0.9942 3598 17170
AMD FAISS binary flat 1941 0.9942 3064 15438
AMD FAISS binary HNSW 1963 0.9946 3559 17040
AMD USearch int8 2246 0.9936 1131 3936
AMD USearch binary HNSW 2300 0.9959 3652 17104
AMD DiskANN Vamana 2392 0.9974 3425 13847
AMD FAISS IVF-PQ fast scan 2700 0.9940 3088 15587
AMD USearch float16 3269 0.9945 1867 7011
AMD ScaNN 6102 0.9926 3224 11808
AMD FAISS RaBitQ-IVF 6265 0.9938 3082 15607
AMD FAISS RaBitQ flat 10878 1.0001 3102 15572
AMD FAISS exact 74676 1.0000 2971 9180


Graviton4 ours 750 0.9957 3905 3398
Graviton4 FAISS binary HNSW 1978 0.9946 3558 17818
Graviton4 FAISS HNSW float32 2224 0.9965 3478 10750
Graviton4 FAISS RaBitQ-HNSW 2359 0.9942 3597 17867
Graviton4 FAISS binary flat 2900 0.9942 3063 16160
Graviton4 FAISS HNSW-SQ8 3206 0.9974 4233 19835
Graviton4 USearch int8 3383 0.9936 1129 3976
Graviton4 USearch binary HNSW 4348 0.9959 3650 17895
Graviton4 FAISS IVF-PQ fast scan 4789 0.9940 3087 16244
Graviton4 USearch float16 4952 0.9945 1865 7072
Graviton4 hnswlib 6522 0.9957 3334 9706
Graviton4 ScaNN 6919 0.9926 3215 12396
Graviton4 FAISS RaBitQ-IVF 26548 0.9938 3081 16309
Graviton4 FAISS RaBitQ flat 47775 0.9965 3102 16308
Graviton4 FAISS exact 117849 1.0000 2970 9249


The index files account for about 2.6 GiB of our resident memory. The rest (about 1.3 GiB) is not attributed;
it includes the Node.js runtime and heap. The smallest is USearch int8 at 1.1 GiB; the libraries that refine
with float32 originals use 3.0–3.6 GiB, and FAISS HNSW-SQ8 4.1 GiB.


**Cold** **start.** Our cold start (load plus first query after the page cache is dropped) is 3.5 s on Intel against
4.1–23.8 s for the libraries. The two measure different work: our index maps its int8 rows and float16 vectors
lazily, so most of its reads fall on later queries, while the libraries read and normalise their float32 originals
before the first query. We report the numbers but draw no conclusion from them.


40

Table 30: **Memory** **and** **cold** **start,** **Quora,** **bge-base-en-v1.5.** _f_ = 0 _._ 99, pipeline comparison: held-out latency,
retained share, resident memory after the timed pass, and cold start (index load plus the first query after the page
cache is dropped).


CPU System _µ_ s Retained RSS MB Cold ms


Intel SVS Vamana LeanVec 58 0.9938 641 2593
Intel FAISS RaBitQ-HNSW 83 0.9919 1786 10743
Intel SVS Vamana LVQ 86 0.9964 762 3118
Intel FAISS binary HNSW 97 0.9944 1766 10648
Intel ours 98 0.9983 1998 1407
Intel USearch binary HNSW 107 0.9950 1733 10457
Intel FAISS HNSW float32 172 0.9948 1645 5480
Intel USearch int8 176 0.9911 742 2555
Intel hnswlib 182 0.9942 1694 5005
Intel FAISS IVF-PQ fast scan 228 0.9973 1638 10256
Intel USearch float16 237 0.9937 1125 4197
Intel FAISS HNSW-SQ8 252 0.9932 2053 11618
Intel DiskANN Vamana 291 0.9938 1694 6933
Intel FAISS RaBitQ-IVF 578 0.9972 1630 10235
Intel ScaNN 603 0.9965 1820 8513
Intel FAISS binary flat 1264 0.9976 1604 10132
Intel FAISS RaBitQ flat 8912 0.9995 1655 10254
Intel FAISS exact 102083 1.0000 1572 5309


AMD ours 67 0.9983 2004 1286
AMD FAISS RaBitQ-HNSW 83 0.9896 1913 10337
AMD FAISS HNSW-SQ8 88 0.9921 2117 10962
AMD USearch binary HNSW 94 0.9929 1733 9434
AMD FAISS HNSW float32 95 0.9921 1709 5294
AMD FAISS binary HNSW 98 0.9944 1765 9607
AMD hnswlib 104 0.9942 1694 5022
AMD USearch int8 151 0.9911 742 2714
AMD FAISS IVF-PQ fast scan 163 0.9973 1638 9513
AMD ScaNN 215 0.9965 1820 7603
AMD USearch float16 219 0.9937 1125 4535
AMD DiskANN Vamana 235 0.9938 1693 7809
AMD FAISS RaBitQ-IVF 333 0.9969 1637 9409
AMD FAISS binary flat 878 0.9976 1604 9419
AMD FAISS RaBitQ flat 5616 1.0000 1655 9481
AMD FAISS exact 38241 1.0000 1572 4915


Graviton4 FAISS binary HNSW 116 0.9944 1764 8946
Graviton4 ours 154 0.9983 1995 1483
Graviton4 FAISS RaBitQ-HNSW 178 0.9896 1912 9408
Graviton4 USearch binary HNSW 181 0.9929 1731 8752
Graviton4 FAISS HNSW float32 200 0.9949 1643 5031
Graviton4 USearch int8 230 0.9911 740 2478
Graviton4 FAISS HNSW-SQ8 290 0.9932 2052 9838
Graviton4 ScaNN 324 0.9965 1818 7880
Graviton4 FAISS IVF-PQ fast scan 334 0.9973 1637 8583
Graviton4 USearch float16 366 0.9937 1123 4107
Graviton4 hnswlib 561 0.9942 1698 4899
Graviton4 FAISS RaBitQ-IVF 1221 0.9969 1636 8594
Graviton4 FAISS binary flat 1424 0.9976 1602 8491
Graviton4 FAISS RaBitQ flat 24875 0.9995 1654 8616
Graviton4 FAISS exact 62311 1.0000 1571 4849


EPYC Milan VM ours 91 0.9983 1724 821
EPYC Milan VM FAISS HNSW-SQ8 129 0.9921 2117 5255
EPYC Milan VM FAISS HNSW float32 132 0.9921 1709 1057
EPYC Milan VM FAISS binary HNSW 132 0.9944 1765 5043
EPYC Milan VM FAISS RaBitQ-HNSW 135 0.9896 1914 5163
EPYC Milan VM USearch binary HNSW 164 0.9929 1733 5114
EPYC Milan VM hnswlib 184 0.9942 1694 1266
EPYC Milan VM FAISS IVF-PQ fast scan 198 0.9973 1639 4990
EPYC Milan VM USearch int8 234 0.9911 741 700
EPYC Milan VM ScaNN 268 0.9965 1821 2889
EPYC Milan VM DiskANN Vamana 276 0.9938 1694 1766
EPYC Milan VM USearch float16 314 0.9937 1124 1142
EPYC Milan VM FAISS RaBitQ-IVF 470 0.9969 1637 4965
EPYC Milan VM FAISS binary flat 1157 0.9976 1604 4931
EPYC Milan VM FAISS RaBitQ flat 9364 1.0000 1656 5019
EPYC Milan VM FAISS exact 41579 1.0000 1572 899


41

Table 31: **Memory** **and** **cold** **start,** **GCSN-140k,** **CodeRankEmbed.** _f_ = 0 _._ 99, pipeline comparison: held-out
latency, retained share, resident memory after the timed pass, and cold start (index load plus the first query after the
page cache is dropped).


CPU System _µ_ s Retained RSS MB Cold ms


Intel FAISS binary flat 433 0.9944 471 2784
Intel ours 473 0.9946 554 335
Intel FAISS RaBitQ-HNSW 602 0.9931 541 3045
Intel FAISS IVF-PQ fast scan 839 0.9998 472 2827
Intel FAISS binary HNSW 872 0.9918 506 2987
Intel USearch binary HNSW 940 0.9893 557 3133
Intel FAISS HNSW-SQ8 1176 0.9943 610 3179
Intel USearch int8 1227 0.9917 181 620
Intel FAISS HNSW float32 1304 0.9937 477 1421
Intel hnswlib 1482 0.9980 491 1281
Intel SVS Vamana LeanVec 2303 0.9927 200 797
Intel USearch float16 2407 0.9935 267 1047
Intel FAISS RaBitQ flat 2457 0.9988 471 2813
Intel FAISS RaBitQ-IVF 2854 1.0000 472 2828
Intel SVS Vamana LVQ 3469 0.9941 232 936
Intel DiskANN Vamana 3562 0.9955 500 2044
Intel ScaNN 6234 1.0000 508 1862
Intel FAISS exact 26035 1.0000 440 1282


AMD ours 280 0.9946 556 287
AMD FAISS binary flat 295 0.9944 471 2241
AMD FAISS IVF-PQ fast scan 401 0.9998 473 2304
AMD FAISS RaBitQ-HNSW 446 0.9931 541 2517
AMD FAISS binary HNSW 703 0.9918 506 2368
AMD USearch binary HNSW 709 0.9893 557 2604
AMD FAISS HNSW-SQ8 715 0.9943 610 2651
AMD FAISS HNSW float32 867 0.9937 477 1226
AMD hnswlib 962 0.9980 491 1144
AMD USearch int8 1269 0.9917 181 550
AMD FAISS RaBitQ flat 1534 0.9988 471 2308
AMD FAISS RaBitQ-IVF 1748 1.0000 472 2279
AMD ScaNN 1850 1.0000 508 1600
AMD USearch float16 2398 0.9935 267 977
AMD DiskANN Vamana 3060 0.9955 500 1911
AMD FAISS exact 10845 1.0000 440 1175


Graviton4 FAISS binary flat 396 0.9944 470 2283
Graviton4 ours 454 0.9952 549 347
Graviton4 FAISS binary HNSW 1396 0.9918 505 2412
Graviton4 FAISS RaBitQ-HNSW 1555 0.9931 539 2535
Graviton4 FAISS IVF-PQ fast scan 1571 0.9998 471 2316
Graviton4 FAISS HNSW float32 1839 0.9937 475 1418
Graviton4 USearch int8 1929 0.9917 180 561
Graviton4 ScaNN 2190 1.0000 506 1824
Graviton4 USearch binary HNSW 2310 0.9893 555 2595
Graviton4 FAISS HNSW-SQ8 2546 0.9943 608 2709
Graviton4 USearch float16 4446 0.9935 265 976
Graviton4 hnswlib 5145 0.9980 491 1372
Graviton4 FAISS RaBitQ flat 6700 0.9988 470 2305
Graviton4 FAISS RaBitQ-IVF 8534 1.0000 470 2318
Graviton4 FAISS exact 17456 1.0000 438 1310


EPYC Milan VM ours 360 0.9946 505 178
EPYC Milan VM FAISS binary flat 368 0.9944 471 1322
EPYC Milan VM FAISS IVF-PQ fast scan 664 0.9998 472 1312
EPYC Milan VM FAISS RaBitQ-HNSW 666 0.9931 541 1360
EPYC Milan VM FAISS binary HNSW 1044 0.9918 506 1336
EPYC Milan VM FAISS HNSW-SQ8 1052 0.9943 610 1399
EPYC Milan VM FAISS HNSW float32 1151 0.9937 477 310
EPYC Milan VM USearch binary HNSW 1249 0.9893 557 1415
EPYC Milan VM hnswlib 1651 0.9980 491 382
EPYC Milan VM USearch int8 1930 0.9917 181 172
EPYC Milan VM ScaNN 2298 1.0000 509 582
EPYC Milan VM FAISS RaBitQ flat 2522 0.9988 471 1327
EPYC Milan VM FAISS RaBitQ-IVF 2861 1.0000 472 1340
EPYC Milan VM USearch float16 3376 0.9935 267 291
EPYC Milan VM DiskANN Vamana 3542 0.9955 500 520
EPYC Milan VM FAISS exact 11349 1.0000 440 290


42

### **J Tuning budget and build cost**

**Tuning budget.** The dev selection gave each system its own declared grid (Table 32): up to 84 configurations
per set and model for the graph families with refine, and 11 for our cascade. Our production defaults were
tuned earlier on the GCSN-7k dev queries, outside this study.


**Build** **cost.** Table 33 lists build cost at 1M vectors. Our build took 20,303 s (5.6 hours) of wall time on one
thread with a peak of 15.7 GB, the longest wall time of any build (the longest library build took 6,844 s on 16
threads). In core-seconds, eight library families exceed our build at their largest configuration. The peak of
6 GB shared by most library builds is the harness’s input buffer, not the index. Build cost comes from the
builds that produced the timed indexes, which ran concurrently under a memory-admission scheduler, so the
wall times are indicative only.


43

Table 32: **The** **dev** **grids** **differ** **in** **size** **per** **family.** Tuning budget: distinct pipeline-comparison configurations per
set and model in the dev sweep (including the widened IVF and ScaNN grids), per AWS CPU. Empty: the system
does not run on that CPU.


System Intel AMD Graviton4


FAISS binary HNSW 84 84 84
FAISS HNSW-SQ8 84 84 84
FAISS RaBitQ-HNSW 84 84 84
USearch binary HNSW 84 84 84
FAISS IVF-PQ fast scan 42 42 42
FAISS RaBitQ-IVF 42 42 42
DiskANN Vamana 37 37
FAISS HNSW float32 37 37 37
hnswlib 37 37 37
USearch float16 37 37 37
USearch int8 37 37 37
ScaNN 22 22 22
SVS Vamana LeanVec 12
SVS Vamana LVQ 12
ours 11 11 11
FAISS binary flat 5 5 5
FAISS RaBitQ flat 5 5 5
FAISS exact 1 1 1


Table 33: **Our** **single-threaded** **build** **takes** **the** **longest** **wall** **time.** Build cost at 1M vectors (GCSN-1M,
CodeRankEmbed), one row per family: the range over its build grid. Size is the index file only. The refining libraries
also need the float32 originals at serving time (3.09 GB at 1M), while our 2.77 GB includes our float16 vector file.
Builds ran under a memory-admission scheduler, several at a time, so wall times are indicative. Core-seconds = wall
time _×_ threads (an upper bound for the concurrent library builds).


Family Builds Wall s Threads Core-s Size GB Peak RSS GB


FAISS binary flat 1 0 16 3 0.06 6.0
FAISS RaBitQ flat 1 4 16 65 0.10 6.0
FAISS exact 1 10 16 165 3.09 6.0
FAISS RaBitQ-IVF 2 61–205 16 975–3278 0.12 6.0
ScaNN 4 80–182 16 1286–2914 3.48–3.88 11.7
SVS Vamana LeanVec 2 147–230 16 2349–3685 1.05–1.18 7.6
DiskANN Vamana 6 151–1990 16 2418–31839 3.22–3.47 6.7
FAISS binary HNSW 6 154–1260 16 2464–20152 0.21–0.59 6.0
hnswlib 6 165–4227 16 2643–67624 3.24–3.62 6.7
FAISS HNSW float32 6 182–4882 16 2917–78120 3.23–3.62 6.6
USearch binary HNSW 6 205–1235 16 3283–19755 0.21–0.60 6.0
FAISS RaBitQ-HNSW 6 221–1464 16 3539–23419 0.25–0.64 6.0
FAISS IVF-PQ fast scan 2 350–503 16 5594–8043 0.11–0.12 6.0
USearch int8 6 659–6844 16 10551–109506 0.92–1.31 6.0
FAISS HNSW-SQ8 6 724–5936 16 11583–94976 0.92–1.30 6.0
USearch float16 6 918–4873 16 14696–77975 1.69–2.08 6.0
SVS Vamana LVQ 2 924–1468 16 14785–23481 1.30–1.43 6.0
ours 1 20303 1 20303 2.77 15.7

### **K Common kernels and the mechanism check per set**


Table 34 gives the post hoc generator comparison with common SIMD kernels of Section 6.3, and Table 35
the per-set times of the mechanism check of Section 6.2. A `perf` `record` profile of FAISS binary HNSW on
MS MARCO dev puts 35–52% of its time in its per-candidate Hamming distance call, 17–23% in the search
loop and 16–17% in its heaps (three AWS CPUs).


44

Table 34: **With** **common** **SIMD** **kernels,** **the** **libraries’** **pipelines** **still** **take** **longer.** Post hoc generator
comparison, held-out, _C_ = 400, common SIMD kernels in the shared stages: _µ_ s per query (median over 5 rounds; in
brackets generator + shared stages) with the int8 screen ( _H_ = 100) and without it (“bypass”), for our walk and the
fastest library generator that keeps 99% of exact quality. Ratio: library / ours with the screen. Retained: share of
exact nDCG@10, ours ; library.


CPU Set Ours Ours, bypass Library Library Library, bypass Ratio Retained


Intel CQADupStack 292 (171 + 107) 431 USearch binary HNSW 876 (776 + 91) 761 3.0 0.9956 ; 0.9949
Intel MS MARCO 305 (186 + 107) 472 USearch binary HNSW 1237 (1134 + 94) 1351 4.1 0.9981 ; 0.9957
AMD CQADupStack 183 (107 + 69) 258 USearch binary HNSW 783 (683 + 95) 859 4.3 0.9956 ; 0.9949
AMD MS MARCO 199 (135 + 59) 283 USearch binary HNSW 987 (925 + 57) 1142 5.0 0.9981 ; 0.9957
Graviton4 CQADupStack 413 (290 + 109) 531 FAISS binary HNSW 1276 (1190 + 81) 1358 3.1 0.9956 ; 0.9968
Graviton4 MS MARCO 476 (356 + 109) 598 FAISS binary HNSW 1547 (1459 + 81) 1634 3.3 0.9981 ; 0.9974


Table 35: **Heaps** **slow** **our** **walk;** **FAISS** **stays** **slower** **with** **heaps** **too.** Post hoc mechanism check on the M3
Max, held-out, _C_ = 400, _H_ = 100: generator time, _µ_ s per query (median over 5 rounds). Our walk at _ef_ = 400, fixed
(no adaptive rule, early stop or huge pages) or adaptive, with bucket queues or binary heaps; FAISS binary HNSW at

_M_ = 64, efC 800, _ef_ = 400. Scan: ours, and FAISS binary flat with its default heap or counting top- _k_ .


Our walk FAISS FAISS flat
Set fixed, bucket fixed, heap adapt., bucket adapt., heap HNSW Our scan heap counting


GCSN-7k 72 95 39 61 309 20 68 26
GCSN-20k 92 119 59 84 384 34 97 49
AdvTest 95 125 65 93 410 36 103 53
FiQA 108 134 58 84 412 71 162 110
GCSN-140k 163 194 105 136 516 152 273 233
Quora 172 194 85 104 740
GCSN-1M 278 307 175 205 1142


45

