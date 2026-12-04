> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# This Is One — Builder Keynote Opening: Agentic Enterprise for Builders

**In one sentence:** This opening-to-close Builder Keynote argues builders power the Agentic Enterprise through three shifts — build across fragmented data without moving it, build with AI/Coco as force multiplier, and build for impact on governed data — illustrated by Data Donuts, ICE, Medtronic, and Vercel demos.

## Key points
- The keynote frames three required builder shifts: work across all data wherever it lives without fragmentation slowing you down; use AI as force multiplier from idea to production; turn what you build into organization-wide outcomes.
- Fragmentation is named as today's true barrier: more tools, data, and workflows create expense, slow decisions, and blind spots, forcing builders to spend most time manually connecting systems.
- The Data Donuts demo builds a churn app in one prompt via Coco team workflow: 30+ tables across Snowflake-managed tables, GCP, and Databricks linked via Iceberg format and catalog-link databases with no copy-back, enriched with Cortex AI sentiment, AutoML models, Streams/Tasks hot-path scoring, and Slack alerts.
- Trust is presented as non-negotiable: ICE operates 350+ accounts, 12 petabytes of data, 20 petabytes scanned per month, 200M+ queries, 3 clouds, 21 regions, extending Snowflake RBAC, lineage, and audit to Coco Desktop with no shadow copies.
- Verification uses separated agents: a 12-check harness plus independent tester and reviewer agents catch a shared-stream race condition, a costly Dynamic Iceberg Table full-refresh with AI calls, an AutoML wrong-path choice, and a Cortex Agent REST API vs Coco Agent SDK error.
- Medtronic's Robbie Achola describes 150+ countries, legacy Oracle/Hadoop debt, and 50–60,000 reports, with a three-pillar shift to governed AI-ready data, semantic layer on Snowflake, and conversational AI, cutting iteration from days/weeks to hours.
- Vercel (transcript as "Verscell") partnership enables V0 + Snowflake App Runtime one-click deploy inside the Snowflake security perimeter, inheriting governance/identity/access; Vercel cites 100+ internal apps/agents and dogfooding internal agents in Slack.

---

## Opening: magical period, agentic control plane, ubiquitous intelligence

Verbatim framing from the transcript:

> "This is one of the most magical periods of technological change that I have personally ever seen."

> "You need an agentic control plane. This is a mission control center to ensure that every decision and action is governed, trusted, and grounded in your business context."

> "We are in an age of ubiquitous intelligence."

> "Each of us can have the power of a data scientist, an analyst, a statistician. All of this at our fingertips."

Host Carl Perry (Snowflake head of analytics) presents this as a special edition Summit Builder keynote shared virtually because the message was "far too important and frankly timely to not share," adding coding assistants are "getting better day by day" and quoting SVP of Engineering VC Raganathan:

> "this particular moment truly feels like a new renaissance age."

Claim: AI lowers the barrier between idea and execution so "the only limit being our actual imagination," with customers, colleagues, and CEOs "leaning in."

## The three shifts

| # | Shift | What it means in the chunk |
|---|-------|----------------------------|
| 1 | Build across data | Work across clouds, formats, tools, workflows "without moving any of it," treating distributed sources as a single dataset seamlessly, conversationally, in real time. |
| 2 | Build with AI as force multiplier | Go from idea to production "faster than ever before" via Coco, coding assistants, and agent teams. |
| 3 | Build for impact | Turn creations into outcomes the whole organization and customers benefit from, shortening idea-to-impact distance. |

Context: follows Day 1 keynote by Shredar on Agentic Enterprise vision and Day 2 keynote by Christian on launched data/AI capabilities; today is "about all of you, all the builders."

## Bottleneck: stitching answers across systems

Claim: every org says "data driven" but answering simple CEO product questions requires stitching numbers from multiple systems, reconciling definitions, opening "five browser tabs and slacking three different people," with uncertain accuracy, so "the investigation just stops here" — not for lack of importance but because validation is "too hard and time-consuming."

## Coco wow moment: sales transcripts inside Snowflake perimeter

Perry recounts QBR follow-up on how sales talks about analytics (forward-looking AI vs reports/dashboards): transcripts already sat "inside of Snowflake's data perimeter," he was given access, judged volume too large to read manually, and prompted Coco to analyze full transcript list for analytics-focus, AI involvement, themes, and resonance, yielding a "directionally accurate answer" pending data-science validation at "mind-boggling" speed.

Claimed shift: "not just about accessing the data. It's being able to work across all of it in the moment."

## Demo fiction: Data Donuts and the dream team

Scenario: fictional "Data Donuts" with good product but creeping churn; CEO wants in-the-moment understanding and saves, not a two-week-late static dashboard. On stage: James Chaar (senior developer advocate) and Anastasia Stefanska (TUI data team lead, data superhero, Berlin) via Zoom after a "can you get me data real quick" page.

