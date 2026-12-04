[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Bug Distribution Across Models
**In one sentence:** Bug, code-smell, and vulnerability severities differ sharply by model — GPT-4o concentrates bugs in MAJOR (74.63%), Claude Sonnet 4 and Llama 3.2 90B lead in BLOCKER bugs (~14%), OpenCoder-8B leads in CRITICAL bugs (12.05%), and all models concentrate vulnerabilities in BLOCKER plus CRITICAL severities.
## Key points
- GPT-4o puts 74.63% of its bugs in MAJOR severity, far above the other models (49.00–61.93%), indicating a propensity to produce significant functional defects.
- Claude Sonnet 4 (13.71%) and Llama 3.2 90B (13.82%) have the highest BLOCKER-bug shares, defects that can prevent application functionality.
- OpenCoder-8B has 12.05% CRITICAL bugs versus 3.45–4.77% for the other four models, a markedly higher critical-bug rate.
- For code smells, most issues fall in MAJOR and MINOR, but Claude 3.7 Sonnet stands out with 12.96% CRITICAL code smells versus 5.36–8.89% elsewhere.
- Llama 3.2 90B (54.67% MINOR) and OpenCoder-8B (56.93% MINOR) carry the highest MINOR shares of code smells, implying less severe immediate maintainability impact.
- All models concentrate vulnerabilities in BLOCKER (56.03–70.73%) and CRITICAL (22.76–28.45%) severities, with Llama 3.2 90B highest at 70.73% BLOCKER.
- Dead / Unused / Redundant code dominates code smells for OpenCoder-8B (42.74%) and Llama 3.2 90B (34.82%), attributed to needing whole-project reference analysis beyond a limited context window.
- Deprecated / Obsolete API use (2.01–4.01% of code smells) risks re-introducing libraries with known CVEs, which the chunk says requires complementing static analysis with Software Composition Analysis (SCA).
---
## Bug severity distribution (Table 6)
**Covers:** Table 6: Bug distribution (% of total bugs per model)

| LLM Model | BLOCKER | CRITICAL | MAJOR | MINOR |
|---|---|---|---|---|
| Claude Sonnet 4 | 13.71 | 4.49 | 54.14 | 27.66 |
| Claude 3.7 Sonnet | 7.10 | 3.98 | 61.93 | 26.99 |
| GPT-4o | 7.14 | 3.45 | 74.63 | 14.78 |
| Llama 3.2 90B | 13.82 | 4.77 | 56.78 | 24.62 |
| OpenCoder-8B | 9.24 | 12.05 | 49.00 | 29.72 |

- "In the bug category, GPT-4o exhibited a notable tendency, with nearly 75% of its bugs categorized as 'MAJOR', indicating a propensity to produce significant functional defects."
- "Claude Sonnet 4 and Llama 3.2 90B presented the highest proportion of 'BLOCKER' bugs (approximately 14%), which represent defects that can prevent application functionality."
- "OpenCoder-8B showed a high percentage of 'CRITICAL' bugs (12%) compared to other models, which generally ranged between 3% and 5%."

## Code smell severity distribution (Table 7)
**Covers:** Table 7: Code smell distribution (% of total code smells per model)

| LLM Model | BLOCKER | CRITICAL | MAJOR | MINOR |
|---|---|---|---|---|
| Claude Sonnet 4 | 0.25 | 8.89 | 51.22 | 39.65 |
| Claude 3.7 Sonnet | 0.30 | 12.96 | 45.65 | 41.09 |
| GPT-4o | 0.22 | 5.79 | 43.45 | 50.54 |
| Llama 3.2 90B | 0.33 | 5.36 | 39.64 | 54.67 |
| OpenCoder-8B | 0.31 | 5.49 | 37.28 | 56.93 |

- "For code smells, which relate primarily to maintainability, most issues were distributed across the 'MAJOR' and 'MINOR' categories for all models."
- "Claude 3.7 Sonnet generated a markedly higher proportion of 'CRITICAL' code smells (13%) compared to the other models."
- "Llama 3.2 90B and OpenCoder-8B exhibited the highest percentages of 'MINOR' code smells, suggesting their maintainability issues were, on average, of less severe immediate impact."

## Vulnerability severity distribution (Table 8)
**Covers:** Table 8: Vulnerability distribution (% of total vulnerabilities per model)

| LLM Model | BLOCKER | CRITICAL | MAJOR | MINOR |
|---|---|---|---|---|
| Claude Sonnet 4 | 59.57 | 28.37 | 5.67 | 6.38 |
| Claude 3.7 Sonnet | 56.03 | 28.45 | 5.17 | 10.34 |
| GPT-4o | 62.50 | 23.21 | 5.36 | 8.93 |
| Llama 3.2 90B | 70.73 | 22.76 | 1.63 | 4.88 |
| OpenCoder-8B | 64.18 | 26.87 | 1.49 | 7.46 |

- "An important finding from the analysis of vulnerabilities is that all models produced a high percentage of 'BLOCKER' and 'CRITICAL' vulnerabilities."
- "This observation underscores the importance of thorough security scanning for AI-generated code."
- "For example, Llama 3.2 90B generated a high proportion of these issues, with over 70% of its identified vulnerabilities classified as 'BLOCKER'."
- "Similarly, results for OpenCoder-8B and GPT-4o indicated that nearly two-thirds of their detected vulnerabilities were of the highest severity levels."

## Code smell sub-categories and contributing factors (Table 9)
**Covers:** Section 5, Analysis of Code Smells in LLM-Generated Java; Table 9: Sub-categories of code smells and their origins (% of total code smells for model)

| Category | Claude Sonnet 4 (%) | Claude 3.7 Sonnet (%) | GPT-4o (%) | Llama 3.2 90B (%) | OpenCoder-8B (%) | Potential Contributing Factors |
|---|---|---|---|---|---|---|
| Dead / Unused / Redundant code | 14.83 | 17.43 | 26.3 | 34.82 | 42.74 | Requires non-local, project-wide reference analysis. |
| Design / Framework best-practices | 22.26 | 18.58 | 20.81 | 18.84 | 12.45 | Lacks context of project-specific framework conventions. |
| Assignment / Field / Scope visibility | 11.96 | 15.35 | 13.21 | 11.32 | 11.95 | Requires class-wide or non-local scope resolution. |
| Collection / Generics / Param / Type | 13.94 | 11.23 | 9.92 | 9.03 | 7.89 | Requires deep semantic understanding of the API. |
| Regex / Pattern / String / Format | 13.70 | 11.80 | 7.36 | 6.81 | 5.29 | Logical flaws may only be apparent at runtime. |
| Cognitive / Computational complexity | 4.25 | 8.43 | 3.73 | 2.67 | 2.79 | Complexity is a non-local property of the code. |
| Control / Conditional-logic smell | 4.67 | 3.91 | 4.03 | 3.02 | 2.20 | Difficulty in balancing correctness and readability. |
| Deprecated / Obsolete APIs | 2.01 | 2.34 | 2.08 | 2.89 | 4.01 | Requires knowledge of library deprecation roadmaps. |
| Naming / Style / Documentation | 2.69 | 2.50 | 2.84 | 2.16 | 1.89 | Difficulty generalizing from project-specific conventions. |
| Exception-handling smell | 0.05 | 0.08 | 0.06 | 0.02 | 0.06 | Requires analysis of the cross-package dependency graph. |
| Other | 9.64 | 8.33 | 9.64 | 8.41 | 8.72 |  |

- Code smells were the most frequent issue type identified across all evaluated LLMs; they impede maintainability, comprehensibility, and evolvability, contributing to technical debt or later bugs.
- Dead / Unused / Redundant code was prevalent in Llama 3.2 90B (34.82%) and OpenCoder-8B (42.74%), potentially because whole-project reference analysis exceeds a limited context window, yielding syntactically plausible but unreferenced code and codebase bloat.
- Design / Framework best-practices peaked for Claude Sonnet 4 (22.26%), possibly reflecting attempts to handle many edge cases that add logical complexity without specific context; adherence depends on organizational or proprietary conventions underrepresented in training data.
- Assignment / Field / Scope visibility ranged 11–15% per model, since narrowest scope may depend on all class interactions, hard to infer from localized generation.
- Collection / Generics / Parameter / Type issues reflect that generics and type safety across complex interactions require deeper API semantics than current generative models handle.
- Regex / Pattern / String / Format flaws are syntactically valid but logically flawed, revealed only through execution or deeper semantic analysis outside token-by-token generation.
- Cognitive / Computational complexity was notable for Claude 3.7 Sonnet (8.43%), since locally plausible token sequences can accumulate into globally complex methods without an explicit complexity objective.
- Control / Conditional-logic smells arise from difficulty balancing correctness and readability, where complex alternatives still satisfy the immediate generation objective.
- Deprecated / Obsolete APIs, favored via knowledge cut-off or prevalence of older examples, can re-introduce CVE-bearing libraries; the chunk states static analysis must be complemented with SCA scanning of dependencies for known exploits.
- Naming / Style / Documentation conventions vary by team and are hard to generalize from disparate training data; generic exception handling reflects the need for cross-package dependency analysis beyond localized context.
