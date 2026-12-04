[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Results
**In one sentence:** Automatically optimized memory harnesses score 56.0 on average, beating the best human-written seeds by 11.4 points and the generic harness by 19.9 points, and distilling those runs into the model keeps part of the gain (43.1 vs 37.6).
## Key points
- Both task agent and meta agent are Kimi-K2.6; optimization starts from four human-written seed harnesses (Summary, Retrieval, Skill, Hypothesis), evaluates each over five runs, and revises the top four each iteration.
- Distillation uses LoRA rank 64 on attention projection layers, training on early (train) subtasks and testing on later (test) subtasks split at a Continual Learning Bench phase transition.
- Best-per-task optimized harnesses average 56.0, which is +11.4 over best human-written seeds per task and +19.9 over Generic; the largest task gain is +20.6 on Codebase.
- On Spectrum, Generic and Optimized start nearly tied on the first subtask (21.7 vs 21.9) but diverge to test means of 42.5 vs 49.9 as experience accumulates.
- Harness Distillation reaches 43.1 mean test score vs 37.6 for SFT on generic trajectories (+5.5 points, +14.6%) and vs 36.1 for No SFT (+7.0, descriptive since base model was evaluated separately).
- Search is inefficient without selection: 37 of 44 generated revisions fail to beat the previous best; Database and Spectrum peak in the first search generation (53.8 and 49.9) with no further gains, while Codebase climbs to 64.3 by the fourth generation.
- Codebase case study: Summary harness scores 34.3 (vs Generic 33.5, best seed 43.7); reusing paths plus failure rules reaches 52.2, then compact quickstart + indexed registry + separate fix files reaches 55.7, while a last-two-fixes-only variant only reaches 36.6.
---
## Setup and baselines
**Covers:** Results — setup, baselines, and distillation comparison design

The chunk uses Kimi-K2.6 as both task agent and meta agent. Harness optimization begins with four human-written seed harnesses — Summary, Retrieval, Skill, and Hypothesis. Each harness is evaluated over five repeated runs and the top four harnesses are selected for revision in each iteration. For distillation, LoRA with rank 64 is applied to the attention projection layers. The first part of each Continual Learning Bench task stream is used as train subtasks and the later part as test subtasks, with the split at a designed phase transition.

| Baseline | What happens at each subtask boundary |
|---|---|
| No Memory | Base model context is cleared; no summary or memory directory is kept, so nothing carries across subtasks |
| Summary-Based Compaction | Model context is summarized and the summary is passed to the next subtask |
| Generic harness | Model follows task-independent LOAD and OFFLOAD instructions, with files carrying information across boundaries |
| Human-Written harnesses | The seed harnesses evaluated in the first optimization iteration |

For distillation, two SFT settings are compared: SFT on Generic Trajectories (collected with the generic harness) and SFT on Optimized Trajectories (collected with the optimized harness). The Self-Improving Memory model is trained by rewriting the optimized-harness trajectories with the generic instructions. Both fine-tuned models and the No SFT reference use the same harness at evaluation.

## Automatic harness optimization delivers substantial gains
**Covers:** Results — automatic harness optimization gains

The best observed optimized harness is selected separately for each task. Averaging the three selected task scores gives:

| Setting | Mean score |
|---|---|
| Optimized (best per task, averaged) | 56.0 |
| Best human-written seed per task | 44.6 (56.0 − 11.4) |
| Generic | 36.1 (56.0 − 19.9) |

The optimized harnesses beat the selected human-written seeds on all three tasks, with the largest gain on Codebase (20.6 points). On Spectrum, Generic and Optimized have nearly the same raw first-subtask score (21.7 and 21.9), but reach test means of 42.5 and 49.9 as experience accumulates. Both the seeds and optimized harnesses are selected by task score, so these are the best observed scores among evaluated candidates.

> "Averaging the three selected task scores gives a mean of 56.0, an improvement of 11.4 points over the human-written seeds selected for each task and 19.9 points over Generic (Figure 4)."

## Training internalizes part of these gains
**Covers:** Results — harness distillation to weights

The model is fine-tuned on demonstrations from train subtasks and tested on test subtasks of the same tasks after domain shifts. Across ten matched evaluation seeds:

| Setting (all run with generic harness) | Mean test score |
|---|---|
| Harness Distillation (SFT on optimized trajectories, prompts swapped to generic) | 43.1 |
| SFT on generic trajectories | 37.6 |
| No SFT (same reference evaluation as Generic) | 36.1 |

That is +5.5 points (+14.6%) over SFT on generic trajectories, and +7.0 over No SFT — the latter described as descriptive because the base model was evaluated separately. The authors state the improved test scores show the fine-tuned model generalizes within the same tasks under domain shift using generic memory instructions, and hypothesize the gain partly reflects improved memory organization and retrieval plus task-solving behavior, adding that isolating the mechanism needs direct behavioral analysis.

> "Across ten matched evaluation seeds, Harness Distillation reaches an overall mean test score of 43.1 versus 37.6 for SFT on generic trajectories, a gain of 5.5 points (14.6%, Figure 5)."

## Meta-optimization requires evaluation and selection
**Covers:** Results — search efficiency and progress

Across the completed searches, 37 of 44 generated revisions fail to beat the best score from previous iterations. Database and Spectrum reach 53.8 and 49.9 in the first search generation and make no further gains, while Codebase improves through the fourth generation to 64.3. The chunk concludes progress therefore depends on evaluating proposals and retaining the best observed designs.

## Case study of meta-optimization
**Covers:** Results — Codebase harness revision trace (Figure 7)

Trajectory reports guide revisions of the Codebase memory harness:

| Step | Harness change | Score |
|---|---|---|
| Start: Summary harness | Monolithic growing notes, repeated repository discovery | 34.3 (vs Generic 33.5, best seed 43.7) |
| Revision 1 | Reuses recorded paths, retains failure rules | 52.2 |
| Revision 2 | Compact quickstart, indexed registry, separate fix files (fixes append-only file with no symptom-to-fix index) | 55.7 |
| Alternative Summary revision | Retains details of only the last two fixes | 36.6 |

## Conclusion
**Covers:** Results — Conclusion restatement of numbers

The chunk restates the pipeline as Discover-Demonstrate-Distill: the model discovers task-tailored memory instructions, demonstrates them in its own trajectories, and is fine-tuned on those demonstrations so it manages memory under a single generic harness. It reports optimized harnesses at 56.0 versus 44.6 for the best human-written seed and 36.1 for Generic, and distillation at 43.1 versus 37.6 for training on generic-harness trajectories.
