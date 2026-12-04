[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# An Empirical Evaluation of LLM-Generated Code Security Across Prompting Methods — Header, Abstract and Introduction
**In one sentence:** This chunk frames the paper as a controlled empirical study across five LLMs, four languages, and four prompting methods showing that security-aware prompting including WA-0CoT changes CWE composition but does not significantly reduce overall vulnerability frequency or density.
## Key points
- The paper studies LLM-generated code security across five LLMs (claude-3.5, gemini-1.5, codestral, GPT-4o, llama-3.1) and four languages (Java, C++, C, Python), examining multiple prompt engineering methods.
- It introduces weaknesses-aware zero-shot chain-of-thought (WA-0CoT) prompting, which enriches prompts with security context using CWE mappings to guide model reasoning.
- Chi-square tests find no statistically significant reductions in vulnerability frequency or density across prompt methods, including WA-0CoT.
- Prompting strategies systematically influence the compositional distribution of CWE categories, with effects varying by programming language.
- The most frequent issues observed are inadequate input validation, misuse of cryptographic functions, and unsafe memory handling, aligned with Common Weakness Enumeration (CWE) classes.
- The design varies three independent factors — LLM model, programming language, and prompting strategy — while holding the task set and uniform SAST-plus-manual-review evaluation pipeline constant.
- Contributions claimed are WA-0CoT, a curated dataset of 200 programming tasks spanning seven categories with a controlled evaluation pipeline, and the controlled empirical study result itself.
---
## Abstract
**Covers:** Title block, authors, Abstract, Keywords

| Item | Detail from chunk |
|---|---|
| Title | An Empirical Evaluation of LLM-Generated Code Security Across Prompting Methods |
| Authors | Mohammed F. Kharma · Ahmed Sabbah · Mohammad Alkhanafseh · Mohammad Hammoudeh · David Mohaisen |
| arXiv | arXiv:2605.24298v1 [cs.CR] 22 May 2026 |
| Keywords | Large Language Models · Secure Code Generation · Secure Prompting · Static Analysis |

Verbatim thesis claims from Abstract:

> "We introduce a weaknesses-aware zero-shot chain-of-thought (WA-0CoT) prompting strategy that enriches prompts with security context using CWE mappings to guide model reasoning."

> "Our empirical analysis, supported by chi-square tests, finds no statistically significant reductions in vulnerability frequency or density across prompt methods."

> "However, prompting strategies, including WA-0CoT, systematically influence the compositional distribution of CWE categories, with effects varying by programming language."

> "These findings suggest that while security-aware prompting alters the structure of generated weaknesses, prompt engineering alone is insufficient to reliably reduce overall vulnerability levels."

## Introduction and research questions
**Covers:** Section 1 Introduction (pp. 2–3), RQ1–RQ3, Contributions, Organization

The Introduction states LLMs produce code in different languages from natural-language instructions with benefits in effort and prototyping, but output "is not always reliable" and "often introduces security weaknesses that compromise reliability," appearing "even in simple programming tasks" with impact differing by LLM, language, and prompting strategy.

Open question posed:

> "How do different prompt engineering strategies affect the frequency and severity of security weaknesses in LLM-generated code across multiple programming languages?"

Evaluation setup stated in chunk:

- Models: "claude-3.5, gemini-1.5, codestral, GPT-4o, and llama-3.1"
- Languages: "Python, Java, C++, and C"
- Methods: "four prompt engineering methods", including "Weaknesses-Aware Chain-of-Thought (WA-0CoT)" which "integrates CWE-based security reasoning into the generation process"
- Analysis: "combines Static Application Security Testing (SAST) tools with manual review, focusing on three aspects: the frequency of vulnerabilities, their severity relative to code size, and the changes in CWE profiles under different prompting strategies"
- Statistics: "uniform SAST configuration and statistically evaluated using chi-squared tests to assess differences in vulnerability frequency and severity"

Research questions verbatim:

- "RQ1: Does prompt engineering affect the frequency of vulnerable tasks?"
- "RQ2: Does prompt engineering affect the severity (density) of vulnerabilities?"
- "RQ3: Does prompt engineering affect the composition of CWE categories?"

Contributions verbatim (abridged):

1. "Weaknesses-Aware Chain-of-Thought (WA-0CoT) prompting. We introduce WA-0CoT, a prompting strategy that integrates CWE-based security reasoning directly into the LLM code generation process."
2. "An empirically grounded dataset and evaluation framework for secure code generation. We construct and publicly release a curated dataset of 200 programming tasks spanning seven categories..."
3. "A controlled empirical study of the security impact of prompt engineering... Across five state-of-the-art LLMs and four programming languages, we show that prompt engineering strategies, including WA-0CoT, do not yield statistically significant reductions in vulnerability frequency or density, and primarily influence the distributional composition of CWE categories rather than overall security outcomes."

**Covers:** Paper header/abstract framing through Section 1 Introduction and start of Section 2 Related Work (zero-shot lead-in); chunk lines 1–148.
