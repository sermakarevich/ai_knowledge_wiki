[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Baseline comparison: AI CUDA Engineer and related kernel-generation systems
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
---
## Related-systems comparison table (fragments)
**Covers:** chunk lines 3–40

| System | Self-improving? | Method (as listed) | Hardware | Benchmark | Robustness handling (as listed) |
|---|---|---|---|---|---|
| AI CUDA Engineer robust-kbench [21] | No | meta-generation + LLM verifiers | H100 | KernelBench → robust-kbench | benchmark after its speedups "proved to be loophole exploits; LLM verifier" (fragment cuts off) |
| METR KernelAgent [18] | No (plus one fine-tune ablation) | Parallel tree search, 300 attempts | H100 | Filtered KernelBench + level 5 | Task and solution filtering |
| Kevin-32B [14] | Yes (multi-turn RL) | 16 parallel trajectories × 8 refinement turns | H100/H200 | KernelBench L1–2 | Zero reward for PyTorch use or missing CUDA |
| CUDA-L1 [24] | Yes (contrastive RL) | - | A100 | KernelBench | Reward-hacking fixes found in training (timing sync, lazy-tensor checks) |
| CUDA Agent [27] | Yes (agentic RL) | Agent in a skill-augmented environment | H20 | KernelBench | Automated verification and profiling |
| TritonRL [26] | Yes | - | L40S | KernelBench | Multi-layer verification |
| Kernel-Smith [29] | Yes (from evolution traces) | Evolutionary population | NVIDIA, MetaX | KernelBench-Triton | Backend-specific evaluation services |
| TTT-Discover [30] | Yes (test-time RL) | Per-problem RL | A100, H100, B200, MI300X | GPUMode | Organizer review |
| AlphaEvolve [41] | No | Evolutionary program database | TPU/GPU | Internal and mathematical | - |

Note: the chunk title fragment reads "AI CUDA Engineer No Translate, then / evolutionary → benchmark"; the table body does not contain the "No Translate, then" step — that connecting argument is missing from the chunk.

## As-of dates (Table J1)
**Covers:** chunk lines 42–108 ("J. As-Of Dates", Table J1)

> "Table J1. Every headline number with its basis and as-of time. "Site" = timed or scored by the official site; "local" = our B200 pods (clock unlocked; reads high)."

| Number | Value | Basis | As of | Note |
|---|---|---|---|---|
| L1 board | #1, 0.823339 | site, public board | 2026-11-11 | collection board; #1 since 2026-10-27, apart from a short loss on 2026-11-07 |
| L2 board | #1, 0.819260 | site, public board | 2026-11-11 | collection board; #1 from 2026-10-29 to 2026-11-07; #2 from 2026-11-07 to 2026-11-10 |
| Quantization board | #1, 0.909670 | site, public board | 2026-11-11 | collection board |
| FlashInfer-Bench | verified correct on the site as private rows (26 of 26); results not published | site, private | kernels as of 2026-11-10 | no score, rank or speedup reported |
| Per-problem #1s | 89 of 209 (L1 35, L2 39, Quant. 15) | site, public | 2026-11-11 | per-problem boards |
| Per-problem top 10 | 193 of 209 (L1 84, L2 76, Quant. 33) | site, public | 2026-11-11 | per-problem boards |
| Site-correct kernels | 235 of 235 | site | kernels as of 2026-11-10 | — |
| Speedup vs official baseline | 4.40× geomean (median 3.78×) | site, our public rows | 2026-11-11 | L1, L2 and Quantization only |
| Per board | L1 4.04×, L2 3.62×, Quant. 9.19× | site, our public rows | 2026-11-11 | — |
| Speedup vs torch.compile | 11.2× geomean, all 235 | local | kernels as of 2026-11-10 | default mode; "a familiar reference, not the benchmark's baseline" |
| Pod-timed speedup vs official baseline | 5.30× | local | kernels as of 2026-11-10 | "explains the local–site gap only" |
| Concurrent agent sessions | over a thousand at peak (controllers plus children) | our traces | final run | — |
| Kernels tested in the final run | 98.4% correct | local | 2026-11-02 | — |
| Throughput after one warm restart | 3.6× evaluated candidates per hour | local | matched hours before and after the restart | "several changes shipped together; split not measured" |
| Lock time per landed candidate | −71% | local | the same matched hours | — |
| Gain timing | each board gained 73–85% of its rise in mean best SOL in the first 15% of the run's time | local | end of the data window | §4.3 |
| Robustness coverage | 94.9% of new bests checked | local | 2026-11-11 | — |
| Controller vs tree | 35 of 38; 2.42× correct attempts | local | Phase 1 (pre-final harness) | "about even at an equal candidate count (better on 15, worse on 23)" |
| Mandatory references | ratio 0.981 over 233 pairs; 126 vs 107 | local | Phase 2 (pre-final harness) | — |
| Quant/030 best path | 6.25× → 27.36× | local | case-study cut | "a later best reached 27.57×" |
| Languages of the final kernels | 214 CUDA C++, 13 CuTe DSL, 6 Triton, 2 mixed | - | kernels as of 2026-11-10 | — |

## Dashboard views (Appendix K)
**Covers:** chunk lines 109–122 ("K. Dashboard Views")

> "The dashboard views of Appendix H, as screenshots of the dashboard's own pages (Figures 16–20). Run ids, paths, host names, internal names and absolute counts are hidden. Each view is shown in one of the dashboard's color themes."

- The Leaderboard view is not shown; it asks "what our best valid kernel per problem is, on which baseline, whether it is robust, and how far it is from the board's #1" and "shows a calibrated estimate of the site's score, for people only (§3.4)".
- The Progress view "shows how one problem's best grew, by candidate or over time, as speedup or SOL; dashed lines show the board's top three".
- The Run monitor "shows whether the data export is alive, how old the data is, and which runs or problems need a look; its issues panel lists the monitor's findings".
- The Candidates view "shows how the search reached the best: it draws one run's lineage graph, and a click opens a candidate's speedups, its score on each shape, its profile, its note and its source".
- The Traces view "shows what the agents spent their turns on: tool calls, sessions and one session's step-by-step timeline".
- The SQL view "answers any quick read-only question, over the same data snapshot".
