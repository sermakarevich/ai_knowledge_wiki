# Cortex AISQL: A Production SQL Engine for Unstructured Data
Source: https://arxiv.org/abs/2511.07663
Kind: pdf
Fetched: 2026-10-01T13:43:54.875827+00:00
Tool: pdftotext
Research-Target: ~/ai/knowledge/research_topics/snowflake/research/snowflake-interview
Topic: snowflake

                                         Cortex AISQL: A Production SQL Engine for Unstructured Data
                                                        Paweł Liskowski                                             Benjamin Han                                Paritosh Aggarwal
                                               pawel.liskowski@snowflake.com                               benjamin.han@snowflake.com                    paritosh.aggarwal@snowflake.com
                                                        Snowflake Inc.                                            Snowflake Inc.                                   Snowflake Inc.
                                                        Poznań, Poland                                         Menlo Park, CA, USA                              Menlo Park, CA, USA

                                                            Bowei Chen                                                Boxin Jiang                                    Nitish Jindal
                                                  bowei.chen@snowflake.com                                  boxin.jiang@snowflake.com                       nitish.jindal@snowflake.com
                                                        Snowflake Inc.                                             Snowflake Inc.                                    Snowflake Inc.
                                                     Menlo Park, CA, USA                                       Menlo Park, CA, USA                               Redmond, WA, USA




arXiv:2511.07663v3 [cs.DB] 7 Apr 2026
                                                               Zihan Li                                                 Aaron Lin                                   Kyle Schmaus
                                                     zihan.li@snowflake.com                                   aaron.lin@snowflake.com                      kyle.schmaus@snowflake.com
                                                          Snowflake Inc.                                           Snowflake Inc.                                  Snowflake Inc.
                                                       Menlo Park, CA, USA                                      Menlo Park, CA, USA                            Menlo Park, CA, USA

                                                             Jay Tayade                                            Weicheng Zhao                                   Anupam Datta
                                                   jay.tayade@snowflake.com                              weicheng.zhao@snowflake.com                       anupam.datta@snowflake.com
                                                          Snowflake Inc.                                        Snowflake Inc.                                   Snowflake Inc.
                                                         Seattle, WA, USA                                    Menlo Park, CA, USA                               Menlo Park, CA, USA

                                                                                     Nathan Wiegand                                   Dimitris Tsirogiannis
                                                                            nathan.wiegand@snowflake.com                        dimitris.tsirogiannis@snowflake.com
                                                                                    Snowflake Inc.                                           Snowflake Inc.
                                                                                   Austin, TX, USA                                      Menlo Park, CA, USA
                                        Abstract                                                                                 a powerful oracle model, with 2–6× speedups at 90–95% of ora-
                                        Integrating AI’s semantic capabilities directly into SQL is a key goal,                  cle model quality. Third, semantic join query rewriting lowers the
                                        as it would enable users to write declarative queries that blend rela-                   quadratic time complexity of join operations to linear through re-
                                        tional operations with semantic reasoning over both structured and                       formulation as multi-label classification tasks, for 15–70× speedups,
                                        unstructured data. However, achieving production-scale efficiency                        often with improved prediction quality. AISQL is deployed in pro-
                                        for semantic operations presents significant hurdles. Semantic op-                       duction at Snowflake, where it powers diverse customer workloads
                                        erations inherently cost more than traditional SQL operations and                        across analytics, search, and content understanding.
                                        possess different latency and throughput characteristics, making
                                        their application at large scales prohibitively expensive. Current
                                        query execution engines are not designed to optimize semantic                            CCS Concepts
                                        operations, often leading to suboptimal query plans. The challenge                       • Information systems → Query optimization; Query opera-
                                        is compounded because the cost and selectivity of semantic op-                           tors; Structured Query Language; • Computing methodologies
                                        erations are typically unknown at compilation time. Snowflake’s                          → Natural language processing.
                                        Cortex AISQL is a query execution engine that addresses these
                                        challenges through three novel techniques informed by production
                                        deployment data from Snowflake customers. First, AI-aware query                          Keywords
                                        optimization treats AI inference cost as a first-class optimization
                                                                                                                                 Semantic SQL, Query Optimization, Large Language Models, Model
                                        objective, reasoning about large language model (LLM) cost directly
                                                                                                                                 Cascades, Unstructured Data, Semantic Join
                                        during query planning to achieve 2–8× speedups. Second, adap-
                                        tive model cascades reduce inference costs by routing most rows
                                        through a fast proxy model while escalating uncertain cases to
                                                                                                                                 ACM Reference Format:
                                                                                                                                 Paweł Liskowski, Benjamin Han, Paritosh Aggarwal, Bowei Chen, Boxin
                                                                                                                                 Jiang, Nitish Jindal, Zihan Li, Aaron Lin, Kyle Schmaus, Jay Tayade, We-
                                                                                                                                 icheng Zhao, Anupam Datta, Nathan Wiegand, and Dimitris Tsirogiannis.
                                        This work is licensed under a Creative Commons Attribution 4.0 International License.
                                                                                                                                 2026. Cortex AISQL: A Production SQL Engine for Unstructured Data. In
                                        SIGMOD Companion ’26, Bengaluru, India.
                                        © 2026 Copyright held by the owner/author(s).
                                                                                                                                 Companion of the International Conference on Management of Data (SIGMOD
                                        ACM ISBN 979-8-4007-2450-3/2026/05                                                       Companion ’26), May 31–June 5, 2026, Bengaluru, India. ACM, New York,
                                        https://doi.org/10.1145/3788853.3803093                                                  NY, USA, 13 pages. https://doi.org/10.1145/3788853.3803093
SIGMOD Companion ’26, May 31–June 5, 2026, Bengaluru, India.                                                                Paweł Liskowski et al.


1    Introduction                                                       AI-based filter, or how expensive that evaluation will be, is nearly
The growth of large language models (LLMs) [3, 28, 33, 35] has          impossible at compile time. Yet, these placement and cost estimates
transformed how organizations interact with data. Modern enter-         can alter overall query performance dramatically.
prises now store vast volumes of unstructured content such as              The AISQL query execution engine addresses these challenges
documents, images, audio, and text alongside traditional structured     through novel optimization techniques and runtime adaptations
data in relational tables. While contemporary data warehouses           shaped by production deployment data from Snowflake customers.
excel at processing structured data with SQL, they lack native sup-     LLM inference costs far exceed traditional query processing ex-
port for semantic reasoning over unstructured information. As a         penses, with AI operations accounting for the dominant share of
result, users who need to filter documents by topic relevance, join     execution budgets. Multi-table queries are also prevalent, represent-
tables based on semantic similarity, or summarize customer feed-        ing nearly 40% of all AISQL workloads and consuming over half
back must export data to external systems, write custom scripts, or     of aggregate computation time (see Section 4). These observations
build complex pipelines that orchestrate LLM APIs outside the data-     guide our optimization strategies applied at both the query and
base. The friction is significant: data must be moved across systems,   individual operator level:
increasing latency and cost; manual orchestration becomes error-           (1) AI-aware query optimization. The AISQL optimizer treats
prone; and the database loses the ability to optimize the workload             AI inference cost as a first-class optimization objective. Rather
end-to-end.                                                                    than optimizing solely for traditional metrics like join car-
    We present Snowflake’s Cortex AISQL, a SQL engine that en-                 dinality, the optimizer considers the monetary and compu-
ables users to talk to their data, both structured and unstructured,           tational cost of LLM invocations when determining opera-
through native AI operators integrated directly into SQL. AISQL                tor placement and predicate evaluation order. For instance,
extends SQL with primitive operators that bring LLM capabilities to            the optimizer may pull expensive multi-modal AI_FILTER
the relational model: AI_COMPLETE for text generation, AI_FILTER               predicates above joins or reorder multiple AI predicates
for semantic filtering, AI_JOIN for semantic joins, AI_CLASSIFY for            based on their relative cost, even when traditional selectivity-
categorization, and AI_AGG and AI_SUMMARIZE_AGG for semantic                   based heuristics would suggest otherwise. Across synthetic
aggregations and text summarizations, respectively. These opera-               datasets and queries modeled after actual Snowflake cus-
tors naturally compose with traditional SQL constructs, allowing               tomer workloads, we have measured 2×–8× faster execution
users to write declarative queries that blend relational operations            plans. During execution, runtime statistics about predicate
with semantic reasoning. For example, a product manager analyz-                cost and selectivity enable dynamic reordering to adapt to
ing customer feedback can filter support transcripts for conversa-             actual data distributions.
tions where customers expressed frustration (AI_FILTER), seman-            (2) Adaptive model cascades. To reduce inference costs and
tically join them with a product catalog to identify which specific            maintain query prediction accuracy, AISQL implements model
products were discussed (AI_JOIN), classify the severity of each               cascades for AI_FILTER operations. A fast and inexpensive
issue (AI_CLASSIFY), and generate executive summaries grouped                  proxy model processes most rows, while a powerful oracle
by product category (AI_SUMMARIZE_AGG), all within a single SQL                model handles only uncertain cases. The system learns con-
query that combines structured sales data with unstructured con-               fidence thresholds online through importance sampling and
versational text.                                                              adaptive threshold estimation, partitioning rows into accept,
    AISQL builds on an emerging body of work in semantic query                 reject, and uncertainty regions [21]. Our algorithm is tailored
