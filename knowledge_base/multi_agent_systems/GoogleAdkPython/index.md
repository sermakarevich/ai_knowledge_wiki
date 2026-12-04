---
type: index
title: "google/adk-python"
description: "Index for google/adk-python: code-first Python agent framework with graph Workflow orchestration, Runner runtime, and Cloud Run / Vertex AI deployment."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T05:26:47Z
sources:
  - id: original
    resource: https://github.com/google/adk-python
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, agent-framework, workflow-orchestration, google-cloud]
---

# google/adk-python

Google's Agent Development Kit (ADK) 2.0 is a code-first Python framework for building, evaluating, and deploying multi-agent systems. Its core is the `Agent` plus graph-based `Workflow` pair executed by the `Runner` runtime with sessions, tools, and A2A serving. Start with the summary, then the digest, then the ten wiki pages for full detail.

## How to work through this

1. Read [Summary](summary.md) (~2 min) for the architecture, Runner pipeline, and key files.
2. Read [Digest](digest.md) (~10 min) for verbatim key points from all ten wiki pages plus the five-move synthesis.
3. Work through the Wiki table below in order for full per-component evidence, then test yourself with [Questions](questions.md).
4. For a non-technical version see [Explainer](explainer.md); for claims-vs-evidence see [Critical thinking](critical_thinking.md).

## Read This Folder

- [Summary](summary.md) — technical analysis: architecture, Runner pipeline, files, CLI, gotchas.
- [Digest](digest.md) — verbatim key points per wiki page plus the system in five moves.
- [Explainer](explainer.md) — plain-language version of this source.
- [Critical thinking](critical_thinking.md) — claims vs. evidence and limitations.
- [Questions](questions.md) — retrieval practice covering every wiki page (Q1–Q16).
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | ADK 2.0 promise, Agent/Workflow pair, run and deploy commands |
| [02](wiki/02-src.md) | `src/google/adk` package: lazy exports, Runner, Session/State, workflow primitives |
| [03](wiki/03-agents.md) | `.agents` skills: builder, architecture, debug, review, setup, style |
| [04](wiki/04-docs.md) | Developer guides: agents, A2A, context, sessions, tools, evaluation |
| [05](wiki/05-tests.md) | Verification harness: benchmarks, integration suites, unit tests |
| [06](wiki/06-github.md) | GitHub automation: templates, release-please, CI, release chain |
| [07](wiki/07-contributing.md) | Contributor guide, architecture, sample layout, serving routes |
| [08](wiki/08-scripts.md) | Dev/CI/release helpers: lint, constraints, changelog, DB migration |
| [09](wiki/09-top-level-files.md) | Root packaging, lint, test, and docs-pointer files |
| [10](wiki/10-gemini.md) | `.gemini` assistant context-file configuration |

## Original Source

- Upstream repository: [google/adk-python](https://github.com/google/adk-python)
- Local copy: [source/source.md](source/source.md)
