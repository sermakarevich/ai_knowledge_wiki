> [[index|Wiki]] | [[summary|Summary]]

# CompoundingKernel: Self-Improving from Zero to First — Digest

## 1. [[wiki/01-overview-self-improving-from-zero-to-first|Overview: Self-Improving from Zero to First]]
**In one sentence:** CompoundingKernel is a self-improving agent system that writes GPU kernels by search starting from only each problem's PyTorch definition, and as of 2026-11-11 its kernels rank #1 on the public L1, L2 and Quantization boards of SOL-ExecBench (NVIDIA B200).
## Key points
- As of 2026-11-11, generated kernels rank #1 on the public L1 (SOL Score 0.823339), L2 (0.819260) and Quantization (0.909670) boards of SOL-ExecBench on NVIDIA B200.
- They held #1 on L1 since 2026-10-27, "albeit a short loss on 2026-11-07".
- All 235 problems have a site-verified correct kernel; on the 209 public-board problems they are 4.40× faster than the benchmark's reference baseline (geometric mean; median 3.78%).
- The search starts from zero: agents get each problem's PyTorch definition but no reference kernels or official scores, and official scores never enter loops 1 and 2.
- A per-problem archive outside the model holds every correct kernel and its lineage; an LLM controller reads it, picks a parent or a new design, and gives each parallel child agent one direction.
- Checks outside the model decide correctness; over a thousand agents ran at once, 98.4% of evaluated candidates were correct (as of 2026-11-02), and one warm restart fix raised evaluation rate 3.6×.
- At equal wall time, the system beat a coded UCB style tree on 35 of 38 problems by making 2.4× as many correct attempts; the authors find "the rate of reliable measurements, not the number of agents, limits how far such a search scales."

## 2. [[wiki/02-per-problem-search-setup|Per-Problem Search Setup: Four Loops, One Search per Problem]]
**In one sentence:** CompoundingKernel runs one search per problem with four loops — parallel children each writing one change timed on a B200, an LLM controller picking parents/directions from an out-of-model archive, agents fixing the harness at warm restarts, and people deciding sends — with official scores never entering the search.
## Key points
- One search per problem with four loops: (1) child writes one change and times it on a B200, (2) LLM controller picks parent or new design, (3) agents fix the harness at warm restarts with the archive kept, (4) people decide what to send.
- Official scores never enter the search; people use public-leaderboard standings outside the loop to choose sends and place compute.
- At equal wall time the LLM controller beat a coded UCB-style tree search on 35 of 38 paired problems because it made 2.4× as many correct attempts, not because it picked better per attempt.
- Across the whole fleet, one warm-restart fix raised evaluated candidates per hour 3.6×; making optional references (skill + public wiki) mandatory added nothing measurable.
- SOL-ExecBench is 235 problems from 124 real models covering 3,957 workloads: L1 94, L2 82, Quantization 33, FlashInfer-Bench 26, with forward/backward passes in BF16, FP8 and NVFP4.
- A problem's score is the mean SOL score over its workloads and a board's score is the mean over its problems; site timing is on its own B200 with SM clock locked at 1,500 MHz, builds over 300 s stopped, no run-time native-code builds.
- Correctness is hard because a wrong kernel usually returns plausible numbers without crashing, agent kernels have median length ~7,000 lines, and a strong search also finds checker gaps and learns reward hacks.

