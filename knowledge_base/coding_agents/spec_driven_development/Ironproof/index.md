---
type: index
title: 'IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking'
description: Folder index for the IRONPROOF paper — rule-based COBOL-to-Python transpilation with Z3 equivalence checking, from summary to expert analysis and detailed wiki pages.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-12-10T17:58:32Z'
sources:
  - id: original
    resource: https://arxiv.org/abs/2610.11073
  - id: local-copy
    resource: source/source.md
tags:
  - cobol-modernization
  - transpilation
  - smt-verification
  - translation-validation
---
# IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking

Ironproof translates old COBOL programs into Python by fixed rules, then uses the Z3 solver to prove the two versions agree or to return a concrete counterexample. This folder distills the paper from a short summary up to a critical expert analysis. Start at the top and go deeper only where you need detail.

## How to work through this

Read in this order: [summary](summary.md) (~2 min) for the headline results, then [beginner](beginner.md) (~5 min) for the plain-words version, then [intermediate](intermediate.md) (~10 min) for the pipeline and evidence, then [expert](expert.md) (~10 min) for claims-versus-evidence and limits, then the wiki pages below for section-by-section detail.

## Read This Folder

- [summary](summary.md) — TL;DR, problem, ideas, findings, and future directions.
- [beginner](beginner.md) — plain-words explanation with a jargon decoder.
- [intermediate](intermediate.md) — problem, pipeline, evidence, and how to apply it.
- [expert](expert.md) — what the 77.5% proof rate does and does not establish, and a trial verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-ironproof-overview.md) | Paper overview, motivating tax-bracket example, and five-stage pipeline |
| [02](wiki/02-cobol-parser-normalization.md) | COBOL fixed-format normalization, structural parsing, and IR construct coverage |
| [03](wiki/03-implementation-certificate.md) | Reproducibility, benchmark composition, parse/emission rates, and Z3 proof rate |
| [04](wiki/04-evaluation-proof-rate.md) | Proved-fragment composition, pipeline failures, emission-fidelity limits, and runtime confrontation |
| [05](wiki/05-runtime-overflow-detection.md) | Runtime cost breakdown, PIC-bounded overflow detection, LLM baseline, and validity threats |
| [06](wiki/06-validity-baseline-limits.md) | External and construct validity, limitations, future work, related work, and conclusion |
| [07](wiki/07-scope-conclusion.md) | Stated scope and non-claims, acknowledgments, references, and Appendix A prompts |

## Original Source

- arXiv: [IRONPROOF: COBOL-to-Python Transpilation with SMT-Based Equivalence Checking](https://arxiv.org/abs/2610.11073)
- Local copy: [source/source.md](source/source.md)
