[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overall LoCoMo Scores (Table 12)
**In one sentence:** Under short-answer evaluation (0–100), RAW-RAG (minimal) attains the highest overall LoCoMo scores with both GPT-4o-mini and GPT-4.1-mini readers, outperforming full-context and all listed agentic-memory baselines on LLM-judge accuracy.
## Key points
- With GPT-4o-mini, RAW-RAG (minimal, source L) scores J 85.78, F1 52.58, B1 44.50, exceeding the next-best Nemori [30] (source N) at J 74.40, F1 49.50, B1 38.50.
- With GPT-4.1-mini, RAW-RAG (minimal, source L) scores J 90.87, F1 49.57, B1 41.35, exceeding full-context (source N) at J 80.60, F1 53.30, B1 45.00 and Nemori [30] at J 79.40, F1 53.40, B1 45.60 on judge accuracy.
- Full-context baselines are 72.90 (source M, J only) and 72.30 / 46.20 / 37.80 (source N, J/F1/B1) with GPT-4o-mini, and 80.60 / 53.30 / 45.00 (source N) with GPT-4.1-mini.
- Among Mem0-paper (source M) GPT-4o-mini entries, Mem0g [4] scores 68.44, Mem0 [4] scores 66.88, Zep [36] scores 65.99, LangMem scores 58.10, OpenAI scores 52.90, and A-MEM [54] scores 48.38 (J only).
- Among Nemori-paper (source N) GPT-4o-mini entries, Mem0 [4] scores 61.30 / 41.50 / 34.20, Zep [36] scores 58.50 / 37.50 / 30.90, and LangMem scores 51.30 / 35.80 / 29.40.
- Plain RAG is weak in the Nemori-paper (source N) configuration: 30.20 / 20.80 / 16.40 with GPT-4o-mini and 32.90 / 23.50 / 19.20 with GPT-4.1-mini, versus RAG (256/2) at 60.97 (source M, GPT-4o-mini, J only).
- Table conventions: metrics are LLM-judge accuracy (J), token F1, and unigram BLEU (B1); sources M, N, L denote the Mem0 [4] paper, the Nemori [30] paper, and this study; RAG (256/2) uses 256-token chunks and top-2 retrieval; Mem0g [4] is the graph variant; "Minimal" requests only the shortest sufficient answer; dashes indicate unavailable scores; bold marks column maxima per reader, excluding Full-context.
---
## Table 12 — Overall LoCoMo, short-answer setting
**Covers:** Section 18, Table 12 | Overall LoCoMo scores under the short-answer evaluation setting (0–100)

Table caption (verbatim):

> Table 12 | Overall LoCoMo scores under the short-answer evaluation setting (0–100). Metrics are LLM-judge accuracy (J), token F1, and unigram BLEU (B1). Sources M, N, and L denote the Mem0 [4] paper, the Nemori [30] paper, and this study. RAG (256/2) uses 256-token chunks and top-2 retrieval; Mem0g [4] is the graph variant. "Minimal" requests only the shortest sufficient answer. Dashes indicate unavailable scores; bold marks column maxima per reader, excluding Full-context.

| Method | Source | J | F1 | B1 |
|---|---|---|---|---|
| GPT-4o-mini |||||
| Full-context | M | 72.90 | – | – |
| A-MEM [54] | M | 48.38 | – | – |
| LangMem | M | 58.10 | – | – |
| Zep [36] | M | 65.99 | – | – |
| OpenAI | M | 52.90 | – | – |
| Mem0 [4] | M | 66.88 | – | – |
| Mem0g [4] | M | 68.44 | – | – |
| Full-context | N | 72.30 | 46.20 | 37.80 |
| LangMem | N | 51.30 | 35.80 | 29.40 |
| Zep [36] | N | 58.50 | 37.50 | 30.90 |
| Mem0 [4] | N | 61.30 | 41.50 | 34.20 |
| Nemori [30] | N | 74.40 | 49.50 | 38.50 |
| RAG (256/2) | M | 60.97 | – | – |
| RAG | N | 30.20 | 20.80 | 16.40 |
| RAW-RAG (minimal) | L | 85.78 | 52.58 | 44.50 |
| GPT-4.1-mini |||||
| Full-context | N | 80.60 | 53.30 | 45.00 |
| LangMem | N | 73.40 | 47.60 | 40.00 |
| Zep [36] | N | 61.60 | 36.90 | 30.90 |
| Mem0 [4] | N | 66.30 | 43.50 | 36.50 |
| Nemori [30] | N | 79.40 | 53.40 | 45.60 |
| RAG | N | 32.90 | 23.50 | 19.20 |
| RAW-RAG (minimal) | L | 90.87 | 49.57 | 41.35 |
