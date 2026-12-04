# Technical Analysis: hatchet-dev/hatchet

**Repository:** https://github.com/hatchet-dev/hatchet
**Version analyzed:** unknown
**Date:** 2026-10-10
**Wiki:** [[index]]

## 1. Overview

Hatchet is a self-hostable orchestration engine for background tasks, AI agents, and durable workflows with queuing, retries, durability, monitoring, alerting, and logging (01-overview.md:3). The problem space is async and background processing where correctness, reliability, horizontal scalability, and observability are essential: one-off functions, cron/scheduled runs, event-driven fan-out, DAG pipelines, long-running fault-tolerant workflows with pause/resume, priority/fair scheduling, rate limiting, and worker-level slot control (01-overview.md:31, 01-overview.md:40, 01-overview.md:49).

The repo addresses it as a single platform combining three roles: general-purpose queue, DAG orchestrator, and durable execution engine (01-overview.md:47). Applications are written in Python, TypeScript, Go, and Ruby and run via Hatchet Cloud or self-hosting (01-overview.md:6). The design differentiator is Postgres as the durability layer for both task runtime and observability, simplifying self-hosting at the cost of higher resource use than Redis/RabbitMQ-backed queues; full execution history is persisted up to a retention period and load-tested to 10k tasks/second (01-overview.md:8, 01-overview.md:10). A real-time web UI, OpenTelemetry collector or external destinations, Prometheus metrics, multi-tenancy, and users/roles ship by default (01-overview.md:58). Local startup is `hatchet server start` with Docker via the Hatchet CLI (01-overview.md:9). The primary user is a backend engineer building high-volume application-embedded async processing, including agent/LLM pipeline orchestration, rather than a data engineer seeking out-of-box datastore connectors (01-overview.md:69).

## 2. High-Level Architecture

```
                  ┌──────────── SDKs (Go/Python/TS/Ruby) ────────────┐
                  │ declare workflows/tasks │ run workers │ push events │
                  └──────────────┬────────────────────────┬────────────┘
                                 │ gRPC (Dispatcher/      │ REST (OpenAPI)
                                 │ EventsService/V1/      │ control plane
                                 ▼ Operator)             ▼
  producers ──► ingestor ──► Postgres (v0/v1-core/  ┌──────────────┐
  (event/       │            v1-olap) + msgqueue     │ api/ (Echo + │
  webhook/SNS)  │            (RabbitMQ/NATS/        │ OAS strict   │
                │             Postgres, 16 MiB cap)  │ handlers)    │
                │                    │               └──────┬───────┘
                │                    ▼                      │ React dashboard
                │            scheduler ──► task/OLAP ──► dispatcher ──► workers/operators
                │            controllers   controllers   (gRPC fanout)   │ durable streams
                │                    │                       │           ▼ ticker/cron
                └────────────────────┴───────────────────────┴──► frontend/app + alerts
                                                                (Slack/email) + OTel/Prometheus
```

Data flow:

1. Declare and register: SDKs declare workflows/tasks (e.g. `client.NewWorkflow` / `hatchet.task` / `hatchet.workflow`) and register workers with actions, labels, and `slot_config`; worker lifecycle runs over `Dispatcher.Register/Listen/ListenV2/Heartbeat` (`api-contracts/dispatcher/dispatcher.proto:7-47`) with V1 durable execution on bidirectional `V1Dispatcher.DurableTask` keyed by `invocation_count` (05-api-contracts.md:10).
2. Ingest: `EventsService.Push/BulkPush` (`api-contracts/events/events.proto:9-19`) or REST `event:create` / webhook/SNS ingress validates, persists the event, and enqueues trigger messages (`MsgIDTaskTrigger`, durable variants) on the message-queue layer (`tenant-stream`, `scheduler-partition` topics) (03-internal.md:102, 03-internal.md:119).
3. Evaluate and schedule: CEL environments (workflow, step-run, idempotency-key, event, webhook) evaluate filter/routing expressions under a 1M cost limit and 5s timeout (03-internal.md:9); the scheduler applies concurrency, rate limits, priority, worker-label affinity, sticky strategies, and cron/ticker refreshes in singleton mode (03-internal.md:158, 01-overview.md:42).
4. Dispatch and execute: dispatcher assigns `AssignedAction` (`START_STEP_RUN`/`CANCEL_STEP_RUN`/`START_GET_GROUP_KEY`/`START_BATCH`) to workers/operators (in-stream heartbeats every 4s for operators, out-of-stream for SDKs); workers report `StepActionEventType STARTED/COMPLETED/FAILED/ACKNOWLEDGED/CANCELLED` with `should_not_retry`/`retry_after_ms`, batched via `SendBatchActionEvent` (05-api-contracts.md:8, 05-api-contracts.md:89).
5. Observe and retain: task/OLAP controllers write status transitions and spans to range-partitioned OLAP tables; the Echo REST control plane serves tenant-scoped reads; the React dashboard polls on a configurable refetch interval; retention controllers evict expired rows and sessions; alerts fan out to Slack/email capped at 5 items per alert (03-internal.md:11, 03-internal.md:83, 04-api.md:234).

