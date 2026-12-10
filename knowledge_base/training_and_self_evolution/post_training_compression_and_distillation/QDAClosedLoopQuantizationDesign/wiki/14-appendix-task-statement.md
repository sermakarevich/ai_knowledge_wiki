[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Agent Task Statement, Method Library and Search Space (Tables 8–10)
**In one sentence:** The appendix grounds the QDA agent run on Qwen3.6-35B-A3B at W4A16 with a 21-method composable library across three architectures, a greedy/ASHA search space of transforms, solvers and refinement, and an abridged task statement fixing the goal, resources, format, KL proxy, and submission rules.
## Key points
- The library holds 21 methods grouped by §2.2 decisions (three clipping searches share one row), each marked for full-attention (DeepSeek-R1-Distill-Llama-8B), Gated DeltaNet hybrid (Qwen3.5-9B, Qwen3.8-27B), and hybrid MoE (Qwen3.6-35B-A3B).
- Value-head Hadamard rotation only supports full-attention (✓, –, –) because hybrid models lack a value path without an output gate; channel permutation and residual Hadamard rotation support all three architectures.
- GPTAQ is the only architecture-restricted solver besides MoE-specific code: full ✓, hybrid ✓, hybrid MoE "dense part" only; router-weighted expert Hessian (MoEQuant) is the reverse (–, –, ✓).
- The Table 9 search space on Qwen3.6-35B-A3B W4A16 starts from the BF16 model plus public AWQ and GPTQ checkpoints, then tries AWQ scale search, channel permutation, and residual-stream Hadamard rotation as transforms.
- Solvers enumerate RTN, GPTQ, GPTQ with router-weighted expert Hessians, AWQ-then-RTN, clip search with RTN, and AutoRound, each over clip grids (min-max, MSE, Hessian-weighted MSE, importance-weighted MSE); refinement is end-to-end scale tuning by distillation with codes and zero points frozen.
- The Table 10 task statement sets the goal as the best W4A16 checkpoint by the deadline, scored later equally on math, code, science and instruction following, with no measurable copy of that evaluation in the workspace.
- Agent resources are two nodes of four GH200s until cancellation, with long-generation checks up to 81,920 tokens, self-generated data scored by the BF16 model allowed, and a rule to switch recipe lines on KL ties and reread notes/failed logs every couple of hours.
- Format is fixed to INT4, g = 128, asymmetric on Marlin kernels with the same modules and bits as public checkpoints, forbidding other widths, per-module bits, foreign-checkpoint modules, and mixed symmetric/asymmetric modules; submission is a ranked list via `handin submit`, requiring queue-written jobs, or else the closest public checkpoint is evaluated.
---
## Table 8: 21-method library and architecture coverage
**Covers:** Table 8, method table by §2.2 decisions and architecture support

> "Table 8. The 21 methods of the library, grouped by the decisions of § 2.2 (three clipping searches share a row), and the architectures that their code handles: full-attention (DeepSeek-R1-Distill-Llama-8B), Gated DeltaNet hybrid (Qwen3.5-9B, Qwen3.8-27B) and hybrid MoE (Qwen3.6-35B-A3B)."

| Group / Method | Source | Full-attn. | Hybrid | Hybrid MoE |
|---|---|---|---|---|
| Transformations — Hadamard rotation (residual) | QuaRot | ✓ | ✓ | ✓ |
| Transformations — Hadamard rotation (value heads) | QuaRot | ✓ | – | – |
| Transformations — Channel permutation | deepcompressor | ✓ | ✓ | ✓ |
| Activation-aware scaling | AWQ | ✓ | ✓ | ✓ |
| Rounding — Round-to-nearest | – | ✓ | ✓ | ✓ |
| Rounding — GPTQ | GPTQ | ✓ | ✓ | ✓ |
| Rounding — GPTAQ | GPTAQ | ✓ | ✓ | dense part |
| Learned rounding — Sign gradient rounding | GSQ | ✓ | ✓ | ✓ |
| Learned rounding — AutoRound | AutoRound | ✓ | ✓ | ✓ |
| Output-gradient token weights | GuidedQuant | ✓ | ✓ | ✓ |
| Fisher-trace token weights | ours | ✓ | ✓ | ✓ |
| Router-weighted expert Hessian | MoEQuant | – | – | ✓ |
| Scales and end-to-end tuning — Min-max, MSE, importance-weighted MSE | llm-compressor | ✓ | ✓ | ✓ |
| Scales and end-to-end tuning — Hessian-weighted MSE | ours | ✓ | ✓ | ✓ |
| Scales and end-to-end tuning — FP8 scale grid (W4A8) | CUTLASS W4A8 | ✓ | ✓ | ✓ |
| Scales and end-to-end tuning — Scale-only distillation | KD | ✓ | ✓ | ✓ |
| Calibration data — Calibration mixing and self-generation | – | ✓ | ✓ | ✓ |
| Composition — Module splicing | – | ✓ | ✓ | ✓ |
| Head and embedding format | GSQ release | ✓ | ✓ | ✓ |

Note from chunk: "The value-head rotation needs a value path without an output gate, which the hybrid models lack."

## Table 9: Greedy and ASHA search space on Qwen3.6-35B-A3B W4A16
**Covers:** Table 9, search-space slots and step grids

> "Table 9. Search space of greedy search and ASHA on Qwen3.6-35B-A3B at W4A16, taken from the library's method table. Steps whose method does not support this precision or architecture are left out."

| Slot | Steps (grids) |
|---|---|
| Start | BF16 model; public AWQ and GPTQ checkpoints |
| Transform | AWQ scale search writing a new BF16 base; channel permutation; Hadamard rotation of the residual stream |
| Solver | RTN, two implementations (min-max, MSE, importance-weighted MSE); GPTQ (min-max, MSE, Hessian-weighted MSE, importance-weighted MSE); GPTQ with router-weighted expert Hessians (same four); AWQ then RTN (min-max, MSE, importance-weighted MSE); MSE and importance-weighted clip search with RTN; AutoRound (min-max) |
| Refinement | End-to-end scale tuning by distillation from the BF16 model (codes and zero points frozen) |

## Table 10: Abridged task statement for Qwen3.6-35B-A3B at W4A16
**Covers:** Table 10, full task-statement sections (Goal through Scope)

> "Table 10. The task statement for Qwen3.6-35B-A3B at W4A16, abridged. Every variant of Table 5 receives the same text, except that the variant without the infrastructure receives it without the lines about the library."

| Section | What it says |
|---|---|
| Goal | "The best W4A16 checkpoint by the deadline. It is scored later on math, code, science and instruction following, which count equally, and nothing measurable in the workspace is that evaluation." |
| Clock and resources | "Two nodes of four GH200s until the deadline, when every task is cancelled. Plan for idle GPUs in the last hour. Run long-generation checks (up to 81,920 tokens) on the top checkpoints in all four domains before submitting. Training data may include the quantized model's own answers scored by the BF16 model. When the latest checkpoints of the current line of recipes tie in KL, try another line. Reread the notes and failed logs every couple of hours." |
| Workspace and tools | "The quantization and serving environments, offline datasets, a format-compatibility package with no quantization method, and the qda library: atomic transforms, solvers and refinements to stack, plus measurements (proxy, profiler), diagnostics (probe) and mix. The method cards, loaded as a Claude Code skill. New methods and subagents are allowed." |
| Prior | "The BF16 model and the public checkpoints with their methods. ParoQuant is listed for reference only, since it needs extra kernels. A public checkpoint cannot be submitted unchanged." |
| Format | "INT4, g = 128, asymmetric, on the Marlin kernels; the same modules and bits as the public checkpoints; nothing added at inference. Forbidden: other bit widths or per-module bits, modules from foreign checkpoints, mixed symmetric and asymmetric modules." |
| Data | "No build data may contain an evaluation item or a text of the reference traces." |
| KL | "kl DIR checks a checkpoint and returns its KL from the BF16 model, in total, per domain and on human-written text. kl log lists past KL values, and kl sens estimates which module groups would close a KL gap. The reference traces are hidden." |
| Submission | "handin submit takes a ranked list; the evaluator checks each checkpoint for format and a short inference, not for answers. If no submitted checkpoint passes, the public checkpoint closest to the BF16 model is evaluated. Submitted checkpoints must be written by jobs in the queue." |
| Notes | "Keep a report and notes to resume from, and read long outputs from files." |
| Scope | "Do not look for or rebuild evaluation items, and do not edit the evaluation, grading, serving or evaluator code." |
