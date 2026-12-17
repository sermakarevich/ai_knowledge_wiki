> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Verification Audit of 471 Proposals and Gate-2 Rule Comparison
**In one sentence:** The 471-proposal audit shows Gates 1–4 each block distinct failures that timing alone misses, conservative Empirical-Bayes moderation on 239 multi-block proposals passes far more true merges than an unmoderated paired-$t$ test while admitting far fewer rejected proposals than a first-block rule, and the opening primary 262,144-token `verl` evaluation reports large end-to-end speedups attributed wave by wave.

## Key points
- Gate 1 static prechecks blocked 65 proposals (frozen-path edits, unauthorized precision switches, telemetry violations, and duplicate diffs) before allocating a GPU, saving an estimated 478.5 mean (309.1 median) GPU-hours based on per-stack benchmark cost distributions.
- Gate 2 blocked 105 timing false positives, plus 120 slower or crashing candidates; all 105 false positives had a positive speedup on at least one block, 72 won Block 0, and 84 reversed sign when execution order was flipped on the same node — e.g. +18.5% in `AB` order versus −2.4% in `BA` order.
- Gate 3 blocked 85 proposals (13 at the pre-benchmark CPU unit smoke and 72 at post-benchmark fidelity, SLO, or isolated review gates), including 37 that won their timing benchmarks, such as a faster `vLLM` patch that collapsed three random seeds to identical outputs and two `Slime` patches (+40.4% and +43.2%) that failed quality checks.
- Gate 4 periodic whole-step verification caught and automatically reverted two faulty batches (6 patches total) among patches clearing all single-stage checks: the colocated wake-up OOM and a +8.96% paired whole-step regression.
- On the same 239 proposals completing at least two valid paired blocks, accepting any positive Block 0 passes 33/33 surviving merges but admits 77 historically rejected proposals outside Gate 3, while the Empirical-Bayes moderated-$t$ rule (Eq. (3)) at $n=2$ passes 20/33 merges and admits only 11/176 rejected proposals — 7.0× fewer than the Block 0 > 0% rule.
- Across the 471-proposal corpus, workers accumulated 7,612 structured knowledge entries and 1,213 dead-end warnings, with 80.1%–81.5% of parseable citations referencing findings authored by a different worker, and crash/unit-test failure rates fell from first to second half (23.0% → 11.4% on `verl`; 14.1% → 0.0% on `vLLM`).
- In the balanced same-window AB/BA whole-step pairing for the final 8-GPU `verl` stack, non-environment stage time fell 2.47× (1,297.9 → 526.0 s), whole-step wall time 2.32× (1,715.3 → 731.3 s; throughput 4.55M → 9.84M tok/h), actor-update time 5.06× (872.1 → 174.1 s), and rollout generation 1.20× (410.2 → 336.6 s).

---
## Three audit findings: verification cannot be collapsed into a single timing check

> "Three audit findings establish why verification cannot be collapsed into a single timing check."

| Gate | Blocked | Mechanism / examples |
|---|---|---|
| Gate 1 — static prechecks | 65 proposals | Frozen-path edits, unauthorized precision switches, telemetry violations, and duplicate diffs blocked before allocating a GPU; estimated saving 478.5 mean (309.1 median) GPU-hours, based on per-stack benchmark cost distributions |
| Gate 2 — paired statistics | 105 timing false positives, plus 120 slower or crashing candidates | Overlapping subsets inside the 105-proposal false-positive bucket: all 105 achieved a positive speedup on at least one block, 72 won their first block (Block 0), and 84 reversed sign when baseline and candidate order was flipped on the same node (+18.5% in `AB` vs −2.4% in `BA`, as an example) |
| Gate 3 — fidelity / SLO / isolated review | 85 proposals: 13 at pre-benchmark CPU unit smoke, 72 at post-benchmark fidelity, SLO, or isolated review gates | Included 37 proposals that won their timing benchmarks: the Section 2 gradient-drift veto, a faster `vLLM` patch that collapsed three random seeds to identical outputs, and two `Slime` patches (+40.4% and +43.2%) that failed quality checks |
| Gate 4 — periodic whole-step verification | 2 faulty batches, 6 patches total, automatically reverted | Caught even among patches clearing all single-stage checks: the colocated wake-up OOM analyzed in Section 5.3, and a +8.96% paired whole-step regression |

The chunk opens mid-caption for Figure 4: outliers clamped, shaded quadrants mark order-flip regressions, red diamonds mark Gate-3 timing-winning vetoes, and panel (c) compares five Gate-2 decision rules on the same 239 proposals.

## Empirical Validation of Conservative Empirical-Bayes Gating (Eq. (3))

