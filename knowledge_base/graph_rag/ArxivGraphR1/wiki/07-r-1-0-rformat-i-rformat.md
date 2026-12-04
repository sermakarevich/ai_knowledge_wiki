[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reward R(τ) with Format Gate and GRPO Objective (Eq. 11 / Eq. 13)
**In one sentence:** The trajectory reward is `R(τ) = −1.0 + Rformat(τ) + I{Rformat(τ) = 1.0}·Ranswer(a_ans)` so answer correctness is only rewarded when the format is structurally valid, and trajectories are optimized with a GRPO-style clipped objective with group-normalized advantage and KL penalty, stated as the mechanism behind Proposition 3.
## Key points
- Outcome reward is `R(τ) = −1.0 + Rformat(τ) + I{Rformat(τ) = 1.0}·Ranswer(a_ans)` with `a_ans^T ∈ τ`, so the answer term contributes only when `Rformat(τ) = 1.0`.
- The base offset is `−1.0` added to the format reward plus the gated answer reward.
- Optimization uses Eq. (13): mean over `N` trajectories and `|τ_i|` steps of `min(ρ_θ(a_t)Â(τ_i), clip(ρ_θ(a_t), 1±ϵ)Â(τ_i))` minus `β D_KL(π_θ ∥ π_ref)`.
- Importance ratio is `ρ_θ(a_t) = π_θ(a_t^(i) | s_{t−1}; G_H) / π_{θ_old}(a_t^(i) | s_{t−1}; G_H)`.
- Advantage is group-normalized: `Â(τ_i) = (R(τ_i) − mean{R(τ_j)}) / Fnorm{R(τ_j)}` over the `N` sampled trajectories.
- Proposition 3 states: “End-to-end RL bridges the gap between graph-based knowledge and language,” with quantitative evidence in Sec. 5.6 and qualitative proofs in Appendix B.3.
- The same chunk carries Table 2 main-results header and Sec. 5 / 5.1 experimental-setup text (six RAG datasets, baselines, EM/F1/R-S/G-E metrics, GPT-4o-mini construction and bge-large-en-v1.5 retrieval on 4×A100 80GB).
---
## Reward definition
**Covers:** chunk lines 1–18 (Eq. 11 region) + Proposition 3 statement

Verbatim reward form as extracted (line-broken in source):

> `R(τ) = −1.0+Rformat(τ)+I{Rformat(τ) = 1.0}·Ranswer(aans`

> `where aans T ∈ τ, ensuring that answer correctness is only rewarded when the format is structurally valid.`

Interpretation strictly from chunk text:
- Start from `−1.0`.
- Add `Rformat(τ)`.
- Add `Ranswer` only if `Rformat(τ) = 1.0` via the indicator `I{Rformat(τ) = 1.0}`.

## GRPO-style optimization objective (Eq. 13)
**Covers:** chunk lines 6–30

Reconstructed objective from chunk fragments:

> `(1/N) Σ_{i=1}^{N} (1/|τ_i|) Σ_{t=1}^{|τ_i|} min(ρ_θ(a_t^(i))Â(τ_i), clip(ρ_θ(a_t^(i)), 1±ϵ)Â(τ_i)) − β D_KL(π_θ ∥ π_ref)`

where:

| Symbol | Chunk definition |
|---|---|
| `ρ_θ(a_t)` | `π_θ(a_t^(i) \| s_{t−1}; G_H) / π_{θ_old}(a_t^(i) \| s_{t−1}; G_H)` |
| `Â(τ_i)` | `(R(τ_i) − mean{R(τ_j)}_{j=1}^{N}) / Fnorm{R(τ_j)}_{j=1}^{N}` |
| `ϵ` | Clip radius in `clip(ρ_θ, 1±ϵ)` |
| `β D_KL` | `β D_KL(π_θ ∥ π_ref)` penalty term |

## Proposition 3
**Covers:** chunk lines 22–31

Verbatim:

> `Proposition 3. End-to-end RL bridges the gap between graph-based knowledge and language.`

> `Proof. We provide quantitative experimental results in Sec- tion 5.6 and qualitative proofs in Appendix B.3.`

## Co-occurring context in this chunk extraction (Table 2 + Sec. 5 / 5.1)
**Covers:** chunk lines 33–97

The extraction also contains:
- `Table 2. Main results with best in bold.` header with columns `2Wiki / HotpotQA / Musique / NQ / PopQA / TriviaQA / Avg.` and metrics `F1, G-E, EM, R-S` (full numeric rows are in-chunk lines 43–73 but belong to chunk 09’s RQ1 scope; not summarized here).
- `5. Experiments` RQs RQ1–RQ5 and `5.1 Experimental Setup`: six datasets (2WikiMultiHopQA, HotpotQA, Musique, NQ, PopQA, TriviaQA); baselines NaiveGeneration, StandardRAG, SFT, R1, Search-R1, R1-Searcher plus GraphRAG/LightRAG/PathRAG/HippoRAG2/HyperGraphRAG on GPT-4o-mini; metrics EM/F1/R-S/G-E; construction with GPT-4o-mini, retrieval with bge-large-en-v1.5, 4× NVIDIA A100 80GB.

**Covers:** Reward Eq. (R(τ) = −1.0 + Rformat + gated Ranswer), GRPO Eq. (13) with advantage/KL definitions, Proposition 3; extraction tail: Table 2 header + Sec. 5–5.1 setup text.
