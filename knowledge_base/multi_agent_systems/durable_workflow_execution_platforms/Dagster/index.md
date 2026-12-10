---
type: index
title: dagster-io/dagster
description: Asset-centric Python data orchestrator with schedule-sense-launch-observe loop, GraphQL control plane, and Helm deployment.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-10T05:46:16Z
sources:
  - id: original
    resource: https://github.com/dagster-io/dagster
  - id: local-copy
    resource: source/source.md
tags: [data-orchestration, asset-graph, kubernetes, python]
---

# dagster-io/dagster

Dagster is a cloud-native, asset-centric data pipeline orchestrator where Python functions declare data assets and the platform keeps them up to date. This folder distills the monorepo — Python runtime, React UI, docs, examples, Helm chart, and CI — into a summary, digest, and 15 wiki pages. Start here to orient, then drill into the runtime, frontend, and deployment layers.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the architecture, define-schedule-launch-execute-observe loop, and key files.
2. Read [digest](digest.md) (~10 min) for verbatim key points per component plus the five-move system narrative.
3. Deep-dive the wiki pages in order, then test yourself with [questions](questions.md) and pressure-test with [critical thinking](critical_thinking.md).

## Read This Folder

- [Summary](summary.md) — technical analysis: overview, architecture, asset graph, loop, files, deps, CLI, extensibility, gotchas.
- [Digest](digest.md) — per-component key points with file:line evidence and the system in five moves.
- [Explainer](explainer.md) — guided explanation of the source.
- [Critical thinking](critical_thinking.md) — challenges, limits, and trade-offs.
- [Questions](questions.md) — 15 retrieval questions with answers, one per wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01 Overview](wiki/01-overview.md) | Cloud-native orchestrator where users declare data assets as Python functions run at the right time |
| [02 python_modules](wiki/02-python-modules.md) | Python monorepo: runtime, GraphQL API, webserver, pipes protocol, cloud agent, libraries, automation |
| [03 js_modules](wiki/03-js-modules.md) | TypeScript/React Yarn monorepo building a Next.js static export shipped inside dagster-webserver |
| [04 docs](wiki/04-docs.md) | Docusaurus site plus Sphinx-to-MDX API pipeline, MDX components, and lint gates |
| [05 Examples](wiki/05-examples.md) | Runnable end-to-end projects: assets, jobs, schedules/sensors, dbt/Airlift/Spark integrations |
| [06 integration_tests](wiki/06-integration-tests.md) | Cross-package deployment suites plus kind/Helm/Postgres k8s test harness |
| [07 helm](wiki/07-helm.md) | Helm chart rendering all Kubernetes manifests from values.yaml with Pydantic schema and template tests |
| [08 .buildkite](wiki/08-buildkite.md) | Buildkite CI pipeline generated as YAML from Python step builders with change-aware skipping |
| [09 .github](wiki/09-github.md) | Collaboration governance and automation: ownership, conduct, templates, Dependabot, CI workflows |
| [10 Scripts](wiki/10-scripts.md) | Build, release, codegen, and maintenance toolbox for packages, schemas, GraphQL, and benchmarks |
| [11 Config](wiki/11-config.md) | Canonical shared Ruff lint/format configuration extended by OSS and internal repos |
| [12 .claude](wiki/12-claude.md) | Claude Code agents, slash commands, coding/workflow rules, tool permissions, docs skills |
| [13 ty](wiki/13-ty.md) | Two self-contained ty type-checking environments (airflow and master) partitioning the repo |
| [14 .tmp](wiki/14-tmp.md) | Scratch area holding only three identical Buildkite API authentication-error logs |
| [15 top-level-files](wiki/15-top-level-files.md) | Root files: ignores, lint/type/test hooks, Windows CI, sync config, Run API plan and spec |

## Original Source

- Upstream: [dagster-io/dagster](https://github.com/dagster-io/dagster)
- Local copy: [source/source.md](source/source.md)
