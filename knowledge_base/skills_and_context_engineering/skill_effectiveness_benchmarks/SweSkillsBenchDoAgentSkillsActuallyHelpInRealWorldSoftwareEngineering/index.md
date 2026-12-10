---
type: index
title: 'SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering?'
description: Folder index for SWE-Skills-Bench (Han et al., 2026) — paired with/without-skill evaluation of 49 SWE skills on ~565 tasks.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-10-19T08:17:24Z'
sources:
  - id: original
    resource: https://arxiv.org/abs/2603.15401v1
  - id: local-copy
    resource: source/source.md
tags: [agent-skills, software-engineering, benchmarking, context-engineering]
---
# SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering?

This folder distills Han et al. (2026) on whether agent skills improve real software-engineering outcomes. Start with the 2-minute summary, then the 10-minute digest, then the eight wiki pages for methods, results, and limits.

## How to work through this

1. Read [summary.md](summary.md) (~2 min) for the TL;DR, problem, findings, and takeaways.
2. Read [digest.md](digest.md) (~10 min) for the per-chunk In-one-sentence plus Key points and the five-move argument.
3. Deep-dive the wiki pages in order via the table below, then use [explainer.md](explainer.md), [critical_thinking.md](critical_thinking.md), and [questions.md](questions.md) to check understanding.

## Read This Folder

- [summary.md](summary.md) — human-readable and technical TL;DR, problem, ideas, findings, directions.
- [digest.md](digest.md) — verbatim In-one-sentence plus Key points for each wiki page, plus argument in five moves.
- [explainer.md](explainer.md) — plain-language explainer with analogy, steps, uses, and jargon decoder.
- [critical_thinking.md](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [questions.md](questions.md) — retrieval practice Q1–Q10 covering all wiki pages.
- [x_post.md](x_post.md) — the draft post for X about this source, with long version, reply, and angle.

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-swe-skills-bench-overview.md) | Benchmark overview: 49 skills, ~565 fixed-commit tasks, paired verification, +1.2% average gain |
| [02](wiki/02-requirement-driven-test-harness.md) | Requirement-driven harness, marginal-gain findings, and prior-benchmark gap |
| [03](wiki/03-data-science-ml-api-tasks.md) | Figure 2 distribution slice; garbled source with no extractable counts or results |
| [04](wiki/04-multi-stage-evaluation-pipeline.md) | Stages 1–3: 84,192-to-49 curation, (R, E, P, S) instances, pytest verifiers |
| [05](wiki/05-skill-effectiveness-results.md) | Per-skill pass rates, deltas, token costs, and aggregate +1.2% at +10.5% overhead |
| [06](wiki/06-skill-injection-findings.md) | Token-cost decoupling, 7 winners, 3 interference cases including linkerd |
| [07](wiki/07-context-effects.md) | Model, scaffold, skill-form, and retrieval dependence; multi-model and multi-scaffold plans |
| [08](wiki/08-files-to-modify-analysis.md) | Figure 8 PyTorch example: four files for uint16/uint32/uint64 operator support |

## Original Source

- arXiv: [SWE-Skills-Bench: Do Agent Skills Actually Help in Real-World Software Engineering?](https://arxiv.org/abs/2603.15401v1)
- Local copy: [source/source.md](source/source.md)
