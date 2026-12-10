> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Table 1: Model Carving Outperforms
**In one sentence:** Table 1 shows carved models beat full-depth, shallower-depth, and distilled baselines trained on the same data and optimizer with lower validation bpb and equal-or-higher CORE-22 at up to 34% fewer inference FLOPs per token.
## Key points
- Each Table 1 row compares four models at matched training compute: full-depth, shallower-depth, carved, and a student distilled from full-depth into the shallower shape (Section 4.3).
- Looped carved models keep 1.00× parameters but cut inference cost to 0.92× (140M), 0.78× (370M), 0.74× (770M), 0.77× (1.3B) versus full-depth, with validation bpb drops of −0.015, −0.020, −0.020, −0.021.
- Standard carved models cut both parameters and inference cost: 0.86×/0.87× (140M), 0.79×/0.80× (370M), 0.78×/0.78× (770M), 0.72×/0.72× (1.3B), 0.66×/0.66× (2.7B), with small bpb gains of −0.004 to −0.001.
- The "change" row compares carved to full-depth as ratios for parameters, sublayers, tokens and FLOPs, differences for bpb, and CORE-22; "k measures the compute multiplier, defined as training compute at which full-depth training reaches the carved loss (see Section 3)."
- Reported compute multipliers k are 1.33–1.71 for looped (1.33, 1.55, 1.62, 1.71) and 1.03–1.07 for standard (1.07, 1.07, 1.05, 1.05, 1.03).
- Figure 2 shows carved 1.3B looped and 2.7B standard families have lower validation bpb than standard models "both at isoFLOP and isoToken."
- At equal inference FLOPs the carved 2.7B standard model draws ~1.5× samples (24 vs 16) and "solves up to 37% more problems on all five tasks" (Table 2); at equal samples both models are "near parity at about two points of one another."
- "On CORE-22, carved models match or outperform both the full-depth and shallower-depth baselines," with "largest gains ... noticeably in looped Transformers"; the standard 1.3B carved model "outscores OPT-1.3B and Pythia-1.4B, whose estimated training costs are 2.8 and 4.6 times its own."
---
## Table 1 setup and definitions
**Covers:** Section 7, Table 1 caption and column definitions

> "Table 1: Model Carving outperforms standard models in loss and downstream evaluations with up to 34% fewer FLOPs per token. Each row compares the full-depth model, a shallower-depth model, the carved model, and a student distilled from the full-depth model into the shallower-depth shape (Section 4.3). Sublayers per token counts the attention and MLP sublayers a token passes through. All train on the same data and optimizer. The change row compares the carved model with the full-depth model, namely the ratios for parameters, sublayers, tokens and FLOPs, differences for bpb, and CORE-22. k measures the compute multiplier, defined as training compute at which full-depth training reaches the carved loss (see Section 3). Finally, Table 14 gives the compute-optimal multiplier k ∗."

## Looped Transformer rows
**Covers:** Table 1, Looped Transformer 140M / 370M / 770M / 1.3B rows

| Model | Params (M) | Sublayers per token | Tokens (B) | Training FLOPs | Inference GFLOPs/token | Val. bpb | Equal-token bpb | CORE-22 | k |
|---|---|---|---|---|---|---|---|---|---|
| 140M full-depth | 151 | 128 / 128 | 7.6 | 3.14 × 10^19 | 1.18 | 0.899 | 0.983 | 18.9 | — |
| shallower (15) | 144 | 120 / 128 | 8.0 | 3.14 × 10^19 | 1.11 | 0.900 | — | 18.9 | — |
| distilled | 144 | 120 / 128 | 8.0 | 3.14 × 10^19 | 1.11 | 0.915 | — | 17.9 | — |
| carved | 151 | 117 / 128 | 7.9 | 3.13 × 10^19 | 1.09 | 0.883 | 0.958 | 19.9 | 1.33 |
| change | 1.00× | 0.91× | 1.04× | 1.000× | 0.92× | −0.015 | −0.025 | +1.1 | — |
| 370M full-depth | 375 | 160 / 160 | 18.8 | 1.92 × 10^20 | 3.04 | 0.808 | 0.888 | 25.7 | — |
| shallower (15) | 296 | 120 / 160 | 24.7 | 1.92 × 10^20 | 2.31 | 0.816 | — | 24.6 | — |
| distilled | 296 | 120 / 160 | 24.7 | 1.92 × 10^20 | 2.31 | 0.828 | — | 23.8 | — |
| carved | 375 | 124 / 160 | 22.6 | 1.92 × 10^20 | 2.36 | 0.788 | 0.860 | 28.5 | 1.55 |
| change | 1.00× | 0.78× | 1.21× | 1.000× | 0.78× | −0.020 | −0.028 | +2.7 | — |
| 770M full-depth | 802 | 160 / 160 | 40.1 | 8.46 × 10^20 | 6.47 | 0.743 | 0.820 | 31.1 | — |
| shallower (15) | 622 | 120 / 160 | 53.0 | 8.46 × 10^20 | 4.89 | 0.750 | — | 29.3 | — |
| carved | 802 | 118 / 160 | 52.1 | 8.46 × 10^20 | 4.76 | 0.723 | 0.793 | 33.5 | 1.62 |
| change | 1.00× | 0.74× | 1.30× | 1.000× | 0.74× | −0.020 | −0.027 | +2.3 | — |
| 1.3B full-depth | 1,309 | 192 / 192 | 65.4 | 2.25 × 10^21 | 10.67 | 0.704 | 0.776 | 35.2 | — |
| shallower (18) | 1,007 | 144 / 192 | 86.7 | 2.25 × 10^21 | 8.05 | 0.710 | — | 33.1 | — |
| carved | 1,309 | 147 / 192 | 82.7 | 2.25 × 10^21 | 8.17 | 0.683 | 0.751 | 36.0 | 1.71 |
| change | 1.00× | 0.77× | 1.26× | 1.000× | 0.77× | −0.021 | −0.025 | +0.8 | — |

