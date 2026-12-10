> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Proof. Fix the joint support-outcome distribution.
**In one sentence:** Two extensions with identical observed support distributions can give opposite target gains, so support-only prediction cannot be uniformly correct, and the chunk then proves a local gain-prediction bound separating transfer mismatch from execution noise and translates it into threshold, regret, abstention, and fresh-task generalization guarantees.
## Key points
- Two extensions can both have μ₀(t⋆) = 1/2 with μ₁⁺(t⋆) = 3/4 versus μ₁⁻(t⋆) = 1/4, giving opposite target gains but identical distributions for every observed support variable.
- A support-based predictor has the same distribution in both worlds and therefore cannot be correct uniformly.
- If two conditions independently succeed with probability 1/2, then τ(t) = 0, yet one paired execution gives Pr(D_b = 1) = Pr(D_b = −1) = 1/4, so the observed label 1{D_b > 0} used for RQ1 AUROC differs from the expected gain τ_b.
- Theorem 1 decomposes error as τ_b(t) − τ(t) = Z_w(t) + b_w(t), where Z_w(t) is execution noise and b_w(t) is transfer mismatch, with |b_w(t)| ≤ Lρ_w(t) + ε_φ and Pr(|Z_w(t)| ≥ x) ≤ 2 exp(−x² / (2v_w(t))).
- With k equally weighted neighbors and r repetitions, v_w = 1/(kr); at δ = 0.05 and k = 6 the minimum noise terms are approximately 1.109 for r = 1 and 0.640 for r = 3, and since |τ| ≤ 1 the r = 1 case cannot certify a zero-threshold decision.
- Effective support is n_eff(t) = (Σ_i w_i(t)²)⁻¹ with v_w(t) = 1/(r n_eff(t)) when all r_i = r, and at most k nonzero weights with equal r gives v_w ≥ 1/(kr) by Cauchy–Schwarz.
- On the event |τ_b(t) − τ(t)| ≤ B(t), threshold disagreement implies |τ(t) − η| ≤ B(t); routing regret satisfies Equation (8) and is at most B_δ(t) on the Theorem 1 event, while the three-way abstention gate and conservative rule a_safe(t) = 1{τ_b(t) − B_δ(t) > η} have regret at most 2B_δ(t).
- Fresh-task generalization gives Pr(|τ_b(T) − τ(T)| > B_δ(T)) ≤ δ, decision error ≤ δ + Pr(|τ(T) − η(T)| ≤ B_δ(T)), mean regret ≤ L E[ρ_w(T)] + ε_φ + E[√v_w(T)], and a k-neighbor rate with u_n,k = (2k/(cn))^{1/ν} and coverage-failure probability e^{−k/4}.
---
## Indistinguishability counterexample
**Covers:** Proof. Fix the joint support-outcome distribution.

> "Two extensions can both have µ0 (t⋆ ) = 1/2, with µ⁺₁ (t⋆ ) = 3/4 and µ⁻₁ (t⋆ ) = 1/4. They give opposite target gains but identical distributions for every observed support variable. A support-based predictor therefore has the same distribution in both worlds and cannot be correct uniformly."

## Observed signs vs expected gains
**Covers:** Observed signs and expected gains.

- "If the two conditions independently succeed with probability 1/2, then τ (t) = 0, yet one paired execution gives Pr(D_b = 1) = Pr(D_b = −1) = 1/4."
- "Thus the observed label 1{D_b > 0} used for RQ1 AUROC differs from the expected gain estimated by τ_b."

## A.3 Local gain-prediction bound (Theorem 1)
**Covers:** A.3 LOCAL GAIN-PREDICTION BOUND, Proof of Theorem 1.

Condition throughout on a nonempty eligible support set, representations, repetition counts, and outcome-independent weights; with empty support the algorithm's zero score is a fallback, not an estimated zero gain. The bound includes the cosine-weighted predictor.

