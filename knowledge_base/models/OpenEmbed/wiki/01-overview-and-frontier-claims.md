[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Overview and Frontier Claims
**In one sentence:** OpenEmbed is a 0.8B–9B family of multimodal embedding models built on Qwen3.5 backbones with 122 datasets (51M curated query–target pairs) that matches leading industry models on MMEB-V2 while releasing all post-training data, code, and weights.
## Key points
- OpenEmbed spans 0.8B–9B parameters and is built on Qwen3.5 backbones over 122 datasets (51M curated query–target pairs).
- Training uses a two-stage recipe pairing contrastive learning with decoupled distillation.
- At 9B, OpenEmbed scores 81.1 on 36 MMEB-V2 image tasks (including 97.6 on grounding) and 82.4 on 24 visual-document tasks.
- OpenEmbed-2B exceeds the strongest prior fully open 2B model (VLM2Vec-V2) by 14 points on images and 11 points on visual documents.
- On MMEB-V2 images, OpenEmbed is within 0.8 points of same-size WeMM-Embedding; prior open models VLM2Vec-V2 (2B) and UniME-V2 (7B) trail WeMM-Embedding-2B by 15 and 8 points.
- OpenEmbed-9B surpasses public benchmark results for Google, Amazon, and Voyage APIs on DOCCI and ViDoRe V3.
- Controlled ablations attribute gains to broader task coverage, lightweight vision adaptation, explicit page negatives, and decoupled distillation.
---
## Title, authors, and Figure 1 framing
**Covers:** Title block through Figure 1 caption (arXiv:2612.02432v1 [cs.CV] 1 Dec 2026)

Paper: "OpenEmbed: A Family of Frontier Multimodal Embedding Models with Open Data, Code, and Weights" by Yanqing Liu, Letian Zhang, Huaxiu Yao, Zeyu Zheng, Yuyin Zhou, Cihang Xie (University of California, Santa Cruz; University of North Carolina at Chapel Hill; University of California, Berkeley).

Figure 1 claim (verbatim caption reconstruction):

> "Figure 1. OpenEmbed combines frontier-competitive multimodal embedding performance with fully open post-training. (a) OpenEmbed: fully released (Sec. L); : training and fine-tuning examples available (Tab. S27). (b) On MMEB-V2 images, OpenEmbed is within 0.8 points of the same-size WeMM-Embedding; ∗ reproduced by us (Tab. 1). (c) DOCCI [84], ViDoRe V3 [68] (8 public sets, English queries; Nova: query language unspecified); r reported, p recomputed from public results (Sec. C); others measured by us."

Figure 1a openness contrast (as extracted):
- API only (Gemini, Nova; Voyage, Seed): data ✗, code ✗, weights ✗
- Open weights (WeMM, Qwen; Ovis; NVIDIA Nemotron 3.5): partial, e.g. training/fine-tuning examples available but full post-training not released
- OpenEmbed: fully open — data ✓, code ✓, weights ✓

Figure 1b (MMEB-V2 image score by model size, as extracted; OCR-garbled):
- OpenEmbed-2B: 79.1 (image) / 80.5 (VisDoc in same row)
- OpenEmbed-9B: 81.1 (image) / 82.4 (VisDoc in same row)
- Seed1.6-Embedding (size undisclosed): 78.0 / 82.4
- Reference points visible: 80.5, 79.1, 81.1, 74.9, 64.9; x-axis 0.8B, 2B, 4B, 8–9B; VLM2Vec-V2 (fully open) at low end

Figure 1c (Image and document retrieval: DOCCI T→I R@1, ViDoRe V3 nDCG@10; r = reported, p = recomputed from public results):

| Model | DOCCI T→I R@1 | ViDoRe V3 nDCG@10 |
|---|---|---|
| Gemini Embedding 2 | 93.4 | 55.0 |
| Nova Multimodal Embeddings | 84.0 | 51.4 |
| Voyage Multimodal 3.5 | 83.8 | 56.7 |
| Nemotron 3.5 Embed 8B | 83.1 | 61.6 |
| OpenEmbed-2B | 94.7 | 56.9 |
| OpenEmbed-9B | 96.4 | 59.7 |

## Abstract
**Covers:** Abstract

Verbatim core claims:

> "Industry labs offer leading multimodal embedding models only via proprietary APIs (e.g., Google, Amazon, ByteDance) or open weights (e.g., Alibaba, Tencent, NVIDIA), without releasing their full post-training data, recipes, and code."

> "We present OpenEmbed, a family of 0.8B–9B multimodal embedding models with frontier-competitive performance and fully open post-training."

> "Built on Qwen3.5 backbones over 122 datasets (51M curated query–target pairs), our two-stage recipe pairs contrastive learning with decoupled distillation."

> "Across 2B–9B, OpenEmbed matches or approaches leading industry models on MMEB-V2, scoring 81.1 on its 36 image tasks (including a state-of-the-art 97.6 on grounding) and 82.4 on 24 visual-document tasks at 9B."

> "OpenEmbed-2B exceeds the strongest prior fully open 2B model (VLM2Vec-V2) by 14 points on images and 11 on visual documents."

> "OpenEmbed-9B also surpasses public benchmark results for Google, Amazon, and Voyage APIs on DOCCI and ViDoRe V3."

> "Controlled ablations show that broader task coverage, lightweight vision adaptation, explicit page negatives, and decoupled distillation drive these gains."

> "We release our data, code, and weights to support fully reproducible multimodal embedding research."

## 1. Introduction
**Covers:** Section 1. Introduction

- Multimodal embedding models evolved from CLIP-style dual encoders to encoders built on multimodal large language models (MLLMs).
- These models offer a unified retrieval interface across images, text, composed queries, and visual documents.
- Leading industry models are available only through proprietary APIs or open-weight checkpoints, with closed post-training data, recipes, and code (Fig. 1a).
- Fully open alternatives lag far behind: on MMEB-V2 images, VLM2Vec-V2 (2B) and even the larger UniME-V2 (7B) trail WeMM-Embedding-2B by 15 and 8 points (Tab. 1).
- Stated goal: closing this gap so the community can reproduce frontier models and systematically study how data and training choices shape performance.
