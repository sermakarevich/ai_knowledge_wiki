> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Cortex AISQL: A Production SQL Engine
**In one sentence:** Snowflake's Cortex AISQL is a production query execution engine that integrates AI semantic reasoning into SQL and addresses production-scale cost through AI-aware optimization, adaptive model cascades, and semantic-join rewriting.
## Key points
- Goal is declarative queries blending relational operations with semantic reasoning over structured and unstructured data.
- Core problem is that semantic operations cost more than traditional SQL operations and have different latency/throughput characteristics, making large-scale use prohibitively expensive.
- Current query execution engines are not designed to optimize semantic operations, often leading to suboptimal query plans.
- Cost and selectivity of semantic operations are typically unknown at compilation time, compounding optimization difficulty.
- AI-aware query optimization treats AI inference cost as a first-class optimization objective and reasons about LLM cost during planning for 2–8× speedups.
- Adaptive model cascades route most rows through a fast proxy model and escalate uncertain cases to a powerful oracle model, with 2–6× speedups at 90–95% of oracle model quality.
- Semantic join query rewriting lowers quadratic join time complexity to linear by reformulation as multi-label classification tasks, for 15–70× speedups, often with improved prediction quality.
- AISQL is deployed in production at Snowflake, powering diverse customer workloads across analytics, search, and content understanding.
---
## Paper identity
| Field | Value |
|---|---|
| Title | Cortex AISQL: A Production SQL Engine for Unstructured Data |
| Authors | Paweł Liskowski, Benjamin Han, Paritosh Aggarwal, Bowei Chen, Boxin Jiang, Nitish Jindal, Zihan Li, Aaron Lin, Kyle Schmaus, Jay Tayade, Weicheng Zhao, Anupam Datta, Nathan Wiegand, Dimitris Tsirogiannis |
| Affiliation | Snowflake Inc. |
| arXiv | arXiv:2511.07663v3 [cs.DB] 7 Apr 2026 |
| Venue | SIGMOD Companion '26, Bengaluru, India, May 31–June 5, 2026 |

**Covers:** paper overview, abstract claims, and production engine framing
## Abstract argument
The chunk states the production challenge verbatim:

> "Integrating AI's semantic capabilities directly into SQL is a key goal, as it would enable users to write declarative queries that blend relational operations with semantic reasoning over both structured and unstructured data. However, achieving production-scale efficiency for semantic operations presents significant hurdles."

It lists two hurdles:
1. Semantic operations inherently cost more than traditional SQL operations and possess different latency and throughput characteristics.
2. Current query execution engines are not designed to optimize semantic operations, plus cost and selectivity are typically unknown at compilation time.

The claimed solution:

> "Snowflake's Cortex AISQL is a query execution engine that addresses these challenges through three novel techniques informed by production deployment data from Snowflake customers."

## Three novel techniques with reported gains
| # | Technique as stated in chunk | Reported effect |
|---|---|---|
| First | AI-aware query optimization treats AI inference cost as a first-class optimization objective, reasoning about large language model (LLM) cost directly during query planning | 2–8× speedups |
| Second | Adaptive model cascades reduce inference costs by routing most rows through a fast proxy model while escalating uncertain cases to a powerful oracle model | 2–6× speedups at 90–95% of oracle model quality |
| Third | Semantic join query rewriting lowers the quadratic time complexity of join operations to linear through reformulation as multi-label classification tasks | 15–70× speedups, often with improved prediction quality |

Production claim: "AISQL is deployed in production at Snowflake, where it powers diverse customer workloads across analytics, search, and content understanding."
## Classification and reference
- CCS Concepts: Information systems → Query optimization; Query operators; Structured Query Language; Computing methodologies → Natural language processing.
- Keywords: Semantic SQL, Query Optimization, Large Language Models, Model Cascades, Unstructured Data, Semantic Join.
- ACM Reference Format: Paweł Liskowski et al. 2026. Cortex AISQL: A Production SQL Engine for Unstructured Data. In Companion of the International Conference on Management of Data (SIGMOD Companion '26), May 31–June 5, 2026, Bengaluru, India. ACM, New York, NY, USA, 13 pages.
- License: Creative Commons Attribution 4.0 International License.

**Covers:** paper overview, abstract claims, and production engine framing
