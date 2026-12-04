---
type: index
title: Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck
description: Folder guide to 6,000-run direct binary-editing study — start here, then read summary, beginner, intermediate, expert, and wiki pages in order.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-12-04T07:00:36Z
sources:
  - id: original
    resource: https://arxiv.org/pdf/2611.35246
  - id: local-copy
    resource: source/source.md
tags:
  - llms
  - binary-rewriting
  - disassembly
  - program-patching
---

# Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck

This folder distils a 6,000-run study of whether language models can patch small AArch64 executables by editing raw bits with no compiler in the loop. One model solves nearly everything from bits alone, one needs a disassembler listing to do so, and four fail most runs either way. Read the levels in order below; the listing-versus-bits gap (the decoding bottleneck) is the thread that ties them together.

## How to work through this

- Start with [summary](summary.md) (~2 min) for the headline numbers.
- Then [beginner](beginner.md) (~5 min) for the plain-language setup and two hard steps.
- Then [intermediate](intermediate.md) (~10 min) for the method, evidence, and how to apply listing-first prompting.
- Then [expert](expert.md) (~10 min) for claims-versus-evidence, weaknesses, and applicability limits.
- Then work through the wiki pages in numeric order for the full detail.

## Read This Folder

- [summary](summary.md) — one-page TL;DR, findings, and validity limits.
- [beginner](beginner.md) — plain-language version: setup, why it matters, steps, terms.
- [intermediate](intermediate.md) — problem, ideas, method, results, application, limitations.
- [expert](expert.md) — critical appraisal: what is new, blind spots, verdict.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-paper-question-and-setup.md) | Paper question and setup: direct editing, 6 models × 100 tasks, two bottlenecks |
| [02](wiki/02-task-format-bit-level-edits.md) | Task format: bit-level search-and-replace edits, AArch64 encoding, prior work |
| [03](wiki/03-task-suite-and-design.md) | Task suite: 20 families, prompt design, D2_04 worked example |
| [04](wiki/04-answer-format-and-scoring.md) | Answer format and scoring: JSON edits, hidden tests, region-based failure attribution |
| [05](wiki/05-main-results-by-model.md) | Main results by model: listing lift, paired tests, token and cost effects |
| [06](wiki/06-bits-only-vs-source-conditions.md) | Bits-only solves, through-the-data edits, locating-to-writing failure shift |
| [07](wiki/07-failure-modes-and-byte-order.md) | Failure modes: byte-order slips, smaller-than-compiler edits, output budget, Claude forensics |
| [08](wiki/08-disassembler-listing-effect.md) | Pipeline elements, token cost, hard tasks, scale pressures, validity threats |
| [09](wiki/09-conclusions-and-decoding-bottleneck.md) | Conclusions: two bottlenecks, four-element method, next steps |

## Original Source

- arXiv PDF: [Do Language Models Still Need the Compiler? Direct Editing of Executables and the Decoding Bottleneck](https://arxiv.org/pdf/2611.35246)
- Local copy: [source/source.md](source/source.md)