Retention-team goal: tool turning at-risk support writers into satisfied customers, "right now."

### Architecture stated by Anna

- Fragmentation: 30+ tables across 3 systems — Snowflake-managed tables, GCP, Databricks — covering support tickets, marketing, browsing, loyalty, purchases, returns.
- Interoperability constraint: "never ever copy it back together to Snowflake"; use Iceberg format and catalog-link databases; data stays in place as single source of truth via dynamic Iceberg table in Snowflake.
- Enrichment: AI sentiment score via Cortex AI functions (later demo notes pivot to AI_COMPLETE with JSON schema to get floats).
- Training: several ML models in parallel via AutoML skill, "let the best one win," no manual tuning.
- Hot path: Streams + Tasks score churn probability on each new ticket; threshold breach alerts retention team in Slack immediately; underlying table refreshes hourly.
- Retrieval: Cortex Search + semantic view for Cortex Analyst to find similar cases/patterns.
- Packaging: Snowflake App Runtime using Coco Agent SDK, deployed with Snow App Deploy; retention team handles cases, management sees anomaly trends in Slack.
- Execution: "oneshot prompt" pasted into Coco; Coco plans first via team workflow skill spinning autonomous agents with auto-mapped dependencies; parallel explorers then single planning agent.

Anna on becoming builder: analyst role had "clear scope and fixed boundaries" but "Coco removed the boundary"; founded Women on Snowflake with Isabella, became squad member then Data Superhero; community synergy example cites Sophia (data engineering) and RII (thought leadership); closes "may the Koko be with you."

## Trust: governance, ICE at scale

Claim: working across data is "not just about speed" but "security, governance, and observability" with "zero room for error."

Guest: ICE speaker on markets, fixed income and mortgage — three segments with own models, latency, consumers.

| ICE scale stated | Value |
|---|---|
| Snowflake accounts | over 350 accounts |
| Data under management | 12 petabytes of data |
| Scanned per month | 20 petabytes scanned every month |
| Queries | more than 200 million queries |
| Clouds / regions | three clouds, and 21 regions |

Governance claims:
- Foundational problem solved with Snowflake role-based access control balancing accessibility and safety.
- AI raised the bar: self-serve exploration multihold demand; governing "how AI interacts with sensitive data at scale."
- Coco Desktop "plugs directly into Snowflake's existing governance model" — access control, security policies, lineage carry through automatically, no rebuilt governance, no shadow copies, no "can you send me the file."
- Result: business teams get answers without tickets/days wait; cross-domain questions (accounts, revenue trend, products owned, risk, quarterly change) happen "in the flow of work."
- Day-to-day example: sales rep prepping for major account meeting gets account health, revenue, usage in one place plus Customer 360 skill in Coco Desktop asking "the way they would ask a colleague," grounded in governed data.
- Responsible AI framework (ICE): five checks — "Is the AI accurate? Is it secure? Is it fair? Is it explainable? And is it properly governed?" — embedded in build/ship; Coco Desktop extends access policy, audit trails, protections, not a new risk surface.
- Path: "start with governance architecture then expand access" to more teams/use cases.

Platform claim: openness/interoperability foundational — Apache Iceberg tables, Apache Polaris for open catalogs, Open Semantic Interchange so semantics flow across systems.

## Build with AI: benchmark watchdog and plan review

Internal example: Rudy (focused on making Snowflake faster/cost-effective) notes customers run flawed evaluations — suboptimal config, constrained-network test that should run in-cloud near platforms, or outdated online benchmark — discovered days/weeks later. In "a couple of days" he prototyped Coco detection of benchmarking workloads and off-signals in real time, enabling account teams to intervene in the moment.

James walks Coco plan phases:

| Phase | Content stated |
|---|---|
| A | Foundation: 4 schemas (AI, features, ML, agent) + Slack needs; mount Iceberg tables on GCS via cloud-link databases (live open-catalog connection, no copy); same for Databricks Unity Catalog as native tables. |
| B | Precompute AI features; pivot noted from AI sentiment to AI_COMPLETE with JSON schema; two append-only streams on support tickets. |
| C | Dynamic table / "turn features" Iceberg dynamic table. |
| D | AutoML model build: prep, feature engineering, tuning, evaluation, host best. |
| E | Hot path procedure scoring ticket/customer, research, Slack alert on risk. |
| F–G | Tools for Coco agent: Cortex Search over ticket subject/description/comments + semantic view for Cortex Analyst. |
| I | Autonomous monitoring agent; deploy via Snow App Deploy. Correction noted: use Coco Agent SDK for reasoning, not Cortex Agent REST API. |
| J | Verification: 12 checks including end-to-end critical-cancellation ticket flowing to Slack. |

