> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Ablations and Analysis of Design Choices
**In one sentence:** No single quantization practice wins everywhere — each step helps only where its error source dominates, so the biggest KL reduction comes from different steps across searches and every final recipe relies on agent-built data and code.
## Key points
- Self-generated data (Williams et al., 2025) lowers the KL of Qwen3.6-35B-A3B by 30% but raises it on R1-Llama, while scale distillation on default calibration text helps R1-Llama and not Qwen3.6-35B-A3B.
- AWQ's scaling cuts the KL of Qwen3.5-9B by a third but adds almost nothing after a Hadamard rotation, which treats the same outlier channels.
- The chunk's stated plausible reason is that each practice fixes one source of error and helps only where that source dominates.
- Across whole recipes, the step that lowered the KL most differs: a rotation in five searches, distillation in four, self-generated data in two, and an FP8 scale search in one (Figure 5(b)).
- Every final recipe calibrates or distills on self-generated data for prompts the agent chose, and 10 of the 12 train on answers that the quantized model itself wrote.
- Five recipes also keep code the agent wrote for training or merging, including distillation that trains parameters the format leaves in BF16 (e.g. normalization gains and the gate and convolution parameters of Gated DeltaNet), with none adding inference cost.
- In five of the ten, the agent added this training right after a generation check found loops or cut-off answers (§ 4.3).
---
## No single step dominates
**Covers:** ablations of data, distillation, scaling, and rotation

| Practice | Effect stated in chunk |
|---|---|
| Self-generated data (Williams et al., 2025) | Lowers KL of Qwen3.6-35B-A3B by 30%, but raises it on R1-Llama |
| Scale distillation on default calibration text | Helps R1-Llama and not Qwen3.6-35B-A3B |
| AWQ's scaling on Qwen3.5-9B | Cuts KL by a third, but adds almost nothing after a Hadamard rotation, which treats the same outlier channels |

> "A plausible reason is that each practice fixes one source of error and helps only where that source dominates."

Largest-KL-reduction step across whole recipes (Figure 5(b)):

| Step | Searches where it lowered KL most |
|---|---|
| Rotation | 5 |
| Distillation | 4 |
| Self-generated data | 2 |
| FP8 scale search | 1 |

## The agent builds its own data and code
**Covers:** self-generated data, self-written training/merging code, and log diagnoses

- Every final recipe calibrates or distills on self-generated data for prompts that the agent chose.
- In addition, 10 of the 12 train on answers that the quantized model itself wrote.
- Five also keep code that the agent wrote for training or merging.
- Example given with codes fixed: the agent's distillation also trains the parameters that the format leaves in BF16, such as normalization gains and the gate and convolution parameters of Gated DeltaNet, and none of them adds inference cost.
- In five of the ten, the agent added this training right after a generation check found loops or cut-off answers (§ 4.3).
- It also diagnosed problems from its logs (bold notes in Figure 5(b)):
  - On Qwen3.5-9B at W4A16, it traced spikes in its distillation loss to BF16 scales that crossed a rounding boundary all at once, which made Adam's steps jump, and raised Adam's ϵ.
  - On DeepSeek-R1-Distill-Llama-8B at W3A16, it found that its own rounding code gave the scales a zero gradient and fixed it.
  - On Qwen3.8-27B at W4A8, it skipped distillation, because the kernel stores each scale in FP8 and the smallest change to an FP8 scale rescales its whole group of weights by at least 6%, too large a step to fine-tune.
