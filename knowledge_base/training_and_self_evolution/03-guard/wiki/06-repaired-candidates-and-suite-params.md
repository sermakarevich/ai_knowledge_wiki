> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Repaired Candidates and Suite Params
**In one sentence:** GUARD promotes only the best candidate passing the Soft-HURT gate, allows a single conditional repair when 1 ≤ |Q⁻| ≤ h_rep, logs rejected edits to a deduplicated ledger with no re-execution, and guarantees non-regressive gating via Theorem 1.
## Key points
- Algorithm 1 runs per group g ∈ G with pool size M ≥ 2, uniform seed prompt s₀ (SHARED_SEED_PROMPT), and round budget Tmax; P₁,g holds M parallel copies of s₀ per Eq. (6).
- Each round partitions tasks from W_{t−2,g} and W_{t−1,g} via Eq. (4) into Regressed (Δhurt,t > 0), Unsolved Gap (Δhurt,t = 0 ∧ Δgap,t > 0), and Mastered (Priority_t = 0, pinned).
- Each candidate m builds W^e_{t,g} = Distill(s_{t,m}, B_{t,g}, W_{t−1,g}) and is scored on Q_g; m★ = arg max_m Â_m (= arg max_m R_m) per Eq. (8) is the only candidate tested against the Soft-HURT gate (§4.4).
- If the best candidate fails, repair is tried only if 1 ≤ |Q⁻_{m★}| ≤ h_rep and the repaired W^{rep}_{t,g} passes Soft-HURT; otherwise W_{t,g} ← W_{t−1,g}, so every promoted update obeys Eq. (12).
- Rejected gate decisions log deduplicated active entries to L_g (on-disk JSONL), rendered into B_{t+1,g} at O(1) prompt cost in T; rejected candidates are never re-executed because Δhurt,t+1 reuses their gate scores.
- Read-back cap Lmax ∈ {12, 40}: candidate-level runners store gate metrics plus scrubbed rule excerpts, while the professional-suite runner stores active criterion-removal excerpts (Appendix B).
- Theorem 1 setup fixes Q_g per group, assumes replicate errors {S(τ_{q,r}) − μ_q(W)} are independent across q,r and σ-sub-Gaussian, and bounds evaluations at n_eval = 1 + Tmax(M + I_rep) with I_rep ∈ {0, 1}; conclusion (i) gives S̄(W_T) = S̄(W_0) + ΣΔ_t ≥ S̄(W_0), and (ii) bounds paid-for regressions on promoted rounds by Eq. (15).
---
## Algorithm 1: GUARD harness loop
**Covers:** Algorithm 1 GUARD: reference-free regret-guided harness RSI during adaptation

Require: groups g ∈ G with task sets Q_g; pool size M ≥ 2; uniform seed prompt s₀ (SHARED_SEED_PROMPT); round budget Tmax.

Output: final incumbent W_{T,g} of every group g, where T ≤ Tmax is the last round run.

| Step | Action |
|---|---|
| Init | Derive and cache pre-execution checklists C(q) from public prompts and tool schemas (§4.1) |
| Init | For each group g: W_{0,g} ← empty playbook; L_g ← empty ledger; P_{1,g} ← {s₀, …, s₀} (M parallel candidates, Eq. (6)) |
| Baseline | Solve and self-review Q_g under W_{0,g} on fixed-batch suites (measured baseline) |
| Round t = 1…Tmax, per group | On stateful critic-scored suites, execute round-t online episode under W_{t−1,g} and self-review |
| Round t | Compute Δhurt,t(c), Δgap,t(c), Priority_t(c) from W_{t−2,g}, W_{t−1,g} (§4.2), Eq. (4) |
| Round t | Partition c into Regressed (Δhurt,t > 0) / Unsolved Gap (Δhurt,t = 0 ∧ Δgap,t > 0) / Mastered (Priority_t = 0, pinned) |
| Round t | B_{t,g} ← incumbent W_{t−1,g}, routed partitions, (τ⁺, τ⁻) contrasts, active windowed L_g |
| Round t | For each candidate m with s_{t,m} ∈ P_{t,g}: W^e_{t,g} ← Distill(s_{t,m}, B_{t,g}, W_{t−1,g}); score W^e_{t,g} on Q_g via per-candidate execution rollouts or joint critic pass |
| Select | m★ ← arg max_m Â_m (= arg max_m R_m), Eq. (8); group-standardized fitness |
| Evolve | Select m⁺ ← arg max_m R_m, Eq. (9); select m⁻ ← arg min_{m≠m⁺} R_m; learnings, s⁺_{t+1}, s⁻_{t+1} ← ContrastEvolve(s_{t,m±}, W^e_{t,g}, R_{m±}, |Q±|) with task IDs scrubbed |
| Evolve | P_{t+1,g} ← {s⁺_{t+1}} ⌊M/2⌋ ∪ {s⁻_{t+1}} (M − ⌊M/2⌋), Eq. (10) |
| Close | T ← t; if optional early-stop criterion fires (disabled in all reported runs) then break; return W_{T,g} for every group g |

