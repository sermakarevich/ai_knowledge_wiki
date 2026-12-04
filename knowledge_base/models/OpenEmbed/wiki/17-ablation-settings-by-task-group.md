[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Ablation Settings by Task Group (CLS / VQA / RET / GRD / Overall)
**In one sentence:** Stage-1 ablations broken down by CLS/VQA/RET/GRD show peak LR 3×10−4 (72.61 overall), smaller batches at fixed pairs (73.46), OOD same-source sets (+1.47 to 74.08 via RET), vision adapters at α=2 without DataComp-1B (77.33), and a 30-dataset reference that trails the curated mixture by 12.05 image points, while stage-2 distillation adds +4.0 CLS / +1.9 VQA / +2.0 RET / <0.5 GRD but also transfers teacher errors.
## Key points
- Peak learning rate sweep (2,000 steps × 4,096 pairs): 3×10−5 → 69.46, 1×10−4 → 71.57, 3×10−4 → 72.61 (66.6 CLS / 74.2 VQA / 69.8 RET / 92.2 GRD), 6×10−4 → 71.99.
- Batch size at fixed 8.2M pairs: 4,096 × 2,000 steps scores 72.61 while 2,048 × 4,000 steps scores 73.46 (67.7 / 75.2 / 70.5 / 92.5).
- Data coverage (2,000 steps): adding 8 training sets for OOD tasks moves baseline 72.61 → 74.08, driven by RET 69.8 → 73.8 (CLS 66.6 → 67.5, VQA 74.2 → 73.8, GRD 92.2 → 91.9).
- Lean recipe at 8.2M pairs (105 datasets, 0.1× editing weight, exact-only exclusion): frozen tower 75.82 → α=2 vision adapters 76.61, and α=2 without the 13 DataComp-1B sets reaches 77.33 (71.0 / 77.6 / 76.1 / 96.3).
- Final recipe at 26.1M pairs (109 datasets): without explicit negative pages 77.23 → with explicit negative page in 8 document sets 77.34 (71.1 / 76.7 / 76.5 / 96.9), the final model's stage 1.
- Removing the 17 same-source sets of the 13 OOD tasks drops the final stage-1 from 77.34 → 69.99 (68.0 / 66.3 / 70.8 / 81.6), and freezing the vision tower drops it to 76.10.
- The 30-dataset reference mixture scores 65.29 on images — 12.05 points below the curated mixture (SE 2.45; trailing on 34/36 tasks) — with −26.14 (SE 4.35) on the 13 same-source tasks accounting for 78% of the gap.
- Stage-2 distillation at 2B vs matched non-distilled control (79.07 vs 76.72 images; 80.5 vs 78.0 VisDoc) adds "+4.0 points on classification, +1.9 on VQA, +2.0 on retrieval, and < 0.5 on grounding," but transfers the 8B teacher's Country211 error/bias (teacher 27.3 vs stage-1 28.7; Costa Rica predicted 27 times for 2 ground-truth images; student 22 predictions, matching-teacher error share 13% → 26%).
---
## Stage-1 ablation table (CLS / VQA / RET / GRD / Overall)
**Covers:** Setting CLS VQA RET GRD Overall table

| Setting | CLS | VQA | RET | GRD | Overall |
|---|---|---|---|---|---|
| Peak LR (2,000 steps × 4,096 pairs) 3×10−5 | 63.9 | 71.6 | 65.6 | 89.5 | 69.46 |
| 1×10−4 | 65.3 | 73.9 | 68.4 | 91.2 | 71.57 |
| 3×10−4 | 66.6 | 74.2 | 69.8 | 92.2 | 72.61 |
| 6×10−4 | 66.1 | 72.3 | 69.5 | 93.3 | 71.99 |
| Batch size at fixed 8.2M pairs: 4,096 × 2,000 steps | 66.6 | 74.2 | 69.8 | 92.2 | 72.61 |
| 2,048 × 4,000 steps | 67.7 | 75.2 | 70.5 | 92.5 | 73.46 |
| Data coverage (2,000 steps): baseline mixture | 66.6 | 74.2 | 69.8 | 92.2 | 72.61 |
| + 8 training sets for OOD tasks | 67.5 | 73.8 | 73.8 | 91.9 | 74.08 |
| First recipe at 99.3M pairs (97 datasets, frozen vision tower): end of stage 1 (step 13,909) | 70.3 | 75.7 | 75.3 | 95.7 | 76.31 |
| Lean recipe at 8.2M pairs (105 datasets, 0.1× editing weight, exact-only exclusion): frozen vision tower | 68.9 | 76.8 | 74.7 | 94.1 | 75.82 |
| + rank-64 adapters in all 24 vision blocks, α=64 (α/r=1) | 68.4 | 76.1 | 74.5 | 96.2 | 75.67 |
| α=16 | 69.5 | 76.5 | 75.5 | 96.2 | 76.42 |
| α=6.4 (α/r=1/10) | 69.9 | 77.2 | 75.1 | 96.3 | 76.59 |
| α=2 (α/r=1/32) | 70.0 | 77.2 | 75.2 | 95.9 | 76.61 |
| α=2, without the 13 DataComp-1B sets | 71.0 | 77.6 | 76.1 | 96.3 | 77.33 |
| frozen tower, language-model adapters at rank 128 | 69.6 | 76.3 | 75.1 | 94.0 | 75.99 |
| Lean recipe at 24.6M pairs, vision adapters at α=2 (6,932 / 6,988 steps): with the 13 DataComp-1B sets | 71.9 | 77.1 | 76.5 | 97.0 | 77.66 |
| without them | 71.2 | 76.4 | 76.3 | 97.2 | 77.21 |
| Final recipe at 26.1M pairs (109 datasets: clean recipe's stage-1 data + 17 document sets): without explicit negative pages (7,590 steps) | 71.1 | 76.4 | 76.4 | 97.1 | 77.23 |
| + explicit negative page, where available, in 8 document sets (7,862 steps; final model's stage 1) | 71.1 | 76.7 | 76.5 | 96.9 | 77.34 |
| Ablations of final model's stage 1: as trained | 71.1 | 76.7 | 76.5 | 96.9 | 77.34 |
| without the 17 same-source sets of the 13 OOD tasks (92 datasets, 7,730 steps) | 68.0 | 66.3 | 70.8 | 81.6 | 69.99 |
| frozen vision tower, no adapters in its 24 blocks (7,862 steps) | 69.4 | 75.9 | 75.5 | 95.1 | 76.10 |
| 30-dataset reference mixture: step 7,000 (17.7M pairs) | 65.6 | 63.5 | 65.9 | 74.4 | 66.11 |
| step 8,500 (21.5M pairs) | 65.0 | 63.2 | 65.3 | 74.6 | 65.64 |
| end, step 10,339 (26.1M pairs) | 64.9 | 62.9 | 64.9 | 73.5 | 65.29 |

## Reference mixture vs curated mixture
**Covers:** splits paragraph (20 in-distribution MMEB-V2 + 10 VisRAG/ColPali sets; Tab. S12 / S11 / S26)

- Reference pool: "the 20 in-distribution MMEB-V2 image sets plus 10 VisRAG and ColPali document sets (1,045,501 records total; Tab. S12)."
- Repetition: "Because 1.05M records cannot fill 26.1M pairs under our six-pass cap, each reference record is sampled ∼25 times on average (7–77 passes across datasets vs. ≤ 6 in our mixture); over the final third of training, this repetition lowers its image score by 0.82 points (SE 0.17; Tab. S11)."
- Headline gaps: "The reference run scores 65.29 on images—12.05 points below our curated mixture (SE 2.45; trailing on 34/36 tasks)— and 74.43 on VisDoc (−3.81, SE 0.51; trailing on 23/24 tasks)."
- Image breakdown: "it trails by 3.31 (SE 0.70) across the 20 shared ID tasks and by 22.98 (SE 4.06) across the 16 OOD tasks: −26.14 (SE 4.35) on the 13 tasks with same-source splits (78% of the total gap) and −9.27 on the three zero-shot tasks (ImageNet-A, ImageNet-R, ObjectNet)."
- VisDoc breakdown: "the deficit grows from −1.95 on in-domain VisRAG tasks to −4.19 on ViDoRe V1, −6.05 on ViDoRe V2, and −3.42 on ViDoSeek/MMLongBench."
- Held-out: "On held-out ViDoRe V3, it scores 46.31, trailing our stage-1 checkpoint by 6.52 points (SE 0.45; unchanged after corpus-page deduplication, Tab. S26)."

## Table S12: 30 datasets in the reference mixture
**Covers:** Table S12 dataset ID, record count, planned passes

Sources per chunk: "MMEB-train (TIGER-Lab/MMEB-train [38], original splits capped at 50K or 100K), VisRAG in-domain (openbmb/VisRAG-Ret-Train-In-domain-data [122]), and ColPali (vidore/colpali train set [21])."

| Dataset | Records | Passes | Dataset | Records | Passes |
|---|---|---|---|---|---|
| MMEB-train: 20 datasets, 857,694 records | | | VisRAG in-domain: 6 datasets, 118,476 records | | |
| mmeb/ImageNet-1K | 100,000 | 21.5 | visdoc/visrag arxivqa | 22,454 | 10.6 |
| mmeb/N24News | 48,544 | 31.0 | visdoc/visrag chartqa | 4,216 | 10.6 |
| mmeb/HatefulMemes | 8,500 | 31.6 | visdoc/visrag infovqa | 17,655 | 10.6 |
| mmeb/VOC2007 | 7,844 | 32.9 | visdoc/visrag mpdocvqa | 10,553 | 10.6 |
| mmeb/SUN397 | 19,666 | 32.8 | visdoc/visrag plotqa | 55,440 | 10.6 |
| mmeb/OK-VQA | 9,007 | 32.2 | visdoc/visrag slidevqa | 8,158 | 10.6 |
| mmeb/A-OKVQA | 17,052 | 31.5 | ColPali train set: 4 datasets, 69,331 records | | |
| mmeb/DocVQA | 39,460 | 40.9 | visdoc/colpali docvqa | 39,276 | 7.0 |
| mmeb/InfographicsVQA | 23,944 | 44.9 | visdoc/colpali tatdqa | 12,409 | 10.6 |
| mmeb/ChartQA | 28,127 | 34.4 | visdoc/colpali infovqa | 10,037 | 10.6 |
| mmeb/Visual7W | 69,756 | 30.8 | doc/colpali train | 7,609 | 41.1 |
| mmeb/VisDial | 99,196 | 21.7 | 30 datasets, 1,045,501 records | | |
| mmeb/CIRR | 25,892 | 31.1 | | | |
| mmeb/VisualNews t2i | 49,938 | 32.3 | | | |
| mmeb/VisualNews i2t | 99,883 | 16.1 | | | |
| mmeb/MSCOCO t2i | 50,000 | 32.3 | | | |
| mmeb/MSCOCO i2t | 99,997 | 16.1 | | | |
| mmeb/NIGHTS | 15,941 | 30.4 | | | |
| mmeb/WebQA | 17,165 | 31.3 | | | |
| mmeb/MSCOCO grd | 27,782 | 77.4 | | | |

## Stage-2 studies: effect of distillation
**Covers:** E. Stage-2 studies / E.1 Effect of distillation (Table 3d, Fig. S3, Fig. S2)

- "Table 3d and Fig. S3 compare stage-1 checkpoints, matched stage-2 continuations without distillation, and the final distilled models across scales."
- Opposite order: "EmbeddingGemma 2 [107] reverses our stage order, distilling from Gemini Embedding 2 [96] during pre-fine-tuning before contrastive fine-tuning. At roughly matched compute (Table 3 of [107]), continuing distillation slightly lowers its MMEB-V2 image score (50.1 → 49.7), whereas switching to contrastive fine-tuning raises it to 54.7. This mirrors our matched control: in both pipelines, continuing the first-stage objective saturates, whereas introducing the complementary objective yields substantial gains."
- Per-group gains at 2B: "Relative to the matched non-distilled control (79.07 vs. 76.72 on images; 80.5 vs. 78.0 on VisDoc), distillation adds +4.0 points on classification, +1.9 on VQA, +2.0 on retrieval, and < 0.5 on grounding, with +9.4 across the three zero-shot tasks (ImageNet-A/R, ObjectNet) versus +1.7 across the remaining 33."
- VisDoc concentration: "On VisDoc, the four largest task gains (+10.4, +9.2, +5.2, +5.0) contribute 50% of the total improvement, while 3 of the 24 tasks slightly decline."
- "Task-level transfer. Across tasks in the first recipe, student gains track the teacher's lead over the matched supervised continuation (Fig. S2)." Figure fit line in chunk: "fit: 0.60 + 0.28 x (r = 0.65)" with gain = teacher's lead; labeled points include ImageNet-A, FashionIQ, Visual7W, ScienceQA, VizWiz, A-OKVQA, Place365, HatefulMemes.
- Error transfer: "Distillation also transfers teacher errors. In the first recipe, the 8B teacher trails our stage-1 checkpoint on Country211 (27.3 vs. 28.7) and exhibits strong class bias, predicting Costa Rica 27 times for 2 ground-truth images. Distillation transfers this bias to the student (22 predictions), doubling the share of student errors matching the teacher's from 13% to 26% and motivating domain-level teacher selection."

## Stage-2 teachers
**Covers:** E.2 Teachers (Table S13, truncated in chunk)

- "Table S13 compares three stage-2 runs of the first recipe under matched initialization, steps, and training data using the 8B teacher, the 9B teacher, or their averaged similarity matrices (the 9B and merged runs additionally cover five recognition sets" — chunk ends mid-sentence; no further teacher-comparison numbers present in this chunk.
**Covers:** chunk 17-setting-cls-vqa-ret-grd-overall (stage-1 CLS/VQA/RET/GRD/Overall ablations, 30-dataset reference Table S12, E. Stage-2 distillation E.1–E.2)
