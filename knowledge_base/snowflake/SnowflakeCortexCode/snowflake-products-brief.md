# Snowflake Inc. — Main Products Brief (Late 2026, Interview Prep)

> Written in simple language. Abbreviations are expanded on first use.
> Focus: what each product is, who uses it, how Snowflake makes money from it.

## 0. One-paragraph overview

Snowflake Inc. sells the AI (Artificial Intelligence) Data Cloud: one fully managed platform, running on Amazon Web Services (AWS), Microsoft Azure, and Google Cloud Platform (GCP), where companies store data once and then run analytics, engineering, Artificial Intelligence / Machine Learning (AI/ML), apps, and sharing without moving copies around. Snowflake charges mainly by use: you pay for computer power when you run things, plus a flat fee for data you store. That is why almost every product below ties back to more use of storage or compute.

---

## 1. AI Data Cloud / Elastic Data Warehouse

**What it is in simple language:**
The original core product, now called the AI Data Cloud. Think of it as a very large, elastic warehouse for data that lives in the cloud. Elastic means it grows and shrinks automatically.

It stores structured data (neat tables), semi-structured data (like JavaScript Object Notation (JSON) logs), and unstructured data (like text files, images) together. When you ask a question in Structured Query Language (SQL — the standard language for asking databases questions), Snowflake starts up extra computer power, answers fast even if thousands of people ask at once, then shuts that power down.

Key parts of the design:
- Optimized storage: one copy of data, automatically squeezed smaller (compressed).
- Elastic, multi-cluster compute: many separate engines can work at the same time without slowing each other.
- Cloud services layer: Snowflake handles updates, security checks, and organizing behind the scenes.
- Snowgrid: the layer that connects Snowflake accounts across regions and clouds so they feel like one system.