processing. Systems such as LOTUS [29] introduced semantic oper-               for a distributed execution environment and achieves 2–6×
ators for processing pandas-like dataframes, Palimpzest [22] pro-              speedups across various benchmarks while maintaining 90–
vided a declarative framework for LLM-powered data transforma-                 95% of oracle model quality. On the NQ dataset, the cascade
tions, while ThalamusDB [13] explored multimodal query process-                achieves 5.85× speedup and preserves a near-identical F1
ing with natural language predicates. Commercial systems have                  score; see Section 6.2 for details.
also adopted this direction: Google BigQuery [8] provides AI func-         (3) Query rewriting for semantic joins. Naive semantic joins
tions such as AI.CLASSIFY for semantic operations, while Azure                 using AI_FILTER typically require a quadratic number of
SQL exposes row-level LLM invocations within SQL queries [27].                 inference calls, making them impractical for large datasets.
However, making semantic operators efficient at production scale               The AISQL engine rewrites certain join patterns into multi-
in a distributed database remains a fundamental challenge. Such                label classification problems using AI_CLASSIFY and reduces
operators are orders of magnitude more expensive than traditional              complexity from quadratic to linear. Our implementation not
SQL operations. For example, a single AI_FILTER predicate applied              only achieves 15–70× speedups across a number of datasets
to a million-row table could invoke an LLM once per row, lead-                 but often improves prediction quality because the multi-label
ing to prohibitive execution costs and latency. Traditional query              formulation enables better comparative reasoning. On the
optimization heuristics, such as minimizing join costs or pushing              CNN dataset, the rewrite achieves 69.52× speedup, reducing
filters below joins, can produce extremely inefficient plans when              execution time from 4.4 hours to 3.8 minutes; see Section 6.3
AI operators are involved. Semantic operators also behave as black             for details.
boxes to the query optimizer. Unlike conventional predicates, their
cost and selectivity cannot be inferred from historical statistics         AISQL is deployed in production at Snowflake, fully integrated
or column distributions. Estimating how many rows will pass an          into the SQL engine, where it powers diverse customer workloads
                                                                        across analytics, search, and content understanding.
Cortex AISQL: A Production SQL Engine for Unstructured Data                             SIGMOD Companion ’26, May 31–June 5, 2026, Bengaluru, India.


                                                                        its Inference Engines or forward it to a partner endpoint. Requests
                                                                        for GPT models, for example, are routed to OpenAI’s endpoints.

                                                                        3     AISQL Operators
                                                                        The core operators that power semantic data processing in Cortex
                                                                        AISQL extend SQL with natural-language semantics, allowing users
                                                                        to express complex analytical tasks directly within queries. For each
                                                                        operator, we specify its signature, behavior, and typical usage, and
                                                                        show how the operators compose with standard SQL while exposing
                                                                        data-parallel execution to support rich analytical workflows. Table 1
                                                                        shows the definitions of the key semantic operators implemented
                                                                        in AISQL.
Figure 1: Snowflake architecture with the Cortex Platform
for AI inference. The Cortex Platform adds Inference En-                3.1    Map
gines, Scheduler, and API Service components to support                 AISQL supports simple map or projection operations using the
both interactive and batch AISQL workloads.                             AI_COMPLETE𝜚 operator. Users can use AI_COMPLETE𝜚 to transform
                                                                        text expressions using a low-level interface to an LLM and receive
                                                                        a text response for each row provided based on the task instruction
2    Architecture                                                       𝜚 . A PROMPT object provides a convenience interface for including
                                                                        image or other multimodal data in the operator call.
Snowflake’s architecture has evolved to support AI workloads.
                                                                            For example, users may query the system as follows:
Separation of compute and storage is a key design decision in
Snowflake’s architecture that lets users scale query-processing re-     SELECT AI_COMPLETE(PROMPT('Evaluate the customer
sources (i.e., virtual warehouses) independently of the amount of            satisfaction from the product review: {0}', review))
data stored in Snowflake tables. The Cloud Services layer handles       FROM product_reviews;
authentication, query compilation, and coordination of SQL execu-           Example result:
tion. The commoditization of AI, driven by the rapid growth and
adoption of LLMs, has introduced new workloads and reshaped ex-
                                                                               AI_COMPLETE
isting data-management tasks. AI agents today need to operate on
                                                                               This review indicates moderate dissatisfaction.
data traditionally stored and managed in a warehouse. At the same
                                                                               This review expresses positive sentiment.
time, users want to run analytical workloads and extract insights
from unstructured data (e.g., documents, images, audio, and video).
Section 4 analyzes AI workloads at Snowflake.                           3.2    Filter
    To support these workloads, we introduced the Cortex Platform       AI_FILTER𝜑 is a boolean operator for use in a SQL WHERE clause.
into the Snowflake architecture (Figure 1). The Cortex Platform is a    For example, users can filter the rows of a table using a natural
multi-tenant service that executes both interactive (e.g., via REST)    language predicate 𝜑 as follows:
and batch AI workloads (e.g., via SQL). Its primary components are
(a) Inference Engines, (b) the Scheduler, and (c) the API Service.      SELECT transcript_id, sales_agent_id
    Each Inference Engine is a specialized service that hosts open-       FROM sales_transcripts
weight models (e.g., Llama, Mistral) on Snowflake-managed GPU            WHERE AI_FILTER(PROMPT('In this sales transcript,
                                                                                 does the customer become irritated? {0}',
infrastructure to generate predictions or insights from data. An
                                                                               transcript));
engine manages both the underlying hardware and the inference
stack (e.g., vLLM), distinct from the partner endpoints described
below. The Cortex Platform automatically scales engines up or           3.3    Join
down to match fluctuations in inference demand.                         Using the PROMPT object, the AI_FILTER𝜑 can be extended to multi-
    The Scheduler is the component responsible for orchestrating        ple table and column arguments for use in a SQL JOIN. For example,
requests and assigning them to the most appropriate Inference           users can join multiple tables using natural language as follows:
Engine. For instance, an inference request for a specific LLM (e.g.,
Llama 3.1 70B) is routed to an engine that already hosts that model     SELECT p.id, COUNT(*)
and is ready to serve it.                                                 FROM transcripts AS t
                                                                          JOIN products AS p
    The API Service acts as the front-end for the Cortex Platform. It
                                                                            ON AI_FILTER(PROMPT('In this sales transcript, does the
receives inference requests from either the Cloud Services layer or
                                                                                 customer complain about {0}? {1}', p.name,
the Query Processing layer, applies API-specific business logic, and        t.transcript));
forwards the request to the Scheduler.
    The Cortex Platform supports a broad set of models from partners       A naive implementation applies O (𝑀𝑁 ) AI_FILTER invocations
including OpenAI, Anthropic, and Meta. For each inference request,      joining tables with 𝑀 and 𝑁 rows respectively, though optimization
the Cortex Platform determines whether to execute it using one of       techniques help reduce this growth rate in practice (see Section 5.3).
SIGMOD Companion ’26, May 31–June 5, 2026, Bengaluru, India.                                                                                               Paweł Liskowski et al.


                      Table 1: AISQL function signatures with text columns 𝑋, 𝑌 , predicate 𝜑, and instruction 𝜚 .

Operator               Function Signature                                                       Description                                                       Multimodal
AI_COMPLETE𝜚           (𝑥 1, . . . , 𝑥𝑛 ) ↦→ (𝜚 (𝑥 1 ), . . . , 𝜚 (𝑥𝑛 )),      𝜚 : 𝑥𝑖 → 𝑦𝑖      Project each row to text based on task instruction 𝜚 (𝑥)                ✓
AI_FILTER𝜑             (𝑥 1, . . . , 𝑥𝑛 ) ↦→ (𝜑 (𝑥 1 ), . . . , 𝜑 (𝑥𝑛 )),      𝜑 : 𝑥 → {0, 1}   Project each row to boolean based on predicate 𝜑 (𝑥)                    ✓
AI_JOIN𝜑               (𝑥 1, . . . , 𝑥𝑚 ), (𝑦1, . . . , 𝑦𝑛 ) ↦→ {(𝑖, 𝑗) | 𝜑 (𝑥𝑖 , 𝑦 𝑗 )}        Select indices from (𝑋, 𝑌 ) that satisfy 𝜑 (𝑥𝑖 , 𝑦 𝑗 )                  ✓
AI_CLASSIFY𝜚           (𝑥 1, . . . , 𝑥𝑛 ), [𝑐 1, . . . , 𝑐𝑘 ] ↦→ (𝜚 (𝑥 1 ), . . . , 𝜚 (𝑥𝑛 )),   Project each row to discrete category 𝑐 𝑗 from candidate set
                       𝜚 : 𝑥𝑖 → 𝑐 𝑗 , 𝑐 𝑗 ∈ {𝑐 1, . . . , 𝑐𝑘 }                                  {𝑐 1, . . . , 𝑐𝑘 } per instruction 𝜚 (𝑥)
AI_AGG𝜚                (𝑥 1, . . . , 𝑥𝑛 ) ↦→ 𝑦,      𝜚 : 𝑋𝑖:𝑗 → 𝑦𝑘                              Reduce a column to text aggregate based on the instruction
                                                                                                𝜚 (𝑋 )
AI_SUMMARIZE_AGG       (𝑥 1, . . . , 𝑥𝑛 ) ↦→ 𝑦                                                  Reduce a column to a text summary



3.4    Classify                                                                                    Algorithm 1 AI_SUMMARIZE_AGG
The AI_CLASSIFY𝜚 operator projects each row into a discrete cate-                                  Require: Column of text values 𝑡𝑒𝑥𝑡𝑠
gory selected from a finite candidate set based on a natural language                              Ensure: Aggregated text string
instruction 𝜚 . In contrast to AI_COMPLETE𝜚 , which freely generates                                1: 𝑅 ← ∅                                            ⊲ Buffer for text rows
                                                                                                    2: 𝑆 ← ∅
text, AI_CLASSIFY𝜚 constrains the output to one of the predefined                                                                             ⊲ Buffer for intermediate states
                                                                                                    3: for 𝑡 in 𝑡𝑒𝑥𝑡𝑠 do
categories {𝑐 1, . . . , 𝑐𝑘 }, effectively performing a supervised classifi-
                                                                                                    4:     if (𝑅 ∪ {𝑡 } ).𝑠𝑖𝑧𝑒 ( ) > BATCH_SIZE then
cation in natural language.                                                                         5:         𝑆 ← 𝑆 ∪ LLM.Extract(𝑅)
   Similarly to AI_COMPLETE𝜚 , each classification is computed in-                                  6:         𝑅←∅
dependently, supporting distributed execution. The output column                                    7:     end if
may also be used as an ordinary categorical attribute in down-                                      8:     𝑅 ← 𝑅 ∪ {𝑡 }
stream SQL operations such as GROUP BY, FILTER, or AGG clauses.                                     9:     while 𝑆.𝑠𝑖𝑧𝑒 ( ) > BATCH_SIZE do
For example, users may compute aggregate metrics per sentiment                                     10:         𝑆 ← LLM.Combine(𝑆 )
category as follows:                                                                               11:     end while
                                                                                                   12: end for
SELECT AI_CLASSIFY(review,['positive','neutral','negative'],                                       13: if 𝑅.𝑠𝑖𝑧𝑒 ( ) > 0 then
          'Classify the sentiment of this product review.')                                        14:     𝑆 ← 𝑆 ∪ LLM.Extract(𝑅)
               AS sentiment,                                                                       15: end if
       COUNT(*) AS review_count                                                                    16: while 𝑙𝑒𝑛 (𝑆 ) > 1 do
  FROM product_reviews                                                                             17:     𝑆 ← LLM.Combine(𝑆 )
 GROUP BY sentiment;                                                                               18: end while
                                                                                                   19: return LLM.Summarize(𝑆 [0] )
    The operator generalizes beyond sentiment analysis to any clas-
sification problem expressible in natural language (intent detection,
topic tagging, severity rating, or customer status identification)
while maintaining compatibility with SQL’s composable semantics.                                       (2) Recursively combine intermediate states, discarding extra-
                                                                                                           neous information while synthesizing similar data
3.5    Reduce                                                                                          (3) Summarize the combined state in a style and tone appro-
AISQL supports two aggregate functions, AI_SUMMARIZE_AGG and                                               priate for the user’s context
AI_AGG𝜚 that reduce a column of text values to a single aggregate                                     The pseudo-code in Algorithm 1 shows how the aggregate func-
result. For example, users can summarize the values of a string                                    tion iterates over rows, accumulating text rows in a row buffer
column as follows:                                                                                 𝑅. Once the row buffer has exceed the BATCH_SIZE token limit,
SELECT product_id,                                                                                 LLM.Extract(𝑅) generates intermediate states containing the most
       AI_SUMMARIZE_AGG(review)                                                                    important information for summarization, which are all inserted
  FROM ad_feedback                                                                                 into an intermediate state buffer 𝑆.
 GROUP BY product_id;                                                                                 Once the state buffer has exceeded BATCH_SIZE, LLM.Combine(𝑆)
                                                                                                   synthesizes as many intermediate states as possible (based on the
   Unlike row-level operators, aggregation presents a unique chal-
                                                                                                   context window limit) into combined intermediate states. This pro-
lenge: tables and columns often contain more text than can fit in
                                                                                                   cess repeats until 𝑆 is sufficiently small.
a single model’s context window. To address this, we employ a
                                                                                                      Finally, after all rows are processed, LLM.Extract and LLM.Combine
hierarchical aggregation strategy that processes data in batches
                                                                                                   are executed until 𝑅.𝑒𝑚𝑝𝑡𝑦 () and 𝑙𝑒𝑛(𝑆) == 1. The final user-facing
and recursively combines intermediate results.
                                                                                                   summary is generated by an LLM invocation to LLM.Summarize(𝑆 [0]).
   Our approach relies on three distinct phases:
   (1) Extract key information from a subset of the text rows into                                 3.5.1 Task Specific Aggregation. Algorithmically, AI_AGG𝜚 is nearly
       intermediate states                                                                         identical to AI_SUMMARIZE_AGG, except that each LLM request to
Cortex AISQL: A Production SQL Engine for Unstructured Data                              SIGMOD Companion ’26, May 31–June 5, 2026, Bengaluru, India.




                                                       SELECT (85.0%)
                                                                                                                             1 table (40.6%)
                                                       INSERT (7.7%)
                                                                                                                             2-10 tables (56.1%)
                                                       UPDATE (4.2%)
                                                                                                                             11-20 tables (2.6%)
                                                       MERGE (1.8%)
                                                                                                                             >21 tables (0.7%)
                                                       OTHER (1.2%)




Figure 2: Percentage composition of AISQL workloads by                   Figure 3: AISQL query execution time distribution by number
statement type. SELECT queries constitute the majority of                of tables. Multi-table queries exhibit higher execution times
production workloads.                                                    than single-table queries.


LLM.Extract, LLM.Combine, and LLM.Summarize supports an ad-
                                                                         maximum value from AI. We analyze AISQL workloads executed
ditional argument for a user-provided natural language task in-
                                                                         over a three-month period (July–September 2025) across multi-
struction 𝜚 .
                                                                         ple Snowflake deployments and cloud providers. The observations
   The user can provide a more specific task instruction for the
                                                                         below are intended to inform practitioners and motivate further
aggregation as follows:
                                                                         research. Our main observations from the workload analysis are as
SELECT product_id,                                                       follows:
       AI_AGG(review, 'Identify the three most common
                                                                             (1) AI operators dominate AISQL query cost. The observa-
            complaints and provide recommendations to
            improve customer satisfaction.')                                     tion follows from the analysis of AISQL query composition
  FROM user_reviews                                                              by statement type (see Figure 2) and the cost distribution be-
 GROUP BY product_id;                                                            tween LLM GPU credits and SQL Warehouse credits for each
                                                                                 statement type (see Figure 4). Thus, in the next section, we
                                                                                 present optimization techniques that reduce the cost of run-
3.6     Supporting Multimodal Input                                              ning AISQL queries with (a) AI-Aware Query Optimization
To support multimodal input such as images, audio, or documents,                 that takes into account the high cost of executing AI opera-
AISQL added a new data type, termed FILE. A FILE value stores a                  tors to create an effective query plan (see Section 5.1); and
URI as well as various metadata (e.g. size, mime type, creation date,            (b) Adaptive Model Cascades that uses a lightweight proxy
etc) of a file that lives in cloud storage and is managed by the user.           LLM to process most rows while using a larger oracle LLM
   Several utility functions are provided that allow users to manage             to handle difficult cases where the proxy model is uncertain
and process FILEs. For instance, processing only the image files                 (see Section 5.2).
that are stored in a Snowflake table can be performed as follows             (2) Semantic joins are prevalent in customer workloads.
using the boolean FL_IS_IMAGE function that checks if a file is of a             Nearly 40% of AISQL queries involve multiple tables (see
known image file type:                                                           Figure 5), and these multi-table queries account for over 58%
SELECT AI_COMPLETE('claude-3-5-sonnet',                                          of total execution time (see Figure 3). Thus, we propose a
           'Identify the kitchen appliance brands from the                       new method for optimizing semantic joins that reduces the
                image',                                                          cost and latency of the operation (see Section 5.3).
           marketing_content.file_ref)
  FROM marketing_content
 WHERE FL_IS_IMAGE(marketing_content.file_ref);
                                                                         5    AISQL Query Execution Engine
                                                                         Snowflake’s core database engine required several modifications
                                                                         to support AISQL queries, i.e. SQL queries that use one or more AI
4     Customer Workloads                                                 operators. Section 5.1 presents query plan optimizations tailored to
As discussed earlier, executing semantic operations inside a data-       AISQL workloads. Section 5.2 discusses the use of model cascade
base engine introduces several system-design challenges. At the          techniques to improve the efficiency of the AI_FILTER operator.
same time, customers are adapting to the AI-centric data manage-         Section 5.3 details an optimization that rewrites semantic joins
ment era and exploring new workloads and usage patterns to extract       into a multi-label classification problem using AI_CLASSIFY, and
SIGMOD Companion ’26, May 31–June 5, 2026, Bengaluru, India.                                                                     Paweł Liskowski et al.



                                   Warehouse Credits    AI Credits                       70
                   100                                                                         61%
                                                                                         60




Credit Usage (%)
                    75                                                                   50


                                                                           Queries (%)
                                                                                         40          38%
                    50                                                                   30
                    25                                                                   20
                                                                                         10
                                                                                                           1% <1% <1% <1% <1% <1%
                     0                                                                    0
                         RT         UP    PY                                                    1    2-10 11-20 21-30 31-40 41-50 51-100 >100
                                                                                                                  Tables
                              CO       DA TE
                    INSE            SE LE CT
                              DY D     CT AS
                                NA EL
                                  M ET
                                 REIC T E
                                   FR AB
                                      ES LE
                                        H
                                     ME RG E                             Figure 5: Distribution of tables used in AISQL queries. Most
                                            Statement                    AISQL queries (61%) involve a single table, while multi-table
                                                                         queries account for nearly 40% of workloads.
Figure 4: Cost breakdown of AISQL queries. Percentage of
total credit usage by statement type, showing the relative               stored in cloud storage (e.g., AWS S3). A simplified schema and
contributions of model inference (AI credits) and relational             some sample data are shown in Figure 6.
processing (Warehouse credits).



Section 5.4 covers enhancements applied to aggregation operators
such as AI_AGG and AI_SUMMARIZE_AGG. Predicate reordering and
cost-based placement adapt well-known optimization techniques
for expensive predicates [4, 9, 11] to the AISQL setting. The remain-
ing two techniques are novel contributions: adaptive model cas-
cades introduce a streaming threshold-learning algorithm with for-
mal precision-recall guarantees [21], and the join-to-classification
rewrite exploits the structure of semantic join predicates to reduce
quadratic-cost joins to linear classification.                                           Figure 6: Schema of research papers application.


5.1                 Optimizing AI Operators                                 Now let us consider a user who is interested in identifying the
                                                                         research papers that: a) were published in a specific time period,
One of the key challenges in optimizing AISQL queries is that AI
                                                                         b) discuss "energy efficiency in database systems", and c) include a
