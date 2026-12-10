[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Chunking Methods Taxonomy and Methodology
**In one sentence:** Foundational, semantic/LLM-based, adaptive, clustering-based, and structural chunkers trade semantic coherence for computational cost, and the paper evaluates seven representative methods under a unified retrieval plus end-to-end RAG protocol with explicit time and configuration limits.
## Key points
- Foundational strategies rely only on surface features (character count, punctuation): Fixed-size Chunking uses predetermined lengths with overlapping windows but fragments semantic dependencies [2].
- Sentence/Paragraph Splitting preserves linguistic units but yields widely varying chunk sizes that can limit context for embedding models.
- Recursive Character Splitting iteratively splits oversized segments via a separator hierarchy (paragraphs, lines, spaces), preserving coherence when possible; EDTS instead sets boundaries by lexical homogeneity via information entropy [27].
- Semantic Chunking aligns chunks with topic transitions by detecting similarity drops between consecutive sentences, but incurs high cost and threshold-selection challenges [12].
- LLM-based chunkers (LumberChunker [6], Propositions [3], Pseudo-Instruction [30], HiChunk [17], LGMGC, Meta-Chunking [33]) improve semantic integrity — e.g., LumberChunker beats Semantic, Recursive, and Proposition-Level Chunking on GutenQA — at high computational cost and mostly narrative-text suitability.
- Adaptive (MoG [35], MoC [32]) and clustering-based (Sequential HAC [20], Max-Min [14]) methods avoid a single fixed strategy by routing across granularities/models or by merging/grouping semantically similar adjacent sentences under coherence constraints.
- Structural/contextual alternatives use layout (AutoChunker [10], cAST [31], S2 [25]) or embedding-level context: Late Chunking [8] encodes the whole document with a long-context model, then pools token embeddings within computed chunk boundaries instead of adding context text.
- Evaluation protocol: 7 methods (Fixed Size, TextTiling, Recursive Semantic, Sequential HAC, Max Min, GraphSeg, Lumberchunker) with original defaults (Fixed-Size 512/overlap 50; Lumberchunker via GPT-OSS-20B), TextTiling sentence-aligned, 48-hour per-method chunking limit, bge-m3 retrieval + bge-reranker-v2-m3 rerank, top-5 chunks capped at 4,000 tokens into GPT-OSS-20B generation judged by GPT-OSS-20B on a 1–5 Likert scale.
---
## Foundational and surface-level strategies
**Covers:** Section 2, foundational paragraph (Fixed-size, Sentence/Paragraph, Recursive, EDTS, Semantic Chunking)

| Method | Mechanism (per chunk) | Limitation / cost (per chunk) |
|---|---|---|
| Fixed-size Chunking | Predetermined-length segments, often with overlapping windows to reduce mid-sentence splits | Frequently fragments semantic dependencies [2] |
| Sentence/Paragraph Splitting | Preserves linguistic units (sentences, paragraphs) | Chunk sizes vary widely, limiting context for embedding models |
| Recursive Character Splitting | Hierarchy of separators (paragraphs, lines, spaces) to iteratively split oversized segments | — (preserves coherence "when possible") |
| EDTS (Entropy-Optimized Dynamic Text Segmentation) | Boundaries from lexical homogeneity via information entropy [27] | — |
| Semantic Chunking | Detects topic transitions via similarity drops between consecutive sentences; thematically coherent chunks | High computational cost; threshold selection challenges [12] |

## LLM-based chunkers
**Covers:** Section 2, LLM-based paragraph

- LumberChunker [6]: splits documents into paragraphs, aggregates into groups passed to an LLM that identifies semantic-shift points; outperforms Semantic, Recursive, and Proposition-Level Chunking on GutenQA, but high cost and mainly suited for narrative texts.
- Propositions [3]: finer-grained atomic factoid units, auto-generated via a propositionizer and indexed for retrieval; related to factoids and information nuggets [18, 19].
- Pseudo-Instruction for Document Chunking [30]: groups consecutive sentences by semantic similarity to a document summary, forming alternating highly-related vs. less-related segments.
- HiChunk [17]: fine-tuned LLM detects Global Chunk Points with hierarchical levels and iterative fragment processing for long documents; fixed-size post-chunking plus Auto-Merge Retrieval for uniformity and query-aligned retrieval.
- LGMGC (Logits-Guided Multi-Granular Chunker): Logits-Guided Chunking uses LLM token probabilities to detect semantic endpoints + Multi-Granular Chunking recursively subdivides parent chunks, ranking all chunks by query similarity.
- Meta-Chunking [33]: Perplexity Chunking and Margin Sampling Chunking for semantic integrity/coherence, plus dynamic merging and global information compensation via hierarchical summarization and multi-stage rewriting to repair segmentation discontinuities.

## Adaptive, clustering-based, and structural chunkers; Late Chunking; TextTiling
**Covers:** Section 2, adaptive / clustering / structural / Late Chunking / TextTiling paragraphs

- Mix-of-Granularity (MoG) [35]: pre-segments into multiple granularity levels; query-conditioned router selects the level, aligning length/specificity with query needs.
- Mixtures of Chunking Learners (MoC) [32]: multiple chunking models generate alternative segmentations; a router selects a meta-chunker based on chunk-quality metrics; the chosen SLM-based meta-chunker predicts only structured boundaries with central content masked during training, enabling reconstruction from the original document with reduced overhead.
- Sequential Hierarchical Agglomerative Chunking [20]: merges adjacent sentences by semantic similarity under a strict structural constraint, preserving narrative continuity without tuning positional weights or predefining chunk count.
- Max-Min Semantic Chunking [14]: greedy growth adding a sentence only if its maximum similarity exceeds an adaptive threshold derived from the chunk's minimum coherence.
- AutoChunker [10]: Markdown conversion, sentence split, LLM merge/discard into hierarchical semantic chunks; cAST [31] segments code via Abstract Syntax Trees; S2 [25] builds a weighted element graph (spatial proximity + semantic similarity) and applies spectral clustering with a maximum token length per chunk.
- Late Chunking [8]: long-context embedding model encodes all document tokens first, then chunk boundaries are computed on the original text and token embeddings within each chunk are pooled into one vector — context at the embedding level, not added text.
- TextTiling [9]: early topical-shift detection via lexical cohesion; historically relevant but rarely included in modern RAG evaluations, so its complementarity to embedding/model-based methods is unclear.

## Methodology: methods, configurations, datasets, and limits
**Covers:** Section 3 (method selection, hyperparameter/configuration choices, datasets, 48-hour limit) through Section 4 setup start

- Selected 7 methods spanning classical (Fixed Size, TextTiling), semantic (Recursive Semantic), clustering-based (Sequential HAC Chunker, Max Min Chunker), graph-based (GraphSeg), and LLM-based (Lumberchunker) approaches.
- Defaults from original publications or official code repos, except Lumberchunker which used GPT-OSS-20B; TextTiling modified to align boundaries to the nearest sentence (paragraph-level normalization "frequently resulted in no effective segmentation at all, often returning the original documents without introducing meaningful chunk boundaries"), yielding "substantially more coherent and stable chunks."
- Fixed-Size Chunking set to chunk size 512 ("quite common choice") with overlap 50; chunk sizes deliberately not normalized so each method adapts per its design assumptions.
- Datasets chosen for domain breadth; each of the three selected datasets also merged into a single massive document as stress-test conditions (Appendix A); scope delimited by a 48-hour time limit per chunking process, with slower methods deemed excessive overhead; authors also propose a qualitative chunk-evaluation framework in their code repository.
- Segmentation run in parallel on 20 nodes (per Section 4 start): "CPU: 2x Intel Xeon Platinum 8462Y (32 cores, 2.8 GHz), GPU: 4x Nvidia H100 96GB, 16896 CUDA cores, 1980 MHz, RAM: 1006 GB 4800 MT/s ECC DDR5" — approximately 1/4 node each.
- Note: chunk text truncates mid-Table 1 ("Table 1. Accuracy@5 for evidence retrieval..."), so no retrieval numbers are covered on this page.

## Evidence retrieval experiment
**Covers:** Section 3.1

- Relevance: chunk relevant if it overlaps the extractive-answer span; without an extractive answer, all chunks from the relevant document count as relevant.
- Fair comparison via top-k relevant-chunk counts using the unified Polish Information Retrieval Benchmark (PIRB) [4] with accuracy and recall; retriever bge-m3, reranker bge-reranker-v2-m3.

## End-to-end RAG answer generation experiment
**Covers:** Section 3.2

- Generative model GPT-OSS-20B; per query, top-5 retrieved chunks as context restricted to 4,000 tokens.
- Evaluation against ground truth via LLM-as-a-judge [34] with GPT-OSS-20B as judge on a five-point Likert scale from 1 ("poor answer quality and relevance") to 5 ("highly accurate and relevant answer").
- Run on a dataset subset due to missing answers; TextTiling excluded "as it relied on a modified implementation that was not directly comparable to the other chunking approaches under a unified experimental setup."
