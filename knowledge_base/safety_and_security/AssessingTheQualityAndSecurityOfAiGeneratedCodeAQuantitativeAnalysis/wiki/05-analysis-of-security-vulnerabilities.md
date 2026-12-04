> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Analysis of Security Vulnerabilities
**In one sentence:** LLM-generated Java vulnerabilities stem from systemic failures in non-local taint analysis and semantic understanding of sensitive data, reproduced consistently across models from insecure training patterns, so prompt engineering alone is insufficient and rigorous SAST plus expert human review is essential for sensitive code.
## Key points
- Path-traversal and injection was dominant across all models, accounting for 34.04% of Claude Sonnet 4's vulnerabilities and 33.93% of GPT-4o's, because preventing them requires non-local taint-tracking from input source to sensitive sink.
- Hard-coded credentials were especially prevalent in Llama-family models at 29.85% of OpenCoder-8B's vulnerabilities and 23.58% of Llama 3.2 90B's, because constant password strings are not treated as semantically distinct from benign strings.
- Cryptography misconfiguration was a major weakness, exemplified by 24.82% of Claude Sonnet 4's vulnerabilities, reflecting reproduction of deprecated or weak ciphers and modes from training data.
- XXE, I/O error-handling, certificate-validation, JSON-injection, and unverified JWT signatures all reflect missing non-local or library-specific context, such as multi-file XML parser configuration and up-to-date SSL/TLS and JWT best practices.
- Concrete SonarQube examples confirm the pattern: java:S2095 resource leaks (54 Claude Sonnet 4, 25 GPT-4o, 50 Llama 3.2 90B), java:S6437 hard-coded passwords (20 Claude Sonnet 4, 20 GPT-4o, 29 Llama 3.2 90B), java:S3776 complexity (422 Claude 3.7 Sonnet, 112 GPT-4o), and java:S2094 empty classes (531 GPT-4o, 661 OpenCoder-8B).
- Newer-model gains in functional pass rate (77.04% Claude Sonnet 4 vs 72.46% Claude 3.7 Sonnet) coincided with higher severe-defect shares: BLOCKER bugs 13.71% vs 7.1% and BLOCKER vulnerabilities 59.57% vs 56.03%.
- The consistency of these flaws across diverse LLMs points to training data replicating insecure code as the most plausible origin and to challenges with foresight, planning, and non-local consequences rather than random errors.
---
## Path-traversal and injection
**Covers:** Table 11 vulnerability analysis, Path-Traversal and Injection (p. 15)

| Model | Share of its vulnerabilities |
|---|---|
| Claude Sonnet 4 | 34.04% |
| GPT-4o | 33.93% |

- Described as "a dominant type of vulnerability across all models."
- Mechanism: "Preventing such flaws can require taint-tracking from an input source to a sensitive sink, a form of non-local analysis."
- Failure mode: "The models may generate code that performs a function correctly but does not fully account for how unvalidated user input could manipulate file paths or inject commands."
- Noted as: "This challenge in performing comprehensive data flow analysis is a known security concern [5, 6]."

## Hard-coded credentials
**Covers:** Table 11 vulnerability analysis, Hard-Coded Credentials (p. 15)

| Model | Share of its vulnerabilities |
|---|---|
| OpenCoder-8B | 29.85% |
| Llama 3.2 90B | 23.58% |

- Mechanism: "constant strings can appear benign, and their security-sensitive intent may not be apparent from common patterns in training data."
- Example given: "A password string literal, for example, might not be treated as semantically distinct from any other string, particularly if similar insecure practices are present in the training corpus [3, 4]."

## Cryptography misconfiguration
**Covers:** Table 11 vulnerability analysis, Cryptography Misconfiguration (p. 15)

| Model | Share of its vulnerabilities |
|---|---|
| Claude Sonnet 4 | 24.82% |

- Mechanism: "Secure cryptography often requires precise knowledge of secure versus weak cipher algorithms and modes."
- Cause hypothesized: "LLMs may reproduce patterns involving deprecated or weak cryptographic primitives, possibly because their training data contains such examples and may not reflect the most up-to-date standards."

## XXE, I/O handling, certificates, JSON, and JWT
**Covers:** Table 11 vulnerability analysis, remaining categories (pp. 15–16)

- XML External Entity (XXE): "correct configurations of XML parsers can span multiple files" and "[l]acking full application context of how the parser is configured, an LLM might generate XML parsing code with insecure default settings [22, 23]."
- Inadequate I/O Error-Handling (Security): "Failures to properly handle I/O errors can lead to security issues" and "distinguishing between security-critical and routine operational errors can be a subtle distinction that requires deeper contextual understanding."
- Certificate-Validation Omissions: "Secure SSL/TLS communication typically requires proper certificate validation" and "LLMs may omit these steps, possibly because comprehensive, library-specific SSL/TLS usage patterns are underrepresented or oversimplified in general training data."
- JSON-Injection Risk: "LLMs may fail to respect the trust boundaries implicit in JSON builders or serializers, resulting in insecure constructions when unsanitized user-controlled data is incorporated."
- JWT Signature Not Verified: "Secure handling of JSON Web Tokens (JWT) generally requires verification of the token's signature" and "An LLM might omit this step, possibly because doing so requires adherence to up-to-date, library-specific best practices that may not be current or comprehensively represented in its training data."

## Origin and mitigation
**Covers:** Table 11 synthesis and mitigation conclusion (p. 16)

