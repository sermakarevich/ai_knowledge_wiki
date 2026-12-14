[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Function Spaces, Remark on Randomization Gain, and Filtered Hyperinterpolation Preliminaries
**In one sentence:** This chunk compares deterministic versus randomized convergence orders, defines the weighted Lebesgue, Sobolev and Besov spaces on the ball with the operators that approximate them, and states the filtered-hyperinterpolation error bound that underlies the later upper estimates.
## Key points
- For `p = 1` the deterministic and randomized orders of convergence are the same, so randomness does not help at `p = 1`.
- For `1 < p ≤ ∞` randomness does help: it improves the order by a factor `n^{1-1/p}` when `1 < p < 2` and by `n^{1/2}` when `2 ≤ p ≤ ∞`.
- The Jacobi weight is `w_μ(x) = b^d_μ (1-|x|^2)^{μ-1/2}` with `μ ≥ 0` on `B^d`, and `L_{p,μ}` is defined by the quasi-norm `(∫_{B^d} |f(x)|^p w_μ(x) dx)^{1/p}`; for `p = ∞` the space is `C(B^d)` with the uniform norm.
- The eigenspaces `V^d_n(w_μ)` of `D_μ := △ - (x·∇)^2 - (2μ+d-1)x·∇` correspond to eigenvalues `-n(n+2μ+d-1)`, satisfy `D_μ P = -n(n+2μ+d-1)P` for `P ∈ V^d_n(w_μ)`, and yield the Bernstein-type bound `‖(-D_μ)^{r/2} P‖_{p,μ} ≲ n^r ‖P‖_{p,μ}` for `P ∈ Π^d_n`.
- The weighted Sobolev space is `W^r_{p,μ}(B^d) = {f ∈ L_{p,μ} : ‖f‖_{W^r_{p,μ}} := ‖f‖_{p,μ} + ‖(-D_μ)^{r/2}f‖_{p,μ} < ∞}` with unit ball `BW^r_{p,μ}`, and if `r > (d+2μ)/p` then `W^r_{p,μ}` is compactly embedded into `C(B^d)`.
- The filtered operator `V_L(f)(x) = Σ_{k=0}^∞ η(k/L) Proj_k(f)(x) = ⟨f, K_{L,η}(x,·)⟩_μ` with filter `χ_{[0,1]} ≤ η ≤ χ_{[0,2]}` satisfies `V_L(f) ∈ Π^d_{2L-1}`, reproduces `Π^d_L`, has uniformly bounded norms `‖V_L‖_{(p,p)} ≲ 1`, and error `‖f-V_L(f)‖_{p,μ} ≲ E_L(f)_{p,μ}`.
- The filtered hyperinterpolation `G_L(f)(x) = ⟨f, K_{L,η}(x,·)⟩_{Q_L} = Σ_{ω∈Λ_L} λ_ω f(ω) K_{L,η}(x,ω)` uses a positive quadrature `Q_L` exact for `Π^d_{3L}` with `#Λ_L ≍ L^d`, has `‖G_L‖ = sup_x Σ_ω λ_ω |K_{L,η}(x,ω)| ≲ 1`, and for `r > (d+2μ)/p` satisfies `‖f-G_L(f)‖_{q,μ} ≲ L^{-r+(d+2μ)(1/p-1/q)_+} ‖f‖_{X^r_p}` where `X^r_p` denotes `W^r_{p,μ}` or `B^r_τ(L_{p,μ})`.
---
## Remark 1.3: deterministic versus randomized rates
**Covers:** Remark 1.3 in chunk

> "Remark 1.3. We compare the results in the deterministic and randomized case settings. For p = 1, the order of convergence is the same, which means that randomness does not help for p = 1. Randomness does help for 1 < p ≤ ∞."

Exact improvement factors stated in the chunk:

| Range | Gain from randomness |
|---|---|
| `p = 1` | none; same order |
| `1 < p < 2` | `n^{1-1/p}` |
| `2 ≤ p ≤ ∞` | `n^{1/2}` |

## Organization of the paper
**Covers:** organization paragraph in chunk

- Section 2 presents facts about harmonic analysis on the ball.
- Section 3 uses filtered hyperinterpolation operators to approximate functions in `W^r_{p,μ}` or `B^r_τ(L_{p,μ})`, shows they are asymptotically optimal in the sense of optimal recovery in some cases, and gives the proof of Theorem 1.1.
- Sections 4 and 5 prove the upper and lower estimates of `e^{ran}_n(BX^r_p)` as in Theorem 1.2, respectively.

## Preliminaries: weight, Lebesgue spaces, and polynomials
**Covers:** Section 2 opening through orthogonal expansions

Classical Jacobi weight on `B^d`, for `μ ≥ 0`:

`w_μ(x) = b^d_μ (1-|x|^2)^{μ-1/2}`

where the chunk writes the normalization through `∫_{B^d} (1-|x|^2)^{μ-1/2} dx`.

Definitions present in the chunk:

- `L_{p,μ} ≡ L_{p,μ}(B^d)`, `0 < p < ∞`: Lebesgue measurable `f` on `B^d` with finite quasi-norm `‖f‖_{p,μ} := (∫_{B^d} |f(x)|^p w_μ(x) dx)^{1/p}`.
- `p = ∞`: `C(B^d)` with the uniform norm.
- `L_{2,μ}` inner product: `⟨f,g⟩_μ := ∫_{B^d} f(x)g(x) w_μ(x) dx` for `f,g ∈ L_{2,μ}`.
- `Π^d_n`: polynomials in `d` variables of total degree at most `n`.
- `V^d_n(w_μ)`: polynomials of degree `n` orthogonal to lower-degree polynomials in `L_{2,μ}`; mutually orthogonal in `L_{2,μ}`.
- Fixed orthonormal basis `{φ_{nk} ≡ φ^d_{nk} : k = 1,2,…,a^d_n}` for `V^d_n(w_μ)`, where `a^d_n := dim V^d_n(w_μ)`; then `{φ_{nk} : k = 1,…,a^d_n, n = 0,1,2,…}` is an orthonormal basis for `L_{2,μ}`.
- Orthogonal projector `Proj_n : L_{2,μ} → V^d_n(w_μ)`: `(Proj_n f)(x) = Σ_{k=1}^{a^d_n} ⟨f,φ_{nk}⟩ φ_{nk}(x) = ⟨f, P_n(w_μ;x,·)⟩_μ`, where `P_n(w_μ;x,y) = Σ_{k=1}^{a^d_n} φ_{nk}(x)φ_{nk}(y)` is the reproducing kernel.

Differential operator and fractional power:

- `D_μ := △ - (x·∇)^2 - (2μ+d-1)x·∇`, with `△` and `∇` the Laplace and gradient operators.
- `D_μ P = -n(n+2μ+d-1)P` for all `P ∈ V^d_n(w_μ)`.
- For `r > 0`, `(-D_μ)^{r/2} f := Σ_{k=0}^∞ (k(k+2μ+d-1))^{r/2} Proj_k f` in the distribution sense.
- Bernstein-type inequality (2.1): for any `P ∈ Π^d_n`, `‖(-D_μ)^{r/2} P‖_{p,μ} ≲ n^r ‖P‖_{p,μ}`.

## Weighted Sobolev spaces
**Covers:** Sobolev-space definition and embedding remark

Given `r > 0` and `1 ≤ p ≤ ∞`:

`W^r_{p,μ} ≡ W^r_{p,μ}(B^d) := {f ∈ L_{p,μ} : ‖f‖_{W^r_{p,μ}} := ‖f‖_{p,μ} + ‖(-D_μ)^{r/2}f‖_{p,μ} < ∞}`

- `BW^r_{p,μ}` is the unit ball of `W^r_{p,μ}`.
- Remark in chunk: if `r > (d+2μ)/p`, then `W^r_{p,μ}` is compactly embedded into `C(B^d)`.

## Filtered polynomial operator V_L
**Covers:** equations (2.2)–(2.3) and properties (a)–(e)

Let `η ∈ C^∞[0,+∞)` satisfy `χ_{[0,1]} ≤ η ≤ χ_{[0,2]}`, where `χ_A` is the characteristic function of `A ⊂ R`. For `L ∈ N`:

- (2.2) `V_L(f)(x) ≡ V_{L,η}(f)(x) := Σ_{k=0}^∞ η(k/L) Proj_k(f)(x) = ⟨f, K_{L,η}(x,·)⟩_μ`, `f ∈ L_{1,μ}`.
- (2.3) `K_{L,η}(x,y) = Σ_{k=0}^∞ η(k/L) P_k(w_μ;x,y)`, `x,y ∈ B^d`.

Properties listed in the chunk:

- (a) `V_L(f) ∈ Π^d_{2L-1}` for any `f ∈ L_{1,μ}`.
- (b) `P = V_L(P)` for any `P ∈ Π^d_L`.
- (c) `‖V_L‖ := ‖V_L‖_{(∞,∞)} = ‖V_L‖_{(1,1)} = sup_{x∈B^d} ‖K_{L,η}(x,·)‖_{1,μ} ≲ 1`.
- (d) `‖V_L‖_{(p,p)} ≤ ‖V_L‖ ≲ 1` for `1 ≤ p ≤ ∞`.
- (e) `‖f-V_L(f)‖_{p,μ} ≤ (1+‖V_L‖_{(p,p)}) E_L(f)_{p,μ} ≲ E_L(f)_{p,μ}` for `1 ≤ p ≤ ∞`, where `‖A‖_{(p,p)} := sup_{‖f‖_{p,μ}≤1} ‖Af‖_{p,μ}` and best approximation `E_L(f)_{p,μ} := inf_{P∈Π^d_L} ‖f-P‖_{p,μ}`.
- Property (c) is noted as essential.

## Remark 2.1: weakened smoothness on the filter
**Covers:** Remark 2.1 in chunk

> "Remark 2.1. Let η be a filter, i.e., η is a continuous function satisfying χ_{[0,1]} ≤ η ≤ χ_{[0,2]}. We may weaken the smoothness condition on η such that the operator norms ‖V_{L,η}‖ are uniformly bounded."

Claims preserved from the garbled passage:

- Following the sphere case of Wang and Sloan and Li in [22]/[38], `‖V_{L,η}‖` are uniformly bounded whenever `η ∈ W^{⌊(d+2μ+1)/2⌋}BV` (the chunk renders the index with OCR duplication as `⌊d+2μ+1 over 2⌋`-type).
- `W^rBV[a,b]` denotes continuous functions `η` on `[a,b]` for which `η^{(r-1)}` is absolutely continuous and one-sided `r`th derivatives exist and are of bounded variation for `r ∈ N`.
- If `η` is in that class, properties (a)–(e) hold.
- `C^{r+1}[a,b] ⊂ W^rBV[a,b] ⊂ C[a,b]` for any `r ∈ N`.
- The condition is sharp in the sense that there exists an `η` one degree below it for which `‖V_{L,η}‖` are not uniformly bounded.

## Weighted Besov spaces and Jackson-type inclusions
**Covers:** Besov definition through equations (2.4)–(2.5)

Given `1 ≤ p ≤ ∞`, `r > 0`, `0 < τ ≤ ∞`, the weighted Besov space `B^r_τ(L_{p,μ})` consists of real functions with quasi-norm:

- `0 < τ < ∞`: `‖f‖_{B^r_τ(L_{p,μ})} := ‖f‖_{p,μ} + (Σ_{j=0}^∞ 2^{jrτ} E_{2^j}(f)^τ_{p,μ})^{1/τ}`.
- `τ = ∞`: `‖f‖_{p,μ} + sup_{j≥0} 2^{jr} E_{2^j}(f)_{p,μ}`.
- `BB^r_τ(L_{p,μ})` is the unit ball of `B^r_τ(L_{p,μ})`.
- Other definitions are equivalent (see [20, Proposition 5.7] cited in chunk).
- If `r > (d+2μ)/p` (chunk also prints a `q`-related condition garbled as `1 ≤ p,q ≤ ∞`), then the Besov space is compactly embedded into `C(B^d)`; for `1 ≤ p ≤ ∞`, `r > 0`, `0 < τ_1 ≤ τ_2 ≤ ∞`, `B^r_{τ_1}(L_{p,μ}) ⊂ B^r_{τ_2}(L_{p,μ}) ⊂ B^r_∞(L_{p,μ})`.
- Jackson inequality: for `f ∈ W^r_{p,μ}`, `1 ≤ p ≤ ∞`, `r > 0`, (2.4) `E_n(f)_{p,μ} ≲ n^{-r} ‖f‖_{W^r_{p,μ}}`; hence `W^r_{p,μ} ⊂ B^r_∞(L_{p,μ})`.
- For `f ∈ B^r_τ(L_{p,μ})`, `0 < τ ≤ ∞`, (2.5) `E_n(f)_{p,μ} ≤ 2^r n^{-r} ‖f‖_{B^r_τ(L_{p,μ})}`.

## Metric, separated sets, and Nikolskii inequality
**Covers:** metric ρ, maximal ε-separated sets, Lemma 2.2

- Metric `ρ` on `B^d` is introduced in the chunk with OCR-garbled display involving `(x,y) + √(1-|x|^2)√(1-|y|^2)` inside `arccos`; the exact full display is not legible in the chunk, so only its use is recorded.
- `B_ρ(x,r) := {y ∈ B^d | ρ(x,y) ≤ r}` for `r > 0`, `x ∈ B^d`, integer `n`.
- For `ε ∈ (0,1)`, finite `Λ ⊂ B^d` is maximal `ε`-separated if `B^d ⊂ ∪_{ω∈Λ} B_ρ(ω,ε)` and `min_{ω≠ω'} ρ(ω,ω') ≥ ε`.
- Such `Λ` exists and `#Λ ≍ ε^{-d}`, where `#A` is the number of elements ([28, Lemma 5.2] cited).
- Lemma 2.2 ([20, Proposition 2.4]): for `1 ≤ p,q ≤ ∞`, `μ ≥ 0`, any `P ∈ Π^d_n`, (2.6) `‖P‖_{q,μ} ≲ n^{(d+2μ)(1/p-1/q)_+} ‖P‖_{p,μ}`.

## Filtered hyperinterpolation and Theorem 3.1
**Covers:** Section 3 opening through Theorem 3.1 statement (equation (3.3))

Construction in the chunk:

- Approximate the inner-product integral in (2.2) of `V_{L,η}(f)(x)` by a positive quadrature rule of polynomial degree `3L`; following [30], the result is called "filtered hyperinterpolation".
- `Q_L(f) := Σ_{ω∈Λ_L} λ_ω f(ω)` is positive on `B^d` and exact for `Π^d_{3L}`: `Λ_L ⊂ B^d` finite with `#Λ_L ≍ L^d`, weights `λ_ω > 0`, and `∫_{B^d} P(x)w_μ(x)dx = Q_L(P) = Σ_{ω∈Λ_L} λ_ω P(ω)` for all `P ∈ Π^d_{3L}`.
- Existence: for a maximal `δ/L`-separated `Λ_L` with `δ ∈ (0,δ_0)`, [7, Theorem 11.6.5] gives weights `λ_ω ≍ ∫_{B_ρ(·,δ/L)} w_μ(x)dx` with `#Λ_L ≍ L^d`, exact for `Π^d_{3L}`.
- Discrete inner product on `C(B^d)`: `⟨f,g⟩_{Q_L} := Q_L(fg) = Σ_{ω∈Λ_L} λ_ω f(ω)g(ω)`.
- (3.1) `G_L(f)(x) := ⟨f, K_{L,η}(x,·)⟩_{Q_L} = Σ_{ω∈Λ_L} λ_ω f(ω) K_{L,η}(x,ω)`.
- (3.2) `‖G_L‖ = sup_{x∈B^d} Σ_{ω∈Λ_L} λ_ω |K_{L,η}(x,ω)| ≲ 1` (from [40] cited).

Theorem 3.1 as stated in the chunk:

> "Theorem 3.1. Let 1 ≤ p,q ≤ ∞, r > (d+2μ)/p, 0 < τ ≤ ∞, and G_L be given as in (3.1). Then for all f ∈ X^r_p, we have (3.3) ‖f-G_L(f)‖_{q,μ} ≲ L^{-r+(d+2μ)(1/p-1/q)_+} ‖f‖_{X^r_p}, where X^r_p denotes W^r_{p,μ} or B^r_τ(L_{p,μ})."

The chunk notes this theorem is important for the proof of upper estimates, and begins Remark 3.2 for the case `1 ≤ p = q ≤ ∞` but is cut off there.
