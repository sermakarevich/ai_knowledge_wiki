[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Introduction and Motivation
**In one sentence:** Cortex AISQL brings LLM-powered semantic operators natively into SQL to eliminate external pipelines for unstructured data, addressing their prohibitive cost and optimizer opacity with AI-aware optimization, adaptive model cascades, and join rewriting shaped by production workload data.
## Key points
- Enterprises store vast unstructured content (documents, images, audio, text) alongside structured tables, but warehouses lack native semantic reasoning, forcing export to external systems, custom scripts, and LLM-API pipelines.
- External pipelines cause friction: data movement increases latency and cost, manual orchestration is error-prone, and the database loses end-to-end optimization ability.
- Cortex AISQL extends SQL with native operators — AI_COMPLETE, AI_FILTER, AI_JOIN, AI_CLASSIFY, AI_AGG, and AI_SUMMARIZE_AGG — that compose with traditional SQL for declarative structured-plus-semantic queries.
- Semantic operators are orders of magnitude more expensive than SQL: a single AI_FILTER on a million-row table can invoke an LLM once per row, and AI operations dominate execution budgets.
- Semantic operators are black boxes: cost and selectivity cannot be inferred from statistics or column distributions, and estimating pass rate or evaluation cost is nearly impossible at compile time, so traditional heuristics (minimize joins, push filters below joins) can yield extremely inefficient plans.
- Production data shows multi-table queries are nearly 40% of AISQL workloads and consume over half of aggregate computation time, guiding query- and operator-level optimization.
- Three strategies address this: (1) AI-aware optimization yielding 2×–8× faster plans, (2) adaptive model cascades yielding 2–6× speedups at 90–95% oracle quality (5.85× on NQ), and (3) join-to-classification rewriting yielding 15–70× speedups (69.52× on CNN, 4.4 hours to 3.8 minutes).
---
## Motivation: unstructured data outside SQL
Enterprises now store "vast volumes of unstructured content such as documents, images, audio, and text alongside traditional structured data in relational tables," while warehouses "excel at processing structured data with SQL" but "lack native support for semantic reasoning over unstructured information."
Users needing to "filter documents by topic relevance, join tables based on semantic similarity, or summarize customer feedback must export data to external systems, write custom scripts, or build complex pipelines that orchestrate LLM APIs outside the database."
> "The friction is significant: data must be moved across systems, increasing latency and cost; manual orchestration becomes error-prone; and the database loses the ability to optimize the workload end-to-end."

## Cortex AISQL operators
> "We present Snowflake's Cortex AISQL, a SQL engine that enables users to talk to their data, both structured and unstructured, through native AI operators integrated directly into SQL."
Primitive operators:
| Operator | Role stated in chunk |
|---|---|
| AI_COMPLETE | text generation |
| AI_FILTER | semantic filtering |
| AI_JOIN | semantic joins |
| AI_CLASSIFY | categorization |
| AI_AGG | semantic aggregations |
| AI_SUMMARIZE_AGG | text summarizations |

These "naturally compose with traditional SQL constructs, allowing users to write declarative queries that blend relational operations with semantic reasoning."

## Example end-to-end query
A product manager analyzing feedback can in a single SQL query combining structured sales data with unstructured conversational text: filter support transcripts for frustration (AI_FILTER), semantically join with a product catalog to identify products discussed (AI_JOIN), classify severity (AI_CLASSIFY), and generate executive summaries grouped by product category (AI_SUMMARIZE_AGG).

## Why semantic operators break traditional optimization
- Cost scale: "operators are orders of magnitude more expensive than traditional SQL operations. For example, a single AI_FILTER predicate applied to a million-row table could invoke an LLM once per row, leading to prohibitive execution costs and latency."
- Heuristic failure: "Traditional query optimization heuristics, such as minimizing join costs or pushing filters below joins, can produce extremely inefficient plans when AI operators are involved."
- Black-box behavior: "Semantic operators also behave as black boxes to the query optimizer. Unlike conventional predicates, their cost and selectivity cannot be inferred from historical statistics or column distributions."
- Compile-time estimation gap: knowing whether a predicate is an "AI-based filter, or how expensive that evaluation will be, is nearly impossible at compile time. Yet, these placement and cost estimates can alter overall query performance dramatically."

## Production observations driving design
> "The AISQL query execution engine addresses these challenges through novel optimization techniques and runtime adaptations shaped by production deployment data from Snowflake customers."
- "LLM inference costs far exceed traditional query processing expenses, with AI operations accounting for the dominant share of execution budgets."
- "Multi-table queries are also prevalent, representing nearly 40% of all AISQL workloads and consuming over half of aggregate computation time (see Section 4)."
- AISQL "is deployed in production at Snowflake, fully integrated into the SQL engine, where it powers diverse customer workloads across analytics, search, and content understanding."

## Three optimization strategies
### (1) AI-aware query optimization
> "The AISQL optimizer treats AI inference cost as a first-class optimization objective."
Rather than optimizing solely for join cardinality, it considers monetary and computational LLM cost for operator placement and predicate order — e.g., pulling expensive multi-modal AI_FILTER predicates above joins or reordering multiple AI predicates by relative cost even when selectivity heuristics suggest otherwise.
Measured result: "Across synthetic datasets and queries modeled after actual Snowflake customer workloads, we have measured 2×–8× faster execution plans."
Runtime adaptation: "runtime statistics about predicate cost and selectivity enable dynamic reordering to adapt to actual data distributions."

### (2) Adaptive model cascades
> "To reduce inference costs and maintain query prediction accuracy, AISQL implements model cascades for AI_FILTER operations."
Mechanism: "A fast and inexpensive proxy model processes most rows, while a powerful oracle model handles only uncertain cases," learning "confidence thresholds online through importance sampling and adaptive threshold estimation, partitioning rows into accept, reject, and uncertainty regions [21]."
Result: "tailored for a distributed execution environment and achieves 2–6× speedups across various benchmarks while maintaining 90–95% of oracle model quality."
Exact instance: "On the NQ dataset, the cascade achieves 5.85× speedup and preserves a near-identical F1 score; see Section 6.2 for details."

### (3) Query rewriting for semantic joins
> "Naive semantic joins using AI_FILTER typically require a quadratic number of inference calls, making them impractical for large datasets."
Rewrite: "The AISQL engine rewrites certain join patterns into multi-label classification problems using AI_CLASSIFY and reduces complexity from quadratic to linear."
Result: "not only achieves 15–70× speedups across a number of datasets but often improves prediction quality because the multi-label formulation enables better comparative reasoning."
Exact instance: "On the CNN dataset, the rewrite achieves 69.52× speedup, reducing execution time from 4.4 hours to 3.8 minutes; see Section 6.3 for details."

**Covers:** Section 1 Introduction; motivation through three optimization strategies and production deployment framing
