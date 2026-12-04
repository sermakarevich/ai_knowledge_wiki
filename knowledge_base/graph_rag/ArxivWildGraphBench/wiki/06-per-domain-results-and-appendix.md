> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Per-Domain Results and Appendix (Tables 11–17)
**In one sentence:** This chunk reports appendix per-domain Question Answering Summary tables (Tables 11–17: Mathematics, Nature, People, Philosophy, Religion, Society, Technology) with Ave. Acc., Single-fact Acc., Multi-fact Acc., Recall, Precision and F1 for eight methods, plus the Single-fact and Multi-fact question-generation prompts.
## Key points
- In Table 11 (Mathematics), LightRAG (hybrid) and LinearRAG jointly lead Ave. Acc. at 59.09, with 61.90 Single-fact Acc. and 0.00 Multi-fact Acc. for both.
- In Table 11 (Mathematics), only NaiveRAG (100.00) and Fast-GraphRAG (100.00) score above 0.00 on Multi-fact Acc.; BM25, HippoRAG2, Microsoft GraphRAG (local/global), LightRAG (hybrid) and LinearRAG all score 0.00.
- In Table 11 (Mathematics), LightRAG (hybrid) has the highest Recall at 40.91, LinearRAG the highest Precision at 33.63, and Fast-GraphRAG the highest F1 at 24.97.
- The chunk also contains Table 12 (Nature), Table 13 (People), Table 14 (Philosophy), Table 15 (Religion), Table 16 (Society) and Table 17 (Technology), each with the same six metrics across the same eight methods (e.g. Table 14 Philosophy leader LightRAG (hybrid) Ave. Acc. 71.16; Table 16 Society leader HippoRAG2 Ave. Acc. 68.97).
- The Single-fact generation prompt (Figure 6) instructs: write ONE natural-language question whose gold answer is exactly the given STATEMENT, with multiple constraints such that removing any constraint makes it under-specified or wrong, answerable solely from the statement and sentence, without copying any span of 4+ consecutive words and avoiding generic “What is X? / Who is Y? / When did X happen?” patterns, returning JSON ONLY as `{"question": "..."}`.
- The Multi-fact generation prompt (Figure 7) uses the same constraints and output format for questions requiring several citations together, with inputs ARTICLE TITLE, SECTION PATH, WIKI SENTENCE, CLEAN FACTUAL STATEMENT and REFERENCE URLS.
---
## Table 11: Mathematics Question Answering Summary
**Covers:** Table 11: Mathematics Question Answering Summary

| Method | Ave. Acc. | Single-fact Acc. | Multi-fact Acc. | Recall | Precision | F1 |
|---|---|---|---|---|---|---|
| NaiveRAG | 45.46 | 42.86 | 100.00 | 31.82 | 27.08 | 20.60 |
| BM25 | 54.54 | 57.14 | 0.00 | 22.73 | 31.36 | 16.06 |
| Fast-GraphRAG | 50.00 | 47.62 | 100.00 | 36.36 | 29.13 | 24.97 |
| HippoRAG2 | 54.54 | 57.14 | 0.00 | 27.27 | 32.63 | 20.22 |
| Microsoft GraphRAG (local) | 45.46 | 47.62 | 0.00 | 31.82 | 23.46 | 18.23 |
| Microsoft GraphRAG (global) | 54.54 | 57.14 | 0.00 | 39.39 | 15.48 | 19.20 |
| LightRAG (hybrid) | 59.09 | 61.90 | 0.00 | 40.91 | 20.31 | 22.32 |
| LinearRAG | 59.09 | 61.90 | 0.00 | 31.82 | 33.63 | 22.11 |

## Table 12: Nature Question Answering Summary
**Covers:** Table 12: Nature Question Answering Summary

