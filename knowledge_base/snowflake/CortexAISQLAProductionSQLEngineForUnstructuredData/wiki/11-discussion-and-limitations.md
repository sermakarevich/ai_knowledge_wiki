> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Discussion, Limitations, and Conclusions
**In one sentence:** AISQL distinguishes itself from prior semantic-data systems by operating in a production distributed SQL engine with cross-row LLM cost optimizations, and concludes that AI-aware optimization, adaptive cascades, and join rewriting make semantic reasoning a first-class database capability with three stated directions for future work.
## Key points
- Unlike LOTUS (semantic operators for Pandas-like dataframes) and ThalamusDB (approximate multimodal queries with zero-shot models over visual, audio, and textual content), AISQL operates within a production distributed SQL engine and co-optimizes query planning with LLM inference cost.
- Prior LLM-SQL systems are characterized as row-wise or limited: SUQL focuses on row-wise LLM operations for question answering, ZenDB targets predictable templates for semi-structured documents, Palimpzest provides map-like operations with only basic cost-based optimizations, and UQE provides best-effort performance without accuracy guarantees.
- AISQL claims to go beyond row-level processing with cross-row optimizations — cascades and join rewriting — that reduce inference calls by orders of magnitude.
- Non-SQL frameworks (Aryn with Spark-like API and PDF extraction, DocETL with agent-driven pipeline optimization, EVAPORATE with code synthesis for tables) are described as lacking formal cost models and providing limited performance guarantees.
- AISQL extends classic expensive-predicate/UDF optimization — predicate reordering, result caching, and integration into cost-based frameworks — to LLM operators where per-row costs are orders of magnitude higher and selectivities are unknown at compile time.
- The concluded solution comprises three workload-driven techniques: AI-aware optimization treating LLM inference cost as a first-class objective, adaptive cascades routing between lightweight proxy and powerful oracle models, and join rewriting transforming quadratic-complexity joins into linear multi-label classification tasks with improved prediction quality.
- Three future directions remain: caching runtime statistics across queries for recurring workloads, generalizing cascades beyond AI_FILTER to multi-class operators with per-class confidence distributions, and hybrid join strategies combining classification rewriting with filtering to improve recall where rewriting alone sacrifices coverage.
---
## Recent systems and AISQL's distinction
**Covers:** Related-work tail: LOTUS, ThalamusDB, SUQL, ZenDB, Palimpzest, UQE, non-SQL frameworks, expensive-predicate lineage

Recent systems integrate semantic and language-model capabilities directly into query processing, but AISQL distinguishes itself by production distributed execution plus joint optimization of plans and inference cost:

- LOTUS [29] introduces semantic operators for Pandas-like dataframe processing.
- ThalamusDB [13] explores approximate query processing for multimodal data, supporting natural language predicates over visual, audio, and textual content through zero-shot models combined with relational operators.
- SUQL [23] augments SQL with answer and summary operators for knowledge-grounded conversational agents, with focus on row-wise LLM operations.
- ZenDB [20] optimizes SQL queries for extracting structured data from semi-structured documents with predictable templates.
- Palimpzest [22] provides a declarative framework with specialized map-like operations and basic cost-based optimizations.
- UQE [6] studies embedding-based approximations for LLM-powered filters and stratified sampling for aggregations, though it provides best-effort performance without accuracy guarantees.
- Beyond SQL-centric approaches: Aryn [1] offers a Spark-like API with PDF extraction and human-in-the-loop capabilities; DocETL [31] proposes agent-driven pipeline optimization and uses LLM agents to explore task decomposition; EVAPORATE [2] specializes in extracting semi-structured tables through code synthesis.

> "AISQL goes beyond row-level processing with cross-row optimizations (cascades, join rewriting) that reduce inference calls by orders of magnitude."

> "These systems demonstrate the potential of LLM-powered processing, but often lack formal cost models and provide limited performance guarantees."

On optimization lineage:

> "Optimizing expensive predicates and user-defined functions has been extensively studied [4, 9, 11] and directly inspired AISQL's query optimizations."

Prior contributions cited are cost-based predicate reordering [11], caching of expensive function results [9], and integrating user-defined predicates into cost-based optimization frameworks [4]. The chunk's claimed extension:

> "AISQL extends these techniques to LLM-powered operators, where per-row costs are orders of magnitude higher and selectivities are unknown at compile time."

## Conclusions: engine, challenge, and three techniques
**Covers:** Section 8 Conclusions

The chunk presents Snowflake AISQL as a production SQL engine bridging structured and unstructured data by integrating LLM capabilities directly into SQL, introducing six semantic operators that compose with relational primitives to express blended analytical tasks in a single declarative statement.

> "We have presented Snowflake AISQL, a production SQL engine that bridges the gap between structured and unstructured data processing by integrating LLM capabilities directly into SQL."

The core technical challenge is stated as making semantic operators efficient at production scale, addressed by three techniques driven by analysis of real customer workloads:

| Technique | Mechanism stated in chunk |
|---|---|
| AI-aware query optimization | Treats LLM inference cost as a first-class objective |
| Adaptive model cascades | Reduces costs through intelligent routing between lightweight proxy and powerful oracle models |
| Query rewriting for semantic joins | Transforms quadratic-complexity joins into linear multi-label classification tasks with improved prediction quality |

Production deployment at Snowflake is said to validate these design choices, with experimental evaluation demonstrating efficiency and quality at production scale. The broader claim is a step toward unified architectures where semantic reasoning is a first-class database capability, letting organizations query structured and unstructured data through familiar declarative interfaces while maintaining warehouse performance and reliability.

## Future work
**Covers:** Section 8 final paragraph — open directions

1. Caching runtime statistics across queries to improve plan quality for recurring AISQL workloads.
2. Extending model cascades beyond AI_FILTER to multi-class operators, requiring generalization of the binary threshold framework to handle distinct confidence distributions per class.
3. Hybrid join strategies combining classification-based rewriting with filtering to improve recall on datasets where the rewrite alone sacrifices coverage.
