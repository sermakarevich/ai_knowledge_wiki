---
type: folder-index
title: mastra-ai/mastra
description: TypeScript agent/workflow framework with durable orchestration, storage, streaming UI adapters, and multi-target deployment
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T05:54:04Z
sources:
  - id: original
    resource: https://github.com/mastra-ai/mastra
  - id: local-copy
    resource: source/source.md
tags: [multi-agent-systems, typescript, agent-framework, workflows, observability]
---

# mastra-ai/mastra

Mastra is a TypeScript monorepo framework for building AI agents and durable workflows from prototype to production. It combines an agent loop plus explicit workflow engine with storage, memory, streaming client SDKs, server adapters, and deploy targets behind one surface. Start with the summary for the shape of the system, then use the digest and wiki pages for per-component detail.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the architecture, agent pipeline, key files, and gotchas.
2. Read [digest](digest.md) (~10 min) for per-component findings with file:line evidence.
3. Go deep in the wiki pages below for one component at a time.

## Read This Folder

- [summary](summary.md) — technical analysis: overview, architecture, agent, integrations, pipeline, key files, dependencies, usage, extensibility, limitations.
- [digest](digest.md) — per-component digest with verbatim evidence bullets and a five-move system synthesis.
- [explainer](explainer.md) — plain-language explainer of what this source is about.
- [critical_thinking](critical_thinking.md) — critical analysis of claims versus evidence.
- [questions](questions.md) — retrieval-practice questions with answers per component.
- [x_post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01 Overview](wiki/01-overview.md) | Framework definition, Agent/Workflow model, model routing, Studio, licensing |
| [02 Packages and Patches](wiki/02-packages-and-patches.md) | Monorepo runtime packages, private build/release tooling, pinned pnpm patches |
| [03 Agent SDKs and Auth](wiki/03-agent-sdks-and-auth.md) | ACP/Claude/Cursor/OpenAI agent wrappers, auth providers, SSO, RBAC |
| [04 Workflows and Workspaces](wiki/04-workflows-and-workspaces.md) | Inngest/Temporal durable engines, workspace sandboxes, workflow test-utils |
| [05 Stores and Templates](wiki/05-stores-and-templates.md) | Storage/vector adapters as composite stores, contract harness, starter templates |
| [06 Client SDKs and Code Mode](wiki/06-client-sdks-and-code-mode.md) | AI-SDK routes/streams, typed client-js, React hooks, sandboxed Code Mode |
| [07 Server Adapters and Signals](wiki/07-server-adapters-and-signals.md) | Framework server adapters, per-request context/abort, GitHub signals |
| [08 Explorations and Integrations](wiki/08-explorations-and-integrations.md) | Design spikes, search/fetch/voice integrations, OpenCode memory plugin |
| [09 MastraCode and Observability](wiki/09-mastracode-and-observability.md) | MastraCode product surface, tracing/metrics/logging pipeline and exporters |
| [10 Browser and Channels](wiki/10-browser-and-channels.md) | Agent/Stagehand/Firecrawl browsers, viewer, Discord/Slack channels |
| [11 Embedders and Examples](wiki/11-embedders-and-examples.md) | VoyageAI embeddings/rerankers, runnable demo apps |
| [12 Deployers and Docs](wiki/12-deployers-and-docs.md) | Cloud/Cloudflare/Netlify/Vercel/sandbox deployers, docs site |
| [13 PubSub and Scripts](wiki/13-pubsub-and-scripts.md) | Redis/Valkey/GCP event transports, repo automation scripts |
| [14 Test Fixtures and Voice](wiki/14-test-fixtures-and-voice.md) | Workflow-builder fixture, voice provider monorepo |
| [15 E2E Tests and EE](wiki/15-e2e-tests-and-ee.md) | Verdaccio local-registry E2E harness, Enterprise license text |
| [16 Top-level-files](wiki/16-top-level-files.md) | Review automation, workspace policy, lint/format, TS build, test orchestration |
| [17 Agents and Changeset](wiki/17-agents-and-changeset.md) | Repo agent skills, changesets config and pending release notes |
| [18 Claude and Cursor](wiki/18-claude-and-cursor.md) | Agent-skill library, plugin pin, docs MCP server config |
| [19 .dev and .github](wiki/19-dev-and-github.md) | Local backing services, ownership, intake, CI actions and workflows |
| [20 .husky and .mastracode](wiki/20-husky-and-mastracode.md) | Pre-commit hook, slash commands, triage/review skills, critical paths |
| [21 OpenCode and Superset Config](wiki/21-opencode-and-superset.md) | OpenCode agent pin, Superset sandbox lifecycle script |

## Original Source

- Upstream: [mastra-ai/mastra](https://github.com/mastra-ai/mastra)
- Local copy: [source/source.md](source/source.md)
