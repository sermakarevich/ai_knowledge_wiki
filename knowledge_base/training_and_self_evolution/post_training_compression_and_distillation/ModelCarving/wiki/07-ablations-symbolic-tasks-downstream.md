[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Second Seed, Instruction Tuning, Quantization, Cooldown, and Related Work
**In one sentence:** A second seed confirms Model Carving's loss lead and learned topologies are robust, and the carved models keep their lead after instruction tuning and weight quantization while carrying less constant-learning-rate excess loss that the full-depth model only recovers in cooldown.
## Key points
- Both seeds end below the full-depth model, with first/second-seed leads of 0.0041 and 0.0038 bpb at standard 140M, 0.0025 and 0.0033 at standard 370M, 0.0026 and 0.0028 at standard 1.3B, and 0.0152 and 0.0156 at looped 140M.
- Sublayer removals and learned topologies repeat across seeds (details in Appendix I).
- After one epoch of instruction tuning on three pairs (standard 1.3B and 2.7B, looped 1.3B), carved models keep chat leads under both the default recipe (0.8x pretraining LR) and a gentler recipe (0.02 and 0.1x pretraining LR with 3% warmup, best rate picked by lower chat validation loss).
- Tuning standard 1.3B for two epochs instead of one widens its CORE-22 lead on the 13 stable tasks from 0.7 to 1.5 points.
- Carved models stay ahead under weight quantization down to 4 bits (except standard 2.7B) and down to 3 bits in the looped family, when only weight matrices are quantized and embeddings, norms, gates, and connection weights stay in full precision.
- Across eight pairs from 140M to 1.3B, the carved model's final cooldown lowers loss 10% to 16% less than the full-depth model's, while a shallower-depth control gains as much as full-depth, ruling out size as the cause.
- Weight averaging along the constant-rate trajectory helps Model Carving 4% to 9% less at standard 140M, so part of its peak-LR lead is gain the full-depth model only collects during cooldown.
---
## Second seed robustness
**Covers:** second-seed paragraph before Section 5.4

> "We also evaluate a second seed to check whether both the performance of and the topologies learned by Model Carving are robust to seeds. In every pair, both seeds end below the full-depth model."

| Setting | First-seed lead (bpb) | Second-seed lead (bpb) |
|---|---|---|
| Standard 140M | 0.0041 | 0.0038 |
| Standard 370M | 0.0025 | 0.0033 |
| Standard 1.3B | 0.0026 | 0.0028 |
| Looped 140M | 0.0152 | 0.0156 |

- "The sublayer removals and topologies found also repeat across seeds (Appendix I)."

## Chat lead persists through instruction tuning, and loss lead through quantization
**Covers:** Section 5.4 with Table 3

Setup: three model pairs (standard 1.3B and 2.7B, looped 1.3B) tuned for one epoch with nanochat's default recipe (0.8 times the pretraining learning rate) and a gentler recipe (0.02 and 0.1 times the pretraining rate, 3% warmup, each model takes the rate with lower chat validation loss). Metrics: CORE-22 over the 13 stable tasks plus chat pass@k on GSM8K, TriviaQA, and SQuAD at equal samples (16 each) and within nearly equal inference allowance (carved draws samples to match full-depth's cost for 16).

"Stable" means the 13 CORE tasks whose scores increase with model size and have 1.5 signal-to-noise ratio across the full-depth models (Appendix D), motivated by Heineman et al. (2025) and Madaan et al. (2024).

> "With the default recipe, carved models outperform non-carved models (CORE-22 over the 13 tasks with stable scores), and on chat pass@k on GSM8K, TriviaQA and SQuAD within the same inference cost."

> "With the gentler recipe, carved models also beat non-carved models, by 2.0 to 9.5 points of pass@k on GSM8K, TriviaQA and SQuAD (Table 3)."

> "We also try tuning the standard 1.3B pair for two epochs instead of one, as Llama 2 and Tülu 2 do (Touvron et al., 2023; Ivison et al., 2023), and this widens its CORE-22 lead on the 13 stable tasks from 0.7 to 1.5 points (Appendix J)."

