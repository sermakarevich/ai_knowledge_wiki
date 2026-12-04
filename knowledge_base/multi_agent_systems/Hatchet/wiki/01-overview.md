[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Hatchet is a self-hostable orchestration engine for background tasks, AI agents, and durable workflows with queuing, retries, durability, monitoring, alerting, and logging.
## Key points
- Hatchet is a platform for orchestrating background tasks, AI agents, and durable workflows at scale (README.md:31).
- Applications can be written in Python, TypeScript, Go and Ruby, and run via Hatchet Cloud or self-hosting (README.md:31).
- The platform provides queuing, automatic retries, durability, real-time monitoring, alerting, and logging (README.md:31).
- It targets systems where correctness, reliability, horizontal scalability, and observability are essential, using Postgres as the durability layer for both task runtime and observability to ease self-hosting (README.md:53).
- Local startup is via the Hatchet CLI on MacOS, Linux or WSL with Docker installed, using `hatchet server start` (README.md:39).
- Hatchet is a durable task queue that persists full execution history up to a retention period, load-tested to 10k tasks/second at higher resource cost than Redis/RabbitMQ-backed queues (README.md:140).
- The repo top level spans `api/`, `api-contracts/`, `cmd/`, `examples/`, `frontend/`, `internal/`, `pkg/`, `sdks/`, `sql/` plus config/tooling dirs (01-overview.md:172).
---
## Purpose and positioning
Hatchet is described as "An orchestration engine for background tasks, AI agents, and durable workflows" (README.md:7) and defined as "a platform for orchestrating background tasks, AI agents, and durable workflows at scale" (README.md:31). It supports "applications written in Python, TypeScript, Go and Ruby" usable "as a service through Hatchet Cloud or self-hosting" (README.md:31), providing "a full platform for queuing, automatic retries, durability, real-time monitoring, alerting, and logging" (README.md:31).

Design differentiator: "it uses Postgres as a durability layer for both the task runtime and the observability system, making it particularly easy to self-host" (README.md:53), for "systems where **correctness, reliability, horizontal scalability, and observability** are essential" (README.md:53).

## Getting started
Fastest path is signing up for Hatchet Cloud "even if you plan on self-hosting, so you can have a look at what a fully-deployed Hatchet platform looks like" (README.md:37). Local run requires the Hatchet CLI plus Docker (README.md:39):

```sh
curl -fsSL https://install.hatchet.run/install.sh | bash
hatchet --version
hatchet server start
```
(README.md:41)

Full self-hosting and cloud docs are at `https://docs.hatchet.run` (README.md:47); end-to-end workflow examples are in the cookbooks (README.md:55).

## Background tasks
| Capability | Verbatim description | Source |
|---|---|---|
| Background tasks | "one-off background tasks defined as simple functions" with "fire-and-forget and fire-and-wait tasks with subscriptions" | README.md:63 |
| Retries | "flexible and configurable retry policies for tasks, with optional exponential backoff" | README.md:64 |
| Cron / scheduled | "Cron jobs and scheduled runs for scheduling tasks at some point in the future" | README.md:65 |
| Task routing | "based on strict conditions, like **worker labels**, or more complex, weighted scheduling rules using **worker affinity**" | README.md:66 |
| Event triggering | "Event-based triggering and listeners to build event-driven, highly distributed systems" | README.md:67 |
| Webhook triggering | "for easily triggering Hatchet tasks from upstream data sources" | README.md:68 |

## Task orchestration and workflows
| Capability | Verbatim description | Source |
|---|---|---|
| Durable tasks | "for building fault-tolerant, long-running workflows which can easily recover from failure" | README.md:72 |
| DAGs | "[DAGs (directed acyclic graphs)] for building data pipelines and simple workflows" | README.md:73 |
| Pause/resume | "Complex pause/resume conditions using durable sleep, event waits, or a combination of both" | README.md:74 |

Durable tasks are positioned as "a drop-in replacement for Temporal or DBOS workflows" plus "End-to-end observability of durable tasks using OpenTelemetry, monitoring and logging", "Features built for running workflows at scale, such as rate limiting, complex routing, and worker-level slot control", and "Multi-tenancy, users and roles supported out of the box" (README.md:122). Hatchet can be "a general-purpose queue, a DAG-based orchestrator, a durable execution engine, or all three" (README.md:128).

## Scale
| Capability | Verbatim description | Source |
|---|---|---|
| Priority | "so that critical tasks can run before tasks which aren't latency sensitive, like backfill jobs" | README.md:78 |
| Rate limiting | "to deal with third-party APIs, or even to enforce per-user rate limits using **dynamic rate limits**" | README.md:79 |
| Fair scheduling | "using Hatchet's concurrency policies, which can set a concurrency limit for tasks based on dynamic keys" | README.md:80 |
| Worker slots | "for ensuring that workers cannot take on more work than they can handle" | README.md:81 |

## Monitoring, observability, and management
- "Real-time web UI with alerting, monitoring, and logging" (README.md:85).
- "OpenTelemetry (using Hatchet's built-in collector or external destinations)" (README.md:86).
- "Prometheus metrics" (README.md:87).
- "**Multi-tenant** by default, so a single Hatchet instance can support multiple teams" (README.md:88).
- "Users and roles" (README.md:89).

Hatchet Cloud adds "Autoscaling and pay-as-you-go plans", "Multi-region deployments", "SSO", and "Improved performance for monitoring, logging, and observability" (README.md:93).

## Hatchet vs alternatives
- Vs Durable Execution Platforms (Temporal, DBOS): durable tasks plus observability, scale features, and multi-tenancy; centralizes "async and background processing in a single platform" (README.md:118).
- Vs Task Queues (Celery, BullMQ): traditional queues "trade off durability for throughput" persisting tasks on the broker "while the task is executing, but are not persisted afterwards", with "no persistent intermediate state" and difficult replay; Hatchet "persists the history of all executions (up to a defined retention period)" for "monitoring, debugging and durable task features" at "10k tasks/second" with higher resource use than Redis/RabbitMQ (README.md:134).
- Vs DAG-based platforms (Airflow, Prefect, Dagster): those are "built with data engineers in mind, and aren't designed to run as part of a high-volume application" being "higher latency and higher cost" with datastore connectors as the selling point; use Hatchet when writing own integrations and needing ">100/s" throughput, others when wanting out-of-box connectors (README.md:146).

## Top-level layout
Macro components listed in the chunk (01-overview.md:170):

`.claude/`, `.cursor/`, `.github/`, `api/`, `api-contracts/`, `cmd/`, `contributing/`, `examples/`, `frontend/`, `hack/`, `internal/`, `pkg/`, `sdks/`, `sql/`, `top-level-files/` (01-overview.md:172).

Community/support channels are Discord, GitHub Issues, GitHub Discussions, and `contact@hatchet.run` for Cloud/billing support (README.md:108); bugs go via GitHub issues (README.md:162) and contributions are coordinated in `#contributing` on Discord (README.md:168).

**Covers:** `README.md` (repo purpose, features, comparisons, getting started), top-level macro-component layout
