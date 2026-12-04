> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# internal

**In one sentence:** `internal/` holds Hatchet's server-side engine internals — expression evaluation, message queues, background services (dispatcher, scheduler, controllers, ticker, ingestor, admin, streams), and the small utility libraries they share.

## Key points

- CEL expression evaluation is the tenant-supplied logic layer: `CELParser` keeps five pre-declared environments (workflow, step-run, idempotency-key, event, webhook) plus a `checksum()` SHA-256 extension, and every program is compiled with a cost limit, interrupt frequency, and timeout (`internal/cel/cel.go`, 12-internal.md:243-249, 12-internal.md:258-275).
- The message-queue layer defines a single `Message` envelope (`ID`, `Payloads`, `TenantID`, `Compressed`, `PublishedAt`) capped by a 16 MiB cross-backend contract, publish/subscribe `Topic` kinds, static durable queues, and per-(tenant, msgId) batching buffers with Prometheus-instrumented pub/sub (`internal/msgqueue/msg.go`, 12-internal.md:4601-4634; `internal/msgqueue/pubsub.go`, 12-internal.md:7120-7156).
- Tenant alerting fans workflow-run failures, expiring API tokens, and resource-limit breaches out to Slack webhooks (decrypted per send) and email groups, capping failure lists at 5 items per alert (`internal/integrations/alerting/alerter.go`, 12-internal.md:1708-1719, 12-internal.md:1770-1776).
- Background work is organized as serial operations with jitter/backoff (`internal/operation/operation.go`, 12-internal.md:10243; `internal/queueutils/backoff.go`, 12-internal.md:12454), per-tenant operation pools, partitions with 5 s heartbeats (`internal/services/partition/partition.go`, 12-internal.md:36630), and a ticker that refreshes cron schedules in singleton mode (`internal/services/ticker/ticker.go`, 12-internal.md:46363).
- Small shared libraries do the unglamorous work: generic TTL cache with 5 s expiry sweeps (`internal/cache/cache.go`, 12-internal.md:29-45), SHA-512 value digests (`internal/digest/compute.go`, 12-internal.md:1592-1606), HMAC-SHA256 signing (`internal/signature/sign.go`, 12-internal.md:46642-46662), generic slice helpers (`internal/listutils/helpers.go`, 12-internal.md:2514-2626), and a type-safe concurrent map (`internal/syncx/map.go`, 12-internal.md:46850-46902).
- Data plumbing converts structs via JSON round-trips, decodes/validates with `mapstructure`, renders `text/template` fields (with a special `"object"` key that replaces the whole input), and merges maps with later-maps-win semantics (`internal/datautils/map.go`, 12-internal.md:1217-1346; `internal/datautils/render.go`, 12-internal.md:1427-1457; `internal/datautils/merge/merge.go`, 12-internal.md:1378).
- 50 of the 247 file sections in this chunk are truncated (mostly generated protobuf/connect code and the largest service files), so claims below cover only what the chunk visibly contains; the cut files are listed under "Truncated in chunk" instead of summarized (12-internal.md:679-45590 passim).

---

## cache — generic TTL cache

`internal/cache/cache.go` (12-internal.md:6-139, fully visible) is a mutex-guarded generic cache:

```go
type TTLCache[K comparable, V any] struct {
	items map[K]item[V]    // The map storing cache items.
	mu    sync.Mutex       // Mutex for controlling concurrent access to the cache.
	stop  chan interface{} // Channel to stop the goroutine that removes expired items.
}
```

- `NewTTL[K, V]()` starts a goroutine sweeping expired items every 5 seconds (12-internal.md:37-45); `Stop()` closes the stop channel (12-internal.md:70-72).
- `Set(key K, value V, ttl time.Duration)`, `Get(key K) (V, bool)`, `Remove(key K)`, `Pop(key K) (V, bool)` — `Get`/`Pop` lazily delete expired entries and report `false` (12-internal.md:76-138).

## cel — CEL environments, boolean expressions, guardrails

