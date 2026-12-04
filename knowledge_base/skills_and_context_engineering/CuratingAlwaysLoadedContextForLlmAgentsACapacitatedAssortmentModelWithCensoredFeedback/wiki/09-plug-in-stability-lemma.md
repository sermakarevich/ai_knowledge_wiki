> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Plug-in Stability (Lemma C.11)
**In one sentence:** On the good event G0, the plug-in reward error is uniformly bounded by |R̂(S) − R(S)| ≤ |S| ε_SD(n0) for all sets with |S| ≤ n_B, which makes the ETC-m commit error at most 2n_B ε_SD(n0) and yields the stated T^{2/3} regret bounds.
## Key points
- Lemma C.11 assumes Assumptions C.3 and C.4 and states that on G0 every S ⊆ [N] with |S| ≤ n_B satisfies |R̂(S) − R(S)| ≤ |S| ε_SD(n0).
- Both A(S) = Σ_S a_i and Â(S) = Σ_S â_i lie in [0, x_B], with |Â(S) − A(S)| ≤ |S| ε_a by Lemma C.10.
- The proof decomposes R̂(S) − R(S) = g(Â(S)) Σ_{i∈S}(β̂_i − β_i) + [g(Â(S)) − g(A(S))] Σ_{i∈S} β_i, bounding the first term by |S|ε_β since g ≤ 1.
- The second term uses |Σ_S β_i| ≤ λ Σ_S |w_i|a_i ≤ λA(S) and A(S)|g(Â(S)) − g(A(S))| ≤ K_g|Â(S) − A(S)| ≤ K_g|S|ε_a, giving |R̂(S) − R(S)| ≤ |S|(ε_β + λK_gε_a) with ε_β + λK_gε_a = ε_SD(n0).
- The chunk states the factor A(S) in front of the g-difference is what keeps the commit error linear in n_B, whereas a per-item bound on |q̂_i(S) − q_i(S)| would carry n_B once more through Â(S).
- Theorem C.12 (ETC-m under an edit cap) requires Assumptions C.1, C.3 and C.4 with m ≥ 2, B ≥ c_max, c_i > 0, κ > 0, N,L,T ≥ 1 and n0 ≥ 8 ln(6NT)/p_min, with commit-phase regret at most 2n_B Tε_SD(n0) on G0 plus at most Δ_max in expectation off G0 (probability ≤ 5/(6T) ≤ 1/T by Lemma C.10).
- Corollary C.13 tunes n0 = max{n_min, ⌈(TC_1/(2JΔ_max))^{2/3}⌉} with n_min = ⌈8 ln(6NT)/p_min⌉ and 2n_Bε_SD(n0) = C_1 n0^{−1/2}, giving Λ_T(n0) ≤ 1.9(JΔ_max)^{1/3}(C_1T)^{2/3} + JΔ_max(n_min + 1) + Δ_max.
- The chunk also gives Theorem 2 asymptotics Λ_T = O(T^{2/3}(ln NT)^{1/3}) with edit-cap term at most Δ_maxL(4N/m + 3) when m ≤ 2B/c_max, the Theorem 3 lower bound (ΔL/2)(n_m − 1), and size-sweep details (N ∈ {200, 800, 3200}, 60 tasks, 2,880 runs per model).
---
## Lemma C.11: statement and proof
| Item | Exact statement from chunk |
|---|---|
| Assumptions | "Lemma C.11 (Plug-in stability). Assumptions C.3 and C.4." |
| Bound | "On G0, every S ⊆ [N] with \|S\| ≤ n_B satisfies \|R̂(S) − R(S)\| ≤ \|S\| ε_SD(n0)." |
| Containment | "Both A(S) = Σ_S a_i and Â(S) = Σ_S â_i lie in [0, x_B], and \|Â(S) − A(S)\| ≤ \|S\|ε_a by Lemma C.10." |
| Decomposition | "R̂(S) − R(S) = g(Â(S)) Σ_{i∈S}(β̂_i − β_i) + [g(Â(S)) − g(A(S))] Σ_{i∈S} β_i." |
| First term | "The first term is at most \|S\|ε_β in absolute value, as g ≤ 1." |
| Second term | "\|Σ_S β_i\| ≤ λ Σ_S \|w_i\|a_i ≤ λA(S), and by the definition of K_g, A(S)\|g(Â(S)) − g(A(S))\| ≤ K_g\|Â(S) − A(S)\| ≤ K_g\|S\|ε_a." |
| Conclusion | "\|R̂(S) − R(S)\| ≤ \|S\|(ε_β + λK_gε_a), and ε_β + λK_gε_a = ε_SD(n0) by the definitions of ε_a, ε_β and ε_A." |

> "The factor A(S) in front of the difference of g is what keeps the commit error linear in n_B: a per-item bound on \|q̂_i(S) − q_i(S)\| would carry n_B once more through Â(S)."

## Theorem C.12 (ETC-m under an edit cap, full form)
**Covers:** Theorem C.12 statement and three-step proof

