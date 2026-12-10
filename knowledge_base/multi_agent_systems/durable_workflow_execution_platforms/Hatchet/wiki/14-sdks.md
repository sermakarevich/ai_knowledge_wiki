> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# sdks

**In one sentence:** The `sdks/` tree ships the Go, TypeScript, Python, and Ruby client libraries that declare workflows/tasks, run workers, push events, and manage runs/crons/schedules against the Hatchet engine.

## Key points

- `sdks/` contains four parallel SDKs — `sdks/go`, `sdks/typescript`, `sdks/python`, `sdks/ruby` — totalling 1915 source files (116 Go + 526 TypeScript + 712 Python + 561 Ruby file headings in the chunk) (`sdks/go/batch.go:1`, `sdks/typescript/src/index.ts:1`, `sdks/python/hatchet_sdk/client.py:1`, `sdks/ruby/src/lib/hatchet/workflow.rb:12`).
- The Go `Client` is the main entrypoint: it wraps a legacy `v0Client.Client`, holds an `embeddedShutdown` hook, and lazy-loads feature clients (`metrics`, `rateLimits`, `crons`, `cel`, `schedules`, `filters`, `runs`, `workers`, `workflows`, `logs`, `webhooks`) (`sdks/go/client.go:29`, `sdks/go/client.go:35`, `sdks/python/hatchet_sdk/client.py:21`).
- Go workers use unified `slot_config` by default with options `WithWorkflows`/`WithSlots`/`WithLabels`/`WithLogger`, and fall back to a legacy dual-worker (`nonDurableWorker` + `name + "-durable"`) when the engine is older than `v0.78.23` (`sdks/go/worker.go:34`, `sdks/go/worker.go:41`, `sdks/go/deprecated_worker.go:20`, `sdks/go/deprecated_worker.go:35`).
- Batch tasks are configured by `BatchConfig` (`MaxSize`, `MaxInterval`, `GroupKey`, `GroupMaxRuns`, `BroadcastOutput`), force `retries` to `0`, panic on `MaxSize <= 0`, on non-map output without broadcast, and on durable batch tasks (`sdks/go/batch.go:10`, `sdks/go/batch_task_test.go:49`, `sdks/go/batch_task_test.go:74`, `sdks/go/batch_task_test.go:98`).
- Durable-task eviction is a first-class SDK concept in every SDK: Go `EvictionPolicy{TTL, AllowCapacityEviction, Priority}` defaults to `15m / true / 0`, mirrored by TypeScript `EvictionPolicy{ttl, allowCapacityEviction, priority}` defaulting to `'15m' / true / 0` (`sdks/go/eviction_policy.go:7`, `sdks/go/eviction_policy.go:21`, `sdks/typescript/src/v1/client/worker/eviction/eviction-policy.ts:3`, `sdks/typescript/src/v1/client/worker/eviction/eviction-policy.ts:23`).
- Feature clients follow one pattern per SDK (cron/schedule/run/CEL/logs/metrics/rate-limits/workers/workflows/webhooks/filters/tenant/streams) and each SDK ships OpenTelemetry instrumentation plus a docs generator that emits reference pages from source (`sdks/go/features/crons.go:43`, `sdks/go/features/schedules.go:34`, `sdks/go/opentelemetry/instrumentor.go:28`, `sdks/typescript/src/v1/index.ts:1`, `sdks/go/docs/generator/agentdocs.go:1161`).
- Engine-version gating and deprecation are explicit: `MinEngineVersion{SlotConfig: v0.78.23, DurableEviction: v0.80.0, Observability: v0.82.0}`, `EmitDeprecationNotice` with `WarnWindow`/`ErrorWindow` (default warn 90d, 20% error after window), and `WithEmbedded` in-process engine support (`sdks/go/engine_version.go:11`, `sdks/go/deprecation.go:43`, `sdks/go/deprecation.go:55`, `sdks/go/embedded.go:74`).

---

## Go SDK — client, worker, and package entrypoint

The Go entrypoint is `sdks/go/hatchet.go:11` (`client.NewWorkflow`), `sdks/go/client.go:29` (`type Client struct`), and `sdks/go/worker.go:10` (`type WorkerOption`).

Verbatim (`sdks/go/client.go:28`):