- `BoolExprEvaluator{env, cache}` declares `input`/`output` map variables and caches up to 50000 compiled programs in an LRU keyed by FNV-64 of the expression text; empty expression compiles as `"true"` (12-internal.md:155-184).
- `EvalBoolExpr(ctx, expr, vars)` compiles (or hits cache), `ContextEval`s, and returns `ok && b` on the `bool` assertion (12-internal.md:204-217).
- `CELParser` holds five environments (12-internal.md:243-249):

```go
type CELParser struct {
	workflowStrEnv     *cel.Env
	stepRunEnv         *cel.Env
	idempotencyKeyEnv  *cel.Env
	eventEnv           *cel.Env
	incomingWebhookEnv *cel.Env
}
```

Guardrails applied to every program (12-internal.md:251-275):

| Constant | Value | Meaning |
|---|---|---|
| `MaxEvalCost` | `1_000_000` | per-evaluation CEL cost limit; nested comprehensions over attacker-sized lists fail instead of burning CPU |
| `MaxEvalDuration` | `5 * time.Second` | wall-clock backstop via `context.WithTimeout` in `evalProgram` |
| `evalInterruptCheckFrequency` | `100` | comprehension iterations between context checks |

- Custom `checksum(string) -> string` overload returns hex SHA-256 (12-internal.md:288-311); all five envs add `ext.Strings()` (12-internal.md:313-380).
- `idempotencyKeyEnv` deliberately omits `workflow_run_id` so referencing it fails at compile time (12-internal.md:340-348).
- Input builder: `Input` map plus `WithInput`, `WithHeaders`, `WithParents`, `WithAdditionalMetadata`, `WithWorkflowRunID`, `WithPayload`, `WithEventID`, `WithEventKey`, combined by `NewInput(opts ...InputOpts)` (12-internal.md:382-442).
- Entry points: `ParseWorkflowString` / `ParseAndEvalWorkflowString` (string-only output), `ValidateWorkflowStringAsInt` (rejects static `string`/`bool` output types), `ParseIdempotencyKey` / `ParseAndEvalIdempotencyKey`, `ParseStepRun` / `ParseAndEvalStepRun` returning `StepRunOut{String, Int, Type}` with `StepRunOutTypeString`/`StepRunOutTypeInt`, `CheckStepRunOutAgainstKnown[V1]` enforcing string-vs-int per `StepExpressionKindDYNAMICRATELIMIT{KEY,VALUE,WINDOW,UNITS}`, `EvaluateEventExpression` (bool) (12-internal.md:444-675).
- `internal/cel/common.go`: `Str(s)` wraps in quotes, `Int(i)` formats decimal (12-internal.md:1153-1159).

## datautils — shapes, decoding, templates, merging

- `TriggeredBy` enum: `"event" | "cron" | "schedule" | "manual" | "parent"`; `JobRunLookupData{Input, TriggeredBy, Steps}`; `StepRunData{Input, TriggeredBy, Parents, UserData, Overrides, StepRunErrors}` (12-internal.md:1167-1196).
- `ToJSONMap` (JSON round-trip to `map[string]interface{}`), `JSONBytesToMap` (empty→`{}`), `DefaultDataDecoderValidator` (`logger`, `alerter`, `validator`, `tagName:"json"`) with option setters `WithValidator/WithLogger/WithAlerter/WithTagName`, `DecodeAndValidate` via `mapstructure` + validator, `ExtractCorrelationId` reading `constants.CorrelationIdKey` from JSON metadata (12-internal.md:1217-1363).
- `RenderTemplateFields(data, input)` recursively executes Go `text/template` strings; a rendered value that parses as JSON object becomes a map, and key `"object"` replaces the entire input (untrusted data is not re-rendered) (12-internal.md:1427-1482).
- `merge.MergeMaps(maps ...map[string]interface{})`: later maps win; `nil` values delete the key; nested tables merge recursively (12-internal.md:1371-1410).

## digest — deterministic value hashing

```go
// DigestValues calculates the digest of the values using SHA-512.
func DigestValues(values map[string]interface{}) (digest.Digest, error) {
```

