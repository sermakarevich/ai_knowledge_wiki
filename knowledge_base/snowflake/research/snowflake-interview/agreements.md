# Agreements — snowflake-interview

Scope: claims about Snowflake main products, competitive advantages, and AI platform (Cortex AI, Snowpark, governed production agents) supported by **two or more independent sources** in `topics/*/digest.md` and their linked `summary.md` targets. Single-source claims are excluded. Ordered strongest → weakest.

## Production agents require per-agent cryptographic identity with separate RBAC and full audit trails

**Sources backing it:**
- [[research_topics/snowflake/SnowflakeSummit2026PlatformKeynote/summary|Platform Keynote]] — Horizon agent identity usable in masking/row policies, Trust Center, immutable backups, multi-party approvals; AI Agent Identity (GA) with cryptographic per-agent identity, separate per-agent RBAC, full audit trails.
- [[research_topics/snowflake/SnowflakeSummit2026Announcements/summary|Atlan Summit announcements]] — AI Agent Identity (GA) with cryptographic verifiable identity, per-agent RBAC separate from user credentials, dynamic masking by agent type, complete observability audit trails; AI Security Posture Management, Data Exfiltration Policies, Multi-Party Authorization as companion controls.
- [[research_topics/snowflake/SnowflakeCortexAIGateway/summary|SiliconANGLE Gateway]] — verified agent identity and sensitive-data shielding (GA), end-to-end activity record of which agent acted / which tools it reached / sequence, replacement of broad inherited credentials with short-lived task-scoped access via Aembit/Linx/SailPoint/Saviynt/1Password, single-task session scoping still in private preview, Meltwater early-adopter validation.

**Strength:** Strongest in this set. Three publishers (Snowflake keynote, Atlan inventory, SiliconANGLE launch report) describe the same control object in the same setting — Summit 2026 / July 2026 gateway launch governing Snowflake-built CoWork/CoCo and third-party agents. Agreement is on existence and shape of the control (cryptographic identity + non-inherited RBAC + ordered audit trail), not on measured efficacy. No independent benchmark or failure-rate data in any source.

**Condition:** Holds for production agentic deployment inside Snowflake's governance model as announced (GA identity/shielding/posture; gateway itself in public-preview-soon and identity integrations in private preview at time of reporting). Does not establish cross-vendor superiority or GA-scale operating cost.

## Governed AI must execute inside the Snowflake perimeter under existing RBAC and audit, not by exporting data

**Sources backing it:**
- [[research_topics/snowflake/Snowpark/summary|Snowpark paper]] — warehouse-embedded sandboxed compute (namespaces, cgroups, syscall filtering, supervisor logging, egress-proxy enforcement), DataFrame-to-SQL reuse, validated by 50%+ customers / 100M+ queries/day (June 2024), CTC 54% ETL cost cut, Fidelity 77x/50x/17x kernels.
- [[research_topics/snowflake/SnowflakeIntelligence101/summary|Flexera Intelligence 101]] — every agent step executes as ordinary Snowflake operation under existing RBAC with audit logging on warehouses/serverless/Cortex runtime; users cannot see through Intelligence what they cannot see in Snowflake; data outside must be moved or staged first.
- [[research_topics/snowflake/SnowflakeSummit2026BuilderKeynote/summary|Builder Keynote]] — RBAC/lineage/audit extended to Coco Desktop with no shadow copies, no rebuilt governance; Data Donuts app links 30+ tables via Iceberg/catalog-link with scoring and Slack alerts staying inside the perimeter.
- [[research_topics/snowflake/SnowflakeCortexAnalystBehindTheScenes/summary|Analyst Behind the Scenes]] + [[research_topics/snowflake/CortexAISQLAProductionSQLEngineForUnstructuredData/summary|AISQL Engine]] — semantic operators and text-to-SQL compose with standard SQL in-database precisely to avoid export/orchestrate-outside friction and cost.

**Strength:** Moderate-strong. One vendor-authored production paper with telemetry and customer cases, one independent FinOps synthesis with prescriptive deployment (roles, warehouses, PrivateLink, SHOW/DESCRIBE verification), and one vendor demo transcript at petabyte/multi-cloud scale (ICE: 12 PB, 200M+ queries, 3 clouds/21 regions). They observe the same mechanism (inherit identity, stay under policy/audit) in different settings — Python engineering, conversational BI, agent-team app building — but none runs a head-to-head governed-vs-exported controlled experiment.

