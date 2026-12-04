[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# System N/C/R/C Metrics, Cap-Removal Diagnostic, and RAW-RAG Method Details
**In one sentence:** Complete-store diagnostic scores still trail the raw control for all GPT-4o-mini stores, removing the 5,000-token evidence cap does not close that residual gap, and the chunk then details filter sensitivity, scoring alignment, oracle settings, efficiency costs, and the RAW-RAG indexing/retrieval pipeline.
## Key points
- In the N/C/R/C table with GPT-4o-mini (R = 61.60%), every C − N interval is positive and every R − C interval excludes zero, with e.g. EverMemOS N 21.57% / C 51.59% / +30.02 [26.53, 33.47] / +10.01 [6.17, 13.87] and RAW-RAG N 39.30% / C 57.54% / +18.24 [14.78, 21.65] / +4.06 [0.74, 7.50].
- Removing the 5,000-token cap (C∞ vs C5k) changes almost nothing: only MemMachine's C∞ − C5k interval excludes zero at −3.44 [−6.49, −0.37], while the other six stores' intervals include zero.
- MemMachine's mean assembled evidence grows from 4,982.8 to 29,459.7 tokens after cap removal, with no context-window failures, and its uncapped ER/Agg/Tr/Del/Cas/Abs scores are 95.00, 50.00, 55.00, 61.00, 46.95, and 16.15% respectively.
- On the subset whose reader evidence changes, MemU improves by 2.70 points [0.30, 5.23] whereas MemMachine declines by 3.46 points [−6.49, −0.40], and every raw-minus-uncapped-store (R − C∞) interval remains positive, so the residual gap "cannot be attributed solely to the nominal packing ceiling."
- Content-filter sensitivity: excluding the union of filtered questions and paired before/after questions (12 questions total, leaving 687 after-phase questions) moves MemMachine 57.46% to 54.85% (−2.61 [−5.56, +0.36]) and RAW-RAG 57.54% to 54.68% (−2.86 [−6.92, +1.28]) with raw control 61.53%, and all seven cap-removal intervals then include zero.
- Source-oracle comparison with GPT-4o-mini gives Overall 50.50% for the answer-location oracle (ER 98, Agg 47, Tr 81, Del 39, Cas 1.83, Abs 36.15) versus 61.60% for the gold-informed raw control (ER 94, Agg 52, Tr 69, Del 92, Cas 34.15, Abs 28.46).
- Efficiency on 11 non-conflict MemoryAgentBench sources: RAW-RAG uses 0 LLM calls / 0 tokens / 272.6 s Add + 445.8 s Search = 718.4 s Total, versus atomic facts 40,248 calls / 46.3M tokens / 31,673.8 s, raw summary 32,144 calls / 21.6M / 10,327.5 s, and graph-expanded 33,748 calls / 109.3M / 15,599.6 s.
- RAW-RAG pipeline: token windows of length 256 with stride 224 (GPT-4 tokenizer), retrieval as Top-128 cosine candidate set Dq then Top-15 reranked evidence Sq, with MEME in source order plus 32k distractor tokens and MemoryAgentBench fact-consolidation sources using one complete message per chunk.
---
## N/C/R/C table (Table 29 context)
| System | N | C | R | C − N [95% CI] | R − C [95% CI] |
|---|---|---|---|---|---|
| MemMachine [49] | 37.06 | 57.46 | 61.60 | +20.40 [17.30, 23.40] | +4.14 [0.23, 8.07] |
| EverMemOS [10] | 21.57 | 51.59 | 61.60 | +30.02 [26.53, 33.47] | +10.01 [6.17, 13.87] |
| EMem [59] | 33.84 | 48.36 | 61.60 | +14.52 [10.58, 18.42] | +13.24 [9.27, 17.19] |
| MemOS [21] | 30.24 | 45.12 | 61.60 | +14.88 [11.04, 18.57] | +16.48 [12.76, 20.19] |
| Mem0 [4] | 27.76 | 32.26 | 61.60 | +4.50 [1.75, 7.27] | +29.34 [25.47, 33.10] |
| MemU [31] | 19.87 | 31.07 | 61.60 | +11.20 [8.48, 13.93] | +30.54 [27.33, 33.73] |
| RAW-RAG | 39.30 | 57.54 | 61.60 | +18.24 [14.78, 21.65] | +4.06 [0.74, 7.50] |

Quoted context: "All R − C intervals in Table 29 exclude zero; Appendix C.5 discusses limitations."

## Effect of removing the 5,000-token cap (Table 30)
Table caption in chunk: "Effect of removing the 5,000-token evidence cap in the MEME complete-store diagnostic with GPT-4o-mini. C5k and C∞ are capped and uncapped six-task macro-accuracies (%); R is the shared raw control."

| Condition | Affected | Dropped | C5k | C∞ | C∞ − C5k [95% CI] | R − C∞ [95% CI] |
|---|---|---|---|---|---|---|
| Raw control | 0 | 0.00% | 61.60 | 61.60 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] |
| MemMachine [49] | 1,172 | 83.39% | 57.46 | 54.02 | −3.44 [−6.49, −0.37] | +7.58 [+3.03, +12.15] |
| Mem0 [4] | 62 | 1.45% | 32.26 | 32.22 | −0.04 [−1.04, +0.96] | +29.38 [+25.58, +33.18] |
| MemOS [21] | 408 | 12.79% | 45.12 | 44.58 | −0.53 [−1.60, +0.44] | +17.02 [+13.22, +20.80] |
| MemU [31] | 604 | 63.07% | 31.07 | 32.55 | +1.49 [−0.33, +3.28] | +29.05 [+25.77, +32.36] |
| EMem [59] | 171 | 26.33% | 48.36 | 48.19 | −0.17 [−0.83, +0.50] | +13.41 [+9.53, +17.20] |
| EverMemOS [10] | 920 | 65.77% | 51.59 | 51.19 | −0.40 [−2.67, +1.82] | +10.42 [+6.54, +14.39] |
| RAW-RAG | 1,188 | 84.59% | 57.54 | 53.85 | −3.69 [−7.92, +0.55] | +7.76 [+3.12, +12.46] |