JSON-marshals the map and hashes with `digest.SHA512` (12-internal.md:1592-1606); tests assert key-order independence (12-internal.md:1658-1671).

## integrations/alerting — Slack + email tenant alerts

- `TenantAlertManager{repo, enc, frontendURL, email}` with `New(repo, e, frontendURL, email)` (12-internal.md:1708-1717).
- `SendWorkflowRunAlertV1(tenantId, failedRuns)`: no-op on empty; loads alerting settings with 10 s timeout; `getFailedItemsV1` caps at 5 items with dashboard links `frontendURL/tenants/<id>/runs/<runId>`, `timediff` relative dates, and `2006-01-02 15:04:05` absolute dates; stamps `LastAlertedAt`; fans out to every Slack webhook and email group, aggregating errors via `multierror` (12-internal.md:1719-1793).
- `SendExpiringTokenAlert` builds `ExpiringTokenItem{Link, TokenName, ExpiresAtRelativeDate, ExpiresAtAbsoluteDate}` linking to `settings/api-tokens`, gated on `Settings.EnableExpiringTokenAlerts` (12-internal.md:1795-1838).
- `SendTenantResourceLimitAlert` computes `percentage = value/limit*100`, maps window `"24h0m0s"`→`"daily"`, links to `settings/billing-and-limits` (12-internal.md:1840-1909).
- Payload types in `alerttypes`: `ExpiringTokenItem`, `ResourceLimitAlert{Link, Resource, AlertType, CurrentValue, LimitValue, Percentage, LastRefillAgo, LimitWindow}`, `WorkflowRunFailedItem{Link, WorkflowName, WorkflowRunReadableId, RelativeDate, AbsoluteDate}` (12-internal.md:1915-1954).
- Email subjects: `"%d Hatchet workflows failed"` (singular under 2), `"Hatchet token expiring <relative>"`, `"<Resource> has exhausted <pct>% of its <window> limit (<cur>/<lim>)"` / 100% variant (12-internal.md:1980-2045).
- Slack: decrypts each webhook URL with `t.enc.Decrypt(url, "incoming_webhook_url")`, posts `slack.WebhookMessage{Text, Blocks}` with a "View"/"Manage Tokens"/"View Limits" button; workflow lists stop at 5 (12-internal.md:2081-2292).

## integrations/ingestors/sns — AWS SNS verification

`internal/integrations/ingestors/sns/sns.go` (12-internal.md:2295-2501, fully visible): `Payload` with `Message, MessageId, Signature, SignatureVersion, SigningCertURL, SubscribeURL, Subject, Timestamp, Token, TopicArn, Type, UnsubscribeURL`; `BuildSignature()` writes `Key\nValue\n` for the eight signable keys; `hostPattern = ^sns\.[a-zA-Z0-9\-]{3,}\.amazonaws\.com(\.cn)?$`; `validateSNSURL` requires `https` + matching host (SSRF guard for `SubscribeURL`/`UnsubscribeURL`, which the signature does not cover); `SignatureAlgorithm()` maps version `"2"`→SHA256-RSA else SHA1-RSA; `VerifyPayload()` fetches the PEM cert over HTTPS, host-checks it, and `CheckSignature`s; `Subscribe()`/`Unsubscribe()` GET the validated URL and XML-decode the response.

## listutils — generic slice helpers

`Uniq[T comparable]`, `UniqBy[T, K]`, `Any` (via `slices.Contains`), `All`, `MaxOf` (fold to max int, zero default), `AreStrictlyEqual` (order matters), `AreUnorderedEqual` (sort-then-compare), `AreSetEqual` (unique-element equality), `Map[T, R]` (12-internal.md:2514-2634).

## msgqueue — envelope, queues, topics, buffers, compression, instrumentation

