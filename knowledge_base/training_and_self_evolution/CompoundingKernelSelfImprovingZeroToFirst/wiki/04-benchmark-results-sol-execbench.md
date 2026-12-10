[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmark Results on SOL-ExecBench (#1 as of 2026-11-11)
**In one sentence:** As of 2026-11-11 the run ranks #1 on the public L1, L2 and Quantization boards with every one of the 235 problems marked correct, 89 of 209 public-board problems at per-problem #1 (193 in top 10), and a 4.40× geometric-mean speedup over the benchmark baseline.
## Key points
- As of 2026-11-11, the run ranks #1 on the public L1, L2 and Quantization boards, and every one of the 235 problems has a kernel the site marks correct.
- First held #1 on Quantization (2026-10-20), then L1 (2026-10-27), then L2 (2026-10-29), each time when that board's rows were made public; held #1 on L1 since then apart from a short loss on 2026-11-07.
- Held #1 on both L1 and L2 from 2026-10-29 to 2026-11-07; other teams moved ahead on L2 on 2026-11-07 and on Quantization on 2026-10-27 and 2026-11-08 while "our public scores did not drop," and #1 on L2 and Quantization was retaken when more rows were made public late on 2026-11-10 (UTC).
- Official board means (public boards, 2026-11-11): L1 0.823339 (94 problems, 35 per-problem #1, 84 top 10, 4.04× speedup), L2 0.819260 (82 problems, 39 #1, 76 top 10, 3.62×), Quantization 0.909670 (33 problems, 15 #1, 33 top 10, 9.19×); 209 public-board problems total: 89 #1, 193 top 10, 4.40×.
- Kernels are 4.40× faster than the benchmark baseline t_b over the 209 public-board problems (geometric mean; median 3.78×; site timing of public rows); most problems sit 2–10×, 39 run at least 10× faster, 2 at least 100×, max L1/094 at 1062×, and 2 end slower than baseline.
- Most gain came early: from ~1% of run time to end of data window L1 rose 0.747→0.893, L2 0.682→0.899, Quantization 0.835→0.938, FlashInfer 0.750→0.853, with 73–85% of each board's rise in the first 15% of run time (first 2% of candidates delivered 81% of gain by candidate count).
- Final kernels are large hand-level Blackwell code (214/235 CUDA C++, 13 CuTe DSL, 6 Triton, 2 mixed; 221 exceed 1,000 lines, median ~7,000; 77% name tcgen05, 72% issue TMA copies, 94% contain inline PTX, none uses Hopper's wgmma), with weak spots in plain GEMM/MLP and full layers, 16/209 outside top 10, and two slower-than-baseline cases: L2/037 (0.30×) and L1/030 (0.96×).
---
## #1 ranks and timeline
**Covers:** §4 opening (2026-10-20 to 2026-11-11)

> "As of 2026-11-11, we rank #1 on the public L1, L2 and Quantization boards. Every one of the 235 problems has a kernel that the site marks correct."

- "A collection board ranks teams by mean SOL score over the collection. A per-problem #1 means our public row tops that problem's own board, which is a separate ranking (§2)."
- Timeline: "We first held #1 on Quantization (2026-10-20), then on L1 (2026-10-27), then on L2 (2026-10-29), each time when we made that board's rows public."
- "We have held #1 on L1 since then, apart from a short loss on 2026-11-07. We held #1 on both L1 and L2 from 2026-10-29 to 2026-11-07."
- "Other teams moved ahead of us on L2 on 2026-11-07, and on Quantization on 2026-10-27 and 2026-11-08. Our public scores did not drop. We took back #1 on L2 and Quantization when we made more of our rows public late on 2026-11-10 (UTC)."

## Official results by board (Table 4)
**Covers:** Table 4 + surrounding text (public boards at 2026-11-11)

Table 4. Official results by board. "Ranks and public SOL means come from the public boards at 2026-11-11, and per-problem counts from the per-problem boards at the same date. Board screenshots are in Appendix L."

| Board | Problems | Our rank | SOL mean | #1 | Top 10 | Speedup vs t_b (site, ×) |
|---|---|---|---|---|---|---|
| L1 | 94 | #1 | 0.823339 | 35 | 84 | 4.04 |
| L2 | 82 | #1 | 0.819260 | 39 | 76 | 3.62 |
| Quantization | 33 | #1 | 0.909670 | 15 | 33 | 9.19 |
| Public boards | 209 | — | — | 89 | 193 | 4.40 |

- "Speedup is the geometric mean over problems of the site-timed speedup over the benchmark's baseline t_b, timed by the site on our public rows as of 2026-11-11. The table covers the three boards we submitted to."
- "Our kernels are 4.40× faster than the benchmark's baseline over the 209 public-board problems (geometric mean; median 3.78×; site timing of our public rows). The board standing comes from breadth: we are #1 on 89 of 209 problems and in the top 10 on 193 (Figure 1)."

## Speedups are broad, not driven by outliers (§4.2)
**Covers:** §4.2 + Figure 4

- "Most problems sit between 2× and 10×. A handful of extreme speedups do not drive the mean."
- "Figure 4 plots one speedup per problem, on the same basis, as one beeswarm per board. The board geometric means are 4.04× (L1), 3.62× (L2) and 9.19× (Quantization). 39 problems run at least 10× faster than t_b, and 2 run at least 100× faster. The maximum is L1/094 at 1062×. Two problems end slower than the baseline (§4.4)."
- Figure 4 caption: "Our kernels are 4.40× faster than the official baseline over the 209 problems (median 3.78×). Each dot is one problem and each tick a board's geomean. Site timing of our public rows, as of 2026-11-11."
- Local reference: "On our pods, the kernels as of 2026-11-10 are 11.2× faster than torch.compile (default mode). For the same kernels, the site-basis speedup was 4.47× on that date."
- "The gap between the two has two causes. The pod clock reads fast (about 1.19×), and torch.compile is a slower baseline than t_b (about 2.11×). The benchmark's baseline is the comparison that counts."

## Most gains came early (§4.3)
**Covers:** §4.3 + Figure 5

- "Most of the gain came early in the run, and the search kept improving after that at a falling rate."
- "Figure 5 plots each board's climb as its mean best local SOL against the share of the run's time. From the first data point (about 1% of the run's time) to the end of the data window, L1 rose from 0.747 to 0.893, L2 from 0.682 to 0.899, Quantization from 0.835 to 0.938 and FlashInfer from 0.750 to 0.853."
- "In the first 15% of the run's time, each board gained 73–85% of its rise."
- "Counted by evaluated candidates instead (Figure 14 in Appendix F; gain is a problem's best local SOL so far minus that of its first correct kernel, pooled over all 235 problems), the first 2% of candidates delivered 81% of the gain."
- "The median problem gained 0.27 local SOL on L1, 0.39 on L2 and 0.25 on Quantization. The late tail is small in SOL, but it decided many per-problem ranks."
- "Candidate counts follow difficulty, not payoff. Across problems, the rank correlation between a problem's correct candidates and its gain is −0.36 (Spearman, 235 problems). Hard problems with little room left absorbed many tries, and later in the run child slots moved toward problems close behind #1 (Limitations, §9)."
- "The candidate axis therefore shows what the gain cost. It does not show that more tries on one problem buy more gain there."
- Figure 5 caption: "Most of each board's rise came in the first 15% of the run: 73–85% of the rise in mean best local SOL. Local scores on our B200 pods, not official scores."

## Blackwell-native kernels, and where we lag (§4.4)
**Covers:** §4.4

- "The final kernels are large, hand-level Blackwell code, not library wrappers. By declared language, 214 of 235 are CUDA C++, 13 are CuTe DSL, 6 are Triton and 2 are mixed."
- "All 78 per-problem #1s of 2026-11-10 are CUDA C++ or CuTe DSL."
- "221 kernels exceed 1,000 lines, and the median is about 7,000."
- "By a text match on the source, 77% name tcgen05 tensor-core instructions, 72% issue TMA copies and 94% contain inline PTX. None uses Hopper's wgmma. These counts come from searching the source text, so they show what the code contains, not what runs when the site times it."
- "Where we fall short: plain GEMM/MLP work and full layers are furthest from SOL (Table F2)."
- "16 of the 209 public problems sit outside the top 10 (10 on L1, 6 on L2). Two problems end slower than the baseline: L2/037 (0.30×) and L1/030 (0.96×)."
- "Of the 209 public problems, 21 are below 1.5×. All 21 are on L1 or L2, with a mean site SOL of 0.61 against 0.86 for the rest."
- "The worst case is partly self-imposed. On L2/037 a code review rejected a library fallback that had passed every automatic check (§3.6)."

## Systems-lessons fragment in chunk (§5–§5.1, truncated)
**Covers:** §5 intro + §5.1 partial (chunk ends mid-figure)

- Chunk continues: "These four lessons are about running over a thousand agent sessions at once. Each lesson follows challenge → intervention → measured impact → lesson."
- §5.1 heading in chunk: "More Agents Does Not Mean More Experiments" — "One warm restart raised evaluated candidates per hour 3.6×."
- Challenge/intervention fragment: GPUs "only about 13% busy" with "about five calls per GPU waiting"; "builds moved out of the lock, shell start fell to milliseconds, profiling became optional"; "evaluated candidates per hour rose 3.6× and lock time per landed candidate fell 71%." Full lesson belongs to chunk 05's page; recorded here only because present in this chunk body.