| Quantity | Statement in chunk |
|---|---|
| Decomposition (Eq. 10) | τ_b(t) − τ(t) = Σ_i w_i(t)(D^b_i − τ(t_i)) + Σ_i w_i(t)(τ(t_i) − τ(t)) = Z_w(t) + b_w(t) |
| Transfer mismatch | \|b_w(t)\| ≤ Σ_i w_i(t)\|τ(t_i) − τ(t)\| ≤ Lρ_w(t) + ε_φ, using Eq. (4), nonnegative weights, Σ_i w_i = 1 |
| Execution noise (Eq. 11) | Z_w(t) = sum of independent centered variables Σ_i Σ_{ℓ=1}^{r_i} (w_i/r_i)(D_{iℓ} − ED_{iℓ}); each uncentered summand lies in an interval of length 2w_i/r_i; Hoeffding gives Pr(\|Z_w(t)\| ≥ x) ≤ 2 exp(−x²/(2v_w(t))) |
| Calibration | "Setting the right-hand side to δ gives \|Z_w(t)\| ≤ √(2 log(2/δ) v_w(t)) with probability at least 1 − δ. Adding the two bounds proves the result." |

### Neighborhood size and family averaging
- "With k equally weighted neighbors and r repetitions, v_w = 1/(kr)."
- "Increasing k reduces noise but can enlarge ρ_w; family averaging is useful when effects vary little within the family."
- "At equal repetition counts, uniform weights minimize the noise term on a fixed support set, while the total bound also depends on transfer bias."
- "The number of neighbors can overstate the amount of averaging when a few weights dominate."
- Effective support (Eq. 12): n_eff(t) = (Σ_i w_i(t)²)⁻¹, v_w(t) = 1/(r n_eff(t)) when all r_i = r; "Substitution into Equation (9) shows how diffuse weights and repetitions reduce the noise term."

### Numerical strength at small neighborhoods
- "For at most k nonzero weights and equal repetition count r, Cauchy–Schwarz gives v_w ≥ 1/(kr)."
- "At δ = 0.05 and the main setting k = 6, the minimum noise terms are approximately 1.109 for r = 1 and 0.640 for r = 3."
- "Since |τ| ≤ 1, the first case cannot certify a zero-threshold decision."
- "Here the bound explains the trade-off; numerical certification needs more evidence or tighter uncertainty estimates."

## A.4 From gain error to decisions
**Covers:** A.4 FROM GAIN ERROR TO DECISIONS, A.4.1–A.4.3, Corollary 5.

> "The following results translate prediction error into three decision questions: when the binary action is correct, how much a wrong action costs, and when an uncertainty band supports a definite action. Regret control is algebraic; correctness statements use the event that the error band is valid."

### A.4.1 Threshold correctness (Theorem 2)
- "On the event |τ_b(t) − τ(t)| ≤ B(t), suppose |τ(t) − η| > B(t). If τ(t) > η, then τ_b(t) ≥ τ(t) − B(t) > η; if τ(t) < η, then τ_b(t) ≤ τ(t) + B(t) < η. Thus the decisions agree."
- Contrapositive: "disagreement on the same event implies |τ(t) − η| ≤ B(t)."

### A.4.2 Routing regret (Theorem 3)
- "If â_η(t) ≠ a_η(t), then η lies between τ_b(t) and τ(t). Hence |τ(t) − η| ≤ |τ_b(t) − τ(t)|."
- "Multiplying by the disagreement indicator proves Equation (8); if the actions agree, the left-hand side is zero."
- "On the event in Theorem 1, regret is at most B_δ(t)."

### A.4.3 Uncertainty bands and selective abstention (Corollary 5)
- Band: I_δ(t) = [τ_b(t) − B_δ(t), τ_b(t) + B_δ(t)]; gate uses the skill when the lower endpoint exceeds η, does not use it when the upper endpoint is at most η, and abstains otherwise.
- "Corollary 5 (Selective correctness from a valid error band). On the event |τ_b(t) − τ(t)| ≤ B_δ(t), every non-abstaining action agrees with the threshold oracle. Moreover, abstention implies |τ(t) − η| ≤ 2B_δ(t)."
- Conservative binary rule (Eq. 13): a_safe(t) = 1{τ_b(t) − B_δ(t) > η}; it "never invokes the skill when τ(t) ≤ η on this event, and its threshold-relative regret is at most 2B_δ(t)."
- Proof steps: lower endpoint above η gives τ(t) ≥ τ_b(t) − B_δ(t) > η; upper endpoint at most η gives τ(t) ≤ τ_b(t) + B_δ(t) ≤ η; crossed band with τ(t) > η gives τ(t) ≤ η + 2B_δ(t), symmetric for τ(t) ≤ η; the conservative rule "can err only by skipping when τ(t) > η."

