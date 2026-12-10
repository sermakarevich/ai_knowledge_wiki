[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Regret Score S(τ) and Strict Gate
**In one sentence:** GUARD scores each trajectory by its mean graded-criterion reward scaled to 100 with a halved strict variant that zeroes blocking sandbox errors, then ranks criteria by paired hurt-plus-gap regret and pools group-relative candidates to evolve the strategy pool.
## Key points
- Continuous score is `S(τ) = 100 · (1/|C_gr(τ)|) Σ r(τ,c)`, the mean reward over graded criteria scaled to 0–100.
- Strict score is 0 on a blocking sandbox error, 100 if all graded criteria pass, and `S(τ)/2` otherwise (Eq. 2).
- Criterion obedience is `obey(c;W) = (1/|T_c(W)|) Σ r(τ,c) ∈ [0,1]`, skipping criteria with `T_c(W_{t-1}) = ∅`.
- Paired regret compares incumbents `W_{t-2}` vs `W_{t-1}`: `Δhurt = max(0, obey_old − obey_new)`, `Δgap = 1 − obey_new`, `Priority = Δhurt + Δgap ∈ [0,2]` (Eq. 4), with `Δhurt = 0` if `t = 1` or the criterion is not graded under both.
- With one binary verdict per criterion after a promotion, Priority separates regressions (`1→0`), unsolved gaps (`0→0`), and mastered checks (`1→1` or `0→1`); a regressed criterion gets its incumbent gap plus its drop, outranking equally obeyed non-regressed criteria.
- Regret bundle `B_{t,g}` splits criteria into three lists sorted by descending Priority (ties by Δhurt): Regressed (`Δhurt > 0`), Unsolved Gap (`Δhurt = 0, Δgap > 0`), Mastered (`Priority = 0`); only diagnostic annotations, not hand-coded edit operators.
- Trajectory pairing orders by `S_strict` (ties by `S`) and pairs top/bottom `(τ+, τ−)` whenever `Δstrict > 0 ∨ Δcont ≥ δcon` with `δcon = 10` (Eq. 5).
- Propose stage samples `M ≥ 2` candidates from `(W_{t-1,g}, B_{t,g})`, picks the winner by within-group standardized fitness `arg max_m Â_m`, contrasts best/worst (ContrastEvolve), takes no gradient step and uses no clipping or KL penalty, with the Soft-HURT gate (§4.4) as trust region.
---
## Score S(τ) and strict S_strict(τ)
**Covers:** chunk 04-score-and-strict (§4.2–4.3, Eqs. 2–5)

| Quantity | Formula |
|---|---|
| Score | `S(τ) = 100 · (1/\|C_gr(τ)\|) Σ_{c ∈ C_gr(τ)} r(τ,c)` |
| Strict score (Eq. 2) | `0` on a blocking sandbox error; `100` if all graded criteria pass; `S(τ)/2` otherwise |

Pre-execution decomposition uses generation–verification asymmetry: long-horizon generation couples `N` constraints and suffers "seen-but-not-carried" omissions, while checking one atomic predicate after execution requires localized `O(1)` attention grounded by Layer 1 sandbox states. Cross-task `Δhurt,t` and Soft-HURT gating then prevent single-instance overfitting [23].

## Paired Regret Ranking (Analyze Stage)
Definition 1 (Criterion obedience and paired regret). For trajectories `T_c(W)` grading criterion `c` under `W` (`T_c(W_{t-1}) = ∅` skipped), criterion obedience is:

> `obey(c;W) = (1/|T_c(W)|) Σ_{τ ∈ T_c(W)} r(τ,c) ∈ [0,1]. (3)`

Entering round `t ≥ 1` with incumbent `W_{t-1}`, comparing the two most recent incumbents `W_{t-2}` and `W_{t-1}` on the same tasks gives:

> `Δhurt,t(c) = max(0, obey(c;W_{t-2}) − obey(c;W_{t-1}))`
> `Δgap,t(c) = 1 − obey(c;W_{t-1})`
> `Priority_t(c) = Δhurt,t(c) + Δgap,t(c) ∈ [0,2] (4)`

where `Δhurt,t(c) = 0` if `t = 1` or `c` is not graded under both compared playbooks.

Both terms are non-negative and parameter-free: a regressed criterion receives its incumbent gap plus its drop, outranking equally obeyed non-regressed criteria (Proposition 1); with one binary verdict per criterion after a promotion, `Priority_t(c) ∈ {2, 1, 0}` separates regressions (`1→0`), unsolved gaps (`0→0`), and mastered checks (`1→1` or `0→1`). In regret terms, `Δgap,t` is the incumbent's shortfall against an oracle harness that satisfies every criterion, and `Δhurt,t` is the negative transfer introduced by the latest promotion.

## Rejected rounds, diagnostic lists, and trajectory contrasts
Execution scoring instead takes `Δhurt,t` from `W_{t-1}` to the rejected winner `W^e_{t-1}` (or its repair `W^{e,rep}_{t-1}`), so the next proposal sees which criteria the refused edit broke, while `Δgap,t` and pinning stay anchored to the incumbent; critic scoring always compares consecutive incumbents (§5).

The signs of the two terms split criteria in the regret bundle `B_{t,g}` into three diagnostic lists, each sorted by descending `Priority_t(c)` (ties broken by `Δhurt,t(c))`:
1. Regressed (`Δhurt,t > 0`), asking the proposer to wrap offending rules in `[iff <trigger>]` preconditions instead of discarding specialized fixes [10];
2. Unsolved Gap (`Δhurt,t = 0, Δgap,t > 0`), targeting persistent gaps;
3. Mastered (`Priority_t = 0`, i.e. `obey(c;W_{t-1}) = 1 ∧ Δhurt,t = 0`), pinning obeyed rules against overwriting.

These lists serve as diagnostic annotations, not hand-coded edit operators: the proposer receives them with the incumbent, trajectory contrasts, and the ledger window, and writes candidate playbooks end-to-end. On tasks with differing scored rollouts, `B_{t,g}` pairs top and bottom trajectories `(τ+, τ−)` (ordered by `S_strict`, ties by `S`) whenever:

> `Δstrict(τ+,τ−) = S_strict(τ+) − S_strict(τ−) > 0 ∨ Δcont(τ+,τ−) = S(τ+) − S(τ−) ≥ δcon, (5)`

(`δcon = 10`). This condition captures partial checklist progress even when blocking errors or critical caps flatten `S_strict`.

## Group-Relative Candidate Pooling and Contrastive Evolution (Propose Stage)
In reinforcement learning, Group Relative Policy Optimization (GRPO) [37] estimates policy advantage without a value network by sampling a group of rollouts from a shared state and standardizing their rewards within the group. Following the training-free group-relative perspective [3], the Propose stage applies this principle to non-parametric harness optimization without updating model weights: it samples `M ≥ 2` candidate harnesses in parallel from `(W_{t-1,g}, B_{t,g})`, selects the winner by within-group standardized fitness (`arg max_m Â_m`), and contrasts the best and worst group candidates (ContrastEvolve) to update the strategy-prompt pool `P_{t,g} = {s_{t,1}, …, s_{t,M}}` across rounds. Unlike GRPO, GUARD takes no gradient step and uses no clipping or KL penalty; `Â_m` only ranks candidates and picks the contrast pair `(m+, m−)`, and the Soft-HURT gate (§4.4) plays the role of a trust region.

What the group buys is credit isolation without a learned critic: all `M` candidates are scored on the same `(W_{t-1,g}, B_{t,g}, Q_g)`, so batch-level task difficulty cancels out. ContrastEvolve scrubs task IDs to `<TASK_ID>`, and outputs contrasts `(s_{t,m±}, W_{t,g}, R_{m±}, |Q_{m±}|)`, learnings, an exploitation prompt `s^{++}_{t+1}`, and a precondition-narrowing prompt `s^{−+}_{t+1}`.
