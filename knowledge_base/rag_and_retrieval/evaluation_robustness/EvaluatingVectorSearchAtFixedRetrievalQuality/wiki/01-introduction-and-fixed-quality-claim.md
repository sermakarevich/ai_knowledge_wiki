> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Introduction and the Fixed-Quality Claim

**In one sentence:** Because a recall target can both reject configurations that preserve final retrieval quality and accept configurations that miss it, vector indexes should be compared at the fastest configuration that retains 99% of exact-search MRR@10 or nDCG@10 — selected on development queries by a bootstrap lower bound, frozen before held-out queries run, and tested on fresh data.

## Key points
- A deployed system rescores candidates and maps vectors to documents, so users see the retrieval quality of the final ranking (MRR@10 or nDCG@10), not recall against exact neighbours.
- At *k* = 10, every recall gate between 0.1 and 0.9 can reject a configuration that meets a quality target and accept one that misses it (Proposition 2).
- On exploratory code-search sets, 9 of 22 distinct operating points of the sweet-ANN cascade had recall@10 between 0.78 and 0.9 yet kept 99% of exact-search retrieval quality; a recall gate at 0.9 would reject all of them.
- On two fresh sets the gap was smaller, but a gate at 0.9 still admitted 32 and 60 configurations that miss the quality target, while a gate at 0.95 rejected 31 and 26 configurations that meet it.
- The protocol fixes *f* = 0.99: each system runs at the fastest configuration of its declared grid that keeps 99% of exact-search MRR@10 or nDCG@10, chosen on dev queries with a cluster-bootstrap bound and frozen with file hashes before any held-out query runs; this guarantees nothing for new queries.
- sweet-ANN, from the open-source sweet-search engine, uses a 512-bit sign code of each vector — an exact scan up to 150,000 vectors and an HNSW graph above that — followed by an int8 screen and float16 rescoring, and was compared with six libraries (FAISS, USearch, hnswlib, ScaNN, DiskANN and Intel SVS) on five x86 and ARM CPUs, one query at a time on one core.
- In a pre-registered replication on two fresh sets of 0.5M and 1M vectors, with one embedding model and three cloud CPUs, sweet-ANN was faster than the dev-fastest library in all six latency tests under the declared page-fault rule (1.45–2.83×), and also with the index preloaded (post hoc); faster and non-inferior together held in three of six tests, all on MS MARCO, while on CQADupStack neither sweet-ANN nor the selected libraries kept 99% by the held-out bound.
- The advantage is size-dependent: in the exploratory main study the cascade was faster on large sets and slower than an exact binary scan in FAISS on the small code sets of 7k to 22k vectors, and a post hoc analysis found FAISS and USearch binary HNSW took 1.6–4.7× as long as sweet-ANN's binary walk even though, on MS MARCO, sweet-ANN computes slightly more distances than FAISS.

---
## Abstract: the fixed-quality protocol

> "Approximate nearest-neighbour indexes are usually compared at a recall target, although applications see the retrieval quality of the final ranking; on code search, recall misjudged that quality in both directions (exploratory)."

The authors therefore hold each system to its fastest configuration that keeps 99% of exact-search MRR@10 or nDCG@10 "on development queries by a bootstrap lower bound, frozen before any held-out query runs; this selects configurations and guarantees nothing for new queries."

| Element | As stated in the chunk |
|---|---|
| Quality target | *f* = 0.99 of exact-search MRR@10 or nDCG@10 |
| Selection data | Development queries, cluster-bootstrap lower bound |
| Freeze | Before any held-out query runs, with file hashes |
| System under test | sweet-ANN (binary cascade of sweet-search [35]) |
| Comparators | FAISS, USearch, hnswlib, ScaNN, DiskANN, Intel SVS (six libraries) |
| Hardware | Five x86 and ARM CPUs, one query at a time on one core |
| Replication | Two fresh sets of 0.5M and 1M vectors, one embedding model, three cloud CPUs |
| Replication speed result | Faster in all six latency tests, 1.45–2.83× under the declared page-fault rule; also faster in all six with the index preloaded (post hoc) |
| Replication quality result | Faster *and* non-inferior together in three of six tests, all on MS MARCO; on CQADupStack neither system kept 99% by the held-out bound |
| Availability | "The harness, frozen configurations and records are released." |

## 1 Introduction: why recall gates misjudge quality

Dense retrieval for code search and question answering "often runs on one CPU core, next to the application, over a corpus of thousands to about a million vectors." At this size an exact scan, a quantised flat scan, a graph, or a partition index are all practical, and ANN-Benchmarks [2] rank designs by recall against the exact neighbours. But:

> "Recent work argues that neighbour recall can mislead about that quality [5, 7, 21]."

> "We find that a recall target misjudges retrieval quality in both directions (Figure 1), and we show that at *k* = 10 every recall gate between 0.1 and 0.9 can reject a configuration that meets a quality target and accept one that misses it (Proposition 2)."

