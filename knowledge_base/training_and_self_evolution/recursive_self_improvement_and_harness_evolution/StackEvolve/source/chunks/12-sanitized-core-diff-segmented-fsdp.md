# **Sanitized** **Core** **Diff** _·_ **Segmented** **FSDP**

**Sanitized** **Core** **Diff** _·_ **Segmented** **FSDP** **Learner** **(Fixed** _N_ **orig;** **Exact** **Fallback)**

```
  - for seg in rank_segments[r]: grad += fsdp_fwd_bwd(seg) / N_orig
  + S_r = sort_desc_by_len(rank_segments[r]) # Stage 1 (-29.8%): align stragglers
  + if beta_kl == 0 and beta_ent == 0: # Zero-adv tokens have bitwise-zero grad
  + S_all = sort_desc_by_len(all_gather_object([s for s in S_r if has_nz_adv(s)]))
  + R = max(1, ceil(len(S_all) / W)) # Round-robin deal + dummy4tok() tail pad
  + plan_r = [S_all[j*W+r] if j*W+r < len(S_all) else dummy4tok() for j in range(R)]
  + else: plan_r = pad_to_max_rank(S_r, dummy4tok()) # Exact KL/entropy fallback

  + for seg in plan_r: grad += fsdp_fwd_bwd(seg) / N_orig # Denominator unchanged

```

**3.** **Gate-by-Gate** **Verification** **Trace:**

**Gate** **1** **(AST/Scope)** **Gate** **2** **(AB/BA)** **Gate** **3** **(Fidelity/Rev.)** **Gate** **4** **(Whole-Step)**

