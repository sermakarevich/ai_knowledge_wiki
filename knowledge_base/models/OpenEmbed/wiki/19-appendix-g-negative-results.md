[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Negative Results and Vision-Tower Swap (Appendix G)
**In one sentence:** Five stage-2 tweaks were tried and all discarded because none helped, and swapping vision towers between models showed each model works best with its own co-adapted vision tower.
## Key points
- Five stage-2 changes were tested on the recipe ladder (4,753 steps) and discarded: four lowered the image mean, and none beat the baseline by more than two standard errors.
- Adding a queue of 8,192 earlier positives as extra negatives hurt: −0.42 image points (SE 0.21) and −0.35 VisDoc points (SE 0.13).
- Doubling pairs per step from 2,048 to 4,096 hurt: −0.26 image (SE 0.24) and −0.05 VisDoc (SE 0.13).
- Masking in-batch candidates scored above the positive by the teacher was flat: +0.01 image (SE 0.13) and +0.01 VisDoc (SE 0.10).
- Using the 9B teacher on every set (vs. the step before decoupled KL) gave −0.66 image (SE 0.49) and +0.30 VisDoc (SE 0.30) — noisy, not a win.
- Allowing document pages up to 2,048 visual tokens gave −0.08 image (SE 0.11) and +0.12 VisDoc (SE 0.11) — also no win.
- With a frozen vision tower, swapping WeMM-Embedding-2B's vision weights into the first-recipe model added +0.56 image points (SE 0.16), while putting the base tower into WeMM-2B dropped its score by 0.67 — motivating vision-tower adaptation in the final recipe.
- After adaptation, swapping hurts both ways: final model with WeMM-2B's tower scores 78.56 vs. 79.04 native (−0.48, SE 0.24), and WeMM-2B with the final model's tower scores 79.41 vs. 79.70 native (−0.29, SE 0.20).
---
## G.1 Changes that did not help
**Covers:** Appendix G.1, Table S16 (stage-2 discarded modifications, 4,753-step recipe ladder)

Table S16 reports score changes (delta with paired standard errors) on MMEB-V2 Image (36 tasks) and VisDoc (24 tasks, where evaluated), relative to the decoupled-KL step unless noted:

| Change relative to stage-2 ladder reference | Δ Image (SE) | Δ VisDoc (SE) |
|---|---|---|
| Queue of 8,192 earlier positives as extra negatives | −0.42 (0.21) | −0.35 (0.13) |
| 4,096 pairs per step instead of 2,048 | −0.26 (0.24) | −0.05 (0.13) |
| Mask in-batch candidates scored above the positive by the teacher | +0.01 (0.13) | +0.01 (0.10) |
| The 9B teacher on every set (ref.: step prior to decoupled KL) | −0.66 (0.49) | +0.30 (0.30) |
| Document pages up to 2,048 visual tokens (same ref.) | −0.08 (0.11) | +0.12 (0.11) |

The chunk's summary of this table: across five candidates, four lowered the image mean and none improved it by more than two standard errors (hyperparameter sweeps appear in Tabs. S11 and S14).

## G.2 Swapping the vision tower
**Covers:** Appendix G.2, Table S17 (training-free vision-tower exchange)

Because the first-recipe model and WeMM-Embedding-2B share the Qwen3.5 vision architecture, their vision weights (24 blocks plus the merger) can be exchanged without retraining.

Frozen-tower result: swapping WeMM-2B's vision tower into the frozen-tower first-recipe model adds +0.56 image points (SE 0.16), whereas placing the frozen base tower into WeMM-2B drops its score by 0.67 — motivating vision-tower adaptation in the final recipe.

After adaptation, cross-model swapping degrades accuracy in both directions, and each model performs best with its co-adapted vision tower:
- Final (adapted) model with WeMM-2B's vision weights: 78.56 vs. 79.04 native (0.48 lower, SE 0.24), suggesting co-adaptation between the language-model adapters and their paired visual features.
- WeMM-2B with the final model's vision weights: 79.41 vs. 79.70 native (−0.29, paired SE 0.20).

Table S17 (paired evaluations use the same two GPUs with batch size 4 for every task; the same final OpenEmbed-2B checkpoint scores 79.04 here versus 79.07 in the main evaluation, which uses different hardware and batch sizes):

| Model | CLS | VQA | RET | GRD | Overall |
|---|---|---|---|---|---|
| first-recipe model (ours; frozen base vision tower) | 73.2 | 77.6 | 77.5 | 95.7 | 78.34 |
| first-recipe model with WeMM-2B's vision tower and merger | 74.5 | 78.0 | 77.6 | 96.1 | 78.90 |
| WeMM-2B with the base vision tower and merger | 73.6 | 79.0 | 78.8 | 93.5 | 79.03 |
| final model (ours; trained vision tower) | 74.0 | 77.8 | 78.2 | 97.3 | 79.04 |
| final model with WeMM-2B's vision tower and merger | 74.1 | 77.5 | 77.6 | 95.2 | 78.56 |
| WeMM-2B with the final model's vision tower and merger | 74.1 | 79.3 | 78.8 | 95.0 | 79.41 |
| WeMM-Embedding-2B | 74.7 | 79.3 | 79.4 | 94.3 | 79.70 |