| Method | Ave. Acc. | Single-fact Acc. | Multi-fact Acc. | Recall | Precision | F1 |
|---|---|---|---|---|---|---|
| NaiveRAG | 50.00 | 50.00 | 0.00 | 13.33 | 23.86 | 6.50 |
| BM25 | 38.89 | 38.89 | 0.00 | 8.33 | 11.87 | 5.06 |
| Fast-GraphRAG | 11.11 | 11.11 | 0.00 | 0.00 | 17.36 | 0.00 |
| HippoRAG2 | 44.44 | 44.44 | 0.00 | 10.00 | 3.61 | 2.50 |
| Microsoft GraphRAG (local) | 0.00 | 0.00 | 0.00 | 0.00 | 9.55 | 0.00 |
| Microsoft GraphRAG (global) | 5.56 | 5.56 | 0.00 | 0.00 | 7.61 | 0.00 |
| LightRAG (hybrid) | 27.78 | 27.78 | 0.00 | 8.33 | 11.56 | 2.22 |
| LinearRAG | 22.22 | 22.22 | 0.00 | 0.00 | 44.01 | 0.00 |

## Table 13: People Question Answering Summary
**Covers:** Table 13: People Question Answering Summary

| Method | Ave. Acc. | Single-fact Acc. | Multi-fact Acc. | Recall | Precision | F1 |
|---|---|---|---|---|---|---|
| NaiveRAG | 62.38 | 76.62 | 28.12 | 10.48 | 15.29 | 8.03 |
| BM25 | 42.20 | 51.95 | 18.75 | 3.63 | 21.43 | 2.82 |
| Fast-GraphRAG | 29.36 | 33.77 | 18.75 | 1.48 | 22.83 | 1.62 |
| HippoRAG2 | 62.39 | 72.73 | 37.50 | 7.63 | 15.69 | 6.14 |
| Microsoft GraphRAG (local) | 33.95 | 38.96 | 21.88 | 4.59 | 9.17 | 2.98 |
| Microsoft GraphRAG (global) | 55.05 | 62.34 | 37.50 | 5.52 | 14.13 | 5.41 |
| LightRAG (hybrid) | 58.71 | 67.53 | 37.50 | 5.56 | 15.69 | 4.73 |
| LinearRAG | 43.12 | 51.95 | 21.88 | 1.52 | 22.51 | 1.69 |

## Table 14: Philosophy Question Answering Summary
**Covers:** Table 14: Philosophy Question Answering Summary

| Method | Ave. Acc. | Single-fact Acc. | Multi-fact Acc. | Recall | Precision | F1 |
|---|---|---|---|---|---|---|
| NaiveRAG | 46.15 | 50.00 | 16.67 | 7.41 | 8.69 | 2.44 |
| BM25 | 26.92 | 28.26 | 16.67 | 1.39 | 6.17 | 0.79 |
| Fast-GraphRAG | 50.00 | 47.83 | 66.67 | 2.96 | 12.71 | 1.01 |
| HippoRAG2 | 67.31 | 69.57 | 50.00 | 8.52 | 13.98 | 3.58 |
| Microsoft GraphRAG (local) | 46.16 | 43.48 | 66.67 | 5.74 | 4.44 | 1.73 |
| Microsoft GraphRAG (global) | 65.38 | 63.04 | 83.33 | 7.13 | 8.35 | 2.28 |
| LightRAG (hybrid) | 71.16 | 69.57 | 83.33 | 8.52 | 8.73 | 4.80 |
| LinearRAG | 50.00 | 50.00 | 50.00 | 1.85 | 17.79 | 2.56 |

## Table 15: Religion Question Answering Summary
**Covers:** Table 15: Religion Question Answering Summary

| Method | Ave. Acc. | Single-fact Acc. | Multi-fact Acc. | Recall | Precision | F1 |
|---|---|---|---|---|---|---|
| NaiveRAG | 61.84 | 59.72 | 100.00 | 12.33 | 15.56 | 6.83 |
| BM25 | 39.47 | 38.89 | 50.00 | 6.14 | 17.66 | 3.33 |
| Fast-GraphRAG | 34.21 | 30.56 | 100.00 | 3.81 | 20.06 | 2.50 |
| HippoRAG2 | 67.11 | 68.06 | 50.00 | 8.87 | 19.88 | 5.94 |
| Microsoft GraphRAG (local) | 27.63 | 27.78 | 25.00 | 3.45 | 10.12 | 1.74 |
| Microsoft GraphRAG (global) | 50.00 | 47.22 | 100.00 | 8.73 | 13.37 | 2.65 |
| LightRAG (hybrid) | 60.52 | 58.33 | 100.00 | 9.48 | 19.95 | 5.47 |
| LinearRAG | 46.05 | 44.44 | 75.00 | 0.48 | 29.37 | 0.69 |

