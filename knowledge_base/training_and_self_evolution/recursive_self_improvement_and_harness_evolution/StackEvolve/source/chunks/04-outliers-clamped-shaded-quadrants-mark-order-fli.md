# outliers clamped): shaded quadrants mark order-flip

outliers clamped): shaded quadrants mark order-flip regressions; red diamonds mark Gate-3 timing-winning

vetoes. (c) Comparison of five Gate-2 decision rules on the same 239 proposals.

Three audit findings establish why verification cannot be collapsed into a single timing check. First, **Gate 1 static**

**prechecks blocked 65 proposals** (frozen-path edits, unauthorized precision switches, telemetry violations,
and duplicate diffs) before allocating a GPU, saving an estimated 478 _._ 5 mean (309 _._ 1 median) GPU-hours

based on per-stack benchmark cost distributions. Second, **Gate** **2** **paired** **statistics** **blocked** **105** **timing**

**false positives** (plus 120 slower or crashing candidates). These three counts inside the 105-proposal Gate-2

8

StackEvolve: Autonomous Optimization of AI Systems Technical Report

false-positive bucket form overlapping subsets of non-crashing rejected runs: all **105** achieved a positive

speedup on at least one block, **72** won their first block (Block 0), and **84** reversed sign when baseline and
candidate execution order was flipped on the same node—for instance, +18 _._ 5% in `AB` order versus _−_ 2 _._ 4% in `BA`

order. Third, **Gate 3 blocked 85 proposals** (13 at pre-benchmark CPU unit smoke and 72 at post-benchmark

fidelity, SLO, or isolated review gates), including **37 proposals that won their timing benchmarks** —such as

the Section 2 gradient-drift veto, a faster `vLLM` patch that collapsed three random seeds to identical outputs,
and two `Slime` patches (+40 _._ 4% and +43 _._ 2%) that failed quality checks. Even among patches clearing all

single-stage checks, **Gate** **4** periodic whole-step verification caught and automatically reverted two faulty
batches (6 patches total): the colocated wake-up OOM analyzed in Section 5.3 and a +8 _._ 96% paired whole-step

regression.

**Empirical** **Validation** **of** **Conservative** **Empirical-Bayes** **Gating** **(Eq.** **(3)).** To test whether conservative

Empirical-Bayes moderation adds measurable value beyond simpler gating rules, we replayed all **239 proposals**
in the audited cohort that completed at least two valid paired blocks (33 of 36 surviving merges completing
_≥_ 2 paired blocks—three entered via single-block or contract-ratified tracks—24 Gate-3 timing-winning
vetoes, 6 Gate-4 rollbacks, and 176 proposals rejected outside Gate 3; Figure 4b–c). In Figure 4b, surviving
merges cluster tightly along the positive diagonal (only 1 _/_ 33 flipped sign between Block 0 and Block 1),
whereas 66 _/_ 176 (37 _._ 5%) of proposals rejected outside Gate 3 fall in the shaded sign-flip quadrants. Figure 4c
compares five Gate-2 rules on the exact same 239 proposals: accepting any positive first block (Block 0 _>_ 0%)
passes all 33 _/_ 33 merges but admits **77** historically rejected proposals outside Gate 3; raising the single-block
threshold to the calibrated A/A 95th-percentile log-ratio floor ( _d_ 0 _>_ 0 _._ 015, _≈_ 1 _._ 5% latency reduction) still
admits **38** while dropping five merges (28 _/_ 33). Conversely, applying an unmoderated paired- _t_ test at the same
sequential Bonferroni level ( _α/_ 3, _α_ =0 _._ 05, df=1, _t_ crit=19 _._ 08) suppresses spurious passes (2 admitted) but is
severely underpowered at _n_ =2, passing only **9/33 (** 27% **)** of surviving merges (and 20 _/_ 33 across all collected
blocks). Our Empirical-Bayes moderated- _t_ rule (Eq. (3)) bridges this small-sample gap: at _n_ =2, it passes
**20/33** surviving merges (2 _._ 2 _×_ unmoderated paired- _t_ recall) while admitting only **11/176** historically rejected
proposals into review—7 _._ 0 _×_ fewer than Block 0 _>_ 0%; in a separate fixed-horizon evaluation over all collected
blocks, recall rises to **27/33 (** 82% **)** (the remaining six entered via non-inferiority or contract-ratified tracks)

with **11/176** admissions.

**Adapter** **Granularity** **Lessons.** Operating the same verification core across three engines clarified two