Persistent state lives in Postgres: v0 legacy tables, v1-core queue/concurrency tables with daily/weekly/monthly/hourly range partitions, and append-only v1-OLAP fact tables (`v1_tasks_olap`, `v1_dags_olap`, `v1_runs_olap`, `v1_lookup_table_olap`, `v1_dag_to_task_olap`, `v1_statuses_olap`) all `PARTITION BY RANGE (inserted_at)`, plus `http_sessions`, `APIToken`, tenant/entitlement, and rate-limit state (07-sql.md:9, 07-sql.md:10, 07-sql.md:11, 02-pkg.md:8). Ephemeral transport state lives in RabbitMQ/NATS/Postgres pub/sub with per-(tenant, msgId) batching buffers; cookies carry only session IDs (03-internal.md:10).

## 3. The Durable Task

Representation: a durable task is a named, retryable unit inside a versioned workflow, persisted as queue rows plus OLAP facts. Declaration carries `readable_id`, `action`, `timeout`, `inputs`, `parents[]`, `retries`, `rate_limits[]`, `worker_labels`, `backoff_factor`, `backoff_max_seconds`, `concurrency[]`, `conditions`, `schedule_timeout`, `is_durable`, `slot_requests`, `batch` (`CreateTaskOpts` in `api-contracts/v1/workflows.proto:181-198`). Go splits this into `TaskShared` (`ExecutionTimeout`, `ScheduleTimeout`, `Retries`, `RetryBackoffFactor`, `RetryMaxBackoffSeconds`, `RateLimits`, `WorkerLabels`, `Concurrency`, `SlotCost`, `Batch`, `Fn`) with `TaskDeclaration[I]` vs durable declarations (`sdks/go/internal/task/task.go:27-67`); TypeScript uses `Concurrency` (`expression`, `maxRuns`, `limitStrategy`, `name`, `isTenantScoped`) (`sdks/typescript/src/v1/task.ts`); Ruby exposes `name, parents, execution_timeout, schedule_timeout, retries, backoff_max_seconds, backoff_factor, rate_limits, concurrency, desired_worker_labels, wait_for, skip_if, durable, eviction_policy, batch, fn` (`sdks/ruby/src/lib/hatchet/task.rb`).

Named kinds/types with file:line:

- `RunStatus QUEUED/RUNNING/COMPLETED/FAILED/CANCELLED/EVICTED` (`api-contracts/v1/workflows.proto:86-94`); `V1TaskStatus QUEUED/RUNNING/COMPLETED/CANCELLED/FAILED` and 26 `V1TaskEventType` values (`RETRYING` through `BATCH_FLUSHED`) (`api-contracts/openapi/components/schemas/v1/task.yaml:1-537`, `sql/schema/v1-olap.sql:321-348`).
- `ActionType START_STEP_RUN/CANCEL_STEP_RUN/START_GET_GROUP_KEY/START_BATCH` (`api-contracts/dispatcher/dispatcher.proto:127-132`); `StepActionEventType UNKNOWN/STARTED/COMPLETED/FAILED/ACKNOWLEDGED/CANCELLED` (`api-contracts/dispatcher/dispatcher.proto:283-290`).
- Condition primitives: `Action CREATE/QUEUE/CANCEL/SKIP`, `BaseMatchCondition`, `ParentOverrideMatchCondition`/`SleepMatchCondition`/`UserEventMatchCondition`, `TaskConditions` (`api-contracts/v1/shared/condition.proto:9-50`); trigger comparators `EQUAL/NOT_EQUAL/GREATER_THAN/GREATER_THAN_OR_EQUAL/LESS_THAN/LESS_THAN_OR_EQUAL` (`api-contracts/v1/shared/trigger.proto:8-78`).
- `ConcurrencyLimitStrategy CANCEL_IN_PROGRESS/DROP_NEWEST/GROUP_ROUND_ROBIN/CANCEL_NEWEST/CANCEL_QUEUED_EXCEPT_NEWEST/CANCEL_QUEUED_EXCEPT_OLDEST` (`api-contracts/v1/workflows.proto:145-153`); tenant-scoped enums `TenantMemberRole OWNER/ADMIN/MEMBER/VIEWER`, `TenantResource WORKER/WORKER_SLOT/EVENT/TASK_RUN/CRON/SCHEDULE/INCOMING_WEBHOOK` (`api-contracts/openapi/components/schemas/tenant.yaml:1-472`).

