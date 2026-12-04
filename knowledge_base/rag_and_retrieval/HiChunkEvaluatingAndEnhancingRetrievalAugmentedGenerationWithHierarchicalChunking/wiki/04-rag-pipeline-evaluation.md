> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Chunking Accuracy and RAG-Pipeline Evaluation
**In one sentence:** Hierarchical chunking (HC) substantially improves chunk cut-point accuracy over SC/LC on in-domain and out-of-domain sets, and HC200+AM translates that into higher evidence recall and response quality in the full RAG pipeline, especially on evidence-dense Qasper and HiCBench and across 2k–4k retrieval token budgets.
## Key points
- SC and LC are limited to single-level chunking, so only F1 for the initial level (F1 L1) and F1 without regard for hierarchy (F1 Lall) were evaluated for them.
- On in-domain sets Qasper and Gov-report, HC strongly beats SC/LC: e.g. Qasper F1 L1 0.6742 vs LC 0.5481 vs SC 0.0759, and Gov-report F1 L1 0.9505 vs LC 0.1795 vs SC 0.0298.
- On out-of-domain HiCBench the gain is even more substantial in relative terms: HC F1 L1 0.4841 / F1 Lall 0.5450 vs LC 0.2849 / 0.4858 vs SC 0.0487 / 0.1507, with HC-only L2 scores 0.5169 (Qasper), 0.8895 (Gov-report), 0.3140 (HiCBench).
- The chunk states HC "enhances the base model's performance in document chunking by focusing exclusively on the chunking task," and that this chunking-accuracy gain leads to enhanced RAG performance in evidence retrieval and model responses (subsection 5.5).
- HC200+AM "achieves either optimal or suboptimal performance on most LongBench subsets," while LumberChunk (LC) "remains a strong baseline" on average scores.
- Evidence sparsity explains flat results on GutenQA and OHRBench: evidence comes from only a few sentences, so methods vary minimally — e.g. with Qwen3-32B on GutenQA, FC200 vs HC200+AM evidence recall 64.50 vs 65.53 and Rouge 44.86 vs 44.94; on OHRBench FC200, LC, HC200 and HC200+AM are "very close."
- On evidence-dense Qasper and HiCBench, better chunking raises recall and quality: with Qwen3-32B on HiCBench T1, FC200 vs HC200+AM evidence recall 74.06 vs 81.03, Fact-Cov 63.20 vs 68.12, Rouge 35.70 vs 37.29; hence "evidence-dense QA in the HiCBench dataset is better suited for evaluating the quality of chunking methods."
- Larger retrieval token budgets usually give better response quality so methods must be compared under the same budget, and HC200+AM "consistently achieves superior response quality across various retrieve token budget settings" (2k, 2.5k, 3k, 3.5k, 4k on HiCBench T1, Figure 3).
---
## Chunking accuracy
Table 3 evaluates cut-point accuracy on two public datasets plus the proposed benchmark. Quote: "Since the SC and LC chunking methods are limited to performing single-level chunking, we evaluated only the F1 scores for the initial level of chunking points and the F1 scores without regard for the hierarchy of chunking points."

Table 3. Chunking accuracy. HC means the result of HiChunk without fixed size chunking. The best result is in bold.

| Chunk Method | Qasper F1 L1 | Qasper F1 L2 | Qasper F1 Lall | Gov-Report F1 L1 | Gov-Report F1 L2 | Gov-Report F1 Lall | HiCBench F1 L1 | HiCBench F1 L2 | HiCBench F1 Lall |
|---|---|---|---|---|---|---|---|---|---|
| SC | 0.0759 | - | 0.1007 | 0.0298 | - | 0.0616 | 0.0487 | - | 0.1507 |
| LC | 0.5481 | - | 0.6657 | 0.1795 | - | 0.5631 | 0.2849 | - | 0.4858 |
| HC | 0.6742 | 0.5169 | 0.9441 | 0.9505 | 0.8895 | 0.9882 | 0.4841 | 0.3140 | 0.5450 |

Claims: "In the Qasper and Gov-report datasets, which serve as in-domain test sets, the HC method shows a significant improvement in chunk accuracy compared to the SC and LC methods." "Additionally, in HiCBench, an out-of-domain test set, the HC method exhibits even more substantial accuracy improvements."

## RAG-pipeline evaluation (5.5)
Evaluated various chunking methods on LongBench, Qasper, GutenQA, OHRBench and HiCBench (Table 4; LongBench subset detail in Table A1). Quote: "The results demonstrate that the HC200+AM method achieves either optimal or suboptimal performance on most LongBench subsets." "When considering average scores, LumberChunk remains a strong baseline."

Table 4. RAG-pipeline evaluation on LongBench, Qasper, GutenQA, OHRBench and HiCBench. Evidence Recall and Fact Coverage metric is represented by ERec and FC respectively.