Table 3: After instruction tuning, the carved models keep their chat leads under both recipes. Full-depth and carved models after one epoch of tuning. CORE-22 on the 13 stable tasks (centered points) and chat pass@k (fraction of problems) on GSM8K, TriviaQA and SQuAD, at equal samples (16 each) and within a nearly equal inference allowance (carved models draw samples to match the inference cost of the full-depth model's 16).

| Measure | Full-depth | Model Carving | Difference | Model Carving (nearly equal allowance) | Difference (nearly equal allowance) |
|---|---|---|---|---|---|
| Standard 1.3B, default recipe |
| CORE-22 (13 stable) | 33.5 | 36.3 | +2.8 [+1.6, +3.9] | | |
| GSM8K | 0.459 | 0.444 | -0.015 [-0.041, +0.010] | 0.496 | +0.036 [+0.008, +0.064] |
| TriviaQA | 0.402 | 0.409 | +0.007 [+0.002, +0.012] | 0.435 | +0.033 [+0.027, +0.038] |
| SQuAD | 0.899 | 0.904 | +0.005 [-0.000, +0.011] | 0.922 | +0.023 [+0.018, +0.029] |
| Standard 1.3B, gentler recipe |
| CORE-22 (13 stable) | 40.2 | 40.9 | +0.7 [-0.3, +1.7] | | |
| GSM8K | 0.218 | 0.232 | +0.014 [-0.009, +0.037] | 0.277 | +0.059 [+0.034, +0.085] |
| TriviaQA | 0.504 | 0.506 | +0.002 [-0.003, +0.007] | 0.530 | +0.026 [+0.021, +0.032] |
| SQuAD | 0.909 | 0.919 | +0.009 [+0.004, +0.015] | 0.935 | +0.026 [+0.020, +0.031] |
| Standard 2.7B, default recipe |
| CORE-22 (13 stable) | 43.5 | 45.1 | +1.6 [+0.6, +2.6] | | |
| GSM8K | 0.525 | 0.545 | +0.019 [-0.006, +0.045] | 0.598 | +0.073 [+0.046, +0.101] |
| TriviaQA | 0.504 | 0.527 | +0.023 [+0.018, +0.028] | 0.557 | +0.053 [+0.047, +0.058] |
| SQuAD | 0.936 | 0.931 | -0.006 [-0.010, -0.001] | 0.946 | +0.009 [+0.005, +0.014] |
| Standard 2.7B, gentler recipe |
| CORE-22 (13 stable) | 48.4 | 48.0 | -0.5 [-1.4, +0.5] | | |
| GSM8K | 0.318 | 0.345 | +0.027 [+0.002, +0.051] | 0.412 | +0.095 [+0.067, +0.123] |
| TriviaQA | 0.603 | 0.605 | +0.002 [-0.003, +0.006] | 0.631 | +0.028 [+0.022, +0.033] |
| SQuAD | 0.923 | 0.925 | +0.002 [-0.003, +0.007] | 0.942 | +0.020 [+0.015, +0.025] |
| Looped 1.3B, default recipe |
| CORE-22 (13 stable) | 36.2 | 42.1 | +5.9 [+4.6, +7.1] | | |
| GSM8K | 0.569 | 0.628 | +0.058 [+0.032, +0.085] | 0.656 | +0.086 [+0.059, +0.114] |
| TriviaQA | 0.454 | 0.509 | +0.055 [+0.050, +0.060] | 0.525 | +0.072 [+0.066, +0.077] |
| SQuAD | 0.932 | 0.940 | +0.007 [+0.003, +0.012] | 0.947 | +0.014 [+0.010, +0.019] |
| Looped 1.3B, gentler recipe |
| CORE-22 (13 stable) | 46.5 | 50.0 | +3.5 [+2.4, +4.6] | | |
| GSM8K | 0.349 | 0.383 | +0.034 [+0.009, +0.060] | 0.418 | +0.070 [+0.042, +0.096] |
| TriviaQA | 0.551 | 0.592 | +0.041 [+0.036, +0.046] | 0.608 | +0.057 [+0.051, +0.062] |
| SQuAD | 0.930 | 0.946 | +0.016 [+0.011, +0.020] | 0.954 | +0.024 [+0.019, +0.029] |

Quantization setup: weight matrices quantized to 8 bits by rounding, and to 6, 5, 4, and 3 bits with GPTQ (Frantar et al., 2023) in groups of 64, calibrated on 128 training sequences, while embeddings, norms, gates, and connection weights stay in full precision.

> "Model Carving's lead is robust to weight quantization down to 4 bits (except standard 2.7B), and down to 3 bits in the looped family (Appendix D)."

## Cooldown vs. excess loss
**Covers:** Section 5.5

- "Notably, across the eight pairs from 140M to 1.3B, Model Carving's final cooldown lowers the loss 10% to 16% less than the full-depth model's, while the shallower-depth model's cooldown gains as much as the full-depth model's, ruling out the size confound (Appendix K)."
- "A cooldown fundamentally removes the excess loss that the noise of a constant learning rate adds (Hägele et al., 2024; Wen et al., 2025), and we find that carved models carry less of that excess."
- Weight-averaging test at standard 140M: "we find this averaging helps Model Carving less, by 4% to 9% (Appendix K). Therefore, part of Model Carving's lead at the peak learning rate is gain that the full-depth model collects only during its cooldown."
- Cooldown-shape check at standard 140M: "we rerun the final cooldown of the standard 140M pair with cosine and square-root shapes, and with a longer cooldown (about 35% and 45% of training instead of 20%) in both runs. Under every schedule, Model Carving's cooldown gain stays 10 to 13% smaller than the full-depth model's, while still finishing better overall."

## Related work
**Covers:** Section 6

- Learning the architecture: Model Carving learns which sublayers to keep in the same run that trains weights; related sparsity-penalty work uses L1, L0, and FLOP-based penalties on channels and heads (Liu et al., 2017; Gordon et al., 2018; Louizos et al., 2018); Zhu & Gupta (2017) sparsified weights during training with a gradually increasing pruning schedule without a penalty; unlike these, Model Carving differs in "both Model Carving's penalty and dynamic sublayer removal."
- Neural architecture search learns a more capable architecture but uses a second optimization problem: early methods trained thousands of candidates with search (Zoph & Le, 2017; Real et al., 2019; So et al., 2019), while DARTS, ProxylessNAS, and FBNet optimize architecture parameters on held-out data with a supernet then retrain fresh (Liu et al., 2019a; Cai et al., 2019; Wu et al., 2019); "Model Carving needs neither the second optimization search nor the retraining."
- Gates and connections across depth: Highway networks gate each skip with learned input-dependent gates (Srivastava et al., 2015), residual networks use identity skips (He et al., 2016), ReZero scales each residual branch by a learned scalar starting at zero (Bachlechner et al., 2020); DenseNet connects each layer to all earlier ones (Huang et al., 2017), DenseFormer and hyper-connections learn how much each layer reads from earlier layers (Pagliardini et al., 2024; Zhu et al., 2025a); "Model Carving uses both ideas, with a scalar gate on each sublayer and DenseFormer-style learned connections."
- Pruning and distillation: Optimal Brain Damage (LeCun et al., 1989) removed unimportant weights with little harm; Model Carving's thesis is "that removal of unimportant sublayers allows critical sublayers to train better"; most pruning derives the mask from an already-trained larger model; structured-pruning benefit comes mostly from the pruned architecture rather than inherited weights (Liu et al., 2019b); Sheared-LLaMA and CoFi learn pruning masks under L0 regularization and Lagrange multipliers toward a target shape or sparsity (Wang et al., 2020b; Xia et al., 2024; 2022); Minitron prunes by estimated importance and retrains with distillation (Muralidharan et al., 2024); whole layers can be removed with little loss (Men et al., 2024; Gromov et al., 2025; He et al., 2024); "Model Carving removes sublayers without a specified target, and only in tension with the prediction loss (Appendix C)"; carved models remove sublayers in roughly the first third of each standard Transformer, unlike layer-removal studies finding deeper layers easier to remove.
- Adaptive computation: per-token inference-time saving via halting (Graves, 2016), mixtures of experts (Shazeer et al., 2017), early exits (Schuster et al., 2022), routers skipping blocks (Raposo et al., 2024) or setting shared-stack repeats (Bae et al., 2025); these keep every parameter and run a router/halting rule during decoding, "whereas a carved model is a single static graph and stores no key–value cache for removed attention sublayers. In fact, the two are complementary!"