- Hypotheses: "Assumptions C.1, C.3 and C.4; m ≥ 2, B ≥ c_max, c_i > 0, κ > 0, N, L, T ≥ 1" and "If n0 ≥ 8 ln(6NT)/p_min".
- Bound: "Λ_T(n0) = Δ_maxJn0 + 2n_BTε_SD(n0) + Δ_max" added to the exploration/move terms.
- Feasibility: "A batch costs at most sc_max ≤ B, the sets played during the move are subsets of the last batch or of Ŝ, and C(Ŝ) ≤ B′ ≤ B."
- Step 1 (decomposition): "Exploration lasts JL⌈n0/L⌉ < J(n0 + L) sessions and the move L⌈(s + n_B)/m⌉ sessions."
- Step 2 (commit error): "Some optimal file lies in S′ and every S ∈ S′ has \|S\| ≤ n_B. On G0, Lemma C.11 gives \|R̂(S) − R(S)\| ≤ n_Bε_SD(n0) for all S ∈ S′, so R(S⋆) − R(Ŝ) ≤ [R(S⋆) − R̂(S⋆)] + [R̂(S⋆) − R̂(Ŝ)] + [R̂(Ŝ) − R(Ŝ)] ≤ 2n_Bε_SD(n0), the middle bracket being ≤ 0 by the choice of Ŝ."
- Step 3 (expectation): "The commit phase lasts at most T sessions, so its regret is at most 2n_BTε_SD(n0) on G0 and at most TΔ_max off G0, whose probability is at most 5/(6T) ≤ 1/T by Lemma C.10; in expectation this adds at most Δ_max."

## Corollary C.13 (tuned exploration) and Theorems 2–3
**Covers:** Corollary C.13 tuning; Proofs of Theorem 2 and Theorem 3

- Definitions: "n_min = ⌈8 ln(6NT)/p_min⌉" and "C_1 = 2n_B(2 + K_g)/g_s + (1 + K_g)L_1/g_s/(λγ_s) ln(6NT)/p_min, so that 2n_Bε_SD(n0) = C_1n0^{−1/2}".
- Choice: "n0 = max{n_min, ⌈(TC_1/(2JΔ_max))^{2/3}⌉}, reading y/0 = 0."
- Bound: "Λ_T(n0) ≤ 1.9(JΔ_max)^{1/3}(C_1T)^{2/3} + JΔ_max(n_min + 1) + Δ_max."
- Unknown Δ_max: "The tuning uses Δ_max, which the curator does not know. Tuning with any known Δ̄ ≥ Δ_max in its place, for instance Δ̄ = n_B + κB (as \|w_i\| ≤ 1 and q_i ≤ 1), gives the same bound with Δ̄ in place of Δ_max in the first two terms."
- Theorem 2: "C_1 is O(ln(NT)) and n_min is O(ln(NT)) with the other parameters fixed, so Λ_T = O(T^{2/3}(ln NT)^{1/3})" and "if m ≤ 2B/c_max then s = ⌊m/2⌋ ≥ m/3, so J ≤ 3N/m + 1, and n_B ≤ N gives ⌈(s + n_B)/m⌉ ≤ N/m + 2; hence the term is at most Δ_maxL(4N/m + 3)."
- Theorem 3 instance: "Fix c ∈ (0, B], p ∈ (0, 1], θ > 0 and a > 0 with θg(a) < 1 and κc < pθg(a)"; "R(S) = pθg(\|S\|a)1{j ∈ S} − κc\|S\|"; "S⋆_j = {j}"; "Δ_max ≤ Δ + κB."
- Theorem 3 counting/summing: "σ_j = min{t : j ∈ S_t}"; "Pr_j(σ_j > t) = Pr_0(σ_j > t)"; "Σ_j Pr_0(σ_j ≤ t) ≤ m e(t)"; "The maximum over j is at least the average, (ΔL/2)(n_m − 1). For N ≥ 4m, n_m − 1 > N/m − 2 ≥ N/(2m)."

## Experimental details (Appendix D, size sweep)
**Covers:** Appendix D plan, intervals, and D.1 size-sweep design

- "Model calls go to hosted Claude models through their command-line client; the context file is the whole system prompt, with no tools and prompt caching off."
- "Intervals are 95% percentile intervals of a task-cluster bootstrap with 2,000 replicates unless stated."
- Design: "N ∈ {200, 800, 3200} takes prefixes"; "b ∈ {5, 10, 20, 40, 80, 200, 400, 800, 1600, N} with b ≤ N, 60 tasks, 2 replicates that differ in item order: 24 cells and 2,880 runs per model."
- Chance rates: "It is 0.045, 0.024 and 0.016 at N = 200, 800 and 3200 for Haiku and within 0.003 of that for Sonnet."
- Singleton rates: "The mean singleton rate is 0.58 for Haiku and 0.80 for Sonnet."
- Value: "R_{ρ_exp}(S_b) = R_0(S_b) − (ρ_exp/c_med)C(S_b) with c_med = 39 tokens, the median verifiable item"; "n⋆(N) = arg max_b R_{ρ_exp}(S_b)"; accretion loss "R_{ρ_exp}(S_{n⋆}) − R_{ρ_exp}(S_N)".
- Details: "The relevant load at b = N is about 0.27N items (53, 213, 853)"; "At b = 3200 the chance hits are about 14 of the 853 relevant loaded items"; "No run was truncated or empty."

**Covers:** Lemma C.11 plug-in stability under Assumptions C.3 (plus Theorems C.12–C.13, Theorems 2–3 proofs, and Appendix D/D.1 size-sweep details as present in this chunk)