Verbatim findings: "MemMachine's mean assembled evidence grows from 4,982.8 to 29,459.7 tokens, with no context-window failures." / "Its uncapped ER, Agg, Tr, Del, Cas, and Abs scores are 95.00, 50.00, 55.00, 61.00, 46.95, and 16.15%, respectively." / "On the subset whose reader evidence changes, MemU improves by 2.70 points [0.30, 5.23], whereas MemMachine declines by 3.46 points [−6.49, −0.40]; the other subset intervals include zero." / "Every raw-minus-uncapped-store interval remains positive." / "The residual gap in Table 29 therefore cannot be attributed solely to the nominal packing ceiling."

## Content-filter sensitivity
- "The full results count nine content-filtered reader responses for RAW-RAG and seven for MemMachine as empty, incorrect answers."
- Sensitivity check excludes "the union of filtered questions and their paired before/after questions used in gating from every condition: 12 questions in total, leaving 687 after-phase questions."
- "On this common subset, MemMachine changes from 57.46% to 54.85%, or −2.61 points [−5.56, +0.36], and RAW-RAG changes from 57.54% to 54.68%, or −2.86 points [−6.92, +1.28]; the raw control is 61.53%."
- "All seven cap-removal intervals now include zero. Thus MemMachine's negative full-set interval is sensitive to provider filtering."

## Condition alignment
- "Table 29 uses the same Native conditions as Figure 5."
- "RAG Native averages three judge decisions per answer (39.30%); the first decision alone gives 39.80%."
- "EMem, EverMemOS, and MemMachine Native answers are scored with GPT-4o."
- "Each C − N comparison pairs question-level scores from the stated Native condition with its complete-store condition."
- "Mem0 uses the local memory system (27.76%); its cloud counterpart scores 29.12%."
- "MemOS uses fine-grained extraction. MemU uses local item-only memory (Appendix D.3)."

