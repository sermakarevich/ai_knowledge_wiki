> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Prompt Templates Appendix (Section G)
**In one sentence:** The appendix publishes the LLM prompt templates for question augmentation (decomposition, keyword extraction), table/column retrieval, and SQL generation, designed with structured inputs, examples, and JSON outputs to ensure consistency, high recall, and reproducibility.
## Key points
- The templates cover question augmentation, table and column retrieval, and final SQL query generation, with both schema-retrieval and SQL-generation designs included for reproducibility.
- Column Retrieval Prompt takes schema dict, original question, subquestions, keywords/keyphrases, and optional hint, and instructs high-recall selection of columns for filtering, joining, or computing results.
- Table Retrieval Prompt takes the same augmented inputs and instructs selection of any possibly relevant table with all its columns, even when relevance is uncertain, to ensure high recall.
- Both retrieval prompts require a JSON object with a "chain of thought reasoning" field plus table-name keys mapped to column lists, caution about foreign keys, and no markdown "json tag, only JSON output.
- SQL Generation Prompt frames the model as a data science expert generating a valid SQLite query, with schema (tables, columns, primary/foreign keys, column examples), augmented question info, hint/evidence, and output format `{ "SQL": "..." }`.
- Question Decomposition Prompt breaks a question into single-aspect subquestions (identifying data, filtering, calculating), illustrated by a 2023-revenue example (3 subquestions) and a New York departments/employees example (2 subquestions), output as `{"Subquestions": [...]}`.
- Keyword and Keyphrase Extraction Prompt extracts keywords, keyphrases, and named entities from question plus hint into `{"keywords": [...]}`, preserving original phrasing, for use in guiding schema retrieval.
---
## Overview
The section states (p. 23): "we present the prompt templates used in our schema linking and SQL generation framework" and that "templates were carefully designed to guide large language models (LLMs) in performing key tasks such as question augmentation, table and column retrieval, and final SQL query generation." It adds that "clear instructions, structured input formats, and examples" help "ensure consistency, high recall, and interpretability," and that both retrieval and generation designs are included "to support reproducibility and future research."

## Column Retrieval Prompt (Figure 6)
Task verbatim: "You are tasked with identifying the relevant columns from a database schema needed to write an SQL query form a natural language question. The schema is provided as a dictionary where keys are table names and values are lists of column names (e.g., {\"Employees\": [\"ID\", \"Name\"]})."

Inputs listed:
- The original question
- A list of subquestions breaking down the original question into simpler parts
- A list of keywords and keyphrases extracted from the question
- The schema containing tables and their full column lists
- An optional hint (if provided)

Goal verbatim: "select the columns from each table required to construct an SQL query that answers the question. To ensure high recall, include any column that might be relevant based on the original question, subquestions, or keywords, such as columns for filtering, joining, or computing results."

Format:
- Three `[EXAMPLE]` examples, then placeholders `Schema: {SCHEMA}`, `Question Information: {AUGMENTED_QUESTION}`, `Hint: {HINT}`.
- Response must be JSON with `"chain of thought reasoning": "Your reasoning for selecting the columns, be concise and clear."` plus `"table name1": ["column1", "column2", ...]` entries.
- Verbatim constraints: "Be cautious about the foreign keys", "Do not include ""json in your response. Only output a json as your response."

## Table Retrieval Prompt (Figure 7)
Task verbatim: "You are tasked with identifying the relevant tables and all their columns from a database schema needed to write an SQL query from a natural language question."

Goal verbatim: "select the tables required to construct an SQL query that answers the question and include all columns from those tables. To ensure high recall, include any table that might be relevant based on the original question, subquestions, keywords, or hint, even if its relevance is uncertain."

Format: same placeholders (`{SCHEMA}`, `{AUGMENTED_QUESTION}`, `{HINT}`), three `[EXAMPLE]` examples, same JSON shape with "chain of thought reasoning" plus table-to-columns mapping, same foreign-key caution and JSON-only constraint.

## SQL Generation Prompt Template (Figure 8)
Lead verbatim: "You are a data science expert. Below, you are presented with a database schema and a question. Your task is to read the schema, understand the question, and generate a valid SQLite query to answer the original question."

Details:
- "Before generating the final SQL query, think step by step about how to write the query."
- `Database Schema: {SCHEMA}` described as "detailing tables, columns, primary keys, foreign keys, and any pertinent information regarding relationships or constraints," with "Special attention should be given to the examples listed beside each column (if any)."
- Admin instructions verbatim: "Only output the information explicitly asked in the question. If the question asks for a specific column, include only that column in the SELECT clause." and "The predicted query should return all of the information asked in the question—nothing more, nothing less."
- Inputs: `Question Information: {AUGMENTED_QUESTION}`, `Hint: {EVIDENCE}`; "subquestions and keywords ... guide your focus toward the most relevant parts of the schema."
- Output: `{ "SQL": "Your SQL query in a single string." }`
- Priority verbatim: "Priority should be given to columns that have been explicitly matched with examples relevant to the question's context."
- Closer verbatim: "Take a deep breath and think step by step to find the correct SQLite SQL query for the original question."

## Question Decomposition Prompt Template (Figure 9)
Task verbatim: "You are tasked with decomposing a natural language question into smaller subquestions to help generate an SQL query from a database" where "Each subquestion should focus on a single aspect or step needed to answer the original question, such as identifying data, filtering, or calculating something."

Examples reproduced:
- Example 1: Original "What is the total revenue from orders placed in 2023?" → 1. "Which orders were placed in 2023?" 2. "What is the revenue for each of those orders?" 3. "What is the total of that revenue?"
- Example 2: Original "Which employees work in departments located in New York?" → 1. "Which departments are located in New York?" 2. "Which employees work in those departments?"

Format: `Original Question: {QUESTION}`, output as numbered list then JSON `{"Subquestions": list of subquestions.}`, with "Do not include "'json in your response. Only output a json object as your response."

## Keyword and Keyphrase Extraction Prompt Template (Figure 10)
Objective verbatim: "Analyze the given question and hint to identify and extract keywords, keyphrases, and named entities."

Instructions reproduced:
1. "Read the Question Carefully: Identify the main focus, named entities (e.g., organizations, locations), technical terms, and key concepts."
2. "Analyze the Hint: Extract keywords or phrases that provide clarity or direction toward answering the question."
3. "List Keyphrases and Entities: Combine findings from both the question and hint into a single Python list" including "Keywords: Essential single words" and "Keyphrases: Multi-word terms or named entities," with "Ensure all terms maintain the original phrasing or terminology used in the input."

Format: `Question: {QUESTION}`, `Hint: {EVIDENCE}`, output `{"keywords": list of keywords, keyphrases and entities.}`, JSON-only constraint.

## Trailing fragment in chunk
The chunk tail begins the next appendix ("H Representative Error Case") with a BIRD failure example (Schema Name Discrepancy, QID 130, DB financial, missing `disp.type`) and the start of a second example (QID 71, california_schools), but the text truncates mid-sentence; no claims from that fragment beyond its presence are used here.

**Covers:** Appendix G Prompt Templates, pp. 23–29 (Figures 6–10); chunk tail previews Appendix H error case (QID 130/71) truncated.