## Standard Transformer rows
**Covers:** Table 1, Standard Transformer 140M / 370M / 770M / 1.3B / 2.7B rows

| Model | Params (M) | Sublayers per token | Tokens (B) | Training FLOPs | Inference GFLOPs/token | Val. bpb | Equal-token bpb | CORE-22 | k |
|---|---|---|---|---|---|---|---|---|---|
| 140M full-depth | 151 | 32 / 32 | 7.6 | 9.12 × 10^18 | 0.35 | 0.926 | 1.005 | 15.7 | — |
| shallower (13) | 130 | 26 / 32 | 8.9 | 9.12 × 10^18 | 0.30 | 0.931 | — | 16.0 | — |
| distilled | 130 | 26 / 32 | 8.9 | 9.12 × 10^18 | 0.30 | 0.947 | — | 14.2 | — |
| carved | 130 | 27 / 32 | 8.3 | 9.11 × 10^18 | 0.31 | 0.922 | 0.996 | 16.5 | 1.07 |
| change | 0.86× | 0.84× | 1.09× | 0.999× | 0.87× | −0.004 | −0.009 | +0.8 | — |
| 370M full-depth | 375 | 40 / 40 | 18.8 | 5.28 × 10^19 | 0.84 | 0.835 | 0.910 | 22.1 | — |
| shallower (15) | 296 | 30 / 40 | 24.0 | 5.28 × 10^19 | 0.66 | 0.843 | — | 22.0 | — |
| distilled | 296 | 30 / 40 | 24.0 | 5.28 × 10^19 | 0.66 | 0.855 | — | 19.8 | — |
| carved | 296 | 31 / 40 | 22.8 | 5.28 × 10^19 | 0.67 | 0.832 | 0.903 | 22.0 | 1.07 |
| change | 0.79× | 0.78× | 1.22× | 1.000× | 0.80× | −0.003 | −0.007 | −0.0 | — |
| 770M full-depth | 802 | 40 / 40 | 40.1 | 2.27 × 10^20 | 1.74 | 0.769 | 0.842 | 26.7 | — |
| shallower (15) | 622 | 30 / 40 | 51.9 | 2.27 × 10^20 | 1.35 | 0.778 | — | 26.3 | — |
| distilled | 622 | 30 / 40 | 51.9 | 2.27 × 10^20 | 1.35 | 0.789 | — | 25.3 | — |
| carved | 622 | 31 / 40 | 50.1 | 2.27 × 10^20 | 1.37 | 0.767 | 0.836 | 27.2 | 1.05 |
| change | 0.78× | 0.78× | 1.25× | 1.000× | 0.78× | −0.002 | −0.006 | +0.5 | — |
| 1.3B full-depth | 1,309 | 48 / 48 | 65.4 | 5.93 × 10^20 | 2.82 | 0.729 | 0.800 | 29.8 | — |
| shallower (17) | 956 | 34 / 48 | 89.9 | 5.93 × 10^20 | 2.06 | 0.739 | — | 29.3 | — |
| distilled | 956 | 34 / 48 | 89.9 | 5.93 × 10^20 | 2.06 | 0.749 | — | 29.7 | — |
| carved | 940 | 34 / 48 | 89.3 | 5.93 × 10^20 | 2.03 | 0.727 | 0.794 | 31.2 | 1.05 |
| change | 0.72× | 0.71× | 1.37× | 1.000× | 0.72× | −0.003 | −0.006 | +1.5 | — |
| 2.7B full-depth | 2,642 | 64 / 64 | 132.1 | 2.36 × 10^21 | 5.62 | 0.676 | 0.745 | 36.0 | — |
| shallower (21) | 1,777 | 42 / 64 | 196.6 | 2.36 × 10^21 | 3.77 | 0.689 | — | 34.4 | — |
| carved | 1,751 | 42 / 64 | 196.4 | 2.36 × 10^21 | 3.74 | 0.675 | 0.741 | 37.0 | 1.03 |
| change | 0.66× | 0.66× | 1.49× | 1.000× | 0.66× | −0.001 | −0.004 | +1.0 | — |

