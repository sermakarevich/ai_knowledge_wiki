# Technical Analysis: hatchet-dev/hatchet

**Repository:** https://github.com/hatchet-dev/hatchet
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Hatchet is a task orchestration engine for background tasks, AI agents, and durable workflows with queuing, retries, durability, monitoring, alerting, and logging (README.md:7, README.md:31). The problem space is reliable execution of long-running, failure-prone work — fire-and-forget functions, cron/scheduled runs, event-driven pipelines, DAGs, and durable tasks that must survive worker crashes — with correct scheduling under rate limits, concurrency caps, and worker capacity (README.md:53, README.md:63-81).

The repo addresses it with a Go engine (scheduler, dispatcher, ingestor, controllers) backed by Postgres as the durability layer for both runtime and observability (README.md:53); an Echo-based REST API plus gRPC dispatcher/events/operator contracts (`api/v1/server/run/run.go:125`, `api-contracts/dispatcher/dispatcher.proto:15`, `api-contracts/v1/dispatcher.proto:10858`); four SDKs (Go, TypeScript, Python, Ruby) that declare workflows/tasks and run workers (`sdks/go/client.go:29`, `sdks/typescript/src/index.ts:1`, `sdks/python/hatchet_sdk/client.py:21`, `sdks/ruby/src/lib/hatchet/workflow.rb:12`); a React dashboard, docs site, and VS Code DAG visualizer (`frontend/app/src/main.tsx:11`, `frontend/docs/package.json:7`, `frontend/vscode-extension/package.json:18`); and runnable binaries for API, engine, admin, CLI, lite, migrate, and loadtest (`cmd/hatchet-api/main.go:21`, `cmd/hatchet-engine/main.go:21`, `cmd/hatchet-cli/cli/root.go:22`). The primary user is a backend engineer building product features on background execution (queue + DAG + durable execution on one platform) rather than a data engineer buying datastore connectors.

## 2. High-Level Architecture

```
SDK worker (Go/TS/Py/Ruby) ──gRPC──► Dispatcher / V1Dispatcher / OperatorService
       │                              │ `api-contracts/dispatcher/dispatcher.proto:15`
       │                              │ `api-contracts/v1/dispatcher.proto:10858`
       │                              │ `api-contracts/v1/operator.proto:11079`
       ▼                              ▼
Event producer ──REST/gRPC──► API (Echo + OpenAPI strict handlers) ──► Ingestor
`api-contracts/events/events.proto:475`   `api/v1/server/run/run.go:125`   `internal/services/ingestor/`
       │                              │
       ▼                              ▼
Message queue (NATS / Postgres / RabbitMQ) ──► Scheduler / Controllers ──► Postgres (durable + OLAP)
`internal/msgqueue/nats/pubsub.go:14`        `pkg/scheduling/v1/scheduler.go:1`
`internal/msgqueue/postgres/msgqueue.go:38`  `internal/services/controllers/task/controller.go:1`
       │                              │
       ▼                              ▼
Dashboard SPA / CLI / MCP ◄──REST── API + OTel/Prometheus observability
`frontend/app/src/main.tsx:44` `cmd/hatchet-cli/cli/root.go:22`
```

Data-flow narrative:

1. Producer pushes an event (`PushEventRequest { key, payload, event_timestamp, additional_metadata, priority, scope }` in `api-contracts/events/events.proto:561`) via REST (`event:create` in `api-contracts/openapi/paths/event/event.yaml:5500`) or gRPC `EventsService.Push` (`api-contracts/events/events.proto:475`); the API authenticates (bearer, custom, cookie in `api/v1/server/authn/middleware.go:106`), authorizes by tenant RBAC (`api/v1/server/authz/middleware.go:46`), and populates resource getters (`api/v1/server/middleware/populator/populator.go:37`).
2. The ingestor service (`internal/services/ingestor/`) creates workflow/task runs in Postgres (v0 baseline `sql/schema/v0.sql:1-148`, v1-core `sql/schema/v1-core.sql:301-341`, OLAP `sql/schema/v1-olap.sql:197-286`) and emits queue messages (`task-trigger`, `created-task`, `created-event-trigger` in `internal/msgqueue/message_ids.go:3`) through the configured backend (NATS best-effort in `internal/msgqueue/nats/pubsub.go:14`, Postgres LISTEN/NOTIFY + fallback rows in `internal/msgqueue/postgres/pubsub.go:22`, RabbitMQ channel pool in `internal/msgqueue/rabbitmq/channel_pool.go:62`).
3. The scheduler/queuer evaluates CEL filters, concurrency strategies, rate limits, affinity labels, and priorities (`pkg/scheduling/v1/scheduler.go:1`, `pkg/scheduling/v1/queuer.go:1`, `internal/cel/cel.go:91`, `api-contracts/v1/workflows.proto:11609`), then leases work to workers over `Dispatcher.Listen/ListenV2` streams of `AssignedAction` (`api-contracts/dispatcher/dispatcher.proto:135`, `api-contracts/dispatcher/dispatcher.proto:142`).
4. Workers execute task functions (Go `workerConfig` in `sdks/go/worker.go:13`, Ruby `worker_obj.rb:45`) and report `StepActionEventType (STARTED, COMPLETED, FAILED, ACKNOWLEDGED, CANCELLED)` (`api-contracts/dispatcher/dispatcher.proto:283`); durable tasks use bidirectional `DurableTask` streaming with `register_worker/memo/trigger_runs/wait_for/evict_invocation/worker_status/complete_memo` oneofs (`api-contracts/v1/dispatcher.proto:10991`).
5. Controllers (`controllers/task`, `controllers/olap`, `controllers/retention`, `controllers/metrics`) advance timeouts, retries with backoff (`internal/queueutils/backoff.go:12`), sleeps, reassignments, evictions, cleanup, and OLAP/retention partitioning (hourly/weekly/monthly creators in `sql/schema/v1-core.sql:61-218`), while alerting fans out to Slack/email (`internal/integrations/alerting/alerter.go:31`) and OTel/Prometheus export progress (`pkg/telemetry/telemetry.go:1`, `api/v1/server/middleware/telemetry/telemetry.go:43`).

