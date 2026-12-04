[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Four Representative Agentic Search Systems: Benchmark Design and Overall Comparison
**In one sentence:** The paper benchmarks two training-free agents (Search-o1, GraphSearch) and two RL-based agents (Search-R1, Graph-R1) over vanilla dense RAG and five GraphRAG backends, finding GraphRAG wins decisively only on multi-hop QA in single-shot (+27.23) while structured agentic search partially narrows the gap without fully replacing explicit graphs.
## Key points
- The benchmark compares four agentic systems: training-free Search-o1 and GraphSearch, plus RL-based Search-R1 and Graph-R1, each implemented with all six retrieval backends, alongside static one-shot retrieval baselines.
- Dense RAG uses vanilla RAG over the 2018 Wikipedia dump, while GraphRAG covers five methods: GraphRAG, RAPTOR, HippoRAG2, HyperGraphRAG, and LinearRAG.
- Training-free agents use Qwen2.5-7B-Instruct and Qwen2.5-32B-Instruct; RL-based agents use Qwen2.5-3B-Instruct and Qwen2.5-7B-Instruct trained with GRPO, jointly pre-trained on 5000 sampled HotpotQA+NQ train nodes and tested on full test/dev sets on 2x NVIDIA A100 80GB.
- Knowledge construction for graph-based retrieval uses GPT-4o-mini; evaluation uses F-1 and Contain Exact Match (Contain EM).
- Under single-shot inference, vanilla dense RAG is competitive on general QA (GraphRAG average gain only +0.47) but GraphRAG gains +27.23 on average across HotpotQA, 2Wiki, and Musique multi-hop QA.
- Under training-free agents, Search-o1 gives mixed results for dense RAG with drops on several benchmarks, while GraphSearch substantially improves dense RAG over single-shot on general and multi-hop QA except Musique via query decomposition and iterative retrieval.
- Quantitatively, the averaged Dense–GraphRAG gap on multi-hop QA drops from +27.23 (single-shot) to +26.59 under structured agentic search, reduced by 32.3% relative to the second-best GraphRAG variant.
- RL-based Search-R1/Graph-R1 improve over training-free baselines on general and multi-hop QA, but training-free GraphSearch systems generally still outperform both RL variants via query decomposition and structured retrieval.
---
## Benchmark systems compared
**Covers:** benchmark design: four representative agentic search systems compared.

> "four representative agentic search systems: two training-free approaches, Search-o1 [21] and GraphSearch [34], and two RL-based approaches, Search-R1 [14] and Graph-R1 [23]. We also employ static one-shot retrieval methods as baselines."

- For dense RAG, vanilla RAG as retrieval backend and the 2018 Wikipedia dump [17] as knowledge source.
- For GraphRAG, five methods: GraphRAG [3], RAPTOR [29], HippoRAG2 [7], HyperGraphRAG [24], LinearRAG [40].
- For both training-free and RL-based agentic systems, variants using each of the six retrieval backends described above were implemented.

## Implementation details (5.1.3)
**Covers:** benchmark design: four representative agentic search systems compared.

- GPT-4o-mini for knowledge construction in different graph-based retrieval infrastructures.
- Training-free agents: Qwen2.5-7B-Instruct and Qwen2.5-32B-Instruct [28] as LLM backbone.
- RL-based agents: GRPO [30] as training procedure; Qwen2.5-3B-Instruct and Qwen2.5-7B-Instruct as backbone.
- Joint pre-training of all RL-based systems on HotpotQA and NQ with 5000 randomly sampled nodes from the train set; test uses the full test or dev set.
- All experiments on 2 NVIDIA A100 GPUs (80GB); more details in Appendix B.

## Evaluation metrics (5.1.4)
**Covers:** benchmark design: four representative agentic search systems compared.

- Two metrics: F-1 and Contain Exact Match (Contain EM); more details in Appendix C.

## Overall comparison RQ1 (5.2)
**Covers:** benchmark design: four representative agentic search systems compared.

> "In this section, we comprehensively compare graph-based and dense-retrieval-based RAG across different agentic systems."

### Single-shot inference (5.2.1)
**Covers:** benchmark design: four representative agentic search systems compared.

> "Observation 1 Under single-shot inference, dense RAG is already effective for general QA, while GraphRAG provides decisive gains primarily on multi-hop QA."

- Vanilla dense RAG achieves competitive performance on general QA benchmarks; GraphRAG yields only marginal improvements with an average gain of +0.47.
- On multi-hop QA, GraphRAG substantially outperforms dense retrieval, delivering an average improvement of +27.23 across HotpotQA, 2Wiki, and Musique.
- Interpretation given in chunk: "explicit graph-structured representations are particularly beneficial for tasks requiring multi-hop evidence aggregation and compositional reasoning, while offering limited advantage for single-hop or factoid-style questions."

### Training-free search agent (5.2.2)
**Covers:** benchmark design: four representative agentic search systems compared.

> "Observation 2 Agentic search can strengthen dense RAG and partially narrow the gap to GraphRAG, though the effect depends on the agent design."

- Comparing Tables 1 and 2, benefit for dense RAG is not uniform.
- Under Search-o1, dense RAG shows mixed behavior and even performance drops on several benchmarks, indicating "generic multi-turn interaction alone does not reliably improve dense retrieval."
- Under GraphSearch, dense RAG improves substantially over single-shot inference across general and multi-hop QAs excluding Musique "due to effective query decomposition and iterative retrieval."
- Averaged Dense–GraphRAG gap on multi-hop QAs decreases from +27.23 (single-shot) to +26.59, and "is reduced by 32.3% relative to the second-best GraphRAG variant, suggesting that structured agentic search can partially compensate for the lack of explicit graph structure."

### Trained search agent (5.2.3)
**Covers:** benchmark design: four representative agentic search systems compared.

> "Observation 3 RL-based training generally improves agentic performance across dense RAG and GraphRAG backends, but does not consistently outperform strong training-free agentic pipelines."

- As shown in Table 1, RL-based agents (Search-R1 and Graph-R1) consistently improve over corresponding training-free baselines on both general and multi-hop QA.
- Gains do not consistently surpass strong training-free pipelines with more structured workflows; GraphSearch-based systems despite being training-free generally outperform both Search-R1 and Graph-R1 variants "by leveraging explicit design choices such as query decomposition and structured retrieval."
- Interpretation: "while RL-based optimization can refine agentic behavior, well-designed training-free agentic workflows remain highly competitive and can even exceed RL-based systems."
- Summary sentence (truncated in chunk): "To summarize, across multi-hop QA tasks, agentic search introduces implicit structural cues through iterative retrieval and"

## Table 2: Contain EM of training-free agents
**Covers:** benchmark design: four representative agentic search systems compared.

> "Table 2: Overall Contain EM results of training-free agentic systems across different retriever backends."

Avg. Rank is computed within each method (lower is better).

| Method | Knowledge Base | NQ | PopQA | TriviaQA | Avg Rank (General) | HotpotQA | 2Wiki | Musique | Avg Rank (Multi-Hop) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Search-o1 | Dense | 38.20 | 25.78 | 58.74 | 2.33 | 33.76 | 29.64 | 12.62 | 5.33 |
| Search-o1 | HypergraphRAG | 33.02 | 25.57 | 56.72 | 5.33 | 33.90 | 50.58 | 28.05 | 3.67 |
| Search-o1 | HippoRAG2 | 38.34 | 28.01 | 59.50 | 1.00 | 42.75 | 65.56 | 32.44 | 1.00 |
| Search-o1 | LinearRAG | 34.32 | 25.69 | 57.03 | 4.00 | 35.76 | 58.94 | 29.46 | 2.33 |
| Search-o1 | RAPTOR | 34.82 | 23.20 | 52.52 | 5.33 | 29.51 | 29.87 | 29.50 | 4.33 |
| Search-o1 | GraphRAG | 35.10 | 26.10 | 56.89 | 3.00 | 32.73 | 54.25 | 26.48 | 4.33 |
| GraphSearch | Dense | 58.27 | 36.29 | 68.70 | 4.00 | 38.22 | 47.43 | 13.33 | 6.00 |
| GraphSearch | HypergraphRAG | 51.04 | 44.72 | 69.97 | 3.33 | 46.83 | 73.62 | 54.80 | 2.33 |
| GraphSearch | HippoRAG2 | 61.22 | 43.65 | 72.47 | 1.67 | 58.64 | 79.88 | 55.10 | 1.33 |
| GraphSearch | LinearRAG | 52.12 | 44.77 | 68.52 | 4.00 | 41.65 | 70.26 | 49.35 | 4.33 |
| GraphSearch | RAPTOR | 53.80 | 42.38 | 68.56 | 4.33 | 40.14 | 71.24 | 55.26 | 3.33 |
| GraphSearch | GraphRAG | 52.78 | 43.60 | 69.64 | 3.67 | 42.25 | 72.41 | 46.73 | 3.67 |

**Covers:** Benchmark design: four representative agentic search systems compared.
