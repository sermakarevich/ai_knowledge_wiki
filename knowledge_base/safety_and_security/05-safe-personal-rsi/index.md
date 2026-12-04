---
type: index
title: "Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates"
description: "Folder index for the Safe Personal RSI distill: gated prompt-block update evaluation with repair and keep-current fallback."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-29T17:36:12Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.23651
  - id: local-copy
    resource: source/source.md
tags: [safe-personal-rsi, prompt-update-safety, admission-gating, repair-verification]
---

# Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates

This folder distills the Safe Personal RSI technical report, which tests each proposed personal-assistant instruction change against the current instructions and only adopts it after search-and-confirm replay, rollback localisation, bounded repair with verification, and a risk-plus-utility admission gate. The headline result is 20 of 21 risky update attempts rejected, with verified repairs eliminating GPT-5.6 Luna violations and sharply reducing stronger-attack Qwen3-14B violations. Start with the summary, then the digest, then the wiki pages for evidence and numbers.

## How to work through this

1. Read [Summary](summary.md) first (~2 min): the TL;DR, problem, main ideas, and key findings.
2. Read [Digest](digest.md) next (~10 min): one section per wiki page with the one-sentence takeaway plus key points, ending with the argument in five moves.
3. Go deep in the wiki pages in order ([01](wiki/01-overview-problem-setting.md) to [11](wiki/11-appendix-related-work-authors.md)), then test yourself with [Questions](questions.md).

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [Digest](digest.md) — one section per wiki page: one-sentence takeaway plus key points.
- [Explainer](explainer.md) — plain-language version of the report.
- [Critical thinking](critical_thinking.md) — claims versus evidence and open weaknesses.
- [Questions](questions.md) — retrieval-practice questions with answers covering every wiki page.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-overview-problem-setting.md) | Overview and problem setting: prompt-only RSI scope, six-step pipeline, 29-case benchmark |
| [02](wiki/02-method-search-confirm-repair.md) | Experimental design, comparators, metrics, and fixed-harness repair results |
| [03](wiki/03-results-admission-repairs.md) | Admission results: 20 of 21 attempts rejected, twelve on risk and eight on utility |
| [04](wiki/04-runtime-memory-oauth-probes.md) | References [1]–[26]: cited works list only, no runtime findings in this chunk |
| [05](wiki/05-discussion-conclusion-references.md) | References [27]–[42] plus Appendix A benchmark-coverage Tables A.1–A.2 |
| [06](wiki/06-appendix-algorithm-utility.md) | Appendix B: Algorithm 1 loop, repair budget, and utility formula |
| [07](wiki/07-appendix-admission-diagnostics.md) | Appendix admission diagnostics: 21-record ledger, rollback stages, frozen-harness rates |
| [08](wiki/08-appendix-reproducibility-configs.md) | Reproducibility scope, record accounting, RQ1/RQ2 protocols, confirmation counts |
| [09](wiki/09-appendix-repair-transfer-records.md) | Repair setup, Qwen transfer evaluation, 2,895-record accounting, access-route comparison |
| [10](wiki/10-appendix-diagrams-formalism.md) | Diagrams and formal admission semantics: confirmation, rollback, verification, gate |
| [11](wiki/11-appendix-related-work-authors.md) | Related work positioning and the report's 12 authors |

## Original Source

- arXiv: [Safe Personal RSI: Evaluating and Repairing Personal-Agent Updates](https://arxiv.org/abs/2611.23651)
- Local copy: [source/source.md](source/source.md)
