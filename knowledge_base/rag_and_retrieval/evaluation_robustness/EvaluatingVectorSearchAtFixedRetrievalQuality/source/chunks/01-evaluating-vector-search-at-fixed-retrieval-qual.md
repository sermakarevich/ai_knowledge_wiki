# Evaluating Vector Search at Fixed Retrieval Quality: A Cross-Architecture CPU Benchmark of ANN Libraries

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
