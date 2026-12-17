> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 9B (BF16) + MTP (k=3) fragment and Appendix A3–A7: evaluation protocols, 471-proposal audit, serving matrix, operational costs, and proposal lifecycles
**In one sentence:** This appendix fragment shows that an alignment guard is marked ↓19.1× (9B BF16 + MTP, k=3) and ↓11.0× (35B MoE-FP8 + MTP, k=3) relative to unpatched async rows, and documents the exact evaluation, audit, serving, checkpointing, payback, and lifecycle evidence behind those measurements.
## Key points
- The alignment-guard rows carry the first numeric value 0.000375 (↓19.1×) for 9B (BF16) + MTP (k=3), Async + alignment guard — against 0.007165 for Async (unpatched) and 0.000636 for Sync, all at 7,672 in the first numeric column — and 0.001284 (↓11.0×) for 35B (MoE-FP8) + MTP (k=3), Async + alignment guard, against 0.014100 unpatched async and 0.002723 sync; the chunk omits this table's column headers, so the metric names are not stated here.
- 9B math evaluation uses AIME 2024 (30), AIME 2025 (30), and HMMT Feb 2025 (30) at a maximum response length of 32,768 tokens, T=0.6, nucleus p=0.95, top-k=20, thinking enabled, symbolic math verification, and an audit for 1,920 distinct response texts per benchmark across all 64 sample indices; the exact Step-200 difference is 4,341/5,760 − 4,343/5,760 = −0.0347 pp, and mean training truncation over 200 steps is 5.74% (baseline) versus 5.72% (evolved).
- LiveCodeBench Lite test6 (175 tasks) and LeetCode-Test (228 tasks) share 60 LeetCode problem IDs (60/63 LeetCode items in test6), so the coding suites are reported individually rather than macro-averaged; on 35B Baseline Step 66, LeetCode-Test rises 134 → 138/228 (+1.75 pp, Hard +7.60 pp).
- The 471-proposal audit's seven mutually exclusive disposition columns sum identically to the total (65 + 105 + 120 + 85 + 6 + 36 + 54 = 471), with AB/BA Flip (84) and G3 Fast Veto (37) as in-column subsets, and the per-stack merged counts are 28 for verl (262k), 4 for vLLM (8-GPU), and 4 for Slime (262k) — 36 merged in total.
- Shared-context telemetry over the 471-proposal cohort totals 1,464 non-empty context recalls, with cross-agent KB rates of 81.5% (verl, 1,022/1,254), 81.5% (vLLM, 874/1,073), and 80.1% (Slime, 133/166), while Duplicate/Contract falls 10.1% → 2.7% on verl and Crash/Unit falls 23.0% → 11.4% on verl and 14.1% → 0.0% on vLLM from first to second half.
- A 17-fixture offline regression suite replays sanitized fixtures across four decision surfaces (4/4/4/5): whole-step failure classification, static diff prechecks, merge blockers, and infrastructure error classification, distinguishing transient sandbox/SSH failures from masked CUDA OOMs, Python crashes, and spoofed timeout kills.
- Fixing silent de-fusion under torch.compile — wrapping GemmaRMSNorm as an opaque torch.library.custom_op with fake tensor registration, bundled with the upstream vLLM #40921 Flash Linear Attention (FLA) input_guard backport — cut C=1 median TTFT from 89.1 to 29.4 ms (3.03×) with +12.90% warm paired throughput, after piecewise compilation (vLLM mode 3) had expanded kernel launches from 1,759 → 2,752/step.
- Async local-NVMe checkpointing cut 35B foreground stalls from 965.9–970.4 s (milestone export up to 2,111 s) to 41.3–55.2 s, and completed paired verification cost 1,460.4 GPU-h in total (953.5 verl + 409.1 vLLM + 97.8 Slime), with 35B coding-agent RL (S=2.32×) breaking even in 0.97 days on a 64-GPU cluster even including broader cluster overhead.
---
## Opening table fragment: 9B/35B MTP rows (column headers missing in chunk)

The chunk opens mid-table with no header row, so the rows are transcribed with generic value columns. Bold in the source marks the two "Async + alignment guard" rows.