## A.5 Fresh-task generalization (Theorem 6, Corollary 7)
**Covers:** A.5 FRESH-TASK GENERALIZATION.

Setup: "Condition on support-task identities, representations, and repetition counts. Let T ∼ Q be independent of support outcomes, with weights w_i(T) measurable from the support features and T." Threshold notation: â_η(t) = 1{τ_b(t) > η(t)}, a_η(t) = 1{τ(t) > η(t)}.

| Result | Statement in chunk |
|---|---|
| Theorem 6, prediction (Eq. 14) | Pr_{T,exec}(\|τ_b(T) − τ(T)\| > B_δ(T)) ≤ δ |
| Theorem 6, decisions (Eq. 15) | Pr_{T,exec}(â_η(T) ≠ a_η(T)) ≤ δ + Pr_{T∼Q}(\|τ(T) − η(T)\| ≤ B_δ(T)), for η(t) fixed independently of support execution outcomes |
| Margin split (Eq. 16) | For every b > 0, last term ≤ Pr_T(B_δ(T) > b) + Pr_T(\|τ(T) − η(T)\| ≤ b) |
| Mean regret (Eq. 17) | E_{T,exec} R_η(â, T) ≤ E_{T,exec}\|τ_b(T) − τ(T)\| ≤ L E[ρ_w(T)] + ε_φ + E[√v_w(T)] |

Proof notes: fixed-target Theorem 1 failure ≤ δ, averaged over T gives Eq. (14); Theorem 2 gives Eq. (15); margin event contained in {B_δ(T) > b} ∪ {|τ(T) − η(T)| ≤ b} gives Eq. (16); Var(Z_w(t)) ≤ v_w(t) from D_{iℓ} ∈ [−1,1], Jensen bounds E|Z_w| by √v_w(t), plus transfer bound and Eq. (8) gives Eq. (17).

- "Margin consequence. If B_δ(T) ≤ b almost surely and Pr_T(|τ(T) − η(T)| ≤ u) ≤ Cu^α for u ∈ [0, b], with C, α > 0, then Equation (15) immediately gives Pr_{T,exec}(â_η(T) ≠ a_η(T)) ≤ δ + Cb^α. This requires few targets near the decision threshold."
- "Turning support size into a coverage bound. As in local k-NN regression analysis (Kpotufe, 2011), the next condition requires source probability mass near every possible target representation."
- Corollary 7 setup: support representations X_i = φ(t_i) are n i.i.d. draws from source P, T ∼ Q independent; representation-space diameter at most one; coverage condition (Eq. 18): Pr_{X∼P}(d(X,z) ≤ u) ≥ cu^ν for every z in target support and u ∈ [0,1], constants c ∈ (0,1], ν > 0; k nearest support tasks equally weighted, r repetitions each; u_{n,k} = (2k/(cn))^{1/ν} ≤ 1.
- Corollary 7 rate (Eq. 19): with probability at least 1 − δ − e^{−k/4} over support draw, fresh target, and executions, \|τ_b(T) − τ(T)\| ≤ L(2k/(cn))^{1/ν} + ε_φ + √((2 log(2/δ))/(kr)).
- Coverage proof: "At u = u_{n,k}, Equation (18) gives E[M_z(u)] ≥ 2k. A multiplicative Chernoff bound therefore yields Pr(M_z(u) < k) ≤ e^{−k/4}"; integrated over fresh target the kth-neighbor radius is at most u_{n,k}; on this event uniform-weight radius ρ_w(T) ≤ u_{n,k} and v_w(T) = 1/(kr); "A union bound combines the coverage-failure probability e^{−k/4} with the execution-failure probability δ."

**Covers:** Theoretical proof on the joint support-outcome distribution (chunk 06-proof-fix-the-joint-support-outcome-distribution: indistinguishability counterexample through A.3–A.5, Theorems 1–3 and 6, Corollary 5 and 7, Equations 10–19).
