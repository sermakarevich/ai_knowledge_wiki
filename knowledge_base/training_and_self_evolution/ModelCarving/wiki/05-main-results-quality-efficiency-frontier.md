[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Main Results: Quality–Efficiency Frontier
**In one sentence:** At matched inference cost carved models beat public, pruned, and distilled baselines while decoding faster, and the advantage grows with scale down to minimal task circuits.
## Key points
- At matched inference cost (inference FLOPs per byte), carved CORE-22 models outperform public models trained at similar scales in both looped and standard families (Figure 3a–d).
- Carved models run 8–34% fewer inference FLOPs per token by construction because Model Carving removes sublayers.
- Carved models decode up to 1.45 times faster at equal batch size and up to 1.61 times faster at each model's largest batch.
- Removed attention sublayers shrink the key-value cache by 5% to 31% less KV cache per token, with the largest saving in the 2.7B standard model.
- On an RTX PRO 6000 with one request at a time, carved standard 1.3B and 2.7B models decode 1.3 and 1.4 times faster than their full-depth models.
- Against pruning at the carved model's inference cost and Model Carving's total training compute, Sheared-LLaMA-style, Minitron-style (distillation recovery), and ShortGPT-style layer removal all end with higher loss and lower CORE-22 than carving.
- At equal training compute, distillation of each trained full-depth model into a fresh shallower-depth student ends with higher loss and lower CORE-22 than the carved model at every finished size (teacher training and forward-pass costs excluded).
- Gains grow with compute and scale: compute-optimal carved loss beats non-carved at all five budgets with a widening gap (k* = 1.16–1.32 looped, 1.10–1.25 standard), the looped Table 1 multiplier grows from 1.33 at 140M to 1.71 at 1.3B, and symbolic tasks keep accuracy while removing most sublayers (e.g. modular addition keeps only 2 of 24 sublayers).
---
## Figure 3: matched inference cost vs public models
**Covers:** Figure 3 caption (panels a–d)

> "Figure 3: At matched inference cost, carved models outperform public models trained at similar scales. CORE-22 against inference FLOPs per byte (a, c) and training FLOPs (b, d) for looped (a, b) and standard (c, d) Transformers."

- Panels: (a) Looped inference cost; (b) Looped training compute; (c) Standard inference cost; (d) Standard training compute.
- Axes: inference GFLOPs per byte (log scale) for (a, c); training FLOPs (log scale) for (b, d).
- Labeled released models with over 1T training tokens in (b, d) include Ouro-2.6B (7.7T), Nanbeige4.2-3B (28T), Ouro-1.4B (7.7T), Huginn-3.5B (800B), Qwen2.5-1.5B (18T), SmolLM2-1.7B (11T), OLMo-2-1B (4T), Llama-3.2-1B (9T), OPT-2.7B (180B), Qwen2.5-0.5B (18T), SmolLM2-360M (4T).
- Method note: "We rescore every released model with our own evaluation where weights are public (Section 3). We list the released models in Appendix E."

## Carved models decode faster
**Covers:** Section 4.2

> "Carved models decode up to 1.45 times faster at equal batch size and up to 1.61 times faster at each model's largest batch. By construction, Model Carving removes sublayers, and thus runs 8–34% fewer inference FLOPs per token."

- KV cache: "The removed attention sublayers also shrink the key-value cache, so the carved models keep 5% to 31% less KV cache per token, with the largest saving in the 2.7B standard model (Appendix F)."
- Mechanism: "A decode step mostly moves weights and KV cache, and carved models move less of both, which is close to the ratio of their inference FLOPs."
- Edge setting: "On a workstation GPU (RTX PRO 6000, an example edge setting) with one request at a time, the carved standard 1.3B and 2.7B models also decode 1.3 and 1.4 times faster than their full-depth models (Appendix F)."
- Batch effect: "Carved models also gain more at each model's largest batch, because its smaller weights and cache allow for a larger batch (Figure 4c)."

## Carved models outperform pruned and distilled models
**Covers:** Section 4.3

- Pruning setup: "We prune the 1.3B standard full-depth model to about the carved model's inference cost using each of these methods, and retrain it to Model Carving's total training compute (Section 3)."
- Sheared-LLaMA/Minitron: "Both Sheared-LLaMA-style pruning with continued training, and Minitron-style pruning (which recovers by distillation from the full-depth model) end with a higher loss and score lower on CORE-22 than the carved model."
- ShortGPT: "ShortGPT-style layer removal with continued pretraining also ends with a higher loss and scores lower on CORE-22 than the carved model (Appendix G with the full comparison)."
- Distillation claim: "At equal training compute, Model Carving outperforms distillation from the full-depth model."
- Distillation setup: "We distill the trained full-depth model of each pair into a fresh student with the shallower-depth shape" with "the shallower-depth model's shape and training tokens and the carved model's inference cost. All teacher training and forward pass costs are excluded."
- Distillation result: "At every finished size, the student ends with a higher loss and a lower CORE-22 score than the carved model (Table 1) (full numbers in Appendix G)."

## Figure 4: lower loss, fewer FLOPs, faster decode
**Covers:** Figure 4 caption and panels (a–c)

> "Figure 4: Carved models have lower loss, cost fewer inference FLOPs, and decode faster. Validation bpb against whole-model inference FLOPs per token for (a) looped and (b) standard Transformers."

- (a) Looped Transformer and (b) Standard Transformer plot validation BPB vs inference GFLOPs per token (log), with sizes 140M/130M, 370M, 770M/296M/622M, 1.3B/940M/770M, 1.75B/2.7B; annotations "23% fewer FLOPs" (looped) and "34% fewer FLOPs" (standard).
- (c) Decode speed: "Validation bpb against measured decode tokens per second, each model at its largest batch."
- Decode setup: "We decode on one H100 GPU at a 4,096-token context, with one compiled call per decode step. Each arrow shows the carved/full-depth throughput ratio (all contexts and batches in Appendix F)."
- Panel (c) ratios shown: 1.34× (Standard 1.3B), 1.29× (Looped 1.3B), 1.48× (Standard 2.7B).

## Model Carving's advantage grows with scale
**Covers:** Section 4.4

> "Carving's gains scale with compute (Figure 5). Following Hoffmann et al. (2022), we fit scaling laws for Model Carving and calculate the compute-optimal point for carved models versus standard models."

- "At each of our five training budgets, the carved compute-optimal loss is below the compute-optimal loss for non-carved models (Figure 5)."
- "The gap grows with compute in both families, as the full-depth compute-optimal model needs k* = 1.16 to 1.32 times the compute to reach the carved compute-optimal loss in looped Transformers, and 1.10 to 1.25 times in standard Transformers – increasing with the budget (Appendix H)."
- Overtraining: "With about 2.5 times the compute of its main run (4.9 × 10^20 FLOPs, about 130 training tokens per parameter for the full-depth model instead of 50), the 370M looped carved model keeps the same gains over its full-depth baseline (Appendix H)."
- Size multiplier: "In the looped family, the compute multiplier k of Table 1 also grows with size, from 1.33 at 140M to 1.71 at 1.3B, so Model Carving's gains scale with compute."
- "At 50 tokens per parameter, the carved 1.3B looped model matches a full-depth model with about 1.3 times the parameters trained on 1.3 times the tokens."
- "In the standard family, the multiplier is smaller at about 1.07."

## Model Carving removes computation a task does not need
**Covers:** Section 4.5

> "On symbolic tasks, Model Carving finds the minimal circuit that solves the task (Figure 6)."

- Modular addition: "the carved model keeps only 2 of its 24 sublayer applications, both of them attention (an attention-only Transformer!). It passes with 99% test accuracy, and different seeds learned different attention-only sublayers to keep."
- ListOps: "Model Carving removes 17 to 20 of the 24 sublayers across three seeds."
- S5 composition: "Model Carving keeps full accuracy at the trained length while removing 13 of the 24 sublayers in all three seeds (Appendix L)."
