> [[index|Wiki]] | [[summary|Summary]]
# Snowflake Intelligence 101: A Complete Overview (2026) — Digest

## 1. [[wiki/01-finops|FinOps: Snowflake Intelligence 101]]
**In one sentence:** Snowflake Intelligence, announced at Snowflake Summit in mid-2025 and generally available November 4, 2025, is an agentic AI platform built into Snowflake that lets users query governed structured and unstructured data in plain English with no separate vector DB or RAG pipeline, priced not as its own tier but via the underlying Cortex Analyst, Cortex Search, and virtual warehouse consumption it triggers.
## Key points
- Snowflake Intelligence is an enterprise AI agent platform built into Snowflake that spins up Snowflake Cortex Agents orchestrating LLMs, search, and SQL, so business users ask in plain English and get answers, charts, and actions without writing SQL or waiting on analysts.
- No data leaves the cloud account: inference and embedding run inside Snowflake's execution environment or vetted integrations, every query respects existing RBAC, and all queries are logged, auditable, and governed by the same security framework.
- Structured access works via Cortex Analyst translating natural language to SQL against YAML-defined semantic models, while unstructured access works via Cortex Search over PDFs/Word/spreadsheets in stages using a hybrid vector-plus-keyword index with automatic reranking.
- Agents are not read-only: they can execute stored procedures, call external APIs via webhooks, trigger automated workflows, call LLMs directly in SQL via Cortex AI Functions, and render Vega-Lite charts on the spot via the Data-to-Chart tool with stateful threaded conversations.
- There is no separate Intelligence pricing tier: the three cost drivers are Cortex Analyst requests, Cortex Search usage (indexing plus searching), and virtual warehouse execution of the generated SQL.
- Using Analyst through Intelligence adds roughly 25% markup over base token rates (e.g., claude-sonnet-4-5 at 2.76 input / 13.81 output credits per 1M tokens becomes 3.45 / 17.26 through Agents), which on Enterprise Edition ($3.00/credit) equals $10.35 per million input tokens and $51.78 per million output tokens.
- Cortex Search serving compute costs 6.3 credits per GB/month plus embedding tokens, warehouse refresh compute, $23/TB/month index storage, and cloud services costs, so a 100GB index costs 630 credits/month ($1,890/month on Enterprise) before any query, and the worked example of 10,000 queries/month with a 50GB index totals $1,459.23/month, scaling to ~$13,092.30 at 100k queries/month.

## 2. [[wiki/02-user-interface-layer|User Interface Layer]]
**In one sentence:** The Snowsight chat UI fronts a Cortex Agent that plans multi-step work and routes it to Analyst, Search, charting, custom tools, and AI Functions running on Snowflake compute.
## Key points
- The UI lives in Snowsight under AI & ML > Agents > Snowflake Intelligence (or the separate Snowflake Intelligence UI / ai.snowflake.com), where users type questions and see answers, charts, and the agent's reasoning, and admins configure agents.
- Cortex Agent does not query immediately; it plans a dynamic multi-step workflow (e.g. search for context, then SQL via Cortex Analyst, then transform with a function, then compose an answer) and updates the plan as new data arrives.
- Cortex Analyst converts natural language to optimized SQL against structured tables using semantic models that map to table/column names, metrics, and business concepts, executing on live data on the specified Virtual warehouses.
- Cortex Search is a managed hybrid service combining vector embeddings plus keyword search with a neural reranker, built by pointing it at a text column with automatic embedding/index/sync and metadata filtering.
- Charting is a built-in tool that auto-generates Vega-Lite charts when useful, enabled with `data_to_chart` in the agent configuration, while custom logic comes from stored procedures/UDFs (e.g. refresh external table, HTTP webhook) requiring USAGE grants.
- Every agent step executes as a regular Snowflake operation (SQL or AI function such as `AI_COMPLETE` / `AI_EMBED`), served by Virtual warehouses, serverless compute, and the Cortex runtime with no provisioning.
- Setup requires ACCOUNTADMIN (exclusive `CREATE SNOWFLAKE INTELLIGENCE ON ACCOUNT`), one Intelligence object per account (`SNOWFLAKE_INTELLIGENCE_OBJECT_DEFAULT`), active warehouses, stages plus semantic-model YAML/views, and supported models (Claude 4.5/4.0/3.7/3.5, GPT 5/4.1) with cross-region inference optional.

## 3. [[wiki/03-step-7-configure-agent-visibility|Step 7—Configure agent visibility]]
**In one sentence:** Step 7 curates which agents appear in Snowflake Intelligence via UI or SQL plus USAGE grants, with a strict curated-list-vs-individual-access hierarchy, followed by PrivateLink setup, UI customization, and chat verification.
## Key points
- Add an agent in the UI via AI & ML > Agents > Snowflake Intelligence tab > Open settings > Review agent, then select the agent.
- Remove an agent in the UI via that agent's kebab / more actions menu and selecting "Remove agent."
- Configure the same curated list in SQL with `ALTER SNOWFLAKE INTELLIGENCE SNOWFLAKE_INTELLIGENCE_OBJECT_DEFAULT ADD AGENT my_db.my_schema.SalesAgent;` and remove with `DROP AGENT`.
- Grant `USAGE` on each agent object to any role that should query it, because all agents created in an account are visible to any user with access unless the list is curated.
- Apply the visibility hierarchy: if the Snowflake Intelligence object exists and the user has `USAGE` on it they see only agents in the curated list, while if no curated list exists they see all agents they have individual access to.
- For private-mode platforms set up PrivateLink — AWS PrivateLink endpoint on AWS or Azure Private Link on Azure, the same steps as for Snowpark Container Services or native apps — so Cortex AI inference APIs are reachable.
- Customize display name and description, appearance and branding, and sample questions from AI & ML > Agents > Snowflake Intelligence > Open settings, save, verify agents appear correctly, then test with New Chat under a permitted role and diagnose via default role/warehouse, tool configs, `SHOW AGENTS` / `DESCRIBE AGENT`, and account usage/logs for Cortex AI errors.

