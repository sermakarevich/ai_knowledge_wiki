[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Ablation Delta Plots: Stage-2 Distillation Effects
**In one sentence:** Matched stage-2 ablations show 8B-teacher distillation lifts the pilot from 75.83 to 77.62 by closing 33% of the teacher gap where the teacher leads, while teacher choice, capacity/data, and the 2B document ladder add only small image changes but large VisDoc gains.
## Key points
- The matched distilled pilot reaches 77.62 versus 75.83 for supervised-only continuation, which degrades from stage 1 at 76.31.
- Per-task distillation gains correlate with the teacher's lead (r = 0.65; 0.37 excluding ImageNet-A), with mean 1.8, median 1.1, closing 33% of the gap across 28 tasks where the teacher leads.
- Across 8 tasks where the teacher trails (ImageNet-1K, VOC2007, Places365, VizWiz, MSCOCO, RefCOCO, RefCOCO-Matching, Visual7W-Pointing), mean shift is +0.2 (0.0 across 3 tasks with active distillation targets).
- The 9B-teacher student trails the 8B-teacher student by 0.5 points (teacher scores 81.44 vs 79.97 at 1024 width; student scores 77.64 vs 78.17), with ~3/4 of the gap on ImageNet-A (52.8 vs 67.5).
- Jointly adding rank-256 adapters, VisualNews, and recognition sets lifts the pilot from 77.62 to 78.13, while neither wider adapters nor data alone suffices.
- The 2B ladder's document expansion (+17 document sets, document distillation, 4,753 stage-2 steps) adds +3.80 VisDoc points (74.8 to 78.7) with image almost unchanged (+0.03).
- Without distillation stage 2 finishes at or below stage 1 at all four sizes, while adding distillation gives consistent gains (e.g. image +2.6 at 0.8B, +2.2 at 4B).
---
## Figure S2: per-task effect of 8B-teacher distillation
**Covers:** Figure S2, Table S14 top rows

> "Figure S2. Per-task effect of 8B-teacher distillation: distilled pilot versus the matched supervised continuation sharing initialization, steps, and data (Tab. S14)."

- X-axis in chunk text: "-10 -5 0 5 10 15" with extended ticks "-10 -5 0 5 10 15 20 25 30".
- X measure: "Teacher minus supervised continuation (hit@1)".
- Gains correlate with the teacher's lead: "r = 0.65; 0.37 excluding ImageNet-A, which contributes 27% of the total gain; mean 1.8, median 1.1".
- Claim: "closing 33% of the gap across the 28 tasks where the teacher leads."
- Where teacher trails (8 tasks: "ImageNet-1K, VOC2007, Places365, VizWiz, MSCOCO, RefCOCO, RefCOCO-Matching, Visual7W-Pointing"), "the mean shift is +0.2 (0.0 across the 3 tasks with active distillation targets)."
- Context note in chunk: "omitted by the 8B teacher, while grounding and VizWiz are excluded from distillation."

## Table S13: teacher comparison in stage 2
**Covers:** Table S13, Section E.3 lead-in

> "Table S13. Teacher comparison in stage 2 of the first recipe (matched initialization, steps, and data). Teacher score: MMEB-V2 image score of cached teacher embeddings at the distillation width under our protocol (full-width score in parentheses). Student score: resulting stage-2 model."

| Teacher | Width | Teacher score | (full width) | Student score |
|---|---|---|---|---|
| Qwen3-VL-Embedding-8B | 1,024 | 79.97 | (80.13) | 78.17 |
| WeMM-Embedding-9B | 1,024 | 81.44 | (81.80) | 77.64 |
| 8B + 9B, similarity average | 512 + 512 | 82.45 | (82.74) | 78.18 |

- "The 9B-teacher student trails the 8B-teacher student by 0.5 points, with roughly three quarters of the gap on ImageNet-A (52.8 vs. 67.5), where the 8B teacher leads stage 1 by +28.4 (yielding +18.6) versus +18.4 for the 9B teacher (+3.9)."
- "Across the other 35 tasks, the two students differ by −0.1 (SE 0.19), showing that a higher aggregate teacher score does not guarantee a stronger student."
- "Averaging both teachers matches the 8B-teacher run (SE 0.29)."

## Table S14: other stage-2 settings
**Covers:** Section E.3, Table S14

Setup from chunk: "top two blocks vary stage 2 of the first recipe (4,000 steps of 2,048 pairs at peak learning rate 10−4 from the 13,909-step frozen-tower stage-1 checkpoint), where the pilot distills from the 8B teacher with weight λ=0.5."

Objective, weight, logit scale:

| Stage-2 setting | CLS | VQA | RET | GRD | Overall |
|---|---|---|---|---|---|
| supervised contrastive only‡ | 69.9 | 75.0 | 74.8 | 95.7 | 75.83 |
| supervised + distillation, λ = 0.5 (pilot)‡ | 72.2 | 77.1 | 76.6 | 95.8 | 77.62 |
| pilot with λ = 1.0 | 72.1 | 77.6 | 76.8 | 95.4 | 77.76 |
| pilot with logit-scale cap 100 | 72.0 | 77.1 | 76.6 | 95.3 | 77.52 |

- "Without distillation, the supervised continuation degrades from stage 1 (76.31 → 75.83), whereas the matched distilled pilot reaches 77.62 (Fig. S2)."
- "Raising λ to 1.0 or capping the logit scale at 100 changes the score within roughly one standard error (+0.14 and −0.10)."

Capacity and data (on top of distillation):

| Stage-2 setting | CLS | VQA | RET | GRD | Overall |
|---|---|---|---|---|---|
| pilot with LoRA rank 256 | 72.2 | 77.4 | 76.9 | 95.7 | 77.81 |
| pilot + VisualNews (share 1.5) | 72.0 | 77.1 | 76.9 | 95.6 | 77.68 |
| pilot + VisualNews + recognition sets | 72.6 | 77.3 | 77.0 | 95.4 | 77.89 |
| rank 256, VisualNews (share 3) and recognition sets combined | 72.6 | 77.5 | 77.4 | 95.7 | 78.13 |
| the combination + full uCO3D, Country211 val. and MapQA | 73.0 | 77.5 | 77.3 | 95.5 | 78.17 |

- "Jointly adding rank-256 adapters, VisualNews, and recognition sets lifts the pilot from 77.62 to 78.13, whereas neither wider adapters nor data suffices alone."
- "Further adding recognition sets, the merged teacher, decoupled distillation, or the web pool shifts image scores by ≤ 0.2 points; we retain decoupled distillation for its document retrieval gains (Sec. F)."

Clean recipe (stage 1 with vision adapters α=2, 24.6M pairs; stage 2 with data of 105-dataset combination above, adapters trained):

| Stage-2 setting | CLS | VQA | RET | GRD | Overall |
|---|---|---|---|---|---|
| with the web pool, 8B teacher | 73.3 | 78.2 | 77.4 | 97.0 | 78.63 |
| with the web pool, merged 8B + 9B teacher | 73.0 | 78.1 | 77.9 | 96.8 | 78.67 |
| with the web pool, decoupled distillation | 73.5 | 78.2 | 77.7 | 97.0 | 78.80 |
| without the web pool in either stage (the clean recipe) | 73.1 | 77.9 | 77.5 | 97.2 | 78.59 |

Final recipe (final model's stage 2, 4,753 steps, from matching stage 1 of Tab. S11):

| Stage-2 setting | CLS | VQA | RET | GRD | Overall |
|---|---|---|---|---|---|
| as trained (the final model) | 74.1 | 77.8 | 78.1 | 97.5 | 79.07 |
| without the 17 same-source sets of the 13 OOD tasks, in both stages | 71.5 | 73.5 | 74.3 | 86.2 | 74.61 |
| frozen vision tower, in both stages | 73.2 | 77.8 | 77.7 | 95.0 | 78.39 |

- "Ablations of the final recipe. Running the final stage-2 recipe on the two stage-1 ablations of Tab. S11 (bottom block) only partially recovers their deficits: the gap from omitting same-source OOD sets narrows from 7.36 to 4.46 points (SE 1.16; 19.0 → 11.5 on the 13 OOD tasks and 0.8 → 0.5 on the other 23), and the frozen-tower deficit narrows from 1.24 to 0.68 (SE 0.28), with VisDoc shifting by +0.02 (SE 0.16) and −0.34 (SE 0.21)."
- Note: "λ: distillation weight; Share: sampling weight. ‡ Excludes all flagged records; other rows exclude only exact test items (Sec. K.1)."

## Section F: recipe ladder at 2B (Table S15)
**Covers:** Section F, Table S15

> "Table S15. Sequential 2B recipe ladder: each row cumulatively adds the stated change to the row above. OOD† : mean over the 13 OOD tasks with same-source data; ScienceQA: hit@1."

| Step (each row adds to the one above) | Image | ∆ | VisDoc | ∆ | OOD† | ScienceQA |
|---|---|---|---|---|---|---|
| clean recipe, before document expansion | 78.59 |  | 74.8 |  | 77.0 | 65.4 |
| + 17 document datasets, both stages | 78.62 | +0.03 | 78.7 | +3.80 | 76.9 | 65.5 |
| + explicit document negatives, both stages | 78.63 | +0.01 | 79.1 | +0.41 | 76.8 | 65.4 |
| + decoupled instead of standard KL | 78.74 | +0.11 | 79.7 | +0.60 | 76.9 | 67.2 |
| + 9B teacher, 14 document sets | 78.73 | −0.02 | 80.3 | +0.66 | 76.7 | 66.4 |
| + 9B teacher, 10 more sets, group τ (OpenEmbed-2B) | 79.07 | +0.34 | 80.5 | +0.16 | 77.2 | 66.2 |

Notes from chunk: "a Also distills document rows and extends stage 2 from 4,000 to 4,753 steps. b Assigns the 9B teacher to five newly distilled recognition sets and five image sets (previously 8B), with one learnable temperature per task group."
- "Expanding document coverage (+17 public document sets across both stages, coupled with document distillation and 4,753 stage-2 steps) drives the largest VisDoc gain (+3.8 points) while leaving image scores unchanged."
- "The next three refinements—explicit document negatives in eight sets, decoupled distillation [126], and assigning the 9B teacher to the 14 English question-to-page sets—each add +0.4–0.7 VisDoc points while shifting image scores by ≤ 0.11 (distilling all sets from the 9B teacher instead lowers image performance by 0.66; Tab. S16)."
- "On ViDoRe V3, reassigning the 14 English document sets to the 9B teacher lowers the score by 0.60 (SE 0.22) despite its +0.66 gain on MMEB-V2 VisDoc, whereas earlier steps improve both benchmarks (Sec. C.1)."
- "The final step (b in Tab. S15) adds +0.34 points on images (SE 0.17) and +0.16 on VisDoc (SE 0.16); Sec. I.1 summarizes the resulting configuration."
- "Earlier short stage-1 sweeps likewise isolated gains from a 10× higher peak learning rate (+3.2) and halved batch sizes (+0.9; Sec. D)."

## Figure S3: distillation across model sizes
**Covers:** Figure S3

> "Figure S3. Without distillation, stage 2 finishes at or below stage 1, whereas adding distillation yields consistent gains across all four model sizes."

- Bars show changes over stage 1 with baselines: "0.8B: image 73.2, VisDoc 75.9; 2B: image 77.3, VisDoc 78.2; 4B: image 78.7, VisDoc 79.1; 9B: image 79.7, VisDoc 80.1", with final scores in parentheses in the figure.
- Chunk lists plotted deltas including "+1.8 (78.5)", "+1.7 (80.5)", "+1.7 (81.6)", "+1.4 (82.4)" for with-KD bars and "−0.8 (75.9)", "0.0", "−0.3", "−0.6 (78.0)", "−0.4 −0.3", "(78.3) (78.8)", "−0.4 −0.3", "(79.3) (79.8)" for without-KD bars across image (36 tasks) and VisDoc (24 tasks) at 0.8B, 2B, 4B, 9B.
- Footer values: "KD: +2.6 / +2.6" (0.8B), "KD: +2.4 / +2.5" (2B), "KD: +2.2 / +2.8" (4B), "KD: +1.8 / +2.6" (9B), reporting "gains over the matched undistilled stage-2 control (sharing identical data, steps, adapter widths, and initialization)."

**Covers:** Figure S2 (x-axis −10 −5 0 5 10 15; teacher-minus-supervised hit@1) through Figure S3, Tables S13–S15, Sections E.3–F (stage-2 teacher choice, objective/weight/logit-scale, capacity/data, clean/final recipes, 2B ladder)