```go
// Client provides the main interface for interacting with Hatchet.
type Client struct {
	legacyClient v0Client.Client

	embeddedShutdown func(context.Context) error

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

Verbatim (`sdks/go/worker.go:13`):

```go
type workerConfig struct {
	workflows       []WorkflowBase
	slots           int
	slotsSet        bool
	durableSlots    int
	durableSlotsSet bool
	labels          map[string]any
	logger          *zerolog.Logger
	panicHandler    func(ctx Context, recovered any)
}
```

Verbatim (`sdks/go/hatchet.go:11`):

```go
//	workflow := client.NewWorkflow("my-workflow",
//		hatchet.WithWorkflowConcurrency(hatchet.Concurrency{
//			Expression: "input.userId",
//			MaxRuns:    5,
//		}))
//	fmt.Printf("Workflow name: %s\n", workflow.Name()) // Includes namespace if set
//
//	task1 := workflow.NewTask("task-1", MyTaskFunction)
//	task2 := workflow.NewTask("task-2", MyOtherTaskFunction,
//		hatchet.WithParents(task1))
//
//	worker, err := client.NewWorker("worker-name", hatchet.WithWorkflows(workflow))
```

| Go `ClientOpt` constructor (`sdks/go/client.go:55`) | Exact signature | Behaviour |
|---|---|---|
| `WithToken` | `WithToken(token string) ClientOpt` | API token, defaults to `HATCHET_CLIENT_TOKEN` (`sdks/go/client.go:53`) |
| `WithHostPort` | `WithHostPort(host string, port int) ClientOpt` | Overrides gRPC address from token/env (`sdks/go/client.go:61`) |
| `WithNamespace` | `WithNamespace(namespace string) ClientOpt` | Prefixes workflow/event/cron names (`sdks/go/client.go:65`) |
| `WithTenantId` | `WithTenantId(tenantId string) ClientOpt` | Overrides tenant from token (`sdks/go/client.go:70`) |
| `WithTLSConfig` | `WithTLSConfig(tlsConfig *tls.Config) ClientOpt` | `nil` means insecure (`sdks/go/client.go:77`) |
| `WithGRPCHeaders` | `WithGRPCHeaders(headers map[string]string) ClientOpt` | Added to every gRPC request (`sdks/go/client.go:237`) |
| `WithSharedMeta` | `WithSharedMeta(meta map[string]string) ClientOpt` | Attached to every pushed event (`sdks/go/client.go:242`) |
| `WithEmbedded` | `WithEmbedded(opts ...EmbeddedOption) v0Client.ClientOpt` | Boots in-process engine (`sdks/go/embedded.go:74`) |

| Go `WorkerOption` (`sdks/go/worker.go:34`) | Effect |
|---|---|
| `WithWorkflows(workflows ...WorkflowBase)` | Registers workflows and standalone tasks (`sdks/go/worker.go:34`) |
| `WithSlots(slots int)` | Max concurrent runs, sets `slotsSet` (`sdks/go/worker.go:41`) |
| `WithLabels(labels map[string]any)` | Worker labels for routing (`sdks/go/worker.go:49`) |
| `WithLogger(logger *zerolog.Logger)` | Worker logger, else inherits client logger (`sdks/go/worker.go:56`) |

## Go SDK — legacy workers, versioning, and deprecation

Pre-`slot_config` engines get two workers instead of one (`sdks/go/deprecated_worker.go:3`).

Verbatim (`sdks/go/deprecated_worker.go:19`):

```go
// minSlotConfigVersion is the minimum engine version that supports multiple slot types.
const minSlotConfigVersion = "v0.78.23"

