> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Methodology: Code Generation and Static Analysis
**In one sentence:** Five LLMs generated compilable Java for all 4,442 benchmark tasks and were evaluated by MultiPL-E Pass@1 plus SonarQube SonarWay (~550 rules), showing that even functionally passing code averages 1.45–2.11 static-analysis issues per passing task with a consistent ~90–93% code smells / 5–8% bugs / ~2% vulnerabilities split.
## Key points
- Three-phase methodology: (1) each of five LLMs prompted to generate compilable Java for all 4,442 problems, (2) functional evaluation via Pass@1 on the two MultiPL-E benchmarks, (3) cross-model static analysis of each Java file with SonarQube default SonarWay (~550 rules) for bugs, vulnerabilities, and code smells.
- Scale extremes: Claude Sonnet 4 produced the most code at 370,816 LOC with 81,667 cyclomatic and 47,649 cognitive complexity, while OpenCoder-8B produced the most concise at 120,288 LOC with 18,850 cyclomatic and 13,965 cognitive complexity.
- Comment density varied widely from 16.40% for Claude 3.7 Sonnet (56,459 comment lines) down to 4.40% for GPT-4o (9,692) and 5.10% for Claude Sonnet 4 (20,051).
- Functional leaders still carry defects: Claude Sonnet 4 had the highest pass rate at 77.04% but averaged 2.11 issues per passing task (7,225 issues), while OpenCoder-8B had the lowest pass rate at 60.43% but the lowest 1.45 issues per passing task (3,903 issues).
- Passing does not mean clean: every passing task still averaged 1.45 issues (OpenCoder-8B) to 1.77 (GPT-4o) to 2.11 (Claude Sonnet 4), so relying solely on functional benchmarks is insufficient and may hide maintainability/reliability risks.
- Issue density inverts the totals ranking: per KLOC, Claude Sonnet 4 is lowest at 19.48 and OpenCoder-8B highest at 32.45, showing a larger code volume can yield more total issues with comparatively reasonable per-line quality.
- Issue-type mix is systemic across models: ~90–93% code smells, 5–8% bugs, ~2% vulnerabilities, with per-KLOC bug density 1.14–2.05, vulnerability density 0.38–0.62, and smell density 17.96–29.84 — meaning all models produced all three defect types.
---
## 3.3 Methodology: three-phase process
**Covers:** Section 3.3 (pp. 5–6)

The chunk states:

> "Our methodology involved a three-phase process:"
> - "Code Generation: Each of the five LLMs was prompted to generate compilable Java solutions for all 4,442 benchmark problems. The primary objective was to obtain functional and compilable code to serve as the input for the subsequent quality assessment."
> - "Functional Performance Evaluation: The code generated for problems from the two MultiPL-E benchmarks was executed against the provided test suites to measure functional performance. This performance was quantified by Pass@1 rate of unit tests."
> - "Cross-Model Static Analysis: Each generated Java file was then analyzed using SonarQube [2]. The full default SonarWay Java ruleset, consisting of approximately 550 rules designed to be broadly suitable for most projects, was applied to detect various categories of software issues, including bugs, security vulnerabilities, and code smells."

Purpose quoted verbatim:

> "This design enabled a detailed examination of not only whether LLMs could solve coding problems but also how well they did so from a quality and security perspective."

And for cross-model comparison:

> "This allowed us to compare the distribution and prevalence of issues across models, identify shared weaknesses, and characterize the quality of AI-generated code."

## 4.1 Volumetric and structural characteristics
**Covers:** Section 4–4.1, Table 1 (4,442 tasks)

Context sentence quoted:

> "The five LLMs exhibited notable differences in the volume and complexity of the Java code they generated."

Table 1: Comparative code generation metrics across LLMs (4,442 Tasks):

| LLM Model | LOC | Statements | Functions | Classes | Files | Comment Lines | Comments (%) | Cyclomatic Complexity | Cognitive Complexity |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Claude Sonnet 4 | 370,816 | 148,932 | 46,235 | 12,832 | 4,442 | 20,051 | 5.10% | 81,667 | 47,649 |
| Claude 3.7 Sonnet | 288,126 | 116,433 | 27,496 | 10,649 | 4,442 | 56,459 | 16.40% | 55,485 | 42,220 |
| GPT-4o | 209,994 | 83,466 | 24,309 | 10,475 | 4,442 | 9,692 | 4.40% | 44,387 | 26,450 |
| Llama 3.2 90B | 196,927 | 75,368 | 22,694 | 8,996 | 4,442 | 15,514 | 7.30% | 37,948 | 20,811 |
| OpenCoder-8B | 120,288 | 41,510 | 8,338 | 5,530 | 4,442 | 13,165 | 9.90% | 18,850 | 13,965 |

Interpretation quoted:

> "Claude Sonnet 4 produced the most code (370,816 LOC) with the highest cumulative Cyclomatic Complexity (81,667) [18] and Cognitive Complexity (47,649) [19]. In contrast, OpenCoder-8B generated the most concise code (120,288 LOC) with the lowest complexity scores (18,850 Cyclomatic Complexity and 13,965 Cognitive Complexity). Comment density also varied widely, from Claude 3.7 Sonnet's high of 16.4% to GPT-4o's 4.4% and Claude Sonnet 4's 5.1%."

> "The variance in structural metrics suggests that the choice of an LLM has significant consequences for a project's long-term maintainability, irrespective of the model's functional performance."

> "LLM-generated code is not a monolithic entity, and development teams should adopt model selection and code review strategies that account for these structural differences."

