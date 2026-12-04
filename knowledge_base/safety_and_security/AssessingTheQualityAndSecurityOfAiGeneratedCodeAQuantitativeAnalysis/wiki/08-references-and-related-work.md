[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References and Related Work
**In one sentence:** This chunk is the paper's References section (pp. 25–27), listing cited prior work [1]–[23] on LLM code evaluation, SonarQube/CWE/OWASP standards, evaluated models, benchmarks, and complexity and technical-debt foundations.
## Key points
- The chunk contains only references [1]–[23] on pages 25–27, with no new findings, numbers, or argument beyond the citations themselves.
- Foundational LLM-for-code citations include Chen et al. "Evaluating large language models trained on code" (2021, https://arxiv.org/abs/2107.03374) [1], Fan et al. "Large language models for software engineering: Survey and open problems" (2023) [13], and Dora et al. on hidden risks of LLM-generated web application code (2025) [12].
- Analysis and security standards cited are SonarSource SonarQube Cloud Documentation (2024) [2], CWE-798 hard-coded credentials [3], CWE-22 path traversal [5], CWE-611 XXE [22], and OWASP Top 10:2021 [21] plus A01 Broken Access Control [6], A05 Security Misconfiguration [23], and A07 Identification and Authentication Failures [4].
- Evaluated-model and tooling references name Anthropic Claude 3.7 Sonnet and Claude Code (Feb 2025) [7], GPT-4o System Card arXiv:2405.07124 (May 2024) [8], Meta Llama 3.2 model card for Llama-3.2-90B-Vision-Instruct (Sep 2024) [9], and GitHub Copilot update (Feb 2023, accessed Aug 7, 2025) [14].
- Benchmark references are Cassano et al. MultiPL-E in IEEE TSE vol. 49 no. 11 pp. 4836–4855 (2023) [15], Feng et al. ComplexCodeEval at ASE '24 pp. 1895–1906 (Oct. 2024) [16], and Huang et al. OpenCoder cookbook (2025) [17].
- Quality-measurement foundations cited are McCabe "A complexity measure" in IEEE TSE vol. SE-2 no. 4 pp. 308–320 (1976) [18], Campbell "Cognitive complexity" (SonarSource, 2018) [19], Fowler Refactoring (Addison-Wesley, 1999) [20], and Martini & Bosch on technical debt at TechDebt '15 pp. 1–8 (2015) [10] plus Behutiye et al. on technical debt in agile in J. Systems and Software vol. 217 p. 112166 (2024) [11].
---
## LLM code evaluation and survey literature
**Covers:** pp. 25–26, refs [1], [12]–[13]

| # | Citation as given |
|---|---|
| [1] | M. Chen et al., "Evaluating large language models trained on code." https://arxiv.org/abs/2107.03374, 2021. |
| [12] | S. Dora, D. Lunkad, N. Aslam, S. Venkatesan, and S. K. Shukla, "The hidden risks of llm-generated web application code: A security-centric evaluation of code generation capabilities in large language models," 2025. |
| [13] | A. Fan et al., "Large language models for software engineering: Survey and open problems," 2023. |

## Analysis tooling, CWE, and OWASP standards
**Covers:** pp. 25–26, refs [2]–[6], [21]–[23]

| # | Citation as given |
|---|---|
| [2] | SonarSource SA, "SonarQube Cloud Documentation." https://docs.sonarsource.com/sonarqube-cloud/, 2024. |
| [3] | The MITRE Corporation, "CWE-798: Use of Hard-coded Credentials." https://cwe.mitre.org/data/definitions/798.html, 2024. |
| [4] | OWASP, "A07:2021-Identification and Authentication Failures." https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/, 2021. |
| [5] | The MITRE Corporation, "CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')." https://cwe.mitre.org/data/definitions/22.html, 2024. |
| [6] | OWASP, "A01:2021-Broken Access Control." https://owasp.org/Top10/A01_2021-Broken_Access_Control/, 2021. |
| [21] | OWASP, "OWASP Top 10:2021." https://owasp.org/Top10/, 2021. |
| [22] | The MITRE Corporation, "CWE-611: Improper Restriction of XML External Entity Reference." https://cwe.mitre.org/data/definitions/611.html, 2024. |
| [23] | OWASP, "A05:2021-Security Misconfiguration." https://owasp.org/Top10/A05_2021-Security_Misconfiguration/, 2021. |

## Evaluated models and assistants
**Covers:** pp. 25–26, refs [7]–[9], [14]

| # | Citation as given |
|---|---|
| [7] | Anthropic, "Claude 3.7 sonnet and claude code." https://www.anthropic.com/news/claude-3-7-sonnet, Feb 2025. |
| [8] | J. Abrams, A. Ahuja, S. Akkalyoncu, and et al., "GPT-4o System Card," arXiv preprint arXiv:2405.07124, May 2024. |
| [9] | Meta, "Llama 3.2 model card." https://huggingface.co/meta-llama/Llama-3.2-90B-Vision-Instruct, Sep 2024. |
| [14] | S. Zhao, "Github copilot now has a better ai model and new capabilities." https://github.blog/2023-02-14-github-copilot-now-has-a-better-ai-model-and-new-capabilities/, Feb 2023. Accessed on August 7, 2025. |

## Benchmarks for code generation
**Covers:** p. 26, refs [15]–[17]

| # | Citation as given |
|---|---|
| [15] | F. Cassano et al., "MultiPL-E: A Scalable and Polyglot Approach to Benchmarking Neural Code Generation," IEEE Transactions on Software Engineering, vol. 49, no. 11, pp. 4836–4855, 2023. |
| [16] | J. Feng et al., "Complexcodeeval: A benchmark for evaluating large code models on more complex code," in Proceedings of the 39th IEEE/ACM International Conference on Automated Software Engineering, ASE '24, p. 1895–1906, ACM, Oct. 2024. |
| [17] | S. Huang et al., "Opencoder: The open cookbook for top-tier code large language models," 2025. |

## Complexity, refactoring, and technical debt
**Covers:** p. 26, refs [10]–[11], [18]–[20]

| # | Citation as given |
|---|---|
| [10] | A. Martini and J. Bosch, "Towards a definition of technical debt," in Proceedings of the 8th International Workshop on Technical Debt (TechDebt '15), pp. 1–8, IEEE, 2015. |
| [11] | W. N. Behutiye, P. Rodriguez, M. Oivo, and A. Tosun, "Analyzing the concept of technical debt in the context of agile software development: A systematic literature review," Journal of Systems and Software, vol. 217, p. 112166, 2024. |
| [18] | T. J. McCabe, "A complexity measure," IEEE Transactions on Software Engineering, vol. SE-2, no. 4, pp. 308–320, 1976. |
| [19] | G. A. Campbell, "Cognitive complexity: A new way of measuring understandability." https://www.sonarsource.com/docs/CognitiveComplexity.pdf, 2018. |
| [20] | M. Fowler, Refactoring: Improving the Design of Existing Code. Addison-Wesley Professional, 1999. |

**Covers:** pp. 25–27, refs [1]–[23]