Quoted context:

> "at test time, each unseen task executes a single pass under frozen W_{T,g}"
> "Distill(s, B, W) compiles a candidate harness playbook under strategy prompt s from regret bundle B and incumbent W, and ContrastEvolve updates the best and worst strategy prompts via Eq. (10)."

## Repair path and promotion gate
**Covers:** promotion decision lines 19–24 of Algorithm 1; gate Eq. (12)

- If Soft-HURT gate (§4.4) accepts W^e_{t,g}, then W_{t,g} ← W^e_{t,g}.
- Else if 1 ≤ |Q⁻_{m★}| ≤ h_rep and repaired W^{rep}_{t,g} passes Soft-HURT, then W_{t,g} ← W^{rep}_{t,g} ([iff] repair).
- Else W_{t,g} ← W_{t−1,g}; record deduplicated active rejection in L_g.
- Verbatim rule: "Any other candidate is rejected, so every promoted update obeys (12)."

## Rejection ledger and stopping
**Covers:** Rejection ledger and stopping paragraph; Lmax suite parameters

- Rejected gate decisions log deduplicated active entries to L_g (an on-disk JSONL log).
- Candidate-level runners store gate metrics and scrubbed rule excerpts with read-back cap Lmax ∈ {12, 40}, while the professional-suite runner stores active criterion-removal excerpts (Appendix B).
- Ledger is rendered into B_{t+1,g} at "O(1) prompt cost in T so refused edits are not repeated verbatim while [iff] refinements remain eligible."
- "Rejected candidates are never re-executed (Δhurt,t+1 reuses their gate scores), and optional early stopping is disabled in all reported runs."

## Theoretical guarantees setup and Theorem 1
**Covers:** §4.5 Theoretical Guarantees; Theorem 1 (Non-Regressive Gating and Concentration), Eqs. (14)–(15)

Setup stated in chunk:

- "For Theorem 1, fix group g ∈ G with fixed Q_g: conditional on prior history, replicate errors {S(τ_{q,r}) − μ_q(W)}_{q ∈ Q_g, r ≤ N_rep} (N_rep ≥ 1 under execution rollouts) are independent across q, r and σ-sub-Gaussian."
- "Over Tmax rounds, at most n_eval = 1 + Tmax(M + I_rep) candidate harnesses are evaluated per group (I_rep ∈ {0, 1} for in-round [iff] repair) against recorded incumbent scores without re-running incumbents; let Δ_t = S̄(W_t) − S̄(W_{t−1})."
- "These results characterize the self-review objective on gated task buffers; held-out accuracy is evaluated empirically in §6. Proofs of Theorem 1, Theorem 2, and Proposition 1 appear in Appendix A."

Theorem 1 (Non-Regressive Gating and Concentration): "Under the gate of (12) and the replicate setup above:"

- (i) No downward drift: "Δ_t > 0 if round t promotes and Δ_t = 0 otherwise", so "Σ S̄(W_T) = S̄(W_0) + Σ_{t=1}^{T} Δ_t ≥ S̄(W_0). (14)"
- (ii) Regressions are paid for: "on every promoted round, with Q⁻_t = Q⁻(W_t, W_{t−1}) the tasks dropping by more than δ_noise, Σ_{q ∈ Q⁻_t} S_q(W_{t−1}) − S_q(W_t) < |Q_g| Δ_t. (15)"

**Covers:** Algorithm 1 lines 1–35; Rejection ledger and stopping paragraph; §4.5 / Theorem 1 items (i)–(ii) with Eqs. (14)–(15)
