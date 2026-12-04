> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SDKS
**In one sentence:** The `sdks/` tree ships the four worker/client SDKs (Go, Python, TypeScript, Ruby) that declare workflows/tasks, run workers, push events, and manage runs via gRPC + REST feature clients.
## Key points
- The Go SDK centers on `Client` (`sdks/go/client.go:185`) created by `NewClient(opts ...ClientOpt)` (`sdks/go/client.go:259`), with `WithToken`/`WithHostPort`/`WithNamespace`/`WithTenantId`/`WithTLSConfig` option bridges (`sdks/go/client.go:211-235`).
- Workers are created per client via `Client.NewWorker(name, options...)` (`sdks/go/client.go:352`), defaulting to `slots: 100, durableSlots: 1000` (`sdks/go/client.go:353-356`) and selecting unified `slot_config` vs legacy dual-worker registration by engine version (`sdks/go/client.go:369-375`).
- Batch tasks alias shared types (`type BatchMemberId = string`, `type BatchConfig = types.BatchConfig`) (`sdks/go/batch.go:13-18`), force `retries` to 0, and panic on invalid config/non-map output/durable markers (`sdks/go/batch_task_test.go:73-74`, `sdks/go/batch_task_test.go:112-151`).
- Each language exposes the same feature-client surface (metrics, rate limits, crons, CEL, schedules, filters, runs, workers, workflows, logs, webhooks): Go lazily loads them on `Client` (`sdks/go/client.go:190-201`); Python wires them in `Client.__init__` (`sdks/python/hatchet_sdk/client.py:23-62`); TypeScript re-exports them from `v1/index.ts` via `./client/features` (`sdks/typescript/src/v1/index.ts:2-8`); Ruby requires them in `hatchet-sdk.rb` (`sdks/ruby/src/lib/hatchet-sdk.rb:11-23`).
- Durable execution is a first-class cross-SDK concern: Go wraps durable actions with eviction-cache registration and a lazily started `DurableTaskListener` (`sdks/go/client.go:509-540`); TypeScript documents `Context` vs `DurableContext` (`sdks/typescript/src/v1/client/worker/context.ts:1-12`); Python ships `durable_event_listener.py` (909 lines) plus a legacy pre-eviction listener (`sdks/python/hatchet_sdk/clients/listeners/legacy/pre_eviction_durable_event_listener.py`).
- Engine compatibility is version-gated: Go defines `minSlotConfigVersion = "v0.78.23"` (`sdks/go/deprecated_worker.go:785`) and `MinEngineVersion{SlotConfig, DurableEviction, Observability, RetryAfter}` (`sdks/go/engine_version.go:7-16`); the generic `EmitDeprecationNotice(feature, message, start, logger, opts)` helper phases warn → error → 20% error (`sdks/go/deprecation.go:999-1044`).
- Every SDK ships its own reference-doc generator driven by the shared `frontend/docs/reference-map.json` mapping (Go: `sdks/go/docs/generator/main.go` + `agentdocs.go`; Python: `sdks/python/docs/generator/generate.py`; TypeScript: `sdks/typescript/docs/generate.ts`; Ruby: `sdks/ruby/docs/generate.rb`).
---
## Go SDK core (`sdks/go/`)
Client, worker, workflow/task declaration, and event/error/embedded helpers.

```go
// sdks/go/batch.go:13-18
type BatchMemberId = string
type BatchConfig = types.BatchConfig
```

