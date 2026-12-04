[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# ViDoRe V2 (nDCG@10) and DOCCI Test (R@1)
**In one sentence:** OpenEmbed-2B and OpenEmbed-9B score 63.9/65.5 and 67.7/68.2 on ViDoRe V2 (all/en nDCG@10) and 94.7/91.8 and 96.4/95.1 on DOCCI test (T→I / I→T R@1), placing them near measured open competitors and below Qwen3-VL-Embedding-8B on ViDoRe V2.
## Key points
- OpenEmbed-2B (measured) scores 63.9 ViDoRe V2 all and 65.5 en, with DOCCI test 94.7 T→I and 91.8 I→T.
- OpenEmbed-9B (measured) scores 67.7 ViDoRe V2 all and 68.2 en, with DOCCI test 96.4 T→I and 95.1 I→T.
- On ViDoRe V2 all/en, Qwen3-VL-Embedding-2B (measured) scores 66.9/68.6 and Qwen3-VL-Embedding-8B (measured) scores 71.1/71.7, both above OpenEmbed at matched scale in this table.
- On ViDoRe V2 all/en, WeMM-Embedding-2B (measured) scores 61.7/63.3 and WeMM-Embedding-9B (measured) scores 65.2/66.0, below OpenEmbed-2B and OpenEmbed-9B.
- Nemotron 3.5 Embed scores 62.9/64.2 at 1B and 67.6/68.4 at 8B on ViDoRe V2, but its DOCCI I→T values carry a `u` flag (37.6u at 1B, 80.4u at 8B) with T→I 46.5 and 83.1.
- Per-dataset Table S9 breaks ViDoRe V2 into ESG (human), Biomedical, Economics, ESG, and Mean, each as all and en; e.g. OpenEmbed-9B means are 67.7 all / 68.2 en.
- External reference rows are not re-measured here: Gemini Embedding 2, Amazon Nova, Voyage Multimodal 3.5, WeMM, and Qwen3-VL-8B values are listed as reported in Google Tab. 1 [96] or Tencent Tab. 3 [130], plus one Gemini MTEB re-test [78] row.
---
## Overall ViDoRe V2 and DOCCI test table
**Covers:** ViDoRe V2 (nDCG@10) all/en and DOCCI test (R@1) T→I / I→T comparison table

| Model | Source | ViDoRe V2 all | ViDoRe V2 en | DOCCI T→I | DOCCI I→T |
|---|---|---:|---:|---:|---:|
| OpenEmbed-2B (ours) | measured | 63.9 | 65.5 | 94.7 | 91.8 |
| OpenEmbed-9B (ours) | measured | 67.7 | 68.2 | 96.4 | 95.1 |
| WeMM-Embedding-2B [130] | measured | 61.7 | 63.3 | 94.1 | 94.4 |
| Qwen3-VL-Embedding-2B [56] | measured | 66.9 | 68.6 | 91.2 | 92.6 |
| Nemotron 3.5 Embed 1B [82] | measured | 62.9 | 64.2 | 46.5 | 37.6u |
| WeMM-Embedding-9B [130] | measured | 65.2 | 66.0 | 96.9 | 95.7 |
| Qwen3-VL-Embedding-8B [56] | measured | 71.1 | 71.7 | 94.3 | 95.6 |
| Nemotron 3.5 Embed 8B [82] | measured | 67.6 | 68.4 | 83.1 | 80.4u |
| Gemini Embedding 2 | MTEB re-test [78] | 64.7 | 65.6 | – | – |
| Gemini Embedding 2 | Google, Tab. 1 [96] |  | 64.9 | 93.4 | 91.3 |
| Amazon Nova Multimodal Embeddings [88] | Google, Tab. 1 [96] |  | 60.6 | 84.0 | 76.5 |
| Voyage Multimodal 3.5 [108] | Google, Tab. 1 [96] |  | 65.5 | 83.8 | 77.4 |
| WeMM-Embedding-2B | Tencent, Tab. 3 [130] |  | 61.4 | 94.0 | 90.6 |
| WeMM-Embedding-4B | Tencent, Tab. 3 [130] |  | 62.1 | 95.8 | 93.7 |
| WeMM-Embedding-9B | Tencent, Tab. 3 [130] |  | 66.3 | 96.7 | 92.8 |
| Qwen3-VL-Embedding-8B | Tencent, Tab. 3 [130] |  | 62.8 | 95.0 | 92.8 |

Notes from chunk only:
- `u` appears verbatim after the two Nemotron DOCCI I→T values (37.6u, 80.4u); the chunk does not define it.
- `–` appears verbatim for Gemini Embedding 2 (MTEB re-test) DOCCI cells.
- Google Tab. 1 rows leave the ViDoRe V2 `all` cell blank in the chunk text and give only the `en` value.

## Table S9: Per-dataset ViDoRe V2 scores (graded nDCG@10)
**Covers:** Table S9 caption and per-dataset scores across all four query languages (all) and English queries alone (en)

Verbatim caption in chunk:

> "Table S9. Per-dataset ViDoRe V2 scores (graded nDCG@10) across all four query languages (all; ESG human-labeled is English-only) and English queries alone (en)."

| Model | ESG (human) all | ESG (human) en | Biomedical all | Biomedical en | Economics all | Economics en | ESG all | ESG en | Mean all | Mean en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| OpenEmbed-2B (ours) | 69.4 | 69.4 | 66.3 | 67.7 | 58.5 | 61.5 | 61.6 | 63.4 | 63.9 | 65.5 |
| OpenEmbed-9B (ours) | 73.2 | 73.2 | 69.4 | 70.9 | 61.3 | 64.2 | 66.9 | 64.7 | 67.7 | 68.2 |
| WeMM-Embedding-2B [130] | 67.8 | 67.8 | 64.0 | 65.1 | 57.1 | 59.8 | 58.0 | 60.4 | 61.7 | 63.3 |
| Qwen3-VL-Embedding-2B [56] | 68.2 | 68.2 | 70.4 | 72.2 | 60.1 | 64.0 | 69.1 | 69.9 | 66.9 | 68.6 |
| WeMM-Embedding-9B [130] | 68.4 | 68.4 | 69.0 | 69.0 | 58.9 | 61.7 | 64.4 | 65.1 | 65.2 | 66.0 |
| Qwen3-VL-Embedding-8B [56] | 74.1 | 74.1 | 73.1 | 72.9 | 63.2 | 66.0 | 73.9 | 73.8 | 71.1 | 71.7 |
| Nemotron 3.5 Embed 1B [82] | 69.3 | 69.3 | 64.0 | 66.0 | 59.0 | 61.6 | 59.5 | 59.9 | 62.9 | 64.2 |
| Nemotron 3.5 Embed 8B [82] | 76.2 | 76.2 | 68.3 | 69.4 | 61.1 | 62.8 | 64.6 | 65.0 | 67.6 | 68.4 |
| Gemini Embedding 2 (MTEB re-test [78]) | 74.6 | 74.6 | 63.6 | 63.9 | 54.2 | 57.3 | 66.1 | 66.6 | 64.7 | 65.6 |

## Adjacent fragment present in the same chunk file (Tables S10/S11 and Stage-1 text)
**Covers:** Chunk lines 37–96 as stored; not ViDoRe V2/DOCCI, included only because the chunk file contains it

Verbatim claims present in the chunk file:

> "bed [35], which retrieves over a reasoning-augmented candidate index, OpenEmbed outperforms direct (non-CoT) inference at both scales (79.1/80.5 vs. 73.3/78.0 at 2B; 81.1/82.4 vs. 76.4/79.9 at 9B vs. 8B), whereas query-time chain-of-thought via a 30B reasoner lifts AntEmbed to 79.3/82.1 and 83.9/82.7."

Table S10 fragment (MMEB-V2 36-task Image hit@1 and 24-task VisDoc nDCG@5, Seed1.6 / AntEmbed comparison):

| Model | Inference mode | Image (36) | VisDoc (24) |
|---|---|---:|---:|
| AntEmbed-2B [35] | direct (aug. index) | 73.3 | 78.0 |
| AntEmbed-2B [35] | + 30B query CoT | 79.3 | 82.1 |
| OpenEmbed-2B | standard single-pass | 79.1 | 80.5 |
| AntEmbed-8B [35] | direct (aug. index) | 76.4 | 79.9 |
| AntEmbed-8B [35] | + 30B query CoT | 83.9 | 82.7 |
| Seed1.6-Embedding [7] | closed API | 78.0 | 82.4 |
| OpenEmbed-9B | standard single-pass | 81.1 | 82.4 |

Stage-1 studies fragment claims, verbatim structure only:
- Four 2B stage-1 recipes: first recipe (frozen vision tower, 99.3M pairs, 13,909 steps, 97 unmarked datasets in Tab. S23); lean recipe (105 datasets adding Tab. S21, editing data 0.1x, exact-only dedup, 8.2M or 24.6M pairs); clean recipe (lean without web pool, 92 datasets, vision-tower LoRA alpha=2 at 24.6M pairs); final recipe (clean mixture plus 17 document datasets; 109 datasets, 26.1M pairs).
- Data coverage: adding same-source sets for five OOD tasks to 8.2M-pair run raises 36-task mean by +1.47 (+11.9 on those five; -0.2 on remaining 31).
- Vision-tower LoRA: rank-64 adapters at alpha=64 hurt (-0.16, SE 0.24) vs frozen; alpha 16/6.4/2 gain +0.59 (0.25), +0.77 (0.30), +0.79 (0.24); alpha=2 adopted.
- Training scale, web pool, batch size, and final-model stage-1 ablations are stated in the chunk but belong to other wiki pages; no ViDoRe V2/DOCCI numbers are given for them here.
