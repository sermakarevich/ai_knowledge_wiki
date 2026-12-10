---
type: index
title: Guardrails in Practice
description: Index for the Guardrails in Practice slide deck on keeping AI-assisted Java consistent, safe, and shippable via AGENTS.md context plus Checkstyle, SpotBugs, ArchUnit, hooks, CI, and Kubernetes runtime enforcement.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-30T07:04:43Z
sources:
  - id: original
    resource: https://meirongdev.github.io/slides/guardrails/
  - id: local-copy
    resource: source/source.md
tags: [ai-guardrails, agents-md, java-static-analysis, archunit]
---
# Guardrails in Practice

This folder distills the Guardrails in Practice slide deck on defining Java project standards once in AGENTS.md and enforcing them automatically from laptop to cluster. It covers the two-layer context-plus-enforcement model, the Checkstyle/SpotBugs/ArchUnit blocking build, the generate-verify-fix agent loop, and the one-repo trial. Start with the summary for the gist, then use the digest and wiki pages for the verifiable detail.

## How to work through this

1. Read [summary.md](summary.md) (~2 min) for the TL;DR, problem, main ideas, and findings.
2. Read [digest.md](digest.md) (~10 min) for the full argument in five moves plus all key points with verbatim detail.
3. Deep-dive the wiki pages in order, then test yourself with [questions.md](questions.md) and check the verdict in [critical_thinking.md](critical_thinking.md).

## Read This Folder

- [Summary](summary.md) — TL;DR, problem and motivation, main ideas, key findings, and future directions.
- [Digest](digest.md) — condensed full argument: guardrail layers, AGENTS.md, Java trio, feedback loop, defense in depth.
- [Explainer](explainer.md) — plain-language walkthrough of the problem, mechanism, layers, and takeaways.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, novelty, blind spots, applicability, and verdict.
- [Questions](questions.md) — retrieval practice: seven questions with answers covering every wiki page.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-keeping-ai-assisted-java-code-consistent-safe-and-shippable.md) | AI-assisted Java consistency problem; guardrail two-layer model; AGENTS.md; Checkstyle, SpotBugs, ArchUnit trio and internals; agent feedback loop; Makefile, hooks, K8s runtime; defense in depth |
| [02](wiki/02-thank-you.md) | Closing one-repo one-week trial call to action, discussion invitation, and references |

## Original Source

- Original article: https://meirongdev.github.io/slides/guardrails/
- Local copy: [source.md](source/source.md)
