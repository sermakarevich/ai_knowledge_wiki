> [[index|Wiki]] | [[summary|Summary]]
# Curating Always-Loaded Context for LLM Agents: A Capacitated Assortment Model with Censored Feedback — Digest

## 1. [[wiki/01-curating-always-loaded-context|Curating Always-Loaded Context for LLM Agents]]
**In one sentence:** Always-loaded context files like AGENTS.md charge tokens every session and degrade compliance as they grow by appending, so the paper formulates curation as a capacitated assortment problem with setup costs, attention dilution, and censored feedback.
- Every loaded token is re-charged in every later round of a session, and context files can raise inference cost by a fifth or more without matching gain in task success (Gloaguen et al., 2026).
- At high instruction density, the more instructions the file holds the less reliably the agent follows any one of them (Jaroslawicz et al., 2025; Harada et al., 2025), though small-range studies observe no drop (McMillan 2026; Zhang et al. 2026a).
- In practice files grow by appending: across 1,867 repositories such files more than double over their life, and deletions become rarer as the file ages (Chakrabarti, 2026).
- Every session is summarized into new candidate instructions, so the candidate pool grows without bound while the agent's attention does not.
- Feedback is censored: loaded instructions reveal compliance and whether compliance helped or hurt, while missing instructions are observable only when their absence causes harm.
- The curator solves max{R(S) : S ⊆ [N], C(S) ≤ B} with per-session value R(S) = R0(S) − κC(S) and R0(S) = Σ_{i∈S} w_i q_i(S), where w_i = p_i r_i and setup cost is κC(S).
- Compliance satisfies monotone dilution: q_i(S ∪ T) ≤ q_i(S) for every finite S, T and every i ∈ S, so adding an instruction never raises compliance of the others.

## 2. [[wiki/02-shared-dilution-subclass|Shared-Dilution Subclass]]
**In one sentence:** The shared-dilution form models compliance as qi(S) = θi g(A(S)) with a common nonincreasing dilution curve, which yields a bounded attention capacity Q̄ = χḠ and implies that optimal files have bounded size while naive accretion of all positive-standalone-value instructions is unboundedly suboptimal.
- Each instruction has intrinsic compliance θi > 0 and attention load ai > 0, with file load A(S) = sum over j in S of aj and common discount qi(S) = θi g(A(S)) per equation (2).
- The dilution curve g:[0,∞) → (0,1] is nonincreasing with g(0) = 1, and θi g(ai) < 1 is required for every i.
- The form satisfies monotone dilution with ratio qi(S)/qj(S) = θi/θj independent of S, and single-item compliance qi({i}) = θi g(ai).
- Total compliance Q(S) = sum qi(S) has maximum M(n) = sup{Q(S): |S| = n}; Assumption 2 requires lim sup M(n)/n < ρ while Assumption 3 requires Q(S) ≤ Q̄ for all finite S.
- Under (2), capacity is Q̄ = χḠ with χ = supi θi/ai and Ḡ = supx≥0 x g(x), finite exactly when g(x) = O(1/x); Assumption 3 implies Assumption 2 since M(n) ≤ Q̄.
- Proposition 1 bounds every file with R(S) ≥ 0 by κC(S) ≤ w̄Q̄ and |S| ≤ w̄Q̄/(κcmin) = Q̄/ρ, independent of pool size N or budget B.
- Corollary 1 shows accretion S_N^acc = {i: v_i^solo > 0} loses at least κcmin|S_N^acc| − w̄χḠ relative to optimal, growing linearly without bound as |S_N^acc| → ∞.
- Without dilution (qi(S) = qi), value is additive R(S) = sum v_i^solo and accretion is optimal when B ≥ C(S_N^acc); with monotone dilution every optimal file is obtained by deleting from the accretion closure.

