> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Deliberately Minimal Prompt Design, Formulation, and Bidirectional Rationale
**In one sentence:** The authors keep prompts deliberately minimal and zero-shot to isolate the schema-linking contribution, sanitize sensitive tokens, and formalize linking as table-first plus column-first retrieval merged into S*.
## Key points
- Prompt design is deliberately kept minimal to isolate the true impact of the schema-linking strategy independent of prompt-engineering optimizations.
- All prompts use zero-shot formats with schema metadata and question context passed in compact structured JSON to maximize effectiveness within model context-length limits.
- While using Gemini 2.0-flash, prompts containing sensitive tokens such as URLs or website links in sample column values often triggered refusals on safety/content-policy grounds.
- The fix is a sanitization strategy that automatically removes such tokens from sample values before prompting, preserving semantic intent and smooth generation.
- Formulation defines schema as `S = {(t, c) | t in T, c in Att(t)}` with objective to identify minimal relevant subset `S*` for question Q, via table subset `T*` and column subset `C*`.
- Final retrieved schema is defined as `{(t, c) | t in T*, c in Att(t)} union C*`, computed by Algorithm 1 in four steps: question augmentation, table-first filter, column-first filter, then merge.
- Table-First is justified as a high-precision early filter for broad entity references (e.g., "books" -> Books table) yielding token efficiency, disambiguation, and computational savings.
- Column-First is justified for attribute-driven queries (e.g., "highest average rating") to recover implicit tables, resolve generic/overlapping table names like "data_log" vs "event_log", and improve recall, with decoupling giving error isolation and interpretability.
---
## Minimal prompt design
The chunk states the method "deliberately kept the prompt design minimal" to "isolate and highlight the true impact of our schema linking strategy, independent of prompt engineering optimizations," contrasting with models that "report higher performance in part due to extensive prompt engineering or tuning, which can confound the evaluation of the core method itself."

Verbatim: prompts are "carefully designed using zero-shot formats, and depending on the task we ensure that schema metadata and question context are passed in a compact and structured format (json) to maximize effectiveness within model context length limits."

It also states: "The source code for the implementation discussed in this paper will be released upon paper acceptance."

## Handling sensitive tokens in LLM prompts
While using Gemini 2.0-flash, the authors "found that the model often refused to generate responses when prompts included sensitive tokens such as URLs or website links — typically citing safety or content policy concerns," especially "when sample column values contained web addresses."

Resolution: "we implemented a sanitization strategy to automatically remove such tokens from sample values before prompting, ensuring smooth generation and maintaining semantic intent."

Lesson drawn: this "highlights the importance of robust preprocessing when applying LLMs to structured data containing sensitive or user-generated content, and suggests future work on making LLMs more resilient to benign but structurally sensitive inputs like URLs, timestamps, or identifiers."

## Formulation and Algorithm 1
Let Q denote a natural language question over tables T, and AQ the augmented question from Section 3.1. Given `S = {(t, c) | t in T, c in Att(t)}` where `Att(t)` is the columns of table t, the objective is `S* subset of S` containing the minimal relevant tables and columns for Q.

Strategy: "we employ a table-first retrieval strategy to select a subset of tables T* that are deemed relevant" and "in parallel, we use a column-first retrieval strategy to identify relevant columns C* subset of S."

| Algorithm 1 step | Operation |
|---|---|
| Step 1: Question Augmentation | `AQ <- ExtractAugmentation(Q, S)` — extract keywords, key phrases, subquestions |
| Step 2: Table-first schema linking | `T* <- TableFirstFilter(Q, AQ, S)` |
| Step 3: Column-first schema linking | `C* <- ColumnFirstFilter(Q, AQ, S)` |
| Step 4: Merge schemas | `S* <- MergeSchemas(T*, C*)`, then `return S*` |

Final merge formula: `S* = {(t, c) | t in T*, c in Att(t)} union C*`.

## Design rationale Q1: Why Table-First?
Motivation: "natural language questions often contain high-level entity or concept references that map more directly to table names," e.g., "List the titles of books published by HarperCollins" where "books" hints at the Books table.

Claimed benefits of early table filtering before column selection:
- (1) Token Efficiency: "fewer tables mean fewer tokens in subsequent prompts, mitigating context-window constraints of LLMs."
- (2) Disambiguation: "coarse-level entity matching leverages strong lexical signals in table names, reducing the risk of mis-linking columns from irrelevant tables."
- (3) Computational Savings: limiting downstream column selection "lowers the number of LLM calls and token processing overhead."

Summary line: "Table-First acts as a high-precision filter that sets the stage for more reliable column retrieval, particularly in schemas with hundreds of tables but only a few relevant to the query."

## Design rationale Q2: Why Column-First?
Insight: "user questions frequently refer to fine-grained attributes rather than entire entities," e.g., "Which author has the highest average rating?" where "author" and "average rating" point to specific columns across potentially multiple tables.

Mechanism: "identifying relevant columns first allows us to backtrack and infer which tables they belong to," especially when "column names carry meaningful semantics and table names are generic or ambiguous."

Three stated functions: "(1) Recover Implicit Tables: columns may indicate relationships or join paths that are not explicitly mentioned in the question; (2) Resolve Ambiguities: when table names are generic or overlapping (e.g., 'data_log' vs. 'event_log'), column headers provide a stronger basis for disambiguation; and (3) Improve Recall for Attribute-Driven Queries."

## Design rationale Q3: Combined advantages
"Both strategies provide complementary strengths. The Table-First approach excels in coarse-level disambiguation and reduces the overall schema context," while "The Column-First approach ... is advantageous for queries with detailed attribute-level information."

Modularity benefits: "these modular strategies allow independent error analysis and optimization at each stage. By decoupling the linking process, we improve interpretability and robustness, and we make the system more generalizable across datasets with varying schema complexities."

Listed decomposition advantages: "(1) Error Isolation: faults in table filtering do not propagate unchecked to column selection, and vice versa; (2) Targeted Optimization: each phase can be tuned or augmented independently (e.g., specialized prompts for column disambiguation); (3) Interpretability."

**Covers:** prompt-design/method note on deliberately kept prompt choices.