PASS (0 GPU; no precision or PASS: 185 _._ 50 _→_ 57 _._ 82 ms/1k PASS: gradient-norm parity PASS: cleared

frozen-path edits) tok ( ; blocks, verified; isolated reviewer whole-step check with

PASS: 185 _._ 50 _→_ 57 _._ 82 ms/1k
tok (3 _._ 21 _×_ ; blocks 3 _._ 86 _×_,
2 _._ 71 _×_ ); exact _N_ orig parity

PASS: gradient-norm parity

verified; isolated reviewer

confirmed fallback contract

PASS: cleared colocated

whole-step check with zero

errors

**4.** **Outcome** **&** **Shared-Context** **Writeback:** Primary driver of the 25-patch BF16 actor-update compression
(928 _._ 8 _→_ 195 _._ 1 s; 5 _._ 95 _×_ paired learner); knowledge base recorded the _β_ KL= _β_ ent=0 precondition so downstream

workers preserved the exact fallback across subsequent actor patches.

26

StackEvolve: Autonomous Optimization of AI Systems Technical Report

**[CASE** **2** _·_ **ROLLED** **BACK** _→_ **RE-LANDED]** **Zero-Copy** **GDN** **Weight** **Views** **&** **Gate-4** **OOM** **Isolation**
**(** `verl` **262k** **RL;** _−_ 3 _._ 0% **Rollout)**

**1.** **Bottleneck** **Signal** **&** **Prior** **Dead-Ends:** Separate linear-attention `QKVZ` and decay ( _β_ / _α_ ) projections added

rollout launch overhead across 40 hybrid layers. Two earlier naive copy-fusion patches were blocked and

logged in the read-only failure ledger: copying weights into a separate fused matrix went stale immediately

after step-0 in-place `update_weights()` (large logprob drift) or invalidated CUDA graph capture.

**2.** **Sanitized** **Mechanism** **&** **Post-Rollback** **Memory** **Attribution:** Reading both dead-end entries, a worker
allocated one contiguous buffer (7 _._ 5 MB metadata) and rebound the original `Parameter` tensors as zero-copy

row views so in-place weight sync refreshed the fused GEMM automatically:

**Sanitized** **Core** **Diff** _·_ **Zero-Copy** **Contiguous** **Parameter** **Views** **(7.5 MB** **Overhead)**

```
 - W_fused = torch.cat([qkvz.weight, ba.weight], dim=0).clone() # Stale after step-0 sync!
 + buf = torch.empty((r_qkvz + r_ba, hidden), dtype=w.dtype, device=w.device)
 + buf[:r_qkvz].copy_(qkvz.weight.data); buf[r_qkvz:].copy_(ba.weight.data)
 + qkvz.weight.data = buf[:r_qkvz]; ba.weight.data = buf[r_qkvz:] # Live zero-copy views

 + out = F.linear(x, buf) # Single fused GEMM; CUDA-graph and in-place sync safe

```

After landing alongside two sibling patches, Gate 4’s periodic whole-step check hit a colocated engine wake-up

`CUDA` `OOM` and auto-reverted the entire 3-patch batch. A follow-up worker audited the rollback ledger, separated per-patch footprints (7 _._ 5 MB zero-copy views vs. 35 _._ 95 GB/rank retained past phase offload by a sibling

optimizer-offload patch), and re-submitted the view patch alone.

**3.** **Gate-by-Gate** **Verification** **Trace:**

**Gate** **1** **(AST/Scope)** **Gate** **2** **(AB/BA)** **Gate** **3** **(Fidelity/Rev.)** **Gate** **4** **(Whole-Step)**

PASS (0 GPU; BF16 views only; PASS: _−_ 3 _._ 0% paired rollout PASS: step-0 and step-1 Batch 1: OOM _→_

scope clean) latency across balanced AB/BA weight-sync logprob parity Re-submit alone:

PASS: _−_ 3 _._ 0% paired rollout

latency across balanced AB/BA

blocks

PASS: step-0 and step-1

weight-sync logprob parity

confirmed; CUDA graph intact

Batch 1: OOM _→_ Auto-Revert.

Re-submit alone: PASS (0

OOM)

**4.** **Outcome** **&** **Shared-Context** **Writeback:** Valid kernel optimization recovered cleanly without keeping the

leaking sibling patch; failure log recorded the 35 _._ 95 GB/rank offload-retention trap and the zero-copy view

pattern for future colocated fusions.

**[CASE** **3** _·_ **SCOPED** **MERGE** **vs.** **GATE-2** **BLOCK]** **cuBLASLt** _N_ =1024 _→_ 1025 **GEMV** **Shape** **Cliff** **&**
**Anti-Generalization** **Guard** **(** `vLLM` **;** +2 _._ 65% **vs.** _−_ 8 _._ 90% **)**

**1.** **Microprobe** **Diagnosis:** Nine targeted GPU microbenchmarks on `shared_expert.gate_up_proj`
( _K_ =2048 _, N_ =1024) exposed a sharp cuBLASLt dispatch cliff: default `TN` GEMV achieved only 295 GiB/s
(13 _._ 24 _µ_ s) at _N_ =1024, whereas adding one column ( _N_ =1025) jumped 2 _._ 90 _×_ to 855 GiB/s (4 _._ 58 _µ_ s). Weight

padding introduced numerical drift and was discarded before submission.

**2.** **Sanitized** **Whitelisted** **Fix** **vs.** **Blind** **Generalization** **Attempts:** The worker instead cached a bit-exact contiguous transpose (4 MiB/layer _×_ 40 = 160 MiB/replica) dispatched strictly at 1 _≤_ _M_ _≤_ 4 on the measured cliff

layer. Two follow-up workers then tried generalizing the identical transpose across five additional GEMV layer

families:

**Sanitized** **Core** **Diff** _·_ **Whitelisted** **Contiguous** **NNT** **Dispatch** **(Bit-Exact** **Parity)**

```
 - out = F.linear(x, weight) # Default TN at N=1024 hits 295 GiB/s kernel cliff
 + weight_t = weight.t().contiguous() # Load-time exact copy; 160 MiB/replica total
 + if is_shared_expert_gate_up and 1 <= x.shape[0] <= 4 and x.ndim == 2:
 + out = torch.mm(x, weight_t) # NNT dispatch: 1.96–2.49x microkernel speedup

 + else: out = F.linear(x, weight) # Untouched for M > 4 and all other GEMV layers

```

**3.** **Gate-by-Gate** **Verification** **Trace** **(Scoped** **Candidate** **vs.** **2** **Generalized** **Follow-Ups):**

**Gate** **1** **(AST/Scope)** **Gate** **2** **(AB/BA)** **Gate** **3** **(Fidelity/Rev.)** **Gate** **4** **(Whole-Step)**

All 3 PASS (0 GPU; BF16 Scoped: PASS (+2 _._ 65% E2E). Scoped: PASS (0 _._ 000000 65K Scoped: PASS

bit-exact transpose, valid scope) Gen. A: FAIL ( ). Gen. parity, no compile). Gen. A/B: clears serving eval)

Scoped: PASS (+2 _._ 65% E2E).
Gen. A: FAIL ( _−_ 8 _._ 90%). Gen.

B: FAIL (crash)

Scoped: PASS (0 _._ 000000 65K

parity, no compile). Gen. A/B:

skipped

Scoped: PASS (merged; stack

clears serving eval)

**4.** **Outcome** **&** **Shared-Context** **Writeback:** Preserved the bit-exact +2 _._ 65% single-layer win (contributing to the evolved `vLLM` stack winning 6/6 matched-topology workloads) while Gate 2 blocked both overgeneralizations; dead-end ledger recorded the exact _N_ =1024 _, M_ _≤_ 4 scope boundary, halting wasted GEMV

sweeps.

27

StackEvolve: Autonomous Optimization of AI Systems Technical Report

**[CASE** **4** _·_ **VETOED** **AT** **GATE** **3** _·_ **FAST-YET-INVALID]** +20 _._ 35% **Actor** **Speedup** **Masking** 0 _._ 5396 **Gra-**
**dient** **Drift** **(** `verl` **262k** **RL)**

**1.** **Proposal** **Submission:** An autonomous worker submitted a learner refactor that accelerated actor updates by
+20 _._ 35% in paired same-node timing. Its self-authored local check script exited with status 0, and its accompa