- "The consistency of these vulnerabilities across different LLMs points to their training data as the most plausible origin."
- "By learning from and replicating insecure code, the models demonstrate an inability to distinguish secure patterns from insecure ones, revealing a critical limitation in the current code generation paradigm."
- "Therefore, while prompt engineering is useful, it is not a sufficient safeguard on its own."
- "To mitigate these risks, applying rigorous security-focused static analysis (SAST) and expert human review to LLM-generated code is essential, particularly when it handles sensitive data or operations."
- Framing claim: "Analysis of the vulnerabilities detailed in Table 11 points to systemic weaknesses related to non-local taint analysis and the semantic understanding of sensitive data."

## Discussion: examples of common SonarQube detections
**Covers:** §8–§8.5, Themes of Deficient Error Handling, Resource Lapses, Security Oversights, Complexity, and Redundant Code (pp. 16–18)

This section "provides concrete examples of common SonarQube detections, building upon the detailed categorization of Code Smells, Bugs, and Vulnerabilities presented in Sections 5, 6, and 7" with focus on "how specific detections may relate to the broader issue categories discussed in those sections, rather than on model-specific prevalence."

| Theme | Illustrative rule | Observation (exact counts) | Interpretation |
|---|---|---|---|
| 8.1 Deficient Error Handling | java:S112 – "Define and throw a dedicated exception instead of using a generic one." | Generic `throw new Exception()` "frequently flagged by SonarQube rule java:S112 and was among the top issues for models like Claude Sonnet 4, GPT-4o, and Llama 3.2 90B." | "may align with the challenge related to exception handling, as discussed in Section 5, which can require a 'cross-package dependency graph analysis'"; generating specific exceptions "involves a broader understanding of an application's error handling strategy and class hierarchy—a level of non-local context that may be challenging for an LLM to infer"; "symptomatic of a tendency of LLMs to lack specificity[add ref?], perhaps in order to avoid hallucinations." |
| 8.2 Resource Management Lapses | java:S2095 – "Use try-with-resources or close this resource in a 'finally' clause." | "recurring Blocker-level bug" with "54 instances for Claude Sonnet 4, 25 for GPT-4o, and 50 for Llama 3.2 90B." | "may be related to the challenge where a resource life-cycle spans many calls"; "An LLM might lack the reasoning capability to consistently plan and track which resources are opened, and therefore fail to ensure its closure on all possible execution paths." |
| 8.3 Critical Security Oversights | java:S6437 – "Revoke and change this password, as it is compromised - i.e., hardcoded password [3]." | "Blocker vulnerability of hardcoded credentials was detected in code generated by all five evaluated LLMs. For instance, 20 instances were found for Claude Sonnet 4, 20 for GPT-4o, and 29 for Llama 3.2 90B." | "This vulnerability arises from the model's indiscriminate handling of string literals"; "does not differentiate between security-sensitive constants, such as passwords or API keys, and benign string values"; "consistent with a model designed to replicate plausible statistical patterns observed in its training data, which often includes insecure examples, rather than performing security-specific semantic analysis." |
| 8.4 Excessive Code Complexity | java:S3776 – "Refactor this method to reduce its Cognitive Complexity." | "notably Claude 3.7 Sonnet (422 instances) and GPT-4o (112 instances)" flagged as "a Critical issue." | "Autoregressive LLMs generate tokens one at a time and are optimized to ensure generated code is locally coherent. Code architecture is of secondary importance during training, and at inference time the accumulating complexity of a given method is not tracked." |
| 8.5 Maintainability and Redundant Code | java:S2094 – "Remove this empty class, write its code or make it an 'interface'." | "frequent Minor code smell" including "GPT-4o (531 instances) and OpenCoder-8B (661 instances)." | "manifestation of the 'Dead / Unused / Redundant code' smell category"; "may be linked to the challenge of performing a 'whole-project reference analysis, not snippet'"; placeholder structures generated "as part of a broader pattern but not subsequently populate them or identify their redundancy." |

- Synthesis quote: "These examples collectively suggest that common SonarQube detections can be indicative of potential systemic weaknesses in current LLM code generation approaches."
- "The consistency of these anti-patterns across diverse LLMs may suggest that they are not merely random errors, but result from patterns learned from training data, or from challenges in translating high-level requirements into robust and maintainable code."
- "These thematic groupings suggest that LLMs may face challenges with aspects of software engineering that involve foresight, strategic planning, and an understanding of non-local consequences—qualities often associated with the engineering discipline in software development."

## Case study: model evolution and defect severity
**Covers:** §9–§9.1, Performance Benchmarks and Defect Severity (p. 18)

| Measure | Claude 3.7 Sonnet (older) | Claude Sonnet 4 (newer) |
|---|---|---|
| Task pass rate | 72.46% | 77.04% |
| BLOCKER share of bugs | 7.1% | 13.71% |
| BLOCKER share of vulnerabilities | 56.03% | 59.57% |

- Purpose: "To directly address whether an improvement in a model's functional performance correlates with an improvement in code quality (RQ4), this section presents a case study comparing two models from different generations."
- Finding: "while benchmark performance can improve, the nature and severity of certain flaws might increase."
- "Improved Functional Performance: The newer model, Claude Sonnet 4, achieved a higher benchmark score by passing 77.04% of tasks, compared to the older model's 72.46%."
- "Increased Bug Severity: ... The proportion of 'BLOCKER' bugs nearly doubled in Claude Sonnet 4, increasing to 13.71% from Claude 3.7 Sonnet's 7.1%."
- "Increased Vulnerability Severity: ... The proportion of 'BLOCKER' vulnerabilities rose from 56.03% in the older model to 59.57% in the newer model, suggesting that when the newer model introduced a vulnerability, it had a higher probability of being of the highest severity."

**Covers:** Table 11 vulnerability analysis (pp. 15–16) through §8.1–§8.5 concrete SonarQube examples and §9–§9.1 model-evolution case study as contained in the chunk.
