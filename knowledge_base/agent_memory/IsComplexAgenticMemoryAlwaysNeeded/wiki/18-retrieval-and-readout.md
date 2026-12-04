> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Retrieval and Readout
**In one sentence:** This chunk specifies retrieval-and-readout plus execution settings for MemMachine, Mem0, Memora and Full-context, then defines experimental controls, scoring/benchmark weighting, latency measurement, compute environment, and the scope of the prior-RAG review.
## Key points
- MemMachine 0.3.4 retrieval keeps episodes, episode summaries, and semantic features in separate context sections with independent top-20 budgets and separate rankings for episodic and semantic lists.
- In MemMachine, episodic candidates are date-filtered but undated semantic features bypass the filter, so the date cutoff does not establish temporal validity for semantic evidence; formatted sections go to the shared reader.
- Classic Mem0 extracts candidate facts, retrieves related memories, and chooses ADD/UPDATE/DELETE/NONE, with per-identity top-20 native search, temporal filtering before the shared reader, and an ADD/NONE-only policy converting UPDATE to ADD and DELETE to NONE.
- Memora uses a prompted-policy retriever with at most five steps, cue indexing, BM25 hybrid search, episodic memory, top-20 output before temporal processing, and a separate 100,000-token answer-context cap.
- Full-context omits memory transformation and retrieval, sending visible chronological history directly (filtered by question date when supplied) under the Appendix B.3 bounded-history policy.
- Scoring rules: LoCoMo averages over 1,540 included questions, LongMemEval over 500 examples, MEME as macro-average of six task scores, PersonaMem-v2 as question-weighted accuracy over 5,000 questions, and TTL as `TTL = 1/2 ReDial + 1/5 sum ICL_j` with Overall combining AR+TTL+LRU+CR over 4.
- Latency is measured without reader generation/evaluation: sequential ingestion over the same 1,710-message conversation with concurrency one, plus a MEME experiment over 10 conversations/110 questions; MemMachine readiness uses a semantic-ingestion barrier/empty pending-ingestion queue rather than the ordinary fixed post-Add wait.
- All experiments were orchestrated on the same local machine (i9-13900HX, 24 physical/32 logical cores, 16 GiB RAM, RTX 5070 Ti Laptop ~12 GB, 1 TB YMTC PC411 NVMe, Windows 11 Home build 26200), with LLM/embedding/reranking via APIs and MemOS/MemMachine as local Docker services.
---
## MemMachine: retrieval and readout
> "Episodes, episode summaries, and semantic features appear in separate context sections. Episodic and semantic lists have independent top-20 budgets and keep their separate rankings. Episodic candidates are date-filtered, but undated semantic features bypass the filter. The date cutoff therefore does not establish temporal validity for semantic evidence. The formatted sections are sent to the shared reader for final answer generation."

**Covers:** §43 Retrieval and readout (MemMachine 0.3.4 default configuration)

## MemMachine: execution settings
- MemMachine 0.3.4 with model access through OpenRouter.
- Storage: PostgreSQL 16 with pgvector and Neo4j 5.23 Community.
- Ordinary evaluation: 10 ingestion workers and 10 search workers, 10-message Add batches (two for MemoryAgentBench).
- Ordinary evaluation: 1,800-second post-Add wait; timing runs instead wait for semantic ingestion to finish.

**Covers:** §43 Execution settings

## Mem0: memory management and retrieval
- Classic Mem0 "extracts candidate facts, retrieves related existing memories, and chooses ADD, UPDATE, DELETE, or NONE operations [4]."
- Message batches ingested chronologically into separate conversation stores; memory changes recorded for mutation audit; this defines the unmodified-policy control.
- Default configuration of each evaluated Mem0 version; two named speakers maintain separate perspectives and query both, while MemoryAgentBench uses one context-scoped identity.
- Native memory search supplies text facts with configured top-20 budget per searched identity; retrieved facts undergo temporal filtering before the shared reader.
- Extraction model selected separately from answer model; default reader uses structured reasoning prompt in Appendix G.
- ADD/NONE-only policy converts proposed UPDATE to ADD and DELETE to NONE.

**Covers:** D.3.8 Mem0

## Mem0: execution settings
- General local evaluation uses Mem0 2.0.11 (including MEME store for evidence analyses); classic mutation audit and ADD/NONE intervention use Mem0 1.0.11.
- Five conversation workers and five search workers; five-message Add batches (two for MemoryAgentBench); 8,000-character per-message limit.
- Writes sequential within a conversation; sharded config uses separate on-disk Qdrant and SQLite files per conversation.
- Model requests: 60-second timeout, no HTTP-client retries; failed ingestion stages retryable; timeout-triggered splitting can subdivide a batch.

**Covers:** D.3.8 Execution settings

## Memora: construction, retrieval, execution
- Stored memory values separated from indexed primary abstractions and cue anchors, linking compact retrieval representations to factual/episodic content [53]; per-conversation isolated store.
- Messages grouped by session and segmented before extraction with source attribution; MemoryAgentBench skips segmentation and ingests prepared source chunks directly.
- Search: prompted-policy retriever with at most five steps; cue indexing, BM25 hybrid search, episodic memory enabled; top-20 output before applicable temporal processing.
- Reader receives each factual memory's value and history plus linked episodic memories; separate 100,000-token answer-context cap; combines Memora management pipeline with shared reader.
- Workers: 10 ingestion, 10 search, plus separate 2-segmentation limit; resumed runs can reduce concurrency; isolated Chroma persistent directory per conversation.
- LLM-based segmentation determines ordinary ingestion units; two-message batch for non-LLM segmentation; MemoryAgentBench ingests one prepared chunk at a time.
- Extraction inputs bounded to 10,000 characters, recursively splittable to 1,000 characters after output-length failures; 600-second timeout with three retries; seed 42, zero temperature.

