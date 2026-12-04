---
type: index
title: Your skills need an evaluation mechanism — Expo blog
description: Folder index for the Expo blog post on evaluating agent skills with a CI harness, the expo-overview entrypoint fix, and lessons for skill collections.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T08:53:19Z
sources:
  - id: original
    resource: https://expo.dev/blog/your-skills-need-an-evaluation-mechanism
  - id: local-copy
    resource: source/source.md
tags: [agent-skills, skill-evaluation, expo, context-engineering]
---
# Your skills need an evaluation mechanism — Expo blog

The Expo team treats its 20+ agent skills as code that needs tests, building a CI harness that measures skill discovery, uptake, and app behavior on realistic tasks. The harness exposed a discovery failure invisible in final answers and motivated the `expo-overview` entrypoint router. Start with the summary, then the digest, then the wiki pages for the full evidence trail.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, main ideas, and findings.
2. Read [digest](digest.md) (~10 min) for the verbatim per-page key points and the five-move argument.
3. Deep-dive the wiki pages in order, then check [critical_thinking](critical_thinking.md) and [questions](questions.md) for analysis and retrieval practice.

## Read This Folder

- [summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings.
- [digest](digest.md) — Verbatim per-page key points plus the argument in five moves.
- [explainer](explainer.md) — Plain-language version: what the harness is, why it matters, how it works.
- [critical_thinking](critical_thinking.md) — Claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [questions](questions.md) — Retrieval practice questions covering every wiki page, with answers.
- [x_post](x_post.md) — The draft post for X about this source, with long version and angle notes.

## Wiki table

| Page | Covers |
| --- | --- |
| [01](wiki/01-your-skills-need-an-evaluation-mechanism.md) | Eval harness design: pre-run annotations, triggering vs. uptake vs. app behavior, static vs. app evaluation, CI main-vs-PR loop, and the initial discovery failure |
| [02](wiki/02-giving-the-agent-an-entrypoint-to-expo-skills.md) | `expo-overview` entrypoint design, three-PRD traces, 10%-to-55% uptake and 2%-to-18% recall results, and Codex catalog truncation risks |
| [03](wiki/03-what-we-learned.md) | Lessons: skills do not compose without orchestration, evaluate discovery from broad requirements, process measures before perfect scores, CI observe-change-measure loop |

## Original Source

- Original article: [Your skills need an evaluation mechanism](https://expo.dev/blog/your-skills-need-an-evaluation-mechanism)
- Local copy: [source](source/source.md)
