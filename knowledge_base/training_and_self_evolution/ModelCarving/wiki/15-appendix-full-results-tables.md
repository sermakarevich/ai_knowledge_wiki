> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Full Results Tables (Tokens, FLOPs, Throughput, Cache, Pruning, Distillation)
**In one sentence:** The appendix reports per-model tokens, training FLOPs, GFLOPs per byte and CORE-22 for all carved, looped, and baseline models, plus decoding-throughput, KV-cache, pruning-versus-carving, and distillation-student comparisons.
## Key points
- The full results table lists Tokens, Training FLOPs, GFLOPs per byte, and CORE-22 for looped and standard Model Carving variants plus many external baselines.
- Model Carving looped variants span 7.9B tokens / 3.1 × 10^19 FLOPs (140M) up to 82.7B tokens / 2.3 × 10^21 FLOPs (1.3B), with CORE-22 from 19.9 to 36.0.
- Model Carving standard variants span 8.3B tokens / 9.1 × 10^18 FLOPs (140M) up to 196.4B tokens / 2.4 × 10^21 FLOPs (2.7B), with CORE-22 from 16.5 to 37.0.
- Decoding throughput (Table 10) shows the carved model faster than the full-depth model at batch 1 (ratios 1.21–1.42) and at the largest common batch, with larger maximum batches before OOM.
- KV cache per token (Table 11) is smaller for carved models, with ratios from 0.95× (looped 140M, 61 of 64 attention kept) down to 0.69× (standard 2.7B, 22 of 32 kept).
- Pruning-plus-retraining baselines (Table 12) at equal compute reach lower CORE-22 than carving (27.6–29.3 vs 31.2), leaving carving ahead by +1.9 to +3.7 points.
- Distilled students into shallower shapes (Table 13) score lower than carved models on both validation bpb and CORE-22, with student-minus-carved CORE-22 gaps from −1.50 to −4.66.
---
## Full results table: tokens, training FLOPs, GFLOPs per byte, CORE-22
**Covers:** main appendix results table (Looped Transformers and Standard Transformers rows)