## 3. [[wiki/03-etc-m-algorithm|Algorithm 1 ETC-m: explore-then-commit under an edit cap]]
**In one sentence:** ETC-m partitions the pool into batches of size `s = min(floor(m/2), floor(B/cmax))`, plays each batch for `n0` sessions within the per-epoch edit cap, then commits to the estimated best feasible file, with regret split into an unavoidable `(N/m)LΔ`-order edit-cap term plus a `T^(2/3)`-order learning term.
- Batch size is `s = min(floor(m/2), floor(B/cmax))` with `cmax = max_i c_i`, and the pool `[N]` is partitioned into `J = ceil(N/s)` batches of at most `s` instructions.
- During exploration each batch `Jj` replaces the loaded batch at the first session of an epoch using at most `2s <= m` edits, is played for `ceil(n0/L)` epochs, and compliance plus realized gains are recorded.
- After exploration the policy estimates load `a_hat_i` and value `beta_hat_i` for every instruction (estimator in Appendix C.5) and commits to `S_hat = arg max{R_hat(S) : C(S) <= B}` with `R_hat(S) = g(A_hat(S)) sum_{i in S} beta_hat_i - kappa C(S)`.
- The move from the last batch `JJ` to `S_hat` does removals first at `m` edits per epoch, then plays `S_hat` until `T`; every played file satisfies `C(St) <= B`.
- Regret is `RegT = sum_{t<=T} (R(S*) - E R(St))` with `Delta_max = max_{C(S)<=B} [R(S*) - R(S)]`; without magnitude feedback every policy has linear regret on some instance (Proposition C.6), so magnitude feedback is assumed.
- Predicting unplayed files needs tied loads (Assumption C.4): `theta_i = lambda a_i` with `lambda` known and loads bounded by known `amax`; `nB` is the largest feasible file size and `p_i >= pmin > 0`.
- Under Theorem 2 (`m >= 2`, `B >= cmax`, `n0 >= 8 ln(6NT)/pmin`) regret is `Delta_max L J` plus a transition term plus learning term `Lambda_T(n0)` (Theorem C.12); `Lambda_T` is order `T^(2/3) (ln NT)^(1/3)` and is not claimed tight.
- Under Theorem 3 (`nm = floor(N/m)`, `T >= L nm`) every policy adding at most `m` instructions per epoch from empty satisfies `max_j RegT(j) >= (Delta L/2)(nm-1) >= Delta L N / 4m` for `N >= 4m`, matching the edit-cap term up to a constant when `kappa B <= Delta` and `m <= 2B/cmax`.

## 4. [[wiki/04-capacity-parameter-fragment|Edit-Cap Regret Scaling, Related Work, and Conclusion]]
**In one sentence:** Simulations confirm the edit-cap regret term scales as order (N/m)L with slope 1.06 and a constant-factor match to theory, related work positions the model against assortment, censored-feedback, and memory-curation literature, and the conclusion restates pool-independent size bounds and small optimal files.
- Figure 2 plots cap-term regret against N/m on log-log axes for epoch lengths L = 10, 20, and 40, with Theorem 3 lower bound and Theorem 2 cap-term upper bound lines.
- Simulations use m ∈ {2, 4, 8, 16} and L ∈ {10, 20, 40} for 60 settings, reporting only the first epoch of each test batch plus transition-to-final-file regret.
- At each epoch length the log-log slope of cap term vs N/m is 1.06 with 95% interval [1.03, 1.09], and variation across same-N/m settings is smaller than the plotted marker.
- For every setting with N ≥ 4m the cap-term to lower-bound ratio is 4.1–5.4, and the cap term stays below the upper bound in all 60 settings.
- Assortment literature gives costed/capped relaxations and learning policies but bounds revenue under fixed choice models, while this work bounds optimal file size under attention capacity with signed gains and a growing pool.
- The per-period renewing edit cap differs from switch-budget, switch-count-output, batched/streaming, and switching-cost bandits because the untried pool shrinks at a fixed rate with matched upper and lower edit-cap terms.
- Prior LLM memory systems use additive or submodular value where appending positive-marginal items is safe, modeling no attention competition, no censoring outside the file, and no regret bound under a review cap.

