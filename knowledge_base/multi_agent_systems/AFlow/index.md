---
type: index
title: FoundationAgents/AFlow
description: Folder index for the AFlow automated agentic-workflow search framework — summary, digest, wiki pages, and analysis.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T12:32:09Z
sources:
  - id: original
    resource: https://github.com/FoundationAgents/AFlow
  - id: local-copy
    resource: source/source.md
tags: [agentic-workflows, workflow-optimization, mcts-search, llm-evaluation]
---
# FoundationAgents/AFlow

AFlow replaces hand-designed agentic workflows with LLM-proposed code edits searched via an MCTS-style loop. Start with the summary for the architecture and loop, then use the digest and wiki pages to trace benchmarks, runtime, workspace artifacts, and entry points.

## How to work through this

Read [summary](summary.md) (~2 min) for the full technical picture, then [digest](digest.md) (~10 min) for verbatim key points per component, then dip into the wiki pages in order for file-level evidence.

## Read This Folder

- [Summary](summary.md) — full technical analysis of the repo.
- [Digest](digest.md) — one-sentence plus key points per wiki page.
- [Explainer](explainer.md) — plain-language walkthrough of what AFlow does and where it fits.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, and verdict.
- [Questions](questions.md) — retrieval practice covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01-overview](wiki/01-overview.md) | Framework purpose, Node/Operator/Workflow/Optimizer/Evaluator components, datasets, quick start |
| [02-benchmarks](wiki/02-benchmarks.md) | BaseBenchmark harness, math/QA/code scoring rules, result columns |
| [03-config](wiki/03-config.md) | LLM endpoint YAML template (models, api_type, base_url, api_key, temperature) |
| [04-data](wiki/04-data.md) | Dataset download/extract pipeline, Drive registry, self-test |
| [05-scripts](wiki/05-scripts.md) | Async LLM client, formatters, operators, evaluator, graph optimizer, prompts, utils |
| [06-workspace](wiki/06-workspace.md) | Per-dataset round_1 workflows, prompts, template operators, schemas, manifests |
| [07-top-level-files](wiki/07-top-level-files.md) | run.py entrypoint, run_baseline.py, requirements.txt, .gitignore |

## Original Source

- Upstream: [FoundationAgents/AFlow](https://github.com/FoundationAgents/AFlow)
- Local copy: [source/source.md](source/source.md)
