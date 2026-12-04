[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Quantitative Threshold Fragment (q̂ Values, Deletion Rules, and Appendix C Proofs)
**In one sentence:** This chunk shows threshold-based deletion rules succeeding or failing on estimated compliances q̂₁/q̂₂ with exponential tail bounds, proves magnitude feedback is necessary via an indistinguishable-pair lower bound (Proposition C.6), and derives admission-policy false-inclusion/delay lemmas (C.7–C.9) plus the ETC-m batch-error bound (Lemma C.10).
## Key points
- A deletion rule deletes item 1 and keeps item 2 with probability at least 1 − 2e^(−2n(0.35)²) → 1 when q̂₁ ≥ 0.45 or q̂₂ ≤ 0.45 each have probability at most e^(−2n(0.35)²).
- The threshold policy keeps item 1 iff q̂₁ ≥ 1 − t₀ = 0.1 + (0.9 − t₀), with failure probability at most e^(−2n(0.9−t₀)²), and deletes item 2 iff q̂₂ < 1 − t₀ = 0.8 − (t₀ − 0.2), with failure probability at most e^(−2n(t₀−0.2)²), both tending to 0.
- With r₂ = −0.05 both policies end at {2} with probability tending to 1, yet R({2}) = −0.023 < 0 = R(∅), so the selected file is strictly worse than empty.
- In the typed harm-triggered case with h₁ = 0, h₂ = 1, item 1 is never flagged (ζ₁,ₜ = 0) while item 2 in a session with S = {1,2} is flagged with probability p₂q₂(S)η = 0.4η per session, hence deleted within n′ sessions with probability 1 − (1 − 0.4η)^n′.
- Proposition C.6 (Magnitudes are necessary): with N = 1, κ > 0, c₁ > 0, B ≥ c₁, p₁q₁({1}) > 0, there exist ϖ, ϖ′ with identical observation law but opposite optima (∅ vs {1}), forcing max(Reg_T(ϖ), Reg_T(ϖ′)) ≥ T·min(Δ,Δ′)/2 for every policy and horizon T.
- Lemma C.8 bounds admission false inclusion as PFI(1) = 1 − (1−ε)^T and PFI(k) ≤ Tε·Pr(Bin(W−1,ε) ≥ k−1) ≤ Tε·W^(k−1)·ε^(k−1)/(k−1)!-style bound via Lemma C.7 (Pr(Bin(n,y) ≥ j) ≤ C(n,j)y^j ≤ (ny)^j/j!).
- Lemma C.9 gives admission delay Eτ_k ≥ k/π, with Eτ₁ = 1/π and, for W ≥ 2, Eτ₂ = (1/π)(1 + 1/ψ_W) where ψ_W = 1 − (1−π)^(W−1), proved via geometric inter-sighting times and Wald's identity.
- Lemma C.10 (ETC-m batch errors): if n₀ ≥ 8·ln(6NT)/p_min then Pr(G₀^c) ≤ 5/(6T), and on G₀ the batch-load error is |Â_j − A(J_j)| ≤ sε₀/(λγ_s) =: ε_A with ε₀ = √(ln(6NT)/(n₀p_min)), plus item errors |â_i − a_i| ≤ ε₀/(λg_s) + L_{1/g}ε_A/λ and |β̂_i − β_i| ≤ 2ε₀/g_s + L_{1/g}ε_A.
---
## Threshold / deletion-rule tail bounds
**Covers:** pp. 22–23 quantitative q̂ fragment

| Rule | Condition | Bound stated in chunk |
|---|---|---|
| Deletion rule | q̂₁ ≥ 0.45 or q̂₂ ≤ 0.45 | each of probability at most e^(−2n(0.35)²); deletes item 1 and keeps item 2 with probability at least 1 − 2e^(−2n(0.35)²) → 1 |
| Threshold policy, item 1 | keeps item 1 iff q̂₁ ≥ 1 − t₀ = 0.1 + (0.9 − t₀) | probability at most e^(−2n(0.9−t₀)²) |
| Threshold policy, item 2 | deletes item 2 iff q̂₂ < 1 − t₀ = 0.8 − (t₀ − 0.2) | probability at most e^(−2n(t₀−0.2)²); both tend to 0 |

> "with r2 = −0.05 both policies end at {2} with probability tending to 1, and R({2}) = −0.023 < 0 = R(∅)."

## Harm-triggered flagging in typed case
**Covers:** p. 22 typed case h₁ = 0, h₂ = 1

- "item 1 is never flagged, since ζ1,t = 0; item 2 is flagged in a session with S = {1, 2} with probability p2 q2 (S)η = 0.4η, independently across sessions, so it is deleted within n′ sessions with probability 1 − (1 − 0.4η)^n′."

## Proposition C.6 — Magnitudes are necessary
**Covers:** p. 23 Proposition C.6 and proof

> "Proposition C.6 (Magnitudes are necessary). Assumption C.1, one candidate (N = 1), κ > 0, c1 > 0, B ≥ c1 , p1 q1 ({1}) > 0. There are parameter vectors ϖ, ϖ′ with the same observation law such that ∅ is optimal under ϖ with margin ∆ = Rϖ (∅) − Rϖ ({1}) > 0, {1} is optimal under ϖ′ with margin ∆′ = Rϖ′ ({1}) − Rϖ′ (∅) > 0, and every policy and every horizon T have max(RegT (ϖ), RegT (ϖ′ )) ≥ T min(∆, ∆′ )/2."

Mechanism from proof:

- Take typed helpful case (h₁ = 0) with two gains "rlo < κc1 /(p1 q1 ({1})) < rhi"; ϖ has r₁⁺ = r_lo, ϖ′ has r₁⁺ = r_hi, all else equal.
- "No observation depends on r1+, so the two observation laws P coincide", hence the same expected play count T₁ = E Σ_{t≤T} 1{S_t = {1}} under both.
- Under ϖ: R({1}) = −Δ < 0 = R(∅) with "∆ = κc1 − p1 q1 ({1})rlo > 0", S* = ∅, Reg_T(ϖ) = ΔT₁.
- Under ϖ′: R({1}) = Δ′ > 0 with "∆′ = p1 q1 ({1})rhi − κc1", S* = {1} (feasible as B ≥ c₁), Reg_T(ϖ′) = Δ′(T − T₁).
- "The larger of the two is at least their average, (∆T1 + ∆′ (T − T1 ))/2 ≥ min(∆, ∆′ )T /2."

The chunk states: "The next result is the reason Section 4.4 assumes magnitude feedback. Its setting is that of Section 4.4: a policy is a probability kernel from the history of files and observations to the next file, and given the history through session t − 1 and St , the latent draws of session t are independent of the past and follow Assumption C.1 with file St."

## Admission: binomial tail, false inclusion, delay, Theorem 1
**Covers:** pp. 23–24, Section C.4, Lemmas C.7–C.9 and Proof of Theorem 1

Admission rule: "admits at τk = inf{t ≥ 1 : Σ_{s=t−W+1}^{t} Ys ≥ k}, with Ys = 0 for s ≤ 0."

- Lemma C.7 (Binomial tail): "Pr(Bin(n, y) ≥ j) ≤ C(n,j) y^j ≤ (ny)^j /j!." Proof: "If at least j of n independent trials succeed, some j-subset of the trials succeeds entirely; a union bound over the C(n,j) subsets gives the first inequality, and C(n,j) ≤ n^j /j! the second."
- Lemma C.8 (False inclusion) under Assumption C.2 with rate ε, k ≥ 1, W ≥ 1: "(1) PFI (1) = 1 − (1 − ε)^T; (2) PFI (k) ≤ T ε Pr(Bin(W − 1, ε) ≥ k − 1) ≤ T ε W^(k−1) ε^(k−1)/(k−1)!-form (chunk writes T ε W^{k−1} ε ≤ T ε((W − 1)ε)^{k−1} /(k − 1)!)." Proof sketch: "τ1 is the first sighting"; for τ_k = t need Y_t = 1 plus ≥ k−1 sightings among the ≤ W−1 prior sessions, "stochastically at most Bin(W − 1, ε)", then union bound over t ≤ T plus Lemma C.7.
- Lemma C.9 (Delay) under Assumption C.2 with rate π ∈ (0,1]: "(1) Eτk ≥ k/π for all k, W; (2) for W ≥ 2, Eτ2 = 1/π (1 + 1/ψW ) with ψW = 1 − (1 − π)^{W−1}; and Eτ1 = 1/π." Proof uses "k i.i.d. Geom(π) waiting times", window count changing only at sightings, firing index "j* = min{j ≥ 2 : Zj ≤ W − 1}" with "j* − 1 ∼ Geom(ψW )", and "Wald's identity gives Eτ2 = EZ1 + E[j* − 1] EZ = 1/π + 1/(ψW π)."
- Theorem 1 proof defines "βε = 1 − (1 − ε)^{W−1}" and conditions "(A) ΛF [1 − (1 − ε)^T − T ε βε] > ΛD /ψW" and "(B) ΛF T ε βε < ΛD (2 − 1/ψW )", with costs L(1) = ΛF(1 − (1−ε)^T) + ΛD, L(2) ≤ ΛF Tεβε + ΛD(1 + 1/ψW), L(k) ≥ ΛD k ≥ 3ΛD for k ≥ 3, so (A)–(B) make k = 2 the unique minimizer; the band implies (A)–(B) via "(1 − ε)^T ≤ e^{−xT} and βε ≤ (W − 1)ε ≤ x".
- Regime note: "In the regime W π ≫ k the delay is about k/π. When false inclusion is rare, Lemma C.8(2) bounds PFI (k) by about T/W·x^k/(k−1)!, and counting only the T /W disjoint windows gives the lower estimate T/W·x^k/k!, a factor k smaller."

## Regret under edit cap: ETC-m setup and Lemma C.10
**Covers:** pp. 24–25, Section C.5 constants, ETC-m estimator, Lemma C.10

Constants:

- "cmax = maxi ci, s = min(⌊m/2⌋, ⌊B/cmax ⌋) ≥ 1 and J = ⌈N/s⌉. Let Ḡ = sup_{x≥0} G(x) and B′ = min(B, λḠ/κ)", with some optimal file having C(S*) ≤ B′; S′ = {S ⊆ [N]: C(S) ≤ B′}, n_B = max{|S|: S ∈ S′}, x_s = s·a_max, x_B = n_B·a_max, g_s = g(x_s).
- L_{1/g} = max_{x∈[0,x_s]} |g′(x)|/g(x)² so 1/g is L_{1/g}-Lipschitz on [0,x_s]; K_g = sup_{x≠y∈[0,x_B]} x|g(x)−g(y)|/|x−y| ≤ x_B·max|g′|.
- "ϵ0 = √(ln(6N T)/(n0 pmin))" and "εSD (n0 ) = ϵ0·(h²_g + K_g)(1 + K_g)L_{1/g}s_i/(g_s·λγ_s)"-form as printed: "εSD (n0 ) = ϵ0 (h²_g + K_g)(1 + K_g ) L1/g s_i / (gs λγs)" structure.

ETC-m estimator (explore batches J_1…J_J of ≤ s items, play each for ⌈n0/L⌉ epochs, |I_j| = n ≥ n₀; q̂_i empirical compliance, Ȳ_i mean of Y_{i,t} = ξ_{i,t}F_{i,t}X_{i,t}):

- "Âj = G^{−1} clip[0,G(xs )] (Σ_{l∈Jj} q̂_l / λ)", "âi = clip[0,amax ] (q̂i /(λ g(Âj)))", "β̂i = Ȳi / g(Âj)".
- "R̂(S) = g(Â(S)) Σ_{i∈S} β̂i − κC(S)" with Â(S) = Σ_{i∈S} â_i; "Let Ŝ maximize R̂ over S′. Move from JJ to Ŝ, removals first, m edits per epoch at the first session of each epoch, and play Ŝ thereafter."
- Targets: "βi = wi θi = λwi ai and R(S) = g(A(S)) Σ_{i∈S} βi − κC(S)".

Lemma C.10 (Batch errors) event G₀: for every i with batch j, "(G1) Ni = Σ_{t∈Ij} ξi,t ≥ npi /2; (G2) |q̂i − qi (Jj )| ≤ ϵ0 ; (G3) |Ȳi − EYi | ≤ 2ϵ0", where "EYi = wi qi (Jj ) = βi g(A(Jj ))". If "n0 ≥ 8 ln(6N T )/pmin, then Pr(G0^c ) ≤ 5/(6T )", and on G₀ the displayed ε_A/ε_a/ε_β bounds above hold; proof uses fixed exploration schedule, i.i.d. latent draws, multiplicative Chernoff ("Pr(Ni < npi /2) ≤ e^{−npi /8}") and Hoeffding bounds ("2e^{−2Ni ϵ0²}", "2e^{−2nϵ0²}") plus union bound, G′ ≥ γ_s Lipschitz inverse for load, and 1/g Lipschitz decomposition for items.