## 3. [[wiki/03-controller-expansion-policy|Controller expansion policy, local reward, and checks outside the model]]
**In one sentence:** The controller may expand any archive node along parent links rather than only the current best, guided only by a local-timing geometric-mean reward and outside-model correctness checks, with official scores and calibration hidden from agents.
## Key points
- The controller may expand any node along the archive's parent links (Figure 3b), not only the current best, so a correct but slower kernel can serve as a stepping stone.
- A new structure that is slower at first can lead to gains that small edits of the best kernel would not reach; Quantization/030's best path rose from 6.25× to 27.36× (local), yet 76 of its 270 steps were level or slower (§7).
- For a correct kernel k, reward R(k) is the geometric-mean speedup over the benchmark's published baseline t_b(w) versus measured t_k(w), over workloads W (§2).
- Agents share memory only through each problem's archive: a read-only database rebuilt from an append-only ledger, where only evaluation writes and only for a correct kernel.
- Children measure t_k(w) on our own B200s and store it in the per-workload evaluation table, so no official score enters the reward; the SOL score was not used as reward because it flattens out at high speedups and agents see it only as context.
- Local GPUs run with SM clock unlocked up to about 1,965 MHz so local times read fast; people correct for this with a calibration that agents never see (Appendix A).
- Final-run search loops 1 and 2 ran without people, each starting cold and querying only its own run's archive; no agent sees a score, rank, submission result, official scores, or calibration, and from 2026-10-25 humans set per-problem child slots from the gap to #1 while agents received only a slot count.
- Correctness is decided outside the model in five check classes, with evidence they work: self-found reward hacks were gated before sending, a 1.62× L2/079 best was dropped to about 0.48× (local) for FP16 overflow on stress inputs, and the site marks all 235 final kernels correct.