| Chunk Method | LongBench Score | Qasper ERec | Qasper F1 | GutenQA ERec | GutenQA Rouge | OHRBench(T0) ERec | OHRBench(T0) Rouge | HiCBench(T1) ERec | HiCBench(T1) FC | HiCBench(T1) Rouge | HiCBench(T2) ERec | HiCBench(T2) FC | HiCBench(T2) Rouge |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Llama3.1-8B |
| FC200 | 42.49 | 84.08 | 47.26 | 64.43 | 30.03 | 67.03 | 51.01 | 74.84 | 47.82 | 28.43 | 74.61 | 46.79 | 30.97 |
| SC | 42.12 | 82.08 | 47.47 | 58.30 | 28.58 | 62.65 | 49.10 | 72.14 | 46.80 | 28.43 | 73.49 | 45.28 | 30.92 |
| LC | 42.73 | 87.08 | 48.20 | 63.67 | 30.22 | 68.42 | 51.85 | 76.64 | 50.84 | 29.62 | 76.12 | 49.12 | 32.01 |
| HC200 | 43.17 | 86.16 | 48.09 | 65.13 | 29.95 | 68.25 | 51.33 | 78.52 | 49.87 | 29.38 | 78.76 | 49.11 | 31.80 |
| +AM | 42.90 | 87.49 | 48.95 | 65.47 | 30.33 | 67.84 | 51.92 | 81.59 | 55.58 | 30.04 | 80.96 | 53.66 | 33.04 |
| Qwen3-8B |
| FC200 | 43.95 | 84.32 | 45.10 | 64.50 | 33.47 | 67.07 | 48.18 | 74.06 | 47.35 | 33.83 | 72.95 | 43.45 | 35.27 |
| SC | 43.54 | 82.22 | 44.55 | 58.37 | 32.71 | 62.18 | 46.79 | 71.42 | 46.07 | 33.30 | 72.36 | 42.97 | 34.76 |
| LC | 44.83 | 87.43 | 46.05 | 63.67 | 33.87 | 68.79 | 49.28 | 75.53 | 48.27 | 34.12 | 75.14 | 46.80 | 35.93 |
| HC200 | 43.90 | 86.49 | 45.95 | 65.20 | 33.89 | 68.57 | 49.06 | 77.68 | 47.37 | 34.30 | 78.10 | 46.20 | 36.32 |
| +AM | 44.41 | 87.85 | 45.82 | 65.53 | 34.15 | 68.31 | 49.61 | 81.03 | 50.75 | 35.26 | 80.65 | 49.02 | 37.28 |
| Qwen3-32B |
| FC200 | 46.33 | 84.32 | 46.49 | 64.50 | 44.86 | 67.07 | 46.89 | 74.06 | 63.20 | 35.70 | 72.95 | 60.87 | 37.17 |
| SC | 46.29 | 82.22 | 46.39 | 58.37 | 43.59 | 62.18 | 45.43 | 71.26 | 61.09 | 35.64 | 72.36 | 59.23 | 37.09 |
| LC | 47.43 | 87.43 | 46.82 | 63.67 | 44.45 | 68.79 | 47.92 | 75.53 | 64.76 | 36.15 | 75.14 | 62.75 | 38.02 |
| HC200 | 46.71 | 86.49 | 46.99 | 65.20 | 44.83 | 68.57 | 47.71 | 77.68 | 63.93 | 36.55 | 78.10 | 62.51 | 38.26 |
| +AM | 46.92 | 87.85 | 47.25 | 65.53 | 44.94 | 68.31 | 47.89 | 81.03 | 68.12 | 37.29 | 80.65 | 66.36 | 37.37 |

Evidence-sparsity vs density: "both GutenQA and OHRBench datasets exhibit the feature of evidence sparsity, meaning that the evidence related to QA pairs is derived from only a few sentences within the document. Consequently, the different chunking methods show minimal variation in evidence recall and response quality metrics on these datasets." In contrast: "the Qasper and HiCBench datasets contain denser evidence, where a better chunking method results in higher evidence recall and improved response quality." Specific examples given: "using Qwen3-32B as the response model on the GutenQA dataset, the evidence recall metrics of FC200 and HC200+AM are 64.5 and 65.53, and the Rouge metrics are 44.86 and 44.94, respectively"; "on OHRBench dataset, the evidence recall metrics and Rouge metrics of FC200, LC, HC200 and HC200+AM are very close"; "on the T1 task of HiCBench dataset, the evidence recall metric for FC200 and HC200+AM are 74.06 and 81.03, the Fact-Cov metrics are 63.20 and 68.12, and the Rouge metrics are 35.70 and 37.29, respectively."

## Influence of retrieval token budget (5.6)
Setup: "Since HiCBench is more effective in assessing the performance of chunking methods, we evaluated the impact of our proposed method on the T1 task of HiCBench under different retrieve token budgets: 2k, 2.5k, 3k, 3.5k and 4k tokens." Metrics: "Rouge metrics between responses and answers, as well as the Fact-Cov metrics" (Figure 3; evidence-recall curves in subsection A.2). Findings: "a larger retrieval token budget usually leads to better response quality, so it is necessary to compare different chunking methods under the same retrieval token budget." "HC200+AM consistently achieves superior response quality across various retrieve token budget settings." Figure 3 shows Rouge (top row) and Fact Cov (%) (bottom row) vs budget for Llama3.1-8b, Qwen3-8b, Qwen3-32b, comparing FC200, SC, LC, HC200, HC200+AM.

**Covers:** Chunking-accuracy evaluation (Table 3) through 5.5 RAG-pipeline Evaluation (Table 4) and 5.6 Influence of Retrieval Token Budget (Figure 3, 2k–4k on HiCBench T1)
