---
type: index
title: VRSEN/agency-swarm
description: Org-chart multi-agent orchestration layer over the OpenAI Agents SDK with directional flows, shared context, and FastAPI/MCP serving.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T09:38:10Z
sources:
  - id: original
    resource: https://github.com/VRSEN/agency-swarm
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, openai-agents-sdk, orchestration, tool-use]
---

# VRSEN/agency-swarm

Agency Swarm is a Python framework for building production multi-agent systems as an org chart over the OpenAI Agents SDK. Agents carry distinct roles, tools, and instructions, and collaborate through directional `communication_flows` with shared run-scoped context. This folder holds a summary, a verbatim digest, ten wiki pages, and analysis files for working through the repository.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the problem, architecture, pipeline, and trade-offs.
2. Then read [digest](digest.md) (~10 min) for the per-area bullet detail with file:line grounding.
3. Then go deep in the wiki pages in order, using [questions](questions.md) to check recall and [explainer](explainer.md) whenever the jargon gets dense.

## Read This Folder

- [summary](summary.md) — technical overview of the framework.
- [digest](digest.md) — per-area digest with verbatim bullets.
- [explainer](explainer.md) — plain-language explainer of the ideas.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, verdict.
- [questions](questions.md) — retrieval-practice questions covering every wiki page.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01-overview](wiki/01-overview.md) | Framework positioning, org-chart model, roles, flows, persistence, quickstart |
| [02-src](wiki/02-src.md) | Framework runtime: Agency, Agent, SendMessage/Handoff, threads, context, serving |
| [03-docs](wiki/03-docs.md) | Mintlify manual: context, guardrails, FastAPI/MCP serving, streaming, LiteLLM |
| [04-examples](wiki/04-examples.md) | Runnable demos: collaboration, context, streaming, files, UIs, FastAPI, MCP |
| [05-tests](wiki/05-tests.md) | Pytest harness: fixtures, deterministic model, integration and unit suites |
| [06-top-level-files](wiki/06-top-level-files.md) | Root files: ignores, lint hooks, agent policy, LiteLLM build hook, TS config |
| [07-github](wiki/07-github.md) | Issue/PR templates, Dependabot, CI, stale-closing, live tests, PyPI publish |
| [08-claude](wiki/08-claude.md) | Phased Claude sub-agent builder: research, PRD, scaffold, tools, QA |
| [09-cursor](wiki/09-cursor.md) | Single always-applied IDE rule for writing documentation |
| [10-run](wiki/10-run.md) | Environment bootstrap script for building and testing the repo |

## Original Source

- Upstream: [https://github.com/VRSEN/agency-swarm](https://github.com/VRSEN/agency-swarm)
- Local copy: [source/source.md](source/source.md)