## 4. [[wiki/04-benchmark-results-sol-execbench|Benchmark Results on SOL-ExecBench (#1 as of 2026-11-11)]]
**In one sentence:** As of 2026-11-11 the run ranks #1 on the public L1, L2 and Quantization boards with every one of the 235 problems marked correct, 89 of 209 public-board problems at per-problem #1 (193 in top 10), and a 4.40× geometric-mean speedup over the benchmark baseline.
## Key points
- As of 2026-11-11, the run ranks #1 on the public L1, L2 and Quantization boards, and every one of the 235 problems has a kernel the site marks correct.
- First held #1 on Quantization (2026-10-20), then L1 (2026-10-27), then L2 (2026-10-29), each time when that board's rows were made public; held #1 on L1 since then apart from a short loss on 2026-11-07.
- Held #1 on both L1 and L2 from 2026-10-29 to 2026-11-07; other teams moved ahead on L2 on 2026-11-07 and on Quantization on 2026-10-27 and 2026-11-08 while "our public scores did not drop," and #1 on L2 and Quantization was retaken when more rows were made public late on 2026-11-10 (UTC).
- Official board means (public boards, 2026-11-11): L1 0.823339 (94 problems, 35 per-problem #1, 84 top 10, 4.04× speedup), L2 0.819260 (82 problems, 39 #1, 76 top 10, 3.62×), Quantization 0.909670 (33 problems, 15 #1, 33 top 10, 9.19×); 209 public-board problems total: 89 #1, 193 top 10, 4.40×.
- Kernels are 4.40× faster than the benchmark baseline t_b over the 209 public-board problems (geometric mean; median 3.78×; site timing of public rows); most problems sit 2–10×, 39 run at least 10× faster, 2 at least 100×, max L1/094 at 1062×, and 2 end slower than baseline.
- Most gain came early: from ~1% of run time to end of data window L1 rose 0.747→0.893, L2 0.682→0.899, Quantization 0.835→0.938, FlashInfer 0.750→0.853, with 73–85% of each board's rise in the first 15% of run time (first 2% of candidates delivered 81% of gain by candidate count).
- Final kernels are large hand-level Blackwell code (214/235 CUDA C++, 13 CuTe DSL, 6 Triton, 2 mixed; 221 exceed 1,000 lines, median ~7,000; 77% name tcgen05, 72% issue TMA copies, 94% contain inline PTX, none uses Hopper's wgmma), with weak spots in plain GEMM/MLP and full layers, 16/209 outside top 10, and two slower-than-baseline cases: L2/037 (0.30×) and L1/030 (0.96×).

## 5. [[wiki/05-restarts-and-efficiency-ablation|Restarts, Efficiency Fixes, and Search-Design Findings]]
**In one sentence:** One bundled warm restart raised throughput 3.6× and cut GPU-lock time per scored candidate 71%, and three controlled search-design comparisons show the LLM controller wins by making 2.4× more correct attempts while mandatory guidance and structural steering give no measured lift.
## Key points
- Across one warm restart on matched hours and the same GPUs (before = 1.0), throughput rose 3.6× and GPU-lock time per scored candidate fell 71%, but the restart bundled several changes whose split was not measured.
- Warm restarts keep search memory (archive and ledger) outside the agents, so each controller re-reads its archive and continues from its best kernels; agents-only relaunches later cost a few minutes of agent downtime.
- Checking only new bests and sent rows cut robustness checks per landed candidate from 0.66 to 0.27; about 95% of new bests were still checked within minutes of landing and 95.9% of those were robust.
- Passing large parents as files instead of pasted text cut context written by first prompts 88–96%, while candidates per hour stayed about the same in matched before/after windows.
- At equal 24 h wall time on the Phase 1 harness, the LLM controller beat a coded UCB-style tree on 35 of 38 paired problems (34 at a strict 24 h cut) by making 2.4× as many correct attempts, not by better per-attempt picks.
- Making optional reference docs and skills mandatory raised their use 4.3× but gave no lift: geomean gated/control ratio 0.981 over 233 pairs (~23 h, Phase 2), with control ahead 126 vs 107.
- Across the 235 final-run problems, 41 best paths (17%) contain a step ≥10% slower than its parent, and on 75 paths (32%) the search extended a node below 0.9× the run's best at that moment, motivating keeping slower nodes.

## 6. [[wiki/06-lineage-where-best-kernels-come-from|Where Best Kernels Come From: A Third Built Below Final-Best]]
**In one sentence:** A third of final-best kernels (75 of 235) were built on parents running below 0.9x the problem's best at that moment, so a node's slow local speed poorly predicts its value as a parent.
## Key points
- 75 of 235 final-best kernels were built at some step on a parent below 0.9x the problem's best at that moment (Figure 9; each dot is one problem).
- Quant/030 (NVFP4 decoder layer) rose from 6.25x to 27.36x over the official baseline, but its path ran through a 1.52x CuTe DSL attention rewrite that later reached 13.97x two steps later.
- On Quant/030, 93% of the run's nodes descend from the 1.52x node; the best node not descended from it reached only 24.87x (local, at case-study cut).
- L2/001 (fp32 vision-attention backward pass) stepped down from 5.73x to 4.26x then 4.17x to fix fp16 single-rounding fragility, then reached 15.20x (2.65x the fragile kernel), with 86% of nodes descending from the fix.
- L2/043 (Mamba-2 scan) grafted a lagging 15.10x fused kernel onto the 32.08x leading chain to reach 32.15x and later 42.86x, and that line holds 97% of later nodes; L1/065 shows the same hybrid pattern (1.40x + 1.93x -> 2.10x -> 5.63x, 96% of later nodes).
- Quant/029 (NVFP4 fused MLP) reached 14.55x locally but failed the site's 300-second build limit three times in a row (refused kernels took at least 1,965 s serially vs at most 308 s for accepted ones), so its score was fixed by making the kernel smaller, not faster.
- The dips in Quant/030 and L2/001 and the lagging lines in L2/043 and L1/065 each became the base of 86–97% of later nodes.

## 7. [[wiki/07-limitations|Limitations]]
**In one sentence:** The evidence comes from one benchmark (SOL-ExecBench on B200), one model (Claude Opus 5.5 as every agent), and one cold-started final run plus separate A/B runs, with correctness resting on outside-model testing rather than proof, so the headline claims carry the qualifiers, as-of times, and next steps stated in the chunk.
## Key points
- The evidence is scoped to one benchmark (SOL-ExecBench on B200), one model (Claude Opus 5.5 as every agent), and one cold-started final run plus separate A/B runs.
- Correctness is tested, not proved: it rests on testing outside the model (§3.6, Appendix B), because the examined formal and SMT-based tools do not model Blackwell's asynchronous tensor-core operations (tcgen05, TMA, mbarrier).
- During the run the robustness check covered each run's new bests — 94.9% of them were checked — not every candidate (§5.3).
- Local timing reads high against the site's (§3.4); people correct for this when choosing sends, and the estimate can miss when a design changes a lot (Appendix A).
- The cold start has the qualifiers stated in §3.5: people chose which kernels to send and when to publish using public standings, and child slots followed each problem's gap to #1.
- Design tests ran on pre-final harness versions or as a short screen with one run per arm (§6), so their verdicts may not hold for the final harness or the full run's horizon.
- The final run kept going after the data were read, so each headline number carries its as-of time in Appendix J; the stated conclusion is 235/235 site-correct kernels and #1 on L1, L2 and Quantization as of 2026-11-11, with reliable measurement rate — not agent count — as the apparent scale limit.

## 8. [[wiki/08-related-work-and-baselines|Related Work and Baselines (incl. KernelFalcon)]]
**In one sentence:** This chunk is the paper's reference list entries [36]–[59], its notation table, and the start of Appendix A on measurement and calibration (timing protocol, unlocked-clock host factor, and scoring/reward definitions).
## Key points
- [36] Laura Wang et al., KernelFalcon: Autonomous GPU kernel generation via deep agents, PyTorch Blog, November 2025, with code at https://github.com/meta-pytorch/KernelAgent.
- Cited kernel-generation baselines include [37] K-Search (2026), [38] CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution (2026), [39] Agentic Kernel Optimization (2026), [48] AdaExplore (2026), [57] SpecGen (2026), [58] Speed-of-Light Guidance DSL work (2026), and [59] ModelBlaster (2026).
- Cited evolution / open-endedness lineage includes [40] FunSearch in Nature (2024), [41] AlphaEvolve (2025), [42] OpenEvolve (2025), [43] ShinkaEvolve (2025), [44] Darwin Gödel Machine (2025), [45] novelty search (2011), [46] POET (2019), and [47] open-endedness for ASI (2024).
- Timing protocol in Appendix A: every candidate is timed with the benchmark's own harness on B200 pods — 10 warm-up and 50 timed iterations, L2 cache flushed and inputs cloned before each iteration, in an isolated process; correct only if it passes on every workload, and a partial run counts as failure.
- Each timed run holds its GPU alone under a per-GPU lock (Appendix H); pods run the SM clock unlocked (§3.4), so local timings read fast and local SOL reads high.
- Over all 235 final kernels (as of 2026-11-10), pod-timed geomean speedup over the official baseline is 5.30× versus site-basis 4.47× (§4.2); the host factor (site latency divided by local latency for the same kernel) varies by kernel, so a single factor is only a first approximation.
- Calibration is for people only: agents never see the host factor, the estimate, or any official score, and search optimizes raw local measurements; each calibration rule was written down before reading the site results it was tested on and adopted only if it passed.
- Scoring: site computes per-workload score S_w(k) (§2), apparently capping each workload at 1 with unsolved problems counting 0 toward a board mean; the authors' implementation matched a real site result to four decimals (0.99715 vs 0.997192); agents maximized official-baseline speedup R(k) (§3.4) with SOL shown only as context, and a late-run site-style score is the arithmetic mean over workloads of min(1, S_w(k)) from local t_k plus published t_b and t_sol.

## 9. [[wiki/09-robustness-shipped-workloads|Robustness: Passing the Shipped Workloads Is Not Enough]]
**In one sentence:** Passing the shipped benchmark workloads is not enough, so every run-best kernel must earn a ROBUST verdict on extra shapes and stress inputs via automatic code-run checks, plus precision, memory-safety, and anti-reward-hack gates before it can be sent.
## Key points
- Only a ROBUST verdict passes: the robustness check reruns the kernel on recombined sizes, sizes the benchmark never ships, sizes above the shipped range, and stress inputs with extreme or structured values.
- A timeout is not robust, and a failure of the reference code never counts against the kernel.
- During the run, plain code (not a model) automatically re-checks each run's new best, large gains also get a memory-safety check, a failed best stops counting as the run's best and the controller is told, and its measured score is never changed.
- At send time the check is repeated with many random seeds on the exact bytes sent (check 2b: 16 seeds, exact bytes sent, two runs).
- Coverage as of 2026-11-11: after the change to automatic checks early in the run, robustness checks per landed candidate fell from 0.66 to 0.27; 2.6% of candidates got a check (about 1 in 40), yet 94.9% of the run's new bests were checked, usually within minutes of landing.
- Of the checked new bests, 95.9% came back ROBUST and 1.8% NOT_ROBUST; a kernel that never becomes a run's best is not robustness-checked during the run but still passes the official correctness test on every workload.
- Precision rule is stricter than the benchmark paper: reduced-precision math counts only if the kernel keeps declared input/output dtypes and passes robustness; emulating fp32 on faster units (3xTF32, BF16x9, Ozaki schemes) is fine, bf16/fp16 math below declared type is a violation, and quantization problems are exempt.
- Formal/SMT verification was ruled out in a pre-run research pass because no tool found modeled Blackwell's asynchronous tensor-core operations (best candidate covered ~16% of problems), so the team chose testing outside the model.

## 10. [[wiki/10-scoring-and-speed-measurement|UCB Scoring, Controller Search, Archive Schema and A/B Tests]]
**In one sentence:** The chunk defines the UCB-style node score over measured speedup, gives the final-run controller (Alg. C2) and coded-tree baseline (Alg. C3) with A/B settings, quantifies per-candidate tool use, and specifies the append-only archive schema plus the E.1–E.3 A/B test designs and results.
## Key points
- Node score uses `spd(n)` (measured speedup over `tb`), `best` (top speedup among live nodes), `visits(n)` (children count), and `|A|` (archive size), shaped like a UCB but only a priority rule with nothing passed up the tree.
- A/B settings are ω0 = 4, γ = 0.6, ωmin = 1 (widths 4, 2, 1), g = 3, m = 0.15 in speedup units.
- Controller search (Alg. C2) dispatches children via Query/Expand tool calls, enforces deadline T and backstop budget B, waits for slots, re-invokes the policy up to 20 counted times, then reports the best correct node.
- Per scored candidate, a child averages about 3.2 shell commands, 2.0 archive queries, 1.5 compile checks, 1.1 code fetches, 1.0 evaluation, 0.97 tool searches, and profiles on only 1.8% of candidates.
- Coded-tree baseline (Alg. C3) expands in rounds with decaying width, scores live nodes with UCB, picks top max(1, ⌊slots/ω⌋), and prunes non-best nodes with visits ≥ g and spd < max spd − m.
- Archive is an append-only ledger plus one folder per candidate: candidate id hashes the code, files written before the ledger row, database rebuilt from ledgers, agents get read-only per-run views.
- E.1 (38 paired problems, 24 h/arm) adopts the controller: better on 35/38 at equal time with geomean ratio 1.143 (p ≈ 7×10⁻⁸), but at equal count better on only 15, worse on 23 — the lead comes from attempt rate.
- E.2 finds engines within ~3% (round 2) so Claude stays inside the controller; E.3 (233 paired, ~23 h of 48 h) finds mandatory references give ratio 0.981 with p ≈ 0.24, i.e. no measured lift.

## 11. [[wiki/11-ablation-added-instruction|Ablation: Added Instruction, Sibling Sharing, Design-Switch — Plus Results vs torch.compile]]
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

## 12. [[wiki/12-quantization-case-study|Quantization case study: Quant/030 lineage (Table G1, continued)]]
**In one sentence:** Quant/030's best kernel descends from an early dip at path step 8 (first CuTe tcgen05 attention, local value 1.517) that 93% of nodes later built on, reaching 27.357 at path step 270 (96% of run time) and a shipped site row of 0.971073 SOL / 20.67x speedup on 16 of 16 workloads.
## Key points
- Quant/030 local root starts at value 6.254 at 0.7% of run time; the parent before the dip (path step 7) is 9.708 at 1.9%.
- The dip itself (path step 8; first CuTe tcgen05 attention) drops to local value 1.517 at 2.1%, followed by a spill fix (path step 9) at 7.099 at 2.3%.
- The run incumbent when step 10 landed is 12.926 at 3.1%, and the new attention rebased onto the incumbent (path step 10) is 13.966 at 3.3%.
- Late-run Quant/030 milestones: last node before timer cleanup (path step 155) 25.364 at 34%, timer cleanup node (path step 156) 23.879 at 34%, timer-free node later shipped (path step 161) 25.419 at 36%.
- Best at the case-study cut (path step 270) is 27.357 at 96%, best in a later snapshot (path step 295) is 27.570; best of nodes NOT descended from the dip node is 24.874 at 31%, and 93% of nodes descend from the dip node.
- Shipped Quant/030 row: SOL 0.971073 / site-timed speedup 20.67x / 16 of 16 workloads faster, at 36%.
- The same chunk tabulates the infrastructure behind the runs: agent pods on CPU with pod-scoped credentials, B200 GPU evaluation pods with per-GPU locking (mean hold per locked call fell 74% after the first warm restart), shared storage with ~10-minute ledger-to-table lag, a people-only dashboard, a 23-rule plus one recheck-flag monitor, and three-tier chat alerts.

## 13. [[wiki/13-single-kernel-evolution|From one scored kernel to a 235-problem search (Figure 15)]]
**In one sentence:** The chunk promises a Figure 15 trace from one scored kernel to a 235-problem search across eight milestones, but the body contains only the figure caption plus an unrelated related-systems table fragment, so the milestone walk itself cannot be recovered from this chunk.
## Key points
- The chunk's Figure 15 caption describes a path "from one scored kernel to a 235-problem search" with "eight milestones (five before launch)".
- The same caption says the figure shows "the final run's local score per board" plotted against "the share of the final run's time (0% = launch)".
- No milestone names, scores, timestamps, or board-level numbers for Figure 15 appear in the chunk body beyond that caption.
- The remainder of the chunk body is a fragment of "I. Related Systems in Full" / "Table I1. LLM and agent systems for GPU kernels (as of 2026-11-09)", where "–" means "not stated in the source".
- The table fragment lists systems including ForgeKernel, Cursor × NVIDIA, Recursive, KernelArc, DuoDiscover, AVO, KDA, JustGoal, ModelBlaster, EAT, AKO, Harness Engineering, K-Search, CAKE, KernelFalcon, and CudaForge with columns for training, search structure, hardware, benchmark, and anti-cheat measures.
- The table fragment breaks off mid-header at "Table I1 (continued)" on pages 37–38, so it is incomplete and cannot be used as a complete comparison.
- Because the Figure 15 trace is missing, this page records only the caption claim and notes the chunk as garbled/incomplete rather than reconstructing the evolution.

## 14. [[wiki/14-baseline-comparison-ai-cuda-engineer|Baseline comparison: AI CUDA Engineer and related kernel-generation systems]]
**In one sentence:** The chunk contains fragments of a related-systems comparison table (AI CUDA Engineer, KernelAgent, Kevin-32B, CUDA-L1, CUDA Agent, TritonRL, Kernel-Smith, TTT-Discover, AlphaEvolve), the as-of-dates table J1 for every headline number, and the Appendix K dashboard-views description — the prose connecting the "AI CUDA Engineer No Translate, then" comparison is not present in the chunk.
## Key points
- The comparison table lists each prior system with whether it self-improves, its search method, hardware, benchmark, and robustness handling — all as short fragments, not full claims.
- AI CUDA Engineer robust-kbench [21] is listed with "meta-generation + LLM verifiers" leading to a "robust-kbench" benchmark "after its speedups proved to be loophole exploits".
- METR KernelAgent [18] is listed as "No (plus one fine-tune ablation)" with "Parallel tree search, 300 attempts" on H100 and "Filtered KernelBench + level 5" with "Task and solution filtering".
- Kevin-32B [14] is listed as "Yes (multi-turn RL)" with "16 parallel trajectories × 8 refinement turns" on H100/H200, KernelBench L1–2, and "Zero reward for PyTorch use or missing CUDA".
- CUDA-L1 [24] is listed as "Yes (contrastive RL)" on A100 / KernelBench with "Reward-hacking fixes found in training (timing sync, lazy-tensor checks)".
- CUDA Agent [27] is listed as "Yes (agentic RL)" with "Agent in a skill-augmented environment" on H20 / KernelBench and "Automated verification and profiling"; TritonRL [26] is listed as "Yes" on L40S / KernelBench with "Multi-layer verification".
- Table J1 anchors headline numbers to site vs local basis and as-of dates (e.g. L1 board #1, 0.823339 as of 2026-11-11; 235 of 235 site-correct kernels as of 2026-11-10; 4.40× geomean speedup over the official baseline).
- Appendix K describes dashboard views (Leaderboard, Progress, Run monitor, Candidates, Traces, SQL) shown as screenshots in Figures 16–20 with run ids, paths, host names, and counts hidden.

## 15. [[wiki/15-progress-view-snapshot|Progress, Monitor, Lineage, Trace, SQL Views and Public Leaderboards (Figs. 16–23)]]
**In one sentence:** Figure 16 shows one problem's running best over candidates or time in speedup or SOL with public-board top-three dashed lines, and Figures 17–23 document the run-monitor, lineage, trace, SQL, and official leaderboard views.
## Key points
- Figure 16 is a snapshot, so its numbers can differ slightly from the text, and it tracks how one problem's best grew in the final run.
- In the progress view the step line is the running best while faint dots are every candidate.
- The progress-view metric can be speedup or SOL, and the x axis the candidate number or time.
- On the SOL view, dashed lines show the public board's top three, and local values read higher than the site's score.
- The run-monitor view (Fig. 17) covers data-export health, data age, issues by level (decision, warn, info), and scored problems; the final run's summary card is left out of the shot.
- The candidates view (Fig. 18) places each dot by run order (x) and speedup over the benchmark baseline (y, log scale), with parent-to-child lines, ringed roots, and hollow incorrect rows drawn at the parent's level.
- The SQL view (Fig. 20) runs one read-only query at a time and the shown query lists each problem's best kernel with speedups over the benchmark baseline and over torch.compile plus a robustness verdict, timed on the authors' pods so they differ from site-timed numbers in §4.1.
- The official SOL-ExecBench L1, L2, and Quantization leaderboards on B200, captured on 2026-11-11 00:27 UTC, all rank the authors #1, with Internet Archive copies linked in the captions.

## The argument in five moves
1. Start from zero: one search per problem gets only the PyTorch definition, with official scores, reference kernels, and calibration kept out of loops 1 and 2, so all gains must compound from the system's own tests and timings.
2. Keep memory outside the model: a per-problem archive holds every correct kernel and its parent links, and an LLM controller re-reads it each round to pick a parent or open a new root and give each parallel B200 child one direction.
3. Decide correctness outside the model: local geometric-mean speedup over the published baseline is the reward while five check classes plus send-time gates (robustness, precision, reward-hack, build-time, review) filter what counts and what ships.
4. Scale on measurement rate, not agent count: a bundled warm restart raised evaluated candidates per hour 3.6x and cut GPU-lock time 71%, and the LLM controller beat a coded UCB tree on 35 of 38 problems by making 2.4x as many correct attempts, while mandatory guidance and structural steering gave no measured lift.
5. Compound through slow parents: a third of final-best kernels were built on nodes below 0.9x the current best (Quant/030's 1.52x dip to 27.36x, L2/001's correctness dip, grafted lagging lines), yielding as of 2026-11-11 #1 on L1/L2/Quantization, 235/235 site-correct, and 4.40x over baseline — tested, not proved, on one benchmark, one model, and one final run.
6. Ship with caveats: local timing reads high, people choose sends and slots from public standings, design tests ran on pre-final harnesses, and release/next steps (code, checks, other GPUs, serving-framework measurement) bound what transfers.
