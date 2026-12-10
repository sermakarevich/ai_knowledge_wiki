---
type: index
title: "apache/burr"
description: "Index for the apache/burr research folder: summary, digest, wiki pages, and study aids."
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T10:47:20Z
sources:
  - id: original
    resource: https://github.com/apache/burr
  - id: local-copy
    resource: source/source.md
tags: [state-machines, ai-agents, persistence, observability]
---

# apache/burr

Apache Burr is a Python state-machine framework for decision-making applications (chatbots, agents, simulations) built from plain functions. This folder distills the repository into a summary, a verbatim digest, eleven wiki pages, and study aids. Start with the summary, deepen with the digest, then branch into the wiki pages for your topic.

## How to work through this (summary ~2 min → digest ~10 min → wiki pages)

1. Read [summary](summary.md) (~2 min) for the architecture, execution pipeline, and key trade-offs.
2. Read [digest](digest.md) (~10 min) for the per-component briefs plus the system-in-five-moves synthesis.
3. Dive into the wiki pages below for one component at a time, then self-test with [questions](questions.md) and argue with [critical_thinking](critical_thinking.md).

## Read This Folder

- [summary](summary.md) — technical overview of the repository.
- [digest](digest.md) — condensed per-component brief (verbatim from wiki pages).
- [explainer](explainer.md) — guided explanation of the source.
- [critical_thinking](critical_thinking.md) — challenges, limits, and counterpoints.
- [questions](questions.md) — retrieval-practice questions covering every wiki page.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview.md) | Overview — state-machine model, hello-world pattern, install and UI quickstart |
| [02](wiki/02-burr-core.md) | Burr core (`burr/`) — actions, State, Graph, Application, persistence, parallelism, hooks, CLI |
| [03](wiki/03-telemetry.md) | Telemetry — React tracking UI, routes, REST client, polling views, token costs |
| [04](wiki/04-examples.md) | Examples — runnable app library, contracts, RAG, multi-agent, serving patterns |
| [05](wiki/05-docs.md) | Docs — Sphinx site config, diataxis layout, install extras, API and UI reference |
| [06](wiki/06-website.md) | Website — Next.js marketing/download site, landing page, release artifacts |
| [07](wiki/07-tests.md) | Tests — core, persister, serde, tracking suites and release guardrails |
| [08](wiki/08-scripts.md) | Scripts — release builds, verification, licensing, and maintenance automation |
| [09](wiki/09-github-automation.md) | .github — issues, CI matrices, docs publishing, release validation, governance |
| [10](wiki/10-burr-redirect.md) | burr-redirect — code-less PyPI shim keeping `pip install burr` working |
| [11](wiki/11-top-level-files.md) | Top-Level Files — ASF identity, hygiene, formatting, and contributor workflow |

## Original Source

- Upstream repository: [apache/burr on GitHub](https://github.com/apache/burr)
- Local copy: [source/source.md](source/source.md)
