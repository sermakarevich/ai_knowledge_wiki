---
type: index
title: langflow-ai/langflow
description: Visual flow builder for RAG and multi-agent AI applications with REST, MCP, and A2A serving
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T13:03:18Z
sources:
  - id: original
    resource: https://github.com/langflow-ai/langflow
  - id: local-copy
    resource: source/source.md
tags: [langflow, rag, multi-agent, low-code, mcp]
---

# langflow-ai/langflow

Langflow is a visual platform for building and deploying RAG pipelines and multi-agent AI applications, with Python source access per component. Every saved flow is servable as REST API endpoints and as an MCP server tool. This folder holds a technical summary, a verbatim digest, and 14 wiki pages covering the full repo tree.

## How to work through this

Start with [summary](summary.md) (~2 min) for the architecture, pipeline, and key files. Then read [digest](digest.md) (~10 min) for verbatim per-component facts with source citations. Then go deep into the [wiki pages](wiki/01-overview.md) listed below for full detail on each directory.

## Read This Folder

- [summary](summary.md) — technical analysis: architecture, flows, pipeline, key files, dependencies, CLI, extensibility, limitations
- [digest](digest.md) — verbatim digest of all 14 wiki pages with source citations
- [explainer](explainer.md) — plain-language explainer of what Langflow is and why it matters
- [critical_thinking](critical_thinking.md) — claims vs. evidence and critical analysis
- [questions](questions.md) — retrieval-practice questions with answers, one per wiki page plus a synthesis question
- [x_post](x_post.md) — the draft post for X about this source

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview — visual agent/workflow platform, API + MCP serving, playground, local install |
| [02](wiki/02-agents.md) | .agents — agent-skill playbooks (SKILL.md) and rule catalogs for review, refactor, test, i18n, a11y |
| [03](wiki/03-cursor.md) | .cursor — Cursor editor docs-development rule and Biome config pointer |
| [04](wiki/04-devcontainer.md) | .devcontainer — reproducible UV-Python container, VS Code settings, Codespaces demo flow |
| [05](wiki/05-github.md) | .github — issue forms, path filters, CI/test workflows, release, docker, docs/i18n/security bots |
| [06](wiki/06-release-artifacts.md) | .release-artifacts — wheel staging dir letting nightly/local builds reuse release Dockerfiles |
| [07](wiki/07-deploy.md) | deploy — 10-service Docker Compose production stack with Traefik, Postgres, Celery, observability |
| [08](wiki/08-docker.md) | docker — production, backend-only, enterprise, frontend-nginx, dev, CDK, and Render images |
| [09](wiki/09-docker-example.md) | docker_example — minimal two-service Postgres-backed local Compose sample |
| [10](wiki/10-docs.md) | docs — Docusaurus 3 site: build, versioning, API references, contributor contracts |
| [11](wiki/11-regressions.md) | regressions — per-release YAML log of known breaks with triage/resolved/blocking status |
| [12](wiki/12-scripts.md) | scripts — dev/build/release automation: a11y, component index, CI gates, bundles, migrations |
| [13](wiki/13-src.md) | src — product tree: FastAPI backend, lfx engine, React frontend, bundles, SDK, Stepflow |
| [14](wiki/14-top-level-files.md) | top-level-files — root config, review, build, test, release, and deploy files |

## Original Source

- Upstream: [langflow-ai/langflow](https://github.com/langflow-ai/langflow)
- Local copy: [source/source.md](source/source.md)
