---
type: index
title: triggerdotdev/trigger.dev
description: Folder index for the Trigger.dev durable TypeScript task platform research
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T10:55:37Z
sources:
- id: original
  resource: https://github.com/triggerdotdev/trigger.dev
- id: local-copy
  resource: source/source.md
tags: [durable-tasks, typescript, background-jobs, self-hosting]
---
# triggerdotdev/trigger.dev

Trigger.dev is an open-source platform for durable, long-running TypeScript tasks with retries, queues, and observability. This folder collects a summary, digest, and 22 wiki pages covering its SDKs, run engine, apps, hosting, and repo operations. Use it to decide whether to trial Trigger.dev for agent and background workloads.

## How to work through this

Start with [summary](summary.md) (~2 min) for the architecture, pipeline, and key files. Then read [digest](digest.md) (~10 min) for verbatim key points per component plus the five-move synthesis. Then go deep on the wiki pages in order, using [explainer](explainer.md) for plain-language background, [critical_thinking](critical_thinking.md) for claims-vs-evidence, and [questions](questions.md) for retrieval practice.

## Read This Folder

- [Summary](summary.md) — technical analysis: overview, architecture, durable task, pipeline, key files, dependencies, CLI, extensibility, limitations.
- [Digest](digest.md) — per-component In-one-sentence plus Key points with verbatim source citations and five-move synthesis.
- [Explainer](explainer.md) — plain-language guide: what Trigger.dev is, why it matters, how it works, where to use it, jargon decoder.
- [Critical thinking](critical_thinking.md) — claims vs evidence, new vs repackaged, weaknesses, applicability, verdict: trial.
- [Questions](questions.md) — 20 retrieval prompts with answers covering every wiki page plus an adoption evaluation.
- [X post](x_post.md) — the draft post for X about this source, with long version, reply, and angle note.

## Wiki

| Page | Covers |
| --- | --- |
| [01-overview](wiki/01-overview.md) | Platform definition, no-timeout durable tasks, feature and task model |
| [02-packages](wiki/02-packages.md) | Public SDKs, CLI, core runtime, react-hooks, schema-to-json |
| [03-internal-packages](wiki/03-internal-packages.md) | Private run lifecycle, persistence, analytics, auth, platform services |
| [04-apps](wiki/04-apps.md) | Supervisor container execution and Remix webapp API/dashboard/engine |
| [05-ai](wiki/05-ai.md) | Contributor reference notes: migrations, repo layout, vitest usage |
| [06-docs](wiki/06-docs.md) | Mintlify MDX docs site, authoring conventions, navigation config |
| [07-hosting](wiki/07-hosting.md) | Docker Compose stack and Helm chart self-hosting topology |
| [08-docker](wiki/08-docker.md) | Webapp image, local-dev compose stacks, boot scripts, observability configs |
| [09-base-images](wiki/09-base-images.md) | Pinned Debian node/bun task-container base images |
| [10-scripts](wiki/10-scripts.md) | Queue recovery, Docker helpers, release and SDK-docs utilities |
| [11-tests](wiki/11-tests.md) | Playwright e2e plus Prisma setup/teardown helpers |
| [12-patches](wiki/12-patches.md) | pnpm patches against published packages |
| [13-oxlint-plugins](wiki/13-oxlint-plugins.md) | Custom lint rules for redirects, Prisma filters, run-ops residency, Zod imports |
| [14-rules](wiki/14-rules.md) | Versioned agent rules for defining and triggering v4 tasks |
| [15-server-changes](wiki/15-server-changes.md) | User-facing server-only release-note entries |
| [16-github-automation](wiki/16-github-automation.md) | Issue templates, CI/CD checks, publishes, releases, bot audits |
| [17-changeset](wiki/17-changeset.md) | Changesets release configuration for versioning and changelogs |
| [18-claude](wiki/18-claude.md) | Agent operating system: review rules, agents, skills |
| [19-cursor](wiki/19-cursor.md) | Cursor editor config: commands, MCP server, task and test rules |
| [20-zed](wiki/20-zed.md) | Zed editor build-packages task |
| [21-configs](wiki/21-configs.md) | Shared base TypeScript compiler preset |
| [22-top-level-files](wiki/22-top-level-files.md) | Root metadata, env defaults, lint/format, workspace, test and release orchestration |

## Original Source

- Upstream: [https://github.com/triggerdotdev/trigger.dev](https://github.com/triggerdotdev/trigger.dev)
- Local copy: [source/source.md](source/source.md)