Key queries: task reads go through OLAP-backed list/get endpoints accepting `limit/offset/IncludePayloads` and `OLAP().ListTasks` (`api/v1/server/handlers/v1/workflow-runs/list.go`), with payload redaction via `PayloadOption` transformers (`ToTaskSummary/Rows`, `ToV1WorkflowRun`) (`api/v1/server/oas/transformers/v1/tasks.go:30`). Verbatim query-key pattern from the dashboard:

```ts
api.v1WorkflowRunList(tenantId, {
  offset: 0,
  limit: 100,
  since: createdAfter,
  only_tasks: true,
})
```
(`.claude/skills/build-tui-view/SKILL.md:140-174`)

## 4. LLM / External Service Integration

The engine itself calls no LLM. LLM/agent behavior exists only in SDK guides and examples using mock fakes (`mock_llm.go`, `mock_classifier.go`, `mock_scraper.go`, `mock_ocr.go`) so no live key is needed (`examples/go/guides/`, 10-examples.md:437). TypeScript ships agent tool adapters (`sdks/typescript/src/v1/agent/{claude,openai}.ts`) that expose workflows as MCP tools (e.g. `getTemperatureWorkflow.mcpTool('claude')`) (10-examples.md:15). The CLI ships a local MCP server (`mcp serve/auth/install`) usable only by explicitly granted profiles (06-cmd.md:117).

Required external services: Postgres (durability, sessions, queue when `SERVER_MSGQUEUE_KIND=postgres`); one message-queue backend (RabbitMQ, NATS with `max_payload: 16777216`, or Postgres) (11-hack.md:97, 06-cmd.md:135). Optional but wired: PostHog analytics (batched `Count` aggregation with `FlushFunc`, `aggregate_first_event_at`/`aggregate_last_event_at`), OpenTelemetry collector or external destinations, Prometheus federation (`TenantGetPrometheusMetrics` federates `{PrometheusServerURL}/federate?match[]={tenant_id="..."}`), Slack incoming webhooks (decrypted per send) plus email groups for failure/expiring-token/resource-limit alerts, Google/GitHub/Slack OAuth, AWS SNS ingress with cert verification, Pylon/PostHog frontend flags (02-pkg.md:7, 01-overview.md:58, 04-api.md:245, 03-internal.md:83, 03-internal.md:92).

Selected env vars: `DATABASE_URL`, `CLOUD_TIMESCALE_V1_DATABASE_URL`, `SERVER_MSGQUEUE_KIND`, `SERVER_URL`, `SERVER_AUTH_COOKIE_DOMAIN`, `SERVER_AUTH_COOKIE_SECRETS`, `SERVER_ENCRYPTION_MASTER_KEYSET`, `SERVER_OTEL_*`, `SERVER_SECURITY_CHECK_ENABLED`, `HATCHET_CLIENT_*` (incl. `HATCHET_CLIENT_TLS_*`, `HATCHET_CLIENT_NAMESPACE`, `HATCHET_CLIENT_EMBEDDED_DATABASE_URL`), `HATCHET_CLIENT_GRPC_ENABLE_FORK_SUPPORT`, `SERVER_DEFAULT_BUFFER_FLUSH_INTERVAL/_IDLE_TIMEOUT/_SIZE/_CONCURRENCY`, `LITE_STATIC_ASSET_DIR`, `LITE_FRONTEND_PORT`, `LITE_RUNTIME_PORT`, `LITE_FRONTEND_BASE_PATH`, `VITE_API_PROXY_TARGET`, `VITE_CONTROL_PLANE_API_PROXY_TARGET`, `ADMIN_EMAIL`, `ADMIN_PASSWORD` (02-pkg.md:142, 04-api.md:234, 03-internal.md:106, 06-cmd.md:135, 08-sdks.md:195, 09-frontend.md:34, 11-hack.md:75).