### The research question

> *at a fixed fraction of the retrieval quality of exact search, which index answers a single query fastest on a CPU, and how does the answer change with corpus size and CPU?*

The system under test is sweet-ANN: "a 512-bit sign code of each vector, an exact scan of the codes up to 150,000 vectors and an HNSW graph on them above that, an int8 screen and float16 rescoring." The method is not new (Section 2); the question is how fast a careful implementation is against the main CPU libraries when all are held to the same retrieval quality. Because the tool is the authors' own, they treat the study as a test of their own design and fix its rules in advance.

### Position relative to prior benchmarks

| Study | What it does, per the chunk | What it does not do |
|---|---|---|
| ANN-Benchmarks [2], Big-ANN [33] | Select operating points at a recall target | Do not pre-register them |
| Iceberg [5] | Follows the loss through the whole pipeline | — |
| Lin [25] | Measures retrieval quality inside Lucene | — |
| VecDBLens [50] | Reports throughput among configurations keeping at least 99% of exact-search quality measured with relevance labels | — |

The claimed novelty is therefore narrow and explicit: "a quality-retention ratio is not new in itself," but "none of these studies selects the operating point on dev queries with a confidence bound, freezes it, and tests the comparison on fresh data."

### Figure 1 numbers (recall vs. retained quality)

| Panel | Contents | Counts |
|---|---|---|
| (a) Main study, frozen points, held-out (exploratory) | Recall@10 of retained vectors against retained share of exact retrieval quality; gate at 0.9, quality target at 0.99; filled = sweet-ANN, open = dev-fastest libraries; circles = code sets, triangles = BEIR sets | 58 distinct frozen points at *f* = 0.99 |
| (b) Replication sets, every dev configuration (post hoc) | All configurations marked by meeting the target by the bound; lighter dotted line is a gate at 0.95 | 480 configurations; 64 lie outside the axes, all missing the target |

Figure 1 caption verbatim: "**Recall misjudges retrieval quality in both directions.** Recall@10 of the retained vectors against the retained share of exact retrieval quality, with a recall gate at 0.9 and the quality target at 0.99. Shaded: the gate rejects configurations that meet the target (top left) or passes configurations that miss it (bottom right)."

| Gate | False rejects (meet quality, rejected) | False accepts (miss quality, admitted) |
|---|---|---|
| 0.9, exploratory code sets | All 9 of 22 sweet-ANN cascade points with recall@10 between 0.78 and 0.9 that keep 99% | — |
| 0.9, fresh set 1 / fresh set 2 | — | 32 and 60 configurations |
| 0.95, fresh set 1 / fresh set 2 | 31 and 26 configurations | — |

### Findings previewed in the introduction

| Study | Status | Headline result |
|---|---|---|
| Main study, seven sets of 7k to 1M vectors | Exploratory | Suggested the cascade is faster on the large sets; slower than an exact binary scan in FAISS on small code sets of 7k to 22k vectors (Section 7.4) |
| Pre-registered replication, fresh 0.5M and 1M sets, one embedding model, three cloud CPUs | Confirmatory | Faster than the dev-fastest library in all six tests (1.45–2.83×, Section 5); faster again in all six with the index preloaded into memory (post hoc rerun removing the page-fault rule one pre-registered pass needed); quality non-inferiority established on MS MARCO, not on CQADupStack |
| Binary HNSW comparison, 7k to 1M vectors, same codes and graph-construction parameters | Post hoc | FAISS and USearch binary HNSW took 1.6–4.7× as long as the sweet-ANN binary walk, which on MS MARCO computes slightly more distances than FAISS (Section 6) |

Status caveats stated in the chunk: "The replication is confirmatory, the main study is exploratory, and the mechanism checks are post hoc," and the code-set results are exploratory also because production defaults were tuned earlier on the same code queries.

### Contributions

- A protocol and harness that compare vector indexes at a fixed share of exact retrieval quality, selected on dev queries with a confidence bound, frozen, and tested on fresh data (Sections 3 and 8.3).
- Evidence that a recall target misjudges retrieval quality in both directions (Section 4).
- A confirmatory speed result on 0.5M to 1M vectors (Section 5) and, separately, an equal-settings comparison of binary HNSW walks (Section 6).

### Stance

> "Our stance is that vector indexes should be compared at a fixed share of exact retrieval quality, chosen on dev data and tested on fresh data, not at a recall target. Implementations should be compared at equal distance counts before a speed difference is credited to the algorithm."

**Covers:** Title, Abstract, and Section 1 Introduction (including the Figure 1 caption and the contributions list) of "Evaluating Vector Search at Fixed Retrieval Quality: A Cross-Architecture CPU Benchmark of ANN Libraries" by Marko Sladojević and Marko Arsenović.
