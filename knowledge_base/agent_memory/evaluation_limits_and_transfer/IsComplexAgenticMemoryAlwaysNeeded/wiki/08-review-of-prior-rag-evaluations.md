> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Review of Prior RAG Evaluations (Appendix E) — Matched Experimental Settings and Complete Results
**In one sentence:** The chunk titles Appendix E (Review of Prior RAG Evaluations, with scope, comparative analysis, and synthesis subsections) but its body contains Appendix A matched-setting evaluations where RAW-RAG is re-measured under prior studies' exact retrieval, reader, and scoring settings against retained published baselines on LoCoMo and LongMemEval-S.
## Key points
- The chunk's table of contents lists Section E (E.1 Review scope, E.2 Comparative analysis, E.3 Synthesis) on pages 46–48, followed by Section F and prompt templates G.1–G.12 on pages 49–61, but the body text provided is Appendix A, not Section E.
- The stated method is to supplement main-table comparisons with RAW-RAG evaluations under settings fully aligned with each prior study, retaining published baseline scores, measuring RAW-RAG in this study, scoring 0–100 unless stated, with "–" meaning unavailable and full-context using no embeddings.
- LoCoMo uses 1,540 questions (category 5 excluded): single-hop 841, multi-hop 282, temporal 321, open-domain 96; RAW-RAG uses 256-token windows, 32-token overlap, 128 dense candidates, and 15 reranked chunks expanded to complete turns.
- Under the text-embedding-3-small LoCoMo setting (Table 10), RAW-RAG overall accuracy is 89.07% with GPT-4o-mini and 93.70% with GPT-4.1-mini, the highest overall in each reader block.
- Under the Qwen3-Embedding-4B plus Qwen3-Reranker-4B LoCoMo setting (Table 11), RAW-RAG overall accuracy is 89.13% with GPT-4o-mini and 94.55% with GPT-4.1-mini, versus EverMemOS at 86.76% and 93.05% respectively.
- The short-answer comparison reports LLM-judge accuracy (J), token F1, and BLEU-1 (B1) on the same generated answers, keeping Mem0's published scores separate from Nemori's version-1 re-evaluations, with RAW-RAG "minimal" rows using the shortest-answer instruction.
- LongMemEval-S matched settings use all 500 questions (two full-set retrieval settings) or the 470 answerable questions (non-abstention setting), with category counts 70/56/30/133/78/133 in S-U./S-A./S-P./M-S./KU./TR. order.
- The chunk ends truncated mid-sentence in Appendix A.2.2, so no Section E review content, synthesis conclusions, or complete LongMemEval-S tables are present in this chunk.
---
## Appendix E table of contents (as printed)
**Covers:** Section E–G contents listing, pp. 46–61

The chunk opens with only the contents entries (verbatim):

> "E Review of Prior RAG Evaluations 46"
> "E.1 Review scope . . . 46"
> "E.2 Comparative analysis . . . 47"
> "E.3 Synthesis . . . 48"
> "F Extended Discussion and Limitations 49"
> "G Prompt Templates 49" with "G.1 Qwen3 reranker" through "G.12 Complete-store task policy" on pp. 49–61.

No body text of Section E, F, or G is present in the chunk.

## A. Experimental settings and complete results — method
**Covers:** Appendix A intro (p. 16 in chunk)

Verbatim method statement:

> "We supplement the main-table comparisons with evaluations of RAW-RAG under settings fully aligned with the corresponding prior studies. Each comparison first specifies its evaluation setting and then presents the corresponding results. Published baseline scores are retained, and RAW-RAG results are measured in this study. All scores use a 0–100 scale unless stated otherwise; "–" means unavailable. Full-context uses no embeddings."

> "The remaining sections report retrieval and memory-management ablations, context-budget controls, diagnostic analyses with uncertainty estimates, and efficiency measurements."

## A.1 LoCoMo results — evaluation and score averaging
**Covers:** Appendix A.1 intro

Verbatim (with line-breaks joined):

> "For RAW-RAG, judge accuracy is the mean of the binary correctness judgments across questions and judge repetitions. LoCoMo excludes category 5 and contains 1,540 questions: single-hop (category 4; 841), multi-hop (category 1; 282), temporal (category 2; 321), and open-domain (category 3; 96). The RAW-RAG configurations use 256-token windows, 32-token overlap, 128 dense candidates, and 15 reranked chunks expanded to complete turns."

Appendix G.3 is cited for judge instructions, response parsing, failure scoring, and retrospective format-failure accounting limits.

