# Wiki Plan — A Systems-Level Analysis of Sensitivity, Robustness, and Stability in Retrieval-Augmented Generation

Source: https://arxiv.org/abs/2606.28337
Slug: ASystemsLevelAnalysisOfSensitivityRobustnessAndStabilityInRetrievalAugmentedGeneration

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-a-systems-level-analysis-of-sensitivity-robustne | 01-systems-level-analysis-overview.md | Covers paper framing: RAG as multi-stage system, RQ1–RQ3, and 56-run study setup. |
| 02-1-2-related-work-measurable-effect | 02-related-work.md | Covers related work on RAG, dense retrieval/reranking, robustness, and context utilization. |
| 03-reranking-is-evaluated-in-two-states | 03-pipeline-methodology-and-evaluation.md | Covers pipeline methodology: chunking, embeddings, retrieval/reranking, packing, generation, metrics. |
| 04-the-strongest-em-configuration-in-the | 04-sensitivity-and-robustness-results.md | Covers sensitivity/robustness results: chunk size, top-k, preprocessing loss, noise degradation. |
| 05-7-6-discussion-that-improve-retrieval | 05-discussion-mismatch-and-tradeoffs.md | Covers discussion: retrieval-generation mismatch, context overload, cost and stability tradeoffs. |
| 06-8-embedding-based-and-uses-a-signal | 06-recommendations-limitations-conclusion.md | Covers recommendations, limitations/threats to validity, and conclusions. |
| 07-10-role-run-chunk-k-rerank | 07-appendix-run-configs.md | Covers appendix material: per-run chunk/top-k/rerank configuration tables. |
