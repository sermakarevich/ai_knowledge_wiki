---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Snowflake Summit 2026: All the Announcements and What They Mean

### Q1. What was the scale, theme, and central thesis of Snowflake Summit 2026?
> [!tip]- Answer
> Summit 2026 ran June 1–4 at Moscone Center in San Francisco with 20,000+ attendees, 500+ breakouts and 39 labs, under the theme The Agentic Enterprise co-keynoted by Sridhar Ramaswamy and Daniela Amodei. It launched 26+ capabilities across six domains on the single thesis that the agentic enterprise needs governed enterprise context, semantic context, and verified agent identity — not just compute. See [[wiki/01-key-announcements-and-takeaways|Snowflake Summit 2026: Key Announcements and What They Mean]].

### Q2. What are CoWork and CoCo, and what do they signal about Snowflake's agent strategy?
> [!tip]- Answer
> CoWork (rebrand of Snowflake Intelligence) is the personal agent for knowledge workers with Artifacts, Deep Research, User Memory, User Skills, Skill Catalog, MCP connectors for Google Drive, Salesforce and Slack, plus Slackbot, iOS app, and Excel Extension. CoCo (rebrand of Cortex Code) is the coding agent for enterprise AI development with autonomous task execution, Automations, Cloud Agents, Desktop/Mobile/Slackbot, VS Code Extension, and Vercel/Retool/Superblocks integrations. Together they are now Snowflake's primary agent surfaces for governing how workers and developers interact with enterprise data. See [[wiki/01-key-announcements-and-takeaways|Snowflake Summit 2026: Key Announcements and What They Mean]].

### Q3. How does Horizon Context work, and what are its current limits?
> [!tip]- Answer
> Horizon Context, in private preview Wave 1 inside Horizon Catalog, Collects via 5 metadata connectors (PostgreSQL, SQL Server, Tableau, Power BI, dbt), Enriches via column-level lineage, AI-generated docs, and popularity metrics, and Activates via hybrid semantic plus keyword search and automatic semantic view discovery. It is complemented by Semantic Studio in private preview for no-SQL business logic, Semantic View Autopilot in public preview for auto-created views, and the finalized Open Semantic Interchange spec with 54 vendors. The honest limit is reach: 5 preview connectors leaves heterogeneous-stack enterprises uncovered, with "Wave 1" implying more waves to come. See [[wiki/02-complete-announcements-inventory|Complete Snowflake Summit 2026 Announcements]].

### Q4. What did Summit 2026 announce for data infrastructure, AI infrastructure, and partnerships?
> [!tip]- Answer
> Infrastructure went GA with Apache Iceberg v3 (deletion vectors, row lineage, variant type, default values), Storage for Iceberg Tables via Horizon Catalog on Apache Polaris, and Openflow on Apache NiFi, plus public-preview Zero-Copy Integrations for SAP, Salesforce, Workday, AVEVA, and IBM and preview Datastream as Kafka-compatible streaming with inherited governance. AI infrastructure added preview Cortex Training for in-Snowflake fine-tuning of Qwen and Mistral with up to 2x more runs per GPU budget, soon-GA Adaptive Compute, GA Grok alongside Claude, GPT, Gemini, Llama, Mistral, and DeepSeek, and public-preview auto-gen agents for Marketplace listings. Partnerships centered on the Natoma MCP-gateway acquisition intent, expanded Anthropic/Claude powering Cortex AI, a $6B 5-year AWS Graviton plus AI pact across 10 new regions, preview bi-directional Collibra integration, the dbt Labs plus Fivetran merger, and Thomson Reuters at up to 3.4x faster workloads. See [[wiki/02-complete-announcements-inventory|Complete Snowflake Summit 2026 Announcements]].

### Q5. Why is AI Agent Identity a new security primitive, and what does it enforce?
> [!tip]- Answer
> Traditional IAM was designed for human users, not autonomous agents that act, call tools, and chain permissions on their own. AI Agent Identity, now GA, gives every agent cryptographic verifiable identity before data access, per-agent RBAC not inherited from user credentials, dynamic masking by agent type, and complete observability audit trails. That combination is now table stakes for any production agentic deployment in Snowflake. See [[wiki/03-ai-agent-identity-security-primitive|AI Agent Identity: the new security primitive for agentic AI]].

### Q6. How does Atlan position itself relative to Summit 2026's context announcements?
> [!tip]- Answer
> Atlan layers on top of Snowflake as the context plane, delivering at GA scale what Summit points toward: 100+ GA connectors versus Horizon Context's 5 in preview, GA Context Engineering Studio versus Semantic Studio in private preview, and 690,000+ Context Agent descriptions across 50+ customers versus Cortex Sense runtime enrichment inside Snowflake's boundary. It grounds the claim as a founding Open Semantic Interchange member, Snowflake partner, and Snowflake's 2025 Data Governance Partner of the Year, translating definitions, procedures, and policies into a single Enterprise Data Graph with a 38% text-to-SQL gain and 400+ enterprise adopters. See [[wiki/04-where-atlan-fits-faq|6. Where does Atlan fit in Snowflake's Summit 2026 announcements?]].

### Q7. Should a heterogeneous-stack data team standardize on Horizon Context now, or layer Atlan over Snowflake for agentic context?
> [!tip]- Answer
> Layer Atlan over Snowflake now and treat Horizon Context as a future complement: Horizon Wave 1 covers only 5 sources in private preview while Atlan already provides 100+ GA connectors, GA studio workflows, and proven description generation at enterprise scale. Adopt GA AI Agent Identity and Cortex Sense inside Snowflake for identity and runtime assembly, but source cross-system context from Atlan's Enterprise Data Graph until Horizon's coverage and maturity catch up, revisiting once OSI alignment and later waves land. See [[wiki/04-where-atlan-fits-faq|6. Where does Atlan fit in Snowflake's Summit 2026 announcements?]].
