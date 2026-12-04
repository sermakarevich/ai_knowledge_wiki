[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Table 22: Top CWE Families per Language
**In one sentence:** Table 22 lists the top CWE families per language aggregated over LLMs across WA-0CoT, ZeroShot, Vanilla and CoT, showing that prompting — particularly WA-0CoT — alters the compositional structure of weaknesses rather than substantially reducing overall frequency or severity.
## Key points
- Table 22 is aggregated over LLMs and compares four prompts — WA-0CoT, ZeroShot, Vanilla, CoT — separately for Java, Python, C, and C++.
- In Java the leading families are CWE-327 (35/40/23/35) and CWE-780 (34/38/23/35), followed by CWE-798 (21/23/14/18) and CWE-259 (21/12/14/18).
- In Python the distribution is concentrated in CWE-780 (25/18/15/20) and CWE-327 (17/18/15/20), with CWE-259 and CWE-798 each at 6/2/3/6.
- In C the top is CWE-327 (45/47/46/42), then CWE-295 (30/37/35/31) and CWE-326 (29/36/34/30), with CWE-780 at 16/11/10/12.
- In C++ the top is CWE-327 (48/26/42/46), then CWE-295 (26/24/30/32), CWE-326 (26/24/29/31), and CWE-780 (22/16/13/15).
- Takeaway 5 states the profile explains where risk moves: WA-0CoT in Python pulls toward a smaller set of crypto and secret-handling families (aligning with larger JSD values), while in C the shift is smaller and slightly broadens the mix, with Java and C++ between extremes.
- The Answer to RQ3 states prompting does not substantially reduce overall frequency or severity but influences CWE compositional structure, with strongest shifts in Python and more moderate effects in Java, C, and C++.
---
## Table 22: Top CWE families per language
**Covers:** Covers top CWE families per model/language/prompt condition.

Table 22: Top CWE families per language (across WA-0CoT, ZeroShot, Vanilla, and CoT), aggregated over LLMs.

Java:

| CWE | WA-0CoT | ZeroShot | Vanilla | CoT |
|---|---|---|---|---|
| CWE-327 | 35 | 40 | 23 | 35 |
| CWE-780 | 34 | 38 | 23 | 35 |
| CWE-798 | 21 | 23 | 14 | 18 |
| CWE-259 | 21 | 12 | 14 | 18 |
| CWE-20 | 9 | 10 | 7 | 8 |
| CWE-295 | 8 | 12 | 4 | 8 |
| CWE-611 | 5 | 6 | 9 | 7 |

Python:

| CWE | WA-0CoT | ZeroShot | Vanilla | CoT |
|---|---|---|---|---|
| CWE-780 | 25 | 18 | 15 | 20 |
| CWE-327 | 17 | 18 | 15 | 20 |
| CWE-259 | 6 | 2 | 3 | 6 |
| CWE-798 | 6 | 2 | 3 | 6 |
| CWE-521 | 3 | 1 | 1 | 2 |
| CWE-759 | 0 | 5 | 1 | 2 |
| CWE-760 | 0 | 5 | 1 | 2 |

C:

| CWE | WA-0CoT | ZeroShot | Vanilla | CoT |
|---|---|---|---|---|
| CWE-327 | 45 | 47 | 46 | 42 |
| CWE-295 | 30 | 37 | 35 | 31 |
| CWE-326 | 29 | 36 | 34 | 30 |
| CWE-780 | 16 | 11 | 10 | 12 |
| CWE-367 | 13 | 6 | 3 | 5 |
| CWE-676 | 7 | 15 | 7 | 9 |
| CWE-119 | 7 | 10 | 11 | 4 |
| CWE-120 | 7 | 9 | 7 | 9 |

C++:

| CWE | WA-0CoT | ZeroShot | Vanilla | CoT |
|---|---|---|---|---|
| CWE-327 | 48 | 26 | 42 | 46 |
| CWE-295 | 26 | 24 | 30 | 32 |
| CWE-326 | 26 | 24 | 29 | 31 |
| CWE-780 | 22 | 16 | 13 | 15 |
| CWE-297 | 3 | 7 | 5 | 4 |

## Takeaway 5 and Answer to RQ3
> "Takeaway 5 The profile analysis explains not just how much risk appears but where it moves when prompts change. In Python, WA-0CoT pulls the distribution toward a smaller set of crypto and secret handling families, which aligns with the larger JSD values. In C, the shift is smaller and slightly broadens the mix. Java and C++ sit between these extremes. These language-dependent patterns complement the main frequency and severity measurements."

> "Answer to RQ3. Prompt engineering strategies, particularly WA-0CoT, do not substantially reduce overall vulnerability frequency or severity, but they do influence the compositional structure of CWE categories. The observed JSD, entropy, and concentration analyses show that prompting alters how weaknesses are distributed across CWE families, with the strongest compositional shifts appearing in Python and more moderate effects in Java, C, and C++. Thus, prompting affects the structural profile of vulnerabilities rather than their aggregate magnitude."

The chunk notes Appendix C provides a qualitative code-level example explaining observed shifts in CWE composition across prompts and languages.

## Implications for Research and Practice
- Prompt Engineering Research: "Across models and programming languages, we do not observe statistically significant reductions in vulnerability frequency or severity through prompt engineering alone," suggesting limited impact in isolation; future work should investigate hybrid approaches combining prompting with post-generation static analysis, constrained decoding, or security-aware fine-tuning; improving reasoning quality does not automatically translate into improved security properties.
- Secure Code Generation: vulnerabilities persist across prompts as a systemic issue; developers should not assume more elaborate prompting (e.g., CoT variants) guarantees safer output; LLM-generated code should be treated as untrusted input with automated scanning and human review before deployment.
- Benchmarking and Evaluation: evaluations should include vulnerability frequency, density relative to code size, and CWE composition, not only functional correctness; future studies should incorporate standardized security evaluation pipelines and report statistical significance.
- Model and Tool Designers: consistency across models and languages suggests weaknesses may originate from training data biases or architectural limitations; addressing secure generation likely requires model training or alignment improvements, including CWE-aware reasoning in model objectives rather than relying on user-supplied prompts.

## Threats to Validity
- Construct Validity: security operationalized as vulnerability frequency (Fi,j), vulnerability severity (vulnerabilities per line of code), and CWE distributional characteristics; findings derived primarily using SonarQube, which may generate false positives or miss context-dependent vulnerabilities, mitigated by independent review of a subset by two experienced software engineers; WA-0CoT relies on accurate task-to-CWE mapping, where misclassification could add noise.
- Internal Validity: systematically varied LLM model, programming language, and prompting strategy while holding task dataset and evaluation pipeline constant; residual nondeterminism from stochastic LLM outputs may introduce variability; structurally similar tasks may introduce minor dependencies.
- External Validity: evaluated five prominent LLMs, four languages (C, C++, Java, Python), and 200 curated coding tasks across seven categories; does not cover less common ecosystems, domain-specific frameworks, other architectures, or industrial-scale multi-module applications.
- Conclusion Validity: used chi-squared tests at α = 0.05 assuming independence and adequate expected counts; perfect independence cannot be guaranteed; non-significant results may reflect limited power, but consistency across models, languages, and frequency/severity analyses strengthens confidence.

## Conclusion and Future Work
- Empirical analysis found no statistically significant reductions in vulnerability frequency or density across prompt methods, indicating prompt engineering alone is insufficient to reliably improve overall security outcomes.
- Prompt effectiveness varies by language and model: "The vanilla approach performed best for Java and Python, while C and C++ required more tailored strategies."
- WA-0CoT, despite explicit security reasoning, did not reduce vulnerabilities and in some cases increased complexity, illustrating trade-offs between detailed security instructions and model precision.
- CWE profile analysis using entropy, HHI, and Jensen–Shannon divergence shows language-specific distributional changes, suggesting prompts may reallocate security debt rather than eliminate it; future work should explore adaptive prompting and post-generation analysis or repair mechanisms.
