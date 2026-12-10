> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Scaling Laws, Discussion, and Limitations
**In one sentence:** Model Carving moves the quality-vs-compute trade-off inside training by extrapolating each sublayer's own learning curve, removes mostly full sublayers in the first 20% of training yet beats the full-depth model at matched compute, and its limits point to larger scales, cooldown-aware pressure, and dynamic schedules.
## Key points
- Compute-optimal training normally picks one model size per budget before training from loss fits across many runs, while inference-aware fits favor smaller models on more tokens; Carving makes this trade inside one run and per sublayer.
- Carving extrapolates the run's own learning curve with a power-law form of within-run loss laws, instead of setting the trade-off outside the run via a penalty coefficient, target size, routing capacity, or scaling-law fit.
- Most sublayer removals happen during the first 20% of training, yet carved models reach lower loss than the full-depth model at matched training compute.
- Early removal works because Carving removes full sublayers (structured pruning where the architecture matters more than individual weights), gates update smoothly while weights learn, and gates have their own Adam optimizer with pressure as the only sparsity penalty.
- A gate falls only where pressure outweighs its sublayer's contribution, can fall far and rise again, but a zero gate irreversibly removes its sublayer with no return to nonzero.
- Largest tested scales are 2.7B parameters on standard Transformers and 1.3B on looped Transformers, and the percentage of inference compute saved increases with scale.
- Carving gains 10% to 16% less from the cooldown than dense models because pressure assumes fixed LR and is turned off during cooldown; most pruning relies on the prior (gate init and margin ln 20).
- A first dynamic batch-size schedule reached the same final loss as the carved 140M model with 38% fewer updates; future work lists finer granularity, latency/memory-aware pressure, adaptive compute, and carving pretrained models.
---
## Scaling laws and thesis
**Covers:** chunk 08, scaling-laws paragraph (pp. 16)

> "compute-optimal training picks one model size for a budget before training, from loss fits across many runs (Kaplan et al., 2020; Hoffmann et al., 2022), while accounting for inference favors smaller models trained on more tokens (Sardana et al., 2024)."

> "Model Carving makes this trade inside one run and brings it to each sublayer by extrapolating the run's own learning curve (Domhan et al., 2015) with the power-law form of within-run loss laws (Tissue et al., 2025; Luo et al., 2025)."

> "The thesis of Model Carving is to place this in compute versus prediction quality tension within the training itself, which is why one set of fixed settings works at every size and in both model families."

Note: this chunk body contains no compute-multiplier values (k, k*) and no instruct-tuning results, despite the planned page name; only the claims above are present.

## Discussion: why early removal still wins
**Covers:** chunk 08, Section 7 Discussion (p. 16)

> "Carving keeps its lead while removing computation early in training, contrary to pruning."

- Masks learned before/during early training (SNIP, GraSP, SynFlow) often fall short of pruning after training (Frankle et al., 2021), but Carving makes most removals in the first 20% and still beats the full-depth model at matched compute.
- Reason 1 — full sublayers: "akin to structured pruning, for which most of the gain comes from the pruned architecture rather than the individual weights (Liu et al., 2019b)"; Carving "finds this architecture inside the run that trains it."
- Reason 2 — smooth gates: "As in ReZero (Bachlechner et al., 2020), each sublayer writes through a scalar gate. Our pressure pushes every gate toward zero, but a gate falls only where the pressure outweighs its sublayer's contribution, while the rest of the network keeps training."
- Irreversibility rule: "a gate can fall far and rise again, yet only a zero gate removes its sublayer, and no sublayer with a gate value of zero returns to a nonzero gate value (Appendix B.1)."
- Reason 3 — own optimizer: "The gates take a separate Adam step without weight decay, and a normalized write lets the gate alone set the size of each write relative to the stream (Equation 1). Therefore, a gate only adjusts by the loss and the pressure."
- Edge-model claim: "Model Carving offers a compute-efficient solution for building edge models," training smaller models directly rather than pruning/distilling a larger one, "also robust to quantization."

## Limitations and future work
**Covers:** chunk 08, Section 8 Limitations and future work (pp. 17)

### Larger scale
- Explored "2.7B parameters on standard Transformers and 1.3B parameters on looped Transformers"; saved inference-compute percentage "increases with scale (see Section 4.4)"; follow-up is larger scales, longer training, different data.

### Cooldown
- "The pruning pressure forecasts the learning with the assumption of a fixed LR, but we simply turn off the pressure during the cooldown (with intuition being to settle into a minimum)."
- Result: "Model Carving gains 10% to 16% less from the cooldown than dense models do (see Section 5.5)"; future pressure should account for the LR schedule, and pruning during cooldown is worth exploring.

### Initial settings
- "Most of the pruning happens in the first 20% of the training, which indeed relies on the prior. The gate initialization and margin ln 20 are hyperparameters applied at all scales and families."
- Future: uncertainty-aware predictors, dynamic rules allowing re-insertion of pruned sublayers, theoretical derivation of hyperparameters.

### Dynamic batch sizes and learning rate
- Carving alters model size and thus optimal hyperparameters; cites µP (optimal LR stable as width changes) and optimal batch size growing with tokens.
- "We designed a first schedule that increases the batch size during training (Smith et al., 2018; McCandlish et al., 2018), which reached the same final loss of the carved 140M model with 38% fewer updates."

### Granularity and deployment costs
- Currently "prunes entire attention and MLP applications"; method generalizes to "any granular computational component that has a gating mechanism and a fraction of the FLOPs"; future: heads, MLP dims, layer types, device latency/memory in pressure.

### Combining with adaptive computation
- Carving "arrives at a static structure and is not able to adaptively allocate more compute to harder tokens"; token-level methods (halting, early exits, routing) are complementary: Carving first, then allocate per-token compute over sublayers/loops.

### Carving pretrained models
- "All our experiments train from scratch and from a random initialization"; future: add gating plus pruning pressure to prune/fine-tune a pretrained model.

**Covers:** chunk 08-scaling-laws-lastly-compute-optimal-training-pic (scaling-laws paragraph + Sections 7–8, pp. 16–18); planned covers (compute multipliers k/k*, instruct-tuning) are absent from this chunk body.
