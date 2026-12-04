[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# RAG System Implementation
**In one sentence:** The system is a chemistry-literature RAG pipeline that ingests PDFs via Marker PDF, indexes text with JinaEmbV3 (1024-dim) plus Meilisearch and figures with OpenCLIP ViT-B/32 (512-dim) in pgvector HNSW indexes, fuses hybrid retrieval by score averaging with cross-encoder reranking, and generates strictly grounded answers through Ollama or OpenRouter with SSE streaming from a containerized FastAPI deployment.
## Key points
- The pipeline accepts natural-language queries, retrieves relevant passages and figures from a pre-indexed chemistry corpus, and synthesizes answers tied directly to retrieved sources to mitigate hallucination and ensure traceability.
- Document ingestion uses a CSV manifest (DOI, file path, title, publisher, publication year) and a Marker PDF server that converts PDFs to Markdown and extracts embedded images, followed by section filtration, table extraction, text normalization, and fixed-size overlapping chunking that preserves sentence and paragraph boundaries.
- Text chunks are encoded with JinaEmbV3 (1024-dim) into PostgreSQL + pgvector with an HNSW index for approximate KNN, indexed concurrently in Meilisearch for lexical retrieval, while figures are encoded with OpenCLIP ViT-B/32 (512-dim) in a separate image table with HNSW; raw PDFs and images persist in MinIO (S3-compatible), with hash-based change detection for incremental reindexing.
- Hybrid retrieval runs dense (JinaEmbV3 query into pgvector HNSW, optionally DOI-filtered) and sparse (Meilisearch) branches in parallel, fusing them by arithmetic mean of dense and sparse scores (0 when absent from a branch), then resorts merged candidates in descending order.
- A cross-encoder reranker rescores every merged candidate against the raw query, with two options: Jina Reranker M0 (default) and Zerank-1 (sentence-transformers CrossEncoder-based); up to k reranked chunks go to the LLM with no further truncation, plus a parallel OpenCLIP text-encoder image search returning top-k figures (default k = 5).
- Generation enforces strict grounding via a fixed system prompt (rephrase advanced chemistry queries, call `rag_search` at most once, answer only from tool output, reply "I did not find relevant information in the knowledge base" when empty/irrelevant, decline non-chemistry questions), served interchangeably by Ollama (local open-weight) or OpenRouter (cloud gateway by price/throughput), with experiments on Mistral-Small-3.2-24B, GPT-OSS-20B, and Qwen-3-8B.
- The stack is fully containerized via Docker Compose (Python FastAPI/asyncio app server with REST + SSE streaming, PostgreSQL 15 + pgvector, Meilisearch, MinIO, Marker PDF server), streamed token-by-token via Server-Sent Events to a Next.js/React client, and configured entirely through a YAML profile with independent toggles for dense/sparse, reranker on/off/replacement, and per-branch k.
---
## System overview and components
**Covers:** chunk opening, Table 2 (functional blocks)

The chunk states: "Our system represents a Retrieval-Augmented Generation pipeline tailored for chemistry research literature."

| Functional Block | Technology | Role |
|---|---|---|
| PDF Processing | Marker PDF [45] | Converts PDF documents to Markdown and extracts embedded images |
| Object Storage | MinIO (S3-compatible) [46] | Persists raw PDF files and extracted figure images |
| Vector Database | PostgreSQL + pgvector [47] (HNSW [48]) | Stores text and image embeddings; serves approximate KNN queries |
| Text Embedding | JinaEmbV3 [49] (1024-dim) | Encodes text chunks and queries into dense vectors for semantic retrieval |
| Image Embedding | OpenCLIP ViT-B/32 (512-dim) [42] | Encodes extracted scientific figures and text queries for multimodal retrieval |
| Full-Text Search | Meilisearch [41] | Lexical (sparse) retrieval over the full document corpus |
| Reranker | Jina Reranker M0 [50] / Zerank-1 [51] | Cross-encoder rescoring of merged dense+sparse candidates |
| LLM Generation (cloud) | OpenRouter API [52] | Cloud gateway providing access to multiple hosted LLMs; model selected by price or throughput |
| LLM Generation (local) | Ollama [53] | Local open-weight inference server |

## Document ingestion and preprocessing
**Covers:** section A.2 (ingestion pipeline)

- Articles are ingested from PDF files referenced by a CSV manifest containing document metadata (DOI, file path, title, publisher, publication year).
- PDF-to-Markdown conversion is performed by a Marker PDF server [45], extracting both textual content and embedded images.
- Multi-stage preprocessing:
  1. Section filtration — rule-based paragraph filtrator removes non-scientific boilerplate (preamble, references, acknowledgments, author biographies, ethics statements, funding disclosures).
  2. Table extraction — dedicated table grabber extracts chemical data tables, preserving captions and surrounding context.
  3. Text normalization — Markdown cleaner removes formatting artifacts and normalizes whitespace and symbol encoding.
  4. Chunking — cleaned text segmented into fixed-size overlapping chunks using a configurable tokenization strategy, preserving sentence and paragraph boundaries across chunk boundaries.

## Indexing and storage
**Covers:** section A.3 (embeddings, indexes, object store)

- Preprocessed text chunks encoded with JinaEmbV3 (1024-dimensional vectors) [49], stored in PostgreSQL + pgvector [47]; Hierarchical Navigable Small World (HNSW) [48] index over the embedding column for approximate k-nearest-neighbour queries.
- Same text chunks indexed in Meilisearch [41] for lexical retrieval.
- Extracted figures encoded with OpenCLIP ViT-B/32 (512-dimensional vectors) [42], stored in a separate image table, also with an HNSW index.
- Binary artifacts (original PDFs and image files) persisted in MinIO [46] S3-compatible object store.
- Hash-based change-detection enables incremental reprocessing, so only modified or newly added documents trigger reindexing.

## Retrieval pipeline
**Covers:** section A.4 (hybrid dense+sparse, fusion, reranking, image retrieval)

- Two parallel branches:
  - Dense retrieval: query encoded with JinaEmbV3; top-k most similar text chunks from pgvector HNSW index; optionally filtered to a specific subset of articles by DOI.
  - Sparse retrieval: same query issued to Meilisearch, returning an independent ranked list of k lexically relevant chunks.
- Fusion: "for each unique chunk that appears in one or both result sets, a combined score is computed as the arithmetic mean of its dense and sparse scores (treating the score as 0 when the chunk is absent from a branch)"; merged candidates sorted by combined score descending.
- Reranking: merged set passed to a cross-encoder reranker rescoring every candidate against the raw query; options Jina Reranker M0 [50] (default) and Zerank-1 [51] (based on a sentence-transformers CrossEncoder).
- "All reranked chunks — up to k unique entries are forwarded to the LLM as context; no additional truncation is applied after reranking."
- In parallel, query encoded with OpenCLIP text encoder; separate image KNN search retrieves top-k (default k = 5) most relevant scientific figures.
- Configuration space: dense and sparse usable independently or jointly, reranker removable or replaceable, retrieval depth k per branch independently tunable.

## Generation
**Covers:** section A.5 (system prompt, backends, Table 3 inference configs, streaming)

Verbatim fixed system prompt from the chunk:

> You are a Chemistry Research Assistant with deep expertise. For advanced chemistry questions, you must rephrase the query into clear English, call the 'rag_search' tool, and synthesise your answer strictly from the tool output. For basic school-level chemistry questions, answer directly without calling the tool. For questions unrelated to chemistry, politely decline. When 'rag_search' is used, base the answer exclusively on the retrieved content. If the tool returns no results or no sufficiently relevant passages, reply: "I did not find relevant information in the knowledge base" and do not attempt to answer. If the tool returns partial information, answer only within those boundaries and state explicitly what is unknown. Always respond in the user's language. You are permitted to call 'rag_search' at most once per user message.

- Grounding rule: advanced queries trigger retrieval; empty/irrelevant results produce explicit "not found" rather than hallucination.
- Backends (interchangeable via configuration): Ollama local inference for open-weight models; OpenRouter cloud gateway with selection by price or throughput.
- Study experiments used three Ollama-hosted LLMs with default inference parameters:

| Parameter | Mistral-Small-3.2-24B | GPT-OSS-20B | Qwen-3-8B |
|---|---|---|---|
| Temperature | 0.15 | 1.0 | 0.6 |
| Top-p | 0.9 | 0.9 | 0.95 |
| Top-k | 40 | 40 | 20 |
| Min-p | 0.0 | 0.0 | 0.0 |
| Repeat penalty | 1.1 | 1.1 | 1.0 |
| Max tokens | Unlimited | Unlimited | Unlimited |
| Quantization | Q4_K_M | Q4_K_M | Q4_K_M |
| Thinking mode | Disabled | Enabled | Enabled |

- Responses streamed token-by-token via Server-Sent Events (SSE); user-facing client is a lightweight Next.js/React web interface.

## Configuration and deployment
**Covers:** section A.6 (Docker Compose services, Table 4, two-stage pipeline, YAML config)

| Service | Technology | Function |
|---|---|---|
| Application server | Python (FastAPI / asyncio) | Hosts the RAG pipeline, REST API, and SSE streaming endpoint |
| Vector database | PostgreSQL 15 + pgvector | Stores document chunks, embeddings (text 1024-dim, image 512-dim), and article metadata; serves HNSW KNN queries |
| Full-text search engine | Meilisearch | Maintains an inverted index over all text chunks for sparse retrieval |
| Object storage | MinIO (S3-compatible) | Persists original PDF files and extracted figure images; accessed via S3 API |
| PDF conversion server | Marker PDF | Converts uploaded PDF documents to structured Markdown and extracts embedded images |

- Two stages: ingestion (PDFs parsed to Markdown/images, embedded, indexed across PostgreSQL dense, Meilisearch sparse, MinIO images); inference (query triggers parallel dense+sparse retrieval, optional reranking, LLM generation).
- All components — embedding models, retrieval depth, reranker, chunking parameters, generation backend — controlled via a YAML configuration profile without code modification.