Persistent state lives in Postgres: canonical runtime rows (tenants, tokens, workers, tasks, schedules, streams, rate limits, triggers, webhooks via `pkg/repository/repository.go:1` and generated `pkg/repository/sqlcv1/`), the message-queue fallback (`MessageQueueItem` rows in `internal/msgqueue/postgres/msgqueue.go:89`), and range-partitioned OLAP fact tables (`v1_tasks_olap`, `v1_dags_olap`, `v1_runs_olap` in `sql/schema/v1-olap.sql:197-286`). Ephemeral coordination (streams, pub/sub buffers keyed per tenant/message in `internal/msgqueue/pubsub.go:142`) may use NATS or RabbitMQ, but Postgres is the system of record.

## 3. The Durable Task and Workflow

The central concept is the task inside a workflow: a named, retriable unit with parents (DAG edges), triggers (event/cron/schedule/webhook), placement (labels, affinity, slots), and durability (sleep, event-wait, eviction, streaming). A workflow is a DAG of tasks plus trigger/concurrency/policy metadata.

Representation: server-side `CreateWorkflowVersionRequest { name, description, version, event_triggers, cron_triggers, tasks, concurrency, cron_input, on_failure_task, sticky, default_priority, concurrency_arr, default_filters, input_json_schema, idempotency }` (`api-contracts/v1/workflows.proto:11561`) with per-task `CreateTaskOpts { readable_id, action, timeout, inputs, parents, retries, rate_limits, worker_labels, backoff_factor, backoff_max_seconds, concurrency, conditions, schedule_timeout, is_durable, slot_requests, batch }` (`api-contracts/v1/workflows.proto:11645`); legacy `CreateWorkflowVersionOpts` with `WorkflowKind { FUNCTION, DURABLE, DAG }` and `StickyStrategy { SOFT, HARD }` (`api-contracts/workflows/workflows.proto:11737`, `api-contracts/workflows/workflows.proto:11725`). Runtime status is `RunStatus { QUEUED, RUNNING, COMPLETED, FAILED, CANCELLED, EVICTED }` (`api-contracts/v1/workflows.proto:11550`) and OLAP `v1_readable_status_olap` with priority mapping QUEUED=1 … COMPLETED=6 (`sql/schema/v1-olap.sql:27-37`).

Named kinds/types with file:line:

- `ActionType { START_STEP_RUN, CANCEL_STEP_RUN, START_GET_GROUP_KEY, START_BATCH }` (`api-contracts/dispatcher/dispatcher.proto:135`).
- `StepActionEventType { STEP_EVENT_TYPE_UNKNOWN, STARTED, COMPLETED, FAILED, ACKNOWLEDGED, CANCELLED }` (`api-contracts/dispatcher/dispatcher.proto:283`).
- `ConcurrencyLimitStrategy { CANCEL_IN_PROGRESS, DROP_NEWEST (deprecated), QUEUE_NEWEST (deprecated), GROUP_ROUND_ROBIN, CANCEL_NEWEST, CANCEL_QUEUED_EXCEPT_NEWEST, CANCEL_QUEUED_EXCEPT_OLDEST }` (`api-contracts/v1/workflows.proto:11609`).
- `TaskConditions { parent_override_conditions, sleep_conditions, user_event_conditions }` (`api-contracts/v1/shared/condition.proto:11300`).
- `EvictionPolicy{ TTL, AllowCapacityEviction, Priority }` defaulting to `15m / true / 0` (`sdks/go/eviction_policy.go:5`, `sdks/go/eviction_policy.go:20`; TS mirror in `sdks/typescript/src/v1/client/worker/eviction/eviction-policy.ts:23`).
- `BatchConfig { MaxSize, MaxInterval, GroupKey, GroupMaxRuns, BroadcastOutput }` (`sdks/go/batch.go:5`).
- `V1TaskStatus { QUEUED, RUNNING, COMPLETED, CANCELLED, FAILED }` and 24-value `V1TaskEventType` including `REQUEUED_NO_WORKER … DURABLE_RESTORING` (`api-contracts/openapi/components/schemas/v1/task.yaml:2626`).

