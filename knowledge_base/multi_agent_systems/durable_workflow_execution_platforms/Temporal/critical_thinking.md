> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: temporalio/temporal

## Claims vs. evidence
- Claim: "durable execution" lets developers build scalable apps "without sacrificing
  productivity or reliability" (digest §1, `README.md:33-34`). Evidence in-repo is
  architectural, not empirical: event-sourced history with replay, automatic retries,
  and sharded ownership — no benchmarks, failure-injection results, or SLO data ship
  with the repo itself.
- Claim: the server "automatically handles intermittent failures and retries failed
  operations." Substantiated structurally: three Frontend→History retry points with
  capped handler retries, shard-aware history routing with `ShardOwnershipLost`
  redirect, DLQ capture for terminal failures, and circuit breakers on outbound
  Nexus/callback paths (wiki 13-docs, 07-client, 17-service).
- Claim: mature, production-proven (Cadence fork, Temporal Technologies). Plausible and
  consistent with the repo's weight — versioned multi-backend schemas, XDC replication,
  ~200 functional suites, flake/bisect CI tooling — but several deep-dives
  (history-service, nexus, schedules, workflow-lifecycle) were truncated in the digest,
  so load-bearing internals are only partially verifiable from these materials.
- Claim of easy local onboarding (`brew install temporal`, `start-dev`, samples, Web UI
  at :8233) is concrete and checkable; the `temporaltest` SQLite-backed `TestServer`
  further evidences a real effort to lower the test-driving cost (wiki 01, 19).

## Genuinely new vs. repackaged
- Genuinely new: CHASM — a durable state-component framework (persisted component trees,
  `Engine` transitions with idempotency/conflict policies, pure vs. side-effect task
  split with validators, registry-keyed libraries for workflow/scheduler/callback/Nexus).
  This generalizes beyond event-sourced workflows toward arbitrary durable state machines.
- Genuinely new (in degree): the HSM→CHASM migration bridge (`nexusworkflowref`),
  converting completion tokens across frameworks keyed by scheduled event ID — evidence
  of a live architectural transition, not a greenfield design.
- Repackaged well: the four-role split (frontend/history/matching/worker), task-queue
  dispatch with partitions and fair/backlog management, protobuf/gRPC contracts with
  generated mocks, and per-backend versioned schemas are standard distributed-systems
  practice executed at unusual depth — 76 history RPCs, 43 matching RPCs, 59 proto files.
- Repackaged thinly: the `.claude`/`.cursor` review skill and rule are single-file
  delegations to Copilot instructions — process hygiene, not technical substance.

## Weaknesses and blind spots
- Operational weight: four stateful services, history sharding, membership rings, and
  five persistence backends (Cassandra/MySQL/Postgres/SQLite/ES) imply serious
  deployment and upgrade cost; schema versions (cassandra 1.13, mysql 1.19, ES v14
  templates) signal a long migration tail for adopters.
- Determinism tax: workflows must be deterministic and side-effect-free, activities
  idempotent-or-non-retryable. For ML/agent workloads full of non-determinism (LLM calls,
  sampling, GPU kernels), this constraint pushes complexity into activity design.
- Visibility-store coupling: advanced visibility depends on Elasticsearch/OpenSearch;
  SQL visibility is a reduced substitute. Teams avoiding ES inherit a capability gap.
- Multi-cluster (XDC/global namespaces) is the most failure-prone surface (split-brain,
  replication DLQ, failover versions) and the hardest to verify from these materials —
  the NDC/XDC test contents were truncated.
- No performance or cost story in-repo: no throughput/latency numbers, no history-size
  guidance, no honest discussion of replay cost for long-running, event-heavy executions.
- Go-centric server: polyglot SDKs exist, but server contribution and deep debugging
  (`tdbg`, CHASM decoding) demand Go fluency.

## Applicability
- Direct fit where long-running, failure-prone orchestration must survive process and
  infrastructure restarts: ETL/ELT pipelines, model-training pipelines with retries and
  human-in-the-loop approvals, multi-step agent tool-use with durable checkpoints.
- CHASM's component/tree model maps naturally onto agent session state, scheduler-driven
  cron-like jobs, and Nexus-style cross-service calls between platform components.
- `temporaltest` + fault-injection harnesses offer a credible pattern for testing our own
  durable pipelines without standing up full clusters.
- **Relevance to my work**
  - AI/ML engineering: durable training/eval pipelines (checkpoint, retry, backfill),
    batch operations over experiment fleets, DLQ-style quarantine for poison tasks.
  - Agentic systems: workflow-as-code for multi-step agents, versioned transitions for
    safe state evolution, circuit breakers + retry budgets around flaky LLM/tool calls.
  - Elisity data platform: Temporal as the orchestration substrate for ingestion and
    transformation DAGs, namespace-per-tenant isolation, visibility search attributes
    for dataset/run lineage queries, archival to S3-compatible stores.

## What this changes
- Durable execution reframes reliability: instead of bolting retries/queues onto every
  service, push orchestration state into a system whose job is surviving failure — if
  the team accepts the determinism contract and the operational cost.
- CHASM suggests the future direction is durable state components, not just workflows;
  building narrowly on today's workflow API risks rework as HSM→CHASM migration proceeds.
- For build-vs-buy orchestration decisions, Temporal sets the bar any alternative
  (in-house queues, Airflow/Prefect/Dagster, step functions) must clear on exactly-once
  semantics, replay determinism, and multi-cluster failover.

## Verdict
Temporal's durable-execution core and CHASM generalization are substantive, but the
digest shows a heavyweight server with real adoption cost and gaps (determinism tax,
ES-coupled visibility, unverifiable XDC depths). The right move is hands-on validation:
stand up the dev server, port one representative Elisity pipeline plus one agentic
workflow, and measure operability before committing. **trial**