## 5. [[wiki/05-related-work-references|References Fragment and Appendix A Proofs for Section 3]]
**In one sentence:** This chunk lists the Lulla–Zhou references (pp. 13–14) and proves Appendix A size and accretion results: capped optima equal uncapped optima when B ≥ w̄χḠ/κ, non-negative-reward files satisfy |S| ≤ χḠ/ρ, and optimal files lie inside the accretion closure.
- Proposition A.1 bounds every file by R(S) ≤ w̄Θ(S)g(A(S)) − κC(S) ≤ w̄χḠ − κC(S), and every file with R(S) ≥ 0 satisfies κC(S) ≤ w̄χḠ and |S| ≤ χḠ/ρ.
- If B ≥ w̄χḠ/κ the token budget never binds, so capped optima are exactly uncapped optima; every optimum has R(S⋆) ≥ 0, and in the single-choice case χḠ = 1 the bounds become C(S) ≤ w̄/κ and |S| ≤ 1/ρ.
- Proposition 2 additivity gives R(S) ≤ Σ visolo over S ∩ SNacc with equality iff SNacc ⊆ S and visolo = 0 on S \ SNacc, but the budget condition is needed, with counterexample g = (1,1), c = (1,1), B = 1.
- Proposition A.2 states every optimal S⋆ satisfies S⋆ ⊆ {i : wi > 0} ∩ SNacc and S⋆ ∩ SNacc is also optimal, via inequalities (L1) R(S ∩ P) ≥ R(S) + κC(S \ P) and (L2) R(S) − R(S \ {i}) ≤ visolo.
- Proposition A.3 without capacity gives R(S) ≤ w̄M(|S|) − κC(S), non-negative files have |S| ∈ N with n̄ = max N, |S| ≤ n̄ and C(S) ≤ w̄M∗(n̄)/κ, and a cap B ≥ w̄M∗(n̄)/κ never binds.
- Lemma A.4 shows M(n+1)/(n+1) ≤ M(n)/n for n ≥ 1 under Assumption 1, so Assumption 2 holds iff M(n1) < ρn1 for some n1 ≥ 1 and N is an initial segment of N.
- For identical instructions with nonincreasing q(n), R(S) = w̄[M(n) − ρn] for |S| = n and n̄ = max{n : q(n) ≥ ρ}, while under power dilution (0 < β < 1) n̄ grows like (w̄/κ)1/β and blows up as β ↓ 0 for α > ρ.

## 6. [[wiki/06-identical-instructions-table|Identical instructions compliance table (Table 1)]]
**In one sentence:** Table 1 gives closed-form compliance q(n), gross value M(n), and break-even size n̄ for four identical-instruction dilution rows, plus the unimodal M(n) − ρn optimal-size maximizers n* clipped at 0.
- Table 1 is stated for a file of n identical instructions with compliance q(n), where 0 < α ≤ 1, b, u > 0, 0 < β < 1, u = v/v0, and ⌊y⌋₊ = max(0, ⌊y⌋).
- Assumption 2 holds in the first three rows for every ρ, and in the last row if and only if α < ρ.
- The n̄ column assumes w̄ > 0; if w̄ = 0, then N = {0} and n̄ = 0.
- When the budget does not bind, the optimal size maximizes M(n) − ρn, which is unimodal in each row, so it is ⌊n*⌋ or ⌈n*⌉ for the continuous maximizer n*, clipped at 0.
- The continuous maximizers are n* = (u/ρ − 1)/u for single choice, (1 − W₀(eρ/α))/b with W₀ the principal Lambert branch for exponential, ((1 − β)α/ρ)^{1/β} for power, and ∞ if α > ρ for the no-dilution row.
- In the power row the optimal size is about a fraction n*/n̄ ≈ (1 − β)^{1/β} < 1/e of n̄ as ρ → 0.
- Power dilution with β ≥ 1 is excluded from the table because M(n) = αn^{1−β} is nonincreasing for n ≥ 1, so the optimal size is 1 if α > ρ, 0 if α < ρ, and both 0 and 1 are optimal if α = ρ.

