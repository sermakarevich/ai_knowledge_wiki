[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Multi-Head Latent Attention (MLA)
**In one sentence:** Multi-head latent attention stores one shared low-rank latent cache instead of per-head keys and values, merging projection weights for cheaper inference, but rotary positional embeddings break its exact match to standard attention.
## Key points
- Output is built per head as `Y = concatcol Zh−1 Ah L`, with scores `Ah = exp(LQ WhLQK LT)` and row normalizer `Zh = diag` of row sums of `Ah`.
- Only four weight groups need keeping (`W LO`, `W L`, `W LQ`, `W LQK`), and only the latent vectors `L` stay in memory instead of full key/value caches.
- Without positional embeddings, latent attention equals a grouped-query/multi-head model exactly because of the low-rank factorizations.
- With positional embeddings such as RoPE, that exact match is lost because RoPE is applied after building `K`.
- The RoPE interaction is `Qh[i,:] Ri RjT Kh[j,:]T = (LQ[i,:]) WhQ Ri RjT WhLK (L[j,:])T`, which blocks merging `WhLK` and `WhQ` and forces position handling at every step.
- The latent RoPE fix adds a separate non-latent part for queries and keys where the position code is applied, keeping speed but breaking exact equivalence.
- Pretrained GQA/MHA models can be approximately converted to latent form (TransMLA [MYZ25]), so DeepSeek-style savings can be reused elsewhere.
---
## Output formula and what is stored
**Covers:** latent attention output equation and stored weights/cache

The chunk gives the head-wise output as:

`Y = concatcol Zh−1 Ah L`, for `1 ≤ h ≤ Nheads`, with `Ah = exp(LQ WhLQK LT)`.

Here `Zh` is the diagonal row-sum normalizer of `Ah`, and `L` is the shared latent cache.

Verbatim quote:

> "In the absence of positional embeddings, latent attention models can be represented exactly in the form of an equivalent GQA/MHA model thanks to the low-rank factorizations shown above."

The chunk states the only model weights to keep are `W LO`, `W L`, `W LQ` and `W LQK`, and "only the latent vectors need to be kept in memory."

## Positional embeddings and RoPE
**Covers:** why RoPE breaks equivalence and the latent RoPE workaround

Classical attention applies position codes after building `K`. For RoPE this means a position-dependent matrix `Rm` of size `dhead × dhead`, written in the chunk as:

`Qh[i,:] Ri RjT Kh[j,:]T = (LQ[i,:]) WhQ Ri RjT WhLK (L[j,:])T`.

Because `Ri RjT` sits between `WhQ` and `WhLK`, the two projection matrices cannot be merged, and re-applying the position code each time adds extra compute instead of a speedup.

The latent-attention RoPE variant instead appends a "non-latent" part to keys and queries where the positional embedding is applied. This breaks exact equivalence but keeps the compute and memory advantage.

The chunk also notes recent methods "to approximately convert pretrained GQA/MHA models ... to the Latent attention formalism have been developed [MYZ25]".

## Memory tables and example model sizes
**Covers:** Tables 1–3, MHA vs MLA storage plus Llama 3, Gemma 3, DeepSeek V2 specs

Tables 1 and 2 summarize stored matrices/caches:

| MHA item | Dimensions | MLA item | Dimensions |
|---|---|---|---|
| K cache | `NKV × dQK × Nheads` | L cache | `NKV × dL` |
| V cache | `NKV × dhead × Nheads` | WL | `din × dL` |
| WQ weights | `din × dQK × Nheads` | WQ' weights | `din × dL × Nheads` |
| WK weights | `din × dQK × Nheads` | WO' weights | `Nheads dL × dout` |
| WV weights | `din × dhead × Nheads` | — | — |
| WO | `Nheads dhead × dout` | — | — |

Total floats to store:

- MHA: `Nheads NKV · (dQK + dhead) + 2 Nheads din dQK + Nheads dhead (din + dout)`.
- MLA: `(NKV · dL) + (din · dL) + (Nheads · dL · (din + dout))`.
- For GQA models, replace `Nheads` with the number of KV heads for `WK`, `WV`, and cache terms.

Example sizes from Table 3:

| Parameter | Llama 3 70B | Gemma 3 27B | DeepSeek V2 |
|---|---|---|---|
| Layers | 80 | 62 | 60 |
| Heads Nheads | 64 | 32 | 128 |
| Key/Value heads | 8 | 16 | - |
| Hidden din = dout | 8,192 | 5,376 | 5,120 |
| KV dim dhead = dQK | 128 | 128 | 512 (dL) |

Notes from the chunk: DeepSeek V2 is a mixture-of-experts model with latent attention, while Llama 3 and Gemma 3 are grouped-query attention models where key/value matrices are shared across heads to cut cost.
