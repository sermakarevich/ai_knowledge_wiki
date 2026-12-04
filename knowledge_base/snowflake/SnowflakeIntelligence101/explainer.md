> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Snowflake Intelligence 101: A Complete Overview (2026) — In Plain Language

## What is this about?

Think of Snowflake Intelligence as a chat window on top of your data warehouse.

Instead of writing SQL or waiting for an analyst to build a dashboard,
you type a normal question like "What sold best last month?" and get
an answer back — numbers, a short explanation, and often a chart.

It was announced at Snowflake Summit in mid-2025 and became generally
available on November 4, 2025, according to the March 3, 2026 overview.

Under the hood it is not one model. It is an agent system built into Snowflake
called Cortex Agents that figures out what your question needs, runs the
right searches and database queries, and stitches the results together.

It handles two kinds of data at once:

- tidy tables, like sales and products, through a tool called Cortex Analyst;
- messy text, like PDFs, Word files, spreadsheets, and reviews stored in Snowflake stages, through Cortex Search.

You do not need a separate vector database or a custom RAG pipeline to make that work.

## Why does it matter?

Most AI tools live outside the database. That creates four headaches:
moving data around, worrying about who can see what, getting inconsistent
answers, and watching costs sprawl.

Snowflake Intelligence promises the opposite: "bring AI directly to your data
instead of the other way around."

In plain terms, that means:

- Simple: business users ask in English, no SQL or code needed.
- Secure: data stays inside your Snowflake account, and normal permissions still apply.
- Fast: answers come back in seconds, with follow-up questions remembered in a thread.
- Managed: Snowflake handles embeddings, search indexes, model calls, and orchestration.

The trade-offs matter just as much. There is vendor lock-in: outside data must
be moved into Snowflake first. Accuracy lives or dies on how well you define
business terms. And there is no free tier — you pay for the Analyst calls,
Search index, and warehouse time underneath.

## How does it work?

Imagine you ask a question in Snowsight under AI & ML > Agents > Snowflake Intelligence,
or at ai.snowflake.com. Here is the relay race that follows:

1. You type. The chat UI shows your answer, charts, and the agent's reasoning.
2. The Cortex Agent plans. It does not query right away. It breaks the job into steps,
   for example: search reviews for context, then run SQL for numbers, then draw a chart.
3. Analyst runs the numbers. Cortex Analyst turns English into optimized SQL using
   a Semantic View — a dictionary that maps "revenue" or "category" to real tables,
   columns, and formulas like total_revenue as SUM(total_amount).
4. Search reads the text. Cortex Search looks through the text column you indexed,
   mixing word-match and meaning-match, then re-ranks to pick the best hits.
5. Extras kick in. Data-to-Chart draws a Vega-Lite chart when helpful. Stored
   procedures or webhooks can do custom actions. AI Functions like AI_COMPLETE
   let you call an LLM right inside SQL.
6. Everything runs as normal Snowflake work on virtual warehouses and serverless
   compute, so permissions, logging, and scale come along for free.

Setting it up takes admin work: ACCOUNTADMIN creates one Intelligence object per
account, grants roles like SI_ADMIN and SI_USER, enables models such as Claude 4.5/4.0/3.7/3.5
and GPT 5/4.1, wires warehouses and stages, and then curates which agents each role can see.

The worked example makes it concrete: a sales_analysis view maps products and sales
tables, a product_review_search service indexes review_text hourly, and a sales_agent
gets two tools — Sales_Analyst for SQL and Product_Reviews_Search for text.

## Where can this be used?

Any team that today waits on BI for simple questions is a candidate:

- Sales and merchandising: "Which categories grew in February? What do reviews say?"
- Support and product: search docs and reviews alongside ticket counts.
- Finance and ops: quick totals, units sold, and trends without new dashboards.
- Admins: one branded chat place with sample questions, curated agents, and PrivateLink for private networks.

Where it does not fit well yet:

- Data behind logins, like private Google Docs or password-protected shares, must be copied into Snowflake stages first.
- Connecting to Salesforce or HubSpot takes custom stored procedures and webhooks — no native plug.
- Regions without full Cortex support need cross-region inference, which adds delay and cost.
- Heavy use needs planning: agent queries look like normal SQL in history, so track by warehouse or role.

## Conclusions & takeaways

Snowflake Intelligence is best read as Cortex Agents plus Analyst plus Search plus
AI Functions, all governed inside Snowflake.

Remember five things if you try it:

1. Teach it your language first. A clean Semantic View is the difference between right and wrong SQL.
2. Budget three meters: Analyst tokens with about 25% agent markup, Search serving at 6.3 credits per GB per month plus storage, and warehouse time per query.
3. Curate visibility. If you populate the Intelligence object, users see only that list; if not, they see every agent they have access to.
4. Watch limits: 60-second default generation timeout with no partial results, plus TPM and RPM rate limits that return 429 when busy.
5. Verify like a user: switch to a permitted role, open New Chat, check charts, and inspect with SHOW AGENTS, DESCRIBE AGENT, and usage logs.

Done well, you get governed self-service. Done poorly, you get fast, confident, expensive wrong answers.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Snowflake Intelligence | The built-in chat agent layer that answers English questions from Snowflake data |
| Cortex Agent | The planner brain that splits a question into search, SQL, and chart steps |
| Cortex Analyst | The translator that turns English into SQL using your business definitions |
| Cortex Search | The managed finder for text that mixes keyword and meaning search |
| Semantic View / semantic model | A dictionary inside the database that tells the AI what "revenue" really means |
| Cortex AI Functions | Ready-made SQL helpers like AI_COMPLETE to ask an LLM without leaving SQL |
| Data-to-Chart | The auto-chart tool that draws a graph when words alone are not enough |
| Virtual warehouse | Rented compute that runs the generated SQL; bigger means faster and pricier |
| RBAC / USAGE grant | The permission system that decides who can see which data and agents |
| Cross-region inference | Borrowing an AI model from another cloud region when yours does not have it |