## 5. The Event-to-Execution Pipeline

1. `EventsService.Push(PushEventRequest{key, payload, event_timestamp, additional_metadata, priority, scope}) returns (Event)` — gRPC ingest entry; `BulkPush`, `ReplaySingleEvent`, `PutLog`, `PutStreamEvent` are siblings (`api-contracts/events/events.proto:9-19`, `api-contracts/events/events.proto:95-112`).
2. `Ingestor.IngestEvent / BulkIngestEvent / IngestWebhookValidationFailure` — server-side ingest interface; `ingestor_v1.go`/`server.go`/`server_v1.go` implement it, SNS path verifies `sns.Payload` then calls `Ingestor.IngestEvent(...)` (`internal/services/ingestor/contracts/events.pb.go`, `api/v1/server/handlers/ingestors/sns.go:16`).
3. `CELParser.ParseAndEvalWorkflowString / EvaluateEventExpression / ParseAndEvalStepRun` — filter and routing evaluation in five CEL environments with `checksum()` extension, 1M cost cap, 100-iteration interrupt checks, 5s timeout (`internal/cel/cel.go`, 03-internal.md:50, 03-internal.md:61).
4. `TriggerTaskMessage / DurableRunTriggerTaskMessage` — construct durable/non-expiring queue messages (`MsgIDTaskTrigger`, `DurableRunTriggerMessage{DurableTaskId, InsertedAt, ExternalId, Entries}`) published on `tenant-stream`/`scheduler-partition` topics via instrumented pub/sub with per-(tenant, msgId) `MQPubBuffer` coalescing (`internal/msgqueue/msg.go`, `internal/msgqueue/pubsub.go`, `shared/tasktypes/v1`, 03-internal.md:100, 03-internal.md:107).
5. `scheduler/v1 scheduler.go + optimistic.go` — queue/concurrency/rate-limit/priority/affinity resolution, `queue_metrics.go` accounting; partition heartbeats every 5s, ticker refreshes cron schedules in singleton mode (`internal/services/scheduler/v1/scheduler.go`, `internal/services/partition/partition.go`, `internal/services/ticker/ticker.go`, 03-internal.md:144, 03-internal.md:146).
6. `Dispatcher.Listen/ListenV2 → AssignedAction{action_type, action_payload, retry_count, batch fields}` — worker assignment stream; operators use `OperatorService.Register/Listen` with `hatchet-operator-id` metadata, 4s in-stream heartbeats, max-1000-id incremental deltas (`api-contracts/dispatcher/dispatcher.proto:7-47`, `api-contracts/v1/operator.proto:32-92`).
7. `SendStepActionEvent(StepActionEvent{retry_count, should_not_retry, retry_after_ms}) / SendBatchActionEvent / RefreshTimeout / ReleaseSlot / RestoreEvictedTask` — lifecycle reporting and slot management; durable waits use `V1Dispatcher.DurableTask` oneof (`register_worker/memo/trigger_runs/wait_for/evict_invocation/worker_status/complete_memo`) with monotonic `invocation_count` (`api-contracts/dispatcher/dispatcher.proto:283-358`, `api-contracts/v1/dispatcher.proto:144-178`).
8. Task/OLAP controllers + retention — `controllers/task/controller.go` sub-handlers (`process_timeouts/sleeps/reassignments/retry-queue/paused-workflow-ttl/durable-callbacks/idempotency-eviction`) and `controllers/olap` status/span writers persist terminal state; `controllers/retention` evicts by policy; failures trigger `TenantAlertManager.SendWorkflowRunAlertV1` (max 5 items, dashboard links, `multierror` fan-out) (03-internal.md:135, 03-internal.md:83).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `internal/services/controllers/task/controller.go` | large, truncated | Task lifecycle controller; imports cel/datautils/msgqueue/operation/partition/tasktypes (03-internal.md:135) |
| `internal/services/scheduler/v1/scheduler.go` | large, truncated | Scheduling, queue/concurrency/rate-limit resolution (03-internal.md:147) |
| `internal/services/dispatcher/dispatcher.go` | large, truncated | Worker assignment fan-out, stream sessions (03-internal.md:139) |
| `internal/msgqueue/msg.go` | — | `Message` envelope, 16 MiB contract, `NewTenantMessage`, `Clone`, `Serialize` (03-internal.md:100) |
| `internal/cel/cel.go` | large, truncated | Five CEL envs, cost/timeout guardrails, `checksum()` extension (03-internal.md:38) |
| `sql/schema/v1-core.sql` | 3202, visible to ~341 | Partition helpers, `unnest_nd_1d`, `convert_duration_to_interval`, `v1_queue`/concurrency (07-sql.md:101) |
| `sql/schema/v1-olap.sql` | 1414, visible to ~352 | OLAP fact tables, status priority fns, event taxonomy (07-sql.md:124) |
| `api/v1/server/run/run.go:60` | ~700+ | `apiService` (~25 embedded services), Echo bootstrap, IP extractor (04-api.md:296) |
| `api/v1/server/middleware/middleware.go:20` | — | `RouteInfo` routing, LRU-1000 cache, authn→authz chain (04-api.md:251) |
| `api-contracts/dispatcher/dispatcher.proto:7-47` | — | Legacy worker gRPC contract (`Register` through `GetVersion`) (05-api-contracts.md:18) |
| `api-contracts/v1/dispatcher.proto:11-17` | — | `V1Dispatcher.DurableTask` bidirectional durable protocol (05-api-contracts.md:76) |
| `api-contracts/v1/workflows.proto:12-19` | — | `AdminService` workflow administration contract (05-api-contracts.md:96) |
| `pkg/auth/token/token.go:2516` | — | Tink JWT tenant-token mint/validate (90-day default) (02-pkg.md:99) |
| `pkg/analytics/aggregating.go:82` | — | `Aggregator` batching with `FlushFunc`, max-keys guard (02-pkg.md:17) |
| `cmd/hatchet-engine/engine/run.go:27990` | — | Engine service fan-out (`runV1Config`/`runV0Config`) (06-cmd.md:85) |
| `sdks/go/client.go:185` | — | Go `Client`, feature clients, worker defaults (slots 100/1000) (08-sdks.md:16) |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| Go toolchain + `go.mod` deps | `go 1.26.4` (in `examples/go/embedded/go.mod:1893`) | Engine/SDK builds |
| `cel.dev/expr` | `v0.25.2` | CEL expression evaluation |
| `connectrpc.com/connect` | `v1.21.0` | Admin/dispatcher Connect handlers |
| `github.com/aws/aws-sdk-go-v2` | `v1.47.1` | SNS ingestion |
| `github.com/sqlc-dev/sqlc/cmd/sqlc` | `v1.29.0` | `pkg/repository/sqlcv1` codegen (`task generate-sqlc`) |
| `protoc-gen-go` / `protoc-gen-go-grpc` / `protoc-gen-connect-go` | `v1.28` / `v1.2` / `v1.21.0` | gRPC/Connect stub codegen (`hack/proto/proto.sh`) |
| `oapi-codegen` | `v2.0.0` | Echo strict-server + REST client generation |
| `swagger-typescript-api` | `13.2.7` | Frontend generated API clients |
| `libprotoc` | `29.6` (exact) | TypeScript SDK protobuf freshness gate |
| `react` | `^18.3.1` | Dashboard UI |
| `@tanstack/react-router` | `^1.141.0` | Dashboard routing |
| `@tanstack/react-query` | `^5.99.0` | Server-state polling/cache |
| `axios` | `^1.20.0` | Generated REST transport |
| `golangci-lint` | `v2.12.2` | Go lint gate (pre-commit + CI) |
| `pre-commit-hooks` | `v6.0.0` | Whitespace/YAML/merge-conflict hygiene |
| Node / pnpm | `v24` / `10.16.1` (`.nvmrc`, `.tool-versions`) | Frontend/docs builds |
| `postgres` (CI sampler default) | `postgres:17-alpine` | Integration/e2e database |

