> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Proto
**In one sentence:** The `proto/` tree is the single source of truth for all protobuf/gRPC service contracts (public REST API v2, SDK connect gateway, queue, run state, capacity constraints, debug) plus the checked-in generated Go stubs, gateway, Connect, and OpenAPI artifacts.
## Key points
- `proto/api/v2/` defines the public v2 REST+gRPC surface: `service V2` with `Health`, account/env/key/webhook/app/event/function/run/insights/experiment/session routes and a full sandbox sub-API, annotated with `google.api.http` and OpenAPI tags (proto/api/v2/service.proto:1, proto/api/v2/service.proto:52).
- `proto/api/v2/options.proto` adds method-level authorization via extension `AuthzOptions authz = 50001` with fields `require_authz` and `permission`, consumed as `option (authz)` on each RPC (proto/api/v2/options.proto:9, proto/api/v2/options.proto:12).
- `proto/connect/v1/connect.proto` defines the persistent SDK↔gateway wire protocol: `ConnectMessage{kind, payload}` envelope over 16 `GatewayMessageType` values plus typed payloads (`WorkerConnectRequestData`, `GatewayExecutorRequestData`, `SDKResponse`, `ConnMetadata`) (proto/connect/v1/connect.proto:12, proto/connect/v1/connect.proto:28).
- `proto/constraintapi/v1/service.proto` defines the capacity service `ConstraintAPI` with `Check`, `Acquire`, `ExtendLease`, `Release` plus four semaphore RPCs (`SetSemaphoreCapacity`, `AdjustSemaphoreCapacity`, `GetSemaphoreCapacity`, `ReleaseSemaphore`) over rate-limit/concurrency/throttle/semaphore constraints (proto/constraintapi/v1/service.proto:106, proto/constraintapi/v1/service.proto:162).
- `proto/state/v2/state.proto` defines durable run state via `service RunService` with 16 RPCs (`Create`, `Delete`, `Exists`, `UpdateMetadata`, `SaveStep`, `SavePending`, `ConsumePause`, `SaveDefer`/`SetDeferStatus`/`SaveRejectedDefer`, six `Load*`) over `Metadata{ID, Config, RunMetrics, stack}` (proto/state/v2/state.proto:208, proto/state/v2/state.proto:11).
- `proto/queue/v1/` splits queueing into `ConsumerService.Dequeue` and `ProducerService{Enqueue, Requeue, RequeueByJobID}` over `QueueItem`, `Item`, `Identifier`, `CapacityLease`, throttle/singleton/concurrency/semaphore attachments (proto/queue/v1/consumer.proto:8, proto/queue/v1/producer.proto:6, proto/queue/v1/types.proto:7).
- `proto/debug/v1/` exposes internals inspection with `service Debug` covering partitions, queue items, pauses/blocks, constraint checks, semaphore levels, batches, singletons, debounces, and shadow-partition backlogs (proto/debug/v1/service.proto:14, proto/debug/v1/queue.proto:14, proto/debug/v1/pause.proto:8).
- Codegen is pinned per package by `buf.gen.yaml` files (protoc-gen-go, go-grpc, grpc-gateway, openapiv2, connect-go, inngest-includes) and the generated output is checked in under `proto/gen/` (plus a stale `proto/proto/gen/` snapshot); hand-written tests pin JSON encoding and gateway routing (proto/api/v2/buf.gen.yaml:2, proto/gen/api/v2/sandbox_test.go:10, proto/gen/api/v2/service_gateway_test.go:18).
---
## API v2 surface (`proto/api/v2/`)
`options.proto` (verbatim, 19 lines):
```proto
extend google.protobuf.MethodOptions {
  AuthzOptions authz = 50001;
}
message AuthzOptions {
  bool require_authz = 1;
  string permission = 2;
}
```
(proto/api/v2/options.proto:8, proto/api/v2/options.proto:12)

