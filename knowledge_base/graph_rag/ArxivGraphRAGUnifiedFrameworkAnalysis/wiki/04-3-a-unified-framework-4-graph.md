[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# A Unified Framework — Graph Building, Index Construction, and Retrieval Operators
**In one sentence:** The chunk defines a four-stage unified framework (graph building, index construction, operator configuration, retrieval & generation) covering all existing graph-based RAG methods, with five graph types, three index types, and 19 retrieval operators in five granularity-based categories.
## Key points
- The unified framework consists of four stages — ❶ Graph building, ❷ Index construction, ❸ Operator configuration, and ❹ Retrieval & generation — claimed to cover all existing graph-based RAG methods, as shown in Algorithm 1.
- The pipeline starts from large corpus D split into multiple chunks C (line 1), then sequentially executes operations; corpus chunking plus node/edge construction via LLM or other tools is described as an essential preprocessing step for all RAG methods.
- Five graph types are defined: Passage Graph (PG), Tree, Knowledge Graph (KG), Textual Knowledge Graph (TKG), and Rich Knowledge Graph (RKG), with construction cost, size, and information richness compared in Table 2.
- Three index types support efficient online querying: ❶ Node index, ❷ Relationship index, and ❸ Community index, where the first two use text-encoder models such as BERT or ColBERT, plus a TF-IDF-matrix variant in KGP and Leiden-based community reports in LGraphRAG and GGraphRAG.
- The retrieval stage is abstracted into a modular sequence of 19 retrieval operators in five categories by retrieval granularity, with most names assigned by the authors and the remainder extracted from source-code analysis.
- Node-type retrieval has seven operators (VDB, RelNode, PPR, Agent, Onehop, Link, TF-IDF) and relationship-type retrieval has four operators (VDB, Onehop, Aggregator, Agent), with the Aggregator building on PPR entity scores.
- A Remark states the relationship index tends to have a larger size while the community index is more compact but incurs the highest construction cost in tokens and time, with detailed comparisons deferred to technical report [74].
---
## Unified framework overview
The chunk states:

> "In this section, we develop a novel unified framework, consisting of four stages: ❶ Graph building, ❷ Index construction, ❸ Operator configuration, and ❹ Retrieval & generation, which can cover all existing graph-based RAG methods, as shown in Algorithm 1."

> "Specifically, given the large corpus D, we first split it into multiple chunks C (line 1). We then sequentially execute operations in [...]"

**Covers:** Section 3, unified framework definition (four stages, Algorithm 1, D → C split)

## 4 Graph building
The graph building stage "aims to transfer the input corpus into a graph, serving as a fundamental component in graph-based RAG methods." Before building, "the corpus is first split into smaller chunks. Then, an LLM or other tools are used to construct nodes and edges based on these chunks, as shown in Figure 2❶."

Five graph types and their construction methods:

- ❶ Passage Graph (PG): "each chunk represents a node, and edges are built by the entity linking tools [88]. If two chunks contain a number of the same entities larger than a threshold, we link an edge for these two nodes."
- ❷ Tree: "constructed in a progressive manner, where each chunk represents the leaf node in the tree. Then, it uses an LLM to generate higher-level nodes. Specifically, at the 𝑖-th layer, the nodes of (𝑖 + 1)-th layer are created by clustering nodes from the 𝑖-th layer that does not yet have parent nodes. For each cluster with more than two nodes, the LLM generates a virtual parent node with a high-level summary of its child node descriptions."
- ❸ Knowledge Graph (KG): "constructed by extracting entities and relationships from each chunk, where each entity represents an object and the relationship denotes the semantic relation between two entities."
- ❹ Textual Knowledge Graph (TKG): "a specialized KG (following the same construction step as KG), with the key difference being that in a TKG, each entity and relationship is assigned a brief textual description."
- ❺ Rich Knowledge Graph (RKG): "an extended version of TKG, containing more information, including textual descriptions for entities and relationships, as well as keywords for relationships."

The chunk states Table 2 summarizes "key characteristics of each graph type [...] considering their contained attributes (e.g., inclusion of entity names and descriptions), the time and number of tokens required for construction, the resulting graph size, and the richness of information contained within each graph," plus a case study in Figure 3 of how the five types are constructed from the external corpus, with details in technical report [74].

Table 2 — Comparison of different types of graph (verbatim from chunk):

| Graph | Entity Name | Entity Type | Entity Description | Relationship Name | Relationship Keyword | Relationship Description | Edge Weight | Token Consuming | Graph Size | Information Richness | Construction Time |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tree | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ★ | ★ | ★★ | ★ |
| PG | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | N/A | ★★★★ | ★ | ★★★★ |
| KG | ✓ | ✗ | ✗ | ✓ | ✗ | ✗ | ✓ | ★★ | ★★ | ★★★ | ★★ |
| TKG | ✓ | ✓ | ✓ | ✗ | ✗ | ✓ | ✓ | ★★★ | ★★★ | ★★★★ | ★★★ |
| RKG | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✓ | ★★★ | ★★★ | ★★★★★ | ★★★ |

**Covers:** Section 4, graph building (chunking, five graph types, Table 2, Figures 2❶ and 3)

## 5 Index construction
The chunk states existing methods "typically include an index-construction stage, which involves storing graph elements — such as entities and relationships — in a vector database and computing community reports to enable efficient online retrieval, as shown in Figure 2❷."

Three index types:

- ❶ Node index "stores the graph nodes in the vector database," using "well-known text-encoder models, such as BERT [13] or ColBert [40] to generate embeddings for nodes or relationships in the graph."
  - "For RAPTOR, G-retriever, DALK, FastGraphRAG, LGraphRAG, LLightRAG, and HLightRAG, all nodes in the graph are directly stored in the vector database."
  - "For each node in KG, its embedding vector is generated by encoding its entity name, while for nodes in Tree, TKG, and RKG, the embedding vectors are generated by encoding their associated textual descriptions."
  - "In KGP, it stores the TF-IDF matrix [28], which represents the term-weight distribution across different nodes (i.e., chunks) in the index."
- ❷ Relationship index "stores the relationships of the graph in a vector database, where for each relationship, its embedding vector is generated by encoding a description that combines its associated context (e.g., description) and the names of its linked entities."
- ❸ Community index "stores the community reports for each community, where communities are generated by the clustering algorithm and the LLM produces the reports. Specifically, Leiden [83] algorithm is utilized by LGraphRAG and GGraphRAG."

Remark (verbatim):

> "Relationship index tends to have a larger size, whereas the Community index is more compact incurs the highest construction cost in terms of tokens and time, and provides the detailed comparisons of these indices in our technical report [74]."

**Covers:** Section 5, index construction (node / relationship / community indices, Figure 2❷)

## 6 Retrieval and generation — 6.1 Retrieval operators
The chunk states this section explores "the key steps in graph-based RAG methods, i.e., selecting operators, and using them to retrieve relevant information to question 𝑄."

Operator abstraction (verbatim claims):

> "In this subsection, we demonstrate that the retrieval stage of various graph-based RAG methods can be abstracted into a modular sequence of operators. Different methods select and compose these operators in distinct ways, enabling flexible and extensible retrieval pipelines."

> "By systematically analyzing existing graph-based RAG implementations, we identify a comprehensive set of 19 retrieval operators, and based on the granularity of retrieval, we classify the operators into five categories."

> "We note that most operators are derived from designs described in the original papers—though often unnamed—so we assign them meaningful and consistent names. For the remaining operators, which are not explicitly defined in the literature, we extract and summarize them based on source code analysis."

> "Importantly, by selecting and arranging these operators in different sequences, all existing (and potentially future) graph-based RAG methods can be implemented."

Node type (seven operators for retrieving "important" nodes):

- ❶ VDB "leverages the vector database to retrieve nodes by computing the vector similarity with the query vector."
- ❷ RelNode "extracts nodes from the provided relationships."
- ❸ PPR "uses the Personalized PageRank (PPR) algorithm [29] to identify the top-𝑘 similar nodes to the question, where the restart probability of each node is based on its similarity to the entities in the given question."
- ❹ Agent "utilizes the capabilities of LLMs to select nodes from a list of candidate nodes."
- ❺ Onehop "selects the one-hop neighbor entities of the given entities."
- ❻ Link "selects the top-1 most similar entity for each entity in the given set from the vector database."
- ❼ TF-IDF "retrieves the top-𝑘 relevant entities by ranking them based on term frequency and inverse document frequency from the TF-IDF matrix."

Relationship type (four operators: ❶ VDB, ❷ Onehop, ❸ Aggregator, and ❹ Agent):

- "the VDB operator also uses the vector database to retrieve relevant relationships."
- "The Onehop operator selects relationships linked by one-hop neighbors of the given selected entities."
- "The Aggregator operator builds upon the PPR operator in the node operator. Given the PPR scores of entities, the most relevant relationships are determined by leveraging entity-relationship [...]" (chunk truncated here)

**Covers:** Sections 6–6.1, retrieval and generation setup and retrieval operators (node-type and relationship-type operators as far as the chunk body extends)

**Covers:** Section 3 (unified framework) through Section 6.1 (retrieval operators) as present in chunk 04-3-a-unified-framework-4-graph
