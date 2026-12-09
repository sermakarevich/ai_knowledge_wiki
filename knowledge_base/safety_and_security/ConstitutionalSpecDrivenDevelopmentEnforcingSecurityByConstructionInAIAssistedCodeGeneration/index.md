---
type: index
title: 'Constitutional Spec-Driven Development: Enforcing Security by Construction in AI-Assisted Code Generation'
description: Index to a distilled reading path for the CSDD paper — versioned security constitutions, hierarchical spec workflow, banking case study, and lessons for secure AI-assisted code generation.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-09T12:27:45Z
sources:
- id: original
  resource: https://arxiv.org/abs/2602.02584
- id: local-copy
  resource: source/source.md
tags:
- AI-code-generation
- security-by-construction
- spec-driven-development
- banking-microservices
---
# Constitutional Spec-Driven Development: Enforcing Security by Construction in AI-Assisted Code Generation

This folder distills the paper into a progressive reading path from plain-language summary to expert critique. Start with the short overviews, then use the six wiki pages for section-by-section detail on the constitution, implementation, case study, lessons, and references.

## How to work through this

Read in order: [Summary](summary.md) (~2 min) → [Beginner](beginner.md) (~5 min) → [Intermediate](intermediate.md) (~10 min) → [Expert](expert.md) (~10 min) → wiki pages below for full detail.

## Read This Folder

- [Summary](summary.md) — Human-readable TL;DR, problem and motivation, four main ideas, banking results, and suggestions.
- [Beginner](beginner.md) — Plain-words explainer: what CSDD is, why it matters, 21 steps, where it applies, and jargon decoder.
- [Intermediate](intermediate.md) — Problem mechanics, four methodology pillars, how the workflow runs, comparative evidence, and how to apply it.
- [Expert](expert.md) — Claims vs. evidence, what is new vs. repackaged, weaknesses and blind spots, applicability, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01 — Constitutional SDD Overview](wiki/01-constitutional-sdd-overview.md) | Abstract, Introduction, motivation (vibe coding, inconsistency/incompleteness/drift/unverifiability), C1–C5 contributions, background on Copilot/Perry/Liu risks and Design by Contract plus Constitutional AI |
| [02 — Constitutional Methodology Core](wiki/02-constitutional-methodology-core.md) | Core definitions, six-field principle schema (ID, CWE, MUST/SHOULD/MAY, constraint, pattern, rationale), traceability matrix purposes, apex architecture with spec.md / plan.md / tasks.md |
| [03 — Implementation, Constitution and Tooling](wiki/03-implementation-constitution-tooling.md) | Banking constitution v1.0.0 with 15 principles SEC-001 to SEC-015, compliance traceability matrix, JWT auth / ownership-check / Pydantic validation patterns, security-selected stack |
| [04 — Banking Microservices Case Study](wiki/04-banking-microservices-case-study.md) | Two-week single-developer build, five-phase process, four rejected violations and accepted fixes, 3 vs 11 violations and 4 vs 9 days results, 15/15 principles to 47 locations verification |
| [05 — Lessons Learned](wiki/05-lessons-learned.md) | Specificity and rationale, versioned governance, adversarial spec risk, 3–5 principle context selection, regeneration over patching, 16-hour investment payoff, generalization beyond security, limitations and validity threats |
| [06 — References](wiki/06-references.md) | 14 cited sources: Copilot and CCS security studies, CWE / OWASP / PCI / JWT standards, Codex and Octoverse, Meyer Design by Contract, Bai Constitutional AI, vibe-coding / agent-skills / Spec Kit |

## Original Source

- arXiv record: [https://arxiv.org/abs/2602.02584](https://arxiv.org/abs/2602.02584)
- Local copy in this folder: [source/source.md](source/source.md)