Revisor-driven fixes stated: two consumers sharing one stream would silently break hot path (fixed with two append-only streams); AI call inside Dynamic/Iceberg table would be costly full refresh; wrong AutoML path and SDK vs REST API caught by agent that didn't write code; split into 3 implementers (A / B–G / native app) + separate tester + independent reviewer to remove confirmation bias.

Perry summary: "barrier between the question … and a working solution has completely collapsed" from months to minutes/days at prototype scope.

## Medtronic: from dashboards to agentic BI

Guest: Robbie Achola, Executive Senior IT Director Data and Analytics at Medtronic (video; mission "elevate pain, restore health and extended life," 150+ countries, M&A technical debt, legacy Oracle/Hadoop/multiple systems).

Three-pillar AI strategy stated:
1. Governed and AI-ready data.
2. Shift-left: build semantic layer on data platform (Snowflake) not in BI tools.
3. AI-powered BI: static dashboard to conversational AI — tagline "go beyond your dashboard with AI."

Claims: Coco + "co-works" accelerate consolidation/modernization and migration of semantic logic from PowerBI/Tableau/Business Objects at speed impossible for 50–60,000 reports; transforms pipeline development, code generation/reviews, data-quality checks, continuous deployment; business teams build in hours not weeks/months without being tech experts; users "talk directly to the data" even on mobile; AI moving "from experimental to real production scale"; "vibe coding" and LLMs transform SDLC requirement-to-deployment.

## Build for impact: live churn Slack app

James reports built artifacts: 3 Iceberg tables (Snowflake, GCS, Databricks via catalog-link), dynamic Iceberg churn-features table, AI_COMPLETE enrichment, ML churn-likelihood model, hot-path scorer + Slack trigger on threshold, Cortex Search + Cortex Analyst tools, Coco Agent SDK analysis for retention actions.

Slack retention-alerts card example stated:
- P0 immediate action, 92% churn confidence.
- Customer identity strip: churn score 71 → 100.
- Trigger: customer comment.
- Top signals include cancellation intent +1 ("strongest possible"), service experience.
- Cohort LTV risk $900 million ("most expensive doughnuts"), recommended 30-minute review with segment lead; escalates pinging director if no action in 24 hours.

Claims: every piece built by agent team from one prompt; runs autonomously — monitored, scored, routed, proactive Slack posts so humans skip manual investigation/report pulls; retention team gets who/why-in-own-words/what-to-do with owners.

Democratization claim: James is professional developer but now "anyone can become a builder" via Coco plus Vercel, Superblocks, Retool; missing piece was direct connection to trusted governed data, now via Snowflake partnerships — "never have to choose between speed and trust."

## Vercel × Snowflake: V0 to governed deploy

Guest: GMO Roush, CEO/founder of "Verscell" (Vercel in transcript spelling). Claims:
- AI collapsed idea-to-production distance, shifting mindset from software scarcity to abundance, democratizing creation "the way … the internet democratized publishing."
- Vercel dogfoods: 100+ internal apps/agents, internal agents in Slack/conversations, faster experimentation, less dependence on central engineering queue.
- Snowflake as "unfair advantage": build on existing governed business context without moving/duplicating data, staying in loved workflows.
- Integration: Vercel V0 + Snowflake App Runtime, one-click deploy into Snowflake account; app runs inside account/security perimeter, query results stay in Snowflake, inherits governance/identity/access.
- Demo notes: coding agent uses Snow App CLI under hood, explores data, honors Vercel design system/brand for interactive filtered visualizations, shared/publishing/deployment model governed in Snowflake; "prompt to deploy governed application in minutes," "one minute to wow."
- Advice: start small — one workflow/dashboard/internal process — prototype in V0, connect Snowflake, deploy.

Perry synthesis: build in known tools, deploy into Snowflake with controls — empowering builders while maintaining enterprise control.

## Closing recap, community, sign-off

Recap of three meanings: build across systems/tools/formats/workflows without moving data; build with AI force multiplier idea-to-production faster than thought possible; build for impact empowering more people on trusted data. Claim: transformative solutions once took coordination/time/specialists; now "ambition, a good idea, and the right tools" suffice because entry barrier disappeared while domain expertise still matters.

Community: nominate helpful Snowflake community members for Community Awards through July 1st at snowflake.com/community-awwards; thanks to Snowflake Squad, user groups, open-source contributors, Streamlit/Connect creators, Data Superheroes and in-room members.

Final line verbatim:

> "Let's frigin build."

**Covers:** Opening segment of the Builder Keynote transcript. (Chunk file 01-music-music-music-this-is-one.md in this 1/1 job in fact contains the full opening-to-close keynote narrative summarized above; no outside facts added.)