## 7. [[wiki/07-assortment-value-bound|Assortment Value Bound and Censored-Transcript Identification]]
**In one sentence:** Since `g(A)E(S) < 1` on every file forces positive deletion-stable values and a bounded assortment measure while the capped problem is NP-hard capacitated MNL assortment with costs, Appendix C formalizes the censored observation model (Assumptions C.1–C.4) and proves what it identifies (Theorem C.5) plus a deletion counterexample (Proposition 3) showing compliance alone cannot reveal value.
- Since `g(A)E(S) < 1` for every file, Proposition A.7(i) gives `wi > ϕ > 0` on every deletion-stable file and Proposition A.7(ii) reads `µC(S) ≤ ϕ/(D(S) − umax)`.
- The capped problem is capacitated multinomial logit assortment with product costs (Kunnumkal and Martı́nez-de Albéniz, 2019) and is NP-hard in general (Désir et al., 2022).
- Assumption C.1 models per-session latent draws `ξi,t ∼ Bern(pi)`, `Fi,t ∼ Bern(qi(St))`, `ζi,t ∼ Bern(hi)`, `ϑi,t ∼ Bern(η)`, `γi,t ∼ Bern(δi)`, with gains `E[Xi,t | ζi,t = 0] = ri+` and `E[Xi,t | ζi,t = 1] = −ri−`, observing `ξi,t`, then `Fi,t` if relevant, then harm flag `Hi,t = ζi,t ϑi,t` if complied, and only gap flag `Γi,t = ξi,t γi,t` off-file, never `Xi,t`.
- Tied loads (Assumption C.4) sets `θi = λai`, known `λ > 0`, known continuously differentiable `g`, `ai ≤ amax`, `xs = samax`, `G(x) = xg(x)`, and `γs = min_{x∈[0,xs]} G′(x) > 0`, so `Q(S) = λG(A(S))` is injective on `[0, xs]`; e.g. for `g(x) = e^{−βx}`, `G` peaks at `1/β` and two loads on opposite sides with equal `G` give identical batch compliances but disagree on larger files.
- Theorem C.5 shows compliance data depend only on `(p, q)` so no compliance-only test of `ri > 0` vs `ri < 0` has power above size; singletons identify only `θi g(ai)` (not `θi` or `ai` separately); within one file `θi/θj` is identified; `S` vs `S ∪ {i}` identifies `g(A(S)+ai)/g(A(S))`; `ηhi` and hence ever-harms is identified with sign(`ri`) only in the typed `hi ∈ {0,1}` case; and never-played items only reveal `δi pi` unless a common `δ` plus a bridge item calibrates all sightings.
- Proposition 3 uses `q1(S) = 0.1`, `q2(S) = 0.8`, `q1({1}) = 1/2`, `q2({2}) = 8/9`, `p1 = p2 = 1/2`, `κc1 = κc2 = 0.001`, `r1 = 1`, `r2 = ±0.05`, giving `R({1}) = 0.249 > R({2}) ∈ {0.021, −0.023}`, where deleting the most-ignored or all above threshold `t0 ∈ (0.2, 0.9)` deletes instruction 1 and keeps 2 with probability → 1, while in the typed `r2 = −0.05` case deleting at the first harm flag never deletes 1 and deletes 2 within `n′` sessions with probability `1 − (1 − 0.4η)^{n′}`.
- Empirical compliance `q̂i` over each instruction's first `n` relevant sessions satisfies Hoeffding bounds `Pr(q̂i ≥ qi(S) + ϵ) ≤ e^{−2nϵ^2}` and `Pr(q̂i ≤ qi(S) − ϵ) ≤ e^{−2nϵ^2}`, with compliance draws i.i.d. `Bern(qi(S))` conditional on relevance and `n` relevant sessions reached almost surely since `pi > 0`.