```go
// sdks/go/client.go:185-202
type Client struct {
	legacyClient v0Client.Client
	embeddedShutdown func(context.Context) error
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

```go
// sdks/go/client.go:211-235 (option bridges, verbatim names)
func WithToken(token string) ClientOpt
func WithHostPort(host string, port int) ClientOpt
func WithNamespace(namespace string) ClientOpt
func WithTenantId(tenantId string) ClientOpt
func WithTLSConfig(tlsConfig *tls.Config) ClientOpt
func WithGRPCHeaders(headers map[string]string) ClientOpt
func WithSharedMeta(meta map[string]string) ClientOpt
func WithClientLogger(l *zerolog.Logger) ClientOpt
func WithClientLogLevel(lvl string) ClientOpt
func NewClient(opts ...ClientOpt) (*Client, error)
```

```go
// sdks/go/worker.go:18-60 (verbatim option names)
type WorkerOption func(*workerConfig)
func WithWorkflows(workflows ...WorkflowBase) WorkerOption
func WithSlots(slots int) WorkerOption
func WithLabels(labels map[string]any) WorkerOption
func WithLogger(logger *zerolog.Logger) WorkerOption
```

Task defaults live in `sdks/go/internal/task/task.go:27-67` (`TaskShared` with `ExecutionTimeout`, `ScheduleTimeout`, `Retries`, `RetryBackoffFactor`, `RetryMaxBackoffSeconds`, `RateLimits`, `WorkerLabels`, `Concurrency`, `SlotCost`, `Batch`, `Fn`), split into `TaskDeclaration[I]` vs durable declarations. Workflow-level aliases (`RunPriority`, `DesiredWorkerLabel`, `WorkerLabelComparator`, `Concurrency`) bridge `pkg/client/types` in `sdks/go/workflow.go:30-60`.

| Go worker slot knob | Default | Source |
|---|---|---|
| `slots` (default tasks) | `100` | `sdks/go/client.go:353-356` |
| `durableSlots` | `1000` | `sdks/go/client.go:353-356` |
| Legacy fallback | dual workers `< v0.78.23` | `sdks/go/deprecated_worker.go:785` |

## Go feature clients (`sdks/go/features/`)
One client per concept, all constructed over `rest.ClientWithResponses + tenantId`:

```go
// sdks/go/features/crons.go:23-40
type CreateCronTrigger struct {
	Name               string                 `json:"name"`
	Expression         string                 `json:"expression"`
	Input              map[string]interface{} `json:"input,omitempty"`
	AdditionalMetadata map[string]interface{} `json:"additionalMetadata,omitempty"`
	Priority           *RunPriority           `json:"priority,omitempty"`
}
func IsValidCronExpression(expression string) bool  // sdks/go/features/crons.go:68
```

```go
// sdks/go/features/runs.go:14-44 (verbs)
type RunsClient struct { api *rest.ClientWithResponses; tenantId uuid.UUID; v0Client client.Client; l *zerolog.Logger }
func (r *RunsClient) Get(ctx context.Context, runId string) (*rest.V1WorkflowRunDetails, error)
func (r *RunsClient) GetStatus(ctx context.Context, runId string) (*rest.V1TaskStatus, error)
```

```go
// sdks/go/features/workflows.go:14-44 — 5-minute cache, list-by-name lookup
cache.New(time.Minute * 5)
resp, err := w.api.WorkflowListWithResponse(ctx, w.tenantId, &rest.WorkflowListParams{Name: &workflowName})
```

Other verbs in the chunk: `features/cel.go`, `features/filters.go`, `features/logs.go`, `features/metrics.go`, `features/ratelimits.go`, `features/schedules.go`, `features/tenant.go`, `features/webhooks.go`, `features/workers.go` (all present; bodies truncated for `runs.go`/`workflows.go` tails).

## Go runtime concerns: events, errors, eviction, durable children, OTel
```go
// sdks/go/events.go:15-35
type EventClient = v0Client.EventClient
type PushOpFunc = v0Client.PushOpFunc
type BulkPushOpFunc = v0Client.BulkPushOpFunc
func WithEventMetadata(metadata map[string]string) PushOpFunc
func WithEventPriority(priority *int32) PushOpFunc
func WithFilterScope(scope *string) PushOpFunc
```

```go
// sdks/go/errors.go:12-39
type NonRetryableError = worker.NonRetryableError
func NewNonRetryableError(err error) error
func IsNonRetryableError(err error) bool
type RetryAfterError = worker.RetryAfterError
func NewRetryAfterError(after time.Duration, err error) error
type NonDeterminismError struct { TaskExternalID string; Message string; NodeID int64; InvocationCount int32 }
```

```go
// sdks/go/eviction_policy.go:7-32
type EvictionPolicy struct { TTL time.Duration; AllowCapacityEviction bool; Priority int }
var DefaultDurableTaskEvictionPolicy = &EvictionPolicy{TTL: 15 * time.Minute, AllowCapacityEviction: true, Priority: 0}
func WithEvictionPolicy(policy *EvictionPolicy) TaskOption
```

Durable child workflows only run when the context implements `durableTaskRuntime` with a live listener and eviction support (`sdks/go/durable_child.go:21-34`, `runDurableChildWorkflowIfSupported`). Lazy durable infra (`ensureDurableInfra`) starts `DurableTaskListener` + `DurableEvictionManager` on first durable action (`sdks/go/client.go:509-535`). OTel is opt-in middleware: `instrumentor, err := opentelemetry.NewInstrumentor()` then `worker.Use(instrumentor.Middleware())` (`sdks/go/opentelemetry/instrumentor.go:1-20`).

## Engine versions and deprecation (`sdks/go/`)
```go
// sdks/go/engine_version.go:7-16
var MinEngineVersion = struct{ SlotConfig; DurableEviction; Observability; RetryAfter string }{
	SlotConfig: "v0.78.23", DurableEviction: "v0.80.0", Observability: "v0.82.0", RetryAfter: "v0.111.0",
}
func (c *Client) GetEngineVersion(ctx context.Context) (string, error)
func SupportsDurableEviction(engineVersion string) (bool, error)
func SupportsRetryAfter(engineVersion string) bool
```

```go
// sdks/go/deprecated_worker.go:785-798
const minSlotConfigVersion = "v0.78.23"
func (c *Client) isLegacyEngine() (bool, error)  // GetVersion → Unimplemented or older ⇒ legacy dual workers
```

```go
// sdks/go/deprecation.go:978-999
type DeprecationOpts struct { WarnWindow time.Duration; ErrorWindow time.Duration }
func EmitDeprecationNotice(feature, message string, start time.Time, logger *zerolog.Logger, opts *DeprecationOpts) error
// Timeline: 0→WarnWindow warn-once; →ErrorWindow error-log; after: 20% DeprecationError. Defaults: WarnWindow=90d (sdks/go/deprecation.go:939-960).
```

## Embedded engine (`sdks/go/embedded.go`, all languages)
```go
// sdks/go/embedded.go:20-50
const EmbeddedDatabaseURLEnv = "HATCHET_CLIENT_EMBEDDED_DATABASE_URL"
type EmbeddedConfig struct { GRPCPort *int; APIPort *int; StartAPI *bool; RunMigrations *bool; RabbitMQURL *string; LogLevel *string; DatabaseURL string }
type EmbeddedOption func(*EmbeddedConfig)
type EmbeddedBackend func(ctx context.Context, cfg EmbeddedConfig) (shutdown func(context.Context) error, err error)
```
Python mirrors this with `EmbeddedHatchetConfig` + `resolve_embedded_connection` (`sdks/python/hatchet_sdk/hatchet.py:16-19`, `sdks/python/hatchet_sdk/embedded.py`); TypeScript has `sdks/typescript/src/v1/embedded.ts` (527 lines).

## Python SDK (`sdks/python/hatchet_sdk/`)
`Client` aggregates dispatcher/event/listener/admin plus one attribute per feature client:

```python
# sdks/python/hatchet_sdk/client.py:23-62
class Client:
    def __init__(self, config: ClientConfig, event_client=None, admin_client=None,
                 dispatcher_client=None, workflow_listener=None, debug: bool = False):
        self.dispatcher = dispatcher_client or DispatcherClient(config)
        self.event = event_client or EventClient(config)
        self.listener = RunEventListenerClient(config)
        self.cel = CELClient(self.config)
        self.cron = CronClient(self.config)
        self.filters = FiltersClient(self.config)
        self.logs = LogsClient(self.config)
        self.metrics = MetricsClient(self.config)
        self.rate_limits = RateLimitsClient(self.config)
        self.runs = RunsClient(...)
        self.scheduled = ScheduledClient(self.config)
        self.tenant = TenantClient(self.config)
        self.webhooks = WebhooksClient(self.config)
        self.workers = WorkersClient(self.config)
        self.workflows = WorkflowsClient(self.config)
