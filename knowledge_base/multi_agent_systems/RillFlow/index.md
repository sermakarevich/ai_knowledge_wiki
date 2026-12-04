---
type: index
title: weibocom/rill-flow
description: Folder index for the weibocom/rill-flow research folder: summary, digest, explainer, critical thinking, questions, X post, and wiki pages.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T11:48:27Z
sources:
  - id: original
    resource: https://github.com/weibocom/rill-flow
  - id: local-copy
    resource: source/source.md
tags: [workflow-orchestration, dag-engine, http-executors, llm-plugins]
---

# weibocom/rill-flow

Rill Flow is a distributed workflow orchestration service that parses YAML/JSON flow descriptors into validated DAGs and dispatches tasks to HTTP executors, LLM plugins, and sub-flows. This folder holds distilled research notes on the repository: start with the summary, go deeper with the digest and wiki pages, then test yourself with questions. The critical thinking note ends with a watch verdict for high-throughput LLM-augmented orchestration use.

## How to work through this

1. Read [summary](summary.md) first (~2 min) for the technical overview: architecture, pipeline, key files, and tradeoffs.
2. Read [digest](digest.md) next (~10 min) for verbatim key points per component, in wiki order.
3. Dive into [wiki pages](#wiki) as needed, then check [critical thinking](critical_thinking.md), [questions](questions.md), and the [X post draft](x_post.md).

## Read This Folder

- [summary](summary.md) — technical analysis: overview, architecture, pipeline, key files, CLI, limitations, comparisons.
- [digest](digest.md) — per-component key points in wiki order, plus the system in five moves.
- [explainer](explainer.md) — plain-language explainer: what Rill Flow is, why it matters, how it works, where to use it.
- [critical_thinking](critical_thinking.md) — claims vs. evidence, novelty, weaknesses, applicability, verdict (watch).
- [questions](questions.md) — retrieval practice: one question per wiki page plus an evaluation question.
- [x_post](x_post.md) — the draft post for X about this source, with long version and angle notes.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview: orchestration service purpose, scale targets, visual editing, deployment |
| [02](wiki/02-github.md) | .github: SonarCloud build, docker deploy-and-test, release and release-ui workflows |
| [03](wiki/03-docker.md) | docker: Tomcat image, six-service Compose stack, tracing, DB seeding |
| [04](wiki/04-docs.md) | docs: sample flow YAMLs, branching and foreach patterns, mock executor services |
| [05](wiki/05-executors.md) | Executors: FastAPI and Spring Boot sample task services, sync/async dispatch |
| [06](wiki/06-flow-graph.md) | flow-graph: Vue3/X6 visual DAG editor, QianKun micro-app, node and mapping models |
| [07](wiki/07-flow-let.md) | flow-let: FastAPI reverse-proxy sidecar, sync/async forwarding with callback |
| [08](wiki/08-rill-flow-common.md) | rill-flow-common: error model, HTTP envelope, DTOs, auth and serialization utilities |
| [09](wiki/09-rill-flow-dag.md) | rill-flow-dag: DAG engine core, parsing, validation, traversal and Redis state |
| [10](wiki/10-rill-flow-impl.md) | rill-flow-impl: auth, dynamic config, HTTP invocation, Redis storage, switches |
| [11](wiki/11-rill-flow-interfaces.md) | rill-flow-interfaces: task model POJOs, dispatcher extension point, HTTP contracts |
| [12](wiki/12-rill-flow-plugins.md) | rill-flow-plugins: PF4J Aliyun and ChatGPT LLM dispatcher plugins |
| [13](wiki/13-rill-flow-service.md) | rill-flow-service: submit gating, protocol dispatch, storage tiers, isolation |
| [14](wiki/14-rill-flow-task-template.md) | rill-flow-task-template: MySQL template persistence, DAO operations, view models |
| [15](wiki/15-rill-flow-test.md) | rill-flow-test: Spock integration harness, register-submit-poll SUCCEED checks |
| [16](wiki/16-rill-flow-trigger.md) | rill-flow-trigger: Kafka and cron triggers, Trigger SPI, Redis persistence |
| [17](wiki/17-rill-flow-ui.md) | rill-flow-ui: Vue3 management console, definitions, instances, templates, graph handoff |
| [18](wiki/18-rill-flow-web.md) | rill-flow-web: WAR entrypoint, Spring wiring, FlowController REST surface |
| [19](wiki/19-top-level-files.md) | top-level-files: gitignore, Lombok config, Chinese onboarding and first flow |

## Original Source

- Upstream: https://github.com/weibocom/rill-flow
- Local copy: [source/source.md](source/source.md)
