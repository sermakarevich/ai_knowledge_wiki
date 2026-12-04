# Wiki plan — Benchmarking Retrieval Strategies for Biomedical RAG

Source: https://arxiv.org/abs/2605.02520
Chunks: 5 (index/slug/title list from chunks.json; bodies not read)

| Chunk slug | Planned wiki page | Covers |
| --- | --- | --- |
| 01-benchmarking-retrieval-strategies-for-biomedical | 01-overview-controlled-comparison.md | Paper overview: controlled five-strategy biomedical RAG comparison, BioASQ setup, and headline results |
| 02-3-benchmarking-retrieval-strategies-for-biomedic | 02-pipeline-dataset-chunking.md | System design: RAG pipeline architecture, rag-mini-bioasq dataset, chunking, embeddings, and vector store |
| 03-invocation-internally-this-temperature-is-reques | 03-strategies-generation-evaluation.md | Retrieval strategies (dense, hybrid, rerank, multi-query, MMR), generation prompt, DeepEval metrics, and experimental setup |
| 04-6-discussion-6-1-why-does-cross-encoder | 04-results-discussion-guidance.md | Results per metric with confidence intervals, why cross-encoder wins, multi-query/hybrid failure modes, and practitioner guidance |
| 05-several-directions-merit-follow-on-investigation | 05-limitations-conclusion.md | Limitations (judge circularity, scope, tuning), conclusion, future work, and reproducibility artifacts |
