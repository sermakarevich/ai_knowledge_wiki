[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix B: Complete Results on MMEB-V2
**In one sentence:** Appendix B expands the main MMEB-V2 results with extra baselines and per-task breakdowns, showing OpenEmbed-2B beats Qwen3-VL-Embedding-2B on in-distribution and same-source OOD groups but trails WeMM-Embedding-2B slightly, most on OOD tasks without same-source data.
## Key points
- Table S1 expands Table 1 with extra baselines, Table S2 reports per-task image scores at end of stage 1 and for final models, and Figure S1 plots per-task differences against WeMM-Embedding at 2B and 9B.
- OpenEmbed-2B scores 80.2 on the 20 tasks with an MMEB-V2 training split and 77.2 on the 13 out-of-distribution (OOD) tasks supplemented with same-source data.
- On those two groups, WeMM-Embedding-2B scores 80.4 and 78.2, and Qwen3-VL-Embedding-2B scores 75.3 and 73.0.
- OpenEmbed-2B leads Qwen3-VL-Embedding-2B on both groups by 4.9 and 4.3 points, while trailing WeMM-Embedding-2B more on the 13 OOD tasks (1.0 vs. 0.3).
- On the three OOD tasks without same-source data, OpenEmbed-2B scores 79.8, behind Qwen3-VL-Embedding-2B (81.7) and WeMM-Embedding-2B (81.3).
- On 24 visual-document tasks, OpenEmbed-2B scores 80.48 versus 80.42 for WeMM-Embedding-2B (whose reproduced score is within 2.1 points per task of its reported 80.75).
- Figure S1 mean gap OpenEmbed minus same-size WeMM-Embedding is −0.63 at 2B and −0.75 at 9B, with −14.0 and −6.7 on ScienceQA alone.
---
## Grouped results by training-data coverage
**Covers:** Appendix B intro paragraph

> "Grouped by training-data coverage, OpenEmbed-2B scores 80.2 on the 20 tasks with an MMEB-V2 training split and 77.2 on the 13 out-of-distribution (OOD) tasks supplemented with same-source data (vs. 80.4 and 78.2 for WeMM-Embedding-2B, and 75.3 and 73.0 for Qwen3-VL-Embedding-2B)."

> "OpenEmbed-2B leads Qwen3-VL-Embedding-2B on both groups (4.9 and 4.3 points), while trailing WeMM-Embedding-2B more on the 13 OOD tasks (1.0 vs. 0.3). On the three OOD tasks without same-source data, OpenEmbed-2B scores 79.8, behind Qwen3-VL-Embedding-2B (81.7) and WeMM-Embedding-2B (81.3)."

In plain words: group 1 = 20 tasks that have training data in MMEB-V2; group 2 = 13 OOD tasks where the authors added training data from the same source; group 3 = 3 OOD tasks with no same-source data.

## B.1. Visual-document tasks
**Covers:** Section B.1

The chunk evaluates "the 24 MMEB-V2 visual-document tasks (nDCG@5) under the protocol of Sec. A with a 9,216-token sequence limit (accommodating up to 8,192 visual tokens per page) and the official corrected splits (ViDoSeek-page-fixed and MMLongBench-page-fixed)."

Key numbers:

| Model | Visual-document score |
|---|---|
| WeMM-Embedding-2B (reproduced) | 80.42 versus its reported 80.75 (within 2.1 points on every task) |
| OpenEmbed-2B | 80.48 (Tab. S3) |

Training detail from the chunk:

> "Because visual-document evaluation encodes candidate pages without instruction text, the 17 document datasets added for our final models likewise omit candidate-side prompts during training."

## Table S1: Expanded MMEB-V2 results
**Covers:** Table S1 caption and rows

Caption facts from the chunk: Table S1 complements Table 1, "including SQA-dedup image means computed on the 695 uncontaminated ScienceQA test items (Sec. K.1)." Notes: "† Reported scores (GME from leaderboard maintainers; others from model authors). ‡ Evaluated under Ovis-VL-Embedding-2B's documented format and image bounds (Sec. A). Only ByteDance's DME and Seed1.6-Embedding (an API model of undisclosed size; VisDoc mean uses its corrected public submission scores, Sec. C.4) lack public weights."

Columns: Model, Size, Open (D/C/W), CLS, VQA, RET, GRD, Image, SQA-dedup, VisDoc.

Selected exact rows (Image = image mean; VisDoc = visual-document mean):

| Model | Size | Open (D/C/W) | CLS | VQA | RET | GRD | Image | SQA-dedup | VisDoc |
|---|---|---|---|---|---|---|---|---|---|
| EmbeddingGemma 2 | 0.4B | ✗/✗/✓ | 54.4 | 41.9 | 65.8 | 77.4 | 57.28 | – | 67.8 |
| OpenEmbed (ours) | 0.8B | ✓/✓/✓ | 67.9 | 74.2 | 74.2 | 96.5 | 74.93 | 75.15 | 78.5 |
| VLM2Vec-V2 § | 2B | ✓/✓/✓ | 62.9 | 56.4 | 69.6 | 77.1 | 64.92 | – | 69.2 |
| Ovis-VL-Embedding | 2B | ✗/✗/✓ | 76.9 | 82.1 | 77.7 | 95.2 | 80.62 | – | 80.5 |
| DME | 2B | ✗/✗/✗ | 68.6 | 76.2 | 75.6 | 94.3 | 75.91 | – | 79.9 |
| Qwen3-VL-Embedding ∗ | 2B | ✗/✗/✓ | 70.3 | 74.4 | 74.8 | 88.8 | 74.98 | 74.80 | 79.2 |
| Ovis-VL-Embedding‡ ∗ | 2B | ✗/✗/✓ | 75.2 | 79.9 | 75.2 | 92.8 | 78.45 | 78.25 | 79.5 |
| WeMM-Embedding ∗ | 2B | ✗/✗/✓ | 74.7 | 79.3 | 79.4 | 94.3 | 79.70 | 79.48 | 80.4 |
| OpenEmbed (ours) | 2B | ✓/✓/✓ | 74.1 | 77.8 | 78.1 | 97.5 | 79.07 | 79.23 | 80.5 |
| WeMM-Embedding ∗ | 4B | ✗/✗/✓ | 75.2 | 81.0 | 80.7 | 95.2 | 80.83 | 80.64 | 82.0 |
| OpenEmbed (ours) | 4B | ✓/✓/✓ | 74.5 | 80.5 | 79.8 | 97.3 | 80.46 | 80.48 | 81.6 |
| GME | 7B | ✗/✗/✓ | 57.6 | 34.6 | 71.2 | 59.5 | 55.93 | – | – |
| UniME-V2 | 7B | ✓/✓/✓ | 65.6 | 68.7 | 73.1 | 90.9 | 71.77 | – | 56.7 |
| Ops-MM-embedding-v1 | 7B | ✗/✗/✓ | 69.7 | 69.6 | 73.1 | 87.2 | 72.72 | – | 70.3 |
| RzenEmbed-v2 | 7B | ✗/✗/✓ | 70.6 | 71.7 | 78.5 | 92.1 | 75.92 | – | 77.1 |
| Ovis-VL-Embedding† | 9B | ✗/✗/✓ | 80.1 | 86.7 | 81.0 | 95.5 | 83.96 | – | 83.1 |
| DME | 9B | ✗/✗/✗ | 74.5 | 80.9 | 78.2 | 94.6 | 79.76 | – | 82.0 |
| Qwen3-VL-Embedding ∗ | 8B | ✗/✗/✓ | 74.2 | 81.3 | 80.1 | 92.2 | 80.13 | 79.94 | 82.5 |
| WeMM-Embedding ∗ | 9B | ✗/✗/✓ | 76.3 | 82.1 | 81.6 | 95.5 | 81.80 | 81.60 | 83.2 |
| OpenEmbed (ours) | 9B | ✓/✓/✓ | 75.7 | 81.0 | 80.1 | 97.6 | 81.05 | 81.04 | 82.4 |
| Seed1.6-Embedding (API, size undisclosed) | Undisclosed | ✗/✗/✗ | 75.1 | 74.9 | 79.3 | 89.1 | 77.99 | – | 82.4 |

Note: only OpenEmbed rows (plus VLM2Vec-V2 and UniME-V2) show ✓/✓/✓ for Open (D/C/W) in this table.

## Figure S1: Per-task gap vs WeMM-Embedding
**Covers:** Figure S1 caption and plotted values

> "Figure S1. Per-task hit@1 difference between OpenEmbed and same-size WeMM-Embedding (2B and 9B) under our protocol, sorted by the 2B gap. Blue: OpenEmbed ahead; red: behind (clipped at ±15; labels colored by category: classification, VQA, retrieval, grounding)."

> "The 36-task mean gap is −0.63 at 2B and −0.75 at 9B (−14.0 and −6.7 on ScienceQA alone)."

The per-task label text in the chunk body is garbled/OCR-broken, so individual task names and bars are not transcribed here — only the caption numbers above are usable facts from this chunk.

## Table S2: Per-task hit@1 (description only)
**Covers:** Table S2 caption start

> "Table S2. Per-task hit@1 on the 36 MMEB-V2 image tasks under our protocol (Sec. A). Split: ID, tasks with an MMEB-V2 training split; OOD†, OOD tasks covered by same-source training data (Sec. 2); OOD∗, OOD tasks with newly added training data from related external sources but no same-source training data (Tab. S21); OOD, remaining tasks without same-source training data. The OOD (3) group comprises ImageNet-A, ImageNet-R, and ObjectNet. Stage 1 denotes the final model's stage-1 checkpoint."

The chunk ends at the Table S2 header — no per-task rows are present in this chunk, so no S2 numbers are listed on this page.
