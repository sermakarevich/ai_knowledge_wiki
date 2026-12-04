[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Supplementary Edits and Details (References 108–131 and Appendix A)

**In one sentence:** This chunk contains bibliography entries [108]–[131] plus the start of the Appendix covering the MMEB-V2 evaluation protocol, image-budget check, and graded-relevance check.

## Key points
- The chunk lists references [108]–[131], covering image-editing datasets (e.g. GPT-Image-Edit-1.5M, OmniEdit, MagicBrush, UltraEdit, UniCEdit-10M, ImgEdit, AnyEdit), retrieval work (UniIR, MegaPairs, VisRAG, MIEB, Fashion-IQ), and embedding baselines (Voyage-multimodal-3.5, WEMM-Embedding, Qwen3-VL-Embedding references).
- The Appendix overview states Sections A–C detail evaluation protocol, complete MMEB-V2 results, and additional benchmarks, while Sections D–H present training ablations and Sections I–L document configs, dataset composition, overlap checks, and release details.
- Evaluation keeps the Qwen3-VL-Embedding native prompt path but modifies the shared OpenEmbed/WeMM-Embedding input path in four ways: instruction placement, omitted generation prompt, resized pixel bounds, and reset rotary offsets.
- Under the adjusted protocol WeMM-Embedding-2B/-4B/-9B score 79.70, 80.83, and 81.80 (vs. reported 79.63, 80.84, 81.87), and Qwen3-VL-Embedding-2B/-8B score 74.98 and 80.13 on the native path (vs. reported 75.0 and 80.1).
- Ovis-VL-Embedding-2B evaluated under its documented format and pixel bounds scores 78.45 versus its reported 80.62, trailing or matching self-reported values on 35 of 36 tasks.
- Capping evaluation images at training budgets (1,024 tokens for natural images/charts, 1,280 for document pages) changes overall MMEB-V2 scores by < 0.1 points (−0.06 on OpenEmbed-2B, −0.09 on WeMM-Embedding-2B).
- Recomputing exact graded nDCG@5 from cached rankings shifts the 24 visual-document task mean by at most +0.035 points without altering model rankings; MMEB-V2 tables retain codebase scores while standalone ViDoRe V2/V3 use exact graded nDCG@10.

---

## References [108]–[131]

**Covers:** bibliography entries [108]–[131], pages 14–15

| Ref | Entry (as in chunk) | Cited pages noted |
|---|---|---|
| [108] | Voyage AI. voyage-multimodal-3.5: a new multimodal retrieval frontier with video support, 2026 | 6, 23, 37 |
| [109] | Wang et al. Gpt-image-edit-1.5m: A million-scale, gpt-generated image dataset. arXiv:2507.21033, 2025 | 32 |
| [110] | Wasserman et al. Paint by inpaint: Learning to add image objects by removing them first. CVPR 2025, pp. 18313–18324 | 32 |
| [111] | Wei et al. Uniir: Training and benchmarking universal multimodal information retrievers. ECCV, pp. 387–404, 2024 | 32 |
| [112] | Wei et al. Omniedit: Building image editing generalist models through specialist supervision. ICLR, pp. 259–271, 2025 | 32 |
| [113] | Williams et al. A broad-coverage challenge corpus for sentence understanding through inference (MNLI). NAACL 2018, pp. 1112–1122 | 32 |
| [114] | Wu et al. Fashion iq: retrieving images by natural language feedback. CVPR 2021, pp. 11302–11312 | 32 |
| [115] | Xiao et al. Mieb: Massive image embedding benchmark. ICCV 2025, pp. 22187–22198 | 7, 21 |
| [116] | Yang et al. Gated delta networks: Improving mamba2 with delta rule. ICLR, pp. 29687–29707, 2025 | 3 |
| [117] | Yang et al. Hotpotqa. EMNLP 2018, pp. 2369–2380 | 32 |
| [118] | Ye et al. Unicedit-10m (unified verification, scale-quality barrier) | 32 |
| [119] | Ye et al. Imgedit: A unified image editing dataset and benchmark. NeurIPS 38, 2026 | 32 |
| [120] | Yu et al. Modeling context in referring expressions. ECCV, pp. 69–85, 2016 | 32 |
| [121] | Yu et al. Anyedit. CVPR 2025, pp. 26125–26135 | 32 |
| [122] | Yu et al. Visrag: Vision-based retrieval-augmented generation on multi-modality documents. ICLR, pp. 21074–21098, 2025 | 3, 26, 32 |
| [123] | Zhai et al. Sigmoid loss for language image pre-training. ICCV 2023, pp. 11941–11952 | 8 |
| [124] | Zhang et al. Magicbrush. NeurIPS 36:31428–31449, 2023 | 32 |
| [125] | Zhang et al. Bridging modalities (MLLM universal multimodal retrieval). CVPR 2025, pp. 9274–9285 | 1, 8, 17 |
| [126] | Zhao et al. Decoupled knowledge distillation. CVPR 2022, pp. 11943–11952 | 5, 8, 28 |
| [127] | Zhao et al. Ultraedit. NeurIPS 37:3058–3093, 2024 | 32 |
| [128] | Zhou et al. Places: A 10 million image database for scene recognition. TPAMI 40(6):1452–1464, 2017 | 32 |
| [129] | Zhou et al. Megapairs. ACL (Vol. 1: Long Papers), pp. 19076–19095, 2025 | 8 |
| [130] | Zhou et al. Wemm-embedding technical report. arXiv:2608.24053, 2026 | 1, 4, 5, 6, 8, 17, 21, 23 |
| [131] | Zhu et al. Visual7w. CVPR, pp. 4995–5004, 2016 | 32 |

Note: the chunk title fragment "13 21, 26 reasoning-enriched edits. In" is a garbled reference-list line, not a substantive claim; no reasoning-edit content is present in this chunk body.

## Appendix overview and evaluation protocol

**Covers:** Appendix overview + Section A (Evaluation protocol, image budget, graded relevance)

> "Overview. Sections A to C detail our evaluation protocol, complete MMEB-V2 results, and additional benchmarks. Sections D to H present training ablations, further analyses, and qualitative retrieval examples. Sections I to L document final training configurations, dataset composition, train–test overlap checks, and release details. Figures and tables here are prefixed with "S"; unprefixed numbers refer to the main paper."

Four input-path modifications to match the shared OpenEmbed/WeMM-Embedding training format:

1. Placing the task instruction in the user turn after the image (without a trailing period) rather than in a system turn.
2. Omitting the generation prompt so the pooled end token immediately follows the input.
3. Resizing images within WeMM-Embedding's pixel bounds (65,536 to 8,388,608 pixels, up to 8,192 visual tokens) rather than 4,096 to 1,843,200.
4. Resetting cached rotary position offsets before each forward pass so text-only batches do not inherit offsets from preceding image batches.
5. Also retains candidate-side instructions for text-to-image retrieval and grounding matching, which the unpatched codebase drops.

Verification numbers (verbatim):

> "With these adjustments, evaluation inputs match the training format token for token: WeMM-Embedding-2B, -4B, and -9B score 79.70, 80.83, and 81.80 (vs. reported 79.63, 80.84, and 81.87), while Qwen3-VL-Embedding-2B and -8B score 74.98 and 80.13 on the native path (vs. reported 75.0 and 80.1)."

> "Evaluated under its documented format and pixel bounds, Ovis-VL-Embedding-2B scores 78.45 versus its reported 80.62, trailing or matching self-reported values on 35 of 36 tasks and indicating protocol differences."

> "Embeddings are ℓ2-normalized full-width vectors ranked by cosine similarity."

Image budget check:

> "Step (iii) allows up to 8,192 visual tokens per image at evaluation, whereas our models are trained with budgets of 1,024 tokens for natural images and charts and 1,280 for document pages. Capping evaluation images at these training budgets changes overall MMEB-V2 scores by < 0.1 points (−0.06 on a preliminary OpenEmbed-2B run and −0.09 on WeMM-Embedding-2B), shifting their relative gap by only 0.03 points."

Graded relevance check:

> "Iterating over relevant pages as an unordered set while reading grades in qrel order can permute grades on multi-grade queries in three of the 24 visual-document tasks. Recomputing exact graded nDCG@5 from cached rankings shifts the 24-task mean by at most +0.035 points across OpenEmbed-2B, WeMM-Embedding-2B, and Qwen3-VL-Embedding-2B without altering model rankings. For direct comparability, our MMEB-V2 tables retain codebase scores, whereas standalone ViDoRe V2 and V3 evaluations use exact graded nDCG@10 (Sec. C)."

**Covers:** chunk file chunks/12-13-21-26-reasoning-enriched-edits-in.md (refs [108]–[131] + Appendix overview + Sec. A)
