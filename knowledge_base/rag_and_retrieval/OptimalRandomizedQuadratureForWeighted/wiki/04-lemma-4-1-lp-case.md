[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Lemma 4.1 (1 ≤ p case) — Monte Carlo estimate, control-variate upper bound, and lower-bound construction
**In one sentence:** The chunk states a Monte Carlo mean-error estimate (4.3), proves the randomized upper bound (4.1) with the control-variate algorithm `Aⁿ_ω(f) = Qᴺ_ω(f − G_L(f)) + INT_d(G_L(f))`, and then proves the matching lower bound (5.1) via a Bakhvalov–Novak fooling lemma and bump-function norm estimates.
## Key points
- Lemma 4.1 claims for `1 ≤ p ≤ ∞` and `μ ≥ 0`, for any `h ∈ C(Bᵈ)`, the standard Monte Carlo rule `Qᴺ_ω` from (4.2) satisfies `E_ω|INT_d(h) − Qᴺ_ω[h]| ≲ N^{−1/2−(1/p−1/2)₊} ‖h‖_{p,μ}` up to OCR garbling of the exponent in (4.3).
- The proof of (4.1) assumes `n` large and takes a positive quadrature `Q_L(f) := Σ_{ξ∈Λ_L} λ_ξ f(ξ)` with `λ_ξ ≥ 0`, exact for `Πᵈ_{3L}`, with `#Λ_L ≤ n/2` and `n ≍ Lᵈ`.
- It uses the filtered hyperinterpolation `G_L(f)(x) = Σ_{ξ∈Λ_L} λ_ξ f(ξ) K_{L,η}(x,ξ)` with `K_{L,η}` from (2.3), satisfying (4.4) `‖f − G_L(f)‖_{p,μ} ≲ L^{−r} ‖f‖_{Xᵖʳ}` for `1 ≤ p ≤ ∞`, `r > (d+2μ)/p`.
- It sets `N = ⌊n/2⌋` (chunk text garbled as `N = ⌊[n] 2⌋`) and defines `Aⁿ_ω(f) = Qᴺ_ω(f − G_L(f)) + INT_d(G_L(f))`, notes `INT_d(G_L(f)) = Σ λ_ξ f(ξ)`, uses at most `#Λ_L + N ≤ n` values so `Aⁿ_ω ∈ Aʳᵃⁿ_n`, and reduces the error to `g = f − G_L(f)`.
- Combining (4.3) and (4.4) gives for `f ∈ BXᵖʳ`, `r > (d+2μ)/p`, `E_ω|INT_d(f) − Aⁿ_ω(f)| ≲ N^{−1/2−…} L^{−r} ≍ n^{−r/d−1/2−(1/p−1/2)₊}`, i.e. `eʳᵃⁿ_n(BXᵖʳ) ≲ n^{−r/d−…}` or (4.1).
- Section 5 targets lower bound (5.1) `eʳᵃⁿ_n(BXᵖʳ) ≳ n^{−r/d−…}` for `1 ≤ p ≤ ∞`, `r > (d+2μ)/p`, `0 < τ ≤ ∞`, where `Xᵖʳ` denotes `Wʳ_{p,μ}` or `Bᵗʳ(L_{p,μ})`, so Theorem 1.2 follows from (4.1) and (5.1).
- Lemma 5.1 / Lemma 5.2 construct `4n` disjoint bumps `φ_j(x) = φ(m(x−x_j))` with `n ≍ mᵈ`, `‖φ_j‖_{p,μ} ≍ m^{−d/p}`, and `‖f_α‖_{Xᵖʳ} ≲ m^{r−d/p} ‖α‖_{ℓ⁴ⁿ_p}`; the `2 ≤ p ≤ ∞` case reduces to `p = ∞` with `ψ_j = C₁m^{−r}φ_j` and `INT_d(ψ_j) ≍ m^{−r−d}`, while `1 ≤ p < 2` uses `ψ_j = C₂m^{−r+d/p}φ_j` with `INT_d(ψ_j) ≍ m^{−r+d/p−d}`.
---
## Lemma 4.1: Monte Carlo mean error (4.3)
**Covers:** Lemma 4.1 statement, equation (4.3)

Verbatim statement in chunk (with OCR spacing preserved in meaning):

> "Lemma 4.1. Let 1 ≤ p ≤∞ and µ ≥ 0, Then for any h ∈ C(B [d] ), we have"
> "(4.3) Eω|INTd(h) − Q [ω] N [(][h][)][|][ ≲] [N][ −] [1] 2 [1] [+(][ 1] p [−] [1] 2 2 [)][+] ∥h∥p,µ."

| Item | Chunk content |
|---|---|
| Parameters | `1 ≤ p ≤ ∞`, `μ ≥ 0`, `h ∈ C(Bᵈ)` |
| Rule | `Qᴺ_ω` is "the standard Monte Carlo algorithm given as in (4.2)" |
| Estimate (4.3) | `E_ω|INT_d(h) − Qᴺ_ω[h]| ≲ N^{−1/2−(1/p−1/2)₊} ‖h‖_{p,μ}` (exponent garbled in OCR as `−1`, `1/2+…`, `2][+]` fragments) |

## Proof of (4.1): control-variate randomized algorithm
**Covers:** Proof of (4.1), equations (4.4) and definition of `Aⁿ_ω`

- Positive quadrature exactness quoted verbatim:

> "Then there exists a positive quadrature rule `B[d][f][(][x][)][w][µ][(][x][)][dx][ ≈] [Q][L][(][f][) :=] Σ_{ξ∈Λ_L} λ_ξ f(ξ), λ_ξ ≥ 0, which is exact for Π[d]_{3L}[,] [where] [#Λ][L][ ≤] [n/][2] [and] [n][ ≍] [L][d][.]`"

- Filtered hyperinterpolation and (4.4):

> "`G_L(f)(x) = Σ_{ξ∈Λ_L} λ_ξ f(ξ) K_{L,η}(x,ξ), where K_{L,η} is given as in (2.3). Hence, according to Theorem 3.1 we have for any f ∈ Xᵖʳ, 1 ≤ p ≤∞, r > (d+2µ)/p, (4.4) ‖f − G_L(f)‖_{p,µ} ≲ L^{−r} ‖f‖_{Xᵖʳ}.`"

- Randomized algorithm:

> "`Let N = ⌊[n]/2⌋[,] [where] [⌊][x][⌋] [denotes] [the] [largest] [integer] [not] [exceeding] [x][.] [We] [define] the randomized algorithm (A[ω]_n) by A[ω]_n[(][f][) =] Q[ω]_N[(][f][−][G][L][(][f][)) + INT][d][(][G][L][(][f][))][,]`"

- Exact integral of the approximant and cost:

> "`We also note that INT_d(G_L(f)) = Σ_{ξ∈Λ} λ_ξ f(ξ).`"
> "`Clearly, the algorithm (A[ω]_n) [use] [only] [at] [most] [#Λ][L][ +][ N] [≤] [n] [function] [values] [of] [f][.] This means that (A[ω]_n) [∈ A][ran]_n[.] [Also] [the] [algorithm] [(][A][ω]_n][)] [is] [a] [randomized] [linear] algorithm.`"

- Error reduction with `g = f − G_L(f)`:

> "`|INT_d(f) − A[ω]_n[(][f][)][|][ =][ |][INT][d][(][g][)][ −] [Q][ω]_N[(][g][)][|][,]` where `g = f − G_L(f)`."
> "`Combining with (4.3) and (4.4), we obtain for f ∈ BXᵖʳ, r > (d+2μ)/p,` … `≲ N^{−1/2−…} ‖f − G_L(f)‖_{p,μ}` … `L^{−r} ≍ n^{−r/d−1/2−…}`, which leads to `e[ran]_n[(][BX]ᵖʳ[)] ≤ e[ran][(][BX]ᵖʳ[,(][A][ω]_n[))] ≲ [n][−][r/d−…]`."
> "`This completes the proof of (4.1).`"

## Section 5: lower estimates target (5.1)
**Covers:** Section 5 opening, equation (5.1)

Verbatim scope:

> "This section is devoted to proving the lower estimates of the quantities `e[ran]_n[(][X]ᵖʳ[)]` given as in (1.5). That is, for `1 ≤ p ≤∞, r > (d+2μ)/p`, and `0 < τ ≤∞`, `(5.1) e[ran]_n[(][BX]ᵖʳ[)][ ≳] [n][−][r/d−…]` where `Xᵖʳ [denotes] [W]ᵖ_{p,μ}[r] [or] [B]ᵗʳ[(][L]_{p,μ}[).] Theorem 1.2 follows from (4.1) and (5.1) immediately."
> "The proof of (5.1) is based on the idea of Bakhvalov in [1] and Novak in [24, 25]."

## Lemma 5.1: Bakhvalov–Novak fooling sets
**Covers:** Lemma 5.1(a)–(b) as quoted in chunk

| Part | Chunk condition and conclusion (OCR-garbled) |
|---|---|
| Setup | "`(a) Let F ⊂ L_{1,μ} and ψ_j, j = 1,…,4n`, with … `(i) the ψ_j have disjoint supports and satisfy INT_d(ψ_j) = ∫_{Bᵈ} ψ_j(x) w_μ(x) dx ≥ δ, for j = 1,…,4n.`" |
| (ii) / F₁ | "`(ii) F₁ := {Σ_{j=1}^{4n} α_j ψ_j : α_j ∈ {−1,1}} ⊂ F.` Then `e[ran]_n[(][F][)] ≥ … δ n^{1/2}/2` (chunk shows `1/2 … 2 δn` fragments)." |
| (ii′) / F₂ | "`(ii') F₂ := {±ψ_j : j = 1,…,4n} ⊂ F.` Then `e[ran]_n[(][F][)] ≥ … 4 δ` (chunk shows `4 [δ.]`)." |
| Source note | "`Lemma 5.1. (See [24, Lemma 3].)`" |

Chunk transition:

> "By this lemma, we proceed to construct a sequence of functions `{ψ_j}_{j=1}^{4n} [satisfying] the conditions of Lemma 5.1 for F = BXᵖʳ, where Xᵖʳ denotes Wᵖ_{p,μ}[r] or Bᵗʳ(L_{p,μ}), 1 ≤ p ≤∞, r > (d+2μ)/p, 0 < τ ≤∞.`"

## Bump construction and Lemma 5.2
**Covers:** Choice of `m`, `x_j`, `φ_j`, equations (5.2)–(5.9)

- Grid: "`For a given n ∈ N, choose a positive integer m satisfying n ≍ mᵈ, m ≥ 6, and {x_j}_{j=1}^{4n} ⊂ B(0,3/2?) such that B(x_i,2/m) ∩ B(x_j,2/m) = ∅ if i ≠ j,` where `B(ξ,r) = {x ∈ Bᵈ : |x−ξ| ≤ r}`."
- Bump: "`Let φ be a nonnegative C^∞-function on Rᵈ supported in Bᵈ and being equal to 1 on B(0,1/2). [We] [define] φ_j(x) = φ(m(x−x_j)), j = 1,…,4n.`"
- Supports:

> "`supp φ_j ⊂ B(x_j,1/m) ⊂ B(0,5/6?)`"
> "`(5.2) supp φ_i ∩ supp φ_j = ∅, for i ≠ j.`"

- Norm (5.3):

> "`(5.3) ‖φ_j‖_{p,μ} ≍ (∫_{B(x_j,1/m)} |φ_j(x)|ᵖ dx)^{1/p} = (∫_{B(0,1/m)} |φ(mx)|ᵖ dx)^{1/p} ≍ m^{−d/p}.`"

- Combination `F₀ := {f_α := Σ_{j=1}^{4n} α_j φ_j}` and Lemma 5.2:

> "`Lemma 5.2. If f_α ∈ F₀, then for r > 0, 1 ≤ p ≤∞, and 0 < τ ≤∞, (5.4) ‖f_α‖_{Xᵖʳ} ≲ m^{r−d/p} ‖α‖_{ℓ⁴ⁿ_p}, where Xᵖʳ denotes Wʳ_{p,μ} or Bᵗʳ(L_{p,μ}), and ‖α‖_{ℓ⁴ⁿ_p} := (Σ|α_j|ᵖ)^{1/p}, 1 ≤ p < ∞, max_{1≤j≤4n}|α_j|, p = ∞.`"

- Proof ingredients quoted: (5.5) `‖f_α‖_{p,μ} ≍ m^{−d/p} ‖α‖_{ℓ⁴ⁿ_p}`; disjoint `supp (−D_μ)^v φ` and (5.6) `‖(−D_μ)^v f_α‖_{p,μ} ≲ m^{2v−d/p} ‖α‖`; Kolmogorov inequality (5.7) giving `‖(−D_μ)^{r/2} f_α‖_{p,μ} ≲ m^{r−d/p} ‖α‖`, hence (5.4) for `Wᵖ_{p,μ}[r]`; Besov reduction via `‖f_α‖_{B^r_∞(L_{p,μ})} ≲ ‖f_α‖_{B^r_τ(L_{p,μ})}` and splitting `2^j < m` in (5.8) versus `2^j ≥ m` with `E_{2^j}(f_α)_{p,μ} ≲ 2^{−jυ} ‖f_α‖_{W^υ_{p,μ}}` in (5.9) to get `‖f‖_{B^r_τ(L_{p,μ})} := ‖f‖_{p,μ} + (Σ 2^{jrτ} E_{2^j}(f_α)^τ_{p,μ})^{1/τ} ≲ m^{r−d/p} ‖α‖`.

## Proof of (5.1): two p-ranges
**Covers:** Proof of (5.1), equations (5.10) and `1 ≤ p < 2` bound

| Case | Chunk construction and bound |
|---|---|
| `2 ≤ p ≤ ∞` | "`it suffices to consider p = ∞`" because "`X^r_∞ ⊂ Xᵖʳ`"; when `α_j ∈ {−1,1}`, "`‖f_α‖_{X^r_∞} ≲ m^r ‖α‖_{ℓ⁴ⁿ_∞} ≲ m^r`"; hence "`C₁m^{−r} f_α ∈ BX^r_∞`" with "`ψ_j(x) := C₁m^{−r} φ_j(x)`" and "`F₁ := {Σ α_j ψ_j} ⊂ BX^r_∞`"; "`INT_d(ψ_j) = C₁m^{−r} ‖φ_j‖_{1,μ} ≍ m^{−r−d}`"; Lemma 5.1(a) gives `(5.10) e[ran]_n[(][BX]ᵖʳ[)] ≥ e[ran]_n[(][BX]^r_∞[)] ≳ m^{−r−d} n^{1/2} ≍ n^{−r/d−1/2}`." |
| `1 ≤ p < 2` | "`‖±φ_j‖_{Xᵖʳ} ≲ m^{r−d/p}`"; "`ψ_j(x) := C₂m^{−r+d/p} φ_j(x) ∈ BXᵖʳ`"; "`F₂ := {±ψ_j} ⊂ BXᵖʳ`"; "`INT_d(ψ_j) = C₂m^{−r+d/p} ‖φ_j‖_{1,μ} ≍ m^{−r+d/p−d}`"; Lemma 5.1(b) gives "`e[ran]_n[(][BX]ᵖʳ[)] ≳ m^{−r+d/p−d} ≍ n^{−r/d+1/p−1}`." |
| End | "`which combining with (5.10), gives the lower bounds of e[ran]_n[(][BX]ᵖʳ[)] for 1 ≤ p ≤∞. This completes the proof of (5.1).`" |

**Covers:** Lemma 4.1 segment (`1 ≤ p` case) through proof of (4.1) and, as contained in the same chunk file, Section 5 lower-bound material for (5.1) including Lemmas 5.1–5.2; acknowledgment and references `[1]`–`[20]` appear at the end of the chunk file but are not separately summarized here.
