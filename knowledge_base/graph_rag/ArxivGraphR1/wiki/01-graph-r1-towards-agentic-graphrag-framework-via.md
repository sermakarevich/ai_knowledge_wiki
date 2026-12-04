[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Graph-R1: Towards Agentic GraphRAG Framework via End-to-End Reinforcement Learning
**In one sentence:** Graph-R1 is presented as an agentic GraphRAG framework in which a Graph-R1 agent answers questions by multi-turn think-query interaction that reasons through a Knowledge HyperGraph.
## Key points
- Retrieval-Augmented Generation (RAG) mitigates hallucination in LLMs by incorporating external knowledge, but relies on chunk-based retrieval that lacks structural semantics.
- GraphRAG methods improve RAG by modeling knowledge as entity-relation graphs.
- Existing GraphRAG methods still face challenges in high construction cost, fixed one-time retrieval, and reliance on long-context reasoning.
- Graph-R1 is framed as an agent that says "Ask me anything — I'll reason through the Knowledge HyperGraph to find the answer!".
- The illustrated interaction is multi-turn: alternate Think and Query steps against the Knowledge HyperGraph before answering.
- The worked example question is "Who is the spouse of the director of film In Memory Of Sergo Ordzhonikidze?".
- The agent's first Think step decomposes this into finding who directed the film and then finding that director's spouse, identifying "In Memory Of Sergo Ordzhonikidze" as a 1937 Soviet documentary film directed by Dziga Vertov.
- The Knowledge HyperGraph is shown with entities (e.g., Dziga Vertov, Yelizaveta Svilova, Boris Kaufman, Cinema Theorist) linked by hyperedges (hyper edge_1, edge_2, edge_3) carrying coherence scores (e.g., 1.0, 1.5, 1.2, 1.8, 0.5).
---
## Title and authorship
**Covers:** title block and author list

| Field | Value (verbatim) |
|---|---|
| Title | "Graph-R1: Towards Agentic GraphRAG Framework via End-to-end Reinforcement Learning" |
| arXiv identifier | "arXiv:2507.21892v2 [cs.CL] 2 Jun 2026" |
| Authors | "Haoran Luo, Haihong E, Guanting Chen, Qika Lin, Yikai Guo, Fangzhi Xu, Zemin Kuang, Meina Song, Xiaobao Wu, Yifan Zhu, Luu Anh Tuan" |

## Abstract opening claims
**Covers:** Abstract sentences present in chunk

Verbatim quotes (reconstructed in reading order from chunk text):
- "Retrieval-Augmented Generation (RAG) mitigates hallucination in LLMs by incorporating external knowledge, but relies on chunk-based retrieval that lacks structural semantics."
- "GraphRAG methods improve RAG by modeling knowledge as entity-relation graphs, but still face challenges in high construction cost, fixed one-time retrieval, and reliance on long-context reasoning."

## Figure: Graph-R1 agent reasoning through the Knowledge HyperGraph
**Covers:** illustrated multi-turn Think/Query example

- Agent banner: "Ask me anything — I'll reason through the Knowledge HyperGraph to find the answer!"
- Interaction label: "Graph-R1 Agent" with "Multi-Turn Interaction" against the "Knowledge HyperGraph".
- User query: "Who is the spouse of the director of film In Memory Of Sergo Ordzhonikidze?"
- Think step (verbatim): "To answer this question, I need to find out who directed the film "In Memory Of Sergo Ordzhonikidze" and then find out who that director's spouse is."
- Query step: "Director of film In Memory Of Sergo Ordzhonikidze".
- Retrieved/returned facts shown: "Dziga Vertov", "1937", "In Memory of Sergo Ordzhonikidze", hyper edge_1 / edge_2 with "<coherence>: 1.0" and "<coherence>: 1.5".
- Second Think step (verbatim): "From the knowledge base, I found that "In Memory Of Sergo Ordzhonikidze" is a 1937 Soviet documentary film directed by Dziga Vertov. Now, I need to find out who Dziga Vertov's spouse was."
- Second Query step: "Spouse of Dziga Vertov".
- Second retrieval shows entities "Dziga Vertov", "Yelizaveta Svilova", "Boris Kaufman", "Cinema Theorist", "1937", "In Memory of Sergo Ordzhonikidze", hyper edge_1 / edge_2 / edge_3 with "<coherence>: 1.2", "<coherence>: 1.8", "<coherence>: 0.5".