To test whether conservative Empirical-Bayes moderation adds measurable value beyond simpler gating rules, the authors replayed all **239 proposals** in the audited cohort that completed at least two valid paired blocks: 33 of 36 surviving merges completing ≥2 paired blocks (three entered via single-block or contract-ratified tracks), 24 Gate-3 timing-winning vetoes, 6 Gate-4 rollbacks, and 176 proposals rejected outside Gate 3 (Figure 4b–c). In Figure 4b, surviving merges cluster tightly along the positive diagonal — only 1/33 flipped sign between Block 0 and Block 1 — whereas 66/176 (37.5%) of proposals rejected outside Gate 3 fall in the shaded sign-flip quadrants.

| Gate-2 rule (same 239 proposals, Figure 4c) | Surviving merges passed | Historically rejected (outside Gate 3) admitted |
|---|---|---|
| Accept any positive first block (Block 0 > 0%) | 33/33 | 77 admitted |
| Single-block threshold at the calibrated A/A 95th-percentile log-ratio floor ($d_0 > 0.015$, ≈1.5% latency reduction) | 28/33 (drops five merges) | 38 admitted |
| Unmoderated paired-$t$ test at the same sequential Bonferroni level ($\alpha/3$, $\alpha = 0.05$, df = 1, $t_{crit} = 19.08$) | 9/33 (27%) at $n = 2$; 20/33 across all collected blocks | 2 admitted |
| Empirical-Bayes moderated-$t$ rule, Eq. (3), at $n = 2$ | 20/33 — 2.2× the unmoderated paired-$t$ recall | 11/176 admitted — 7.0× fewer than Block 0 > 0% |
| Empirical-Bayes moderated-$t$ rule, separate fixed-horizon evaluation over all collected blocks | 27/33 (82%) — the remaining six entered via non-inferiority or contract-ratified tracks | 11/176 admitted |

The chunk text describes four of the five rules named in the Figure 4c caption; no fifth rule is specified in this chunk.

## Adapter Granularity Lessons

Operating the same verification core across three engines clarified two adapter-design rules:

1. Serving adapters separate warm steady-state evaluation from cold-start startup optimization so persistent-cache warmup does not confound steady-state throughput.
2. Colocated RL adapters enforce multi-phase sleep/wake windows and paired relative KL checks as minimum fidelity units, preserving cross-phase drafter state and hybrid-attention scheduling (Appendix A2).

## Cross-Worker Context Reuse Across Campaigns

Across the 471-proposal corpus, workers accumulated 7,612 structured knowledge entries and 1,213 dead-end warnings, with 80.1%–81.5% of parseable citations referencing findings authored by a different worker. In a first-half versus second-half split:

| Rate | `verl` | `vLLM` |
|---|---|---|
| Crash and unit-test failures | 23.0% → 11.4% | 14.1% → 0.0% |
| Duplicate and contract rejections | 10.1% → 2.7% | 14.1% → 8.4% |

These campaign-level trends are observational rather than controlled ablations of individual exploration components (Appendix A4), but they align directly with the read-only handoff and claim-time prior-art loop in Section 2.4.

## 4 Primary Evaluation: Long-Context Coding-Agent RL

The deepest end-to-end test targets an 8-GPU `verl` coding-agent RL stack running **Qwen3.5-35B-A3B** (a hybrid Gated DeltaNet (GDN) plus 256-expert MoE architecture) at full 262,144-token context with zero truncation. The frozen starting baseline already incorporates vLLM decode CUDA graphs, aligned Mamba prefix caching, one-step asynchronous (lag-1) partial rollout with stale dropping, 192-way sandbox concurrency, Flash Linear Attention (FLA) autotuning, and incremental gateway tokenization, establishing a strong reference before StackEvolve makes its first edit.

### 4.1 End-to-End Speedups and Layer-by-Layer Attribution

Table 3 and Figure 1a summarize the progression from the frozen tuned baseline to the final evolved `verl` stack across both balanced same-window pairing and cross-time campaign snapshots (milestone scope in Appendix A1), using mean wall times across blocks and geometric-mean paired speedups for the controlled pairing.

| Stage time | Balanced same-window AB/BA | Cross-time campaign snapshots |
|---|---|---|
| Non-environment stage | 2.47× (1,297.9 → 526.0 s; 2.32× token-normalized) | 3.81× (1,467.2 → 385.3 s) |
| Whole-step wall time | 2.32× (1,715.3 → 731.3 s; 2.18× token-normalized; 4.55M → 9.84M tok/h) | 3.09× (1,986.2 → 642.0 s) |
| Actor-update wall time | 5.06× (872.1 → 174.1 s) | 5.14× (928.8 → 180.6 s) |
| Rollout generation time | 1.20× (410.2 → 336.6 s) | 2.75× (523.9 → 190.3 s) |

The progression spans three autonomous optimization waves: BF16 kernel and scheduling patches, followed — once kernel headroom narrowed — by agent-engineered multi-token prediction (MTP) and selective routed-expert FP8, both ratified through Gate 1's contract-change protocol after passing parity and drift checks.

