> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# D Pipeline comparison per cell
**In one sentence:** Tables 18–20 give every main-study pipeline-comparison cell at *f* = 0.98, 0.99 and 0.995 — exploratory ratios of dev-fastest-library latency to the authors' frozen-point latency — and Table 21 names the dev-fastest library at *f* = 0.99, showing ratios that vary more between data sets than between CPUs and rise as the target loosens.
## Key points
- Tables 18, 19 and 20 give every cell of the main-study pipeline comparison at the three fractions, and Table 21 names the dev-fastest library of each cell at *f* = 0.99; all of it is exploratory (Section 7).
- Over the 65 cells that have a pair at all three fractions, the geometric mean ratio is 0.82 at *f* = 0.98, 1.04 at 0.99 and 1.13 at 0.995: the libraries gain as the target loosens.
- At *f* = 0.99, over all CPUs and sets, the geometric mean ratio is 1.07 (73 cells, ours faster by point estimate in 38); per CPU it is 0.98 (Intel), 1.11 (AMD), 1.06 (Graviton4), 0.94 (EPYC Milan VM, reduced grid) and 1.44 (M3 Max, reduced grid).
- At *f* = 0.995 the mean is 1.13, but it leaves out the 11 cells where ours has no point and includes 13 cells where our point misses *f* on held-out (of 76; the “both meet” row of Table 20 excludes them); at *f* = 0.99 ours has no point in 3 cells (FiQA with CodeRankEmbed).
- The four code sets GCSN-7k, GCSN-20k, GCSN-140k and GCSN-1M share one query set, so their cells are four sizes of one test, not four independent tests; the geometric means are descriptive.
- On the AWS CPUs the large sets are mostly faster for the authors and the small code sets mostly slower, while some middle cells change sign between CPUs — FiQA with bge: 0.88 on Intel, 0.69 on AMD, 1.41 on Graviton4 at *f* = 0.99.
- A ratio above 1 means ours is faster; a cell marked [*] has a 95% interval spanning more than a factor of 10 and carries no information, and † / ‡ mark a point that misses *f* on held-out for ours / for the library.
---
## The same cells at every fraction
> “The cells behind each fraction differ, because points exist or meet the fraction in different cells. Over the 65 cells that have a pair at all three fractions, the geometric mean is 0.82 at *f* = 0.98, 1.04 at 0.99 and 1.13 at 0.995: the libraries gain as the target loosens.”

> “Tables 18, 19 and 20 give every cell of the main-study pipeline comparison at the three fractions, and Table 21 names the dev-fastest library of each cell at *f* = 0.99. All of it is exploratory (Section 7).”

## Per CPU
> “Over all CPUs and sets, the geometric mean of the ratio at *f* = 0.99 is 1.07 (73 cells, ours faster by point estimate in 38). Per CPU it is 0.98 (Intel), 1.11 (AMD), 1.06 (Graviton4), 0.94 (EPYC Milan VM, reduced grid) and 1.44 (M3 Max, reduced grid).”

> “At *f* = 0.995 it is 1.13, but that mean leaves out the 11 cells where ours has no point, and it includes 13 cells where our point misses *f* on held-out (of 76; the “both meet” row of Table 20 excludes them). At *f* = 0.99 ours has no point in 3 cells (FiQA with CodeRankEmbed).”

> “The four code sets GCSN-7k, GCSN-20k, GCSN-140k and GCSN-1M share one query set, so their cells are four sizes of one test, not four independent tests; the geometric means are descriptive. On the AWS CPUs the large sets are mostly faster and the small code sets mostly slower, while some middle cells change sign between CPUs (FiQA with bge: 0.88 on Intel, 0.69 on AMD, 1.41 on Graviton4).”

## How to read Tables 18–20
Verbatim caption definition (Tables 18–20, only *f* differs):

> “Main-study pipeline comparison at *f* = 0.99, held-out, exploratory: latency of the dev-fastest library divided by ours (frozen points), median over rounds, with the 95% bootstrap interval over rounds. Above 1: ours is faster. **Red**: the whole interval is below 1. [†]: our point misses *f* on held-out (point estimate); [‡]: the library’s point misses it. [∗]: the interval spans more than a factor of 10 and carries no information. Geometric means: all cells, and cells where both points meet *f* (counts in brackets).”

