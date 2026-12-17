> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# E Generator comparison per CPU

**In one sentence:** At C = 400, H = 100 and smaller declared effort, one of the authors' two generators is fastest in all 34 of 34 (CPU, set) cells among generators keeping at least 99% of exact quality — and remains fastest in 21 of 21 AWS cells even after removing the estimated scalar-rescoring speed difference.

## Key points
- The slice uses one budget (C = 400, H = 100), smaller declared effort, CodeRankEmbed on the code sets and bge-base-en-v1.5 on the BEIR sets, with the same int8 screen and float16 rescoring for every generator, so retained quality depends on the generator only through its 400 candidates.
- Every graph generator and every flat scan keeps at least 98.4% of exact quality on every set and CPU in this slice (lowest values: our walk 99.3%, our scan 99.7%, FAISS binary HNSW 98.7%, USearch binary HNSW 98.4%), whereas the partition generators do not at smaller effort: FAISS RaBitQ-IVF keeps 57–92% and ScaNN 23–100%.
- Among generators keeping at least 99%, one of our two generators is the fastest in all 34 of 34 (CPU, set) cells, and the next such generator takes 1.5 to 6.4× as long (geometric mean 3.0×).
- The rescoring-speed part of the margin was estimated and removed: one rescored vector costs a median 0.49 µs in ours versus 1.03 µs in the shared C++ path on Intel (2.1×; 4.1× on AMD, 2.1× on Graviton4), after which ours is still fastest in 21 of 21 cells on the three AWS CPUs, with the next generator at least 1.34× as long (geometric mean 2.33×).
- Over the full grid of 706 cells in which at least one generator keeps 99%, whenever one of our generators keeps 99% it is the fastest generator that does (0 exceptions), but in 123 cells only library generators keep 99% — 96 of 315 cells with C ≤ 200, 21 of 202 at C = 400 and 6 of 189 at C = 1000.
- Those 123 exceptions mostly pair a code set with bge-base-en-v1.5, or FiQA with CodeRankEmbed, where the 512-bit sign codes rank the true neighbours too low for a small candidate budget and the float32 graphs (hnswlib, FAISS HNSW), whose candidates come from full-precision distances, keep 99% where ours do not.
- Our exact scan is the faster of our two generators up to 22k vectors on every CPU; the walk is faster on FiQA and GCSN-140k on the x86 CPUs and M3 Max (0.6–0.9 of the scan's time), slower on Graviton4 (1.4×), and is the only one of ours running above 150k vectors.

---
## One budget, one model per set kind

Figure 6 and Tables 22–26 show the generators at C = 400, H = 100, each at its smaller declared effort (ef = C for graphs in the tables), with CodeRankEmbed on the code sets and bge-base-en-v1.5 on the BEIR sets. Under the same int8 screen and the same float16 rescoring, retained quality depends on the generator only through its 400 candidates.

In this slice every graph generator and every flat scan keeps at least 98.4% of exact quality on every set and CPU. The two partition generators do not at their smaller effort:

| Generator | Lowest / range of retained exact quality in this slice |
|---|---|
| Our walk (lowest value) | 99.3% |
| Our scan (lowest value) | 99.7% |
| FAISS binary HNSW (lowest value) | 98.7% |
| USearch binary HNSW (lowest value) | 98.4% |
| FAISS RaBitQ-IVF | 57–92% |
| ScaNN | 23–100% |

Among the generators that keep at least 99%, one of our two generators is the fastest in all 34 of 34 (CPU, set) cells, and the next such generator takes 1.5 to 6.4× as long (geometric mean 3.0×).

## The scalar-rescoring estimate

Part of this margin is a faster implementation of the shared steps (Appendix B.8). From the change in time between H = 50 and H = 1000 at C = 1000, where the candidates are fixed, one rescored vector costs a median 0.49 µs in ours and 1.03 µs in the shared C++ path on Intel (2.1×), 4.1× on AMD and 2.1× on Graviton4.

With the rescoring difference removed by this per-vector estimate, on the three AWS CPUs ours is still the fastest in 21 of 21 cells, and the next generator takes at least 1.34× as long (geometric mean 2.33×). The int8 screen difference is not removed, so the generator margin alone is smaller still.

The post-freeze stage clocks measure the shared stages directly: they took a median 79 µs in our implementation and 206 µs in the libraries' C++ path on Intel (2.6×), 3.1× on AMD and 1.6× on Graviton4. The source states: "The estimated gap is real and of that size. The post hoc runs with common SIMD kernels remove it (Section 6.3)."

## Every model, budget and effort

Over the full grid (706 cells of CPU, set, model and budget in which at least one generator keeps 99%), whenever one of our generators keeps 99%, it is the fastest generator that does, with 0 exceptions. In 123 cells, however, only library generators keep 99%:

| Budget | Cells where only library generators keep 99% |
|---|---|
| C ≤ 200 | 96 of 315 |
| C = 400 | 21 of 202 |
| C = 1000 | 6 of 189 |

Most of these pair a code set with bge-base-en-v1.5, or FiQA with CodeRankEmbed. There the 512-bit sign codes rank the true neighbours too low for a small candidate budget, and the float32 graphs (hnswlib, FAISS HNSW), whose candidates come from full-precision distances, keep 99% where ours do not.

Across the full grid, the lowest retained quality at C = 400, H = 100 is 95.2% for our walk, 97.1% for our scan, 94.6% for FAISS binary HNSW, 97.9% for hnswlib and 11.3% for ScaNN.

## Generator speed

Our exact scan is the faster of our two generators up to 22k vectors on every CPU (the walk takes 1.2–1.6× as long). On FiQA and GCSN-140k the walk is faster on the x86 CPUs and the M3 Max (0.6–0.9 of the scan's time) and slower on Graviton4 (1.4–1.4×); above 150k vectors only the walk runs.

The library binary graphs (FAISS binary HNSW, USearch binary HNSW) take 1.9–7.3× as long as our walk at the same budget. This compares the generators as built and configured here: graph density, adaptive effort, page policy and shared-step speed all differ (Appendix B.8). Section 6.1 compares them at equal settings.

On the smallest set, the post-freeze stage clocks show that FAISS binary flat takes 2.8 to 4.9× as long as our scan to generate candidates, for the same exact Hamming scan of the same codes, on the three AWS CPUs; Section 6.2 measures how much of the gap its default heap selection accounts for.

## The int8 screen

With our walk at C = 400, rescoring all 400 candidates (H = C; the int8 scores are still computed and sorted, but no candidate is removed) takes a median 1.7× as long as screening to H = 100 (10th–90th percentile 1.3–1.9 over 126 CPU–set–model–effort cells), and retained quality changes by −0.0001 to +0.0001.

This measures the cost of rescoring 400 instead of 100 vectors, not the cost of the int8 stage itself, which no arm of the main study removes; the post hoc bypass of Section 6.3 measures it. The full grid (every budget and both efforts, every set and model) is in `RESULTS-paper.md` in the release.

## Figure 6 and Tables 22–26: per-CPU generator comparison

Figure 6 plots, per CPU, µs per query of each generator plus the shared int8 screen and rescoring (each in its own implementation) at C = 400, H = 100, smaller declared effort, one model per set kind:

![Figure 6 panel](images/source-p34-1.png)

![Figure 6 panel](images/source-p34-2.png)

![Figure 6 panel](images/source-p34-3.png)

![Figure 6 panel](images/source-p34-4.png)

![Figure 6 panel](images/source-p34-5.png)

Figure 6 caption: "Our generator is fastest on every set and CPU. Generator comparison, held-out, per CPU: µs per query of each generator plus the shared int8 screen and rescoring (each in its own implementation), C = 400, H = 100, smaller declared effort, one model per set kind. One column per set, ordered by size; the columns are not a scaling curve. ScaNN and the partition generators keep far less than 99% of exact quality at this effort (Tables 22–26); FAISS RaBitQ is in the tables only."

Tables 22–26 repeat this held-out comparison per CPU — Intel (Granite Rapids), AMD (Zen 5), Graviton4, the EPYC Milan VM and the M3 Max. In each table every generator feeds the same int8 screen and full-vector rescoring at C = 400, H = 100 at its smaller declared effort (ef = C for graphs); cells give µs per query and, in brackets, the retained share of exact quality, with one model per set kind (CodeRankEmbed for code, bge-base-en-v1.5 for BEIR). An empty cell means the generator does not run on that machine or was not planned there. The per-CPU pattern in the tables matches Figure 6: our generators lead among those keeping at least 99%, while ScaNN and FAISS RaBitQ-IVF fall well below 99% at this effort (FAISS RaBitQ-IVF keeps 57–92% and ScaNN 23–100% of exact quality in this slice).

**Covers:** Appendix E, "Generator comparison per CPU" — Figure 6 and Tables 22–26 (per-CPU held-out generator comparison at C = 400, H = 100).
