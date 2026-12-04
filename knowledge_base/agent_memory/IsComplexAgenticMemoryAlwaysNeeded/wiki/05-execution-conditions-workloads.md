> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Why RAW-RAG Is Enough: Coverage, Path Preservation, and Ingestion
**In one sentence:** RAW-RAG performs strongly because it supplies sufficient evidence most often, preserves answer values plus the temporal/dependency paths needed to use them, and retains raw content that recovers closest to the raw-evidence ceiling, offsetting its less-than-best conditional utilization.
## Key points
- RAW-RAG achieves the highest coverage on both benchmarks: 45.29% and 76.35%, offsetting less-than-best conditional utilization to explain its strong performance.
- On MemoryAgentBench coverage spans 19.07–45.29% while utilization spans only 80.00–89.71%; on MEME coverage varies by 40.66 points versus 21.04 for utilization, so systems differ more in supplying evidence than in answering once supplied.
- On MEME tracking and cascade after-state questions, RAW-RAG achieves the highest conditional path coverage P(path | result) of 62.34%, followed by MemMachine at 56.70%, while MemU reaches only 9.62%.
- The complete-store oracle improves all seven systems, but source-preserving RAW-RAG (57.54%) and MemMachine (57.46%) recover closest to the raw-evidence control (61.60%), with gaps of −4.06 and −4.14 points.
- Access to complete transformed stores leaves substantially larger deficits (e.g. MemU 31.07%, gap −30.54; Mem0 32.26%, gap −29.34), and removing the packing ceiling still leaves all seven stores 7.58–29.38 points below raw evidence with all paired 95% intervals excluding zero.
- Across four benchmarks RAW-RAG ranks first among compared memory systems in six of seven benchmark–model settings, challenging the need for complex agentic memory in the evaluated conversation tasks.
- Evidence is limited to offline conversation on public benchmarks and does not establish interactive, multimodal, or broader operational performance; raw-history approaches also raise storage and privacy concerns.
---
## 5. Why Is RAW-RAG Enough in Most Cases?
Whether RAW-RAG performs well by supplying better evidence or by using evidence more effectively matters because improving the reader cannot reliably compensate for missing evidence, while broader retrieval may not resolve reasoning errors. Coverage (fraction of questions with sufficient retrieved evidence) is assessed by an LLM judge on MemoryAgentBench and task-specific deterministic checks on MEME; utilization is answer accuracy conditional on sufficient evidence.
## 5.1. RAW-RAG offsets lower utilization with high coverage
Tables 7 and 8 show RAW-RAG achieves the highest coverage on both benchmarks: 45.29% and 76.35%. Conditioning on coverage separates evidence availability from answer generation, although the system-specific question sets preclude a controlled comparison of readers.

> Finding 1
> Evidence access is a major bottleneck: RAW-RAG supplies sufficient evidence more often, helping offset lower conditional reader utilization.
## 5.2. Raw history preserves the paths needed for reasoning
Raw history preserves not only answer values but also the order and dependencies that make one value current. On MEME tracking and cascade after-state questions, an LLM jointly assesses result coverage (required answer values) and path coverage (those values plus chronological order or linked dependency rules and upstream triggers). Table 9 reports P(path | result): the fraction of result-covered questions whose contexts also contain a complete supporting path.

| System | Result (%) | Path (%) | P(path \| result) (%) |
|---|---|---|---|
| MemU [31] | 59.09 | 5.68 | 9.62 |
| MemOS [21] | 88.26 | 21.21 | 24.03 |
| Mem0 [4] | 81.06 | 38.64 | 47.66 |
| EMem [59] | 76.52 | 37.88 | 49.50 |
| EverMemOS [10] | 78.03 | 39.02 | 50.00 |
| MemMachine [49] | 84.85 | 48.11 | 56.70 |
| RAW-RAG | 90.53 | 56.44 | 62.34 |

> Finding 2
> RAW-RAG is most useful when it preserves both answer values and the temporal or dependency relations needed to derive them.
## 5.3. Preserving raw evidence supports downstream recovery
Gaps may arise because information remains in memory but escapes retrieval, or because it was discarded or distorted by ingestion-time processing such as replacing passages with extracted facts or compressed summaries. Three MEME conditions are compared: Native (ordinary retrieval and readout), complete-store oracle (gold-informed selection over all exported phase-visible memories), and raw-evidence control (original annotated support sessions using the same gold information); both controls share a value-free task policy and 5,000-token packing budget.

| Condition (GPT-4o-mini MEME) | Accuracy (%) | Gap to raw (%) |
|---|---|---|
| Raw evidence | 61.60 | — |
| RAW-RAG complete store | 57.54 | −4.06 |
| MemMachine complete store | 57.46 | −4.14 |
| EverMemOS complete store | 51.59 | −10.01 |
| EMem complete store | 48.36 | −13.24 |
| MemOS complete store | 45.12 | −16.48 |
| Mem0 complete store | 32.26 | −29.34 |
| MemU complete store | 31.07 | −30.54 |

The residual gap is not a pure measure of ingestion information loss: even RAW-RAG falls short, and evidence assembly and positional effects such as lost in the middle may also contribute.

> Finding 3
> Preserving information during ingestion matters for downstream recovery: information discarded or distorted during ingestion is difficult to recover through retrieval alone.
## 6. Limitations and Conclusion
### 6.1. Limitations and future work
Evidence is limited to offline conversation on public benchmarks. Future work should evaluate more models on longer histories with explicit privacy and deletion constraints, identify when structured or compressed memories beat raw retrieval on accuracy/latency/cost trade-offs, and test whether explicit state maintenance benefits weaker readers or reduces repeated reasoning across queries.
### 6.2. Conclusion
> "Is agentic memory management always needed for long-term conversation understanding? Across four benchmarks, RAW-RAG, a naive baseline using dense retrieval and reranking over raw history, ranks first among the compared memory systems in six of seven benchmark–model settings."

Useful evidence includes not only answer values but also supporting relations and dependency paths, and even complete access to transformed stores does not close the gap to raw evidence. Improved agentic memory systems should demonstrate gains over a well-specified naive RAG baseline and establish what the added complexity contributes. On these workloads, RAW-RAG combines competitive accuracy with lower ingestion and combined ingestion–retrieval costs.
**Covers:** Sections 5–6.2 (5. Why RAW-RAG Is Enough through Limitations and Conclusion)