Tables 18, 19 and 20 are each titled: “**Ratios vary more between sets than between CPUs.**”

In the tables below each cell is `ratio [95% interval]`; “—” means the chunk text lists no value for that CPU in that row (reduced grid or no point). Rows whose column assignment is garbled in the chunk text are omitted rather than guessed.

### Table 18 — *f* = 0.99

| Set | Model | Intel | AMD | Graviton4 | EPYC Milan VM | M3 Max |
|---|---|---|---|---|---|---|
| GCSN-20k | CRE | 0.75 [0.73, 0.76] | 0.84 [0.83, 0.99] | 0.64 [0.62, 0.67] | 0.81 [0.79, 0.83] | 0.96 [0.92, 0.96] |
| GCSN-20k | jina | 0.52 [0.48, 0.54] | 0.63 [0.63, 0.64] | 0.48 [0.47, 0.48] | — | — |
| GCSN-20k | bge | 1.31 [1.20, 1.42] | 1.14 [1.12, 1.17] | 1.14 [1.08, 1.22] | — | — |
| AdvTest | CRE | 1.43 [1.42, 1.47] | 1.15 [1.13, 1.16] | 1.38 [1.37, 1.41] | 1.26 [1.24, 1.28] | 2.21 [2.19, 2.23] |
| AdvTest | jina | 0.78 [0.77, 0.79] | 0.79 [0.78, 0.80] | 0.72 [0.71, 0.74] | — | — |
| AdvTest | bge | 1.07 [1.05, 1.10] | 0.93 [0.92, 0.94] | 1.36 [1.36, 1.39] | — | — |
| FiQA | jina | 0.34 ‡ [0.33, 0.34] | 0.84 ‡ [0.82, 0.86] | 1.86 ‡ [1.78, 1.90] | — | — |
| FiQA | bge | 0.88 [0.87, 0.91] | 0.69 [0.68, 0.71] | 1.41 [1.31, 1.45] | 0.83 [0.81, 0.87] | 1.61 [1.57, 1.63] |
| GCSN-140k | CRE | 0.92 [0.83, 0.96] | 1.05 [1.03, 1.07] | 0.87 [0.73, 1.07] | 1.02 [1.01, 1.03] | 1.17 [1.15, 1.19] |
| GCSN-140k | jina | 0.40 ‡ [0.40, 0.47] | 0.57 ‡ [0.56, 0.58] | 0.86 ‡ [0.80, 0.93] | — | — |
| GCSN-140k | bge | 1.49 [1.42, 1.56] | 1.05 [1.01, 1.08] | 2.53 [2.17, 3.04] | — | — |
| Quora | CRE | 1.90 [1.46, 2.46] | 2.90 [2.85, 2.94] | 1.56 [0.02, 1.82] | [*] | — |
| Quora | jina | 2.42 [1.98, 3.16] | 3.22 [0.71, 3.29] | 2.02 [0.02, 2.22] | [*] | — |
| Quora | bge | 0.59 [*] [0.03, 0.68] | 1.24 ‡ [1.21, 1.31] | 0.75 [0.11, 0.81] | 1.49 ‡ [1.45, 1.59] | 1.08 [1.05, 1.10] |
| GCSN-1M | CRE | 3.76 [3.61, 3.94] | 3.47 [3.42, 3.58] | 2.64 [2.31, 3.00] | — | 5.19 [4.96, 5.95] |
| GCSN-1M | jina | 1.85 [*] [0.01, 2.09] | 2.41 [*] ‡ [0.03, 2.54] | 1.92 [*] ‡ [0.05, 2.21] | — | — |
| GCSN-1M | bge | 2.18 [2.02, 2.30] | 2.12 [1.94, 2.25] | 1.85 [1.63, 2.13] | — | — |
| **geomean all** | | **0.98 (20)** | **1.11 (20)** | **1.06 (20)** | **0.94 (6)** | **1.44 (7)** |
| **both meet** | | **1.10 (16)** | **1.22 (16)** | **1.05 (17)** | **0.97 (4)** | **1.68 (6)** |