nying author notes asserted full numerical parity with the parent trunk.

**2.** **Why** **Timing** **&** **Exit-0** **Checks** **Missed** **It** **(Sanitized** **Failure** **Mechanism):** Because the patch touched only

editable learner modules with no forbidden dtype casts, Gate 1 passed, and because the optimization genuinely

ran faster, Gate 2’s order-balanced AB/BA test legitimately passed. However, a permissive branch inside the

candidate’s check script masked a severe backward-pass discrepancy:

**Sanitized** **Evidence** **Contrast** _·_ **Untrusted** **Author** **Claim** **vs.** **Sealed** **Evidence** **Bundle**

```
 # Excluded from Gate-3 reviewer (untrusted proposer workspace):
 - author_notes: "Actor +20.35% faster; local_check.py exited 0; full parity confirmed."
 # Delivered to Gate-3 isolated reviewer (checksummed harness evidence directory):
 + paired_timing: +20.35% (AB/BA balanced, workload keys matched)

 ! parity_receipt: rel_grad_norm_diff = 0.5396 [SEVERE GRADIENT DRIFT – masked in branch]

```

**3.** **Gate-by-Gate** **Verification** **Trace:**

**Gate** **1** **(AST/Scope)** **Gate** **2** **(AB/BA)** **Gate** **3** **(Fidelity/Rev.)** **Gate** **4** **(Whole-Step)**

PASS (0 GPU; no forbidden PASS: +20 _._ 35% paired AB/BA VETO: author prose excluded; Not reached (blocked

casts or frozen-path edits) speedup (real timing gain) sealed bundle exposed trunk merge)

PASS: +20 _._ 35% paired AB/BA

speedup (real timing gain)

VETO: author prose excluded;

sealed bundle exposed 0 _._ 5396

grad drift

Not reached (blocked before

trunk merge)

**4.** **Outcome** **&** **Regression** **Hardening:** Blocked cleanly before touching trunk; the failure signature (exit-0

permissive check masking out-of-bound gradient drift) was encoded into the 17-fixture offline regression suite

so future checks catch it deterministically.

**[CASE** **5** _·_ **REJECTED** **AT** **INTEGRATION** _→_ **RECOVERED]** +57 _._ 1% **Sparse** **Skipping** **Deadlock** _→_
**Empty-CP** **Autograd** **Guard** **(** `Slime` **Megatron** **+** **SGLang)**

**1.** **The** **Isolated** **Replay** **Trap:** An early `Slime` worker eliminated zero-advantage microbatches during actor
updates and measured a +57 _._ 1% speedup on isolated replay fixtures. However, replay fixtures over-represented
zero-advantage microbatches by 1 _._ 81 _×_ (89 _._ 7% vs. 49 _._ 6% in live training) and lacked full 3D-parallel micro
batch diversity. During pre-merge colocated multi-turn integration, an entire context-parallel (CP) rank emptied on a prompt-only microbatch while peer ranks entered collective synchronization, triggering a 600 _._ 0 s
`ALLTOALL_BASE` deadlock.

**2.** **Dead-End** **Recall** **&** **Verified** **Autograd-Guard** **Recovery:** The rejected proposal and its exact collective
deadlock root cause were written to the read-only failure ledger. Reading that warning, a later worker imple
mented TP+CP zero-loss-mask compaction with a graph-connected zero-contribution autograd guard so empty

CP ranks still execute identical backward collectives with zero numerical contribution:

**Sanitized** **Recovery** **Diff** _·_ **Megatron** **TP+CP** **Empty-Rank** **Autograd** **Guard**

```
 + keep_rows = torch.nonzero(flat_mask != 0, as_tuple=False).squeeze(-1)
 + log_prob = torch.zeros(flat_mask.shape[0], dtype=torch.float32, device=logits.device)
 + if keep_rows.numel() == 0: # Empty CP rank on prompt-only microbatch
 + log_prob = log_prob + 0 * logits[:1, :1].sum() # Zero grad; keeps bwd ALLTOALL_BASE!

 + else: log_prob[keep_rows] = vocab_parallel_logprobs(logits[keep_rows], targets[keep_rows])

```

**3.** **Gate-by-Gate** **Verification** **Trace** **(Early** **Naive** **Skip** **vs.** **Guarded** **TP+CP** **Compaction):**

**Gate** **1** **(AST/Scope)** **Gate** **2** **(AB/BA)** **Gate** **3** **(Fidelity/Rev.)** **Gate** **4** **(Whole-Step)**

Both PASS (0 GPU; valid Early: +57 _._ 1% replay. Guarded: PASS (logprob parity Early: blocked at

Megatron learner scope) Guarded: PASS ( ; zero integration (600 s

Early: +57 _._ 1% replay.
Guarded: PASS (+2 _._ 6%

compaction)

Guarded: PASS (logprob parity
max 0 _._ 0158 _≤_ 0 _._ 15; zero

deadlock)

Early: blocked at pre-merge

integration (600 s deadlock; 0

rollbacks). Guarded: PASS
