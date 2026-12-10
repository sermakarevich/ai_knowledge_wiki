[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Hatchet is an orchestration engine for background tasks, AI agents, and durable workflows with queuing, retries, durability, monitoring, alerting, and logging (README.md:7, README.md:31).
## Key points
- Hatchet orchestrates background tasks, AI agents, and durable workflows at scale for Python, TypeScript, Go, and Ruby apps, usable via Hatchet Cloud or self-hosting (README.md:31).
- The design target is correctness, reliability, horizontal scalability, and observability, using Postgres as the durability layer for both the task runtime and the observability system to ease self-hosting (README.md:53).
- Task primitives include one-off fire-and-forget and fire-and-wait functions, configurable retries with exponential backoff, cron jobs, scheduled runs, worker-label/affinity routing, event-based triggering with listeners, and webhook triggering (README.md:63, README.md:64, README.md:65, README.md:66, README.md:67, README.md:68).
- Workflow primitives include durable tasks for fault-tolerant long-running workflows, DAGs for pipelines, and pause/resume via durable sleep, event waits, or both (README.md:72, README.md:73, README.md:74).
- Scale controls include task priority, static and dynamic (per-user) rate limits, concurrency-based fair scheduling on dynamic keys, and worker slots bounding work per worker (README.md:78, README.md:79, README.md:80, README.md:81).
- Observability and management are real-time web UI with alerting/monitoring/logging, OpenTelemetry (built-in collector or external destinations), Prometheus metrics, plus multi-tenancy, users, and roles by default (README.md:85, README.md:86, README.md:87, README.md:88, README.md:89).
- Hatchet Cloud adds autoscaling with pay-as-you-go plans, multi-region deployments, SSO, and improved monitoring/logging/observability performance (README.md:93, README.md:94, README.md:95, README.md:96).
## Getting started
Local setup requires Docker and installs the Hatchet CLI, then starts the server (README.md:39):

```sh
curl -fsSL https://install.hatchet.run/install.sh | bash
hatchet --version
hatchet server start
```

The excerpt above is verbatim from README.md:41-45. The fastest cloud path is signing up for Hatchet Cloud, recommended even for future self-hosters to see a fully deployed platform (README.md:37). Full self-hosting and cloud docs live at `https://docs.hatchet.run` (README.md:47, README.md:102).
## When to use it
Use Hatchet for background tasks, AI agents, or other long-running workflows where correctness, reliability, horizontal scalability, and observability are essential (README.md:53). End-to-end workflow examples are published as cookbooks (README.md:55).
## Background tasks
- One-off background tasks defined as simple functions, fire-and-forget and fire-and-wait with subscriptions (README.md:63).
- Flexible configurable retry policies with optional exponential backoff (README.md:64).
- Cron jobs and scheduled runs for future execution (README.md:65).
- Routing on strict conditions (worker labels) or weighted worker-affinity rules (README.md:66).
- Event-based triggering and listeners for event-driven distributed systems (README.md:67).
- Webhook-based triggering from upstream data sources (README.md:68).
## Task orchestration and workflows
- Durable tasks for fault-tolerant, long-running workflows that recover from failure (README.md:72).
- DAGs (directed acyclic graphs) for data pipelines and simple workflows, with a guide on choosing durable tasks vs. DAGs (README.md:73).
- Complex pause/resume via durable sleep, event waits, or a combination (README.md:74).
## Scale
| Control | Purpose stated in README |
|---|---|
| Priority | Critical tasks run before non-latency-sensitive tasks like backfills (README.md:78) |
| Rate limiting | Third-party APIs or per-user limits via dynamic rate limits (README.md:79) |
| Fair scheduling (concurrency) | Concurrency limit for tasks based on dynamic keys (README.md:80) |
| Worker slots | Workers cannot take on more work than they can handle (README.md:81) |
## Monitoring, observability, and management
Real-time web UI with alerting, monitoring, and logging (README.md:85); OpenTelemetry via built-in collector or external destinations (README.md:86); Prometheus metrics (README.md:87); multi-tenant by default so one instance supports multiple teams (README.md:88); users and roles (README.md:89).
## Positioning vs alternatives
- Vs durable execution platforms (Temporal, DBOS): durable tasks are positioned as a drop-in replacement, adding end-to-end observability, scale features (rate limiting, complex routing, worker slot control), multi-tenancy/users/roles, and a single platform covering queue, DAG orchestration, and durable execution (README.md:122, README.md:124, README.md:125, README.md:126, README.md:128).
- Vs task queues (Celery, BullMQ): traditional queues trade durability for throughput, persisting tasks on the broker (Redis/RabbitMQ) only during execution with no persistent intermediate state or easy replay, while Hatchet is a durable queue persisting execution history up to a retention period for monitoring/debugging/durable tasks, at the cost of more resources (load-tested to 10k tasks/second) versus higher-throughput Redis/RabbitMQ systems (README.md:138, README.md:140).
- Vs DAG platforms (Airflow, Prefect, Dagster): those target data engineers, are higher latency/cost, and sell datastore integrations; Hatchet is recommended when writing own integrations/functions with throughput above 100/s, others when needing out-of-the-box stores/connectors (README.md:150, README.md:152, README.md:154).
## Community, support, and contributing
- Docs: `https://docs.hatchet.run` (README.md:102).
- Discord for maintainers/community, GitHub Issues for bug reports, GitHub Discussions for async technical discussion, email for Cloud support/billing/data deletion (README.md:108, README.md:109, README.md:110, README.md:111).
- Bugs via GitHub issues (README.md:162); contributors coordinate in the `#contributing` Discord channel (README.md:168).
## Repo layout covered by this page
The chunk's macro-component listing names the top-level tree this wiki series covers (README.md:170-187): `.claude/`, `.cursor/`, `.github/`, `api/`, `api-contracts/`, `cmd/`, `contributing/`, `examples/`, `frontend/`, `hack/`, `internal/`, `pkg/`, `sdks/`, `sql/`, `top-level-files/`. No truncated files are noted in this chunk.
**Covers:** README.md (repo purpose, features, positioning); top-level macro-component listing (`.claude/`, `.cursor/`, `.github/`, `api/`, `api-contracts/`, `cmd/`, `contributing/`, `examples/`, `frontend/`, `hack/`, `internal/`, `pkg/`, `sdks/`, `sql/`, `top-level-files/`)
