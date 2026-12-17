> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 6 Why the binary walk is faster
**In one sentence:** In this post hoc analysis, the authors' binary walk generates candidates 1.6–4.7× faster than FAISS and USearch binary HNSW at equal settings on the same codes — not mainly because of its bucket queues (about 15% of the gap on the M3 Max) or fewer distances (it computes slightly more), but because hardware counters show far fewer instructions and branch misses per distance, while porting SIMD kernels to the libraries' shared stages removes the kernel gap and wider 768-bit codes would improve small-budget quality.
## Key points
- This is a separate post hoc result about binary HNSW, not part of the Section 5 replication: only one of the six dev-fastest libraries in Section 5 is a binary HNSW, and the hardware-counter comparison is against FAISS binary HNSW only, on sets of 7k to 1M vectors.
- At equal settings on the same codes on the seven main-study sets, FAISS and USearch binary HNSW took 1.6–4.7× as long as the authors' walk to generate candidates (geometric mean 2.7, 84 comparisons), in post-freeze held-out runs with five rounds, one model per set kind, on three AWS CPUs, with codes, graph build (_M_ = 64, _ef_ construction = 800) and _ef_ held fixed and only the generator clock read.
- hnswlib and FAISS HNSW walking 768-dimensional float32 distances took 4.8–28.9× as long (geometric mean 9.2, 84 comparisons) — mostly the cost of the distance function, buying higher-quality candidates at small budgets (Section 7.1) — and all 168 library graph comparisons took longer than the authors' walk.
- The authors' walk keeps candidate and result queues as one bucket per integer Hamming distance (0 to 512, only 513 values, push _O_(1) and amortised pop _O_(1)), whereas FAISS and USearch keep binary heaps; replacing buckets with heaps made the authors' walk 1.23× slower at fixed _ef_ and 1.36× slower with its adaptive rule on the M3 Max, while FAISS binary HNSW was still 4.00× slower than the bucket walk and 3.27× slower than the heap walk, so on a log scale the queues account for about 15% of the gap on the M3 Max and the rest lies elsewhere.
- For flat scan, FAISS binary flat with counting top-_k_ was 1.77× faster than its default heap on the M3 Max, but the authors' scan (selecting the best _C_ from a histogram of the 513 possible distances) was still 1.47× faster than the counting variant; the main study's pipeline comparison used the default heap, understating FAISS binary flat on the small sets (Section 7.4).
- On MS MARCO 1M dev (same codes, _M_ = 64, fixed _ef_ = 400), `perf stat` per query counted 27,664 distances for the authors' walk against 25,127 for FAISS, yet FAISS executed 192–198 instructions per distance against 53–75 for the authors' walk (whose count includes its JavaScript call), with 2.4–3.3× as many instructions, 10–18× as many branch misses and 2.0–4.2× as many cycles — consistent with branch-free visited filtering, scoring a whole neighbour list in one batch, and bucket queues, though apart from the queues the counters do not measure each choice's share.
- With the authors' SIMD kernels ported to the libraries' shared C++ path (int8 dot products, float16 widening, 16-row float64 dot products, byte-identical retained lists), the shared stages cost the libraries 0.74–1.38× what they cost the authors' walk, so the kernel gap is gone, yet the fastest library generator keeping 99% still took 3.0–5.0× as long in total on the two replication sets (0.5M and 1M vectors); the int8 screen also saves time — without it the query was slower in 36 of 40 system–set–CPU cases, for the authors' walk by 75–166 µs, at the same retained quality.
- Wider codes would close most of the small-budget gap of Section 7.1: with 768-bit codes, 16 of 21 set–model cells meet _f_ = 0.99 by the bound at _C_ = 100 against 9 with the authors' 512-bit codes (20 against 16 at _C_ = 400), largest for bge-base-en-v1.5 on the code sets and for FiQA, but a 768-bit code costs 50% more code memory and Hamming work per candidate and was not timed.
---
## 6.1 Equal settings

This section is reported as a separate, post hoc result about binary HNSW implementations. It is not part of the replication of Section 5: only one of the six dev-fastest libraries there is a binary HNSW, and the hardware counters compare the authors' walk with FAISS binary HNSW only. On MS MARCO at a fixed _ef_, FAISS computes slightly fewer distances than the authors' walk but executes more instructions per distance.

