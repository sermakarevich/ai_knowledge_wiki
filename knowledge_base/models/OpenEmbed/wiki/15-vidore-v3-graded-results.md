[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# ViDoRe V3 Graded Results (Table S5)
**In one sentence:** Table S5 reports graded nDCG@10 on 8 ViDoRe V3 public datasets with English queries, where OpenEmbed-2B reaches 56.9 mean, OpenEmbed-9B reaches 59.7 mean, and Nemotron 8B leads at 61.6 mean.
## Key points
- Table S5 reports graded nDCG@10 across 8 public ViDoRe V3 datasets with English queries and 2,419 total queries.
- Compared models include 1B–2B open-weight models, 8B–9B open-weight models, the OpenEmbed 2B stage-1 checkpoint, and commercial APIs.
- OpenEmbed-2B (2.21B) scores 56.9 mean of 8, up from 52.8 for OpenEmbed-2B (stage 1), with 61.0 on English documents (5) and 49.9 on French documents (3).
- OpenEmbed-9B (8.39B) scores 59.7 mean of 8, with 63.9 on English documents and 52.7 on French documents.
- Nemotron 8B (8.38B) has the highest mean of 8 at 61.6, including 66.3 on English documents and 53.8 on French documents.
- Commercial APIs score lower on the 8-dataset mean: Gemini Emb. 2p at 55.0 and Voyage MM 3.5p at 56.7.
- English-query scores marked p were recomputed from Mixedbread's per-query outputs [77], and Amazon Nova Multimodal Embeddings reports an 8-dataset mean of 51.4 [105] with per-dataset breakdown unavailable.
---
## Table S5 setup
Table S5 consolidates graded nDCG@10 across the 8 public datasets (English queries) for open-weight models (1B–9B, exact parameter counts in parentheses where applicable), the 2B stage-1 checkpoint, and commercial APIs.

**Covers:** Table S5 ViDoRe V3 graded nDCG results
## Table S5 values (exact)
| Dataset | Queries | OpenEmbed-2B (stage 1) | OpenEmbed-2B (2.21B) | WeMM 2B | Qwen3-VL 2B | Nemotron 1B (1.55B) | OpenEmbed-9B (8.39B) | WeMM 9B | Qwen3-VL 8B | Nemotron 8B (8.38B) | Gemini Emb. 2p | Voyage MM 3.5p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HR | 318 | 56.1 | 58.5 | 59.2 | 59.1 | 62.8 | 62.4 | 64.2 | 62.7 | 64.9 | 56.8 | 58.2 |
| finance (en) | 309 | 56.6 | 60.6 | 56.2 | 63.2 | 63.9 | 64.2 | 60.5 | 66.8 | 66.1 | 59.2 | 61.2 |
| industrial | 283 | 44.2 | 47.0 | 48.0 | 47.9 | 51.7 | 49.4 | 50.6 | 52.2 | 54.4 | 48.5 | 47.3 |
| pharmaceuticals | 364 | 61.7 | 65.0 | 62.4 | 64.5 | 65.9 | 67.3 | 67.0 | 67.9 | 68.5 | 63.4 | 64.4 |
| computer science | 215 | 70.1 | 73.9 | 73.9 | 74.6 | 76.4 | 76.3 | 75.5 | 77.0 | 77.4 | 73.9 | 73.7 |
| energy (fr) | 308 | 58.1 | 62.6 | 59.3 | 56.9 | 64.9 | 64.5 | 62.3 | 63.9 | 66.1 | 54.4 | 61.8 |
| physics (fr) | 302 | 44.9 | 47.9 | 47.3 | 46.9 | 47.5 | 50.4 | 49.2 | 49.5 | 50.1 | 45.2 | 46.6 |
| finance (fr) | 320 | 31.1 | 39.3 | 35.8 | 34.7 | 42.1 | 43.3 | 43.2 | 43.6 | 45.0 | 38.6 | 40.5 |
| mean of 8 | 2,419 | 52.8 | 56.9 | 55.3 | 56.0 | 59.4 | 59.7 | 59.1 | 60.4 | 61.6 | 55.0 | 56.7 |
| English documents (5) | 1,489 | 57.7 | 61.0 | 60.0 | 61.8 | 64.1 | 63.9 | 63.5 | 65.3 | 66.3 | 60.4 | 61.0 |
| French documents (3) | 930 | 44.7 | 49.9 | 47.5 | 46.1 | 51.5 | 52.7 | 51.6 | 52.3 | 53.8 | 46.1 | 49.6 |

**Covers:** Table S5 ViDoRe V3 graded nDCG results
## Table notes (verbatim)
- "p English-query scores recomputed from Mixedbread's per-query outputs [77]"
- "Amazon Nova Multimodal Embeddings reports an 8-dataset mean of 51.4 [105] (per-dataset breakdown unavailable)."

**Covers:** Table S5 ViDoRe V3 graded nDCG results