- `Message{ID, Payloads, TenantID, ImmediatelyExpire, Persistent, OtelCarrier, Retries, Compressed, PublishedAt}`; `MaxMessageSize = 16 MiB` shared contract (RabbitMQ default `max_message_size`, NATS `max_payload` floor); `NewTenantMessage` JSON-marshals payloads and defaults `Retries: 5`; `Clone` is a shallow copy (replace, never mutate, shared slices); `Serialize` is `json.Marshal` (12-internal.md:4594-4680).
- `Queue` interface: `Name, Durable, AutoDeleted, Exclusive, DLQ, IsDLQ, IsAutoDLQ, IsExpirable`; static queues `task_processing_queue_v2`, `olap_queue_v2`, `dispatcher_dlq_v2`, `ticker_update_queue_v2` (durable, non-exclusive; DLQ `<name>_dlq` with auto-retry loop); `dispatcherQueue` variant is exclusive with per-queue/per-message TTL + DLX (12-internal.md:4697-4812).
- `TopicKind`: `"tenant-stream"` (dispatcher gRPC fanout, wire name `<uuid>_v1`), `"scheduler-partition"` (wire `<partitionId>_scheduler_v1`), `"stream-wake"`; constructors `TenantTopic(tenantId)`, `SchedulerPartitionTopic(partitionId)` keep mixed-version interop (12-internal.md:7112-7165).
- Well-known tenant message IDs (`MsgID*`): `cancel-tasks`, `task-trigger`, `task-completed/failed/cancelled`, `task-assigned-bulk`, `created-task/dag/event-trigger`, `replay-tasks`, `cron-create/update/delete`, `toggle-pause-workflow`, `stream-message`, `durable-run-trigger`, `cel-evaluation-failure`, and more (12-internal.md:3081-3114).
- `Compressor{Enabled, Threshold}` with `DefaultCompressionThreshold = 5 KB`; `CompressionResult{Payloads, WasCompressed, OriginalSize, CompressedSize, CompressionRatio}`; pooled `gzip.Writer`s; per-payload gzip above threshold; `DecompressPayloads` lives in `msgqueue` so any subscriber backend can decode cross-backend messages (12-internal.md:2650-2783).
- `NewInstrumentedPubSub(inner, kind)` (`"rabbitmq"|"postgres"|"nats"`): `Pub` clones, stamps `PublishedAt`, records `PubSubPublishDuration{kind, topicKind, ok|error}`; `Sub` records `PubSubTransit{kind, topicKind}` only for stamped messages; never mutates the caller's message (12-internal.md:2923-2968).
- `bufferCore` (shared by pub/sub per-(tenant, msgId) buffers): `BUFFER_IDLE_TIMEOUT = 5 min`, overridable via `SERVER_DEFAULT_BUFFER_FLUSH_INTERVAL / _IDLE_TIMEOUT / _SIZE / _CONCURRENCY`; `tryAcquire/tryEvict` with RWMutex eviction guard; idle flusher parks its ticker when the buffer is empty and rearms on `notifier`; semaphore releaser with `capacityRelease` early-flush; generic `drainN[T](ch, n)` (12-internal.md:3131-3364).
- `MQPubBuffer` defaults and behavior:

| Symbol | Default | Env override |
|---|---|---|
| `PUB_FLUSH_INTERVAL` | `10 ms` | `SERVER_DEFAULT_BUFFER_FLUSH_INTERVAL` |
| `PUB_BUFFER_SIZE` | `10` | `SERVER_DEFAULT_BUFFER_SIZE` |
| `PUB_MAX_CONCURRENCY` | `1` | `SERVER_DEFAULT_BUFFER_CONCURRENCY` |
| `PUB_TIMEOUT` | `10 s` | — |
| `BUFFER_IDLE_TIMEOUT` | `5 min` | `SERVER_DEFAULT_BUFFER_IDLE_TIMEOUT` |

