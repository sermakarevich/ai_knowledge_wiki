> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 7 Scale regimes (7k to 1M vectors) and costs
**In one sentence:** Across seven sets from 7k to 1M vectors, the cascade is faster than the dev-fastest library on the large sets (geometric mean 1.97) and slower on the small code sets (0.77), its generators are fastest whenever they keep 99% of exact quality except at small candidate budgets where only float32 library graphs do, and quality non-inferiority to the dev-fastest library passes in 12 of 13 confirmatory pairs.

## Key points
- Every speed result in the main study is exploratory: production defaults were tuned earlier on the GCSN-7k code queries, dev and held-out code queries share repositories, and the ratio statistic (median over rounds) was chosen after the held-out results were seen — with the mean of log round medians the large-set geometric mean would be 1.33 instead of 1.97 (Appendix A.1); only the primary quality tests of Section 7.3 are confirmatory.
- In the generator comparison under one shared screen and rescoring, one of our generators is the fastest of those that keep 99% of exact quality (exploratory, 7k to 1M vectors); at *C* = 400 and *H* = 100, with one model per set kind and each generator at its smaller declared effort, it is fastest in all 34 of 34 CPU–set cells, and the next generator takes 1.5–6.4× as long (geometric mean 3.0; Appendix E) — part of this margin is our faster SIMD implementation of the shared stages, which Section 6.3 removes by measurement.
- Over the full generator grid of 706 cells of CPU, set, model and budget, whenever one of our generators keeps 99% it is the fastest that does (0 exceptions), but in 96 of the 315 cells with *C* ≤ 200 only library generators keep 99%, mostly on code sets with bge-base-en-v1.5 and on FiQA with CodeRankEmbed, where float32 graphs of hnswlib and FAISS keep 99% where our 512-bit sign codes do not; a post hoc ablation shows 768-bit codes would close most of this gap (Section 6.3).
- At *f* = 0.99 the pipeline advantage depends on size band: on the large sets (Quora and GCSN-1M, 0.5M to 1M vectors) our cascade is faster in 13 of 21 cells and slower in 2, geometric mean 1.97; on the middle sets (FiQA and GCSN-140k) the result is mixed, 0.96; on the small code sets (7k to 22k) ours is slower in 23 of 33 cells, 0.77; over all 73 cells the geometric mean is 1.07 (exploratory) — and set size is confounded with set, model and *kv*, so the pattern is not attributed to size alone.
- As the target loosens the libraries gain: over the 65 cells with a pair at all three fractions, the geometric mean is 0.82 at *f* = 0.98, 1.04 at 0.99 and 1.13 at 0.995 (Appendix D).
- Quality non-inferiority to the dev-fastest library passed in 12 of the 13 confirmatory pairs after Holm, and failed for FiQA with bge-base-en-v1.5 on Intel (observed difference −0.0015 on 259 held-out queries, absolute margin *δ* = 0.005 in MRR@10 or nDCG@10); a pass shows ours is not much worse than the library, not that either keeps 99% of exact quality.
- On re-test at *f* = 0.99 on held-out queries, all 73 of our frozen points meet the fraction by the point estimate and 33 (45%) by the bound, versus 865 of 973 library points (89%) by point estimate and 588 (60%) by bound; the authors report this re-test and do not re-select.
- The losses bound the claims: at 1M vectors on Intel our process holds 3.8 GiB, more than 15 of 16 library points (1.1–4.1 GiB), our single-threaded build took 5.6 hours (peak 15.7 GB) while every library build took less wall time on 16 threads, and the main-study geometric mean ratio at the 99th-percentile latency is 0.55 against 1.07 at the median.

---
## Exploratory status and held-out data

The main study maps where the cascade is faster across seven sets from 7k to 1M vectors, three models and five CPUs, and every speed result in it is exploratory. Our production defaults were tuned earlier on the GCSN-7k code queries, and dev and held-out code queries share repositories. The ratio statistic, the median over rounds, was chosen after the held-out results were seen: with the mean of log round medians that the first reporting script used, the large-set geometric mean is 1.33 instead of 1.97 (Appendix A.1). Slow rounds of our memory-mapped index also widen some intervals (Section 5.4). Only the primary quality tests of Section 7.3 are confirmatory.