operators are treated as black boxes by the optimizer. For example,
                                                                         figure with results using the TPC-H benchmark. Finally, the user is
without historical data from previous invocations on the same data,
                                                                         interested in compiling a summary of the corresponding abstracts.
it is not possible to estimate the selectivity and hardware cost of an
                                                                         This query requires inspecting both the textual and image contents
AI_FILTER predicate. At the same time, the per-row monetary and
                                                                         of research papers. Today, the user can write the following AISQL
runtime costs of AI operators are orders of magnitude higher than
                                                                         query in Snowflake:
those of conventional SQL operators and functions. Consequently,
the suboptimal placement of an AI operator in the execution plan            SELECT AI_SUMMARIZE_AGG(p.abstract)
                                                                            FROM papers p JOIN paper_images i ON p.id = i.id
can have a dramatic impact on both cost and execution time. The
                                                                            WHERE p.date between 2010 and 2015 AND
problem is not new in database systems. Optimizing user-defined                 AI_FILTER(PROMPT('Abstract {0} discusses energy
functions (UDFs) in database engines shares many similarities with                   efficiency in database systems', p.abstract))
the problem of optimizing AI operators, and many of the techniques              AND AI_FILTER(PROMPT('Image {0} shows energy consumption
published 20 years ago remain relevant [4, 9, 11].                                    of different systems using the TPC-H workload',
    To illustrate the challenges of optimizing AISQL queries, let us            i.image_file));
consider the following scenario: a web application like arxiv.org
                                                                            Listing 1: Example AISQL query with two AI functions,
manages research papers and allows users to search for papers using
                                                                            AI_FILTER and AI_SUMMARIZE_AGG.
semantic operations. For simplicity, we assume that the content
of each research paper is stored in two relational tables papers            The AISQL query in this example has three predicates with dif-
and paper_images. The former stores the basic information for            ferent cost and performance characteristics. The first is a predicate
each paper, such as "title" and "authors", whereas the latter stores     on a "date" column, which is relatively "cheap" to evaluate and for
information about extracted images and graphs for each paper. Both       which most database engines can reasonably estimate its selectivity.
tables have a column of type FILE that links each row with a file        The second predicate is an AI_FILTER on a VARCHAR column,
Cortex AISQL: A Production SQL Engine for Unstructured Data                               SIGMOD Companion ’26, May 31–June 5, 2026, Bengaluru, India.


which is more expensive as it invokes an LLM for each row and its          more selective and change the evaluation order so that the more
selectivity is unknown at compile time. The execution cost can be          selective AI_FILTER predicate is applied first.
estimated based on the average number of tokens in the column                 As we discussed in Section 4, AISQL queries spend a significant
values. The third predicate is also an AI_FILTER, but it is applied        fraction of execution time in AI operators. Consequently, optimiz-
to images and invokes a multimodal model. Multimodal models are            ing AISQL queries requires us to rethink the optimization criteria
generally larger and more expensive than models operating only             used in the compiler. We initially considered how AI_FILTER pred-
on text input.                                                             icates are placed in the execution plan with respect to joins and
   Suppose the cost of each predicate is ignored. In that case, the        aggregations, as this problem showed up in numerous customer
optimizer may generate Plan A, shown in Figure 7, in which all             workloads. Although the selectivity of an AI_FILTER is unknown at
predicates are "pushed" below the join, with the underlying assump-        compile time, we identified that simply optimizing the total number
tion that join is an expensive operator and hence the number of            of AI inference calls produces good results in many cases. However,
rows sent to this operator should be minimized. The most selective         as AISQL queries become more complex and compiler estimations
predicate (AI_FILTER in this example) is applied first on the rows         less reliable, such optimizations become less effective in practice.
scanned from the "papers" table. Plan A results in 110,000 LLM calls;      To that end, we are considering dynamic optimization techniques,
the numbers in the parentheses indicate the output cardinality of          caching runtime statistics, and methods to generalize AI function
each operator.                                                             placement in complex execution plans.
   Figure 7 shows a better execution plan (Plan B) that takes into
account the cost of AI predicates and tries to minimize the number         5.2    Adaptive Model Cascades
of LLM calls. By "pulling" the image AI_FILTER predicate above             AI operators such as AI_FILTER must often process millions of rows
the join and by changing the order in which predicates are applied         in production workloads. Invoking an LLM on every row introduces
on the rows from the "papers" table, the compiler generates an             prohibitive costs and latency. The AISQL engine addresses this
execution plan with only 330 LLM calls, a 300× improvement in              with model cascades: a lightweight proxy model (e.g., Llama3.1-8B)
both cost and execution time.                                              processes all rows and produces a confidence score for each, while
                                                                           a powerful oracle model (e.g., Llama3.3-70B) handles only cases
                                                                           where the proxy is uncertain.
                                                                           Confidence Scores. For each row 𝑥𝑖 , the proxy model produces
                                                                           a score 𝑠𝑖 ∈ [0, 1] representing the estimated probability that the
                                                                           predicate is satisfied. The score is derived from the model’s output
                                                                           logits: for an AI_FILTER predicate, the proxy generates a binary
                                                                           (yes/no) response and 𝑠𝑖 is the softmax probability assigned to the
                                                                           positive-class token.
                                                                           Two-Threshold Routing. Two learned thresholds 𝜏low and 𝜏high
                                                                           partition rows into three regions based on their proxy scores:
                                                                              (1) Reject (𝑠𝑖 < 𝜏low ): predict negative without oracle evalua-
                                                                                  tion.
                                                                              (2) Accept (𝑠𝑖 ≥ 𝜏high ): predict positive without oracle evalua-
                                                                                  tion.
                                                                              (3) Uncertainty (𝜏low ≤ 𝑠𝑖 < 𝜏high ): route to the oracle for
Figure 7: Different execution plans. Plan A optimizes for join                    reliable classification.
cost. Plan B considers the cost of AI operators and optimizes              By classifying high- and low-confidence rows with the proxy alone,
for LLM cost.                                                              the cascade reserves oracle invocations for the uncertainty region
                                                                           and the importance sample used for threshold learning.
   The example highlights two of the optimizations that the Snowflake      Adaptive Threshold Learning. AISQL deploys the SUPG-IT algo-
execution engine applies to improve the performance of AISQL               rithm [21], which extends the SUPG statistical framework [15] to
queries (see Section 6 for an experimental evaluation), namely: a)         streaming execution with joint precision-recall guarantees. Data is
predicate reordering, b) optimizing query plans for AI inference           partitioned across parallel workers, each processing its batches inde-
cost. Predicate reordering has both a compiler and an execution            pendently without inter-worker communication. Within each batch,
component. During compilation, the predicate evaluation order is           the algorithm samples a budget fraction 𝜌 of rows from the full
determined based on the relative cost of each predicate, i.e., the         batch for oracle labeling using importance sampling with weights
                                                                                            √
most expensive predicates are evaluated last. During execution, run-       proportional to 𝑠𝑖 , combined with uniform mixing for coverage.
time statistics are collected on the cost and selectivity of predicates.   The accumulated oracle labels drive iterative threshold refinement:
These statistics are used to determine at runtime whether a differ-        𝜏low is set from a weighted ROC curve with a sampling-corrected
ent predicate evaluation order is more effective. For instance, if an      recall target, while 𝜏high is the minimum threshold whose statistical
AISQL query evaluates two AI_FILTER predicates on text columns             lower bound on precision meets the precision target. As oracle
from the same input, we can determine at runtime which one is              samples accumulate across batches, confidence bounds tighten, the
SIGMOD Companion ’26, May 31–June 5, 2026, Bengaluru, India.                                                                Paweł Liskowski et al.


uncertainty region narrows, and fewer rows require oracle evalua-         classification problem. For instance, in the previous example, rather
tion. Rows remaining in the uncertainty region are routed to the          than applying AI_FILTER for every review-category pair, we can
oracle if budget permits; otherwise, the proxy prediction serves as       use the Snowflake AI_CLASSIFY function, which can classify a text
a fallback.                                                               or image input into one or more user-specified labels. By re-framing
   In production, the cascade operates transparently: users issue         the semantic join as a classification problem, we can instead execute
standard AI_FILTER queries and the engine automatically activates         AI_CLASSIFY for every row of table Reviews using the values of
proxy-oracle routing. Users can optionally specify an oracle budget       column Categories.label as labels, thereby reducing the number of
fraction and precision or recall targets to control the cost-quality      AI inference calls from 24 (4 reviews × 6 labels) to just 4 (one for
tradeoff. After each query, the system reports the observed delega-       each review), a 6× improvement in the example above.
tion rate so users can adjust these parameters iteratively. Section 6.2      Automatically detecting such cases is not a trivial task. During
evaluates the cascade’s speed-quality tradeoff across six bench-          the compilation of AISQL queries, we introduced an AI-based or-
marks in Snowflake’s production environment. A detailed treat-            acle that examines every semantic join to determine if it can be
ment of SUPG-IT and a complementary calibration-based cascade             rewritten as a multi-label classification problem. The oracle ana-
algorithm, including formal guarantees and convergence analysis,          lyzes the user-specified natural language prompt, schema metadata
is presented in [21].                                                     (e.g., column and table names), statistics (e.g., number of distinct
                                                                          values), as well as sample values from each input source. Using all