Also in Table 18 as listed in the chunk: GCSN-7k jina 0.50 [0.46, 0.52], 0.53 [0.52, 0.53], 0.37 [0.36, 0.40]; GCSN-7k bge 0.59 [0.53, 0.61], 0.68 [0.66, 0.70], 0.44 [0.42, 0.49] (Intel, AMD, Graviton4).

### Table 19 — *f* = 0.98

| Set | Model | Intel | AMD | Graviton4 | EPYC Milan VM | M3 Max |
|---|---|---|---|---|---|---|
| GCSN-7k | CRE | 0.53 [0.50, 0.55] | 0.55 [0.54, 0.58] | 0.38 [0.37, 0.41] | 0.52 [0.50, 0.54] | 0.57 [0.56, 0.58] |
| GCSN-7k | jina | 0.50 [0.46, 0.52] | 0.53 [0.52, 0.53] | 0.37 [0.36, 0.40] | — | — |
| GCSN-7k | bge | 0.77 [0.70, 0.81] | 0.86 [0.83, 0.89] | 0.57 [0.54, 0.64] | — | — |
| GCSN-20k | CRE | 0.55 [0.55, 0.57] | 0.65 [0.64, 0.77] | 0.48 [0.48, 0.51] | 0.61 [0.61, 0.63] | 0.71 [0.69, 0.72] |
| GCSN-20k | jina | 0.48 [0.45, 0.50] | 0.48 [0.48, 0.48] | 0.48 [0.47, 0.48] | — | — |
| GCSN-20k | bge | 0.82 [0.76, 0.85] | 0.90 [0.90, 0.92] | 0.69 [0.66, 0.74] | — | — |
| AdvTest | CRE | 0.63 ‡ [0.61, 0.65] | 0.80 ‡ [0.79, 0.87] | 0.64 ‡ [0.63, 0.65] | 0.76 ‡ [0.74, 0.77] | 0.95 ‡ [0.93, 0.96] |
| AdvTest | jina | 0.44 [0.44, 0.45] | 0.65 [0.64, 0.66] | 0.72 [0.71, 0.74] | — | — |
| AdvTest | bge | 1.07 [1.05, 1.10] | 0.93 [0.92, 0.94] | 1.36 [1.36, 1.39] | — | — |
| FiQA | bge | 0.70 [0.68, 0.71] | 0.78 [0.77, 0.81] | 1.25 [1.21, 1.28] | 0.96 [0.95, 0.99] | 1.47 [1.46, 1.47] |
| GCSN-140k | CRE | 0.89 [0.85, 0.91] | 1.01 [1.00, 1.03] | 0.88 [0.72, 1.01] | 0.97 [0.95, 0.98] | 1.08 [1.08, 1.10] |
| GCSN-140k | jina | 0.30 [0.29, 0.33] | 0.38 [0.37, 0.40] | 0.54 [0.46, 0.57] | — | — |
| GCSN-140k | bge | 1.41 [1.38, 1.43] | 1.24 [1.19, 1.28] | 1.52 [1.28, 1.75] | — | — |
| Quora | CRE | 1.01 [0.81, 1.27] | 1.83 [1.80, 1.87] | 1.00 [0.01, 1.16] | [*] | — |
| Quora | jina | 1.22 [0.83, 1.52] | 1.74 [1.66, 1.79] | 1.15 [0.01, 1.28] | [*] | — |
| Quora | bge | 0.44 [*] [0.02, 0.55] | 0.89 [0.86, 0.91] | 0.57 [0.09, 0.61] | 0.98 [0.97, 1.00] | 0.85 [0.83, 0.87] |
| GCSN-1M | CRE | 2.71 [2.53, 2.93] | 2.83 [2.78, 2.88] | 2.44 [2.11, 2.66] | — | 4.04 [4.01, 4.13] |
| GCSN-1M | jina | 1.44 [*] [0.01, 1.60] | 1.88 [*] [0.02, 1.92] | 1.18 [*] [0.02, 1.35] | — | — |
| GCSN-1M | bge | 2.73 [2.54, 2.81] | 1.78 [1.50, 1.90] | 1.60 [1.43, 1.81] | — | — |
| **geomean all** | | **0.76 (21)** | **0.88 (21)** | **0.84 (21)** | **0.78 (6)** | **1.11 (7)** |
| **both meet** | | **0.83 (18)** | **0.95 (18)** | **0.83 (18)** | **0.78 (5)** | **1.14 (6)** |

