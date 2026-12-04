[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Do We Still Need GraphRAG? Benchmarking
**In one sentence:** The paper introduces RAGSearch, a unified benchmark that tests whether dynamic multi-round agentic search lets simple dense RAG match costly explicit-graph GraphRAG, finding it substantially narrows the gap (especially with RL) while GraphRAG stays advantageous for complex multi-hop reasoning.
## Key points
- RAG grounds LLMs with retrieved documents or chunks at inference time, while GraphRAG explicitly organizes retrieved content into hierarchical trees, entity graphs, or hypergraphs for multi-hop reasoning and evidence aggregation.
- Most existing RAG and GraphRAG systems use static or one-shot retrieval, where a fixed set of documents is provided to the LLM in a single pass.
- Recent agentic search systems enable dynamic, multi-round retrieval and sequential decision-making during inference, with strong gains when combined with vanilla RAG by introducing implicit structure through interaction.
- The central question is: "can agentic search compensate for the absence of explicit graph structure, reducing the need for costly GraphRAG pipelines?"
- RAGSearch evaluates dense RAG and representative GraphRAG methods as retrieval infrastructures under agentic search, covering both training-free and training-based agentic inference across multiple question answering benchmarks.
- For fair comparison it standardizes the LLM backbone, retrieval budgets, and inference protocols, reports results on full test sets, and reports offline preprocessing cost, online inference efficiency, and stability beyond answer accuracy.
- Result: "agentic search substantially improves dense RAG and narrows the performance gap to GraphRAG, particularly in RL-based settings."
- Result: "GraphRAG remains advantageous for complex multi-hop reasoning, exhibiting more stable agentic search behavior when its offline cost is amortized."
---
## Abstract and research question
**Covers:** Title, authors, Abstract (arXiv:2604.09666v1 [cs.IR] 1 Apr 2026)

Paper: "Do We Still Need GraphRAG? Benchmarking RAG and GraphRAG for Agentic Search Systems" by Dongzhe Fan, Zheyi Xue, Siyuan Liu, Qiaoyu Tan (New York University Shanghai).

Verbatim core claims from the Abstract:

> "Retrieval-augmented generation (RAG) and its graph-based extensions (GraphRAG) are effective paradigms for improving large language model (LLM) reasoning by grounding generation in external knowledge."

> "most existing RAG and GraphRAG systems operate under static or one-shot retrieval, where a fixed set of documents is provided to the LLM in a single pass."

> "recent agentic search systems enable dynamic, multi-round retrieval and sequential decision-making during inference, and have shown strong gains when combined with vanilla RAG by introducing implicit structure through interaction."

> "we introduce RAGSearch, a unified benchmark that evaluates dense RAG and representative GraphRAG methods as retrieval infrastructures under agentic search."

Benchmark code and evaluation scripts:

- https://github.com/FanDongzhe123/RAGSearch

## Introduction: dense RAG vs GraphRAG
**Covers:** Section 1 Introduction (opening paragraphs in chunk)

- Dense-retrieval-based RAG is described as standard in knowledge-intensive applications "owing to its simplicity and efficiency."
- GraphRAG methods "explicitly organizing retrieved content into structured representations — such as hierarchical trees [3, 29], entity graphs [5–7, 10], or hypergraphs [4, 24], enabling more effective multi-hop reasoning and evidence aggregation."
- Figure contrast in chunk: Scheme 1 (Dense RAG) — text chunks → embedder → vector indexing → KB → per-turn retrieve (Turn 1 chunks, Turn 2 chunks, ... Turn n chunks) → LLM → Final Answer, i.e. implicit structure; Scheme 2 (Graph-based RAG) — documents → entities and relations → knowledge graph with explicit structure (example nodes "Wilhelm Conrad Röntgen" / "first Nobel Prize in Physics") → retrieve → LLM → Final Answer.

**Covers:** Title/Abstract through Section 1 opening and Figure Schemes 1–2; no result tables or numeric scores appear in this chunk.
