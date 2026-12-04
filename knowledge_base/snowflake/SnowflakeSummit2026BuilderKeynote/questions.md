---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Snowflake Summit 2026 Builder Keynote

### Q1. What are the three builder shifts framing the Agentic Enterprise keynote?
> [!tip]- Answer
> The keynote argues builders power the Agentic Enterprise by building across all data without moving it, building with AI and Coco as a force multiplier from idea to production, and building for impact that reaches the whole organization. It follows the Day 1 Agentic Enterprise vision and Day 2 capabilities keynotes by focusing specifically on builders. It claims AI has lowered the barrier between idea and execution to imagination. See [[wiki/01-music-music-music-this-is-one|This Is One — Builder Keynote Opening: Agentic Enterprise for Builders]].

### Q2. Why is fragmentation called the true barrier, and how does the sales-transcript story illustrate the fix?
> [!tip]- Answer
> Fragmentation across tools, data, and workflows creates expense, slow decisions, and blind spots, forcing builders to stitch answers across systems, reconcile definitions, and chase people in tabs and Slack until the investigation stops. Perry's Coco wow moment shows the alternative: sales transcripts already inside Snowflake's data perimeter were too voluminous to read, so he prompted Coco to analyze themes and resonance for a directionally accurate answer at mind-boggling speed. The claimed shift is working across all data in the moment, not just accessing it. See [[wiki/01-music-music-music-this-is-one|This Is One — Builder Keynote Opening: Agentic Enterprise for Builders]].

### Q3. How did the Data Donuts demo build a churn app across 30+ tables without copying data back?
> [!tip]- Answer
> The fictional Data Donuts faces creeping churn and needs in-the-moment saves, so a one-shot prompt to Coco spins a team workflow with parallel explorers and a planning agent. Anna's architecture keeps 30+ tables in Snowflake, GCP, and Databricks in place via Iceberg format and catalog-link databases with a dynamic Iceberg table as single source of truth and no copy-back. Enrichment adds Cortex AI sentiment via AI_COMPLETE, parallel AutoML models where the best wins, Streams plus Tasks hot-path scoring with Slack alerts, and Cortex Search plus semantic views for retrieval. See [[wiki/01-music-music-music-this-is-one|This Is One — Builder Keynote Opening: Agentic Enterprise for Builders]].

### Q4. What scale does ICE cite, and how does Coco Desktop preserve trust at that scale?
> [!tip]- Answer
> ICE cites over 350 Snowflake accounts, 12 petabytes under management, 20 petabytes scanned per month, 200M+ queries, and three clouds across 21 regions, with separate models and latencies for markets, fixed income, and mortgage. Coco Desktop plugs directly into Snowflake's RBAC, security policies, lineage, and audit with no rebuilt governance and no shadow copies or emailed files. Its responsible-AI checks ask whether AI is accurate, secure, fair, explainable, and properly governed, letting business teams self-serve in the flow of work. See [[wiki/01-music-music-music-this-is-one|This Is One — Builder Keynote Opening: Agentic Enterprise for Builders]].

### Q5. What did the separated tester and reviewer agents catch in the Coco plan verification?
> [!tip]- Answer
> James's plan runs phases A through J from Iceberg mounts to AutoML, hot-path scoring, Cortex Search tools, Coco Agent SDK packaging, and a 12-check verification harness including an end-to-end cancellation ticket to Slack. The independent tester and reviewer, kept separate from implementers to remove confirmation bias, caught two consumers sharing one stream, a costly Dynamic Iceberg Table full-refresh wrapping AI calls, a wrong AutoML path choice, and a Cortex Agent REST API versus Coco Agent SDK error. The build was then split into three implementers plus tester and reviewer before deploy via Snow App Deploy. See [[wiki/01-music-music-music-this-is-one|This Is One — Builder Keynote Opening: Agentic Enterprise for Builders]].

### Q6. How do Medtronic, the live Slack churn app, and Vercel illustrate building for impact?
> [!tip]- Answer
> Medtronic's Robbie Achola describes 150+ countries, Oracle and Hadoop debt, and 50–60,000 reports, countered by a three-pillar shift to governed AI-ready data, a Snowflake-centered semantic layer shifted left from BI tools, and conversational AI that cuts iteration from weeks to hours. The live Data Donuts Slack card shows the payoff: P0 alert at 92% churn confidence, score jump 71 to 100, cancellation-intent signal, $900M cohort LTV risk, and 24-hour director escalation running autonomously. Vercel V0 plus Snowflake App Runtime then enables one-click deploy inside the Snowflake security perimeter, inheriting governance, identity, and access without moving query results. See [[wiki/01-music-music-music-this-is-one|This Is One — Builder Keynote Opening: Agentic Enterprise for Builders]].

### Q7. Should a fragmented, governance-sensitive org prioritize the keynote's build-across plus Coco-verified approach for its first AI app?
> [!tip]- Answer
> Yes, start small with one workflow or dashboard as Vercel advises, keep distributed tables in place via Iceberg and catalog links, and require separated tester and reviewer agents plus the 12-check harness before Slack or production deploy. That preserves the keynote's speed-to-impact while honoring ICE-style RBAC, lineage, and audit with no shadow copies. It is the best fit when governance and cross-system data dominate risk; choose a simpler single-source pilot only if Iceberg linking is unavailable. See [[wiki/01-music-music-music-this-is-one|This Is One — Builder Keynote Opening: Agentic Enterprise for Builders]].
