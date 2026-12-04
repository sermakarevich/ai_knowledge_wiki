---
type: index
title: flyteorg/flyte
description: Folder index for the flyteorg/flyte research folder: summary, digest, explainer, critical thinking, questions, X post, and wiki pages.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T12:51:21Z
sources:
  - id: original
    resource: https://github.com/flyteorg/flyte
  - id: local-copy
    resource: source/source.md
tags: [ml-orchestration, kubernetes, durable-execution, model-serving]
---

# flyteorg/flyte

Flyte 2 is a Kubernetes-native orchestration backend for typed ML pipelines, model serving, and agents with Postgres-backed runs, TaskAction CRs, and content-addressed caching. This folder holds distilled research notes on the repository: start with the summary, go deeper with the digest and wiki pages, then test yourself with questions. The critical thinking note ends with a trial verdict for self-hosted versus Union.ai use.

## How to work through this

1. Read [summary](summary.md) first (~2 min) for the technical overview: architecture, pipeline, key files, and tradeoffs.
2. Read [digest](digest.md) next (~10 min) for verbatim key points per component, in wiki order.
3. Dive into [wiki pages](#wiki) as needed, then check [critical thinking](critical_thinking.md), [questions](questions.md), and the [X post draft](x_post.md).

## Read This Folder

- [summary](summary.md) — technical analysis: overview, architecture, pipeline, key files, CLI, limitations, comparisons.
- [digest](digest.md) — per-component key points in wiki order, plus the system in five moves.
- [explainer](explainer.md) — plain-language explainer: what Flyte is, why it matters, how it works, where to use it.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict (trial).
- [questions](questions.md) — retrieval practice: one question per wiki page plus an evaluation question.
- [x_post](x_post.md) — the draft post for X about this source, with long version and angle notes.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview: Flyte 2 runtime purpose, Python SDK surface, serving, install |
| [02](wiki/02-github.md) | .github: PR conventions, CI, devbox tests, publishing, releases, bots |
| [03](wiki/03-actions.md) | actions: ConnectRPC service persisting actions as TaskAction CRs |
| [04](wiki/04-app.md) | app: Knative KServices with control/data-plane split and TTL cache |
| [05](wiki/05-boilerplate.md) | boilerplate: vendored scaffolding, Make targets, hooks, CI workflows |
| [06](wiki/06-cache-service.md) | Cache Service: output-URI records and heartbeat reservations in Postgres |
| [07](wiki/07-charts.md) | Charts: Helm installs, generated ConfigMaps/Secrets, ingress, co-pilot |
| [08](wiki/08-dataproxy.md) | dataproxy: signed URLs, offloaded inputs, logs, literal translation |
| [09](wiki/09-docker.md) | Docker: devbox k3s image, preloading, bootstrap, embedded Postgres |
| [10](wiki/10-docs.md) | docs: backend design, proto codegen, Docker CI, Settings RFC |
| [11](wiki/11-events.md) | Events: thin events-service proxy forwarding to run service |
| [12](wiki/12-executor.md) | Executor: TaskAction operator, plugins, event batching, GC |
| [13](wiki/13-flytecopilot.md) | flytecopilot: sidecar downloader/uploader and error mapping |
| [14](wiki/14-flyteidl2.md) | flyteidl2: Protobuf IDL contracts and Go literal helpers |
| [15](wiki/15-flyteplugins.md) | flyteplugins: task-plugin library and plugin-machinery framework |
| [16](wiki/16-flytestdlib.md) | flytestdlib: shared Go stdlib for config, storage, cache, observability |
| [17](wiki/17-gen.md) | gen: generated Go/Python/Rust/TypeScript bindings for flyteidl2 |
| [18](wiki/18-manager.md) | Manager: unified flyte-manager binary running all services |
| [19](wiki/19-monitoring.md) | Monitoring: Grafana dashboards over OTLP RPC metrics via Prometheus |
| [20](wiki/20-runs.md) | runs: execution-record store, triggers, identity, settings, watches |
| [21](wiki/21-scripts.md) | Scripts: CI Docker wrapper, rustfs starter, Helm version stamper |
| [22](wiki/22-secret.md) | Secret: K8s-Secret microservice with webhook cache invalidation |
| [23](wiki/23-top-level-files.md) | top-level-files: ignores, codegen, mocks, lint, ownership, toolchains |

## Original Source

- Upstream: https://github.com/flyteorg/flyte
- Local copy: [source/source.md](source/source.md)
