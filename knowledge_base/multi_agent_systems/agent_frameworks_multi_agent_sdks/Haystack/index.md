---
type: index
title: deepset-ai/haystack
description: Folder index for the deepset-ai/haystack research pack — orientation, reading order, and links to every note.
generated:
  by: claude/sonnet
  at: 2026-10-08T11:43:22Z
sources:
  - id: original
    resource: https://github.com/deepset-ai/haystack
  - id: local-copy
    resource: source/source.md
tags: [rag, llm-agents, pipelines, orchestration-framework, evaluation]
---

# deepset-ai/haystack

Haystack is an open-source Python orchestration framework for building production RAG systems and tool-using agents with explicit control over retrieval, routing, memory, and generation. This folder holds a layered research pack: a 2-minute summary, a 10-minute digest of verbatim evidence, thirteen wiki pages covering every macro-component, plus explainer, critical analysis, retrieval questions, and a draft X post.

## How to work through this

1. Start with [summary](summary.md) (~2 min) for the architecture, pipeline contract, and key trade-offs.
2. Move to [digest](digest.md) (~10 min) for verbatim key-point evidence from every wiki page plus the five-move system view.
3. Go deep in the wiki pages below for one component at a time, then test yourself with [questions](questions.md).

## Read This Folder

- [Summary](summary.md) — technical analysis: architecture, pipeline contract, RAG/agent paths, files, limits.
- [Digest](digest.md) — verbatim key points per component plus the system in five moves.
- [Explainer](explainer.md) — plain-language walkthrough of what Haystack is and how it fits together.
- [Critical thinking](critical_thinking.md) — claims vs. evidence and critical analysis.
- [Questions](questions.md) — retrieval practice: one question per wiki page plus an evaluation scenario.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview — framework purpose, installation, features, telemetry, macro-component map |
| [02](wiki/02-clusterfuzzlite.md) | .clusterfuzzlite — pinned OSS-Fuzz build image, Atheris harness compilation, seed corpus |
| [03](wiki/03-github.md) | .github — CI/test/release workflows, CODEOWNERS, Dependabot, labeler, contributor automation |
| [04](wiki/04-docker.md) | Docker — Haystack 2.x base image, multi-stage pinned Dockerfile, docker-bake orchestration |
| [05](wiki/05-docs-website.md) | Docs-website — Docusaurus 3 site, versioning, reference generation, search/MCP endpoints |
| [06](wiki/06-e2e.md) | e2e — live RAG, evaluation, and PDF extraction pipelines gated on OPENAI_API_KEY |
| [07](wiki/07-examples.md) | Examples — pointer README redirecting to the external haystack-cookbook repo |
| [08](wiki/08-haystack.md) | Haystack core package — @component + Pipeline, Agent loop, State, hooks, tools, stores |
| [09](wiki/09-pydoc.md) | pydoc — haystack-pydoc-tools YAML configs generating API reference from docstrings |
| [10](wiki/10-releasenotes.md) | releasenotes — reno changelog schema, per-PR note files, upgrade and security notes |
| [11](wiki/11-scripts.md) | scripts — platform components MDX generator and release-note backtick linter |
| [12](wiki/12-test.md) | Test — unit/integration suite, fixtures, serialization round-trips, fuzz targets, live gating |
| [13](wiki/13-top-level-files.md) | Top-Level Files — Hatch workflow, lint/hygiene, licensing, security scope, v2-to-v3 migration |

## Original Source

- Upstream repository: [deepset-ai/haystack](https://github.com/deepset-ai/haystack)
- Local copy: [source/source.md](source/source.md)
