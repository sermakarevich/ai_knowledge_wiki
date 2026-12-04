[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reasoning Partially Mitigating the Absence of Explicit Graph Structure
**In one sentence:** Agentic reasoning through iterative retrieval partially compensates for missing explicit graph structure in dense RAG, yet GraphRAG still delivers the strongest and most stable performance on complex multi-hop reasoning while dense RAG remains competitive for general QA.
## Key points
- For general QA, agentic search and GraphRAG gains are comparatively modest, with average improvements of +2.43 vs. +26.25 for multi-hop QA.
- Given GraphRAG's offline construction and latency overhead (Table 8), dense RAG paired with well-designed agentic workflows remains a practical and competitive alternative for general QA.
- In training-free workflows (Search-o1 and GraphSearch), GraphRAG backends achieve best or second-best on multi-hop QA, with entity-centric HippoRAG2 yielding the largest gains over dense RAG.
- In training-free workflows on general QA, dense RAG remains highly competitive and in some cases outperforms LinearRAG and RAPTOR on TriviaQA.
- In RL-based agentic systems, graph-based retrievers yield larger gains on multi-hop QA, with HippoRAG2 strongest on HotpotQA, PopQA, and 2Wiki, while dense RAG achieves the best results on NQ.
- GraphRAG is more robust and stable than dense RAG in agentic search, achieving higher document hit rates and lower Contain-EM variance at comparable search depths (Table 3).
- GRPO consistently outperforms other RL algorithms across both dense RAG and GraphRAG backends, enabling agents to better exploit structured evidence and multi-step reasoning.
- Larger LLM backbones reduce the GraphRAG–Dense gap: scaling RL systems from 3B to 7B reduces the average gap from 14.70 to 9.75, and scaling training-free systems from 7B to 32B reduces it from 7.80 to 7.19.
---
## 5.3 Training-free Agentic Workflow (RQ2)
**Covers:** Section 5.3, Observation 4

For each agentic method, only the retrieval backend is varied while agent design and inference protocol are fixed; results are reported in Table 2.

> "Observation 4 In training-free agentic workflows, explicit graph structure continues to deliver consistent and substantial benefits for multi-hop QA, while dense RAG remains competitive for general QA."

- For multi-hop QA, GraphRAG-based backends consistently achieve the best or second-best results across both Search-o1 and GraphSearch.
- Among these methods, the entity-centric HippoRAG2 yields the largest gains over dense RAG.
- For general QA, dense RAG remains highly competitive and in some cases outperforms certain GraphRAG variants (e.g., LinearRAG and RAPTOR on TriviaQA).

## 5.4 RL-based Search Agent (RQ3)
**Covers:** Section 5.4, Observation 5, Figure 3

> "Observation 5 RL-based agentic performance is highly backend-dependent: graph-based retrievers yield larger gains on multi-hop QA."

- On multi-hop QA, GraphRAG-style backends consistently outperform dense RAG, though performance varies across graph-based methods.
- The entity-centric HippoRAG2 achieves the strongest results on datasets such as HotpotQA, PopQA, and 2Wiki, indicating that entity-level graph signals are especially effective for RL to exploit.
- On general QA, dense RAG performs comparably to — or better than — several graph-based variants, notably achieving the best results on NQ.
- Interpretation in chunk: even under RL-based agentic systems, dense RAG remains a strong baseline for general QA, while graph structure is most beneficial for multi-hop reasoning.

## 5.5 Sensitivity Analysis
**Covers:** Section 5.5.1–5.5.3, Observations 6–8, Table 3, Table 4, Table 5, Figure 4

### 5.5.1 Robustness (RQ4)
> "Observation 6 GraphRAG is more robust and stable than dense RAG in agentic search."

Retrieval recall and mean/variance of Contain-EM (Table 3):

| Method | HotpotQA Search Turn | HotpotQA Recall | HotpotQA Variance | PopQA Search Turn | PopQA Recall | PopQA Variance |
|---|---|---|---|---|---|---|
| Search-o1-Dense | 2.20 | 79.38 | 33.65±1.03 | 1.53 | 76.33 | 25.62±0.61 |
| Search-o1-HippoRAG2 | 2.03 | 80.27 | 42.36±0.22 | 1.52 | 78.12 | 27.81±0.36 |
| Search-R1 | 1.82 | 81.67 | 34.82±0.95 | 1.36 | 77.15 | 33.15±0.54 |
| Graph-R1-HippoRAG2 | 1.71 | 83.50 | 53.71±0.18 | 1.38 | 78.61 | 36.13±0.32 |

- Despite comparable search depths, GraphRAG achieves higher document hit rates and lower variance in Contain-EM, indicating more reliable evidence retrieval and greater stability in multi-turn agentic search scenarios.

### 5.5.2 Impact of RL Training Paradigms (RQ5)
> "Observation 7 GRPO is a favorable training paradigm for RL-based agentic systems."

- Comparison is GRPO vs alternative RL algorithms under identical agentic settings and retrieval backends (Figure 4: Graph-R1-HypergraphRAG-3B, Graph-R1-LinearRAG-3B, Graph-R1-HippoRAG2-3B).
- GRPO consistently outperforms the other RL algorithms across both dense RAG and GraphRAG backends.
- Interpretation in chunk: GRPO provides more effective policy optimization for agentic search, enabling agents to better exploit structured evidence and multi-step reasoning.

### 5.5.3 Impact of LLM Backbone Scale (RQ5)
> "Observation 8 Larger backbones not only improve reasoning performance but also reduce the performance gap between GraphRAG and dense RAG."

Training-free workflows compare Qwen2.5-7B-Instruct vs Qwen2.5-32B-Instruct; RL-based paradigm adds a 3B variant with Qwen2.5-3B-Instruct.

Table 4: 3B vs 7B on RL-based agentic systems:

| Method | HotpotQA | Musique | NQ | PopQA |
|---|---|---|---|---|
| Search-R1-3B | 23.67 | 4.96 | 30.50 | 25.34 |
| Graph-R1-3B♠ | 42.75 | 31.73 | 37.72 | 31.08 |
| Search-R1-7B | 35.76 | 12.35 | 46.35 | 32.90 |
| Graph-R1-7B♠ | 51.75 | 36.53 | 42.12 | 35.95 |

Table 5: 7B vs 32B on training-free systems:

| Method | HotpotQA | Musique | NQ | PopQA |
|---|---|---|---|---|
| Search-o1-Dense-7B | 33.76 | 12.62 | 38.20 | 25.78 |
| Search-o1-GraphRAG-7B♠ | 42.75 | 32.44 | 38.34 | 28.01 |
| Search-o1-Dense-32B | 40.85 | 18.95 | 51.80 | 36.20 |
| Search-o1-GraphRAG-32B♠ | 47.01 | 42.37 | 50.50 | 36.69 |

- In RL-based systems, scaling from 3B to 7B reduces the average GraphRAG–Dense gap from 14.70 to 9.75 (e.g., HotpotQA 19.08→15.99, PopQA 5.74→3.05).
- In training-free systems, increasing the backbone from 7B to 32B slightly decreases the average gap from 7.80 to 7.19.
- Interpretation in chunk: stronger LLMs can better leverage implicit structural cues through reasoning, partially compensating for the absence of explicit graph structure.

## 6 Conclusions (RAGSearch framing)
**Covers:** Section 6 Conclusions

- This work introduces RAGSearch, a benchmark for systematically evaluating dense RAG and representative GraphRAG pipelines as retrieval infrastructures within agentic search systems.
- While agentic search can partially compensate for missing structure in dense RAG through iterative retrieval and reasoning, explicit graph-based retrieval remains crucial for robust multi-hop reasoning.
- GraphRAG methods consistently deliver stronger performance and greater stability in complex settings, whereas dense RAG remains a practical and competitive choice for general QA due to its lower construction cost.
- Verbatim framing: "Rather than replacing explicit structure, agentic search redistributes where structure emerges — shifting some from offline graph construction to online interaction."
- Verbatim outlook: "Understanding this balance between explicit and implicit structure will be key to designing the next generation of retrieval-augmented and agentic AI systems."
