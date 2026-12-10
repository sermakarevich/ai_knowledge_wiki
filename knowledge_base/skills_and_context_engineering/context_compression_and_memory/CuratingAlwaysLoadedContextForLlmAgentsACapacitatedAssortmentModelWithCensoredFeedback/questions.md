---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Curating Always-Loaded Context for LLM Agents: A Capacitated Assortment Model with Censored Feedback

### Q1. Why is curating an always-loaded file like AGENTS.md posed as a capacitated assortment problem with setup costs?

> [!tip]- Answer
> Every loaded token is re-charged in every later round of a session, so the curator maximizes per-session value R(S) = R0(S) − κC(S) subject to C(S) ≤ B, with R0(S) = Σ wᵢqᵢ(S). Compliance satisfies monotone dilution, so adding instructions never raises compliance of the ones already loaded. See [[wiki/01-curating-always-loaded-context|Curating Always-Loaded Context for LLM Agents]]

### Q2. What does the shared-dilution form qᵢ(S) = θᵢg(A(S)) imply for attention capacity and optimal file size?

> [!tip]- Answer
> The common nonincreasing discount g gives total compliance Q(S) bounded by capacity Q̄ = χḠ, finite exactly when g(x) = O(1/x). Proposition 1 then bounds every nonnegative-value file by κC(S) ≤ w̄Q̄ and |S| ≤ Q̄/ρ, independent of pool size N or budget B. See [[wiki/02-shared-dilution-subclass|Shared-Dilution Subclass]]

### Q3. How does accretion of all positive-standalone-value instructions compare to the optimal file?

> [!tip]- Answer
> The accretion file S_N^acc = {i : vᵢ^solo > 0} loses at least κc_min|S_N^acc| − w̄χḠ relative to optimal, growing linearly without bound as |S_N^acc| → ∞. Without dilution value is additive and accretion is optimal when the budget fits it, so dilution alone causes the loss. See [[wiki/02-shared-dilution-subclass|Shared-Dilution Subclass]]

### Q4. How does Algorithm 1 ETC-m explore under the per-epoch edit cap m?

> [!tip]- Answer
> ETC-m partitions the pool into batches of size s = min(⌊m/2⌋, ⌊B/c_max⌋), swaps one batch for the next within at most 2s ≤ m edits, and plays each batch for n₀ sessions while recording compliance and realized gains. It then estimates loads âᵢ and values β̂ᵢ and commits to Ŝ = arg max{R̂(S) : C(S) ≤ B}. See [[wiki/03-etc-m-algorithm|Algorithm 1 ETC-m: explore-then-commit under an edit cap]]

### Q5. What are the two regret terms in Theorems 2 and 3, and why is magnitude feedback assumed?

> [!tip]- Answer
> Regret splits into an unavoidable (N/m)LΔ-order edit-cap term, matched above by Theorem 2 and below by Theorem 3, plus a T^(2/3)(ln NT)^(1/3)-order learning term Λ_T(n₀). Magnitude feedback is assumed because without it Proposition C.6 forces linear regret on some instance. See [[wiki/03-etc-m-algorithm|Algorithm 1 ETC-m: explore-then-commit under an edit cap]]

### Q6. What do the 60-setting simulations report for the edit-cap regret term?

> [!tip]- Answer
> With m ∈ {2, 4, 8, 16} and L ∈ {10, 20, 40}, the log-log slope of cap-term regret on N/m is 1.06 with 95% interval [1.03, 1.09] at each epoch length. For every setting with N ≥ 4m the cap-term to lower-bound ratio is 4.1–5.4 and stays below the upper bound in all 60 settings. See [[wiki/04-capacity-parameter-fragment|Edit-Cap Regret Scaling, Related Work, and Conclusion]]

### Q7. How does this model differ from prior assortment, bandit, and LLM-memory literature?

> [!tip]- Answer
> Prior assortment work bounds revenue under fixed choice models, while this work bounds optimal file size under attention capacity with signed gains and a growing pool. The renewing per-period edit cap differs from switch budgets and batched limits, and prior memory systems use additive or submodular value with no attention competition, no censoring, and no regret bound under a review cap. See [[wiki/04-capacity-parameter-fragment|Edit-Cap Regret Scaling, Related Work, and Conclusion]]

### Q8. What do Propositions A.1–A.3 establish about capped optima and optimal-file membership?

> [!tip]- Answer
> If B ≥ w̄χḠ/κ the token budget never binds so capped optima equal uncapped optima, and every optimum has R(S⋆) ≥ 0 with |S| ≤ χḠ/ρ. Every optimal file lies inside the accretion closure, satisfying S⋆ ⊆ {i : wᵢ > 0} ∩ S_N^acc, with the weaker Assumption 2 bound via compliance mass M(n) when capacity fails. See [[wiki/05-related-work-references|References Fragment and Appendix A Proofs for Section 3]]

### Q9. For identical instructions, how are the break-even size n̄ and the optimal size n* obtained from Table 1?

> [!tip]- Answer
> With compliance q(n) nonincreasing in file size n, value is R(S) = w̄[M(n) − ρn] for |S| = n, and n̄ = max{n : q(n) ≥ ρ}. When the budget does not bind the optimal size maximizes the unimodal M(n) − ρn, hence ⌊n*⌋ or ⌈n*⌉ for the continuous maximizer n*, such as ((1−β)α/ρ)^{1/β} for power dilution. See [[wiki/06-identical-instructions-table|Identical instructions compliance table (Table 1)]]

