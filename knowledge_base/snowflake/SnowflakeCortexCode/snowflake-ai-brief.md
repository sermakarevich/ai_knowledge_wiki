# Snowflake AI in Late 2026 — Interview Brief
## Team context: embeds with large enterprises, prototype to governed production, patterns ship back into platform

This brief is in simple language. Abbreviations are expanded on first use.

---

## 1. Snowflake Cortex AI (Artificial Intelligence) — the overall AI layer

**What it is in simple language:** Cortex AI is Snowflake's built-in AI toolkit that runs next to your data. You do not move data out to an outside model. You call models from Structured Query Language (SQL), Python, or an Application Programming Interface (API), and Snowflake handles model routing, compute, and permissions.

**Maturity / availability:** Production-stable in 2026. Consultant and Snowflake sources describe Cortex Analyst, Cortex Search, and Artificial Intelligence Structured Query Language (AISQL) functions as Generally Available (GA) and past experimentation. Cortex Agents are newer but rolling out broadly in 2026. Pricing moved April 1, 2026 to a separate Artificial Intelligence (AI) Credit currency: about $2.00 per credit global, $2.20 regional.

**Governance angle:** Everything runs inside Snowflake's security border. Role-Based Access Control (RBAC), masking, row access, and lineage that already protect tables also protect AI calls. No separate vector database or copy needed.

---

## 2. Large Language Model (LLM) functions / AISQL functions

**What it is:** Ready-made SQL and Python functions that call leading LLMs. Examples: `AI_COMPLETE` (generate text), `AI_SUMMARIZE`, `AI_CLASSIFY`, `AI_FILTER`, `AI_AGG` (summarize across rows), `AI_EXTRACT`, `AI_EMBED` (make vectors for search), `AI_SENTIMENT`, `AI_REDACT` (remove Personal Identifiable Information (PII)), `AI_PARSE_DOCUMENT`, `AI_TRANSCRIBE`.

**Maturity:** GA. Docs list support for models from OpenAI, Anthropic, Meta, Mistral AI, DeepSeek. Timeline in 2026: March — `AI_COMPLETE` preview for document inputs, April — `AI_COMPLETE` document intelligence and `AI_PARSE_DOCUMENT` image extraction in LAYOUT mode go GA, May — `AI_EXTRACT` confidence scores go GA, `AI_CLASSIFY` for documents in Public Preview, `AI_COMPLETE` preview for video/audio.

**Governance angle:** Access granted per function (`GRANT USE AI FUNCTION`). Needs `SNOWFLAKE.CORTEX_USER` role. Cross-region inference control (`CORTEX_ENABLED_CROSS_REGION`) matters for data residency. Token-based billing; usage visible in `CORTEX_FUNCTIONS_USAGE_HISTORY`. Content filter via Cortex Guard (`guardrails: true` in older COMPLETE) and newer Cortex AI Guardrails.

---

## 3. Cortex Search — managed search for Retrieval-Augmented Generation (RAG)

**What it is:** A fully managed search service for documents, tickets, knowledge bases. It mixes keyword search (exact words) and vector search (meaning-based) — called hybrid retrieval. You point it at a text column, it builds and refreshes an index, you query in fuzzy natural language. Built for RAG, which means: fetch the right passages, then let the LLM answer from them.

**Maturity:** GA, with March 12, 2026 updates newly GA: multi-index search (several searchable columns in one service), custom vector embeddings (bring your own embeddings), enhanced Search tool for Agents with dynamic filters, columns, result counts, time-decay. Replication to other accounts in same organization became GA April 2026. Cloning not supported.

**Governance angle:** Respects row-level security [inference: enforced via base table policies, verify per release]. Index size + persistence time drive cost. Separate view `CORTEX_SEARCH_DAILY_USAGE_HISTORY`. Best practice from field: use filtered, scoped services per use case, not one giant index — faster builds, cleaner permissions.

---

## 4. Cortex Analyst — natural language to SQL over structured tables

**What it is:** Ask a business question in plain English, get an answer from tables. It uses a Semantic View (a saved description of tables, joins, and business meanings) to write SQL, run it on a warehouse, and explain the result.

**Maturity:** GA and production-stable in 2026. Standalone API billed per message: ~67 AI Credits per 1,000 messages (~$134 global, ~$147 regional) plus warehouse compute for each generated query. Via Agents it is token-billed. Metered separately since April 2026 in `CORTEX_ANALYST_USAGE_HISTORY`.

