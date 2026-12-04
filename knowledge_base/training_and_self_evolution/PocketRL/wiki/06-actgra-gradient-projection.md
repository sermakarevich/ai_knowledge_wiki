[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# ActGRA Gradient Projection Math
**In one sentence:** ActGRA fits a small basis Q to layer activations with QR on sketched activations, keeps most of the gradient's squared norm, and stays the same no matter which rotation of Q is used.
## Key points
- The missed gradient energy is bounded by the missed activation energy: ρ(Q) ≥ 1 − (∥Γ∥²op ∥X − XQQ⊤∥²F / ∥G∥²F) (Eq. 8).
- If rank(X) ≤ r, the sketch recovers the full range almost surely, so ∥X − XP∥²F = 0 and ρ(Q) = 1 almost surely.
- For rank(A) > r > q, expected fit error is bounded by ((r−1)/(r−q−1)) × Σ_{j>q} σⱼ(X)², using Halko et al. Theorem 9.1.
- Under isotropic output gradients E[ΓΓ⊤ | X,Q] = σ²I_N, expected retained gradient fraction equals retained activation fraction: E[∥G∥²F ρ(Q)|X,Q] / E[∥G∥²F|X,Q] = ∥XQ∥²F / ∥X∥²F (Prop. 3).
- Changing basis Q → QO with orthogonal O leaves the weight update unchanged: UO(QO)⊤ = UQ⊤, including the refit step M ← MQ⊤Q_new.
- ActGRA refits Q = QR(Z⊤) with Z = (1/√N)ΩX_fit every T = 8 updates, uses rank r = 128, β₁ = 0.9, β₂ = 0.95, ϵ = 10⁻⁸, lr 10⁻⁶ constant.
- 1.5B runs use an 8-bit rounding remainder (factor 254, clip to [−127,127]) instead of 4-bit; eval is 1,547 math questions (MATH-500, AIME 2024/2025, AMC 2023, Minerva Math, OlympiadBench) with 1 greedy + 8 sampled responses per question.

---
## Deterministic lower bound (Eq. 8)
**Covers:** derivation of Eq. (8) from G(Iₖ − P)

Writing G(Iₖ − P) = Γ⊤X(Iₖ − P) and using ∥AB∥_F ≤ ∥A∥_op ∥B∥_F:

> ∥G(Iₖ − P)∥²F ≤ ∥Γ⊤∥²op ∥X(Iₖ − P)∥²F = ∥Γ∥²op ∥X − XQQ⊤∥²F

Substituting into ∥GQ∥²F = ∥G∥²F − ∥G(Iₖ − P)∥²F and dividing by ∥G∥²F:

> ρ(Q) ≥ 1 − (∥Γ∥²op ∥X − XQQ⊤∥²F / ∥G∥²F)  (8)

## Exact recovery when rank ≤ r
**Covers:** A = X⊤, Y = (1/N)Z⊤ = AΩ⊤, Gaussian Ω

- Set A = X⊤ ∈ R^{k×N}, Y = (1/N)Z⊤ = AΩ⊤ with Ω ∈ R^{r×N} of independent N(0,1) entries.
- P = QQ⊤ always projects onto a subspace containing range(Y).
- If s = rank(A) ≤ r, then V_s⊤Ω⊤ ∈ R^{s×r} has full row rank s almost surely, so range(Y) = range(A) almost surely.
- Result: (Iₖ − P)A = 0, ∥X − XP∥²F = 0, hence ρ(Q) = 1 almost surely.

## Expectation bound (Halko et al. Theorem 9.1)
**Covers:** SVD split at q, Ω₁/Ω₂, inverse-Wishart moment

Assume rank(A) > r > q. With A = UΣV⊤, split V⊤Ω⊤ at row q into Ω₁ ∈ R^{q×r} and Ω₂ ∈ R^{(N−q)×r} (independent Gaussians, Ω₁ full row rank a.s.):

> ∥X − XP∥²F = ∥(Iₖ − P)A∥²F ≤ ∥Σ₂∥²F + ∥Σ₂Ω₂Ω₁†∥²F

where Σ₂ is the trailing singular-value block after the first q values. Conditioning on Ω₁:

> E[∥Σ₂Ω₂Ω₁†∥²F | Ω₁] = ∥Σ₂∥²F ∥Ω₁†∥²F

With ∥Ω₁†∥²F = tr((Ω₁Ω₁⊤)⁻¹), Ω₁Ω₁⊤ ∼ W_q(I_q, r), and E[∥Ω₁†∥²F] = q/(r−q−1), plus 1 + q/(r−q−1) = (r−1)/(r−q−1):

> E_Ω∥X − XP∥²F ≤ ((r−1)/(r−q−1)) Σ_{j>q} σⱼ(X)²

Taking expectation over Ω in Eq. (8) gives the claimed inequality.

## Proposition 3 — gradient retention under isotropic output gradients
**Covers:** Section A.2, E[ΓΓ⊤ | X,Q] = σ²I_N

> Suppose X ≠ 0 and E[ΓΓ⊤ | X,Q] = σ²I_N with σ² > 0. Then E[∥G∥²F ρ(Q) | X,Q] / E[∥G∥²F | X,Q] = ∥XQ∥²F / ∥X∥²F.

Plain meaning from the chunk:

> "if Q captures 80% of their squared norm, it retains 80% of the expected squared gradient norm."

Proof sketch in chunk: E[∥GQ∥²F|X,Q] = E[∥Γ⊤XQ∥²F|X,Q] = σ²∥XQ∥²F, and E[∥G∥²F|X,Q] = σ²∥X∥²F; dividing gives the ratio.

## Invariance to change of basis
**Covers:** Section A.3, Q → QO

- For orthogonal O ∈ R^{r×r}, Q → QO sends S → SO, M → MO.
- Row norms of S and row-wise second moments vᵢ are unchanged, so U → UO and update UO(QO)⊤ = UQ⊤ is invariant.
- After refit: MO_old(Q_old O_old)⊤(Q_new O_new) = (MQ⊤_old Q_new)O_new, so the same fitted subspaces give the same update.

## Pseudocode (Algorithm 1)
**Covers:** ActGRA update for linear layer W ∈ R^{d×k}

| Step | Action |
|---|---|
| Init | BF16 W, M ← 0 ∈ R^{d×r}, v ← 0 ∈ R^d, 4-bit remainders n ← 0 |
| Every T steps | Z ← (1/√N)ΩX_fit; Q_new ← QR(Z⊤) [Eq. (3)]; M ← MQ⊤Q_new; Q ← Q_new [Eq. (6)] |
| Project | S ← Σ_t g_t(Q⊤x_t)⊤ [Eq. (2)] |
| Moments | Update M and v from S [Eq. (4)] |
| Update | Û_i ← M̂_i/(√v̂_i + ϵ); ΔW ← −η_c UQ⊤ [Eq. (5)] |
| Weights | Update BF16 W and 4-bit remainders n with ΔW [Eq. (7)] |

## Training setup (Table 4)
**Covers:** Appendix C.1, main-run settings

| Setting | Value |
|---|---|
| RL objective | Dr. GRPO |
| Updates (1.5B / 7B / 27B) | 700 / 500 / 100 |
| Training seeds | 42, 7, 101 |
| Prompts per rollout / responses per prompt | 16 / 8 |
| Learning rate | 10⁻⁶, constant |
| Gradient-norm clipping | Enabled |
| Context window / max response length | 4,096 / 3,000 tokens |
| Sampling temperature / top-p | 1 / 1 |
| ActGRA and LoGRA projection rank | 128 |
| ActGRA target matrices | Attention and MLP weights |
| ActGRA basis refit | Every 8 updates on sampled batch activations |
| ActGRA optimizer | β₁ = 0.9, β₂ = 0.95, ϵ = 10⁻⁸ |
| ActGRA perturbation to Z before QR | Random signs scaled by 10⁻³ times the mean row norm |
| LoGRA optimizer and controller | RowAdam and predicted-KL control |
| Dense optimizer | Adam with FP32 master weights |

One-byte remainder at 1.5B (Eq. 9): replace factor 16 with 254, clip n_{t+1} to [−127, 127]:

> u_t = w_t + (n_t/254) h(w_t) + Δw_t, w_{t+1} = roundBF16(u_t), n_{t+1} = clip sround(254(u_t − w_{t+1})/h(w_{t+1}))

## Evaluation and cost notes
**Covers:** Appendix C.2–C.3

- Eval every 50 updates on six Thinker's-suite sets: MATH-500, AIME 2024, AIME 2025, AMC 2023, Minerva Math, OlympiadBench — 1,547 questions total.
- Per question: one greedy + eight sampled responses (temperature 1, top-p 1), Qwen-Math prompt at 1.5B/7B, native chat template at 27B, 3,000-token cap, 4,096 context; graded with Dr. GRPO boxed-answer grader; six-set mean is unweighted average.
- Costs in USD; rental rates are equal-weighted means of Vast.ai, RunPod Community, AutoDL, Lambda (Vast.ai as median of verified offers); quotes from 25 Nov 2026; AutoDL converted at 6.6645 CNY/USD (24 Nov); container-only and monthly offers excluded.
- Codebase cost test: smallest number of H100s or RTX 5090s (up to eight each) that completes an RL update with 16 prompts × 8 responses; skip one warm-up, mean of next ten, scaled to 100 updates.