### Q10. What does Theorem C.5 say censored transcripts identify, and why is Proposition 3's deletion policy value-blind?

> [!tip]- Answer
> Compliance data depend only on (p, q), so no compliance-only test of rᵢ > 0 versus rᵢ < 0 has power above size; singletons identify only θᵢg(aᵢ), harm flags identify ηhᵢ with sign(rᵢ) only in the typed case, and never-played items reveal only δᵢpᵢ. Proposition 3's instance (R({1}) = 0.249 versus R({2}) ∈ {0.021, −0.023}) deletes helpful-but-ignored instruction 1 with probability → 1. See [[wiki/07-assortment-value-bound|Assortment Value Bound and Censored-Transcript Identification]]

### Q11. Why is magnitude feedback necessary, and what do the admission lemmas bound?

> [!tip]- Answer
> Proposition C.6 exhibits two instances with identical observation laws but opposite optima (∅ versus {1}), forcing max regret ≥ T·min(Δ,Δ′)/2 for every policy. Lemma C.8 bounds false-inclusion probability via binomial tails, Lemma C.9 gives admission delay Eτ_k ≥ k/π, and Lemma C.10 bounds ETC-m batch errors with Pr(G₀ᶜ) ≤ 5/(6T). See [[wiki/08-quantitative-threshold-fragment|Quantitative Threshold Fragment (q̂ Values, Deletion Rules, and Appendix C Proofs)]]

### Q12. What does Lemma C.11 (plug-in stability) guarantee and how does it produce the T^{2/3} regret rate?

> [!tip]- Answer
> On the good event G₀ every set with |S| ≤ n_B satisfies |R̂(S) − R(S)| ≤ |S|ε_SD(n₀), using the A(S) factor in front of the g-difference to keep the error linear in n_B. The commit error is then at most 2n_Bε_SD(n₀), and tuning n₀ gives Λ_T(n₀) with the T^{2/3}(ln NT)^{1/3} rate of Corollary C.13. See [[wiki/09-plug-in-stability-lemma|Plug-in Stability (Lemma C.11)]]

### Q13. What do the size-sweep results (Tables 2–4) show about optimal size and accretion loss?

> [!tip]- Answer
> At N = 3200 gross value peaks at b = 200 (5.0 Haiku, 23.8 Sonnet) then collapses to near zero for the whole pool, and at ρ_exp = 0.1 the measured optimum (10/5/10 Haiku, 40/20/40 Sonnet) does not grow with the pool. Accretion loss grows ~4.2× from N = 800 to N = 3200, and per-item compliance of the b = 40 items falls monotonically with file size. See [[wiki/10-results-tables|Results — Size Sweep and Tables 2–4]]

### Q14. What do Figures 5–7 preserve, and what is their main limitation?

> [!tip]- Answer
> Figure 5 plots Haiku value R_ρexp(S_b) against file size b per price with Newey–West bars and stars at n⋆(N), Figure 6 repeats it for Sonnet, and Figure 7 plots per-item compliance of the b = 40 items through larger files. Almost all numeric curve data is lost to PDF extraction garbling, so only captions, axes, and series labels are readable. See [[wiki/11-regret-curve-figure|Regret-Curve Figure Fragment R(S_b)]]

### Q15. What do the D.2 dilution and D.3 regret experiments conclude?

> [!tip]- Answer
> D.2 re-scores 5,993 IFScale generations across 24 configurations: q(n) is nonincreasing everywhere with M(500)/500 in [0.067, 0.689] and below 1 in all 24 cases. D.3 verifies the theorems on 60 exact cells (N ∈ {16,…,256}, m ∈ {2,…,16}, L ∈ {10,20,40}) with slope 1.058 [1.029, 1.088] and cap-to-lower-bound ratio 4.08–5.38 over 51 cells with N ≥ 4m. See [[wiki/12-numeric-figure-fragment|Dilution and Regret Experiments (Numeric Figure Fragment)]]

### Q16. How is Table 6 read, and what pattern does it confirm?

> [!tip]- Answer
> Each cell reports ETC-m cap-term regret divided by the lower bound (ΔL/2)(n_m − 1), with the plan's upper limit 4(Δ_max/Δ)(1 + m(1 + n_B/s)/(2N)) in parentheses; the ratio does not depend on L. Ratios sit around 4–5 and decline with N (e.g., 4.13–5.38 at N = 64 down to 4.08–4.66 at N = 256), confirming the constant-factor match. See [[wiki/13-cap-term-regret-table|Table 6: Regret Experiment Cap-Term Regret]]

### Q17. Should a team maintaining a large AGENTS.md file switch from append-everything to explicit budgeted deletion?

> [!tip]- Answer
> Yes: optimal size is pool-independent while accretion loss grows linearly without bound, and the size sweeps show gross value collapsing at scale with small optima that do not grow with N. The team should therefore cap the file, price tokens explicitly, and require measured gain evidence before admission rather than deleting on low compliance alone. See [[wiki/10-results-tables|Results — Size Sweep and Tables 2–4]]
