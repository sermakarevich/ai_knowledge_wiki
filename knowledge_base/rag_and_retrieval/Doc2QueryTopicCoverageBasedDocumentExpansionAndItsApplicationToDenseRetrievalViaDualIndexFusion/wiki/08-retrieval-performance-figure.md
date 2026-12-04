> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Figure 3: Retrieval Performance (nDCG@10 and Recall@100) — Query Quantity vs Topic Coverage
**In one sentence:** On FiQA-2018, Doc2Query performance peaks around 100 generated queries then degrades, while Doc2Query++ with only 30 coverage-aware queries outperforms Doc2Query at its optimum, showing effectiveness depends on topical breadth not quantity.
## Key points
- Experiment scales Doc2Query-generated queries per document from 0 up to 600 (e.g., 30, 50, 100, 200, etc.) on FiQA-2018 under sparse retrieval.
- Both nDCG@10 and Recall@100 increase with more queries, peaking at around 100 queries, then drop significantly beyond that point.
- Beyond the peak, excessive queries introduce redundancy or noise rather than improving coverage, revealing a saturation point.
- Doc2Query++ uses only 30 queries per document yet beats Doc2Query at its optimal point: nDCG@10 0.2972 vs. 0.2902 and Recall@100 0.6197 vs. 0.5981.
- Dual-Index Fusion consistently outperforms the Append strategy across all evaluated QG methods, datasets, and metrics (Table 5).
- Naively appending generated queries degrades strong dense bi-encoders by integrating excessive semantic noise into document embeddings, while Dual-Index Fusion preserves original text and generated queries independently before score aggregation.
- Fusion weight α acts as a precision–recall tuner: nDCG@10 peaks at α ≈ 0.3–0.5 for FiQA and α ≈ 0.5–0.6 for SCIDOCS, recall rises with α, but all methods drop at α = 1.0.
---
## Figure 3: performance vs number of generated queries
**Covers:** Section 4.2.6 / Figure 3: FiQA-2018 sparse retrieval, 0–600 queries per document

As shown in Figure 3, both nDCG@10 and Recall@100 increase as more queries are added, peaking at around 100 queries:

> "Performance peaks around 100 queries and degrades afterward, while our coverage-aware method (30 queries) outperforms even the best Doc2Query setting."

> "beyond that point, performance drops significantly, revealing a saturation point where excessive queries introduce redundancy or noise rather than improving coverage."

Headline comparison:

| Method | Queries/doc | nDCG@10 | Recall@100 |
|---|---|---:|---:|
| Doc2Query (optimal point) | ~100 | 0.2902 | 0.5981 |
| Doc2Query++ | 30 | 0.2972 | 0.6197 |

> "In contrast, Doc2Query++ proves that effectiveness is a function of topical breadth, not just query quantity."
> "Naive scaling cannot substitute for structured, coverage-aware query generation."

Research question framing this experiment:

> "Why do we need to consider topic coverage when generating queries? Wouldn't generating more queries eventually cover all aspects of a document?"

## Effectiveness of Dual-Index Fusion
**Covers:** Section 4.2.4 / Append vs Dual-Index Fusion dense indexing strategies

Two dense indexing strategies compared for each document expansion method:

- Append strategy: identical to sparse retrieval expansion where generated queries are simply concatenated to the original text before encoding.
- Dual-Index Fusion strategy (Section 3.4): encodes the original text and generated queries independently and aggregates their scores via weighted fusion at retrieval time.

> "the Dual-Index Fusion approach consistently outperforms the simpler Append strategy across all evaluated QG methods, datasets, and metrics."

> "naively appending generated queries often degrades strong dense bi-encoders by integrating excessive semantic noise into the original document embeddings [51]."

> "Dual-Index Fusion enables more robust retrieval by preserving both the original document and the generated query information independently before aggregating their scores."

## Impact of fusion weight on retrieval performance
**Covers:** Section 4.2.5 / fusion weight α analysis, Figure 4 (Appendix)

> "Precision (nDCG@10) peaks at α ≈ 0.3–0.5 for FiQA and α ≈ 0.5–0.6 for SCIDOCS, declining as query dominance (α → 1.0) undermines ranking accuracy."

- Recall rises with α, enhancing coverage, but all methods drop at α = 1.0, highlighting text embeddings' essential semantic depth.
- Optimal values (≃ 0.3–0.6) maximize ranking quality and higher settings boost recall.
- Doc2Query and Doc2Query– show recall declines for α > 0, underperforming text-only baselines due to their expansions' limited semantic diversity.
