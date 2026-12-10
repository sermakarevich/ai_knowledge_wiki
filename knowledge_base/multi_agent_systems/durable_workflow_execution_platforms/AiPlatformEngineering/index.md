---
type: index
title: caipe-io/ai-platform-engineering
description: Governed, self-hosted AI agent platform for platform engineering with Dynamic Agents, MCP tools, AgentGateway, and OpenFGA authorization.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T12:01:24Z
sources:
  - id: original
    resource: https://github.com/caipe-io/ai-platform-engineering
  - id: local-copy
    resource: source/source.md
tags: [ai-agents, platform-engineering, mcp, governance, kubernetes]
---
# caipe-io/ai-platform-engineering

CAIPE is an open-source, governance-first platform for building and operating AI agents for platform engineering. Agents run through a Next.js BFF, Dynamic Agents runtime, and AgentGateway proxy with Keycloak identity, OpenFGA authorization, and audit logging. Start here to navigate the summary, digest, plain-language explainer, and 15 wiki pages.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the technical overview: problem space, architecture, execution pipeline, and key files.
2. Read [digest](digest.md) (~10 min) for verbatim key points per component, each linked to its wiki page.
3. Go deeper: [explainer](explainer.md) for the plain-language version, [critical_thinking](critical_thinking.md) for claims vs. evidence, [questions](questions.md) for retrieval practice, then the wiki pages below in order.

## Read This Folder

- [summary](summary.md) — technical analysis: overview, architecture, pipeline, files, dependencies, usage, extensibility, gotchas.
- [digest](digest.md) — 109 verbatim key points grouped per component with wiki links, plus the system in five moves.
- [explainer](explainer.md) — plain-language explainer of what CAIPE is and how it works.
- [critical_thinking](critical_thinking.md) — critical analysis: claims vs. evidence, novelty, limits, and pilot verdict.
- [questions](questions.md) — 15 retrieval questions (one per wiki page) plus an adoption evaluation.
- [x_post](x_post.md) — the draft post for X about this source: enforce at the proxy, not the prompt.

## Wiki

| Page | Covers |
| --- | --- |
| [01](wiki/01-overview.md) | Overview — what CAIPE is, community, entry points, 14-component repo layout |
| [02](wiki/02-ai-platform-engineering.md) | ai_platform_engineering — audit service, dynamic agents, autonomous scheduling, skills/MCP, RAG, chat integrations |
| [03](wiki/03-ui.md) | UI — Next.js BFF and web UI, chat flow, auth/RBAC gating, admin surfaces |
| [04](wiki/04-docs.md) | docs — Docusaurus site, installs, runtime flow, APIs, layered security |
| [05](wiki/05-charts.md) | Charts — parent Helm chart, 16 aliased MCP servers, conditional services, rag-stack |
| [06](wiki/06-deploy.md) | deploy — AgentGateway JWT plus OpenFGA extAuthz, Keycloak, bridge, EKS/Kind examples |
| [07](wiki/07-config.md) | config — versioned YAML seeds reconciled into MongoDB as config-driven records |
| [08](wiki/08-tests.md) | tests — streaming conformance benchmark, integration shells, RBAC suite, Helm/unit tests |
| [09](wiki/09-scripts.md) | Scripts — OpenFGA backfills, team-membership migrations, RBAC validators, Keycloak/chart utilities |
| [10](wiki/10-github.md) | .github — CODEOWNERS, issue forms, actions, PR-size bot, CI/prebuild/release, guardrails |
| [11](wiki/11-claude.md) | .claude — Claude skill library: persistence, integration testing, first-install, streaming, quality gates, spec-driven dev |
| [12](wiki/12-cursor.md) | .cursor — nine speckit slash-commands, git guard hook, IDE rules |
| [13](wiki/13-specify.md) | .specify — Spec-Driven Development source of truth: constitution, specs, workflow, gates, scripts |
| [14](wiki/14-opencode.md) | .opencode — pinned OpenCode plugin stack via package-lock.json |
| [15](wiki/15-top-level-files.md) | Top Level Files — review posture, agent rules, Compose entry points, project metadata |

## Original Source

- Upstream: [caipe-io/ai-platform-engineering](https://github.com/caipe-io/ai-platform-engineering)
- Local copy: [source/source.md](source/source.md)
