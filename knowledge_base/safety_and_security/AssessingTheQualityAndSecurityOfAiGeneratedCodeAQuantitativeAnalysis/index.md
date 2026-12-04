---
type: index
title: 'Assessing the Quality and Security of AI-Generated Code: A Quantitative Analysis'
description: Quantitative SonarQube study of Java from five LLMs — passing code still averages 1.45–2.11 issues with no Pass@1 to quality correlation.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-10-30T06:58:16Z'
sources:
  - id: original
    resource: https://arxiv.org/abs/2508.14727
  - id: local-copy
    resource: source/source.md
tags:
  - ai-generated-code
  - code-quality
  - static-analysis
  - java-security
---

# Assessing the Quality and Security of AI-Generated Code: A Quantitative Analysis

Five LLMs wrote Java for 4,442 tasks and every file was checked with SonarQube SonarWay. Passing tests did not mean clean code: each model averaged 1.45–2.11 issues per passing task with a shared ~90–93% smells / 5–8% bugs / ~2% vulnerabilities mix. Use this folder to go from the two-minute summary to the per-section wiki evidence and retrieval practice.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, ideas, and findings.
2. Read [digest](digest.md) (~10 min) for the eight verbatim section briefs plus the five-move argument.
3. Deep-dive the [wiki pages](wiki/01-overview-and-key-findings.md) in table order below, then test yourself with [questions](questions.md).

## Read This Folder

- [summary](summary.md) — two-minute TL;DR and key findings.
- [digest](digest.md) — ten-minute section-by-section brief, verbatim from wiki pages.
- [explainer](explainer.md) — plain-language explanation of the study.
- [critical_thinking](critical_thinking.md) — strengths, limits, and counterpoints.
- [questions](questions.md) — retrieval practice with one question per wiki page.

## Wiki

| Page | Covers |
| --- | --- |
| [01 Overview and Key Findings](wiki/01-overview-and-key-findings.md) | Paper identity, RQs, benchmarks, and models under test |
| [02 Methodology: Code Generation and Static Analysis](wiki/02-methodology-code-generation-and-static-analysis.md) | Three-phase method, volume/complexity, Pass@1 vs issue rates and density |
| [03 Bug Distribution Across Models](wiki/03-bug-distribution-across-models.md) | Severity splits for bugs, smells, vulnerabilities plus smell sub-categories |
| [04 Analysis of Bugs in LLM-Generated Java](wiki/04-analysis-of-bugs-in-generated-code.md) | Table 10 bug classes: control-flow, API-contract, exception/resource, concurrency |
| [05 Analysis of Security Vulnerabilities](wiki/05-analysis-of-security-vulnerabilities.md) | Path traversal, hard-coded credentials, crypto flaws, SonarQube examples, RQ4 case study |
| [06 Persistence and Evolution of Underlying Issues](wiki/06-persistence-and-evolution-of-defects.md) | Cross-generation persistence, static-analysis safeguard, conclusions and SCA |
| [07 Appendix A.1 Bug Categories Reference](wiki/07-appendix-bug-categories-reference.md) | Table 12: 12 bug categories mapped to Sonar rules |
| [08 References and Related Work](wiki/08-references-and-related-work.md) | Refs [1]–[23]: LLM-for-code, SonarQube/CWE/OWASP, models, benchmarks, complexity |

## Original Source

- arXiv record: [Assessing the Quality and Security of AI-Generated Code: A Quantitative Analysis](https://arxiv.org/abs/2508.14727)
- Local copy: [source/source.md](source/source.md)