`Pub` drops messages with nil `TenantID`, keys buffers by `queue+tenant+msgId`, applies backpressure on full channels, and `flush()` coalesces payloads preserving the first-seen `Persistent/ImmediatelyExpire/Retries` flags (12-internal.md:3546-3757).
- `NewSubBufferFromSubscribe`-style sub-buffering, NATS/RabbitMQ/Postgres backends, and channel pools exist but their largest files are truncated (see list below); visible portion of `mq_sub_buffer.go` covers the evicting per-key sub-buffer map (12-internal.md:3877-4209).
- Task message constructors in `shared/tasktypes/v1`: `TriggerTaskMessage` uses `MsgIDTaskTrigger` (durable, non-expiring), `DurableRunTriggerTaskMessage` wraps `DurableRunTriggerMessage{DurableTaskId, InsertedAt, ExternalId, Entries}` (12-internal.md:43207-43250).

## operation / queueutils — serial background operations

- `operation.SerialOperation`: runs `OpMethod func(ctx, id) (shouldContinue bool, err error)` serially; optional interval with jitter and doubling backoff when `rowsModified == 0` (`incBackoffCount`); `RunOrContinue` semantics (12-internal.md:10225-10260).
- `TenantOperationPool` fans one method across tenants (`ops syncx.Map[uuid.UUID, *SerialOperation]`), configured by `WithPoolInterval(repo, maxJitter, startInterval, maxInterval, incBackoffCount, gauge)` (12-internal.md:10557-10610).
- `Interval` + `IntervalGauge func(ctx, resourceId) (int, error)` persists per-operation cadence via `IntervalSettingsRepository`; gauge poll default `5 s` (`gaugeInterval` var for tests) (12-internal.md:10029-10203).
- `queueutils.SerialOperation` (lighter twin) with `maxJitter` anti-thundering-herd delay via `WithJitter`; `SleepWithExponentialBackoff(base, max, retryCount)` caps at `max`, floors jitter at 1 ms, guards `retryCount < 0` and shift overflow (12-internal.md:12440-12677).

## operator — claimers and in-process host

Visible: claimer acquires/releases worker/critic-section claims (`internal/operator/claimer/claimer.go` partially visible, tail truncated at 12-internal.md:11145); `hostinproc` runs operators in-process with session management (`host.go`, `session.go` visible; `host_test.go` truncated at 12-internal.md:12219).

## services — engine services (visible surface only)