Key queries: task state is read from OLAP/status tables and via REST list/get (`/api/v1/stable/tasks/{task}`, `/api/v1/stable/tenants/{tenant}/workflow-runs` in `api-contracts/openapi/openapi.yaml:5119`); workers receive `AssignedAction` streams carrying `tenant_id, workflow_run_id, job_id, task_id, task_run_external_id, action_id, action_type, action_payload, retry_count, priority` (`api-contracts/dispatcher/dispatcher.proto:142`). Verbatim contract:

```proto
service Dispatcher {
    rpc Register(WorkerRegisterRequest) returns (WorkerRegisterResponse) {}
    rpc Listen(WorkerListenRequest) returns (stream AssignedAction) {}
    rpc ListenV2(WorkerListenRequest) returns (stream AssignedAction) {}
```

(`api-contracts/dispatcher/dispatcher.proto:15`)

## 4. LLM / External Service Integration

The engine itself calls no LLM. LLM use appears only in example/guide application code composed from durable primitives: `CallLLM(messages)` + `RunTool(...)` reasoning loops, orchestrator-to-specialist fan-out, evaluator-optimizer loops, RAG ingest→chunk→embed→query, with shims named `Embed(ctx, text)` (OpenAI `AdaEmbeddingV2`), `Complete(ctx, messages)` (OpenAI `GPT4oMini`), `ParseDocument(content)` (gosseract) (chunk 09-examples.md:2384-2458, 3150-3253, 2878-2980, 2982-3071). Durable SDK helpers used there are `SleepFor`, `WaitForEvent` (with filter/scope/lookback), `PutStream`, and `EvictionPolicy` (chunk 09-examples.md:1476-1519, 1612-1675).

Required external services are infrastructure, not model APIs: Postgres (durable store; release compose sets `DATABASE_URL: "postgresql://hatchet:hatchet@postgres:5432/hatchet?sslmode=disable"` and `SERVER_MSGQUEUE_KIND: postgres` in `docker-compose.release.yml:619`); optional RabbitMQ or NATS as the message-queue backend (`internal/msgqueue/rabbitmq/channel_pool.go:62`, `internal/msgqueue/nats/pubsub.go:14`, `hack/dev/nats-server.conf:6698` with `max_payload 16777216` matching `MaxMessageSize = 16 * 1024 * 1024` in `internal/msgqueue/msg.go:20`).

Optional integrations configured by env: PostHog analytics (`ApiKey`, `Endpoint` required when enabled in `pkg/analytics/posthog/posthog.go:55`; server URL stamped as `server_url`); OpenTelemetry collector (`SERVER_OTEL_{SERVICE_NAME,COLLECTOR_URL,INSECURE,TRACE_ID_RATIO,COLLECTOR_AUTH}` in `cmd/hatchet-api/api/run.go:1`; SDK `Instrumentor` with `WithTracerProvider` / `DisableHatchetCollector` in `sdks/go/opentelemetry/instrumentor.go:28`); Prometheus/Grafana/HyperDX sidecars (`docker-compose.infra.yml:562`); SNS webhook ingestion with signature verification and SSRF guard (`internal/integrations/ingestors/sns/sns.go:52`, `internal/integrations/ingestors/sns/sns.go:103`, `internal/integrations/ingestors/sns/sns.go:148`); Slack/email alerting (`internal/integrations/alerting/slack.go:14`, `internal/integrations/alerting/email.go:9`); OAuth providers Google/GitHub/Slack (`pkg/auth/oauth/configs.go:1`); security-check endpoint polled hourly (`pkg/security/security.go:1`, disabled in CI via `SERVER_SECURITY_CHECK_ENABLED=false` in `AGENTS.md:355`).

## 5. The Event-to-Execution Pipeline

