> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Snowflake Cortex Analyst: Behind the Scenes
**In one sentence:** Snowflake Cortex Analyst is an agentic AI system using Llama/Mistral-class LLMs, semantic models, and a multi-agent workflow with guardrails to achieve 90%+ SQL accuracy on real-world business questions.
## Key points
- Targets conversational self-service analytics for business users where accuracy and trust are paramount because incorrect insights have severe business ramifications.
- Uses a collection of state-of-the-art LLMs, including Meta's Llama and Mistral AI models, in an agentic system with guardrails at every step to prevent hallucinations.
- Introduces a semantic model to supply missing semantic context (descriptive names, synonyms, descriptions, usage instructions, relevant columns, common metrics, filters) and bridge the gap between business vocabulary and ETL-oriented raw schemas.
- Achieves more than 90%+ SQL accuracy on real-world use cases via semantic models, despite the task being harder than raw-schema text-to-SQL due to complexity and precise instruction-following demands.
- Runs a staged workflow: classification → feature extraction → context enrichment → multi-LLM SQL generation → error correction → synthesizer final SQL.
- Improves robustness by using multiple SQL-generation LLMs, feature-tailored prompts, two-step logical-schema then post-processing generation, verified-query and literal retrieval, and compiler-based error-correction loops.
- Benchmarks as close to 2x more accurate than single-shot GPT-4o and roughly 14% higher accuracy than another market text-to-SQL solution on an internal real-world BI-style suite.
---
## Overview
**Covers:** Overview section

Cortex Analyst is described as:

> "an agentic AI system that uses a collection of state-of-the-art LLMs, including Meta's Llama and Mistral AI models, to reliably answer users' data questions."

Key mechanisms:

- Multiple agents interact with each other to answer a question.
- Guardrails at every step prevent hallucinations and provide highly accurate and trustworthy answers.
- LLMs are important, but trust also requires agents with deep understanding of data analytics and business intelligence.

## Need for a semantic model
**Covers:** Need for a semantic model section

> "An LLM alone is like a super-smart analyst who is new to your data organization — they lack the semantic context about the nuances of your data."

Problems with raw schemas:

| Problem | Detail from source |
|---|---|
| Messy schemas | Raw schemas are often messy and lack semantic information needed for accurate analysis. |
| Vocabulary gap | Business users use business terms; database schema vocabulary is closer to ETL pipelines. |
| Over-comprehensive tables | A raw table may include multiple versions of "sales" number, while only one version should be presented to business users. |

With semantic models, data teams can:

- Capture semantic information through more descriptive names, synonyms, freeform descriptions about tables and columns, and instructions on how best to utilize them.
- Perform data modeling by exposing only relevant columns, defining common metrics, filtering conditions, etc.

Result and tradeoff:

- Result: more than 90%+ SQL accuracy on real-world use cases plus enterprise customization.
- Tradeoff: technically more challenging than typical text-to-SQL on raw schemas because all semantic-model information and instructions must be used correctly.

## Agentic workflow for answering a question
**Covers:** Agentic workflow — classification through synthesizer agents

### Classification agent

- Categorizes incoming questions into classes such as ambiguous, non-data question, non-SQL data question, etc.
- Only answers questions that are unambiguous and can be answered using SQL.
- Rejects other classes and presents a list of similar questions that can be answered confidently, preventing users from getting stuck.
- Example ambiguity: "What was the best product last year?" is ambiguous if the semantic model contains multiple metrics that can compute "best."

### Feature extraction agent

- Analyzes the question for specific features, for example: is it a time-series question, does it ask for period-over-period calculation, does it involve rank calculation.
- Draws on Snowflake's extensive experience running data analytics workloads with a vast collection of features.
- Extracted features influence downstream SQL agents, which craft tailor-made prompts with instructions most suitable for the extracted features.

### Context enrichment agent

Processes the semantic model with additional question-relevant context:

- Relevant verified queries: human-analyst-verified queries specified by data admins as part of semantic-model setup; semantically similar verified queries are retrieved and used to generate trustworthy answers, bringing human analysts into the loop.
- Relevant literals: semantic search retrieves relevant literals to bridge the vocabulary gap between users and stored data values; example: user asks "month over month profit growth in USA" while the database stores "United States of America." Source notes incorrect literal generation is a common failure mode for text-to-SQL products.

### SQL generation agents

- Collection of SQL generation agents, each utilizing a different LLM, because different LLMs excel at different question types — for instance, some handle time-related concepts better, while others are more effective at multi-level aggregations.
- Use extracted features to generate tailored prompts containing a smaller and more specific set of instructions, reducing chances of the LLM forgetting instructions.
- Two-step process for complex schemas:
  1. Logical Schema Construction: construct a simpler logical schema over the underlying physical schema and ask the LLM to generate SQL against this logical schema.
  2. Post-Processing: post-process the generated SQL to make it executable on the underlying physical schema.
- Stated effect: boosts accuracy by hiding schema complexity from LLMs.

### Error correction agent

- Takes generated SQL and checks for syntactic and semantic errors using core Snowflake services, such as the SQL compiler.
- Runs an error-correction loop to have the LLM fix found errors.
- Also addresses hallucinations where the model invents nonexistent entities or SQL functions.

### Synthesizer agent

- Receives multiple candidate SQL queries plus additional context such as relevant literals and verified queries.
- Acts akin to an expert data analyst leveraging prior agents' work to generate a final SQL query that accurately answers the question.

## Benchmarks
**Covers:** Benchmarks section

- Team maintains a comprehensive internal benchmark suite representative of real-world, business intelligence-style questions expected from users.
- Reported results:
  - Close to 2x more accurate than single-shot SQL generation using GPT-4o.
  - Roughly 14% higher accuracy than another text-to-SQL solution in the market.
- Source says benchmark details and results will be covered in an upcoming engineering blog post.

## Conclusion
**Covers:** Conclusion section

- Conversational self-service analytics holds immense enterprise productivity potential, but only if accurate and trustworthy; faulty insights can have debilitating effects.
- Cortex Analyst leverages collections of AI agents built with deep data-analytics and BI understanding to mimic a human analyst and deliver over 90% SQL accuracy.
- Author: Nipun Sehrawat, Principal Software Engineer, AI & ML; published Aug 14, 2024, 8 min read.
