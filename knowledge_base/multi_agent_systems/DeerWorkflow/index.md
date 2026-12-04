---
type: index
title: deerwork-ai/deer-workflow
description: Folder index for the deer-workflow Dynamic Workflow runtime research — summary, digest, wiki pages, and analysis.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T10:20:26Z
sources:
  - id: original
    resource: https://github.com/deerwork-ai/deer-workflow
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, workflow-orchestration, coding-agents, observability]
---
# deerwork-ai/deer-workflow

deer-workflow is a code-first Dynamic Workflow runtime where TypeScript owns control flow and CLI-backed coding agents (Codex, Claude, Pi) do semantic work per node. Every run is observable via a phase-aware TUI or a JSONL event stream, and a bundled `workflow-creator` skill generates runnable workflow modules from natural language. This folder collects the summary, digest, wiki, and critical analysis of that runtime.

## How to work through this

Start with [summary](summary.md) (~2 min) for the architecture, contracts, and verdict. Then read [digest](digest.md) (~10 min) for verbatim key points per component plus the five-move system view. Then go deep into the [wiki pages](wiki/01-overview.md) in table order, using [questions](questions.md) for retrieval practice and [explainer](explainer.md) for a plain-language version.

## Read This Folder

- [summary](summary.md) — technical analysis: problem, architecture, module contract, pipeline, files, and limits.
- [digest](digest.md) — verbatim key points per component plus the system in five moves.
- [explainer](explainer.md) — plain-language walkthrough of what it is, why it matters, and how it works.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, and trial verdict.
- [questions](questions.md) — retrieval-practice questions with answers covering every wiki page.
- [x_post](x_post.md) — the draft post for X about this source, with long version and angle notes.

## Wiki table

| Page | Covers |
|---|---|
| [01-overview](wiki/01-overview.md) | Positioning, three design rules, quickstart, and Generator skill |
| [02-src](wiki/02-src.md) | Runtime: CLI entry, flow graph, Codex/Claude/Pi agents, events, runner, logging, TUI |
| [03-docs](wiki/03-docs.md) | Execution-model docs: getting-started guide and bilingual API reference |
| [04-skills](wiki/04-skills.md) | workflow-creator skill: module contract, bans, orchestration and artifact rules |
| [05-examples](wiki/05-examples.md) | blog-writer and deep-research demos: fan-out, failure tolerance, artifacts |
| [06-tests](wiki/06-tests.md) | bun:test suite: stub-CLI agents, CLI spawns, flow/runner/events/logging, TUI, examples |
| [07-top-level-files](wiki/07-top-level-files.md) | Repo roots: Bun/TS config, Prettier/ESLint gates, AGENTS.md contract, bilingual README |
| [08-github](wiki/08-github.md) | Publish workflow: release-triggered GitHub Packages publish via Bun |
| [09-husky](wiki/09-husky.md) | Pre-commit hook: lint-staged then typecheck |

## Original Source

- Upstream repository: [deerwork-ai/deer-workflow](https://github.com/deerwork-ai/deer-workflow)
- Local copy: [source/source.md](source/source.md)
