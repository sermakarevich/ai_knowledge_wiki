# Plan — ColBERTv2: Effective and Efficient Retrieval via Lightweight Late Interaction

Source: https://arxiv.org/abs/2112.01488
Type: Paper

| Chunk slug | Wiki page | Covers |
|---|---|---|
| 01-colbertv2-effective-and-efficient-retrieval-via | 01-colbertv2-overview-and-late-interaction.md | Paper framing: late-interaction retrieval, residual compression + denoised supervision, in-domain MS MARCO results |
| 02-questions-passages-subtopics-questions-passages | 02-lotte-benchmark-design.md | LoTTE benchmark composition: topics, search vs forum queries, pooled dev/test splits |
| 03-table-5-zero-shot-evaluation-results-sub-table | 03-zero-shot-evaluation-results.md | Out-of-domain results: BEIR, Wikipedia Open-QA, and LoTTE Success@5/nDCG comparisons |
| 04-on-the-representational-side-we-focus | 04-storage-footprint-and-limitations.md | Efficiency gains (index size, footprint vs single-vector) plus limitations and research caveats |
| 05-chen-2021a-learning-dense-representations-https | 05-references.md | Bibliography entries (retrieval, compression, pretraining literature) |
| 06-distinct-tokens-per-cluster | 06-token-cluster-analysis.md | Appendix analysis: distinct tokens per centroid cluster |
| 07-distinct-clusters-per-token | 07-cluster-per-token-analysis.md | Appendix analysis: distinct clusters per token and contextual variation |
