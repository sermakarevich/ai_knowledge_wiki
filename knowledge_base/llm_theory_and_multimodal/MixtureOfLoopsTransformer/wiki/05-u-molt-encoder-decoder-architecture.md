[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# U-MoLT Encoder-Decoder Architecture
**In one sentence:** U-MoLT separates memory construction (a downward MoLT Encoder that restarts from token embeddings) from prediction readout (an upward cross-only MoLT Decoder that starts from the raw encoder output), with the normalized encoder output supplying both next-loop memory KV and decoder KV.
## Key points
- U-MoLT covers feedback loop r > 1 with all-layer MoLA and full-history local KV, per Figure 4.
- The downward MoLT Encoder restarts from token embeddings, while the upward cross-only MoLT Decoder starts from the raw encoder output X_{r,LE}.
- The normalized encoder output z^r supplies memory KV for the next loop (orange dashed edges) and decoder KV (blue edges), while teal edges carry current-loop local KV at token t.
- The MoLT Encoder block at layer ℓ concatenates current-loop local KV D_cur from layers 0 ≤ k ≤ ℓ at token t with strict-prefix memory KV S_mem projected from z^r_{<t} for j < t via ⊔ in the Mixture-of-Loops Attention kernel; in loop 1, current-loop sequence KV replace S_mem.
- The MoLT Decoder block at layer d attends causally to per-layer decoder KV (k^r,d_{j,enc}, v^r,d_{j,enc}) for j ≤ t, projected from the normalized encoder output z^r_{≤t}, and all decoder layers share z^r while keeping separate decoder KV projections and caches.
- Decoder initialization is Y_{r,0} = X_{r,LE}, and the prediction head is p_θ(·|x_{≤t}) = softmax(Norm(H^r_t) W_vocab) with H^r = X_{r,L} for plain MoLT and Y_{r,LD} for U-MoLT.
- Keeping the cross-only decoder outside the feedback path lets decoder traversals be scheduled independently of encoder recurrence, so at inference U-MoLT can omit intermediate-loop decoder traversals and run the decoder only at the final prompt position without changing next-token prediction (Section B.3).
---
## U-MoLT architecture (Figure 4a)
**Covers:** Figure 4, U-MoLT architecture expanding Fig. 1(d) for feedback loop r > 1

> "Figure 4 U-MoLT separates memory construction from prediction readout."

- Configuration stated in chunk: "all-layer MoLA and full-history local KV".
- "The downward MoLT Encoder restarts from token embeddings, while the upward, cross-only MoLT Decoder starts from the raw encoder output X r,LE ."
- "The normalized encoder output z r supplies memory KV for the next loop along orange dashed edges and decoder KV along blue edges, while teal edges carry current-loop local KV at token t."
- "Decoder initialization: Y r, 0 = X r, LE"
- "In loop 1, current-loop sequence KV replace S_mem ."
- "Per-layer projections from z r ."

## MoLT Encoder block at layer ℓ (Figure 4b)
**Covers:** Figure 4(b), MoLT Encoder block at layer ℓ

> "It concatenates current-loop local KV Dcur from layers 0 ≤ k ≤ ℓ at token t with strict-prefix memory KV Smem projected from z<t r−1 for j < t via ⊔ in the Mixture-of-Loops Attention kernel."

- Output notation in figure: "Output Xtr, ℓ + 1".
- Query/KV labels in figure: "qtr, ℓ", "Local KV Dcur", "Memory KV Smem", with "0 ≤ k ≤ ℓ at t" and "strict prefix j < t".
- Projection/position labels in figure: "WQℓ", "Wℓ K,loc, Wℓ V,loc", "Wℓ K,mem, Wℓ V,mem", "Norm, RoPEt" for query, "key: Norm, RoPEt" and "key: Norm, RoPEj", "Input Xtr, ℓ", "z r<−t 1".
- "In loop 1, current-loop sequence KV replace Smem ."
- Encoder output chain noted as "X r, LE Norm → z r".

## MoLT Decoder block at layer d (Figure 4c)
**Covers:** Figure 4(c), MoLT Decoder block at layer d

> "It attends causally to per-layer decoder KV (kj,r,enc d, vj,r,enc d) for j ≤ t, projected from the normalized encoder output z≤t r. Block normalization is omitted."

- Output notation in figure: "Output Ytr, d + 1".
- Operations listed: "Mixture-of-Loops Attn Kernel + Output proj." for encoder side and "Causal Cross-Attn + Output proj." for decoder side, plus "Feed-Forward Network (FFN)", "FFN", and "Cross-Attn".
- Query/KV labels in figure: "qtr, d", "Decoder KV (kj,r,enc d, vj,r,enc d), j ≤ t", "+ own KV", "WQd", "Wd K,enc, Wd V,enc", "Norm, RoPEt", "key: Norm, RoPEj", "Input Ytr, d", "Shared z r≤ t".
- Projections (Eq. 6 in source, garbled in extraction):

  q^{r,d}_{t} = RoPE_t Norm(Y^{r,d}_{t} W^d_Q), k^{r,d}_{j,enc} = RoPE_j Norm(z^r_j W^d_{K,enc}), v^{r,d}_{j,enc} = z^r_j W^d_{V,enc}

- "Decoder layer d reads the decoder KV {(kj,enc r,d, vj,enc r,d) : j ≤ t} and completes its residual and feed-forward updates to produce Ytr,d+1 ."
- "All decoder layers share the normalized encoder output z r , while keeping separate decoder KV projections and caches."

## Prediction head and decoder scheduling
**Covers:** Prediction head Eq. (7), inference scheduling, Section 3.4 opening

> "The prediction head therefore receives the raw loop output in plain MoLT or the final decoder output in U-MoLT:"

- Eq. (7) as given:

  p_θ(· | x_{≤t}) = softmax(Norm(H^r_t) W_vocab), H^r = X_{r,L} for plain MoLT, Y_{r,LD} for U-MoLT.

- "Here Wvocab is the vocabulary projection."
- "Keeping the cross-only decoder outside the feedback path allows decoder traversals to be scheduled independently of encoder recurrence."
- "At inference, U-MoLT can omit intermediate-loop decoder traversals and run the decoder only at the final prompt position without changing the next-token prediction (Section B.3)."
- "This separation also keeps decoder updates from altering the normalized encoder output read by later tokens."
- Section 3.4 opening line: "We train the MoLT family by supervising next-token predictions at successive loops of the shared network."
- "Under loop KV, this multi-loop supervision trains the cross-token feedback recurrence in parallel across token positions via loop forcing."