All numbers are held-out: 2,539 distinct frozen points of the pipeline comparison (3,340 point–fraction rows) and 12,524 rows of the generator comparison, of which 201 repeat the walk above 150k vectors and are left out.

## 7.1 Generator comparison

Under one shared screen and rescoring, one of our generators is the fastest of those that keep 99% of exact quality (exploratory, 7k to 1M vectors). At small budgets, however, only float32 graphs keep 99% on some model–set pairs. At *C* = 400 and *H* = 100, with one model per set kind and each generator at its smaller declared effort, one of our two generators is the fastest in all 34 of 34 CPU–set cells. The next generator takes 1.5–6.4× as long (geometric mean 3.0; Appendix E). Part of this margin is our faster SIMD implementation of the shared stages, which Section 6.3 removes by measurement.

Over the full grid of 706 cells of CPU, set, model and budget, whenever one of our generators keeps 99%, it is the fastest that does (0 exceptions). In 96 of the 315 cells with *C* ≤ 200, however, only library generators keep 99%, mostly on code sets with bge-base-en-v1.5 and on FiQA with CodeRankEmbed. There the float32 graphs of hnswlib and FAISS, whose candidates come from full-precision distances, keep 99% where our 512-bit sign codes do not. The post hoc code ablation of Section 6.3 shows that 768-bit codes would close most of this gap.

## 7.2 Pipeline comparison by size band

The advantage depends on corpus size: at *f* = 0.99 our cascade is faster than the dev-fastest library in most large-set cells and slower in most small code-set cells (Table 6, Figure 5; exploratory). On the large sets (Quora and GCSN-1M, 0.5M to 1M vectors) ours is faster in 13 of 21 cells and slower in 2, with a geometric mean of 1.97. The dev-fastest libraries there are graph indexes. On the middle sets (FiQA and GCSN-140k) the result is mixed, with a geometric mean of 0.96. On the small code sets (7k to 22k vectors) ours is slower in 23 of 33 cells, with a geometric mean of 0.77. The dev-fastest library there is usually FAISS binary flat, an exact Hamming scan of the same 512-bit codes followed by float refine, in C++. Over all 73 cells the geometric mean is 1.07. Set size is confounded with set, model and *kv*, so we do not attribute the pattern to size alone, and the four GCSN sets are four sizes of one query set. As the target loosens, the libraries gain: over the 65 cells with a pair at all three fractions, the geometric mean is 0.82 at *f* = 0.98, 1.04 at 0.99 and 1.13 at 0.995 (Appendix D).

Table 6: **Faster on the large sets, slower on the small ones.** Main-study pipeline comparison, held-out, *f* = 0.99, every CPU (exploratory). Cells: CPU, set and model. Faster and slower: the whole 95% interval of the ratio library / ours lies above or below 1. Geo. mean and range: of the ratio over the cells. Last column: the most frequent dev-fastest library and its count.

| Band | Sets | Cells | Faster | Slower | Geo. mean | Range | Most frequent dev-fastest library |
|---|---|---|---|---|---|---|---|
| large | Quora, GCSN-1M | 21 | 13 | 2 | 1.97 | 0.59–5.19 | FAISS binary HNSW (8 of 21) |
| middle | FiQA, GCSN-140k | 19 | 9 | 9 | 0.96 | 0.34–2.53 | FAISS IVF-PQ fast scan (7 of 19) |
| small | GCSN-7k, GCSN-20k, AdvTest | 33 | 10 | 23 | 0.77 | 0.37–2.21 | FAISS binary flat (23 of 33) |
| all | seven sets | 73 | 32 | 34 | 1.07 | 0.34–5.19 | FAISS binary flat (29 of 73) |

Figure 5: **The advantage depends on corpus size.** Main-study pipeline comparison, held-out, *f* = 0.99, per CPU (exploratory): our cascade (blue), the dev-fastest library (open, brown) and exact float32 search (grey), µs per query on a log scale. One column per set, ordered by size and not joined: the sets differ in data, queries, model and *kv*, not only in size. Marker shape: model. The EPYC Milan VM and the M3 Max run a reduced grid.

![Figure 5, advantage by corpus size, part 1](images/source-p13-1.png)
![Figure 5, advantage by corpus size, part 2](images/source-p13-2.png)
![Figure 5, advantage by corpus size, part 3](images/source-p13-3.png)
![Figure 5, advantage by corpus size, part 4](images/source-p13-4.png)
![Figure 5, advantage by corpus size, part 5](images/source-p13-5.png)

