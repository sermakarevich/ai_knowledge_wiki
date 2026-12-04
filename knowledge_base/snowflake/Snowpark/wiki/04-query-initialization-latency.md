> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Fig. 4. Query Initialization Latency Comparison
**In one sentence:** The chunk titled "Fig. 4. Query Initialization Latency Comparison" contains no query-initialization latency numbers and instead presents Fig. 5 dynamic memory estimation, row redistribution for UDFs with Fig. 6 results, production case studies (CTC and Fidelity), and the conclusion.
## Key points
- The chunk provides no Fig. 4 latency comparison numbers, so no latency claim can be reported from this chunk alone.
- Figure 5 visualizes 50 sampled production workloads to compare dynamic estimation against the static-memory-allocation approach, which wastes memory and causes OOM crashes.
- The dynamic-estimation approach helps Snowpark "reduce the OOM rate below 0.0005%, while keeping the 90 percentile query queueing time below 5ms in production."
- Snowpark runs multiple Python interpreter processes per virtual warehouse, so unevenly distributed workloads cause data skew that is especially costly because "Snowpark's Python user code may take a longer time to process a single row."
- Row redistribution uses a round-robin source-rowset operator across Python interpreter processes, gated by a threshold (T) on per-row execution time from historical stats, with buffered asynchronous redistribution to reduce networking calls.
- Validated on TPCx-BB [13], redistribution improves UDF queries "from 0.6% to 28.1%," is applied to 37.6% of Snowpark UDF queries in production, and shows "on average 20.4% performance gain when redistribution is applied" by A/B replay.
- As of June 2024, over 50% of Snowflake customers use Snowpark with more than 100 million Snowpark queries per day; CTC cut costs by 54% moving ETL from Spark to Snowpark, and Fidelity gained 77x on Min-Max Scaling, 50x on One-Hot Encoding, and 17x on Pearson Correlation.
---
## Note on source mismatch
**Covers:** Chunk 04-fig-4-query-initialization-latency-comparison, lines 1–136 (title names Fig. 4; body contains Fig. 5, Sec. C Row Redistribution, Sec. V Production Case Studies, Sec. VI Conclusion, Acknowledgment, References)

> No query-initialization latency table, values, or Fig. 4 description appear in the chunk body; the sections below mirror what is actually present without inventing Fig. 4 content.

## Fig. 5. Static Memory Allocation vs. Dynamic Estimation
**Covers:** Chunk lines 4–15

| Claim | Exact value / wording from chunk |
|---|---|
| Sample | "visualization of 50 sampled production workloads across different memory consumption ranges" |
| Baseline problem | "cause memory wasting for certain workloads, reflected as longer workloads queuing time, and also cause OOM crashes for other workloads" |
| Dynamic estimation | "can effectively estimate the consumptions, especially for production workloads, which are usually stable, or evolve gradually" |
| OOM rate | "reduce the OOM rate below 0.0005%" |
| Queueing time | "keeping the 90 percentile query queueing time below 5ms in production" |

## C. Row Redistribution for User Defined Functions
**Covers:** Chunk lines 17–48, 63

- Mechanism: "the source rowset operator will redistribute the rows across all Python interpreter processes in different virtual warehouse nodes using a round-robin approach, ensuring full parallelism."
- Cost: redistribution "may need to send rows to the Python interpreter processes in a remote node," increasing "the number of networking calls" and "the overhead to move data between different nodes"; "When overhead exceeds the impact of data skew, performance is even worse with redistribution applied."
- Gating: "we examine the workload's per-row execution time from historical stats and define a threshold (T) to determine whether it is worth row level redistribution."
- Batching: "as the source rowset operator generating output rows, we buffer the rows and asynchronously redistribute them to the target rowset operator when the receiver finishes the previous batch of work."
- Validation: "We validated the redistribution approach using the TPCx-BB [13] benchmark. Among queries with UDFs, we see performance improvements from 0.6% to 28.1%, as illustrated in Figure 6."
- Production: "we observe redistribution is applied to 37.6% Snowpark UDF queries, and by A/B replaying applicable queries, it shows on average 20.4% performance gain when redistribution is applied."

## V. Production Case Studies — adoption baseline
**Covers:** Chunk lines 16–28

> "Since Snowpark for Python became generally available in June 2022, adoption has grown rapidly. As of June 2024, over 50% of Snowflake customers are using Snowpark, with more than 100 million Snowpark queries running every day."

## V.A. Data Engineering Case Study — Chicago Trading Company (CTC) [18]
**Covers:** Chunk lines 29–60

- Workload: "runs tens of thousands of ETL jobs every day to process various datasets, including feeds from every exchange they trade on, historical trading prices and third-party data."
- Prior pain: "Historically, CTC operated Spark [14] clusters for data engineering tasks, and struggled with performance as well as frequent job failures, impacting critical SLAs."
- Reported advantages:
  - "Reduced costs and stronger security by eliminating data movement: By moving toward a fully integrated solution, CTC cut down costs by 54%, saving millions each year by getting better visibility into spend and avoiding costly data transfers, which also pose security risks."
  - "Increased reliability and speed for more efficient data processing: In addition to resolving the reliability issues it saw on managed Spark, the CTC team was able to hit their SLA deadline every day for the first time in the company's history."
  - "Simplified ecosystem for improved usability and innovation."
- Summary line: "Overall, by moving to Snowpark, CTC's research platform brings development to the data for quick, cost-effective and reliable data processing."

## V.B. AI/ML Case Study — Fidelity [19]
**Covers:** Chunk lines 61–104

| Scenario | Result stated in chunk |
|---|---|
| Min-Max Scaling [20], "scaled into a fixed range between 0 and 1" | "Snowpark eliminates all data movement and brings 77x performance acceleration" (baseline "doesn't scale on large datasets") |
| One-Hot Encoding [21] for categorical values | "Snowpark parallelizes processing for the data transformation and eliminates the data read and write times to bring 50x performance improvements" |
| Pearson Correlation [22] | "By leveraging Snowpark for computing the values, the customer observes 17x performance gain over the original baseline solution" |

> "Overall, Fidelity has achieved significant time, performance and cost benefits by bringing the compute closer to the data."

## VI. Conclusion (as present in chunk)
**Covers:** Chunk lines 105–123

> "In summary, Snowpark provides capabilities for users to run Python and other programming language workloads in Snowflake through user code conversion to SQL statements, as well as code execution in Snowpark secure sandboxes, which reside in Snowflake virtual warehouses."
> "Through additional optimizations, such as package caching mechanisms, historical stats-based scheduling, and data skew handling through row level redistribution, Snowpark brings further performance benefits to diverse workloads, varying from data engineering to AI/ML tasks."
