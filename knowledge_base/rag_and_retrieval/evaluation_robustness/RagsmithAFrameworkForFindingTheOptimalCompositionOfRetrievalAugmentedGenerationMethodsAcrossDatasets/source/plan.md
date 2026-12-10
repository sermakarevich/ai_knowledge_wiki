# Wiki plan — RAGSmith: A Framework for Finding the Optimal Composition of Retrieval-Augmented Generation Methods Across Datasets

Source: https://arxiv.org/abs/2511.01386 (pdf → Paper)
Chunks: 14 (index/slug/title list from chunks.json; bodies not read)

| Chunk slug | Planned wiki page | Covers |
| --- | --- | --- |
| 01-ragsmith-a-framework-for-finding-the | 01-ragsmith-framework-overview.md | Covers paper framing: RAGSmith thesis, end-to-end search over 46,080 configs, and contributions. |
| 02-retriever-the-retriever-maps-the-input | 02-retriever-foundations.md | Covers retriever foundations: query-to-chunk mapping, sparse/dense retrieval, and grounding. |
| 03-2-3-1-query-rewriting-and-query-expansion | 03-query-rewriting-expansion.md | Covers pre-retrieval conditioning: query rewriting, expansion, and HyDE-style methods. |
| 04-9-so-that-intermediate-hypotheses-guide | 04-reasoning-aware-integration.md | Covers reasoning-aware integration where intermediate hypotheses guide next retrieval. |
| 05-12-two-broad-adaptation-strategies-appear | 05-domain-adaptation-strategies.md | Covers domain adaptation strategies (multilingual/low-resource retrievers and chunking). |
| 06-self-rag-self-reflective-rag-self-rag-self-refle | 06-self-rag-agentic-methods.md | Covers Self-RAG/self-reflective generation and verify-then-revise grounding methods. |
| 07-18-2-rag-fusion-rag-fusion | 07-rag-fusion.md | Covers RAG-Fusion style method in the pipeline search space (per chunk title). |
| 08-21-2-relevant-segment-extraction-rse-relevant | 08-relevant-segment-extraction.md | Covers Relevant Segment Extraction (RSE) method in the pipeline search space. |
| 09-4-6-genetic-search-run-and-implementation | 09-genetic-search-implementation.md | Covers genetic search run setup, implementation, and evaluation methodology. |
| 10-medicine-despite-having-the-highest-baseline | 10-domain-results-medicine.md | Covers Medicine domain results relative to its highest baseline (per chunk title). |
| 11-mathematics-5-1-overall-5-4-retrieval-mathematic | 11-domain-results-mathematics.md | Covers Mathematics domain gains (+5.1% overall, +5.4% retrieval) and analysis. |
| 12-rapidly-advancing-rag-techniques-ragsmith-presen | 12-conclusion-future-work.md | Covers conclusion: RAGSmith guidance amid rapidly advancing RAG techniques. |
| 13-7-p-lewis-e-perez-a | 13-references-part1.md | Covers bibliography span starting at Lewis et al. RAG reference [7]. |
| 14-57-r-l-logan-iv-m | 14-references-part2.md | Covers bibliography tail starting at Logan IV et al. reference [57]. |