## 8. [[wiki/08-quantitative-threshold-fragment|Quantitative Threshold Fragment (q̂ Values, Deletion Rules, and Appendix C Proofs)]]
**In one sentence:** This chunk shows threshold-based deletion rules succeeding or failing on estimated compliances q̂₁/q̂₂ with exponential tail bounds, proves magnitude feedback is necessary via an indistinguishable-pair lower bound (Proposition C.6), and derives admission-policy false-inclusion/delay lemmas (C.7–C.9) plus the ETC-m batch-error bound (Lemma C.10).
- A deletion rule deletes item 1 and keeps item 2 with probability at least 1 − 2e^(−2n(0.35)²) → 1 when q̂₁ ≥ 0.45 or q̂₂ ≤ 0.45 each have probability at most e^(−2n(0.35)²).
- The threshold policy keeps item 1 iff q̂₁ ≥ 1 − t₀ = 0.1 + (0.9 − t₀), with failure probability at most e^(−2n(0.9−t₀)²), and deletes item 2 iff q̂₂ < 1 − t₀ = 0.8 − (t₀ − 0.2), with failure probability at most e^(−2n(t₀−0.2)²), both tending to 0.
- With r₂ = −0.05 both policies end at {2} with probability tending to 1, yet R({2}) = −0.023 < 0 = R(∅), so the selected file is strictly worse than empty.
- In the typed harm-triggered case with h₁ = 0, h₂ = 1, item 1 is never flagged (ζ₁,ₜ = 0) while item 2 in a session with S = {1,2} is flagged with probability p₂q₂(S)η = 0.4η per session, hence deleted within n′ sessions with probability 1 − (1 − 0.4η)^n′.
- Proposition C.6 (Magnitudes are necessary): with N = 1, κ > 0, c₁ > 0, B ≥ c₁, p₁q₁({1}) > 0, there exist ϖ, ϖ′ with identical observation law but opposite optima (∅ vs {1}), forcing max(Reg_T(ϖ), Reg_T(ϖ′)) ≥ T·min(Δ,Δ′)/2 for every policy and horizon T.
- Lemma C.8 bounds admission false inclusion as PFI(1) = 1 − (1−ε)^T and PFI(k) ≤ Tε·Pr(Bin(W−1,ε) ≥ k−1) ≤ Tε·W^(k−1)·ε^(k−1)/(k−1)!-style bound via Lemma C.7 (Pr(Bin(n,y) ≥ j) ≤ C(n,j)y^j ≤ (ny)^j/j!).
- Lemma C.9 gives admission delay Eτ_k ≥ k/π, with Eτ₁ = 1/π and, for W ≥ 2, Eτ₂ = (1/π)(1 + 1/ψ_W) where ψ_W = 1 − (1−π)^(W−1), proved via geometric inter-sighting times and Wald's identity.
- Lemma C.10 (ETC-m batch errors): if n₀ ≥ 8·ln(6NT)/p_min then Pr(G₀^c) ≤ 5/(6T), and on G₀ the batch-load error is |Â_j − A(J_j)| ≤ sε₀/(λγ_s) =: ε_A with ε₀ = √(ln(6NT)/(n₀p_min)), plus item errors |â_i − a_i| ≤ ε₀/(λg_s) + L_{1/g}ε_A/λ and |β̂_i − β_i| ≤ 2ε₀/g_s + L_{1/g}ε_A.

## 9. [[wiki/09-plug-in-stability-lemma|Plug-in Stability (Lemma C.11)]]
**In one sentence:** On the good event G0, the plug-in reward error is uniformly bounded by |R̂(S) − R(S)| ≤ |S| ε_SD(n0) for all sets with |S| ≤ n_B, which makes the ETC-m commit error at most 2n_B ε_SD(n0) and yields the stated T^{2/3} regret bounds.
- Lemma C.11 assumes Assumptions C.3 and C.4 and states that on G0 every S ⊆ [N] with |S| ≤ n_B satisfies |R̂(S) − R(S)| ≤ |S| ε_SD(n0).
- Both A(S) = Σ_S a_i and Â(S) = Σ_S â_i lie in [0, x_B], with |Â(S) − A(S)| ≤ |S| ε_a by Lemma C.10.
- The proof decomposes R̂(S) − R(S) = g(Â(S)) Σ_{i∈S}(β̂_i − β_i) + [g(Â(S)) − g(A(S))] Σ_{i∈S} β_i, bounding the first term by |S|ε_β since g ≤ 1.
- The second term uses |Σ_S β_i| ≤ λ Σ_S |w_i|a_i ≤ λA(S) and A(S)|g(Â(S)) − g(A(S))| ≤ K_g|Â(S) − A(S)| ≤ K_g|S|ε_a, giving |R̂(S) − R(S)| ≤ |S|(ε_β + λK_gε_a) with ε_β + λK_gε_a = ε_SD(n0).
- The chunk states the factor A(S) in front of the g-difference is what keeps the commit error linear in n_B, whereas a per-item bound on |q̂_i(S) − q_i(S)| would carry n_B once more through Â(S).
- Theorem C.12 (ETC-m under an edit cap) requires Assumptions C.1, C.3 and C.4 with m ≥ 2, B ≥ c_max, c_i > 0, κ > 0, N,L,T ≥ 1 and n0 ≥ 8 ln(6NT)/p_min, with commit-phase regret at most 2n_B Tε_SD(n0) on G0 plus at most Δ_max in expectation off G0 (probability ≤ 5/(6T) ≤ 1/T by Lemma C.10).
- Corollary C.13 tunes n0 = max{n_min, ⌈(TC_1/(2JΔ_max))^{2/3}⌉} with n_min = ⌈8 ln(6NT)/p_min⌉ and 2n_Bε_SD(n0) = C_1 n0^{−1/2}, giving Λ_T(n0) ≤ 1.9(JΔ_max)^{1/3}(C_1T)^{2/3} + JΔ_max(n_min + 1) + Δ_max.
- The chunk also gives Theorem 2 asymptotics Λ_T = O(T^{2/3}(ln NT)^{1/3}) with edit-cap term at most Δ_maxL(4N/m + 3) when m ≤ 2B/c_max, the Theorem 3 lower bound (ΔL/2)(n_m − 1), and size-sweep details (N ∈ {200, 800, 3200}, 60 tasks, 2,880 runs per model).