## 4. [[wiki/04-phase-c-snowflake-cortex-setup-semantic-layer-se|Phase C—Snowflake Cortex setup (semantic layer, search and agent)]]
**In one sentence:** Phase C turns the YAML model into a living Semantic View, optionally provisions a Cortex Search service over unstructured reviews, then creates the `sales_agent` brain that routes questions to Cortex Analyst for SQL versus Cortex Search for text.
## Key points
- A Semantic View is a schema-level object that keeps business logic inside the database, bridging how users describe data and how it is stored, combining LLM reasoning with rule-based definitions to improve accuracy.
- Two equivalent creation paths exist: `CALL SYSTEM$CREATE_SEMANTIC_VIEW_FROM_YAML('sales_db.analytics', GET_PRESIGNED_URL(@semantic_models, 'sales_analysis.yaml'), FALSE)` or a direct `CREATE OR REPLACE SEMANTIC VIEW sales_analysis` mapping tables, dimensions, and metrics.
- The worked `sales_analysis` view maps `products` and `sales` tables with primary keys `product_id` / `sale_id`, exposes dimensions `product_name`, `category`, `sale_date`, and defines metrics `total_revenue AS SUM("total_amount")` and `units_sold AS SUM("quantity")`.
- Optional Cortex Search requires `CREATE OR REPLACE TABLE product_reviews (review_id INT, product_id INT, review_text STRING, review_date DATE)` plus `ALTER TABLE ... SET CHANGE_TRACKING = TRUE`, with non-zero time-travel retention needed for incremental refreshes.
- The `product_review_search` service indexes `ON review_text` with `ATTRIBUTES review_id, product_id, review_date`, using `WAREHOUSE = analytics_wh` and `TARGET_LAG = '1 hour'`, blending vector embeddings and keyword matching with default `snowflake-arctic-embed-m-v1.5` (768 dimensions).
- Available embedding options cited are `snowflake-arctic-embed-m-v1.5` (default, 768 dims), `snowflake-arctic-embed-l-v2.0` (1024 dims, higher quality), and `snowflake-arctic-embed-s` (384 dims, faster).
- The agent is created minimally via `CREATE AGENT sales_agent COMMENT = 'Agent for analyzing product sales data'`, then finished in Snowsight at AI & ML > Agents > sales_agent by adding a `Sales_Analyst` tool (semantic view `sales_analysis`, warehouse `analytics_wh`, 60s timeout) and a `Product_Reviews_Search` tool (search service `product_review_search`, ID `Review_id`, Title `Review_text`).

## 5. [[wiki/05-6-region-specific-and-integration-limits|Region-Specific and Integration Limits]]
**In one sentence:** Snowflake Intelligence is constrained by region-specific feature availability and cross-region costs, custom-code-only external integrations, no direct access to authenticated private data, indistinguishable agent query logging, dependence on semantic-model quality for accuracy, and Cortex API rate limits and query timeouts.
## Key points
- Not all features are available in all regions, and some models require cross-region inference which adds latency and cost, so regions with limited Cortex support give a worse experience.
- External-system integration relies on stored procedures and webhooks with no native connector for tools like Salesforce or HubSpot, requiring custom code to connect them.
- Snowflake Intelligence cannot directly access data behind authentication walls such as private Google Docs or password-protected file shares, so that data must first be copied into Snowflake stages.
- There is no built-in way to distinguish agent-generated queries from manual SQL queries in query history, forcing tracking by Snowflake virtual warehouse or Snowflake role with upfront environment planning.
- If semantic models are poorly defined or incomplete, the agent will generate incorrect SQL, making accuracy entirely dependent on the encoded business logic.
- The Cortex REST API enforces tokens per minute (TPM) and requests per minute (RPM) limits, returning a 429 error on breach that requires retry with backoff logic for high-throughput applications.
- Cortex Analyst query generation fails without partial results if generation exceeds the configured timeout (default 60 seconds), killing long-running SQL generation.

## The argument in five moves
1. Snowflake Intelligence is positioned as in-platform agentic AI that brings governed plain-English querying to structured and unstructured data without separate vector DBs or RAG plumbing.
2. That promise is realized by a layered runtime where a Snowsight chat UI fronts a planning Cortex Agent that routes work to Analyst, Search, charting, custom procedures, and AI Functions on Snowflake compute.
3. Making it real requires account-level setup — ACCOUNTADMIN, the single Intelligence object, roles, warehouses, cross-region flags — plus per-agent tool wiring.
4. Access is then locked down through curated agent visibility, USAGE grants, PrivateLink for private networks, branding, and chat verification with role/warehouse/log diagnostics.
5. The worked build proves the pattern end to end: YAML becomes a Semantic View, reviews become a Cortex Search service, and sales_agent splits SQL versus text routing.
6. The same design imposes hard boundaries: regional gaps, custom-code integrations, staged-only private data, warehouse/role-based tracking, semantic-model-dependent accuracy, and TPM/RPM plus 60-second timeouts with cost scaling tied to Analyst, Search, and warehouse consumption.