1. Declare workflow and tasks in an SDK. Go: `workflow := client.NewWorkflow("dag-workflow")` then `workflow.NewTask("step-1", fn)` and `workflow.NewTask("step-2", fn, hatchet.WithParents(step1))` (`examples/go/dag/main.go` per chunk 09-examples.md:1365-1390); TypeScript: `hatchet.task({ name: 'simple', retries: 3, fn })` (`sdks/typescript` per chunk 09-examples.md:33293-33345); Python: `@hatchet.task()` / `@hatchet.durable_task()` (`sdks/python/hatchet_sdk/client.py:21` context, chunk 09-examples.md:17563-17605); Ruby: `HATCHET.task(name: "simple")` / `HATCHET.durable_task` (`sdks/ruby/src/lib/hatchet/workflow.rb:12` context, chunk 09-examples.md:23652-23692).
2. Start a worker bound to workflows. Go: `worker, err := client.NewWorker("dag-worker", hatchet.WithWorkflows(workflow))` then `worker.StartBlocking(interruptCtx)` with `cmdutils.NewInterruptContext()` (chunk 09-examples.md:54-59); worker options `WithWorkflows` / `WithSlots` / `WithLabels` / `WithLogger` (`sdks/go/worker.go:34`); Ruby: `HATCHET.worker("test-worker", workflows: [...])` + `worker.start` with `initialize(name:, client:, workflows:, slots: 10, durable_slots:, labels:)` (`sdks/ruby/src/lib/hatchet/worker_obj.rb:45`).
3. Register over gRPC dispatcher. Worker sends `WorkerRegisterRequest { worker_name, actions, services, slots (deprecated), labels, webhook_id, runtime_info, slot_config }` (`api-contracts/dispatcher/dispatcher.proto:79`) with `RuntimeInfo { sdk_version, language, language_version, os, extra }` (`api-contracts/dispatcher/dispatcher.proto:71`); engine runs `DispatcherImpl` (`internal/services/dispatcher/dispatcher.go:42`) and serves `Register` / `Listen` / `Heartbeat` (`api-contracts/dispatcher/dispatcher.proto:15`).
4. Trigger a run by event, cron, schedule, or direct run. Event: `client.Events().Push(ctx, "user:created", EventInput{...})` with `WithWorkflowEvents("user:created", "user:updated")` (chunk 09-examples.md:2319-2349); push options `WithEventMetadata` / `WithEventPriority` / `WithFilterScope` (`sdks/go/events.go:21`); wire request `PushEventRequest { key, payload, event_timestamp, additional_metadata, priority, scope }` (`api-contracts/events/events.proto:561`) handled by `EventsService.Push` (`api-contracts/events/events.proto:475`). Cron: `hatchet.WithWorkflowCron("0 2 * * *")` or `client.Crons().Create(ctx, name, CreateCronTrigger{Name, Expression, Input, AdditionalMetadata})` (`sdks/go/features/crons.go:25`); scheduled: `CreateScheduledRunTrigger{ TriggerAt, Input, AdditionalMetadata, Priority }` (`sdks/go/features/schedules.go:19`).
5. Schedule, filter, and lease. CEL evaluation (`EvaluateEventExpression`, `ParseStepRun`, `ParseWorkflowString` in `internal/cel/cel.go:222`, `internal/cel/cel.go:253`, `internal/cel/cel.go:283`) under `MaxEvalCost = 1_000_000` and `MaxEvalDuration = 5 * time.Second` (`internal/cel/cel.go:36`); concurrency/rate/slot decisions in `pkg/scheduling/v1/scheduler.go:1` and `pkg/scheduling/v1/queuer.go:1`; queue fan-out via `NewTenantMessage` (`internal/msgqueue/msg.go:55`) and `PubTenantMessage` (`internal/msgqueue/pubsub.go:143`) with per-tenant buffers (`internal/msgqueue/mq_pub_buffer.go:40`, `internal/msgqueue/mq_sub_buffer.go:120`).
6. Execute and report. Worker receives `AssignedAction` (`api-contracts/dispatcher/dispatcher.proto:142`), runs the task function, reads parents via `ctx.ParentOutput(step, &out)` and skip state via `ctx.WasSkipped(...)` (chunk 09-examples.md:1050-1099), streams with `ctx.PutStream(t)`, sleeps/waits in durable tasks via `ctx.SleepFor` / `ctx.WaitForEvent` (chunk 09-examples.md:1476-1519), and returns `StepActionEventType` completions (`api-contracts/dispatcher/dispatcher.proto:283`); failures retry with `SleepWithExponentialBackoff` (`internal/queueutils/backoff.go:12`), non-retryable errors via `NewNonRetryableError` (`sdks/go/errors.go:17`), and bulk cancel/replay via `Runs().Cancel(ctx, V1CancelTaskRequest{ExternalIds|Filter})` (chunk 09-examples.md:294-333).
7. Observe and retain. Logs/streams via `PutLogRequest` / `PutStreamEventRequest` (`api-contracts/events/events.proto:515`, `api-contracts/events/events.proto:537`); dashboard/API reads through generated clients (`frontend/app/src/lib/api/api.ts:60`); retention/OLAP controllers partition and expire history (`sql/schema/v1-core.sql:61-218`, `sql/schema/v1-olap.sql:197-286`); alerts on failures, expiring tokens, and resource limits (`internal/integrations/alerting/alerter.go:31`, `internal/integrations/alerting/alerter.go:107`, `internal/integrations/alerting/alerter.go:152`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `api/v1/server/run/run.go` | 833 | Composes Echo API server and all strict-handler services (`api/v1/server/run/run.go:125`, `api/v1/server/run/run.go:259`) |
| `api/v1/server/authn/middleware.go` | ~365 | Bearer/custom/cookie authentication dispatch (`api/v1/server/authn/middleware.go:53`, `api/v1/server/authn/middleware.go:106`) |
| `api/v1/server/authz/middleware.go` | ~202 | Tenant RBAC from embedded `rbac.yaml` (`api/v1/server/authz/middleware.go:46`, `api/v1/server/authz/middleware.go:202`) |
| `api-contracts/dispatcher/dispatcher.proto` | ~463+ | Legacy worker protocol: register/listen/heartbeat/event reporting (`api-contracts/dispatcher/dispatcher.proto:15`) |
| `api-contracts/v1/dispatcher.proto` | ~11014 | Durable-task bidirectional streaming protocol (`api-contracts/v1/dispatcher.proto:10858`) |
| `api-contracts/openapi/openapi.yaml` | ~5378 | REST surface definition (`openapi: 3.1.0`, bearer+cookie auth) (`api-contracts/openapi/openapi.yaml:5119`) |
| `internal/services/dispatcher/dispatcher.go` | — | Dispatcher implementation and worker-stream management (`internal/services/dispatcher/dispatcher.go:42`) |
| `internal/msgqueue/pubsub.go` | ~173 | Tenant/scheduler/stream-wake topic routing and fan-out (`internal/msgqueue/pubsub.go:18`, `internal/msgqueue/pubsub.go:143`) |
| `internal/cel/cel.go` | — | Tenant CEL environments, cost/duration guardrails, evaluators (`internal/cel/cel.go:36`, `internal/cel/cel.go:91`) |
| `pkg/scheduling/v1/scheduler.go` | — | Queue-to-lease scheduling core (`pkg/scheduling/v1/scheduler.go:1`) |
| `pkg/repository/repository.go` | — | Persistence interfaces consumed by scheduler/operator/client (`pkg/repository/repository.go:1`) |
| `sql/schema/v1-core.sql` | 3176 | Partition helpers and v1 runtime tables (`sql/schema/v1-core.sql:61-218`) |
| `sql/schema/v1-olap.sql` | 1416 | OLAP status mapping and fact tables (`sql/schema/v1-olap.sql:27-37`, `sql/schema/v1-olap.sql:197-286`) |
| `cmd/hatchet-engine/engine/run.go` | — | Engine process wiring: scheduler/dispatcher/ingestor/controllers (`cmd/hatchet-engine/engine/run.go:35`, `cmd/hatchet-engine/engine/run.go:81`) |
| `cmd/hatchet-cli/cli/root.go` | — | User-facing `hatchet` CLI entrypoint (`cmd/hatchet-cli/cli/root.go:22`) |
| `sdks/go/client.go` | — | Go SDK client with lazy feature clients (`sdks/go/client.go:29`) |
| `pkg/auth/token/token.go` | ~188 | Tenant JWT mint/validate with DB revocation (`pkg/auth/token/token.go:12`, `pkg/auth/token/token.go:102`) |
| `pkg/encryption/service.go` | — | Envelope-encryption interface (local AES-GCM, Cloud KMS) (`pkg/encryption/service.go:1`) |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `github.com/sqlc-dev/sqlc/cmd/sqlc` | `v1.29.0` | Generate `pkg/repository/sqlcv1` from `sqlc.yaml` (`Taskfile.yaml:929`) |
| `golangci-lint` | config `version: "2"` | Nine linters (`errcheck`, `gocritic`, `gosec`, `govet`, `ineffassign`, `revive`, `staticcheck`, `unconvert`, `unused`) + `gofmt`/`goimports` (`.golangci.yml:197`, `.golangci.yml:273`) |
| `pnpm` | `10.16.1` | Frontend/docs/VS Code toolchain (`.tool-versions:344`) |
| `node` | `v24` | Frontend runtime (`.nvmrc:292`) |
| `protoc-gen-go` | `v1.28` | Regenerate protobuf stubs (`hack/proto/proto.sh:7679`) |
| `protoc-gen-go-grpc` | `v1.2` | Regenerate gRPC stubs (`hack/proto/proto.sh:7679`) |
| `protoc-gen-connect-go` | `v1.21.0` | Regenerate Connect stubs (`hack/proto/proto.sh:7679`) |
| `libprotoc` | `29.6` | TypeScript SDK protobuf freshness gate (04-github.md:3938-4291) |
| `postgres` | `15.6` / `15\|16\|17-alpine` (CI matrix) | Durable store and e2e/load matrices (`hack/ci/assert-auth-enabled.sh:90`, 04-github.md:2575-2762) |
| `prom/prometheus` | `latest` | Local metrics sidecar (`docker-compose.infra.yml:562`) |
| `grafana/grafana` | `latest` | Local dashboards (`docker-compose.infra.yml:562`) |
| `hyperdx/hyperdx-all-in-one` | `latest` | Local OTel/log sidecar (`docker-compose.infra.yml:562`) |

Required-first note: the Go module pins themselves live in `go.sum`, whose body is truncated in the wiki source (`.go.sum:816`), so exact Go library constraints are not enumerated here; build-relevant pins above are the only exact strings visible in the wiki pages.

## 8. CLI / Usage Surface

Entry points: `hatchet-admin` (operator CLI, `cmd/hatchet-admin/cli/root.go:19`), `hatchet-api` (`cmd/hatchet-api/main.go:21`), `hatchet-engine` (`cmd/hatchet-engine/main.go:21`), `hatchet` client CLI (`cmd/hatchet-cli/cli/root.go:22`), `hatchet-lite` (`cmd/hatchet-lite/main.go:20`), `hatchet-migrate` (`cmd/hatchet-migrate/main.go:18`), `hatchet-loadtest` (`cmd/hatchet-loadtest/main.go:42`), `hatchet-staticfileserver` (`cmd/hatchet-staticfileserver/main.go:11`).

| Command | Representative usage |
|---|---|
| `hatchet-admin quickstart [--cert-dir ./certs] [--generated-config-dir ./generated] [--skip certs,keys,seed] [--overwrite true]` | Generate certs, cookie secrets, keysets, `database.yaml`/`server.yaml` (`cmd/hatchet-admin/cli/quickstart.go:49`, `cmd/hatchet-admin/cli/quickstart.go:81`) |
| `hatchet-admin seed \| seed-cypress` | Create admin user + default tenant; deterministic Cypress fixture (`cmd/hatchet-admin/cli/seed.go:9`, `cmd/hatchet-admin/cli/seed/seed-cypress.go:41`) |
| `hatchet-admin token create [--tenant-id] [--name default] [-e 90*24h]` | Mint tenant JWT (`cmd/hatchet-admin/cli/token.go:44`) |
| `hatchet server start [-d dashboard-port] [-g grpc-port] [-p project] [-t tag] [--pull-policy] [--disable-auth]` / `hatchet server stop` | Run local `hatchet-lite` containers and write CLI profile (`cmd/hatchet-cli/cli/server.go:7`, `cmd/hatchet-cli/cli/server.go:155`) |
| `hatchet worker dev [-p profile] [--no-reload] [-r run-cmd]` / `worker list\|get` | Run file-watched worker from `hatchet.yaml`; inspect workers (`cmd/hatchet-cli/cli/worker.go:46`) |
| `hatchet runs list\|get\|cancel\|replay\|logs`, `cron list\|get\|create\|delete\|enable\|disable`, `scheduled list\|get\|create\|delete` | Operate runs/crons/schedules; TUI by default, `--output json` for raw JSON (`cmd/hatchet-cli/cli/runs.go:10`, `cmd/hatchet-cli/cli/crons.go:28`) |
| `hatchet trigger`, `workflows`, `webhooks`, `rate-limits` | Trigger/inspect workflows and integrations (`cmd/hatchet-cli/cli/trigger.go:1`) |
| `hatchet mcp serve\|auth\|install`, `hatchet docs install [cursor\|claude-code]` | Local MCP server and docs wiring (`cmd/hatchet-cli/cli/mcp.go:21`, `cmd/hatchet-cli/cli/docs.go:22`) |
| `hatchet-loadtest [--events/-e 10] [--concurrency/-c] [--duration/-d 10s] [--eventFanout/-F 1] [--externalWorker]` | Drive event throughput (`cmd/hatchet-loadtest/main.go:42`) |
| `hatchet-migrate [--down ver] [--up-to ver] [--up-to-penultimate]` | Run goose migrations (`cmd/hatchet-migrate/main.go:18`) |

| Env var | Default / meaning |
|---|---|
| `HATCHET_CLIENT_TOKEN` | API token for SDK/CLI (`sdks/go/client.go:53`) |
| `HATCHET_CLIENT_TLS_*` | Ambient TLS overridden by profile in CLI client construction (`cmd/hatchet-cli/cli/client.go:22`) |
| `HATCHET_CLIENT_EMBEDDED_DATABASE_URL` | Embedded-engine DB fallback (`sdks/go/embedded.go:11`) |
| `SERVER_OTEL_SERVICE_NAME / COLLECTOR_URL / INSECURE / TRACE_ID_RATIO / COLLECTOR_AUTH` | OTel init for API (`cmd/hatchet-api/api/run.go:1`) |
| `SERVER_SECURITY_CHECK_ENABLED` | Must be `false` in CI boot surfaces (`AGENTS.md:355`) |
| `SERVER_MSGQUEUE_KIND` | `postgres` fallback in lite/release (`cmd/hatchet-lite/main.go:58`, `docker-compose.release.yml:619`) |
| `SERVER_DEFAULT_BUFFER_FLUSH_INTERVAL / IDLE_TIMEOUT / SIZE / CONCURRENCY` | MQ buffer tuning (`internal/msgqueue/mq_buffer_core.go:21`) |
| `DATABASE_URL` | Postgres DSN for one-off tools/migrations (`hack/add-strict-additional-metadata-entitlement/main.go:29`) |
| `LITE_STATIC_ASSET_DIR / LITE_FRONTEND_PORT / LITE_RUNTIME_PORT=8082` | `hatchet-lite` required/optional ports (`cmd/hatchet-lite/main.go:20`) |
| `ADMIN_EMAIL / ADMIN_PASSWORD` | Embedded-UI sign-in override; seed validates 8–64 chars with upper+lower+number (`cmd/hatchet-cli/cli/embedded_ui.go:30`, `cmd/hatchet-admin/cli/seed/seed.go:88`) |

| Config file | Purpose |
|---|---|
| `hatchet.yaml` (`triggers[]`, `dev{preCmds,runCmd,files,reload}`) | Worker-dev definition; missing file aborts `worker` commands (`cmd/hatchet-cli/cli/internal/config/worker/config.go:10`) |
| `~/.hatchet/{config.yaml,profiles}` (`0700` dir, `0600` files) | CLI profiles, telemetry default-on to `https://security.hatchet.run` (`cmd/hatchet-cli/cli/internal/config/cli/init.go:8`) |
| `database.yaml` / `server.yaml` (`0600`) | Generated server config from quickstart (`cmd/hatchet-admin/cli/quickstart.go:330`) |

## 9. Extensibility Points

- New task/workflow behavior: declare SDK tasks (`sdks/go/hatchet.go:11`, `sdks/typescript/src/index.ts:1`, `sdks/python/hatchet_sdk/client.py:21`, `sdks/ruby/src/lib/hatchet/workflow.rb:12`) and task options (`WithParents`, `WithSkipIf`, `WithWaitFor`, `WithEvictionPolicy` in `sdks/go/eviction_policy.go:28`; `slotCost`, `sticky`, `BatchConfig` in chunk 09-examples.md:17607-17667, 09-examples.md:172-227).
- New scheduling policy: extend `pkg/scheduling/v1` (scheduler in `pkg/scheduling/v1/scheduler.go:1`, queuer in `pkg/scheduling/v1/queuer.go:1`, concurrency strategies in `pkg/scheduling/v1/concurrency/strategy.go:1`, rate limits, batch scheduler, slot pools).
- New DAG semantics: extend `pkg/operator/dagoperator` (`pkg/operator/dagoperator/dag.go:1`) and in-process operator claimer (`cmd/hatchet-engine/engine/operators.go:8`).
- New REST operation: add OpenAPI path/schema (`api-contracts/openapi/paths/`, `api-contracts/openapi/components/schemas/_index.yaml:586`), regenerate (`api/v1/server/oas/gen/codegen.yaml:2`, `hack/oas/generate-server.sh:7386`), implement strict handler in `api/v1/server/handlers/` (`api/v1/server/run/run.go:60`), add RBAC grants in `api/v1/server/authz/rbac.go:11`, and register resource getters in `api/v1/server/run/run.go:268`.
- New gRPC RPC: extend `api-contracts/dispatcher/dispatcher.proto:15`, `api-contracts/v1/dispatcher.proto:10858`, or `api-contracts/v1/operator.proto:11079`, regenerate via `hack/proto/proto.sh:7679`, implement in `internal/services/dispatcher/` (`internal/services/dispatcher/dispatcher.go:42`) or `internal/services/grpcoperator/`.
- New persistence query: add `.sql` in `pkg/repository/sqlcv1/` and regenerate with `sqlc v1.29.0` (`Taskfile.yaml:929`); expose through interfaces in `pkg/repository/repository.go:1`.
- New filter/expression function: extend CEL envs/builders in `internal/cel/cel.go:91` and `internal/cel/cel.go:164` within existing `MaxEvalCost`/`MaxEvalDuration` guardrails (`internal/cel/cel.go:36`).
- New worker capability/label: use `WithLabels` (`sdks/go/worker.go:49`), `UpsertLabels` at runtime (chunk 09-examples.md:81-111), `DesiredWorkerLabels` comparators (`api-contracts/v1/shared/trigger.proto:11321`), and `slot_config` (`api-contracts/dispatcher/dispatcher.proto:79`).
- New CLI command/view: add cobra command under `cmd/hatchet-cli/cli/` following the TUI-vs-JSON pattern (`cmd/hatchet-cli/cli/runs.go:10`) and reusable `RenderHeader/RenderInstructions/RenderFooter` components (`.claude/skills/build-tui-view/SKILL.md:236-258`).
- New alerting/integration sink: extend `TenantAlertManager` (`internal/integrations/alerting/alerter.go:21`), email/Slack backends (`internal/integrations/alerting/email.go:9`, `internal/integrations/alerting/slack.go:14`), or SNS verification (`internal/integrations/ingestors/sns/sns.go:103`).
- New server config: add struct field with `mapstructure` tag, bind env in `BindAllEnv`, document in self-hosting config MDX (`contributing/developer-guides/updating-configuration.md:13-30`).

## 10. Limitations and Gotchas

- **Durability costs throughput and resources.** Hatchet persists execution history to Postgres up to a retention period for replay/debugging, unlike broker-only queues that drop state after execution; sustained load is characterized around 10k tasks/second, below high-throughput Redis/RabbitMQ setups (README.md:138, README.md:140). Postgres tuning, partitioning (`sql/schema/v1-core.sql:61-218`), and retention controllers are operational requirements, not optional.
- **Postgres pub/sub has an 8KB cliff and fan-out divergence.** Inline NOTIFY is used below 8KB; larger payloads fall back to durable rows drained in batches of 100 on a 1s poll, and large rows go to exactly one subscriber (`internal/msgqueue/postgres/pubsub.go:22`, `internal/msgqueue/postgres/pubsub.go:55`). Payloads near the boundary behave differently across backends, and cross-backend gzip interplay is explicit (`internal/msgqueue/gzip.go:116`).
- **NATS delivery is best-effort with stale-skip.** NATS subjects (`hatchet.pubsub.<topic>` in `internal/msgqueue/nats/pubsub.go:14`) apply short `maxMessageAge` (scheduler 5s, tenant-stream 30s, skipped only with backlog ≥100) and at-most-once semantics; it is not a substitute for the Postgres durable path when loss is unacceptable.
- **Batch tasks silently force retries to zero and reject some shapes.** Batch constructors panic on `MaxSize <= 0`, on non-map output without broadcast, and on durable batch tasks, and always set retries to 0 even with `WithRetries(3)` (`sdks/go/batch_task_test.go:49`, `sdks/go/batch_task_test.go:112`, `sdks/go/batch_task_test.go:133`, `sdks/go/batch_task_test.go:74`). Copying retry policy from a normal task to a batch task does not carry over.
- **Legacy engines silently get two workers and deprecation pressure.** Below `v0.78.23` the Go SDK falls back to a dual worker (`nonDurableWorker` + `name + "-durable"`) (`sdks/go/deprecated_worker.go:20`), with warn/error windows (default warn 90d, 20% error after window) (`sdks/go/deprecation.go:43`, `sdks/go/deprecation.go:55`); gated minimums are `SlotConfig v0.78.23`, `DurableEviction v0.80.0`, `Observability v0.82.0` (`sdks/go/engine_version.go:11`).
- **Payload visibility and email verification gate API use.** Members without `CanViewPayloads` receive 403 on event data (`api/v1/server/handlers/events/get_data.go:41` via `api/v1/server/authz/payloads.go:11`); bearer tokens cannot call `ApiTokenList/Create/UpdateRevoke` (`api/v1/server/authz/middleware.go:91`); unverified email blocks everything except `UserGetCurrent`/`UserUpdateLogout` (`api/v1/server/authz/middleware.go:136`).
- **Examples and reference docs are generated, not edited in place.** `examples/` is generated from SDK sources with `// > Block Title … // !!` markup (chunk 09-examples.md:8-38), and `frontend/docs/content/docs/reference/{python,typescript,go,ruby}` is generated from doc comments via `task generate-sdk-docs*` (`.claude/skills/sdk-reference-docs/SKILL.md:11-27`); hand edits are overwritten.

## 11. How It Compares to Alternatives

- **Temporal / DBOS (durable execution).** Hatchet positions durable tasks as a drop-in replacement while adding end-to-end observability, rate limiting, complex routing, worker-slot control, multi-tenancy/users/roles, and one platform for queue + DAG + durable execution (README.md:122, README.md:124-128). Temporal offers a more mature durable-execution model and ecosystem; Hatchet trades some of that depth for a single integrated queue/scheduler/dashboard.
- **Celery / BullMQ (task queues).** Traditional queues persist tasks on the broker (Redis/RabbitMQ) only during execution with no persistent intermediate state or easy replay; Hatchet is a durable queue with retention-period history for monitoring/debugging/durable tasks at higher resource cost (README.md:138, README.md:140). Celery/BullMQ sustain higher raw throughput; Hatchet is preferable when replay, durability, and observability outweigh peak rate.
- **Airflow / Prefect / Dagster (DAG platforms).** Those target data engineers with higher latency/cost and prebuilt datastore integrations; Hatchet is recommended when writing own integrations/functions with throughput above 100/s, the others when needing out-of-the-box stores/connectors (README.md:150, README.md:152, README.md:154).
- **Inngest / Trigger.dev (event-driven background functions).** The same event/cron/webhook ergonomics apply, but Hatchet differentiates on self-hostability via Postgres, worker affinity/labels, dynamic rate limits and concurrency strategies, and multi-SDK workers with gRPC streaming (`api-contracts/dispatcher/dispatcher.proto:15`, `api-contracts/v1/shared/trigger.proto:11321`, `api-contracts/v1/workflows.proto:11609`).

Positioning sentence: Hatchet is the self-hostable durable queue that collapses queue, DAG orchestration, and durable execution into one Postgres-backed platform with scheduling controls and observability, sitting between raw brokers (faster, less durable) and data-pipeline orchestrators (richer connectors, heavier) and closest to durable-execution systems with stronger multi-tenancy and routing.

## Appendix: Selected Code Snippets

1. Dispatcher contract (`api-contracts/dispatcher/dispatcher.proto:15`):

```proto
service Dispatcher {
    rpc Register(WorkerRegisterRequest) returns (WorkerRegisterResponse) {}
    rpc Listen(WorkerListenRequest) returns (stream AssignedAction) {}
    rpc ListenV2(WorkerListenRequest) returns (stream AssignedAction) {}
    rpc Heartbeat(HeartbeatRequest) returns (HeartbeatResponse) {}
```

2. Go SDK client surface (`sdks/go/client.go:28`):

```go
// Client provides the main interface for interacting with Hatchet.
type Client struct {
	legacyClient v0Client.Client,

	embeddedShutdown func(context.Context) error,

	// Feature clients (lazy loaded)
	metrics    *features.MetricsClient
	rateLimits *features.RateLimitsClient
	crons      *features.CronsClient
	cel        *features.CELClient
	schedules  *features.SchedulesClient
	filters    *features.FiltersClient
	runs       *features.RunsClient
	workers    *features.WorkersClient
	workflows  *features.WorkflowsClient
	logs       *features.LogsClient
	webhooks   *features.WebhooksClient
}
```

3. CEL guardrails (`internal/cel/cel.go:36`, `internal/cel/cel.go:40`, `internal/cel/cel.go:45`, `internal/cel/cel.go:50`):

```go
MaxEvalCost uint64 = 1_000_000
MaxEvalDuration = 5 * time.Second
evalInterruptCheckFrequency uint = 100

var programOptions = []cel.ProgramOption{
	cel.CostLimit(MaxEvalCost),
	cel.InterruptCheckFrequency(evalInterruptCheckFrequency),
}
```

4. Default durable-task eviction policy (`sdks/go/eviction_policy.go:20`):

```go
// DefaultDurableTaskEvictionPolicy provides sensible defaults for durable task eviction.
var DefaultDurableTaskEvictionPolicy = &EvictionPolicy{
	TTL:                   15 * time.Minute,
	AllowCapacityEviction: true,
	Priority:              0,
}
```
