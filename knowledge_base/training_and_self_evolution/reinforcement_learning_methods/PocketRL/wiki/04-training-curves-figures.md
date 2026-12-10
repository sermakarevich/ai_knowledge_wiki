> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Training Curves, Ablations, and Accuracy Results
**In one sentence:** Learning curves, ablations, and Table 3 show ActGRA matching or beating Dense and LoGRA on math accuracy while using less memory, lower cost, and less training time.
## Key points
- Figure 4 reports Avg@8 accuracy on MATH-500 and the mean of six mathematics test sets for Qwen2.5-Math-1.5B and Qwen2.5-Math-7B, with lines as mean over three seeds and shaded regions as one standard error.
- Figure 5 on Qwen2.5-Math-1.5B compares (a) gradient retention by compression method across rank r 16–512, (b) MATH-500 accuracy for Gradient SVD, Activation SVD, ActGRA, LoGRA, and ActGRA with random basis, and (c) MATH-500 accuracy for BF16 + 4-bit remainder, BF16 + 8-bit remainder, FP32 master weights, and BF16.
- On 1.5B, ActGRA averages 32.9 (0.2)% vs LoGRA 32.5 (0.2)% and Dense 30.3 (0.2)%, with MATH-500 70.0 (0.5)%, 15.8 GiB peak memory, $5.31 cost, and 8.2 h train time.
- On 7B, ActGRA averages 43.0 (0.2)% vs LoGRA 41.8 (0.3)% and Dense 40.1 (0.7)%, with MATH-500 79.9 (0.6)%, 22.5 GiB peak memory, $4.71 cost, and 7.3 h train time.
- On Qwen3.8-27B, ActGRA reaches 64.7 (0.3)% average and 94.3 (0.4)% on MATH-500, with $23.53 cost, 31.1 GiB memory, and 9.1 h train time.
- The paper concludes PocketRL allows training a 7B model at less than 9% of the training cost of comparable models and cuts the cost of each training step for a 27B model by more than 77%.
- Related work uses Dr. GRPO as the main algorithm, compares against Oat, verl, OpenRLHF, TRL, and LoGRA, and defines ActGRA as QR factorization of random linear combinations of layer activations.
---
## Figure 4: Learning curves
**Covers:** Figure 4 caption and axes (Update step 0–500; accuracy scales 25–75 and 0–500 ranges in extracted text)

> "Figure 4: Learning curves. Avg@8 accuracy on (a, c) MATH-500 and (b, d) the mean of all six mathematics test sets for Qwen2.5-Math-1.5B (top) and Qwen2.5-Math-7B (bottom). Lines show the mean over three seeds; shaded regions show one standard error."

- Series listed in chunk text: ActGRA, LoGRA, Dense.
- X-axis: Update step; y-axis: Avg@8 accuracy.

## Figure 5: Analysis and ablations
**Covers:** Figure 5 caption and panels (a)–(c) on Qwen2.5-Math-1.5B

> "Figure 5: Analysis and ablation studies of ActGRA and the quantized rounding remainder on Qwen2.5-Math-1.5B. (a) Gradient retention by different gradient compression methods. (b) MATH-500 avg@8 accuracy during training with different gradient compression methods. (c) MATH-500 avg@8 accuracy during training with different weight formats."

- (a) Gradient retention: Gradient retention ratio (%) vs Rank r (16, 32, 64, 128, 256, 512).
- (b) Projection basis: MATH-500 avg@8 (%) vs Update step 100–500 for Gradient SVD (upper bound), Activation SVD (reference), ActGRA, LoGRA, and ActGRA with random basis.
- (c) Weight format: MATH-500 avg@8 (%) vs Update step 100–500 for BF16 + 4-bit remainder, BF16 + 8-bit remainder, FP32 master weights, and BF16.

## Table 3: Accuracy on test sets
**Covers:** Table 3 caption and all rows (avg@8 % as mean (standard error) over three seeds at last step)

> "Table 3: Accuracy on test sets. We report avg@8 accuracy (%) as the mean (standard error) over three training seeds at the last step. The Dense, LoGRA and ActGRA rows are trained in PocketRL. We also evaluate released models trained from the same base model. Mem. refers to peak memory. Details on cost estimation can be found in Appendix C.3."