## 8. CLI / Usage Surface

Entry points: `hatchet-admin`, `hatchet-api`, `hatchet` (client CLI), `hatchet-engine`, `hatchet-lite`, `hatchet-migrate`, `hatchet-loadtest`, `hatchet-staticfileserver` (06-cmd.md:2). `hatchet-api` wraps `loader.NewConfigLoader` → `api.Start` → `run.NewAPIServer` blocking on interrupt (06-cmd.md:77). `hatchet-engine` runs `engine.Run` selecting `runV1Config`/`runV0Config` by `HasService` (06-cmd.md:85). `hatchet-lite` runs static files + API + engine in one process behind a `/api` reverse proxy, defaulting `SERVER_MSGQUEUE_KIND=postgres` (06-cmd.md:135). `hatchet-migrate` applies embedded `migrations/*.sql` plus Go migrations via goose (`RunMigrations`, `--up-to-penultimate`/`--up-to`) (06-cmd.md:141).

| Command | Purpose |
|---|---|
| `hatchet-admin quickstart / k8s quickstart / k8s create-worker-token / keyset / seed / seed-cypress / token create` | Bootstrap certs, keys, seed users/tenants, mint tenant JWTs (06-cmd.md:33) |
| `hatchet trigger [name]` (+ `manual`), `worker dev/list`, `cron list/get/create/delete/enable/disable`, `runs`, `scheduled`, `profile add/remove/list/show/env/update/set-default/unset-default` | Client-side trigger/worker/cron/run/profile management with `--profile` + `--output json` or Bubble Tea TUI (06-cmd.md:108) |
| `hatchet server start` | Docker-based local `hatchet-lite` + Postgres (`--dashboard-port`, `--grpc-port`, `--project-name`, `--tag`, `--pull-policy`, `--disable-auth`) (06-cmd.md:108) |
| `hatchet quickstart / mcp serve/auth/install / docs install / embedded-ui / skills / workflows / workers / rate_limits / webhooks` | Scaffold projects, serve MCP, install docs context, serve bundled UI, list resources (06-cmd.md:108) |
| `hatchet-lite` | All-in-one API+engine+static server (06-cmd.md:135) |
| `loadtest` (+ `do/emit/gate/rampup/slack/timing`) | Synthetic load with events/workers/concurrency/fanout/failure-rate/payload knobs (06-cmd.md:138) |