| Configuration | Value 1 | Value 2 | Value 3 | Value 4 | Value 5 | Value 6 | Value 7 |
|---|---|---|---|---|---|---|---|
| 9B (BF16) + MTP (k=3), Async (unpatched) | 7,672 | 0.007165 | 0.1467 | 12.1247 | 0.0066 | 0.00013 | 0.9969 |
| 9B (BF16) + MTP (k=3), Sync | 7,672 | 0.000636 | 0.1194 | 0.2765 | 0.0008 | 0.00000 | 0.9993 |
| **9B (BF16) + MTP (k=3), Async + alignment guard** | **7,672** | **0.000375 (↓19.1×)** | **0.1179** | **0.2765** | **0.0007** | **0.00000** | **0.9994** |
| 35B (BF16) Evolved BF16 + MTP (k=3), Sync | 7,502 | 0.001315 | 0.2500 | 1.4885 | 0.0181 | 0.00027 | 0.9964 |
| 35B (MoE-FP8) Evolved MoE-FP8 (no MTP) | 7,446 | 0.003449 | 0.2939 | 1.1329 | 0.0283 | 0.00000 | 0.9951 |
| 35B (MoE-FP8) + MTP (k=3), Sync | 7,672 | 0.002723 | 0.3635 | 4.3445 | 0.0322 | 0.00000 | 0.9937 |
| 35B (MoE-FP8) + MTP (k=3), Async (unpatched) | 7,556 | 0.014100 | 0.4483 | 15.9016 | 0.0389 | 0.00026 | 0.9901 |
| **35B (MoE-FP8) + MTP (k=3), Async + alignment guard** | **7,672** | **0.001284 (↓11.0×)** | **0.3284** | **1.0407** | **0.0289** | **0.00000** | **0.9943** |

## A3 Evaluation Protocols and Coding Suites

- **9B Math Decoding and Deduplication:** Evaluation on `AIME` `2024` `(30)`, `AIME` `2025` `(30)`, and `HMMT` `Feb` `2025` `(30)` uses maximum response length 32,768 tokens, _T_=0.6, nucleus _p_=0.95, top-_k_=20, thinking enabled, graded via symbolic math verification, audited for 1,920 distinct response texts per benchmark across all 64 sample indices. Exact Step-200 difference is 4,341/5,760 − 4,343/5,760 = −0.0347 pp; across all 200 training steps, mean training truncation is 5.74% (baseline) versus 5.72% (evolved).
- **Coding Suite Reporting Protocol:** Static manifest inspection confirms `LiveCodeBench` `Lite` `test6` (175 tasks) and `LeetCode-Test` (228 tasks) share 60 LeetCode problem IDs (60/63 LeetCode items in `test6`); suites are therefore reported individually rather than macro-averaged. On 35B Baseline Step 66, `LeetCode-Test` rises 134 → 138/228 (+1.75 pp, Hard +7.60 pp).
- **Qwen3.5-9B Preserve-Thinking Template:** Multi-turn coding evaluations on dense `Qwen3.5-9B` enable preserve-thinking chat formatting so reasoning traces persist cleanly across tool turns (Step-0 init: 13.97% `SWE-Pro` `730`, 38.00% `SWE-Verified` `500`, 14.67% `SWE-Multilingual` `300`; infrastructure error rate ≤0.27%).

## A4 471-Proposal Audit Breakdown, Complete Memory Telemetry, and 17 Fixtures

Tables 10 and 11 report the per-stack audit for the 471-proposal audited cohort (December 8, 2026 cutoff) and the full first-to-second-half memory table across declining and rising categories.

Table 10: **Per-Stack 471-Proposal 4-Gate Offline Audit (December 8, 2026 Cutoff).** Seven mutually exclusive disposition columns sum identically to Total Proposals (65 + 105 + 120 + 85 + 6 + 36 + 54 = 471). `AB/BA` `Flip` (84) and `G3` `Fast` `Veto` (37) are in-column subsets.

| Target Stack | Total | Gate 1 Block | G1 Saved (h) | Gate 2 Noise | AB/BA Flip | G2 Slow/Crash | Gate 3 Block | G3 Fast Veto | Gate 4 Rollback | Merged | Superseded / Preempt. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `verl` (262k) | 297 | 40 | 352.2 / 219.0 | 71 | 55 | 83 | 25 | **7** | 6 | 28 | 44 |
| `vLLM` (8-GPU) | 142 | 16 | 76.6 / 50.8 | 31 | 26 | 32 | 58 | **28** | 0 | 4 | 1 |
| `Slime` (262k) | 32 | 9 | 49.6 / 39.3 | 3 | 3 | 5 | 2 | **2** | 0 | 4 | 9 |
| **Primary Total** | **471** | **65** | **478.5 / 309.1** | **105** | **84** | **120** | **85** | **37** | **6** | **36** | **54** |

`G1` `Saved` reports Mean / Median GPU-h (totals sum unrounded values); `Superseded` `/` `Preempt.` = proposals invalidated by concurrent trunk merges (stale rebase), cancelled on elastic-queue preemption, or shelved prior to completion.