| Method | Math 500 | AIME 2024 | AIME 2025 | AMC 2023 | Minerva Math | Olympiad Bench | Average | Est. Cost (USD) | Mem. (GiB) | Train time (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-Math-1.5B Base | 21.9 | 2.5 | 1.7 | 16.3 | 5.4 | 12.6 | 10.0 | – | – | – |
| Dense | 64.5 (0.3) | 13.2 (0.9) | 5.7 (0.6) | 44.5 (0.4) | 24.8 (0.3) | 29.3 (0.2) | 30.3 (0.2) | 6.53 | 25.6 | 10.1 |
| LoGRA | 69.2 (0.4) | 12.1 (2.1) | 7.6 (0.5) | 45.2 (0.6) | 27.7 (0.5) | 32.8 (0.2) | 32.5 (0.2) | 5.66 | 27.4 | 8.8 |
| ActGRA | 70.0 (0.5) | 10.8 (0.7) | 8.5 (0.8) | 47.5 (0.7) | 27.1 (0.3) | 33.8 (0.4) | 32.9 (0.2) | 5.31 | 15.8 | 8.2 |
| Oat-Zero [3] | 71.3 | 19.2 | 7.1 | 53.4 | 29.9 | 34.3 | 35.9 | 99 | – | – |
| ExGRPO [21] | 66.8 | 10.4 | 10.8 | 38.4 | 25.3 | 30.9 | 30.4 | 689 | – | – |
| Mean | 69.0 | 14.8 | 9.0 | 45.9 | 27.6 | 32.6 | 33.2 | 394 | – | – |
| Qwen2.5-Math-7B Base | 30.2 | 10.8 | 2.5 | 20.0 | 7.2 | 9.5 | 13.4 | – | – | – |
| Dense | 76.1 (0.4) | 22.2 (1.6) | 9.3 (0.9) | 60.6 (1.6) | 33.7 (0.6) | 38.7 (0.2) | 40.1 (0.7) | 46.42 | 74.5 | 7.8 |
| LoGRA | 77.6 (0.4) | 24.4 (1.0) | 11.7 (0.4) | 61.7 (0.7) | 34.8 (0.8) | 40.6 (0.6) | 41.8 (0.3) | 7.93 | 31.3 | 12.3 |
| ActGRA | 79.9 (0.6) | 23.9 (2.2) | 12.5 (0.9) | 63.2 (1.3) | 36.4 (0.5) | 42.0 (0.5) | 43.0 (0.2) | 4.71 | 22.5 | 7.3 |
| RePO-Zero [22] | 74.1 | 16.7 | 9.6 | 59.7 | 33.0 | 36.9 | 38.3 | 54 | – | – |
| Oat-Zero [3] | 79.4 | 35.4 | 11.2 | 65.6 | 36.4 | 42.1 | 45.0 | 112 | – | – |
| SimpleRL-Zoo [4] | 76.3 | 24.2 | 11.2 | 61.2 | 34.8 | 38.9 | 41.1 | 788 | – | – |
| PRIME-Zero [23] | 80.8 | 18.3 | 15.0 | 59.4 | 40.1 | 41.3 | 42.5 | 1077 | – | – |
| ExGRPO [21] | 82.7 | 25.8 | 15.0 | 63.1 | 38.1 | 46.3 | 45.2 | 944 | – | – |
| GPG-Zero [24] | 72.9 | 23.8 | 10.4 | 63.1 | 33.8 | 37.7 | 40.3 | 613 | – | – |
| Mean | 77.7 | 24.0 | 12.1 | 62.0 | 36.0 | 40.5 | 42.1 | 598 | – | – |
| Qwen3.8-27B Base | 80.8 | 25.8 | 25.4 | 66.6 | 41.2 | 47.4 | 47.9 | – | – | – |
| ActGRA | 94.3 (0.4) | 51.1 (1.9) | 44.3 (0.4) | 86.4 (1.9) | 49.8 (0.7) | 62.5 (0.4) | 64.7 (0.3) | 23.53 | 31.1 | 9.1 |

## Related work context in chunk
**Covers:** Section 4 text as extracted

- RLVR recipe: "GRPO [2] and its use in DeepSeek-R1 [1] made RLVR a common recipe for reasoning models."
- Variants cited: Dr. GRPO revises the objective [3]; SimpleRL-Zoo studies reward design and problem difficulty [4]; DAPO combines changes to clipping, sampling and reward shaping [25]; Thinker trains models to answer in stages [26].
- PocketRL comparison: "We use Dr. GRPO as the main algorithm while investigating different gradient compression methods. We compare PocketRL with public RLVR implementations in Oat [14], verl [15], OpenRLHF [16], TRL [17], and LoGRA [5]."
- Memory-efficient training claims: LoRA/QLoRA train low-rank accumulated update over frozen weights; GaLore uses singular vectors of the gradient; Flora uses resampled random directions; LoGRA uses random projections in RLVR; ActGRA "constructs its projection basis from random combinations of the layer's activations using QR factorization, requiring neither a singular value decomposition nor the full gradient while retaining a large portion of the gradient."
- Low-precision weights: prior work applies stochastic rounding directly to weights, while this work applies it to the quantized rounding remainder; FlashOptim rounds correction to nearest integer and stores in 8 or 16 bits; Bonin uses rounding error to train binary weights.

## Conclusion and AI Use
**Covers:** Sections 5–6 as extracted

> "We presented PocketRL, a low-cost, memory-efficient codebase for RLVR. It combines ActGRA, a novel input-fitted projection method for gradient compression, and a quantized rounding remainder."

> "These significantly reduce the memory usage of RLVR, allowing large models to fit on a few RTX 5090s without CPU offloading."

> "This allows training a 7B model at less than 9% of the training cost of comparable models and cuts the cost of each training step for a 27B model by more than 77%."

- AI Use: finding came from an autonomous agent run on rStation; agent found ActGRA and quantized rounding remainder and built original codebase; authors reproduced and extended with more models and seeds, revised manuscript, and restructured code into final PocketRL codebase.
