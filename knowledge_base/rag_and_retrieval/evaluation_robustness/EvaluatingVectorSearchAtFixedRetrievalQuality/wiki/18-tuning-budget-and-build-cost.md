> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# J Tuning budget and build cost

**In one sentence:** The dev sweep gave each system its own declared grid — up to 84 configurations per set and model for the graph families with refine versus 11 for the authors' cascade, whose production defaults were instead tuned earlier on GCSN-7k dev queries outside the study — and although the authors' single-threaded 1M build took the longest wall time of any build (20,303 s), eight library families exceed it in core-seconds at their largest configuration.

## Key points
- Tuning budget is the count of distinct pipeline-comparison configurations per set and model in the dev sweep, including the widened IVF and ScaNN grids, per AWS CPU; an empty entry means the system does not run on that CPU.
- The largest declared grids are 84 configurations for FAISS binary HNSW, FAISS HNSW-SQ8, FAISS RaBitQ-HNSW and USearch binary HNSW on each of Intel, AMD and Graviton4, while FAISS IVF-PQ fast scan and FAISS RaBitQ-IVF get 42.
- Mid-sized grids include 37 for FAISS HNSW float32, hnswlib, USearch float16 and USearch int8 (37 37 37 as listed), 22 for ScaNN, 12 for each SVS Vamana variant as listed, and 5 for FAISS binary flat and FAISS RaBitQ flat.
- The authors' cascade ("ours") has the smallest full grid at 11 configurations on Intel, AMD and Graviton4, FAISS exact has 1, and the authors' production defaults were tuned earlier on the GCSN-7k dev queries, outside this study.
- At 1M vectors (GCSN-1M, CodeRankEmbed) the authors' build took 20,303 s (5.6 hours) of wall time on one thread with a peak of 15.7 GB and an index size of 2.77 GB including their float16 vector file — the longest wall time of any build, versus 6,844 s on 16 threads for the longest library build.
- In core-seconds (wall time × threads, an upper bound for the concurrent library builds), eight library families exceed the authors' 20,303 core-seconds at their largest configuration: DiskANN Vamana, hnswlib, FAISS HNSW float32, FAISS RaBitQ-HNSW, USearch int8, FAISS HNSW-SQ8, USearch float16 and SVS Vamana LVQ.
- The 6 GB peak RSS shared by most library builds is the harness's input buffer, not the index, and the refining libraries also need the float32 originals at serving time (3.09 GB at 1M), which is not counted in their index-file size.
- Build wall times are indicative only, because they come from the builds that produced the timed indexes, which ran concurrently under a memory-admission scheduler, several at a time.

---
## Tuning budget

> "The dev selection gave each system its own declared grid (Table 32): up to 84 configurations per set and model for the graph families with refine, and 11 for our cascade. Our production defaults were tuned earlier on the GCSN-7k dev queries, outside this study."

Table 32: "The dev grids differ in size per family. Tuning budget: distinct pipeline-comparison configurations per set and model in the dev sweep (including the widened IVF and ScaNN grids), per AWS CPU. Empty: the system does not run on that CPU."

| System | Intel | AMD | Graviton4 |
|---|---:|---:|---:|
| FAISS binary HNSW | 84 | 84 | 84 |
| FAISS HNSW-SQ8 | 84 | 84 | 84 |
| FAISS RaBitQ-HNSW | 84 | 84 | 84 |
| USearch binary HNSW | 84 | 84 | 84 |
| FAISS IVF-PQ fast scan | 42 | 42 | 42 |
| FAISS RaBitQ-IVF | 42 | 42 | 42 |
| DiskANN Vamana | 37 | 37 |  |
| FAISS HNSW float32 | 37 | 37 | 37 |
| hnswlib | 37 | 37 | 37 |
| USearch float16 | 37 | 37 | 37 |
| USearch int8 | 37 | 37 | 37 |
| ScaNN | 22 | 22 | 22 |
| SVS Vamana LeanVec | 12 |  |  |
| SVS Vamana LVQ | 12 |  |  |
| ours | 11 | 11 | 11 |
| FAISS binary flat | 5 | 5 | 5 |
| FAISS RaBitQ flat | 5 | 5 | 5 |
| FAISS exact | 1 | 1 | 1 |

Note: in the chunk text, the DiskANN Vamana row lists only "37 37" and each SVS Vamana row lists only "12", so their empty entries above are shown left-aligned as extracted rather than assigning a specific CPU from the text.

## Build cost

> "Table 33 lists build cost at 1M vectors. Our build took 20,303 s (5.6 hours) of wall time on one thread with a peak of 15.7 GB, the longest wall time of any build (the longest library build took 6,844 s on 16 threads). In core-seconds, eight library families exceed our build at their largest configuration. The peak of 6 GB shared by most library builds is the harness's input buffer, not the index. Build cost comes from the builds that produced the timed indexes, which ran concurrently under a memory-admission scheduler, so the wall times are indicative only."

Table 33: "Our single-threaded build takes the longest wall time. Build cost at 1M vectors (GCSN-1M, CodeRankEmbed), one row per family: the range over its build grid. Size is the index file only. The refining libraries also need the float32 originals at serving time (3.09 GB at 1M), while our 2.77 GB includes our float16 vector file. Builds ran under a memory-admission scheduler, several at a time, so wall times are indicative. Core-seconds = wall time × threads (an upper bound for the concurrent library builds)."

