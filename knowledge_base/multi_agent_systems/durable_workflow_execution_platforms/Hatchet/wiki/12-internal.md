[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# internal
**In one sentence:** `internal/` holds Hatchet's engine internals — CEL expression evaluation, durable/volatile message queues and pub/sub backends, per-tenant buffers, scheduling/operation primitives, alerting/integrations, and the admin/dispatcher/ingestor gRPC services and background controllers.
## Key points
- `internal/cache` provides a generic mutex-guarded TTL cache (`TTLCache[K comparable, V any]`) whose `NewTTL` starts a 5-second reaper goroutine and whose `Set`/`Get`/`Remove`/`Pop` enforce per-item expiry (`internal/cache/cache.go:29`, `internal/cache/cache.go:37`, `internal/cache/cache.go:68`, `internal/cache/cache.go:79`).
- `internal/cel` evaluates tenant-supplied CEL with hard guardrails: `MaxEvalCost = 1_000_000`, `MaxEvalDuration = 5 * time.Second`, `evalInterruptCheckFrequency = 100`, applied via shared `programOptions` to every program (`internal/cel/cel.go:36`, `internal/cel/cel.go:40`, `internal/cel/cel.go:45`, `internal/cel/cel.go:50`).
- `internal/cel` exposes five typed environments (`workflowStrEnv`, `stepRunEnv`, `idempotencyKeyEnv`, `eventEnv`, `incomingWebhookEnv`) plus a `checksum()` string extension and `BoolExprEvaluator` with a 50000-entry LRU of compiled `cel.Program`s (`internal/cel/cel.go:91`, `internal/cel/cel.go:73`, `internal/cel/boolexpr.go:26`, `internal/cel/boolexpr.go:34`).
- `internal/msgqueue` defines the durable `Message` contract (`MaxMessageSize = 16 * 1024 * 1024`), `Queue`/`MessageQueue`/`PubSub` interfaces, `TopicKind` routing, `PubTenantMessage` fan-out, and per-`(tenantId, msgId)` pub/sub buffers with idle eviction (`internal/msgqueue/msg.go:20`, `internal/msgqueue/msgqueue.go:30`, `internal/msgqueue/pubsub.go:18`, `internal/msgqueue/pubsub.go:142`, `internal/msgqueue/mq_buffer_core.go:21`).
- `internal/msgqueue` ships three backends with different delivery semantics: NATS core (best-effort at-most-once, stale-skip, chunked oversize publish), Postgres (LISTEN/NOTIFY under 8KB with `MessageQueueItem` fallback rows and 1s poll), and RabbitMQ channel-pooled durable queues (`internal/msgqueue/nats/pubsub.go:14`, `internal/msgqueue/postgres/pubsub.go:22`, `internal/msgqueue/rabbitmq/channel_pool.go:62`).
- `internal/services/*` implements the runtime: `admin`, `dispatcher`/`dispatcher_v1` (worker streams, task assignment), `ingestor`, `grpc`/`grpcoperator` middleware, plus `controllers/task`, `controllers/olap`, `controllers/retention`, and `controllers/metrics` background loops (`internal/services/dispatcher/dispatcher.go:42`, `internal/services/controllers/task/controller.go:1`, `internal/services/controllers/olap/controller.go:1`, `internal/services/grpc/middleware/auth.go:1`).
- Support libraries standardize cross-cutting work: `datautils` (JSON/map decode+validate, Go-template rendering, map merge), `digest` (SHA-512 of JSON values), `listutils`/`queueutils`/`operation` (slices, backoff, batches, operation pools, adaptive intervals), `syncx.Map`, `statusutils`, and `testutils` fixtures (`internal/datautils/map.go:13`, `internal/digest/compute.go:10`, `internal/queueutils/backoff.go:12`, `internal/operation/interval.go:24`, `internal/syncx/map.go:7`).
---
## cache (`internal/cache/cache.go`)
Generic TTL map with background expiry, used to dedupe queue-row upserts (postgres MQ/pubsub):

```go
type TTLCache[K comparable, V any] struct {
	items map[K]item[V]
	mu    sync.Mutex
	stop  chan interface{}
}

func NewTTL[K comparable, V any]() *TTLCache[K, V] {
	// ...
	ticker := time.NewTicker(5 * time.Second)
	// ...
}
func (c *TTLCache[K, V]) Set(key K, value V, ttl time.Duration) {
	c.items[key] = item[V]{value: value, expiry: time.Now().Add(ttl)}
}
func (c *TTLCache[K, V]) Get(key K) (V, bool) {
	// returns false and deletes on expiry (internal/cache/cache.go:79)
}
```

The excerpts above are verbatim from `internal/cache/cache.go:22`, `internal/cache/cache.go:29`, `internal/cache/cache.go:68`, `internal/cache/cache.go:79`. Postgres MQ caches `queue.Name() -> true` for 15s after `BindQueue` (`internal/msgqueue/postgres/msgqueue.go:32`).

## cel (`internal/cel/`)
### Guardrails
```go
MaxEvalCost uint64 = 1_000_000
MaxEvalDuration = 5 * time.Second
evalInterruptCheckFrequency uint = 100

var programOptions = []cel.ProgramOption{
	cel.CostLimit(MaxEvalCost),
	cel.InterruptCheckFrequency(evalInterruptCheckFrequency),
}
```
Verbatim from `internal/cel/cel.go:36`, `internal/cel/cel.go:40`, `internal/cel/cel.go:45`, `internal/cel/cel.go:50`. `evalProgram` wraps every eval in `context.WithTimeout(..., MaxEvalDuration)` (`internal/cel/cel.go:55`).

### Environments and functions
`NewCELParser` builds five envs, all with `checksum()` + `ext.Strings()` (`internal/cel/cel.go:91`):

| Env | Declared vars |
|---|---|
| `workflowStrEnv` | `input`, `additional_metadata`, `workflow_run_id` |
| `stepRunEnv` | `input`, `additional_metadata`, `parents`, `workflow_run_id` |
| `idempotencyKeyEnv` | `input`, `additional_metadata` only — `workflow_run_id` deliberately absent so misuse fails at compile time |
| `eventEnv` | `input`, `additional_metadata`, `payload`, `event_id`, `event_key` |
| `incomingWebhookEnv` | `input`, `headers` |

`checksum(string) -> string` is SHA-256 hex (`internal/cel/cel.go:73`). Input builders are `WithInput`, `WithHeaders`, `WithParents`, `WithAdditionalMetadata`, `WithWorkflowRunID`, `WithPayload`, `WithEventID`, `WithEventKey` with `NewInput(opts ...InputOpts)` (`internal/cel/cel.go:164`).

Entry points: `ParseWorkflowString` / `ParseAndEvalWorkflowString` (must return string), `ParseIdempotencyKey` / `ParseAndEvalIdempotencyKey`, `ParseStepRun` / `ParseAndEvalStepRun` (returns `StepRunOut{String, Int, Type}` accepting `string`/`int`/`double`), `EvaluateEventExpression -> bool`, `EvaluateIncomingWebhookExpression -> string` (`internal/cel/cel.go:222`, `internal/cel/cel.go:253`, `internal/cel/cel.go:283`, `internal/cel/cel.go:316`, `internal/cel/cel.go:453`).

`ValidateWorkflowStringAsInt` rejects static `string`/`bool` output types; dyn from `input` maps passes with an eval-time int backstop (`internal/cel/cel.go:236`).

### boolexpr
```go
cache, err := lru.New[uint64, celgo.Program](50000)
hasher := fnv.New64a()
hasher.Write([]byte(expr))
exprHash := hasher.Sum64()
if program, ok := e.cache.Get(exprHash); ok { return program, nil }
```
Verbatim pattern from `internal/cel/boolexpr.go:26`, `internal/cel/boolexpr.go:34`, `internal/cel/boolexpr.go:61`. Empty expr defaults to `"true"`; env declares `input`/`output` maps (`internal/cel/boolexpr.go:18`).

`Str(s)` wraps in quotes, `Int(i)` formats decimal (`internal/cel/common.go:3`).

## datautils (`internal/datautils/`)
- `job_data.go`: `TriggeredBy` (`event`/`cron`/`schedule`/`manual`/`parent`), `JobRunLookupData{Input, TriggeredBy, Steps}`, `StepRunData{Input, TriggeredBy, Parents, UserData, Overrides, StepRunErrors}` (`internal/datautils/job_data.go:3`, `internal/datautils/job_data.go:15`, `internal/datautils/job_data.go:21`).
- `map.go`: `ToJSONMap` / `JSONBytesToMap` via JSON round-trip; `DefaultDataDecoderValidator` (mapstructure decode + `validator.Validate`, opts `WithValidator`/`WithLogger`/`WithAlerter`/`WithTagName`, default tag `json`); `ExtractCorrelationId` reads `constants.CorrelationIdKey` from JSON metadata (`internal/datautils/map.go:13`, `internal/datautils/map.go:90`, `internal/datautils/map.go:124`).
- `merge/merge.go`: `MergeMaps(maps ...map[string]interface{})` merges bottom-up, later maps win, `nil` in later map deletes key, nested tables recurse (`internal/datautils/merge/merge.go:8`).
- `render.go`: `RenderTemplateFields(data, input)` renders string fields as Go `text/template`, recurses into nested maps, JSON-unmarshals rendered strings into maps, and a key named `"object"` replaces the whole input without recursive rendering of untrusted data (`internal/datautils/render.go:5`).

## digest (`internal/digest/compute.go`)
```go
func DigestValues(values map[string]interface{}) (digest.Digest, error) {
	valueBytes, err := json.Marshal(values)
	digester := digest.SHA512.Digester()
	if _, err := digester.Hash().Write(valueBytes); err != nil { return "", err }
	return digester.Digest(), nil
}
```
Verbatim from `internal/digest/compute.go:10`. Tests assert digest stability across map order (`internal/digest/compute_test.go:37`).

## integrations/alerting (`internal/integrations/alerting/`)
`TenantAlertManager{repo, enc, frontendURL, email}` (`internal/integrations/alerting/alerter.go:21`); constructors `New(repo, e, frontendURL, email)` (`internal/integrations/alerting/alerter.go:27`).
- `SendWorkflowRunAlertV1(tenantId, failedRuns)` no-ops on empty, loads alerting settings with 10s timeout, keeps first 5 runs via `getFailedItemsV1`, updates `LastAlertedAt`, fans out to `SlackWebhooks` + `EmailGroups` aggregating with `multierror` (`internal/integrations/alerting/alerter.go:31`, `internal/integrations/alerting/alerter.go:82`).
- `SendExpiringTokenAlert` / `SendTenantResourceLimitAlert` build `ExpiringTokenItem{Link, TokenName, ExpiresAtRelativeDate, ExpiresAtAbsoluteDate}` and `ResourceLimitAlert{Link, Resource, AlertType, CurrentValue, LimitValue, Percentage, LastRefillAgo, LimitWindow}` with `24h0m0s -> daily` mapping and percentage `value/limit*100` (`internal/integrations/alerting/alerter.go:107`, `internal/integrations/alerting/alerter.go:152`).
- `email.go`: subjects `"%d Hatchet workflows failed"` / `"Hatchet token expiring %s"` / limit alarm vs exhausted variants, 30s timeouts, links to `/settings/alerting` (`internal/integrations/alerting/email.go:9`, `internal/integrations/alerting/email.go:34`, `internal/integrations/alerting/email.go:57`).
- `slack.go`: decrypts `incoming_webhook_url` via `enc.Decrypt`, posts `slack.WebhookMessage{Text, Blocks}` with max-5 run sections and View/Manage-Tokens/View-Limits buttons (`internal/integrations/alerting/slack.go:14`, `internal/integrations/alerting/slack.go:36`).

## ingestors/sns (`internal/integrations/ingestors/sns/sns.go`)
SNS HTTP verification: `Payload` with `Message/MessageId/Signature/SignatureVersion/SigningCertURL/...`, `hostPattern = ^sns\.[a-zA-Z0-9\-]{3,}\.amazonaws\.com(\.cn)?$`, `BuildSignature()` over `Message,MessageId,Subject,SubscribeURL,Timestamp,Token,TopicArn,Type`, `SignatureAlgorithm()` (v2 → SHA256+RSA else SHA1+RSA), `VerifyPayload()` (HTTPS + host check, fetch+PEM+X.509 `CheckSignature`), `Subscribe()`/`Unsubscribe()` gated by `validateSNSURL` SSRF guard requiring HTTPS + SNS host (`internal/integrations/ingestors/sns/sns.go:21`, `internal/integrations/ingestors/sns/sns.go:52`, `internal/integrations/ingestors/sns/sns.go:73`, `internal/integrations/ingestors/sns/sns.go:103`, `internal/integrations/ingestors/sns/sns.go:148`).

## listutils (`internal/listutils/helpers.go`)
`Uniq`, `UniqBy`, `Any` (via `slices.Contains`), `All`, `MaxOf`, `AreStrictlyEqual`, `AreUnorderedEqual` (clone+sort+equal), `AreSetEqual`, `Map` (`internal/listutils/helpers.go:8`, `internal/listutils/helpers.go:38`, `internal/listutils/helpers.go:62`).

## msgqueue core
### msg.go / msgqueue.go / message_ids.go
```go
const MaxMessageSize = 16 * 1024 * 1024
type Message struct {
	ID string `json:"id"`
	Payloads [][]byte `json:"messages"`
	TenantID uuid.UUID `json:"tenant_id"`
	ImmediatelyExpire bool `json:"immediately_expire"`
	Persistent bool `json:"persistent"`
	OtelCarrier map[string]string `json:"otel_carrier"`
	Retries int `json:"retries"`
	Compressed bool `json:"compressed,omitempty"`
	PublishedAt time.Time `json:"published_at,omitzero"`
}
```
Verbatim shape from `internal/msgqueue/msg.go:20`, `internal/msgqueue/msg.go:22`. `NewTenantMessage(tenantId, id, immediatelyExpire, persistent, payloads...)` JSON-marshals each payload, sets `Retries: 5` (`internal/msgqueue/msg.go:55`). `Clone()` is shallow (shares `Payloads`/`OtelCarrier`); instrumented pub/sub clones before stamping `PublishedAt` (`internal/msgqueue/msg.go:88`, `internal/msgqueue/instrumented_pubsub.go:15`).

Queues: `TASK_PROCESSING_QUEUE`, `OLAP_QUEUE`, `DISPATCHER_DEAD_LETTER_QUEUE`, `TICKER_UPDATE_QUEUE` as durable `staticQueue` with auto-DLQ `<name>_dlq`; `dispatcherQueue` is exclusive+expirable with separate non-auto DLQ; `QueueTypeFromDispatcherID(d)` → `"<uuid>_dispatcher_v1"` (`internal/msgqueue/msgqueue.go:30`, `internal/msgqueue/msgqueue.go:77`, `internal/msgqueue/msgqueue.go:118`).

Message IDs (`internal/msgqueue/message_ids.go:3`): `cancel-tasks`, `durable-callback-completed`, `durable-restore-task`, `cel-evaluation-failure`, `check-tenant-queue`, `new-worker`, `new-queue`, `new-concurrency-strategy`, `create-monitoring-event`, `created-dag`, `created-event-trigger`, `created-task`, `failed-webhook-validation`, `internal-event`, `offload-payload`, `replay-tasks`, `task-assigned-bulk`, `task-cancelled`, `task-completed`, `task-failed`, `task-stream-event`, `task-trigger`, `user-event`, `workflow-run-finished`, `workflow-run-finished-candidate`, `durable-run-trigger`, `cron-create/update/delete`, `batch-start`, `toggle-pause-workflow`, `stream-message`.

### gzip (`internal/msgqueue/gzip.go`)
`DefaultCompressionThreshold = 5 * 1024`, `Compressor{Enabled, Threshold}`, `CompressionResult{Payloads, WasCompressed, OriginalSize, CompressedSize, CompressionRatio}`; `CompressPayloads` skips when disabled/empty/under-threshold, else per-payload gzip via pooled writers; `DecompressPayloads` gunzips every payload (needed cross-backend since a RabbitMQ-compressed message may be consumed via Postgres/NATS pub/sub) (`internal/msgqueue/gzip.go:12`, `internal/msgqueue/gzip.go:17`, `internal/msgqueue/gzip.go:54`, `internal/msgqueue/gzip.go:116`).

### buffers (`mq_buffer_core.go`, `mq_pub_buffer.go`, `mq_sub_buffer.go`)
Shared `bufferCore{notifier, semaphore, semaphoreRelease, capacityRelease, flushInterval, bufferSize, disableImmediateFlush, drainOnShutdown, evictMu, closed, lastActive, stop}` with `tryAcquire/release/tryEvict`, idle-parking `startFlusher`, rate-limit `startSemaphoreReleaser`, generic `drainN` (`internal/msgqueue/mq_buffer_core.go:49`, `internal/msgqueue/mq_buffer_core.go:72`, `internal/msgqueue/mq_buffer_core.go:114`).

| Buffer | Defaults | Key behavior |
|---|---|---|
| `MQPubBuffer` | `PUB_FLUSH_INTERVAL=10ms`, `PUB_BUFFER_SIZE=10`, `PUB_MAX_CONCURRENCY=1`, `PUB_TIMEOUT=10s` | key `queue.Name()+tenantId+msgId`; nil-tenant dropped; capacity signal + backpressure send; flush coalesces payloads preserving first `Persistent`/`ImmediatelyExpire`/`Retries` |
| `MQSubBuffer` | `SUB_FLUSH_INTERVAL=10ms`, `SUB_BUFFER_SIZE=10`, `SUB_MAX_CONCURRENCY=10` | key `tenantId+msgId`; `PreAck`/`PostAck` kinds, `WithKind/WithFlushInterval/WithBufferSize/WithMaxConcurrency/WithDisableImmediateFlush`; `JSONConvert[T]`; result-channel ack; `drainN` uses instance size |

Rows verbatim from `internal/msgqueue/mq_pub_buffer.go:14`, `internal/msgqueue/mq_sub_buffer.go:14`, `internal/msgqueue/mq_pub_buffer.go:40`, `internal/msgqueue/mq_sub_buffer.go:120`.

Env overrides in `init()` (`internal/msgqueue/mq_buffer_core.go:21`):

| Env | Target |
|---|---|
| `SERVER_DEFAULT_BUFFER_FLUSH_INTERVAL` | `PUB_FLUSH_INTERVAL` + `SUB_FLUSH_INTERVAL` |
| `SERVER_DEFAULT_BUFFER_IDLE_TIMEOUT` | `BUFFER_IDLE_TIMEOUT` (default 5m) |
| `SERVER_DEFAULT_BUFFER_SIZE` | `PUB_BUFFER_SIZE` + `SUB_BUFFER_SIZE` |
| `SERVER_DEFAULT_BUFFER_CONCURRENCY` | `PUB_MAX_CONCURRENCY` + `SUB_MAX_CONCURRENCY` |

Evictors tick at `BUFFER_IDLE_TIMEOUT/2` and drop empty idle buffers (`internal/msgqueue/mq_pub_buffer.go:59`, `internal/msgqueue/mq_sub_buffer.go:66`).

### pubsub (`internal/msgqueue/pubsub.go`)
`TopicKind`: `tenant-stream`, `scheduler-partition`, `stream-wake` (`internal/msgqueue/pubsub.go:18`). Wire names preserve interop: `TenantTopic = "<uuid>_v1"`, `SchedulerPartitionTopic = "<partition>_scheduler_v1"`, `StreamWakeTopic = "stream_wake_v1"` (`internal/msgqueue/pubsub.go:25`). `PubStreamWakes` batches `StreamWake{Namespace, Topic}` under 4KB (`internal/msgqueue/pubsub.go:68`). `tenantStreamMsgIDs` allowlist (created-task, task-completed/failed/cancelled, task-stream-event, workflow-run-finished/candidate) guarded by dispatcher test; `PubTenantMessage` durable-sends first then best-effort stream-publishes (stream error swallowed when durably sent, returned when stream-only); `NewGatedPubSub` drops tenant-stream except `task-stream-event` when disabled (`internal/msgqueue/pubsub.go:126`, `internal/msgqueue/pubsub.go:143`, `internal/msgqueue/pubsub.go:173`). `instrumentedPubSub` stamps `PublishedAt` on a clone and records publish-duration/transit-latency histograms by `(backend, topicKind, result)` (`internal/msgqueue/instrumented_pubsub.go:15`).

### Backends
- **NATS** (`internal/msgqueue/nats/pubsub.go`): subjects `hatchet.pubsub.<topic>` (overridable via `WithPubSubSubjectPrefix`); `maxMessageAge{scheduler: 5s, tenant-stream: 30s}` skipped only with backlog ≥100; per-kind `handlerPool` limits (scheduler 128, tenant-stream 32, default 32); oversize multi-payload recursively chunked; `NewPubSub` requires URL + `MaxPayload >= MaxMessageSize`, reconnects forever with no client buffer, TLS13+handshake-first optional (`internal/msgqueue/nats/pubsub.go:14`, `internal/msgqueue/nats/pubsub.go:24`, `internal/msgqueue/nats/handler_pool.go:12`).
- **Postgres MQ** (`internal/msgqueue/postgres/msgqueue.go`): `qos` default 100; `SendMessage -> addMessage` (otel carrier inject, upsert queue, `AddMessage`, `Notify`); `Subscribe` runs `preAck -> AckMessage -> postAck` per message via errgroup, 1s ticker + LISTEN wakeups through `queueutils.OperationPool`, 60s `lastActive` heartbeat; `upsertQueue` TTL-cached 15s, expirable → autoDeleted (`internal/msgqueue/postgres/msgqueue.go:38`, `internal/msgqueue/postgres/msgqueue.go:89`, `internal/msgqueue/postgres/msgqueue.go:147`).
- **Postgres PubSub** (`internal/msgqueue/postgres/pubsub.go`): `<8KB` inline NOTIFY JSON, `>8KB` durable fallback rows drained in batches of 100 on 1s poll; fanout divergence (large rows go to exactly one subscriber); dedicated pool required (no sharing with durable paths); `IsReady` pings pool (`internal/msgqueue/postgres/pubsub.go:22`, `internal/msgqueue/postgres/pubsub.go:55`, `internal/msgqueue/postgres/pubsub.go:87`).
- **RabbitMQ** (`internal/msgqueue/rabbitmq/`): `channelPool` over `puddle` with redacted-URL dial, `SharedBufferedTenantReader`/`SharedTenantReader` in `shared_tenant_reader.go`.

## operation / queueutils / operator
- `operation/interval.go`: `Interval{operationId, resourceId, maxJitter, startInterval, currInterval, maxInterval, incBackoffCount}` with lazy DB load of persisted interval, full-window random first trigger, `gaugeInterval = 5s` (`internal/operation/interval.go:24`, `internal/operation/interval.go:31`); `operation.go`/`pool.go` provide operation + pool runners.
- `queueutils`: `SleepWithExponentialBackoff(base, max, retryCount)` with overflow cap + jitter (`internal/queueutils/backoff.go:12`); `BatchConcurrent`/`BatchLinear` (`internal/queueutils/batch.go:7`); `operation.go`/`pool.go` operation pools used by MQ subscribers.
- `operator/claimer`, `operator/hostinproc` (`host.go`, `session.go`): operator claim/host session machinery for partitioned engine work.

## services
- `services/admin` (`admin.go`, `server.go`, `server_v1.go`, `v1/`): admin gRPC/Connect API surface and generated `contracts` stubs.
- `services/controllers/metrics`, `services/controllers/olap` (`controller.go`, `engine_spans.go`, `signal/signal.go`, `prometheus_worker.go`, `process_*`), `services/controllers/retention` (`controller.go`, `mq.go`, `shared.go`, `worker.go`, `user_session.go`), `services/controllers/task` (`controller.go`, `trigger/trigger.go`, `process_timeouts/sleeps/reassignments/retry-queue/payload-wal/paused-ttl/idempotency/evict/durable-callbacks/cleanup`): background partition controllers driven by the interval/operation machinery.
- `services/dispatcher` (`dispatcher.go`, `server.go`, `server_v1.go`, `operator_sessions.go`, `subscribed_worker*.go`, `tenant_stream_events.go`, `worker_notify.go`, `refresh_timeout_buffer.go`): `DispatcherImpl{mqv1, pubsub, repov1, cache, pubBuffer, streamSessions, workers, dispatcherId, ...}` implementing `contractsconnect.DispatcherHandler` with `Start()`, `V1()`, `TriggerDAGStep`, `CancelDAGChildren`, `CancelStreamSessions` (`internal/services/dispatcher/dispatcher.go:42`, `internal/services/dispatcher/dispatcher.go:53`, `internal/services/dispatcher/dispatcher.go:69`).
- `services/grpc/middleware` (`auth.go`, `error.go`, `gate.go`, `interceptor.go`, `logging.go`, `rate_limit.go`, `telemetry.go`) + `server.go`/`transport.go`; `services/grpcoperator` (`service.go`, `delegate.go`, `register.go`, `listen.go`); `services/health/health.go`; `services/ingestor` contracts + handlers.

## statusutils / syncx / testutils
- `statusutils/status.go`: `V1RunStatus{QUEUED,RUNNING,EVICTED,CANCELLED,FAILED,COMPLETED}`, `V1RunStatusFromProto/ToProto` (note `EVICTED -> RUNNING` on `ToProto`), `V1RunStatusFromEventType`, `DeriveWorkflowRunStatus` (single-status fast path, FAILED > RUNNING/QUEUED/EVICTED > CANCELLED) (`internal/statusutils/status.go:12`, `internal/statusutils/status.go:23`, `internal/statusutils/status.go:77`).
- `syncx/map.go`: type-safe `Map[K comparable, V any]` over `sync.Map` with `Store/Load/Delete/CompareAndDelete/LoadOrStore/Range/Len` (`internal/syncx/map.go:7`).
- `testutils/env.go`, `setup.go`, `with_database.go`: `Prepare(t)` sets TLS/encryption/cookie/logger envs and ensures `707d0855-80ab-4e1f-a156-f1c4546cbf52` tenant + JWT; `SetupEngine` runs `engine.Run`; `RunTestWithDatabase` wraps `InitDataLayer` (`internal/testutils/env.go:25`, `internal/testutils/setup.go:15`, `internal/testutils/with_database.go:11`).

## Truncated files in this chunk
The chunk file itself truncates inline excerpts (marked `... (truncated, N more characters)`) for: `internal/cel/cel.go`, `internal/cel/cel_test.go`, `internal/msgqueue/nats/pubsub.go`, `internal/msgqueue/nats/pubsub_test.go`. Later large generated/service files (e.g. dispatcher/server, ingestor/dispatcher protos, OLAP/task controllers) are present but were not individually re-read for this page; claims above use only the sections actually read. Do not infer bodies beyond the quoted excerpts.

**Covers:** `internal/cache/cache.go`; `internal/cel/boolexpr.go`, `cel.go`, `cel_test.go`, `common.go`; `internal/datautils/job_data.go`, `map.go`, `merge/merge.go`, `render.go`, `render_test.go`; `internal/digest/compute.go`, `compute_test.go`; `internal/integrations/alerting/alerter.go`, `alerttypes/`, `email.go`, `slack.go`; `internal/integrations/ingestors/sns/sns.go`; `internal/listutils/helpers.go`; `internal/msgqueue/gzip.go`, `instrumented_pubsub.go`, `message_ids.go`, `mq_buffer_core.go`, `mq_pub_buffer.go`, `mq_sub_buffer.go`, `msg.go`, `msgqueue.go`, `pubsub.go`, `nats/`, `postgres/`, `rabbitmq/`; `internal/operation/interval.go`, `operation.go`, `pool.go`; `internal/operator/claimer/`, `hostinproc/`; `internal/queueutils/backoff.go`, `batch.go`, `operation.go`, `pool.go`; `internal/services/admin/`, `services/controllers/metrics|olap|retention|task/`, `services/dispatcher/`, `services/grpc/`, `services/grpcoperator/`, `services/health/`, `services/ingestor/`; `internal/statusutils/status.go`; `internal/syncx/map.go`; `internal/testutils/env.go`, `setup.go`, `with_database.go`