### Table 20 — *f* = 0.995

| Set | Model | Intel | AMD | Graviton4 | EPYC Milan VM | M3 Max |
|---|---|---|---|---|---|---|
| GCSN-7k | CRE | 0.60 [0.58, 0.63] | 0.67 [0.65, 0.71] | 0.45 [0.44, 0.50] | 0.57 [0.56, 0.58] | 0.68 [0.66, 0.70] |
| GCSN-7k | jina | 0.50 [0.46, 0.52] | 0.53 [0.52, 0.53] | 0.37 [0.36, 0.40] | — | — |
| GCSN-7k | bge | 0.86 [0.77, 0.89] | 1.17 [1.14, 1.23] | 1.28 [1.15, 1.44] | — | — |
| GCSN-20k | CRE | 0.58 †‡ [0.57, 0.59] | 0.67 †‡ [0.66, 0.70] | 0.53 †‡ [0.51, 0.55] | 0.66 †‡ [0.64, 0.67] | 0.78 †‡ [0.76, 0.79] |
| GCSN-20k | jina | 0.52 [0.48, 0.54] | 0.63 [0.63, 0.64] | 0.48 [0.47, 0.48] | — | — |
| GCSN-20k | bge | 1.18 [1.09, 1.29] | 1.06 [1.04, 1.07] | 0.99 [0.93, 1.05] | — | — |
| AdvTest | CRE | 1.34 † [1.33, 1.37] | 1.09 † [1.07, 1.10] | 1.29 † [1.27, 1.31] | 1.16 † [1.14, 1.17] | 2.05 † [2.03, 2.08] |
| AdvTest | jina | 0.66 [0.65, 0.67] | 0.79 [0.78, 0.80] | 0.63 [0.62, 0.64] | — | — |
| AdvTest | bge | 0.91 [0.89, 0.94] | 0.81 [0.81, 0.86] | 1.14 [1.12, 1.15] | — | — |
| FiQA | jina | 0.34 ‡ [0.33, 0.34] | 0.84 ‡ [0.82, 0.86] | 1.86 ‡ [1.78, 1.90] | — | — |
| GCSN-140k | CRE | 1.09 [1.05, 1.13] | 1.20 [1.18, 1.21] | 1.03 [0.86, 1.32] | 1.24 [1.22, 1.25] | 1.41 [1.39, 1.43] |
| GCSN-140k | jina | 0.61 [0.55, 0.68] | 0.86 [0.85, 0.87] | 0.80 [0.75, 0.86] | — | — |
| GCSN-140k | bge | 1.53 † [1.43, 1.58] | 1.12 † [1.11, 1.15] | 2.29 † [1.97, 2.82] | — | — |
| Quora | CRE | 2.36 [2.15, 3.61] | 3.65 [3.56, 3.75] | 1.84 [0.07, 2.20] | [*] | — |
| Quora | jina | 2.44 [1.86, 3.27] | 2.95 [1.09, 3.03] | 2.25 [0.03, 2.52] | [*] | — |
| Quora | bge | 0.90 [*] [0.05, 1.18] | 1.72 [1.68, 1.76] | 1.06 [0.16, 1.15] | 1.85 [1.84, 1.88] | 1.45 [1.42, 1.48] |
| GCSN-1M | CRE | 5.40 [5.07, 5.58] | 4.52 [4.40, 4.61] | 3.00 [2.57, 3.37] | — | 5.32 [5.26, 5.40] |
| GCSN-1M | jina | 3.07 [*] [0.02, 3.53] | 2.50 [*] [0.05, 2.66] | 1.68 [*] [0.08, 1.94] | — | — |
| **geomean all** | | **1.04 (18)** | **1.20 (18)** | **1.08 (18)** | **1.00 (5)** | **1.51 (6)** |
| **both meet** | | **1.13 (14)** | **1.30 (14)** | **1.02 (14)** | **1.09 (3)** | **1.65 (4)** |