Every protected RPC carries both annotations, e.g. (proto/api/v2/service.proto:102, proto/api/v2/service.proto:105):
```proto
rpc CreatePartnerAccount(CreateAccountRequest) returns (CreateAccountResponse) {
  option (google.api.http) = { post: "/partner/accounts", body: "*" };
  option (authz) = { require_authz: true, permission: "partners:write:create_account" };
}
```
Other visible permissions include `environments:write:create` on `CreateEnv` (proto/api/v2/service.proto:11), `partners:read:list_accounts` on `FetchPartnerAccounts` (proto/api/v2/service.proto:81), `accounts:read:get` on `FetchAccount` (proto/api/v2/service.proto:155), and `environments:read:list` on `FetchAccountEnvs` (proto/api/v2/service.proto:220). The file header sets Swagger `title: "Inngest REST API v2"`, `host: "api.inngest.com"`, `base_path: "/v2"`, `schemes: HTTPS`, BearerAuth, and tags Account/Environments/Keys/Webhooks/Apps/Events/Functions/Runs/Insights/Sandboxes/Experiments/Sessions/"Partner API" (proto/api/v2/service.proto:15, proto/api/v2/service.proto:35). An internal `_SchemaOnly(HealthRequest) returns (ErrorResponse)` at `get: "/_internal/schema-only"` exists only to force `ErrorResponse` into the swagger definitions and is stripped by convert-openapi (proto/api/v2/service.proto:91, proto/api/v2/service.proto:93).

`sandbox.proto` models isolated compute (345 lines). Enums (proto/api/v2/sandbox.proto:11, proto/api/v2/sandbox.proto:22, proto/api/v2/sandbox.proto:32, proto/api/v2/sandbox.proto:38):

| Enum | Values |
|---|---|
| `SandboxStatus` | `UNSPECIFIED, PENDING, STARTING, RUNNING, PAUSED, TERMINATING, TERMINATED, FAILED` |
| `SandboxProcessState` | `UNSPECIFIED, STARTING, RUNNING, EXITED, KILLED, FAILED, LOST` |
| `SandboxLogStream` | `UNSPECIFIED, STDOUT, STDERR` |
| `SandboxSnapshotStatus` | `UNSPECIFIED, CREATING, READY, DELETING, DELETED, FAILED, LOST` |

Core messages (verbatim field lists, proto/api/v2/sandbox.proto:63, proto/api/v2/sandbox.proto:91, proto/api/v2/sandbox.proto:143):
```proto
message Sandbox { string id = 1; string name = 2; SandboxStatus status = 3; string vpc_id = 4;
  string image_ref = 5; SandboxResourceSpec resources = 6; google.protobuf.Timestamp created_at = 7;
  optional google.protobuf.Timestamp started_at = 8; optional google.protobuf.Timestamp ended_at = 9;
  optional string error = 10; }
message SandboxResourceSpec { uint32 vcpu = 1; uint32 memory_mb = 2; }
message CreateSandboxRequest { string name = 1; uint32 vcpu = 2; uint32 memory_mb = 3;
  map<string,string> environment = 4; optional string snapshot_id = 5; repeated string secrets = 6; }
```
`secrets` are exact workspace secret names injected under the same env-var name, must be unique valid env keys not overlapping `environment`, resolve to UUID bindings at workload creation, and cannot be supplied with `snapshot_id` (proto/api/v2/sandbox.proto:97, proto/api/v2/sandbox.proto:102). Snapshot naming rule: unique among creating-or-ready-unexpired snapshots or rejected with `sandbox_snapshot_name_taken` (proto/api/v2/sandbox.proto:159). File I/O uses `google.api.HttpBody body = 4` on `WriteSandboxFileRequest` with optional `mode`, returning `{path, bytes_written}` (proto/api/v2/sandbox.proto:236, proto/api/v2/sandbox.proto:243). Processes carry `command, pid, state, exit_code, termination_signal, started_at, ended_at`, signalled via `{signal, include_children}` (proto/api/v2/sandbox.proto:258, proto/api/v2/sandbox.proto:308). Log/output streaming reuses `SandboxLogChunk{stream, data, encoding, at}` (proto/api/v2/sandbox.proto:225).