## 10. [[wiki/10-results-tables|Results — Size Sweep and Tables 2–4]]
**In one sentence:** At N=3200 gross value peaks at b=200 (5.0 Haiku, 23.8 Sonnet) then collapses to near zero for the whole pool, optimal size does not grow with pool size, and per-item compliance falls monotonically with file size.
- At the top step b = 1600 → 3200, marginal compliance MC is −0.007 [−0.013, −0.002] for Haiku and −0.037 [−0.052, −0.023] for Sonnet.
- At N = 3200 gross value peaks at b = 200 (5.0 followed instructions for Haiku, 23.8 for Sonnet) and falls to 0.6 [0.0, 1.3] and 4.0 [0.5, 9.5] for the whole pool.
- Without chance correction the top-step MC is 0.029 [0.022, 0.035] for Haiku and −0.013 [−0.028, 0.001] for Sonnet.
- At ρexp = 0.1 the measured optimum is 10, 5, 10 for Haiku and 40, 20, 40 for Sonnet across the three pools: it does not grow with the pool.
- From N = 800 to N = 3200 accretion loss grows from 76.2 to 316.7 for Haiku and 75.9 to 320.4 for Sonnet, a factor 4.2 for each; Sonnet follows ~5× as many instructions before capacity binds and its optimal file is 4× as large.
- Per-item compliance of the b = 40 file's relevant items falls through larger files: at N = 3200 from 0.27 to 0.05 (Haiku) and 0.91 to 0.05 (Sonnet); screened items are followed less often in-file than alone in 23/24 cells (Haiku) and 22/24 (Sonnet), by 0.07–0.66.
- Order matters inside large files: at b = 800 of the largest pool the first fifth is followed about twice as often as the rest (0.05 vs 0.02 Haiku, 0.14 vs 0.06 Sonnet); loaded items of another genre are followed at 0.02–0.05 and replies fall inside the word range in 76% of runs for both models.

## 11. [[wiki/11-regret-curve-figure|Regret-Curve Figure Fragment R(S_b)]]
**In one sentence:** The chunk preserves captions and axis fragments for size-sweep value curves R(S_b) and monotone-dilution compliance plots, but almost all numeric curve data is lost to PDF extraction garbling.
- Figure 5 caption states it plots value Rρexp(S_b) against file size b at each price ρexp for Claude Haiku 4.5, one series per pool size N.
- Figure 5 uses pool sizes N = 200, N = 800, and N = 3200, with Newey–West error bars and stars at n⋆(N) as in Figure 3.
- Figure 5 panels cover Haiku at rho = 0.2 and rho = 0.4, with file size b on a log scale spanning 10^1 to 10^3.
- Figure 6 caption states it repeats the same size-sweep value plot for Claude Sonnet 5.5, as in Figure 5.
- Figure 6 panels cover Sonnet at rho = 0.05, rho = 0.1, rho = 0.2, and rho = 0.4, with the same N = 200 / 800 / 3200 series.
- Figure 7 caption describes a monotone-dilution plot for Claude Haiku 4.5: compliance of the relevant items of the b = 40 file in that file and in every larger file of the same pool, with 95% task-cluster bootstrap bars.
- Extracted axis tick labels (e.g., R(S_b) from 0 down to −600/−1200, file size b, compliance 0.0–1.0) are present only as disconnected fragments and cannot be read as data points.

