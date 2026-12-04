> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Table 3: Results of Generate Evaluation
**In one sentence:** Using GPT-4o-mini, basic RAG matches or beats GraphRAG on simple fact retrieval while GraphRAG excels on complex reasoning, contextual summarization, and creative generation, with a precision-versus-coverage trade-off in creative tasks.
## Key points
- On the novel dataset fact-retrieval ACC, RAG with rerank scores 60.92 versus HippoRAG2 at 60.14 and MS-GraphRAG at 49.29, supporting Obs.1 that basic RAG is comparable to or outperforms GraphRAG on simple fact retrieval.
- On the medical dataset fact-retrieval ACC, HippoRAG2 leads at 66.28 versus RAG with rerank at 64.73 and MS-GraphRAG at 38.63, showing the same simple-retrieval pattern is dataset-dependent in absolute scores.
- On novel-dataset complex-reasoning ACC, HippoRAG2 leads at 53.38 with ROUGE-L 33.42, versus RAG with rerank at 42.93 ACC and 15.39 ROUGE-L.
- On novel-dataset contextual-summarize ACC, MS-GraphRAG scores 64.40 and HippoRAG2 scores 64.10 versus RAG with rerank at 51.30, while coverage (Cov) favors basic RAG at 83.64 versus 75.58 and 70.84.
- On novel-dataset creative-generation faithfulness (FS), HippoRAG scores 71.53 and RAPTOR scores 70.85 versus RAG with rerank at 49.21, but RAG covers more evidence (Cov 40.04 versus 38.97 and 35.88).
- On medical-dataset complex-reasoning ACC, HippoRAG2 scores 61.98 and Fast-GraphRAG scores 61.73 versus RAG with rerank at 58.64; on creative-generation ACC, HippoRAG2 scores 68.05 versus RAG with rerank at 60.61.
- The chunk attributes simple-task sufficiency of RAG to straightforward retrieval being enough, while GraphRAG's extra graph processing "may introduce redundant or noisy information for simpler queries, degrading answer quality."
---
## Table 3 header and setup
**Covers:** Table 3 title, column layout, and generator

- Verbatim title: "Table 3: Results of Generate Evaluation using GPT-4o-mini, covering tasks of varying complexity."
- Columns: Fact Retrieval (ACC, ROUGE-L), Complex Reasoning (ACC, ROUGE-L), Contextual Summarize (ACC, Cov), Creative Generation (ACC, FS, Cov).
- Rows compare Category / Model: Basic RAG — RAG (w/o rerank), RAG (w rerank); Graph RAG / GraphRAG — MS-GraphRAG (Edge et al., 2024), HippoRAG (Gutiérrez et al., 2024), HippoRAG2 (Gutiérrez et al., 2025), LightRAG (Guo et al., 2024), Fast-GraphRAG (CircleMind-AI, 2024), RAPTOR (Sarthi et al., 2024), Lazy-GraphRAG (Darren Edge, 2024).

## Table 3 — Novel Dataset values
**Covers:** Table 3 Novel Dataset rows, Fact Retrieval through Creative Generation

| Model | Fact ACC | Fact ROUGE-L | Reasoning ACC | Reasoning ROUGE-L | Summarize ACC | Summarize Cov | Creative ACC | Creative FS | Creative Cov |
|---|---|---|---|---|---|---|---|---|---|
| RAG (w/o rerank) | 58.76 | 37.35 | 41.35 | 15.12 | 50.08 | 82.53 | 41.52 | 47.46 | 37.84 |
| RAG (w rerank) | 60.92 | 36.08 | 42.93 | 15.39 | 51.30 | 83.64 | 38.26 | 49.21 | 40.04 |
| MS-GraphRAG | 49.29 | 26.11 | 50.93 | 24.09 | 64.40 | 75.58 | 39.10 | 55.44 | 35.65 |
| HippoRAG | 52.93 | 26.65 | 38.52 | 11.16 | 48.70 | 85.55 | 38.85 | 71.53 | 38.97 |
| HippoRAG2 | 60.14 | 31.35 | 53.38 | 33.42 | 64.10 | 70.84 | 48.28 | 49.84 | 30.95 |
| LightRAG | 58.62 | 35.72 | 49.07 | 24.16 | 48.85 | 63.05 | 23.80 | 57.28 | 25.01 |
| Fast-GraphRAG | 56.95 | 35.90 | 48.55 | 21.12 | 56.41 | 80.82 | 46.18 | 57.19 | 36.99 |
| RAPTOR | 49.25 | 23.74 | 38.59 | 11.66 | 47.10 | 82.33 | 38.01 | 70.85 | 35.88 |
| Lazy-GraphRAG | 51.65 | 36.97 | 49.22 | 23.48 | 58.29 | 76.94 | 43.23 | 50.69 | 39.74 |