- `admin`: `admin.go`/`server.go`/`server_v1.go`/`v1/*` serve workflow admin APIs over Connect/gRPC; generated `workflows.pb.go` / `workflows_grpc.pb.go` contracts are truncated (12-internal.md:12880-16019).
- `controllers/task/controller.go` (imports `cel`, `datautils`, `msgqueue`, `operation`, `queueutils`, `partition`, `tasktypes`, `syncx`; 12-internal.md:19530-19560) plus sub-handlers `process_timeouts/sleeps/reassignments/retry-queue/paused-workflow-ttl/durable-callbacks/idempotency-eviction/reassignments`, `trigger/trigger.go`, partition creation, stale-concurrency deactivation — controller body truncated (12-internal.md:19527).
- `controllers/olap`: `controller.go`, `engine_spans.go`, `signal/signal.go` truncated; visible: `analyze.go` (18 lines), `create_partitions.go`, `process_alerts/dag-status/task-status` handlers, `prometheus_worker.go`, monitoring-events test (12-internal.md:16372-18673).
- `controllers/retention`: `controller.go`, `mq.go`, `shared.go`, `user_session.go`, `worker.go` (12-internal.md:18673-19111).
- `controllers/metrics/collector.go` partially visible, tail truncated (12-internal.md:16022-16369).
- `dispatcher`: `dispatcher.go` / `server.go` / `server_v1.go` (all truncated), `dispatcher_v1.go`, `operator_sessions.go`, `refresh_timeout_buffer.go`, `subscribed_worker*.go`, `tenant_stream_events.go`, `worker_notify.go` visible with tests (12-internal.md:21894-26032); `CancelStreamSessions` delegates `DispatcherImpl → serviceV1` (12-internal.md:22132, 12-internal.md:22584).
- `grpc/server.go` wires admin + dispatcher + ingestor (+ events) Connect handlers with `middleware` chain `auth/error/gate/interceptor/logging/rate_limit/telemetry`; body truncated (12-internal.md:27856-28255); `transport.go` visible (12-internal.md:29066-29415).
- `grpcoperator/service.go` adapts `v1.OperatorService` over `operatorsvc`: `OperatorIdMetadataKey` metadata, `Register/Listen/SendStepActionEvent/DurableTask` loops, durable stream delegated to dispatcher (12-internal.md:29535-30939).
- `operatorsvc`: `service.go`/`session.go`/`durable.go`/`register.go`/`authz.go`/`dispatcher.go` partially visible; `durable.go`, `durable_test.go`, `operatorsvctest/fakes.go`, `service.go`, `session.go`, `session_test.go` truncated (12-internal.md:33806-36205).
- `health`: `Health{shuttingDown, version, repository, queue, l}`, `New(repo, queue, version, l)`, `Start(port)` serving `/live` (200) and `/ready` (queue `IsReady` + repository `IsHealthy`, 5 s timeout, 503 while shutting down) (12-internal.md:31185-31270).
- `ingestor`: `Ingestor` interface (`IngestEvent`, `BulkIngestEvent`, `IngestWebhookValidationFailure` + `EventsServiceHandler`) (12-internal.md:31585-31620); `ingestor_v1.go`, `server.go`, `server_v1.go` visible; `events.pb.go` truncated (12-internal.md:31972).
- `otelcol`: collector service + server (12-internal.md:36416-36606).
- `partition`: `Partition{controllerPartitionId, workerPartitionId, schedulerPartitionId, controller/worker/schedulerCron, repo, ...Mu}` on `gocron` schedulers in UTC, `heartbeatTimeout = 5 s`, `NewPartition(l, repo)` (12-internal.md:36607-37063, tail truncated at 12-internal.md:37063).
- `scheduler/v1`: `scheduler.go` truncated (12-internal.md:38036); visible: `optimistic.go`, `queue_metrics.go` + test (12-internal.md:37066-38035).
- `shared`: generated `proto/v1/*.pb.go` + `v1connect/*` mostly truncated (see list); visible: `defaults/heartbeat.go`/`timeout.go`, `durable/dispatch.go`, `recoveryutils/recover.go`, `rpcstream/sender.go` + test, `streams/registry.go` + test, `tasktypes/v1/{cron,event,olap,scheduler,task,webhook}.go`, `timeout_lock/timeout_lock.go` (12-internal.md:43540-43604):

```go
func NewTimeoutLock(timeout time.Duration) *TimeoutLock
func (k *KeyedTimeoutLock[T]) Acquire(key T) bool
```

single-flight `TimeoutLock{sem, Timeout}` (buffer-1 semaphore + `time.After` race) and `KeyedTimeoutLock[T]` over `syncx.Map` (12-internal.md:43551-43604).

- `streams`: `Service` interface (`V1StreamsHandler` + `CancelStreamSessions()` + `Cleanup() error`), `ServiceOpts{pubsub, repov1, l}` with `WithPubSub/WithRepositoryV1/WithLogger`, `publish_batcher.go`, `batch.go`, `topic_poller.go` (tail truncated at 12-internal.md:45231), `server.go` (12-internal.md:44652-45589).
- `ticker`: `Ticker` interface (`Start(ctx)`), `TickerImpl{mqv1, l, repov1, s, ta *alerting.TenantAlertManager, scheduledWorkflows, dv, tickerId, userCronScheduler...}`, `refreshCronSchedules` in singleton mode with `userCronRefreshLock.TryLock` and 5 s poll timeout, plus `schedule_workflow*.go`, `cron_v1.go`, `tenant_alerting.go` (12-internal.md:45712-46630).

## signature / statusutils / syncx / testutils

- `Sign(data, secret)` → hex HMAC-SHA256; `Verify` recomputes and `hmac.Equal`-compares; test vector `Sign("hello world","secret") = 734cc62f…48623a` (12-internal.md:46642-46712).
- `V1RunStatus`: `QUEUED | RUNNING | EVICTED | CANCELLED | FAILED | COMPLETED`; `V1RunStatusFromProto` maps `contracts.RunStatus_*` (12-internal.md:46729-46750).
- `syncx.Map[K comparable, V any]` wraps `sync.Map` with `Store/Load/Delete/CompareAndDelete/LoadOrStore/Range/Len` (12-internal.md:46850-46902).
- `testutils`: `env.go`, `setup.go`, `with_database.go` test-environment scaffolding (12-internal.md:46905-47095).