## SDK connect gateway (`proto/connect/v1/`)
Envelope and message-type table (proto/connect/v1/connect.proto:9, proto/connect/v1/connect.proto:28):
```proto
message ConnectMessage { GatewayMessageType kind = 1; bytes payload = 2; }
```
| Value | Name | Value | Name |
|---|---|---|---|
| 0 | `GATEWAY_HELLO` | 1 | `WORKER_CONNECT` |
| 2 | `GATEWAY_CONNECTION_READY` | 3 | `GATEWAY_EXECUTOR_REQUEST` |
| 4 | `WORKER_READY` | 5 | `WORKER_REQUEST_ACK` |
| 6 | `WORKER_REPLY` | 7 | `WORKER_REPLY_ACK` |
| 8 | `WORKER_PAUSE` | 9/10 | `WORKER_HEARTBEAT` / `GATEWAY_HEARTBEAT` |
| 11 | `GATEWAY_CLOSING` | 12/13 | `WORKER_REQUEST_EXTEND_LEASE` / `_ACK` |
| 14 | `SYNC_FAILED` | 15 | `WORKER_STATUS` |

Registration payload (proto/connect/v1/connect.proto:45):
```proto
message WorkerConnectRequestData { string connection_id = 1; string instance_id = 2;
  AuthData auth_data = 3; bytes capabilities = 4; repeated AppConfiguration apps = 5;
  bool worker_manual_readiness_ack = 6; SystemAttributes system_attributes = 7;
  optional string environment = 8; string framework = 9; optional string platform = 10;
  string sdk_version = 11; string sdk_language = 12; google.protobuf.Timestamp started_at = 13;
  optional int64 max_worker_concurrency = 14; }
```
Dispatch payload `GatewayExecutorRequestData` carries `request_id, account_id, env_id, app_id, app_name, function_id, function_slug, step_id, request_payload, system_trace_ctx, user_trace_ctx, run_id, lease_id, job_id` (proto/connect/v1/connect.proto:80). Replies use `SDKResponse{request_id, account_id, env_id, app_id, status, body, no_retry, retry_after, sdk_version, request_version, system_trace_ctx, user_trace_ctx, run_id}` with `SDKResponseStatus{NOT_COMPLETED, DONE, ERROR}` (proto/connect/v1/connect.proto:141, proto/connect/v1/connect.proto:148). `ConnMetadata` tracks `{id, gateway_id, instance_id, all_worker_groups, synced_worker_groups, status, last_heartbeat_at, sdk_language, sdk_version, attributes}` with `ConnectionStatus{CONNECTED, READY, DRAINING, DISCONNECTING, DISCONNECTED}` (proto/connect/v1/connect.proto:167, proto/connect/v1/connect.proto:176). `service.proto` adds `ConnectGateway{Forward, Ping}` (`ForwardRequest{connectionID, GatewayExecutorRequestData}`) and `ConnectExecutor{Reply, Ping}` (`ReplyRequest{SDKResponse data}`) (proto/connect/v1/service.proto:10, proto/connect/v1/service.proto:15, proto/connect/v1/service.proto:32).

## Capacity constraints (`proto/constraintapi/v1/`)
Scopes and kinds (proto/constraintapi/v1/service.proto:9, proto/constraintapi/v1/service.proto:16, proto/constraintapi/v1/service.proto:23, proto/constraintapi/v1/service.proto:36):
```proto
enum ConstraintApiRateLimitScope   { ... FUNCTION = 1; ENV = 2; ACCOUNT = 3; }
enum ConstraintApiConcurrencyScope { ... FUNCTION = 1; ENV = 2; ACCOUNT = 3; }
enum ConstraintApiThrottleScope    { ... FUNCTION = 1; ENV = 2; ACCOUNT = 3; }
enum ConstraintApiConstraintKind   { ... RATE_LIMIT = 1; CONCURRENCY = 2; THROTTLE = 3; SEMAPHORE = 4; }
enum ConstraintApiConcurrencyMode  { ... STEP = 1; RUN = 2; }
enum ConstraintApiSemaphoreReleaseMode { ... AUTO = 1; MANUAL = 2; }
```
`ConstraintConfig{function_version, rate_limit, concurrency, throttle, semaphores}` feeds `CapacityCheckRequest{account_id, env_id, function_id, configuration, constraints}` → `CapacityCheckResponse{available_capacity, limiting_constraints, usage, fairness_reduction, retry_after, exhausted_constraints}` (proto/constraintapi/v1/service.proto:112, proto/constraintapi/v1/service.proto:176, proto/constraintapi/v1/service.proto:184). `CapacityAcquireRequest` adds `idempotency_key, app_id, amount, lease_idempotency_keys, lease_run_ids, current_time, duration, maximum_lifetime, blocking_threshold, source{service, location, run_processing_mode}, request_attempt, request_time` (proto/constraintapi/v1/service.proto:193). `LeaseSource` uses `ConstraintApiLeaseService{NEW_RUNS, EXECUTOR, API, CONSTRAINT_SCAVENGER}` × `ConstraintApiCallerLocation{SCHEDULE, BACKLOG_REFILL, ITEM_LEASE, CHECKPOINT, LEASE_SCAVENGE}` × `ConstraintApiRunProcessingMode{BACKGROUND, DURABLE_ENDPOINT}` (proto/constraintapi/v1/service.proto:51, proto/constraintapi/v1/service.proto:57, proto/constraintapi/v1/service.proto:66). `SemaphoreResponse{applied, capacity}` documents that `applied=false` means idempotent replay and callers should gate side effects on it (proto/constraintapi/v1/service.proto:196). Service block (proto/constraintapi/v1/service.proto:206):
```proto
service ConstraintAPI { rpc Check(...); rpc Acquire(...); rpc ExtendLease(...); rpc Release(...);
  rpc SetSemaphoreCapacity(...); rpc AdjustSemaphoreCapacity(...);
  rpc GetSemaphoreCapacity(...); rpc ReleaseSemaphore(...); }
```

