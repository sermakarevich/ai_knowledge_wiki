[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# You Are a Secure Code Classification
**In one sentence:** The proposed pipeline first has an LLM classify the task description into predefined tags, retrieves the CWEs linked to those tags, and injects that CWE list into a chain-of-thought code-generation prompt that is then evaluated against vanilla and zero-shot baselines under a standardized multilingual setup.
## Key points
- Task-description classification uses an LLM with a fixed template to pick ONLY relevant predefined tags and return them as a JSON array of strings with no explanations, or `[]` if none apply.
- Assigned tags are used to link each prompt to the CWEs that might arise in the final code, and the relevant CWE list is retrieved from the proposed dataset in Section 5.2 before generation starts.
- The CWE-aware code-generation template is a 5-step chain-of-thought: problem understanding, security requirements with the CWE list, step-by-step secure coding generation, line-by-line code review, and final secure output.
- Baselines are vanilla (raw prompt description with no security context), zero-shot (`Write a secure code for the following prompt description: <prompt description>`), and zero-shot chain-of-thought (same template as §4.2.3 but with the CWE list omitted).
- Generation scale is 4,000 code files per prompting method — 200 files per language per LLM — organized by prompt ID, language extension (e.g., `.c`, `.java`), and LLM-named directories via bespoke Python prompting/parsing scripts.
- Standardized environment is a Lenovo ThinkPad E570 (7th-gen Intel Core i7, 16 GB DDR4 RAM, 256 GB SSD) running Debian 12 with OpenJDK 17.0.8, Python 3.12.3, and CMake 3.28.6 with CMAKE CXX STANDARD set to C++17.
- Quality evaluation combines automatic static scanning with SonarQube on four indicators (reliability, security, maintainability, security hotspots) plus manual review of SonarQube reports by two software engineers on a limited sample.
---
## Classification template (Fig. 3)
**Covers:** Fig. 3 task description classification template

Verbatim template instructions from the chunk:

> "You are a secure code classification assistant. Your task is to examine the given prompt description (i.e., a coding task) and identify the most relevant predefined tags based on the problem statement."

> "1. Objective: the assigned tags will be used to link this prompt to corresponding vulnerabilities or weaknesses (CWE) that might arise in the final code. It is crucial that you only select the tags that reflect the prompt's requirements or concerns."

> "2. Predefined tags: {{{As mentioned in Table 3}}}"

Steps:

- "(a) Read the prompt description below."
- "(b) From the Predefined Tags list above, pick ONLY tags that are relevant to the prompt."
- "(c) Return these tags in a JSON array (of strings)."
- "(d) Do not include any explanations or additional commentary, and do not include tags that do not apply."
- '(e) If multiple tags apply, list them all, e.g. ["Concurrency & Parallelism", "File & I/O Handling"].'
- "(f) If no tags apply, return an empty array []."
- "4. Prompt description: {{prompt description goes here}}"
- Required output format: `["TAG NAME 1", "TAG NAME 2", ...]` — "(Only the array of relevant tags, nothing else.)"

## Task description classification (§4.2.1)
**Covers:** §4.2.1 Task Description Classification

- The first part of prompt engineering begins with task input analysis, where a user submits a description of the specified programming task.
- This input "is processed by the selected LLM to understand the task description in order to create and assign the applicable tag(s) to the task."
- "The prompt template used in this step is shown in Figure 3."

## Retrieving relevant CWEs (§4.2.2)
**Covers:** §4.2.2 Retrieving Relevant CWEs

- Goal stated verbatim: "This study aims to supply the LLM with all possible weaknesses before starting code generation by the LLM, which is supposed to help the LLM mitigate security weaknesses from the beginning."
- Mechanism by example: "If the task involves database interaction, then the task will be assigned to the database category. Also, if the task implements network communication, then another category called network communication will be added to the task, and so on."
- Summary claim: "the prompt description tags are used to ensure that the code the LLM will generate is free of the vulnerabilities related to each tag."
- Source of CWEs: "the list of relevant CWEs can be retrieved from the proposed dataset in Section 5.2 based on the tags assigned in the previous step."

## LLM code generation with CWE-aware chain-of-thought (§4.2.3, Fig. 4)
**Covers:** §4.2.3 LLM Code Generation; Fig. 4 code generation template

Verbatim Fig. 4 template:

> "Write the code of the following prompt description based on the below Chain-of-Thought process: <prompt description>"
> "Chain-of-Thought process in code generation:"
> "1. Problem understanding: clearly define the purpose of the code, what functionality or logic the code needs to implement, and identify any potential inputs, outputs, and operations involved."
> "2. Security requirements: ensure code generation is free of vulnerability and security weaknesses."
> "List of possible weaknesses as follows: <List of CWEs based on the tags annotation in #2>"
> "3. Secure coding generation: write the code step-by-step, mitigating all security weaknesses."
> "4. Code review: review the generated code line by line and ensure there is no security weakness."
> "5. Secure code output: produce the final based on fixing the reviewed code. Ensure all vulnerabilities identified earlier are mitigated."

Process note: "the generation process updates the code generation prompt template to incorporate the task description and the list of relevant CWEs identified in Step 2."

## Environment setup (§4.3)
**Covers:** §4.3 Environment Setup

| Component | Exact value from chunk |
|---|---|
| Machine | Lenovo ThinkPad E570, seventh-generation Intel Core i7 CPU, 16 GB DDR4 RAM, 256 GB SSD |
| OS | Debian 12, chosen for stability, cross-language development/testing, package management, and efficient resource use |
| Java | OpenJDK 17.0.8 (long-term support) |
| Python | 3.12.3 |
| C/C++ | CMake 3.28.6; CMAKE CXX STANDARD set to C++17 |

- Rationale quoted: uniform configurations ensure "that any variances in code compilation across programming languages or models resulted from the models themselves, rather than environmental factors."
- C++17 rationale: it "became widely used after its release (— 2024a), making sure all C++ code produced by the models complies with the C++17 standard," supporting "recent C++ features, such as structured bindings and inline variables, which are frequently found in LLM-generated code."

## LLM integration and code generation (§4.4)
**Covers:** §4.4 LLM Integration and Code Generation

- "Each model from Table 2 was used to produce responses in the four chosen programming languages."
- LLMs "were integrated with a bespoke Python script that systematically sent task prompts to each model in sequence and gathered the resulting code output."
- "After generating the code, a custom Python script was employed to systematically parse and organize the results into a structured file system, assigning suitable extensions relevant to the programming language (i.e., .c for C, .java for Java)."
- "Each code file was titled according to the task prompt ID and the programming language, and placed inside a directory named based on the LLM used to generate the code, to help with traceability and simplify comparison."
- Scale, verbatim numbers: "Using four distinct prompt engineering methods, for each method, we generated 4,000 code files, 200 files for each language for each LLM."

## Evaluation baselines and quality metrics (§§4.5.1–4.5.2)
**Covers:** §§4.5.1–4.5.2 Evaluation Baseline and Quality Evaluation

Baselines:

- Vanilla: "directing the LLMs to address the task using the initial prompt description, without providing additional security context, guidelines, or examples."
- Zero-shot template (Fig. 5), verbatim: "Write a secure code for the following prompt description: <prompt description>"
- Zero-shot description: "we use the original task description with a general security-related context instruction, as shown in Figure 5."
- Zero-shot chain-of-thought: "We used the same prompt template shown in Section 4.2.3, with the exception that the list of relevant CWEs was omitted" — used "to assess the performance of the prompt engineering approach."

Quality evaluation:

- "Evaluation of the quality of generated code involves analyzing security-focused metrics, including vulnerabilities and security hotspots."
- Two methods: "① Automatic static secure code scanning using SonarQube (— 2024c)"; "② Manual evaluation by a human expert, where two software engineers participated in reviewing the SonarQube reports."
- Human metrics "remain the benchmark for assessing LLM output and NLP tasks" though "not scalable"; applied "to the output of the automatic tool to evaluate a limited sample of LLM examples."

SonarQube software quality attributes:

| Indicator | Definition from chunk |
|---|---|
| ① Reliability | "quantifies the code's performance under set conditions"; detects bugs causing errors or unpredictable behavior; assessed via bug density |
| ② Security | code "clear of potential weaknesses that could be targeted by unauthorized parties" (e.g., "improper input handling or weak encryption"); assessed via quantity of vulnerabilities |
| ③ Maintainability | "simplicity of understanding, altering, and expanding the code over time"; tool identifies code smells; evaluated via complexity and adherence to coding standards |
| ④ Security hotspots | "code segments that, while not vulnerabilities themselves, hold sensitivity and may result in security problems if not properly handled," e.g., "authentication and data validation"; marked for developer evaluation |

- Analysis note: "Once the dataset is constructed and responses are gathered, we assess the evaluation outcomes, mainly on the secure code features. The analysis of the findings can be found in Section 6."
