[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix Additional Results — Lead of Carving, Seeds, Tuning, Cooldown
**In one sentence:** This chunk reports appendix robustness checks showing carved models keep their lead under quantization, across second seeds, on CORE-22/stable-13 and pass@k tasks, after instruct tuning, but gain 10–16% less than full-depth models from the final cooldown and weight averaging.
## Key points
- Quantization robustness (Figure 14) is measured as full-depth bpb minus carved bpb at the same weight precision for looped and standard Transformers, with 95% intervals over runs of 64 validation sequences; models were originally trained in 16 bits and tested at 16/8/6/5/4/3 bits per weight.
- One long-trained run gives the full-depth model about 191 tokens per parameter, yet it ends at 0.853 bits per byte versus the carved model at 0.836 with 28 of 128 applications removed.
- Second carved seeds (Table 15) are stable: in the standard family the two seeds remove nearly the same sublayers, and in the looped family the three larger pairs share most of the smaller set.
- Instruct tuning (Tables 16–17) preserves paired differences (Table 16, including the standard 1.3B pair tuned for two epochs), but tuning raises pretraining-validation loss by 0.17–0.26 bits per byte with the default recipe and by 0.02–0.03 with the gentler recipe.
- CORE-22 / stable-13 differences (Table 7, paired 95% intervals over items, 2,000 replicates) favor carving in most cells, e.g. looped 370M +2.75 [+1.76, +3.79] / +4.12 [+2.98, +5.25] and looped 770M +2.33 [+1.21, +3.48] / +3.83 [+2.75, +4.93], while standard 370M is ~0 (−0.04 [−1.07, +0.95] / +0.12 [−0.97, +1.22]).
- Pass@k at temperature 0.7 within the full-depth model's inference allowance (Table 8, paired 95% intervals over problems; 8/8 samples at 140M, 8/10 at larger sizes) favors looped carved models, e.g. 1.3B GSM8K +0.066 [+0.047, +0.084], SQuAD +0.047 [+0.041, +0.052], LAMBADA +0.052 [+0.044, +0.060].
- Cooldown helps carved models less (Table 18, Figure 15): the carved model gains 10% to 16% less than its full-depth model at every size in both families while the shallower-depth model gains as much as full-depth; 100-update cooldowns from saves at 3,960/4,680/5,400 remove 0.90–0.91× as much loss from carved (standard 140M) as from full-depth, and final cooldowns remove 0.90× as much.
---
## Quantization robustness (Figure 14)
**Covers:** Appendix additional results: per-scale carving lead figures (Figure 14)

Verbatim caption:

> Figure 14: How robust Model Carving is under weight quantization. Full-depth bpb minus carved bpb at the same weight precision, for (a) looped and (b) standard Transformers, with 95% intervals over runs of 64 validation sequences. We trained originally in 16 bits.

- Metric: "Full-depth bpb minus carved bpb at the same weight precision".
- Panels: "(a) looped and (b) standard Transformers".
- Uncertainty: "95% intervals over runs of 64 validation sequences".
- Training precision: "We trained originally in 16 bits."
- X-axis: "Bits per weight" with ticks 16, 8, 6, 5, 4, 3 (both panels).
- Y-axis: "Lead of Carving (bpb)" with ticks 0.02, 0.01, 0, −0.004/−0.008; series labels 140M, 370M, 770M, 1.3B, 2.7B.

## Long-training note
**Covers:** Appendix additional results: per-scale carving lead figures (overtraining fragment)

- Verbatim: "run) gives the full-depth model about 191 tokens per parameter, yet it ends at 0.853 bits per byte versus the carved model at 0.836 with 28 of 128 applications removed."

## Seeds (Section I)
**Covers:** Appendix additional results: per-scale carving lead figures (Seeds)

Verbatim:

> I Seeds
>
> We trained second carved seeds to evaluate whether Model Carving's learned topologies and advantage remain stable across seeds (Table 15). In the standard family the two seeds remove nearly the same sublayers, and in the looped family the three larger pairs share most of the smaller set.

## Instruction tuning (Section J)
**Covers:** Appendix additional results: per-scale carving lead figures (Instruction tuning)

Verbatim:

> J Instruction tuning
>
> Table 16 shows the paired intervals of the instruct tuned models' differences and the standard 1.3B pair tuned for two epochs. Tuning also increases each model's loss on the pretraining validation window (Table 17) by 0.17 to 0.26 bits per byte with the default recipe, and by 0.02 to 0.03 with the gentler recipe.

## CORE-22 and stable-13 differences (Table 7)
**Covers:** Appendix additional results: per-scale carving lead figures (Table 7)

Verbatim caption: "Table 7: CORE-22 and stable-13 differences with paired 95% intervals over items (2,000 replicates)."

| Family | Size | CORE-22 | Stable-13 |
|---|---|---|---|
| Looped | 140M | +1.06 [−0.03, +2.13] | +1.54 [+0.33, +2.73] |
| Looped | 370M | +2.75 [+1.76, +3.79] | +4.12 [+2.98, +5.25] |
| Looped | 770M | +2.33 [+1.21, +3.48] | +3.83 [+2.75, +4.93] |
| Looped | 1.3B | +0.84 [−0.26, +1.98] | +3.52 [+2.54, +4.51] |
| Standard | 140M | +0.76 [−0.24, +1.81] | +1.09 [−0.10, +2.28] |
| Standard | 370M | −0.04 [−1.07, +0.95] | +0.12 [−0.97, +1.22] |
| Standard | 770M | +0.45 [−0.52, +1.46] | +0.09 [−0.96, +1.22] |
| Standard | 1.3B | +1.46 [+0.36, +2.51] | +0.43 [−0.56, +1.39] |
| Standard | 2.7B | +0.99 [−0.07, +2.06] | +0.35 [−0.64, +1.33] |

## Pass@k of looped pairs (Table 8)
**Covers:** Appendix additional results: per-scale carving lead figures (Table 8)

Verbatim caption: "Table 8: Pass@k (temperature 0.7) of the looped pairs within the full-depth model's inference allowance as a fraction of problems, with paired 95% intervals over problems."

Samples (full-depth / carved): 8/8 (140M); 8/10 (370M, 770M, 1.3B).

| Task | Looped 140M | Looped 370M | Looped 770M | Looped 1.3B |
|---|---|---|---|---|
| GSM8K | +0.011 [−0.003, +0.025] | +0.020 [+0.004, +0.037] | +0.026 [+0.009, +0.044] | +0.066 [+0.047, +0.084] |
| MATH-500 | +0.007 [−0.007, +0.021] | +0.011 [−0.005, +0.029] | −0.012 [−0.031, +0.006] | +0.030 [+0.009, +0.051] |
| TriviaQA | +0.009 [+0.006, +0.013] | +0.035 [+0.031, +0.039] | +0.069 [+0.065, +0.074] | +0.044 [+0.040, +0.049] |
| SQuAD | +0.046 [+0.040, +0.052] | +0.056 [+0.050, +0.062] | +0.063 [+0.058, +0.069] | +0.047 [+0.041, +0.052] |
| LAMBADA | +0.019 [+0.010, +0.028] | +0.056 [+0.047, +0.065] | +0.058 [+0.050, +0.067] | +0.052 [+0.044, +0.060] |

## Cooldown and weight averaging (Section K, Figure 15)
**Covers:** Appendix additional results: per-scale carving lead figures (Cooldown, Figure 15)

Verbatim text:

> K Cooldown
>
> Table 18 gives the gain of the final cooldown for every model. The carved model gains 10% to 16% less than its full-depth model at every size in both families, and the shallower-depth model gains as much as the full-depth model. We searched the shape of the cooldown, but it does not change the gain.
> We find that Model Carving's smaller cooldown gain is present at every point of the constant-rate LR phase, not only at the end (Figure 15a): 100-update cooldowns from three saves of the standard 140M pair remove 0.90 to 0.91 times as much loss from the carved model as from the full-depth model, and the final cooldowns remove 0.90 times as much. Averaging weights along the constant-rate trajectory also removes less loss from the carved model in the same way (Figure 15b).

Verbatim caption:

> Figure 15: Cooldown and weight averaging helps the carved model less than non-carved models (140m) (a) Validation loss decrease from a linear decay of the learning rate to zero (100 updates) at updates 3,960, 4,680 and 5,400, and the final cooldowns. (b) Loss decrease by averaging weights at the peak learning rate. From each of the checkpoint updates above, we train for 200 more updates at the peak rate and average 20 copies, each 10 updates apart. The ratio above each pair is the carved value divided by full-depth value.

- Panel (a) cooldown ratios (carved ÷ full-depth, standard 140M): 0.91× (from 3,960), 0.91× (from 4,680), 0.90× (from 5,400), 0.90× (final); y-axis "Loss removed (bits per byte)" 0–0.08.
- Panel (b) weight-averaging ratios shown above pairs: 0.96×, 0.94×, 0.91× (from 3,960 / 4,680 / 5,400).
- Protocol (b): "From each of the checkpoint updates above, we train for 200 more updates at the peak rate and average 20 copies, each 10 updates apart."
- Trailing fragment in chunk: Table 9 header — "Table 9: CORE-22, training compute, and inference cost of the models in Figure 3. "proxy" marks an estimate that assumes a 2,048-token context. Inference cost is whole-model FLOPs per byte at the average generation context." (values not in this chunk).
