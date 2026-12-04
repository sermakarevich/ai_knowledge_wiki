> [[index|Wiki]] | [[summary|Summary]]
# Snowflake Summit 2026: All the Announcements and What They Mean — Digest

## 1. [[wiki/01-key-announcements-and-takeaways|Snowflake Summit 2026: Key Announcements and What They Mean]]
**In one sentence:** Snowflake Summit 2026 (June 1–4, Moscone Center, San Francisco) launched 26+ capabilities across six domains on the single thesis that the agentic enterprise requires governed enterprise context, semantic context, and verified agent identity — not just compute.
## Key points
- Summit 2026 drew 20,000+ attendees (June 1–4, Moscone Center, San Francisco) and announced 26+ new product capabilities across six domains.
- The event theme was The Agentic Enterprise, co-keynoted by CEO Sridhar Ramaswamy and Anthropic President Daniela Amodei.
- CoWork and CoCo (rebrands of Snowflake Intelligence and Cortex Code) are now Snowflake's primary agent surfaces.
- Horizon Context shipped 5 metadata connectors in private preview Wave 1, versus Atlan's 100+ connectors in GA.
- AI Agent Identity reached GA, requiring cryptographic identity, per-agent RBAC, and a complete audit trail for every agent.
- The program included 500+ breakout sessions and 39 hands-on labs.
- Every major announcement (CoWork, CoCo, Cortex Sense, Horizon Context, AI agent identity) extended Snowflake's stack toward governed data, semantic context, and verified identity for agents at scale.

## 2. [[wiki/02-complete-announcements-inventory|Complete Snowflake Summit 2026 Announcements]]
**In one sentence:** Snowflake announced 26+ new capabilities across six domains — AI agents and productivity, context and semantics, security and governance, data infrastructure and interoperability, AI infrastructure, and partnerships — inventoried as a complete table with four announcements flagged as decision-relevant for data teams.
## Key points
- Summit 2026 delivered 26+ new capabilities across six domains: AI agents and productivity (CoWork, CoCo), context and semantics (Horizon Context, Cortex Sense), security and governance (Agent Identity, AI Security Posture Management), data infrastructure and interoperability (Apache Iceberg v3, Datastream, Openflow), AI infrastructure (Cortex Training, Adaptive Compute), and partnerships (Anthropic, AWS, Natoma).
- AI agents and productivity: Snowflake CoWork (GA, rebrand of Snowflake Intelligence) ships Artifacts, Deep Research, User Memory, User Skills, Skill Catalog, MCP connectors for Google Drive, Salesforce, and Slack, plus Slackbot, iOS app, and Excel Extension; Snowflake CoCo (GA, rebrand of Cortex Code) ships autonomous task execution, Automations, Cloud Agents, CoCo Desktop/Mobile/Slackbot, VS Code Extension, and integrations with Vercel, Retool, and Superblocks; Skill Catalog (GA) enables enterprise-wide discovery and reuse of skills.
- Context and semantics: Horizon Context (Private Preview Wave 1) Collects via 5 metadata connectors (PostgreSQL, SQL Server, Tableau, Power BI, dbt), Enriches via column-level lineage, AI-generated docs, and popularity metrics, and Activates via hybrid semantic + keyword search and automatic semantic view discovery; Semantic Studio (Private Preview) defines shared business logic without SQL; Semantic View Autopilot (Public Preview) auto-creates and refines semantic views; Cortex Sense (GA within CoWork + CoCo) assembles data, business definitions, and operational knowledge at runtime with 86% accuracy on structured questions with full business context vs. 24% for generic models; Open Semantic Interchange specification finalized with 54 vendors including Atlan, Collibra, dbt Labs, Databricks, ThoughtSpot, Informatica, and BlackRock.
- Security and governance: AI Agent Identity (GA) provides cryptographic verifiable identity per agent, per-agent RBAC not inherited from user credentials, complete audit trails, and dynamic data masking by agent type; AI Security Posture Management (Public Preview) adds continuous monitoring, ML-driven threat detection, Data Exfiltration Policies, Multi-Party Authorization, and Cortex Guard against exfiltration, ransomware, prompt injection, and jailbreak; Connected Audit Access (Private Preview) and External Engine Access Management for Spark/Databricks (Private Preview) round out the domain.
- Data infrastructure and interoperability: Apache Iceberg v3 (GA May 2026) claims broadest support for deletion vectors, row lineage, variant type, and default values; Storage for Iceberg Tables (GA) via Horizon Catalog powered by Apache Polaris with bi-directional read/write; Zero-Copy Integrations (Public Preview) for SAP, Salesforce, Workday, AVEVA, IBM; Datastream (Preview) Kafka-compatible streaming with inherited governance and lineage; Openflow (GA) on Apache NiFi with BYOC or Snowflake-managed plus AI migration assistance.
- AI infrastructure: Cortex Training (Preview) fine-tunes open-weight models (Qwen, Mistral) inside Snowflake with no data movement, up to 2x more training runs per equivalent GPU budget, plus reinforcement learning; Adaptive Compute (GA soon) auto-optimizes compute mix in real-time; Grok (GA) joins Claude, GPT, Gemini, Llama, Mistral, DeepSeek in Cortex AI; Auto-gen Agents for Data Shares and Listings (Public Preview) generates agents for Marketplace datasets.
- Partnerships and ecosystem: Natoma acquisition (intent announced May 27) for MCP gateway with identity verification, access policies, and tool-call-level audit; Anthropic expansion (GA, Claude 3.5 Sonnet+ powers Cortex AI/CoWork/CoCo, Daniela Amodei keynoted); AWS $6B 5-year Graviton + AI commitment with 10 new regions; Collibra bi-directional integration (Preview, GA targeted Q3 2026) aligned to OSI; dbt Labs + Fivetran merger with joint vision "trusted agents using open data infrastructure principles" and dbt Core v2.0 alpha (Snowflake, BigQuery, Databricks, Redshift); Thomson Reuters platform with workloads up to 3.4x faster.

