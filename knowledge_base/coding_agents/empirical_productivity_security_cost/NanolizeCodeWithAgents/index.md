---
type: index
title: Nanolize Code with Agents
description: Folder index for the Nanolize agent pipeline that rebuilds bloated repos into verified nano repos.
generated:
  by: claude/muse-spark-1.3-contributor
  at: '2026-12-10T17:42:44Z'
sources:
  - id: original
    resource: https://arxiv.org/pdf/2612.10354
  - id: local-copy
    resource: source/source.md
tags:
  - code-rewriting
  - ai-agents
  - verification
  - token-cost
---
# Nanolize Code with Agents

Nanolize rebuilds bloated software repositories from scratch into compact nano repositories that preserve behavior while cutting downstream agent token cost. It separates rewriting from verification behind an anti-hacking firewall with frozen checks and a deterministic verifier. This folder collects a summary, three reading levels, and five wiki pages covering method, experiments, and related work.

## How to work through this

Start with [summary](summary.md) (~2 min) for the TL;DR and key findings, then read [beginner](beginner.md) (~5 min) for plain-words definitions. Continue with [intermediate](intermediate.md) (~10 min) for the full pipeline and evidence, then [expert](expert.md) (~10 min) for claims-versus-evidence critique and applicability. Finish with the wiki pages in order for section-level detail.

## Read This Folder

- [summary](summary.md) — TL;DR, problem, main ideas, key findings, and future directions.
- [beginner](beginner.md) — Plain-words explainer with short sentences and a jargon decoder.
- [intermediate](intermediate.md) — Problem, ideas, pipeline, evidence, and how to apply it.
- [expert](expert.md) — Claims versus evidence, novelty, weaknesses, applicability, and verdict.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-nanolize-overview.md) | Overview, abstract, introduction, roles and firewall preview, and evaluation scope |
| [02](wiki/02-method-pipeline.md) | Method: roles, tools, pipeline stages, anti-hacking firewall, frozen checks, specification-driven rewriting, parallel mode |
| [03](wiki/03-experiments-results.md) | Experiments: setup, downstream task-cost evaluation, main rewriting results, and code analysis |
| [04](wiki/04-related-work.md) | Related work: coding agents and rewriting, behavioral verification, and agent token cost |
| [05](wiki/05-conclusion-references.md) | References [1]–[52] bibliography |

## Original Source

- Original paper: [Nanolize Code with Agents](https://arxiv.org/pdf/2612.10354)
- Local copy: [source/source.md](source/source.md)