```

| Python config surface | Key fields | Source |
|---|---|---|
| `ClientTLSConfig` | `strategy="tls"`, `cert_file`, `key_file`, `root_ca_file`, `server_name=""` (`HATCHET_CLIENT_TLS_*`) | `sdks/python/hatchet_sdk/config.py:24-33` |
| `HealthcheckConfig` | `port=8001`, `enabled=False`, `event_loop_block_threshold_seconds=5s`, `bind_address="0.0.0.0"` | `sdks/python/hatchet_sdk/config.py:36-50` |
| gRPC fork guard | `HATCHET_CLIENT_GRPC_ENABLE_FORK_SUPPORT` → `GRPC_ENABLE_FORK_SUPPORT`/`GRPC_POLL_STRATEGY` | `sdks/python/hatchet_sdk/__init__.py:5-13` |

Cron creation validates expressions via `CreateCronTriggerConfig{expression, input, additional_metadata}` (`sdks/python/hatchet_sdk/features/cron.py:27-45`). Events flow through `EventClient` gRPC stubs (`PushEventRequest`, `BulkPushEventRequest`, `PutLogRequest`, `PutStreamEventRequest`) plus REST `EventApi`/`WorkflowRunsApi` (`sdks/python/hatchet_sdk/clients/events.py:12-45`). Declaration entry is `hatchet_sdk/hatchet.py` (1177 lines: `Hatchet` facade, `workflow`/`task`/`durable_task` factories); runtime is `runnables/task.py`, `runnables/workflow.py`, `worker/worker.py`, `worker/runner/runner.py`, `worker/action_listener_process.py`.

## TypeScript SDK (`sdks/typescript/src/`)
Entry re-exports REST, admin, run-ref, `v1`, and legacy (`sdks/typescript/src/index.ts:1-14`); `v1/index.ts` re-exports client, features, worker, declaration, conditions, duration, types, task, context, slot-types, eviction policy/defaults (`sdks/typescript/src/v1/index.ts:1-23`).

```ts
// sdks/typescript/src/v1/declaration.ts — Priority + RunOpts (verbatim names)
export enum Priority { LOW = 1, MEDIUM = 2, HIGH = 3 }
export type RunOpts = { additionalMetadata?: AdditionalMetadata; /* priority etc. */ }
```

```ts
// sdks/typescript/src/v1/task.ts — Concurrency (verbatim fields)
export type Concurrency = {
  expression: string; maxRuns?: number | string;
  limitStrategy?: ConcurrencyLimitStrategy; name?: string; isTenantScoped?: boolean;
};
```

```ts
// sdks/typescript/src/v1/client/worker/worker.ts — CreateWorkerOpts
export interface CreateWorkerOpts extends WorkerSlotOptions { labels?: WorkerLabels; handleKill?: boolean; }
export class Worker { config: CreateWorkerOpts; name: string; _internal: InternalWorker; }
```

Context (`sdks/typescript/src/v1/client/worker/context.ts:1-12`) ships `Context` (logging, `task_output`, cancellation) and `DurableContext` (durable waits); transport spans `fetch-transport`, `node-transport`, `ts-proto-client`, `grpc-target` (`sdks/typescript/src/clients/transport/`); error sentinels include `HatchetError`, `NonDeterminismError`, `EvictionNotSupportedError`, `IdempotencyCollisionError` (`sdks/typescript/src/util/errors/`, `sdks/typescript/src/v1/index.ts:12-16`); agents adapters live in `sdks/typescript/src/v1/agent/{claude,openai}.ts`.

## Ruby SDK (`sdks/ruby/src/lib/hatchet/`)
Module `Hatchet` (`sdks/ruby/src/lib/hatchet-sdk.rb:1-45`) requires clients, all feature files, exceptions, config, domain types, context, task, workflow, worker.

```ruby
# sdks/ruby/src/lib/hatchet/workflow.rb — Workflow.new keyword args (verbatim)
Workflow.new(name:, on_events: [], on_crons: [], concurrency: nil,
  default_priority: nil, task_defaults: nil, default_filters: [],
  sticky: nil, idempotency: nil, client: nil)
