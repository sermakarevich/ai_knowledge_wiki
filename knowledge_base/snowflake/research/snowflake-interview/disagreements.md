# Disagreements — snowflake-interview

Focus: Snowflake Inc main products, competitive advantages, and AI platform (Cortex AI, Snowpark, governed production AI agents for large enterprises) for a job interview.

Sources checked (digests only + linked summaries):
- `01-strategy-and-roadmap/digest.md` + [[research_topics/snowflake/SnowflakeSummit2026PlatformKeynote/summary|Keynote]] + [[research_topics/snowflake/SnowflakeSummit2026Announcements/summary|Atlan]]
- `02-platform-architecture/digest.md` + [[research_topics/snowflake/Snowpark/summary|Snowpark]]
- `03-cortex-ai-and-intelligence/digest.md` + [[research_topics/snowflake/SnowflakeCortexAnalystBehindTheScenes/summary|Analyst Behind Scenes]] + [[research_topics/snowflake/CortexAISQLAProductionSQLEngineForUnstructuredData/summary|AISQL Engine]] + [[research_topics/snowflake/SnowflakeIntelligence101/summary|Intelligence 101]]
- `04-agents-and-developer-tools/digest.md` + [[research_topics/snowflake/SnowflakeCortexCode/summary|Cortex Code Release]] + [[research_topics/snowflake/SnowflakeSummit2026BuilderKeynote/summary|Builder Keynote]]
- `05-ai-governance/digest.md` + [[research_topics/snowflake/SnowflakeCortexAIGateway/summary|SiliconANGLE]]

## Result: none found

No real contradictions were found across the digests and their linked source summaries.

Why:
- Single-source sub-topics cannot contradict: platform/Snowpark (only [[research_topics/snowflake/Snowpark/summary|Snowpark]]) and AI governance (only [[research_topics/snowflake/SnowflakeCortexAIGateway/summary|SiliconANGLE]]) have no second account to oppose, per their own digests.
- Multi-source sub-topics agree on all load-bearing claims: Summit 2026 agentic-enterprise thesis, Coco/Co-work renames, Horizon Context Wave 1 scope (5 connectors: PostgreSQL, SQL Server, Tableau, Power BI, dbt), per-agent identity/RBAC/audit, Iceberg/open interop direction, Cortex Code as governed data-aware builder, and in-platform RBAC governance for Analyst/AISQL/Intelligence.
- Apparent numerical variance noted in `01-strategy-and-roadmap/digest.md` (83% vs 86% structured-question accuracy with full business context, vs 24% generic) is not counted: both sides agree on direction and order of magnitude (context lifts accuracy from ~24% to low-mid-80s%), with the gap consistent with rounding / different internal-eval retelling rather than opposing factual claims. The underlying [[research_topics/snowflake/SnowflakeSummit2026PlatformKeynote/summary|Keynote]] summary states the lift only qualitatively ("substantially"), while [[research_topics/snowflake/SnowflakeSummit2026Announcements/summary|Atlan]] quantifies it at 86% vs 24%.
- Other "where they differ" notes in the digests are explicitly differences of emphasis/scope, not contradictions: announcement/inventory vs live demo (Cortex Code Release vs Builder Keynote), accuracy mechanism vs cost-optimization vs packaging/FinOps (Analyst vs AISQL vs Intelligence 101), keynote foundation/demos/customer stories vs 26+-capability inventory and preview-vs-GA framing (Keynote vs Atlan). Per the digests themselves, neither side denies the other's claims.
- No opposing claims were found on availability, pricing, or performance that would meet the bar for `## <claim A> vs <claim B>`: GA/preview splits (Cortex Code CLI GA vs Snowsight soon-GA, Brave preview, Gateway public-preview-soon), cost drivers (Analyst tokens/Search/warehouse), and speedups (AISQL 2–8x measured vs ~300x canonical Plan A/B illustration, cascade 2.9x, join-rewrite 30.7x) are stated consistently or in non-overlapping contexts.
