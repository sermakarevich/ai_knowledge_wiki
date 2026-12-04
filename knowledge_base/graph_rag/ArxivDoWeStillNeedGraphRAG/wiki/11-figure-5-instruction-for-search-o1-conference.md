[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Figure 5: Instruction for Search-o1 Conference
**In one sentence:** This chunk is an appendix collection of verbatim agent prompts — Reason-in-Documents, Open-Domain QA, GraphSearch decomposition (plain and KG-triple), evidence verification, deep answer generation, query expansion, and Search-R1 — all parameterized by placeholders like `{query}`, `{search_query}`, `{prev_reasoning}`, `{document}`, `{context_data}`, `{model_response}`, and `{evidence_verification}`.
## Key points
- The Reason-in-Documents prompt (Figure 6) takes `Previous Reasoning Steps ({prev_reasoning})`, `Current Search Query ({search_query})`, and `Searched Web Pages ({document})` and requires integrating extracted facts into prior reasoning for the original question.
- Its output contract is strict: if helpful information exists output `Final Information` followed by `[Helpful information]`; otherwise output `Final Information` followed by `No helpful information found.`.
- The Open-Domain QA prompt (Figure 7) takes only `{question}` and requires the final answer in the format `\boxed{YOUR_ANSWER}`.
- The GraphSearch Query Decomposition prompt (Figure 8) requires breaking a main query into numbered atomic sub-queries in JSON, using `#1`, `#2` references with logical ordering where one answer feeds the next.
- The KG variant (Figure 9) requires the same decomposition as subject-predicate-object triples in the form `("entity1", "relationship", "entity2")`, using `Entity#1`, `Entity#2` placeholders, with JSON values as lists of triples.
- The Evidence Verification prompt (Figure 10) takes `{query}`, `{context_data}`, and `{model_response}` and requires a `Yes` verdict only for a strictly grounded, complete, confident logical loop, otherwise `No`.
- The Query Expansion prompt (Figure 12) takes `{query}`, `{context_data}`, `{model_response}`, and `{evidence_verification}`, and requires output as a Python-style List of strings of new, non-duplicative, complementary sub-queries when evidence is insufficient.
- The Search-R1 prompt (Figure 13) takes `{question}` and mandates reasoning inside `<think>` and `</think>` on every new observation, searching via `<search> query </search>` (results returned between `<information>` and `</information>`), and answering inside `<answer>` and `</answer>`, e.g. `<answer> Beijing </answer>`.
---
## Instruction for Reason-in-Documents (Figure 6)
Task Instruction verbatim:

> "You are tasked with reading and analyzing web pages based on the following inputs: Previous Reasoning Steps, Current Search Query, and Searched Web Pages. Your objective is to extract relevant and helpful information for Current Search Query from the Searched Web Pages and seamlessly integrate this information into the Previous Reasoning Steps to continue reasoning for the original question."

Guidelines:
1. Analyze the Searched Web Pages: review each page; identify factual information relevant to the Current Search Query that can aid reasoning for the original question.
2. Extract Relevant Information: select information that directly advances the Previous Reasoning Steps; ensure it is accurate and relevant.
3. Output Format:
- If helpful: begin with `Final Information` as shown below:
```
Final Information
[Helpful information]
```
- If not helpful: output:
```
Final Information
No helpful information found.
```

Inputs:
- Previous Reasoning Steps: `{prev_reasoning}`
- Current Search Query: `{search_query}`
- Searched Web Pages: `{document}`

Closing instruction: "Now you should analyze each web page and find helpful information based on the current search query "{search_query}" and previous reasoning steps."

## Instruction for Open-Domain QA Tasks (Figure 7)
Verbatim prompt:

> "Please answer the following question. You should provide your final answer in the format \boxed{YOUR_ANSWER}. Question: {question}"

## Query Decomposition (Figure 8: GraphSearch Query Decomposition)
- Role: "You are a helpful assistant specializing in complex query decomposition."
- Goal: "Given a main query, your task is to break it down into several atomic sub-queries, which should directly correspond to parts of the original query."
- Instructions: decompose into clear actionable sub-queries each addressing one entity/concept; use sequential numbering (`#1`, `#2`, etc.) to refer to answers of previous sub-queries; keep logical ordering where one output feeds the next; final output in JSON as key-value pairs.
- Input: `Main Query: {query}`; Output: JSON sub-queries.

Examples verbatim:
1. Main Query: "How many times did plague occur in the place where the creator of The Worship of Venus died?"
```json
{
"Sub-query 1": "Who is the creator of The Worship of Venus?",
"Sub-query 2": "Where did #1 die?",
"Sub-query 3": "How many times did plague occur in #2?"
}
```
2. Main Query: "When did the city where Hillcrest High School is located become the capital of the state where the screenwriter of The Poor Boob was born?"
```json
{
"Sub-query 1": "Where is Hillcrest High School located?",
"Sub-query 2": "Who is the screenwriter of The Poor Boob?",
"Sub-query 3": "Where was #2 born?",
"Sub-query 4": "When did the city from #1 become the capital of the state from #3?"
}
```
3. Main Query: "What crop, which is a big feeder of nitrogen, has a gross income of $1,363.00 per acre and a net profit of $658.00?"
```json
{
"Sub-query 1": "Which crops are considered big feeders of nitrogen?",
"Sub-query 2": "Among #1, which crop has a gross income of $1,363.00 per acre?",
"Sub-query 3": "Does #2 have a net profit of $658.00?"
}
```

## Query Decomposition — Knowledge Graph (Figure 9)
- Role: "You are a helpful assistant specializing in complex query decomposition for knowledge graph retrieval."
- Goal: "Given a main query, your task is to break it down into atomic sub-queries in the form of subject-predicate-object triples."
- Instructions: each sub-query is one or more atomic triples `("entity1", "relationship", "entity2")`; replace unknowns with `Entity#1`, `Entity#2`, etc.; maintain logical ordering; each sub-query may contain more than one triple; final output in JSON where each value is a list of triples in parentheses.
- Input: `Main Query: {query}`; Output: JSON.

Examples verbatim:
1. Main Query: "How many times did plague occur in the place where the creator of The Worship of Venus died?"
```json
{
 "Sub-query 1": [("The Worship of Venus", "is created by", "Entity#1")],
 "Sub-query 2": [("Entity#1", "died at", "Entity#2")],
 "Sub-query 3": [("Plague", "occur in", "Entity#2"), ("Plague", "times of occur", "Entity#3")]
}
```
2. Main Query: "When did the city where Hillcrest High School is located become the capital of the state where the screenwriter of The Poor Boob was born?"
```json
{
 "Sub-query 1": [("Hillcrest High School", "is located in", "Entity#1")],
 "Sub-query 2": [("The Poor Boob", "has screenwriter", "Entity#2")],
 "Sub-query 3": [("Entity#2", "was born in", "Entity#3")],
 "Sub-query 4": [("Entity#1", "is capital of", "Entity#3"), ("Entity#1", "became capital at", "Entity#4")]
}
```
3. Main Query: "What crop, which is a big feeder of nitrogen, has a gross income of $1,363.00 per acre and a net profit of $658.00?"
```json
{
 "Sub-query 1": [("Entity#1", "is a", "crop that is a heavy nitrogen feeder")],
 "Sub-query 2": [("Entity#1", "has gross income per acre", "$1,363.00")],
 "Sub-query 3": [("Entity#1", "has net profit", "$658.00")]
}
```

## Evidence Verification (Figure 10: GraphSearch Evidence Verification)
- Role: "You are a critical evaluator specializing in verifying the logical soundness and evidential sufficiency of model-generated responses."
- Goal: "Given a user query, retrieved context data, and the model-generated response, your task is to evaluate whether the response forms a rigorous logical loop supported by the provided evidence."
- Instructions: examine whether response is strictly grounded in retrieved context; assess complete logical chain without missing steps or unsupported leaps; identify evidence gaps, low-confidence claims, or speculation; conclude with `Yes` if well-supported, confident, and logically closed, else `No`.
- Input:
```
User-Query:
{query}
Retrieved Context Data:
{context_data}
Model Response:
{model_response}
```

## Deep Answer Generation (Figure 11: GraphSearch Deep Answer Generation)
- Role: "You are a helpful assistant specializing in complex question answering."
- Goal: "Given a complex query and retrieved context data, your task is to construct a logically sound, step-by-step answer. Your explanation should follow a rigorous reasoning path, incorporate relevant evidence, and establish clear relationships between the entities."
- Instructions: break reasoning into clear coherent steps; use context data explicitly to support each step; explain relationships between entities logically.
- Input:
```
Query:
{query}
Context Data:
{context_data}
```

## Query Expansion (Figure 12: GraphSearch Query Expansion)
- Role: "You are a helpful assistant specializing in query expansion for evidence completion."
- Goal verbatim: "Given a main query, retrieved context data, the model-generated response, and the evidence verification analysis, your task is to perform query expansion. If the evidence verification analysis shows that the current evidence is insufficient to support the logical chain of the response, generate one or more additional sub-queries."
- Instructions: use retrieved context data, especially existing sub-queries in retrieval history, as references; focus on complementary sub-queries for uncovered aspects; avoid duplicating existing sub-queries; keep sub-queries clear, specific, directly actionable; output as Python-style List of strings.
- Input:
```
Main Query:
{query}
Retrieved Context Data:
{context_data}
Model Response:
{model_response}
Evidence Verification Analysis:
{evidence_verification}
```

## Search-R1 Instruction (Figure 13)
Verbatim prompt:

> "Answer the given question. You must conduct reasoning inside <think> and </think> first every time you get new information. After reasoning, if you find you lack some knowledge, you can call a search engine by <search> query </search> and it will return the top searched results between <information> and </information>. You can search as many times as your want. If you find no further external knowledge needed, you can directly provide the answer inside <answer> and </answer>, without detailed illustrations. For example, <answer> Beijing </answer>. Question: {question}"

Note on Figure 5 label: the chunk header is `Figure 5: Instruction for Search-o1` but the extracted body labels the first reproduced prompt `Figure 6: Instruction for Reason-in-Documents` through `Figure 13: Search-R1 Instruction`; no separate Search-o1 prompt text is present beyond that header line.

**Covers:** Appendix prompt: Search-o1 instruction and Figure 5 (chunk body reproduces Figures 6–13: Reason-in-Documents, Open-Domain QA, GraphSearch decomposition + KG variant, Evidence Verification, Deep Answer Generation, Query Expansion, Search-R1).