**Governance angle:** Key interview point: Semantic Views inherit masking and row-access policies from base tables. Policies that secure data for human SQL also secure natural-language SQL. Cost risk: every agent retry is a new billable message plus warehouse spin-up — agents emit ~4x tokens of chat [per published vendor telemetry cited in blogs]. Needs budgets, caching, scoped semantics.

---

## 5. Cortex Agents + Snowflake Intelligence (now Snowflake CoWork) + Cortex Code (now CoCo)

**What it is:** Cortex Agents is the builder runtime for multi-step AI agents. You declare in text/config: orchestration model, tools, instructions. Snowflake handles routing, tool calls, and assembly. Tools include: Cortex Analyst (structured data), Cortex Search (unstructured data), analytical search (counts/trends over documents, Public Preview), Python code execution in a sandbox, Data to Chart, custom tools, Model Context Protocol (MCP) tools. Snowflake Intelligence — renamed Snowflake CoWork, live at ai.snowflake.com — is the ready-made work agent for business users. Cortex Code — renamed CoCo — is the developer coding agent for data work.

**Maturity:** Agents rolling out broadly through 2026; enterprise hardening at Summit 2026 (June 1-4). Features added for scale: multi-agent orchestration, long-running requests, Git-backed versioning with instant rollback, agent lineage (Sept 2, 2026: see what data an agent can reach via its tools), `agent_type` in `QUERY_HISTORY` (July 27, 2026: `CORTEX_AGENT`, `CORTEX_LITE_AGENT`, `EXTERNAL_AGENT`).

**Governance angle:** Every tool call is checked against the caller's Snowflake roles. New in 2026: AI Agent Identity (GA at Summit) — cryptographic identity per agent, per-agent RBAC not just user inheritance, masking by agent type, full audit trail. Cortex AI Guardrails (see below) cover Agents/CoWork. Spending controls and data isolation per team.

---

## 6. Snowpark for Python / Machine Learning (ML)

**What it is:** Snowpark lets engineers and data scientists write Python (also Java, Scala) DataFrames and User-Defined Functions (UDFs) that run inside Snowflake on Massively Parallel Processing (MPP) compute. No export to a laptop or separate platform. Snowpark Machine Learning (ML) adds modeling, registry, and serving. Snowpark Container Services (SPCS) runs Open Container Initiative (OCI) containers on Snowflake-managed compute pools (including Graphics Processing Unit (GPU) pools) for custom runtimes, full apps, and Large Language Model (LLM) serving.

**Maturity:** GA for core Snowpark Python, Model Registry (models as first-class schema objects), and SPCS for model serving (warehouse inference for simple cases, SPCS for GPU/Representational State Transfer (REST) endpoints). Docs show paths: log model once, run in warehouse or serve on SPCS with auto-scaling.

**Governance angle:** Code and data stay under one RBAC, lineage, and audit umbrella. Model Registry gives versioning and ownership (`OWNER`/`READ` to serve, `USAGE` on compute pool, `BIND SERVICE ENDPOINT` for public endpoint). [inference: teams standardize on warehouse inference for batch/low-latency SQL, SPCS REST for user-facing real-time.]

---

## 7. Document AI — old UI to new `AI_EXTRACT` / `AI_PARSE_DOCUMENT`