## Table 3 — Medical Dataset values
**Covers:** Table 3 Medical Dataset rows, Fact Retrieval through Creative Generation

| Model | Fact ACC | Fact ROUGE-L | Reasoning ACC | Reasoning ROUGE-L | Summarize ACC | Summarize Cov | Creative ACC | Creative FS | Creative Cov |
|---|---|---|---|---|---|---|---|---|---|
| RAG (w/o rerank) | 63.72 | 29.21 | 57.61 | 13.98 | 63.72 | 77.34 | 58.94 | 35.88 | 57.87 |
| RAG (w/ rerank) | 64.73 | 30.75 | 58.64 | 15.57 | 65.75 | 78.54 | 60.61 | 36.74 | 58.72 |
| MS-GraphRAG | 38.63 | 26.80 | 47.04 | 21.99 | 41.87 | 22.98 | 53.11 | 32.65 | 39.42 |
| HippoRAG | 56.14 | 20.95 | 55.87 | 13.57 | 59.86 | 62.73 | 64.43 | 69.21 | 65.56 |
| HippoRAG2 | 66.28 | 36.69 | 61.98 | 36.97 | 63.08 | 46.13 | 68.05 | 58.78 | 51.54 |
| LightRAG | 63.32 | 37.19 | 61.32 | 24.98 | 63.14 | 51.16 | 67.91 | 78.76 | 51.58 |
| Fast-GraphRAG | 60.93 | 31.04 | 61.73 | 21.37 | 67.88 | 52.07 | 65.93 | 56.07 | 44.73 |
| RAPTOR | 54.07 | 17.93 | 53.20 | 11.73 | 58.73 | 78.28 | 62.38 | 59.98 | 63.63 |
| Lazy-GraphRAG | 60.25 | 31.66 | 47.82 | 22.68 | 57.28 | 55.92 | 62.22 | 30.95 | 43.79 |

## Generation metrics used for Q1
**Covers:** Generation Accuracy metric definitions and question-type mapping

- "To address Q1, we evaluate seven representative GraphRAG frameworks on our benchmark, using tailored metrics for different question types."
- "For Type 1 (retrieval) and Type 2 (reasoning) questions, we assess answer quality with ROUGE scores and accuracy."
- "For Type 3 (summarization) questions, we introduce evidence coverage to measure the comprehensiveness of the generated answers."
- "For Type 4 (creative generation) questions, we use faithfulness to assess factual consistency."
- Four generation metrics: "1) LEXICAL OVERLAP: Measures word-level similarity between the generated and reference answers using longest common subsequence matching. 2) ANSWER ACCURACY: Assesses both semantic similarity and factual consistency with the reference answer. 3) FAITHFULNESS: Evaluates whether the relevant knowledge points in a long-form answer are faithful to the given context. 4) EVIDENCE COVERAGE: Measures whether the answer adequately covers all knowledge relevant to the question."

## Observations stated in chunk (Obs.1–Obs.3)
**Covers:** Section 4 / 4.1 observations tied to Table 3

- Research questions in chunk: "Q1 (Generation Accuracy): How does GraphRAG perform compared to RAG on our benchmark? Q2 (Retrieval Performance): Does GraphRAG retrieve higher-quality and less redundant information in the retrieval process? Q3 (Graph complexity): Does the constructed graph correctly organize the underlying knowledge? Q4 (Efficiency): Does GraphRAG introduce significant token overhead during retrieval?"
- "Obs.1. Basic RAG Matches GraphRAG in simple fact retrieval task: basic RAG is comparable to or outperforms GraphRAG in simple fact retrieval tasks that does not require complex reasoning across connected concepts."
- "This suggests that in less complex scenarios, basic RAG's straightforward retrieval method is sufficient, while GraphRAG's extra graph-based processing may introduce redundant or noisy information for simpler queries, degrading answer quality."
- "Obs.2. GraphRAG excels in complex tasks: GraphRAG models show a clear advantage in complex reasoning, Contextual Summarize, and creative generation. This is intuitive, as these tasks require bridging the complex relations among multiple concepts, which is naturally a graph structure."
- "Obs.3. GraphRAG ensures greater factual reliability in creative tasks: RAPTOR scores highest in faithfulness (70.9%) on the novel dataset, though RAG covers more evidence (40.0%), likely because GraphRAG's fragmented knowledge retrieval and complicates broad scope generation."
- "This trade-off highlights GraphRAG's strength in precision but limitations in wide-ranging synthesis."
- "Main results in Table 3 and Appendix G lead to following observations:" (chunk wording for provenance; details in Appendix F and Appendix G are cited but not reproduced in the chunk).

**Covers:** Table 3 generation-evaluation results across compared RAG/GraphRAG configurations (GPT-4o-mini; Novel and Medical datasets; Fact Retrieval, Complex Reasoning, Contextual Summarize, Creative Generation; plus Q1 metric definitions and Obs.1–Obs.3)