| Env var | Used by |
|---|---|
| `DATABASE_URL`, `CLOUD_TIMESCALE_V1_DATABASE_URL` | Migrations, one-off GIN-index/entitlement tools (11-hack.md:16) |
| `SERVER_MSGQUEUE_KIND` (`rabbitmq`/`nats`/`postgres`) | Queue backend selection; e2e pins `rabbitmq`, lite defaults `postgres` (11-hack.md:75, 06-cmd.md:135) |
| `SERVER_AUTH_COOKIE_SECRETS`, `SERVER_ENCRYPTION_MASTER_KEYSET`, `SERVER_URL`, `SERVER_AUTH_COOKIE_DOMAIN` | Sessions, encryption, OAuth callbacks (11-hack.md:75) |
| `SERVER_SECURITY_CHECK_ENABLED=false` | Required on CI boots of engine/API/lite/compose/helm (16-top-level-files.md:99) |
| `SERVER_DEFAULT_BUFFER_FLUSH_INTERVAL/_IDLE_TIMEOUT/_SIZE/_CONCURRENCY` | msgqueue buffer tuning (03-internal.md:106) |
| `HATCHET_CLIENT_*`, `HATCHET_CLIENT_TLS_*`, `HATCHET_CLIENT_NAMESPACE` | SDK connection, TLS, test isolation (08-sdks.md:191, 12-github.md:204) |
| `CYPRESS_BASE_URL` (default `https://app.dev.hatchet-tools.com`) | Frontend e2e target (09-frontend.md:113) |

| Config surface | Notes |
|---|---|
| `--config <dir>` (`hatchet-api`, `hatchet-engine`, `hatchet-admin`, `hatchet-lite`) | `loader.NewConfigLoader(configDirectory)` source (06-cmd.md:77) |
| `pkg/config` structs + `mapstructure` tags + `BindAllEnv` in `pkg/config/loader/loader.go` | Required path for every new server option; each new var documented in self-hosting configuration reference (15-contributing.md:12) |
| `hatchet.yaml` worker config + profile store | `worker dev` requires it; `list` skips config via `PersistentPreRun` override (06-cmd.md:108) |
| `Taskfile.yaml` tasks (`setup`, `generate-all`, `lint`, `test`, `test-integration`, `start-dev`, `release`, `generate-sqlc/api/proto/docs`) | Preferred over raw commands (14-cursor.md:111) |

