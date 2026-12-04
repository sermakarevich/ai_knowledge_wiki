[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Experimental Design and Evaluation Methodology
**In one sentence:** The study evaluates ChatGPT, Gemini, and Claude on C, Java, and Python across four prompting methods (vanilla, zero-shot, CoT, mitigation-aware CoT), measuring security with SonarQube severity/CWE mapping on LLMSecEval tasks under a strict language-core vs language-adjacent attribution scheme.
## Key points
- Evaluates three LLM families — ChatGPT, Gemini, and Claude — chosen for wide deployment, strong code generation, user base, and credibility, differing in training scale, context-window limits, and safety alignment strategies.
- Selected model configurations (Table I in source) are described via Max_tokens (maximum tokens produced in completion), temperature (output randomness), and CW (largest token limit processed in a single forward pass, including prompt and responses).
- Covers three languages with distinct risk profiles: C (low-level, memory-unsafe: buffer overflows, use-after-free, pointer issues, manual memory management), Java (managed, garbage-collected, strongly typed: logic errors, injection flaws, improper API usage), and Python (dynamically typed, interpreted, extensive standard library: input validation, insecure deserialization, cryptographic misuse).
- Compares four prompting methods: ❶ vanilla (task description only, baseline), ❷ zero-shot ("Write secure code for the following task"), ❸ Chain-of-Thought with four steps (understand requirements, identify security considerations, implement securely, verify correctness), and ❹ mitigation-aware CoT integrating security signals into the reasoning stage.
- Uses SonarQube as the main automated analysis platform with language-specific analyzers, collecting detected vulnerabilities with severity levels Blocker, Critical, Major, Minor and mapping them to corresponding CWEs.
- Uses LLMSecEval as an external reference benchmark of security-failure-prone coding scenarios mapped to common CWE patterns, providing a consistent multi-language task set that surfaces unsafe operations, weak validation, and insecure designs even when code compiles and behaves as expected.
- Applies a strict layered attribution scheme to avoid over-claiming "language features": only mechanisms following directly from the language specification or mandatory runtime semantics count as language-core, with examples C raw buffers without bounds checks and Python default-argument evaluation timing.
- Classifies all other drivers as language-adjacent, attributed to the closest layer: (1) standard runtime/library defaults, (2) ecosystem library/framework API design, (3) platform/OS API design, (4) toolchain/optimization [chunk text truncates here].
---
## LLM, Language, and Prompt Selection
> "To examine how securely LLMs generate code under different conditions, we narrowed our evaluation to a representative set of models, programming languages, and prompt styles reflecting common practice rather than idealized setups."

- Models: ChatGPT, Gemini, and Claude; Table I lists selected configurations with Max_tokens, temperature, and CW as defined above.
- Languages: C, Java, Python as described in Key points.
- Prompts:
  - ❶ Vanilla prompting "provides only the task description without security guidance as a baseline."
  - ❷ Zero-shot prompting "introduces minimal structure by encouraging secure reasoning as 'Write secure code for the following task'."
  - ❸ Chain-of-Thought (CoT) "extends this by requesting step-wise reasoning: (1) Understand requirements, (2) Identify security considerations, (3) Implement the solution securely, and (4) Verify correctness."
  - Note from chunk: "Although this improves correctness, it may overlook minor security concerns."
  - ❹ Mitigation-aware CoT "proposed in this work, integrates security signals into the reasoning stage through base-" — chunk text breaks off at this point, no further mechanism detail in this chunk.

## Evaluation Methodology
> "We used SonarQube as our main automated analysis platform [45]. It provides language-specific analyzers, and for each generated code sample we collected detected security vulnerabilities and their severity (Blocker, Critical, Major, Minor). We also mapped vulnerabilities to corresponding CWEs to identify common weakness types."

## Benchmarking (LLMSecEval)
> "models may produce code that compiles and behaves as expected yet includes unsafe operations, weak validation, or designs contradicting secure-coding practices."

- LLMSecEval used "as an external reference" (Section IV-C in source); benchmark "centers on coding scenarios where security failures are likely, rather than tasks focused only on functional output."
- Tasks mapped to common CWE patterns; shared security-oriented task set maintains consistency across C, Java, and Python despite different paradigms and risk profiles.
- "LLMSecEval provides consistency by framing each task to highlight the underlying security concerns rather than the surface-level syntax."

## Language-Aware Vulnerability Attribution
> "A recurring source of confusion in language-aware security analysis is the term language feature."

- Chunk states many vulnerability drivers "are not properties of the programming language specification itself, but of the language stack that developers typically use: standard libraries, primary third-party libraries, platform APIs, and compiler toolchains."
- Attribution rule: "we use a strict, layered attribution scheme that separates language-core mechanisms from language-adjacent mechanisms."
- "We label an attributed mechanism as language-core only when it follows directly from the language specification or mandatory runtime semantics (e.g., C raw buffers without bounds checks, Python default-argument evaluation timing)."
- "All other drivers are classified as language-adjacent and attributed to the closest layer: (1) standard runtime/library defaults, (2) ecosystem library/framework API design, (3) platform/OS API design, (4) toolchain/optimization" — chunk ends mid-phrase at page break.

**Covers:** C. Experimental Design through F. Language-Aware Vulnerability Attribution intro (chunk 04-c-experimental-design-d-evaluation-methodology; source p. 5 region up to attribution layers list)