Note from chunk text: "the shallower-depth model ends with higher loss and a lower CORE-22 score than the carved model at all scales and across seeds (Table 1)."

## Figure 2: isoFLOP and isoToken comparison
**Covers:** Figure 2 caption and panels (a)–(d)

> "Figure 2: Model Carving produces models with lower loss than standard models when compared both at isoFLOP and isoToken. Validation bpb of the 1.3B looped family and 2.7B standard family against training FLOPs (a, b) and training tokens (c, d). Panels (c, d) end where the full-depth run starts its cooldown. The title signifies the parameter number of the model Model Carving started from. The number at the end of each line is the model's inference GFLOPs per token."

Panels per chunk: "(a) Looped, from 1.3B", "(b) Standard, from 2.7B", "(c) Looped, from 1.3B", "(d) Standard, from 2.7B"; x-axes "Training FLOPs (×10^20)" for (a, b) and "Training tokens (×10^9)" for (c, d); y-axis "Validation BPB"; legend entries "Full-depth", "Shallower", "Carving", "Cooldown start", "Numbers at line ends: inference GFLOPs per token".

## Table 2: generative tasks at equal inference
**Covers:** Table 2 caption, header, and pass@k values

> "Table 2: At equal inference FLOPs, the carved 2.7B model solves more problems on all five generative tasks. Fraction of problems solved by at least one of k samples (pass@k) at temperature 0.7, for the standard 2.7B full-depth model versus standard 2.7B carved model. The full-depth model draws 16 samples per problem, whereas the carved model draws 16 (equal samples) or 24, which cost about the same inference FLOPs as the full-depth model's 16 because each carved token costs 0.66 times as much."

| Task | Full-depth (16) | Carving equal samples (16) | Difference | Carving nearly equal allowance (24) | Difference |
|---|---|---|---|---|---|
| GSM8K | 0.284 | 0.300 | +0.016 [−0.009, 0.040] | 0.375 | +0.091 [0.064, 0.118] |
| MATH-500 | 0.142 | 0.152 | +0.010 [−0.021, 0.039] | 0.194 | +0.052 [0.018, 0.086] |
| TriviaQA | 0.413 | 0.391 | −0.022 [−0.029, −0.016] | 0.429 | +0.016 [0.009, 0.022] |
| SQuAD | 0.624 | 0.623 | −0.001 [−0.007, 0.005] | 0.649 | +0.025 [0.019, 0.032] |
| LAMBADA | 0.765 | 0.750 | −0.015 [−0.024, −0.006] | 0.782 | +0.018 [0.008, 0.027] |

Supporting text: "On generative tasks, we evaluate both the setting of equal-samples and equal-inference, where given the full-depth model's inference cost, equal-inference means the carved 2.7B standard model can draw approximately 1.5 times as many samples per problem. Therefore, it solves up to 37% more problems on all five tasks at equal-inference (Table 2). We also report equal samples, within which both models perform near parity at about two points of one another."

## Downstream CORE-22 and released-model comparisons
**Covers:** Section 7 downstream paragraphs (CORE-22, released models)

- "Carved models perform better on downstream tasks. On CORE-22, carved models match or outperform both the full-depth and shallower-depth baselines. The largest gains are noticeably in looped Transformers (Table 1; Appendix E)."
- "Carved models beat released models trained with several times their compute. We rescore publicly released models with our own evaluation harness, and find that carved models have higher downstream performance than released models trained with significantly more compute (above 800B tokens, otherwise explicitly labeled in Figure 3). The standard 1.3B carved model outscores OPT-1.3B and Pythia-1.4B, whose estimated training costs are 2.8 and 4.6 times its own, with fewer inference FLOPs than either, and the 2.7B carved model outscores the larger Delphi-3.4B (Appendix E contains all comparisons)."

**Covers:** Section 7 / Table 1 caption, Table 1 looped + standard rows, Figure 2 caption, Table 2 caption and values, downstream CORE-22 and released-model paragraphs (chunk pp. 8–9)
