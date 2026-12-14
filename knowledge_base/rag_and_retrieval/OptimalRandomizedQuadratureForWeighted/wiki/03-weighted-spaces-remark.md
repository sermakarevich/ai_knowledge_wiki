[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Weighted-Space Remark: Lemmas 3.3–3.4, Theorem 3.1 Proof, and Optimal Recovery (Theorem 3.5)
**In one sentence:** This chunk proves the filtered hyperinterpolation error bound of Theorem 3.1 via the regularity Lemma 3.3 and the operator-norm Lemma 3.4, then shows the rate is asymptotically optimal for recovery via Theorem 3.5 / Remark 3.7 and derives Theorem 1.1 before opening the Section 4 randomized upper-bound program.
## Key points
- Remark 3.2 states that when 1 ≤ p = q ≤ ∞ and the weighted space identification holds, estimate (3.3) was already obtained by Li in [22].
- Lemma 3.3 gives a two-way link: a Marcinkiewicz-type inequality (3.4) for polynomials in Πⁿ_d with some p₀ ∈ (0, ∞) implies the regularity condition (3.5), and conversely (3.5) implies the weighted norm comparison (3.6) with factor (m/n)^(d+2μ) for any 1 ≤ p < ∞, m ≥ n, and f ∈ Πᵐ_d.
- Lemma 3.4 asserts that for 1 ≤ p ≤ ∞, L ∈ N, N ≥ L, and P ∈ Πᴺ_d, the filtered hyperinterpolation operator satisfies ‖G_L(P)‖_{p,μ} ≲ (N/L)^((d+2μ)/p) ‖P‖_{p,μ} as (3.7), proved separately for p = ∞, p = 1, and 1 < p < ∞.
- The proof of Theorem 3.1 decomposes f ∈ B^r_∞(L_{p,μ}) with r > (d+2μ)/p via best approximants g_{2^k} and differences f_k = g_{2^k} − g_{2^{k−1}}, then bounds ‖f − G_L(f)‖_{q,μ} by splitting (3.8) into ‖f_k‖_{q,μ} and ‖G_L(f_k)‖_{q,μ} terms summed over k ≥ m+1 with 2^m ≤ L < 2^{m+1}.
- Combining Nikolskii inequality (2.6), estimate (2.5), Lemma 3.4, and best-approximation errors E_{2^k}(f)_{p,μ} yields the final rate ‖f − G_L(f)‖_{q,μ} ≲ L^{−r+(d+2μ)(1/p−1/q)_+} ‖f‖_{B^r_∞(L_{p,μ})} stated at the end of the Theorem 3.1 proof.
- Theorem 3.5 states that for 1 ≤ q ≤ p ≤ ∞, 0 < τ ≤ ∞, and r > (d+2μ)/p, linear and nonlinear sampling numbers coincide at order n^{−r/d}: g^{lin}_n(BX^r_p, L_{q,μ}) ≍ g_n(BX^r_p, L_{q,μ}) ≍ n^{−r/d} as (3.13), where X^r_p denotes W^r_{p,μ} or B^r_τ(L_{p,μ}).
- Remark 3.7 concludes from the Theorem 3.5 proof that g_n(BX^r_p, L_{q,μ}) ≍ n^{−r/d} ≍ sup_{f ∈ BX^r_p} ‖f − G_L(f)‖_{q,μ}, so filtered hyperinterpolation operators are “asymptotically optimal algorithms in the sense of optimal recovery for 1 ≤ q ≤ p ≤ ∞.”
- The Theorem 1.1 proof transfers the Besov bound to the Sobolev ball via ‖f‖_{B^r_∞(L_{p,μ})} ≲ ‖f‖_{W^r_{p,μ}} (using (1.3)) for the upper bound e^{det}_n(BW^r_{p,μ}) ≲ n^{−r/d}, and builds a nonnegative vanishing-at-nodes f_1 with ‖f_1‖_{1,μ} ≍ N^{−r} for the matching lower bound; Section 4 then opens with the randomized target (4.1) and Monte Carlo rule (4.2).
---
## Remark 3.2 and the two lemmas
**Covers:** Remark 3.2 through Lemma 3.4 (3.4)–(3.7)

The chunk opens with the garbled heading “p [r] [=] [W][ r]” followed by:

> “Remark 3.2. When 1 ≤ p = q ≤∞ and Xp [r] [=] [W] p,µ [ r] [,] [(3.3)] [was] [obtained] [by] [Li] [in] [22].”

It then states: “In order to prove Theorem 3.1, we need the following two lemmas.”

Lemma 3.3 (cited as “[40, Theorem 3.1] and [21, Lemma 2.2]”): if for n ∈ N, a finite Ω_n ⊂ B^d, and positive weights {μ_ω}, there exists p₀ ∈ (0, ∞) such that (3.4) — a comparison between the weighted L_{p₀} integral over B^d and the discrete sum Σ_{ω∈Ω_n} μ_ω|f(ω)|^{p₀} for all f ∈ Π^d_n — holds, then the regularity condition (3.5) holds:

> “Σ_{ω∈Ω_n∩B_ρ(y,1/n)} μ_ω ≲ ∫_{B_ρ(y,1/n)} w_μ(x)dx, for any y ∈ B^d”

Conversely, (3.5) implies (3.6): for any 1 ≤ p < ∞, m ≥ n, f ∈ Π^d_m, the discrete sum is bounded by (m/n)^{d+2μ} times the continuous weighted L_p norm.

Lemma 3.4: “Let 1 ≤ p ≤∞, and L ∈ N. Then for any N ≥ L and P ∈ Π^d_N, we have”

> “(3.7) ‖G_L(P)‖_{p,μ} ≲ (N/L)^{(d+2μ)/p} ‖P‖_{p,μ}.”

The chunk’s three-case proof is:

| Case | Mechanism stated in chunk |
|---|---|
| p = ∞ | By (3.2): ‖G_L(P)‖_∞ ≤ ‖G_L‖‖P‖_∞ ≲ ‖P‖_∞ |
| p = 1 | Q_L is a positive quadrature exact for Π_{3L}; hence (3.4) holds for {λ_ω}_{ω∈Λ_L} with p₀ = 2, so (3.5) holds; with property (c) and Lemma 3.3, ‖G_L(P)‖_{1,μ} ≤ Σ λ_ω‖P(ω)‖K_{L,η}(·,ω)‖_{1,μ} ≲ (N/L)^{d+2μ}‖P‖_{1,μ} |
| 1 < p < ∞ | By Hölder inequality, (3.2), property (c), and Lemma 3.3, the p-th power integral of Σ λ_ωP(ω)K_{L,η}(x,ω) is split into Σ λ_ω‖P(ω)‖^p‖K_{L,η}(·,ω)‖_{1,μ} times a sup factor, giving (3.7) |

## Proof of Theorem 3.1
**Covers:** Theorem 3.1 proof, estimates (3.8)–(3.11)

The proof reduces to B^r_∞(L_{p,μ}) because “X^r_p is continuously embedded into B^r_∞(L_{p,μ})”. With 2^m ≤ L < 2^{m+1}, 1 ≤ p,q ≤ ∞, r > (d+2μ)/p, it defines g_{2^k} ∈ Π^d_{2^k} by E_{2^k}(f)_{p,μ} = ‖f − g_{2^k}‖_{p,μ} and f_k = g_{2^k} − g_{2^{k−1}} (g_{2^{−1}} = 0), noting best approximants exist since Π^d_{2^k} are finite-dimensional (citing [23, p. 17, Theorem 1]).

Error splitting (3.8):

> “‖f − G_L(f)‖_{q,μ} ≤ Σ_{k=m+1}^∞ ‖f_k − G_L(f_k)‖_{q,μ} ≤ Σ ‖f_k‖_{q,μ} + Σ ‖G_L(f_k)‖_{q,μ}.”

From Nikolskii inequality (2.6) and (2.5), (3.9) states ‖f_k‖_{q,μ} ≲ 2^{k(d+2μ)(1/p−1/q)_+}‖f_k‖_{p,μ} ≲ 2^{−k(r−(d+2μ)(1/p−1/q)_+)}‖f‖_{B^r_∞(L_{p,μ})}, summed in (3.10) to ≍ L^{−r+(d+2μ)(1/p−1/q)_+}‖f‖_{B^r_∞(L_{p,μ})}. Applying (3.9) and Lemma 3.4 gives (3.11), the same L-rate for Σ‖G_L(f_k)‖_{q,μ}; together (3.8), (3.10), and (3.11) yield:

> “‖f − G_L(f)‖_{q,μ} ≲ L^{−r+(d+2μ)(1/p−1/q)_+} ‖f‖_{B^r_∞(L_{p,μ})}.”

## Optimal recovery: sampling numbers and Theorem 3.5
**Covers:** Sampling-number definitions, (3.12), Theorem 3.5 (3.13)–(3.14), Lemma 3.6

Sampling numbers are defined as:

> “g_n(F_d, X) := inf_{ξ_1,…,ξ_n∈D_d} inf_{ϕ:R^n→X} sup_{f∈F_d} ‖f − ϕ(f(ξ_1),…,f(ξ_n))‖_X,”

with the linear version g^{lin}_n using only linear ϕ. For balanced convex F_d (citing [33]), (3.12) lower-bounds both by the norm of functions vanishing at the sample points.

Theorem 3.5: “Let 1 ≤ q ≤ p ≤∞, 0 < τ ≤∞, and r > (d+2μ)/p. Then”

> “(3.13) g^{lin}_n(BX^r_p, L_{q,μ}) ≍ g_n(BX^r_p, L_{q,μ}) ≍ n^{−r/d},”

“where X^r_p denotes W^r_{p,μ} or B^r_τ(L_{p,μ}).”

Lemma 3.6 (citing [6, Proposition 4.8]): if X ⊂ Π^d_N has dim X ≥ ε dim Π^d_N for some ε ∈ (0,1), there is f ∈ X with ‖f‖_{p,μ} ≍ 1 for all 0 < p ≤ ∞.

Upper bound (3.14): choose L with #Λ_L ≤ n and #Λ_L ≍ n; since G_L uses those samples, g^{lin}_n ≤ sup_{f∈BX^r_p}‖f − G_L(f)‖_{q,μ} ≲ L^{−r} ≍ n^{−r/d} by Theorem 3.1. Lower bound: for any n points, take N with 2n ≤ dim Π^d_N ≤ Cn and X_0 = {g ∈ Π^d_N : g(ξ_j) = 0}, so dim X_0 ≥ (1/2)dim Π^d_N; Lemma 3.6 gives g_0 ∈ X_0 with all ‖g_0‖_{p_0,μ} ≍ 1; f_0 = N^{−r}(g_0)^2 (normalized to f_1 = Cf_0 ∈ BX^r_p) vanishes at the nodes, with (3.15) verifying ‖f_0‖_{W^r_{p,μ}} = ‖f_0‖_{p,μ} + ‖(−D_μ)^{r/2}f_0‖_{p,μ} ≲ N^r‖f_0‖_{p,μ} = ‖g_0‖^2_{2p,μ} ≲ 1 via (2.1) and a Besov-norm check summing 2^{jrτ}E_{2^j}(f_0)^τ_{p,μ} up to m with 2^{m−1} ≤ N < 2^m. Then (3.12) gives g_n ≳ N^{−r} ≍ n^{−r/d}.

## Remark 3.7, Theorem 1.1, and Section 4 opening
**Covers:** Remark 3.7, Theorem 1.1 proof, Section 4 target (4.1) and Monte Carlo rule (4.2)

Remark 3.7 (for 1 ≤ q ≤ p ≤ ∞, 0 < τ ≤ ∞, r > (d+2μ)/p):

> “g_n(BX^r_p, L_{q,μ}) ≍ n^{−r/d} ≍ sup_{f∈BX^r_p} ‖f − G_L(f)‖_{q,μ}”

with the chunk’s gloss: “This implies that the filtered hyperinterpolation operators are asymptotically optimal algorithms in the sense of optimal recovery for 1 ≤ q ≤ p ≤∞.”

Theorem 1.1 proof: the upper bound uses ‖f‖_{B^r_∞(L_{p,μ})} ≲ ‖f‖_{W^r_{p,μ}} (by (1.3)) plus Theorem 3.1 to get e^{det}_n(BW^r_{p,μ}) ≲ n^{−r/d}; the lower bound reuses the Theorem 3.5 construction with nonnegative f_1 vanishing at ξ_1,…,ξ_n and ‖f_1‖_{1,μ} = ∫_{B^d} f_1(x)w_μ(x)dx ≍ N^{−r}, then cites [33] for the balanced convex set BW^r_{p,μ} to get e^{det}_n ≳ N^{−r} ≍ n^{−r/d}.

Section 4 (“The upper estimates”) targets, for 1 ≤ p ≤ ∞, r > (d+2μ)/p, 0 < τ ≤ ∞:

> “(4.1) e^{ran}_n(BX^r_p) ≲ n^{−r/d−1/2+(1/p−1/2)_+}, where X^r_p denotes W^r_{p,μ} or B^r_τ(L_{p,μ}),”

to be attained by combining the positive quadrature rule and filtered hyperinterpolation into a randomized algorithm, using the standard Monte Carlo rule (4.2):

> “Q^ω_N(h) = (1/N)Σ_{i=1}^N h(ξ_i(ω)),”

with {ξ_i} independent B^d-valued draws under w_μ(x)dx on (Ω,Σ,ν), followed by a lemma “drawn in a same way as in [15, Proposition 5.4]” whose proof is omitted.
