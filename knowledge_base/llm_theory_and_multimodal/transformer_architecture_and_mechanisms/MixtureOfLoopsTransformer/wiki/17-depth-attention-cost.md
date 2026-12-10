[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Depth Attention Cost
**In one sentence:** Depth attention is only an O(LE/T) fraction of sequence attention so U-MoLT plus MoL/MoL-Hybrid decoding matches a non-looped Transformer on the dominant costs while MoL-Hybrid decoding cuts total latency by 28–50% in the S-size evaluations.
## Key points
- Depth attention is only an O(LE/T) fraction of sequence attention in both full-sequence loops and single-token decoding, so expanding depth access from own KV to full history adds negligible attention FLOPs.
- Keeping MoLA within the LE-layer encoder in U-MoLT further reduces the O(L2E) term, and restricting depth reads to own KV with Kℓ = 1 lowers depth work to O(LE T Hq h) per length-T loop and O(LE Hq h) per decoding step.
- In U-MoLT, Proposition 2 removes quadratic prefill attention in the decoder by running the decoder only at position P − 1, lowering prefill decoder attention from O(LD P 2 Hq h) to O(LD P Hq h), with each decoding step adding O(LD T Hq h).
- Under MoL and MoL-Hybrid decoding, encoder sequence attention plus decoder attention over cached positions totals O(LT Hq h) when LE + LD = L; with equal split LE = LD = L/2, 2-loop U-MoLT prefill matches a non-looped L-layer Transformer, while MoL-Hybrid-1 cuts it in half.
- Fixed 2-loop equal-split U-MoLT matches non-looped full-prompt block depth and quadratic prefill attention, keeps decoding traversals and persistent KV storage at 1.5× instead of 2×, while reaching 3L/2 blocks of prefix path depth.
- Under MoL-Hybrid-2, equal-split U-MoLT matches a non-looped L-layer Transformer across all four dominant costs while keeping parallel prefill; remaining overhead is small depth attention and LE extra memory KV projections, plus 2-loop prefill decoder readout, prompt decoder KV, and extra memory KV projections.
- Sparse feedback placement keeps the same persistent KV storage with one current-loop sequence KV cache per non-feedback layer, and MoL-Hybrid decoding cuts total time by 28.0–46.7% for 128-token prompts with 895 steps and 32.1–50.0% for 4,096-token prompts with 64 steps, with U-MoLT MoL-Hybrid-2 at 0.9966 s versus 1.0006 s for non-looped OLMo3 on 4,096-token prompts.
---
## Depth attention fraction
**Covers:** depth-attention cost note, pp. 34–35

> "depth attention accounts for only an O(LE /T ) fraction of sequence attention in both full-sequence loops and single-token decoding."

This explains why expanding depth access from own KV to full history adds negligible attention FLOPs in Table 2. Keeping MoLA within the LE-layer encoder in U-MoLT reduces the O(L2E) term further. Minimal-overhead option:

| Setting | Depth-attention work |
|---|---|
| Own KV only, Kℓ = 1, length-T loop | O(LE T Hq h) |
| Own KV only, Kℓ = 1, per decoding step | O(LE Hq h) |

## Prefill decoder savings (Proposition 2)
**Covers:** depth-attention cost note, pp. 34–35

> "In U-MoLT, Proposition 2 also removes quadratic prefill attention in the decoder."

| Configuration | Decoder attention cost |
|---|---|
| Full prefill | O(LD P 2 Hq h) |
| Decoder only at position P − 1 | O(LD P Hq h) |
| Each decoding step | O(LD T Hq h) |

Under MoL and MoL-Hybrid decoding, encoder sequence attention and decoder attention over cached positions total O(LT Hq h) when LE + LD = L. With equal split LE = LD = L/2:

- 2-loop prefill in U-MoLT matches a non-looped L-layer Transformer in quadratic prefill attention.
- MoL-Hybrid-1 cuts it in half.

## Closing the inference efficiency gap in two steps
**Covers:** depth-attention cost note, pp. 34–35

> "Together, these bounds show how U-MoLT and loop KV close the inference efficiency gap in two steps."

Step 1 — fixed 2-loop execution with Proposition 2: equal-split U-MoLT matches non-looped full-prompt block depth and quadratic prefill attention, keeps decoding traversals and persistent KV storage at 1.5× instead of 2×, while reaching 3L/2 blocks of prefix path depth.

Step 2 — MoL and MoL-Hybrid decoding avoid repeating the shared stack at each step and avoid separate per-loop prefix KV caches, so both architectures run L decoding blocks per step with one persistent prefix KV history for the shared stack.

Under MoL-Hybrid-2, equal-split U-MoLT matches a non-looped L-layer Transformer across all four dominant costs while keeping parallel prefill. Remaining overhead:

- Decoding: small depth attention and LE extra memory KV projections.
- 2-loop prefill: decoder readout at P − 1, prompt decoder KV projections, and extra memory KV projections.

## Sparse feedback storage and measured latency wins
**Covers:** depth-attention cost note, pp. 34–35

Sparse feedback placement keeps the same persistent KV storage by retaining one current-loop sequence KV cache per non-feedback layer.

Despite projection, depth-attention, and prompt handoff costs, MoL-Hybrid decoding lowers total latency relative to fixed 2-loop decoding in the S-size evaluations:

| Prompt | Steps | Total-time cut | Source |
|---|---|---|---|
| 128-token | 895 | 28.0–46.7% | Table 6 |
| 4,096-token | 64 | 32.1–50.0% | Table 7 |

On 4,096-token prompts, U-MoLT with MoL-Hybrid-2 runs in 0.9966 s versus 1.0006 s for non-looped OLMo3.
