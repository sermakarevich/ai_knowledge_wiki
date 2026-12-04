---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Snowflake Cortex Analyst: Behind the Scenes

### Q1. Why does Cortex Analyst introduce a semantic model instead of generating SQL directly against raw schemas?
> [!tip]- Answer
> Raw schemas are often messy and ETL-oriented, while business users speak in business vocabulary, so an LLM alone lacks the semantic context to map terms correctly.
> The semantic model bridges this with descriptive names, synonyms, descriptions, usage instructions, exposed columns, common metrics, and filters.
> This yields 90%+ SQL accuracy but is harder than raw-schema text-to-SQL because all instructions must be followed precisely. See [[wiki/01-snowflake-cortex-analyst-behind-the-scenes|Snowflake Cortex Analyst: Behind the Scenes]].

### Q2. How does the classification agent decide which questions to answer?
> [!tip]- Answer
> It categorizes incoming questions into classes such as ambiguous, non-data question, and non-SQL data question, answering only unambiguous SQL-answerable ones.
> For rejected classes it presents similar answerable questions so users do not get stuck.
> The classic example is "What was the best product last year?", ambiguous when multiple metrics could define "best". See [[wiki/01-snowflake-cortex-analyst-behind-the-scenes|Snowflake Cortex Analyst: Behind the Scenes]].

### Q3. What does the feature extraction agent detect and how is its output used downstream?
> [!tip]- Answer
> It analyzes the question for features such as time-series, period-over-period calculation, or rank calculation, drawing on Snowflake's analytics workload experience.
> Extracted features drive tailor-made prompts for downstream SQL agents with a smaller, feature-specific instruction set.
> This tailoring reduces the chance the LLM forgets instructions. See [[wiki/01-snowflake-cortex-analyst-behind-the-scenes|Snowflake Cortex Analyst: Behind the Scenes]].

### Q4. How does the context enrichment agent use verified queries and literals?
> [!tip]- Answer
> It retrieves semantically similar human-analyst-verified queries supplied by data admins during semantic-model setup, bringing human analysts into the loop for trustworthy answers.
> It also uses semantic search to retrieve relevant literals, bridging gaps such as user saying "USA" while the database stores "United States of America".
> Incorrect literal generation is noted as a common failure mode for text-to-SQL products. See [[wiki/01-snowflake-cortex-analyst-behind-the-scenes|Snowflake Cortex Analyst: Behind the Scenes]].

### Q5. Why does Cortex Analyst use multiple SQL-generation LLMs and a two-step generation process?
> [!tip]- Answer
> Different LLMs excel at different question types, for example time concepts versus multi-level aggregations, so a collection of agents each using a different LLM improves robustness.
> For complex schemas it first constructs a simpler logical schema for the LLM to target, then post-processes the SQL to run on the physical schema.
> Hiding physical-schema complexity this way is stated to boost accuracy. See [[wiki/01-snowflake-cortex-analyst-behind-the-scenes|Snowflake Cortex Analyst: Behind the Scenes]].

### Q6. What do the error correction and synthesizer agents do, and what benchmark results are claimed?
> [!tip]- Answer
> The error correction agent checks generated SQL for syntactic and semantic errors with Snowflake services such as the SQL compiler, then loops with the LLM to fix errors and hallucinations of entities or functions.
> The synthesizer agent fuses multiple candidate queries plus literals and verified queries into a final SQL query like an expert analyst.
> The claimed results are close to 2x single-shot GPT-4o and roughly 14% above another market solution on an internal BI-style suite. See [[wiki/01-snowflake-cortex-analyst-behind-the-scenes|Snowflake Cortex Analyst: Behind the Scenes]].

### Q7. What verbatim items does the "Where Data Does More" chunk contain?
> [!tip]- Answer
> It contains the heading "Where Data Does More", the CTAs "Start for free" and "Watch a demo", and the newsletter lines "Subscribe to our monthly newsletter" with inbox-update detail.
> It also lists footer navigation groups for Product, Platform, Support, Industries, Company, and Learn, ending with legal boilerplate including "© 2026 Snowflake Inc. All Rights Reserved".
> It contains no Cortex Analyst architecture, agents, or benchmark claims. See [[wiki/02-where-data-does-more|Where Data Does More]].

### Q8. Would you recommend Cortex Analyst's semantic-model plus multi-agent guarded workflow for enterprise self-service analytics, and why?
> [!tip]- Answer
> Yes for high-stakes enterprise analytics where faulty insights have debilitating effects, because guardrails, verified queries, compiler checks, and 90%+ claimed accuracy prioritize trust over single-shot speed.
> The cost is upfront modeling effort and multi-LLM latency and complexity, so lighter single-shot approaches suit low-risk exploration.
> Adopt it when accuracy and auditability outweigh ad-hoc speed. See [[wiki/01-snowflake-cortex-analyst-behind-the-scenes|Snowflake Cortex Analyst: Behind the Scenes]].