## 9. Extensibility Points

- New workflow/task behavior: declare in SDK (`sdks/go/workflow.go`, `sdks/go/internal/task/task.go:27-67`, `sdks/typescript/src/v1/declaration.ts`, `sdks/ruby/src/lib/hatchet/workflow.rb` / `task.rb`) and register on `Client.NewWorker` with `WithWorkflows/WithSlots/WithLabels` (`sdks/go/client.go:352`, `sdks/go/worker.go:18-60`); add feature verbs in `sdks/go/features/`, `sdks/python/hatchet_sdk/features/`, `sdks/typescript/src/v1/client/features/`, `sdks/ruby/src/lib/hatchet/features/` (08-sdks.md:73).
- New REST operation: add OpenAPI path/schema under `api-contracts/openapi/paths|components/schemas`, regenerate via `hack/oas/generate-server.sh` + `generate-clients.sh`, implement a `StrictServerInterface` method on the matching `handlers/*Service`, extend `apiService` in `api/v1/server/run/run.go:60`, and add RBAC + `x-payloads`/`x-resources` metadata with `CanViewPayloads` gating where payloads appear (04-api.md:178, 04-api.md:234, 04-api.md:296).
- New auth behavior: extend `api/v1/server/authn/` strategies or `authz/middleware.go:46` dispatch plus `rbac.yaml` role/permission entries validated against the OpenAPI spec (`pkg/auth/rbac/rbac.go:2482`); token formats live in `pkg/auth/token/token.go:2516` and `pkg/auth/exchangetoken/token.go:2038` (02-pkg.md:99, 04-api.md:178).
- New engine background work: add a `SerialOperation`/`TenantOperationPool` (`internal/operation/operation.go`, `internal/queueutils/backoff.go`) or a service under `internal/services/` wired in `cmd/hatchet-engine/engine/run.go:27990` behind `HasService`; new message kinds go in `MsgID*` (`internal/msgqueue`) plus `shared/tasktypes/v1` constructors (03-internal.md:104, 03-internal.md:121).
- New scheduling/routing expression: extend `internal/cel/cel.go` environments or helpers (`Str`/`Int` in `internal/cel/common.go`) and CEL-debug handler `handlers/v1/cel` (03-internal.md:62, 04-api.md:234).
- New CLI command/view: add cobra command under `cmd/hatchet-cli/cli/` following `.claude/skills/build-tui-view/SKILL.md` (Bubble Tea + `RenderHeader/RenderInstructions/RenderFooter`, frontend `frontend/app/src/pages/main/v1/` as reference) and register MCP/profile plumbing as needed (13-claude.md:27).
- New config option: struct field in `pkg/config` with `mapstructure` tag, `BindEnv` in `BindAllEnv`, docs entry (15-contributing.md:12).

## 10. Limitations and Gotchas

- **Postgres durability costs throughput:** history is retained up to a retention period and 10k tasks/second required higher resources than Redis/RabbitMQ queues; do not expect broker-class efficiency from the default durable setup (01-overview.md:10, 01-overview.md:68).
- **Most engine internals are truncated/generated:** 50 of 247 `internal/` sections and 109 of 485 `pkg/` files are cut in the source chunks (notably protobuf/Connect outputs and the largest service files); only visible heads are safe to rely on without reading the clone (02-pkg.md:12, 03-internal.md:15).
- **Legacy v0 REST is deprecated stub surface:** `EventCreate/Bulk`, `EventList/KeyList/Replay/Cancel`, step-run cancel/rerun/get/schema/events/archives, webhook-worker and many workflow endpoints return `400 "... is deprecated"` and require V1 replacements (`V1TaskCancel`, `V1TaskReplay`) (04-api.md:222).
- **Bearer tokens cannot manage tokens:** `ApiTokenList/Create/UpdateRevoke` reject bearer auth (`restrictedWithBearerToken`); cookie-auth writes require verified email except `UserGetCurrent`/`UserUpdateLogout`, and non-`CanViewPayloads` members receive redacted payloads or `403` (04-api.md:130, 04-api.md:139, 04-api.md:159).
- **Version gating splits behavior:** Go selects unified `slot_config` vs legacy dual workers at `v0.78.23`, with further `DurableEviction v0.80.0` / `Observability v0.82.0` / `RetryAfter v0.111.0` gates; old-engine/new-SDK CI boots release images with `TLS_STRATEGY none` under isolated namespaces (08-sdks.md:132, 12-github.md:204).
- **Docs/examples are generated mirrors:** SDK trees (`sdks/python/examples`, `sdks/typescript/src/v1/examples`, `sdks/go/examples`, `sdks/ruby/examples`) are the source of truth; editing `examples/{lang}/` mirrors or generated `.mdx` reference pages is overwritten by `task generate-docs` / `task generate-sdk-docs` (10-examples.md:21, 14-cursor.md:66, 13-claude.md:127).