5.3    Query Rewriting for Semantic Joins                                 that information, it determines if a semantic join should be con-
Semantic joins using AI_FILTER enable natural language-based ta-          verted into a classification task and which input dataset contains
ble joining. For example, let us consider a scenario where a user has     the labels for the classification. Subsequently, the transformation
two Snowflake tables: (1) “Reviews” contains product reviews, and         is performed as a regular rewrite operation by the compiler. The
(2) “Categories” includes names of product categories. A simplified       rewritten query is equivalent to the original user query but adds
schema of these two tables, along with some sample data, is shown         additional operations to: a) reduce the number of input labels to
in Figure 8.                                                              each AI_CLASSIFY call, and b) handle cases where the input of each
                                                                          AI_CLASSIFY call fits in the context window of the user-specified
                                                                          LLM model. Section 6.3 evaluates the rewrite on eight benchmarks.

                                                                          5.4     AI Aggregation
                                                                          Earlier, we described an incremental fold strategy for combining in-
                                                                          termediate states within a Reduce operation for both AI_AGG𝜚 and
                                                                          AI_SUMMARIZE_AGG. However, invoking three separate LLM APIs
                                                                          for LLM.Extract, LLM.Combine, and LLM.Summarize introduces
                                                                          significant overhead for small datasets that fit within the model
Figure 8: Example of two Snowflake tables with sample data.               context window. Therefore, a simple "short-circuit" alternative im-
                                                                          proves throughput by identifying these scenarios and skipping
   Consider an example where a user wants to associate every              unnecessary incremental fold steps. The optimization achieved an
product review with one or more categories. The user can write the        86.1% latency reduction in AI_SUMMARIZE_AGG on queries using
following AISQL queries that join Reviews with Categories using           small datasets.
an AI_FILTER predicate in the ON clause.
   SELECT * FROM                                                          6     Experimental Evaluation
   Reviews JOIN Categories                                                All experiments run on a production-release version of Snowflake.
   ON AI_FILTER(PROMPT('Review {0} is mapped to category {1}',            We evaluate three optimization techniques on public benchmarks:
       Reviews.review, Categories.label));
                                                                          AI-aware query optimization (Section 6.1), adaptive model cascades
   Listing 2: Example AISQL query that performs a semantic                (Section 6.2), and query rewriting for semantic joins (Section 6.3).
   join between two tables.                                               For each technique, we measure execution time and prediction
                                                                          quality against baseline approaches.
   Due to the semantic nature of the join condition, efficient join
algorithms such as hash-join or sort-merge join, which rely on            6.1     AI-aware Query Optimization
equality predicates, are not applicable. The AISQL execution en-
gine must therefore treat the semantic join as a cross join, thereby      In this section, we evaluate the performance impact of two compiler
generating all possible pairs from Reviews and Categories and evalu-      optimizations: a) predicate reordering and b) LLM cost-optimized
ating AI_FILTER for each pair. Therefore, such queries can produce        predicate placement with respect to joins. Figure 9 shows the per-
thousands of LLM calls and high inference costs, even for small           formance impact of predicate reordering for an AISQL query shown
datasets. More specifically, the above approach requires 𝑂 (|𝐿| × |𝑅|)    below. The SQL statement has two predicates in the WHERE clause,
LLM calls, where |𝐿| and |𝑅| denote the cardinalities of the left and     an IN predicate and an AI_FILTER predicate on a VARCHAR col-
right tables, respectively.                                               umn. We used a dataset with 1000 articles from the New York
   After analyzing a wide range of customer queries, we discovered        Times1 .
that, in many cases, semantic joins are equivalent to a multi-label       1 https://www.nytimes.com/
Cortex AISQL: A Production SQL Engine for Unstructured Data                                               SIGMOD Companion ’26, May 31–June 5, 2026, Bengaluru, India.



               Unoptimized Query             With AI-aware Optimization                                  Always Pull-up               With AI-aware Optimization
                                                                                                         Always Push-down
          6



                                                                            Execution Time [s]
                                                                                                 8


Speedup
          4                                                                                      6

          2                                                                                      4

                                                                                                 2
          0                                                                                             0.25 0.50 0.75 1.00 1.25 1.50 1.75 2.00
              0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1.0
                             Predicate Selectivity                                                                     Output/Input Ratio

                                                                            Figure 10: Effect of optimizing AI predicates with respect to
Figure 9: Effect of predicate reordering on the performance
                                                                            joins.
of AISQL queries that include both AI and non-AI predicates.

    SELECT year, title FROM NYT_ARTICLES
      WHERE id_group IN (<list of group ids>) AND AI_FILTER(                deciding the placement of AI_FILTER predicates (termed AI-aware
           PROMPT('The article title is about finance: {0}',                Optimization) achieves the best performance across the entire range
           title), {'model': 'llama3.1-70b'});                              of measured output/input ratios. In practice, the effectiveness of
                                                                            this technique relies on the compiler’s ability to accurately estimate
   In this experiment, we vary the selectivity of the IN predicate          join selectivity, which is not a trivial problem, especially in complex
between 0.1 and 1, with 1 indicating that all input rows satisfy the        queries with many joins. Future efforts will explore adaptive opti-
IN predicate. We then measure the speedup from reordering the               mization techniques, which involve evaluating various execution
predicate evaluation so that the AI_FILTER predicate is evaluated           plans during compilation while collecting runtime statistics, such
last. The normalized results in Figure 9 show that applying the             as the cost and selectivity of AI operators, from sample data to
AI_FILTER last yields up to a 7× speedup in our experiment. In              improve decisions regarding AI operator placement.
practice, the actual speedup will depend on several factors, such as
the relative costs of the different predicates and their selectivities.
                                                                            6.2                      Adaptive Model Cascades
   In the second experiment, we measure the impact on total execu-
tion time of the compiler optimization that decides the placement           We evaluate the performance impact of model cascades in AI_FILTER
of AI predicates (AI_FILTER) with respect to joins based on the             operations across six Boolean classification datasets. The six datasets
total LLM cost. We consider the following AISQL statement that              are public NLP benchmarks available on HuggingFace, spanning
performs a join between two input tables and has two predicates             question answering (NQ, BOOLQ), sentiment analysis (IMDB, SST2),
in the ON clause, one of which is an AI_FILTER.                             duplicate question detection (QUORA), and news veracity classi-
                                                                            fication (FARL). Dataset sizes range from approximately 3,500 to
SELECT * FROM NYT_ARTICLES_V1 AS l JOIN NYT_ARTICLES_V2 AS r                400,000 rows. As detailed in Section 5.2, the cascading approach
      ON l.id = r.id AND
                                                                            uses adaptive threshold learning to route predictions between a
AI_FILTER(PROMPT('The article title is about finance: {0}',
     l.title), {'model': 'llama3.1-70b'});
                                                                            lightweight proxy model and a powerful oracle model. We compare
                                                                            three configurations: (1) the baseline approach using only the oracle
   For this experiment, we adjust the ratio of input rows from the          model Llama3.3-70B for all predictions, (2) the cascade approach
left input (NY_ARTICLES_V1), where the AI_FILTER is applied, to             combining both models with adaptive threshold learning, and (3)
the total number of output rows generated by the join. We vary the          using only the proxy model Llama3.1-8B for all predictions.
ratio between 0.1 and 2, where 2 means that the join produces twice            We execute each query five times and report the mean. We mea-
as many rows as the cardinality of the left input. We compare the           sure both execution efficiency (query time) and prediction quality
optimization that considers the total LLM cost when deciding the            using standard classification metrics: accuracy, precision, recall,
placement of AI_FILTER against two other approaches: a) Always              and F1 score. All quality assessments use ground-truth labels from
Pull-up and, b) Always Push-down. Always Pull-up always "pulls" AI          the evaluation datasets as a reference.
predicates on top of joins, whereas Always Push-down is the default            Table 2 reports the mean performance across all datasets, includ-
behavior in Snowflake’s optimizer that always "pushes" predicates           ing execution time, speedup relative to the baseline, F1 score with
below joins.                                                                delta (Δ) relative to the baseline, and precision/recall metrics. All
   Figure 10 shows that neither Always Pull-up nor Always Push-             speedup percentages and delta F1 values are computed with respect
down is optimal across the different output/input ratios. When the          to the baseline approach.
ratio is < 1 (i.e., a selective join), Always Pull-up performs better. In   Performance gains. The cascade approach achieves substantial
contrast, Always Push-down is better when the output/input ratio is         speedup with mean execution time reduced by 65.5% (from 975.9 to
> 1 (i.e., explosive joins). Considering the total cost of LLM when         336.4 seconds), corresponding to a 2.9× speedup. The improvement
SIGMOD Companion ’26, May 31–June 5, 2026, Bengaluru, India.                                                                                Paweł Liskowski et al.




       NQ                                                                  5.85×                                                                0.840
                                                                                                                                                0.845
    IMDB                                     3.53×                                                                                                    0.929
                                                                                                                                                       0.947
     SST2                         2.50×                                                                                                           0.872
                                                                                                                                                     0.918
  BOOLQ                       2.43×                                                                                                  0.716
                                                                                                                                        0.760
     FARL                                                      1.30×                                                            0.617
                                                                                                                                  0.655
  QUORA                   1.22×                                                                                                           0.779
                                                                                                                                             0.829
                    102                              103                             0.0          0.2         0.4         0.6             0.8          1.0
                                      Execution time [s]                                                            F1 score
                                                     Adaptive Cascading OFF                     Adaptive Cascading ON