## Table 21 — The dev-fastest library of each cell
> “Table 21: **The dev-fastest library of each cell.** The library that was fastest on dev at *f* = 0.99, in each cell of Table 18.”

| Set | Model | Intel | AMD | Graviton4 | EPYC Milan VM | M3 Max |
|---|---|---|---|---|---|---|
| GCSN-7k | CRE | FAISS binary flat | FAISS binary flat | FAISS binary flat | FAISS binary flat | FAISS binary flat |
| GCSN-7k | jina | FAISS binary flat | FAISS binary flat | FAISS binary flat | — | — |
| GCSN-7k | bge | FAISS binary flat | FAISS binary flat | FAISS binary flat | — | — |
| GCSN-20k | CRE | FAISS binary flat | FAISS binary flat | FAISS binary flat | FAISS binary flat | FAISS binary flat |
| GCSN-20k | jina | FAISS binary flat | FAISS binary flat | FAISS binary flat | — | — |
| GCSN-20k | bge | FAISS IVF-PQ fast scan | FAISS IVF-PQ fast scan | FAISS binary flat | — | — |
| AdvTest | CRE | FAISS IVF-PQ fast scan | FAISS IVF-PQ fast scan | FAISS binary flat | FAISS IVF-PQ fast scan | FAISS binary flat |
| AdvTest | jina | SVS Vamana LeanVec | FAISS IVF-PQ fast scan | FAISS binary flat | — | — |
| AdvTest | bge | FAISS IVF-PQ fast scan | FAISS IVF-PQ fast scan | FAISS IVF-PQ fast scan | — | — |
| FiQA | jina | SVS Vamana LVQ | hnswlib | FAISS HNSW float32 | — | — |
| FiQA | bge | SVS Vamana LeanVec | FAISS IVF-PQ fast scan | FAISS IVF-PQ fast scan | FAISS IVF-PQ fast scan | FAISS IVF-PQ fast scan |
| GCSN-140k | CRE | FAISS binary flat | FAISS binary flat | FAISS binary flat | FAISS binary flat | FAISS binary flat |
| GCSN-140k | jina | USearch binary HNSW | USearch binary HNSW | FAISS binary flat | — | — |
| GCSN-140k | bge | FAISS IVF-PQ fast scan | FAISS IVF-PQ fast scan | FAISS IVF-PQ fast scan | — | — |
| Quora | CRE | USearch binary HNSW | USearch binary HNSW | FAISS binary HNSW | — | — |
| Quora | jina | FAISS binary HNSW | FAISS binary HNSW | FAISS binary HNSW | — | — |
| Quora | bge | SVS Vamana LeanVec | FAISS RaBitQ-HNSW | FAISS binary HNSW | FAISS RaBitQ-HNSW | FAISS binary HNSW |
| GCSN-1M | CRE | SVS Vamana LVQ | FAISS HNSW-SQ8 | FAISS binary HNSW | — | FAISS binary HNSW |
| GCSN-1M | jina | USearch binary HNSW | FAISS HNSW-SQ8 | USearch binary HNSW | — | — |
| GCSN-1M | bge | FAISS HNSW float32 | FAISS HNSW-SQ8 | FAISS HNSW float32 | — | — |

Note on Table 21 FiQA jina: the chunk lists “SVS Vamana LVQ hnswlib FAISS HNSW float32” across the first columns; the split above follows that order, and no further columns are listed for that row in the chunk.

**Covers:** Appendix D — Tables 18 (*f* = 0.99), 19 (*f* = 0.98) and 20 (*f* = 0.995) per-cell pipeline comparison, and Table 21 dev-fastest library per cell at *f* = 0.99; exploratory (Section 7).
