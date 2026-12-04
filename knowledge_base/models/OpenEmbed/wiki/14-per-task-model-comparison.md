[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Per-Task Model Comparison
**In one sentence:** Per-task MMEB-V2, visual-document (Table S3), embedding-width (Table S4), and held-out ViDoRe V3 results compare Qwen3-VL and WeMM baselines against OpenEmbed stage-1 and final checkpoints.
## Key points
- MMEB-V2 overall scores in the chunk table are 74.98 (Qwen3-VL-2B), 79.70 (WeMM-2B), 80.13 (Qwen3-VL-8B), 81.80 (WeMM-9B), 77.34 (Ours, stage 1), and 79.07 (Ours, final).
- ID (20-task) means are 75.30 / 80.42 / 81.86 / 83.01 / 78.61 / 80.16 and OOD† (13-task) means are 72.95 / 78.22 / 76.66 / 79.66 / 76.51 / 77.23 across the same six columns.
- On grounding (GRD), Ours final leads the table: MSCOCO 96.3, RefCOCO 98.9, RefCOCO-Matching 95.6, and Visual7W-Pointing 99.2.
- Table S3 visual-document means (VisDoc 24 tasks) are 80.42 for WeMM-2B and 80.48 for OpenEmbed-2B, with ViDoRe-V1 means 88.4 vs 88.0, ViDoRe-V2 means 59.6 vs 61.2, VisRAG means 88.6 vs 88.8, and OOD means 69.2 vs 68.6.
- At embedding width k = 64, OpenEmbed-2B retains 75.2/79.1 on images and 68.1/80.5 on documents, outperforming WeMM-Embedding-2B on both; for k ≥ 256 WeMM-Embedding-2B leads by 0.5–0.7 points on images while tying on documents.
- Stage 2 consistently adds 1.4–1.8 image points across widths, and shortened representations are made by truncating cached test embeddings to their first k dimensions and ℓ2-renormalizing before ranking.
- On held-out ViDoRe V3 at 2B, OpenEmbed-2B (56.9) leads WeMM-Embedding-2B (55.3) by +1.6 (SE 0.35) and Qwen3-VL-Embedding-2B (56.0) by +0.9 (SE 0.36), driven by cross-lingual retrieval on three French collections (+2.5, SE 0.60, and +3.8, SE 0.62).
- In the 9B group OpenEmbed-9B, WeMM-Embedding-9B, and Qwen3-VL-Embedding-8B score 59.7, 59.1, and 60.4, while OpenEmbed-2B and -9B trail Nemotron-1B and -8B by 2.55 (SE 0.37) and 1.86 points (SE 0.34).
---
## MMEB-V2 per-task table
**Covers:** Cat. / Task / Split / Qwen3-VL-2B / WeMM-2B / Qwen3-VL-8B / WeMM-9B / Ours, stage 1 / Ours, final

| Cat. | Task | Split | Qwen3-VL-2B | WeMM-2B | Qwen3-VL-8B | WeMM-9B | Ours, stage 1 | Ours, final |
|---|---|---|---|---|---|---|---|---|
| CLS | ImageNet-1K | ID | 77.7 | 86.5 | 82.0 | 86.1 | 83.3 | 84.0 |
| CLS | N24News | ID | 70.8 | 80.3 | 80.7 | 82.5 | 78.8 | 80.7 |
| CLS | HatefulMemes | ID | 65.7 | 70.8 | 77.3 | 77.6 | 67.5 | 69.9 |
| CLS | VOC2007 | ID | 92.4 | 95.2 | 93.4 | 95.5 | 96.1 | 95.8 |
| CLS | SUN397 | ID | 81.7 | 83.0 | 82.6 | 83.2 | 82.6 | 83.9 |
| CLS | Place365 | OOD† | 45.1 | 52.5 | 47.7 | 52.3 | 54.2 | 53.9 |
| CLS | ImageNet-A | OOD | 71.7 | 64.3 | 77.3 | 67.3 | 51.6 | 68.7 |
| CLS | ImageNet-R | OOD | 93.7 | 92.3 | 93.8 | 92.6 | 86.1 | 89.8 |
| CLS | ObjectNet | OOD∗ | 79.7 | 87.3 | 80.0 | 89.2 | 79.9 | 80.9 |
| CLS | Country211 | OOD† | 24.4 | 34.4 | 27.3 | 36.2 | 31.3 | 33.0 |
| VQA | OK-VQA | ID | 66.2 | 72.0 | 78.2 | 76.6 | 67.8 | 71.8 |
| VQA | A-OKVQA | ID | 61.6 | 63.0 | 73.1 | 66.3 | 60.7 | 61.5 |
| VQA | DocVQA | ID | 94.9 | 95.5 | 96.2 | 97.3 | 95.8 | 95.5 |
| VQA | InfographicsVQA | ID | 76.7 | 83.6 | 88.6 | 90.7 | 82.6 | 84.4 |
| VQA | ChartQA | ID | 65.6 | 75.5 | 74.7 | 80.9 | 73.2 | 72.9 |
| VQA | Visual7W | ID | 64.2 | 68.4 | 70.7 | 69.6 | 65.4 | 70.2 |
| VQA | ScienceQA | OOD† | 73.8 | 80.2 | 81.5 | 81.7 | 65.6 | 66.2 |
| VQA | VizWiz | OOD† | 61.9 | 67.4 | 64.3 | 68.7 | 71.5 | 71.0 |
| VQA | GQA | OOD† | 88.2 | 94.8 | 92.7 | 95.6 | 93.9 | 93.2 |
| VQA | TextVQA | OOD† | 90.4 | 92.6 | 92.8 | 93.7 | 90.6 | 91.5 |
| RET | VisDial | ID | 81.5 | 88.5 | 87.6 | 91.3 | 87.5 | 88.3 |
| RET | CIRR | ID | 65.3 | 71.1 | 74.7 | 74.8 | 67.5 | 70.4 |
| RET | VisualNews t2i | ID | 72.7 | 81.7 | 81.3 | 84.5 | 75.5 | 77.6 |
| RET | VisualNews i2t | ID | 75.5 | 84.1 | 85.3 | 86.3 | 79.5 | 80.6 |
| RET | MSCOCO t2i | ID | 77.9 | 80.7 | 81.2 | 82.3 | 78.3 | 81.0 |
| RET | MSCOCO i2t | ID | 74.7 | 76.5 | 78.8 | 78.9 | 74.2 | 77.0 |
| RET | NIGHTS | ID | 69.3 | 71.2 | 72.7 | 72.3 | 70.6 | 70.6 |
| RET | WebQA | ID | 89.8 | 91.7 | 91.6 | 92.1 | 90.2 | 90.7 |
| RET | FashionIQ | OOD† | 38.3 | 47.6 | 44.3 | 49.4 | 42.8 | 44.6 |
| RET | Wiki-SS-NQ | OOD† | 83.5 | 87.9 | 88.1 | 90.8 | 82.2 | 85.5 |
| RET | OVEN | OOD† | 76.7 | 77.4 | 79.0 | 79.8 | 76.7 | 76.3 |
| RET | EDIS | OOD† | 92.6 | 94.0 | 96.4 | 96.7 | 93.3 | 95.1 |
| GRD | MSCOCO | ID | 81.7 | 89.1 | 86.4 | 91.3 | 95.1 | 96.3 |
| GRD | RefCOCO | OOD† | 96.2 | 96.1 | 95.7 | 96.8 | 98.7 | 98.9 |
| GRD | RefCOCO-Matching | OOD† | 83.4 | 93.1 | 91.1 | 94.5 | 94.8 | 95.6 |
| GRD | Visual7W-Pointing | OOD† | 93.9 | 98.8 | 95.7 | 99.4 | 99.0 | 99.2 |
| | ID (20) | | 75.30 | 80.42 | 81.86 | 83.01 | 78.61 | 80.16 |
| | OOD† (13) | | 72.95 | 78.22 | 76.66 | 79.66 | 76.51 | 77.23 |
| | OOD (3) | | 81.70 | 81.30 | 83.70 | 83.03 | 72.53 | 79.80 |
| | Overall | | 74.98 | 79.70 | 80.13 | 81.80 | 77.34 | 79.07 |

## MMEB-V2 visual-document results (Table S3, nDCG@5)
**Covers:** Table S3 evaluated under our protocol; WeMM-2B vs OpenEmbed-2B

| Group | Task | WeMM-2B | OpenEmbed-2B |
|---|---|---|---|
| ViDoRe-V1 | arxivqa | 92.5 | 89.6 |
| | docvqa | 59.7 | 61.0 |
| | infovqa | 91.5 | 90.8 |
| | tabfquad | 95.1 | 95.6 |
| | tatdqa | 73.3 | 75.0 |
| | shiftproject | 87.8 | 86.6 |
| | syn. artificial intelligence | 97.0 | 97.5 |
| | syn. energy | 93.7 | 93.2 |
| | syn. government reports | 94.2 | 94.5 |
| | syn. healthcare industry | 98.8 | 95.9 |
| | mean | 88.4 | 88.0 |
| ViDoRe-V2 | esg reports (human) v2 | 63.9 | 63.7 |
| | biomedical lectures v2 | 60.1 | 62.6 |
| | economics reports v2 | 60.2 | 62.8 |
| | esg reports v2 | 54.1 | 55.7 |
| | mean | 59.6 | 61.2 |
| VisRAG | ArxivQA | 88.9 | 87.8 |
| | ChartQA | 87.7 | 88.3 |
| | MP-DocVQA | 88.7 | 89.8 |
| | SlideVQA | 96.5 | 96.1 |
| | InfoVQA | 93.9 | 93.9 |
| | PlotQA | 75.5 | 76.7 |
| | mean | 88.6 | 88.8 |
| OOD | ViDoSeek-page | 83.3 | 83.2 |
| | ViDoSeek-doc | 83.4 | 83.7 |
| | MMLongBench-page | 56.1 | 54.2 |
| | MMLongBench-doc | 54.1 | 53.2 |
| | mean | 69.2 | 68.6 |
| | VisDoc (24) | 80.42 | 80.48 |

## Embedding width (B.2, Table S4)
**Covers:** Truncated k-dimensional prefixes, ℓ2-renormalized, on 36 MMEB-V2 image tasks (hit@1) and 24 visual-document tasks (nDCG@5)

> "To evaluate shortened representations (Fig. 6a), we truncate cached test embeddings to their first k dimensions and ℓ2 -renormalize before ranking (Tab. S4)."

> "At k = 64, OpenEmbed-2B retains 75.2/79.1 on images and 68.1/80.5 on documents, outperforming WeMM-Embedding-2B on both; for k ≥ 256, WeMM-Embedding-2B leads by 0.5–0.7 points on images while tying on documents, and stage 2 consistently adds 1.4–1.8 image points across widths."

| Model | Image 64 | Image 128 | Image 256 | Image 512 | Image 1,024 | Image 2,048 | Doc 64 | Doc 256 | Doc 2,048 |
|---|---|---|---|---|---|---|---|---|---|
| OpenEmbed-2B | 75.2 | 76.9 | 77.9 | 78.4 | 78.8 | 79.1 | 68.1 | 76.5 | 80.5 |
| OpenEmbed-2B, end of stage 1 | 73.5 | 75.5 | 76.2 | 76.6 | 77.1 | 77.3 | – | – | – |
| WeMM-Embedding-2B | 74.3 | 77.0 | 78.6 | 79.0 | 79.3 | 79.7 | 61.2 | 76.5 | 80.4 |
| Qwen3-VL-Embedding-2B | 66.8 | 71.2 | 73.5 | 74.5 | 74.9 | 75.0 | – | – | – |

## Additional evaluations (C.1 ViDoRe V3)
**Covers:** Held-out ViDoRe V3, 8 public datasets with English queries, exact graded nDCG@10

- ViDoRe V3 was held out entirely during model development; the setup evaluates 8 public datasets with English queries (five English and three French document collections) and reports exact graded nDCG@10.
- Unlike the official 10-dataset leaderboard — which includes two private sets and native French queries — this setup tests cross-lingual English-to-French retrieval on the three French collections.
- Standard errors are estimated via dataset-stratified paired bootstrap over queries (10,000 resamples).
- No test query–page pair appears in training, although 25 of the 19,252 corpus pages occur paired with different questions in French training sets (31 records).
- "At 2B, OpenEmbed-2B (56.9) leads WeMM-Embedding-2B (55.3) by +1.6 points (SE 0.35) and Qwen3-VL-Embedding-2B (56.0) by +0.9 (SE 0.36), driven by cross-lingual retrieval on the three French collections (+2.5, SE 0.60, and +3.8, SE 0.62)."
- "Relative to our stage-1 checkpoint (52.8), stage 2 adds +4.0 points overall (SE 0.30; +3.3 on English and +5.2 on French documents, peaking at +8.2, SE 1.05, on finance (fr), vs. +2.24, SE 0.49, on the 24 MMEB-V2 VisDoc tasks)."
- "Along the 2B recipe ladder (Tab. S15), explicit document negatives add +0.49 (SE 0.27) and decoupled distillation adds +1.52 (SE 0.24) on ViDoRe V3, whereas switching the 14 English document sets to the 9B teacher shifts the 8-dataset mean by −0.60 (SE 0.22; −0.05, SE 0.16, in the final step)."
- "Under identical settings, OpenEmbed-9B, WeMM-Embedding-9B, and Qwen3-VL-Embedding-8B score 59.7, 59.1, and 60.4: OpenEmbed-9B leads WeMM-Embedding-9B by +0.66 points (SE 0.30) and trails Qwen3-VL-Embedding-8B by 0.72 (SE 0.31)."
- "Scaling from 2B to 8B/9B improves 8-dataset means by +2.9, +3.8, and +4.5 points, respectively."
- NVIDIA Nemotron 3.5 Embed evaluated under official Transformers recipe (query:/passage: prefixes, longest edge 1,120 pixels, mean pooling, ℓ2-normalized full-width embeddings): "OpenEmbed-2B and -9B trail Nemotron-1B and -8B by 2.55 (SE 0.37) and 1.86 points (SE 0.34)."
- NVIDIA check: 8-dataset means match NVIDIA public MTEB outputs within 0.09 points (59.40 and 61.49); model-card averages (58.02 and 60.39) additionally include two private sets and non-English queries.
- Commercial APIs compiled from public evaluations without new API calls: Gemini Embedding 2 and Voyage Multimodal 3.5 average English-query nDCG@10 across 8 public datasets from Mixedbread per-query outputs (2,419 queries under provider defaults; native-language queries yield 56.0 and 57.5); Amazon Nova Multimodal Embeddings mean is 51.4 per TwelveLabs.