On the seven main-study sets (7k to 1M vectors), at equal settings on the same codes, FAISS and USearch binary HNSW took 1.6–4.7× as long as the authors' walk to generate candidates (geometric mean 2.7, 84 comparisons). These runs came after the main study's held-out run and used its held-out queries on the three AWS CPUs, with five rounds and one model per set kind. The authors added per-query clocks around each stage of the generator comparison at _C_ = 400, _H_ = 100, and built the four library graph families at their build (_M_ = 64, _ef_ construction = 800). Their walk ran at a fixed _ef_, without its adaptive rule, early termination or huge pages. Each comparison therefore holds the codes, the graph-construction parameters and _ef_ fixed and reads the generator clock alone. Equal parameters do not make the graphs identical: each library builds its own graph, and their edges were not compared.

hnswlib and FAISS HNSW walk the same kind of graph with 768-dimensional float32 distances and took 4.8–28.9× as long (geometric mean 9.2). That gap is mostly the cost of the distance function, and it buys candidates of higher quality at small budgets (Section 7.1). All 168 library graph comparisons took longer than the authors' walk.

## 6.2 Data structures and counters

### Queues

Reading the sources shows two differences in the data structures. The authors' walk keeps its candidate and result queues as one bucket per integer Hamming distance (0 to 512); because a 512-bit distance has only 513 values, a push is _O_(1) and a pop amortised _O_(1); FAISS and USearch keep binary heaps. Their exact scan selects the best _C_ from a histogram of the 513 possible distances. FAISS binary flat keeps a binary heap of size _C_ by default, and its counting variant (`use_heap` = `false`) was not enabled in the harness.

A run on the M3 Max measured both differences (held-out, _C_ = 400, generator clock, five rounds, every set with one model per set kind; Table 5a). With binary heaps instead of buckets, the authors' walk takes 1.23× as long at fixed _ef_ and 1.36× with its adaptive rule. FAISS binary HNSW at the same build and _ef_ takes 4.00× as long as the authors' walk with buckets and still 3.27× as long as their walk with heaps.

> "On a log scale the queues therefore account for about 15% of the gap on the M3 Max, and the rest lies elsewhere."

For the flat scan, the counting top-_k_ of FAISS is 1.77× faster than its default heap, and the authors' scan is still 1.47× faster than the counting variant. The pipeline comparison of the main study used the default heap, so it understates what FAISS binary flat can do on the small sets (Section 7.4).

### Counters

The hardware counters are consistent with fewer instructions and branch misses per distance in the authors' walk, not with fewer distances. On MS MARCO dev, with the same codes, _M_ = 64 builds and a fixed _ef_ = 400, `perf stat` counted each process over the full dev split and over one query (Table 5b). The authors' walk computes slightly more Hamming distances than FAISS (27,664 against 25,127 per query). FAISS executes 2.4–3.3× as many instructions, has 10–18× as many branch misses and takes 2.0–4.2× as many cycles. That is 192–198 instructions per distance against 53–75 for the authors' walk, whose count includes its JavaScript call. Their walk filters visited nodes without branches, scores a whole neighbour list in one batch and keeps bucket queues. The counters are consistent with these choices, but apart from the queues they do not measure the share of each one (Appendix K gives a profile).

Table 5: **Similar distance counts, fewer instructions.** (a) Generator-time ratios, other system / ours (above 1: ours is faster). Equal settings: post-freeze, held-out, seven main-study sets, three AWS CPUs, same codes, build and _ef_. M3 Max: post hoc, held-out, _C_ = 400; _n_ = sets. (b) `perf stat` per query, MS MARCO 1M dev, same codes, _M_ = 64, fixed _ef_ = 400; cycles and instructions in millions, branch misses in thousands. Ours includes its JavaScript call and shared stages; FAISS ran with the ported SIMD shared path.

**(a) Generator time, ratio to ours**