## 7.3 Primary quality tests

Quality non-inferiority to the dev-fastest library passed in 12 of the 13 confirmatory pairs after Holm, and it failed for FiQA with bge-base-en-v1.5 on Intel (Table 7). The 15 primary pairs were fixed on dev: one per AWS CPU, confirmatory set (Quora, FiQA) and model, at *f* = 0.99 in the pipeline comparison. FiQA with CodeRankEmbed has none, because our cascade did not reach *f* there on dev. Following the plan, the 2 pairs whose power on dev was below 0.8 (FiQA with bge-base-en-v1.5 on AMD and Graviton4) are descriptive (Appendix C).

The test uses an absolute margin *δ* = 0.005 in MRR@10 or nDCG@10, fixed before any output-changing work. The FiQA failure has an observed difference of −0.0015 on 259 held-out queries. With exact nDCG@10 between 0.125 and 0.891 over the pairs, *δ* allows losses of 0.6–4.0% of exact quality. A pass therefore shows that ours is not much worse than the library, not that either keeps 99% of exact quality; the "Meets" column answers that question separately. Some pairs repeat one quality comparison, so Holm over the pairs is conservative (Appendix C). On latency, which is descriptive here, ours is faster in 6 pairs and slower in 6. Two of the slower pairs compare against a library point that misses *f* on held-out (FiQA with jina: SVS LVQ on Intel and hnswlib on AMD), so they are not at matched quality.

**Re-test of the dev points.** The fastest configuration that passes on dev sits near the boundary, so fresh data move it either way. Every frozen point met its fraction on dev by the bound. On held-out queries at *f* = 0.99, all 73 of our points meet it by the point estimate and 33 (45%) by the bound. Of the 973 library points, 865 (89%) meet it by the point estimate and 588 (60%) by the bound. We report this re-test and do not re-select.

Table 7: **12 of 13 confirmatory quality tests pass; FiQA fails on Intel.** Primary pairs, fixed on dev, *f* = 0.99, main-study pipeline comparison, held-out. Ratio: library / our latency (median over rounds, 95% bootstrap interval over rounds; descriptive). Meets: point estimate / bound, for ours; the library. Mean diff: mean of per-query quality, ours − library, and its one-sided 97.5% lower bound; non-inferiority at *δ* = 0.005, Holm over the 13 confirmatory pairs; descr.: power below 0.8 on dev, descriptive.

| CPU | Set | Model | Library | Ratio | Meets (ours; library) | Mean diff | Lower | *p* | Holm |
|---|---|---|---|---|---|---|---|---|---|
| Intel | FiQA | bge | SVS Vamana LeanVec | **0.88** [0.87, 0.91] | yes / no; yes / yes | −0.0015 | −0.0066 | 0.0852 | fail |
| Intel | FiQA | jina | SVS Vamana LVQ | **0.34** [0.33, 0.34] | yes / yes; no / no | +0.0039 | −0.0001 | <10⁻⁴ | pass |
| Intel | Quora | CRE | USearch binary HNSW | 1.90 [1.46, 2.46] | yes / no; yes / no | +0.0019 | −0.0005 | <10⁻⁴ | pass |
| Intel | Quora | bge | SVS Vamana LeanVec | **0.59** [0.03, 0.68] | yes / yes; yes / yes | +0.0039 | +0.0018 | <10⁻⁴ | pass |
| Intel | Quora | jina | FAISS binary HNSW | 2.42 [1.98, 3.16] | yes / yes; yes / yes | +0.0008 | −0.0009 | <10⁻⁴ | pass |
| AMD | FiQA | bge | FAISS IVF-PQ fast scan | **0.69** [0.68, 0.71] | yes / no; yes / yes | −0.0013 | −0.0061 | 0.0650 | descr. |
| AMD | FiQA | jina | hnswlib | **0.84** [0.82, 0.86] | yes / yes; no / no | +0.0092 | +0.0012 | <10⁻⁴ | pass |
| AMD | Quora | CRE | USearch binary HNSW | 2.90 [2.85, 2.94] | yes / no; yes / no | +0.0019 | −0.0005 | <10⁻⁴ | pass |
| AMD | Quora | bge | FAISS RaBitQ-HNSW | 1.24 [1.21, 1.31] | yes / yes; no / no | +0.0077 | +0.0049 | <10⁻⁴ | pass |
| AMD | Quora | jina | FAISS binary HNSW | 3.22 [0.71, 3.29] | yes / yes; yes / yes | +0.0008 | −0.0009 | <10⁻⁴ | pass |
| Graviton4 | FiQA | bge | FAISS IVF-PQ fast scan | 1.41 [1.31, 1.45] | yes / no; yes / no | +0.0005 | −0.0048 | 0.0200 | descr. |
| Graviton4 | FiQA | jina | FAISS HNSW float32 | 1.86 [1.78, 1.90] | yes / yes; no / no | +0.0023 | +0.0000 | <10⁻⁴ | pass |
| Graviton4 | Quora | CRE | FAISS binary HNSW | 1.56 [0.02, 1.82] | yes / no; yes / no | +0.0005 | −0.0019 | <10⁻⁴ | pass |
| Graviton4 | Quora | bge | FAISS binary HNSW | **0.75** [0.11, 0.81] | yes / yes; yes / yes | +0.0035 | +0.0014 | <10⁻⁴ | pass |
| Graviton4 | Quora | jina | FAISS binary HNSW | 2.02 [0.02, 2.22] | yes / yes; yes / yes | +0.0008 | −0.0009 | <10⁻⁴ | pass |

