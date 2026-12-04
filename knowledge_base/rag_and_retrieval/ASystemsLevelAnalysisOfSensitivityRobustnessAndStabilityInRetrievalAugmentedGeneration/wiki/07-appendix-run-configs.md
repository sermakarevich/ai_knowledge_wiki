> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix Run Configurations: Role, Chunk, k, Rerank
**In one sentence:** The appendix's representative runs tie the main-paper tradeoff analysis to exact configurations, showing best-EM (run 19/20, EM 0.496), highest-retrieval (run 31, Hit@k 0.850), a retrieval-generation mismatch (run 23, gold 0.818 but EM 0.196), and stable noise-anchor and stability-group numbers.
## Key points
- Runs 19 and 20 (chunk 120, k 3, noise 0) define the best-EM / high-F1 region with identical scores whether rerank is off or on: Hit@k 0.790, gold 0.766, EM 0.496, F1 0.556.
- Run 31 (chunk 140, k 5, rerank off, noise 0) records the highest Hit@k at 0.850 with gold 0.804, yet EM 0.454 and F1 0.524 fall below the best-EM region.
- Run 23 (chunk 120, k 5, rerank off, noise 0) is the highest gold-in-packed / mismatch case: gold 0.818 and Hit@k 0.842 but EM 0.196 and F1 0.242.
- Noise anchor B (run 38: chunk 80, k 5, rerank on, 20% noise) is the strongest noisy run with Hit@k 0.692, gold 0.630, EM 0.394, F1 0.519, ahead of anchors A, C, and D on EM/F1.
- Noise anchor A (run 37: chunk 80, k 2, rerank off, 20% noise) is the weakest noisy run with Hit@k 0.566, gold 0.502, EM 0.324, F1 0.423.
- Stability groups show rerank on/off pairs with identical means: groups A/B (80, k 2, 20% noise, 3 seeds) give EM 0.357 (std 0.0058) and F1 0.456 (std 0.0091), while groups C/D (140, k 5, 20% noise, 3 seeds) give EM 0.381 (std 0.0140) and F1 0.491 (std 0.0108).
---
## Table 8: Representative sensitivity and robustness runs
**Covers:** appendix material: per-run chunk/top-k/rerank configuration tables (Table 8, Runs 19–40)

| Role | Run | Chunk | k | Rerank | Noise | Hit@k | Gold | EM | F1 |
|---|---|---|---|---|---|---|---|---|---|
| Best EM / high F1 region | 19 | 120 | 3 | off | 0 | 0.790 | 0.766 | 0.496 | 0.556 |
| Same region with rerank | 20 | 120 | 3 | on | 0 | 0.790 | 0.766 | 0.496 | 0.556 |
| Highest Hit@k | 31 | 140 | 5 | off | 0 | 0.850 | 0.804 | 0.454 | 0.524 |
| Highest gold-in-packed / mismatch case | 23 | 120 | 5 | off | 0 | 0.842 | 0.818 | 0.196 | 0.242 |
| Noise anchor A at 20% | 37 | 80 | 2 | off | 20 | 0.566 | 0.502 | 0.324 | 0.423 |
| Noise anchor B at 20% | 38 | 80 | 5 | on | 20 | 0.692 | 0.630 | 0.394 | 0.519 |
| Noise anchor C at 20% | 39 | 140 | 2 | on | 20 | 0.592 | 0.608 | 0.394 | 0.508 |
| Noise anchor D at 20% | 40 | 140 | 5 | off | 20 | 0.706 | 0.676 | 0.380 | 0.489 |

Table 8 caption in source: "Representative sensitivity and robustness runs used to connect the appendix to the main-paper tradeoff analysis."

## Table 9: Stability group summary
**Covers:** appendix material: per-run chunk/top-k/rerank configuration tables (Table 9, stability groups A–D)

| Group | Chunk | k | Rerank | Noise | Seeds | EM | EM std | F1 | F1 std |
|---|---|---|---|---|---|---|---|---|---|
| A 80 k2 off | 80 | 2 | off | 20 | 3 | 0.357 | 0.0058 | 0.456 | 0.0091 |
| B 80 k2 on | 80 | 2 | on | 20 | 3 | 0.357 | 0.0058 | 0.456 | 0.0091 |
| C 140 k5 off | 140 | 5 | off | 20 | 3 | 0.381 | 0.0140 | 0.491 | 0.0108 |
| D 140 k5 on | 140 | 5 | on | 20 | 3 | 0.381 | 0.0140 | 0.491 | 0.0108 |

Table 9 caption in source: "Stability group summary from stability master group summary.csv."
