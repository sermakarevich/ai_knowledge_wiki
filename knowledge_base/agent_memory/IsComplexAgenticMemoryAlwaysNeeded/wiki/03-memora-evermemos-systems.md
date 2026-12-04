[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# MEMORA, EverMemOS and Naive RAG Pipelines (RAW-RAG)
**In one sentence:** The chunk contrasts agentic memory pipelines (MEMORA, EverMemOS) with RAW-RAG — a flat dense-retrieval baseline over raw history — and reports Table 3 accuracy where RAW-RAG reaches the column maxima.
## Key points
- Figure 3 compares three pipelines — (a) MEMORA, (b) EverMemOS, (c) RAG (ours) — across build, store, and recall stages.
- Related systems store source episodes alongside derived memories or selectively maintain events and preferences, while concurrent work ReFind preserves raw chat logs with iterative lexical search and session, temporal, context-expansion, and deduplication controls.
- The paper evaluates a fixed dense-retrieval and reranking baseline to isolate evidence access from query-time search control for long-term conversation understanding.
- RAW-RAG indexes source history without LLM-based extraction, summarization, graph construction, or mutation, serializing each conversation with message timestamps and image captions.
- RAW-RAG splits history into 256-token windows with 32-token overlap embedded in a flat index, keeping original window text as reader evidence for semantic matching.
- At query time RAW-RAG embeds the question, retrieves the 128 closest windows by cosine similarity, reranks with a cross-encoder to top-15, and supplies them to the reader which resolves temporal order and state changes.
- In Table 3 RAW-RAG attains the highest overall scores shown: 89.07% and 93.70% on LoCoMo (GPT-4o-mini and GPT-4.1-mini) and 87.53% on LongMemEval (GPT-4.1-mini).
---
## Figure 3 — Pipelines across build, store, and recall
**Covers:** Figure 3 caption and diagram labels

> "Figure 3 | Pipelines of agentic memory systems (EverMemOS and Memora) and naive RAG (RAW-RAG) across build, store, and recall stages."

Diagram elements present in the chunk (OCR order):

- (a) MEMORA: Memory entry, Abstraction 1:1 Value, Cue n:m Cue, Segments, Implicit memory graph, Group-relative policy update sampling G trajectories with rewards, State sₜ with working set frontier, budget, and LLM update / RE-QUERY / EXPAND / STOP logic.
- (b) EverMemOS: Dialogue segment, Episodes (Beijing trip, food preference), MemCell with Foresight / Episode / Atomic facts, MemScenes with Incremental Clustering update, Scene match / Rewrite / Rerank check with Sufficient? yes/no loop, then LLM answer.
- (c) RAG (ours): Dialogue ("I'm going to Beijing next week.", "Really? Will you try the specialist there?", "Sure, maybe I will try some noodles haha."), Dialogue chunks, Flat chunks C1…Cn with Embedding, Vector index, Top-k retrieval, Rerank, then LLM answer.
- Shared recall question example: "What to eat in Beijing?" with trajectories a1 a2 a3, rewards r1…rG, and group-relative advantage A.

## Context — comparison scope
**Covers:** Section 2.1 tail through 2.2

> "source episodes alongside derived memories or selectively maintain events and preferences [18, 22, 34, 42, 49, 52, 55]. Concurrent work studies ReFind, which preserves raw chat logs and gives an agent iterative lexical search with session, temporal, context-expansion, and deduplication controls [20]. We evaluate a fixed dense-retrieval and reranking baseline, isolating evidence access from query-time search control. We compare these systems with naive RAG for long-term conversation understanding and diagnose their evidence-access limitations."

### 2.2. Retrieval-augmented generation
- Retrieval-augmented language models combine external non-parametric memory with a generator [2, 13, 19].
- Lexical and dense retrievers select candidates; late-interaction models and cross-encoders refine ranking [17, 32, 37, 38].
- Structure-aware variants use summaries, graphs, or hierarchies [3, 6, 8, 12, 39].
- Adaptive variants learn when to retrieve and assess evidence or answers [1].
- Long-context and memory-QA studies emphasize evidence selection, granularity, index keys, and temporal cues [11, 14, 15, 25, 27, 43, 50].
- Stated use here: "We use standard dense retrieval and reranking to assess what agentic memory systems add to long-term conversation understanding."

## 3. The RAW-RAG
**Covers:** Section 3, p. 4

> "Our motivation is to test whether agentic memory systems improve long-term conversation understanding beyond retrieval over raw history. RAW-RAG (Figure 3(c)) provides a simple reference, leaving evidence interpretation and state reconstruction to the reader."
> "RAW-RAG indexes source history without LLM-based extraction, summarization, graph construction, or mutation. Each conversation is serialized with message timestamps and image captions, split into 256-token windows with 32-token overlap, and embedded in a flat index. These embeddings support semantic matching while the original window text remains available as reader evidence."

### Query-time procedure
> "At query time, the question is embedded and cosine similarity retrieves the 128 closest windows. A cross-encoder jointly scores each question–window pair for relevance and selects the top 15. The selected evidence is then supplied with the question to the reader, which resolves temporal order and relevant state changes when generating the answer. Top-15 limits the number of selected items. Appendix B specifies the full pipeline."

| Parameter | Value in chunk |
|---|---|
| Serialization | message timestamps + image captions |
| Window | 256 tokens with 32-token overlap |
| Index | flat embedding index, no LLM extraction/summarization/graph/mutation |
| Retrieval | cosine similarity, top-128 windows |
| Rerank | cross-encoder question–window scoring, top-15 |
| Reader | resolves temporal order and state changes |

## Table 3 — LoCoMo and LongMemEval accuracy by question type (%)
**Covers:** Table 3 header and rows, Section 4 header line

> "Table 3 | LoCoMo and LongMemEval accuracy by question type (%). For LongMemEval, S-U., S-A., and S-P. denote single-session user, assistant, and preference; M-S. denotes multi-session; KU. knowledge update; and TR. temporal reasoning. Bold: column maxima excluding Full-context."

| Method | LoCoMo GPT-4o-mini Overall | LoCoMo GPT-4.1-mini Overall | LongMemEval GPT-4.1-mini Overall |
|---|---|---|---|
| Full-context | 72.30 | 80.60 | 65.60 |
| MemU [31] | 61.15 | 66.67 | 38.40 |
| Mem0 [4] | 66.88 | 64.20 | 66.40 |
| A-MEM [54] | 60.84 | 68.83 | 71.60 |
| MemoryOS [16] | 63.64 | 67.60 | 74.40 |
| Nemori [30] | 74.40 | 79.40 | 74.60 |
| RecMem [5] | 72.47 | 81.10 | 76.80 |
| MemOS [21] | 75.80 | 80.76 | 77.80 |
| SimpleMem [23] | 78.25 | 83.87 | 76.87 |
| EMem [59] | 78.00 | 84.20 | 83.00 |
| MemMachine [49] | 88.12 | 91.69 | 74.33 |
| Memora [53] | 80.61 | 86.30 | 87.40 |
| EverMemOS [10] | 86.76 | 93.05 | 83.00 |
| RAW-RAG | 89.07 | 93.70 | 87.53 |

Selected per-type values verbatim from chunk rows:

- Memora [53]: LoCoMo GPT-4o-mini Single 87.08, Multi 69.50, Temp. 79.54, Open 60.07; GPT-4.1-mini Single 91.80, Multi 78.70, Temp. 86.60, Open 59.40; LongMemEval S-U. 98.60, S-A. 78.60, S-P. 83.30, M-S. 78.20, KU. 97.40, TR. 89.50.
- EverMemOS [10]: LoCoMo GPT-4o-mini Single 91.08, Multi 86.17, Temp. 81.93, Open 66.67; GPT-4.1-mini Single 96.67, Multi 91.84, Temp. 89.72, Open 76.04; LongMemEval S-U. 97.14, S-A. 85.71, S-P. 93.33, M-S. 73.68, KU. 89.74, TR. 77.44.
- RAW-RAG: LoCoMo GPT-4o-mini Single 94.57, Multi 85.93, Temp. 82.04, Open 73.61; GPT-4.1-mini Single 96.79, Multi 92.32, Temp. 90.86, Open 80.21; LongMemEval S-U. 100.00, S-A. 98.21, S-P. 100.00, M-S. 77.69, KU. 91.03, TR. 81.45.

> "4. RAG Is Stronger Than We Thought This section presents our experiments evaluating RAW-RAG against agentic memory systems, including benchmark comparisons, ablations, and efficiency."

**Covers:** Figure 3 through Section 4 header line (chunk pp. 3–4, Sections 2.1 tail, 2.2, 3, Table 3, Section 4 first sentence)