adapter-design rules. First, serving adapters separate warm steady-state evaluation from cold-start startup

optimization so persistent-cache warmup does not confound steady-state throughput. Second, colocated RL

adapters enforce multi-phase sleep/wake windows and paired relative KL checks as minimum fidelity units,

preserving cross-phase drafter state and hybrid-attention scheduling (Appendix A2).

**Cross-Worker Context Reuse Across Campaigns.** Across the 471-proposal corpus, workers accumulated
7,612 structured knowledge entries and 1,213 dead-end warnings, with 80 _._ 1%–81 _._ 5% of parseable citations

referencing findings authored by a different worker. In a first-half versus second-half split, crash and unit-test
failure rates dropped sharply on both `verl` (23 _._ 0% _→_ 11 _._ 4%) and `vLLM` (14 _._ 1% _→_ 0 _._ 0%), alongside lower
duplicate and contract rejections (10 _._ 1% _→_ 2 _._ 7% on `verl` ; 14 _._ 1% _→_ 8 _._ 4% on `vLLM` ; Appendix A4). While these

campaign-level trends are observational rather than controlled ablations of individual exploration components,

they align directly with the read-only handoff and claim-time prior-art loop in Section 2.4.

**4** **Primary Evaluation:** **Long-Context Coding-Agent RL**

Our deepest end-to-end test of StackEvolve targets an 8-GPU `verl` coding-agent RL stack running **Qwen3.5-**

**35B-A3B** (a hybrid Gated DeltaNet (GDN) plus 256-expert MoE architecture) at full 262,144-token context

with zero truncation. The frozen starting baseline already incorporates vLLM decode CUDA graphs, aligned

Mamba prefix caching, one-step asynchronous (lag-1) partial rollout with stale dropping, 192-way sandbox

concurrency, Flash Linear Attention (FLA) autotuning, and incremental gateway tokenization, establishing a

strong reference before StackEvolve makes its first edit.

**4.1** **End-to-End Speedups and Layer-by-Layer Attribution**

Table 3 and Figure 1a summarize the end-to-end progression from the frozen tuned baseline to the final

evolved `verl` stack across both balanced same-window pairing and cross-time campaign snapshots (milestone

scope in Appendix A1). In controlled balanced same-window AB/BA whole-step pairing on identical 8-GPU

9

StackEvolve: Autonomous Optimization of AI Systems Technical Report

hardware and input streams (reporting mean wall times across blocks and geometric-mean paired speedups),
the final release stack cuts non-environment stage time by **2.47** _×_ (1 _,_ 297 _._ 9 _→_ 526 _._ 0 s; 2 _._ 32 _×_ token-normalized),
whole-step wall time by **2.32** _×_ (1 _,_ 715 _._ 3 _→_ 731 _._ 3 s; 2 _._ 18 _×_ token-normalized, raising effective throughput
from 4 _._ 55M to 9 _._ 84M tok/h), actor-update wall time by **5.06** _×_ (872 _._ 1 _→_ 174 _._ 1 s), and rollout generation time
by **1.20** _×_ (410 _._ 2 _→_ 336 _._ 6 s). Across cross-time campaign snapshots, the full evolved stack reaches **3.81** _×_
non-environment (1 _,_ 467 _._ 2 _→_ 385 _._ 3 s), **3.09** _×_ whole-step wall time (1 _,_ 986 _._ 2 _→_ 642 _._ 0 s), **5.14** _×_ actor-update
wall time (928 _._ 8 _→_ 180 _._ 6 s), and **2.75** _×_ rollout generation (523 _._ 9 _→_ 190 _._ 3 s).

This progression spans three autonomous optimization waves: BF16 kernel and scheduling patches, followed—

once kernel headroom narrowed—by agent-engineered multi-token prediction (MTP) and selective routed
expert FP8, both ratified through Gate 1’s contract-change protocol after passing parity and drift checks. In
the first wave, **25** **AI-authored** **patches** compressed actor-update wall time from 928 _._ 8 to 195 _._ 1 s and cut
non-environment stage time **2.89** _×_ (1 _,_ 467 _._ 2 _→_ 507 _._ 6 s; whole-step 2 _._ 34 _×_ ). These patches spanned the full

software stack: FlashAttention-3 (FA3) enablement, GPU-resident boundary tensors, 1024-row FP32 LM-head

chunking, fused FP32 RMSNorm, folding routing scales ahead of the MoE down-projection general matrix

