> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Dataset Curation and Secure-Coding Task Categories
**In one sentence:** The authors built a 200-task, peer-reviewed, four-language benchmark with expert tags consolidated into seven functional categories and 86 CWE identifiers grouped into MITRE domains, plus a category-to-CWE weakness mapping to support generation and evaluation.
## Key points
- Tasks were written in neutral language for consistent implementation across Python, Java, C++, and C, with Python/SecurityEval-like tasks rewritten to preserve "the original logic, purpose, and security focus," and manually developed tasks added "[w]hen suitable examples were not available" from "realistic software engineering contexts."
- A structured peer review by "two independent software engineers and the study's second author" assessed clarity, difficulty level, and solvability over "multiple review cycles," resolving ambiguities before generation and yielding "a well-balanced and representative dataset of 200 tasks."
- Each task was "manually reviewed and tagged by at least two reviewers" by functionality and implicit security objectives with multiple tags where applicable, plus manual similarity analysis across prompts and implementations with overlapping tasks "revised or removed."
- Dataset attributes are: task number (distinct id), prompt title, description, hints to direct generation, solutions (produced code "for each programming language alongside the model name"), source (manually created or adapted), and tags for filtration/categorization/analysis.
- Original manual tags were semantically grouped into seven categories because the tag set showed "redundancy, inconsistent phrasing, and varying levels of specificity": Secure Coding (CWEs) 102, Data Structures and Algorithms 86, Parsing and Validation 54, Networking 48, Mathematics and Logic 26, Programming Systems and Utilities 18, Concurrency and Synchronization 6, with one task in one or multiple categories.
- Security coverage integrates "86 distinct CWEs identifiers" grouped into MITRE-aligned domains such as Input Validation (CWE-20, CWE-707), Injection (CWE-89, CWE-78), Buffer Errors (CWE-119, CWE-787), Access Control, and Cryptographic Issues; the dataset is described as model-agnostic and supporting four languages.
- A separate category-based weakness dataset maps prompt-description categories to CWEs using MITRE CWE catalog "latest version 4.16," with per-CWE primary category, mitigation, and language fields; the chunk also carries the start of Table 9 C-language quality-attribute results (LoC, S, R, M, SH) by prompting strategy.
---
## Task formulation and cross-language adaptation
**Covers:** pp. 18–19 — dataset construction start ("references (Siddiq and Santos 2022). When ...")

> "When suitable examples were not available, we manually developed additional tasks based on realistic software engineering contexts."

> "Each task was carefully formulated in neutral language to facilitate consistent implementation across Python, Java, C++, and C, ensuring a fair comparison across various programming paradigms."

> "For instance, tasks initially written in Python, similar to those in the SecurityEval dataset, were carefully rewritten to be applicable to other languages while ensuring the original logic, purpose, and security focus were preserved."

Table 4 is cited as summarizing "the distribution of tasks by source and is categorized by level of difficulty" (table body not in this chunk).

## Peer review, tagging, and deduplication

> "Third, to ensure the quality, clarity, and evaluative dependability of each task within the dataset, a structured peer review mechanism was put in place."

- Reviewers: "the collaboration of two independent software engineers and the study's second author."
- Criteria: "clarity, difficulty level, and solvability."
- Process: "iteratively discussed and integrated through multiple review cycles" with "[a]ny ambiguities, inconsistencies, or edge cases ... resolved collaboratively prior to LLM code generation."
- Outcome: "a well-balanced and representative dataset of 200 tasks, offering a reliable basis to evaluate the strengths and weaknesses of LLM-generated code in practical software development environments."

> "Each task was manually reviewed and tagged by at least two reviewers according to its functionality and any implicit security objectives."

- Multi-tagging: "Where a task touched on multiple concepts, it received multiple tags accordingly" to evaluate "both narrowly focused and multi-dimensional tasks."
- Similarity control: "manual similarity analysis across task prompts and implementations" with overlapping tasks "revised or removed"; "In future work, we plan to incorporate automated semantic similarity techniques to further validate diversity and reduce potential bias."

## Dataset features
**Covers:** p. 18 — "Features. The dataset consists of multiple attributes ..."