## 12. [[wiki/12-numeric-figure-fragment|Dilution and Regret Experiments (Numeric Figure Fragment)]]
**In one sentence:** The chunk reports the D.2 dilution experiment showing compliance q(n) is nonincreasing with M(500)/500 in [0.067, 0.689] across 24 configurations, and defines the D.3 regret verification of the Theorem 2/Theorem 3 (N/m)L order on 60 exact cells.
- Assumption 1 (monotone dilution: compliance with one instruction does not increase as the file grows) is tested via compliance curve q(n) on 24 model configurations with no new model calls.
- Data are IFScale generations (Jaroslawicz et al., 2025): 5,993 reports from 24 configurations with n in {10, ..., 500} keyword instructions and 5 seeds; raw generations stay local (repository has no license, paper is CC BY-NC-SA 4.0) and only aggregates are reported.
- Design re-scores every generation with own labels, drops 52 generations that paste the keyword list, fits M(n) = n q(n), and reports M(500)/500 with capacity-class cutoffs weak K < 100, mid 100–350, strong K > 350.
- Results: compliance at n = 10 is 0.92–1.00 in every configuration, while M(500)/500 lies in [0.067, 0.689] and is below 1 in 24 of 24 configurations, with q(n) nonincreasing for every class.
- Deviations from preregistration: fitted K gives 6 weak / 5 mid / 13 strong versus planned 4 / 8 / 12; slope ratio below 0.1 in 2 of 6 weak configurations; hyperbola AIC-best in 4 of 6 weak and none of the others; llama-4-scout at 0.067 falls just below the planned 0.07 floor.
- D.3 regret experiment is a theorem verification (not an empirical test) running ETC-m on Theorem 3 instances over N in {16, 32, 64, 128, 256}, m in {2, 4, 8, 16}, L in {10, 20, 40} (60 cells) with N identical items, a = 0.02, theta_g(a) = 0.9, p = 0.3, c = 1, kappa = 0.004, B = 10, r1 = 1, noiseless gains, g(x) = 1/(1+x).
- Regret preregistered call: cap-term to lower-bound ratio in [1, 4(Delta_max/Delta)(1 + m(1 + n_B/s)/(2N))] in every cell with N >= 4m, and log-log slope of cap term on N/m of 1.0 +/- 0.1 at each L; observed slope is 1.058 [1.029, 1.088] with R2 = 0.997 and ratio 4.08–5.38 over 51 cells with N >= 4m.

## 13. [[wiki/13-cap-term-regret-table|Table 6: Regret Experiment Cap-Term Regret]]
**In one sentence:** Table 6 reports ETC-m's cap-term regret normalized by the lower bound (∆L/2)(nm − 1), with the plan's upper limit in parentheses, showing ratios around 4–5 that fall as N grows and confirming the ratio does not depend on L.
- The reported quantity is cap-term regret of ETC-m divided by the lower bound (∆L/2)(nm − 1).
- The parenthesized value in each cell is the plan's upper limit 4(∆max /∆)(1 + m(1 + nB /s)/(2N)).
- The ratio does not depend on L.
- Cells with N < 4m are outside the call and are marked "N < 4m".
- At N=16, the ratios are 4.35 (plan limit 7.77) for m=2 and 4.83 (plan limit 8.05) for m=4.
- At N=64, the ratios are 4.13 (5.39) for m=2, 4.26 (5.46) for m=4, 4.57 (5.61) for m=8, and 5.38 (5.90) for m=16.
- At N=256, the ratios decline to 4.08 (4.80) for m=2, 4.15 (4.82) for m=4, 4.32 (4.85) for m=8, and 4.66 (4.93) for m=16.

## The argument in five moves
1. Always-loaded files tax every session and dilute compliance, so curation is posed as max R(S) under token budget with monotone dilution and censored feedback.
2. Shared dilution gives finite attention capacity, hence pool-independent bounds on optimal cost/size, while accreting all positive-solo-value items incurs unbounded linear loss.
3. Censored transcripts identify compliance but not value — compliance-only deletion is value-blind and magnitude feedback is necessary — with tied loads enabling load/value separation.
4. Under an edit cap, ETC-m batches, estimates, and commits with regret split into an unavoidable (N/m)L edit-cap term (matched above and below) plus a T^{2/3} learning term.
5. Size sweeps, IFScale dilution curves, and regret simulations confirm the theory: small optima that do not grow with N, collapsing gross value at scale, monotone per-item dilution, and (N/m)L regret scaling.