multiplication (GEMM), finer-grained CUDA graph batch-size capture schedules, zero-copy GDN weight views,

and three-stage lockstep FSDP scheduling.

Once kernel headroom narrowed, coding agents isolated rollout decode throughput and engineered **native**
**speculative decoding (MTP,** _k_ =3 **)** —with co-tuned memory utilization, batched-token cap, and safe drafter
state snapshot/restore across colocated sleep cycles—winning 8/8 paired multi-phase rollout blocks (+5 _._ 36%
end-to-end across wake, rollout, and sleep phases, _p_ =0 _._ 00155) and accelerating direct rollout generation by
1 _._ 33 _×_ (66 _._ 1%–66 _._ 7% acceptance).

Next, coding agents developed **selective routed-expert MoE-FP8 rollout** to relieve MoE weight bandwidth

and KV-cache pressure, clearing contract ratification once agent diagnostics, gradient parity, and drift gates
passed. Quantizing _only_ inference-side 3D routed-expert GEMMs to blockwise 128 _×_ 128 E4M3 cut per-GPU
model memory from 67 _._ 10 to 36 _._ 36 GiB ( _−_ 45 _._ 8%) and expanded KV-cache capacity by +57 _._ 8% (614k _→_ 969k

tokens). All numerically sensitive components—Attention, GDN, MoE routers, LM head, KV cache, the MTP

drafter (guarded against config leakage), and the entire FSDP learner—remained in BF16/FP32. Because each

weight sync re-quantizes FP8 scales directly from BF16 master weights rather than compounding quantized

copies, rollout precision stays anchored to the BF16 learner. Parity checks confirmed exact loss agreement
(0 _._ 0), gradient-norm relative difference 0 _._ 00157, and 3/3 contract-ratification Proximal Policy Optimization
(PPO) Kullback–Leibler (KL) divergence gates (KLmax _≤_ 0 _._ 010; clip fraction 0 _._ 0073–0 _._ 0090 _≪_ 0 _._ 030). On

the full-context snapshot, non-environment time fell to 385 _._ 3 s ( **3.81** _×_ ) and whole-step wall time reached
642 _._ 0 s ( **3.09** _×_ ). Finally, an autonomous sticky least-loaded episode router (eliminating replica skew from 1 _._ 75
to 1 _._ 00) and an asynchronous local-NVMe checkpointer (cutting foreground save stalls from 970 to 41–55 s;

Appendix A6) complete the release stack.

**4.2** **Same-Node Paired Ablation, Whole-Step Pairing, and Sandbox Boundary**

Cross-time snapshots reflect live campaign behavior, including external sandbox drift (Figure 5a). To separate

genuine kernel and scheduling gains from cross-day cluster variance, we conducted two complementary

same-node AB/BA evaluations at full context: a five-stage isolated ablation (two blocks per stage, 10/10 blocks

complete with runtime activation checks) and the balanced two-block same-window whole-step comparison

(Block 0 AB + Block 1 BA) reported in Table 3 (per-block receipts in Appendix A2).

Figure 5b reports each stage transition strictly in its native protocol alongside end-to-end whole-step measurements. In _isolated update-only AB/BA pairing_, the evolved learner achieves **5.95** _×_ speedup (408 _._ 30 _→_ 68 _._ 57 ms
per 1k original valid tokens, _−_ 83 _._ 2%), combining standalone stage gains of **2.12** _×_ from compute and memory
kernels (397 _._ 50 _→_ 187 _._ 18 ms/1k tok) and **3.21** _×_ from cross-rank lockstep scheduling and zero-advantage
folding (Section 5.1). On _isolated rollout replay_ (median aggregate request-ms per 1k tokens), speculative
MTP yields **1.33** _×_ (11 _,_ 034 _._ 1 _→_ 8 _,_ 294 _._ 2 ms; acceptance 66 _._ 1%–66 _._ 7%) and selective MoE-FP8 adds **1.12** _×_
(8 _,_ 249 _._ 8 _→_ 7 _,_ 357 _._ 9 ms; acceptance 66 _._ 4%–67 _._ 0%). Comparing the two whole-step regimes highlights why

same-window controls complement longitudinal snapshots: baseline non-environment time ran faster during
the paired window (1 _,_ 297 _._ 9 vs. 1 _,_ 467 _._ 2 s) alongside natural multi-turn trajectory variation across two-step
steady-state blocks, while actor compression reached 5 _._ 06 _×_ geomean (4 _._ 35 _×_ –5 _._ 88 _×_ across blocks).
