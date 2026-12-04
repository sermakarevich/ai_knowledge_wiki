> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# RAPTOR [75] Tree Tree node Question
**In one sentence:** The chunk presents a Table 1 slice comparing 12 graph-based RAG methods by graph type, retrieval primitive, and task support alongside text arguing that no unified framework or comprehensive component-level comparison exists and proposing a four-stage unified framework with extensive experiments.
## Key points
- Table 1 summarizes 12 representative graph-based RAG methods by graph types, index components, retrieval primitives and granularity, and supported task types.
- RAPTOR [75] is listed as Graph type Tree, retrieval primitive Tree node, retrieval granularity Question vector, retrieved content Tree node, with ✓ and ✓ in the two task-support columns.
- The other listed methods span Passage Graph (KGP [88]), Knowledge Graph (HippoRAG [26], G-retriever [30], ToG [80], DALK [45]), Textual Knowledge Graph (LGraphRAG [16], GGraphRAG [16], FastGraphRAG [20]), and Rich Knowledge Graph (LLightRAG [25], GLightRAG [25], HLightRAG [25]).
- Graph-based RAG methods retrieve query-related nodes, relationships, or subgraphs from the graph and incorporate this information into the prompt along with the query 𝑄 for the LLM to generate an answer.
- The authors observe that no prior work proposed a unified framework to abstract graph-based RAG solutions and identify key performance factors.
- The authors observe that existing works focus on evaluating overall performance but not individual components, and that no comprehensive accuracy-and-efficiency comparison across all these methods exists.
- The paper proposes a novel unified framework with four stages — ❶ Graph building, ❷ Index construction, ❸ Operator configuration, and ❹ Retrieval & generation — and reports comprehensive QA experiments plus lessons learned and new combined variants.
---
## Table 1 slice — 12 methods
**Covers:** Table 1 rows as extracted in chunk lines 3–14

| Method | Graph type | Retrieval primitive | Retrieval granularity | Retrieved content | Task col 1 | Task col 2 |
|---|---|---|---|---|---|---|
| RAPTOR [75] | Tree | Tree node | Question vector | Tree node | ✓ | ✓ |
| KGP [88] | Passage Graph | Entity | Question | Chunk | ✓ | ✗ |
| HippoRAG [26] | Knowledge Graph | Entity | Entities in question | Chunk | ✓ | ✗ |
| G-retriever [30] | Knowledge Graph | Entity, Relationship | Question vector | Subgraph | ✓ | ✗ |
| ToG [80] | Knowledge Graph | Entity, Relationship | Question | Subgraph | ✓ | ✗ |
| DALK [45] | Knowledge Graph | Entity | Entities in question | Subgraph | ✓ | ✗ |
| LGraphRAG [16] | Textual Knowledge Graph | Entity, Community | Question vector | Entity, Relationship, Chunk, Community | ✓ | ✗ |
| GGraphRAG [16] | Textual Knowledge Graph | Community | Question vector | Community | ✗ | ✓ |
| FastGraphRAG [20] | Textual Knowledge Graph | Entity | Entities in question | Entity, Relationship, Chunk | ✓ | ✓ |
| LLightRAG [25] | Rich Knowledge Graph | Entity, Relationship | Low-level keywords in question | Entity, Relationship, Chunk | ✓ | ✓ |
| GLightRAG [25] | Rich Knowledge Graph | Entity, Relationship | High-level keywords in question | Entity, Relationship, Chunk | ✓ | ✓ |
| HLightRAG [25] | Rich Knowledge Graph | Entity, Relationship | Both high- and low-level keywords | Entity, Relationship, Chunk | ✓ | ✓ |

## RAG background and graph-based RAG definition
**Covers:** chunk lines 16–43

- Verbatim: "as a prompt into LLM to generate answers. Consequently, RAG techniques have been widely applied in various fields, especially in domains where LLMs need to generate reliable outputs, such as healthcare [57, 86, 101], finance [48, 66], and education [23, 87]."
- Verbatim: "RAG has proven highly useful in many data management tasks, including NL2SQL [17, 44], data cleaning [18, 46, 62, 73], knob tuning [24, 42], DBMS diagnosis [77, 102, 103], and SQL rewrite [50, 81]."
- Verbatim: "the state-of-the-art RAG approaches typically use the graph data as the external data (also called graph-based RAG), since they capture the rich semantic information and link relationships between entities."
- Verbatim: "graph-based RAG methods retrieve relevant information related to the query 𝑄—such as nodes, relationships, or subgraphs—from the graph, and then incorporate this information into the prompt along with 𝑄 for the LLM to generate an answer."
- Verbatim: "Recently, several mainstream database systems have started supporting graph-based RAG, including PostgreSQL [71], Neo4j [65], and Databricks [12]."
- Verbatim: "graph-based RAG has become a core component in modern graph-native agentic systems, such as LangGraph [41] and Chat2Graph [6]."

## Observations, contributions, and organization
**Covers:** chunk lines 44–68

- Verbatim observations: "First, no prior work has proposed a unified framework to abstract the graph-based RAG solutions and identify key performance factors. Second, existing works focus on evaluating the overall performance, but not individual components. Third, there is no existing comprehensive comparison between all these methods in terms of accuracy and efficiency."
- Proposed work verbatim: "we conduct an in-depth study on graph-based RAG methods. We first summarize a novel unified framework with four stages, namely ❶ Graph building, ❷ Index construction, ❸ Operator configuration, and ❹ Retrieval & generation, which captures the core ideas of all existing methods."
- Experiments verbatim: "We conduct comprehensive experiments on the widely used question-answering (QA) datasets, including the specific and abstract questions, which evaluate the effectiveness of these methods in handling diverse query types and provide an in-depth analysis."
- Contributions listed verbatim as: unified framework with four stages (Sections 3 ∼ 6); extensive experiments from different angles with thorough analysis and new combined variants outperforming state-of-the-art (Section 7); lessons learned and practical research opportunities (Section 8).
- Organization verbatim: "In Section 2, we present the preliminaries" and "for graph-based RAG solutions in Section 3. In Sections 4 through 6, we compare the graph-based RAG methods under our unified framework," with results in Section 7, related work in Section 9, and summary in Section 10.

**Covers:** RAPTOR tree structure: tree nodes and question handling (Table 1 slice plus surrounding RAG / graph-based RAG framing and paper contributions in this chunk).
