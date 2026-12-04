[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# PersonaMem-v2 Data and Tasks
**In one sentence:** PersonaMem-v2 evaluates personalization with 5,000 multiple-choice questions over 32k chat histories across nine scenario types, asking which response fits the user's preferences and circumstances from past interactions, under a shared ingest–retrieve–generate–score workflow with system-specific stores and temporal-visibility rules.
## Key points
- Supplementary evaluation uses the PersonaMem-v2 text benchmark with 32k chat histories and 5,000 multiple-choice questions pairing a personalized request with candidate responses.
- Nine scenario types are covered: consultation, personal email, translation, professional email, creative writing, professional writing, knowledge query, social media, and chat.
- The capability tested is whether a response fits the user's preferences and circumstances from past interactions, where preference attribution and updates select among plausible responses.
- Questions sharing the same 32k history share a memory store; system-role persona messages are excluded while user and assistant turns are included.
- Persona names may appear as speaker labels but full persona profiles are excluded from RAW-RAG's memory evidence; accuracy is exact agreement between selected and reference letters.
- Preference annotations and reference snippets are reserved for evaluation, and option order with corresponding answer letters must remain fixed across compared runs (Table 18).
- Each experiment separates four operations — ingesting history, retrieving evidence, generating an answer, and scoring — with histories preserving speaker attribution and available dates and references used only for evaluation and stated diagnostic controls.
- Where supported, retrieval uses the question date to exclude later memories via larger-candidate retrieval then timestamp filtering and final budget, keeping unknown-timestamp memories by default; EMem has explicit question-date-scoped indexing while timestamp filtering alone does not establish temporal validity for revised or undated items.
---
## D.1.5. PersonaMem-v2 data and tasks
**Covers:** D.1.5 (PersonaMem-v2 text benchmark, 32k histories, 5,000 MCQs; nine scenarios; multiple-choice evaluation condition, Table 18)

> "Our supplementary evaluation uses the PersonaMem-v2 text benchmark [14] and 32k chat histories, with 5,000 multiple-choice questions."

| Aspect | Detail from chunk |
|---|---|
| Benchmark | PersonaMem-v2 text benchmark [14] |
| Histories | 32k chat histories |
| Questions | 5,000 multiple-choice questions |
| Input | Personalized user request paired with candidate responses |
| Scenario types (9) | consultation, personal email, translation, professional email, creative writing, professional writing, knowledge query, social media, chat |
| Capability requirement | Whether a response fits the user's preferences and circumstances from past interactions; "Preference attribution and updates can determine which plausible response is appropriate" |
| Shared store | Questions referring to the same 32k history share a memory store |
| Ingested dialogue | System-role persona messages excluded; user and assistant turns included |
| Persona info | Persona name can appear as speaker label; full persona profiles excluded from RAW-RAG's memory evidence |
| Reader input | Question plus lettered response options |
| Metric | Accuracy = exact agreement between selected and reference letters |
| Reserved for evaluation | Preference annotations and reference snippets |
| Comparability rule | "Option order and the corresponding answer letters must remain fixed across compared runs" |
| Results | "Table 18 reports the results under this multiple-choice evaluation condition" |

## D.1.6. BEAM ingestion workload
**Covers:** D.1.6 (BEAM scaling-study conversation; ingestion throughput measurement)

- BEAM [43] supplies the long conversation used for the scaling study: one ordered, 1,710-message conversation approaching one million tokens.
- Each message is added before the next timed Add operation begins.
- BEAM is used solely to measure ingestion throughput, readiness cost, and persistence under a growing history.

## D.2. Evaluation workflow
**Covers:** D.2 (four operations; temporal visibility; comparison scope in Appendix A)

- Four separated operations: ingesting the available history, retrieving evidence for a question, generating an answer, and scoring that answer.
- Histories preserve speaker attribution and available dates; questions and reference answers remain separate from memory construction.
- References are used only for evaluation and the explicitly identified diagnostic controls.
- Each system uses its own memory construction and retrieval procedure; selected evidence is presented to a reader under the stated prompt condition and scored per benchmark.
- Configurations specify system-specific memory units, speaker scope, and retrieval budgets; comparison scope summarized in Appendix A.
- Temporal visibility: where supported, retrieval uses the question date to exclude later memories; several systems retrieve a larger candidate set, filter by timestamp, then apply final evidence budget; memories with unknown timestamps kept by default.
- A transformed item can combine evidence from multiple times; EMem has explicit question-date-scoped indexing for applicable datasets, while oracle analyses use specified phase-visible sources or snapshots.
- "Timestamp filtering alone does not establish temporal validity for revised memories or undated semantic features; their visibility also depends on how each system constructs and updates its store."

## D.3. Baseline configurations (execution frame)
**Covers:** D.3–D.3.7 (shared answer stage; RAW-RAG, EverMemOS, MemOS, EMem/EMem-G, SimpleMem, MemU, MemMachine construction/retrieval/execution)

- Shared answer stage defaults to 50 concurrent requests unless a method or run overrides it; concurrency is a configured upper bound; conversation-level ingestion, concurrent queries, and internal model calls are different parallelism levels.
- RAW-RAG (D.3.1): representation, retrieval/reranking, evidence assembly, and query construction in Appendix B; default limits two concurrent indexing conversations, eight search requests, 50 answer requests; embeddings in batches of 128; local index per conversation.
- EverMemOS (D.3.2): MemCells segmented units with episodic representations, atomic facts, lexical + embedding indices, incremental profile extraction; retrieval combines lexical/semantic search with query refinement and sufficiency checks, default 10 results as subject–episode blocks; extraction concurrency 20, atomic-fact concurrency 20, five concurrent embedding batches, agentic retrieval 20 concurrent questions, native response 50.
- MemOS (D.3.3): fine-grained extraction, wait per ingestion step; top-20 text memories/preferences via fine search mode with reranking and MMR dedup; two-speaker case writes/searches separate speaker perspectives; MemoryAgentBench uses context-scoped identity; ICL adds up to five lexical-overlap label-mapping chunks; locally hosted MemOS 2.0.23 with 10 conversation workers, 10 concurrent searches, Add batches of 10 (six for LongMemEval, two for MemoryAgentBench), 0.1-s interval, Qdrant 1.15.3 and Neo4j 5.26.6 (5.26.4 fallback).
- EMem and EMem-G (D.3.4): elementary discourse units (EDUs) via contextual extraction without further context generation; session/turn structure preserved; date-scoped prefix stores possible; EMem without personalized PageRank vs EMem-G with graph propagation; default QA budget 10 (20 for MEME and MemoryAgentBench); session documents fallback when EDUs unavailable; ICL prepends up to five lexical-overlap raw demonstration chunks; sequential conversation processing, up to 50 in-flight requests, embedding batches up to 256, answer generation up to 32 workers, seed 42.
- SimpleMem (D.3.5, LoCoMo direct evaluation): timestamped 40-message windows with two-message overlap per conversation store including final partial window; semantic/keyword/structured channels with budgets 25/5/5, planning enabled, up to two reflection rounds, at most 20 entries in merged native order with factual restatement + timestamp; two concurrent ingest conversations, four query workers, three channel workers, per-conversation LanceDB, 600-s search timeout with two attempts, shared reader 100,000-token cap.
- MemU (D.3.6, v1.5.1): profile/event/knowledge/behavior items, each conversation as separate user history ingested in order; intention routing + sufficiency checks within same conversation; result cap 20 (10 for MemoryAgentBench); five concurrent ingest conversations preserving per-conversation write order, batches up to 128 messages (one per resource), PostgreSQL + pgvector, up to eight questions per search batch, conversation-scoped GPU item index with 512-item load batches.
- MemMachine (D.3.7, partial in chunk): source-grounded episodic + extracted semantic memory, isolated per-conversation store with both types enabled; semantic extraction may continue after message ingestion, so ingestion completion and retrieval readiness are distinct timing boundaries.
