[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reference [40] and Appendices A–C: Datasets, Implementation, and Metrics
**In one sentence:** Starting from reference [40] LinearRAG, the chunk documents the benchmark setup — six RAG datasets with full train/dev/test counts, two agentic system categories with five GraphRAG backends and exact RL/retrieval settings, and the start of the Contain-EM and F1 metric definitions.
## Key points
- Reference [40] is Luyao Zhuang et al. 2025, LinearRAG (arXiv:2510.10114), a relation-free hierarchical Tri-Graph with two-stage local-activation plus global-aggregation retrieval for multi-hop QA.
- Evaluation uses six FlashRAG benchmarks: NQ, PopQA, TriviaQA for general/single-hop QA and HotpotQA, Musique, 2WikiMultiHopQA for multi-hop QA, with Table 6 counts (e.g., NQ 79,168/8,757/3,610; HotpotQA 90,447/7,405/–).
- RL-based agentic systems sample 5,000 training items from HotpotQA and NQ Train sets; RAGSearch testing uses full original Dev or Test sets (Test for NQ/PopQA/TriviaQA, Dev for HotpotQA/Musique/2Wiki).
- Training-free workflows evaluated are Search-o1 (Reason-in-Documents refinement) and GraphSearch (multi-turn modular retrieval with dual-channel text-chunk plus structural-graph querying).
- Trained search agents are Search-R1 (multi-turn query generation with retrieved-token masking and outcome reward) and Graph-R1 (lightweight knowledge hypergraphs with multi-turn agent–environment retrieval), both pre-trained with GRPO for 3 epochs, batch size 32, max search turn 5.
- Five GraphRAG retrieval backends are HypergraphRAG, HippoRAG2, LinearRAG, RAPTOR, and GraphRAG (Microsoft), all run with top-k = top-5 and corpus organized by official settings using each question's context as the document.
- Prompting detail: all instructions are user prompts not system prompts; Qwen2.5-32B/7B-Instruct get the added Chain-of-Thought prompt "You should think step by step to solve it."; model "web search" calls are intercepted and redirected to a retrieval server formatted to mimic web results.
---
## [40] Luyao Zhuang, Shengyuan Chen, Yilin Xiao et al. — LinearRAG
**Covers:** Reference [40] entry

> "[40] Luyao Zhuang, Shengyuan Chen, Yilin Xiao, Huachi Zhou, Yujing Zhang, Hao Chen, Qinggang Zhang, and Xiao Huang. 2025. LinearRAG: Linear Graph Retrieval Augmented Generation on Large-scale Corpora. arXiv:2510.10114 [cs.CL] https://arxiv.org/abs/2510.10114"

## A. Datasets Statistics
**Covers:** Appendix A, six benchmarks and Table 6

- Six widely used RAG benchmarks from the FlashRAG toolkit [15], covering single-hop and multi-hop QA:
  - Natural Questions (NQ) [18]: real Google Search user questions with Wikipedia passages/answers; open-domain, mostly single-hop.
  - PopQA [26]: popular-knowledge factual queries requiring grounded retrieved evidence.
  - TriviaQA [16]: trivia-style questions with web/Wikipedia evidence documents; open-domain factual QA and long-context matching.
  - HotpotQA [35]: multi-hop QA over multiple supporting Wikipedia passages with labeled supporting facts.
  - Musique [31]: multi-hop compositional reasoning across several evidence pieces, more challenging structured multi-step requirements.
  - 2WikiMultiHopQA (2Wiki) [11]: Wikipedia multi-hop QA typically linking two or more pages for cross-article reasoning.

| Dataset | Task | Knowledge Source | #Train | #Dev | #Test |
|---|---|---|---|---|---|
| NQ | General QA | Wiki | 79,168 | 8,757 | 3,610 |
| PopQA | General QA | Wiki | - | - | 14,267 |
| TriviaQA | General QA | Wiki & Web | 78,785 | 8,837 | 11,313 |
| HotpotQA | Multi-hop QA | Wiki | 90,447 | 7,405 | - |
| Musique | Multi-hop QA | Wiki | 19,938 | 2,417 | - |
| 2Wiki | Multi-hop QA | Wiki | 15,000 | 12,576 | - |

- Sampling rule: "For RL-based agentic systems, we randomly sample 5000 data from the Train set of HotpotQA and NQ. For the test set of RAGSearch, we adopt the full original Dev or Test set. In detail, for NQ, PopQA and TriviaQA, we choose the Test set; For HotpotQA, Musique, 2Wiki, we choose the Dev set."

## B. Implementation Details
**Covers:** Appendix B, agentic categories, backends, prompting, and retrieval settings

### Training-free workflows
- Search-o1 [21]: "Augments large reasoning models with an agentic RAG workflow and a Reason-in-Documents module that refines retrieved evidence before integration, enabling dynamic, noise-reduced knowledge retrieval"; implementation at `https://github.com/RUC-NLPIR/Search-o1`.
- GraphSearch [34]: "An agentic deep-search workflow for GraphRAG that performs multi-turn, modular retrieval with dual-channel querying over both text chunks (semantic) and structural graphs (relational), consistently improving multi-hop RAG accuracy and generation quality"; implementation at `https://github.com/DataArcTech/GraphSearch`.

### Trained search agents (RL with GRPO)
- Search-R1 [14]: "A RL-based retrieval-augmented reasoning framework that trains LLMs to autonomously generate multi-turn search queries during step-by-step reasoning, using retrieved-token masking and an outcome-based reward"; implementation at `https://github.com/PeterGriffinJin/Search-R1`.
- Graph-R1 [23]: "An agentic GraphRAG framework trained end-to-end with reinforcement learning that builds lightweight knowledge hypergraphs and performs multi-turn retrieval as an agent–environment interaction"; implementation at `https://github.com/LHRLAB/Graph-R1`.
- Shared RL setting: "For all the RL-based methods, we pre-train the model with GRPO for 3 epochs. We set the batch size as 32, max search turn as 5."

### Five representative GraphRAG retrieval backends
- HypergraphRAG [24]: hypergraph with hyperedges for n-ary facts, integrating construction, retrieval, and generation; based on `https://github.com/LHRLAB/Graph-R1`.
- HippoRAG2 [7]: memory-inspired, extends HippoRAG Personalized PageRank with deeper passage integration and stronger online LLM usage; based on `https://github.com/OSU-NLP-Group/HippoRAG`.
- LinearRAG [40]: avoids noisy relation extraction via lightweight relation-free hierarchical "Tri-Graph" (entity extraction + semantic linking) with two-stage local entity activation then global importance aggregation; based on `https://github.com/DEEP-PolyU/LinearRAG`.
- RAPTOR [29]: hierarchical tree of recursive embeddings, clusters, and bottom-up summaries for multi-abstraction retrieval; based on `https://github.com/parthsarthi03/raptor`.
- GraphRAG [3]: Microsoft entity knowledge graph with precomputed community summaries, summary-to-partial-response generation plus final aggregation for global corpus questions; based on `https://microsoft.github.io/graphrag/`.
- Shared retrieval setting: "For all the GraphRAG, we utilize the context of each question as the document and organize the corpus by the official settings. For retrieval, we set the top-k as top-5."

### Prompting details and implementation note
- "For all the instructions above, we input them as user prompts, not system prompts."
- "For non-reasoning models like Qwen2.5-32B-Instruct and Qwen2.5-7B-Instruct, we add a Chain-of-Thought prompt 'You should think step by step to solve it.' before the question to explicitly make these models reason before giving the final answer."
- "While the instructions prompt the model to perform 'web searches', our experiments replaced the actual Bing Web Search API with a retrieval server. The model's generated search queries were intercepted and redirected to our retrieval corpus. The retrieved knowledge chunks were then formatted to mimic web search results before being returned to the model."

## C. Details of Evaluation Metrics (partial)
**Covers:** Appendix C opening plus G.2 headings visible in chunk

- "Contain Exact Match [40]: Check if the correct answer appears in the generated response" with formula `Contain Exact Match = (1/N) Σ 1[norm(a_i) ⊆ norm(ŷ_i)]`.
- "F-1: The F1 score evaluates the token-level overlap between the predicted answer y_i and the ground-truth answer y_i★ using the harmonic mean of precision and recall" with formula `F1 = (1/N) Σ 2·|tokens(y_i) ∩ tokens(y_i★)| / (|tokens(y_i)| + |tokens(y_i★)|)`.
- Visible trailing headings without bodies in this chunk: G.2 GraphSearch Instruction; G.2.1 Query Decomposition; G.2.2 Query Decomposition (Knowledge Graph); G.2.3 Evidence Verification; G.2.4 Deep Answer Generation; G.2.5 Query Expansion.

**Covers:** References batch 2 (Zhuang, Chen et al. from ref 40 on); Appendices A–C opening through G.2 headings as present in chunk 09.
