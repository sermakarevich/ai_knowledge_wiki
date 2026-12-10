[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# pkg
**In one sentence:** `pkg/` is the core Go monorepo holding the event-ingest HTTP API, execution engine, queue/state stores, connect gateway, and all shared domain types.
## Key points
- Ingests events over HTTP via `POST /e/{key}` and `POST /invoke/{slug}` plus `GET /health`, built in `NewAPI(Options)` with chi + CORS + server-kind headers (`pkg/api/api.go:37-90`).
- Parses single-object and batched event bodies through `ParseStream(ctx, r, stream, maxSize, contentType)` emitting `StreamItem{N, Item}` and enforcing `AbsoluteMaxEventSize` / `MaxEvents` (`pkg/api/api.go:211-218`, `pkg/eventstream/eventstream.go:37-50`).
- Defines the durable-execution domain: `Executor` interface (`Schedule`, `Execute`) over drivers and state stores, `Opcode` taxonomy (`OpcodeStep`, `OpcodeSleep`, `OpcodeWaitForEvent`, `OpcodeInvokeFunction`, …) with `OpcodeIsSync/Async/Lazy/Priority` classifiers (`pkg/execution/execution.go:53-90`, `pkg/enums/opcode.go:7-75`).
- Queues and constrains work via `pkg/execution/queue` interfaces (`QueueItem`, `Backlog`, `ShadowPartition`, lease/requeue options) and the Redis-backed `pkg/execution/state/redis_state` Lua scripts, plus `pkg/constraintapi` acquire/check/extend/release (`pkg/execution/queue/interface.go:15-80`, `pkg/constraintapi/acquire.go:1-40`).
- Serves management/observability APIs in `pkg/api/apiv1` (`/events`, `/runs/{runID}`, `/cancellations`, `/traces/userland`, `/checkpoint`, `/http/runs`) and `pkg/api/v2`, with JWT run claims, Redis/cache middleware, and realtime JWTs (`pkg/api/apiv1/apiv1.go:638-753`, `pkg/api/apiv1/apiv1auth/apiv1auth.go:839-898`).
- Holds runtime topology: connect gateway over WebSockets/gRPC (`DefaultAppsPerConnection = 10`, `MaxAppsPerConnection = 100`), `Service{Name, Pre, Run, Stop}` lifecycle, CQRS `Manager` over SQL (Postgres/SQLite + sqlc), and `Config{Log, EventAPI, CoreAPI, Execution, EventStream, Queue, State, ServerKind}` (`pkg/connect/gateway.go:45-52`, `pkg/service/service.go:35-50`, `pkg/cqrs/cqrs.go:29-60`, `pkg/config/config.go:51-80`).
- Standardizes cross-cutting constants: SDK/server-kind headers (`X-Inngest-SDK`, `X-Inngest-Server-Kind`, `x-inngest-event-id-seed`), size/time limits (`DefaultMaxEventSize = 512KB`, `AbsoluteMaxEventSize = 3MB`, `MaxFunctionTimeout = 2h`), and retry backoff (`BackoffTable`, `TableBackoff`, `ExponentialJitterBackoff`) (`pkg/headers/headers.go:12-55`, `pkg/consts/consts.go:8-40`, `pkg/backoff/backoff.go:11-50`).
---
## Event ingest API (`pkg/api`, `pkg/eventstream`, `pkg/event`)
Event intake is a chi router constructed with explicit options (`pkg/api/api.go:44-90`):

```go
type Options struct {
	Config config.Config
	EventHandler EventHandler
	Logger logger.Logger
	LocalEventKeys []string
	RequireKeys bool
}
func NewAPI(o Options) (chi.Router, error)
api.Get("/health", api.HealthCheck)
api.Post("/e/{key}", api.ReceiveEvent)
api.Post("/invoke/{slug}", api.Invoke)
```

`API.Start(ctx)` binds `a.config.EventAPI.Addr:Port` and shuts down on `ctx.Done()`; `RequireKeys` with empty `localEventKeys` returns `503 "Event keys are required"` (`pkg/api/api.go:117-168`). `ReceiveEvent` validates the `{key}` route param (`401` when missing/unknown), extracts OTel propagation, then runs three errgroup goroutines: `eventstream.ParseStream`, ID collection, and per-event `NormalizeInbound` + `a.handler(ctx, &evt, seed)` (`pkg/api/api.go:170-291`).

Stream parsing signature (`pkg/eventstream/eventstream.go:37-50`):

```go
type StreamItem struct { N int; Item json.RawMessage }
func ParseStream(ctx context.Context, r io.Reader, stream chan StreamItem, maxSize int, contentType string) error
```

It supports `application/json`, `multipart/form-data`, and `application/x-www-form-urlencoded`, closes `stream` on return, rejects oversize items with `ErrEventTooLarge` and over-count batches with `ErrEventCount{Max: consts.MaxEvents}` (`pkg/eventstream/eventstream.go:50-140`).

Domain event shape (`pkg/event/event.go:60-95`):

```go
type Event struct {
	ID string `json:"id,omitempty"`
	Name string `json:"name"`
	Data map[string]any `json:"data"`
	Timestamp int64 `json:"ts,omitempty"`
	Version string `json:"v,omitempty"`
	Meta EventMeta `json:"meta,omitempty,omitzero"`
	User map[string]any `json:"user,omitempty"`
}
type TrackedEvent interface {
	GetAccountID() uuid.UUID; GetWorkspaceID() uuid.UUID
	GetInternalID() ulid.ULID; GetEvent() Event; GetReceivedAt() time.Time
}
```

`InvokeFnName = consts.FnInvokeName` marks API-invoked functions; `Invoke(w, r)` unescapes `{slug}`, decodes `rawEvt`, builds `event.NewInvocationEvent(NewInvocationEventOpts{Event: rawEvt, FnID: slug})`, calls `ResolveSessions()` before `Validate()` (`pkg/api/api.go:319-363`, `pkg/event/event.go:25-35`).

## Management APIs (`pkg/api/apiv1`, `pkg/api/v2`, `pkg/coreapi`, `pkg/debugapi`)
`apiv1.Opts` wires every dependency by exact name (`pkg/api/apiv1/apiv1.go:543-625`):

```go
type Opts struct {
	AuthMiddleware func(http.Handler) http.Handler
	CachingMiddleware CachingMiddleware[[]byte]
	RateLimited func(r *http.Request, w http.ResponseWriter, route string) bool
	AuthFinder apiv1auth.AuthFinder
	Executor execution.Executor; QueueProducer queue.Producer
	FunctionReader cqrs.FunctionReader; CancellationReadWriter cqrs.CancellationReadWriter
	Broadcaster realtime.Broadcaster; TraceReader cqrs.TraceReader
	AppCreator cqrs.AppCreator; FunctionCreator cqrs.FunctionCreator
	EventPublisher event.Publisher; State state.RunService
	RealtimeJWTSecret []byte; CheckpointOpts CheckpointAPIOpts; MetadataOpts MetadataOpts
}
```

`AddRoutes(r, o)` defaults nil `RateLimited`/`AuthFinder`, mounts realtime (only when `RealtimeJWTSecret` set), checkpoint output `GET {prefix}/{runID}/output` for both prefixes, then the authenticated group (`pkg/api/apiv1/apiv1.go:638-753`):

| Method + path | Handler |
|---|---|
| `POST /signals` | `receiveSignal` |
| `GET /events`, `GET /events/{eventID}`, `GET /events/{eventID}/runs` | `getEvents`, `getEvent`, `getEventRuns` |
| `GET /runs/{runID}`, `DELETE /runs/{runID}`, `GET /runs/{runID}/jobs`, `POST /runs/{runID}/metadata` | `GetFunctionRun`, `cancelFunctionRun`, `GetFunctionRunJobs`, `addRunMetadata` |
| `GET /apps/{appName}/functions` | `GetAppFunctions` |
| `POST/GET /cancellations`, `DELETE /cancellations/{id}` | `createCancellation`, `getCancellations`, `deleteCancellation` |
| `GET /prom/{env}` | `promScrape` |
| `POST /traces/userland` | `traces` |

Checkpoint prefixes are verbatim (`pkg/api/apiv1/checkpoint.go:1518-1528`):

```go
var CheckpointRoutePrefixes = []string{"/http/runs", "/checkpoint"}
var CheckpointOutputWaitMax = time.Minute * 5
var CheckpointPollInterval = time.Second * 2
```

`CheckpointAPIOpts` exact fields are `CheckpointMetrics`, `RunOutputReader`, `RunJWTSecret`, `BackoffFunc`, `EnforceStepSizeLimits`, `AllowAsyncDispatchValidation`, `RouteAsyncCheckpoint` (`pkg/api/apiv1/checkpoint.go:1560-1579`). Run-output auth uses HS256 JWTs with `RunClaimsIssuer = "api.inngest.com"`, `RunClaimsExpiry = time.Hour`, `RunClaimsSubject = "run-claim"`, `RunClaims{Env uuid.UUID; RunID ulid.ULID}` via `CreateRunJWT`/`VerifyRunJWT` (`pkg/api/apiv1/apiv1auth/apiv1auth.go:808-898`). Cache middleware keys `sha256(URL + Authorization)` for `GET` only, serves hits as `application/json`, and only caches `200` with `Cache-Control: private, max-age=N` (`pkg/api/apiv1/cache.go:943-1060`).

## Execution engine (`pkg/execution`, `pkg/inngest`, `pkg/enums`)
`Executor` is documented as atomic: on context close it must finish storing output before quitting or workflows terminate early (`pkg/execution/execution.go:53-90`):

```go
type Executor interface {
	Schedule(ctx context.Context, r ScheduleRequest) (*ulid.ULID, *sv2.Metadata, error)
	Execute(ctx context.Context, ...) error
}
```

`Schedule` does not rate-limit/debounce/batch — filtering must happen before scheduling (`pkg/execution/execution.go:70-78`). Opcode taxonomy (`pkg/enums/opcode.go:7-45`):

```go
const (
	OpcodeNone Opcode = iota; OpcodeStep; OpcodeStepRun; OpcodeStepError
	OpcodeStepPlanned; OpcodeSleep; OpcodeWaitForEvent; OpcodeInvokeFunction
	OpcodeAIGateway; OpcodeGateway; OpcodeWaitForSignal
	OpcodeRunComplete; OpcodeStepFailed; OpcodeSyncRunComplete
	OpcodeDiscoveryRequest; OpcodeDeferAdd; OpcodeDeferAbort
)
```

Sync subset is exactly `{Step, StepRun, StepPlanned, RunComplete, SyncRunComplete, StepFailed, DeferAdd, DeferAbort}`; `OpcodeIsLazy` is true only for `DeferAdd/DeferAbort`; `OpcodeIsPriority` is true only for `WaitForEvent` and `DeferAdd/DeferAbort` (`pkg/enums/opcode.go:48-90`). Function model (`pkg/inngest/function.go:60-130`): `Function{Name, Slug, ID, ConfigVersion, Priority, Timeouts, ConcurrencyLimits, …}` as a trigger→steps DAG; `DeployedFunction{ID, Slug, Function, AccountID, EnvironmentID, AppID, AppName, PausedAt, ArchivedAt, DrainedAt}`. Subpackages cover `batch` (Lua `append/start/retrieve`), `debounce`, `cron`, `pauses`, `ratelimit`, `realtime` (SSE/WebSocket/broadcaster), `runner`, `singleton`, and `state` opcode/pause/driver-response handling (`pkg/execution/batch/lua.go:1-70`, `pkg/execution/cron/cron.go:1-112`, `pkg/execution/realtime/realtime.go:1-128`).

## Queue, state, and constraints (`pkg/execution/queue`, `pkg/execution/state`, `pkg/constraintapi`)
Queue extension points use functional options (`pkg/execution/queue/interface.go:15-60`):

```go
func DequeueCapacityLeased() DequeueOptionFn
func RequeueCapacityLeased() RequeueOptionFn
func LeaseBacklog(b QueueBacklog) LeaseOptionFn
func LeaseShadowPartition(sp QueueShadowPartition) LeaseOptionFn
func LeaseConstraints(c PartitionConstraintConfig) LeaseOptionFn
```

`CapacityReleaseNotifier{ CapacityReleased(ctx, item) }` exists because items leave the queue before capacity releases, so waking at dequeue time would re-park partitions (`pkg/execution/queue/interface.go:44-52`). State has `State`, `RunService`, `PauseStore`, Redis `redis_state` with Lua under `lua/queue/` (`enqueue`, `dequeue`, `lease`, `requeue`, `partitionLease`, `backlogRefill`, …) and key generators (`pkg/execution/state/state.go:1-100`, `pkg/execution/state/redis_state/key_generator.go:1-60`). `pkg/constraintapi` enforces concurrency/throttle/rate-limit via Lua (`acquire.lua`, `check.lua`, `extend.lua`, `release.lua`, `helper/gcra.lua`) with Go entry points `acquire.go`, `check.go`, `extend.go`, `release.go`, `semaphore.go`, `scavenge.go` (`pkg/constraintapi/acquire.go:1-40`, `pkg/constraintapi/lua.go:1-60`).

## Connect gateway (`pkg/connect`)
Gateway constants (`pkg/connect/gateway.go:45-52`):

```go
const (
	DefaultAppsPerConnection = 10
	MaxAppsPerConnection = 100
	wsWriteTimeout = 5 * time.Second
)
```

`connectionHandler` splits `controlCh` (heartbeats/pause/ready) from `dataCh` (replies/acks/lease extensions) so control is never queued behind data; `draining` is set on `WORKER_PAUSE` and heartbeats must not reset to `READY` thereafter (`pkg/connect/gateway.go:90-140`). Message kinds have one file each (`gateway_msg_heartbeat.go`, `gateway_msg_pause.go`, `gateway_msg_ready.go`, `gateway_msg_reply.go`, `gateway_msg_request_ack.go`, `gateway_msg_extend_lease.go`, …), with `state/` (Redis + Lua `lease`, `heartbeat_worker_capacity`, `extend_lease`, `delete_conn`) and `routing/router.go` forwarding requests to workers (`pkg/connect/state/state.go:1-60`, `pkg/connect/routing/router.go:1-60`).

## Config, limits, headers, services (`pkg/config`, `pkg/consts`, `pkg/headers`, `pkg/backoff`, `pkg/service`, `pkg/cqrs`, `pkg/db`)
`Config` shape (`pkg/config/config.go:51-95`):

| Field | Type | Purpose |
|---|---|---|
| `Log` | `Log{Level, Format}` | logger; levels `trace/debug/info/warn/error` |
| `EventAPI` | `EventAPI{Addr, Port, MaxSize}` | ingest bind; default port `8288` |
| `CoreAPI` | `CoreAPI{Addr, Port}` | core API bind |
| `Execution` | `Execution{Drivers map[string]DriverConfig, LogOutput bool}` | executor drivers |
| `EventStream` | `EventStream{Service MessagingService}` | event-to-engine link |
| `Queue` | `Queue{Service QueueService}` | step queue backend |
| `State` | `State{Service StateService}` | state store backend |
| `ServerKind` | `string` | `dev` default via `GetServerKind()` |

Loaders are `Load(ctx, locs...)`, `Default(ctx)`, `Dev(ctx)` (dev embeds CUE with `signingKey: "dev-signing-key"`) (`pkg/config/config.go:35-50`).

Key limits (`pkg/consts/consts.go:8-80`):

| Constant | Value |
|---|---|
| `DefaultRetryCount` / `MaxRetries` | `4` / `20` |
| `DefaultMaxEventSize` / `AbsoluteMaxEventSize` | `512KB` / `3MB` |
| `MaxStepInputSize` / `MaxStepOutputSize` | `4MB` each |
| `DefaultMaxStateSizeLimit` | `32MB` |
| `MaxFunctionTimeout` | `2h` |
| `MaxRetryDuration` / `MinRetryDuration` | `24h` / `1s` |
| `MaxDebouncePeriod` / `MinDebouncePeriod` | `7d` / `1s` |
| `MaxUserlandTraceBodySize` | `8MB` |
| `MaxConcurrentRejectedTraceRecorders` | `1000` |

Headers (`pkg/headers/headers.go:12-55`): `X-Inngest-SDK`, `X-Inngest-Server-Kind` / `X-Inngest-Expected-Server-Kind`, `X-Inngest-Signature`, `x-request-id`, `x-inngest-generation-id`, `x-inngest-job-id`, `x-inngest-req-version`, `X-Inngest-Step-ID`, `x-inngest-event-id-seed` (`millis,entropy`), `X-Inngest-Force-Step-Plan`; `ServerKindCloud="cloud"`, `ServerKindDev="dev"`; `StaticHeadersMiddleware(serverKind)` panics when empty. Backoff (`pkg/backoff/backoff.go:11-50`): `BackoffTable = [15s, 30s, 1m, 2m, 5m, 10m, 20m, 40m, 1h, 2h]`, `TableBackoff(attempt)` with 0–30s jitter, `ExponentialJitterBackoff` capped at 12h, `GetLinearBackoffFunc(interval)`. `Service` contract (`pkg/service/service.go:35-50`): `Name()`, `Pre(ctx)`, `Run(ctx)`, `Stop(ctx)` plus `StartTimeouter`/`StopTimeouter` (default 30s). CQRS `Manager` composes `AppManager`, `FunctionRunManager`, `EventManager`, `HistoryReader/Writer`, `TraceReadWriter`, `ConnectionHistoryReadWriter`, `WithTx` (`pkg/cqrs/cqrs.go:29-60`); SQL backends live in `pkg/db/{postgres,sqlite}` with `sqlc` queries, migrations, and `models.go`.

## Truncation note
The chunk holds 1136 files; 188 excerpts were truncated in the chunk and are only partially grounded here, including `pkg/api/apiv1/checkpoint.go`, `pkg/api/apiv1/metadata.go`, `pkg/api/apiv1/traces.go`, `pkg/api/v2/endpoints_runs.go`, `pkg/api/v2/http_test.go`, `pkg/connect/gateway.go`, `pkg/connect/service.go`, `pkg/connect/state/redis.go`, `pkg/constraintapi/acquire.go`, `pkg/execution/execution.go`, `pkg/execution/executor/service.go`, `pkg/execution/queue/convert.go`, `pkg/execution/state/redis_state/queue.go`, `pkg/execution/state/redis_state/redis_state.go`, `pkg/inngest/function.go`, `pkg/run/trace.go`, `pkg/telemetry/metrics/counter.go`, and `pkg/tracing/util.go` (full list: 188 files ending with `pkg/tracing/util_test.go`). Claims above use only the visible portions; truncated tails were not guessed.

**Covers:** `pkg/` core Go packages — execution engine, queueing, state
