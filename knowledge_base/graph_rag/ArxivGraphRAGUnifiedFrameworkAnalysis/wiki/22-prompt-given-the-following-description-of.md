[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix Prompt Template for Generating Abstract Questions (Figure 34)
**In one sentence:** The chunk reproduces the Figure 34 prompt that generates 5 users × 5 tasks × 5 questions (125 questions) requiring high-level understanding of an entire dataset, alongside fragments on index costs, data-management relevance, the abstract-QA evaluation prompt (Figure 35), and abstract-question answer examples.
## Key points
- The Figure 34 prompt takes `{description}` of a dataset as input and asks for 5 potential users who would engage with the dataset.
- For each of the 5 users it requires 5 tasks, yielding 25 tasks in total, with the full task/question hierarchy output per user.
- For each (user, task) combination it requires 5 questions needing high-level understanding of the entire dataset, yielding 125 questions in total.
- The output structure is fixed as nested bullets: User → Task → Question 1–5, presenting whole tasks and questions for each user.
- A second prompt (Figure 35) evaluates two answers on Comprehensiveness, Diversity, Empowerment, and Directness, outputting per-criterion winner plus explanation and an overall winner in JSON.
- Index discussion states the relationship index tends to be larger while the community index is more compact but has the highest construction cost in tokens and time, with HotpotQA and ALCE community-index cost comparable to building the graph itself, exceeding 10⁸ tokens.
- Community-based indexes (e.g., GraphRAG's index) are recommended for abstract questions relying on high-level summaries because they provide community summary reports.
- An abstract-question example contrasts comprehensive/diverse answers (pure functions, immutability, recursion vs classes, encapsulation, mutable state; syntax/semantics and concurrency/modularity implications) against thin answers that omit mutability, side effects, use cases, and architecture implications.
---
## Figure 34 prompt: generating abstract questions
**Covers:** lines 3–28 (Figure 34)

Verbatim prompt body:

> Prompt:
> Given the following description of a dataset:
> {description}
> Please identify 5 potential users who would engage with this dataset. For each user, list 5 tasks they would perform with this dataset. Then, for each (user, task) combination, generate 5 questions that require a high-level understanding of the entire dataset.
> Output the results in the following structure:
> - User 1: [user description]
>         - Task 1: [task description]
>                - Question 1:
>                - Question 2:
>                - Question 3:
>                - Question 4:
>                - Question 5:
>         - Task 2: [task description]
>           ...
>         - Task 5: [task description]
> - User 2: [user description]
>   ...
> - User 5: [user description]
>   ...
> Note that there are 5 users and 5 tasks for each user, resulting in 25 tasks in total. Each task should have 5 questions, resulting in 125 questions in total. The Output should present the whole tasks and questions for each user.
> Output:

| Quantity | Value stated in chunk |
|---|---|
| Users | 5 |
| Tasks per user | 5 |
| Total tasks | 25 |
| Questions per (user, task) | 5 |
| Total questions | 125 |

## Figure 35 prompt: LLM-based multi-dimensional comparison for abstract QA
**Covers:** lines 55–94 (Figure 35)

Criteria quoted verbatim:
- Comprehensiveness: "How much detail does the answer provide to cover all aspects and details of the question?"
- Diversity: "How varied and rich is the answer in providing different perspectives and insights on the question?"
- Empowerment: "How well does the answer help the reader understand and make informed judgments about the topic?"
- Directness: "How specifically and clearly does the answer address the question?"

Procedure: for each criterion choose the better answer (Answer 1 or Answer 2) with explanation, then select an overall winner; inputs are `{query}`, `{answer1}`, `{answer2}`; output is JSON with `Comprehensiveness`, `Diversity`, `Empowerment`, and `Overall Winner` each carrying `Winner` and `Explanation`.

## Index cost and retrieval note interleaved in chunk
**Covers:** lines 30–43

- "relationship index tends to have a larger size, whereas the community index is more compact but incurs the highest construction cost in terms of tokens and time."
- Token costs of community-index construction reported per dataset; for HotpotQA and ALCE "this cost is comparable to that of building the graph itself, exceeding 10⁸ tokens."
- "to answer abstract questions that rely on some high-level summaries, it is better to use the community-based indexes (e.g., the index of GraphRAG) to retrieve relevant information since they often provide the summary reports for the communities."

## Data-management relevance fragment (B.6)
**Covers:** lines 45–54, 96–103

- States graph-based RAG is relevant to the graph data management community with industry examples Chat2Graph, Neo4j, NebulaGraph, PostgreSQL, and academic examples Chameleon (VLDB 2025), Cache-Craft (SIGMOD 2025).
- Frames retrieval as query optimization over graph G given query Q (subgraphs, paths, nodes, relationships); notes missing native support for community-containment, Steiner trees, k-hop semantically relevant paths, and LLM/semantic-similarity operators.
- Notes open-source project attention (1.4k+ GitHub stars) and adoption by Huawei Cloud; attributes relevance claim to meta-review context.

## Abstract-question answer-quality example
**Covers:** lines 108–142

Example question (verbatim): "How do the syntactic and semantic differences between functional and object-oriented paradigms affect program design?"

| Dimension | Comprehensive/diverse answer claims | Thin answer defect per chunk |
|---|---|---|
| Comprehensiveness | FP: pure functions, immutability, recursion, fewer side effects, testability; OOP: classes, encapsulation, mutable state, modularity/reuse; syntax (method chaining vs composition), semantics (stateful vs stateless), declarative flows, concurrency, real-world modeling | "omits key distinctions like mutability and side effects, and lacks detail on how such differences influence program structure or architecture" |
| Diversity | Syntax (higher-order functions/expressions vs method calls/class hierarchies), semantics (immutability/stateless vs encapsulated state/side effects); FP suits parallel computation, mathematical modeling, data transformation; OOP suits UIs, simulations, domain modeling; hybrid designs common | "focuses on only one or two differences and lacks variety in perspectives, missing concrete use cases and deeper design implications" |
