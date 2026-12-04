---
type: research-index
title: "PrefectHQ/ControlFlow"
description: Folder index for PrefectHQ/ControlFlow, a task-centric Python framework for agentic LLM workflows with typed tasks, specialized agents, and Prefect-observable flows, now archived into Marvin.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T12:45:37Z
sources:
  - id: original
    resource: https://github.com/PrefectHQ/ControlFlow
  - id: local-copy
    resource: source/source.md
tags: [ai-agents, llm-orchestration, task-workflows, prefect]
---

# PrefectHQ/ControlFlow

ControlFlow is a Python framework for building agentic AI workflows from observable typed tasks, specialized agents, and shared flows. The orchestrator compiles task history into LLM prompts, runs turn strategies with stop conditions, and coerces results to validated types. The repo is archived and its next-generation engine was merged into Marvin.

## How to work through this

1. Read the [summary](summary.md) (~2 min) for the plain-language story and architecture.
2. Read the [digest](digest.md) (~10 min) for every wiki page's key points.
3. Open the wiki pages below for details on the topic you need.

## Read This Folder

- [summary](summary.md): short technical overview of the repo
- [digest](digest.md): key points of every wiki page in one place
- [explainer](explainer.md): plain-language explanation
- [critical_thinking](critical_thinking.md): claims vs. evidence and a verdict
- [questions](questions.md): retrieval practice questions with answers
- [x_post](x_post.md): draft post for X about this source

## Wiki

| Page | Covers |
|------|--------|
| [01](wiki/01-overview.md) | Framework overview: tasks, agents, flows, typed results, interactivity, Prefect observability, archived status |
| [02](wiki/02-github.md) | Issue templates, label automation, release notes, CI testing, static analysis, CodeQL, PyPI publishing |
| [03](wiki/03-docs.md) | Mintlify docs: Tasks/Agents/Flows concepts, usage patterns, LLM/memory/default configuration, examples, glossaries |
| [04](wiki/04-examples.md) | Runnable scripts: structured runs, classification, interactive games, multi-agent debates, memory, orchestration controls, slackbot |
| [05](wiki/05-src.md) | Runtime source: Agent, Task, Flow, orchestrator, turn strategies, events/history, tools, memory, LLM adapters, entry points |
| [06](wiki/06-tests.md) | Test tree: agents, tasks, flows, graph, orchestration, run entrypoints, tools, memory, LLM wiring, fixtures |
| [07](wiki/07-top-level-files.md) | Root config: gitignore, interpreter pin, packaging includes, ruff and mypy hooks |

## Original Source

- Web: [PrefectHQ/ControlFlow](https://github.com/PrefectHQ/ControlFlow)
- Local copy: [source/source.md](source/source.md)
