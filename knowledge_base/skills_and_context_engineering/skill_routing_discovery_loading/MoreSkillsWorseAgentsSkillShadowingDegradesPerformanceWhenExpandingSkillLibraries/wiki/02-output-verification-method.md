[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Output Verification via the Verifier v
**In one sentence:** The chunk defines task success via an external verifier v (binary vs fractional pass rates), then formalizes oracle/distractor skills and invocation events to decompose the library-induced pass-rate drop into context-overhead and skill-shadowing effects with upper bounds, and reports experiments where the drop grows with library size and shadowing dominates.
## Key points
- The verifier v is external to the agent trajectory: it evaluates the final environment state and the agent cannot observe or interact with it.
- Task completion is the random variable T_q = #{passed subtasks verified by v}/m ∈ {0, 1/m, …, 1} (Eq. 2); binary pass rate p(q, A_θ, S) = Pr[T_q = 1] (Eq. 3) and fractional pass rate p̄(q, A_θ, S) = E[T_q] (Eq. 4), which coincide when m = 1.
- The oracle skill set S⋆(q) = {S_i ∈ S | p(q, {S_i}) − p(q, ∅) ≥ τ} (Eq. 5) is determined empirically per task in isolation against a no-skill baseline with threshold τ; all non-oracle skills S \ S⋆(q) are distractors, not adversarially constructed.
- Every trajectory with S⋆(q) ≠ ∅ falls into exactly one invocation event: (n) no skill invoked (I = ∅), (m) mixed invocation (I ≠ ∅ and I ⊈ S⋆(q)), or (o) oracle-only invocation (∅ ≠ I ⊆ S⋆(q)).
- The library-induced pass-rate drop is Δ(q, S) = p(q, S⋆(q)) − p(q, S) (Eq. 6), exactly decomposed (Eq. 10) into context overhead Δ_ctx (same selection, worse execution under full-library context) plus skill shadowing Δ_shd (same conditional pass rates, probability mass shifting from o into m and n).
- Under Assumption 1 (ρ⋆_E ≥ ρ_E for E ∈ {n, o}), Lemma 1 bounds 0 ≤ Δ_ctx ≤ max(ρ⋆_n − ρ_n, ρ⋆_o − ρ_o), and Lemma 2 bounds Δ_shd by selection-instability times selection-stakes, ≤ |π⋆_n − π_n| + |π⋆_o − π_o| (Eqs. 13–14).
- Experiments on SkillsBench (88 tasks; 38 (task, model) pairs with ≥4% single-skill uplift: 21 Haiku 4.5 + 17 Sonnet 4.6; oracle-only baseline vs expanded libraries |S| ∈ {52, 102, 202}; 2,545 trajectories) find Δ grows .08 → .14 → .21 with Δ_shd (.03 → .08 → .14) the only component whose 95% CI excludes zero at |S| = 102 and 202, while Δ_ctx point estimates (.06, .06, .07) never separate from zero.
---
## 2.3 Output Verification
**Covers:** §2.3 (Eqs. 2–4)

> "The verifier v, external to the agent trajectory, evaluates the final environment state; the agent cannot observe or interact with v."

- Task completion random variable (Eq. 2): `T_q = #{passed subtasks verified by v} / m ∈ {0, 1/m, …, 1}`.
- Binary pass rate (Eq. 3): `p(q, A_θ, S) = Pr[T_q = 1 | q, A_θ, S]`.
- Fractional pass rate (Eq. 4): `p̄(q, A_θ, S) = E[T_q | q, A_θ, S]`.
- "When m = 1, T_q ∈ {0, 1} and the two metrics coincide."
- "Since the agent A_θ is fixed throughout our experiments, we write p(q, S) for brevity."

## Library-Induced Degradation: Decomposition and Upper Bounds
**Covers:** §3 (Defs. 6–9, Eqs. 5–14, Assumption 1, Lemmas 1–2)

> "Skill shadowing occurs when distractor skills displace oracle skills during selection, reducing the probability that the agent invokes a correct skill despite one being available. Context overhead occurs when the enlarged agent context degrades execution quality even when the agent selects correctly."

- Definition 6 (Oracle skill set, Eq. 5): `S⋆(q) = {S_i ∈ S | p(q, {S_i}) − p(q, ∅) ≥ τ}` for threshold τ > 0; "determined empirically: each skill is tested in isolation against q"; "may contain multiple skills … or be empty".
- Definition 7 (Distractor skills): "all non-oracle skills S \ S⋆(q) are distractors"; "not adversarially constructed; they are simply the skills in the library that do not meet the oracle threshold for q."
- Definition 8 (Invocation events), mutually exclusive partition when S⋆(q) ≠ ∅: (n) `I = ∅` — "attempts the task with base tools alone, or fails to act"; (m) `I ≠ ∅ and I ⊈ S⋆(q)` — "either no oracle was invoked at all, or an oracle was invoked alongside distractors"; (o) `∅ ≠ I ⊆ S⋆(q)` — "Every skill the agent invoked was an oracle skill."
- Definition 9 (Library-induced pass-rate drop, Eq. 6): `Δ(q, S) = p(q, S⋆(q)) − p(q, S)` — "pass rate when only the oracle skill set is available (selection is trivial) against the pass rate under the full library".
- Decomposition by invocation event: `p(q, S) = π_n ρ_n + π_m ρ_m + π_o ρ_o` (Eq. 7) with `π_n + π_m + π_o = 1`; under oracle-only library `p(q, S⋆) = π⋆_n ρ⋆_n + π⋆_o ρ⋆_o` (Eq. 8) since m is impossible; substitution gives Eq. 9, and "Adding and subtracting π⋆_n ρ_n + π⋆_o ρ_o yields" Eq. 10: `Δ(q, S) = [π⋆_n(ρ⋆_n − ρ_n) + π⋆_o(ρ⋆_o − ρ_o)] + [(π⋆_n − π_n)ρ_n + (π⋆_o − π_o)ρ_o − π_m ρ_m]` = Δ_ctx + Δ_shd.
- Context overhead (Δ_ctx): "Event probabilities are held at their S⋆ values; only the conditional pass rates change"; "The sole difference between conditions is the agent context (Definition 4): D(S⋆) contains |S⋆(q)| entries, while D(S) contains ℓ."
- Skill shadowing (Δ_shd): "By analogy with variable shadowing in programming, distractor skills whose descriptions overlap with oracle skills can hide the correct choice"; "probability mass shifts from o into m and n"; since `π⋆_n + π⋆_o = 1 = π_n + π_m + π_o`, `π_m = (π⋆_n − π_n) + (π⋆_o − π_o)`, simplifying to Eq. 11: `Δ_shd = (π⋆_n − π_n)(ρ_n − ρ_m) + (π⋆_o − π_o)(ρ_o − ρ_m)`.
- Assumption 1 (Eq. 12): "For each invocation event E ∈ {n, o}, the conditional pass rate under S = S⋆(q) is at least as high as under the full library: ρ⋆_E ≥ ρ_E."
- Lemma 1 (Eq. 13): "Under Assumption 1, Δ_ctx ≥ 0 and Δ_ctx ≤ max(ρ⋆_n − ρ_n, ρ⋆_o − ρ_o)"; "Proof. Both terms in Δ_ctx are non-negative by Assumption 1. Since π⋆_n + π⋆_o = 1, Δ_ctx is a convex combination, bounded by the maximum of its components."
- Lemma 2 (Eq. 14): `Δ_shd ≤ (|π⋆_n − π_n| + |π⋆_o − π_o|) · max(|ρ_n − ρ_m|, |ρ_o − ρ_m|) ≤ (|π⋆_n − π_n| + |π⋆_o − π_o|)`; "Proof. Apply the triangle inequality to Eq. 11 … The second inequality follows because |ρ_E − ρ_m| ≤ 1."
- Interpretation (verbatim): "The shadowing bound factors into two interpretable components: selection instability (how much the invocation-event distribution shifts under the full library) and selection stakes (how much pass rate differs across events). Shadowing can be large only when both factors are large: the agent's selection must shift and the shift must move mass toward lower-performing events."

## Experiments: Decomposition and Scaling of the Pass-Rate Drop
**Covers:** §4 with Table 1 (Eq. 10 numerics)

> "We design controlled experiments to answer the remaining question: what drives the library-induced degradation?"

- Dataset: "SkillsBench [Li et al., 2026], a benchmark of 88 tasks spanning document processing, finance, scientific computing, data analysis, etc."; "include only tasks whose corresponding skill yields at least a 4% pass-rate uplift over the no-skill baseline, giving us 38 (task, model) pairs with oracle skills (21 tasks from Haiku 4.5, and 17 from Sonnet 4.6)"; "baseline where the library contains only oracle skills (S = S⋆) and three expanded libraries of total size |S| ∈ {52, 102, 202}"; "final dataset comprises 2,545 trajectories."
- Scaling behavior: "Both Δ_ctx and Δ_shd grow with library size, with Δ_shd accounting for an increasing share of Δ"; "As the library grows, the event o share collapses, with mass migrating into events n and m"; "Two complementary failure modes are visible: abandonment (mass into event n) and wrong selection (mass into event m)."

Table 1: Decomposition of Δ (Definition 9) into Δ_ctx and Δ_shd via Eq. 10, averaged across both models, with 95% two-stage clustered-bootstrap CIs; Δ_ctx + Δ_shd = Δ exactly; bold marks CIs that exclude zero:

| |S| | Δ_ctx | Δ_shd | Δ |
|---|---|---|---|---|
| 52 | .06 [−.11, .22] | .03 [−.01, .07] | .08 [.02, .15] |
| 102 | .06 [−.11, .23] | .08 [.02, .15] | .14 [.09, .19] |
| 202 | .07 [−.13, .25] | .14 [.06, .26] | .21 [.15, .27] |

- Dominance verdict (verbatim): "Δ_shd is the only component whose CI excludes zero and accounts for the majority of Δ at the largest library. Δ_ctx does not separate from zero at any library size, although its point estimate is consistently positive."; "Within event o — where the agent selected correctly — the binary pass rate still falls as the library grows (see Tables 7 and 8 in Appendix B.3), suggesting context overhead is real but our sample size is too small to confirm it."; "we conclude that shadowing is the dominant effect of the drop, and the context-overhead point estimates as suggestive only."
- Bounds corroboration (verbatim): "The theoretical bounds of Lemmas 1 and 2 corroborate this conclusion: the context overhead bound remains small and indistinguishable from zero, while the shadowing bound grows sharply and is significantly positive throughout; see Appendix B.2 for complete details."

**Covers:** §2.3 Output Verification through §4 decomposition/scaling as present in this chunk (Eqs. 2–14, Table 1).
