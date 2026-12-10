[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Depth Sources and Decoder KV Configuration
**In one sentence:** Within U-MoLT, current-loop cross-layer access helps all placement/decoder-KV combos, preceding-loop access further helps re-projection configs, dense cross-loop re-projection gives the best CE (3.273) at higher update cost while sparse is faster, heavier final-loop loss weight lowers second-loop CE but raises first-loop CE, and U-MoLT quality gains hold across 700M/1.5B dense and 3B MoE scales with MoL-Hybrid decoding cutting latency with tiny quality changes.
## Key points
- Under dense placement, adding preceding-loop sources to re-proj. lowers CE by 0.006 from method (23) to method (29), while for self the same change from method (21) to method (27) does not improve CE.
- Across 9 matched dense/sparse U-MoLT pairs, dense placement gives lower CE in 2 pairs, sparse in 4, and 3 tie, showing no consistent advantage for dense placement.
- Dense cross-loop re-proj. in method (29) reaches 3.273 CE at 1,001 ms/update (+1.771M params, +0.72% logical training FLOPs vs 2-loop baseline); sparse cross-loop re-proj. in method (32) reaches 3.276 CE at 968 ms/update; dense cross-layer re-proj. in method (23) reaches 3.279 at 982 ms/update.
- Only current-loop variants support single-traversal MoL decoding, because cross-loop variants read preceding-loop local KV at the same token.
- Changing first-to-second-loop loss weights from 1:1 to 1:4 lowers second-loop CE from 3.279 to 3.272 while first-loop CE rises from 3.306 to 3.322.
- U-MoLT raises mean accuracy vs OLMo3 by 2.5, 1.4, and 2.1 points at 700M dense, 1.5B dense, and 3B MoE (660M active), and lowers mean PPL in all 10 domains at each scale (e.g. MoE mean 13.99 to 13.24).
- MoL-Hybrid decoding cuts total time (MoLT-KV: 46.7%/46.5%; U-MoLT: 31.5%/28.0%) with ΔCE −0.0005 to +0.0014 and ΔPPL −0.012 to +0.039 vs fixed 2-loop decoding.
---
## Depth sources and decoder KV configuration
**Covers:** Depth sources and decoder KV configuration paragraph block (methods 21/23/27/29/32)

Within U-MoLT, current-loop cross-layer access improves all 6 combinations of placement and decoder KV configuration, and preceding-loop access further improves both re-proj. configurations.

| Comparison | Change | Result |
|---|---|---|
| Dense, re-proj., method (23) → method (29) | Add preceding-loop sources | CE lowers by 0.006 |
| Dense, self, method (21) → method (27) | Add preceding-loop sources | Does not improve CE |
| 9 matched dense vs sparse U-MoLT pairs | Dense vs sparse placement | Dense lower in 2, sparse lower in 4, 3 tie — no consistent advantage for dense |

Quality vs update-cost tradeoff points:

| Method | Config | CE | Update cost |
|---|---|---|---|
| (29) dense cross-loop re-proj. | Lowest CE in full matrix | 3.273 | 1,001 ms/update; +1.771M params and +0.72% logical training FLOPs vs 2-loop baseline |
| (32) sparse cross-loop re-proj. | Faster alternative | 3.276 | 968 ms/update |
| (23) dense cross-layer re-proj. | Current-loop only | 3.279 | 982 ms/update |

> "Because the cross-loop variants read preceding-loop local KV at the same token, only the current-loop variants support single-traversal MoL decoding."

## Greater final-loop loss weight improves final-loop prediction
**Covers:** Loss-weight comparison (Table 3 setting, same arch/recipe as method 26, Table 2)

Compares first-to-second-loop loss weights of 1:1, 1:2, and 1:4. Increasing relative weight on second-loop loss consistently lowers second-loop CE but raises first-loop CE:

- 1:1 → 1:4: second-loop CE 3.279 → 3.272; first-loop CE 3.306 → 3.322.
- Component analysis in Table 2 uses 1:1 weights to compare architectures under a common learning objective.

## Scaling to Dense and MoE Models
**Covers:** Section 4.3 — 400B-token comparison at 700M/1.5B dense and 3B MoE (660M active), Tables 4–5, Figs. 6–7 reference

Evaluated at 400B input tokens; Tables 4 and 5 report final-checkpoint accuracy on 10 tasks and perplexity on 10 text domains with averaged scores; MMLU uses MMLU Var protocol; looped models use final-loop predictions; single-traversal MoL decoding evaluated separately in Section 4.4.

Table 4 — Final-checkpoint downstream accuracy (%, higher better; Avg. = mean across 10 tasks; bold = highest per block):

| Block / Method | PIQA | HellaSwag | WinoGrande | OpenBookQA | BoolQ | SciQ | ARC-E | ARC-C | COPA | MMLU | Avg. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 700M OLMo3 | 70.7 | 53.1 | 55.8 | 36.2 | 56.0 | 89.3 | 66.4 | 35.4 | 69.0 | 33.9 | 56.6 |
| 700M MoLT-R | 72.5 | 55.8 | 58.0 | 36.2 | 62.0 | 92.5 | 69.6 | 38.1 | 73.0 | 34.3 | 59.2 |
| 700M U-MoLT | 72.4 | 55.0 | 56.0 | 37.2 | 59.4 | 90.2 | 69.1 | 35.5 | 81.0 | 35.4 | 59.1 |
| 1.5B OLMo3 | 73.9 | 59.9 | 58.4 | 37.4 | 63.7 | 91.8 | 74.2 | 40.4 | 76.0 | 36.6 | 61.2 |
| 1.5B U-MoLT | 74.8 | 61.8 | 59.0 | 39.0 | 65.7 | 93.0 | 74.2 | 42.1 | 79.0 | 37.0 | 62.6 |
| 3B MoE OLMo3 (660M active) | 72.9 | 59.3 | 59.5 | 35.4 | 63.1 | 89.8 | 70.1 | 36.7 | 77.0 | 36.7 | 60.1 |
| 3B MoE U-MoLT (660M active) | 73.2 | 62.0 | 59.9 | 37.6 | 64.4 | 90.5 | 73.9 | 41.8 | 80.0 | 38.2 | 62.2 |

Table 5 — Final-checkpoint validation perplexity (lower better; Books/CC/peS2o/Reddit/Stack = Dolma domains, CC = Common Crawl; Avg. = mean across 10 domains):

| Block / Method | C4 | M2D2-S2ORC | ICE | WikiText-103 | Pile | Books | CC | peS2o | Reddit | Stack | Avg. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 700M OLMo3 | 18.68 | 18.59 | 21.25 | 9.43 | 12.36 | 16.50 | 21.53 | 8.78 | 25.51 | 3.75 | 15.64 |
| 700M MoLT-R | 17.82 | 17.59 | 19.77 | 9.04 | 11.70 | 15.63 | 20.53 | 8.47 | 24.26 | 3.63 | 14.84 |
| 700M U-MoLT | 17.89 | 17.44 | 19.75 | 9.04 | 11.56 | 15.74 | 20.62 | 8.44 | 24.48 | 3.62 | 14.86 |
| 1.5B OLMo3 | 16.53 | 16.72 | 18.75 | 8.49 | 10.62 | 14.23 | 19.05 | 7.94 | 22.77 | 3.45 | 13.86 |
| 1.5B U-MoLT | 15.81 | 15.52 | 17.77 | 8.11 | 9.92 | 13.50 | 18.16 | 7.63 | 21.71 | 3.34 | 13.15 |
| 3B MoE OLMo3 | 16.61 | 17.67 | 18.42 | 8.48 | 10.91 | 14.32 | 19.11 | 7.98 | 22.93 | 3.44 | 13.99 |
| 3B MoE U-MoLT | 15.76 | 16.47 | 17.59 | 8.08 | 10.05 | 13.53 | 18.16 | 7.64 | 21.82 | 3.31 | 13.24 |

Quality gains extend across scales: vs OLMo3, average accuracy +2.5 / +1.4 / +2.1 points at 700M dense, 1.5B dense, 3B MoE; perplexity improves in each of 10 domains at each scale, including MoE mean PPL 13.99 → 13.24; U-MoLT improves 9 tasks and ties ARC-E at 1.5B, improves all 10 tasks on 3B MoE.

Both feedback forms improve the 700M baseline: MoLT-R and U-MoLT reach 59.2% / 59.1% vs OLMo3 56.6%; mean PPL 14.84 / 14.86 vs 15.64 with all-10-domain gains; MoLT-R best aggregates in block, U-MoLT leads OpenBookQA, COPA, MMLU; MoLT-R prioritizes quality under fixed-loop execution, U-MoLT nearly matches while supporting MoL decoding schedule (Section B).

Faster convergence with fewer tokens: on paired 700M/400B run (separate OLMo-mix-0625-official split, periodic 11-domain eval adding Dolma Wiki), U-MoLT matches OLMo3's 400B-token mean validation CE at 232.8B tokens (1.7× token efficiency) with 1.5× gain on smoothed final-loop training CE; at 400B tokens lowers CE across all 11 domains, equal-domain mean 2.598 → 2.553 (Section A, Figs. 6–7).

## MoL Decoding: Quality and Efficiency (partial)
**Covers:** Section 4.4 opening + Table 6 (3B-token S-size MoLT-KV/U-MoLT checkpoints, detached feedback gradients); Table 7 cut off in chunk

Fixed 2-loop = two traversals/step; MoL = one traversal/token from empty caches; MoL-Hybrid-1/-2 = 1- and 2-loop parallel prefill + MoL decoding update. Each model evaluated under all four schedules with same weights/continuation targets. MoLT-KV: memory feedback at alternating layers (0, 2, …, 10) + current-loop depth access across all 12 layers; U-MoLT: dense memory feedback across 6-layer encoder. Non-feedback layers read causal current-loop sequence KV at j ≤ t plus current-loop depth KV at t when enabled, without directly reading preceding-loop KV; states and current-loop sequence KV caches stabilize jointly with ztr at r ≥ t+2; for fixed-prompt continuations both MoL-Hybrid and fixed-prompt unroll (Corollary 2) freeze/reuse each non-feedback layer's prompt current-loop sequence KV from final prefill loop, preserving s ≥ m+2 bound. Single-traversal: each non-feedback layer keeps one current-loop sequence KV cache instead of memory KV cache, same total persistent payload (Section B.3) with fewer memory projections. Scored: 8 fixed windows × (128-token prompt + 896 continuation targets) = 7,168 targets; CE on teacher-forced targets; first target from final prefill logits, rest during decoding; Table 6 = CE/PPL/Δ vs fixed 2-loop + total time on one H20 GPU batch-1.

Table 6 — Quality and total latency on matched continuation text (per-window total = 128-token prefill + 895 decoding steps, averaged over 8 windows, 5 runs/window; ΔCE/ΔPPL from unrounded values):

| Method | Decoding schedule | CE ↓ | PPL ↓ | ΔCE | ΔPPL | Total (s) |
|---|---|---|---|---|---|---|
| MoLT-KV | Fixed 2-loop | 3.320 | 27.67 | 0.0000 | 0.000 | 31.510 |
| MoLT-KV | Mixture-of-Loops | 3.321 | 27.68 | +0.0002 | +0.006 | 19.109 |
| MoLT-KV | MoL-Hybrid-1 | 3.322 | 27.71 | +0.0014 | +0.039 | 16.786 |
| MoLT-KV | MoL-Hybrid-2 | 3.321 | 27.68 | +0.0002 | +0.005 | 16.852 |
| U-MoLT | Fixed 2-loop | 3.280 | 26.58 | 0.0000 | 0.000 | 23.430 |
| U-MoLT | Mixture-of-Loops | 3.280 | 26.58 | +0.0002 | +0.006 | 18.143 |
| U-MoLT | MoL-Hybrid-1 | 3.280 | 26.57 | −0.0002 | −0.004 | 16.053 |
| U-MoLT | MoL-Hybrid-2 | 3.280 | 26.56 | −0.0005 | −0.012 | 16.873 |

MoL-Hybrid decoding reduces total latency with ΔCE −0.0005 to +0.0014 and ΔPPL −0.012 to +0.039. MoLT-KV Hybrid-1/-2 cut time 46.7%/46.5% with ΔPPL +0.039/+0.005; U-MoLT cuts 31.5%/28.0% with PPL −0.004/−0.012. MoL-Hybrid-1 lowest latency for both; MoL-Hybrid-2 lower PPL of the two. MoL decoding takes longer overall than either Hybrid because it processes the prompt sequentially. Table 7 timing study (128-token and 4,096-token prompts, full prefill + 64 decoding steps = 65 predictions) is cut off in this chunk.
