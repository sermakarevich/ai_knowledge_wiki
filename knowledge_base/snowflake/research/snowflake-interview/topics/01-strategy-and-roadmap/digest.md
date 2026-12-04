> [[../../index|Research]] | [[../../overview|Overview]] | [[../../digest|Digest]]

# Strategy, products and Summit 2026 roadmap

**In one sentence:** Summit 2026 positions Snowflake as the unified AI-and-data platform for the agentic enterprise, anchored by the Coco and Co-work agent surfaces, governed context and agent identity, and open interoperable infrastructure.

## Key points
- Summit 2026 (June 1–4, Moscone Center, San Francisco, 20,000+ attendees, 500+ breakouts, 39 labs) framed the strategy as the Agentic Enterprise on one unified AI-and-data platform to avoid recreating AI/data silos and governance fractures. [[research_topics/snowflake/SnowflakeSummit2026PlatformKeynote/summary|Keynote]] [[research_topics/snowflake/SnowflakeSummit2026Announcements/summary|Atlan]]
- Cortex Code becomes Snowflake Coco and Snowflake Intelligence becomes Snowflake Co-work (CoWork), presented as the productivity control plane — Coco for building across the data lifecycle, Co-work as personal work agent with orchestration, memory and follow-up research. [[research_topics/snowflake/SnowflakeSummit2026PlatformKeynote/summary|Keynote]] [[research_topics/snowflake/SnowflakeSummit2026Announcements/summary|Atlan]]
- Co-work (GA) adds Artifacts, Deep Research, User Memory and Skills, Skill Catalog, plus Slackbot, iOS app, Excel Extension and MCP connectors, while Coco (GA) adds autonomous tasks, Automations, Cloud Agents, Desktop/Mobile/Slackbot, VS Code Extension and Vercel/Retool/Superblocks integrations. [[research_topics/snowflake/SnowflakeSummit2026PlatformKeynote/summary|Keynote]] [[research_topics/snowflake/SnowflakeSummit2026Announcements/summary|Atlan]]
- Context and semantics are the deciding layer: Horizon Context (private-preview Wave 1 with 5 connectors — PostgreSQL, SQL Server, Tableau, Power BI, dbt) plus Semantic Studio, Semantic View Autopilot and Cortex Sense runtime context assembly, cited at ~83–86% structured-question accuracy with full business context versus 24% for generic models. [[research_topics/snowflake/SnowflakeSummit2026PlatformKeynote/summary|Keynote]] [[research_topics/snowflake/SnowflakeSummit2026Announcements/summary|Atlan]]
- Trust is built in via Horizon Catalog with intent-driven governance, AI guardrails, agent identity in masking/row policies, data-movement policies, Trust Center detections, immutable backups and multi-party approvals, with AI Agent Identity (GA) requiring cryptographic per-agent identity, separate per-agent RBAC and full audit trails. [[research_topics/snowflake/SnowflakeSummit2026PlatformKeynote/summary|Keynote]] [[research_topics/snowflake/SnowflakeSummit2026Announcements/summary|Atlan]]
- Performance, cost and continuity launches include Adaptive Compute (~2x vs Gen 1), new interactive compiler, Unistore engine gains, Snowflake Postgres, interactive tables, AI cost controls with budgets/quotas, and next-generation account replication with SLA-backed objectives after 300+ workloads failed over transparently in a prior outage. [[research_topics/snowflake/SnowflakeSummit2026PlatformKeynote/summary|Keynote]] [[research_topics/snowflake/SnowflakeSummit2026Announcements/summary|Atlan]]
- Openness and ecosystem center on Iceberg v3 (GA) with bidirectional Horizon/external-catalog interop, Storage for Iceberg Tables via Polaris, zero-copy integrations (SAP, Salesforce, Workday, AVEVA, IBM), Kafka-compatible Datastream, GA Openflow, Open Semantic Interchange with 54 vendors, plus Natoma MCP-gateway acquisition, expanded Anthropic/AWS commitments and Collibra/dbt-Fivetran moves. [[research_topics/snowflake/SnowflakeSummit2026PlatformKeynote/summary|Keynote]] [[research_topics/snowflake/SnowflakeSummit2026Announcements/summary|Atlan]]

---
## What the sources agree on
Both sources agree Summit 2026's thesis is the agentic enterprise requires governed data, shared business meaning and verified identity on a single unified platform, delivered through the Coco/Co-work renames, Horizon governance and context, Cortex Sense runtime assembly, per-agent identity, adaptive performance, and open Iceberg/zero-copy collaboration.

## Where they differ
The keynote emphasizes foundation history (2012 principles, decade of geographic/sharing/Iceberg/unstructured/Snowpark/Unistore/container expansion), live demos (Coco Desktop pipeline fix, Co-work policy enforcement) and customer stories (Thomson Reuters, Under Armour, Samsung), while the Atlan article emphasizes a complete 26+-capability inventory across six domains, ecosystem consolidation, and the gap between Horizon Context Wave 1 (5 preview connectors) and GA-scale alternatives; accuracy is cited as 24% to 83% in the keynote digest versus 86% versus 24% in the Atlan account.

## Evidence quality
The keynote is primary vendor evidence — strong on strategy intent and live-workflow illustration but marketing-led with unreplicated performance/accuracy claims and early customer anecdotes; the Atlan article is detailed secondary inventory with decision framing, but written by a context-layer vendor positioning its own GA coverage against Snowflake preview scope, so cross-vendor contrasts and accuracy lifts should be treated as directional until independently benchmarked.

## Sources in this sub-topic
| source | kind | what it contributes |
| [[research_topics/snowflake/SnowflakeSummit2026PlatformKeynote/summary\|Keynote]] (src-01) | video | Platform keynote vision, Coco/Co-work renames, lifecycle demos, Horizon trust, performance/openness claims and customer stories |
| [[research_topics/snowflake/SnowflakeSummit2026Announcements/summary\|Atlan]] (src-02) | article | 26+ announcement inventory across six domains, context/identity analysis, ecosystem deals, and preview-vs-GA scope contrast |
