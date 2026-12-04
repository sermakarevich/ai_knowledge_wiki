[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# User Interface Layer
**In one sentence:** The Snowsight chat UI fronts a Cortex Agent that plans multi-step work and routes it to Analyst, Search, charting, custom tools, and AI Functions running on Snowflake compute.
## Key points
- The UI lives in Snowsight under AI & ML > Agents > Snowflake Intelligence (or the separate Snowflake Intelligence UI / ai.snowflake.com), where users type questions and see answers, charts, and the agent's reasoning, and admins configure agents.
- Cortex Agent does not query immediately; it plans a dynamic multi-step workflow (e.g. search for context, then SQL via Cortex Analyst, then transform with a function, then compose an answer) and updates the plan as new data arrives.
- Cortex Analyst converts natural language to optimized SQL against structured tables using semantic models that map to table/column names, metrics, and business concepts, executing on live data on the specified Virtual warehouses.
- Cortex Search is a managed hybrid service combining vector embeddings plus keyword search with a neural reranker, built by pointing it at a text column with automatic embedding/index/sync and metadata filtering.
- Charting is a built-in tool that auto-generates Vega-Lite charts when useful, enabled with `data_to_chart` in the agent configuration, while custom logic comes from stored procedures/UDFs (e.g. refresh external table, HTTP webhook) requiring USAGE grants.
- Every agent step executes as a regular Snowflake operation (SQL or AI function such as `AI_COMPLETE` / `AI_EMBED`), served by Virtual warehouses, serverless compute, and the Cortex runtime with no provisioning.
- Setup requires ACCOUNTADMIN (exclusive `CREATE SNOWFLAKE INTELLIGENCE ON ACCOUNT`), one Intelligence object per account (`SNOWFLAKE_INTELLIGENCE_OBJECT_DEFAULT`), active warehouses, stages plus semantic-model YAML/views, and supported models (Claude 4.5/4.0/3.7/3.5, GPT 5/4.1) with cross-region inference optional.
---
## User interface layer
**Covers:** chunk section "User interface layer"

The Snowsight web interface (under AI & ML > Agents > Snowflake Intelligence or the separate Snowflake Intelligence UI). Users type questions into a chat UI and see:

| Element | Detail from chunk |
|---|---|
| Input | type questions into a chat UI (simple search or chat) |
| Output | answers, charts, and the agent's reasoning |
| Admin use | admins can configure agents here |
| Backend | simple interface but connects to a rich backend for handling complex queries |

> "The interface is simple (search or chat), but it connects to a rich backend for handling complex queries."

## Orchestration layer (Snowflake Cortex Agent)
**Covers:** chunk section "Orchestration layer (Snowflake Cortex Agent)"

Snowflake Cortex Agents sit at the core of the system. Verbatim mechanism:

> "When a user asks a question, the agent doesn't immediately query data or search documents. Instead, it plans."

Example plan from chunk: first fetch context with a search query, then fire a SQL query via Snowflake Cortex Analyst, then maybe transform results with a function, and finally compose a natural-language answer. The planning loop constantly updates as new data comes in.

## Tool integration layer
**Covers:** chunk section "Tool integration layer" + subsections

The agent invokes built-in and custom tools to execute tasks.

### Snowflake Cortex Analyst
LLM-powered text-to-SQL engine. Converts natural language to optimized SQL against structured tables. Relies on Snowflake semantic models to map natural language to table/column names, metrics, and business concepts. Snowflake builds an internal schema-aware model from your database. Queries execute on live data using your specified Snowflake Virtual warehouses.

### Snowflake Cortex Search
Fully managed hybrid search service:

| Mechanism | Detail from chunk |
|---|---|
| Retrieval | vector embeddings (semantic similarity) + keyword search (exact matches) |
| Ranking | neural reranker to surface most relevant results |
| Creation | point service at a table column containing text |
| Automation | automatically generates embeddings, builds index, keeps it synchronized as data changes |
| Controls | filter by metadata (document type, date range); configure embedding model |

### Data visualization (Data-to-Chart)
Built-in tool to render query results as charts. If a question would benefit from a graph, the agent auto-generates a Vega-Lite chart. Enabled by adding `data_to_chart` in the agent's configuration.

### Custom Tools and Stored Procedures
Via Snowflake stored procedures or UDFs for custom logic, such as refreshing an external table or calling an HTTP webhook to an external service. Added as steps with configurations for name, description, parameters and warehouse. Grant USAGE privileges to enable access.

### Snowflake Cortex AI Functions
Built-in SQL functions for LLM operations directly, e.g. `AI_COMPLETE` for chat completion, `AI_EMBED` for embedding text to compare similarity. Optimized for batch workloads.

## Data layer
**Covers:** chunk section "Data layer"

Contains actual data:

- Structured data in Snowflake tables and views
- Unstructured data (PDFs, documents, images) stored in Snowflake stages
- Snowflake semantic models mapping business concepts to physical schemas for Cortex Analyst
- Search indices managed by Cortex Search, including Snowflake Cortex Knowledge Extensions for external or shared content

## Infrastructure and runtime layer
**Covers:** chunk section "Infrastructure and runtime layer"

Snowflake handles compute, storage, and model serving. Virtual warehouses execute SQL queries. Serverless compute runs AI functions. The Cortex runtime manages LLM inference, embedding generation, and agent orchestration without provisioning.

## End-to-end workflow (TL;DR in chunk)
**Covers:** chunk section "TL;DR: Snowflake Intelligence is essentially Cortex Agents + Cortex Analyst + Cortex Search + Cortex AI Functions"

> "Snowflake Intelligence is essentially Cortex Agents + Cortex Analyst + Cortex Search + Cortex AI Functions all working together in a secure Snowflake environment."

| Step | Action from chunk |
|---|---|
| 1 | User asks via UI (ai.snowflake.com or Snowsight) |
| 2 | Cortex Agent receives query and creates execution plan using LLMs |
| 3 | Agent routes to Analyst (SQL), Search (unstructured), custom tools, Data-to-Chart |
| 4 | Each step executes as regular Snowflake operation (SQL query or AI function call) |
| 5 | Agent synthesizes results and presents answer with charts/visualizations |
| 6 | All operations benefit from Snowflake's scalability, security, and governance |

## Configuring and running (Steps 1-6 as present in chunk)
**Covers:** chunk sections "Prerequisites and setup" through "Step 6—Create a Snowflake Cortex Agent"

Prerequisites quoted from chunk: regional availability across AWS, Azure, GCP (use Cortex Cross-region inference if model unavailable); supported models Claude 4.5, Claude 4.0, Claude 3.7, Claude 3.5, GPT 5, GPT 4.1 with auto model selection recommended; ACCOUNTADMIN required (exclusive `CREATE SNOWFLAKE INTELLIGENCE ON ACCOUNT`); plan custom roles like `SI_ADMIN`, `CORTEX_USER`, `CORTEX_EMBED_USER`; active warehouses; structured tables, stages, prepared semantic-model YAML or semantic views; SQL plus YAML knowledge; optional AWS PrivateLink / Azure Private Link.

| Setup step | Exact commands / facts from chunk |
|---|---|
| Step 1 — Log in | Sign in to Snowsight web UI using an admin role |
| Step 2 — Roles/DB/warehouse | `USE ROLE ACCOUNTADMIN;` `CREATE ROLE IF NOT EXISTS SI_ADMIN;` `CREATE DATABASE IF NOT EXISTS intelligence_db;` `CREATE SCHEMA IF NOT EXISTS intelligence_db.intelligence_schema;` `CREATE WAREHOUSE IF NOT EXISTS intelligence_wh WITH WAREHOUSE_SIZE = 'SMALL' AUTO_SUSPEND = 60 AUTO_RESUME = TRUE INITIALLY_SUSPENDED = TRUE;` |
| Step 3 — Initialize object | Snowsight: AI & ML > Agents > Snowflake Intelligence tab > settings (auto-created on first access); SQL: `CREATE SNOWFLAKE INTELLIGENCE SNOWFLAKE_INTELLIGENCE_OBJECT_DEFAULT;` Only one object per account; container holding curated list of agents |
| Step 4 — Cross-region (optional) | `SELECT CURRENT_REGION();` `ALTER ACCOUNT SET CORTEX_ENABLED_CROSS_REGION = 'ANY_REGION';` or `'AWS_US'` / `'AWS_US, AWS_EU'`; transparently calls models deployed elsewhere; incurs additional data transfer costs |
| Step 5 — Privileges | `GRANT MODIFY ON SNOWFLAKE INTELLIGENCE SNOWFLAKE_INTELLIGENCE_OBJECT_DEFAULT TO ROLE SI_ADMIN;` `CREATE ROLE IF NOT EXISTS SI_USER;` `GRANT USAGE ON SNOWFLAKE INTELLIGENCE SNOWFLAKE_INTELLIGENCE_OBJECT_DEFAULT TO ROLE SI_USER;` `GRANT DATABASE ROLE SNOWFLAKE.CORTEX_USER TO ROLE SI_USER;` `GRANT DATABASE ROLE SNOWFLAKE.CORTEX_EMBED_USER TO ROLE SI_USER;` |
| Step 6 — Create agent | Navigate AI & ML > Agents > Create agent; select Database and Schema, enter Agent object name and Display Name, click Create Agent; add description, questions, tools (Analyst, Search, custom); Save; agents are NOT automatically added to the Intelligence object |

**Covers:** chunk 02-user-interface-layer.md (UI layer through Step 6—Create a Snowflake Cortex Agent, as present in the chunk file)
