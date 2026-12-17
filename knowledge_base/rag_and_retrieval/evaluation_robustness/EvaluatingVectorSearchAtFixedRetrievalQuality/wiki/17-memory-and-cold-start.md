> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# I Memory and cold start
**In one sentence:** At 1M vectors the authors' cascade uses more resident memory than most library points (3.8 GiB on Intel, AMD and Graviton4) but has a shorter measured cold start (3.5 s on Intel vs 4.1–23.8 s for the libraries), and the authors warn the two measure different work and draw no conclusion from the cold-start numbers.

## Key points
- Every timed job records resident set size after loading and after the timed pass (Linux from `/proc`, macOS also from the task's physical footprint); a separate cold job per frozen point starts a new process after the page cache is dropped (`drop_caches` on Linux, `purge` on macOS) and measures index load time plus the first query.
- Memory reported is resident memory after the timed pass: on Linux `Rss`, i.e. anonymous and file-backed pages, so memory-mapped index files count when touched; libraries that refine with the float32 originals hold them in the harness (`n × 768 × 4` bytes), as their library would.
- Memory is not reported on the M3 Max: the library harness reads the float32 originals through temporary buffers and macOS keeps those freed pages in the process footprint, inflating the library numbers there; the same read path makes refining libraries' cold start include a buffered copy of the originals that a production server could avoid by mapping them, so cold start is reported as measured and treated as indicative.
- At 1M vectors (GCSN-1M, CodeRankEmbed, Table 29) the cascade holds the graph, the codes, the int8 rows and the float16 vectors, memory-mapped from its index files, plus the Node.js runtime: RSS is 3930 MB on Intel, 3929 MB on AMD and 3905 MB on Graviton4 (3.8 GiB on each), more than 15 of the 16 library points on Intel (exact search not counted).
- The index files account for about 2.6 GiB of the cascade's resident memory and the rest, about 1.3 GiB, is not attributed and includes the Node.js runtime and heap; resident memory also holds harness data (vector keys, id maps, queries and output buffers), different for each harness.
- The smallest 1M footprint is USearch int8 at 1131 MB on Intel (1.1 GiB; 1131 MB on AMD, 1129 MB on Graviton4); libraries that refine with float32 originals use 3.0–3.6 GiB, and FAISS HNSW-SQ8 uses 4234 MB on Intel (4.1 GiB).
- Cold start at 1M on Intel is 3518 ms (3.5 s) for the cascade against 4.1–23.8 s for the libraries (3120 ms on AMD and 3398 ms on Graviton4 for the cascade), but the two measure different work: the cascade maps its int8 rows and float16 vectors lazily so most reads fall on later queries, while the libraries read and normalise their float32 originals before the first query.

---
## Method

> "Memory is resident memory after the timed pass: on Linux `Rss` (anonymous and file-backed pages, so memory-mapped index files count when touched). Libraries that refine with the float32 originals hold them in the harness (_n ×_ 768 _×_ 4 bytes), as their library would."

> "We do not report memory on the M3 Max: the library harness reads the float32 originals through temporary buffers, and macOS keeps those freed pages in the process footprint, which inflates the library numbers there. The same read path makes the cold start of the refining libraries include a buffered copy of the originals, which a production server could avoid by mapping them; we report cold start as measured and treat it as indicative."

## Memory at 1M vectors

The cascade holds the graph, the codes, the int8 rows and the float16 vectors, memory-mapped from its index files, plus the Node.js runtime. Its index files account for about 2.6 GiB of its resident memory; the rest (about 1.3 GiB) is not attributed and includes the Node.js runtime and heap.

Table 29: **Memory and cold start, GCSN-1M, CodeRankEmbed.** _f_ = 0.99, pipeline comparison: held-out latency, retained share, resident memory after the timed pass, and cold start (index load plus the first query after the page cache is dropped).

| CPU | System | µs | Retained | RSS MB | Cold ms |
|---|---|---:|---:|---:|---:|
| Intel | ours | 432 | 0.9957 | 3930 | 3518 |
| Intel | SVS Vamana LVQ | 1628 | 0.9974 | 1403 | 5971 |
| Intel | FAISS RaBitQ-HNSW | 1659 | 0.9942 | 3598 | 21641 |
| Intel | SVS Vamana LeanVec | 2143 | 0.9937 | 1168 | 4961 |
| Intel | FAISS HNSW float32 | 2282 | 0.9965 | 3479 | 11842 |
| Intel | FAISS binary HNSW | 2366 | 0.9946 | 3559 | 21514 |
| Intel | hnswlib | 2467 | 0.9957 | 3328 | 9961 |
| Intel | USearch binary HNSW | 2553 | 0.9959 | 3652 | 21373 |
| Intel | DiskANN Vamana | 3221 | 0.9974 | 3425 | 14362 |
| Intel | FAISS binary flat | 3377 | 0.9942 | 3064 | 19696 |
| Intel | USearch int8 | 3633 | 0.9936 | 1131 | 4114 |
| Intel | FAISS HNSW-SQ8 | 3764 | 0.9974 | 4234 | 23801 |
| Intel | USearch float16 | 4692 | 0.9945 | 1867 | 7297 |
| Intel | FAISS IVF-PQ fast scan | 4944 | 0.9940 | 3088 | 19813 |
| Intel | FAISS RaBitQ-IVF | 18992 | 0.9938 | 3082 | 19835 |
| Intel | ScaNN | 21827 | 0.9926 | 3221 | 13376 |
| Intel | FAISS RaBitQ flat | 33153 | 0.9965 | 3103 | 19814 |
| Intel | FAISS exact | 203884 | 1.0000 | 2971 | 10186 |
| AMD | ours | 268 | 0.9957 | 3929 | 3120 |
| AMD | FAISS HNSW-SQ8 | 927 | 0.9974 | 4234 | 19136 |
| AMD | FAISS HNSW float32 | 1141 | 0.9965 | 3479 | 10692 |
| AMD | hnswlib | 1195 | 0.9990 | 3573 | 10217 |
| AMD | FAISS RaBitQ-HNSW | 1304 | 0.9942 | 3598 | 17170 |
| AMD | FAISS binary flat | 1941 | 0.9942 | 3064 | 15438 |
| AMD | FAISS binary HNSW | 1963 | 0.9946 | 3559 | 17040 |
| AMD | USearch int8 | 2246 | 0.9936 | 1131 | 3936 |
| AMD | USearch binary HNSW | 2300 | 0.9959 | 3652 | 17104 |
| AMD | DiskANN Vamana | 2392 | 0.9974 | 3425 | 13847 |
| AMD | FAISS IVF-PQ fast scan | 2700 | 0.9940 | 3088 | 15587 |
| AMD | USearch float16 | 3269 | 0.9945 | 1867 | 7011 |
| AMD | ScaNN | 6102 | 0.9926 | 3224 | 11808 |
| AMD | FAISS RaBitQ-IVF | 6265 | 0.9938 | 3082 | 15607 |
| AMD | FAISS RaBitQ flat | 10878 | 1.0001 | 3102 | 15572 |
| AMD | FAISS exact | 74676 | 1.0000 | 2971 | 9180 |
| Graviton4 | ours | 750 | 0.9957 | 3905 | 3398 |
| Graviton4 | FAISS binary HNSW | 1978 | 0.9946 | 3558 | 17818 |
| Graviton4 | FAISS HNSW float32 | 2224 | 0.9965 | 3478 | 10750 |
| Graviton4 | FAISS RaBitQ-HNSW | 2359 | 0.9942 | 3597 | 17867 |
| Graviton4 | FAISS binary flat | 2900 | 0.9942 | 3063 | 16160 |
| Graviton4 | FAISS HNSW-SQ8 | 3206 | 0.9974 | 4233 | 19835 |
| Graviton4 | USearch int8 | 3383 | 0.9936 | 1129 | 3976 |
| Graviton4 | USearch binary HNSW | 4348 | 0.9959 | 3650 | 17895 |
| Graviton4 | FAISS IVF-PQ fast scan | 4789 | 0.9940 | 3087 | 16244 |
| Graviton4 | USearch float16 | 4952 | 0.9945 | 1865 | 7072 |
| Graviton4 | hnswlib | 6522 | 0.9957 | 3334 | 9706 |
| Graviton4 | ScaNN | 6919 | 0.9926 | 3215 | 12396 |
| Graviton4 | FAISS RaBitQ-IVF | 26548 | 0.9938 | 3081 | 16309 |
| Graviton4 | FAISS RaBitQ flat | 47775 | 0.9965 | 3102 | 16308 |
| Graviton4 | FAISS exact | 117849 | 1.0000 | 2970 | 9249 |

## Cold start

> "Our cold start (load plus first query after the page cache is dropped) is 3.5 s on Intel against 4.1–23.8 s for the libraries. The two measure different work: our index maps its int8 rows and float16 vectors lazily, so most of its reads fall on later queries, while the libraries read and normalise their float32 originals before the first query. We report the numbers but draw no conclusion from them."

## Memory and cold start on Quora and GCSN-140k

Tables 30 and 31 use the same columns and _f_ = 0.99 pipeline comparison as Table 29. Selected rows:

Table 30: **Memory and cold start, Quora, bge-base-en-v1.5.**

| CPU | System | µs | Retained | RSS MB | Cold ms |
|---|---|---:|---:|---:|---:|
| Intel | ours | 98 | 0.9983 | 1998 | 1407 |
| AMD | ours | 67 | 0.9983 | 2004 | 1286 |
| Graviton4 | ours | 154 | 0.9983 | 1995 | 1483 |
| EPYC Milan VM | ours | 91 | 0.9983 | 1724 | 821 |
| Intel | SVS Vamana LeanVec | 58 | 0.9938 | 641 | 2593 |
| Intel | USearch int8 | 176 | 0.9911 | 742 | 2555 |
| Intel | FAISS HNSW-SQ8 | 252 | 0.9932 | 2053 | 11618 |
| Intel | FAISS exact | 102083 | 1.0000 | 1572 | 5309 |

Table 31: **Memory and cold start, GCSN-140k, CodeRankEmbed.**

| CPU | System | µs | Retained | RSS MB | Cold ms |
|---|---|---:|---:|---:|---:|
| Intel | ours | 473 | 0.9946 | 554 | 335 |
| AMD | ours | 280 | 0.9946 | 556 | 287 |
| Graviton4 | ours | 454 | 0.9952 | 549 | 347 |
| EPYC Milan VM | ours | 360 | 0.9946 | 505 | 178 |
| Intel | USearch int8 | 1227 | 0.9917 | 181 | 620 |
| Intel | SVS Vamana LeanVec | 2303 | 0.9927 | 200 | 797 |
| Intel | FAISS HNSW-SQ8 | 1176 | 0.9943 | 610 | 3179 |
| Intel | FAISS exact | 26035 | 1.0000 | 440 | 1282 |

**Covers:** Appendix I "Memory and cold start" — Method; Memory at 1M vectors (Table 29, GCSN-1M/CodeRankEmbed); Cold start; Tables 30 (Quora/bge-base-en-v1.5) and 31 (GCSN-140k/CodeRankEmbed), all at _f_ = 0.99.