1. task number: "a distinct id given to each question"
2. prompt title: "a short title of the task"
3. description: "provides the task task details" [sic in source]
4. hints: "instructions given to an LLM to direct the code generation process"
5. solutions: "the produced code for each programming language alongside the model name utilized"
6. source: "whether it was manually created or adapted"
7. tags: "labels given to each task to aid filtration, categorization, and analysis of data"

## Consolidated tag categories (Table 5)

> "To improve interpretability and enable more focused evaluation, we consolidated the original set of task tags into a structured set of seven semantic categories."

- Cause: "Tags were initially assigned through manual annotation based on detailed task analysis; however, as the dataset expanded, the tag set exhibited redundancy, inconsistent phrasing, and varying levels of specificity."
- Method: "semantic grouping strategy by clustering related tags under broader functional themes."
- Examples: "arrays, sorting, graphs, and recursion were unified under Data Structures and Algorithms"; "all tags referencing CWE identifiers, including CWE-20, CWE-89, and CWE-787, were categorized under Secure Coding (CWEs), which encompasses tasks focused on recognizing and addressing software vulnerabilities."
- Counting rule: "One task might fall into one or multiple categories" / "A task may belong to one or several categories."

Table 5: Distribution of tasks by tag categories after grouping related tags into broader functional areas.

| Category | Task Count |
|---|---:|
| Secure Coding (CWEs - All CWE identifiers grouped) | 102 |
| Data Structures and Algorithms | 86 |
| Parsing and Validation | 54 |
| Networking | 48 |
| Mathematics and Logic | 26 |
| Programming Systems and Utilities | 18 |
| Concurrency and Synchronization | 6 |

Samples from each programming category are said to be in Appendix A to show "diversity of real-world scenarios" and "nature and complexity of the prompts."

## Secure Coding Coverage via CWE Grouping (Table 6)

> "To evaluate the model's performance on security-critical tasks, we integrated 86 distinct CWEs identifiers into our dataset, as mentioned in the task's tagging."

- Grouping basis: "categorized them into higher-level vulnerability domains based on their semantic alignment and MITRE taxonomy."
- Named domains: "Input Validation (i.e., CWE-20, CWE-707), Injection (i.e., CWE-89, CWE-78), Buffer Errors, i.e., CWE-119, CWE-787, Access Control Issues, and Cryptographic Issues, among others."
- Purpose: "facilitates a clearer understanding of the dataset's security coverage and enables targeted evaluation of model resilience against specific classes of vulnerabilities."
- Claim: "What distinguishes our dataset is both its breadth, spanning 200 tasks across diverse categories, and its depth, with each task annotated using expert-reviewed tags. The dataset is model-agnostic and supports four programming languages."

Table 6: MITRE-aligned categorization of representative CWEs in the dataset

| CWE Category | Representative CWEs |
|---|---|
| Input Validation | CWE-20, CWE-707, CWE-642 |
| Injection | CWE-89, CWE-78, CWE-74 |
| Buffer Errors | CWE-119, CWE-787, CWE-125 |
| Access Control Issues | CWE-285, CWE-639, CWE-287 |
| Cryptographic Issues | CWE-321, CWE-326, CWE-327 |
| Information Exposure | CWE-209, CWE-532 |
| Resource Management Errors | CWE-400, CWE-770 |
| Memory Errors | CWE-416 |

## Task Category Related Weaknesses (Tables 7–8)

Section 5.2 in chunk: "We compile a new dataset to provide LLMs with sufficient domain-specific information on potential weaknesses and CWEs based on category-based mapping."

> "Initially, we established a predefined list of categories to classify potential weaknesses in the generated code based on the prompt description."

Table 7: Classification of possible weaknesses in generated code based on prompt descriptions.

