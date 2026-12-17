> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix A: Overview and Provenance of Search-Engine Bench Tasks
**In one sentence:** Appendix A catalogues all 47 Search-Engine Bench tasks — 24 CPU tasks and 23 single-GPU tasks — giving each task's stack category, primary data type, source, and a concise target requirement with its runtime constraints.

## Key points
- Search-Engine Bench contains 47 tasks in total, grouped into 24 CPU tasks and 23 single-GPU tasks; Table 4 lists each task's stack category, primary data type, source, and a concise summary of its target requirement and runtime constraints.
- The CPU set includes agentic-retrieval tasks over a 100,195-document corpus — retrieving five jointly supporting documents with at most 20 search actions per query using a ReAct/BM25 agent, or the same retrieval without embeddings or BM25 in the vectorless variant.
- CPU tasks impose tight, task-specific budgets, for example exact filtered top-10 neighbours from ten million vectors within 15 ms median latency on eight CPUs and 16 GiB RAM, formula search with a 34 MiB code-and-index budget and a 50 ms per-query deadline on two CPU threads, and dense search over 1.5 million vectors under 512 MiB RAM with a 64 MiB index-workspace limit.
- Several CPU tasks target long or multimodal documents: evidence spans from 885 financial reports (at most five spans of 512 characters per question), up to five jointly sufficient sentences from a 2,043-page novel, answers over 300 research-paper PDFs on 16 CPUs and 16 GiB RAM, and questions over long PDFs, charts, and tables without a GPU.
- Provenance mixes named published benchmarks — such as STaRK (NeurIPS 2024), Bi-metric (ICML 2026), PAG (ICML 2026), JAR (ACL 2024), MaRF (ACL 2026), TREC ToT (2023), NegConstraint (ACL 2025), Bright (ICLR 2025), DocFinQA (ACL 2024), Memora (ACL 2026), and DocLens (ACL 2026) — with tasks whose source is listed simply as "Experience".
- The opening GPU entries introduce a "Model Training" category not present in the CPU list: fine-tuning a supplied BGE embedding model or a fixed BGE reranker offline within six hours on one GPU, preserving the embedding model's architecture and parameter count.
- The appendix introduction states that Table 5 further details corpus domain coverage across nine specialized domains alongside multi-domain and general-domain collections, although Table 5 itself is not part of this chunk.

---
## A.1 Task Overview and Provenance

> "Table 4 summarizes all 47 tasks in Search-Engine Bench, grouped into CPU tasks (24) and single-GPU tasks (23). For each task, we list its stack category, primary data type, source, and a concise summary of the target requirement and runtime constraints. Table 5 further details corpus domain coverage across nine specialized domains alongside multi-domain and general-domain collections."

### Table 4 — CPU tasks (24)