## 7.4 Where the cascade loses

The losses bound what the results support, so we list all of them here, one per item.

- **Small corpora.** On the small code sets (7k to 22k vectors) the dev-fastest library, usually FAISS binary flat with its default heap selection (Section 6.2), is faster in 23 of 33 cells, with ratios down to 0.37 (exploratory). At this size the scan is cheap, so a fixed per-query cost decides; which part of ours dominates, the int8 stage, the JavaScript orchestration or the metadata reads, is not established.
- **Small candidate budgets.** In 96 of 315 generator-comparison cells with *C* ≤ 200, only library generators, mostly float32 graphs, keep 99% of exact quality (Section 7.1).
- **Specific libraries at scale.** On Quora with bge-base-en-v1.5, SVS Vamana LeanVec on Intel and FAISS binary HNSW on Graviton4 are faster than ours at *f* = 0.99, and SVS is also faster on FiQA on Intel (exploratory; SVS runs on Intel only).
- **Quality on FiQA.** Ours has no operating point with CodeRankEmbed at *f* = 0.99, non-inferiority with bge-base-en-v1.5 fails on Intel, and the two other FiQA–bge pairs had too little power to be confirmatory. With 259 held-out queries, the data do not show a loss larger than *δ*, but they do not exclude one (Section 7.3).
- **Quality on CQADupStack.** In the replication, non-inferiority failed on all three CPUs, and our point does not meet 99% of exact quality by the bound (Section 5.5).
- **Memory and build.** At 1M vectors on Intel our process holds 3.8 GiB, more than 15 of the 16 library points (1.1–4.1 GiB). Our single-threaded build took 5.6 hours with a peak of 15.7 GB, and every library build took less wall time on 16 threads (Appendices I and J).
- **Main-study tail latency.** Over the main-study cells (7k to 1M vectors), the geometric mean ratio at the 99th percentile is 0.55, against 1.07 at the median, so our slowest queries are relatively slower than the libraries'. The cause is not established. In the replication, with the fault rule, the ratio was 1.65.
- **The page cache.** With its default memory-mapped index, our cascade depends on the page cache: in the main study 404 of our 14,902 timed rounds were slow, all on Quora and GCSN-1M, and none of the 95,040 library rounds was. Section 5.4 gives the mechanism and the preload option, which removes the dependence at 5.4% more query time; on a developer's laptop, where other programs evict pages, the mapped default keeps this loss.
- **The grid floor.** On CQADupStack the libraries sat at the lowest effort of the shared grid, so the pre-registered ratios on AMD and Graviton4 overstate our advantage by about 1.2× (Section 5.2).

**Covers:** Section 7, "Scale regimes (7k to 1M vectors) and costs" — introductory caveats, 7.1 Generator comparison, 7.2 Pipeline comparison by size band (Table 6, Figure 5), 7.3 Primary quality tests (Table 7 and re-test of the dev points), and 7.4 Where the cascade loses.
