---
type: index
title: darkrishabh/agent-skills-eval
description: Folder index for the agent-skills-eval research topic — a TypeScript SDK and CLI that A/B-tests Agent Skills with_skill vs without_skill with an LLM judge.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-19T09:00:12Z
sources:
  - id: original
    resource: https://github.com/darkrishabh/agent-skills-eval
  - id: local-copy
    resource: source/source.md
tags: [agent-skills, eval-harness, llm-judge, context-engineering]
---

# darkrishabh/agent-skills-eval

`agent-skills-eval` is a TypeScript SDK + CLI test runner that proves whether an Agent Skills `SKILL.md` improves model behavior by running each eval twice — `with_skill` versus a `without_skill` baseline — and having a judge model grade both outputs side by side. This folder holds a technical summary, a verbatim digest, per-component wiki pages, critical analysis, retrieval questions, and a draft X post about the repo. Start with the summary, then the digest, then the wiki pages for full detail.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the architecture, eval pipeline, CLI surface, and limitations.
2. Read [digest](digest.md) (~10 min) for the verbatim per-component key points and the five-move system overview.
3. Deep-dive the wiki pages in order (overview → top-level files), then [explainer](explainer.md), [critical_thinking](critical_thinking.md), and self-test with [questions](questions.md).

## Read This Folder

- [summary](summary.md) — technical analysis: overview, pipeline, skill eval unit, files, CLI, extensibility, gotchas.
- [digest](digest.md) — verbatim key-point digest of all wiki pages plus the system in five moves.
- [explainer](explainer.md) — plain-language explainer: what the runner does, why it matters, how the five-step loop works.
- [critical_thinking](critical_thinking.md) — critical analysis: claims vs evidence, novelty, weaknesses, applicability, verdict.
- [questions](questions.md) — retrieval practice: nine Q&A pairs covering every wiki page.
- [x_post](x_post.md) — the draft post for X about this source (post, long version, reply, angle notes).

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | What agent-skills-eval is: the with_skill vs without_skill eval loop, quickstart, workspace artifacts, judge grading |
| [02](wiki/02-github.md) | Issue/PR templates, Dependabot, and CI/docs/publish/CodeQL automation |
| [03](wiki/03-docs.md) | Artifact contract semantics, static marketing site, and the experimental native-runtime contract |
| [04](wiki/04-examples.md) | Minimal runnable fixture: runner YAML, SKILL.md, evals JSON, and three-row CSV |
| [05](wiki/05-src.md) | Eval-execution core: discovery, dual-mode runner, LLM judge plus tool assertions, providers, artifacts, CLI, reporters |
| [06](wiki/06-test.md) | Test suite: runtime isolation, CLI, grading, and HTTP contracts with mocked providers |
| [07](wiki/07-top-level-files.md) | Editor rules, git ignores, locked npm tree, security policy, and TypeScript config |

## Original Source

- Upstream repo: [darkrishabh/agent-skills-eval](https://github.com/darkrishabh/agent-skills-eval)
- Local copy: [source/source.md](source/source.md)