## Source-oracle comparisons (Table 31)
Table caption in chunk: "MEME accuracy (%) with GPT-4o-mini under two raw-source oracle configurations that differ in evidence selection, context assembly, and reader instructions. ER denotes exact recall; Agg, aggregation; Tr, tracking; Del, deletion; Cas, cascade; Abs, invalidation requiring abstention. Overall is the six-task macro-average."

| Raw-source setting | ER | Agg | Tr | Del | Cas | Abs | Overall |
|---|---|---|---|---|---|---|---|
| Answer-location oracle | 98 | 47 | 81 | 39 | 1.83 | 36.15 | 50.50 |
| Gold-informed raw control | 94 | 52 | 69 | 92 | 34.15 | 28.46 | 61.60 |

Quoted context: "Table 31 compares the two GPT-4o-mini raw-source conditions defined in Appendix C.5. Their selection, packing, and reader instructions differ, and their score difference reflects these combined changes."

## Efficiency and scalability (Table 32)
Table caption in chunk: "LLM usage and elapsed time for RAW-RAG and its memory-management variants on the 11 MemoryAgentBench sources outside Conflict Resolution. Calls counts LLM requests; Prompt, Compl. (completion), and Tokens report input, output, and total tokens in millions (M). Add and Search measure ingestion and retrieval time; Total is their sum."

| Configuration | Calls | Prompt (M) | Compl. (M) | Tokens (M) | Add (s) | Search (s) | Total (s) |
|---|---|---|---|---|---|---|---|
| Atomic facts | 40,248 | 24.0 | 22.3 | 46.3 | 28,837.0 | 2,836.8 | 31,673.8 |
| Raw summary | 32,144 | 14.8 | 6.8 | 21.6 | 8,804.4 | 1,523.1 | 10,327.5 |
| Graph-expanded | 33,748 | 105.7 | 3.7 | 109.3 | 11,506.3 | 4,093.3 | 15,599.6 |
| RAW-RAG | 0 | 0 | 0 | 0 | 272.6 | 445.8 | 718.4 |

Quoted scope: "Table 6 reports Add-to-ready and Search for the same 10-conversation, 110-question MEME slice." / "Figure 1 reports cumulative sequential ingestion over one 1,710-message BEAM-1M conversation." / "Table 32 separately reports the computation and latency of the memory-management additions on the 11 commonly measured non-conflict MemoryAgentBench sources."

## RAW-RAG method details (Appendix B / B.1 / B.2)
- "Let H = (m1, . . . , mT) denote the available history. Each message is represented by its date, speaker, and content; missing dates are marked as unknown."
- "Token windows have length 256 and stride 256 − 32 = 224, measured with the GPT-4 tokenizer."
- Retrieval equations: `Dq = Top128 {cos(e(q), e(c)) : c ∈ chunks(H)}` and `Sq = Top15 r(q,c) : c ∈ Dq`.
- "The index computes cosine similarity within the relevant conversation. The index is fixed after ingestion, and selection uses a fixed top-k budget."
- "Where turn expansion is enabled, each selected window is rendered as the complete source turns that overlap it." / "Repeated turns across selected windows are included in the default configuration."
- "MEME presents the selected chunks in source order after relevance-based selection to preserve temporal progression. We use the condition with 32k tokens of distractor content."
- "MemoryAgentBench disables display-time turn expansion. For its two fact-consolidation sources, each fact is treated as one message, and the index uses one complete message per chunk with no overlap."
- "For RAW-RAG, the retrieval query is the original question or user request supplied by the benchmark."
- Reranker: "The Qwen3 reranker inserts the unchanged query and candidate passage into a relevance-classification template: 'Given a question and a passage, determine if the passage contains information relevant to answering the question.'"

**Covers:** chunk 13-system-n-c-r-c (pp. 29–30 in-chunk markers); Table 29 N/C/R/C + Table 30 cap-removal + filter sensitivity + condition alignment + Table 31 oracles + A.6/Table 32 efficiency + Appendix B/B.1/B.2 RAW-RAG pipeline