## 4.2 Functional Performance and Overall Code Quality
**Covers:** Section 4.2, Table 2 (4,442 tasks)

Method quoted:

> "This study measured functional performance using the test pass rates from the MultiPL-E benchmarks, while static analysis was conducted on the code generated for all 4,442 tasks."

Table 2: LLM Performance: Test Pass Rates and SonarQube Issue Rates (4,442 Tasks):

| LLM Model | Passing tests % | SonarQube Discovered Issues | Issues per passing task |
|---|---:|---:|---:|
| Claude Sonnet 4 | 77.04 | 7,225 | 2.11 |
| Claude 3.7 Sonnet | 72.46 | 6,576 | 2.04 |
| GPT-4o | 69.67 | 5,476 | 1.77 |
| Llama 3.2 90B | 61.47 | 5,159 | 1.89 |
| OpenCoder-8B | 60.43 | 3,903 | 1.45 |

Findings quoted:

> "Claude Sonnet 4 demonstrated the highest test pass rate at 77.04%, while OpenCoder-8B exhibited the lowest at 60.43%."

> "OpenCoder-8B, despite its lower pass rate, presented the lowest number of issues per passing task (1.45). In contrast, Claude Sonnet 4, the top performer on pass rate, averaged 2.11 issues per passing task."

> "A key observation is that even when LLM-generated code passes functional performance benchmarks, it is not free of underlying quality defects. For every task that OpenCoder-8B completed successfully, it still averaged 1.45 static analysis issues; similarly, GPT-4o averaged 1.77 issues per passing task."

> "The consistent presence of quality issues in functionally correct code suggests that relying solely on functional performance benchmarks to evaluate LLM-generated code is insufficient and may introduce hidden risks."

Paradox quoted:

> "This highlights a potential paradox: as models become more capable, they may generate more sophisticated solutions that, while functionally robust, introduce a larger surface area for defects, leading to a greater number of static analysis findings."

## 4.3 Overall issue density and distribution by type and severity
**Covers:** Section 4.3, Tables 3–5 (4,442 tasks)

Table 3: Overall code quality defect metrics per LLM (4,442 Tasks):

| LLM Model | SonarQube Discovered Issues | LOC | Issues per KLOC | Issues per Passing Task |
|---|---:|---:|---:|---:|
| Claude Sonnet 4 | 7,225 | 370,816 | 19.48 | 2.11 |
| Claude 3.7 Sonnet | 6,576 | 288,126 | 22.82 | 2.04 |
| GPT-4o | 5,476 | 209,994 | 26.08 | 1.77 |
| Llama 3.2 90B | 5,159 | 196,927 | 26.20 | 1.89 |
| OpenCoder-8B | 3,903 | 120,288 | 32.45 | 1.45 |

Density finding quoted:

> "Issue density, measured as issues per thousand lines of code (KLOC), ranged from 19.48 for Claude Sonnet 4 to 32.45 for OpenCoder-8B."

> "A model that generates a larger volume of code might exhibit a higher total number of issues, even if its per-line quality is comparatively reasonable."

Table 4: Distribution of issue types by LLM (absolute counts and percentage of total issues per model):

| LLM Model | Total Bugs | % Bugs | Total Vulnerabilities | % Vulnerabilities | Total Code Smells | % Code Smells |
|---|---:|---:|---:|---:|---:|---:|
| Claude Sonnet 4 | 423 | 5.85% | 141 | 1.95% | 6,661 | 92.19% |
| Claude 3.7 Sonnet | 352 | 5.35% | 116 | 1.76% | 6,108 | 92.88% |
| GPT-4o | 406 | 7.41% | 112 | 2.05% | 4,958 | 90.54% |
| Llama 3.2 90B | 398 | 7.71% | 123 | 2.38% | 4,638 | 89.90% |
| OpenCoder-8B | 247 | 6.33% | 67 | 1.72% | 3,589 | 91.95% |

Similarity finding quoted:

> "A key observation from the data is the striking similarity in the distribution of issue types across all evaluated models."

> "each model produced a comparable mix of defects: approximately 90-93% code smells, 5-8% bugs, and around 2% security vulnerabilities (as shown in Table 4)."

> "A defect rate that includes a 5-8% chance of being a bug and a ≈2% chance of being a security vulnerability is significant."

> "LLM-generated code, even when it passes functional performance tests, is not immediately suitable for production environments. It highlights the critical need for rigorous static analysis and expert human review to identify and remediate these underlying quality and security issues before deployment, thereby preventing the accumulation of technical debt and security risks."

Table 5: Issue density by type and LLM (per KLOC):

| LLM Model | Bug Density (Bugs/KLOC) | Vulnerability Density (Vuln./KLOC) | Code Smell Density (Smells/KLOC) |
|---|---:|---:|---:|
| Claude Sonnet 4 | 1.14 | 0.38 | 17.96 |
| Claude 3.7 Sonnet | 1.22 | 0.40 | 21.20 |
| GPT-4o | 1.93 | 0.53 | 23.61 |
| Llama 3.2 90B | 2.02 | 0.62 | 23.55 |
| OpenCoder-8B | 2.05 | 0.56 | 29.84 |

Generality quoted:

> "Despite variations in density, all evaluated models produced all three types of issues: bugs, vulnerabilities, and code smells."

## 4.4 Issue severity distribution (opening only in this chunk)
**Covers:** Section 4.4 opening line

The chunk ends with only the opening framing, carried to the next chunk:

> "This section analyzes the proportional distribution of severity levels (Blocker, Critical, Major, Minor) within each issue type to provide insight into the potential impact of the defects generated by the models. Table 6 shows the severity distribution for bugs."
