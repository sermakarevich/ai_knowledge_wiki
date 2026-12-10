> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Table 16 | LongMemEval-S LLM-judge accuracy

**In one sentence:** On all 500 LongMemEval-S questions with GPT-4.1-mini, Qwen3-Embedding-4B and Qwen3-Reranker-4B, RAW-RAG reaches 89.93% overall, leading every category and beating EverMemOS (83.00%) and MemOS (77.80%).

## Key points
- RAW-RAG achieves 89.93% question-weighted overall accuracy on all 500 LongMemEval-S questions, the column maximum.
- RAW-RAG scores 100.00% on single-session user (S-U.), 96.43% on single-session assistant (S-A.), and 95.56% on single-session preference (S-P.) questions.
- RAW-RAG scores 79.20% on multi-session (M-S.), 92.31% on knowledge update (KU.), and 89.97% on temporal reasoning (TR.) questions.
- EverMemOS is second overall at 83.00%, with 97.14% S-U., 85.71% S-A., 93.33% S-P., 73.68% M-S., 89.74% KU., and 77.44% TR.
- MemOS reaches 77.80% overall, with 95.71% S-U., 67.86% S-A., 96.67% S-P., 70.67% M-S., 74.26% KU., and 77.44% TR.
- Zep (63.80% overall), Mem0 (66.40% overall), and MemU (38.40% overall) trail; MemU scores only 19.64% on S-A. and 17.29% on TR.
- Bold marks column maxima and Overall is question-weighted; S-U./S-A./S-P. denote single-session user/assistant/preference, M-S. multi-session, KU. knowledge update, TR. temporal reasoning.

---

## Table 16 — LongMemEval-S LLM-judge accuracy (500 questions)

**Covers:** Table 16 | LongMemEval-S LLM-judge accuracy (%) with GPT-4.1-mini, Qwen3-Embedding-4B, and Qwen3-Reranker-4B

Table caption in chunk:

> "Table 16 | LongMemEval-S LLM-judge accuracy (%) with GPT-4.1-mini, Qwen3-Embedding-4B, and Qwen3-Reranker-4B, using all 500 questions. S-U., S-A., and S-P. denote single-session user, assistant, and preference questions; M-S., multi-session; KU., knowledge update; TR., temporal reasoning. Overall is question-weighted. Bold marks column maxima."

| Method | S-U. | S-A. | S-P. | M-S. | KU. | TR. | Overall |
|---|---|---|---|---|---|---|---|
| MemU [31] | 67.14 | 19.64 | 76.67 | 42.10 | 41.02 | 17.29 | 38.40 |
| Zep [36] | 92.90 | 75.00 | 53.30 | 47.40 | 74.40 | 54.10 | 63.80 |
| Mem0 [4] | 82.86 | 26.78 | 90.00 | 63.15 | 66.67 | 72.18 | 66.40 |
| MemOS [21] | 95.71 | 67.86 | 96.67 | 70.67 | 74.26 | 77.44 | 77.80 |
| EverMemOS [10] | 97.14 | 85.71 | 93.33 | 73.68 | 89.74 | 77.44 | 83.00 |
| RAW-RAG | 100.00 | 96.43 | 95.56 | 79.20 | 92.31 | 89.97 | 89.93 |

All values are percentages under GPT-4.1-mini.

## Additional tables and context present in the same chunk

**Covers:** Table 17 through Table 21, PersonaMem-v2 configuration, and A.4 ablation setup as included in the chunk file

- Table 17 reports LongMemEval-S accuracy on the 470 non-abstention questions with GPT-4.1-mini, comparing EMem [59] (83.00%), EMem-G [59] (84.90%), RAW-RAG textemb3 (87.80%), and RAW-RAG Qwen3 (90.57%).
- Experimental configuration states RAW-RAG uses Qwen3-Embedding-4B for dense retrieval and Qwen3-Reranker-4B for reranking, indexes 256-token windows with 32-token overlap, retrieves 128 candidates, selects top 15 reranked windows expanded to complete source turns, with reader temperature 0 and max 16,384 output tokens.
- Table 18 reports PersonaMem-v2 multiple-choice accuracy with GPT-4.1-mini and 32k-token histories, where RAW-RAG achieves 49.62% (2,481/5,000), ranking third behind EverMemOS (53.25%) and MemOS (50.72%).
- Tables 19–21 and Sections A.4.1–A.4.3 report retrieval-depth sweep (default final k = 15), evidence-length measurement, and a 5,000-token cross-system budget control on MemoryAgentBench.