## 11. How It Compares to Alternatives

- **Temporal / DBOS (durable execution):** Hatchet positions durable tasks as a drop-in replacement with built-in OpenTelemetry observability, rate limiting/complex routing/worker slots, and multi-tenancy, centralizing async processing in one platform rather than a standalone workflow service (01-overview.md:47, 01-overview.md:67).
- **Celery / BullMQ (task queues):** traditional queues persist tasks on the broker during execution but not afterward, with no persistent intermediate state and difficult replay; Hatchet persists full execution history for debugging and durable features at higher resource cost (01-overview.md:68).
- **Airflow / Prefect / Dagster (DAG platforms):** those target data engineers with higher latency/cost and datastore connectors as the selling point; Hatchet targets application-embedded use above ~100/s where teams write their own integrations (01-overview.md:69).
- **Mergent (migration path):** Go/TypeScript migration guides (`examples/go/migration-guides/mergent.go`, `temporal.go`) translate call sites such as Temporal retry/activity options into Hatchet task options, framing Hatchet as the replacement host for polling/queue workloads (10-examples.md:441).

Positioning sentence: Hatchet is the application-embedded, Postgres-backed middle ground between ephemeral high-throughput queues and heavyweight data-pipeline orchestrators, trading raw broker efficiency for durable history, uniform scheduling controls, and self-hostable observability.

## Appendix: Selected Code Snippets

1. Analytics batching contract (`pkg/analytics/aggregating.go:82`):

```go
type FlushFunc func(resource Resource, action Action, tenantID uuid.UUID, tokenID *uuid.UUID, count int64, firstEventAt, lastEventAt time.Time, properties Properties)
```
(02-pkg.md:19)

2. AuthN strategy ordering with cookie-session caveat (`api/v1/server/authn/middleware.go:72`):

```go
if r.Security.BearerAuth() {
    bearerErr = a.handleBearerAuth(c)
    c.Set("auth_strategy", "bearer")
```
```go
if r.Security.CustomAuth() {
    customErr = a.handleCustomAuth(c, r)
    c.Set("auth_strategy", "custom")
```
```go
if r.Security.CookieAuth() {
    // FIXME(gregfurman): handleCookieAuth (practically) always creates a new UserSession entry.
    // Hence, the ordering of bearer -> custom -> cookie intentionally prevents this.
    cookieErr = a.handleCookieAuth(c)
    c.Set("auth_strategy", "cookie")
```
(04-api.md:40)

3. OpenAPI codegen contract (`api/v1/server/oas/gen/codegen.yaml:1`):

```yaml
package: gen
output: ./api/v1/server/oas/gen/openapi.gen.go
generate:
  models: true
  echo-server: true
  strict-server: true
  embedded-spec: true
```
(04-api.md:274)

4. Atlas-to-Goose conversion guard (`sql/atlas-to-goose/main.go:82-107`):

```go
if strings.HasPrefix(line, "-- atlas:txmode none") {
    write(writer, "-- +goose NO TRANSACTION")
    continue
}
if strings.HasPrefix(line, "CREATE OR REPLACE FUNCTION") {
    write(writer, "-- +goose StatementBegin")
    insideFunction = true
}
if strings.HasPrefix(line, "DO $$") {
    write(writer, "-- +goose StatementBegin")
    insideDoBlock = true
}
```
(07-sql.md:42)
