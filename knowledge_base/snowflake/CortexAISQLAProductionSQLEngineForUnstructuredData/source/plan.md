# Plan — Cortex AISQL: A Production SQL Engine for Unstructured Data

Source: https://arxiv.org/abs/2511.07663 (kind: pdf)
Chunks: 12 (from chunks.json index/slug/title list; bodies not read)

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-cortex-aisql-a-production-sql-engine | 01-cortex-aisql-production-engine.md | Covers paper overview, abstract claims, and production engine framing |
| 02-1-introduction-ai-based-filter-or-how | 02-introduction-and-motivation.md | Covers introduction, motivation, and cost/selectivity challenges of semantic ops |
| 03-3-aisql-operators-the-core-operators | 03-aisql-operators-map-filter-join.md | Covers core operators AI_COMPLETE, AI_FILTER, AI_JOIN signatures and usage |
| 04-3-4-classify-algorithm-1-ai-summarize-agg-the | 04-classify-and-summarize-agg.md | Covers AI_CLASSIFY operator and hierarchical AI_SUMMARIZE_AGG algorithm |
| 05-llm-extract-llm-combine-and-llm-summarize-suppor | 05-hierarchical-aggregation-phases.md | Covers Extract/Combine/Summarize phases, AI_AGG, and multimodal FILE support |
| 06-5-1-optimizing-ai-operators-now-let | 06-ai-aware-query-optimization.md | Covers AI-aware query optimization, predicate cost, and Plan A vs Plan B example |
| 07-uncertainty-region-narrows-and-fewer-rows | 07-adaptive-model-cascades.md | Covers adaptive model cascades with two-threshold proxy/oracle routing |
| 08-select-year-title-from-nyt-articles-where | 08-semantic-join-rewrite.md | Covers semantic-join to multi-label classification rewrite (quadratic to linear) |
| 09-table-2-mean-performance-comparison-of | 09-evaluation-results.md | Covers benchmark results, speedups, and quality retention vs oracle model |
| 10-f1-7-related-work-method-time | 10-related-work.md | Covers related work on semantic query engines and commercial AI SQL systems |
| 11-methods-recent-systems-go-further-by | 11-discussion-and-limitations.md | Covers discussion of recent methods, limitations, and open directions |
| 12-3-tom-brown-benjamin-mann-nick | 12-references.md | Covers bibliography and cited references |
