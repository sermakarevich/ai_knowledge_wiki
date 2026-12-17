# SpreadRAG: Evidence Spread as a Difficulty Axis for Multi-Evidence Retrieval — Plan

Source: https://arxiv.org/pdf/2612.14861
Type: Paper
Research dir: /Users/sergii_makarevych/ai/knowledge/research/SpreadRAG

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-spreadrag-evidence-spread-as-a-difficulty-axis-f | 01-evidence-spread-problem.md | Title, abstract and introduction: multi-evidence retrieval within a limited top-K budget, why one query vector struggles when required passages lie far apart, and the motivation for evidence spread. |
| 02-a-minimizer-u-is-the | 02-evidence-spread-formulation-and-computation.md | Problem formulation and computing evidence spread: minimum angular radius of a spherical cap over gold-passage embeddings, its minimizer, computation, and connection to top-K retrieval. |
| 03-trend-is-not-explained-solely-by | 03-spread-recall-across-benchmarks-and-retrievers.md | Empirical analysis: Recall declines with spread even at fixed evidence count, dense retrievers are more sensitive than sparse retrievers, and distractor growth amplifies the loss. |
| 04-and-downstream-generation-across-existing-benchm | 04-interventions-downstream-generation-and-conclusion.md | Retrieval interfaces and interventions (reranking, query decomposition, fine-tuning), impact of missing evidence on answer generation, conclusion, and references. |
| 05-spreadrag-corpus-and-exactly-score-all | 05-appendix-additional-retrieval-results.md | Appendix: additional retrieval results, exact scoring of the SpreadRAG corpus, cross-model robustness and spread agreement across encoders. |
| 06-questions-using-the-provided-passages-as | 06-appendix-query-generation-using-passages.md | Appendix continuation: generating questions using the provided passages, with related construction details for multi-hop queries. |
| 07-evidence-2-local-search-usually-works | 07-appendix-evidence-examples-and-local-search.md | Final appendix chunk: evidence examples and local-search behaviour for multi-passage evidence sets. |