Figure 11: Performance comparison of adaptive model cascades on six benchmark datasets. The cascade uses adaptive threshold
learning to route predictions between a proxy model (Llama3.1-8B) and oracle model (Llama3.3-70B). Left: Execution time (in
seconds) with speedup factors annotated. Right: F1 scores with exact values labeled. The cascade reduces execution time by
1.2–5.9× with average F1 decreasing by 4.3%.

Table 2: Mean performance comparison of AI_FILTER with                             BOOLQ experiences the largest drop (0.760 → 0.716). IMDB, SST2,
different model configurations.                                                    and QUORA fall between these extremes. The variations suggest
                                                                                   that cascade effectiveness depends on dataset characteristics: tasks
                                                     F1                            where the proxy model’s uncertainty correlates well with prediction
  Method          Time [s]    Speedup                          Prec. / Rec.
                                             Score         ∆                       difficulty benefit most from the adaptive routing strategy.
                                                                                   Discussion. The cascade offers an attractive balance between the
  llama3.3-70B        975.9             —    0.812         —   0.813 / 0.829
                                                                                   baseline and proxy-only approaches. For applications where near-
  llama3.1-8B         296.2           3.3x   0.659    -18.8%   0.704 / 0.686
  Cascade             336.4           2.9x   0.777     -4.3%   0.784 / 0.794       optimal quality is essential, the baseline achieves the highest F1
                                                                                   score (0.812) but at a 2.9× higher computational cost. For latency-
                                                                                   critical workloads where moderate quality is acceptable, the cascade
stems from routing the majority of predictions through the light-                  delivers 65.5% speedup while retaining 95.7% of baseline F1 perfor-
weight proxy model, reserving the oracle model only for uncertain                  mance. The proxy-only configuration is suitable only when speed
cases. For comparison, the proxy model alone runs in 296.2 seconds                 is paramount and substantial quality degradation is tolerable.
(3.3× speedup), as expected from its smaller model size, though at
a significant quality cost.                                                        6.3     Query Rewriting for Semantic Joins
   Figure 11 shows per-dataset results, revealing that speedup varies              We evaluate AI_CLASSIFY rewrite optimization using eight seman-
considerably across workloads. The NQ dataset achieves the high-                   tic join benchmarks, all publicly available on HuggingFace, that
est speedup at 5.85×, while QUORA and FARL show moderate                           cover entity matching (ABTBUY, NASDAQ), document categoriza-
improvements (1.22× and 1.30× respectively). These variations re-                  tion (ARXIV, EURLEX, NYT, CNN), news classification (AG NEWS),
flect differences in how the threshold learning algorithm partitions               and biomedical concept linking (BIODEX). Each benchmark con-
the data. Easier workloads, where the proxy model exhibits stronger                sists of two tables with natural language content, where the join
confidence scores, yield higher routing rates to the proxy and thus                task is to identify semantically related row pairs. For example, in
greater speedups.                                                                  ABTBUY the predicate matches product descriptions from different
Quality analysis. The cascade maintains strong prediction quality                  e-commerce sites that refer to the same item, while in NYT it links
with only modest mean degradation. The F1 score decreases by 4.3%                  news articles to their topical categories. The left table (denoted as 𝐿
(from 0.812 to 0.777), with balanced precision and recall remain-                  in Table 4) and the right table (𝑅) span 50 to 500 rows, yielding up
ing at 0.784 and 0.794, respectively. The result confirms that the                 to 250,000 candidate pairs that must be considered by the naive join
threshold learning logic identifies rows where the proxy model’s                   approach using filtering. Table 3 summarizes the mean performance
confidence scores are reliable. In contrast, using the proxy model                 across all benchmarks.
exclusively degrades quality considerably, with F1 dropping by                     Performance gains. The query rewriting achieves large speedups
18.8% to 0.659, underscoring that the oracle model is essential for                across all benchmarks, ranging from 15.24× (ARXIV) to 69.52×
handling predictions in the uncertainty region.                                    (CNN), with a mean speedup of 30.7×. These improvements stem
   As shown in Figure 11, the impact on quality scores varies across               directly from reducing LLM invocations: the baseline requires
datasets. NQ maintains near-identical F1 (0.845 → 0.840), while                    𝑂 (|𝐿| × |𝑅|) calls, while the rewrite needs only 𝑂 (|𝐿|) classifications.
Cortex AISQL: A Production SQL Engine for Unstructured Data                                                   SIGMOD Companion ’26, May 31–June 5, 2026, Bengaluru, India.




      CNN                                                                           69.5×                                                                       0.887
                                                                                                                                                             0.840
       NYT                                                        41.1×                                                           0.493
                                                                                                      0.065
  AG NEWS                                     31.6×                                                                                                  0.728
                                                                                                                                             0.619
   BIODEX                                28.3×                                                                     0.269
                                                                                                               0.195
   ABTBUY                              24.0×                                                                                                                        0.968
                                                                                                                                                                    0.967
   NASDAQ                             19.1×                                                                                                             0.788
                                                                                                      0.056
   EURLEX                            16.8×                                                                              0.338
                                                                                                                     0.286
     ARXIV                                                  15.2×                                                    0.293
                                                                                                                    0.270
                         101             102                103              104                0.0           0.2         0.4          0.6            0.8          1.0
                                       Execution time [s]                                                                       F1 score
                                                                           Cross Join                 Classify Rewrite

Figure 12: Performance comparison of AI_CLASSIFY rewrite optimization on eight semantic join benchmarks. Left: Execution
time (in seconds) with speedup factors annotated. Right: F1 scores with exact values labeled. The rewrite reduces execution
time by 15.2–69.5× with mean F1 improving by 44.7%.

Table 3: Mean performance comparison between the Cross                                      labels, prioritizing accuracy over coverage. For applications where
Join with AI_FILTER and the AI_CLASSIFY rewrite across all                                  recall is critical, hybrid strategies that combine both approaches or
datasets.                                                                                   tune the classification prompt may be necessary.

                                                       F1                                   7   Related Work
 Method              Time [s]    Speedup                            Prec. / Rec.
                                               Score          ∆                             The AI4DB line of research applies ML algorithms to internal data-
 Cross Join            2330.56          —      0.412         —      0.388 / 0.761           base components such as query optimization, indexing, and config-
 Classify Rewrite        40.96       30.7x     0.596    +44.7%      0.745 / 0.540           uration tuning. Early systems like LEO [32] used feedback learning
                                                                                            to refine cost estimates for the DB2 optimizer. Later, OtterTune [34]
                                                                                            and CDBTune [38] used large-scale supervised and reinforcement
For the CNN dataset with 500 rows per table, this reduces 250,000                           learning to automatically tune database parameters, inspiring the
binary classifications to just 1,000 multi-label classifications, cut-                      vision of self-driving databases [30].
ting execution time from 4.4 hours to 3.8 minutes. The speedup                                 A rich body of work explores learned query processing compo-
magnitude correlates strongly with dataset scale; larger Cartesian                          nents. Learned Indexes [19] replaced traditional index structures
products yield proportionally greater benefits.                                             with neural networks, while ALEX [7] extended these ideas to sup-
Quality analysis. The impact of rewrite optimization on prediction                          port dynamic workloads. In query optimization, learned cardinality
quality varies by dataset characteristics. On entity matching tasks                         estimation models, such as MSCN [17], Naru [36], and DeepDB
with clear semantic signals (ABTBUY), both approaches achieve                               [12], achieved notable improvements in selectivity prediction by
near-identical F1 scores (≈0.97), demonstrating that the rewrite                            learning correlations across attributes and tables. Reinforcement
preserves quality when matches are unambiguous. The rewrite                                 learning has also been applied to plan search and join ordering,
also substantially improves quality on datasets where the baseline                          exemplified by ReJOIN [26], Neo [25], and Bao [24]. These works
suffers from poor precision. For NASDAQ, the extremely low preci-                           culminate in the SageDB [18], which proposes a learned database
sion of the baseline (0.029) results in an F1 score of 0.056, while the                     system where each component is automatically specialized for a
rewrite achieves a precision of 0.851 and an F1 score of 0.788. We at-                      given data distribution and workload.
tribute this to the multi-label classification paradigm: by presenting                         The application of ML to query optimization extends to han-
all candidate labels simultaneously, AI_CLASSIFY enables better                             dling expensive predicates in specialized domains. Systems such as
comparative reasoning than isolated binary decisions in AI_FILTER.                          BlazeIt [14] and TASTI [16] optimize queries involving expensive
The mean F1 improves by 44.7% (from 0.412 to 0.596), with precision                         ML-based predicates using model cascades, semantic indexes, and
increasing from 0.388 to 0.745.                                                             query-specific proxy models. Model cascades that combine cheap
Trade-offs. The rewrite exhibits precision-recall trade-offs that                           approximate models with expensive accurate ones [5, 15, 37] have
depend on the classification strategy. Datasets like EURLEX and                             influenced the design of AISQL’s approach to managing expensive
BIODEX show recall degradation (0.833 → 0.21 and 0.585 → 0.2,                               AI operations.
respectively) despite improved precision. Recall degradation occurs                            Earlier in-database ML frameworks such as MADLib [10] ex-
when the model conservatively selects matches from the full set of                          tended SQL with support for descriptive statistics and simple ML
SIGMOD Companion ’26, May 31–June 5, 2026, Bengaluru, India.                                                                                Paweł Liskowski et al.


  Table 4: Performance comparison between the Cross Join with AI_FILTER and the AI_CLASSIFY rewrite across all datasets.

                                                       Cross Join (AI_FILTER)                   AI_CLASSIFY Rewrite
                  Dataset          L     R                                                                                            Speed
                                               Calls    Time Precision Recall F1          Calls Time Precision Recall F1
                  NASDAQ        100    100     10000 51.46       0.029    0.96   0.056    100 2.69         0.851     0.731   0.788    19.13×
                  EURLEX         50    194     9700    39.93     0.172   0.833   0.286     50   2.37        0.86      0.21   0.338    16.84×
                  BIODEX         50    197     9850    79.6      0.118   0.585   0.195     50   2.81       0.409      0.2    0.269    28.32×
                  ABTBUY        100    100     10000 60.27       0.967   0.967   0.967    100 2.51         0.968     0.968   0.968    24.01×
                  AG NEWS       100    100     10000 63.21       0.565    0.87   0.685    100 2.57          0.91      0.61   0.731    24.59×
                  AG NEWS       200    200     40000 192.27      0.505    0.8    0.619    200 6.08         0.905      0.61   0.728    31.62×
                  ARXIV         500    500    250000 646.67       0.55    0.18    0.27    1500 42.31       0.549      0.2    0.293    15.24×
                  NYT           500    500    250000 1618.58     0.034   0.775   0.065    1500 39.39       0.609     0.414   0.493    41.09×
                  CNN           500    500    250000 15955.67    0.729    0.99    0.84    1000 229.48      0.807     0.984   0.887    69.52×


