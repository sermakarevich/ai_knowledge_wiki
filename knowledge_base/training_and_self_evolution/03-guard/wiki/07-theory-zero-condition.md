[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Theory: Zero Left-Hand-Side Condition
**In one sentence:** The chunk states the left-hand side is zero whenever Q_t- is empty (in particular when h_max = 0), then gives the concentration bound Eq. (16), the factored-speedup claim, and Theorem 2 comparing passive recovery against targeted repair plus the opening of Proposition 1 on regression dominance.
## Key points
- Zero condition: "the left-hand side is zero whenever Q_t- = ∅ (in particular when h_max = 0)."
- Concentration (iii): "for any α ∈ (0, 1), with probability at least 1 − α, simultaneously for every group g ∈ G (with log the natural logarithm)" Eq. (16) holds: μ(W_T) ≥ μ(W_0) + Σ_{t=1}^{T} Δ_t − 2σ√(2 log(2n_eval |G|/α) / (|Q_g| N_rep)).
- The union bound "covers all n_eval evaluated harnesses per group (paying only log(M + I_rep) inside n_eval for within-group selection and repair) and applies to execution rollouts (N_rep ≥ 1; main-text suites use N_rep = 1 and Appendix C uses N_rep = 2)."
- Sample rule is only a scaling law: "|Q_g| N_rep = Ω(σ² log(n_eval|G|/α)/Δ²) samples keep the selection optimism of recorded incumbent scores, at most twice the deviation term in (16), below a target gain Δ" rather than "a non-vacuous finite-sample certificate at our benchmark task counts."
- Factored speedup (iv): "if group g promotes in each round independently with probability a_g, per-group gating advances a fraction" of groups per round vs. a global gate, with the chunk's global-gate parenthetical "(a_ag = a)" garbled in OCR.
- Scope limit: "(i)–(ii) hold within each round's gated task buffer rather than telescoping unconditionally across distribution shifts," which "motivates pre-execution interface-signature routing and replay-buffer anchor tasks (§6.3)."
- Theorem 2 (Targeted Repair vs. Passive Discovery): with J invariants, H_J = Σ_{ℓ=1}^{J} 1/ℓ (H_0 = 0), passive surfacing with p_j ≤ ε gives E[T_passive] ≥ H_J / −log(1−ε) ≥ (1−ε)/ε · H_J = Ω((log J)/ε) for ε ≤ 1/2, while dense per-criterion grading "removes the 1/ε dependence regardless of the specific priority formula."
- Targeted upper bound assumptions (a)–(d): "(a) every unresolved invariant fails a derived criterion (Priority_t(c) > 0), (b) the winner addresses at least min(b_min, u) of the u still unresolved invariants, for an integer b_min ≥ 1, (c) each is resolved and admitted independently with probability ≥ ρ > 0, and (d) resolved invariants stay resolved," yielding E[T_target] ≤ H_J/(ρ b_min) + 1 + …, and "under all-or-nothing candidate admission with joint bundle pass probability ρ_bundle > 0, E[T_target] ≤ ⌈J/b_min⌉/ρ_bundle."
---
## Zero condition
**Covers:** theory step: zero left-hand-side condition in the proof

Verbatim:

> "and the left-hand side is zero whenever Q_t- = ∅ (in particular when h_max = 0)."

## Concentration bound (iii), Eq. (16)
**Covers:** theory step: zero left-hand-side condition in the proof

Verbatim setup:

> "(iii) Concentration: for any α ∈ (0, 1), with probability at least 1 − α, simultaneously for every group g ∈ G (with log the natural logarithm),"

Equation as printed in chunk:

| Quantity | Expression in chunk |
|---|---|
| Lower bound | μ(W_T) ≥ μ(W_0) + Σ_{t=1}^{T} Δ_t − 2σ√(2 log(2n_eval \|G\|/α) / (\|Q_g\| N_rep)) |
| Equation number | (16) |
| Rollouts | N_rep ≥ 1; main text N_rep = 1; Appendix C N_rep = 2 |
| Scaling law | \|Q_g\| N_rep = Ω(σ² log(n_eval\|G\|/α)/Δ²) |

Verbatim scope note:

> "The union bound in (iii) covers all n_eval evaluated harnesses per group (paying only log(M + I_rep) inside n_eval for within-group selection and repair) and applies to execution rollouts (N_rep ≥ 1; main-text suites use N_rep = 1 and Appendix C uses N_rep = 2) instead of single critic calls."
> "Here μ is the expected self-review score on Q_g, and Eq. (16) serves as an asymptotic sample-complexity scaling law (|Q_g| N_rep = Ω(σ² log(n_eval|G|/α)/Δ²) samples keep the selection optimism of recorded incumbent scores, at most twice the deviation term in (16), below a target gain Δ) rather than a non-vacuous finite-sample certificate at our benchmark task counts."

## Factored speedup (iv)
**Covers:** theory step: zero left-hand-side condition in the proof

Verbatim (OCR-garbled, reproduced as-is):

> "(iv) Factored speedup: if group g promotes in each round independently with probability a_g, per-group gating advances a fraction |G1| g a_g of groups per round vs. [garbled] under a global gate (a_ag = a)."

## Within-buffer scope and §6.3 motivation
**Covers:** theory step: zero left-hand-side condition in the proof

Verbatim:

> "When incumbents are re-scored on growing episode histories (PAST-Bench) or online task blocks shift across stages (EvoHarnessBench, Drift Gauntlet), (i)–(ii) hold within each round's gated task buffer rather than telescoping unconditionally across distribution shifts, which motivates pre-execution interface-signature routing and replay-buffer anchor tasks (§6.3)."

## Theorem 2: Targeted Repair vs. Passive Discovery
**Covers:** theory step: zero left-hand-side condition in the proof

Setup, verbatim:

> "Theorem 2 (Targeted Repair vs. Passive Discovery). Consider J invariants exercised by Q_g and violated by W_0 (an invariant is a task-independent rule that the playbook must encode). Compare two observability regimes: a passive end-task learner that observes an invariant only when a coarse task failure surfaces it with probability p_j ≤ ε, versus dense pre-execution checklist grading where every violated invariant is captured by a derived criterion evaluated each round."

Definitions:

> "Let T_passive be the rounds until passive surfacing observes all J invariants, T_target the rounds until targeted repair resolves all J invariants, and H_J = Σ_{ℓ=1}^{J} 1/ℓ (H_0 = 0)."

(i) Passive lower bound:

> "(i) Passive lower bound: if, independently across invariants and rounds, invariant j surfaces in each round with probability p_j ≤ ε for ε ∈ (0, 1), then E[T_passive] ≥ H_J / −log(1−ε) ≥ (1−ε)/ε · H_J = Ω((log J)/ε), where the Ω((log J)/ε) asymptotic form holds for ε ≤ 1/2." — Eq. (17)

(ii) Targeted upper bound, assumptions (a)–(d):

> "(ii) Targeted upper bound: if in each round (a) every unresolved invariant fails a derived criterion (Priority_t(c) > 0), (b) the winner addresses at least min(b_min, u) of the u still unresolved invariants, for an integer b_min ≥ 1, (c) each is resolved and admitted independently with probability ≥ ρ > 0, and (d) resolved invariants stay resolved, then E[T_target] ≤ H_J/(ρ b_min) + 1 + …" — Eq. (18), trailing term garbled in OCR.

Interpretation line, verbatim:

> "Dense per-criterion grading (assumption (a)) removes the 1/ε dependence regardless of the specific priority formula: any ranking assigning positive weight to failing criteria, including 1 − obey, satisfies (a), and under all-or-nothing candidate admission with joint bundle pass probability ρ_bundle > 0, E[T_target] ≤ ⌈J/b_min⌉/ρ_bundle …"

Note: the chunk's final inequality tail ("+ I[ρ_bundle …]") and Eq. (18)'s trailing term are OCR-garbled and not reproduced beyond what is legible.

## Proposition 1 opening (Strict Regression Dominance)
**Covers:** theory step: zero left-hand-side condition in the proof

Verbatim opening (chunk cuts off mid-statement):

> "Proposition 1 (Strict Regression Dominance under Multi-Rollout Grading). Let obedience (3) average the verdicts of K_gr ≥ 1 graded rollouts, so that it may be fractional. When round t − 1 promoted, write o_c = obey(c; W_{t−1}) and δ_c = obey(c; W_{t−2}) − o_c (δ_c := 0 if t = 1 or T_c(W_{t−2}) = ∅), so Priority_t(c) = (1 − o_c) + max(0, δ_c) by (4). Let c be a regressed criterion (δ_c > 0) and c′ a non-regressed one (δ_c′ ≤ 0)."