**Condition:** Holds where data already resides in or is stageable into Snowflake and RBAC/views/policies are correctly modeled. Flexera explicitly bounds it: auth-walled sources (private Google Docs, password-protected shares), non-staged external systems, and regional/model gaps require prior staging or custom procedure/webhook connectors.

## Reliable text-to-SQL depends on shared semantic context, not on a larger generic model alone

**Sources backing it:**
- [[research_topics/snowflake/SnowflakeCortexAnalystBehindTheScenes/summary|Analyst Behind the Scenes]] — semantic model (names, synonyms, descriptions, metrics, filters) plus verified-query/literal retrieval and staged multi-agent guardrails; reports 90%+ on internal BI-style suite, ~2x single-shot GPT-4o, ~+14% vs another market solution.
- [[research_topics/snowflake/SnowflakeSummit2026PlatformKeynote/summary|Platform Keynote]] + [[research_topics/snowflake/SnowflakeSummit2026Announcements/summary|Atlan Summit announcements]] — Horizon Context / Semantic Studio / Semantic View Autopilot plus Cortex Sense runtime assembly cited at ~83–86% structured-question accuracy with full business context vs 24% for generic models.
- [[research_topics/snowflake/SnowflakeIntelligence101/summary|Flexera Intelligence 101]] — Analyst routes over YAML-defined Semantic Views; accuracy "lives or dies" on semantic-model quality; 60s Analyst timeouts, TPM/RPM 429s, and staged-only unstructured access bound results.

**Strength:** Moderate, directional only. Vendor engineering blog, vendor keynote eval, and two secondary syntheses (Atlan citing Atlan AI Labs +38% text-to-SQL gain from adding context; Flexera noting model-dependence) converge on direction, but they did not measure the same thing: internal BI suite vs Cortex Sense structured-question eval vs Atlan Labs gain, with methodology deferred and numbers inconsistent (83% vs 86% vs 24% baseline). No independently replicated benchmark.

**Condition:** Holds in controlled/internal tasks where business vocabulary, verified queries, and literals are curated into semantic models/views. Does not transfer to unmodeled schemas, non-English, or complex multi-step reasoning, which Flexera flags as remaining limits.

## Open interoperable foundation: Iceberg tables and zero-copy sharing let builders work across engines without moving data

**Sources backing it:**
- [[research_topics/snowflake/SnowflakeSummit2026PlatformKeynote/summary|Platform Keynote]] — broadest Iceberg V3 implementation (shaping V4), bidirectional Horizon/external-catalog interop, managed Iceberg storage, free resharing, multi-party clean rooms, zero-copy partnerships (Salesforce, Workday, IBM Z/OS DB2, Aveva, SAP), query-across from Redshift/Postgres.
- [[research_topics/snowflake/SnowflakeSummit2026Announcements/summary|Atlan Summit announcements]] — Iceberg v3 GA (deletion vectors, row lineage, variant type), Storage for Iceberg Tables via Polaris, zero-copy integrations (SAP/Salesforce/Workday/AVEVA/IBM) in preview, Datastream Kafka-compatible streaming, Openflow GA, Open Semantic Interchange with 54 vendors.
- [[research_topics/snowflake/SnowflakeSummit2026BuilderKeynote/summary|Builder Keynote]] — Data Donuts demonstration linking 30+ tables across Snowflake/GCP/Databricks via Iceberg and catalog-link databases as single source of truth, under Polaris/OSI interoperability.

**Strength:** Weakest included. Two institutions inventory the same Summit launch list plus a live build demo illustrating the pattern. Agreement is factual (these capabilities were announced/demonstrated with named partners and formats), not causal or comparative. Atlan has a positioning interest (its 100+ connectors vs Horizon Context Wave 1 five preview connectors), and no source provides an independent interop or price/performance test.

**Condition:** Holds as announced-scope agreement for Summit 2026: Iceberg v3 / managed storage GA, zero-copy/Datastream/Openflow in preview/GA as itemized, demonstrated on linked catalog tables. Does not establish GA-scale coverage for heterogeneous estates or superiority over GA-scale alternatives.

---
*Excluded as single-source (no cross-source agreement counted): Snowpark skew/caching micro-optimizations and OOM/queueing telemetry; AISQL cascade (2.9x) and join-rewrite (30.7x) controlled evaluations; Intelligence FinOps arithmetic (10k queries ~$1,459/mo, 100GB index $1,890/mo serving); gateway token-tracking/limits and Natoma MCP brokering details beyond identity/audit above; Coco/Co-work rename inventory except where corroborated by identity/context agreement above.*
