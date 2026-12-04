---
type: index
title: Ido-Levi/Hephaestus
description: Folder index for the Ido-Levi/Hephaestus research folder: summary, digest, explainer, critical thinking, questions, X post, and wiki pages.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T12:56:55Z
sources:
  - id: original
    resource: https://github.com/Ido-Levi/Hephaestus
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, agentic-coding, kanban-orchestration, validation-loops]
---

# Ido-Levi/Hephaestus

Hephaestus is a semi-structured multi-agent coding backend where agents spawn Kanban-ticketed tasks in any phase so workflows branch from discoveries. This folder holds distilled research notes on the repository: start with the summary, go deeper with the digest and wiki pages, then test understanding with questions. The critical thinking note ends with a watch verdict for production use as-is.

## How to work through this

1. Read [summary](summary.md) first (~2 min) for the technical overview: architecture, ticketed phase system, pipeline, key files, and tradeoffs.
2. Read [digest](digest.md) next (~10 min) for verbatim key points per component, in wiki order, plus the system in five moves.
3. Dive into the wiki pages below as needed, then check [critical thinking](critical_thinking.md), [questions](questions.md), and the [X post draft](x_post.md).

## Read This Folder

- [summary](summary.md) — technical analysis: overview, architecture, ticket system, pipeline, key files, limitations, comparisons.
- [digest](digest.md) — per-component key points in wiki order, plus the system in five moves.
- [explainer](explainer.md) — plain-language explainer: what Hephaestus is, why it matters, how it works, where to use it.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict (watch).
- [questions](questions.md) — retrieval practice: one question per wiki page plus an evaluation question.
- [x_post](x_post.md) — the draft post for X about this source, with long version and angle notes.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview: self-branching phase model, Kanban tickets, Guardian monitoring, five workflows |
| [02](wiki/02-src.md) | src: tmux/worktree agent lifecycle, phases, tickets, validation, auth, RAG, monitoring, MCP server, SDK |
| [03](wiki/03-example-workflows.md) | example_workflows: five ready-to-launch workflows with Phase objects, board configs, launch templates |
| [04](wiki/04-examples.md) | examples: demo PRD, Azure/Google configs, gitignore templates, nine sub-agent definitions |
| [05](wiki/05-tests.md) | tests: live integration suites, pytest units, dedup and validation flows, destructive runners |
| [06](wiki/06-frontend.md) | frontend: React 18 + Vite + Tailwind dashboard with routes, apiService, WebSocket, Kanban, phases |
| [07](wiki/07-top-level-files.md) | top-level-files: server/monitor/dev entrypoints, setup checks, MCP shims, env/config, benchmark helpers |
| [08](wiki/08-config.md) | config: CLI profiles, agent defaults, complexity scaling, memory scoring, monitoring thresholds |
| [09](wiki/09-scripts.md) | scripts: DB/Qdrant init, migrations, bootstrap, dev stack startup, reindex and maintenance helpers |
| [10](wiki/10-design-docs.md) | design_docs: Jira-like ticket tracking system with Kanban, semantic search, history |
| [11](wiki/11-website.md) | website: Docusaurus docs site with guides, core systems, SDK reference, GitHub Pages deploy |
| [12](wiki/12-claude.md) | .claude: three Task-invoked specialists for backend, docs auditing, React frontend |
| [13](wiki/13-github.md) | .github: funding metadata, six issue forms, Pages deployment workflow |
| [14](wiki/14-venv-mcp.md) | .venv-mcp: checked-in Python 3.10 venv with activation scripts and pinned console shims |

## Original Source

- Upstream: https://github.com/Ido-Levi/Hephaestus
- Local copy: [source/source.md](source/source.md)
