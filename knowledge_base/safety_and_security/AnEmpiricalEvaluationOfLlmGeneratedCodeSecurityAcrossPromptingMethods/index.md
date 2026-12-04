---
type: index
title: An Empirical Evaluation of LLM-Generated Code Security Across Prompting Methods
description: Folder index for the arXiv:2605.24298 study on how prompting methods affect the security of LLM-generated code across five models and four languages.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-30T06:43:17Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2605.24298
  - id: local-copy
    resource: source/source.md
tags: [llm-code-security, prompt-engineering, cwe, static-analysis]
---

# An Empirical Evaluation of LLM-Generated Code Security Across Prompting Methods

This folder distills the paper's controlled study of five LLMs, four languages, and four prompting methods (including WA-0CoT). Its headline result is that no prompting method significantly reduces vulnerability frequency or density, though prompting does reshape which CWE families appear. Use the summary for the takeaway, the digest for the evidence trail, and the wiki pages for chunk-level detail.

## How to work through this

1. Read [summary.md](summary.md) first (~2 min) for the TL;DR, main ideas, findings, and future directions.
2. Read [digest.md](digest.md) next (~10 min) for the 17 chunk summaries with verbatim key points in argument order.
3. Then work through the wiki pages in order for full per-chunk evidence, figures, tables, and code-level case studies.

## Read This Folder

- [summary.md](summary.md) — human-readable and technical TL;DR plus findings.
- [digest.md](digest.md) — 17 chunk digests in order, verbatim key points.
- [explainer.md](explainer.md) — background explainer for the study's concepts.
- [critical_thinking.md](critical_thinking.md) — critical appraisal of the study.
- [questions.md](questions.md) — retrieval-practice questions, one per wiki page.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-noname-manuscript-no-will-be-inserted.md) | Header, abstract, introduction, RQs, and contributions |
| [02](wiki/02-et-al-2022-provides-multiple-pairs.md) | Prior prompting methods and the security gap WA-0CoT fills |
| [03](wiki/03-design-evaluation-gpt-4o-llama-3-vanilla-zero-sh.md) | Zero-shot/CoT formalization, CWE structure, and study design |
| [04](wiki/04-you-are-a-secure-code-classification.md) | WA-0CoT tag-classify/retrieve/inject pipeline and baselines |
| [05](wiki/05-we-use-a-statistical-testing-framework.md) | Chi-squared frequency/severity tests plus entropy/HHI/JSD metrics |
| [06](wiki/06-references-siddiq-and-santos-2022-when.md) | 200-task benchmark curation and seven secure-coding categories |
| [07](wiki/07-table-10-c-language-evaluation-of.md) | Quality-attribute results across C++, Python, Java, and best-method summary |
| [08](wiki/08-blocker-vanilla-blocker-vanilla-blocker-vanilla.md) | Fig. 6 radar view of average vulnerabilities by severity and language |
| [09](wiki/09-13-18-23-30-prompt-method.md) | Garbled prompt-method by severity figure fragment (no usable claim) |
| [10](wiki/10-vulnerabilities-high-blocker-22-22.md) | Garbled High+Blocker fragment (no extractable claim) |
| [11](wiki/11-0-0-0-0-1-o.md) | Severity distributions and statistical non-significance of prompt effects |
| [12](wiki/12-composition-shifts-by-language-across-llms.md) | Per-language vulnerability tables and Python-led composition shifts |
| [13](wiki/13-c-chi-p-value-severity-cpp.md) | Chi-squared/p-value plots with JSD, entropy, and HHI context |
| [14](wiki/14-table-22-top-cwe-families-per.md) | Top CWE families per language and the RQ3 answer |
| [15](wiki/15-the-datasets-experimental-configurations-and-ana.md) | Artifact release plan, references, and Appendix A tasks |
| [16](wiki/16-1-153-1-3-5-3.md) | Tasks 79/97 case study and Table 23 severity counts |
| [17](wiki/17-1-std-string-encrypt.md) | C++ encrypt code-level weakness patterns across prompts |

## Original Source

- arXiv: [https://arxiv.org/abs/2605.24298](https://arxiv.org/abs/2605.24298)
- Local copy: [source/source.md](source/source.md)