**Who uses it:**
Data analysts running dashboards, data engineers building tables, business teams asking questions in Snowsight (Snowflake's web screen), and increasingly Artificial Intelligence (AI) teams who want all their company data in one place to feed models.

**How it makes money:**
This is the main money engine. Customers buy Snowflake credits. Credits are spent when virtual warehouses (the named bundles of computer power, sized Extra-Small to very large) run — billed per second with a 60-second minimum each start. Bigger warehouse = more credits per hour. Also billed for serverless features (Snowflake-managed power like Snowpipe for automatic loading) and cloud-services power if heavy. Editions matter: Standard, Enterprise (most popular, adds multi-cluster power and longer Time Travel to recover old data), Business Critical (adds private connections and backup across regions), Virtual Private Snowflake (VPS — your own isolated setup). Higher editions = higher price per credit, roughly $2 to $4 per credit on demand.

## 2. Storage / Compute Split (how the business model works)

**What it is in simple language:**
Old databases tied storage (where data sleeps) and compute (the workers who answer questions) together. If you needed more workers, you had to buy a bigger box with more storage too.

Snowflake split them into three separate layers: storage, compute, and cloud services. You can keep 100 Terabytes (TB) sitting cheaply while only paying for 5 minutes of heavy computing. Or ten teams can each start their own workers on the same single copy of data without copying it.

Practical rules as of 2026:
- Storage: monthly fee on average Terabytes stored per day, after automatic squeezing. Example public docs use ~$23 per Terabytes (TB) per month for on-demand (varies by region and contract). No fee to bring data in (ingress is free).
- Compute: credits per second while warehouses run. Example: Small = 2 credits/hour, Medium = 4, Large = 8, Extra-Large = 16, etc.
- Data transfer (egress): fee per Terabytes (TB) only when you move data out to another region or another cloud. No fee inside the same setup.

**Who uses it / why they care:**
Finance and platform owners (FinOps — Financial Operations, the practice of controlling cloud bills) love it because they can stop workers when idle and track cost per team. Engineers love it because they never fight over one overloaded machine.

**How it makes money:**
This split *is* the pricing. It encourages customers to store more (steady storage rent) and to run more workloads (more credits burned). Snowflake also sells pre-paid capacity at a discount versus month-to-month on-demand to lock in spend.

## 3. Snowpark

**What it is in simple language:**
A way for programmers to work inside Snowflake using their favorite language, not just Structured Query Language (SQL).

Snowpark is a set of tools (libraries and safe running spaces) that lets you write Python (the most popular language for data work), Java, and Scala code that runs directly on Snowflake's fast engine where the data already sits. Includes:
- Snowpark DataFrames: a familiar table-style way to write code in Python/Java/Scala.
- pandas on Snowflake: support for pandas (a popular Python toolkit for tables) so existing code runs faster without rewrites.
- User-Defined Functions (UDFs — small custom functions you write) and stored procedures (saved programs that run inside the database).
- Snowpark Connect for Apache Spark: lets old Apache Spark (an open-source engine for big data jobs) code run on Snowflake warehouses via the Spark Connect protocol, with Snowflake claiming ~42% savings on complex Extract, Transform, Load (ETL — the process of pulling data in, cleaning it, and loading it for use) jobs.
- Snowpark Container Services: run larger programs and apps in containers (small packaged computers) on compute pools.

Claim from Snowflake in 2026: 50%+ of customers use Snowpark weekly (as of April 2024 metric still quoted), with 4.6x faster speed and 35% cost savings vs. managed Spark in customer tests.

**Who uses it:**
Data engineers building pipelines, data scientists doing feature engineering (preparing data for models), and Machine Learning (ML) teams who live in Python and do not want to move data out to another system.

**How it makes money:**
Snowpark itself is included in all editions (even Standard). Snowflake makes money when Snowpark code runs — it burns warehouse credits or container-service credits just like Structured Query Language (SQL) does. It also keeps customers from leaving: if your Python work already runs inside Snowflake, you store more and compute more there instead of paying Databricks or another Spark service.

## 4. Data Sharing and Marketplace (including Internal Marketplace)

**What it is in simple language:**
A way to share live data without sending files or building pipelines. Zero-ETL (Extract, Transform, Load) means no extra copying work.

Two building blocks:
- Share: a secure window into your tables. The other company sees live data but the data never leaves your account. You can take it back anytime.
- Listing: a packaged product built on a Share, with description, sample queries, and rules. Listed privately to one partner, or publicly.

Two stores:
- Snowflake Marketplace (external): public shop with thousands of ready-to-query datasets, apps, and Artificial Intelligence (AI) services. Example 2026 press: partners earned $100M in first half of 2026, driven by agentic Artificial Intelligence (AI) products.
- Internal Marketplace: private shop inside your own company to find approved data products across teams. Fits Data Mesh (an idea where each team owns its data as a product instead of one central team doing everything).

Also related: Snowflake Native Apps (apps that run inside the customer's Snowflake so the data never moves), Connected Apps, and Data Clean Rooms (safe rooms where two companies can combine sensitive data without seeing each other's private details).

**Who uses it:**
Providers: data sellers (weather, financial, marketing data), software companies selling Native Apps. Consumers: analysts, marketers, banks, hospitals who want fresh outside data in minutes. Internal users: any employee looking for an approved table instead of asking for access by ticket.

**How it makes money:**
Sharing itself has no direct fee for the provider — provider keeps paying storage. Consumer pays compute (their own warehouse power) to query shared data. If a listing is paid, the provider sets the price and Snowflake handles billing. For users without Snowflake, providers can make Reader Accounts (small Snowflake accounts for reading only) — then the provider pays the compute. Net effect: more sharing = more queries = more credits burned, plus Snowflake takes part in the app/data economy. Snowflake even offers a Collaboration Rebate to encourage sharing.

## 5. Snowflake Horizon (now Horizon Catalog) — Governance

**What it is in simple language:**
Horizon is the built-in rulebook and search engine for data. As of Summit 2026 it is called Horizon Catalog. It answers: where is our data, who can see it, is it good, and is it safe for Artificial Intelligence (AI)?

What it does:
- Access control: Role-Based Access Control (RBAC — permissions based on job role), hiding columns (masking), filtering rows (for example, a manager sees only her region).
- Find and understand: one search across Snowflake and outside catalogs, with column-level lineage (a map showing where each number came from) and popularity ranking.
- Quality and watching: continuous checks for fresh, correct data, plus audit logs.
- Protect sensitive data: automatic finding and tagging of Personal Identifiable Information (PII — like names, emails), then enforcing rules everywhere.
- Artificial Intelligence (AI) guardrails: same rules follow to agents and tools. Blocks sensitive data before it reaches a chatbot, traces Artificial Intelligence (AI) answers back to source tables. Includes Model Context Protocol (MCP — a standard way for Artificial Intelligence (AI) agents to call tools) controls and an agent dashboard.
- Open and connected: built on Apache Polaris (open-source catalog project) and Apache Iceberg (open table format for big data lakes). Works with other engines via Iceberg Representational State Transfer (REST — a standard web way for programs to talk) Catalog Application Programming Interface (API — a defined way for software to ask another system to do something). Connectors for PostgreSQL, Tableau, Microsoft Power BI, dbt.

**Who uses it:**
Data stewards (people in charge of data quality), governance leaders, Chief Information Security Officers (CISOs — heads of security), compliance teams in banks/hospitals, and developers who need trusted context (Semantic Views — saved business definitions like "revenue means X") for dashboards and agents.

**How it makes money:**
Horizon features are mostly bundled by edition to push upgrades: basic controls in Standard, granular controls in Enterprise, highest security (Tri-Secret Secure, private connectivity, failover) in Business Critical / Virtual Private Snowflake (VPS). It does not bill separately like compute, but it justifies higher price per credit and keeps large regulated customers who would otherwise leave. Good governance also lets companies safely share and build Artificial Intelligence (AI), which drives more compute use.

---

## Quick comparison table (for interview recall)

| Product | Simple analogy | Main user | Money trigger |
|---|---|---|---|
| AI Data Cloud / Warehouse | Elastic library + workers on call | Analysts, engineers | Warehouse credits burned per second |
| Storage/Compute split | Pay rent + pay taxi separately | FinOps, platform owners | Storage $/TB + credits + egress |
| Snowpark | Speak Python inside the warehouse | Python / Spark engineers, scientists | More workloads run = more credits |
| Sharing + Marketplace | Share live window, not file copy | Partners, data sellers, internal teams | Consumer compute, paid listings, Reader Accounts |
| Horizon Catalog | Rulebook + search + guardrails | Security, stewards, compliance | Upsell to Enterprise / Business Critical, enables more use |

## Analyst view (independent check)

- Forrester Consulting Total Economic Impact (TEI — a Forrester method to calculate money gained vs. spent), commissioned by Snowflake, 2024 study still quoted in 2025-2026: 354% Return on Investment (ROI — profit compared to cost) over 3 years, ~$24.9M benefits vs ~$5.5M costs, ~$19.4M Net Present Value (NPV — today's value of future money). Drivers: consolidating tools, faster insights, 6% incremental revenue lift. Note: commissioned, so treat as optimistic.
- Gartner Peer Insights (verified user reviews site): Snowflake AI Data Cloud rated ~4.8/5 across 400+ reviews in 2026, praised for performance on large concurrent queries, security, and ease vs. legacy warehouses. Common analyst contrast is Snowflake vs. Databricks: Snowflake seen as simpler managed warehouse + sharing/governance; Databricks seen as stronger for deep Spark / Machine Learning (ML) customization.

---

## Investigation logic (sources checked, in order)

1. Web search `site:snowflake.com` for Data Cloud / elastic warehouse overview — opened `snowflake.com/en/why-snowflake/what-is-data-cloud/` to confirm AI Data Cloud definition, 4 layers (storage, elastic multi-cluster compute, cloud services, Snowgrid).
2. Web search `site:snowflake.com` for Snowpark — opened `snowflake.com/en/product/features/snowpark/` to confirm languages, DataFrames, pandas, User-Defined Functions (UDFs), Snowpark Connect for Apache Spark, weekly use and performance claims.
3. Web search `site:snowflake.com` for sharing/marketplace — opened `snowflake.com/en/product/use-cases/zero-etl-data-sharing/` to confirm zero-copy sharing, Share vs Listing difference, pricing (provider pays storage, consumer pays compute, Reader Accounts), plus press blog on $100M partner earnings H1 2026.
4. Web search `site:snowflake.com` for Horizon — opened `snowflake.com/en/product/features/horizon/` to confirm Horizon Catalog rename, Artificial Intelligence (AI) guardrails, lineage, masking, Polaris/Iceberg openness.
5. Web search pricing/architecture — opened `snowflake.com/en/why-snowflake/what-is-data-cloud/data-cloud-architecture/` and `snowflake.com/en/pricing-options/` plus `docs.snowflake.com/en/user-guide/credits.html` (Understanding overall cost) to confirm 3-way split: virtual warehouse / serverless / cloud-services compute, per-second billing, storage per Terabytes (TB), egress fees, edition ladder.
6. Web search for analyst sources — found Gartner Peer Insights reviews page and Forrester Total Economic Impact (TEI) study summary via snowflake.com resource + tei.forrester.com landing (354% Return on Investment (ROI), $24.9M benefits) as 1-2 independent checks.

## 5 likely interview questions about the product suite

1. Why does separating storage and compute matter to a customer deciding between Snowflake and a traditional on-site warehouse?
2. A Python team runs Apache Spark elsewhere today — how would you pitch Snowpark and Snowpark Connect to bring that work into Snowflake without losing governance?
3. How would you explain Share vs. Listing vs. Internal Marketplace to a business user who just wants safe access to data fast?
4. A bank worries about Artificial Intelligence (AI) leaking Personal Identifiable Information (PII) — which Horizon Catalog controls would you highlight and how do they follow data into agents?
5. Snowflake charges by consumption, not by seats — how does that change how you would sell expansion (more workloads, sharing, Native Apps) vs. selling licenses?
