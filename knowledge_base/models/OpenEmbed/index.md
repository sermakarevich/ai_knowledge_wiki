---
type: index
title: "OpenEmbed: A Family of Frontier Multimodal Embedding Models with Open Data, Code, and Weights"
description: "Index for the OpenEmbed study folder: summary, beginner, intermediate, expert, X post draft, and 22 wiki pages covering data, training, evaluation, and appendices."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T06:44:53Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2612.02432
  - id: local-copy
    resource: source/source.md
tags: [multimodal-embeddings, visual-document-retrieval, contrastive-learning, open-weights]
---

# OpenEmbed: A Family of Frontier Multimodal Embedding Models with Open Data, Code, and Weights

This folder studies "OpenEmbed" (arXiv:2612.02432), a 0.8B–9B family of multimodal embedding models that matches industry models on MMEB-V2 while releasing all post-training data, code, and weights. Start with the summary for the two-minute picture, build up through beginner and intermediate, then read the expert analysis before going deep in the wiki pages.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, main ideas, and results.
2. Read [beginner](beginner.md) (~5 min) for a plain-language guide to what OpenEmbed does and why it matters.
3. Read [intermediate](intermediate.md) (~10 min) for the problem, ideas, pipeline, evidence, and how to apply it.
4. Read [expert](expert.md) (~10 min) for claims versus evidence, novelty, weaknesses, applicability, and verdict.
5. Go deep in the wiki pages below for per-section details, results tables, ablations, and appendices.

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Beginner](beginner.md) — plain-language explanation of the models, training steps, and uses.
- [Intermediate](intermediate.md) — problem background, main ideas, how it works, evidence, application guide.
- [Expert](expert.md) — claims versus evidence, genuinely new versus repackaged, weaknesses, applicability, verdict.
- [X post](x_post.md) — draft post for X about this source, with short and long versions.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview-and-frontier-claims.md) | Overview and frontier claims, 0.8B–9B family, MMEB-V2 scores, full open release |
| [02](wiki/02-unified-query-target-format.md) | Unified query–target format with explicit negatives, task instructions, provenance |
| [03](wiki/03-training-data-coverage-and-sampling.md) | Curated 109-dataset mixture, same-source OOD coverage, web pool, sampling weights |
| [04](wiki/04-eight-retrieval-formats.md) | Eight retrieval formats served by a single encoder, Figure 5 examples |
| [05](wiki/05-evaluation-protocol.md) | Evaluation protocol, held-out ViDoRe V3 and MIEB, paired errors and noise rule |
| [06](wiki/06-vision-tower-adaptation.md) | Vision-tower adaptation: LoRA versus frozen versus full fine-tuning, scaling |
| [07](wiki/07-api-and-industry-comparison.md) | API and industry comparison claim on DOCCI and ViDoRe V3, chunk scope note |
| [08](wiki/08-references-part-1.md) | References [18]–[40]: open VLMs, embedding models, datasets, LoRA and distillation |
| [09](wiki/09-references-part-2.md) | References [41]–[62]: vision, language, and multimodal-embedding sources |
| [10](wiki/10-references-part-3.md) | References [63]–[84]: retrieval, benchmarks, datasets, online result sources |
| [11](wiki/11-references-part-4.md) | References [85]–[107]: distillation, embedding models, DOCCI, contamination sources |
| [12](wiki/12-supplementary-edits-and-details.md) | References [108]–[131] and Appendix A evaluation protocol and scoring checks |
| [13](wiki/13-appendix-b-mmeb-v2-full-results.md) | Appendix B complete MMEB-V2 results grouped by training-data coverage |
| [14](wiki/14-per-task-model-comparison.md) | Per-task model comparison, VisDoc means, embedding-width and ViDoRe V3 checks |
| [15](wiki/15-vidore-v3-graded-results.md) | ViDoRe V3 graded results, Table S5 English-query means across 8 datasets |
| [16](wiki/16-vidore-v2-and-docci-results.md) | ViDoRe V2 and DOCCI test results at 2B and 9B versus measured baselines |
| [17](wiki/17-ablation-settings-by-task-group.md) | Ablation settings by task group, CLS/VQA/RET/GRD breakdowns, distillation gains |
| [18](wiki/18-ablation-delta-plots.md) | Ablation delta plots, stage-2 distillation effects, teacher choice, document ladder |
| [19](wiki/19-appendix-g-negative-results.md) | Appendix G negative results and vision-tower swap, discarded stage-2 tweaks |
| [20](wiki/20-system-throughput.md) | System throughput: TPU step latency and vision self-attention optimizations |
| [21](wiki/21-dataset-license-manifest.md) | Dataset license manifest with signal, record, pair, and license codes |
| [22](wiki/22-train-test-decontamination.md) | Train-test decontamination, flagged and exact matches, release contents |

## Original Source

- arXiv: [https://arxiv.org/abs/2612.02432](https://arxiv.org/abs/2612.02432)
- Local copy: [source/source.md](source/source.md)