## A.1.1 Text-embedding-3-small setting (Table 10)
**Covers:** Appendix A.1.1; Table 10, LoCoMo accuracy (%) under text-embedding-3-small

Setting, verbatim in substance: uses text-embedding-3-small with separate GPT-4o-mini and GPT-4.1-mini reader blocks; RAW-RAG uses Cohere Rerank-v3.5 and follows the corresponding history-access, answer-generation, and scoring setting; each fixed answer receives three GPT-4o-mini judgments; category and overall accuracy are question-weighted means of binary judgments. Published baselines from Dai et al. [5]; SimpleMem [23] evaluated in this study; MemMachine and Memora results per Table 3 note (GPT-4o-mini Memora evaluated here; GPT-4.1-mini Memora uses published policy-retriever result [53]).

Table 10 values (%; Single / Multi / Temporal / Open / Overall; bold marks highest per column within each reader block):

| Reader | Method | Single | Multi | Temporal | Open | Overall |
|---|---|---|---|---|---|---|
| GPT-4o-mini | MemoryOS [16] | 74.55 | 58.87 | 44.24 | 46.88 | 63.64 |
| GPT-4o-mini | Mem0 [4] | 65.52 | 52.84 | 52.02 | 37.50 | 58.64 |
| GPT-4o-mini | A-MEM [54] | 66.83 | 52.13 | 61.99 | 30.21 | 60.84 |
| GPT-4o-mini | RecMem [5] | 79.79 | 72.70 | 57.32 | 58.33 | 72.47 |
| GPT-4o-mini | SimpleMem [23] | 86.01 | 74.94 | 63.76 | 68.40 | 78.25 |
| GPT-4o-mini | MemMachine [49] | 93.94 | 84.04 | 80.69 | 73.96 | 88.12 |
| GPT-4o-mini | Memora [53] | 87.08 | 69.50 | 79.54 | 60.07 | 80.61 |
| GPT-4o-mini | RAW-RAG | 94.57 | 85.93 | 82.04 | 73.61 | 89.07 |
| GPT-4.1-mini | MemoryOS [16] | 77.05 | 66.31 | 47.66 | 55.21 | 67.60 |
| GPT-4.1-mini | Mem0 [4] | 66.23 | 58.16 | 63.86 | 44.79 | 62.92 |
| GPT-4.1-mini | A-MEM [54] | 73.25 | 59.93 | 72.90 | 42.71 | 68.83 |
| GPT-4.1-mini | RecMem [5] | 86.92 | 78.37 | 75.39 | 57.29 | 81.10 |
| GPT-4.1-mini | SimpleMem [23] | 88.15 | 79.55 | 78.82 | 76.04 | 83.87 |
| GPT-4.1-mini | MemMachine [49] | 95.12 | 88.30 | 91.59 | 71.88 | 91.69 |
| GPT-4.1-mini | Memora [53] | 91.80 | 78.70 | 86.60 | 59.40 | 86.30 |
| GPT-4.1-mini | RAW-RAG | 96.79 | 92.32 | 90.86 | 80.21 | 93.70 |

Table caption notes: Single, Multi, Open denote single-hop, multi-hop, open-domain; Overall is question-weighted; adversarial questions excluded.

## A.1.2 Qwen3 retrieval setting (Table 11)
**Covers:** Appendix A.1.2; Table 11, LoCoMo LLM-judge accuracy (%) with Qwen3-Embedding-4B and Qwen3-Reranker-4B

Setting: Qwen3-Embedding-4B and Qwen3-Reranker-4B with GPT-4o-mini and GPT-4.1-mini reader blocks over all 1,540 questions; RAW-RAG follows the EverMemOS evaluation setting [10] including history access, answer generation, grading prompts, and score averaging; judge is GPT-4o-mini-2024-07-18 at temperature zero, called three times per fixed answer; accuracy is the mean of the three question-weighted accuracies; baselines from Hu et al. [10].

Table 11 values (%; Single / Multi / Temporal / Open / Overall):

