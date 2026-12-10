[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# KL scoring and long-generation checks
**In one sentence:** The agent uses KL to decide what to change — a 30% KL gain that still truncated 12 of 191 long answers led it to add scale distillation on 1,200 long self-generated answers and beat the best public recipe by 1.3 points — inside a QDA system of library, in-engine evaluator, and harness reached via four commands.
## Key points
- On Qwen3.6-35B-A3B at W4A16, calibrating GPTQ on self-generated data lowered the KL by 30% (Figure 3(b)).
- The same checkpoint cut off 12 of 191 answers at the length limit in a long-generation check, against 3 for the original model.
- Most truncated answers were code answers that looped on debugging steps.
- The agent said "the truncation count is the signal I watch" and, one minute after grading the check, began generating 600 hard prompts for long answers.
- It kept calibration on the original model's traces and added scale distillation on 1,200 of the quantized model's own long answers, and its final checkpoint beats the best public recipe by 1.3 points.
- A search must build and score dozens of checkpoints within its budget, safely and without human intervention (Figure 4).
- QDA enables this with three components: a composable library, an evaluator inside the serving engine, and a harness that runs the search.
- The agent reaches the three components through four commands: `qda` to build a recipe, `kl` to score a checkpoint, `qsched` for any other GPU job, and `handin` to submit final checkpoints; every GPU job, including its own code, goes through the harness so one scheduler shares the search's GPUs and keeps to its budget (§ 5.3).
---
## KL decides what to change — Qwen3.6-35B-A3B example
For example, on Qwen3.6-35B-A3B at W4A16, calibrating GPTQ on self-generated data lowered the KL by 30% (Figure 3(b)). In a long-generation check, however, this checkpoint cut off 12 of 191 answers at the length limit, against 3 for the original model. Most of them were code answers that looped on debugging steps. The agent noted that "the truncation count is the signal I watch" and, one minute after grading the check, began generating 600 hard prompts for long answers. It kept the calibration on the original model's traces and added scale distillation on 1,200 of the quantized model's own long answers, and its final checkpoint beats the best public recipe by 1.3 points.

**Covers:** chunk tail of KL/long-generation example (Figure 3(b) discussion)
## The QDA system (§ 5 opening)
A search must build and score dozens of checkpoints within its budget, safely and without human intervention. QDA makes this possible with three components, a composable library, an evaluator inside the serving engine and a harness that runs the search (Figure 4). The agent can write any code in its sandbox, but every GPU job, including its own code, goes through the harness, so that one scheduler shares the GPUs of a search and keeps to its budget (§ 5.3). The agent reaches the three components through four commands, qda to build a recipe, kl to score a checkpoint, qsched for any other GPU job and handin to submit its final checkpoints.

**Covers:** § 5, The QDA System (opening)
