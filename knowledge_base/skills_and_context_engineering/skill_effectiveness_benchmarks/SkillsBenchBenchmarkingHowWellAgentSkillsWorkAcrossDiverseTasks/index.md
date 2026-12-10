---
type: index
title: 'SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks'
description: Folder index for the SkillsBench paper — paired no-Skills vs curated-Skills evaluation over 87 tasks and 18 model-harness configurations.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T08:51:47Z
sources:
- id: original
  resource: https://arxiv.org/abs/2602.12670
- id: local-copy
  resource: source/source.md
tags: [agent-skills, benchmarking, context-engineering, evaluation]
---

# SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks

This folder distills the SkillsBench paper (arXiv 2602.12670): a paired benchmark that runs 87 expert tasks with and without curated Agent Skills across 18 model–harness configurations. Curated Skills lift the mean pass rate from 33.9% to 50.5%, with wide heterogeneity by harness, domain, and Skill design. Use the summary for the headline, the digest for the per-chunk evidence, and the wiki pages for the details.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the TL;DR, problem, key findings, and future directions.
2. Then read [digest](digest.md) (~10 min) for the per-chunk argument in 19 moves, each with its **In one sentence** plus verbatim key points.
3. Then go deep in the wiki pages in order (table below), following each page's **In one sentence** and **## Key points**; test yourself with [questions](questions.md).

## Read This Folder

- [summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, future directions.
- [digest](digest.md) — 19 chunk summaries plus the argument in five moves; every line is a verbatim copy from its wiki page.
- [explainer](explainer.md) — plain-language version of the paper.
- [critical_thinking](critical_thinking.md) — claims vs. evidence and what is genuinely new.
- [questions](questions.md) — 19 retrieval questions, one per wiki page, with answers.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki table

| Page | Covers |
| --- | --- |
| [01](wiki/01-skillsbench-overview.md) | SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks — paired no-Skills vs. curated-Skills evaluation over 87 tasks and 18 model–harness configurations showing curated Skills raise average pass rate from 33.9% to 50.5%. |
| [02](wiki/02-agent-architecture-stack.md) | Agent Architecture Stack (Figure 1) — main result (+16.6 pp over 18 configurations) within a layered stack where Skills are file-system packages mediated by the harness without changing model weights. |
| [03](wiki/03-task-design-conditions.md) | SkillsBench Task Design and Evaluation Conditions — containerized module with instruction, curated skills, and withheld oracle/verifier scored by one pytest battery under arms A/B/C with paired lifts Δcurated and Δself. |
| [04](wiki/04-pass-rates-results.md) | Table 2 Pass Rates: No-Skills vs Curated-Skills — mean 33.9% to 50.5% (+16.6 pp, 25.5% normalized gain) with every configuration improving but harness- and domain-dependent gains. |
| [05](wiki/05-top-skills-beneficiaries.md) | Top Skills beneficiaries — the 10 highest-∆ tasks — largest gains in specialized procedural tasks (mean +67.0 pp) while compact focused Skills beat exhaustive docs and 13 tasks lose performance. |
| [06](wiki/06-harbor-framework.md) | Harbor: A Framework for Evaluating Agents in Container Environments — bibliographic entry only, plus the skill-ecosystem snapshot (2,014,000 source-partitioned Skills). |
| [07](wiki/07-skill-characteristics-size.md) | Skill Characteristics — Size, Coverage, and Structure — heavy-tailed log-normal sizes (~1.2k-token SKILL.md median), 12 categories, minimal single-file markdown-heavy bundles. |
| [08](wiki/08-skill-script-example.md) | Task Package Layout, Verification, and Review Process — package layout, task.md config, deterministic pytest verification with binary reward, and the pipeline that admitted 87 of 400 tasks. |
| [09](wiki/09-skill-metadata-block.md) | Two-Tier Skill Metadata Block — closed vocabulary tier for benchmark-wide classification plus an open tier for authoring flexibility, enforced at review time. |
| [10](wiki/10-self-generated-skills.md) | On all three configurations, self-generated Skills — 8.1–11.5 pp below baseline while curated Skills add 18.2–24.8 pp, via non-discovery, creator-solver interference, and confident errors. |
| [11](wiki/11-task-catalog-science-finance.md) | Task Catalog Science, Software, and Finance Examples (Figure 11: Task Pass Rate per Model with Curated Skills) — easy tasks solved by all, hard tasks unsolved even with Skills, diagonal transition in between. |
| [12](wiki/12-task-pass-rate-per-model.md) | Task Pass Rate per Model — Harness (No Skills) — garbled figure preserving task labels sorted by curated-Skills pass rate with no legible per-model values. |
| [13](wiki/13-aggregate-scores-table.md) | Aggregate Scores Table — garbled extraction where only the Figure 12 caption is legible: the blue region contracts substantially without Skills. |
| [14](wiki/14-task-catalog-cyber-industrial.md) | Skill Design Factors, Failure Modes, and Confidence Intervals (chunk labeled cyber/industrial catalog) — 1–3 compact/standard Skills give the largest gains; three repeatable failure patterns when Skills hurt. |
| [15](wiki/15-aggregate-results-table-10.md) | Table 10 consolidates the latest aggregate results — +16.6 pp mean gain with OpenHands + GPT-5.5 highest at 67.3% and complete 261/261 coverage per condition. |
| [16](wiki/16-skills-prevent-pitfalls.md) | Skills prevent common implementation pitfalls: manufacturing-fjsp-optimization — 0% to 55.6% via encoded constraints, plus invocation rates that do not guarantee resolution. |
| [17](wiki/17-ablation-no-skills-comparison.md) | No-Skills Ablation, Cost/Time Tradeoffs, and Skill Definition — rare runtime errors (0.8%), ~$0.15–$22.70 per-trial cost, unchanged agent time, and the portable procedural-package Skill definition. |
| [18](wiki/18-task-module-structure.md) | Each Task Is a Self-Contained Module — instruction, container, 100%-passing oracle, deterministic verifier; 87 tasks from 400 submissions across 8 domains. |
| [19](wiki/19-reasoning-tasks-catalog.md) | Reasoning Tasks Catalog and Experimental Protocol Details — task-catalog rows plus Appendix N protocol: temperature 0, matched conditions, task-macro scoring over 87 tasks × 3 trials. |

## Original Source

- arXiv: [SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://arxiv.org/abs/2602.12670)
- Local copy: [source](source/source.md)
