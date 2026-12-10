---
type: index
title: openai/openai-agents-python
description: Folder index for the openai-agents-python research set — summary, digest, wiki pages, and study aids.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T11:37:03Z
sources:
  - id: original
    resource: https://github.com/openai/openai-agents-python
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, llm-orchestration, tool-use, guardrails]
---

# openai/openai-agents-python

This folder distills the OpenAI Agents Python SDK (v0.23.1): a lightweight runtime for composing LLM calls into multi-turn, multi-agent workflows with tools, handoffs, guardrails, sessions, and tracing. Start with the summary for the shape of the system, then use the digest and wiki pages for per-component detail with file-level evidence.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the architecture, run modes, and key trade-offs.
2. Read [digest](digest.md) (~10 min) for the condensed per-component brief, then drill into wiki pages for full evidence.
3. Work the wiki pages in order, then test yourself with the questions file.

## Read This Folder

- [summary](summary.md) — technical analysis: overview, architecture, runner loop, files, dependencies, gotchas.
- [digest](digest.md) — condensed per-component brief with verbatim key points.
- [explainer](explainer.md) — plain-language walkthrough of what the SDK is and how it fits together.
- [critical_thinking](critical_thinking.md) — critical analysis of what the evidence actually proves.
- [questions](questions.md) — retrieval-practice questions with answers covering every wiki page.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | The OpenAI Agents SDK is a lightweight, provider-agnostic Python framework for building multi-agent workflows over text, sandbox, realtime, and voice run modes. |
| [02](wiki/02-agents.md) | The `.agents/` tree is the repo's maintainer-assistant scaffolding: long-lived SDK implementation contracts under `.agents/references/` plus explicitly-invoked workflow skills under `.agents/skills/`. |
| [03](wiki/03-github.md) | The `.github/` tree is the repo's governance and automation layer: ownership, issue/PR templates, release procedure, dependency policy, helper scripts, and CI/release workflows. |
| [04](wiki/04-docs.md) | The `docs/` tree is the SDK's reference site, with English guides for every runtime surface plus generated API stubs, LLM indexes, and `ja`/`ko`/`zh` translations. |
| [05](wiki/05-examples.md) | The `examples/` tree is a 297-file executable corpus demonstrating every SDK surface — text patterns, tools, handoffs, MCP, memory, model adapters, realtime/voice/live, and sandbox workspaces — plus the runner that executes them in auto mode. |
| [06](wiki/06-integration-tests.md) | The `integration_tests` component exercises the exact wheel/sdist produced by `uv build` after installing it into clean virtual environments across live-model, service-backed, packaging, and security profiles. |
| [07](wiki/07-src.md) | `src` holds the entire `agents` SDK runtime — agent definition, the `Runner` turn loop, tools, models, sessions, guardrails, handoffs, MCP, realtime, voice, tracing, and sandbox execution. |
| [08](wiki/08-tests.md) | The `tests/` tree is the SDK's unit and scenario suite that proves runner, session, model-adapter, realtime, voice, sandbox, MCP, and tracing behavior with scripted doubles and hermetic fixtures. |
| [09](wiki/09-top-level-files.md) | Root-level files configure line endings, ignored paths, formatting, docs site, type checking, release automation, and contributor/security rules for the repo. |

## Original Source

- Upstream repository: [openai/openai-agents-python](https://github.com/openai/openai-agents-python)
- Local copy: [source/source.md](source/source.md)
