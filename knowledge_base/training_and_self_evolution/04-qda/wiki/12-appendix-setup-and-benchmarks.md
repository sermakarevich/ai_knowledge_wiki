[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Baselines and Evaluation Protocol
**In one sentence:** The appendix fixes baseline recipes (GPTQ, AWQ, ParoQuant, GSQ, QuaRot+GPTQ, FP8-aware GPTQ and the fixed QDA recipe) and a fully specified evaluation protocol across four models, quantized modules, sampling, serving, and scoring so every comparison quantizes the same modules under identical conditions.
## Key points
- GPTQ uses llm-compressor `GPTQModifier` presets (symmetric, g = 128, damping 0.01, static activation order, min-max observer), except Table 2 reports the asymmetric variant at W4A16.
- AWQ uses `AWQModifier` defaults (duo scaling, grid of 20) plus round-to-nearest, asymmetric at W4A16 and symmetric at W3A16; W4A8 uses FP8 (E4M3) activations with dynamic per-token scales.
- Within one model and precision every Table 2 row quantizes the same modules at the same bit width, and at W3A16 the output head and token embeddings are INT4 with g = 64 in every row, as in GSQ's release.
- ParoQuant uses author-released checkpoints on vLLM 0.27.1 with the official rotation kernel, adding 176 lines for MoE support on Qwen3.6-35B-A3B; GSQ uses the released checkpoint on Qwen3.8-27B and official code/config elsewhere, needing six patches (~220 lines) on Qwen3.6-35B-A3B including porting the attention stage because its MoE path skipped attention layers.
- QuaRot+GPTQ fuses offline Hadamard rotations into BF16 weights then runs the unchanged default W4A8 GPTQ recipe (R1+R2 on DeepSeek-R1-Distill-Llama-8B; R1 only on Qwen models because the pre-attention-output gate and Gated DeltaNet layers make R2 inexact; online R3/R4 omitted because Table 1 formats do not allow extra inference operators).
- FP8-aware GPTQ built from scratch on default calibration data averages 62.5, 76.4, 76.7 and 42.7 (W4A8) on Qwen3.5-9B, Qwen3.6-35B-A3B, Qwen3.8-27B and DeepSeek-R1-Distill-Llama-8B; the fixed Table 5b recipe (the pattern five QDA searches found) runs GPTQ on 640 self-generated BF16 answers (2,048 samples of 2,048 tokens) then two rounds of 200 steps of scale distillation at 3e-4 and 1e-4 from scratch on every pair.
- Main suite is fully fixed: 63 math problems (AIME 2025 + HMMT Feb 2026, 32 samples each), 198 GPQA-Diamond questions (16 samples), 454 LiveCodeBench v6 problems (4 samples), 300 IFBench prompts (16 samples, prompt-level loose) and 541 IFEval prompts (16 samples, prompt-level strict), served by vLLM 0.27.1 with seed 17+j, strict-then-lenient answer extraction, sandboxed LiveCodeBench execution (8 s per case), and model-specific stop lengths (81,920 vs 32,768).
---
## A. Baselines
**Covers:** Appendix A

- Defaults:
  - "GPTQ uses llm-compressor's GPTQModifier with its preset for each precision. The preset is symmetric with g = 128, a damping fraction of 0.01, static activation order and a min-max observer. At W4A16, Table 2 reports the asymmetric variant."
  - "AWQ uses AWQModifier with its defaults (duo scaling, a grid of 20) followed by round-to-nearest, asymmetric at W4A16 and symmetric at W3A16."
  - "W4A8 uses FP8 (E4M3) activations with dynamic per-token scales."
  - "Within one model and precision, every row of Table 2 quantizes the same modules at the same bit width."
  - "At W3A16, the output head and the token embeddings are INT4 with g = 64 in every row, as in GSQ's release."
- ParoQuant and GSQ:
  - "ParoQuant uses the checkpoints released by its authors, served on vLLM 0.27.1 with its official rotation kernel. Its vLLM backend had no MoE support, so we added it for Qwen3.6-35B-A3B with 176 lines of code."
  - "GSQ uses the released checkpoint on Qwen3.8-27B and the official code and configuration on Qwen3.5-9B, Qwen3.6-35B-A3B and DeepSeek-R1-Distill-Llama-8B."
  - "On Qwen3.6-35B-A3B, the official code needed six patches of about 220 lines in total. Its MoE path skipped the attention layers, so we ported the attention stage of its dense path to quantize attention as in the other rows. The other patches fixed layer names and a compressed-tensors call that no longer matched the model and the library."
  - "On DeepSeek-R1-Distill-Llama-8B, we use the configuration that its README gives for Llama models."
- QuaRot+GPTQ:
  - "We fuse QuaRot's Hadamard rotations (Ashkboos et al., 2024) into the BF16 weights offline and then run the default GPTQ recipe of the W4A8 row unchanged, with the same calibration data."
  - "On DeepSeek-R1-Distill-Llama-8B, we apply R1 to the residual stream and R2 to the value and output projections of each attention head. On the Qwen models, we apply R1 only, because the gate before each attention output projection and the Gated DeltaNet layers make R2 inexact."
  - "QuaRot's online rotations (R3 and R4) would add inference operators, which the formats of Table 1 do not allow, so we leave them out."
- FP8-aware GPTQ and the fixed recipe:
  - "FP8-aware GPTQ (Figure 2(b), § 3.1) is built from scratch with the default calibration data on each model, and its W4A8 averages are 62.5, 76.4, 76.7 and 42.7 on Qwen3.5-9B, Qwen3.6-35B-A3B, Qwen3.8-27B and DeepSeek-R1-Distill-Llama-8B."
  - "The fixed recipe of Table 5b is the pattern that five QDA searches found (§ 6.3). It runs GPTQ on self-generated data, a pool of 640 answers that the BF16 model wrote (2,048 samples of 2,048 tokens). It then runs two rounds of 200 steps of scale distillation on the same pool, at learning rates 3 × 10−4 and 10−4, from scratch on every pair."

## B. Evaluation protocol
**Covers:** Appendix B

| Model | Attention | MLP |
|---|---|---|
| Qwen3.5-9B | hybrid, Gated DeltaNet | dense |
| Qwen3.6-35B-A3B | hybrid, Gated DeltaNet | MoE, 8 of 256 |
| Qwen3.8-27B | hybrid, Gated DeltaNet | dense |
| DeepSeek-R1-Distill-Llama-8B | full | dense |

Note from chunk: "Hybrid models interleave full-attention layers with linear-attention (Gated DeltaNet) layers."

- Quantized modules: "We quantize the same modules as the public baselines, namely every decoder linear layer except the two small gate projections of each DeltaNet layer, which most public checkpoints of these models also keep in BF16. On Qwen3.6-35B-A3B, we also keep the router, the shared expert and its gate in BF16, as in ParoQuant's release."
- Main suite sizes and sampling:
  - "Math has 63 problems (AIME 2025 and HMMT Feb 2026) with 32 samples each, and GPQA-Diamond has 198 questions with 16. LiveCodeBench v6 has 454 problems with 4, IFBench 300 prompts with 16 and IFEval 541 prompts with 16."
  - "IFEval is scored prompt-level strict and IFBench prompt-level loose."
- Generation limits and serving:
  - "Generation stops at 81,920 tokens on Qwen3.5-9B and Qwen3.6-35B-A3B."
  - "On Qwen3.8-27B, it stops at 81,920 for math and code and at 32,768 for GPQA and IFBench, which cuts off only 3% of its GPQA answers."
  - "On DeepSeek-R1-Distill-Llama-8B, it stops at 32,768, the limit that its model card sets."
  - "Each checkpoint is served by vLLM 0.27.1, one engine per GPU on four GPUs, and sample j of every problem uses seed 17 + j."
- Answer reading and code execution:
  - "The answer is the text after the first closing thinking tag. Math and GPQA answers are read by a strict extractor, and by a lenient one only if the strict one finds nothing."
  - "LiveCodeBench runs every test in a sandbox without network, with an 8-second limit per case."
  - "On DeepSeek-R1-Distill-Llama-8B, GPQA-Diamond uses the simple-evals prompt that DeepSeek-R1 reports (Guo et al., 2025), because its answers to the default prompt fail to parse in 4.9% of samples."
- GLM-5.3-Flash (Table 3):
  - "All four columns of Table 3 are served by vLLM 0.31 on four GB300 GPUs with tensor parallelism 4, temperature 1.0, top-p 0.95 and the same seeds for every model."
  - "Generations stop at 65,536 tokens for math and LiveCodeBench and at 32,768 otherwise."
  - "Math pools AIME 2026, HMMT Feb 2026 and HMMT Nov 2025 (93 problems). LiveCodeBench v6 covers 2024-08 to 2025-05, and SuperGPQA uses three subsets of 3,000 questions."
  - "NVIDIA's checkpoint is its second release (revision 1d00738). Unlike Red Hat AI's checkpoint, ours also quantizes the dense MLPs of layers 0–2. Unlike NVIDIA's, it quantizes the multi-token-prediction head to FP8."

## C. Data, contamination and the evaluator (fragment in chunk)
**Covers:** Appendix C (truncated in this chunk)

- The chunk breaks off at the start of Appendix C; the only complete claim visible is that with the full vocabulary versus the top-k estimate, "the estimate is 0–0.4% lower."
**Covers:** Appendix A–B, plus truncated start of Appendix C