Table 11: **Shared-Context Telemetry (471-Proposal Cohort).** Knowledge-base (`KB`) cross-agent rate is cross-agent divided by parseable structured citations (1,022/1,254, 874/1,073, 133/166). Total non-empty context recalls: 1,464. First-half to second-half splits are omitted for `Slime`'s _n_=32 audit cohort.

| Target Stack | Knowledge | Dead-Ends | Recall Hits (Cross-Run) | Cross-Agent KB | Cross-Agent Patch | Duplicate/Contract (1st → 2nd) | Crash/Unit (1st → 2nd) |
|---|---|---|---|---|---|---|---|
| `verl` (262k) | 4,321 | 642 | 739 (562) | 81.5% | 51.8% | 10.1% → 2.7% | 23.0% → 11.4% |
| `vLLM` (8-GPU) | 2,934 | 525 | 454 (370) | 81.5% | 74.6% | 14.1% → 8.4% | 14.1% → 0.0% |
| `Slime` (262k) | 357 | 46 | 271 (single run) | 80.1% | 83.3% | - | - |

**17 Incident Regression Fixtures.** The offline regression suite replays 17 sanitized fixtures across four decision surfaces (4 / 4 / 4 / 5):

1. _whole-step failure classification_ (4): transient sandbox teardown and SSH disconnects (exit code 255) vs. masked candidate `CUDA` `OOM` or Python crashes;
2. _static diff prechecks_ (4): blocking `fp32_output=False` via keyword or dict assignment plus frozen-path edits while passing benign `fp32_output=True`;
3. _merge blockers_ (4): blocking failed FP8 drift gates, insufficient-block SLO verdicts, and opaque diffs missing bound numerical parity;
4. _infrastructure error classification_ (5): retrying busy-pool signals and SSH drops while rejecting spoofed timeout kills (`SIGKILL`) or forged infra-error flags on parity failures.

## A5 Additional Cases and Five-Workload Serving Matrix

**Silent De-Fusion Under `torch.compile` (`vLLM`).** Enabling piecewise compilation (`vLLM` mode 3) initially slowed decode and expanded GPU kernel launches from 1,759 → 2,752/step because `GemmaRMSNorm` fell back from fused `forward_cuda` to eager `forward_native` during tracing, expanding ~81 fused norms across 40 layers into ~800 eager PyTorch (ATen) ops. Wrapping the fused kernel as an opaque `torch.library.custom_op` with a fake tensor registration—bundled with the upstream `vLLM` `#40921` Flash Linear Attention (FLA) `input_guard` backport—cut _C_=1 median TTFT from 89.1 to 29.4 ms (3.03×) alongside +12.90% warm paired throughput.

**Four Recurring Cross-Stack Infrastructure Lessons.** Across our 471-proposal cohort on hybrid linear-attention + MoE stacks, four cross-stack patterns recurred:

1. _execution-path numerical sensitivity_ at 65K context (Figure 8b);
2. _single-replica cache cliffs_ under speculative decoding, where raising MTP depth to _k_=6 trimmed single-GPU KV capacity by 9.95% yet dropped hotspot replica prefix hits from 96.2% to 57.1% and spiked queue delay ~210× (0.045 → 9.48 ms/tok) until co-tuned to _k_=3;
3. _colocated phase-ownership leaks_ across train, offload, weight-sync, wake, and sleep transitions (zeroed drafter weights, 35.95 GB/rank OOMs, and leaked FP8 configs);
4. _3D-parallel collective deadlocks_ under sparse RL skipping, where an earlier multi-turn trial passed isolated replay (+57.1%) yet deadlocked for 600.0 s in an all-to-all collective (`ALLTOALL_BASE`) during live multi-turn training because static replay traces had a higher zero-advantage microbatch share than live multi-turn batches (89.7% vs. 49.6%) and contained no empty-CP-rank prompt-only microbatch.

Table 12: **Five-Workload `vLLM` `0.19.1` Serving Matrix (Qwen3.5-35B-A3B, BF16, 8-GPU Node, Post Prefix-Cache Reset, 0 Errors).** Input/output sequence length (`ISL/OSL`) grid and Math chain-of-thought (`Math-CoT`) are reported alongside three standard suites; the auxiliary search workload (8.964 → 7.022 s = 1.277× matched topology) is excluded from the 5-suite geomean.