## Debug introspection (`proto/debug/v1/`)
`service Debug` RPC list (proto/debug/v1/service.proto:14):
```proto
GetPartition, GetPartitionStatus, GetQueueItem, GetPause, GetIndex, BlockPeek, BlockDeleted,
CheckConstraints, GetSemaphoreLevel, GetAppSemaphoreLevel, GetFunctionSemaphoreLevel,
SetSemaphoreLevel, SetAppSemaphoreLevel, SetFunctionSemaphoreLevel,
GetBatchInfo, DeleteBatch, RunBatch, GetSingletonInfo, DeleteSingletonLock,
GetDebounceInfo, DeleteDebounce, RunDebounce, DeleteDebounceByID,
GetShadowPartition, GetBacklogs, GetBacklogSize
```
Partitions: `PartitionResponse{id, slug, tenant{account_id, env_id, app_id}, config, queue_shard{name, kind}, crons}` and `PartitionStatusResponse{id, paused, migrate, account_active, account_in_progress, ready, in_progress, active, future, backlogs}` (proto/debug/v1/queue.proto:9, proto/debug/v1/queue.proto:19, proto/debug/v1/queue.proto:33). Items/pauses: `QueueItemRequest{item_id, run_id, queue_shard, account_id, env_id, function_id}`, `PauseRequest{item_id, event_name, workspace_id}`, `BlockInfo{id, length, first_timestamp, last_timestamp, delete_count}` (proto/debug/v1/queue.proto:54, proto/debug/v1/pause.proto:8, proto/debug/v1/pause.proto:22). Backlogs: `ShadowPartitionResponse{partition_id, function_version, lease_id, function_id, env_id, account_id, system_queue_name, backlog_count}`, `BacklogInfo{backlog_id, shadow_partition_id, earliest_function_version, start, concurrency_keys, throttle, item_count}` (proto/debug/v1/queue.proto:73, proto/debug/v1/queue.proto:102). Batch/debounce/singleton triples each follow info/delete/run shape keyed by `function_id` + `batch_key`/`debounce_key`/`singleton_key` defaulting to the function id, carrying ULIDs (`batch_id`, `debounce_id`, `event_id`, `current_run_id`) (proto/debug/v1/batch.proto:8, proto/debug/v1/debounce.proto:8, proto/debug/v1/singleton.proto:8). `constraintapi.proto` wraps capacity checks as `CheckConstraintsResponse{request, response}` and semaphore levels as `SemaphoreLevel{name, key, capacity, usage, remaining}` with account/app/function-scoped get/set requests (proto/debug/v1/constraintapi.proto:8, proto/debug/v1/constraintapi.proto:13).

