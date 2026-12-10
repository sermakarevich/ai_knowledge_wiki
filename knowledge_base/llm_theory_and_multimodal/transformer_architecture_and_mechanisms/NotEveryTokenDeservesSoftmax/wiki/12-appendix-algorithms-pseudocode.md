[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Require: Keys kⱼ, values vⱼ — appendix algorithms pseudocode
**In one sentence:** The chunk lists the log-space kernel pseudocode for packed exponential-attention prefill, chunkwise linear-branch prefill with a stable merge primitive, and per-token decode with KV-cache append plus branch merging.
## Key points
- Algorithm 2 computes exponential-branch prefill outputs `oᵢ,ₕᵉˣᵖ` and log-masses `log Zᵢ,ₕᵉˣᵖ` from queries `qᵢ,ₕ`, packed keys/values, router decisions `rⱼ`, and cumulative log-forget `L(j)`.
- Tiled attention skips future tiles (`min J ≤ maxᵢ nᵢ`), masks only boundary tiles (`Aᵢₙ ← −∞` where `n > nᵢ`), skips rows with `m̃ᵢ = −∞`, and accumulates in FP32 with `p` cast to dtype(V).
- Appendix C.5 defines the linear-branch prefill as Algorithms 4–6, with batch/head indices suppressed, per-KV-group summaries/states, per-query-head scores/outputs, and reset-safe decay `Δ(j_c → i)` that is `−∞` across resets.
- Algorithm 3 (`Merge`) is the shared stable primitive returning a convex combination plus `m + log Z`, never forming `xᵢ − xⱼ`, and returning `(0, −∞)` for empty contributions.
- Algorithm 4 masks keys not gates (`log φ̃(kᵢ) ← log φ(kᵢ)` if `rᵢ = 0`, else `−∞`), uses compensated prefix sums `Λc,ᵢ` and reset counts `Ec,ᵢ` per chunk including its starting boundary, and notes Triton kernels never materialize local scores.
- Algorithm 7 decodes the linear branch by inserting only `rₜ = 0` entries (`b_d ← log φ(kₜ)_d` if `rₜ = 0`, else `−∞`), updating state in place via `Merge`, and scaling the readout by `s_linear = 1/√dₖ`.
- Algorithm 8 advances cumulative log-forget every token (`L ← L + gₜ`), appends `(kₜ, vₜ, t, L)` to cache R once per KV group when `rₜ = 1`, scans retained keys with online softmax, and merges both branches via the same `Merge` (Equation 12); the KV cache uses plain FP32 sums with no reset epochs or compensated summation.
---
## Packed attention prefill
**Covers:** Appendix Algorithm 1 output → Algorithm 2 (packed attention prefill with forgetting)

> **Require:** Keys _kⱼ_, values _vⱼ_, router decisions _rⱼ_, cumulative log-forget _L(j)_, _j = 1, …, T_
> **Ensure:** Packed _K[pack], V[pack]_; metadata _pₙ, c(t), N, Lₙ[pack]_

- `c(t)` is a prefix scan giving causal frontiers and padding mask; `N ← c(T)`.
- For all `j` with `rⱼ = 1` in parallel: `n ← c(j)` and `(Kₙ, Vₙ, pₙ, Lₙ) ← (kⱼ, vⱼ, j, L(j))`, preserving original order.

> **Require:** Queries _qᵢ,ₕ_ at positions _tᵢ = t₀ + i − 1_ (1/√dₖ absorbed) and their log-forget _L(tᵢ)_; output of Algorithm 1 for the KV group of _h_
> **Ensure:** Exponential-branch outputs _oᵢ,ₕᵉˣᵖ_ and log-masses _log Zᵢ,ₕᵉˣᵖ_

- For all query heads `h` and query tiles `I` in parallel: `nᵢ ← c(tᵢ)` for `i ∈ I` (0 for padded rows); `mᵢ ← −∞`; `Zᵢ ← 0`; `Uᵢ ← 0`.
- For key tiles `J ⊆ {1, …, N}` with `min J ≤ maxᵢ nᵢ`, in order (skip future tiles):
  - `Aᵢₙ ← qᵢ,ₕ⊤Kₙ + L(tᵢ) − Lₙ` for `i ∈ I, n ∈ J`.
  - If `max J > minᵢ nᵢ` then `Aᵢₙ ← −∞` where `n > nᵢ` — mask boundary tiles only.
  - `m̃ᵢ ← maxₙ Aᵢₙ`; `pᵢₙ ← exp(Aᵢₙ − m̃ᵢ)` — rows with `m̃ᵢ = −∞` are skipped.
  - Online-softmax rescale with `mᵢ′ ← max(mᵢ, m̃ᵢ)`, `αᵢ ← exp(mᵢ − mᵢ′)`, `βᵢ ← exp(m̃ᵢ − mᵢ′)`; `Uᵢ ← αᵢUᵢ + βᵢΣₙ pᵢₙVₙ[pack]` (`p` cast to dtype(V); FP32 accumulation); `Zᵢ ← αᵢZᵢ + βᵢΣₙ pᵢₙ`; `mᵢ ← mᵢ′`.
- `(oᵢ,ₕᵉˣᵖ, log Zᵢ,ₕᵉˣᵖ) ← (Uᵢ/Zᵢ, mᵢ + log Zᵢ)`, or `(0, −∞)` if `Zᵢ = 0`.

## Log-space linear prefill (C.5)
**Covers:** Appendix C.5, Algorithms 3–6

- Scope note (verbatim in substance): "Algorithms 4 to 6 give the linear branch's forward pass. Batch and head indices are suppressed: summaries and states are per KV group, and scores and outputs are per query head."
- Router rule: "The router decision _rᵢ_ = 1 marks a retained entry, whose key is masked out of the linear branch."
- Chunk state: "Prefixes Λc,ᵢ and reset counts Ec,ᵢ are stored separately for each chunk, including its starting boundary. For positions _j ≤ i_ in chunk _c_ (including that boundary), write Δ(j_c → i) for the reset-safe analogue of Δj→i (Section 4)."
- Defenses/implementation: "Reset handling is defensive: the gate parameterization always gives _fₜ ∈ (0, 1). Local scores are shown for clarity; the Triton kernels never materialize them. All three stages combine normalized values and log-masses with the stable merge of Algorithm 3, which also serves decode (Appendix C.6)."

### Algorithm 3 — Stable merge of normalized values and log-masses
- `function Merge({(xⱼ, aⱼ)}ⱼ)` — values `xⱼ` with log-masses `aⱼ`.
- If `aⱼ = −∞` for all `j` return `(0, −∞)` — empty contribution.
- `m ← maxⱼ aⱼ`; `wⱼ ← exp(aⱼ − m)`; `Z ← Σⱼ wⱼ`; return convex combination plus `m + log Z` — "never forms _xᵢ − xⱼ_".
- `LSEⱼ aⱼ` denotes the second output, `m + log Z` (or `−∞`).

### Algorithm 4 — Local scores and chunk summaries
> **Require:** Log-features log _φ(qᵢ)_, log _φ(kᵢ)_; values _vᵢ_; router decisions _rᵢ_; log-gates _gᵢ_; chunks C_c = {_u + 1, …, v_}
> **Ensure:** Local log-scores _Aₜⱼ_; decay Δ; local states (_V̄c, log z_c[loc]_)

- `log φ̃(kᵢ) ← log φ(kᵢ)` if `rᵢ = 0`, else `−∞` — "Mask keys, not gates".
- For all chunks `c` in parallel: `Ec,ᵢ ← #{j ∈ (u,i] : gⱼ = −∞}`; `Λc,ᵢ ← Σ_{j ∈ (u,i], gⱼ > −∞} gⱼ` (compensated prefix sum).
- `Δ(s_c → t) ← Λc,t − Λc,s` if `s ≤ t` and `Ec,s = Ec,t`, else `−∞`.
- `Aₜⱼ ← LSE_d [log φ(qₜ)_d + log φ̃(kⱼ)_d] + Δ(j_c → t)` for `t, j ∈ Cc`.
- `(V̄c,d, log z_c,d[loc]) ← Merge({(vⱼ, log φ̃(kⱼ)_d + Δ(j → v))}ⱼ∈Cc)` for each feature `d`.

### Algorithm 5 — Cross-chunk state scan
> **Require:** Local states and Δ from Algorithm 4; chunks C_c = {_u + 1, …, v_}; initial state (_V̄₀[acc]_, log _z₀[acc]_), or (0, −∞) if empty
> **Ensure:** Incoming boundary state of every chunk; final state (_V̄_N[acc]_, log _z_N[acc]_)

- For all features `d` in parallel; for `c = 1, …, N` sequential across chunks: save incoming state of chunk `c`, then `(V̄c,d[acc], log z_c,d[acc]) ← Merge((V̄_{c−1,d}[acc], log z_{c−1,d}[acc] + Δ(u_c → v)), (V̄c,d, log z_c,d[loc]))`.

### Algorithm 6 — Fused query readout
> **Require:** Local log-scores _Aₜⱼ_ and Δ; chunks C_c; incoming boundary states; query log-features; values _vⱼ_; _s_linear_ = 1/√dₖ
> **Ensure:** Linear-branch outputs _oₜ[lin]_ and log-masses log _Zₜ[lin]_

- For all chunks `c` and queries `t ∈ Cc` in parallel: `ηₜ,d ← log φ(qₜ)_d + log z_{c−1,d}[acc] + Δ(u_c → t)` for each feature `d` (boundary state).
- `(oₜ[lin], log Zₜ[lin]) ← Merge({(V̄_{c−1,d}[acc], ηₜ,d)}_d ∪ {(vⱼ, Aₜⱼ)}_j∈Cc)` — one shared scale.
- `log Zₜ[lin] ← log Zₜ[lin] + log s_linear`.

## Log-space decode (C.6)
**Covers:** Appendix C.6, Algorithms 7–8 and branch merge (Equation 12)

- Setup (verbatim in substance): "an entry with _rₜ_ = 0 updates the recurrent state, an entry with _rₜ_ = 1 is appended to the KV cache, and every query reads both memories."
- "For the linear branch, decode replaces the local-summary and cross-chunk stages of Appendix C.5 with one state update per token, which every query head in the KV group reads immediately."
- State per feature `d`: normalized value mean `V̄ₜ,d` and scalar log-mass `log zₜ,d`; Algorithm 3 is used for the state update, the Algorithm 7 readout, and the final two-branch merge.

### Algorithm 7 — Log-space linear decode: fused state update and readout
> **Require:** State (_V̄_d_, log _z_d_), or (0, −∞) if empty; log _φ(qₜ,ₕ)_, log _φ(kₜ)_, _vₜ_; _rₜ_; _gₜ_ = log _fₜ_; _s_linear_ = 1/√dₖ
> **Ensure:** Updated state; outputs _oₜ,ₕ[lin]_ and log-masses log _Zₜ,ₕ[lin]_

- For all features `d` in parallel: `b_d ← log φ(kₜ)_d` if `rₜ = 0`, else `−∞` — "Insert only entries routed to the linear kernel".
- `(V̄_d, log z_d) ← Merge((V̄_d, log z_d + gₜ), (vₜ, b_d))` in place; skip the store of `V̄_d` if unchanged.
- For all query heads `h` of the KV group in parallel: `(oₜ,ₕ[lin], log Zₜ,ₕ[lin]) ← Merge({(V̄_d, log φ(qₜ,ₕ)_d + log z_d)}_d)`; then `log Zₜ,ₕ[lin] ← log Zₜ,ₕ[lin] + log s_linear`.

### Algorithm 8 — Decode: KV-cache append and exponential-branch attention
> **Require:** Queries _qₜ,ₕ_ (1/√dₖ absorbed); _kₜ_, _vₜ_; _rₜ_; _gₜ_ = log _fₜ_; KV cache R of (_kⱼ, vⱼ, pⱼ, L(pⱼ)_); _L_ = _L(t − 1)_
> **Ensure:** Updated R and _L_ = _L(t)_; outputs _oₜ,ₕᵉˣᵖ_ and log-masses log _Zₜ,ₕᵉˣᵖ_

- `L ← L + gₜ` — every token, regardless of routing.
- If `rₜ = 1` then append `(kₜ, vₜ, t, L)` to R — once per KV group; appending before the scan gives the current entry zero log-decay.
- For all query heads `h` of the KV group in parallel: `(oₜ,ₕᵉˣᵖ, log Zₜ,ₕᵉˣᵖ) ← Merge({(vⱼ, qₜ,ₕ⊤kⱼ + L − L(pⱼ))}ⱼ∈R)` — online softmax over cache blocks.
- Each retained entry stores key, value, original position `pⱼ`, and cumulative log-forget `L(pⱼ)`; empty cache initializes `R = ∅`, `L = 0`; the cumulative log-forget advances by plain FP32 sum with no reset epochs or compensated summation in the KV cache; both branches use the same finite log-gate `gₜ = log fₜ`.

### Merging the branches
- Final output uses the same merge, implementing Equation 12: `(oₜ,ₕ, −) ← Merge((oₜ,ₕ[lin], log Zₜ,ₕ[lin]), (oₜ,ₕᵉˣᵖ, log Zₜ,ₕ[exp]))`.
- Note: the extracted chunk text is partially fragmented/garbled (repeated lines, stray symbols), so formulas above follow the readable Require/Ensure and step lines only; no claims beyond the chunk are added.