| Reader | Method | Single | Multi | Temporal | Open | Overall |
|---|---|---|---|---|---|---|
| GPT-4o-mini | MemoryOS [16] | 62.43 | 56.50 | 37.18 | 40.28 | 54.70 |
| GPT-4o-mini | Mem0 [4] | 66.71 | 58.16 | 55.45 | 40.62 | 61.00 |
| GPT-4o-mini | MemU [31] | 72.77 | 62.41 | 33.96 | 46.88 | 61.15 |
| GPT-4o-mini | MemOS [21] | 81.45 | 69.15 | 72.27 | 60.42 | 75.87 |
| GPT-4o-mini | Zep [36] | 88.11 | 71.99 | 74.45 | 66.67 | 81.06 |
| GPT-4o-mini | EverMemOS [10] | 91.08 | 86.17 | 81.93 | 66.67 | 86.76 |
| GPT-4o-mini | RAW-RAG | 95.28 | 86.88 | 79.96 | 72.57 | 89.13 |
| GPT-4.1-mini | MemoryOS [16] | 67.30 | 59.34 | 42.26 | 59.03 | 60.11 |
| GPT-4.1-mini | Mem0 [4] | 68.97 | 61.70 | 58.26 | 50.00 | 64.20 |
| GPT-4.1-mini | MemU [31] | 74.91 | 72.34 | 43.61 | 54.17 | 66.67 |
| GPT-4.1-mini | MemOS [21] | 85.37 | 79.43 | 75.08 | 64.58 | 80.76 |
| GPT-4.1-mini | Zep [36] | 90.84 | 81.91 | 77.26 | 75.00 | 85.22 |
| GPT-4.1-mini | EverMemOS [10] | 96.67 | 91.84 | 89.72 | 76.04 | 93.05 |
| GPT-4.1-mini | RAW-RAG | 96.67 | 94.68 | 92.94 | 80.90 | 94.55 |

Bold marks column maxima within each reader block including ties at displayed precision. Overall is question-weighted; adversarial questions excluded.

Published-overall-scores note (verbatim in substance): "Mem0's published GPT-4o-mini category scores, in Single / Multi / Temporal / Open order, are 67.13 / 51.15 / 55.51 / 72.93. Weighting these by 841 / 282 / 321 / 96 questions gives 62.14, rather than the published overall score of 66.88. Question-level judgments are unavailable, so the tables preserve both the published category scores and the published aggregate without recomputing either."

## A.1.3 Short-answer evaluation
**Covers:** Appendix A.1.3 (no tables included in this chunk)

This comparison aligns RAW-RAG with the short-output evaluation used for the Mem0 and Nemori comparisons, reporting LLM-judge accuracy (J), token F1, and BLEU-1 (B1) on the resulting answers; Mem0 [4] published results are kept separate from Nemori's version-1 re-evaluations [30] since the same named baseline has different reported scores; Table 12 gives overall results and Tables 13–14 category-level metrics (tables not in this chunk); evaluation averages three binary judge decisions per answer. For RAW-RAG, J, F1, and BLEU-1 evaluate the same generated answers with Nemori's lexical definitions: F1 uses sets of lowercased tokens after replacing periods, commas, exclamation marks, and question marks with spaces; BLEU-1 uses lowercased word tokenization, unigram weights, sentence-level scoring with method-1 smoothing, averaged over questions. RAW-RAG "minimal" rows use GPT-4o-mini and GPT-4.1-mini with the same shortest-answer instruction and retrieved evidence obtained with text-embedding-3-small and Cohere Rerank-v3.5; the instruction asks for only the entity, date, number, or list needed, without explanation or background.

## A.2 LongMemEval-S results (truncated)
**Covers:** Appendix A.2–A.2.2 intro (chunk ends mid-sentence)

RAW-RAG is evaluated under matched LongMemEval-S settings with GPT-4.1-mini as reader; the two full-set retrieval settings use all 500 questions, the non-abstention setting uses the 470 answerable questions; overall accuracy is question-weighted. A.2.1 (text-embedding-3-small, all 500 questions including abstention items; category counts 70/56/30/133/78/133 in S-U./S-A./S-P./M-S./KU./TR. order; RAW-RAG with Cohere Rerank-v3.5; three GPT-4o-mini judgments per fixed answer; Table 15 covers MemoryOS, A-MEM, RecMem, Nemori, MemMachine, Memora, RAW-RAG with published results from Dai et al. [5], Nan et al. [30], Xia et al. [53]; full-context omitted as it performs no embedding-based retrieval; EMem and EMem-G belong to the 470-question setting in A.2.3). A.2.2 (Qwen3-Embedding-4B and Qwen3-Reranker-4B over all 500 questions; RAW-RAG follows EverMemOS setting [10]; three GPT-4o-mini judgments per fixed answer) — the chunk cuts off at: "overall accuracy averages" with no continuation, tables, or synthesis present.