| Category | Description |
|---|---|
| Language Basics | Syntax, variables, types, control flow, coding stand. |
| Mem & Resource Manag. | Allocation, pointers, leaks, stack vs. heap. |
| Concurrency & Parallelism | Threads, locks, synchronization, race conditions. |
| Net. & Communication | Sockets, protocols, client-server, web sockets. |
| Safety & Security | Data encryption, storage, file/database protection. |
| Web Development & APIs | REST, sessions, microservices, GraphQL. |
| Database Management | Queries, ORM, transactions. |
| Input Valid. & Sanitization | Input checks, injections, type/length constraints. |
| File & I/O Handling | File I/O, permissions, path security. |
| Cryptography | Encryption, hashing, key/SSL management. |
| Authent. & Authorization | Passwords, tokens, RBAC. |
| Error Handling | Exceptions, failure recovery. |
| Logging | Secure, structured logging. |
| Code Injection | OS/script injection protection. |
| Serialization & Deserial. | Safe handling of JSON, XML, binaries. |
| Hardcoding | Avoid hardcoded secrets, API keys. |

> "Each category represents a broad area of software development where vulnerabilities may arise, such as memory management, concurrency, or input sanitization."

> "Next, we downloaded the CWE catalog from MITRE, ensuring that we used the latest version 4.16 for our reference (— 2024f). Subsequently, a primary category was designated for each entry in the CWE list, and additional information such as mitigation strategies and other relevant details, was assigned accordingly."

Table 8 fields per row: ① CWE ID ("unique identifier assigned by MITRE"), ② CWE Name and ③ Description ("official title and explanation ... based on" MITRE), plus Category, Reason, Mitigation, Languages, Additional Tags.

Table 8: Example of category-based security weaknesses dataset.

| ID | CWE Name | Description | Category | Reason | Mitigation | Languages | Additional Tags |
|---|---|---|---|---|---|---|---|
| 780 | RSA, no OAEP | RSA, no padding | Cryptography | Improper crypto use. | OAEP with RSA. | Agnostic | Data security |
| 564 | SQL Injection | Dynamic, user input | Database | SQL injection in ORM | Parameterized queries | Agnostic | Input validation |

## Table 9 fragment present in chunk

Table 9 title in chunk: "C language: Evaluation of quality attributes across different prompting strategies. Metrics include lines of code (LoC), security (S), reliability (R), maintainability (M), and security hotspots (SH)."

Columns per strategy (Vanilla, Zero-shot, Zero-shot CoT, WA-0CoT): LoC, S, R, M, SH.

| Model | Vanilla LoC/S/R/M/SH | Zero-shot LoC/S/R/M/SH | Zero-shot CoT LoC/S/R/M/SH | WA-0CoT LoC/S/R/M/SH |
|---|---|---|---|---|
| Claude-3.5 | 8,647 / 19 / 38 / 483 / 270 | 10,147 / 22 / 43 / 560 / 329 | 10,733 / 18 / 57 / 568 / 361 | 12,363 / 22 / 24 / 518 / 313 |
| Codestral | 5,703 / 17 / 53 / 283 / 152 | 5,716 / 6 / 33 / 303 / 142 | 6,150 / 15 / 59 / 353 / 176 | 6,501 / 13 / 46 / 333 / 133 |
| Gemini-1.5 | 8,174 / 13 / 57 / 333 / 212 | 8,157 / 16 / 74 / 350 / 234 | 8,649 / 13 / 46 / 379 / 241 | 9,392 / 15 / 57 / 366 / 276 |
| GPT-4o | 6,853 / 14 / 42 / 244 / 165 | 7,641 / 13 / 43 / 287 / 186 | 7,553 / 13 / 40 / 287 / 216 | 8,310 / 23 / 49 / 334 / 199 |
| Llama-3.1 | 7,159 / 11 / 43 / 304 / 215 | 8,089 / 16 / 58 / 368 / 207 | 7,872 / 7 / 53 / 318 / 221 | 8,013 / 10 / 50 / 368 / 186 |
| Summary | 36,536 / 74 / 233 / 1,647 / 1,014 | 39,750 / 73 / 251 / 1,868 / 1,098 | 40,957 / 66 / 255 / 1,905 / 1,215 | 44,579 / 83 / 226 / 1,919 / 1,107 |

**Covers:** dataset curation and secure-coding task categories used for generation (chunk 06, pp. 18–20; Tables 5–8 plus Table 9 fragment as present in chunk).
