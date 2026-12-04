[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Promotion Threshold: Hurt vs Delta
**In one sentence:** Promotion requires Hurt < Δt (equation 15, vanishing when Qₜ⁻ is empty), and the chunk then proves the uniform noise bound (16), the per-group gating advantage, the targeted-repair vs passive-discovery bounds, strict regression dominance under multi-rollout grading, and lists the concrete harness constants.
## Key points
- Promotion requires Hurt < Δt, which is equation (15); whenever Qₜ⁻ = ∅ (in particular when ℎmax = 0), the left-hand side vanishes.
- Per-group score noise is σ/√(|Q𝑔|·Nrep)-sub-Gaussian with tail bound Pr|S̄(W) − μ(W)| > ξ ≤ 2 exp(−|Q𝑔|·Nrep·ξ² / 2σ²), and choosing ξ = σ√(2 log(2·n_eval·|G|/α) / (|Q𝑔|·Nrep)) plus a union bound gives |S̄ − μ| ≤ ξ on all evaluations with probability at least 1 − α, yielding μ(W𝑇) ≥ μ(W₀) + ΣΔt − 2ξ, which is (16).
- The evaluation budget is at most n_eval = 1 + Tmax·(M + 𝕀rep) harness evaluations per group (𝕀rep ∈ {0,1}) and n_eval·|G| across all groups, covering W₀, M pool candidates per round, and at most one repaired candidate per round.
- With per-group gating each group advances with probability a𝑔 while a single global gate passes only if every group passes (probability Π𝑔 a𝑔 under independence), so at equal a𝑔 = a the throughput ratio is a/a^|G| = a^(1−|G|) (e.g. 8× for |G| = 4 and a = 0.5).
- Passive discovery needs T_passive ≥ maxⱼ Gⱼ with Gⱼ ∼ Geom(pⱼ), giving 𝔼[T_passive] ≥ H𝐽/−log(1−ϵ) ≥ ((1−ϵ)/ϵ)·H𝐽 (Ω((log J)/ϵ) when ϵ ≤ 1/2); e.g. J = 10 and ϵ = 0.05 give 𝔼[T_passive] ≥ 57.1 rounds.
- Targeted repair splits into Phase 1 (u_{t−1} ≥ bmin, drift ρ·bmin per round with ρ·bmin·𝔼[t₁] ≤ J) and Phase 2 (u_{t₁} < bmin, at most 1 + H_{bmin−1}/ρ extra rounds), giving bound (18) that does not involve ϵ.
- Under multi-rollout grading, Priorityₜ(c) = (1−o𝑐) + max(0, δ𝑐), so a regressed criterion (δ𝑐 > 0) beats a non-regressed one exactly when o𝑐 − o𝑐′ < δ𝑐; in the single-rollout binary case (Kgr = 1) a fresh regression scores Priority = 2 versus at most 1 for any non-regressed criterion, and Priority = 0 holds iff obey(c; W_{t−1}) = 1 and Δhurt = 0.
---
## Promotion condition (eq. 15)
**Covers:** promotion threshold: Hurt vs delta improvement condition
- Promotion requires Hurt < Δt, which is (15).
- Whenever Qₜ⁻ = ∅ (in particular when ℎmax = 0), the left-hand side vanishes.

## Uniform noise bound (eq. 16)
- Conditional on everything observed before a candidate harness evaluation, its |Q𝑔|·Nrep errors {S(τ_{q,r}) − μ_q(W)} are independent across tasks and replicates and σ-sub-Gaussian, so S̄(W) − μ(W) is σ/√(|Q𝑔|·Nrep)-sub-Gaussian with:
  - `Pr|S̄(W) − μ(W)| > ξ ≤ 2 exp(−|Q𝑔|·Nrep·ξ² / 2σ²)`
- Budget: over Tmax rounds each group evaluates W₀, M pool candidates per round, and at most 𝕀rep ∈ {0,1} repaired candidates per round, giving at most `n_eval = 1 + Tmax·(M + 𝕀rep)` harness evaluations per group and `n_eval·|G|` across all groups.
- Choosing `ξ = σ√(2 log(2·n_eval·|G|/α) / (|Q𝑔|·Nrep))` makes each tail probability at most α/(n_eval·|G|); a union bound over the at most n_eval·|G| evaluations gives |S̄ − μ| ≤ ξ for all of them with probability at least 1 − α.
- The union bound remains valid although later candidates and repairs depend adaptively on earlier noise, because each tail bound holds conditionally on the past.
- On this event: `μ(W𝑇) ≥ S̄(W𝑇) − ξ = S̄(W₀) + ΣΔt − ξ ≥ μ(W₀) + ΣΔt − 2ξ`, which is (16).

## Per-group vs global gating
- With per-group gating, group 𝑔 advances in a round with probability a𝑔; a single global gate advances only if every group's candidate passes, which under independence has probability Π𝑔 a𝑔.
- For equal a𝑔 = a the ratio is `a / a^|G| = a^(1−|G|)` (e.g. 8× for |G| = 4 and a = 0.5).

## Targeted repair vs passive discovery (Theorem 2)
- Part (i): the passive learner must observe every invariant, so `T_passive ≥ maxⱼ Gⱼ` where Gⱼ ∼ Geom(pⱼ) on {1, 2, …} is the first round invariant 𝑗 surfaces and the Gⱼ are independent.
- Because pⱼ ≤ ϵ < 1, each Gⱼ stochastically dominates G′ⱼ ∼ Geom(ϵ); coupled as G′ⱼ = ⌈Eⱼ⌉ ≥ Eⱼ with E₁…E𝐽 i.i.d. exponential of rate ν = −log(1−ϵ), exact since `Pr[⌈Eⱼ⌉ > ℓ] = e^(−νℓ) = (1−ϵ)^ℓ`.
- By the Rényi representation of exponential order statistics, maxⱼ Eⱼ = Σ_{ℓ=1}^𝐽 X_ℓ/(ℓν) with X_ℓ i.i.d. Exp(1), so `𝔼[T_passive] ≥ 𝔼[maxⱼ Eⱼ] = H𝐽/−log(1−ϵ) ≥ ((1−ϵ)/ϵ)·H𝐽`, using −log(1−ϵ) ≤ ϵ/(1−ϵ) on (0,1) (giving Ω((log J)/ϵ) when ϵ ≤ 1/2); example J = 10, ϵ = 0.05 gives 𝔼[T_passive] ≥ 57.1 rounds.
- Part (ii): let uₜ be the number of invariants still unresolved after round 𝑡 (u₀ = J) and Fₜ the history of the first 𝑡 rounds; by (a) and (d), resolved invariants never displace unresolved ones in the ranking and stay resolved.
- Phase 1 (u_{t−1} ≥ bmin): by (b) and (c), on {t₁ > t−1} ∈ F_{t−1} with t₁ = min{t : uₜ < bmin}, at least bmin unresolved invariants are targeted and `𝔼[u_{t−1} − uₜ | F_{t−1}] ≥ ρ·bmin`; with Zₜ = (J − uₜ) − ρ·bmin·t the stopped process Z_{t∧t₁} is a bounded-increment submartingale and optional stopping yields `ρ·bmin·𝔼[t₁] ≤ J − 𝔼[u_{t₁}] ≤ J`.
- Phase 2 (u_{t₁} < bmin): if u_{t₁} = 0 (in particular whenever bmin = 1) zero further rounds are needed; if 1 ≤ u_{t₁} ≤ bmin−1 every remaining invariant is targeted every round and resolved independently with probability at least ρ, so the remaining time is dominated by the maximum of ≤ bmin−1 independent Geom(ρ) variables, at most 1 + maxⱼ E′ⱼ with conditional mean at most `1 + H_{bmin−1}/ν′ ≤ 1 + H_{bmin−1}/ρ` at rate ν′ = −log(1−ρ) ≥ ρ.
- Adding the phases gives (18), which does not involve ϵ; under all-or-nothing bundle admission with joint pass probability ρ_bundle > 0 per round, each accepted round resolves min(bmin, u_{t−1}) invariants, needing at most ⌈J/bmin⌉ accepted bundles of mean waiting time 1/ρ_bundle each.

## Strict regression dominance (Proposition 1)
- When round 𝑡−1 promoted, (4) gives Δgap,𝑡(c) = 1 − o𝑐 and Δhurt,𝑡(c) = max(0, δ𝑐), so `Priorityₜ(c) = (1 − o𝑐) + max(0, δ𝑐)`; for regressed 𝑐 (δ𝑐 > 0) vs non-regressed 𝑐′ (Δhurt = 0): `Priorityₜ(c) − Priorityₜ(c′) = δ𝑐 − (o𝑐 − o𝑐′)`.
- Part (i): if o𝑐′ ≥ o𝑐 the difference is at least δ𝑐 > 0; Part (ii): positive iff o𝑐 − o𝑐′ < δ𝑐; in the single-rollout binary case (Kgr = 1) a fresh regression has o𝑐 = 0, δ𝑐 = 1 so Priority = 2 versus Priority(c′) = 1 − o𝑐′ ≤ 1 for every non-regressed criterion.
- Part (iii): in any round both Δhurt,𝑡(c) and Δgap,𝑡(c) = 1 − obey(c; W_{t−1}) are non-negative, so Priority = 0 iff obey(c; W_{t−1}) = 1 and Δhurt = 0; since each verdict r(τ, c) is binary, obey = 1 exactly when every trajectory in T𝑐(W_{t−1}) obeys 𝑐, so no criterion failed by W_{t−1} and no regressed criterion is ever pinned.

## Harness instantiation constants (Appendix B excerpt)
- Soft-HURT: single-task noise floor δnoise = 15 points on [0,100]; default trade-off budget ℎmax = 1 hurt task and margin μmin = 1.5 points (on professional suites ℎmax = round(0.18·|Q𝑔|), μmin = 3.0, at least two helped tasks; on multi-stage continual tool/skill and drift suites unrepaired candidates use ℎmax = 0 with in-round [iff] repair up to ℎrep ∈ {1,2,3} and re-executed Soft-HURT at ℎmax = 1, μmin = 0).
- Ledger window Lmax = 12 entries per group on hosted EvoHarnessBench, Lmax = 40 in the reference candidate-level runner (Drift Gauntlet, local EvoHarnessBench, PAST-Bench); pool size M = 2 across main-text, local-gym, and Fin-Rate & Ledger runs and M = 4 on PRBench-Legal & Harvey LAB.
- Suite buffers: hosted/local EvoHarnessBench gate on cumulative visible stage tasks (5/5 stage promotions admitted cleanly: 1 hosted, 4 local); Drift Gauntlet uses a 24-task stratified validation buffer (promoting 9/12 blocks, rejecting 3/12 where hurt equaled lift); PAST-Bench applies Soft-HURT to per-task joint-critic scores (24/24 round winners admitted across 12 families).