methods. Recent systems go further by integrating semantic and                   8       Conclusions
language-model capabilities directly into query processing. LO-                  We have presented Snowflake AISQL, a production SQL engine
TUS [29] introduces a set of semantic operators for Pandas-like                  that bridges the gap between structured and unstructured data pro-
dataframe processing. ThalamusDB [13] explores approximate query                 cessing by integrating LLM capabilities directly into SQL. AISQL
processing for multimodal data, supporting natural language pred-                introduces six semantic operators that compose naturally with rela-
icates over visual, audio, and textual content through zero-shot                 tional SQL primitives, enabling users to express complex analytical
models combined with relational operators. Unlike these systems,                 tasks that blend structured queries with semantic reasoning in a
AISQL operates within a production distributed SQL engine and                    single declarative statement.
co-optimizes query planning with LLM inference cost.                                The core technical challenge we address is making semantic op-
   Several systems have proposed specialized approaches to LLM-                  erators efficient at production scale. Our solution comprises three
powered SQL processing. SUQL [23] augments SQL with answer                       techniques driven by analysis of real customer workloads: AI-aware
and summary operators for knowledge-grounded conversational                      query optimization that treats LLM inference cost as a first-class
agents, with the focus on row-wise LLM operations for question                   objective; adaptive model cascades that reduce costs through in-
answering. ZenDB [20] optimizes SQL queries for extracting struc-                telligent routing between lightweight proxy and powerful oracle
tured data from semi-structured documents with predictable tem-                  models; and query rewriting for semantic joins that transforms
plates. Palimpzest [22] provides a declarative framework for LLM-                quadratic-complexity joins into linear multi-label classification
powered data processing with specialized map-like operations and                 tasks with improved prediction quality.
basic cost-based optimizations. UQE [6] studies embedding-based                     Our production deployment at Snowflake validates these design
approximations for LLM-powered filters and stratified sampling                   choices, and experimental evaluation demonstrates that AISQL
for aggregations, though it provides best-effort performance with-               delivers both efficiency and quality at production scale. AISQL rep-
out accuracy guarantees. AISQL goes beyond row-level processing                  resents a step toward unified data processing architectures where
with cross-row optimizations (cascades, join rewriting) that reduce              semantic reasoning over unstructured content is a first-class data-
inference calls by orders of magnitude.                                          base capability. Organizations can query both structured and un-
   Beyond SQL-centric approaches, several frameworks have emerged                structured data through familiar declarative interfaces while main-
for LLM-powered data processing. Aryn [1] offers a Spark-like API                taining the performance and reliability expected from modern data
with PDF extraction and human-in-the-loop processing capabili-                   warehouses.
ties. DocETL [31] proposes agent-driven pipeline optimization for                   Several directions for future work remain. Caching runtime sta-
complex document processing tasks and uses LLM agents to ex-                     tistics across queries would improve plan quality for recurring
plore task decomposition strategies. EVAPORATE [2] specializes                   AISQL workloads. Extending model cascades beyond AI_FILTER
in extracting semi-structured tables through code synthesis. These               to multi-class operators requires generalizing the binary threshold
systems demonstrate the potential of LLM-powered processing, but                 framework to handle distinct confidence distributions per class.
often lack formal cost models and provide limited performance                    Hybrid join strategies that combine classification-based rewriting
guarantees.                                                                      with filtering could improve recall on datasets where the rewrite
   Optimizing expensive predicates and user-defined functions has                alone sacrifices coverage.
been extensively studied [4, 9, 11] and directly inspired AISQL’s
query optimizations. Prior work addressed cost-based predicate                   References
reordering [11], caching of expensive function results [9], and inte-             [1] Eric Anderson, Jonathan Fritz, Austin Lee, Bohou Li, Mark Lindblad, Henry
grating user-defined predicates into cost-based optimization frame-                   Lindeman, Alex Meyer, Parth Parmar, Tanvi Ranade, Mehul A Shah, et al. 2024.
                                                                                      The design of an llm-powered unstructured analytics system. arXiv preprint
works [4]. AISQL extends these techniques to LLM-powered op-                          arXiv:2409.00847 (2024).
erators, where per-row costs are orders of magnitude higher and                   [2] Simran Arora, Brandon Yang, Sabri Eyuboglu, Avanika Narayan, Andrew Hojel,
selectivities are unknown at compile time.                                            Immanuel Trummer, and Christopher Ré. 2023. Language Models Enable Simple
                                                                                      Systems for Generating Structured Views of Heterogeneous Data Lakes. Proc.
                                                                                      VLDB Endow. 17, 2 (Oct. 2023), 92–105. doi:10.14778/3626292.3626294
Cortex AISQL: A Production SQL Engine for Unstructured Data                                                   SIGMOD Companion ’26, May 31–June 5, 2026, Bengaluru, India.


 [3] Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan,                     https://api.semanticscholar.org/CorpusID:269626470
     Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda            [21] Paweł Liskowski and Kyle Schmaus. 2026. Streaming Model Cascades for Seman-
     Askell, et al. 2020. Language models are few-shot learners. Advances in neural             tic SQL. arXiv:2604.00660 [cs.DB] https://arxiv.org/abs/2604.00660
     information processing systems 33 (2020), 1877–1901.                                  [22] Chunwei Liu, Matthew Russo, Michael Cafarella, Lei Cao, Peter Baile Chen,
 [4] Surajit Chaudhuri and Kyuseok Shim. 1999. Optimization of queries with user-               Zui Chen, Michael Franklin, Tim Kraska, Samuel Madden, Rana Shahout, and
     defined predicates. ACM Trans. Database Syst. 24, 2 (June 1999), 177–228. doi:10.          Gerardo Vitagliano. 2025. Palimpzest: Optimizing AI-Powered Analytics with
     1145/320248.320249                                                                         Declarative Query Processing. In Proceedings of the Conference on Innovative
 [5] Lingjiao Chen, Matei Zaharia, and James Zou. 2023. FrugalGPT: How to Use                   Database Research (CIDR) (2025).
     Large Language Models While Reducing Cost and Improving Performance.                  [23] Shicheng Liu, Jialiang Xu, Wesley Tjangnaka, Sina Semnani, Chen Yu, and Monica
     arXiv:2305.05176 [cs.LG] https://arxiv.org/abs/2305.05176                                  Lam. 2024. SUQL: Conversational Search over Structured and Unstructured Data
 [6] Hanjun Dai, Bethany Yixin Wang, Xingchen Wan, Bo Dai, Sherry Yang, Azade                   with Large Language Models. In Findings of the Association for Computational
     Nova, Pengcheng Yin, Phitchaya Mangpo Phothilimthana, Charles Sutton, and                  Linguistics: NAACL 2024, Kevin Duh, Helena Gomez, and Steven Bethard (Eds.).
     Dale Schuurmans. 2025. UQE: a query engine for unstructured databases. In                  Association for Computational Linguistics, Mexico City, Mexico, 4535–4555.
     Proceedings of the 38th International Conference on Neural Information Processing          doi:10.18653/v1/2024.findings-naacl.283
     Systems (Vancouver, BC, Canada) (NIPS ’24). Curran Associates Inc., Red Hook,         [24] Ryan Marcus, Parimarjan Negi, Hongzi Mao, Nesime Tatbul, Mohammad Al-
     NY, USA, Article 938, 32 pages.                                                            izadeh, and Tim Kraska. 2022. Bao: Making Learned Query Optimization Practical.
 [7] Jialin Ding, Umar Farooq Minhas, Jia Yu, Chi Wang, Jaeyoung Do, Yinan Li,                  SIGMOD Rec. 51, 1 (June 2022), 6–13. doi:10.1145/3542700.3542703
     Hantian Zhang, Badrish Chandramouli, Johannes Gehrke, Donald Kossmann,                [25] Ryan Marcus, Parimarjan Negi, Hongzi Mao, Chi Zhang, Mohammad Alizadeh,
     David Lomet, and Tim Kraska. 2020. ALEX: An Updatable Adaptive Learned Index.              Tim Kraska, Olga Papaemmanouil, and Nesime Tatbul. 2019. Neo: a learned
     In Proceedings of the 2020 ACM SIGMOD International Conference on Management               query optimizer. Proc. VLDB Endow. 12, 11 (July 2019), 1705–1718. doi:10.14778/
     of Data (Portland, OR, USA) (SIGMOD ’20). Association for Computing Machinery,             3342263.3342644
     New York, NY, USA, 969–984. doi:10.1145/3318464.3389711                               [26] Ryan Marcus and Olga Papaemmanouil. 2018. Deep Reinforcement Learning
 [8] Sérgio Fernandes and Jorge Bernardino. 2015. What is BigQuery?. In Proceedings             for Join Order Enumeration. In Proceedings of the First International Workshop
     of the 19th International Database Engineering & Applications Symposium (Yoko-             on Exploiting Artificial Intelligence Techniques for Data Management (Houston,
     hama, Japan) (IDEAS ’15). Association for Computing Machinery, New York, NY,               TX, USA) (aiDM’18). Association for Computing Machinery, New York, NY, USA,
     USA, 202–203. doi:10.1145/2790755.2790797                                                  Article 3, 4 pages. doi:10.1145/3211954.3211957
 [9] Joseph M. Hellerstein and Jeffrey F. Naughton. 1996. Query execution tech-            [27] Microsoft. 2025. New T-SQL AI Features are now in Public Preview for Azure
     niques for caching expensive methods. In Proceedings of the 1996 ACM SIGMOD                SQL and SQL database in Microsoft Fabric. https://devblogs.microsoft.com/azure-
     International Conference on Management of Data (Montreal, Quebec, Canada) (SIG-            sql/ai-functions-public-preview-azure-sql. Accessed: 2025-10-01.
     MOD ’96). Association for Computing Machinery, New York, NY, USA, 423–434.            [28] Long Ouyang, Jeffrey Wu, Xu Jiang, Diogo Almeida, Carroll Wainwright, Pamela
     doi:10.1145/233269.233359                                                                  Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, et al. 2022.
