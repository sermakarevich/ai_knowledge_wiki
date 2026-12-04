[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Analysis of Bugs in LLM-Generated Java
**In one sentence:** Although less frequent than code smells, bugs in LLM-generated Java are functional defects threatening stability and correctness, dominated by control-flow mistakes, exception-handling and resource-management failures, and API-contract violations whose mix varies sharply by model.
## Key points
- Bugs are framed as functional defects that "can lead to incorrect behavior, application crashes, or unexpected outcomes," detected by static analysis as risks to "application stability and correctness."
- Bugs are "numerically less frequent than code smells" but their "potential impact is often more immediate and severe."
- Control-flow mistakes are the top bug class for GPT-4o (48.15%), Llama 3.2 90B (31.06%), OpenCoder-8B (21.37%), Claude 3.7 Sonnet (23.62%), and Claude Sonnet 4 (14.83%), attributed to needing "deep, non-local path reasoning beyond pattern matching."
- API contract violations skew toward OpenCoder-8B (19.35%) and Llama 3.2 90B (14.90%), versus 8.64% for GPT-4o, linked to "analysis of error propagation across multiple code branches" and misunderstanding return-value semantics.
- Exception-handling bugs (11.60–16.75% across models) and resource-management/leak bugs (up to 15.07% for Claude Sonnet 4) reflect failures to grasp library intent and to track resource lifecycles across calls and paths.
- Claude Sonnet 4 stands out on concurrency/threading bugs (9.81% vs 1.26–2.82% for the other models) and type-safety/cast issues persist (6.82–12.97%), while null/data-value issues account for 5–9% across all models.
---
## Context (RQ2)
**Covers:** Section 6 intro, RQ2 defect categories and severity

Continuing investigation "into the most common categories and severity levels of defects (RQ2), this section examines the bugs identified in the LLM-generated Java code."

> "Bugs represent functional defects in code that can lead to incorrect behavior, application crashes, or unexpected outcomes."

> "Static analysis detects bugs that can potentially compromise application stability and correctness."

> "While numerically less frequent than code smells, their potential impact is often more immediate and severe."

This section covers "common bug categories observed in the LLM-generated Java code, which are summarized in Table 10, and discusses potential factors contributing to their introduction."

## Table 10 — Bug sub-categories (% of total bugs for model)
**Covers:** Section 6, Table 10

| Category | Claude Sonnet 4 (%) | Claude 3.7 Sonnet (%) | GPT-4o (%) | Llama 3.2 90B (%) | OpenCoder-8B (%) | Potential Contributing Factors |
|---|---|---|---|---|---|---|
| Control-flow mistake | 14.83 | 23.62 | 48.15 | 31.06 | 21.37 | Requires deep, non-local path reasoning beyond pattern matching. |
| API contract violation | 10.29 | 14.12 | 8.64 | 14.90 | 19.35 | Requires analysis of error propagation across multiple code branches. |
| Exception handling | 16.75 | 16.71 | 11.60 | 14.39 | 14.52 | Dependent on understanding library intent and return semantics. |
| Resource management / Leak | 15.07 | 8.36 | 7.41 | 12.88 | 9.68 | Resource lifecycle management is a non-local problem. |
| Type-safety / Casts | 11.24 | 12.97 | 7.90 | 6.82 | 7.66 | Requires precise tracking of static-type provenance. |
| Concurrency / Threading | 9.81 | 1.44 | 1.73 | 1.26 | 2.82 | Concurrency concepts (e.g., atomicity) are underrepresented in corpora. |
| Null / Data-value issues | 7.89 | 7.49 | 8.89 | 5.81 | 6.85 | Difficulty tracking nullability across complex data-flow paths. |
| Performance / Structure | 4.31 | 6.34 | 3.95 | 2.78 | 5.24 | Potential generation of inefficient or suboptimal algorithms. |
| Pattern / Regex | 2.63 | 1.15 | 0.74 | 0.25 | 2.42 | Regex logical errors are often only evident at runtime. |
| Data-structure bug | 1.44 | 1.15 | 0.00 | 1.01 | 1.61 | Proper collection usage is contingent on semantic intent. |
| Serialization / Serializable | 0.00 | 0.58 | 0.00 | 0.76 | 1.61 | Requires knowledge of the framework's object-graph semantics. |
| Other | 5.74 | 6.05 | 0.99 | 8.08 | 6.85 | — |

## Control-flow mistakes
**Covers:** Section 6, Control-Flow Mistakes discussion

- "Particularly prominent in code from GPT-4o (48.15% of its total bugs)" and "also significantly represented in output from Llama 3.2 90B (31.06%) and OpenCoder-8B (21.37%)."
- Proposed cause: "ensuring correct control flow can require deep path reasoning"; models "can generate plausible conditional statements or loops based on learned patterns" but "may face challenges with the multi-step logic needed to ensure correctness across all execution paths, especially with intricate branching or edge cases."

## API contract violations
**Covers:** Section 6, API Contract Violations discussion

- "Models from the Llama family, specifically OpenCoder-8B (19.35%) and Llama 3.2 90B (14.90%), showed a higher proportion of issues in this area."
- Correct API use "can require analyzing error propagation and understanding return value semantics"; LLMs "might overlook these nuances, potentially leading to bugs where API return values are ignored or misinterpreted."
- Read as possible evidence of "a challenge for the models in comprehending sequential, stateful operations."

## Exception handling and resource management
**Covers:** Section 6, Exception Handling and Resource Management / Leaks discussion

- Exception-handling bugs are "[d]istinct from exception handling smells" and concern "functional defects"; fixing them "can require knowledge of library intent."
- Failure mode: models "might generate code that catches overly broad exceptions without reacting appropriately or that disregards checked exceptions, potentially due to challenges in inferring the specific purpose of library-thrown exceptions from training data."
- Resource Management / Leaks: "Claude Sonnet 4 demonstrated a higher proportion of issues in this category (15.07%)."
- Proposed cause: "resource lifecycles (e.g., opening and closing streams) can span multiple calls, which may be difficult to track within a local context window," leading to failures "in ensuring that resources are properly closed across all paths, potentially introducing risks for long-running applications."

## Type safety, concurrency, and null handling
**Covers:** Section 6, Type-Safety / Casts, Concurrency / Threading, Null / Data-Value Issues discussion

- Type-Safety / Casts: "Issues such as illegal type casts may occur because ensuring cast safety can require precise tracking of a variable's static-type history"; a model "might generate code involving type casting without being able to fully track the type history through complex data flows, which could result in runtime ClassCastException errors."
- Concurrency / Threading: "Claude Sonnet 4 also showed a comparatively higher share of bugs in this category (9.81%)"; concurrent programming "is known to be difficult," and models "may not always generate code that sufficiently covers complex threading scenarios, which could lead to potential race conditions or deadlocks," with "concepts like thread state and atomicity" described as complex to learn.
- Null / Data-Value Issues: "a common problem, accounting for 5-9% of identified bugs across the evaluated models"; "NullPointerExceptions may arise if a model faces difficulties tracking nullability across complex data flows," so it "might not consistently perform necessary null checks before dereferencing an object."

## Performance, regex, data-structure, and serialization bugs
**Covers:** Section 6, Performance / Structure through Serialization discussion

- Performance / Structure: "LLMs may generate code that is functionally correct but exhibits poor runtime performance (e.g., inefficient loops)," possibly because "LLMs tend to optimize for local token generation probability rather than for global performance characteristics."
- Pattern / Regex: "regular expressions that are functionally incorrect" may arise "because regex edge cases often surface only during execution or deeper semantic analysis, which may extend beyond the focus on syntactic validity during generation."
- Data-Structure Bugs: "misuse of data structures, such as attempting to access an element beyond array bounds, may occur because the correct application of collections can be tied to semantic intent, a nuance that might be challenging for an LLM to capture fully."
- Serialization / Serializable: e.g., "a class failing to implement Serializable when required may stem from the non-local, framework-dependent nature of such requirements, which can be challenging for context-limited generation."
- Overall takeaway stated in chunk:

> "The nature of these observed bugs suggests that LLMs may face challenges with the semantic correctness and runtime implications of the code they generate, potentially prioritizing syntactic plausibility over comprehensive functional integrity."

**Covers:** Section 6 (Analysis of Bugs in LLM-Generated Java), Table 10; chunk tail begins Section 7 / Table 11 on security vulnerabilities, covered separately and not detailed here.