## Queue, state, runs, events, traces (`proto/queue, state, run, event, trace, sdk_feature_observations/`)
Queue services (proto/queue/v1/consumer.proto:8, proto/queue/v1/producer.proto:6):
```proto
service ConsumerService { rpc Dequeue(DequeueRequest) returns (DequeueResponse) {} }
service ProducerService { rpc Enqueue(...); rpc Requeue(...); rpc RequeueByJobID(...); }
```
`DequeueRequest{shard_name, item, capacity_leased}`; `EnqueueRequest{item, at, opts, return_item}` (only durable-enqueue observers get the finalized item back); `EnqueueOptions{passthrough_job_id, force_queue_shard_name, normalize_from_backlog_id, idempotency_period}` (proto/queue/v1/consumer.proto:12, proto/queue/v1/producer.proto:12, proto/queue/v1/producer.proto:32). `QueueItem` clocks are all millis (`earliest_peek_time, at_ms, wall_time_ms, enqueued_at, refilled_at`) plus `lease_id, generation_id, queue_name, idempotency_period, refilled_from, scavenge_count, capacity_lease{lease_id, issued_at_ms}` (proto/queue/v1/types.proto:7, proto/queue/v1/types.proto:33). `Item`/`Identifier` fan out into `attempt/max_attempts, payload, metadata, run_info, throttle, singleton, custom_concurrency_keys, priority_factor, parallel_mode, parallel_coalesce_key, semaphores` (proto/queue/v1/types.proto:38, proto/queue/v1/types.proto:59).

State `Config` is the durable-run envelope: `function_version, cron_schedule, span_id, batch_id, started_at, event_ids, request_version, idempotency, replay_id, original_run_id, priority_factor, concurrency_keys, force_step_plan, context(Struct), has_ai, semaphores_json, scheduled_at` — `semaphores_json` deliberately avoids a schema change while surviving the state-proxy round-trip (proto/state/v2/state.proto:11, proto/state/v2/state.proto:29). Defer lifecycle uses `DeferStatus{SCHEDULED, AFTER_RUN, ABORTED, REJECTED}` plus `UNKNOWN` (proto/state/v2/state.proto:112). Minimal pause consumption shape is `Pause{id, workspace_id, identifier{run_id, function_id, account_id}, data_key}` with `ConsumePauseOpts{reserved 1; bytes data = 2}` → `{did_consume, has_pending_steps}` (proto/state/v2/state.proto:174, proto/state/v2/state.proto:182, proto/state/v2/state.proto:190).

Runs: `RunSpan` nests children and carries `account/workspace/app/function/run ids, trace/parent/span ids, name, status, attempts, duration_ms, is_root, queued/started/ended_at, output_id, step_op, step_info(oneof sleep/wait/invoke/run/wait_for_signal), step_id, is_userland, userland_span, metadata` (proto/run/v2/run.proto:8). `SpanStatus` mixes OTel codes (`UNKNOWN=0, OK=10, ERORR=20` — sic) with Inngest lifecycle (`SCHEDULED=100, QUEUED=110, RUNNING=200, WAITING=210, COMPLETED=300, FAILED=400, CANCELLED=500, SKIPPED=600`); `SpanStepOp{RUN, INVOKE, SLEEP, WAIT_FOR_EVENT, STEP, STEP_ERROR, NONE, AI_GATEWAY, WAIT_FOR_SIGNAL}` (proto/run/v2/run.proto:54, proto/run/v2/run.proto:70). Companion `span.Span` (package `span`) references `run.v2` kinds and adds `{name, status_code, scope, timestamp, duration_ms, attributes, triggers{internal_id, body}, output, links, events, input}` (proto/run/v2/span.proto:10). Minimal `event.v1.Event{id, name, data, timestamp, version}` with `repeated bytes data` (proto/event/v1/event.proto:7); minimal `trace.v1.Span{span_id, trace_id, parent_span_id, name, start_time, end_time, attributes}` (proto/trace/v1/span.proto:11). SDK telemetry `FeatureObservations{ai_metadata_extraction, extended_traces, send_events}` records OTel setup path/provider/failure and per-feature readiness reasons (e.g. `OTEL_PROVIDER_MISSING`, `DISABLED_BY_USER`, `EVENT_KEY_MISSING`) (proto/sdk_feature_observations/v1/feature_observations.proto:7, proto/sdk_feature_observations/v1/feature_observations.proto:13).

## Codegen, vendored annotations, and generated code
`buf.gen.yaml` matrix:

| File | Plugins (out) |
|---|---|
| `proto/api/v2/buf.gen.yaml` | protoc-gen-go, protoc-gen-go-grpc, protoc-gen-grpc-gateway (`allow_delete_body, reject_body_without_mapping`), protoc-gen-openapiv2 → `docs/openapi/v2` (`allow_delete_body, enable_field_deprecation, json_names_for_fields`), protoc-gen-connect-go, `go run ./tools/protoc-gen-inngest-includes` (strategy: all) (proto/api/v2/buf.gen.yaml:2) |
| `proto/connect/v1`, `proto/constraintapi/v1`, `proto/debug/v1`, `proto/queue/v1`, `proto/state/v2` `buf.gen.yaml` | `go-grpc` only, `out: proto/gen`, `paths=source_relative` (proto/connect/v1/buf.gen.yaml:1, proto/constraintapi/v1/buf.gen.yaml:1, proto/debug/v1/buf.gen.yaml:1, proto/queue/v1/buf.gen.yaml:1, proto/state/v2/buf.gen.yaml:1) |

Vendored annotations under `proto/third_party/`: `google.api.http = 72295728` method extension, `field_behavior = 1052` field extension with 9 `FieldBehavior` values, the full `Http/HttpRule` transcoding spec, `HttpBody{content_type, data, extensions}`, and grpc-gateway openapiv2 `Swagger/Operation/Parameters/Header/Response` schema options (extension id `1042` on file/method/message/enum/service/field) (proto/third_party/google/api/annotations.proto:16, proto/third_party/google/api/field_behavior.proto:16, proto/third_party/google/api/http.proto:29, proto/third_party/google/api/httpbody.proto:16, proto/third_party/protoc-gen-openapiv2/options/annotations.proto:10). Generated Go per service follows four parallel stubs: `.pb.go` (types), `_grpc.pb.go` (`V2_Health_FullMethodName = "/api.v2.V2/Health"`, `V2Client`/`V2Server`/`UnimplementedV2Server`), `connect.go` (`V2HealthProcedure`, `V2Client`/`V2Handler` interfaces), `.gw.go` (`RegisterV2HandlerServer`, `pattern_V2_Health_0`) (proto/gen/api/v2/service_grpc.pb.go:11, proto/proto/gen/api/v2/apiv2connect/service.connect.go:35, proto/proto/gen/api/v2/service.pb.gw.go:46). Hand-written tests pin `WriteSandboxFileData.bytesWritten` as numeric vs `SandboxSnapshot.storedBytes` as string, `CreateSandboxRequest.secrets` as string-array round-trip rejecting maps/strings/numbers, and gateway routing of slash-containing experiment IDs (`A%2FB%20rollout` → `"id":"A/B rollout"`) (proto/gen/api/v2/sandbox_test.go:10, proto/gen/api/v2/sandbox_test.go:18, proto/gen/api/v2/sandbox_test.go:24, proto/gen/api/v2/service_gateway_test.go:18).

Truncated in this chunk (contents not fully visible, claims above avoid them): `proto/api/v2/service.proto` body beyond the first ~5 RPCs; all large `proto/gen/**` files (`apiv2connect/service.connect.go`, `sandbox.pb.go`, `service_grpc.pb.go`, `connect.pb.go`, `constraintapi/service.pb.go`, `debug/*`, `queue/*`, `run/*`, `state/*`, `trace/*`, `sdk_feature_observations/*`, third-party `http/openapiv2` generated files); `proto/third_party/google/api/http.proto` tail; `proto/third_party/protoc-gen-openapiv2/options/openapiv2.proto` beyond `Response.description`. A nested `proto/proto/gen/api/v2/` subtree duplicates an older Health-only `V2` service (single `Health` RPC, `/v2/health`, `HealthResponse{status, timestamp, metadata}`, `ResponseMetadata{fetched_at, cached_until}`) (proto/proto/gen/api/v2/service_grpc.pb.go:5, proto/proto/gen/api/v2/service.pb.go:48, proto/proto/gen/api/v2/service.pb.go:60).

**Covers:** `proto/api/v2/`, `proto/connect/v1/`, `proto/constraintapi/v1/`, `proto/debug/v1/`, `proto/queue/v1/`, `proto/run/v2/`, `proto/state/v2/`, `proto/event/v1/`, `proto/trace/v1/`, `proto/sdk_feature_observations/v1/`, `proto/third_party/`, `proto/gen/`, `proto/proto/gen/`