| Family | Builds | Wall s | Threads | Core-s | Size GB | Peak RSS GB |
|---|---:|---|---:|---|---|---:|
| FAISS binary flat | 1 | 0 | 16 | 3 | 0.06 | 6.0 |
| FAISS RaBitQ flat | 1 | 4 | 16 | 65 | 0.10 | 6.0 |
| FAISS exact | 1 | 10 | 16 | 165 | 3.09 | 6.0 |
| FAISS RaBitQ-IVF | 2 | 61–205 | 16 | 975–3278 | 0.12 | 6.0 |
| ScaNN | 4 | 80–182 | 16 | 1286–2914 | 3.48–3.88 | 11.7 |
| SVS Vamana LeanVec | 2 | 147–230 | 16 | 2349–3685 | 1.05–1.18 | 7.6 |
| DiskANN Vamana | 6 | 151–1990 | 16 | 2418–31839 | 3.22–3.47 | 6.7 |
| FAISS binary HNSW | 6 | 154–1260 | 16 | 2464–20152 | 0.21–0.59 | 6.0 |
| hnswlib | 6 | 165–4227 | 16 | 2643–67624 | 3.24–3.62 | 6.7 |
| FAISS HNSW float32 | 6 | 182–4882 | 16 | 2917–78120 | 3.23–3.62 | 6.6 |
| USearch binary HNSW | 6 | 205–1235 | 16 | 3283–19755 | 0.21–0.60 | 6.0 |
| FAISS RaBitQ-HNSW | 6 | 221–1464 | 16 | 3539–23419 | 0.25–0.64 | 6.0 |
| FAISS IVF-PQ fast scan | 2 | 350–503 | 16 | 5594–8043 | 0.11–0.12 | 6.0 |
| USearch int8 | 6 | 659–6844 | 16 | 10551–109506 | 0.92–1.31 | 6.0 |
| FAISS HNSW-SQ8 | 6 | 724–5936 | 16 | 11583–94976 | 0.92–1.30 | 6.0 |
| USearch float16 | 6 | 918–4873 | 16 | 14696–77975 | 1.69–2.08 | 6.0 |
| SVS Vamana LVQ | 2 | 924–1468 | 16 | 14785–23481 | 1.30–1.43 | 6.0 |
| ours | 1 | 20303 | 1 | 20303 | 2.77 | 15.7 |

## K Common kernels and the mechanism check per set

The chunk continues into Appendix K, which states that Table 34 gives the post hoc generator comparison with common SIMD kernels of Section 6.3, and Table 35 the per-set times of the mechanism check of Section 6.2. A `perf record` profile of FAISS binary HNSW on MS MARCO dev puts 35–52% of its time in its per-candidate Hamming distance call, 17–23% in the search loop and 16–17% in its heaps (three AWS CPUs).

Table 34: "With common SIMD kernels, the libraries' pipelines still take longer. Post hoc generator comparison, held-out, C = 400, common SIMD kernels in the shared stages: µs per query (median over 5 rounds; in brackets generator + shared stages) with the int8 screen (H = 100) and without it ("bypass"), for our walk and the fastest library generator that keeps 99% of exact quality. Ratio: library / ours with the screen. Retained: share of exact nDCG@10, ours ; library."

| CPU | Set | Ours | Ours, bypass | Library | Library | Library, bypass | Ratio | Retained |
|---|---|---:|---:|---|---:|---:|---:|---|
| Intel | CQADupStack | 292 (171 + 107) | 431 | USearch binary HNSW | 876 (776 + 91) | 761 | 3.0 | 0.9956 ; 0.9949 |
| Intel | MS MARCO | 305 (186 + 107) | 472 | USearch binary HNSW | 1237 (1134 + 94) | 1351 | 4.1 | 0.9981 ; 0.9957 |
| AMD | CQADupStack | 183 (107 + 69) | 258 | USearch binary HNSW | 783 (683 + 95) | 859 | 4.3 | 0.9956 ; 0.9949 |
| AMD | MS MARCO | 199 (135 + 59) | 283 | USearch binary HNSW | 987 (925 + 57) | 1142 | 5.0 | 0.9981 ; 0.9957 |
| Graviton4 | CQADupStack | 413 (290 + 109) | 531 | FAISS binary HNSW | 1276 (1190 + 81) | 1358 | 3.1 | 0.9956 ; 0.9968 |
| Graviton4 | MS MARCO | 476 (356 + 109) | 598 | FAISS binary HNSW | 1547 (1459 + 81) | 1634 | 3.3 | 0.9981 ; 0.9974 |

Table 35: "Heaps slow our walk; FAISS stays slower with heaps too. Post hoc mechanism check on the M3 Max, held-out, C = 400, H = 100: generator time, µs per query (median over 5 rounds). Our walk at ef = 400, fixed (no adaptive rule, early stop or huge pages) or adaptive, with bucket queues or binary heaps; FAISS binary HNSW at M = 64, efC 800, ef = 400. Scan: ours, and FAISS binary flat with its default heap or counting top-k."

| Set | Our walk, fixed, bucket | Our walk, fixed, heap | Our walk, adapt., bucket | Our walk, adapt., heap | FAISS HNSW | Our scan | FAISS flat, heap | FAISS flat, counting |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GCSN-7k | 72 | 95 | 39 | 61 | 309 | 20 | 68 | 26 |
| GCSN-20k | 92 | 119 | 59 | 84 | 384 | 34 | 97 | 49 |
| AdvTest | 95 | 125 | 65 | 93 | 410 | 36 | 103 | 53 |
| FiQA | 108 | 134 | 58 | 84 | 412 | 71 | 162 | 110 |
| GCSN-140k | 163 | 194 | 105 | 136 | 516 | 152 | 273 | 233 |
| Quora | 172 | 194 | 85 | 104 | 740 |  |  |  |
| GCSN-1M | 278 | 307 | 175 | 205 | 1142 |  |  |  |

**Covers:** Appendix J "Tuning budget and build cost" (including Tables 32–33), followed in the same chunk by the opening of Appendix K "Common kernels and the mechanism check per set" (Tables 34–35).
