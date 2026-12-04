> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Implementation Details Appendix (Table 18)
**In one sentence:** Table 18 compares indexing, retrieval, and generation implementations across RAG and eleven GraphRAG variants, with shared embedding/generation settings but preserved native defaults for each framework.
## Key points
- RAG has three core components — indexing, retrieval, and generation — with Table 18 detailing each model's implementation.
- A knowledge graph contains only entities and relations extracted per chunk, commonly represented as triples.
- A textual knowledge graph follows the same construction as a knowledge graph but enriches entities with detailed descriptions and type information.
- Standard RAG retrieves relevant context then concatenates question plus context for generation, with two baselines: RAG-with-rerank and RAG-without-rerank.
- All GraphRAG and RAG systems used `bge-large-en-v1.5` for retrieval embeddings and generation temperature 0.7, while GraphRAG systems kept their default indexing, retrieval, and generation configurations unmodified.
- RAG config uses `bge-reranker-large`, `retrieval_topk` 5, and `chunk_token_size` 256.
- MS-GraphRAG (global & local) config uses chunk 1000 / overlap 100, `summarize_descriptions_max_length` 500, `max_cluster_size` 10, community reports max length 2000 and max input length 8000.
- LightRAG uses hybrid query type, chunk 1200 / overlap 100, `retrieval_topk` 30, and 4000-token caps each for text unit, global context, and local context.
---
## Table 18: Implementation details of different GraphRAG models
**Covers:** Table 18: Implementation Details of different GraphRAG models (indexing / retrieval / generation columns)

| Model | Knowledge Type | Index Content | Query Input | Granularity | LLM context |
|---|---|---|---|---|---|
| RAG | Plain Text | Text Chunk | Query Embedding | Chunk | Literal Text |
| MS-GraphRAG(local) (Edge et al., 2024) | Textual Knowledge Graph | Entity,Community | Query Embedding | Entity,Relationship,Chunk,Community | Tabular Result |
| MS-GraphRAG(global) (Edge et al., 2024) | Textual Knowledge Graph | Community | Query Embedding | Community(Layer) | Literal Text |
| HippoRAG (Gutiérrez et al., 2024) | Knowledge Graph | Entity | Entities in Query | Chunk | Reasoning path |
| HippoRAG2 (Gutiérrez et al., 2025) | Knowledge Graph | Phrase,Passage | Query Embedding | Phrase, Chunk | Literal Text |
| LightRAG (Guo et al., 2024) | Textual Knowledge Graph | Entity,Relationship | Keywords in Query | Entity,Relationship,Chunk | Literal Text + Graph Element |
| FastGraphRAG (CircleMind-AI, 2024) | Textual Knowledge Graph | Entity | Entities in Query | Entity,Relationship,Chunk | Literal Text |
| RAPTOR (Sarthi et al., 2024) | Tree | Treenode | Query Embedding | Tree node | Reasoning path |
| KGP (Wang et al., 2024b) | Knowledge Graph | Entity, Relationship | Query Graph | Subgraph | Linearized Subgraph |
| LAZY-GRAPHRAG | Plain Text (on-demand graph) | Text Chunk | Query Embedding | Chunk, Node (dynamic) | Literal Text |
| structRAG (Li et al., 2024) | Hierarchical Knowledge Graph | Hierarchical Node | Query Embedding | Node, Path | Literal Text + Structural Info |
| KET-RAG (Huang et al., 2025) | Knowledge-Enhanced Tree | Keyword, Entity, Chunk | Query (multi-index) | Keyword, Entity, Chunk | Literal Text |

## Knowledge Type definitions
**Covers:** "Knowledge Type" column explanation

- "A knowledge graph is constructed by extracting entities and relationships from each chunk, which contains only entities and relations, is commonly represented as triples."
- "A textual knowledge graph is a specialized KG (following the same construction step as knowledge graph), which enriches entities with detailed descriptions and type information."
- "A tree structure formed by document content and summary."

## Implementation details of RAG
**Covers:** Implementation Details of RAG paragraph

- "We follow the standard RAG paradigm: a retriever model first retrieves relevant context from the corpus based on the given question, and then the question is concatenated with the retrieved context to form a query for the generation model to produce the final answer."
- "Since existing RAG approaches often incorporate rerankers to improve retrieval quality, we consider two baselines: RAG-with-rerank and RAG-without-rerank."

## Implementation details of GraphRAG
**Covers:** Implementation Details of GraphRAG framework list

