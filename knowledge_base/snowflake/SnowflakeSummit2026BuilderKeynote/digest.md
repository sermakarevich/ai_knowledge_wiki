> [[index|Wiki]] | [[summary|Summary]]

# Snowflake Summit 2026 Builder Keynote — Digest

## 1. [[wiki/01-music-music-music-this-is-one|This Is One — Builder Keynote Opening: Agentic Enterprise for Builders]]

**In one sentence:** This opening-to-close Builder Keynote argues builders power the Agentic Enterprise through three shifts — build across fragmented data without moving it, build with AI/Coco as force multiplier, and build for impact on governed data — illustrated by Data Donuts, ICE, Medtronic, and Vercel demos.

## Key points
- The keynote frames three required builder shifts: work across all data wherever it lives without fragmentation slowing you down; use AI as force multiplier from idea to production; turn what you build into organization-wide outcomes.
- Fragmentation is named as today's true barrier: more tools, data, and workflows create expense, slow decisions, and blind spots, forcing builders to spend most time manually connecting systems.
- The Data Donuts demo builds a churn app in one prompt via Coco team workflow: 30+ tables across Snowflake-managed tables, GCP, and Databricks linked via Iceberg format and catalog-link databases with no copy-back, enriched with Cortex AI sentiment, AutoML models, Streams/Tasks hot-path scoring, and Slack alerts.
- Trust is presented as non-negotiable: ICE operates 350+ accounts, 12 petabytes of data, 20 petabytes scanned per month, 200M+ queries, 3 clouds, 21 regions, extending Snowflake RBAC, lineage, and audit to Coco Desktop with no shadow copies.
- Verification uses separated agents: a 12-check harness plus independent tester and reviewer agents catch a shared-stream race condition, a costly Dynamic Iceberg Table full-refresh with AI calls, an AutoML wrong-path choice, and a Cortex Agent REST API vs Coco Agent SDK error.
- Medtronic's Robbie Achola describes 150+ countries, legacy Oracle/Hadoop debt, and 50–60,000 reports, with a three-pillar shift to governed AI-ready data, semantic layer on Snowflake, and conversational AI, cutting iteration from days/weeks to hours.
- Vercel (transcript as "Verscell") partnership enables V0 + Snowflake App Runtime one-click deploy inside the Snowflake security perimeter, inheriting governance/identity/access; Vercel cites 100+ internal apps/agents and dogfooding internal agents in Slack.

## The argument in five moves

1. Builders power the Agentic Enterprise, and AI has lowered the barrier between idea and execution to imagination.
2. Fragmentation across tools, data, and workflows is the true barrier, forcing manual stitching that stalls decisions.
3. Build across data without moving it, via Iceberg and catalog-link, proven by the one-prompt Data Donuts churn app.
4. Build with AI as force multiplier under governed trust, with ICE-scale RBAC/lineage/audit and separated tester/reviewer verification.
5. Build for impact on trusted data, from Medtronic's governed conversational BI to Vercel V0 one-click governed deploy.