| Model | Tokens | Training FLOPs | GFLOPs per byte | CORE-22 |
|---|---|---|---|---|
| Looped Transformers |||||
| Model Carving-140M | 7.9B | 3.1 × 10^19 | 0.241 | 19.9 |
| Model Carving-370M | 22.6B | 1.9 × 10^20 | 0.522 | 28.5 |
| Model Carving-770M | 52.1B | 8.5 × 10^20 | 1.05 | 33.5 |
| Model Carving-1.3B | 82.7B | 2.3 × 10^21 | 1.81 | 36.0 |
| Parcae-140M (Prairie et al., 2026) | 11.2B | 1.5 × 10^19 | 0.0887 | 13.5 |
| Parcae-370M | 29.6B | 1.2 × 10^20 | 0.275 | 20.0 |
| Parcae-770M | 61.6B | 5.0 × 10^20 | 0.607 | 24.1 |
| Parcae-1.3B | 104.0B | 1.6 × 10^21 | 1.13 | 29.3 |
| Huginn-3.5B (Geiping et al., 2025) | 800.0B | 1.5 × 10^23 | 25.1 | 40.7 |
| Nanbeige4.2-3B (Nanbeige Lab et al., 2026) | 28T | 1.3 × 10^24 (proxy) | – | 58.6 |
| Ouro-1.4B (Zhu et al., 2025b) | 7.7T | 5.1 × 10^23 | 2.41 | 54.7 |
| Ouro-2.6B | 7.7T | 7.6 × 10^23 | 4.77 | 60.2 |
| Standard Transformers |||||
| Model Carving-140M | 8.3B | 9.1 × 10^18 | 0.0679 | 16.5 |
| Model Carving-370M | 22.8B | 5.3 × 10^19 | 0.149 | 22.0 |
| Model Carving-770M | 50.1B | 2.3 × 10^20 | 0.302 | 27.2 |
| Model Carving-1.3B | 89.3B | 5.9 × 10^20 | 0.45 | 31.2 |
| Model Carving-2.7B | 196.4B | 2.4 × 10^21 | 0.827 | 37.0 |
| DataDecide-750M (Magnusson et al., 2025) | 75.0B | 3.5 × 10^20 | 0.317 | 27.8 |
| DataDecide-1B | 100.0B | 7.9 × 10^20 | 0.538 | 30.5 |
| Delphi-273M (Held & Marin Community, 2026) | 2.2B | 3.0 × 10^18 | 0.0789 | 11.3 |
| Delphi-447M | 3.7B | 9.0 × 10^18 | 0.143 | 16.0 |
| Delphi-669M (2 × 10^19) | 4.7B | 1.8 × 10^19 | 0.228 | 17.3 |
| Delphi-669M (3 × 10^19) | 7.8B | 3.0 × 10^19 | 0.228 | 18.2 |
| Delphi-1.4B | 10.6B | 9.0 × 10^19 | 0.516 | 23.0 |
| Delphi-1.9B (2 × 10^20) | 14.8B | 1.8 × 10^20 | 0.744 | 25.8 |
| Delphi-1.9B (3 × 10^20) | 24.7B | 3.0 × 10^20 | 0.744 | 27.7 |
| Delphi-3.4B | 46.3B | 1.0 × 10^21 | 1.35 | 33.6 |
| GPT-Neo-125M (Black et al., 2021) | 300.0B | 2.6 × 10^20 | 0.0595 | 13.2 |
| OPT-125M (Zhang et al., 2022) | 180.0B | 1.8 × 10^20 (proxy) | 0.0627 | 13.3 |
| OPT-350M | 180.0B | 4.7 × 10^20 (proxy) | 0.166 | 17.1 |
| OPT-1.3B | 180.0B | 1.6 × 10^21 (proxy) | 0.616 | 26.2 |
| OPT-2.7B | 180.0B | 3.2 × 10^21 (proxy) | 1.23 | 31.3 |
| Pythia-410M (Biderman et al., 2023) | 299.9B | 8.2 × 10^20 | 0.175 | 19.8 |
| Pythia-1B | 299.9B | 1.9 × 10^21 | 0.422 | 24.3 |
| Pythia-1.4B | 299.9B | 2.7 × 10^21 | 0.611 | 27.0 |
| Llama-3.2-1B (Meta AI, 2024) | 9T | 7.4 × 10^22 (proxy) | 0.551 | 36.6 |
| OLMo-2-1B (Team OLMo, 2025) | 4T | 3.8 × 10^22 | 0.57 | 41.6 |
| Qwen2.5-0.5B (Qwen Team, 2025) | 18T | 6.3 × 10^22 (proxy) | 0.233 | 32.0 |
| Qwen2.5-1.5B | 18T | 1.9 × 10^23 (proxy) | 0.707 | 46.9 |
| SmolLM2-360M (Ben Allal et al., 2025) | 4T | 1.2 × 10^22 | 0.188 | 31.6 |
| SmolLM2-1.7B | 11T | 1.3 × 10^23 | 0.802 | 46.7 |
| Parcae baseline-140M (Prairie et al., 2026) | 11.2B | 5.8 × 10^18 | 0.0336 | 13.0 |
| Parcae baseline-370M | 29.6B | 4.2 × 10^19 | 0.0914 | 17.5 |
| Parcae baseline-770M | 61.6B | 1.8 × 10^20 | 0.193 | 22.4 |
| Parcae baseline-1.3B | 104.0B | 5.5 × 10^20 | 0.351 | 25.4 |

## Synthetic tasks setup
**Covers:** synthetic-tasks paragraph (S5, ListOps, modular addition; model and pressure)

- "S5 composition gives a sequence of up to eight permutations of five objects and asks for their composition (Liu et al., 2023)."
- "ListOps (Nangia & Bowman, 2018) gives as input a nested prefix expression over digits with the operators MIN, MAX, median and sum modulo ten, nested at most five deep, and asks for its value."
- "Modular addition takes two numbers below 113 and asks for their sum modulo 113 (Nanda et al., 2023)."
- "Each input ends with a query token, and we apply the loss at that position only."
- "We use a looped Transformer with three layers applied in four loops, width 64 and four attention heads, so 24 sublayer applications."
- "The tasks have no natural training budget so we do not forecast the rate of learning on these tasks. Instead, we use a fixed value λ that replaces v(T) in Equation (5), of values 0.28 for S5, 0.4 for ListOps and 0.5 for modular addition."
- "The training budget (for T and ρt) is the full-depth model's training FLOPs over about 1.05B tokens."

## Table 10: Decoding throughput of the carved model relative to the full-depth model
**Covers:** Table 10 (one H100, by context and batch; equal-batch and largest-tested-batch ratios)

> "Table 10: Decoding throughput of the carved model relative to the full-depth model on one H100, by context and batch. Equal batch: the ratio at batch 1 and at the largest batch both models ran (in parentheses), per-step timing. Largest tested batch: each model's largest tested batch before OOM with one compiled call per step and with one compiled loop over the 256 steps."

