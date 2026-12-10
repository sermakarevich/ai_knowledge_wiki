---
type: index
title: Do LLM Agents Still Need to Be Told How to Self-Improve?
description: Folder index for the distillation of Sundaram et al. (2026) on self-organized, data-free LLM self-improvement in gameplay.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-29T17:40:11Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2611.23219
  - id: local-copy
    resource: source/source.md
tags: [self-improvement, LLM-agents, gameplay, curriculum-learning]
---

# Do LLM Agents Still Need to Be Told How to Self-Improve?

This folder distills Sundaram, Sancaktar & Isola (MIT CSAIL / Tübingen, arXiv 17 Nov 2026), which tests whether capable LLM agents can invent their own self-learning procedure from only basic tools and a gameplay budget. Start with the summary for the headline result, then the digest for the full argument, then the wiki pages for per-chunk detail.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem setup, main ideas, findings, and future directions.
2. Read [digest](digest.md) (~10 min) for the 18-chunk argument in five moves, with verbatim one-sentence takeaways and key points per chunk.
3. Dive into the wiki pages via the table below for full per-chunk notes, then use [questions](questions.md) for retrieval practice and [critical_thinking](critical_thinking.md) for evaluation.

## Read This Folder

- [summary](summary.md) — Human-readable TL;DR, TL;DR, problem, ideas, findings, future directions.
- [digest](digest.md) — 18-chunk digest plus the argument in five moves.
- [explainer](explainer.md) — Plain-language explainer of the paper.
- [critical_thinking](critical_thinking.md) — Critical evaluation and limits.
- [questions](questions.md) — Retrieval-practice questions Q1–Q19 covering every wiki page.

## Wiki

| Page | Covers |
| ---- | ------ |
| [01](wiki/01-research-question.md) | Central question and data-free autonomy test; teacher/player setup and headline transfer result |
| [02](wiki/02-gameplay-formalism.md) | POMDP game formalism, frozen teacher/player budgets, toolset, and transfer-only success criterion |
| [03](wiki/03-benchmarks-puzzlescript.md) | PS-t30, ARC-AGI-3 L1, MazeBench benchmarks; newer-generation gains and SRL strategies of winners |
| [04](wiki/04-learnability-alignment.md) | Untaught 20–60% win-rate replay bias; cross-engine/horizon/model transfer and information-regime ablations |
| [05](wiki/05-context-harness-optimization.md) | GEPA/ACE/MCE/Meta-Harness vs self-modifying agents; trend claim, plateaus, and open limits |
| [06](wiki/06-references.md) | Bibliography tail, appendix map, four-axis framing; asymmetric self-play and UED as externally specified |
| [07](wiki/07-asymmetric-self-play.md) | Self-play collapse and stabilizers; related work contrast; benchmark and harness settings (Table 2) |
| [08](wiki/08-appendix-corpus.md) | Blind corpus description, session budgets/prompts, Gameplay variants, SRL judging, GEPA comparison |
| [09](wiki/09-srl-alignment-figures.md) | SRL alignment stability, budget scaling and plateaus, saturated-game and update-validity checks |
| [10](wiki/10-game-level-results.md) | Saturated-level baseline vs learned scores; teacher-observed vs measured gains; solution-length effects |
| [11](wiki/11-teacher-session-log.md) | Per-game win-rate timelines for GPT 6-Astra and GLM 5.3 seeds (Figures 21–27) |
| [12](wiki/12-teacher-timeline.md) | Per-game timelines for Opus 4.6, GPT 5.6-Sol, GLM 4.7 seeds plus Appendix E excerpt opening |
| [13](wiki/13-teacher-reasoning-excerpt.md) | Teacher v6→v8 planning upgrade: two-plan comparison, backward reasoning, region search, budget tracking |
| [14](wiki/14-learned-artifact.md) | Learned playbook: cheap action-button tests, whole-puzzle planning, landing/standing checks, turn budgeting |
| [15](wiki/15-learned-artifact-stuck.md) | Stuck-recovery, victory-check, genre classification, and simulation-corrected sizing rules |
| [16](wiki/16-player-prompt-edit.md) | Prompt edit forcing playbook reads; simulation overturn of commit-big/invest-early advice |
| [17](wiki/17-srl-rubric-goal-setting.md) | SRL rubric item F1: scoring goal setting 1–3 |
| [18](wiki/18-judge-evidence-selection.md) | SRL batch judge Pass 1: evidence-selection rules without provisional scoring |

## Original Source

- arXiv: [Do LLM Agents Still Need to Be Told How to Self-Improve?](https://arxiv.org/abs/2611.23219)
- Local copy: [source/source.md](source/source.md)