## Truncated in chunk (contents not summarized)

The chunk cuts these files mid-body (character counts as noted in chunk); only the visible heads are used above: `internal/cel/cel.go`, `internal/cel/cel_test.go`, `internal/msgqueue/nats/pubsub.go`, `internal/msgqueue/nats/pubsub_test.go`, `internal/msgqueue/rabbitmq/pubsub.go`, `internal/msgqueue/rabbitmq/rabbitmq.go`, `internal/operation/interval_test.go`, `internal/operator/claimer/claimer.go`, `internal/operator/hostinproc/host_test.go`, `internal/services/admin/contracts/contractsconnect/workflows.connect.go`, `internal/services/admin/contracts/workflows/workflows.pb.go`, `internal/services/admin/contracts/workflows.pb.go`, `internal/services/admin/server.go`, `internal/services/admin/server_v1.go`, `internal/services/admin/v1/server.go`, `internal/services/controllers/metrics/collector.go`, `internal/services/controllers/olap/controller.go`, `internal/services/controllers/olap/engine_spans.go`, `internal/services/controllers/olap/signal/signal.go`, `internal/services/controllers/task/controller.go`, `internal/services/dispatcher/contracts/contractsconnect/dispatcher.connect.go`, `internal/services/dispatcher/contracts/dispatcher.pb.go`, `internal/services/dispatcher/contracts/dispatcher_grpc.pb.go`, `internal/services/dispatcher/dispatcher.go`, `internal/services/dispatcher/server.go`, `internal/services/dispatcher/server_v1.go`, `internal/services/grpc/server.go`, `internal/services/grpc/server_compat_test.go`, `internal/services/grpc/server_transport_test.go`, `internal/services/grpcoperator/listen_test.go`, `internal/services/ingestor/contracts/events.pb.go`, `internal/services/operatorsvc/durable.go`, `internal/services/operatorsvc/durable_test.go`, `internal/services/operatorsvc/operatorsvctest/fakes.go`, `internal/services/operatorsvc/service.go`, `internal/services/operatorsvc/session.go`, `internal/services/operatorsvc/session_test.go`, `internal/services/partition/partition.go`, `internal/services/scheduler/v1/scheduler.go`, `internal/services/shared/proto/v1/condition.pb.go`, `internal/services/shared/proto/v1/dispatcher.pb.go`, `internal/services/shared/proto/v1/operator.pb.go`, `internal/services/shared/proto/v1/operator_grpc.pb.go`, `internal/services/shared/proto/v1/streams.pb.go`, `internal/services/shared/proto/v1/trigger.pb.go`, `internal/services/shared/proto/v1/v1connect/operator.connect.go`, `internal/services/shared/proto/v1/v1connect/workflows.connect.go`, `internal/services/shared/proto/v1/workflows.pb.go`, `internal/services/streams/topic_poller.go`, `internal/services/streams/topic_poller_test.go`.

**Covers:** `internal/cache`, `internal/cel`, `internal/datautils`, `internal/digest`, `internal/integrations/alerting`, `internal/integrations/ingestors/sns`, `internal/listutils`, `internal/msgqueue`, `internal/operation`, `internal/operator`, `internal/queueutils`, `internal/services/admin`, `internal/services/controllers`, `internal/services/dispatcher`, `internal/services/grpc`, `internal/services/grpcoperator`, `internal/services/health`, `internal/services/ingestor`, `internal/services/operatorsvc`, `internal/services/otelcol`, `internal/services/partition`, `internal/services/scheduler`, `internal/services/shared`, `internal/services/streams`, `internal/services/ticker`, `internal/signature`, `internal/statusutils`, `internal/syncx`, `internal/testutils`