| Pair | Context | Batch 1 | Largest common | Full-depth largest batch | Model Carving largest batch | Per step | Loop |
|---|---|---|---|---|---|---|---|
| Looped 1.3B | 1,024 | 1.21 | 1.22 (71) | 71 | 83 | 1.26 | 1.31 |
| Looped 1.3B | 4,096 | 1.26 | 1.22 (20) | 20 | 24 | 1.29 | 1.28 |
| Looped 1.3B | 8,192 | 1.27 | 1.21 (10) | 10 | 12 | 1.29 | 1.37 |
| Standard 1.3B | 1,024 | 1.24 | 1.31 (273) | 273 | 328 | 1.35 | 1.33 |
| Standard 1.3B | 4,096 | 1.26 | 1.33 (80) | 80 | 104 | 1.34 | 1.35 |
| Standard 1.3B | 8,192 | 1.27 | 1.33 (41) | 41 | 52 | 1.35 | 1.34 |
| Standard 2.7B | 1,024 | 1.34 | 1.43 (163) | 163 | 209 | 1.46 | 1.51 |
| Standard 2.7B | 4,096 | 1.39 | 1.45 (48) | 48 | 68 | 1.48 | 1.47 |
| Standard 2.7B | 8,192 | 1.42 | 1.45 (24) | 24 | 34 | 1.48 | 1.61 |

## Table 11: Key–value cache per token
**Covers:** Table 11 (attention kept, full-depth vs carved KiB, ratio)

> "Table 11: Key–value cache per token. A looped model stores one cache for each loop of each layer."

| Family | Size | Attention kept | Full-depth (KiB) | Model Carving (KiB) | Ratio |
|---|---|---|---|---|---|
| Looped | 140M | 61 of 64 | 192.0 | 183.0 | 0.95× |
| Looped | 370M | 67 of 80 | 360.0 | 301.5 | 0.84× |
| Looped | 770M | 63 of 80 | 540.0 | 425.2 | 0.79× |
| Looped | 1.3B | 76 of 96 | 768.0 | 608.0 | 0.79× |
| Standard | 140M | 15 of 16 | 48.0 | 45.0 | 0.94× |
| Standard | 370M | 17 of 20 | 90.0 | 76.5 | 0.85× |
| Standard | 770M | 17 of 20 | 135.0 | 114.8 | 0.85× |
| Standard | 1.3B | 18 of 24 | 192.0 | 144.0 | 0.75× |
| Standard | 2.7B | 22 of 32 | 320.0 | 220.0 | 0.69× |

## Table 12: Pruning the full-depth 1.3B standard Transformer and retraining it, versus the carved model
**Covers:** Table 12 (compute, validation bpb, CORE-22, carved-minus-model difference)

> "Table 12: Pruning the full-depth 1.3B standard Transformer and retraining it, versus the carved model."

| Model | Compute | Val. bpb | CORE-22 | Model Carving − model |
|---|---|---|---|---|
| Model Carving | 1.00 | 0.727 | 31.2 | – |
| Sheared-LLaMA-style, continued pretraining | 1.00 | 0.742 | 27.6 | +3.7 [+2.5, +4.8] |
| Minitron-style, distillation and cross-entropy | 1.00 | 0.761 | 28.1 | +3.1 [+2.0, +4.2] |
| ShortGPT-style, continued pretraining | 1.00 | 0.745 | 27.9 | +3.4 [+2.3, +4.5] |
| Minitron-style, final full-depth save, distillation only | 1.21 | 0.747 | 29.3 | +1.9 [+0.8, +3.1] |

## Table 13: Students distilled into shallower-depth shapes vs the carved model
**Covers:** Table 13 (validation bpb and CORE-22 of student and carved, student-minus-carved difference)

> "Table 13: Students distilled from the full-depth model of the same size into the shallower-depth shape, against the carved model. Validation bits per byte and CORE-22 of both, and the CORE-22 difference, student minus carved, with its paired 95% interval over items (2,000 replicates). One training run per model."

| Pair | Student val. bpb | Model Carving val. bpb | Student CORE-22 | Model Carving CORE-22 | Student − Model Carving |
|---|---|---|---|---|---|
| Standard 140M | 0.947 | 0.922 | 14.23 | 16.51 | −2.28 [−3.31, −1.25] |
| Standard 370M | 0.855 | 0.832 | 19.80 | 22.04 | −2.24 [−3.22, −1.24] |
| Standard 770M | 0.789 | 0.767 | 25.26 | 27.17 | −1.91 [−2.92, −0.89] |
| Standard 1.3B | 0.749 | 0.727 | 29.73 | 31.23 | −1.50 [−2.51, −0.48] |
| Looped 140M | 0.915 | 0.883 | 17.92 | 19.92 | −2.00 [−3.09, −0.87] |
| Looped 370M | 0.828 | 0.788 | 23.81 | 28.48 | −4.66 [−5.67, −3.63] |

## Table 14 header
**Covers:** Table 14 caption fragment present in chunk

- Chunk ends with the caption fragment only: "Table 14: Compute-optimal size and loss at each budget of Figure 5 from the fitted curves." No Table 14 body values are present in this chunk.
