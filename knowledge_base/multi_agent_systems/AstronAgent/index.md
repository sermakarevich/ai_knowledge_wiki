---
type: folder-index
title: iflytek/astron-agent
description: Enterprise Agentic Workflow platform combining workflow DSL, ReAct agents, RAG, MCP/tools, RPA, and team governance in one self-hosted deploy.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T11:14:30Z
sources:
  - id: original
    resource: https://github.com/iflytek/astron-agent
  - id: local-copy
    resource: source/source.md
tags: [agentic-workflows, enterprise-agents, rpa, rag]
---

# iflytek/astron-agent

Astron Agent is iFLYTEK's open-source, self-hosted platform for building production agent apps from versioned workflow graphs, ReAct agents, RAG knowledge, and native RPA execution. Start with the summary for the architecture and publish-as-API pipeline, then use the digest and wiki pages to trace console, core services, deployment, and operations detail.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the problem, architecture, DSL, pipeline, and gotchas.
2. Read [digest](digest.md) (~10 min) for verbatim key points per component plus the five-move synthesis.
3. Go deep in the [wiki pages](#wiki) below, then check [critical thinking](critical_thinking.md) and test yourself with [questions](questions.md).

## Read This Folder

- [Summary](summary.md) — technical analysis: architecture, DSL graph, execution pipeline, files, dependencies, gotchas.
- [Digest](digest.md) — one-sentence plus verbatim key points per wiki page and the system in five moves.
- [Explainer](explainer.md) — plain-language intro: what it is, why it matters, how it works, where to use it.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict.
- [Questions](questions.md) — retrieval practice: one question per wiki page plus an adoption evaluation.
- [X post](x_post.md) — the draft post for X about this source, with long version and reply.

## Wiki

| Page | Covers |
|---|---|
| [01-overview](wiki/01-overview.md) | Platform definition, enterprise rationale, capabilities, Compose vs Helm quick start, licensing |
| [02-gemini](wiki/02-gemini.md) | Gemini Code Assist review config: strict HIGH-severity-only comments, no PR summary |
| [03-github](wiki/03-github.md) | Issue forms, code owners, PR template, CI/build/release workflows, reward accounting |
| [04-console](wiki/04-console.md) | React frontend plus Spring Boot hub/toolkit: chat, workflows, spaces, Casdoor auth |
| [05-core](wiki/05-core.md) | FastAPI agent/workflow/knowledge/memory/plugin services plus Go tenant service |
| [06-docker](wiki/06-docker.md) | Compose deployment plane, secret bootstrap, nginx gateway, RPA and RAGFlow stacks |
| [07-docs](wiki/07-docs.md) | VitePress site, gateway integration contract, streaming/resume, observability |
| [08-examples](wiki/08-examples.md) | Importable workflow DSL gallery: metadata contract, secrets scrubbing, lint gate |
| [09-faq](wiki/09-faq.md) | Setup, config, model, feature, and troubleshooting answers for operating the platform |
| [10-helm](wiki/10-helm.md) | Kubernetes chart: install flow, ingress deny-routing, generated secrets |
| [11-makefiles](wiki/11-makefiles.md) | Multi-language build/check/test automation, project detection, comment enforcement |
| [12-website](wiki/12-website.md) | Retained static landing page vs live VitePress docs site and its page implementation |
| [13-top-level-files](wiki/13-top-level-files.md) | Root governance: ignores, pre-commit gates, agent instructions, maintainers, license |

## Original Source

- Upstream repository: [iflytek/astron-agent](https://github.com/iflytek/astron-agent)
- Local copy: [source/source.md](source/source.md)
