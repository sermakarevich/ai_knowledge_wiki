> [[../../index|Research]] | [[../../overview|Overview]] | [[../../digest|Digest]]

# Cortex AI, AISQL and Snowflake Intelligence

**In one sentence:** Snowflake's Cortex AI stack pairs governed text-to-SQL (Cortex Analyst over Semantic Views) and native semantic SQL operators (AISQL) with a planning agent layer (Snowflake Intelligence) that routes plain-English requests to SQL, hybrid search, and actions entirely inside Snowflake's RBAC and compute.

## Key points
- Cortex Analyst is an agentic text-to-SQL system that bridges business vocabulary to messy ETL schemas with a semantic model (names, synonyms, descriptions, metrics, filters) before any SQL is generated [[research_topics/snowflake/SnowflakeCortexAnalystBehindTheScenes/summary|Analyst Behind Scenes]].
- Analyst runs a staged guardrailed workflow — classification and scoping, feature extraction for tailored prompts, enrichment with verified queries and literal retrieval, multi-LLM generation via logical-schema abstraction, compiler-based correction, and synthesizer fusion — reporting 90%+ accuracy, ~2x single-shot GPT-4o and ~14% above another market solution [[research_topics/snowflake/SnowflakeCortexAnalystBehindTheScenes/summary|Analyst Behind Scenes]].
- Cortex AISQL adds native semantic operators — AI_COMPLETE, AI_FILTER, AI_JOIN, AI_CLASSIFY, AI_AGG / AI_SUMMARIZE_AGG plus FILE-type multimodal support — that compose with standard SQL so filtering, semantic joining, classification, and summarization over documents, images, and text stay in-database [[research_topics/snowflake/CortexAISQLAProductionSQLEngineForUnstructuredData/summary|AISQL Engine]].
- AISQL's core cost problem is that per-row LLM calls dominate budgets with unknown cost/selectivity at compile time, breaking push-down heuristics; multi-table AISQL is ~40% of workloads and over half of compute, motivating AI-cost-aware predicate ordering and join placement yielding 2–8x speedups (330 vs 110,000 calls in the canonical illustration) [[research_topics/snowflake/CortexAISQLAProductionSQLEngineForUnstructuredData/summary|AISQL Engine]].
- AISQL further cuts cost with transparent adaptive proxy-oracle cascades for AI_FILTER (2.9x mean speedup at 95.7% F1 retention) and quadratic-to-linear semantic-join rewriting into AI_CLASSIFY (30.7x mean speedup with 44.7% mean F1 gain) [[research_topics/snowflake/CortexAISQLAProductionSQLEngineForUnstructuredData/summary|AISQL Engine]].
- Snowflake Intelligence, announced mid-2025 and GA November 4, 2025, is the agentic UX layer over this stack: a Cortex Agent plans multi-step work in Snowsight chat and routes to Analyst over Semantic Views for structured data, Cortex Search (hybrid vector-plus-keyword with reranking) for staged unstructured data, plus stored procedures, webhooks, Cortex AI Functions, and Data-to-Chart Vega-Lite rendering [[research_topics/snowflake/SnowflakeIntelligence101/summary|Intelligence 101]].
- Intelligence runs fully in-platform with no separate tier — inference, embedding, and SQL execution honor existing RBAC with audit logging on warehouses, serverless, and Cortex runtime — but costs via Analyst tokens (~25% markup through Agents), Search serving/indexing/storage/refresh, and warehouse time (e.g. modelled 10k queries/month at ~$1,459 and 100GB Search index at $1,890/month serving alone on Enterprise), and is bounded by semantic-model quality, 60s Analyst timeouts, TPM/RPM 429s, regional gaps, and staged-only access to auth-walled sources [[research_topics/snowflake/SnowflakeIntelligence101/summary|Intelligence 101]].

---
## What the sources agree on
Trust and governance require keeping AI inside Snowflake: semantic models / Semantic Views must encode business logic, retrieval (verified queries, literals, hybrid search) must ground the LLM, and execution must stay under RBAC, audit logging, and warehouse compute rather than exporting data to external pipelines.

## Where they differ
The engineering-blog source focuses narrowly on reliable text-to-SQL accuracy via agents and guardrails; the AISQL paper focuses on making semantic reasoning over unstructured/multimodal data affordable via cost-aware optimization, cascades, and join rewriting; the Flexera overview focuses on product packaging, deployment steps, and FinOps modelling of the combined Intelligence agent rather than novel mechanisms or benchmarks.

## Evidence quality
Strongest on mechanisms and production measurements for AISQL (controlled predicate-ordering and join-placement experiments, six-dataset cascade and eight-dataset join-rewrite evaluations with time/F1/precision-recall breakdowns) and on Analyst architecture with internal BI-style benchmark claims (90%+, 2x, +14%) whose methodology is deferred; weakest on independent verification for Intelligence costs and limits, which rest on a single 2026 vendor-synthesis with worked token/warehouse/Search arithmetic and documented timeouts, quotas, and regional caveats rather than reproduced measurements.

## Sources in this sub-topic
| source | kind | what it contributes |
| [[research_topics/snowflake/SnowflakeCortexAnalystBehindTheScenes/summary\|Snowflake Cortex Analyst: Behind the Scenes]] | article | Semantic-model bridge and staged multi-agent text-to-SQL workflow with guardrails and internal accuracy benchmarks |
| [[research_topics/snowflake/CortexAISQLAProductionSQLEngineForUnstructuredData/summary\|Cortex AISQL: A Production SQL Engine for Unstructured Data]] | paper | Native semantic operators plus AI-aware optimization, adaptive cascades, and join-to-classification rewriting with measured speedups |
| [[research_topics/snowflake/SnowflakeIntelligence101/summary\|Snowflake Intelligence 101: A Complete Overview (2026)]] | article | Agent orchestration of Analyst plus Search plus tools/charts, in-platform governance, deployment path, consumption costs, and limits |