## Table 16: Society Question Answering Summary
**Covers:** Table 16: Society Question Answering Summary

| Method | Ave. Acc. | Single-fact Acc. | Multi-fact Acc. | Recall | Precision | F1 |
|---|---|---|---|---|---|---|
| NaiveRAG | 62.07 | 74.24 | 23.81 | 17.31 | 19.22 | 12.89 |
| BM25 | 28.73 | 33.33 | 14.29 | 8.64 | 18.00 | 5.58 |
| Fast-GraphRAG | 54.02 | 59.09 | 38.10 | 12.41 | 24.93 | 9.55 |
| HippoRAG2 | 68.97 | 78.79 | 38.10 | 13.64 | 13.45 | 8.92 |
| Microsoft GraphRAG (local) | 50.57 | 56.06 | 33.33 | 17.38 | 10.12 | 7.70 |
| Microsoft GraphRAG (global) | 65.52 | 71.21 | 47.62 | 14.78 | 12.39 | 8.02 |
| LightRAG (hybrid) | 66.67 | 75.76 | 38.10 | 13.70 | 14.49 | 9.91 |
| LinearRAG | 50.57 | 56.06 | 33.33 | 8.77 | 28.99 | 10.14 |

## Table 17: Technology Question Answering Summary
**Covers:** Table 17: Technology Question Answering Summary

| Method | Ave. Acc. | Single-fact Acc. | Multi-fact Acc. | Recall | Precision | F1 |
|---|---|---|---|---|---|---|
| NaiveRAG | 57.30 | 64.29 | 45.45 | 10.87 | 24.03 | 11.91 |
| BM25 | 40.45 | 44.64 | 33.33 | 6.11 | 22.38 | 5.45 |
| Fast-GraphRAG | 17.98 | 17.86 | 18.18 | 2.22 | 33.77 | 2.94 |
| HippoRAG2 | 59.55 | 66.07 | 48.48 | 6.91 | 18.85 | 4.92 |
| Microsoft GraphRAG (local) | 43.82 | 39.29 | 51.52 | 7.57 | 23.76 | 7.56 |
| Microsoft GraphRAG (global) | 47.19 | 44.64 | 51.52 | 8.40 | 19.96 | 7.10 |
| LightRAG (hybrid) | 43.82 | 46.43 | 39.39 | 9.55 | 21.26 | 8.68 |
| LinearRAG | 47.19 | 48.21 | 45.45 | 2.22 | 36.39 | 3.00 |

## Prompts for Data Construction
**Covers:** Appendix C, Prompts for Data Construction; Figure 6 (Single-fact) and Figure 7 (Multi-fact)

Verbatim task framing (both prompts):

> "You are constructing a question for a SINGLE-FACT (supported by one citation) citation-based QA dataset."
> "You are constructing a question for a MULTI-FACT (requires several citations together) citation-based QA dataset."

Verbatim shared requirements:

> "Write ONE natural-language QUESTION in English or Chinese (depending on the style of the article), such that: – The gold answer should be exactly the given STATEMENT (possibly with tiny paraphrasing). – The question should contain multiple constraints (e.g. entity + time, quantity + condition, entity + location). – If any of these constraints was removed, the question would become under-specified or wrong. – The question must be answerable solely from the given statement and sentence."
> "The question should feel natural and non-trivial: – Do NOT copy any span of 4 or more consecutive words from the sentence or the statement. – Avoid generic patterns like “What is X?”, “Who is Y?”, “When did X happen?”."
> "Return JSON ONLY: {\"question\": \"...\"}"

Inputs listed in both prompts: `ARTICLE TITLE: {{WIKI_TITLE}}`, `SECTION PATH: {{SECTION_PATH}}`, `WIKI SENTENCE (with inline citations): {{SENTENCE}}`, `CLEAN FACTUAL STATEMENT (this will be used as the reference answer): {{STATEMENT}}`, `REFERENCE URLS (for context, do NOT quote them explicitly): {{REF_URLS_LIST}}`.

**Covers:** Tables 11–17 plus Appendix C Figures 6–7 as contained in chunk 06-table-11-mathematics-question-answering-summary.md
