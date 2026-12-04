[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Full-depth Model Carving Family Budget (FLOPs)
**In one sentence:** At equal training FLOPs, carved models beat full-depth models on validation bpb at every budget in both Looped and Standard families while using fewer (or, at the largest budget, reallocated) parameters, and the appendix tables quantify this lead across seeds, tuned-model quality, forgetting, cooldown gain, and synthetic tasks.
## Key points
- At equal training FLOPs, carved models lead full-depth models by −0.009 to −0.016 bpb in the Looped family and −0.005 to −0.014 bpb in the Standard family, with compute multipliers k* from 1.10 to 1.32.
- The largest Standard budget (1.2 × 10^20 FLOPs) shows carved at 1,611M params / 0.771 bpb vs full-depth 1,371M / 0.785 bpb, a −0.014 bpb gap.
- Second-seed checks (Table 15) confirm the lead on seed 1 for Standard 140M/370M/1.3B and Looped 140M, with closed-gate counts reported per seed and shared (e.g. Looped 1.3B: 42 / 49 / 39).
- Tuned carved models (Table 16) gain on CORE-22 stable tasks (up to +5.89 points for Looped 1.3B default) and on chat pass@k under nearly equal inference allowance, with paired 95% intervals.
- Carved models forget the same or less than full-depth models after tuning (Table 17), e.g. Standard 2.7B default difference −0.045 [−0.047, −0.043] bpb.
- The final cooldown helps carved models more than full-depth or shallower baselines (Table 18), with carved ratios 0.84–0.90 vs shallower ratios 1.00–1.02.
- On synthetic tasks (Table 19), carved runs keep only 2 sublayers for modular addition (exact match up to 1.000), 4–7 for ListOps, and 11 for S5 composition (exact match 1.000 on all 3 seeds).
---
## Family budget at equal training FLOPs
**Covers:** Family Budget (FLOPs) table: full-depth vs carved params, bpb, gap, k*

| Family | Budget (FLOPs) | Full-depth Params (M) | Full-depth bpb | Carved Params (M) | Carved bpb | Gap (bpb) | k* |
|---|---|---|---|---|---|---|---|
| Looped | 1.2 × 10^19 | 187 | 0.931 | 169 | 0.922 | −0.009 | 1.16 |
| Looped | 3.5 × 10^19 | 441 | 0.868 | 353 | 0.857 | −0.011 | 1.25 |
| Looped | 6.3 × 10^19 | 579 | 0.840 | 494 | 0.826 | −0.014 | 1.31 |
| Looped | 8.2 × 10^19 | 688 | 0.826 | 618 | 0.812 | −0.014 | 1.32 |
| Looped | 1.2 × 10^20 | 951 | 0.807 | 878 | 0.791 | −0.016 | – |
| Standard | 1.2 × 10^19 | 436 | 0.895 | 289 | 0.890 | −0.005 | 1.10 |
| Standard | 3.5 × 10^19 | 632 | 0.838 | 563 | 0.832 | −0.007 | 1.17 |
| Standard | 6.3 × 10^19 | 971 | 0.814 | 816 | 0.806 | −0.009 | 1.20 |
| Standard | 8.2 × 10^19 | 1,073 | 0.802 | 1,043 | 0.792 | −0.010 | 1.25 |
| Standard | 1.2 × 10^20 | 1,371 | 0.785 | 1,611 | 0.771 | −0.014 | – |

## Second carved seeds (Table 15)
**Covers:** Table 15: second-seed leads, closed gates, seed-1 progress

> "Table 15: Second carved seeds. Lead: full-depth minus carved validation bpb at equal training compute, with a 95% block-bootstrap interval over runs of 64 validation sequences, for seed 0 and seed 1. Our count is of closed gates at each completed run's end."

| Pair | Lead, seed 0 | Lead, seed 1 | Closed gates (0 / 1 / shared) | Total | Seed 1 reached |
|---|---|---|---|---|---|
| Standard 140M | 0.0041 [0.0039, 0.0043] | 0.0038 [0.0035, 0.0040] | 5 / 5 / 5 | 32 | the end |
| Standard 370M | 0.0025 [0.0023, 0.0028] | 0.0033 [0.0030, 0.0035] | 9 / 10 / 8 | 40 | the end |
| Standard 1.3B | 0.0026 [0.0022, 0.0030] | 0.0028 [0.0024, 0.0032] | 14 / 13 / 13 | 48 | the end |
| Standard 2.7B | 0.0006 | – | 22 / 22 / 20 | 64 | update 19,600 of 187,311 |
| Looped 140M | 0.0152 [0.0150, 0.0154] | 0.0156 [0.0155, 0.0158] | 11 / 10 / 4 | 128 | the end |
| Looped 370M | 0.0202 | – | 36 / 26 / 20 | 160 | update 15,210 of 21,560 |
| Looped 770M | 0.0197 | – | 32 / 37 / 24 | 160 | update 6,511 of 49,730 |
| Looped 1.3B | 0.0206 | – | 42 / 49 / 39 | 192 | update 25,740 of 78,840 |

## Tuned models: CORE-22 and chat pass@k (Table 16)
**Covers:** Table 16: carved minus full-depth on CORE-22 and chat, equal samples vs nearly equal allowance

> "Table 16: Tuned models: carved minus full-depth with paired 95% intervals, on CORE-22 over the 13 stable tasks (centered points) and on chat pass@k (fraction of problems) at equal samples (16 each) and within the nearly equal inference allowance (16 full-depth samples against 24, 22 or 20 carved)."

| Pair, recipe | Measure | Equal samples (16 each) | Nearly equal allowance |
|---|---|---|---|
| Standard 1.3B, default | CORE-22 (13 stable) | +2.78 [+1.59, +3.93] | |
| | GSM8K | −0.015 [−0.041, +0.010] | +0.036 [+0.008, +0.064] |
| | TriviaQA | +0.007 [+0.002, +0.012] | +0.033 [+0.027, +0.038] |
| | SQuAD | +0.005 [−0.000, +0.011] | +0.023 [+0.018, +0.029] |
| Standard 1.3B, gentler | CORE-22 (13 stable) | +0.68 [−0.29, +1.68] | |
| | GSM8K | +0.014 [−0.009, +0.037] | +0.059 [+0.034, +0.085] |
| | TriviaQA | +0.002 [−0.003, +0.007] | +0.026 [+0.021, +0.032] |
| | SQuAD | +0.009 [+0.004, +0.015] | +0.026 [+0.020, +0.031] |
| Standard 2.7B, default | CORE-22 (13 stable) | +1.57 [+0.57, +2.64] | |
| | GSM8K | +0.019 [−0.006, +0.045] | +0.073 [+0.046, +0.101] |
| | TriviaQA | +0.023 [+0.018, +0.028] | +0.053 [+0.047, +0.058] |
| | SQuAD | −0.006 [−0.010, −0.001] | +0.009 [+0.005, +0.014] |
| Standard 2.7B, gentler | CORE-22 (13 stable) | −0.45 [−1.45, +0.54] | |
| | GSM8K | +0.027 [+0.002, +0.051] | +0.095 [+0.067, +0.123] |
| | TriviaQA | +0.002 [−0.003, +0.006] | +0.028 [+0.022, +0.033] |
| | SQuAD | +0.002 [−0.003, +0.007] | +0.020 [+0.015, +0.025] |
| Looped 1.3B, default | CORE-22 (13 stable) | +5.89 [+4.63, +7.13] | |
| | GSM8K | +0.058 [+0.032, +0.085] | +0.086 [+0.059, +0.114] |
| | TriviaQA | +0.055 [+0.050, +0.060] | +0.072 [+0.066, +0.077] |
| | SQuAD | +0.007 [+0.003, +0.012] | +0.014 [+0.010, +0.019] |
| Looped 1.3B, gentler | CORE-22 (13 stable) | +3.49 [+2.43, +4.57] | |
| | GSM8K | +0.034 [+0.009, +0.060] | +0.070 [+0.042, +0.096] |
| | TriviaQA | +0.041 [+0.036, +0.046] | +0.057 [+0.051, +0.062] |
| | SQuAD | +0.016 [+0.011, +0.020] | +0.024 [+0.019, +0.029] |
| Standard 1.3B, gentler, two epochs | CORE-22 (13 stable) | +1.54 [+0.56, +2.52] | |
| | GSM8K | +0.010 [−0.017, +0.036] | +0.065 [+0.036, +0.094] |
| | TriviaQA | +0.004 [−0.001, +0.009] | +0.028 [+0.022, +0.033] |
| | SQuAD | +0.015 [+0.010, +0.021] | +0.031 [+0.025, +0.037] |

## Forgetting after tuning (Table 17)
**Covers:** Table 17: rise in pretraining validation loss after tuning, carved minus full-depth

> "Table 17: Forgetting: the rise of each model's loss on the pretraining validation window after tuning in bpb, and the difference, carved minus full-depth (negative: the carved model forgets less)."

| Pair | Recipe | Full-depth | Model Carving | Difference |
|---|---|---|---|---|
| Standard 1.3B | default | 0.227 | 0.224 | −0.003 [−0.004, −0.002] |
| Standard 1.3B | gentler | 0.031 | 0.029 | −0.002 |
| Standard 2.7B | default | 0.211 | 0.166 | −0.045 [−0.047, −0.043] |
| Standard 2.7B | gentler | 0.022 | 0.022 | +0.000 |
| Looped 1.3B | default | 0.263 | 0.253 | −0.010 [−0.010, −0.009] |
| Looped 1.3B | gentler | 0.034 | 0.034 | −0.000 |

## Gain of the final cooldown (Table 18)
**Covers:** Table 18: cooldown gain in bpb for full-depth, shallower, and carved models

> "Table 18: Gain of the final cooldown, in bpb."

| Family | Size | Full-depth | Shallower | Ratio | Model Carving | Ratio |
|---|---|---|---|---|---|---|
| Looped | 140M | 0.0807 | 0.0811 | 1.00 | 0.0692 | 0.86 |
| Looped | 370M | 0.0771 | 0.0782 | 1.02 | 0.0653 | 0.85 |
| Looped | 770M | 0.0739 | 0.0756 | 1.02 | 0.0623 | 0.84 |
| Looped | 1.3B | 0.0704 | – | – | 0.0611 | 0.87 |
| Standard | 140M | 0.0734 | 0.0743 | 1.01 | 0.0659 | 0.90 |
| Standard | 370M | 0.0718 | 0.0719 | 1.00 | 0.0615 | 0.86 |
| Standard | 770M | 0.0697 | 0.0699 | 1.00 | 0.0612 | 0.88 |
| Standard | 1.3B | 0.0677 | 0.0690 | 1.02 | 0.0596 | 0.88 |

## Synthetic tasks (Table 19)
**Covers:** Table 19: kept sublayers and exact-match accuracy per seed

> "Table 19: Synthetic tasks. The sublayers each carved run keeps, and its exact match accuracy on the held-out test split."

| Task | Seed | Kept | Kept applications | Test exact match: Carved | Test exact match: Full-depth |
|---|---|---|---|---|---|
| Modular addition | 0 | 2 | attention of loop 3 layer 1 and of loop 4 layer 3 | 0.998 | – |
| Modular addition | 1 | 2 | attention of loop 3 layer 1 and of loop 4 layer 2 | 1.000 | – |
| Modular addition | 2 | 2 | attention of loop 3 layer 1 and of loop 4 layer 2 | 0.764 | – |
| ListOps | 0 | 6 | attention of loop 3 layers 1 and 2 and of loop 4 layers 2 and 3; MLP of loop 4 layers 2 and 3 | 0.861 | 0.851 |
| ListOps | 1 | 4 | attention of loop 3 layers 1 and 2 and of loop 4 layer 3; MLP of loop 4 layer 3 | 0.851 | 0.862 |
| ListOps | 2 | 7 | attention of loop 3 layers 1 and 2 and of loop 4 layers 2 and 3; MLP of loop 3 layer 2 and of loop 4 layers 2 and 3 | 0.868 | 0.800 |
| S5 composition | 0 | 11 | attention of loop 2 layer 1; attention and MLP of loop 3 layers 1 to 3 and of loop 4 layers 2 and 3 | 1.000 | – |
| S5 composition | 1 | 11 | attention of loop 2 layer 2; attention and MLP of loop 3 layers 1 to 3 and of loop 4 layers 2 and 3 | 1.000 | – |
| S5 composition | 2 | 11 | attention of loop 2 layer 1; attention and MLP of loop 3 layers 1 to 3 and of loop 4 layers 2 and 3 | 1.000 | – |

**Covers:** Appendix scaling details: family/budget tables (FLOPs, params, bpb, gap, k*) and supplementary Tables 15–19 (chunk pp. 36–38).
