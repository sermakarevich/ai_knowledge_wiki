---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Snowflake Intelligence 101: A Complete Overview (2026)

### Q1. What is Snowflake Intelligence, when did it launch, and what plumbing does it eliminate?
> [!tip]- Answer
> Snowflake Intelligence is an in-platform agentic AI layer announced at Snowflake Summit in mid-2025 and generally available November 4, 2025, where Cortex Agents orchestrate LLMs, search, and SQL so users ask in plain English.
> It queries governed structured and unstructured data without a separate vector database or custom RAG pipeline, returning answers, charts, and actions.
> Inference and embeddings run inside Snowflake under existing RBAC with logged, auditable queries. See [[wiki/01-finops|FinOps: Snowflake Intelligence 101]].

### Q2. What are the three cost drivers of Snowflake Intelligence, and what is the Analyst-through-Agents markup?
> [!tip]- Answer
> There is no separate Intelligence tier; you pay for Cortex Analyst requests, Cortex Search indexing plus searching, and virtual warehouse execution of generated SQL.
> Routing Analyst through Cortex Agents adds roughly 25% over base token rates, e.g. claude-sonnet-4-5 rises from 2.76/13.81 to 3.45/17.26 credits per 1M input/output tokens.
> On Enterprise ($3.00/credit) that equals $10.35/$51.78 per million input/output tokens, while a 100GB Search index costs 630 credits/month ($1,890) for serving alone. See [[wiki/01-finops|FinOps: Snowflake Intelligence 101]].

### Q3. How does a Cortex Agent handle a user question instead of querying immediately?
> [!tip]- Answer
> The agent first plans a dynamic multi-step workflow, for example fetching context with Search, then generating SQL via Analyst, then transforming results with a function before composing the answer.
> It updates the plan as new data arrives and synthesizes results into natural language with charts.
> Each step then executes as a regular Snowflake operation on warehouses, serverless compute, and the Cortex runtime. See [[wiki/02-user-interface-layer|User Interface Layer]].

### Q4. What tools can a Cortex Agent route to, and what is required to set up Snowflake Intelligence?
> [!tip]- Answer
> It routes to Cortex Analyst for text-to-SQL over semantic models, Cortex Search hybrid vector-plus-keyword search with reranking, Data-to-Chart via `data_to_chart` for Vega-Lite charts, stored procedures/UDFs and webhooks for custom actions, and AI Functions like `AI_COMPLETE`/`AI_EMBED`.
> Setup requires ACCOUNTADMIN for the exclusive `CREATE SNOWFLAKE INTELLIGENCE ON ACCOUNT`, one object per account (`SNOWFLAKE_INTELLIGENCE_OBJECT_DEFAULT`), active warehouses, stages plus semantic-model YAML/views, and supported Claude 4.5/4.0/3.7/3.5 or GPT 5/4.1 models with optional cross-region inference. See [[wiki/02-user-interface-layer|User Interface Layer]].

### Q5. How do you curate which agents appear in Snowflake Intelligence, and what is the visibility hierarchy?
> [!tip]- Answer
> Add agents via AI & ML > Agents > Snowflake Intelligence tab > Open settings > Review agent, or in SQL with `ALTER SNOWFLAKE INTELLIGENCE SNOWFLAKE_INTELLIGENCE_OBJECT_DEFAULT ADD AGENT my_db.my_schema.SalesAgent;` (remove via kebab menu or `DROP AGENT`).
> Grant `USAGE` on each agent to roles that should query it, since uncurated agents are visible to any user with access.
> If the Intelligence object exists and the user has `USAGE` on it they see only the curated list, otherwise they see all agents they have individual access to. See [[wiki/03-step-7-configure-agent-visibility|Step 7—Configure agent visibility]].

