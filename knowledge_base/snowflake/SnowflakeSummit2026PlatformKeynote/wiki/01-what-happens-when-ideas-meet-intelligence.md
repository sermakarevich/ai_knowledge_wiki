[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# What happens when ideas meet intelligence?
**In one sentence:** The keynote argues that turning ideas into production fast requires the agentic enterprise powered by Snowflake as one unified AI-and-data platform, then announces renames to Coco and Co-work plus a full lifecycle of ease-of-use, trust, openness, and personal-agent innovations to deliver it.

## Key points
- Opening demo frames the thesis as Cortex Code collaborating live with R Tyler to turn ideas into production fast via the agentic enterprise on a unified architectural foundation.
- 2012 diagnosis was two failures — siloed structured vs semi-structured single-cluster systems and impossible consistent governance plus knob-heavy complexity — answered by three principles: all data, all compute (decoupled, 10x compute ≈ near-linear gain without more cost), all users (zero-maintenance).
- Decade-long anti-silo expansion covered geography (cross-cloud/cross-region), sharing (global network/marketplace), Iceberg interoperability with unified governance, native unstructured data, plus Snowpark for Python/Java/Scala, Unistore and Snowflake Postgres for transactional workloads, and Snowpark Container Services for any containerized/AI app under one governance model.
- Unifying AI and data is presented as mandatory to avoid recreating silos/governance fractures, unlocking a flywheel where data makes AI smarter and AI makes the data platform faster, simpler, and more productive.
- Product renames anchor the control plane: Cortex Code becomes Snowflake Coco (CoCo/Koko) and Snowflake Intelligence becomes Snowflake Co-work, with hundreds of launches per quarter and Coco at the forefront of the data lifecycle.
- Trust is built via Horizon Catalog with intent-driven governance, Horizon AI guardrails, agent identity, data movement policies, Trust Center detections, immutable backups with retention lock, multi-party approvals, and Horizon Context for agents.
- Performance/cost/business-continuity claims include adaptive compute ≈2x faster than Gen 1 warehouses, new interactive compiler 40x faster compile / 3–4x workload speedup in one large-customer test, Unistore engine ≈8x latency/throughput gain, next-gen account replication ≈20x faster with SLA-backed RPO, and 300+ workloads failing over transparently in last year's cloud-provider outage.
- Co-work evolution toward ubiquitous intelligence adds personal work agent with multi-agent orchestration and user memory, scheduled tasks, next-gen governed artifacts, plus Cortex Sense runtime lifting accuracy from 24% to 83% on one eval set, and NATO acquisition connectivity to 100+ business systems.

---
## Opening — ideas meet intelligence
**Covers:** Keynote opening, Cortex Code demo, agentic enterprise vision and platform architectural foundations.

Verbatim opening:

> "What happens when ideas meet intelligence? Progress is accelerated. Creativity is amplified. Inspiration becomes impact."

> "What you just saw wasn't magic. It was Cortex Code collaborating with R Tyler, our live coding GJ. A few years ago [...] that would have felt like science fiction. Today that magic is reality and it's exactly what we are here to talk about. Turning your ideas to production and doing that fast."

Speaker introduces as Snowflake co-founder and chief architect (transcribed as "Aritect Benoir Dville"), links to Shria's day-before framing that "the agentic enterprise is the ultimate path to get there," and promises to dive into the architectural foundation.

## 2012 diagnosis and three principles

Two reasons data work was fundamentally broken in 2012:

1. Data was siloed — structured data trapped in traditional warehouses, semi-structured relegated to Hadoop, neither scaling beyond one single cluster; running out of capacity meant spinning up a separate system, creating yet another silo.
2. Scattered data made consistent security/governance near-impossible, plus legacy systems were inherently complex with endless performance knobs requiring armies of specialists.

Snowflake's fix was "one fully [...] platform" on three principles:

| Principle | Mechanism in chunk |
|---|---|
| All data | Seamlessly equate structured and semi-structured together, unifying warehouse and big-data systems with unprecedented performance at multi-petabyte scale |
| All compute | Pioneering decoupled compute-from-storage architecture, eliminating workload interference; "scaling your compute by say 10x delivers nearlinear performance gains without increasing the cost" |
| All users | Zero-maintenance, fully managed service that simply works for everyone |

2016 Sigmod architecture paper received "test of time award" this year, presented as validation that founding principles shaped modern data-cloud systems; described as only the beginning.

## Decade of breaking silos — data and compute

Data-side expansion:

- Geographic boundaries: global, cross-cloud and cross-region so data is never trapped by provider or location.
- Frictionless sharing: global data network and marketplace where external collaboration is as seamless as working with own data.
- Apache Iceberg: full interoperability and unified governance even when data lives in open formats outside Snowflake.
- Unstructured data: documents, audio, images, even videos now native citizens alongside structured/semi-structured, thanks to AI.

Compute/workload expansion (because unified data still silos if platform cannot support broad spectrum):

- Language boundaries: Snowpark to complement SQL, giving Python, Java, Scala developers full access with same performance and governance.
- Transactional + analytical: Unistore and Snowflake Postgres built in, no separate operational databases.
- Fully hosted apps: Snowpark Container Services to run any containerized app or complex AI workloads directly inside next to data.

Result claimed: all data, all workloads and all users together under one unified governance model, while doubling down on ease of use.

## Agentic enterprise — foundation + unified architecture

To thrive in agentic era, two needs:

1. Foundation — world's best AI agents must be powered by world's best data platform.
2. Unified architecture — both AI and data must live on single integrated platform; building isolated AI stack repeats earlier mistakes: recreating silos, fracturing governance, driving cost/complexity.

Claimed flywheel: data makes AI platform incredibly smart, which in turn makes entire data platform faster, simpler, and infinitely productive; Snowflake AI Data Cloud delivers ideal foundation for agentic enterprise.

Executive VP of Product Christian is then conjured on stage.

## Christian Kleinerman — rethink what is possible

Verbatim quote and framing:

> "Any sufficiently advanced technology is indistinguishable from magic."

- Snowflake does hundreds of launches every quarter and keeps picking up speed, innovating with AI and for AI benefit, with product/engineering teams acknowledged.
- Two standouts of last 6–12 months: Snowflake Intelligence and Snowflake Cortex Code as instantiation of control plane for productivity.
- Renames announced:
  - Cortex Code → Snowflake Coco (from "Coco" nickname; Denise suggested "koku"; "from here on no more cortex code. It is officially snowflake coco").
  - Snowflake Intelligence → Snowflake Co-work (scope broader than start, changing how we work).
- One thing to remember: "rethink what is possible," empower everyone with AI in company context with governance/security peace of mind; showcase in four acts.
- Ease-of-use inflection in last six-plus months attributed to Coco: timeline from CLI + Snowsight with Snowflake knowledge to Airflow, DVT, Spark, MCP, ACP, SDK agent teams, with Summit improvements.

Coco announcements:

- Cloud agents almost GA: Snowsight sandbox runs CLI power in Snowsight; sandbox for local CLI dev; automations via scheduled operations and async APIs; skill catalog for sharing/discovering/reusing skills and plugins, also works with Snow-work/Co-work.
- Partner ecosystem leveraging Coco acknowledged on screen.

## Sources and ingestion — OpenFlow and Data Stream

Lifecycle walk left-to-right, many items with Coco at forefront.

| Area | Announcement in chunk |
|---|---|
| Snowflake OpenFlow | Introduced year ago for structured/unstructured integration; now APIs + programmatic object model (because "Koko is the answer"); data connectivity proxy for private connectivity; new connectors: Oracle GA, Viva, Shopify |
| Snowflake Data Stream | New fully managed streaming service built directly into Snowflake; separation of storage and compute; zero-copy streaming to/from Snowflake with sub-second latency; Kafka-wire compatible; unified streaming analytics instantiating topic into Snowflake table; private preview shortly |
| AIM — AI-powered migrations | Unified migration efforts; Coco + tools accelerate legacy DB and Spark moves; anecdote RDD code moved 5x faster; Teradata virtualization — run Teradata SQL/BTE-compliant workloads, get Snowflake benefits, convert later |

## Processing — AI functions, models, code, ML, pipelines

- AI functions as common unstructured-data path; AI Complete now takes audio and video as inputs for reasoning (sentiment, classification compounding); Cortex Function Studio in public preview to create own AI functions with specialization/evals/control.
- AI Complete model parameter commitment: always latest/greatest with choice; SpaceX AI models into Cortex, private preview as of yesterday, cited as compelling on price/performance and leaderboards/benchmarks/evals.
- Agentic search in public preview: best of unstructured + structured; ask via Co-work/Cortex Agents precise analytical questions (example "how many contracts are dated in 2025"); instead of top-k RAG, leverages AI functions to extract to structured form, runs analytical query, returns precise results.
- Code bundles in public preview: take Python or Java file and deploy/run directly without wrappers/copy-paste into procedures/permissions; execute SQL/code directly or schedule.
- Machine learning full stack offline/online; training APIs claimed 2x faster, 3x cheaper than "other platforms"; Coco skills ease ML; new Cortex Training for customizing/training foundation models with fully managed fine-tuning/reinforcement learning; VS Code and Cursor extensions; GA streaming features serving feature vectors in real time down to tens of milliseconds; online A/B testing with control experiments, diverse traffic, eval, deploy.
- Transformation visual editor: new Snowsight project type "Snowsight pipeline builder," WYSIWYG visual representation/editing, bootstrap from notebook/MML package, see errors/make changes, prior preview rolling out soon.

## Consumption — Streamlit, app runtime, Coco everywhere, desktop demo

- Streamlit: 1.7 million monthly active developers and gaining; GA Streamlit hosted in Snowflake via new integration with workspaces, git, containers, faster/cheaper for data experiences.
- Snowflake app runtime in public preview: run Node.js, very soon Python, full React app; deploy via Coco or one-line `snow app deploy`.
- Snap and ask: visually give context to Coco and ask questions.
- New Coco form factors: Coco plugin for Excel, VS Code extension, Cloud Code marketplace, plus Coco for Desktop GA today combining CLI power with Snowsight usability.

Demo 1 — fictional Snow Music live tour + high-traffic apps, for data engineers/app developers:

- Coco desktop app build/skill/custom-prompt plan; prebuilt deployed live-streaming app with four cards.
- Natural-language prompt to diagnose/fix pipeline; data streamed live via Data Stream into Iceberg table, joined with Salesforce via Salesforce zero-copy connector (Fan profiles + ticket history via direct share).
- Found missing `device_type` in one task, altered task, verified; model selector set to auto with dropdown; destructive commands require user permission before execution; plan steps laid out, editable/buildable like Snowsight.

## Trust — Horizon, security, context, Thomson Reuters

Framing: trust takes time, expects consistency across security, performance, observability, governance, business continuity; Horizon Catalog is built-in universal governance solution with many Coco skills.

| Control | What chunk says |
|---|---|
| Intent-driven governance | Say "take all the PII data in my database and make sure that it is protected" → triggers classification, creates right policies, keeps governed; express intent, Snowflake handles details |
| Horizon AI guardrails | Built into Coco and Co-work earlier this year; protects against jailbreaking/prompt-injection/zero-day/high-risk threats; policy/control |
| Agent identity | Tell when code/activity is under agent context; context function usable in masking/row policies to give agents less/more visibility |
| Data movement policies | Tag-based rules e.g. data with tag shall not move to internal/external stage or be downloaded in Snowsight UI; control what AI/agents do |
| Trust Center detection | Detection package in public preview monitors unusual data transfers outside secure perimeter |
| Backups + retention lock | Immutable point-in-time snapshot of object/schema/database; retention lock impossible to delete, not even account admin; cyber-resiliency/anti-ransomware |
| Multi-party approvals | Highly sensitive ops require mandatory second-person verification; even rogue insider admin/agent cannot e.g. disable MFA alone; private preview |
| AI security checks | Trust Center checks for best practices in agent/AI configuration |

Horizon Context (part of Horizon Catalog, not different technology): collects/enriches signals, makes available to Coco, Co-work, Cortex Agents for context/semantics; semantic views continue with dozens of launches improving expressive power; metadata connectors from BI, transformation, other databases.

Customer: Thomson Reuters — Caitlin/Kaylin Hufferty:

- Customers are lawyers/tax/accounting/audit professionals whose name/reputation on line with professional liability; build to fiduciary standard; acronym WIN = "What's Important Now": keep data/products safe, invest in innovation/M&A, make TR great place to work.
- Semantic intelligence initiative: 1,500+ internal finance/business users for critical decisions daily.
- Snowflake gave governed/consistent/curated foundation across Reuters news, business, product, marketing, financials, HR, structured + unstructured with governance/access controls, enabling speed.
- Customer-360 app: product usage + sentiment + billing/collections/renewals for alerting/campaigns/digital growth; moved beyond pilot to production with finance-validated metrics embedded in workflows and responsible-AI gate before market.

## Performance, Postgres, Unistore, Observe, cost, continuity

- Adaptive compute as next-gen paradigm: lots of perf work since last Summit; mental model roughly 2x faster than original Gen 1 warehouses (mileage varies); going GA rolling out soon.
- Snowflake Postgres (most popular open-source DB): GA in February; added PrivateLink, customer-managed keys, Tri-Secret Secure; PG Lake open-source extension syncs Postgres to open interoperable lake, now managed version going GA later this year; Postgres mirroring — flip switch, Snowflake handles CDC/sync to Snowflake table with very low latency, public preview.
- Interactive workloads: interactive tables on interactive warehouses; new cluster-key sizing brings massive boost, plus pre-caching; Coco skills help optimization/clustering/key selection.
- New interactive compiler: new query compiler more memory-efficient; early workload with one largest customer shows 40x faster compile time, roughly 3–4x workload acceleration; hope "you'll never have to think about compile time again."
- Unistore engine optimization: roughly 8x latency/throughput improvement; past hybrid-table users should retry as materially better; public preview.
- Observe acquisition: logs + APM + infra monitoring Snowflake-native with competitive cost; now CLI/Coco interface for configure/triage/investigate; supports Snowflake Iceberg tables.
- Cost governance: no spend without more value in return; AI cost controls work with budgets; per-user quotas; cost governance on shared warehouse across departments/users; budget custom actions invoking stored procedure/activity on threshold.
- Business continuity: claimed best in industry; last year's cloud-provider outage saw 300+ workloads fail over with business continuing; next-gen account replication uses logs, roughly 20x faster, enabling SLA-backed RPO assurance on latency/data gap.

Demo 2 recap + governance enforcement:

- Earlier pipeline cards flipped green; root cause confirmed as missing `device_type` column, diagnosed and fixed.
- Snap and ask: refresh engagement chart, drag section, click Explain to give Coco visual context and deep insights into engagement drop.
- Co-work as tour-ops employee requesting VIP list with contact info: masked/refused due to policies despite agent table access.
- DMPs and agent identity are first-class objects like database/table (`CREATE` statements shown); violations viewable plus Trust Center holistic view with scanners; AI guardrails protect runtime prompt injection.
- Export to external stage blocked by data movement policy — presented as real policy failure, not user/AI error.

TL;DR quoted: "We work very hard to earn and maintain your trust."

## Openness, sharing, collaboration, zero-copy, Under Armour

Interoperability commitment: nobody feels locked in; forefront of Apache Iceberg spec with broadest V3 implementation, shaping V4; Iceberg REST catalog interfaces from Apache Polaris folded into Horizon Catalog; claimed only vendor with full bidirectional support/interop between catalogs/engines allowing reads/writes whether managed by Horizon or external; Snowflake managed storage for Iceberg tables GA for AWS/Azure, coming shortly for GCP; led open semantic interchange group with growing sign-ups.

Sharing (introduced 2018, roughly half in room use regularly internally/cross-org); invest in sharing semantic views, agents, models with no data or business-logic silos:

- AI-ready listings/shares: Coco makes super-easy to create semantic view/agent and update listing/share.
- Reshare freely now GA (removes "you cannot do that" triangle when resharing received share).
- Open sharing in public preview: via Iceberg + Iceberg REST Catalog, make data available to non-Snowflake consumers.
- Multi-party collaboration: multiple parties/roles (data contributor vs analytics-only) in single secure environment starting from clean rooms but on broader global collaboration; Netflix cited as forefront building partner clean rooms; now GA.
- Zero-copy partnerships: Salesforce start, now Workday Data Cloud, IBM Z/OS DB2 mainframe, Aveva Connect industrial data, SAP integration GA (most-requested); plus query-across from Redshift/Postgres/other sources so Co-work + Snowflake AI works on data sitting elsewhere.

Customer video + guest: Under Armour — Patrick D. Roso, Chief Data and AI Officer, 7-year Snowflake family, 5–6 years from transactional to true partnership:

- Fragmented/unstructured/inconsistent-attribute data consolidated to uniform trusted view; conversational AI surfaces first question plus deeper insight to drive decision/action at technology speed.
- Signal-strength concept: delivered data through rigorous trusted process; interoperability lets business bring own apps to enterprise data via hybrid/dynamic tables and performance features.
- Internal ADA agent for chat/engagement; reimagining transformation with Elementum as Snowflake partner — repurposing workflows, not just more data/reports, delivering business outcomes, transforming workflows as AI evolves.

Takeaway: committed to unsiloing data and making data/semantics interoperable.

## Co-work as ubiquitous intelligence — Samsung, personal agent, Cortex Sense

Era shift: IT report requests taking days/weeks → BI democratizing access → now ubiquitous intelligence where each person has power of data scientist/analyst/statistician plus follow-up agent at fingertips; Co-work goal from CEO to frontline, F1 pit crew / Iron Man Jarvis analogy, evidence-based no-gut decisions.

Recent Co-work: skills, MCP, deep research, mobile app, reusable artifacts — all GA last month.

Customer: Samsung — Jung Su, Galaxy S26 flagship launch:

- Tracks massive streams: global share, granular segments, online traffic, hourly sales, pricing, reviews; volume manageable, velocity was challenge — traditional analytics surfaced why conversion down only after missing action window/attention.
- Built "Shoppers Insight Action" (CIA) on Co-work that reasons/acts, not just retrieves: comparing S26 vs last Amazon launch plans steps, reconciles signals, synthesized answer; hours → seconds when troubleshooting real-time.
- AX = AI-based process transformation: redesigned process, agent sits in middle watching signals, proposing/routing actions so regional spike triggers creative/budget/inventory shift in hours not weeks, from manual handoffs/spreadsheets/dashboards/meetings to continuous AI-assisted flow embedded in daily tools with next-best-action.
- Scale: ~1,000 executives/sales/marketers globally, non-scientists owning targets/strategy/roadmap, shifting from data-team bottleneck to every leader as own analyst.
- Roadmap: from operational efficiency to discovering new opportunities via product edge, competitive intelligence in single AI-driven view before market moves, suggesting new strategies/segments/experiences.

Co-work personalization announcements:

- From agent picker dropdown to personal work engine: personal agent with multi-agent orchestration routing requests, user memory learning likes/patterns to inform responses, still governed/secure; plus personal skills, personal MCP connectors, scheduled tasks (e.g. send analysis weekly/monthly).
- Next-gen artifacts: not just dashboards but governed view of live trusted data; create in Coco, certify, publish to Co-work for collaboration/sharing — future of data-driven agentic enterprise.
- Cortex Sense: runtime capability auto-enhancing agents by gathering context from Snowflake data/activity (e.g. knowing data-scientist preferences); works for Coco and Co-work; one eval set comparison shows accuracy 83% with Sense vs 24% without (mileage caveat).
- NATO acquisition: connects Coco/Co-work with 100+ business systems for enterprise connectivity (noted as mentioned yesterday by Shrar).

Demo 3 — VP of sales with personal work agent:

- No picker, everything personal; "start my day" looks at MCP email/Slack plus account data for revenue/engagement; automations avoid repeating prompt via 6 a.m. daily-brief email (example sent ~4 hours prior).
- Artifacts → Shared with me; interactive dashboards; Miami VIP surge ~45% follow-up "what is driving this VIP surge?" with deep research spawning team of sub-agents for deep insights.
- Cortex Sense cross-artifact reasoning: generic prompt "which cities had strong fan engagement but underperformed on merchandise sales in the last quarter" combines unrelated artifacts; contrasts earlier San Francisco engagement drop with Miami VIP surge.
- Sharing via link + Slack MCP connector; message delivered 10:44 clickable to artifact; tool-use inspectable.

Closing recap: friction elimination, trust, open/interoperable, control plane for everyone (Coco + Co-work); data + models + software/application connections complete agentic enterprise.

Final invitation verbatim: "rethink what is possible," Snowflake takes you "from the era of can we to shall we," "dream about what you want to accomplish. And with Snowflake, you can make it happen."

**Covers:** Keynote opening, Cortex Code demo, agentic enterprise vision and platform architectural foundations.