| Engine / Config | Topology | ShareGPT | Coding Prefix | Length Grid (ISL/OSL) | Math-CoT | SWE-65K | 5-Suite Geo. vs. TP2+APC | Matched Topo. |
|---|---|---|---|---|---|---|---|---|
| Stock `vLLM` (APC on) | 4 × TP2 | 37.98 s | 34.72 s | 41.59 s | 259.76 s | 49.73 s | 58.892 s 1.000× | Ref. (TP2) |
| Stock `vLLM` (APC off) | 8 × TP1 | 36.94 s | 33.06 s | 42.95 s | 273.63 s | 55.29 s | 60.245 s 0.978× | 1.000× |
| **Evolved `vLLM` (APC of)** *(label garbled in chunk)* | **8 × TP1** | **34.50 s** | **32.11 s** | **41.45 s** | **265.99 s** | **53.17 s** | **57.878 s** **1.018×** | **1.041×** |

## A6 Operational Costs: Async Checkpointing and Payback Scope

**Async Local-NVMe Checkpointing.** Synchronous shared-filesystem saves stalled preemptible training for 965.9–970.4 s on 35B (milestone export up to 2,111 s) and 261.5–671.1 s on 9B. Our standard-library asynchronous checkpointer writes atomically to local NVMe first and streams verified replicas to shared storage in the background (retaining the latest two full checkpoints). Accounting foreground and background times separately: on 35B, foreground stalls fell to 41.3–55.2 s; on 9B Math, to 14.3–17.6 s (background sync 237.6–238.5 s); on 9B Coding, to 14.6–16.2 s (sync 232.8 s, BF16 export 152.5 s).

**Payback Scope and Cluster Overhead.** Table 2 reports completed paired subsystem benchmark compute under the unified verification harness (953.5 GPU-h on `verl`, 409.1 GPU-h on `vLLM`, and 97.8 GPU-h on `Slime`; **1,460.4 GPU-h** total), measuring actual GPU verification cost separately from periodic checkpoints and API tokens. On the mature unified harness (`Slime`), total cluster queue-wall overhead above paired benchmark compute fell below 2% (99.3 vs. 97.8 GPU-h). Earlier elastic-queue `verl` runs incurred additional wall time from per-proposal whole-step checks and elastic-queue preemptions; even including that broader cluster overhead, 35B coding-agent RL (_S_=2.32×) breaks even in under one day (0.97 days) on a 64-GPU cluster.

## A7 Sanitized End-to-End Proposal Lifecycles

To illustrate how StackEvolve operates end to end in practice, we trace five detailed, sanitized proposal lifecycles across `verl`, `vLLM`, and `Slime` — covering a four-agent optimization relay, a post-rollback memory recovery, a scoped hardware-cliff win paired with blocked blind generalizations, a fast-yet-invalid patch caught by evidence isolation, and a 3D-parallel collective deadlock turned into a verified autograd guard.

Each dossier separates (1) the bottleneck signal and prior read-only context, (2) the sanitized core patch or failure mechanism, (3) gate-by-gate verification receipts across Gates 1–4, and (4) the trunk outcome and shared-context writeback. All internal identifiers, repository paths, and host details are omitted.

**[CASE 1 · MERGED · 4-AGENT RELAY] Three-Stage Lockstep FSDP Scheduler (`verl` 262k RL; 3.21× Paired Update Speedup)**

**1. Bottleneck Signal & Shared Context:** Initial stage profiles showed actor updates consuming 928.8 s (47% of step wall time). Worker 1 locally replaced zero-advantage segments with minimal 4-token dummy inputs, yet update latency dropped by only 12.2% (590.0 → 518.2 s). Reading Worker 1's profile receipt and dead-end note through the read-only mirror, three subsequent workers diagnosed the structural cause: every FSDP backward round synchronizes across all 8 ranks, so step wall clock obeys Σ_j max_r c_{r,j} rather than per-rank token totals.

**2. Multi-Agent Composition & Sanitized Mechanism:** Worker 2 introduced _longest-first per-round alignment_ (772.1 → 541.9 s, −29.8%, exact up to floating-point reduction order for all _β_KL_, _β_ent_); Worker 3 added _zero-advantage slot folding_ (520.9 → 314.4 s, −39.6%); and Worker 4 added _cross-rank active re-dealing_ (320.5 → 251.1 s, −21.7%) while locking the global valid token denominator _N_orig_ and preserving an exact fallback whenever _β_KL_ > 0 or _β_ent_ > 0:

*(Chunk ends mid-sentence at this colon; the remainder of Case 1 is in the next chunk.)*

**Covers:** Opening 9B/35B MTP table fragment (header missing) through Appendix A3 (evaluation protocols), A4 (Table 10, Table 11, 17 fixtures), A5 (silent de-fusion, four infrastructure lessons, Table 12 five-workload serving matrix), A6 (async checkpointing and payback scope), and the start of A7 Case 1 (Three-Stage Lockstep FSDP Scheduler, truncated mid-sentence) — source pages 23–25 as marked in the chunk.