**What it is:** Turn messy PDFs, forms, images, handwriting into queryable tables. Powered first by Arctic-TILT (Text Image Layout Transformer — Snowflake's multimodal document model) plus Cortex fine-tuning, now standardized on `AI_EXTRACT` (powered by `arctic-extract` model) for extraction and `AI_PARSE_DOCUMENT` for Optical Character Recognition (OCR) + layout.

**Maturity:** Transition year. Legacy Document AI User Interface (UI) and `MODEL!PREDICT` decommissioned March 16, 2026 (announced as Feb 28 in webinar, enforced March 16 per Behavior Change notice). Must migrate models to Snowflake Model Registry before that date. Replacement `AI_EXTRACT` is token-billed (not GPU/compute-time), supports entities, lists, tables in one call, longer outputs. Document Processing Playground went GA Jan 22, 2026 to test `AI_EXTRACT` + `AI_PARSE_DOCUMENT` and copy SQL/Python.

**Governance angle:** Extraction inherits table/stage permissions. `AI_REDACT` helps strip PII before downstream use. Migration risk to call out in interview: unmigrated builds lost after decommission; verify residency if using cross-region inference for document models.

---

## 8. Data governance for AI — Horizon Catalog, observability, access control

**What it is:** Snowflake Horizon Catalog is the built-in governance layer: find, classify, tag, mask, audit, and trace data, models, and agents. In 2026 messaging it is the trust layer for enterprise AI.

**Maturity:** Horizon Catalog GA; major expansion announced Summit June 2, 2026: Horizon Context (enterprise context/lineage graph mining Snowflake + external logs, Business Intelligence (BI) systems, OpenLineage feeds), end-to-end column-level lineage, External Lineage REST endpoint (`/api/v2/lineage/external-lineage`, Public Preview early 2026), AI Security Posture Management, agent policy dashboard.

**Governance angle — what to emphasize:**
- Access control: RBAC + tag-based masking + row-access policies flow through to AI (Semantic Views, Search, Agents). Agent Identity adds per-agent roles.
- Safety: Cortex Guard (powered by Llama Guard 2 from Meta, `guardrails: true`) filters hate/violence/unsafe output. Cortex AI Guardrails (Horizon feature) block prompt injection and jailbreaks, including indirect injection in tool outputs and zero-day patterns. Timeline: GA April 20, 2026 for Cortex Code, extended May 14, 2026 to CoWork/Agents. Single account setting via `AI_SETTINGS`; requires Enterprise Edition or higher and cross-region enabled; token-scanned billing. Limit: account-level only, no per-agent policy [per third-party teardown].
- Observability: `ACCESS_HISTORY`, `OBJECT_DEPENDENCIES`, `GET_LINEAGE`, Snowsight lineage graph; AI-specific `METERING_HISTORY` split (`AI_SERVICES`), `CORTEX_*_USAGE_HISTORY`, `QUERY_HISTORY.agent_type`, agent lineage view, AI Observability traces + evaluations for generative apps. EU AI Act log retention (at least six months for high-risk) is the retention anchor to mention.

---

## 9. Partnerships — model providers, Nvidia, Microsoft

**What it is in simple language:** Snowflake does not bet on one model. It hosts top models inside its border so customers pick per use case.

- Anthropic: expanded Dec 2025 ($200M, Claude in Cortex AI on all clouds + joint go-to-market), momentum update Summit June 1, 2026 — governed production agents on business data.
- OpenAI: $200M multi-year Feb 2, 2026 — GPT-5.2 via Cortex AI and Snowflake Intelligence; Canva, WHOOP cited as early users. Via Microsoft Azure OpenAI Service in Azure AI Foundry on Azure regions first, then cross-region/cross-cloud inference to other clouds [inference: verify region list per account].
- Other models in Cortex: Meta Llama, Mistral Large 2, DeepSeek, Snowflake Arctic (open) + embeddings.
- Nvidia: since Summit 2023 — host/run NeMo (framework to build/customize LLMs: Supervised Fine-Tuning (SFT), Reinforcement Learning with Human Feedback (RLHF), Parameter-Efficient Fine-Tuning (PEFT)) inside Snowflake; NeMo Retriever microservices in Cortex AI; Arctic supported on TensorRT-LLM (fast inference library); SPCS gives GPU pools so tuning stays governed.
- Microsoft: long-standing Azure partnership expanded Feb 2025/2026 to bring Azure OpenAI models natively to Cortex AI; Cortex Agents reachable from Microsoft 365 Copilot and Teams (upcoming/REST API). Also ecosystem: Accenture, SAP, Salesforce, Amazon Web Services (AWS) mentioned at Summit; Natoma Model Context Protocol (MCP) gateway acquisition intent May 27, 2026 to govern tool calls with identity and audit.

**Governance angle:** Same Horizon policies apply regardless of model choice. Trade-off: newest OpenAI/Anthropic features may land Azure-first; global access relies on cross-region inference, which residency-sensitive customers must approve.

---

## 10. How enterprise agent patterns ship back into the platform

This is the core story for this team. Field pattern observed in 2026:

1. Embed, scope narrow: start with one agent, few tools, short tasks, tight Semantic View + filtered Search service. [inference: 2-week pilot + 6-10 week hardening is the common consulting shape.]
2. Harden for production: tool catalog design, guardrails on, per-agent roles, escalation when agent disagrees with source of truth, audit-trail wiring. Most rollbacks happen month two when agent reads across roles — prevent with least-privilege tools.
3. Operate: Git versioning (dev → staging → prod + rollback), spending controls, `agent_type` + usage views for chargeback, lineage checks, evals/traces.
4. Ship back: narrow fixes become platform: multi-index Search, custom embeddings, Search tool dynamic controls, analytical search, agent lineage, `agent_type` column, Cortex Sense (runtime context enricher, private preview soon — cited 47% to 83% retrieval accuracy lift), Horizon Context, Agent Identity, Natoma MCP gateway. [inference: if asked for example, cite Search multi-index + Agent lineage as “field pain → platform feature.”]

Interview line: “Prototype proves value; governed production proves safety, cost, and audit. Best patterns get productized so the next enterprise does not reinvent guardrails, lineage, or versioning.”

---

## Investigation logic (sources checked, in order)

1. Web search: Snowflake Cortex AI platform 2026 LLM functions — snowflake.com Cortex page, Snowflake docs AISQL + AI/ML overview, Flexera/Keyrus/Thinklytics explainers, Builders Blog developer guide 2026.
2. Web search: Cortex Agents/Search/Analyst availability — docs release notes March 12, 2026 (Search GA), Definite/Colrows cost analyses (AI Credits April 2026), docs Cortex Agents tools/pricing, Flexera Search 101, WisdomAI guide.
3. Web search: Snowpark Python/ML — Integrate.io, AllCloud, Deepnote, Snowflake Model Registry docs, SPCS model-serving guides.
4. Web search: Document AI 2026 — Flexera Document AI, docs SQL improvements April/May/March 2026, docs decommission BCR-2156 (March 16, 2026), docs Playground GA Jan 22, 2026, Snowflake engineering blog on Document AI scale, webinar on future of Document AI → AI_EXTRACT.
5. Web search: Horizon governance/observability/access — Horizon Catalog product page, Summit June 2, 2026 press release, Horizon getting-started lab (Semantic View governance), OvalEdge/Atrium/Kanerika governance summaries, Atlan Summit recap.
6. Web search: partnerships — Snowflake+Anthropic Summit June 1, 2026 release, OpenAI $200M Reuters/Constellation/Campus Tech (Feb 2, 2026), OpenAI partnership page (GPT-5.2), Nvidia newsroom + Snowflake press (NeMo Retriever, TensorRT-LLM, SPCS GPUs), Nvidia/Microsoft/Anthropic $15B Azure deal context.
7. Follow-up searches: Nvidia NeMo details, Cortex Guard/Guardrails GA dates (April 20 / May 14, 2026 docs + CelestInfo/Agentshield), Snowflake Intelligence/CoWork + Cortex Code/CoCo April 21, 2026 release, Model Registry/SPCS serving limits, enterprise patterns (Thinklytics phases, Capital One Summit recap, Snowflake blog on Cortex Agents at scale + agent platform with versioning).
8. Follow-up: Microsoft-Azure-OpenAI integration (Azure AI Foundry, Copilot/Teams), observability specifics (Sept 2, 2026 agent lineage, July 27, 2026 agent_type, OpenLineage external lineage, AI traceability page).

---

## 5 likely interview questions about governed production AI agents on Snowflake

1. Walk me through taking a Cortex Agent from prototype to governed production: how would you scope Semantic Views and Search services, enforce least-privilege tools, enable Guardrails, and set up versioning and rollback?
2. An agent starts reading data across roles and costs spike (Analyst messages + Search + warehouse). How do you diagnose with `QUERY_HISTORY.agent_type`, `CORTEX_*_USAGE_HISTORY`, and lineage, and what controls do you add?
3. How do Cortex Guard (output safety) and Cortex AI Guardrails (prompt injection/jailbreak at runtime) differ, and when would you still add `AI_REDACT`, masking, or human approval before action?
4. How would you migrate a legacy Document AI pipeline to `AI_EXTRACT` + `AI_PARSE_DOCUMENT` without breaking compliance, and how do you prove the new path is auditable?
5. A large enterprise wants model choice (Anthropic, OpenAI on Azure, Arctic) with strict residency. How do you design for cross-region inference, Agent Identity per-agent RBAC, and MCP tool governance (Natoma pattern) while keeping data inside Snowflake?

