> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Repeated Block Traversals Under Loop Residual
**In one sentence:** Under loop residual, inference stays tied to fixed-loop execution needing N shared-stack traversals per decoding step, while under loop KV, MoL and MoL-Hybrid decoding need only one shared-stack traversal per step (L block traversals, matching a non-looped Transformer) with matching KV-storage savings.
## Key points
- Under loop residual, inference "remains tied to fixed-loop execution and requires N shared-stack traversals per decoding step, or N L block traversals."
- Under loop KV, MoL and MoL-Hybrid decoding "instead use one shared-stack traversal per decoding step, compared with N in fixed-loop decoding."
- With LE + LD = L, both MoL and MoL-Hybrid decoding "execute exactly L block traversals per decoding step, matching a non-looped L-layer Transformer."
- Relative to fixed 2-loop decoding with decoder omission, MoL decoding "halves decoding traversals in MoLT-KV from 2L to L and reduces U-MoLT from 2LE + LD to LE + LD."
- Empty-cache MoL decoding loses prompt parallelism: it needs P LE sequential single-token encoder traversals in U-MoLT (P L in MoLT-KV), while MoL-Hybrid-1/2 restore parallel prefill with k in {1, 2} loops.
- With an equal split LE = LD = L/2, "2-loop prefill in U-MoLT executes 2LE = L full-prompt block traversals," so "MoL-Hybrid-2 therefore matches a non-looped L-layer backbone in both full-prompt block depth and per-step decoding traversals."
- MoL/MoL-Hybrid persistent KV payload is CMoL = 2T Hkv h(LE + LD), matching a non-looped L-layer Transformer (2T Hkv hL); fixed 2-loop U-MoLT with equal split stays at 1.5x instead of 2x because it retains only one decoder KV cache.
---
## Block traversals (Table 12)
**Covers:** Tables 12–13, equations (11)–(12), pp. 32–33

Loop-forcing training runs the decoder at all N loops. At inference, Proposition 2 cuts fixed-loop U-MoLT from N (LE + LD) to N LE full-prompt prefill blocks and from N (LE + LD) to N LE + LD decoding blocks per step.

Table 12 (prefill and decoding block traversals in U-MoLT; for MoLT-KV set LE = L and LD = 0):

| Decoding schedule | Prefill blocks | Encoder | Decoder | Prediction target |
|---|---|---|---|---|
| Fixed-loop, full decoder | Parallel, N (LE + LD) | N LE | N LD | Final prediction of the N-loop model |
| Fixed-loop, omitted decoder | Parallel, N LE | N LE | LD | Same final prediction as above |
| Mixture-of-Loops | Sequential, P × LE | LE | LD | Stabilized solution, r ≥ t + 2 |
| MoL-Hybrid-1/2 | Parallel, kLE | LE | LD | Prompt-conditioned continuation, s ≥ m + 2 |

Notes from the chunk: prefill block counts are over a length-P prompt; parallel schedules run each block across all P prompt tokens at once, while Mixture-of-Loops runs P sequential single-token steps of LE encoder blocks. In the last three schedules, prefill blocks count encoder traversals only. With decoder omission, U-MoLT projects prompt decoder KV from the final normalized encoder outputs of prefill and runs LD single-token decoder blocks only at position P − 1. MoL-Hybrid-1/2 also project prompt memory KV from z<P^k after prefill. Here m = t − P ≥ 0 indexes continuation tokens, and s indexes the fixed-prompt continuation unroll.

Prefill detail: an L-layer MoLT-KV stack runs kL full-prompt block traversals (doubling non-looped prefill depth at k = 2), then projects prompt memory KV from z<P^k to initialize decoding. By Proposition 2, U-MoLT runs only kLE full-prompt encoder block traversals, then projects prompt memory KV and decoder KV from z<P^k and runs LD single-token decoder blocks at position P − 1.

## KV storage (equation 11)
MoL decoding "reduces persistent KV storage by retaining one prefix history for the shared stack instead of one per loop." With D hidden width, Hkv KV heads, h head dimension, MoLA at every encoder layer, and one decoder KV history for final-loop predictions, per-layer KV projections give for a length-T cached sequence:

CNloop = 2T Hkv h(N LE + LD), CMoL = 2T Hkv h(LE + LD). (11)

"MoL-Hybrid decoding has the same payload CMoL after prefill." For MoLT-KV, replace LE with L and omit LD. "Even under fixed 2-loop decoding with an equal split LE = LD = L/2, U-MoLT retains only one decoder KV cache. Its persistent KV storage therefore stays at 1.5× of a non-looped L-layer Transformer rather than 2×." Under MoL and MoL-Hybrid, any U-MoLT partition with LE + LD = L and any L-layer MoLT-KV stack reach CMoL = 2T Hkv hL. "By contrast, exact fixed-loop decoding in the full-context Loop Model and MoLT-R baselines retains N full-length sequence KV caches across loops, keeping the N-fold KV-cache growth." Sizes count scalar elements for one sequence; batch size and bytes per element set the byte cost; persistent KV caches only, excluding temporary local KV and runtime overhead.

## Memory objects and lifetimes (Table 13)
"Local KV used only for depth attention can be released after their last reader at the current token. Sequence and decoder KV instead remain available as prefix caches for later tokens." In fixed-loop decoding the shared stack keeps current-loop sequence KV for loop 1 and memory KV for each feedback loop; in MoL and MoL-Hybrid only one persistent memory KV cache is retained after prefill.

| Object | Typical size | Lifetime and sharing |
|---|---|---|
| Normalized loop output | T D or D | Temporary output used to project memory KV and, in U-MoLT, decoder KV |
| Sequence KV, per history | 2T LE Hkv h | Prefix cache: loop 1 current-loop sequence KV or memory KV |
| Decoder KV | 2T LD Hkv h | U-MoLT: projected per layer from normalized encoder output |
| Depth KV, full history | ≤ 2T LE Hkv h or ≤ 2LE Hkv h | Transient local KV retained until the last reader in a length-T loop or decoding step |
| Depth KV, own only | 2T Hkv h or 2Hkv h | Own KV at the active layer, released after attention |

Paired sizes are a length-T parallel loop and a single decoding step, respectively; a projected KV cache may coexist with the normalized loop output it is computed from; for MoLT-KV set LE = L and omit decoder KV.

## Projection and attention work (equation 12)
Separate memory projections add 2DHkv h dense projection parameters per MoLA layer, or 2LE DHkv h for the encoder, shared across loops. In U-MoLT, decoder KV projections replace standard self-attention KV projections and add no extra parameters. Reusing local KV projections for depth reads adds no extra projection matrices; affine QK normalization adds gain parameters and elementwise work.

Workload numbers from the chunk:
- First loop projects current-loop sequence KV at every layer and reuses them for depth attention: 2LE T DHkv h multiply-accumulates over a length-T sequence.
- Parallel feedback loop r > 1: memory KV projections from z^{r−1} and local KV projections from X^{r,l} each need 2LE T DHkv h multiply-accumulates across T positions and LE layers.
- After k-loop prefill over a length-P prompt, MoL-Hybrid projects prompt memory KV from z<P^k: 2LE P DHkv h multiply-accumulates.
- Each single-token MoL/MoL-Hybrid step reuses cached prefix memory KV without reprojection; it projects only the new normalized loop output into memory KV and computes current-loop local KV: 2LE DHkv h multiply-accumulates each.
- U-MoLT decoder KV projections: 2LD P DHkv h during prefill and 2LD DHkv h per decoding step; when LE + LD = L, local plus decoder KV projections match the L standard KV projections per step, leaving only LE extra memory KV projections.

Attention cost across all LE MoLA layers: one length-T loop costs O(LE T² Hq h) for sequence attention and O(T Hq h Σ_{ℓ=0}^{LE−1} Kℓ) for depth attention (12), where Hq is query heads and Kℓ = |Dtr,ℓ| local KV pairs read at layer ℓ. For a single decoding step with T cached positions: O(LE T Hq h) sequence attention and O(Hq h Σ_{ℓ=0}^{LE−1} Kℓ) depth attention. With full-history depth KV, Kℓ = ℓ+1 and Σ Kℓ = LE(LE+1)/2. (The chunk text cuts off mid-sentence after "Because sequence length typically far exceeds encoder depth, full-history…".)
