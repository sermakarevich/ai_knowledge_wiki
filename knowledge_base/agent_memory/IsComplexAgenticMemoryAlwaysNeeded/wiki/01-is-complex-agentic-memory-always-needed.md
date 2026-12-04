> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Is Complex Agentic Memory Always Needed?
**In one sentence:** A naive RAW-RAG baseline using dense retrieval plus reranking over raw conversation history ranks first in six of seven benchmark–model settings and challenges whether complex agentic-memory operations are necessary for the evaluated conversation tasks.
## Key points
- The paper asks whether complex agentic-memory operations — mutation, structural organization, or learned retrieval strategies — are always necessary for long-term conversation understanding.
- It studies RAW-RAG, described as a naive RAG baseline that uses dense retrieval and reranking over raw history to supply evidence to a reader LLM.
- Evaluation spans four benchmarks named in the chunk: LoCoMo, LongMemEval, MEME, and MemoryAgentBench.
- RAW-RAG ranks first among the compared memory systems in six of seven benchmark–model settings.
- RAW-RAG outperforms the strongest compared agentic memory system by 0.13–5.53 points.
- Evidence analysis finds that higher coverage of necessary evidence can offset lower utilization.
- Useful evidence is defined to include both answer values and the relations and dependency paths needed to derive them.
- Even complete access to transformed memory stores leaves an accuracy gap relative to raw evidence, supporting the claim that preserving raw information matters.
---
## Paper framing and abstract
**Covers:** Title, authors, abstract; Figure 1 caption

The chunk contains the paper title, author list, abstract text, and a garbled Figure 1 body with a legible caption.

Verbatim central question and claim:

> "LLM memory is widely used in long-term conversation understanding. Agentic memory systems often use mutation, structural organization, learned retrieval strategies, or other complex operations. Is this complexity always necessary?"

> "We study RAW-RAG, a naive RAG baseline using dense retrieval and reranking over raw history to supply evidence to a reader LLM."

> "These findings challenge the necessity of complex agentic memory for the evaluated conversation tasks and establish naive RAG as an essential baseline."

Bibliographic details present in the chunk:

| Field | Value from chunk |
|---|---|
| Title | Is Complex Agentic Memory Always Needed? Naive RAG Is Stronger Than We Thought |
| Authors | Zhengye Bao, Shengtao Zhang, Haokai Zhang, Shiqi Lou, Muning Wen, Minnan Luo (chunk notes equal-contribution and corresponding-author marks) |
| arXiv ID | arXiv:2610.30755v1 [cs.AI] 22 Oct 2026 |
| Code link | https://github.com/Litmeb/RAW-RAG |

## Figure 1 — accuracy and ingestion cost
**Covers:** Figure 1 caption and garbled figure body

Figure caption, verbatim:

> "Figure 1 | Strong accuracy with low ingestion cost. Left: accuracy across seven benchmark–model settings, with sector-wise truncated linear scales. Right: cumulative sequential ingestion time on BEAM-1M."

The OCR body of Figure 1 in the chunk is garbled (fragmented accuracy values and ingestion-time labels such as BEAM-1M context-length text are not reliably readable), so no exact per-setting accuracy numbers or per-system ingestion times are reported here beyond the caption's description and the abstract's 0.13–5.53-point margin.