## 3. [[wiki/03-ai-agent-identity-security-primitive|AI Agent Identity: the new security primitive for agentic AI]]
**In one sentence:** AI Agent Identity (now GA) makes cryptographic, verifiable per-agent identity with per-agent RBAC, dynamic masking, and complete audit trails table stakes for production agentic deployments in Snowflake because traditional IAM was designed for humans, not autonomous agents.
## Key points
- Traditional IAM was designed for human users, not autonomous software agents.
- AI Agent Identity is now GA as the new Snowflake security primitive for agentic AI.
- Every agent gets cryptographic, verifiable identity before data access.
- Per-agent RBAC is not inherited from user credentials.
- Dynamic data masking applies by agent type.
- Complete AI agent observability audit trails record all agent activities.
- Cryptographic agent identity is now table stakes for any production agentic deployment in a Snowflake environment.

## 4. [[wiki/04-where-atlan-fits-faq|6. Where does Atlan fit in Snowflake's Summit 2026 announcements?]]
**In one sentence:** Atlan layers on top of Snowflake as the context plane, delivering at GA scale what Summit 2026 announcements are building toward.
## Key points
- Atlan layers on top of Snowflake as the context plane, delivering at GA scale what Summit's announcements are building toward.
- Atlan ships 100+ connectors versus Horizon Context's 5 in preview.
- Atlan Context Engineering Studio is GA versus Semantic Studio in private preview.
- Atlan Context Agents have generated 690,000+ descriptions across 50+ enterprise customers versus Cortex Sense's runtime enrichment within Snowflake's boundary.
- Atlan is a founding member of the Open Semantic Interchange working group.
- Atlan is a Snowflake partner and Snowflake's 2025 Data Governance Partner of the Year.
- Summit 2026 validates Atlan's category (Atlan product stats; Snowflake Partner of the Year reference).
- Atlan translates business knowledge, including data definitions, working procedures, and governance policies, into context AI can use via a single Enterprise Data Graph, with a 38% text-to-SQL accuracy gain in Atlan's AI Labs benchmark and adoption by over 400 enterprises representing $10T+ in market cap.

## The argument in five moves
1. Summit 2026 frames the agentic enterprise as needing governed enterprise context, semantic context, and verified agent identity, not just compute.
2. That thesis is made concrete in 26+ capabilities across six domains, with CoWork and CoCo as the primary agent surfaces.
3. Context and semantics become the deciding layer through Horizon Context, Semantic Studio, Cortex Sense, and the OSI standard.
4. Security catches up to autonomy through AI Agent Identity, making per-agent cryptographic identity, RBAC, masking, and audit the baseline for production agents.
5. Atlan positions itself as the context plane on top of Snowflake, delivering at GA scale what Summit's preview-stage context announcements point toward.