### Q6. What remains after curating agents: private connectivity, branding, and verification?
> [!tip]- Answer
> For private-mode platforms configure AWS PrivateLink or Azure Private Link, the same pattern as Snowpark Container Services or native apps, so Cortex AI inference APIs are reachable.
> Customize display name, description, appearance, branding, and sample questions under AI & ML > Agents > Snowflake Intelligence > Open settings, then verify agents appear.
> Test with New Chat under a permitted role and diagnose via default role/warehouse, tool configs, `SHOW AGENTS`/`DESCRIBE AGENT`, and account usage/logs for Cortex errors. See [[wiki/03-step-7-configure-agent-visibility|Step 7—Configure agent visibility]].

### Q7. How do you turn YAML into a living Semantic View in the worked sales example?
> [!tip]- Answer
> A Semantic View is a schema-level object keeping business logic in the database, combining LLM reasoning with rule-based definitions so the model need not guess column meanings.
> Create it either with `CALL SYSTEM$CREATE_SEMANTIC_VIEW_FROM_YAML('sales_db.analytics', GET_PRESIGNED_URL(@semantic_models, 'sales_analysis.yaml'), FALSE)` or direct `CREATE OR REPLACE SEMANTIC VIEW sales_analysis`.
> The worked view maps `products`/`sales` with keys `product_id`/`sale_id`, dimensions `product_name`, `category`, `sale_date`, and metrics `total_revenue AS SUM("total_amount")` and `units_sold AS SUM("quantity")`. See [[wiki/04-phase-c-snowflake-cortex-setup-semantic-layer-se|Phase C—Snowflake Cortex setup (semantic layer, search and agent)]].

### Q8. How is the product-review Search service and sales_agent wired in Phase C?
> [!tip]- Answer
> Create `product_reviews(review_id, product_id, review_text, review_date)`, enable `CHANGE_TRACKING = TRUE` with non-zero time-travel retention, then `CREATE OR REPLACE CORTEX SEARCH SERVICE product_review_search ON review_text` with `ATTRIBUTES review_id, product_id, review_date`, `WAREHOUSE = analytics_wh`, and `TARGET_LAG = '1 hour'`.
> It blends vector embeddings and keyword matching, defaulting to `snowflake-arctic-embed-m-v1.5` (768 dims) versus `l-v2.0` (1024, higher quality) or `s` (384, faster).
> Create the brain minimally with `CREATE AGENT sales_agent`, then add a `Sales_Analyst` tool (semantic view `sales_analysis`, warehouse `analytics_wh`, 60s timeout) and a `Product_Reviews_Search` tool (ID `Review_id`, Title `Review_text`). See [[wiki/04-phase-c-snowflake-cortex-setup-semantic-layer-se|Phase C—Snowflake Cortex setup (semantic layer, search and agent)]].

### Q9. What are the hard limits of Snowflake Intelligence around regions, integrations, logging, accuracy, and quotas?
> [!tip]- Answer
> Not all features or models exist in every region, and cross-region inference adds latency and cost; external systems need custom stored-procedure/webhook code with no native Salesforce/HubSpot connector, and authenticated sources like private Google Docs must first be staged.
> There is no built-in separation of agent versus manual queries in history, so track by warehouse or role, and accuracy depends entirely on semantic-model quality.
> The Cortex REST API enforces TPM/RPM limits with 429 plus backoff, and Analyst generation fails with no partial results past the configured timeout (default 60 seconds). See [[wiki/05-6-region-specific-and-integration-limits|Region-Specific and Integration Limits]].

### Q10. Would you recommend Snowflake Intelligence for governed self-service analytics, and what trade-off decides it?
> [!tip]- Answer
> Recommend it when the priority is governed plain-English access to Snowflake data without new vector-DB or RAG infrastructure, because RBAC, auditability, semantic models, and managed Analyst plus Search shorten time to insight.
> Hold back or stage the rollout when data lives behind auth walls, regions lack Cortex support, semantic models are immature, or Search serving plus Analyst markup break the budget.
> Pilot where semantic quality, warehouse/role-based tracking, and TPM/RPM plus timeout headroom can be proven first. See [[wiki/05-6-region-specific-and-integration-limits|Region-Specific and Integration Limits]].
