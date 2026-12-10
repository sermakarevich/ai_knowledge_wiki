[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Long-Run Failure Recovery: Crash Fix and Resume in Coding-Agent Training
**In one sentence:** AutoRL sustains a 79-step LongCat-Flash-Lite coding-agent run through 11 crashes by resuming from valid checkpoints and revising numerical settings, lifting SWE-task pass@1 from 52.29% to a 65.13% peak at step 55.
## Key points
- The run hits 11 distinct failures — seven NaN failures, one dtype mismatch, and three worker or communication failures — and resumes from a valid checkpoint after each to reach step 79.
- Across 15 evaluations through step 75, pass@1 rises from 52.29% to a peak of 65.13% at step 55 and finishes at 63.20%, a final gain of 10.91% and a peak gain of 12.84% over the starting model.
- First stability repair tightens log-ratio clipping from [−13, 5] to [−5, 3], sets the probability-ratio spike limit to 5, lowers learning rate and minimum learning rate from 5 × 10−6 to 2 × 10−6, and enables FP32 accumulation in MoE components.
- Enabling FP32 residuals introduces a new dtype-mismatch failure, so AutoRL disables that option while retaining the reduced learning rate, MoE precision setting, and update constraints, then resumes from checkpoint 22.
- Checkpoint 22 is reused several times, explaining repeated step labels in Figure 5, and a later NaN failure near step 43 is likewise followed by resumption from a saved checkpoint.
- At a matched budget of 273 completed training steps on Qwen3-4B, AutoRL reaches 41.58% accuracy versus 32.11% for the general agent (Codex with gpt-6.1-sol backend), a +9.47% gap, peaking at step 180 versus step 100.
- AutoRL generates 131 initial candidates across eight categories versus 21 proposals across five categories, applies 20 and reverts 4 (20% reverted) versus 6 applied and 3 reverted (50% reverted).
- The general agent uses 4 checkpoint rewinds, reaching 151 distinct step indices with 122 repeated steps (44.7%), while AutoRL reaches 273 distinct indices with 0 rewinds, reverting 4 changes via online HOT control.
---
## Figure 5: recovering from failures during LongCat-Flash-Lite training
The curve shows evaluations on SWE-related tasks, with a star marking the highest pass@1. Red dashed lines indicate failures. Paired crosses and dots connect the 11 failures to their recovery checkpoints, with labels giving the failure step and restored checkpoint (e.g. 9→8, 18→17, 19→18, 18→18, 22→22, 23→22, 22→22, 37→36, 43→42, 65→65, 77→76). The upper axis gives elapsed wall-clock time. Two representative repairs are highlighted.
## Continued learning across failures
The run encounters 11 distinct failures: seven NaN failures, one dtype mismatch, and three worker or communication failures. Training resumes from a valid checkpoint after each failure, with agent-directed repairs and restarts allowing the run to reach step 79.

| Measure | Value |
|---|---|
| Failures | 11 (7 NaN + 1 dtype mismatch + 3 worker/communication) |
| Final step reached | 79 |
| Evaluations through step 75 | 15 |
| Starting pass@1 | 52.29% |
| Peak pass@1 | 65.13% at step 55 |
| Final pass@1 | 63.20% |
| Final gain over start | 10.91% |
| Peak gain over start | 12.84% |

Verbatim: "Checkpoint recovery and targeted repair preserve learning progress across repeated interruptions."
## Adapting the recipe for recovery
Repeated NaN failures and stalled jobs prompt AutoRL to revise numerical settings before resuming from saved checkpoints:

| Setting | Before | After |
|---|---|---|
| Log-ratio clipping | [−13, 5] | [−5, 3] |
| Probability-ratio spike limit | — | 5 |
| Learning rate | 5 × 10−6 | 2 × 10−6 |
| Minimum learning rate | 5 × 10−6 | 2 × 10−6 |
| MoE precision | — | FP32 accumulation enabled |

By adjusting update magnitude and numerical precision, AutoRL changes the conditions that led to failure before continuing. Restoring model and optimizer states lets it test the revised configuration while building on prior learning.
## Revising a repair when new problems emerge
An attempted repair introduces a new failure: enabling FP32 residuals causes a dtype mismatch. AutoRL disables that option while retaining the reduced learning rate, MoE precision setting, and existing update constraints, then resumes from checkpoint 22. Several attempts reuse checkpoint 22, explaining the repeated step labels in the figure. A later NaN failure near step 43 is likewise followed by resumption.

Verbatim: "This recovery depends on identifying which part of a repair failed." Reverting the incompatible residual setting preserves the other numerical adjustments, letting the next attempt build on the earlier diagnosis. The chunk concludes that AutoRL can "sustain stable supervision and continuous research during ongoing RL training" and "reduce the supervisory burden of human RL researchers and enable long-horizon unattended RL training."
## 4.1 Comparison with General Agent (as present in this chunk)
Both systems use gpt-6.1-sol as backend LLM and start from the same Qwen3-4B model, training data, and evaluation settings, compared over a common budget of 273 completed training steps including steps repeated after rollback. Figure 6 panels cover (a) exploration and reliability, (b) training-budget allocation, and (c) performance at matched budget.

| Comparison | General Agent (Codex) | AutoRL |
|---|---|---|
| Accuracy at matched budget | 32.11% | 41.58% (+9.47%) |
| Step of best result | 100 cumulative steps | peak at step 180 |
| Initial candidates | 21 proposals, 5 categories | 131 candidates, 8 categories |
| Applied / reverted | 6 applied, 3 reverted (50% reverted) | 20 applied, 4 reverted (20% reverted) |
| Distinct step indices | 151 | 273 |
| Repeated steps | 122 of 273 (44.7% repeated) | 0 repeated |
| Checkpoint rewinds | 4 | 0 (4 withdrawals via online HOT control) |

AutoRL also investigates answer parsing, reward verification, and reference correctness, extending search to defects in the learning signal, while the general agent emphasizes optimization and system configuration.

**Covers:** Figure 5 crash/recovery long run (failure-step → checkpoint pairs, 11 failures, pass@1 52.29% → 65.13% peak at step 55 → 63.20%) through Section 4.1 comparison setup and Figure 6(a–c) results present in chunk
