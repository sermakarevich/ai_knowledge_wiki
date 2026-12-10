> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix H: Compute Use for Harnesses
**In one sentence:** Base-model harness comparisons measure mean generated tokens per trajectory, showing RSA uses far more test-time compute than RC, CoT, or untrained LOrE because of parallel sampling, while compute-matched scaling curves for LOrE-MidT and LOrE-RL are shown in Figure 7.
## Key points
- The section records the mean number of tokens generated per trajectory for the various harness experiments.
- Base-model (no training) results are recorded in Table 9, while compute-matched scaling curves for `LOrE`-MidT and `LOrE`-RL models are shown in Figure 7.
- RSA consumes significantly more compute than other untrained harnesses, due to its parallel-sampling nature.
- RC, RSA and `LOrE` all use up to eight exploration turns; for RSA, (N, K, T) = (4, 2, 8).
- Token counts include RC reasoning and summary completions, and RSA population and final-aggregation completions.
- Untrained `LOrE` consumes less test-time compute than RC and RSA primarily due to premature termination of trajectories.
- Across all four base models, median RSA tokens per ArxivMath trajectory range from 628,908 to 1,377,396, versus 127,439–387,780 for RC and 116,342–541,769 for untrained `LOrE`.
---
## What is measured
**Covers:** Appendix H — Compute Use for Harnesses

This section records realized test-time compute as generated tokens per trajectory for the harness experiments, covering base-model comparisons and compute-matched scaling for trained `LOrE` models.

> "In this section, we record the mean number of tokens generated per trajectory for our various harness experiments. Results for base models (no training) are recorded in Table 9, while the compute-matched scaling curves for our `LOrE`-MidT and `LOrE`-RL models are shown in Figure 7. RSA consumes significantly more compute than other untrained harnesses, due to its parallel-sampling nature."

No figure file for Figure 7 is referenced by filename in this chunk, so no figure is embedded here.

## Table 9 — Median (mean) realized generated tokens per ArxivMath trajectory
**Covers:** Appendix H, Table 9 (base-model comparisons in Table 1)

> "Median (mean) realized generated tokens per ArxivMath trajectory for the base-model comparisons in Table 1. RC, RSA and `LOrE` all use up to eight exploration turns. For RSA, we use (N, K, T) = (4, 2, 8). Token counts include RC reasoning and summary completions, and RSA population and final-aggregation completions. Untrained `LOrE` consumes less test-time compute than RC and RSA primarily due to premature termination of trajectories."

| Model | CoT | RC | RSA | `LOrE` (no training) |
|---|---|---|---|---|
| Qwen3.5-9B | 66,109 (68,142) | 306,992 (304,561) | 1,115,932 (1,077,623) | 146,007 (177,461) |
| Qwen3.5-122B-A10B | 53,280 (57,679) | 223,437 (207,552) | 715,289 (728,738) | 116,342 (133,350) |
| DeepSeek-V4-Flash | 29,101 (31,960) | 127,439 (131,418) | 628,908 (665,130) | 213,702 (312,771) |
| Inkling-2-Small | 58,800 (120,300) | 387,780 (451,065) | 1,377,396 (1,512,080) | 541,769 (886,123) |