**Covers:** D.3.9 Memora

## Full-context
> "Full-context omits both memory transformation and retrieval: the reader receives the visible chronological history directly, filtered by question date when supplied, under the bounded-history policy in Appendix B.3."

- No memory transformation or vector index; history preparation uses four workers and 10 answer workers; limits and truncation apply only to direct evaluation.

**Covers:** D.3.10 Full-context

## Experimental controls
- Save reader context, answer, and score per question to distinguish retrieval, generation, and judging changes under Appendix A conditions.
- Complete evaluation requires expected question count and unique identifier linking question to context/answer/judgments; for MEME, evidence must respect question phase.
- Falling back to dense ordering omits reranking; changing chunking/embeddings requires rebuilt index; interpreting a score requires dataset version, model identities, settings, and source-specific exclusions.

**Covers:** D.4 Experimental controls

## Scoring and benchmark-level summaries
- LoCoMo averages correctness over 1,540 included questions and specified judge repetitions; LongMemEval averages over 500 examples; MEME is macro-average of six task scores; PersonaMem-v2 is question-weighted multiple-choice accuracy over 5,000 questions.
- MemoryAgentBench first computes source scores then four capability scores; Test-Time Learning averages five ICL source scores before combining with ReDial:
> "TTL = 1/2 ReDial + 1/5 sum_{j=1}^{5} ICL_j, Overall = (AR + TTL + LRU + CR) / 4. (6)"
- Accurate Retrieval, Long-Range Understanding, and Conflict Resolution average constituent source scores; flat averages would assign different weights; full-benchmark results require complete source coverage.

**Covers:** D.5 Scoring and benchmark-level summaries

## Latency measurement
- Sequential-ingestion: records each message's ingestion duration; BEAM comparison covers complete runs over same 1,710-message conversation; cumulative Add time sums message-level durations.
- Concurrency one for conversation-level and outer ingestion; each single-message Add finishes before next starts; native internal parallelism unchanged.
- MemMachine timer includes semantic-ingestion readiness barrier polled every second with one-hour timeout; sequential-run config triggers semantic ingestion after one message rather than multi-message batch.
- MEME latency experiment: Add-to-ready and Search over 10 conversations and 110 questions, outer conversation and search concurrency one; MemOS uses synchronous Add; MemMachine readiness is empty pending-ingestion queue rather than ordinary fixed post-Add wait.
- Total latency sums unrounded Add-to-ready and Search times, excluding outside overhead; displayed entries rounded independently; neither timing experiment includes reader generation or evaluation.
- Wall-clock time includes local compute/storage, API-service latency, network, retries; comparison influenced by readiness rules, internal parallelism, CPU/memory/disk/container resources, and endpoint load.

**Covers:** D.6 Latency measurement

## Computational environment
- All experiments orchestrated on same local machine; evaluation processes, local stores, self-hosted MemOS and MemMachine services ran there; LLM/embedding/reranking via API endpoints.
- Hardware: Intel Core i9-13900HX (24 physical, 32 logical), 16 GiB RAM, NVIDIA GeForce RTX 5070 Ti Laptop GPU (~12 GB), 1 TB YMTC PC411 NVMe SSD; 64-bit Windows 11 Home build 26200, NVIDIA driver 581.29; GPU accelerates enabled local ops, notably MemU exact item-similarity search.
- Software: incompatible-dependency methods in separate environments; general eval uses Python 3.12, PyTorch 2.9.1 with CUDA 12.8; MemU uses Python 3.13, MemU 1.5.1, PostgreSQL+pgvector, PyTorch exact search rather than FAISS-GPU; SimpleMem uses Python 3.12, OpenAI client 2.3.0, LanceDB 0.25.3, PyArrow 22.0.0, pylance 0.39.0 with API embeddings; Memora uses Chroma + BM25.
- Mem0 mutation audit/ADD/NONE uses 1.0.11 vs MEME evidence store 2.0.11; MemOS/MemMachine as local Docker services.

**Covers:** D.7 Computational environment

## Review of prior RAG evaluations: scope and comparison setup
- Appendix reviews raw and naive RAG baselines in prior studies; weak baseline configs may partly explain reported poor RAG performance, motivating stronger retrieval controls.
- Scope: examines overly large chunks, overly low top-k, absent reranking relative to RAW-RAG; examines independently evaluated raw/naive RAG studies plus public RAG config accompanying Memobase's LoCoMo evaluation (config only).
- Table 34 setup: "Too large" and "too low" diagnose coarse granularity and restricted coverage; "Not reported" is a reporting gap; scores are LLM-judge accuracies on 0–100 scale, not directly comparable across studies due to different readers/prompts/question sets/budgets/scoring.

**Covers:** E Review of Prior RAG Evaluations through E.2 header / Table 34 caption