- "MS-GRAPH RAG(LOCAL): Microsoft-GraphRAG based on local retrieval granularity."
- "MS-GRAPH RAG(GLOBAL): Microsoft-GraphRAG based on global retrieval granularity."
- "LIGHT RAG: a framework that enhances graph efficiency by leveraging optimized graph structures and a two-stage retrieval pipeline."
- "HIPPO RAG: a framework inspired by the hippocampal memory indexing theory, integrating large language models, knowledge graphs, and personalized PageRank to enable efficient single-step multi-hop knowledge integration and retrieval."
- "HIPPO RAG2: a framework that achieves deeper contextual understanding by jointly incorporating conceptual (phrase-level) and contextual (passage-level) nodes."
- "FAST-GRAPH RAG: a framework designed to improve retrieval speed and reduce computational cost through efficient graph-based querying."
- "RAPTOR: a framework that constructs a tree structure through recursive embedding, clustering, and summarization of text segments, enabling efficient information retrieval across different levels of abstraction."
- "STRUCT RAG: a framework that boosts knowledge-intensive reasoning of LLMs by dynamically restructuring scattered information into a hybrid, structured format at inference time."
- "KGP: a framework that improves multi-document question answering by constructing and traversing a knowledge graph to formulate the right context for large language models."
- "LAZY-GRAPH RAG: a framework that achieves a better cost-quality trade-off by using a 'lazy' approach to build a concept graph only at query time."
- "KET-RAG: a framework that achieves a cost-efficient and high-quality Graph-RAG by leveraging a multi-granular indexing approach combining a knowledge graph skeleton with a text-keyword bipartite graph."
- "All of these GraphRAG methods construct graphs and refine retrieval strategies to boost RAG system performance across various specialized tasks."
- "Due to time limits, we only assess several representative GraphRAG models. We will include more SOTA models, like ArchRAG (Wang et al., 2025b) PIKE-RAG (Wang et al., 2025a) MedRAG (Zhao et al., 2025) PathRAG (Chen et al., 2025a) DBCopilot (Wang et al., 2025c) LightPROF (Ao et al., 2025) CG-RAG (Hu et al., 2025)."

## Configuration of GraphRAG models (H.2)
**Covers:** H.2 Configuration of GraphRAG models + detailed configuration parameters

- "In our experiments, we maintained consistent conditions for fair comparison. Specifically, all GraphRAG and RAG systems used the bge-large-en-v1.5 embedding model during retrieval stage, and used a generation temperature of 0.7 during generation stage."
- "For GraphRAG systems, given the inherent differences in graph indexing, retrieval strategies, and generation mechanisms across frameworks, we preserved their default configurations (including graph indexing, retrieval strategies, and generation methods) without modification to assess their native performance."

RAG Configuration:

```json
{
    "embedding_model": "bge-large-en-v1.5",
    "reranker": "bge-reranker-large",
    "retrieval_topk": 5,
    "chunk_token_size": 256
}
```

MS-GraphRAG(global&local) Configuration:

```json
{
    "embedding_model": "bge-large-en-v1.5",
    "chunk_token_size": 1000,
    "chunk_overlap_token_size": 100,
    "summarize_descriptions_max_length": 500,
    "max_cluster_size": 10,
    "community_reports_max_length": 2000,
    "community_reports_max_input_length": 8000
}
```

LightRAG Configuration:

```json
{
    "embedding_model": "bge-large-en-v1.5",
    "query_type": "hybrid",
    "chunk_token_size": 1200,
    "retrieval_topk": 30,
    "chunk_overlap_token_size": 100,
    "max_token_for_text_unit": 4000,
    "max_token_for_global_context": 4000,
    "max_token_for_local_context": 4000
}
```

FastGraphRAG Configuration:

```json
{
    "embedding_model": "bge-large-en-v1.5",
    "entity_ranking_policy": 0.005,
    "relation_ranking_policy": 64,
    "chunk_ranking_policy": 8
}
```

HippoRAG2 Configuration:

```json
{
    "embedding_model": "bge-large-en-v1.5",
    "retrieval_top_k": 5,
    "linking_top_k": 5,
    "max_qa_steps": 3,
    "qa_top_k": 5,
    "graph_type": "facts_and_sim_passage_node_unidirectional"
}
```

HippoRAG Configuration:

```json
{
    "embedding_model": "bge-large-en-v1.5",
    "chunk_token_size": 1200,
    "chunk_overlap_token_size": 100,
    "retrieve_topk": 20,
    "entities_max_tokens": 2000,
    "relationships_max_tokens": 2000
}
```

RAPTOR Configuration:

```json
{
    "embedding_model": "bge-large-en-v1.5",
    "chunk_token_size": 1200,
    "chunk_overlap_token_size": 100,
    "num_layers": 5,
    "max_length_in_cluster": 3500,
    "threshold": 0.1,
    "cluster_metric": "cosine",
    "threshold_cluster_num": 5000
}
```
