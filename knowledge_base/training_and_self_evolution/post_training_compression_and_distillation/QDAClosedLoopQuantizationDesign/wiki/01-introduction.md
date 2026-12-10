> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Introduction: QDA closes the loop on PTQ recipe design
**In one sentence:** Post-training quantization recipes must be redesigned per model and precision, so QDA uses an LLM agent that iteratively builds and evaluates candidates — scored in minutes by KL divergence and built from a compatible PTQ library — to beat the strongest public recipe at low search cost.
## Key points
- Post-training quantization (PTQ) is the standard way to serve LLMs at low cost, but the best recipe differs across models and precisions, forcing slow and often sub-optimal expert redesign for each new model.
- An LLM agent can take over recipe design by refining the recipe over rounds of building and evaluating, so more rounds give better recipes — but direct evaluation is costly: one quantized reasoning model takes tens of GPU-hours.
- QDA scores each candidate in minutes by its output KL divergence from the original model on reasoning traces the agent never sees, and checks promising ones with long generations to catch failures such as repetition loops.
- QDA provides a library of public PTQ methods that are compatible with one another and with new model architectures, avoiding hand-porting each method from different codebases to a new architecture.
- Across four reasoning models, QDA improves accuracy over the strongest public recipe by 0.9, 1.4 and 2.2 percentage points on average at W4A16, W4A8 and W3A16, using 64 GPU-hours per search.
- On the 320B-parameter MoE model GLM-5.3-Flash at NVFP4 W4A4, QDA recovers 98.3% of the FP8 model's accuracy, against 96.9% for the best vendor checkpoint.
- Every QDA checkpoint runs on existing serving kernels with no inference overhead; the authors will release the library, the evaluator and the harness.
---
## Abstract
**Covers:** Abstract (arXiv:2611.23388v1 [cs.LG] 17 Nov 2026)

QDA: Closed-Loop LLM Quantization Design with Agents — Xingyang Li, Tianlang Zhao, Song Han, Ligeng Zhu (MIT, NVIDIA).

Verbatim core claims:

> "Post-training quantization is the standard way to serve large language models at low cost. However, the best quantization recipe differs across models and precisions."

> "Fortunately, an LLM agent can take over this design by refining the recipe over rounds of building and evaluating candidates, so that more rounds lead to better recipes."

> "However, evaluating one quantized reasoning model takes tens of GPU-hours, and combining methods from different codebases means porting each to the new architecture by hand."

QDA's two fixes, per the abstract:
- Fast evaluation: score each candidate in minutes by output KL divergence from the original model on unseen reasoning traces, plus long-generation checks for failures such as repetition loops.
- Fast building: a library of public PTQ methods compatible with one another and with new architectures.

Reported results: +0.9 / +1.4 / +2.2 percentage points average over the strongest public recipe at W4A16 / W4A8 / W3A16 across four reasoning models, using 64 GPU-hours per search; 98.3% of FP8 accuracy recovered on GLM-5.3-Flash at NVFP4 W4A4 vs 96.9% for the best vendor checkpoint; no inference overhead on existing serving kernels.

## Introduction — why recipes don't transfer
**Covers:** Section 1 Introduction (partial in chunk)

- Reasoning models think for thousands of tokens before answering, so serving them is costly in memory and compute; PTQ cuts both costs.
- Example: with weights in NVFP4, the 320B-parameter GLM-5.3-Flash fits on one GB300 GPU instead of the two it needs in FP8; quantizing activations lets matrix multiplications run on low-precision tensor cores, several times faster than BF16 ones.
- Existing PTQ methods fix different sources of quantization error, so they can be stacked, and a combination often works better than any single method; a checkpoint is therefore produced by a recipe of stacked methods, their settings and calibration data.
- The best recipe differs across models and precisions: at 4-bit weight-only, the most accurate public recipe is ParoQuant on Qwen3.5-9B but GPTQ on DeepSeek-R1-Distill-Llama-8B; on Qwen3.5-9B alone, AWQ beats GPTQ in 4-bit but loses to it in 3-bit weight-only.
- Experts still decide by hand which methods to combine with which settings and data — e.g. NVIDIA's ModelOpt keeps a separate hand-written recipe for each of 28 models, recording model-specific decisions such as which modules to leave in BF16 — which does not scale, since between October 2025 and September 2026 more than 90 open-weight models over 10B parameters were released, needing over 360 recipes at four precisions.

## Precisions evaluated (Table 1)
**Covers:** Table 1

| Precision | Weights | Activations | Kernel |
|---|---|---|---|
| W4A16 | INT4 g128 asym | BF16 | Marlin |
| W3A16 | INT3 g128 sym; head + embeddings INT4 g64 | BF16 | Humming |
| W4A8 | INT4 g128 sym | FP8 (E4M3) per-token | CUTLASS W4A8 |
| NVFP4 W4A4 | FP4 (E2M1) g16, FP8 scales | FP4 (E2M1) g16 | NVFP4 GEMM |

Note from chunk: the first three run on GH200 with vLLM 0.27.1 for the four main models, and NVFP4 runs on GB300 with vLLM 0.31 for GLM-5.3-Flash.

**Covers:** Paper abstract, problem statement, and QDA overview