// legacyEngineDeprecationStart is the date when slot_config support was released.
var legacyEngineDeprecationStart = time.Date(2026, 2, 12, 0, 0, 0, 0, time.UTC)
```

`isLegacyEngine` calls `Dispatcher().GetVersion`, treats `Unimplemented` or `version == "" || SemverLessThan(version, minSlotConfigVersion)` as legacy, and emits `EmitDeprecationNotice("legacy-engine", ...)` with `ErrorWindow: 180 * 24 * time.Hour` (`sdks/go/deprecated_worker.go:33`, `sdks/go/deprecated_worker.go:51`).

Verbatim (`sdks/go/engine_version.go:10`):

```go
// MinEngineVersion defines minimum engine versions for feature support.
var MinEngineVersion = struct {
	SlotConfig      string
	DurableEviction string
	Observability   string
}{
	SlotConfig:      "v0.78.23",
	DurableEviction: "v0.80.0",
	Observability:   "v0.82.0",
}
```

| Check (`sdks/go/engine_version.go:22`) | Signature |
|---|---|
| `GetEngineVersion` | `GetEngineVersion(ctx context.Context) (string, error)` (`sdks/go/engine_version.go:22`) |
| `SupportsDurableEviction` | `SupportsDurableEviction(engineVersion string) (bool, error)` (`sdks/go/engine_version.go:31`) |
| `SemverLessThan` | `SemverLessThan(a, b string) bool` (`sdks/go/deprecation.go:1064`) |
| `ParseSemver` | `ParseSemver(v string) (int, int, int)` (`sdks/go/deprecation.go:1047`) |

Verbatim (`sdks/go/deprecation.go:42`):

```go
// DeprecationOpts provides optional configuration for EmitDeprecationNotice.
type DeprecationOpts struct {
	// WarnWindow is how long after start the notice is a warning.
	// Defaults to 90 days if zero.
	WarnWindow time.Duration

	// ErrorWindow is how long after start the notice is an error log.
	// After this window, calls have a 20% chance of returning an error.
	// If zero (default), the error/raise phase is never reached and the notice
	// stays at error-level logging indefinitely.
	ErrorWindow time.Duration
}
```

Timeline is `0 to WarnWindow: WARNING`, `WarnWindow to ErrorWindow: ERROR`, `after ErrorWindow: error 1-in-5 calls`, default `WarnWindow=90d, ErrorWindow=0` (`sdks/go/deprecation.go:5`, `sdks/go/deprecation.go:10`, `sdks/go/deprecation.go:55`).

## Go SDK — batch, durable children, eviction, events, errors

Verbatim (`sdks/go/batch.go:5`):

```go
// BatchMemberId identifies a single item within a batch task's input/output map. Its value
// is the external id of the buffered item's underlying task run.
type BatchMemberId = string

