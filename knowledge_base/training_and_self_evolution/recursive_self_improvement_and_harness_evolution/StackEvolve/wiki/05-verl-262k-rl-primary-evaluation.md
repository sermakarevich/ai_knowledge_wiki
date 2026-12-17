> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Primary verl 262k RL evaluation: end-to-end progression and lockstep FSDP

**In one sentence:** On an 8-GPU node running Qwen3.5-35B-A3B at 262k context, the evolved `verl` stack reaches 3.09× whole-step (3.81× non-environment) and 2.32× in balanced same-window pairing, all four paired whole-step executions pass the stated gradient and clip bounds, and the first detailed optimization cuts lockstep FSDP update latency 3.21× by aligning, folding, and re-dealing segments at a fixed loss denominator.

## Key points

- All four paired whole-step executions passed evidence, sandbox cleanup, finite-gradient, and clip-fraction bounds, with clip fraction 0.0086–0.0092 ≪ 0.030 and gradient norm reported as 0.102–0.116 vs. 0.094–0.095; per-block KL diagnostics and an upstream `vLLM` 0.19.1 multi-turn alignment fix are in Appendix A2.
- The frozen baseline on the 8-GPU node (tuned BF16 CUDA graphs, prefix caching, lag-1 rollout, 192 concurrency) took 1,986.2 s per step, 1,467.2 s non-environment time, and 928.8 s actor time.
- Adding kernel and scheduling patches (25 AI patches: FA3, GPU boundaries, LM-head, fused norm, lockstep FSDP, zero-copy views) cut actor time to 195.1 s, non-environment time to 507.6 s (2.89×), and step time to 848.4 s (2.34×).
- Contract-ratified speculative MTP with native _k_ = 3 and a drafter sleep/restore guard won 8/8 multi-phase comparisons (+5.36%) with paired rollout 1.33× at 66.4% acceptance, and selective inference routed-expert MoE-FP8 (learner/attention/GDN/KV/drafter kept BF16) then brought non-environment time to 385.3 s (3.81×), step time to 642.0 s (3.09×), and actor speedup to 5.14×.
- Release hardening (sticky least-loaded episode routing and async local-NVMe checkpointing) cut replica skew from 1.75 to 1.00 and checkpoint save stall from 970 s to 41–55 s, while the balanced 2-block same-window AB/BA pairing of frozen baseline vs. release stack on the identical node and window measured non-environment 1,297.9 → 526.0 s (2.47×), step 2.32× (2.18× norm), and actor 5.06×.
- Across the 297-proposal `verl` campaign, token-normalized actor speedup (ms/1k valid tokens) climbs smoothly to 5.67× and connects to the controlled fixed-batch paired learner anchor of 5.95×, even though raw whole-step speedup dips to 0.91× under a +235% external sandbox spike before its 3.09× peak (3.81× non-environment).
- External environment execution grows from 26% to 40% of step wall time because Docker images and `pytest` suites are frozen so rewards cannot drift, shared container pools add tail variance, the baseline already overlapped rollouts via lag-1 scheduling and 192-way concurrency, and once GPU compute falls nearly fourfold the immutable test execution dominates what remains.
- In lockstep FSDP the step is priced by the sum of per-round stragglers Σ_j max_r c_{r,j}, not by per-rank token totals, so a local 4-token dummy swap only cut update latency 12.2% (590.0 → 518.2 s), whereas longest-first alignment (−29.8%), zero-advantage slot folding (−39.6%), and cross-rank re-dealing (−21.7%) together support the Figure 6 claim of 3.21× paired update latency at fixed _N_orig_.

---
## Table 3: End-to-end 262k `verl` progression

Table 3 is headed, verbatim in substance:

> **End-to-end 262k** `verl` **progression (8-GPU node, Qwen3.5-35B-A3B).** Top rows report cross-time whole-step snapshots across major milestones; the bottom row reports balanced 2-block same-window AB/BA pairing on the final release stack (mean wall times across blocks with geometric-mean paired speedups; per-block receipts in Appendix A2). Non-environment time sums actor, generation, and boundary stages.

