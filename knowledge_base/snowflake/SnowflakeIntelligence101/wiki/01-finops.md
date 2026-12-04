> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# FinOps: Snowflake Intelligence 101
**In one sentence:** Snowflake Intelligence, announced at Snowflake Summit in mid-2025 and generally available November 4, 2025, is an agentic AI platform built into Snowflake that lets users query governed structured and unstructured data in plain English with no separate vector DB or RAG pipeline, priced not as its own tier but via the underlying Cortex Analyst, Cortex Search, and virtual warehouse consumption it triggers.
## Key points
- Snowflake Intelligence is an enterprise AI agent platform built into Snowflake that spins up Snowflake Cortex Agents orchestrating LLMs, search, and SQL, so business users ask in plain English and get answers, charts, and actions without writing SQL or waiting on analysts.
- No data leaves the cloud account: inference and embedding run inside Snowflake's execution environment or vetted integrations, every query respects existing RBAC, and all queries are logged, auditable, and governed by the same security framework.
- Structured access works via Cortex Analyst translating natural language to SQL against YAML-defined semantic models, while unstructured access works via Cortex Search over PDFs/Word/spreadsheets in stages using a hybrid vector-plus-keyword index with automatic reranking.
- Agents are not read-only: they can execute stored procedures, call external APIs via webhooks, trigger automated workflows, call LLMs directly in SQL via Cortex AI Functions, and render Vega-Lite charts on the spot via the Data-to-Chart tool with stateful threaded conversations.
- There is no separate Intelligence pricing tier: the three cost drivers are Cortex Analyst requests, Cortex Search usage (indexing plus searching), and virtual warehouse execution of the generated SQL.
- Using Analyst through Intelligence adds roughly 25% markup over base token rates (e.g., claude-sonnet-4-5 at 2.76 input / 13.81 output credits per 1M tokens becomes 3.45 / 17.26 through Agents), which on Enterprise Edition ($3.00/credit) equals $10.35 per million input tokens and $51.78 per million output tokens.
- Cortex Search serving compute costs 6.3 credits per GB/month plus embedding tokens, warehouse refresh compute, $23/TB/month index storage, and cloud services costs, so a 100GB index costs 630 credits/month ($1,890/month on Enterprise) before any query, and the worked example of 10,000 queries/month with a 50GB index totals $1,459.23/month, scaling to ~$13,092.30 at 100k queries/month.
---
## Framing: the gap Snowflake Intelligence fills
Most AI tools live outside the data platform, forcing teams to shuffle data back and forth, worry about security, deal with inconsistent answers, and watch costs spiral — creating demand for AI that reasons over enterprise data while enforcing governance.
> "Snowflake Intelligence is the answer to bringing AI directly to your data instead of the other way around."
It lets business users ask questions in plain English and get answers, charts, and actions within the governed Snowflake platform, without writing complex queries, waiting for analysts to build dashboards, managing separate vector databases, or building complex RAG pipelines.
Context: article by Pramit Marattha, March 3, 2026; announcement in mid-2025 during the Snowflake Summit event; general availability on November 4, 2025.
## What is Snowflake Intelligence?
Snowflake Intelligence is an enterprise AI agent platform built into Snowflake designed to let any user talk to data in plain English without writing complex SQL and get instant insights and visualizations. Under the covers, it spins up Snowflake Cortex Agents — AI agents that orchestrate multiple services (LLMs, search, SQL) to answer questions or take actions.
These agents connect to:
- structured tables via the Snowflake Cortex Analyst tool and Snowflake semantic models;
- unstructured documents via the Snowflake Cortex Search feature and embeddings;
- custom tools via stored procedures or integrations.
The agent translates a user question into the right mix of SQL queries, semantic search queries, and actions and combines the results into a response or chart.
## Key elements and features
- Data analysis through LLM-to-SQL — Cortex Analyst translates natural language into SQL against structured data using semantic models defined in YAML files to understand business terminology and respect schema relationships.
- Data insight generation — RAG combined with summarization extracts insights from unstructured data; PDFs, Microsoft Word documents, or spreadsheets uploaded to Snowflake stages are indexed with Cortex Search and answerable alongside structured data.
- Custom actions — not limited to read-only queries; agents can execute stored procedures, call external APIs via webhooks, or trigger automated workflows.
- Managed embeddings and vector search — Cortex Search handles embedding generation and infrastructure; point it at a table column containing text and it builds a hybrid index (vector embeddings and keyword search) with automatic semantic reranking.
- In-Snowflake LLM and embedding functions — Cortex AI Functions call LLMs directly in SQL for sentiment analysis, text classification, and summarization.
- Agent orchestration — Cortex Agents form the planning layer: for a complex question needing structured and unstructured data, the agent parses the request, splits it into subtasks, routes queries to the appropriate tools, and synthesizes a coherent response.
- Governance, auditability and RBAC — every query respects existing role-based access control: "If a user can't see certain data in Snowflake, the Snowflake Intelligence won't expose it"; all queries are logged, auditable, and governed by the same security framework.
- Multi-model support with automatic selection — supports Anthropic Claude and OpenAI GPT models; "Auto" default lets Snowflake choose the best available model (currently Claude 4.5/4.0/3.7/3.5 and GPT 5/4.1), with cross-region inference available when a model is absent in-region.
- On-the-fly insights and visualizations — beyond raw answers the agent creates charts or tables; the Data-to-Chart tool makes Vega-Lite charts on the spot without manual dashboard setup.
- Conversation threading — interactions are stateful with threaded conversations so the agent remembers context and follow-ups maintain continuity.
Summary claim from source: "Snowflake Intelligence puts all these pieces together so end users can explore data by asking questions, without the need to code or wait for business intelligence (BI) teams."
## Cost breakdown
Snowflake Intelligence doesn't have its own pricing tier; you pay for the underlying services it uses. Three main cost drivers:
1. Cortex Analyst requests (structured data queries)
2. Cortex Search usage (unstructured data searches)
3. Virtual warehouse execution (running the generated SQL)
### 1) Cortex Analyst cost
Cortex Analyst uses message-based pricing when accessed through the Intelligence interface. Via the Cortex Analyst API directly it costs ~67 credits per 1000 messages; via Intelligence it shifts to a token-based model per million tokens.
Table 1: Credit Consumption Rates for Snowflake Cortex / Snowflake AI Models (Per 1M Tokens):
| Model | Input (Credits/1M tokens) | Output (Credits/1M tokens) | Cache Write | Cache Read |
|---|---|---|---|---|
| claude-3-5-sonnet | 2.51 | 12.55 | – | – |
| claude-3-7-sonnet | 2.51 | 12.55 | 3.14 | 0.25 |
| claude-4-sonnet | 2.51 | 12.55 | 3.14 | 0.25 |
| claude-haiku-4-5 | 0.92 | 4.60 | 1.15 | 0.09 |
| claude-sonnet-4-5 | 2.76 | 13.81 | 3.45 | 0.28 |
| openai-gpt-4.1 | 1.84 | 7.36 | – | 0.46 |
| openai-gpt-5 | 1.15 | 9.21 | – | 0.12 |
When using Cortex Analyst through Cortex Agents (which powers Intelligence), rates are slightly different.
Table 2: Credit Consumption Rates for Snowflake AI Models with Caching (Per 1M Tokens):
| Model | Input (Credits/1M tokens) | Output (Credits/1M tokens) |
|---|---|---|
| claude-3-5-sonnet | 3.14 | 15.69 |
| claude-3-7-sonnet | 3.14 | 15.69 |
| claude-4-sonnet | 3.14 | 15.69 |
| claude-haiku-4-5 | 1.15 | 5.75 |
| claude-sonnet-4-5 | 3.45 | 17.26 |
| mistral-large2 | 2.09 | 6.28 |
| openai-gpt-4.1 | 2.30 | 9.21 |
| openai-gpt-5 | 1.44 | 11.51 |
> "Notice the markup? Using Snowflake Cortex Analyst through Intelligence adds roughly 25% to the base token costs. That's the price of convenience."
Credit prices by edition (US East Northern Virginia on AWS baseline): Standard $2.00/credit; Enterprise $3.00/credit; Business Critical $4.00/credit; VPS $6.00/credit.
Worked conversion (claude-sonnet-4-5 on Enterprise through Intelligence): Input 3.45 × $3.00 = $10.35 per million input tokens; Output 17.26 × $3.00 = $51.78 per million output tokens.
### 2) Cortex Search cost
Cortex Search handles unstructured queries; pricing covers both indexing and searching: 6.3 credits per GB/month of indexed data for serving compute, plus embedding tokens during indexing, virtual warehouse compute for refreshes, storage for indexes ($23/terabyte per month base rate), and cloud services costs. A 100GB search index costs 630 credits/month for serving compute alone — on Enterprise, $1890/month before a single search query.
### 3) Virtual warehouse execution cost
Cortex Analyst generates SQL but execution still consumes warehouse credits based on warehouse size, execution time, and query complexity.
Table 3: Credit Consumption Rates for Snowflake Virtual Warehouse Sizes:
| Size | Credits/Hour |
|---|---|
| XS | 1 |
| S | 2 |
| M | 4 |
| L | 8 |
| XL | 16 |
| 2XL | 32 |
| 3XL | 64 |
| 4XL | 128 |
| 5XL | 256 |
| 6XL | 512 |
Example: Medium warehouse, 5-minute query = (4 credits/60 minutes) × 5 minutes = 0.33 credits per query, added to Analyst costs.
Full monthly example (10,000 Intelligence queries/month, Enterprise, claude-sonnet-4-5):
- Analyst (avg ~250 input + 750 output tokens/query): Input (250 × 10000)/1000000 = 2.5M tokens × 3.45 = 8.625 credits × $3 = $25.88; Output (750 × 10000)/1000000 = 7.5M tokens × 17.26 = 129.45 credits × $3 = $388.35.
- Warehouse (Medium, 30s avg/query): (4 credits/hour) × (30/3600) × 10000 = 33.33 credits × $3 = $100.
- Search (50GB index): 6.3 × 50 = 315 credits × $3 = $945/month.
- Monthly total: $1,459.23 for average use; at 100k queries/month ~$13,092.30 (not counting extra embedding, storage, or search-query costs).
## Why use Snowflake Intelligence?
> "Simple. Secure. Fast."
- Data stays inside Snowflake; inference and embedding generation run within Snowflake's execution environment or through vetted model integrations that honor access controls.
- Snowflake handles embedding generation, vector storage, model inference, and orchestration; teams focus only on semantic models and agent logic, not infrastructure operations.
- Responses return in seconds.
- Main downside is vendor lock-in: data outside Snowflake must be moved or connected via connectors, and swapping in a custom fine-tuned model requires integrating external endpoints or an approved execution path, adding complexity.
**Covers:** chunk 01-finops — FinOps framing, what Snowflake Intelligence is, key features and cost breakdown (article intro through architecture-overview header; Figures 1–2 referenced but not supplied in chunk).