// BatchConfig configures batching behavior for a batch task. See Workflow.NewBatchTask.
type BatchConfig = types.BatchConfig
```

| `BatchConfig` field (set in `sdks/go/batch_task_test.go:49`) | Meaning |
|---|---|
| `MaxSize` | Batch max size; `0`/`-1` panics (`sdks/go/batch_task_test.go:112`) |
| `MaxInterval` | `*time.Duration`, serialised to `BatchMaxIntervalMs` (`sdks/go/batch_task_test.go:66`) |
| `GroupKey` | e.g. `"input.group"` (`sdks/go/batch_task_test.go:68`) |
| `GroupMaxRuns` | e.g. `int32(3)` (`sdks/go/batch_task_test.go:70`) |
| `BroadcastOutput` | `false` for map output, `true` for broadcast (`sdks/go/batch_task_test.go:71`) |

Batch tasks always force `Retries` to `0`, even with `WithRetries(3)` (`sdks/go/batch_task_test.go:74`, `sdks/go/batch_task_test.go:98`), and panic on non-map output without broadcast or on `withDurable()` (`sdks/go/batch_task_test.go:133`, `sdks/go/batch_task_test.go:144`).

Verbatim (`sdks/go/eviction_policy.go:5`):

```go
// EvictionPolicy configures how durable tasks are evicted from worker slots
// when they are in a waiting state (e.g. sleeping, waiting for events, waiting for children).
type EvictionPolicy struct {
	// TTL is the maximum continuous waiting duration before TTL-eligible eviction.
	// A zero value means no TTL-based eviction.
	TTL time.Duration

	// AllowCapacityEviction controls whether this task may be evicted under durable-slot pressure.
	AllowCapacityEviction bool

	// Priority determines eviction order when multiple candidates exist.
	// Lower values are evicted first.
	Priority int
}
```

Verbatim (`sdks/go/eviction_policy.go:20`):

```go
// DefaultDurableTaskEvictionPolicy provides sensible defaults for durable task eviction.
var DefaultDurableTaskEvictionPolicy = &EvictionPolicy{
	TTL:                   15 * time.Minute,
	AllowCapacityEviction: true,
	Priority:              0,
}
```

`WithEvictionPolicy(policy *EvictionPolicy) TaskOption` sets `config.evictionPolicy` (`sdks/go/eviction_policy.go:28`). Durable child workflows go through `runDurableChildWorkflowIfSupported(ctx, workflowName, input, runOpts)` returning `(*WorkflowRunRef, bool, error)`, gated on `DurableTaskListener() != nil && DurableEvictionSupported()` (`sdks/go/durable_child.go:26`, `sdks/go/durable_child.go:38`).

Verbatim (`sdks/go/events.go:7`):

```go
// EventClient sends events to Hatchet, triggering any workflows subscribed to the event key.
// Obtain one from Client.Events().
type EventClient = v0Client.EventClient
```

Push options are `WithEventMetadata(metadata map[string]string)`, `WithEventPriority(priority *int32)`, `WithFilterScope(scope *string)` (`sdks/go/events.go:21`, `sdks/go/events.go:25`, `sdks/go/events.go:32`).

| Go error helper (`sdks/go/errors.go:9`) | Signature |
|---|---|
| `NewNonRetryableError` | `NewNonRetryableError(err error) error` (`sdks/go/errors.go:17`) |
| `IsNonRetryableError` | `IsNonRetryableError(err error) bool` (`sdks/go/errors.go:22`) |
| `IsNonDeterminismError` | `IsNonDeterminismError(err error) (*NonDeterminismError, bool)` (`sdks/go/errors.go:43`) |
| `IsEvictionNotSupportedError` | `IsEvictionNotSupportedError(err error) (*EvictionNotSupportedError, bool)` (`sdks/go/errors.go:69`) |

## Go SDK — feature clients

Each client holds `api *rest.ClientWithResponses` plus `tenantId uuid.UUID` (`sdks/go/features/cel.go:13`, `sdks/go/features/crons.go:44`, `sdks/go/features/schedules.go:34`, `sdks/go/features/runs.go:17`).

Verbatim (`sdks/go/features/crons.go:25`):

```go
// CreateCronTrigger contains the configuration for creating a cron trigger.
type CreateCronTrigger struct {
	// Name is the unique identifier for the cron trigger.
	Name string `json:"name"`

	// Expression is the cron expression that defines the schedule.
	Expression string `json:"expression"`

	// (optional) Input is the input data for the workflow.
	Input map[string]interface{} `json:"input,omitempty"`

	// (optional) AdditionalMetadata is metadata to associate with the cron trigger.
	AdditionalMetadata map[string]interface{} `json:"additionalMetadata,omitempty"`

	// (optional) Priority is the priority of the run triggered by the cron.
	Priority *RunPriority `json:"priority,omitempty"`
}
```

Cron priority is `RunPriorityLow = 1`, `RunPriorityMedium = 2`, `RunPriorityHigh = 3` (`sdks/go/features/crons.go:16`), validated by `IsValidCronExpression(expression string) bool` and `Create(ctx, workflowName, cron)` (`sdks/go/features/crons.go:63`, `sdks/go/features/crons.go:71`).

Verbatim (`sdks/go/features/schedules.go:19`):

```go
// CreateScheduledRunTrigger contains the configuration for creating a scheduled run trigger.
type CreateScheduledRunTrigger struct {
	// TriggerAt specifies when the workflow should be triggered.
	TriggerAt time.Time `json:"triggerAt"`

	// Input is the optional input data for the workflow.
	Input map[string]interface{} `json:"input,omitempty"`

	// AdditionalMetadata is optional metadata to associate with the scheduled run.
	AdditionalMetadata map[string]interface{} `json:"additionalMetadata,omitempty"`

	Priority *RunPriority `json:"priority,omitempty"`
}
```

`RunsClient` exposes `Get(ctx, runId)` and `GetStatus(ctx, runId)` (`sdks/go/features/runs.go:42`, `sdks/go/features/runs.go:59`); `CELClient` exposes `Debug(ctx, expression, input, additionalMetadata, filterPayload)` (`sdks/go/features/cel.go:33`).

## Go SDK — embedded mode, OpenTelemetry, docs generator

Verbatim (`sdks/go/embedded.go:27`):

```go
// EmbeddedConfig configures the embedded engine started by WithEmbedded. The
// WithEmbedded* options set these fields.
type EmbeddedConfig struct {
	// GRPCPort overrides the port the embedded engine's gRPC server listens on.
	GRPCPort *int
	// APIPort overrides the port the embedded API server listens on.
	APIPort *int
	// StartAPI controls whether the embedded API server starts. Defaults to true.
	StartAPI *bool
	// RunMigrations controls whether the engine applies database migrations at
	// startup. Defaults to true.
	RunMigrations *bool
	// RabbitMQURL points the engine at a RabbitMQ instance for its message queue.
	RabbitMQURL *string
	// LogLevel sets the embedded engine's log level.
	LogLevel *string
	// DatabaseURL points the engine at an existing Postgres database instead of
	// the bundled one.
	DatabaseURL string
}
```

`resolveEmbeddedConfig` prefers `probe.Embedded`, else `HATCHET_CLIENT_EMBEDDED_DATABASE_URL` (`sdks/go/embedded.go:11`, `sdks/go/embedded.go:13`); `RegisterEmbeddedBackend(b EmbeddedBackend)` is called by a blank import of `hatchet-embedded` (`sdks/go/embedded.go:61`).

OTel `Instrumentor{ tracerProvider, tracer, opts }` is configured by `WithTracerProvider(tp)` and `DisableHatchetCollector()` (`sdks/go/opentelemetry/instrumentor.go:28`, `sdks/go/opentelemetry/instrumentor.go:45`, `sdks/go/opentelemetry/instrumentor.go:55`).

The docs generator injects a `Documentation for agents` block into `sdks/go/hatchet.go` from `frontend/docs/reference-map.json`, delimited by `agentDocsHeading` and `agentDocsDirective` (`sdks/go/docs/generator/agentdocs.go:1161`):

```go
agentDocsHeading   = "// # Documentation for agents"
agentDocsDirective = "//hatchet:agent-docs-generated (do not edit; regenerate with `go run ./docs/generator`)"
packageClauseLine  = "package hatchet"
```

## TypeScript SDK — layout, clients, and utilities

`sdks/typescript/src/index.ts:1` re-exports the v1 surface as the default `Hatchet` client; `sdks/typescript/src/v1/index.ts:1` re-exports client, features, worker, declaration, conditions, types, and error types.

Verbatim (`sdks/typescript/src/index.ts:1`):

```ts
import { HatchetClient as Hatchet } from '@hatchet/v1/client/client';

