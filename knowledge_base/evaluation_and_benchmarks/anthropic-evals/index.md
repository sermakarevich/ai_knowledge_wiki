---
type: folder-index
title: Demystifying evals for AI agents — Anthropic
description: Folder index for the Anthropic engineering guide on automated evals for AI agents, with summary, digest, wiki pages, and analysis files.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-11-13T07:53:03Z
sources:
  - id: original
    resource: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
  - id: local-copy
    resource: source/source.md
tags: [ai-agents, evals, llm-grading, eval-driven-development]
---

# Demystifying evals for AI agents \ Anthropic

This folder distills Anthropic's engineering guide on automated evals for AI agents. It covers eval anatomy (tasks, trials, graders, harnesses), per-agent-type recipes, non-determinism reporting, a zero-to-one startup roadmap, and how evals fit into a layered performance picture. Start with the summary, then go deeper as needed.

## How to work through this

- Read the [summary](summary.md) first (~2 min) for the core argument and findings.
- Read the [digest](digest.md) next (~10 min) for section-by-section key points.
- Then open the [wiki pages](#wiki-pages) in order for full detail, and use [questions](questions.md) for retrieval practice.

## Read This Folder

- [Summary](summary.md) — human-readable TL;DR, main ideas, findings, and future directions.
- [Digest](digest.md) — per-section key points plus the argument in five moves.
- [Explainer](explainer.md) — plain-language version: practice exams, scoring rules, and starter recipe.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, what's new vs. repackaged, blind spots, applicability, verdict.
- [Questions](questions.md) — retrieval-practice questions with answers covering every wiki page.

## Wiki pages

| Page | Covers |
|------|--------|
| [01](wiki/01-introduction.md) | Why agents are hard to evaluate, eval structure and terms, grader types, capability vs. regression evals |
| [02](wiki/02-evaluating-coding-agents.md) | Eval recipes for coding, conversational, research, and computer-use agents; pass@k vs. pass^k |
| [03](wiki/03-zero-to-one-roadmap.md) | Zero-to-one roadmap: collect tasks, build harness and graders, maintain suites long-term |
| [04](wiki/04-evals-in-holistic-picture.md) | Six-method performance picture, staging guidance, conclusion, eval-framework appendix |

## Original Source

- Article: [Demystifying evals for AI agents — Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Local copy: [source/source.md](source/source.md)
