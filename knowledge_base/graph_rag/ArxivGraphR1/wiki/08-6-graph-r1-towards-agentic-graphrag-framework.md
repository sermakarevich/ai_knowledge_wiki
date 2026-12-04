> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# 6 Graph-R1: Towards Agentic GraphRAG Framework
**In one sentence:** This chunk presents Figure 5's ablation study and performance comparisons showing Graph-R1's scores under removal of K.C., M.I., and R.L. and its F1-score trajectories against other knowledge representations, datasets, model sizes, Qwen versions, and RL algorithms.
## Key points
- The table reports Qwen2.5-3B-Instruct Graph-R1 at 50.00 EM / 57.56 F1 / 55.78 R-S / 76.45 G-E in the first block, 50.78 EM / 56.75 F1 / 54.74 R-S / 77.46 G-E in the second block, and 50.39 EM / 57.16 F1 / 55.26 R-S / 76.96 G-E in the third (Avg.) block.
- Removing K.C. (w/o K.C.) on Qwen2.5-3B-Instruct drops scores to 36.33 / 44.94 / 53.46 / 65.83, 40.63 / 47.27 / 53.23 / 72.69, and 38.48 / 46.11 / 53.35 / 69.26 across the three blocks.
- Removing M.I. (w/o M.I.) on Qwen2.5-3B-Instruct further lowers scores to 21.88 / 34.34 / 54.70 / 66.59, 30.86 / 37.64 / 53.34 / 64.75, and 26.37 / 35.99 / 54.02 / 65.67.
- Removing R.L. (w/o R.L.) on Qwen2.5-3B-Instruct collapses scores to 0.78 / 8.91 / 10.16 / 47.14, 5.47 / 12.56 / 14.44 / 58.60, and 3.13 / 10.74 / 12.30 / 52.87.
- On Qwen2.5-7B-Instruct, Graph-R1 reaches 55.47 / 65.04 / 55.24 / 82.42, 57.03 / 62.69 / 56.27 / 80.03, and 56.25 / 63.87 / 55.76 / 81.23, with w/o K.C., w/o M.I., and w/o R.L. rows all lower (e.g., w/o R.L. falls to 0.00 / 18.25 / 54.63 / 75.81 in the first block).
- Panel (b) compares F1 score over steps 0–40 for R1 (3B), NaiveGeneration (GPT-4o-mini), R1-Searcher (3B), StandardRAG (GPT-4o-mini), Search-R1 (3B), LightRAG (GPT-4o-mini), R1+LightRAG (3B), HyperGraphRAG (GPT-4o-mini), and Graph-R1 (3B) (Ours).
- Panels (c)–(f) plot F1 score over steps for datasets (2WikiMultiHopQA, HotpotQA, Musique for Graph-R1 3B vs GPT-4o-mini), parameters (Graph-R1 1.5B / 3B / 7B vs HyperGraphRAG GPT-4o-mini), Qwen versions (Graph-R1 Qwen2.5-3B-Instruct vs Graph-R1 Qwen3-4B vs HyperGraphRAG GPT-4o-mini), and RL algorithms (GRPO vs REINFORCE++ vs PPO for Graph-R1 3B vs HyperGraphRAG GPT-4o-mini).
---
## Ablation study — Figure 5(a)
**Covers:** Section 6, Figure 5(a) ablation table (Qwen2.5-3B-Instruct and Qwen2.5-7B-Instruct)

Column headers as extracted: "Method" followed by "EM F1 R-S G-E" repeated for "2Wiki.", "HotpotQA", and "Avg.".