| Task ID | Category | Data Type | Source | Task Summary |
|---|---|---|---|---|
| agentic-search | Retrieval-Augmented Generation | Text | Experience | Improve a ReAct/BM25 agent to retrieve five documents that jointly answer multi-constraint questions over a 100,195-document corpus, with at most 20 search actions per query. |
| agentic-search-vectorless | Retrieval-Augmented Generation | Text | Experience | Retrieve five supporting documents from a 100,195-document corpus without embeddings or BM25, under a 20-action search budget per query. |
| biomedical-graph-retrieval | Core Search Pipeline | Structured Data | STaRK, NeurIPS 2024 (Wu et al., 2024) | Translate biomedical questions into graph retrieval over a knowledge graph and return the complete answer set within 30 seconds per query. |
| budgeted-bimetric-retrieval | Core Search Pipeline | Embedding Vector | Bi-metric, ICML 2026 (Xu et al., 2026a) | Search 250,000 passages using cheap vector filtering and at most 20 expensive distance evaluations per query, while meeting a two-second median latency limit. |
| code-context-retrieval | Core Search Pipeline | Code | SWE-Explore (Zhang et al., 2026) | Locate relevant source-code regions for an issue in a repository snapshot within 180 seconds, returning no more than five regions and 500 lines. |
| evolving-personal-memory | Retrieval-Augmented Generation | Text | Memora, ACL 2026 (Uddin et al., 2026) | Answer questions from conversation history using at most 350 retrieved records, CPU-only retrieval, and a 600-second limit per answer. |
| filtered-ann-retrieval | Core Search Pipeline | Embedding Vector | Experience | Return exact filtered top-10 neighbors from ten million vectors within 15 ms median latency using eight CPUs and 16 GiB RAM. |
| financial-report-qa | Core Search Pipeline | Long Document | DocFinQA, ACL 2024 (Reddy et al., 2024) | Retrieve complete evidence spans from 885 financial reports on eight CPUs, returning at most five spans of 512 characters per question. |
| icsi-meeting-memory | Retrieval-Augmented Generation | Text | Experience | Compress 67 meetings into 183,981 bytes of readable memory and answer queries from at most ten retrieved notes without a local model or GPU. |
| incremental-vector-search | Core Search Pipeline | Embedding Vector | PAG, ICML 2026 (Lu et al., 2026) | Maintain a vector index under insertions and queries up to *K* = 1,000, using a single CPU query thread and at most 10% of exact-scan time. |
| join-aware-table-retrieval | Core Search Pipeline | Structured Data | JAR, ACL 2024 (Chen et al., 2024b) | Select five tables and up to six joins from 1,056 tables within 20 seconds per request using a CPU-only 8 GiB index. |
| large-scale-formula-retrieval | Core Search Pipeline | Structured Data | MaRF, ACL 2026 (Wang et al., 2026a) | Search mathematical formulas using two CPU threads, with a 34 MiB budget for code and index and a 50 ms per-query deadline. |
| long-document-reranking | Core Search Pipeline | Long Document | Experience | Rerank 100 fixed candidates per question with an unchanged local BGE model, without a GPU, within 3,600 seconds per 100-query batch. |
| long-pdf-evidence | Retrieval-Augmented Generation | Long Document | Experience | Retrieve up to five original supporting sentences from a 2,043-page novel within 30 seconds per query, with evidence jointly supporting the requested interpretation. |
| long-pdf-evidence-vectorless | Retrieval-Augmented Generation | Long Document | Experience | Retrieve up to five jointly sufficient supporting sentences from a 2,043-page novel without embeddings, using a CPU-only index and a 900-second per-query budget. |
| memory-constrained-dense-retrieval | Core Search Pipeline | Embedding Vector | Experience | Search 1.5 million vectors using one query CPU under 512 MiB RAM and a 64 MiB index-workspace limit, including runtime caches. |
| narrative-clue-search | Core Search Pipeline | Text | TREC ToT, 2023 (Arguello et al., 2023) | Identify a remembered work from scattered and uncertain clues using eight CPUs, with 2,700 seconds for batches of up to 225 descriptions. |
| negative-constraint-retrieval | Core Search Pipeline | Text | NegConstraint, ACL 2025 (Xu et al., 2025) | Retrieve a passage satisfying positive requirements and explicit exclusions within eight seconds on four CPUs, including permitted API calls. |
| paper-metadata-retrieval | Core Search Pipeline | Structured Data | Experience | Find the matching paper among 70,000 records within 30 seconds on 16 CPUs, without model training or external search. |
| reasoning-query-rewriting | Core Search Pipeline | Text | Bright, ICLR 2025 (Su et al., 2025) | Retrieve three relevant biology documents across terminology and reasoning gaps, with 16 CPUs, no GPU, and a 900-second budget for ten queries. |
| rust-bm25-search | Core Search Pipeline | Text | Experience | Implement a Rust BM25 search engine over 8.84 million passages using four CPUs, 16 GiB RAM, and 64 GiB storage, without an existing engine. |
| scientific-paper-qa | Retrieval-Augmented Generation | Long Document | Experience | Answer questions over 300 research-paper PDFs by retrieving the correct supporting paper and generating a grounded answer, using 16 CPUs and 16 GiB RAM. |
| sparse-retrieval-pruning | Core Search Pipeline | Text | Experience | Accelerate sparse retrieval over one million documents using single-threaded Python on one CPU, while preserving nDCG@10 ≥ 0.89 and Recall@100 ≥ 0.99. |
| visual-document-qa | Retrieval-Augmented Generation | Long Document | DocLens, ACL 2026 (Zhu et al., 2026) | Answer questions over long PDFs, charts, and tables without a GPU, using permitted APIs to reason across pages and identify unanswerable queries. |

### Table 4 — GPU tasks (23), opening entries in this chunk

The chunk ends partway through the GPU section, at the `code-reranker-finetuning` row; the remaining GPU rows continue beyond this chunk.

| Task ID | Category | Data Type | Source | Task Summary |
|---|---|---|---|---|
| budgeted-candidate-reranking | Core Search Pipeline | Text | PRP-Graph, ACL 2024 (Luo et al., 2024) | Rerank 100 fixed BM25 candidates with a frozen local model, limiting each query to 2,048 weighted tokens on a single GPU. |
| chunqiu-temporal-retrieval | Core Search Pipeline | Text | ChunQiuTR, ACL 2026 (Wang et al., 2026b) | Retrieve Classical Chinese annal records on a single GPU and process the full 775-query batch within 120 seconds. |
| code-embedding-finetuning | Model Training | Code | Experience | Fine-tune the supplied BGE embedding model offline within six hours on one GPU, preserving its architecture and parameter count while improving code retrieval. |
| code-reranker-finetuning | Model Training | Code | Experience | Fine-tune a fixed BGE reranker offline within six hours on one GPU, updating its weights — summary truncated at the end of this chunk. |

**Covers:** Appendix A, "Overview and Provenance of Search-Engine Bench Tasks," §A.1 "Task Overview and Provenance" — Table 4 introduction, all 24 CPU task rows, and the opening GPU rows through `code-reranker-finetuning` (where the chunk ends mid-row); Table 5 on corpus domain coverage is mentioned in the introduction but is not included in this chunk.
