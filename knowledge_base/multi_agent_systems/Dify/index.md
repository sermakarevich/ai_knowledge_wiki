---
type: index
title: langgenius/dify
description: Open-source LLM app platform (workflow, RAG, agents, models, LLMOps) — orientation index for summary, digest, and wiki.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T11:54:00Z
sources:
  - id: original
    resource: https://github.com/langgenius/dify
  - id: local-copy
    resource: source/source.md
tags: [llm-apps, rag, agents, llmops, self-hosted]
---
# langgenius/dify

Dify is an open-source, self-hostable platform for building LLM apps from prototype to production. This folder distills the repo (v1.17.1): a Flask + Celery backend, Next.js console, standalone agent-run server, and Go sandbox runtime. Start with the summary, then the digest, then the wiki pages for component detail.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the technical overview: problem space, architecture, pipeline, and key files.
2. Read [digest](digest.md) (~10 min) for 20 verbatim-sourced sections, one per component, plus the system in five moves.
3. Go deep in the wiki pages (table below), then check [critical thinking](critical_thinking.md) and test yourself with [questions](questions.md).

## Read This Folder

- [Summary](summary.md) — technical analysis (v1.17.1): overview, architecture, pipeline, key files, CLI.
- [Digest](digest.md) — 20 verbatim-sourced sections plus the system in five moves.
- [Explainer](explainer.md) — plain-language guide: what Dify is, why it matters, how it works, where to use it.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict (trial).
- [Questions](questions.md) — 20 retrieval prompts (Q1–Q20), one per wiki page, with answers.
- [X post](x_post.md) — the draft post for X about this source (post, long version, reply, angle).

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview — platform, quick start, seven features, editions |
| [02](wiki/02-agents.md) | .agents — review/testing skills and rule-pack routing |
| [03](wiki/03-claude.md) | .claude — single PreToolUse Bash guard hook |
| [04](wiki/04-devcontainer.md) | .devcontainer — Python 3.12 container dev environment |
| [05](wiki/05-github.md) | .github — ownership, templates, CI, builds, deploys, i18n |
| [06](wiki/06-vite-hooks.md) | .vite-hooks — pre-commit staged-checks hook |
| [07](wiki/07-api.md) | api — Flask + Celery backend, transport, config, layering |
| [08](wiki/08-cli.md) | cli — difyctl catalog-driven CLI, login, distribution |
| [09](wiki/09-dev.md) | dev — setup, start, lint/format/type-check scripts |
| [10](wiki/10-dify-agent.md) | dify-agent — FastAPI agent-run server, layers, backends |
| [11](wiki/11-dify-agent-runtime.md) | dify-agent-runtime — Go shellctl sandbox, Landlock, snapshots |
| [12](wiki/12-docker.md) | docker — Compose self-hosting, services, env templates |
| [13](wiki/13-docs.md) | docs — setup, deployment, contributing, app migration |
| [14](wiki/14-e2e.md) | e2e — Cucumber + Playwright suite, orchestration, conventions |
| [15](wiki/15-packages.md) | packages — contracts, dev proxy, dify-ui, state/build utilities |
| [16](wiki/16-scripts.md) | scripts — ast-grep guards, unused-code check, stress harness |
| [17](wiki/17-sdks.md) | sdks — Node.js and PHP clients, auth, retry, streaming |
| [18](wiki/18-skills.md) | skills — Agent Skills for discovering and running difyctl ops |
| [19](wiki/19-web.md) | web — Next.js console/share UI, services, proxy, Docker image |
| [20](wiki/20-top-level-files.md) | top-level-files — coverage, lint, workspace, contributor conventions |

## Original Source

- Upstream: [langgenius/dify on GitHub](https://github.com/langgenius/dify)
- Local copy: [source/source.md](source/source.md)