| Backbone | Method | Block 1: EM / F1 / R-S / G-E | Block 2: EM / F1 / R-S / G-E | Block 3 (Avg.): EM / F1 / R-S / G-E |
|---|---|---|---|---|
| Qwen2.5-3B-Instruct | Graph-R1 | 50.00 / 57.56 / 55.78 / 76.45 | 50.78 / 56.75 / 54.74 / 77.46 | 50.39 / 57.16 / 55.26 / 76.96 |
| Qwen2.5-3B-Instruct | w/o K.C. | 36.33 / 44.94 / 53.46 / 65.83 | 40.63 / 47.27 / 53.23 / 72.69 | 38.48 / 46.11 / 53.35 / 69.26 |
| Qwen2.5-3B-Instruct | w/o M.I. | 21.88 / 34.34 / 54.70 / 66.59 | 30.86 / 37.64 / 53.34 / 64.75 | 26.37 / 35.99 / 54.02 / 65.67 |
| Qwen2.5-3B-Instruct | w/o R.L. | 0.78 / 8.91 / 10.16 / 47.14 | 5.47 / 12.56 / 14.44 / 58.60 | 3.13 / 10.74 / 12.30 / 52.87 |
| Qwen2.5-7B-Instruct | Graph-R1 | 55.47 / 65.04 / 55.24 / 82.42 | 57.03 / 62.69 / 56.27 / 80.03 | 56.25 / 63.87 / 55.76 / 81.23 |
| Qwen2.5-7B-Instruct | w/o K.C. | 44.14 / 51.81 / 54.10 / 75.90 | 49.22 / 55.93 / 54.14 / 76.78 | 46.68 / 53.87 / 54.12 / 76.34 |
| Qwen2.5-7B-Instruct | w/o M.I. | 37.50 / 44.78 / 54.54 / 69.98 | 40.63 / 47.04 / 54.58 / 69.63 | 39.07 / 45.91 / 54.56 / 69.81 |
| Qwen2.5-7B-Instruct | w/o R.L. | 0.00 / 18.25 / 54.63 / 75.81 | 3.12 / 17.33 / 53.80 / 78.92 | 1.56 / 17.79 / 54.22 / 77.37 |

## Performance comparisons — Figure 5(b–f)
**Covers:** Section 6, Figure 5 panels (b) Representations, (c) Datasets, (d) Parameters, (e) Qwen3, (f) Algorithms

- (b) Representations: F1 Score (0.0–0.9) vs Step (5–40) for "R1 (3B)", "NaiveGeneration (GPT-4o-mini)", "R1-Searcher (3B)", "StandardRAG (GPT-4o-mini)", "Search-R1 (3B)", "LightRAG (GPT-4o-mini)", "R1+LightRAG (3B)", "HyperGraphRAG (GPT-4o-mini)", and "Graph-R1 (3B) (Ours)".
- (c) Datasets: F1 Score (0.00–0.7) vs Step (5–35) for "2WikiMultiHopQA (Graph-R1 3B)", "HotpotQA (Graph-R1 3B)", "Musique (Graph-R1 3B)", "2WikiMultiHopQA (GPT-4o-mini)", "HotpotQA (GPT-4o-mini)", and "Musique (GPT-4o-mini)".
- (d) Parameters: F1 Score (0.00–0.7) vs Step (5–40) for "Graph-R1 (1.5B)", "Graph-R1 (3B)", "Graph-R1 (7B)", and "HyperGraphRAG (GPT-4o-mini)".
- (e) Qwen3: F1 Score (0.00–0.7) vs Step (5–40) for "Graph-R1 (Qwen2.5-3B-Instruct)", "Graph-R1 (Qwen3-4B)", and "HyperGraphRAG (GPT-4o-mini)".
- (f) Algorithms: F1 Score (0.00–0.7) vs Step (5–40) for "GRPO (Graph-R1 3B)", "REINFORCE++ (Graph-R1 3B)", "PPO (Graph-R1 3B)", and "HyperGraphRAG (GPT-4o-mini)".

Verbatim caption from the chunk:

> "Figure 5. (a) Ablation study of Graph-R1. (b–f) Performance comparison across different kinds of knowledge representations, RAG datasets, model parameters, Qwen versions, and RL algorithms."
