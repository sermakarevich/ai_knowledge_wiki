---
type: index
title: "SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior"
description: "Folder index for the Chen et al. (2026) SkillJuror study: holding task knowledge fixed to measure how flat Baseline versus Progressive Disclosure skill organization changes agent runtime behavior across 82 tasks."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T08:48:30Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2606.11543v1
  - id: local-copy
    resource: source/source.md
tags: [agent-skills, progressive-disclosure, benchmark-methodology, trajectory-evaluation]
---

# SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior

This folder distills the Chen et al. (2026) SkillJuror paper, which holds task knowledge fixed and varies only skill organization to test whether layout alone changes agent behavior. Start with the two-minute summary for the headline result (+17 of 410 trials, fanout 1.18 to 3.85), then the ten-minute digest for the verbatim key-point trail, then the wiki pages in order for related work, construction, runtime, trajectory evidence, and translation patterns.

## How to work through this

1. Read [Summary](summary.md) (~2 min) for the TL;DR, problem framing, original ideas, and key findings.
2. Read [Digest](digest.md) (~10 min) for the section-by-section key points with one-sentence framings plus the argument in five moves.
3. Work through the wiki pages in the [Wiki table](#wiki-table) below in order, using [Retrieval Practice](questions.md) to test yourself after each page.

## Read This Folder

- [Summary](summary.md) — human-readable TL;DR, main ideas, findings, and future directions.
- [Digest](digest.md) — section-by-section key points with one-sentence framings.
- [Explainer](explainer.md) — plain-language walkthrough of the study.
- [Critical Thinking](critical_thinking.md) — claims-versus-evidence appraisal.
- [Questions](questions.md) — retrieval-practice questions with answers.
- [X Post](x_post.md) — the draft post for X about this source.

## Wiki table

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-skilljuror-overview.md) | Study overview: controlled organization contrast, +4.1% headline gain, fanout and uptake mechanism |
| [02](wiki/02-related-work-skill-adoption-benchmarks.md) | Related work: skill adoption benchmarks and controlled-variant evaluation grain |
| [03](wiki/03-controlled-variant-construction.md) | Controlled variant construction: Baseline vs Progressive Disclosure bundles and validation |
| [04](wiki/04-experimental-setup-and-runtime.md) | Experimental setup and runtime: harness, 1,230-trial grid, RQ1 construction and RQ2 outcomes |
| [05](wiki/05-paradigm-realization-trajectory-timing.md) | Paradigm realization and trajectory timing: late-phase reuse and Effective Resource Uptake |
| [06](wiki/06-task-dependent-translation-patterns.md) | Task-dependent translation patterns: when uptake converts to passes and when it does not |
| [07](wiki/07-references.md) | References, task-set accounting (88 to 82 tasks), and construction audit rubric |
| [08](wiki/08-construction-validation-gates.md) | Construction validation gates: audits, strict-pass, cost, ERU, and layout-supplement rules |
| [09](wiki/09-layout-ablations-origin-flat.md) | Origin-flat flattening ablation: ties Baseline on passes at higher token and cost per pass |

## Original Source

- arXiv: [SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior](https://arxiv.org/abs/2606.11543v1)
- Local copy: [source/source.md](source/source.md)