```

```ruby
# sdks/ruby/src/lib/hatchet/task.rb — Task readers (verbatim subset)
attr_reader :name, :parents, :execution_timeout, :schedule_timeout, :retries,
  :backoff_max_seconds, :backoff_factor, :rate_limits, :concurrency,
  :desired_worker_labels, :wait_for, :skip_if, :durable, :eviction_policy, :batch, :fn
```

```ruby
# sdks/ruby/src/lib/hatchet/worker_obj.rb — Worker.new (verbatim)
Worker.new(name:, client:, workflows: [], slots: 10, durable_slots: nil, labels: {})
# start: setup_signal_handlers → register_workflows → health_check → action listener → thread pool
```

`Context` exposes `workflow_run_id`, `step_run_id`, `additional_metadata`, `retry_count`/`attempt_number`, `deps`, `priority`, `filter_payload`, `worker_id` (`sdks/ruby/src/lib/hatchet/context.rb:15-45`); config mirrors other SDKs with `TLSConfig{strategy, cert_file, key_file, root_ca_file, server_name}` and `HealthcheckConfig{port=8001, enabled=false}` sourced from `HATCHET_CLIENT_*` env (`sdks/ruby/src/lib/hatchet/config.rb:17-60`); features live in `sdks/ruby/src/lib/hatchet/features/{cel,cron,events,filters,logs,metrics,rate_limits,runs,scheduled,tenant,workers,workflows}.rb` with RBS signatures under `sdks/ruby/src/sig/`.

## Doc generators (all SDKs)
| SDK | Generator | Owns | Key behavior |
|---|---|---|---|
| Go | `sdks/go/docs/generator/main.go` + `agentdocs.go` | `frontend/docs/content/docs/reference/go/*.mdx`, `feature-clients/meta.json`; merges `go/meta.json`; splices agent-docs block into `hatchet.go` | `run from sdks/go via go run ./docs/generator`; `IsValidCronExpression`-style validation; prettier pass fatal when missing (`sdks/go/docs/generator/main.go:1328-1340`, `1470-1486`) |
| Python | `sdks/python/docs/generator/generate.py`, `doc_types.py`, `markdown_export.py` | `frontend/docs/content/docs/reference/python`; preserves hand-authored pages after separator in `python/meta.json` | deterministic, needs python3.13 + poetry (`sdks/python/docs/generate.sh:1-10`) |
| TypeScript | `sdks/typescript/docs/generate.ts`, `doc_types.ts`, `paths.ts` | `frontend/docs/content/docs/reference/typescript` | typedoc-based |
| Ruby | `sdks/ruby/docs/generate.rb` (778 lines) | Ruby reference pages | same `reference-map.json` mapping |

The shared mapping pairs feature-client concepts with per-language slugs and guide links and injects a "Documentation for agents" block (Go: `agentDocsHeading`/`agentDocsDirective` in `sdks/go/docs/generator/agentdocs.go:1161-1165`; Python: `hatchet-agent-docs` markers in `README.md`).

## Truncation note
The chunk renders 1926 files across `sdks/go|python|typescript|ruby` but truncates long bodies with `... (truncated, N more characters)` (174 sections). Do not infer beyond the visible excerpts for: `sdks/go/client.go`, `sdks/go/workflow.go`, `sdks/go/internal/declaration.go`, `sdks/go/internal/task/task.go`, `sdks/go/docs/generator/main.go`, `sdks/python/hatchet_sdk/hatchet.py`, `sdks/python/hatchet_sdk/runnables/workflow.py`, `sdks/python/hatchet_sdk/runnables/task.py`, `sdks/python/hatchet_sdk/worker/worker.py`, `sdks/python/hatchet_sdk/worker/runner/runner.py`, `sdks/python/hatchet_sdk/context/context.py`, `sdks/python/hatchet_sdk/opentelemetry/instrumentor.py`, `sdks/typescript/src/protoc/**` + `clients/rest/generated/**`, `sdks/ruby/docs/generate.rb`, and all generated protobuf/REST-model files. Generated REST models (`hatchet-sdk-rest/models/*`, `clients/rest/**`) and `protoc` outputs are protocol mirrors, not hand-written logic.

**Covers:** `sdks/go/` (client, worker, workflow, batch, features, internal, opentelemetry, docs/generator, e2e, examples); `sdks/python/hatchet_sdk/` (client, config, runnables, worker, clients, features, docs/generator); `sdks/typescript/src/` (v1 client/declaration/task/worker/context/features, core, legacy, clients, protoc, docs); `sdks/ruby/src/lib/hatchet/` + `sig/` + `spec/` (config, workflow, task, worker, context, features, docs)
