---
type: index
title: conductor-oss/conductor
description: Folder index for the conductor-oss/conductor durable execution platform research.
generated:
  by: claude/muse-spark-1.3-contributor
  at: 2026-10-08T09:41:27Z
sources:
  - id: original
    resource: https://github.com/conductor-oss/conductor
  - id: local-copy
    resource: source/source.md
tags: [durable-execution, workflow-orchestration, ai-agents, microservices]
---

# conductor-oss/conductor

Conductor is an open-source durable execution platform for microservices and AI-agent workflows, with a server-side deterministic engine and versioned JSON workflow graphs. This folder distills the repository into a layered set of notes: start with the summary and digest, then go deep in the sixteen wiki pages. Use the questions and critical analysis to test understanding before reusing any claim.

## How to work through this

1. Read [summary](summary.md) (~2 min) for the technical overview: problem, architecture, execution pipeline, and key files.
2. Read [digest](digest.md) (~10 min) for sixteen verbatim-sourced sections plus the five-move synthesis of the whole system.
3. Work through the [wiki pages](#wiki) in order for full per-component evidence, then use [questions](questions.md) for retrieval practice and [critical thinking](critical_thinking.md) for claims-vs-evidence caveats.

## Read This Folder

- [Summary](summary.md) — technical analysis: overview, architecture, workflow model, pipeline, key files, dependencies, CLI, extensibility, limitations.
- [Digest](digest.md) — sixteen verbatim-sourced section digests plus the system in five moves.
- [Explainer](explainer.md) — plain-language introduction to what Conductor is and why it matters.
- [Critical thinking](critical_thinking.md) — claims vs. evidence, strengths, gaps, and truncated-evidence caveats.
- [Questions](questions.md) — eighteen retrieval-practice questions with answers covering every wiki page.
- [X post](x_post.md) — the draft post for X about this source.

## Wiki

| Page | Covers |
|---|---|
| [01](wiki/01-overview.md) | Overview: durable execution platform for microservices, AI agents, and adaptive graphs |
| [02](wiki/02-agent-tooling-and-ci.md) | Agent tooling and CI: docs agent, playback actions, CI gates, agentspan runtime, AI providers |
| [03](wiki/03-messaging-amqp-and-annotations.md) | AMQP event queues, proto annotations plus generator, S3 payload/file storage |
| [04](wiki/04-event-queues-and-cassandra.md) | SQS event queue, Azure Blob storage, Cassandra persistence, shared common models |
| [05](wiki/05-core-engine-and-clients.md) | Core engine: decider, task mappers, system-task execution, events, DAO contracts, clients |
| [06](wiki/06-docs-e2e-and-es-persistence.md) | Docs site, Docker-backed E2E harness, ES6 deprecation stub and ES7 index DAO |
| [07](wiki/07-search-storage-and-build.md) | ES8 index DAO, local Conductor and GCS file storage, pinned Gradle wrapper |
| [08](wiki/08-grpc-and-hooks.md) | gRPC transport: proto modules, POJO-mapper, blocking clients, Spring server services |
| [09](wiki/09-system-tasks-and-kafka.md) | HTTP, JSON-JQ, and Kafka-publish system tasks plus the Kafka event-queue provider |
| [10](wiki/10-llm-mysql-and-nats.md) | LLM playback recordings, MySQL persistence, NATS core / JetStream / Streaming queues |
| [11](wiki/11-opensearch-and-polyglot-clients.md) | OpenSearch index backends (stub plus v2/v3) and polyglot SDK pointers |
| [12](wiki/12-postgres-and-redis-api.md) | Postgres payload storage and persistence, Jedis abstraction, Redis concurrency limit |
| [13](wiki/13-redis-and-rest.md) | Redis topologies, Redisson lock, Redis DAOs, and the Spring MVC REST API |
| [14](wiki/14-scheduler-server-and-schemas.md) | Scheduler service and per-backend DAOs, JSON schemas, scripts, server boot |
| [15](wiki/15-sqlite-and-test-harness.md) | SQLite DAO layer, task-status webhook listener, Spock/JUnit test harness |
| [16](wiki/16-ui-and-top-level.md) | Legacy UI and ui-next frontends, workflow-status listeners, top-level build files |

## Original Source

- Upstream repository: [conductor-oss/conductor](https://github.com/conductor-oss/conductor)
- Local copy: [source/source.md](source/source.md)
