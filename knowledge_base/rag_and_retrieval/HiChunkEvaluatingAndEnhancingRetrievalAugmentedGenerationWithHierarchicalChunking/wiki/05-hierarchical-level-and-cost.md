[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Effect of Maximum Hierarchical Level (HiChunk)
**In one sentence:** Capping HiChunk's document-structure depth at L1 hurts Auto-Merge retrieval because L1 chunks are too coarse, while evidence recall improves from L1 to L3 and then plateaus, showing that three levels of hierarchy capture most of the benefit.
## Key points
- The ablation varies the maximum hierarchical level from L1 to L4, with LA meaning no limit on maximum level.
- The reported metric for this ablation is evidence recall, measured under different maximum-level settings.
- Results are shown in Figure 4, measured on HiCBench (T1 and T2).
- Auto-Merge retrieval degrades RAG performance in the L1 setting because L1 chunks have overly coarse-grained semantics.
- Evidence recall gradually improves as the maximum level increases from 1 to 3.
- Beyond L3, evidence recall remains largely unchanged through L4 and LA.
- The authors conclude this highlights the importance of document hierarchical structure for enhancing RAG systems.
- Figure 4 in the chunk is garbled in text extraction, so no exact evidence-recall values per L1/L2/L3/L4/LA can be quoted from this chunk.
---
## Setup: L1–L4 and LA
**Covers:** Section 5.7, setup sentences

> "In this section, we examine the impact of limiting the maximum hierarchical level of document structure obtained by HiChunk. The maximum level ranges from 1 to 4, denoted as L1 to L4, while LA represents no limitation on the maximum level. We measure the evidence recall metric on different settings."

## Finding: L1 degrades Auto-Merge, L1→L3 improves, then plateaus
**Covers:** Section 5.7, results sentences

> "As shown in Figure 4. This result reveals that the Auto-Merge retrieval algorithm degrades the performance of RAG system in the L1 setting due to the overly coarse-grained semantics of L1 chunks."

> "As the maximum level increases from 1 to 3, the evidence recall metric also gradually improves and remains largely unchanged thereafter."

> "These findings highlight the importance of document hierarchical structure for enchancing RAG systems."

## Evidence: Figure 4
**Covers:** Section 5.7, Figure 4 caption and extracted axes

> "Figure 4. Evidence recall metric across different maximum level on HiCBench(T1 and T2 )."

The extracted figure text lists levels "L1 L2 L3 L4 LA" and model labels "Llama3.1-8b", "Qwen3-8b/32b" / "Qwen3-8b" / "Qwen3-32b" with metric headers "Evidence Recall", "Rouge", "Fact-Cov", but the numeric curves are not recoverable from this chunk's text extraction, so no per-level values are stated here.
