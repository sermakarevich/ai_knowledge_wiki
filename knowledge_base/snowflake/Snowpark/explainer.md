> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Snowpark: Performant, Secure, User-Friendly Data Engineering and AI/ML Next To Your Data — In Plain Language

In short: Snowpark lets you run Python data and AI work right where your data already lives in Snowflake, instead of shipping data out to another system and back.

## What is this about?

Snowflake is a cloud data platform that keeps storage and compute separate, so you can scale each side independently.

That design works well for analytics, data lakes, warehouses, lakehouses, and data meshes.

The problem was what came next: for heavier data engineering or AI/ML, many teams did analytics in Snowflake, exported data to Spark or similar, then imported results back.

Snowpark is Snowflake's answer: a managed, turnkey way to run Python and other-language workloads next to the data, inside Snowflake.

It has three explicit goals: high performance, strong security and governance, and ease of use.

As of June 2024, over 50% of Snowflake customers use Snowpark, with more than 100 million Snowpark queries per day.

## Why does it matter?

Moving data out to another system sounds simple, but it creates four headaches:

1. Slowdowns: waiting for large transfers across system boundaries.
2. Extra cost: paying for ingress, egress, and duplicate infrastructure.
3. More risk: every copy moved outside Snowflake is another place to secure and govern.
4. More chores: setting up, tuning, and babysitting Spark clusters instead of doing business logic.

Snowpark matters because it removes that round trip.

You bring the computation to the data, not the data to the computation.

For business-critical data, that means you keep Snowflake's access control, governance, elasticity, and scaling, while still using familiar Python tools like Pandas, NumPy, PyTorch, and TensorFlow.

Two production stories show the payoff:

- Chicago Trading Company (CTC) runs tens of thousands of ETL jobs per day and cut costs by 54% moving ETL from Spark to Snowpark, while finally hitting its daily SLA reliably.
- Fidelity saw 77x on Min-Max Scaling, 50x on One-Hot Encoding, and 17x on Pearson Correlation by eliminating data movement and parallelizing inside Snowflake.

## How does it work?

Think of Snowpark as fitting extra workshops inside Snowflake's existing factories, called virtual warehouses.

A virtual warehouse is an elastic cluster of machines that runs your queries. Snowpark adds secure sandboxes inside those warehouses.

That way SQL analytics and Python work share the same elastic resources but stay isolated from each other.

You write Python in three friendly ways:

- Stored procedures: run any Python code, including code that issues queries back to Snowflake.
- DataFrame API: write familiar DataFrame operations; Snowpark turns them into SQL so you get the SQL engine's scale for free.
- Functions: UDFs run per row inside SQL, UDTFs return whole tables, and UDAFs aggregate groups. Vectorized versions work on Pandas DataFrames at a time for speed.

Under the hood, when Python runs as part of SQL:

1. Needed packages are installed on warehouse nodes inside the sandbox.
2. Because Python before 3.13 has a Global Interpreter Lock, Snowpark starts many interpreter processes per function to get real parallelism.
3. It initializes once before forking to save startup time.
4. Warehouse workers pass chunks of rows to interpreters over gRPC.
5. Afterward, packages stay in a local cache, so the next similar query starts much faster.

Security is layered because arbitrary user code is riskier than fixed SQL statements:

- Namespaces isolate processes from each other.
- Cgroups limit CPU and memory so one workload cannot starve others.
- Syscall filtering blocks insecure low-level calls.
- A supervisor process logs denied calls to spot abuse and learn workload patterns.
- Even if code or the sandbox were compromised, network egress policies and proxies, created by the control plane and enforced at the edge, stop data from leaving except to places you explicitly allowed.

Performance is tuned with three practical tricks:

- Package caching to cut startup delay on repeat queries.
- Smarter scheduling with history-based dynamic memory estimation: instead of reserving a fixed chunk that wastes memory or crashes, it learns stable production patterns. Result: OOM rate below 0.0005% while keeping 90th-percentile queueing under 5ms.
- Row redistribution to fix skew: if some interpreters get stuck with slow rows, a source operator re-deals rows round-robin to all interpreters. It only kicks in when historical per-row time exceeds a threshold T, and it buffers batches asynchronously to limit network chatter.

On a benchmark with UDFs, that redistribution helped by 0.6% to 28.1%. In production it applies to 37.6% of Snowpark UDF queries, with about 20.4% average gain when applied.

## Where can this be used?

Use Snowpark wherever you would otherwise export Snowflake data for processing elsewhere:

- Daily ETL and ELT: tens of thousands of jobs, exchange feeds, prices, third-party data, as in the CTC case.
- Data preparation for analytics: cleaning, joining, transforming large tables without leaving governance.
- Feature engineering for ML: scaling numbers to 0-1, encoding categories, computing correlations, as in the Fidelity case.
- Custom business logic in SQL: per-row scoring, table-generating functions, group aggregations, directly callable from SQL.
- Teams that know Python but do not want to run clusters: no extra compute to maintain, and built-in Snowflake usability carries over.

It fits best when data is already in Snowflake, workloads are large or frequent, security matters, and you want Python libraries without managing Spark.

## Conclusions & takeaways

Snowpark turns Snowflake from an analytics-only service into a place to do full data engineering and AI/ML next to the data.

The core ideas are simple: share the warehouse, isolate with sandboxes, compile DataFrames to SQL when possible, run the rest in cached Python workers, and guard the exits.

If you remember only three things, remember performance, security, and ease of use — the stated design goals that shape every choice above.

For practitioners, the takeaway is practical: less moving, less tuning, more reuse of governance and elasticity you already pay for.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Virtual warehouse | Snowflake's elastic cluster of machines that runs queries; the "muscle" you borrow on demand |
| Control plane / Cloud services | Snowflake's "brain" that manages warehouses, queries, metadata, access, and encryption |
| DataFrame API | Write Python table operations; Snowpark converts them to SQL behind the scenes |
| Stored procedure | A saved Python routine that can run on demand and talk back to Snowflake |
| UDF / UDTF / UDAF | Custom function per row / function returning a table / function aggregating a group, all callable from SQL |
| Global Interpreter Lock (GIL) | Old Python limit of one thread running at a time; reason Snowpark uses many processes |
| gRPC rowset passing | Fast internal messaging used to hand chunks of rows to Python workers |
| Sandbox (namespaces, cgroups) | Isolated playpen where user code runs without seeing or hogging neighbors |
| Syscall filtering + supervisor | Bouncer that blocks risky low-level calls, plus a logger that records blocked attempts |
| Egress policy / proxy | Allow-list for outside network access, so data cannot leak to unapproved places |
| OOM / Queueing time | Crash from running out of memory / wait before a query gets resources |
| Row redistribution | Re-dealing slow rows evenly across workers to avoid stragglers |
