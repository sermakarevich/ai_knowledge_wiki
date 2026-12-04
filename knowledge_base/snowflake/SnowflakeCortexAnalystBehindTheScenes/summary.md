# Snowflake Cortex Analyst: Behind the Scenes

**Article:** [Snowflake Cortex Analyst: Behind the Scenes](https://www.snowflake.com/en/engineering-blog/snowflake-cortex-analyst-behind-the-scenes/) — Snowflake Engineering Blog, Aug 14, 2024

## Human Readable TL;DR

Cortex Analyst is like hiring a super-smart analyst who is new to your company and pairing them with a veteran guide who knows all the insider jargon and which numbers to trust. The guide is a semantic model that translates messy database tables and ETL-speak into the business language people actually use, hiding duplicate versions of metrics and adding synonyms and instructions. A team of specialized AI helpers then checks whether the question is clear, figures out what kind of analysis it needs, pulls in proven example queries, writes several candidate answers, and proofreads them like an editor before delivering the final result. The payoff is a conversational analytics assistant that businesses can actually trust with important decisions instead of second-guessing every answer.

## TL;DR

Snowflake Cortex Analyst is an agentic AI system that uses a collection of state-of-the-art LLMs, including Meta's Llama and Mistral AI models, to reliably answer data questions with guardrails at every step to prevent hallucinations. It introduces a semantic model to bridge business vocabulary and messy, ETL-oriented raw schemas by adding descriptive names, synonyms, descriptions, usage instructions, relevant columns, common metrics, and filters. It runs a staged multi-agent workflow of classification, feature extraction, context enrichment with verified queries and literal retrieval, multi-LLM SQL generation with tailored prompts and logical-schema abstraction, compiler-based error correction, and a synthesizer that produces the final SQL. The team reports more than 90%+ SQL accuracy on real-world business-intelligence-style use cases, with close to 2x the accuracy of single-shot GPT-4o and roughly 14% higher accuracy than another market text-to-SQL solution on an internal benchmark suite.

---

## Problem & Motivation

The core motivation is conversational self-service analytics for business users, which holds immense enterprise productivity potential but only if answers are accurate and trustworthy, since faulty insights can have debilitating business effects. An LLM alone is insufficient because it acts like a super-smart analyst who is new to the data organization and lacks semantic context about data nuances. Raw schemas are often messy and lack the semantic information needed for accurate analysis, the vocabulary of business users differs from the ETL-pipeline-oriented vocabulary of database schemas, and raw tables may expose multiple versions of a concept like sales when only one should reach business users. This vocabulary and modeling gap makes reliable text-to-SQL on real schemas harder than it appears and demands both domain-aware modeling and deep analytics expertise beyond the LLM itself.

## Main Original Ideas

1. **Semantic model as business-to-data bridge.** Data teams capture semantic information through more descriptive names, synonyms, freeform descriptions, and usage instructions, while also performing data modeling by exposing only relevant columns and defining common metrics and filtering conditions. This layer supplies the missing context that lets the system interpret business terms correctly and enables enterprise customization, even though it makes instruction-following technically more challenging than plain raw-schema text-to-SQL.

2. **Classification agent for safe scoping.** Incoming questions are categorized into classes such as ambiguous, non-data question, and non-SQL data question, and only unambiguous questions answerable with SQL are answered. Other classes are rejected with a list of similar questions that can be answered confidently, which prevents hallucinated answers and keeps users from getting stuck, as illustrated by ambiguous prompts like what was the best product last year when multiple metrics could define best.

3. **Feature extraction agent for tailored prompting.** The question is analyzed for specific analytics features such as whether it is a time-series question, requires period-over-period calculation, or involves rank calculation, drawing on Snowflake's extensive experience running analytics workloads. The extracted features drive downstream SQL agents to craft tailor-made prompts with a smaller and more specific set of instructions, reducing the chance the LLM forgets or misapplies instructions.

4. **Context enrichment with verified queries and literal retrieval.** The semantic model is augmented with question-relevant context, including human-analyst-verified queries specified by data admins during setup that are retrieved by semantic similarity to bring human analysts into the loop. Semantic search also retrieves relevant literals to bridge the vocabulary gap between user phrasing and stored values, such as mapping USA to United States of America, addressing a noted common failure mode of incorrect literal generation in text-to-SQL products.

5. **Multi-LLM SQL generation with logical-schema abstraction.** A collection of SQL generation agents each uses a different LLM on the premise that different models excel at different question types, for instance time-related concepts versus multi-level aggregations. For complex schemas the system uses a two-step process that first constructs a simpler logical schema over the physical schema for generation and then post-processes the result into executable SQL on the physical schema, thereby hiding schema complexity from the LLMs and boosting accuracy.

6. **Error correction and synthesizer agents with guardrails.** Generated SQL is checked for syntactic and semantic errors using core Snowflake services such as the SQL compiler, followed by an error-correction loop in which the LLM fixes found errors and hallucinations of nonexistent entities or SQL functions. A final synthesizer agent acts akin to an expert data analyst by combining multiple candidate queries plus additional context such as relevant literals and verified queries into a single final SQL query that accurately answers the question.

## Key Findings

The team maintains a comprehensive internal benchmark suite representative of real-world, business-intelligence-style questions expected from users and reports that the combination of semantic models and the agentic workflow delivers more than 90%+ SQL accuracy on real-world use cases. In that evaluation the system benchmarks as close to 2x more accurate than single-shot SQL generation using GPT-4o and roughly 14% higher in accuracy than another text-to-SQL solution in the market. The findings also emphasize that LLMs alone are not enough and that trust requires agents with deep understanding of data analytics and business intelligence, with different LLMs contributing complementary strengths, feature-tailored prompts reducing instruction loss, logical-schema abstraction improving robustness on complex schemas, and retrieval of verified queries and literals plus compiler-based correction materially improving trustworthiness.

## Suggestions & Future Directions

The article positions continued investment in accurate and trustworthy conversational self-service analytics as the path to enterprise productivity, with collections of analytics-aware agents mimicking a human analyst rather than relying on single-shot generation. It explicitly defers detailed benchmark methodology and results to an upcoming engineering blog post, indicating that fuller evaluation transparency and comparison are the immediate next step for readers following this work.

## Authors & Institutions

The article was written by Nipun Sehrawat, Principal Software Engineer, AI & ML at Snowflake, and published on the Snowflake Engineering Blog with an 8 min read length. It describes a system built at Snowflake that incorporates state-of-the-art LLMs including Meta's Llama and Mistral AI models alongside Snowflake's core services such as the SQL compiler and experience running data analytics workloads.
