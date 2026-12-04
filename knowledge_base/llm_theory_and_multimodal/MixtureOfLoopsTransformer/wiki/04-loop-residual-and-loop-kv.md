[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Loop Residual and Loop KV
**In one sentence:** MoLT defines two feedback interfaces — loop residual (MoLT-R) which passes the prior loop's output as the next loop's initial state plus retained local KV, and loop KV (MoLT-KV) which restarts each loop from embeddings and reads only strict-prefix memory KV — both read through one joint sequence-depth MoLA attention distribution.
## Key points
- Each loop initializes a residual stream, applies L blocks of MoLA and feed-forward, and produces output for prediction and feedback; loops indexed r ≥ 1, layers ℓ ∈ {0, ..., L − 1}, with distinct parameters within a loop shared across loops.
- MoLAℓ(X, S, D) projects its query from layer input X and jointly reads KV supplied by sequence sources S and depth sources D, with key normalization and RoPE already applied and ⊔ concatenating KV pairs.
- In MoLT-R loop residual (Eq. 1), initial state is e(xt) in loop 1 and z^{r-1}_t thereafter, sequence sources SX are current-layer inputs X^{r,ℓ}_j at j ≤ t, and depth sources Dcur^{<ℓ} ⊔ Dprev combine current-loop earlier-layer local KV (0 ≤ k < ℓ) with preceding-loop all-layer local KV (0 ≤ k < L).
- In MoLT-R, own KV projected from X^{r,ℓ}_t are already included in SX and not added to Dcur^{<ℓ}, and Dprev = ∅ for r = 1 because no preceding-loop local KV exist.
- In MoLT-KV loop KV (Eq. 2), each loop restarts with X^{r,0}_t = e(xt), sequence sources Smem are preceding-loop normalized outputs z^{r-1}_j at j < t via memory KV projections, and depth sources Dcur include current-loop local KV from X^{r}_{t,k} with 0 ≤ k ≤ ℓ including own KV at k = ℓ.
- Loop KV embedding restart plus strict-prefix (j < t) mask together remove same-position cross-loop dependence while retaining contextual feedback; first loop uses current-loop sequence KV at j < t in place of Smem.
- Both forms use one joint attention distribution (Eq. 5) over S^{r,ℓ}_t ⊔ D^{r,ℓ}_t with score s(q,k) = h^{−1/2} q⊤k, no separate learned gate over loops, plus per-head affine RMS QK normalization and RoPE; stored depth keys retain writer normalization/rotation and are reused without further normalization.
---
## Feedback interface setup
**Covers:** Section 3.1, opening (p. 6)

> "A feedback interface determines what a loop retains and how the next loop receives it."

| Symbol | Meaning in chunk |
|---|---|
| r ≥ 1 | loop index |
| ℓ ∈ {0, ..., L − 1} | layer index |
| X^{r,ℓ} | residual stream entering layer ℓ |
| z^r | normalized loop output |
| MoLAℓ(X, S, D) | layer input X, sequence KV sources S, depth KV sources D; query from X, jointly reads KV from S and D |
| FFN | feed-forward sublayer |
| Norm | affine RMSNorm |
| ⊔ | concatenates KV pairs |

Layers have distinct parameters within a loop and share those parameters across loops. Layer updates and projections omit standard block normalization for clarity.

## Loop residual (MoLT-R)
**Covers:** Section 3.1, Loop residual + Eq. (1)

> "Passing a loop's final state into the next loop provides a direct way to carry its computation forward."

> "MoLT-R follows this residual feedback path and also retains local KV to make intermediate representations directly readable."

- Sequence KV sources SX: current layer inputs X^{r,ℓ}_j at j ≤ t, via local KV projections; subscript X identifies supplying representation.
- Depth KV sources: Dcur^{<ℓ} and Dprev. Dcur^{<ℓ} contains current-loop local KV from earlier-layer inputs X^{r}_{t,k} with 0 ≤ k < ℓ; Dprev contains preceding-loop local KV from all layers X^{r-1}_{t,k} with 0 ≤ k < L.
- Own KV (from X^{r}_{t,ℓ}) already included in SX, not added to Dcur^{<ℓ}.
- Initial state X^{r,0}_t = e(xt) for r = 1, z^{r-1}_t for r > 1; e(xt) is token embedding, Xb^{r,ℓ} is residual stream after attention update.
- Eq. (1) form: b^{r,ℓ}_t = X^{r,ℓ}_t + MoLAℓ(X^{r,ℓ}_t, SX, Dcur^{<ℓ} ⊔ Dprev); X^{r,ℓ+1}_t = Xb^{r,ℓ}_t + FFNℓ(Xb^{r,ℓ}_t); z^r = Norm(X^{r,L}).
- For r = 1, Dprev = ∅. Residual carries preceding loop output while attention selectively reads current- and preceding-loop local KV.

## Loop KV (MoLT-KV)
**Covers:** Section 3.1, Loop KV + Eq. (2)

> "MoLT-KV reuses earlier computation as memory while allowing each loop to start afresh from embeddings."

> "Embedding restart removes the preceding residual state at t, and the strict-prefix mask excludes that position from memory reads."

- Each completed loop supplies memory representation for the next; sequence sources Smem are preceding-loop outputs z^{r-1}_j at j < t via layer ℓ memory KV projections.
- Depth sources Dcur contain current-loop local KV from X^{r}_{t,k} with 0 ≤ k ≤ ℓ, including own KV at k = ℓ (contrasted in chunk with MoLT-R's Dcur^{<ℓ}).
- Forward for r > 1 (Eq. 2): X^{r,0}_t = e(xt); Xb^{r,ℓ}_t = X^{r,ℓ}_t + MoLAℓ(X^{r,ℓ}_t, Smem, Dcur); X^{r,ℓ+1}_t = Xb^{r,ℓ}_t + FFNℓ(Xb^{r,ℓ}_t); z^r = Norm(X^{r,L}).
- Next loop projects memory KV from z^r; interface separates earlier-token context from current-token computation.
- First loop uses same MoLA updates with current-loop sequence KV at j < t in place of Smem.

## Mixture-of-Loops Attention
**Covers:** Section 3.2 (p. 7)

> "MoLA combines sequence context and same-position depth sources in a single attention distribution, following MoDA's joint sequence–depth normalization [70]."

### Sequence KV
- Loop residual: S^{r,ℓ}_t = SX, current-loop sequence KV from reading layer at j ≤ t, projected from input X^{r,ℓ}_j (Eq. 3): k^{r,ℓ}_{j,loc} = RoPE_j Norm(X^{r,ℓ}_j W^{ℓ}_{K,loc}), v^{r,ℓ}_{j,loc} = X^{r,ℓ}_j W^{ℓ}_{V,loc}; head indices suppressed; each query/key projection uses separate per-head Norm then RoPE_j.
- Loop KV: sequence context from preceding-loop output z^{r-1}; for r > 1, memory KV (Eq. 4): k_{j,mem} = RoPE_j(Norm(z^{r-1}_j W^{ℓ}_{K,mem})), v_{j,mem} = z^{r-1}_j W^{ℓ}_{V,mem}; sources S^{r,ℓ}_t = Smem contain these only at j < t, excluding query position; first loop uses current-loop sequence KV at j < t.

### Depth KV
- Both forms use local projections in Eq. (3) at j = t; supplying layer is writer, reading layer is reader; each local KV pair available before its writer's attention update and retainable for later readers.
- Loop residual: D^{r,ℓ}_t = Dcur^{<ℓ} ⊔ Dprev; preceding-loop local KV retain original projections without reprojection from loop output; preceding-loop writers may be deeper than current reader because that loop finished; own KV not added again; Dprev = ∅ in first loop.
- Loop KV: D^{r,ℓ}_t = Dcur, only current-loop local KV; full-history default includes all earlier layers at t plus current layer own KV; own KV supply current-token input excluded from strict-prefix sequence sources; reading them requires neither current layer attention output nor preceding-loop state z^{r-1}_t.

### Joint attention
- Query from current layer input, jointly reads S^{r,ℓ}_t and D^{r,ℓ}_t with one distribution (Eq. 5): q^{r,ℓ}_t = RoPE_t(Norm(X^{r,ℓ}_t W^ℓ_Q)); o^{r,ℓ}_t = Σ exp(s(q,k))v / Σ exp(s(q,k)) over (k,v) ∈ S ⊔ D; s(q,k) = h^{−1/2} q⊤k with h head width.
- Query determines source contribution with no separate learned gate over loops; head outputs concatenated plus output projection gives MoLA term in Eqs. (1)–(2); local KV remain until all readers finish.
- Affine RMS QK normalization applied independently per query/key head dimensions, then RoPE; stored depth keys retain writer normalization/rotation, reused without further normalization.

## U-MoLT lead-in (truncated in chunk)
**Covers:** Section 3.3 opening (p. 8, cut off mid-sentence at Fig. 4 caption)

> "In plain MoLT-KV, the shared stack constructs feedback memory and feeds its output directly to the prediction head."

Chunk states U-MoLT separates roles using loop-KV stack as MoLT Encoder (LE MoLA layers) plus causal cross-only MoLT Decoder (LD layers) for prediction, following YOCO self-decoder/cross-decoder organization [55]; decoder reads encoder output while feedback remains encoder-determined; decoder starts Y^{r,0} = X^{r,LE} and reads decoder KV from z^r = Norm(X^{r,LE}); text cuts off at decoder residual input definition.
