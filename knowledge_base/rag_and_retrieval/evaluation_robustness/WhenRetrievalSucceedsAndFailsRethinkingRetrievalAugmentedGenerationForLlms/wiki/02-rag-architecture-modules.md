[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# RAG Architecture Modules: Indexing, Retrieval, Generation, Orchestration
**In one sentence:** The RAG system decomposes into four modules — indexing, retrieval, generation, and orchestration — with chunking vs. knowledge-graph indexing and a three-step retrieval pipeline at its core, before the paper turns to challenges starting with when to retrieve.
## Key points
- The RAG system is divided into four structured modules — indexing, retrieval, generation, and orchestration — each responsible for a distinct high-level objective.
- Indexing partitions documents into chunks encoded with BM25 or LLM-based embeddings (e.g., SBERT, OpenAI text-embedding-3), enabling similarity comparison between query and chunk embeddings.
- Document chunking has two inherent limitations: it fails to maintain global coherence across contexts, and sentence embeddings cannot capture fine-grained relations such as causal dependencies or hierarchical taxonomies.
- Knowledge-graph-enhanced RAG addresses this by transforming sources into KGs (nodes = entities/concepts, edges = relationships), with hierarchical clustering organizing entities into multi-level communities for global coherence and layer-wise structure.
- Retrieval proceeds in three sequential steps — query analysis, passage retrieval, and reranking and filtering — including query rewriting, decomposition (divide-and-query), hypothetical-answer inference, and keyword extraction.
- A hybrid retrieval pipeline first does coarse BM25 retrieval for high recall (100+ candidates), then semantic retrieval with LLM embeddings to retain top-K chunks, balancing the recall–precision tradeoff.
- Generation combines retrieved data with the query via prompt engineering (no universal principle), must suppress inaccurate content from noisy documents or conflicts with parametric knowledge, and can be fine-tuned to distinguish relevant from irrelevant documents.
- Retrieval is not always necessary: on Natural Questions, retrieval-triggering reduced API calls by ~40% without accuracy loss, so uncertainty-based methods (semantic/self-uncertainty, prediction confidence) should gate RAG activation.
---
## Indexing module
**Covers:** Figure 1 framing; indexing (chunking, embeddings, KG enhancement, challenges)

| Approach | Mechanism |
| --- | --- |
| Chunking + embeddings | Partition documents into manageable chunks, encode with BM25 or LLM-based embeddings (e.g., SBERT Reimers and Gurevych [2019], OpenAI text-embedding-3); compare query embedding vs. chunk embeddings |
| Knowledge-graph-enhanced RAG (Edge et al. [2024], Gutiérrez et al. [2024], Wang et al. [2025b]) | Transform sources into KGs where "nodes denote entities or concepts and edges encode their relationships"; hierarchical clustering (Edge et al. [2024]) organizes entities into multi-level communities |

Two inherent limitations of chunking, verbatim: "First, it fails to maintain global coherence across multiple contexts. Second, sentence embeddings are insufficient to capture fine-grained relationships such as causal dependencies or hierarchical taxonomies."

Index-module challenges: (1) developing an indexing system that accurately matches queries with the most relevant information; (2) managing heterogeneous sources such as "PDF, Markdown, HTML, and Word documents."

## Retrieval module
**Covers:** Retrieval bridge; query analysis, passage retrieval, rerank and filtering

- Query analysis: infer intent and generate optimized query terms, both semantically aligned with the original query and specific enough to describe the most relevant information. Techniques: "Question rewriting Ma et al. [2023a]" (rephrasing from multiple perspectives); "Query decomposition Zhou et al. [2023]" (complex question into simpler sub-questions, "divide-and-query paradigm"); "Answer inferring Zhou et al. [2024b]" (LLM generates hypothetical answers to guide retrieval); "keywords extraction Wang et al. [2025b]" (salient, often domain-specific terms for niche knowledge).
- Passage retrieval: designed per the indexing system; for chunking-based stores, compare query (or expanded form) representation against chunks via sparse encoders (BM25) or dense embeddings (SBERT). Sophisticated pipeline: "first performing coarse retrieval with BM25 to achieve high recall (e.g., 100+ candidates), followed by semantic retrieval using LLM embeddings to retain the top-K semantically relevant chunks, thus effectively balancing the recall-precision tradeoff." KG-based indexing enables graph traversal for entities and interrelationships, plus community structures from clustering for cross-document questions — "a hierarchical retrieval ecosystem that dynamically adapts to query complexity, knowledge domain, and computational constraints."
- Rerank and filtering (Glass et al. [2022]): reorder by query relevance, retain only top similar results; since feeding all retrieved documents "can dilute attention and cause information distraction," summarization retains only the most informative segments, reducing context length passed to LLMs (Gao et al. [2025], Wang et al. [2025b]).

## Generation module
**Covers:** Generation (prompting, conflicts, fine-tuning)

Generation "instructs LLMs to combines the retrieved data with the user query to produce the final output"; performance depends on task understanding and retrieved-information quality. "Effective prompt engineering Zhang et al. [2025a] is important," though "there is no universal principle to guide the prompt design." LLMs face conflicting information from multiple sources or between external evidence and parametric knowledge, and should suppress inaccurate content from noisy/irrelevant documents (Wang et al. [2025a, 2024c]); some methods (Lin et al. [2023]) "fine-tune LLMs specifically for the RAG scenario by training them to better distinguish relevant documents from irrelevant ones."

## Orchestration module
**Covers:** Orchestration (workflow planning, dynamic coordination)

Modules execute "sequentially or processed in parallel, depending on system design and task requirements," so "effective workflow planning is essential." The orchestration module "manage[s] and coordinate[s] interactions among modules and data flows, determining which components to activate based on the specific requirements of a given query," enabling dynamic adaptation for "versatility and efficiency."

## Challenges intro and 3.1 When Should I Retrieve?
**Covers:** Section 3 opening; Section 3.1 knowledge-boundary unawareness (3.2 header only)

Section 3 notes RAG "does not always guarantee superior performance compared with responses generated solely by LLMs (Cao et al. [2025], Chen et al. [2024a], Wu et al. [2024])." RAG was introduced to compensate for knowledge scarcity in domain-specific tasks, but most methods fail "to assess what LLMs already know and what they do not," applying retrieval over large-scale sources "without examining necessity or relevance," while models like DeepSeek (Guo et al. [2025]), Qwen3 (Yang et al. [2025]), HuatuoGPT-o1 (Chen et al. [2024b]), and CharacterGLM (Zhou et al. [2024a]) leave limited room for RAG advantages. Claim: "retrieval is not always necessary for all questions (Jeong et al. [2024], Jiang et al. [2023]) and should instead be triggered adaptively based on the model's capability" — e.g., Jiang et al. [2023] on Natural Questions cut API calls "by approximately 40% without any loss in accuracy." Prescription: first determine whether the LLM can answer from internal knowledge; use uncertainty methods — "semantic uncertainty Kuhn et al. [2023], self-uncertainty Kang et al. [2025], prediction confidence Leang et al. [2025], and related approaches Guo [2025], Wang et al. [2025c]" — activating RAG "only when the LLM fails to produce a confident prediction on its own." The chunk ends at the header "3.2 What to Retrieve? The Ineffectiveness of retrieval method" with no body.
