[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Ablation: Added Instruction, Sibling Sharing, Design-Switch — Plus Results vs torch.compile
**In one sentence:** An added "try a structural change" instruction showed no effect on plateaued runs (a screening null), sharing sibling designs showed no gain on FlashInfer-Bench, a design-switch mode made stuck runs switch families but with inconclusive score effect, while the final kernels are 11.2× faster than torch.compile with most gain coming early.
## Key points
- Added structural-change instruction on 4 stuck runs (on/off arms, one replicate each, 210 min relaunch): pre-registered on-minus-off scores of −0.23%, +0.05%, −0.03% and −0.30%, judged a screening null because almost no structural changes occurred in either arm.
- Sharing sibling designs on FlashInfer-Bench (26 problems, 24 with robust best in both arms, ~1 day, one replicate): sharing better on 9, control better on 15 by robust-best local SOL — no gain, left off.
- Design-switch mode on FlashInfer-Bench (4 vs 4 matched runs, short window): 77.8% vs 3.6% of directed children switched design family, but the score effect was inconclusive; kept on FlashInfer-Bench and judged by score trend.
- Against torch.compile (default mode, local timing on B200 pods, kernels as of 2026-11-10): 11.2× geomean faster (11.19× over 235 problems) — L1 7.60× (94), L2 12.90× (82), Quantization 30.26× (33), FlashInfer-Bench 8.20× (26).
- Gain came early: first 2% of evaluated candidates brought 81% of the gain, first 15% brought 93% (pooled best-local-SOL minus first-correct-kernel gain).
- SOL tracks speedup (Spearman 0.91 across 209 problems); Quantization is closest to speed-of-light (mean SOL 0.909, 64% ≥ 0.9) while L1/L2 have longer low tails (means 0.815/0.817).
- By problem type, plain GEMM/projection/MLP (mean SOL 0.766) and full layer/block (0.772) are furthest from SOL; attention holds the largest share (34%) of the total (1 − SOL) gap.
- Agents wrote Blackwell-native code: e.g. tcgen05 instructions 77%, TMA copy 72%, inline PTX 94%, PDL 93% across all 235 best kernels; 45% raw CUDA+PTX only; 74 of 78 per-problem #1s are CUDA C++ and 4 are CuTe DSL.
---
## Added instruction to try a structural change
**Covers:** chunk lines 3–7 (E.4 tail)

> "Question. Does an added instruction to try a structural change help runs that have plateaued? Setup. A final-run snapshot; 4 stuck runs, on and off arms, one replicate each, a fresh relaunch in both arms; 210 min. Measure and result. Pre-registered score, on minus off: −0.23%, +0.05%, −0.03% and −0.30%. Confounds and scope. The manipulation check failed: almost no structural changes happened in either arm, so the test is a screening null."

## E.5 Sharing sibling designs on FlashInfer-Bench
**Covers:** chunk lines 9–14

> "Question. Does showing a run the designs of its sibling runs help? Setup. The final run; 26 FlashInfer-Bench problems, 24 with a robust best in both arms; about a day; one replicate. Measure and result. Robust-best local SOL, paired: sharing better on 9, control on 15. Confounds and scope. One replicate. No gain; left off."

## E.6 Stuck detection and design-switch mode on FlashInfer-Bench
**Covers:** chunk lines 16–21

> "Question. Does a design-switch mode make stuck runs try another design family? Setup. Late in the final run; 4 vs 4 matched runs; a short window. Measure and result. 77.8% vs 3.6% of directed children switched design family; the score effect was inconclusive. Confounds and scope. Short window and small n. Kept on FlashInfer-Bench and judged by its score trend."

## F. More results — against torch.compile and early gain
**Covers:** chunk lines 23–73

- "Figure 13 gives each board's speedup over torch.compile (default mode); §4.2 explains why it differs from the speedup over the benchmark's baseline. Figure 14 gives the climb against evaluated candidates."
- "Against torch.compile, the kernels are 11.2× faster (geomean, local timing). Best kernel per problem, speedup over torch.compile on our B200 pods (local timing), by board":

| Board | Speedup | Problems |
|---|---|---|
| L1 | 7.60× | 94 |
| L2 | 12.90× | 82 |
| Quantization | 30.26× | 33 |
| FlashInfer-Bench | 8.20× | 26 |
| All 235 | 11.19× geomean | 235 |

- "Figure 13. Against torch.compile, our kernels are 11.2× faster (geomean over 235 problems). Local timing on our B200 pods, kernels as of 2026-11-10; each tick is a board's geomean."
- "Figure 14. Most of the gain also came early in candidates: the first 2% brought 81% of it, the first 15% brought 93%. Gain is the best local SOL so far minus the first correct kernel's, pooled; log x."

## F. SOL tables, forward/backward, languages, code patterns
**Covers:** chunk lines 75–151

- Tables use site scores of best kernel per problem (kernels as of 2026-10-31), "therefore not the public board scores of §4"; counts use public rows as of 2026-11-11; per-problem #1s use kernels/boards as of 2026-11-10.
- "SOL follows the speedup. Across the 209 problems of the three boards we submitted to, SOL and speedup over the baseline rank the problems in almost the same order (Spearman 0.91), since a kernel exactly as fast as the baseline scores 0.5 on a workload."

Table F1 — SOL of best kernel per problem, by board:

| Board | Problems | Mean | Median | p25–p75 | ≥ 0.9 |
|---|---|---|---|---|---|
| L1 | 94 | 0.815 | 0.844 | 0.743–0.915 | 31% |
| L2 | 82 | 0.817 | 0.831 | 0.719–0.930 | 38% |
| Quantization | 33 | 0.909 | 0.920 | 0.866–0.967 | 64% |
| All three | 209 | 0.830 | 0.856 | 0.756–0.929 | 39% |

Table F2 — by problem-name keywords (first match in footnote order):

| Type | Problems | Mean SOL | Median SOL | SOL < 0.8 | Share of gap |
|---|---|---|---|---|---|
| GEMM, projection, MLP | 19 | 0.766 | 0.767 | 13 | 13% |
| Full layer or block | 27 | 0.772 | 0.746 | 15 | 17% |
| Attention | 63 | 0.810 | 0.841 | 24 | 34% |
| Normalization | 8 | 0.818 | 0.844 | 3 | 4% |
| Elementwise and other | 11 | 0.844 | 0.907 | 4 | 5% |
| RoPE, position, embedding | 22 | 0.865 | 0.909 | 6 | 8% |
| Convolution | 6 | 0.871 | 0.859 | 0 | 2% |
| Scan, SSM, recurrence | 17 | 0.886 | 0.902 | 3 | 5% |
| MoE and routing | 36 | 0.887 | 0.911 | 7 | 11% |

- "Share of gap" is the type's part of (1 − SOL) over the 209 problems.
- Forward/backward: "In L2, the 21 backward problems score lower than the 61 forward ones (mean SOL 0.77 against 0.83). In L1 it is the other way round: 0.85 for the 25 backward problems and 0.80 for the 69 forward ones."
- Languages: "Of the 78 per-problem #1s of 2026-11-10, 74 are CUDA C++ and 4 are CuTe DSL. About 45% of the kernels are raw CUDA and PTX (Table F3); about 31% call a library somewhere, most often on the large L2 layer problems."

Table F3 — share of the 235 best kernels whose source contains each pattern:

| Technique | L1 | L2 | Quant. | FlashInfer | All 235 |
|---|---|---|---|---|---|
| tcgen05 instructions named | 60% | 98% | 94% | 54% | 77% |
| tcgen05.mma in code | 52% | 94% | 88% | 46% | 71% |
| TMEM allocated | 54% | 95% | 94% | 46% | 73% |
| TMA tensor copy | 53% | 94% | 88% | 54% | 72% |
| 2-SM MMA (cta_group::2) | 47% | 80% | 73% | 31% | 60% |
| Thread-block clusters | 68% | 88% | 88% | 85% | 80% |
| mbarrier | 76% | 95% | 97% | 81% | 86% |
| Warp-specialized register split (setmaxnreg) | 17% | 30% | 58% | 19% | 28% |
| Older mma.sync path | 27% | 52% | 6% | 69% | 37% |
| Hopper wgmma | 0% | 0% | 0% | 0% | 0% |
| Inline PTX | 86% | 99% | 97% | 100% | 94% |
| Raw CUDA and PTX only | 49% | 38% | 42% | 58% | 45% |
| PDL (programmatic dependent launch) | 86% | 98% | 97% | 96% | 93% |
| CUDA graph API | 50% | 63% | 64% | 12% | 52% |
| CUTLASS or CuTe C++ include | 24% | 32% | 45% | 23% | 30% |
| cuBLAS or cuBLASLt call | 15% | 39% | 3% | 4% | 20% |
| ATen or torch op call | 12% | 22% | 9% | 12% | 15% |
| FP8 types | 2% | 6% | 100% | 4% | 17% |
| FP4 / NVFP4 types | 0% | 1% | 45% | 0% | 7% |
| CuTe DSL | 11% | 2% | 6% | 12% | 7% |
| Triton | 7% | 0% | 3% | 4% | 4% |

## G. Case-study details (fragment only)
**Covers:** chunk lines 153–159

- Chunk ends mid-table: "Table G1 lists the milestones of each case. Local timings are from our B200 pods against the official baseline; site values are the official site's. Times are shares of the final run's time (0% = launch, 100% = end of the data window); 'later' means after that window." Full case milestones are outside this chunk.
