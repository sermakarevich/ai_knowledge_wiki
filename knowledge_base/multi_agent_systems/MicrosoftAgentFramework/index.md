---
type: index
title: microsoft/agent-framework
description: Folder index for the microsoft/agent-framework research — summary, digest, explainer, wiki pages, and retrieval materials.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T10:40:00Z
sources:
  - id: original
    resource: https://github.com/microsoft/agent-framework
  - id: local-copy
    resource: source/source.md
tags: [ai-agents, multi-agent-systems, llm-orchestration, microsoft-foundry]
---

# microsoft/agent-framework

Microsoft Agent Framework is an open, multi-language framework for building production-grade AI agents and multi-agent workflows in Python, .NET, and Go. This folder collects a technical summary, a verbatim digest, nine wiki pages covering each repo area, and study materials (explainer, critical analysis, questions, X draft).

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the full technical analysis: problem space, architecture, pipeline, and gotchas.
2. Then read [digest](digest.md) (~10 min) for the per-area key points in condensed form — every line is a verbatim copy from the wiki pages.
3. Then go deep into the wiki pages below (e.g. [01](wiki/01-overview.md), [03](wiki/03-python.md), [05](wiki/05-declarative-agents.md)) for evidence-backed detail, using [explainer](explainer.md) for plain-language background and [questions](questions.md) for retrieval practice.

## Read This Folder

- [summary](summary.md) — full technical analysis (overview, architecture, pipeline, files, dependencies, gotchas).
- [digest](digest.md) — condensed per-area digest; lines are verbatim copies of wiki key points.
- [explainer](explainer.md) — plain-language explainer: what the framework is, why it matters, how it works.
- [critical_thinking](critical_thinking.md) — critical analysis: claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [questions](questions.md) — retrieval-practice questions with answers, one or more per wiki page.
- [x_post](x_post.md) — the draft post for X about this source, with long version and angle notes.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview — product promise, fit criteria, quickstarts, sample ladder, troubleshooting |
| [02](wiki/02-dotnet.md) | dotnet — .NET SDK layout, agent abstractions, build/test commands, release surface, verify-samples |
| [03](wiki/03-python.md) | Python SDK — uv monorepo, core package, lazy API sync, lifecycle states, orchestration builders, hosting state |
| [04](wiki/04-docs.md) | docs — FAQs, ADRs (output split, tools, skills, structured output), package design, specs |
| [05](wiki/05-declarative-agents.md) | declarative-agents — YAML Prompt agents and Workflow action lists run via declarative builders |
| [06](wiki/06-github.md) | .github — issue/PR intake, CODEOWNERS/labels, App-token auth, composite actions, policy scripts, CI gates |
| [07](wiki/07-top-level-files.md) | Top-Level-Files — hygiene, contribution, security, support, transparency, community rules |
| [08](wiki/08-devcontainer.md) | .devcontainer — Python 3 and C# (.NET) devcontainer images, features, workspaces, extensions |
| [09](wiki/09-go.md) | Go — pointer noting the Go SDK lives in the external agent-framework-go repo |

## Original Source

- Upstream repository: [microsoft/agent-framework](https://github.com/microsoft/agent-framework)
- Local copy: [source](source/source.md)