| Comparison | Setting | Geo. mean | Range | _n_ |
|---|---|---|---|---|
| FAISS and USearch binary HNSW / our walk | equal settings | 2.7 | 1.6–4.7 | 84 |
| hnswlib and FAISS HNSW float32 / our walk | equal settings | 9.2 | 4.8–28.9 | 84 |
| our walk with heaps / with buckets, fixed _ef_ | M3 Max | 1.23 | 1.10–1.31 | 7 |
| our walk with heaps / with buckets, adaptive | M3 Max | 1.36 | 1.17–1.55 | 7 |
| FAISS binary HNSW / our walk with buckets | M3 Max | 4.00 | 3.17–4.31 | 7 |
| FAISS binary HNSW / our walk with heaps | M3 Max | 3.27 | 2.65–3.81 | 7 |
| FAISS binary flat, heap / counting top-_k_ | M3 Max | 1.77 | 1.18–2.64 | 7 |
| FAISS binary flat, counting / our scan | M3 Max | 1.47 | 1.31–1.55 | 7 |

**(b) `perf stat` per query**

| CPU | Walk | Distances | Cycles (M) | Instr. (M) | Br. misses (k) | Instr./distance |
|---|---|---|---|---|---|---|
| Intel | ours, fixed _ef_ | 27,664 | 2.08 | 2.07 | 3.4 | 75 |
| Intel | FAISS binary HNSW | 25,127 | 4.19 | 4.87 | 33.6 | 194 |
| AMD | ours, fixed _ef_ | 27,664 | 1.72 | 1.48 | 2.0 | 53 |
| AMD | FAISS binary HNSW | 25,127 | 7.23 | 4.83 | 33.2 | 192 |
| Graviton4 | ours, fixed _ef_ | 27,664 | 2.13 | 1.88 | 2.2 | 68 |
| Graviton4 | FAISS binary HNSW | 25,127 | 4.21 | 4.98 | 39.8 | 198 |

## 6.3 Shared stages and the code width

### Common kernels

With common SIMD kernels in the shared stages, the fastest library generator that keeps 99% still took 3.0–5.0× as long as the authors' walk in total, on the two replication sets (0.5M and 1M vectors). In the main study's generator comparison, the libraries' scalar shared path had taken 1.6–3.1× as long as the authors' SIMD kernels (Appendix E). The authors ported their SIMD kernels to the libraries' shared C++ path (int8 dot products, float16 widening and 16-row float64 dot products, with byte-identical retained lists) and ran the generator comparison at _C_ = 400 on both replication sets. Their walk ran preloaded with its production adaptive rule. The library graphs used their replication builds, FAISS binary flat its counting top-_k_, and every graph an effort of 400 (one instance per CPU type, five rounds; Appendix K). The shared stages then cost the libraries 0.74–1.38× what they cost the authors' walk, so the kernel gap is gone.

### The int8 screen

The int8 screen saves time. The authors added a switch that skips the int8 stage in both harnesses: no int8 reads and no sort, and every candidate goes to the float16 rescoring in generator order. Without the screen the query was slower in 36 of 40 system–set–CPU cases, theirs by 75–166 µs, with the same retained quality. A float16 refine for the libraries changes little: the refining dev-fastest libraries of the replication changed their time by 1.00–1.03× and their retained share by at most 0.0002 with float16 rows in the refine step (Appendix H).

### Code width

Wider codes would close most of the small-budget gap of Section 7.1. The authors' codes take the sign of the first 512 of 768 dimensions, and none of the three models reports training for nested dimensions (Section 2). A post hoc check of quality only scanned each code exactly and rescored every candidate with the float32 cosine, so the code was the only difference: any loss against exact search comes from documents that the code does not admit, the first part of Lemma 1 (Appendix G). With 768-bit codes, 16 of 21 set–model cells meet _f_ = 0.99 by the bound at _C_ = 100, against 9 with the 512-bit codes, and 20 against 16 at _C_ = 400. The gain is largest for bge-base-en-v1.5 on the code sets and for FiQA. A random orthogonal rotation before the 512-bit cut does not recover it (10 cells at _C_ = 100), while keeping all dimensions does; one rotation does not rule out a learned one. A 768-bit code costs 50% more code memory and Hamming work per candidate, and it was not timed.

> "It is the first change we would test in the product."

**Covers:** Section 6, "Why the binary walk is faster" (6.1 Equal settings; 6.2 Data structures and counters; 6.3 Shared stages and the code width), including Table 5.
