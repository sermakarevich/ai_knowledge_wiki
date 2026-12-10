[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Choose measurable, deterministically tie-broken maximizers
**In one sentence:** This chunk defines measurable deterministically tie-broken optimal selectors, derives the pointwise workflow margin Γ(X) and aliasing-regret floors for randomized Z-measurable routers (Eqs. 24–34), shows why class-average margins cannot substitute for conditional lower margins, and appends exact-match count ledgers (Tables 40–43).
## Key points
- Selectors are measurable, deterministically tie-broken maximizers: `wX⋆(x) ∈ arg max_w μ_w(x)` and `wZ⋆(z) ∈ arg max_w E[μ_w(X) | Z = z]`; conditioning on Z plus the tower property yields Eqs. 23–24 (Eq. 24 is labeled in the chunk).
- The pointwise workflow margin Γ(X) (Eq. 25) — full-optimal utility minus the best utility excluding the optimal action — is nonnegative and zero exactly at a tie.
- Every randomized router `f(w | Z)` loses at least Γ(X) on each nonoptimal action (Eq. 26), giving the regret floors in Eqs. 27–28; verbatim: "Thus aliasing incurs positive loss when it changes the optimal action on a positive-probability set with a positive margin."
- Corollary 1 (heterogeneity-robust overlap floor, Eqs. 30–32) lower-bounds regret by margin-weighted density overlap and then by `min{ω_i, ω_j}(1 − TV(Q^Γ_i, Q^Γ_j))` over eligible pairs; verbatim: "No constant-margin or independence assumption between Γ(X) and Z is required."
- Truncating the margin at level γ gives `V⋆_X − V⋆_Z ≥ sup_γ γ(ε^Bayes_Z − Pr(Γ(X) < γ))` (Eq. 33), because the error of `wZ⋆` is no smaller than the Bayes error for predicting `C⋆` from Z.
- Corollary 2 (pairwise aliasing floor, Eq. 34) assumes `Γ(X) ≥ γ_i > 0` a.s. conditional on `C⋆ = w_i` and gives `max_{i<j} (1 − TV(P_i, P_j)) min{π_i γ_i, π_j γ_j}`; for two equally likely labels with common margin γ this is `(γ/2)(1 − TV(P_1, P_2))`, via the binary-testing inequality `(1 − α_i) + (1 − α_j) ≤ 1 + TV(P_i, P_j)`.
- Remark 1 shows class means (0.15 in its two-class example with `g_1(0) = 0.4`, `g_1(1) = −0.1`, `g_2(0) = −0.1`, `g_2(1) = 0.4`) would wrongly imply a 0.075 floor, while the signal-contingent rule `f(0) = o_1, f(1) = o_2` has zero oracle regret and loss −0.05 versus the class-constant prescription — so a positive class mean cannot replace a conditional lower margin.
- Proposition 3 bounds the diagnostic-class loss `L_D(f)` (Eq. 38, comparison against class-constant prescriptions `o_1, o_2`, which can be negative) by `[1 − TV(P_{Sig|D_1}, P_{Sig|D_2})] min{π_1 γ_1, π_2 γ_2} − Σ_i π_i(γ_i + M_i)ε_i` (Eq. 39), where `M_i = 1 + λ` is admissible since `U ∈ [−λ, 1]`.
---
## Tie-broken maximizers, margin, and aliasing regret
**Covers:** Eqs. 24–28 and accompanying proof (p. 52)

The chunk instructs: "Choose measurable, deterministically tie-broken maximizers `wX⋆(x) ∈ arg max_w μ_w(x)` and `wZ⋆(z) ∈ arg max_w E[μ_w(X) | Z = z]`." (Symbols here are reconstructed from fragmented OCR tokens; subscript/superscript placement is unreliable in the extraction.)

It then defines:

- Eq. 24 (labeled `(24)` in the chunk; exact left-hand side fragmented in extraction).
- "The pointwise workflow margin" Γ(X) (Eq. 25): full-optimal utility minus the maximum utility over actions excluding the optimum (Eq. 26 context).
- Verbatim property: "is nonnegative and zero at a tie."
- "Every randomized router satisfies" the per-action loss identity (Eq. 26), with `V(f; Z)` notation fragmented in extraction.
- Regret identities/floors (Eqs. 27–28): Eq. 28 lower-bounds `VX⋆ − VZ⋆` by `E[Γ(X) 1{wX⋆(X) = ...}]`-type routing-error terms (indicator subscripts fragmented in extraction).

Verbatim conclusion:

> "Thus aliasing incurs positive loss when it changes the optimal action on a positive-probability set with a positive margin."

Verbatim proof sketch:

> "Conditioning on Z makes V(f; Z) a convex combination of the conditional utilities; its maximum is attained by wZ⋆. Conditional Jensen applied to the maximum gives Eq. 23. The tower property gives Eq. 24. Averaging action-specific losses gives Eq. 26; every nonoptimal action loses at least Γ(X). Substituting wZ⋆ yields Eq. 28."

## Heterogeneity-robust overlap floor (Corollary 1)
**Covers:** Eq. 29–32 and proof (p. 52)

Setup as stated in the chunk:

- "These statements allow arbitrary effect heterogeneity within deficiency classes."
- Let `C⋆ = wX⋆(X)` and define `Λ_i(B) = E[Γ(X) 1_{C⋆ = w_i, Z ∈ B}], B ⊆ Z` (Eq. 29).
- Write `ν = Σ_i Λ_i`, `ℓ_i = dΛ_i/dν`, and `ω_i = Λ_i(Z) = E[Γ(X) 1_{C⋆ = w_i}]`.
- "For `ω_i > 0`, `Q^Γ_i = Λ_i/ω_i` is the normalized margin-weighted law of Z in class `w_i`."

Corollary statement (reconstructed headings; density-level formulas fragmented in extraction):

- **Corollary 1** (Heterogeneity-robust overlap floor): "Every randomized Z-measurable router satisfies" the chain Eqs. 30–32, ending in a maximum over eligible pairs (`ω_i ω_j > 0`) of `min{ω_i, ω_j}(1 − TV(Q^Γ_i, Q^Γ_j))`.
- Verbatim: "The last maximum is zero if no eligible pair exists."
- Verbatim: "No constant-margin or independence assumption between Γ(X) and Z is required."

Verbatim proof sketch (formulas fragmented in extraction):

> "Set η_i(z) = f(w_i | z)."

The margin-weighted regret is an integral of `(Σ_i ℓ_i − Σ_i η_i ℓ_i)` against `ν`; since `η` lies in the probability simplex, `Σ_i η_i ℓ_i ≤ max_i ℓ_i`, while the gap is at least `min{ℓ_i, ℓ_j}` for every pair; "if `ω_i ≤ ω_j`, `min{ω_i dQ^Γ_i, ω_j dQ^Γ_j} ≥ ω_i min{dQ^Γ_i, dQ^Γ_j}`. Integration yields the last inequality; the other ordering is symmetric."

Margin-truncated Bayes-error floor (Eq. 33):

- "Define the Bayes error for predicting `C⋆` from Z as `ε^Bayes_Z = 1 − E[max_w Pr(C⋆ = w | Z)]`."
- With `[a]_+ = max{a, 0}`: `V⋆_X − V⋆_Z ≥ sup_γ γ[ε^Bayes_Z − Pr(Γ(X) < γ)]` (Eq. 33 as reconstructed; layout fragmented in extraction).
- Verbatim rationale: "Indeed, Eq. 28 is at least γ times the routing-error probability minus `γ Pr(Γ(X) < γ)`; the error of `wZ⋆` is no smaller than the Bayes error."

## Pairwise aliasing floor (Corollary 2)
**Covers:** Eq. 34 and proof (pp. 52–53)

Statement:

- **Corollary 2** (Pairwise aliasing floor): "For each optimal-workflow label with `π_i = Pr(C⋆ = w_i) > 0`, let `P_i = P_{Z|C⋆ = w_i}` and assume `Γ(X) ≥ γ_i > 0` almost surely conditional on `C⋆ = w_i`. Every randomized Z-measurable router satisfies" Eq. 34: regret `≥ max_{i<j} (1 − TV(P_i, P_j)) min{π_i γ_i, π_j γ_j}`.
- "For two equally likely labels with common lower margin γ, this is `V⋆_X − V(f; Z) ≥ (γ/2)(1 − TV(P_1, P_2))`."

Proof as stated:

- "Let `α_i = Pr_f(f(Z) = w_i | C⋆ = w_i)`."
- "The margin assumption gives" regret `≥` (summation fragmented in extraction; described as weighting correct-selection probabilities by `π_i γ_i`).
- "For any pair, `q_i(z) = f(w_i | z)` obeys `f(w_j | z) ≤ 1 − q_i(z)`, so `(1 − α_i) + (1 − α_j) ≤ E_{P_i}[q_i] + E_{P_j}[1 − q_i] ≤ 1 + TV(P_i, P_j)`."
- "Thus `α_i + α_j ≥ 1 − TV(P_i, P_j)`. Weighting by `min{π_i γ_i, π_j γ_j}` and maximizing over pairs proves the claim."

## Why class-average margins are insufficient (Remark 1)
**Covers:** Remark 1 (p. 53)

Verbatim setup and numbers:

> "Let Sig ∈ {0, 1} be uniform within two equally likely deficiency classes, giving identical signal laws and zero total variation."

with

- `g_1(0) = 0.4`, `g_1(1) = −0.1`, `g_2(0) = −0.1`, `g_2(1) = 0.4`,
- "where `g_1 = μ_{o_1} − μ_{o_2}` in `D_1` and `g_2 = μ_{o_2} − μ_{o_1}` in `D_2`."

Verbatim finding:

> "Both class means are 0.15; substituting them for lower margins would incorrectly give a floor of 0.075. Yet f(0) = o_1, f(1) = o_2 selects the better repair in both classes, with zero oracle regret and loss −0.05 relative to the class-constant prescription. A positive class mean therefore cannot replace the conditional lower margin."

## Diagnostic-class bound under limited reversals (Proposition 3)
**Covers:** Eqs. 35–39 and proof (pp. 53–54)

Statement:

- **Proposition 3** (Diagnostic-class bound under limited reversals): "Let `D ∈ {D_1, D_2}` have masses `π_1, π_2` and distinct prescriptions `o_1, o_2`."
- `g_1(u) = E[μ_{o_1}(X) − μ_{o_2}(X) | D_1, Sig = u]` (Eq. 35); `g_2(u) = E[μ_{o_2}(X) − μ_{o_1}(X) | D_2, Sig = u]` (Eq. 36).
- "Suppose measurable sets `G_i` satisfy `Pr(Sig ∉ G_i | D_i) ≤ ε_i`, `g_i(u) ≥ γ_i > 0` on `G_i`, `g_i(u) ≥ −M_i` everywhere" (Eq. 37).
- "For every randomized rule `f: Sig → {o_1, o_2}`, `L_D(f) := Σ_{i=1}^2 π_i E[μ_{o_i}(X) − μ_{f(Sig)}(X) | D_i]`" (Eq. 38) satisfies Eq. 39: `≥ [1 − TV(P_{Sig|D_1}, P_{Sig|D_2})] min{π_1 γ_1, π_2 γ_2} − Σ_{i=1}^2 π_i(γ_i + M_i)ε_i`.
- Verbatim: "Since `U ∈ [−λ, 1]`, one may take `M_i = 1 + λ`. Unlike oracle regret, `L_D(f)` compares with class-constant prescriptions and can be negative."

Proof as stated:

- "With `α_i = Pr_f(f(Sig) = o_i | D_i)`, binary choice gives" `L_D(f)` as `Σ_i π_i E[g_i(Sig) 1_{f(Sig) = o_i} | D_i]`-type form (indicator fragmented in extraction).
- "Splitting over `G_i` and its complement bounds each expectation below by `γ_i α_i − (γ_i + M_i)ε_i`. Apply the binary testing inequality `α_1 + α_2 ≥ 1 − TV(P_{Sig|D_1}, P_{Sig|D_2})`, as in Corollary 2, and weight by `min{π_1 γ_1, π_2 γ_2}`."

Verbatim scope note:

> "The class-average contrasts in Table 17 do not identify the conditional margins or reversal probabilities required by these bounds. Appendix C.2.2 evaluates empirical best-workflow prediction; its finite-rollout labels and readout accuracies are empirical diagnostics rather than estimates of oracle regret bounds."

## Exact-match counts (Appendix E)
**Covers:** Appendix E, Tables 40–43 (p. 54)

Table 40: Primary-run general-domain EM counts. Each benchmark has 1,000 questions; k is the number of exact matches. Macro EM is the unweighted mean over the five benchmarks.

| Method | NQ k | HotpotQA k | 2Wiki k | TriviaQA k | MuSiQue k | Macro EM |
|---|---|---|---|---|---|---|
| Direct Inference | 152 | 91 | 79 | 356 | 26 | 0.141 |
| Standard RAG | 272 | 150 | 166 | 481 | 67 | 0.227 |
| Bare protocol | 412 | 393 | 409 | 497 | 102 | 0.363 |
| IRCoT | 402 | 388 | 403 | 526 | 76 | 0.359 |
| Adaptive-RAG | 390 | 364 | 372 | 516 | 69 | 0.342 |
| CRAG | 420 | 398 | 412 | 537 | 90 | 0.371 |
| SeaKR | 416 | 389 | 400 | 523 | 83 | 0.362 |
| Search-R1 | 436 | 415 | 425 | 606 | 169 | 0.410 |
| DeepRAG-RLon | 434 | 434 | 485 | 628 | 186 | 0.433 |
| HiPRAG | 464 | 454 | 479 | 623 | 218 | 0.448 |
| CW-GRPO | 460 | 459 | 482 | 622 | 222 | 0.449 |
| REMEDY-RAG | 482 | 487 | 490 | 607 | 250 | 0.463 |
| REMEDY-RAG+RL | 499 | 522 | 502 | 641 | 266 | 0.486 |

Table 41: Additional seeded general-domain EM counts. Each benchmark has 1,000 questions; k is the number of exact matches. Macro EM is the unweighted mean over the five benchmarks.

| Method | Run | NQ k | HotpotQA k | 2Wiki k | TriviaQA k | MuSiQue k | Macro EM |
|---|---|---|---|---|---|---|---|
| SeaKR | 2 | 415 | 395 | 408 | 525 | 90 | 0.3666 |
| SeaKR | 3 | 411 | 387 | 399 | 524 | 71 | 0.3584 |
| HiPRAG | 2 | 460 | 455 | 474 | 618 | 215 | 0.4444 |
| HiPRAG | 3 | 472 | 462 | 485 | 620 | 214 | 0.4506 |
| CW-GRPO | 2 | 450 | 452 | 464 | 611 | 202 | 0.4358 |
| CW-GRPO | 3 | 466 | 459 | 487 | 622 | 223 | 0.4514 |
| REMEDY-RAG | 2 | 489 | 480 | 499 | 603 | 253 | 0.4648 |
| REMEDY-RAG | 3 | 488 | 488 | 491 | 605 | 243 | 0.4630 |
| REMEDY-RAG+RL | 2 | 495 | 509 | 488 | 631 | 255 | 0.4756 |
| REMEDY-RAG+RL | 3 | 491 | 516 | 496 | 636 | 256 | 0.4790 |

Table 42: Primary-run transfer EM counts. Sample sizes are 500 for OTT-QA and 342 for MedHop; k is the number of correct answers. Scores are rounded to three decimals.

| Method | OTT-QA k | OTT-QA EM | MedHop k | MedHop EM |
|---|---|---|---|---|
| Direct Inference | 65 | 0.130 | 40 | 0.117 |
| Standard RAG | 111 | 0.222 | 67 | 0.196 |
| Bare protocol | 116 | 0.232 | 70 | 0.205 |
| IRCoT | 123 | 0.246 | 72 | 0.211 |
| Adaptive-RAG | 126 | 0.252 | 71 | 0.208 |
| CRAG | 131 | 0.262 | 77 | 0.225 |
| SeaKR | 137 | 0.274 | 81 | 0.237 |
| Search-R1 | 153 | 0.306 | 90 | 0.263 |
| DeepRAG-RLon | 160 | 0.320 | 94 | 0.275 |
| HiPRAG | 167 | 0.334 | 97 | 0.284 |
| CW-GRPO | 169 | 0.338 | 98 | 0.287 |
| REMEDY-RAG | 188 | 0.376 | 107 | 0.313 |
| REMEDY-RAG+RL | 196 | 0.392 | 112 | 0.327 |

Table 43: Complete bare-protocol per-benchmark score ledger. F1 uses the benchmark's token-level scoring rule, while EM and its integer count are reproduced from the primary-run ledgers above.

| Benchmark | F1 | EM count | EM |
|---|---|---|---|
| NQ | 0.450 | 412/1000 | 0.412 |
| HotpotQA | 0.439 | 393/1000 | 0.393 |
| 2WikiMultiHopQA | 0.455 | 409/1000 | 0.409 |
| TriviaQA | 0.526 | 497/1000 | 0.497 |
| MuSiQue | 0.123 | 102/1000 | 0.102 |
| OTT-QA | 0.268 | 116/500 | 0.232 |
| MedHop | 0.233 | 70/342 | 0.205 |

Note on source quality: the mathematical symbols in this chunk's extraction are fragmented (e.g. bracket-tokenized subscripts and missing integral/summation glyphs), so equation strings above are reconstructed only where the chunk's labels, numbers, and surrounding prose make the reading unambiguous; no figure is referenced in this chunk, so none is embedded. The chunk ends with the heading "F LIMITATIONS".