| System milestone | Scope / gate | Key mechanism additions | Measured readings |
|---|---|---|---|
| Frozen baseline | Tuned BF16 CUDA graphs, prefix caching, lag-1 rollout, 192 concurrency | — | Step 1,986.2 s; non-environment 1,467.2 s (actor 928.8 s) |
| + Kernel & sched. (BF16) | 25 AI patches | FA3, GPU boundaries, LM-head, fused norm, lockstep FSDP, zero-copy views | Actor 195.1 s; non-environment 507.6 s (**2.89×**); step 848.4 s (2.34×) |
| + Speculative MTP (contract-ratified) | AI MTP | Native _k_ = 3 MTP, drafter sleep/restore guard | Multi-phase 8/8 wins (+5.36%); paired rollout 1.33× (acc. 66.4%) |
| **Full evolved stack (contract-ratified)** | **AI MoE-FP8** | **Inference routed-expert FP8 only; learner/attn/GDN/KV/drafter BF16** | **Non-env. 385.3 s (3.81×); step 642.0 s (3.09×); actor 5.14×** |
| Release hardening | Routing + async checkpoint | Sticky least-loaded episode routing; async local-NVMe checkpointing | Replica skew 1.75 → 1.00; save stall 970 → 41–55 s |
| **Same-window paired end-to-end** | **2 balanced blocks (AB+BA); Frozen Baseline vs. Release Stack on identical node & window** | — | **Non-env. 1,297.9 → 526.0 s (2.47×); step 2.32× (2.18× norm); actor 5.06×** |

The opening bound check for the paired whole-step executions is reported as: clip fraction 0.0086–0.0092 ≪ 0.030 and gradient norm 0.102–0.116 vs. 0.094–0.095, alongside evidence, sandbox-cleanup, and finite-gradient passes.

## Figure 5: Continuous evolution under sandbox drift

Figure 5's caption states the two measurement views:

> (a) Token-normalized actor-update speedup (ms/1k valid tokens) across the 297-proposal `verl` campaign climbs smoothly to 5.67× and connects to the controlled fixed-batch paired learner anchor (5.95×, star), while raw whole-step speedup dips to 0.91× under a +235% external sandbox spike before reaching its campaign peak of 3.09× (3.81× non-env). (b) Controlled same-node AB/BA paired ablation (10/10 blocks; aggregate request-ms per 1k tokens for rollout rows) and balanced same-window whole-step pairing (2/2 blocks, AB+BA).

The figure's footnotes are: _*BF16+MTP update-only. †Isolated per-token replay. ‡Base vs. Final release (actor 5.06×, rollout 1.20×)._

### Why the external share rises from 26% to 40%

> Finally, Figure 1a and Table 3 explain why external environment execution grows from 26% to 40% of step wall time. Task Docker images and repository `pytest` suites are scientifically frozen so RL rewards cannot drift; shared container pools add independent tail variance; and the starting baseline already overlapped rollouts via lag-1 scheduling and 192-way concurrency. Once GPU compute falls nearly fourfold, immutable unit-test execution and shared-pool variance naturally dominate the remaining wall clock.

## Section 5: Three optimizations in detail

The section introduction frames what follows:

> In live campaigns, evolution naturally closes remaining baseline configuration gaps first (enabling FA3, expanding CUDA graph batch schedules, tuning chunk sizes) before tackling stack- and hardware-specific bottlenecks where no external recipe applies. Below we examine three verified pure-AI optimizations in detail (Figure 6)—each illustrating a concrete systems mechanism, a controlled measurement, and a sharp boundary condition. Two additional cases (compiler de-fusion under piecewise tracing and multi-turn tokenization on `Slime`) appear in Section 7 and Appendix A5, and five sanitized proposal lifecycles—merged wins and ideas blocked at Gates 2–4—appear in Appendix A7.

Figure 6 summarizes all three:

> **Autonomous patches cut lockstep FSDP update latency** 3.21×, **exposed a** 2.90× **GEMV shape cliff, and recovered a** _−_3.0% **zero-copy rollout fusion after batch rollback.** (a) Illustrative four-rank schedule showing how lockstep FSDP barriers pay ∑_j max_r c_{r,j} even when per-rank token totals match; aligning, folding zero-advantage segments, and re-dealing active work cuts paired update latency 3.21×. (b) Measured cuBLASLt bandwidth cliff between adjacent general matrix-vector multiplication (GEMV) widths _N_ =1024 and _N_ =1025 (both under default transpose-layout `TN`; a whitelisted transposed-weight `NNT` kernel recovers the cliff). (c) Zero-copy contiguous weight views keep fused projections automatically synchronized across colocated RL weight updates.

![Figure 6 panels on lockstep FSDP, the GEMV shape cliff, and zero-copy weight views](images/source-p12-1.png)

![Figure 6 panel (c): zero-copy contiguous buffer versus separate-copy fusion](images/source-p12-2.png)

The figure fragments quantify the cliff and the views: 855 GiB/s (4.6 µs) versus 295 GiB/s (13.2 µs) across the adjacent GEMV widths, a 2.90× jump for +1 column, and 7.5 MB zero-copy views contrasted with a 35.95 GB/rank sibling cost in the after-OOM-batch-rollback note.

## 5.1 The slowest rank sets the price of every round

Pretraining balances total tokens per GPU (max_r Σ_j c_{r,j}), and dynamic-sampling RL pipelines such as DAPO filter out zero-advantage groups by resampling, which alters the training data distribution. Under non-packed, fixed-denominator long-context FSDP training, neither recipe suffices. Because every FSDP backward round synchronizes gradients across all eight ranks, the wall clock is governed not by each rank's total tokens but by the sum of per-round stragglers, Σ_j max_r c_{r,j} (Figure 6a). When an early worker swapped zero-advantage segments locally for a minimal 4-token dummy input without changing round structure, update latency dropped by only 12.2% (590.0 → 518.2 s): skipping work on fast ranks left the slowest rank in each lockstep round unchanged.

Across a four-agent handoff through the read-only verdict mirror without web search, StackEvolve workers composed three scheduling transformations inside the segmented learner while keeping the global loss denominator _N_orig_ fixed (Algorithm 2):

1. **Longest-first per-round alignment** (−29.8%, 772.1 → 541.9 s) sorts segments so heavy sequences co-execute across ranks in the same round, with zero skipping and bit-exact loss.
2. **Zero-advantage slot folding** (−39.6%, 520.9 → 314.4 s) removes scattered zero-advantage dummy slots from the lockstep plan while preserving _N_orig_.
3. **Cross-rank active-segment re-dealing** (−21.7%, 320.5 → 251.1 s) gathers active segments across all _W_ ranks, sorts them globally longest-first, and deals them round-robin over ⌈|S_act|/W⌉ rounds.

### Algorithm 2: AI-discovered three-stage lockstep FSDP scheduler

Require per-rank causal segments {S_r}_{r=0}^{W−1}, token advantages _A_t_, the global original valid-token count _N_orig_, and weights (_β_KL_, _β_ent_).

1. _S_r_ ← SortDescendingByLength(_S_r_) — Stage 1: align stragglers (exact for all _β_KL_, _β_ent_).
2. If _β_KL_ = 0 ∧ _β_ent_ = 0 — precondition: zero-advantage tokens have bitwise-zero gradient — filter each _S_r_ to its active segments (Stage 2: fold zero-advantage dummy rounds), then _S_global_ ← SortDescendingByLength(AllGather(_S_r^{act})) and compress to _R_ ← max(1, ⌈|S_global|/W⌉) rounds (Stage 3: compress rounds), dealing _P_r_ ← [_S_global[j·W + r_] if _j·W + r_ < |S_global| else Dummy4TokenSeg() for _j_ ∈ [0, _R_)].
3. Else _P_r_ ← PadToMaxRankLength(_S_r_, Dummy4TokenSeg()) — exact fallback (zero-loss-masked dummy).
4. For each round _j_, _∇θ_ ← _∇θ_ + FSDPForwardBackward(_P_r[j_])/_N_orig_ — fixed global denominator _N_orig_ unchanged.

**Covers:** Table 3 and Figure 5 (pp. 10–11), the external-environment-share paragraph (p. 11), Section 5 introduction and Figure 6 (pp. 11–12), and §5.1 with Algorithm 2 (p. 12).