[10] Joseph M. Hellerstein, Christoper Ré, Florian Schoppmann, Daisy Zhe Wang,                  Training language models to follow instructions with human feedback. Advances
     Eugene Fratkin, Aleksander Gorajek, Kee Siong Ng, Caleb Welton, Xixuan Feng,               in neural information processing systems 35 (2022), 27730–27744.
     Kun Li, and Arun Kumar. 2012. The MADlib analytics library: or MAD skills,            [29] Liana Patel, Siddharth Jha, Melissa Pan, Harshit Gupta, Parth Asawa, Carlos
     the SQL. Proc. VLDB Endow. 5, 12 (Aug. 2012), 1700–1711. doi:10.14778/2367502.             Guestrin, and Matei Zaharia. 2025. Semantic Operators and Their Optimization:
     2367510                                                                                    Enabling LLM-Based Data Processing with Accuracy Guarantees in LOTUS. Proc.
[11] Joseph M. Hellerstein and Michael Stonebraker. 1993. Predicate migration: opti-            VLDB Endow. 18, 11 (Sept. 2025), 4171–4184. doi:10.14778/3749646.3749685
     mizing queries with expensive predicates. In Proceedings of the 1993 ACM SIGMOD       [30] Andrew Pavlo, Gustavo Angulo, Joy Arulraj, Haibin Lin, Jiexi Lin, Lin Ma,
     International Conference on Management of Data (Washington, D.C., USA) (SIG-               Prashanth Menon, Todd C Mowry, Matthew Perron, Ian Quah, et al. 2017. Self-
     MOD ’93). Association for Computing Machinery, New York, NY, USA, 267–276.                 Driving Database Management Systems.. In CIDR, Vol. 4. 1.
     doi:10.1145/170035.170078                                                             [31] Shreya Shankar, Tristan Chambers, Tarak Shah, Aditya G. Parameswaran, and
[12] Benjamin Hilprecht, Andreas Schmidt, Moritz Kulessa, Alejandro Molina, Kristian            Eugene Wu. 2025. DocETL: Agentic Query Rewriting and Evaluation for Complex
     Kersting, and Carsten Binnig. 2020. DeepDB: learn from data, not from queries!             Document Processing. Proc. VLDB Endow. 18, 9 (Sept. 2025), 3035–3048. doi:10.
     Proc. VLDB Endow. 13, 7 (March 2020), 992–1005. doi:10.14778/3384345.3384349               14778/3746405.3746426
[13] Saehan Jo and Immanuel Trummer. 2024. ThalamusDB: Approximate Query                   [32] Michael Stillger, Guy M. Lohman, Volker Markl, and Mokhtar Kandil. 2001. LEO
     Processing on Multi-Modal Data. Proc. ACM Manag. Data 2, 3, Article 186 (May               - DB2’s LEarning Optimizer. In Proceedings of the 27th International Conference
     2024), 26 pages. doi:10.1145/3654989                                                       on Very Large Data Bases (VLDB ’01). Morgan Kaufmann Publishers Inc., San
[14] Daniel Kang, Peter Bailis, and Matei Zaharia. 2019. BlazeIt: optimizing declarative        Francisco, CA, USA, 19–28.
     aggregation and limit queries for neural network-based video analytics. Proc.         [33] Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier Martinet, Marie-Anne
     VLDB Endow. 13, 4 (Dec. 2019), 533–546. doi:10.14778/3372716.3372725                       Lachaux, Timothée Lacroix, Baptiste Rozière, Naman Goyal, Eric Hambro, Faisal
[15] Daniel Kang, Edward Gan, Peter Bailis, Tatsunori Hashimoto, and Matei Zaharia.             Azhar, et al. 2023. Llama: Open and efficient foundation language models. arXiv
     2020. Approximate selection with guarantees using proxies. arXiv preprint                  preprint arXiv:2302.13971 (2023).
     arXiv:2004.00827 (2020).                                                              [34] Dana Van Aken, Andrew Pavlo, Geoffrey J. Gordon, and Bohan Zhang. 2017.
[16] Daniel Kang, John Guibas, Peter D. Bailis, Tatsunori Hashimoto, and Matei                  Automatic Database Management System Tuning Through Large-scale Machine
     Zaharia. 2022. TASTI: Semantic Indexes for Machine Learning-based Queries                  Learning. In Proceedings of the 2017 ACM International Conference on Manage-
     over Unstructured Data. In Proceedings of the 2022 International Conference on             ment of Data (Chicago, Illinois, USA) (SIGMOD ’17). Association for Computing
     Management of Data (Philadelphia, PA, USA) (SIGMOD ’22). Association for                   Machinery, New York, NY, USA, 1009–1024. doi:10.1145/3035918.3064029
     Computing Machinery, New York, NY, USA, 1934–1947. doi:10.1145/3514221.               [35] Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Fei Xia, Ed Chi,
     3517897                                                                                    Quoc V Le, Denny Zhou, et al. 2022. Chain-of-thought prompting elicits reasoning
[17] Andreas Kipf, Thomas Kipf, Bernhard Radke, Viktor Leis, Peter Boncz, and                   in large language models. Advances in neural information processing systems 35
     Alfons Kemper. 2018. Learned cardinalities: Estimating correlated joins with               (2022), 24824–24837.
     deep learning. arXiv preprint arXiv:1809.00677 (2018).                                [36] Zongheng Yang, Eric Liang, Amog Kamsetty, Chenggang Wu, Yan Duan, Xi
[18] Tim Kraska, Mohammad Alizadeh, Alex Beutel, Ed H. Chi, Ani Kristo, Guillaume               Chen, Pieter Abbeel, Joseph M. Hellerstein, Sanjay Krishnan, and Ion Stoica. 2019.
     Leclerc, Samuel Madden, Hongzi Mao, and Vikram Nathan. 2019. SageDB: A                     Deep unsupervised cardinality estimation. Proc. VLDB Endow. 13, 3 (Nov. 2019),
     Learned Database System. In 9th Biennial Conference on Innovative Data Systems             279–292. doi:10.14778/3368289.3368294
     Research, CIDR 2019, Asilomar, CA, USA, January 13-16, 2019, Online Proceedings.      [37] Michael J. Zellinger and Matt Thomson. 2025. Rational Tuning of LLM Cascades
     www.cidrdb.org. http://cidrdb.org/cidr2019/papers/p117-kraska-cidr19.pdf                   via Probabilistic Modeling. arXiv:2501.09345 [cs.LG] https://arxiv.org/abs/2501.
[19] Tim Kraska, Alex Beutel, Ed H. Chi, Jeffrey Dean, and Neoklis Polyzotis. 2018.             09345
     The Case for Learned Index Structures. In Proceedings of the 2018 International       [38] Ji Zhang, Yu Liu, Ke Zhou, Guoliang Li, Zhili Xiao, Bin Cheng, Jiashu Xing,
     Conference on Management of Data (Houston, TX, USA) (SIGMOD ’18). Association              Yangtao Wang, Tianheng Cheng, Li Liu, Minwei Ran, and Zekang Li. 2019. An
     for Computing Machinery, New York, NY, USA, 489–504. doi:10.1145/3183713.                  End-to-End Automatic Cloud Database Tuning System Using Deep Reinforcement
     3196909                                                                                    Learning. In Proceedings of the 2019 International Conference on Management
[20] Yiming Lin, Madelon Hulsebos, Ruiying Ma, Shreya Shankar, Sepanta Zeighami,                of Data (Amsterdam, Netherlands) (SIGMOD ’19). Association for Computing
     Aditya G. Parameswaran, and Eugene Wu. 2024. Towards Accurate and Efficient                Machinery, New York, NY, USA, 415–432. doi:10.1145/3299869.3300085
     Document Analytics with Large Language Models. ArXiv abs/2405.04674 (2024).