export * from './clients/rest';
export * from './clients/admin';
export * from './util/workflow-run-ref';

export * from './v1';
```

Verbatim (`sdks/typescript/src/v1/client/worker/eviction/eviction-policy.ts:3`):

```ts
export type EvictionPolicy = {
  /**
   * Maximum continuous waiting duration before TTL-eligible eviction.
   * `undefined` means no TTL-based eviction.
   */
  ttl?: Duration;

  /**
   * Whether this task may be evicted under durable-slot pressure.
   * @default true
   */
  allowCapacityEviction?: boolean;

  /**
   * Lower values are evicted first when multiple candidates exist.
   * @default 0
   */
  priority?: number;
};
```

Verbatim (`sdks/typescript/src/v1/client/worker/eviction/eviction-policy.ts:23`):

```ts
export const DEFAULT_DURABLE_TASK_EVICTION_POLICY: EvictionPolicy = {
  ttl: '15m',
  allowCapacityEviction: true,
  priority: 0,
};
```

Verbatim (`sdks/typescript/src/util/batch.ts:9`):

```ts
export function batch<T>(payloads: T[], numElm: number, maxBytes: number): Array<BatchedItem<T>> {
```

with items shaped `{ batchIndex: number; payloads: T[]; originalIndices: number[] }`, splitting when `currentBatchSize + requestSize > maxBytes || currentBatchPayloads.length >= numElm` (`sdks/typescript/src/util/batch.ts:1`, `sdks/typescript/src/util/batch.ts:21`).

JWT helpers in `sdks/typescript/src/util/config-loader/token.ts:3` are `getTenantIdFromJWT(token)` (requires `sub`), `getGrpcBroadcastAddressFromJWT(token)` (`grpc_broadcast_address || undefined`), and `getAddressesFromJWT(token)` (requires `server_url` + `grpc_broadcast_address`) with `JWTClaims{sub?, server_url?, grpc_broadcast_address?}` (`sdks/typescript/src/util/config-loader/token.ts:15`, `sdks/typescript/src/util/config-loader/token.ts:19`, `sdks/typescript/src/util/config-loader/token.ts:33`).

The core `EventsClient` pushes via `push(type, input, options)` and `bulkPush(type, inputs, options)` using `buildPushEventRequest`/`buildBulkPushEventRequest` plus `retrier` (`sdks/typescript/src/core/features/events.ts:23`, `sdks/typescript/src/core/features/events.ts:42`). Cron creation is zod-validated by `CreateCronTriggerSchema = z.object({ name, expression, input?, additionalMetadata?, priority? })` in `CronClient` (`sdks/typescript/src/v1/client/features/crons.ts:15`, `sdks/typescript/src/v1/client/features/crons.ts:32`).

## Python SDK — layout

`sdks/python/hatchet_sdk/client.py:21` defines `class Client` aggregating `dispatcher`, `event`, `listener`, `workflow_listener`, and feature clients.

Verbatim (`sdks/python/hatchet_sdk/client.py:21`):

```python
class Client:
    def __init__(
        self,
        config: ClientConfig,
        event_client: EventClient | None = None,
        admin_client: AdminClient | None = None,
        dispatcher_client: DispatcherClient | None = None,
        workflow_listener: PooledWorkflowRunListener | None = None,
        debug: bool = False,
    ):
```

Verbatim (`sdks/python/hatchet_sdk/client.py:40`):

```python
        self.cel = CELClient(self.config)
        self.cron = CronClient(self.config)
        self.filters = FiltersClient(self.config)
        self.logs = LogsClient(self.config)
        self.metrics = MetricsClient(self.config)
        self.rate_limits = RateLimitsClient(self.config)
```

`ClientConfig.validate_namespace` appends `_` and lowercases (`sdks/python/hatchet_sdk/config.py` visible tail), `validate_addresses` derives `host_port`/`server_url` from the JWT when unset, and `connection.py` builds `grpc.ssl_channel_credentials` for `tls`/`mtls` strategies with keepalive/compression channel options (`sdks/python/hatchet_sdk/connection.py:9` — file fully visible in chunk).

Python also ships `docs/generator/generate.py`, `docs/generate.sh`, per-concept `docs/client.md`, `docs/context.md`, `docs/runnables.md`, generated REST clients under `hatchet_sdk/clients/rest/api/`, protobuf stubs under `hatchet_sdk/contracts/`, and `examples/` + `tests/` trees (all present as file headings; large core files listed below were truncated in the chunk).

## Ruby SDK — layout

`Workflow` is a DAG of `Task`s with `on_events`/`on_crons`, concurrency, priority, filters, sticky, and idempotency (`sdks/ruby/src/lib/hatchet/workflow.rb:12`).

Verbatim (`sdks/ruby/src/lib/hatchet/workflow.rb:65`):

```ruby
def initialize(
  name:,
  on_events: [],
  on_crons: [],
  concurrency: nil,
  default_priority: nil,
  task_defaults: nil,
  default_filters: [],
  sticky: nil,
  idempotency: nil,
  client: nil
)
```

`Task` maps `DURATION_MAP = { second:, minute:, hour:, day:, week:, month:, year: }` and `COMPARATOR_MAP = { equal:, not_equal:, greater_than:, ... }`, with `parents`, `execution_timeout`, `schedule_timeout`, `retries`, `backoff_max_seconds`, `backoff_factor`, `rate_limits`, `concurrency`, `desired_worker_labels`, `wait_for` (`sdks/ruby/src/lib/hatchet/task.rb:18`, `sdks/ruby/src/lib/hatchet/task.rb:23`, `sdks/ruby/src/lib/hatchet/task.rb:30`).

`Context` exposes `workflow_run_id`, `step_run_id`, `additional_metadata`, `retry_count`, `attempt_number`, `deps`, `priority`, `filter_payload`, `worker_id` (`sdks/ruby/src/lib/hatchet/context.rb:16`), and tasks receive `|input, ctx|` with `ctx.task_output(step1)` (`sdks/ruby/src/lib/hatchet/context.rb:11`).

Verbatim (`sdks/ruby/src/lib/hatchet/worker_obj.rb:45`):

```ruby
def initialize(name:, client:, workflows: [], slots: 10, durable_slots: nil, labels: {})
```

The worker connects via gRPC, registers workflows, listens for assignments, and executes in a thread pool; it also records `engine_version` on `start` (`sdks/ruby/src/lib/hatchet/worker_obj.rb:6`, `sdks/ruby/src/lib/hatchet/worker_obj.rb:36`). TLS is `TLSConfig{strategy, cert_file, key_file, root_ca_file, server_name}` defaulting to `"tls"` with `HATCHET_CLIENT_TLS_*` env fallbacks, and healthchecks default to port `8001` disabled (`sdks/ruby/src/lib/hatchet/config.rb:21`, `sdks/ruby/src/lib/hatchet/config.rb:62`).

## Examples, e2e, and truncated files in this chunk

Go `hatchet.go` links per-feature examples (`simple`, `dag`, `conditions`, `events`, `cron`, `retries-concurrency`, `rate-limiting`, `bulk-operations`, `child-workflows`, `sticky-workers`, `durable`, `streaming`, `priority`, `timeouts`, `cancellations`, `on-failure`) (`sdks/go/hatchet.go:33`). Python `README.md` advertises workflow orchestration, retries, observability, scheduling, and event-driven triggers (`sdks/python/README.md:8`).

The chunk explicitly truncates long files; their full contents were not visible, so no claims are made beyond the visible prefix. Cut files include: `sdks/go/client.go`, `sdks/go/workflow.go`, `sdks/go/internal/declaration.go`, `sdks/go/internal/task/task.go`, `sdks/go/docs/generator/main.go`, `sdks/go/e2e/durable_test.go`, `sdks/go/e2e/worker.go`, `sdks/go/examples/migration-guides/temporal.go`, `sdks/python/CHANGELOG.md`, `sdks/python/apply_patches.py`, `sdks/python/hatchet_sdk/config.py`, `sdks/python/hatchet_sdk/context/context.py`, `sdks/python/hatchet_sdk/hatchet.py`, `sdks/python/hatchet_sdk/worker/worker.py`, `sdks/python/hatchet_sdk/clients/admin.py`, `sdks/python/hatchet_sdk/clients/events.py`, `sdks/python/hatchet_sdk/clients/listeners/durable_event_listener.py`, all `sdks/python/hatchet_sdk/clients/rest/api/*.py`, `sdks/python/hatchet_sdk/runnables/*.py`, `sdks/typescript/src/v1/client/client.ts`, `sdks/typescript/src/v1/declaration.ts`, `sdks/typescript/src/core/client.ts`, `sdks/typescript/src/v1/client/worker/context.ts`, `sdks/typescript/src/v1/client/worker/worker-internal.ts`, `sdks/typescript/src/v1/client/worker/workflow-proto.ts`, `sdks/typescript/src/v1/embedded.ts`, `sdks/typescript/src/v1/task.ts`, `sdks/typescript/src/clients/rest/generated/*.ts`, `sdks/typescript/src/protoc/**/*.ts`, `sdks/ruby/src/lib/hatchet/task.rb`, `sdks/ruby/src/lib/hatchet/worker/runner.rb`, `sdks/ruby/src/lib/hatchet/worker/durable_event_listener.rb`, `sdks/ruby/src/lib/hatchet/workflow.rb` (tail), and generated REST model files.

**Covers:** `sdks/go/batch.go`, `sdks/go/batch_task_test.go`, `sdks/go/client.go`, `sdks/go/worker.go`, `sdks/go/hatchet.go`, `sdks/go/events.go`, `sdks/go/errors.go`, `sdks/go/engine_version.go`, `sdks/go/eviction_policy.go`, `sdks/go/embedded.go`, `sdks/go/deprecation.go`, `sdks/go/deprecated_worker.go`, `sdks/go/durable_child.go`, `sdks/go/features/cel.go`, `sdks/go/features/crons.go`, `sdks/go/features/schedules.go`, `sdks/go/features/runs.go`, `sdks/go/opentelemetry/instrumentor.go`, `sdks/go/docs/generator/agentdocs.go`, `sdks/typescript/src/index.ts`, `sdks/typescript/src/v1/index.ts`, `sdks/typescript/src/util/batch.ts`, `sdks/typescript/src/util/config-loader/token.ts`, `sdks/typescript/src/core/features/events.ts`, `sdks/typescript/src/v1/client/features/crons.ts`, `sdks/typescript/src/v1/client/worker/eviction/eviction-policy.ts`, `sdks/python/hatchet_sdk/client.py`, `sdks/python/hatchet_sdk/connection.py`, `sdks/python/README.md`, `sdks/ruby/src/lib/hatchet/workflow.rb`, `sdks/ruby/src/lib/hatchet/task.rb`, `sdks/ruby/src/lib/hatchet/context.rb`, `sdks/ruby/src/lib/hatchet/worker_obj.rb`, `sdks/ruby/src/lib/hatchet/config.rb`
