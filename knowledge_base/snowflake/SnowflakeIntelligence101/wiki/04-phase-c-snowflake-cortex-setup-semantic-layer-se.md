[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Phase C—Snowflake Cortex setup (semantic layer, search and agent)
**In one sentence:** Phase C turns the YAML model into a living Semantic View, optionally provisions a Cortex Search service over unstructured reviews, then creates the `sales_agent` brain that routes questions to Cortex Analyst for SQL versus Cortex Search for text.
## Key points
- A Semantic View is a schema-level object that keeps business logic inside the database, bridging how users describe data and how it is stored, combining LLM reasoning with rule-based definitions to improve accuracy.
- Two equivalent creation paths exist: `CALL SYSTEM$CREATE_SEMANTIC_VIEW_FROM_YAML('sales_db.analytics', GET_PRESIGNED_URL(@semantic_models, 'sales_analysis.yaml'), FALSE)` or a direct `CREATE OR REPLACE SEMANTIC VIEW sales_analysis` mapping tables, dimensions, and metrics.
- The worked `sales_analysis` view maps `products` and `sales` tables with primary keys `product_id` / `sale_id`, exposes dimensions `product_name`, `category`, `sale_date`, and defines metrics `total_revenue AS SUM("total_amount")` and `units_sold AS SUM("quantity")`.
- Optional Cortex Search requires `CREATE OR REPLACE TABLE product_reviews (review_id INT, product_id INT, review_text STRING, review_date DATE)` plus `ALTER TABLE ... SET CHANGE_TRACKING = TRUE`, with non-zero time-travel retention needed for incremental refreshes.
- The `product_review_search` service indexes `ON review_text` with `ATTRIBUTES review_id, product_id, review_date`, using `WAREHOUSE = analytics_wh` and `TARGET_LAG = '1 hour'`, blending vector embeddings and keyword matching with default `snowflake-arctic-embed-m-v1.5` (768 dimensions).
- Available embedding options cited are `snowflake-arctic-embed-m-v1.5` (default, 768 dims), `snowflake-arctic-embed-l-v2.0` (1024 dims, higher quality), and `snowflake-arctic-embed-s` (384 dims, faster).
- The agent is created minimally via `CREATE AGENT sales_agent COMMENT = 'Agent for analyzing product sales data'`, then finished in Snowsight at AI & ML > Agents > sales_agent by adding a `Sales_Analyst` tool (semantic view `sales_analysis`, warehouse `analytics_wh`, 60s timeout) and a `Product_Reviews_Search` tool (search service `product_review_search`, ID `Review_id`, Title `Review_text`).
---
## Step 1 — Turn YAML into a living Semantic View
> "This is a schema-level object that keeps your business logic inside the database where it belongs."

Two options:

**Option 1 — Create from YAML file:**
```sql
CALL SYSTEM$CREATE_SEMANTIC_VIEW_FROM_YAML( 
  'sales_db.analytics', 
  GET_PRESIGNED_URL(@semantic_models, 'sales_analysis.yaml'), 
  FALSE 
);
```

**Option 2 — Create directly in SQL:**
> "It does the same thing: it maps metrics and dimensions so the LLM doesn't have to guess what columns mean."

```sql
CREATE OR REPLACE SEMANTIC VIEW sales_analysis 
TABLES ( 
  products AS sales_db.analytics.products PRIMARY KEY ("product_id"), 
  sales AS sales_db.analytics.sales PRIMARY KEY ("sale_id") 
) 
DIMENSIONS ( 
  products.product_name AS "product_name", 
  products.category AS "category", 
  sales.sale_date AS "sale_date" 
) 
METRICS ( 
  sales.total_revenue AS SUM("total_amount"), 
  sales.units_sold AS SUM("quantity") 
) 
COMMENT = 'Semantic view for analyzing phone and earphone sales data'
```

| Element | Value in worked example |
|---|---|
| Database.schema | `sales_db.analytics` |
| YAML file | `sales_analysis.yaml` via `@semantic_models` |
| Tables + keys | `products (product_id)`, `sales (sale_id)` |
| Dimensions | `product_name`, `category`, `sale_date` |
| Metrics | `total_revenue = SUM(total_amount)`, `units_sold = SUM(quantity)` |

> "They're metadata objects that improve LLM accuracy by combining reasoning with rule-based definitions."

## Step 2 — Configure Cortex Search (optional for unstructured data)
Use when product documentation, descriptions, reviews, or support docs need semantic search over text.

```sql
CREATE OR REPLACE TABLE product_reviews ( 
  review_id INT, 
  product_id INT, 
  review_text STRING, 
  review_date DATE 
);
```

```sql
ALTER TABLE product_reviews SET CHANGE_TRACKING = TRUE;
```
> "Note: Change tracking must be enabled with non-zero time travel retention on all underlying objects to support incremental refreshes."

Sample rows inserted (mix of praise and complaints to test reasoning later):

| review_id | product_id | review_text | review_date |
|---|---|---|---|
| 1 | 1 | 'Amazing phone with great camera quality and battery life. Highly recommended!' | 2026-01-15 |
| 2 | 2 | 'Premium device but expensive. Display is stunning and performance is top-notch.' | 2026-01-18 |
| 3 | 8 | 'Best noise cancellation I have experienced. Comfortable for long listening sessions.' | 2026-01-20 |
| 4 | 9 | 'Sound quality is exceptional. Battery life could be better but overall excellent.' | 2026-01-22 |
| 5 | 14 | 'Great value for money. Sound quality rivals premium brands at half the price.' | 2026-02-08 |

Provision the search service:
```sql
CREATE OR REPLACE CORTEX SEARCH SERVICE product_review_search 
  ON review_text 
  ATTRIBUTES review_id, product_id, review_date 
  WAREHOUSE = analytics_wh 
  TARGET_LAG = '1 hour' 
  AS ( 
    SELECT  
      review_id, 
      product_id, 
      review_text, 
      review_date 
    FROM product_reviews 
  );
```

| Parameter | Meaning stated in source |
|---|---|
| `ON review_text` | Specifies the column to index for full-text search. |
| `ATTRIBUTES` | Lists additional columns you want to return in results or filter on when querying. |
| `WAREHOUSE` | The virtual warehouse used for running the source query, building the search index, and keeping it refreshed. |
| `TARGET_LAG = '1 hour'` | Defines how fresh results need to be; service checks for updates approximately once per hour. |

> "Snowflake Cortex Search service uses a combination of vector embeddings and keyword matching. It uses the snowflake-arctic-embed-m-v1.5 embedding model by default, though you can specify a different model using the EMBEDDING_MODEL parameter."

| Model | Dimensions / note |
|---|---|
| `snowflake-arctic-embed-m-v1.5` | default, 768 dimensions |
| `snowflake-arctic-embed-l-v2.0` | 1024 dimensions, higher quality |
| `snowflake-arctic-embed-s` | 384 dimensions, faster |

## Step 3 — Create the Cortex agent
> "The Agent is the 'brain' that orchestrates everything. It decides whether a user's question requires a SQL query (via Analyst) or a text search (via Search)."

```sql
CREATE AGENT sales_agent 
  COMMENT = 'Agent for analyzing product sales data'
```

Remaining configuration in Snowsight UI at AI & ML > Agents > sales_agent: click Edit, go to Tools tab, add Cortex Analyst and Cortex Search.

Adding Cortex Analyst:
- Click +Add, select database and schema, choose the `sales_analysis` semantic view.
- Name: `Sales_Analyst`; description auto-generated via "Generate with Cortex" or written manually.
- Warehouse: Custom → `analytics_wh`; Query Timeout ~60 seconds; click Add.

TL;DR — Analyst tool:

| Field | Value |
|---|---|
| Name | `Sales_Analyst` |
| Semantic View | `sales_analysis` |
| Warehouse | `analytics_wh` |
| Query Timeout | 60 seconds |

Adding Cortex Search (same flow for `product_review_search`):
- Click +Add, select database and schema, choose `product_review_search`.
- Name: `Product_Reviews_Search`; ID column: `Review_id`; Title column: `Review_text`; click Add.

TL;DR — Search tool:

| Field | Value |
|---|---|
| Name | `Product_Reviews_Search` |
| Search | `product_review_search` |
| ID | `Review_id` |
| Title | `Review_text` |
| Query Timeout | 60 seconds |

> "Once everything is configured, your Tools section should look like this" — then "Finally, click Save to complete the configuration. You're done."

**Covers:** Phase C — Semantic View creation, Cortex Search service, and Cortex agent tool wiring (chunk 04-phase-c-snowflake-cortex-setup-semantic-layer-se)
