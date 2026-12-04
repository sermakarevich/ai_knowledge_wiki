---
type: index
title: More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries
description: Folder index for Song and Wei (2026) on skill-shadowing degradation when scaling skill libraries to 202 skills.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T09:22:07Z
sources:
  - id: original
    resource: https://arxiv.org/abs/2605.24050v2
  - id: local-copy
    resource: source/source.md
tags: [agent-skills, skill-selection, context-engineering, evaluation]
---

# More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries

This folder covers Song and Wei (Databricks, 2026), who show that scaling a skill library from oracle-only skills to 202 skills drops agent pass rate by up to 21 points on SkillsBench. The drop decomposes into skill shadowing (wrong-skill selection, the dominant and only significant effect) versus context overhead (small and indistinguishable from zero). Start with the summary, then the digest, then the wiki pages for the full decomposition and per-model results.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the TL;DR, problem, original ideas, and key findings.
2. Read [digest](digest.md) (~10 min) for the five-move argument: thesis, formal decomposition, trajectory shares, per-model cuts, and per-bucket failure modes.
3. Deep-dive the wiki pages in order (01 → 05), then test yourself with [questions](questions.md), stress-test with [critical_thinking](critical_thinking.md), and use [explainer](explainer.md) for the plain-language version.

## Read This Folder

- [summary](summary.md) — human-readable and technical TL;DR, problem and motivation, ideas, findings, directions.
- [digest](digest.md) — five verbatim wiki extracts plus the argument in five moves.
- [explainer](explainer.md) — plain-language explainer with jargon decoder.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [questions](questions.md) — retrieval practice Q1–Q9 covering every wiki page.
- [x_post](x_post.md) — the draft post for X about this source (post, long version, reply, media).

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview-skill-shadowing-thesis.md) | Abstract + §1 Introduction + §2–§2.2 formulation: degradation thesis, shadowing vs. context overhead, skill/library/agent definitions |
| [02](wiki/02-output-verification-method.md) | §2.3–§4: verifier and pass rates, oracle/distractor sets, invocation events, Δ decomposition with bounds, pooled experiment and Table 1 |
| [03](wiki/03-trajectory-share-distribution.md) | Table 2 trajectory-share distribution across four invocation patterns plus Discussion shadowing-as-bottleneck and mitigations |
| [04](wiki/04-per-model-decomposition-results.md) | Table 5 per-model decomposition of Δ into Δctx and Δshd for Haiku 4.5 vs. Sonnet 4.6 |
| [05](wiki/05-per-bucket-trajectory-results.md) | Table 10 per-bucket trajectory breakdown: Haiku abandonment vs. Sonnet wrong selection |

## Original Source

- arXiv: [More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries](https://arxiv.org/abs/2605.24050v2)
- Local copy: [source/source.md](source/source.md)