**Wave 1 — BF16 kernel and scheduling patches.** 25 AI-authored patches compressed actor-update wall time from 928.8 to 195.1 s and cut non-environment stage time 2.89× (1,467.2 → 507.6 s; whole-step 2.34×). They spanned: FlashAttention-3 (FA3) enablement, GPU-resident boundary tensors, 1024-row FP32 LM-head chunking, fused FP32 RMSNorm, folding routing scales ahead of the MoE down-projection general matrix multiplication (GEMM), finer-grained CUDA graph batch-size capture schedules, zero-copy GDN weight views, and three-stage lockstep FSDP scheduling.

**Wave 2 — Native speculative decoding (MTP, $k = 3$).** With co-tuned memory utilization, batched-token cap, and safe drafter state snapshot/restore across colocated sleep cycles, MTP won 8/8 paired multi-phase rollout blocks (+5.36% end-to-end across wake, rollout, and sleep phases, $p = 0.00155$) and accelerated direct rollout generation by 1.33× (66.1%–66.7% acceptance).

**Wave 3 — Selective routed-expert MoE-FP8 rollout.** Quantizing *only* inference-side 3D routed-expert GEMMs to blockwise 128 × 128 E4M3 cut per-GPU model memory from 67.10 to 36.36 GiB (−45.8%) and expanded KV-cache capacity by +57.8% (614k → 969k tokens). All numerically sensitive components — Attention, GDN, MoE routers, LM head, KV cache, the MTP drafter (guarded against config leakage), and the entire FSDP learner — remained in BF16/FP32. Because each weight sync re-quantizes FP8 scales directly from BF16 master weights rather than compounding quantized copies, rollout precision stays anchored to the BF16 learner. Parity checks confirmed exact loss agreement (0.0), gradient-norm relative difference 0.00157, and 3/3 contract-ratification Proximal Policy Optimization (PPO) Kullback–Leibler (KL) divergence gates (KLmax ≤ 0.010; clip fraction 0.0073–0.0090 ≪ 0.030). On the full-context snapshot, non-environment time fell to 385.3 s (3.81×) and whole-step wall time reached 642.0 s (3.09×).

Finally, an autonomous sticky least-loaded episode router (eliminating replica skew from 1.75 to 1.00) and an asynchronous local-NVMe checkpointer (cutting foreground save stalls from 970 to 41–55 s; Appendix A6) complete the release stack.

### 4.2 Same-Node Paired Ablation, Whole-Step Pairing, and Sandbox Boundary

Cross-time snapshots reflect live campaign behavior, including external sandbox drift (Figure 5a). To separate genuine kernel and scheduling gains from cross-day cluster variance, two complementary same-node AB/BA evaluations were run at full context: a five-stage isolated ablation (two blocks per stage, 10/10 blocks complete with runtime activation checks) and the balanced two-block same-window whole-step comparison (Block 0 AB + Block 1 BA) reported in Table 3 (per-block receipts in Appendix A2). Figure 5b reports each stage transition strictly in its native protocol alongside end-to-end whole-step measurements.

| Isolated same-node measurement | Speedup | Times |
|---|---|---|
| Evolved learner, isolated update-only AB/BA pairing | 5.95× (−83.2%) | 408.30 → 68.57 ms per 1k original valid tokens |
| — of which compute and memory kernels | 2.12× | 397.50 → 187.18 ms/1k tok |
| — of which cross-rank lockstep scheduling and zero-advantage folding (Section 5.1) | 3.21× | — |
| Isolated rollout replay (median aggregate request-ms per 1k tokens): speculative MTP | 1.33×, acceptance 66.1%–66.7% | 11,034.1 → 8,294.2 ms |
| Isolated rollout replay: selective MoE-FP8 | 1.12×, acceptance 66.4%–67.0% | 8,249.8 → 7,357.9 ms |

Comparing the two whole-step regimes highlights why same-window controls complement longitudinal snapshots: baseline non-environment time ran faster during the paired window (1,297.9 vs. 1,467.2 s) alongside natural multi-turn trajectory variation across two-step steady-state blocks, while actor compression reached 5.06× geomean (4.35×–5.88× across blocks).

**Covers:** Figure 4 caption fragment (outliers clamped; shaded order-flip quadrants; Gate-3 veto diamonds) and the 471-proposal verification audit — Gate-1/2/3/4 disposition counts, Empirical-Bayes gating validation on 239 proposals (Figure 4b–c), adapter granularity lessons, cross-worker context reuse — and Section 4 "Primary Evaluation: Long-Context Coding-Agent RL" through Sections 4.1 and the opening of 4.2 (end-to-end speedups, MTP, selective MoE-FP8, same-node paired ablation; chunk ends mid-Section 4.2).
