> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evaluation Protocol (Held-out ViDoRe V3 and MIEB)
**In one sentence:** OpenEmbed holds out ViDoRe V3 and MIEB entirely to test out-of-benchmark generalization, judges results with paired errors and a ~0.3-point noise threshold, and on those held-out sets reports 56.9 / 59.7 (2B / 9B) on ViDoRe V3 and 63.7 (2B) mean over 18 MIEB tasks.
## Key points
- ViDoRe V3 and MIEB are held out entirely to evaluate out-of-benchmark generalization.
- Paired standard errors are computed across tasks on MMEB-V2 and via paired bootstrap resampling over queries on ViDoRe V3 and MIEB.
- Differences below roughly 0.3 points are treated as within noise.
- On eight public ViDoRe V3 datasets, OpenEmbed-2B scores 56.9 and OpenEmbed-9B scores 59.7, outperforming WeMM-Embedding at both sizes and Qwen3-VL-Embedding at 2B (vs. 60.4 for Qwen3-VL-Embedding-8B).
- OpenEmbed-9B also surpasses Gemini Embedding 2 (55.0), Voyage Multimodal 3.5 (56.7, recomputed from public per-query outputs), Amazon Nova's reported 51.4, and exceeds Nemotron 3.5 Embed 8B by 13.3 points on DOCCI text-to-image retrieval while trailing it by 1.9 on ViDoRe V3.
- OpenEmbed-2B's lead over Qwen3-VL-Embedding-2B comes from cross-lingual retrieval on three French collections (+3.8 points), and leads over both 2B baselines persist after excluding shared corpus pages.
- Across 18 MIEB tasks in three categories not covered by MMEB-V2, OpenEmbed-2B averages 63.7 vs. 64.7 (WeMM-Embedding-2B) and 64.4 (Qwen3-VL-Embedding-2B), leading on vision-centric QA but trailing on compositionality (notably ARO word order and attribute binding).
- Below 1B parameters, OpenEmbed-0.8B averages 60.1 on MIEB and 54.2 on ViDoRe V3, outperforming the smaller 0.44B EmbeddingGemma 2 (56.4 and 47.0).
---
## Evaluation setup and noise threshold
**Covers:** Sec. 4.1 setup / chunk lines 3–8

The chunk states the protocol verbatim:

> "held out ViDoRe V3 and MIEB entirely to evaluate out-of-benchmark generalization. Paired standard errors are computed across tasks on MMEB-V2 and via paired bootstrap resampling over queries on ViDoRe V3 and MIEB; we treat differences below roughly 0.3 points as within noise."

So: held-out = no training on ViDoRe V3 or MIEB; error bars = paired SEs across tasks (MMEB-V2) or paired bootstrap over queries (ViDoRe V3, MIEB); significance rule of thumb = ~0.3 points.

## Beyond the development benchmark — ViDoRe V3
**Covers:** Sec. 4.4, ViDoRe V3 paragraph (Fig. 6b, Tab. S5)

Across the eight public ViDoRe V3 datasets [68]:

- OpenEmbed-2B: 56.9
- OpenEmbed-9B: 59.7
- Outperforms WeMM-Embedding at both sizes and Qwen3-VL-Embedding at 2B (vs. 60.4 for Qwen3-VL-Embedding-8B; Fig. 6b).
- OpenEmbed-9B also surpasses Gemini Embedding 2 (55.0) and Voyage Multimodal 3.5 (56.7), recomputed from public per-query outputs, as well as Amazon Nova's reported 51.4 (Tab. S5).
- At comparable scale, OpenEmbed-9B exceeds NVIDIA's document-focused Nemotron 3.5 Embed 8B [82] by 13.3 points on DOCCI text-to-image retrieval while trailing it by 1.9 on ViDoRe V3 (measured by us; Fig. 6b).
- OpenEmbed-2B's lead over Qwen3-VL-Embedding-2B stems from cross-lingual retrieval on the three French collections (+3.8 points), and its leads over both 2B baselines persist after excluding shared corpus pages (Tabs. S5 and S26).

## Beyond the development benchmark — MIEB
**Covers:** Sec. 4.4, MIEB paragraph (Tab. 2, Sec. C.2 / C.3)

Across 18 MIEB [115] tasks spanning three categories not covered by MMEB-V2:

- OpenEmbed-2B averages 63.7, vs. 64.7 for WeMM-Embedding-2B and 64.4 for Qwen3-VL-Embedding-2B (Tab. 2 and Sec. C.2).
- It leads both models on vision-centric QA while trailing on compositionality, notably ARO word order and attribute binding.
- Below 1B parameters, OpenEmbed-0.8B averages 60.1 on MIEB and 54.2 on ViDoRe V3, outperforming the smaller 0.44B EmbeddingGemma 2 (56.4 and 47.0; Sec. C.3).

Table 2 as given in the chunk (MIEB across 18 tasks; Comp. = compositionality (7); Vis. QA = vision-centric QA (6); Vis. STS = visual semantic similarity of rendered sentences (5); scores = main metric × 100, unweighted mean; bold = best per size group):

| Model | Comp. (7) | Vis. QA (6) | Vis. STS (5) | Mean (18) |
|---|---|---:|---:|---:|
| EmbeddingGemma 2 (0.4B) | 45.83 | 49.83 | 78.94 | 56.36 |
| OpenEmbed-0.8B | 40.75 | 67.75 | 78.00 | 60.10 |
| WeMM-Embedding-2B | 46.13 | 72.35 | 81.36 | 64.66 |
| Qwen3-VL-Embedding-2B | 47.40 | 71.69 | 79.30 | 64.36 |
| OpenEmbed-2B | 43.36 | 74.12 | 79.75 | 63.72 |
