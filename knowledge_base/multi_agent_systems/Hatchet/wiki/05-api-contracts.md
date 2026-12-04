[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# api-contracts
**In one sentence:** api-contracts is the single source of truth for every Hatchet API shape — gRPC services for workers/operators/workflows/streams plus the OpenAPI schemas and paths that define the REST surface.

## Key points
- The legacy `Dispatcher` gRPC service defines the full worker lifecycle (`Register`, `Listen`/`ListenV2`, `Heartbeat`, `Unsubscribe`, `SendStepActionEvent`, `SendBatchActionEvent`, `RefreshTimeout`, `ReleaseSlot`, `RestoreEvictedTask`, `UpsertWorkerLabels`, `GetVersion`) in `api-contracts/dispatcher/dispatcher.proto:7-47`.
- `WorkerRegisterRequest` carries `worker_name`, `actions`, `services`, deprecated `slots`, `labels`, `webhook_id`, `runtime_info`, and `slot_config` (slot_type → units) in `api-contracts/dispatcher/dispatcher.proto:71-97`.
- Step lifecycle events use `StepActionEventType` (`STARTED`, `COMPLETED`, `FAILED`, `ACKNOWLEDGED`, `CANCELLED`) with `should_not_retry` and `retry_after_ms`, while `BatchActionEvent` applies one event type uniformly to many `BatchActionEventItem`s in `api-contracts/dispatcher/dispatcher.proto:283-358`.
- The ingest path is a separate `EventsService` (`Push`, `BulkPush`, `ReplaySingleEvent`, `PutLog`, `PutStreamEvent`) with `PushEventRequest` fields `key`, `payload`, `event_timestamp`, `additional_metadata`, `priority`, `scope` in `api-contracts/events/events.proto:9-112`.
- V1 durable execution runs over a bidirectional `V1Dispatcher.DurableTask` stream whose request/response are `oneof` unions (`register_worker`, `memo`, `trigger_runs`, `wait_for`, `evict_invocation`, `worker_status`, `complete_memo`) keyed by monotonically increasing `invocation_count` in `api-contracts/v1/dispatcher.proto:11-98`.
- Out-of-process operators talk to `OperatorService` (`Register`, `Listen`, `SendStepActionEvent`, `DurableTask`) authenticated by `hatchet-operator-id` gRPC metadata, with in-stream heartbeats every 4 seconds, incremental action-set deltas (max 1000 ids, sequenced acks), and stream-scoped pause in `api-contracts/v1/operator.proto:32-208`.
- Workflow administration is split between V1 `AdminService` (`PutWorkflow`, `CancelTasks`, `ReplayTasks`, `TriggerWorkflowRun`, `GetRunDetails`, `BranchDurableTask`) and legacy `WorkflowService` (`PutWorkflow`, `ScheduleWorkflow`, `TriggerWorkflow`, `BulkTriggerWorkflow`, `PutRateLimit`) in `api-contracts/v1/workflows.proto:12-19` and `api-contracts/workflows/workflows.proto:7-13`.
- The REST surface is an OpenAPI 3.1.0 document (`Hatchet API`, `bearerAuth` + `cookieAuth`) whose schemas live in `components/schemas/` (registry `_index.yaml` plus per-domain files) and whose operations live in `paths/` (legacy plus `/api/v1/stable/*`), in `api-contracts/openapi/openapi.yaml:1-24`.

---
## gRPC — dispatcher (legacy worker protocol)
Verbatim service block (`api-contracts/dispatcher/dispatcher.proto:7-47`):

```
service Dispatcher {
    rpc Register(WorkerRegisterRequest) returns (WorkerRegisterResponse) {}
    rpc Listen(WorkerListenRequest) returns (stream AssignedAction) {}
    // ListenV2 is like listen, but implementation does not include heartbeats. This should only used by SDKs
    // against engine version v0.18.1+
    rpc ListenV2(WorkerListenRequest) returns (stream AssignedAction) {}
    // Heartbeat is a method for workers to send heartbeats to the dispatcher
    rpc Heartbeat(HeartbeatRequest) returns (HeartbeatResponse) {}
    rpc SubscribeToWorkflowEvents(SubscribeToWorkflowEventsRequest) returns (stream WorkflowEvent) {}
    rpc SubscribeToWorkflowRuns(stream SubscribeToWorkflowRunsRequest) returns (stream WorkflowRunEvent) {}
    rpc SendStepActionEvent(StepActionEvent) returns (ActionEventResponse) {}
    // SendBatchActionEvent reports a single lifecycle event (STARTED, FAILED, or CANCELLED)
    // for every task in a batch in one call, instead of one SendStepActionEvent call per task.
    rpc SendBatchActionEvent(BatchActionEvent) returns (ActionEventResponse) {}
    rpc SendGroupKeyActionEvent(GroupKeyActionEvent) returns (ActionEventResponse) {}
    rpc PutOverridesData(OverridesData) returns (OverridesDataResponse) {}
    rpc Unsubscribe(WorkerUnsubscribeRequest) returns (WorkerUnsubscribeResponse) {}
    rpc RefreshTimeout(RefreshTimeoutRequest) returns (RefreshTimeoutResponse) {}
    rpc ReleaseSlot(ReleaseSlotRequest) returns (ReleaseSlotResponse) {}
    rpc RestoreEvictedTask(RestoreEvictedTaskRequest) returns (RestoreEvictedTaskResponse) {}
    rpc UpsertWorkerLabels(UpsertWorkerLabelsRequest) returns (UpsertWorkerLabelsResponse) {}
    // GetVersion returns the dispatcher protocol version as a simple integer.
    // SDKs use this to determine feature support (e.g. slot_config registration).
    // Old engines that do not implement this RPC will return UNIMPLEMENTED.
    rpc GetVersion(GetVersionRequest) returns (GetVersionResponse) {}
}
```

Key enums and messages:

| Name | Values / fields |
|---|---|
| `SDKS` (`api-contracts/dispatcher/dispatcher.proto:55-61`) | `UNKNOWN`, `GO`, `PYTHON`, `TYPESCRIPT`, `RUBY` |
| `ActionType` (`api-contracts/dispatcher/dispatcher.proto:127-132`) | `START_STEP_RUN`, `CANCEL_STEP_RUN`, `START_GET_GROUP_KEY`, `START_BATCH` |
| `StepActionEventType` (`api-contracts/dispatcher/dispatcher.proto:283-290`) | `UNKNOWN`, `STARTED`, `COMPLETED`, `FAILED`, `ACKNOWLEDGED`, `CANCELLED` |
| `GroupKeyActionEventType` (`api-contracts/dispatcher/dispatcher.proto:255-260`) | `UNKNOWN`, `STARTED`, `COMPLETED`, `FAILED` |
| `ResourceType` / `ResourceEventType` (`api-contracts/dispatcher/dispatcher.proto:392-406`) | `STEP_RUN`/`WORKFLOW_RUN`; `STARTED`/`COMPLETED`/`FAILED`/`CANCELLED`/`TIMED_OUT`/`STREAM` |

`WorkerRegisterRequest` exact parameters (`api-contracts/dispatcher/dispatcher.proto:71-97`): `worker_name`, `actions[]`, `services[]`, `slots` (deprecated, use `slot_config`), `labels` (`map<string, WorkerLabels>` with `str_value`/`int_value`), `webhook_id`, `runtime_info` (`sdk_version`, `language`, `language_version`, `os`, `extra`), `slot_config` (`map<string, int32>`). `StepActionEvent` adds `retry_count`, `should_not_retry`, `retry_after_ms` (`api-contracts/dispatcher/dispatcher.proto:292-327`); `BatchActionEventItem` carries per-task `task_run_external_id`, `event_payload`, `retry_count`, `should_not_retry`, `retry_after_ms` (`api-contracts/dispatcher/dispatcher.proto:329-366`). `AssignedAction` fans out `tenant_id`, `workflow_run_id`, `job_id`/`job_name`/`job_run_id`, `task_id`, `task_run_external_id`, `action_id`, `action_type`, `action_payload`, `task_name`, `retry_count`, `additional_metadata`, child-workflow fields, `priority`, `workflow_id`/`workflow_version_id`, `durable_task_invocation_count`, triggering-event fields, batch fields (`batchId`, `batchSize`, `batchIndex`, `batchStartPayload`, `batchKey`), and `task_inserted_at` (`api-contracts/dispatcher/dispatcher.proto:134-221`).

## gRPC — events ingestion
Verbatim service block (`api-contracts/events/events.proto:9-19`):

```
service EventsService {
    rpc Push(PushEventRequest) returns (Event) {}
    rpc BulkPush(BulkPushEventRequest) returns (Events) {}
    rpc ReplaySingleEvent(ReplayEventRequest) returns (Event) {}
    rpc PutLog(PutLogRequest) returns (PutLogResponse) {}
    rpc PutStreamEvent(PutStreamEventRequest) returns (PutStreamEventResponse) {}
}
```

`PushEventRequest` exact parameters (`api-contracts/events/events.proto:95-112`): `key`, `payload`, `event_timestamp`, `additional_metadata`, `priority`, `scope` (scope subsets candidate filters at evaluation time). `Event` echoes those plus `tenant_id`, `event_id` (`api-contracts/events/events.proto:21-43`). `PutLogRequest`: `task_run_external_id`, `created_at`, `message`, `level`, `metadata`, `task_retry_count` (`api-contracts/events/events.proto:49-67`). `PutStreamEventRequest`: `task_run_external_id`, `created_at`, `message` (bytes), `metadata`, `event_index` (`api-contracts/events/events.proto:71-85`).

## gRPC — v1 dispatcher, operator, shared, streams
`V1Dispatcher` (`api-contracts/v1/dispatcher.proto:11-17`):

```
service V1Dispatcher {
    rpc DurableTask(stream DurableTaskRequest) returns (stream DurableTaskResponse) {}
    // NOTE: deprecated after DurableEventLog is implemented
    rpc RegisterDurableEvent(RegisterDurableEventRequest) returns (RegisterDurableEventResponse) {}
    rpc ListenForDurableEvent(stream ListenForDurableEventRequest) returns (stream DurableEvent) {}
}
```

`DurableTaskRequest` is a `oneof` of `register_worker`, `memo`, `trigger_runs`, `wait_for`, `evict_invocation`, `worker_status`, `complete_memo` (`api-contracts/v1/dispatcher.proto:144-154`); `DurableTaskResponse` is a `oneof` of `register_worker`, `memo_ack`, `trigger_runs_ack`, `wait_for_ack`, `entry_completed`, `error`, `eviction_ack`, `server_evict` (`api-contracts/v1/dispatcher.proto:167-178`). Every memo/trigger/wait request carries `invocation_count`, documented as "a monotonically increasing count that uniquely identifies an attempt at running a durable task" to prevent duplicate-execution races (`api-contracts/v1/dispatcher.proto:100-135`).

`OperatorService` (`api-contracts/v1/operator.proto:32-92`): `Register`, bidirectional `Listen`, `SendStepActionEvent` (same semantics as dispatcher's), `DurableTask` (identical to `V1Dispatcher.DurableTask`). Identity: operator row upserted by `(tenant, name, kind = GRPC)`; every post-`Register` RPC must carry `hatchet-operator-id` gRPC metadata or fail with `InvalidArgument`/`PermissionDenied` (`api-contracts/v1/operator.proto:16-31`). `OperatorRegisterRequest` exact parameters (`api-contracts/v1/operator.proto:94-113`): `name`, `slot_config` (defaults to `{"default": 100}` when empty), `labels`, `runtime_info`, `worker_id` (resume hint); response returns `tenant_id`, `operator_id`, `worker_id`, `resumed` (`api-contracts/v1/operator.proto:115-129`). `Listen` protocol (`api-contracts/v1/operator.proto:41-79`): first message must be `start` (30 s deadline); heartbeats every 4 s in-stream (unlike SDK out-of-stream heartbeats, `api-contracts/v1/operator.proto:148-155`); action deltas applied incrementally, max 1000 ids, sequenced acks (`OperatorActionsAck.sequence`, `api-contracts/v1/operator.proto:160-174,198-202`); stream-scoped pause with `OperatorPauseAck` (`api-contracts/v1/operator.proto:176-182,204-208`).

Shared protos: `condition.proto` defines `Action` (`CREATE`, `QUEUE`, `CANCEL`, `SKIP`), `BaseMatchCondition` (`readable_data_key`, `action`, `or_group_id`, `expression`), `ParentOverrideMatchCondition`/`SleepMatchCondition`/`UserEventMatchCondition` (with `sleep_for`, `user_event_key`, `event_scope`, `consider_events_since`), `TaskConditions`, and `DurableEventListenerConditions` (`api-contracts/v1/shared/condition.proto:9-50`). `trigger.proto` defines `WorkerLabelComparator` (`EQUAL`, `NOT_EQUAL`, `GREATER_THAN`, `GREATER_THAN_OR_EQUAL`, `LESS_THAN`, `LESS_THAN_OR_EQUAL`), `DesiredWorkerLabels` (`str_value`, `int_value`, `required` default false, `comparator` default `EQUAL`, `weight` default 100), and `TriggerWorkflowRequest` (`name`, `input`, `parent_id`, `parent_task_run_external_id`, `child_index`, `child_key`, `additional_metadata`, `desired_worker_id`, `priority`, `desired_worker_labels`) (`api-contracts/v1/shared/trigger.proto:8-78`).

`V1Streams` (`api-contracts/v1/streams.proto:9-13`): `Publish`, `Subscribe`, `GetTopicMetadata`. `PublishStreamMessageRequest`: `namespace`, `topic`, `payload`, `producer_id`, `producer_seq`, `payload_ref` (for payloads too large for one gRPC message); `StreamMessage`: `entries[]`, `hangup`, `cursor`; `StreamEntry`: `payload`, `cursor`, `created_at`, `payload_ref` (`api-contracts/v1/streams.proto:15-47`).

## gRPC — v1 workflows (admin) and legacy workflows
`AdminService` (`api-contracts/v1/workflows.proto:12-19`):

```
service AdminService {
    rpc PutWorkflow(CreateWorkflowVersionRequest) returns (CreateWorkflowVersionResponse);
    rpc CancelTasks(CancelTasksRequest) returns (CancelTasksResponse);
    rpc ReplayTasks(ReplayTasksRequest) returns (ReplayTasksResponse);
    rpc TriggerWorkflowRun(TriggerWorkflowRunRequest) returns (TriggerWorkflowRunResponse);
    rpc GetRunDetails(GetRunDetailsRequest) returns (GetRunDetailsResponse);
    rpc BranchDurableTask(BranchDurableTaskRequest) returns (BranchDurableTaskResponse);
}
```

`CreateWorkflowVersionRequest` exact parameters (`api-contracts/v1/workflows.proto:97-116`): `name` (required), `description`, `version`, `event_triggers[]`, `cron_triggers[]`, `tasks[]` (required), `concurrency` (deprecated, use `concurrency_arr`), `cron_input`, `on_failure_task`, `sticky` (`SOFT`/`HARD`), `default_priority`, `concurrency_arr[]`, `default_filters[]`, `input_json_schema`, `idempotency`. `CreateTaskOpts` (`api-contracts/v1/workflows.proto:181-198`): `readable_id`, `action`, `timeout`, `inputs`, `parents[]`, `retries`, `rate_limits[]`, `worker_labels`, `backoff_factor`, `backoff_max_seconds`, `concurrency[]`, `conditions`, `schedule_timeout`, `is_durable`, `slot_requests`, `batch` (`TaskBatchConfig`: `batch_max_size`, `batch_max_interval_ms`, `batch_group_key`, `batch_group_max_runs`, `broadcast_output`). Enums: `RunStatus` `QUEUED`/`RUNNING`/`COMPLETED`/`FAILED`/`CANCELLED`/`EVICTED` (`api-contracts/v1/workflows.proto:86-94`); `ConcurrencyLimitStrategy` `CANCEL_IN_PROGRESS`/`DROP_NEWEST`(deprecated)/`QUEUE_NEWEST`(deprecated)/`GROUP_ROUND_ROBIN`/`CANCEL_NEWEST`/`CANCEL_QUEUED_EXCEPT_NEWEST`/`CANCEL_QUEUED_EXCEPT_OLDEST` (`api-contracts/v1/workflows.proto:145-153`); `RateLimitDuration` `SECOND`…`YEAR` (`api-contracts/v1/workflows.proto:76-84`).

Legacy `WorkflowService` (`api-contracts/workflows/workflows.proto:7-13`): `PutWorkflow`, `ScheduleWorkflow`, `TriggerWorkflow`, `BulkTriggerWorkflow`, `PutRateLimit`. `CreateWorkflowVersionOpts`: `name`, `description`, `version`, `event_triggers[]`, `cron_triggers[]`, `scheduled_triggers[]`, `jobs[]`, `concurrency`, `schedule_timeout`, `cron_input`, `on_failure_job`, `sticky`, `kind` (`FUNCTION`/`DURABLE`/`DAG`), `default_priority` (`api-contracts/workflows/workflows.proto:31-47`). `PutRateLimitRequest`: `key`, `limit`, `duration` (`api-contracts/workflows/workflows.proto:180-189`).

## OpenAPI — schema registry and domain schemas
`openapi.yaml` declares `openapi: 3.1.0`, title `Hatchet API`, empty server URL, global `bearerAuth` + `cookieAuth` security, `components.schemas: $ref: ./components/schemas/_index.yaml`, and a `paths:` table mapping each route to a file in `paths/` (`api-contracts/openapi/openapi.yaml:1-24`). `_index.yaml` is purely a `$ref` registry re-exporting every domain schema (metadata, user, tenant, event, workflow, workflow_run, worker, api_tokens, logs, sns, slack, webhook_worker, rate_limits, v1/*) (`api-contracts/openapi/components/schemas/_index.yaml:1-180`).

Selected domain schemas (all fully shown in chunk except `_index.yaml` tail and `workflow_run.yaml` tail — see truncation note):

| File | Notable schemas |
|---|---|
| `api_tokens.yaml:1-51` | `APIToken` (`metadata`, `name` max 255, `expiresAt`); `CreateAPITokenRequest` (`name` required, `expiresIn` duration `omitnil,duration`); `CreateAPITokenResponse.token`; `ListAPITokensResponse` (`pagination` + `rows[]`) |
| `event.yaml:1-170` | `Event` (`metadata`, `key`, `tenantId` required); `CreateEventRequest` (`key` + `data` required, `additionalMetadata`, `priority`, `scope`); `BulkCreateEventRequest.events[]`; `ReplayEventRequest`/`CancelEventRequest` (`eventIds[]` uuid 36); `EventOrderByField: createdAt`, direction `asc`/`desc` |
| `metadata.yaml:1-166` | `APIMeta` flags `allowSignup`, `allowInvites`, `allowCreateTenant`, `allowChangePassword`, `observabilityEnabled`, `prometheusServerEnabled`, `authDisabled`(+`authDisabledToken`), `embedded`, `pylonAppId`, `posthog`; `APIError` (`code`, `field`, `description`, `docs_link`); `APIResourceMeta` (`id`, `createdAt`, `updatedAt`); `PaginationResponse` (`current_page`, `next_page`, `num_pages`) |
| `tenant.yaml:1-472` | `Tenant` (`name`, `slug`, `version: V0`/`V1`, `environment: local`/`development`/`production`); `TenantMemberRole: OWNER`/`ADMIN`/`MEMBER`/`VIEWER` with `canViewPayloads`; `TenantResource: WORKER`/`WORKER_SLOT`/`EVENT`/`TASK_RUN`/`CRON`/`SCHEDULE`/`INCOMING_WEBHOOK`; `QueueMetrics` (`numQueued`, `numRunning`, `numPending`); invites, alert-email-groups, queue metrics, task stats |
| `user.yaml:1-132` | `User` (`metadata`, `email`, `emailVerified` required), login/register/change-password with `required,email` / `required,password` validators, `AcceptInviteRequest`/`RejectInviteRequest` (`invite` uuid) |
| `v1/task.yaml:1-537` | `V1TaskStatus: QUEUED`/`RUNNING`/`COMPLETED`/`CANCELLED`/`FAILED`; `V1TaskEventType` 26 values (`REQUEUED_NO_WORKER`…`DURABLE_RESTORING`); `V1TaskSummary` (status, input/output `x-payload`, `isDurable`, `isEvicted`, `payloadsRestricted`); `V1CancelTaskRequest`/`V1ReplayTaskRequest` (`externalIds[]` + `filter`); `V1TaskTiming` waterfall fields |
| `v1/workflow_run.yaml:1-302` | `V1TriggerWorkflowRunRequest` (`workflowName` + `input` required, `additionalMetadata`, `priority`, `return_only_id`); `V1DurableEventLogKind: RUN`/`WAIT_FOR`/`MEMO`; `V1DurableWaitConditionKind: SLEEP`/`USER_EVENT`/`CHILD_WORKFLOW`; `V1BranchDurableTaskRequest/Response` (`taskExternalId`, `nodeId`, `branchId`) |
| `v1/webhook.yaml:1-235` | `V1WebhookAuthType: BASIC`/`API_KEY`/`HMAC`; `V1WebhookSourceName: GENERIC`/`GITHUB`/`STRIPE`/`SLACK`/`LINEAR`/`SVIX`; `V1CreateWebhookRequest` is `oneOf` Basic/APIKey/HMAC over a base (`name`, `sourceName`, `eventKeyExpression`, `scopeExpression`, `staticPayload`, `returnEventAsResponsePayload`) |
| `v1/filter.yaml:1-80` | `V1Filter` (`tenantId`, `workflowId`, `scope`, `expression`, `payload`, `isDeclarative`); `V1CreateFilterRequest` (`workflowId`, `scope`, `expression`) |
| `v1/event.yaml:1-102` | `V1Event` (adds `payload` `x-payload`, `scope`, `seenAt`, `triggeredRuns[]`, `triggeringWebhookName`, `payloadsRestricted`) |
| `v1/logs.yaml:1-89`, `v1/otel.yaml:1-83` | `V1LogLine` (`message`/`metadata` `x-payload`, `taskExternalId`, `retryCount`, `attempt`, `level`); `OtelSpan` (`traceId`, `spanId`, `spanName`, `spanKind`, `serviceName`, `statusCode`, `durationNs`, `retryCount`), `OtelSpanKind` 6 values, `OtelStatusCode: UNSET`/`OK`/`ERROR` |
| `v1/cel.yaml:1-40`, `v1/feature_flags.yaml:1-19`, `v1/streams.yaml:1-9` | `V1CELDebugRequest` (`expression` + `input` required, `filterPayload`, `additionalMetadata`); `FeatureFlagId`: `tenant-log-workflow-filter-enabled`, `trace-minimap-enabled`, `organization-sso-enabled`, `operator-details-enabled`; `V1StreamPayloadRef.ref` |
| `worker.yaml:1-230` | `WorkerType: SELFHOSTED`/`MANAGED`/`WEBHOOK`; `WorkerStatus: ACTIVE`/`INACTIVE`/`PAUSED`; `Worker` (`actions[]`, `registeredWorkflows[]`, `slots[]`, `recentStepRuns[]`, `slotConfig`, `dispatcherId`, `labels[]`, `webhookUrl`/`webhookId`, `runtimeInfo`, `operatorId`, `evictedDurableTaskCount`); `WorkerRuntimeSDKs: GOLANG`/`PYTHON`/`TYPESCRIPT`/`RUBY` |
| `workflow.yaml:1-401` | `Workflow`/`WorkflowVersion`/`Job`/`Step` (`readableId`, `action`, `slotRequests`, `parents[]`/`children[]`, `isDurable`); `ConcurrencyLimitStrategy: CANCEL_IN_PROGRESS`/`DROP_NEWEST`/`QUEUE_NEWEST`/`GROUP_ROUND_ROBIN`; `PauseWorkflowRequest` is `oneOf` pause (`action: pause` + queue behaviors + queue TTL duration) / unpause |
| `logs.yaml`, `rate_limits.yaml`, `slack.yaml`, `sns.yaml`, `webhook_worker.yaml` | `LogLine` levels `DEBUG`/`INFO`/`WARN`/`ERROR`; `RateLimit` (`key`, `tenantId`, `limitValue`, `value`, `window`, `lastRefill`); `SlackWebhook` (team/channel); `SNSIntegration` (`topicArn`, `ingestUrl`); `WebhookWorker` (`name`, `url`, `secret` min 32) |

## OpenAPI — paths (operations)
Every operation carries `operationId`, `x-resources`, `x-payloads`, and standard `200`/`400`/`403` (+`429` on creates) responses referencing `#/APIErrors`. Representative routes:

| Group | Operations |
|---|---|
| `api-tokens` (`paths/api-tokens/api_tokens.yaml:1-115`) | `api-token:create` (POST tenant), `api-token:list` (GET tenant), `api-token:update:revoke` (POST, 204) |
| `event` (`paths/event/event.yaml:1-494`) | `event:list` (filters `keys`, `workflows`, `statuses`, `search`, `orderByField/Direction`, `additionalMetadata`, `eventIds`), `event:create`, `event:create:bulk`, `event:get`, `event-data:get[_-with-tenant]` (`x-payloads: true`), `event-key:list`, `event:update:replay`, `event:update:cancel` |
| `feature-flags` (`paths/feature-flags/feature_flags.yaml:1-57`) | `tenant:feature-flag:evaluate` (path `tenant` + query `featureFlagId` + `isEnabledIfNoPosthog`) |
| `info` / `metadata` / `monitoring` | `info:get:version` (auth-optional); `readiness:get`, `liveness:get`, `metadata:get`, `cloudMetadata::get`, `metadata:list:integrations`; `monitoring:post:runProbe` (triggers a probe workflow per tenant) |
| `ingestors` (`paths/ingestors/ingestors.yaml:1-181`) | `sns:update` (POST `tenant`+`event`, auth-free GitHub/SNS webhook), `sns:list`, `sns:create` (`topicArn`), `sns:delete` (204) |
| `rate-limits`, `slack`, `step-run`, `tenant`, `user`, `worker`, `webhook-worker`, `workflow`, `workflow-run` | list/get/delete per tenant with `offset`/`limit`/`search`/`orderBy` conventions; tenant members/invites/alerting-email-groups/resource-policy/queue-metrics; user login/oauth/logout/memberships/invites; worker pause; step-run rerun/cancel/schema/events/archives |
| `v1/*` (`paths/v1/...`) | stable task, log, workflow-run, event, filter, webhook, CEL-debug, trace, and stream-payload endpoints under `/api/v1/stable/...` |

Truncation note: the chunk truncates the tails of `api-contracts/dispatcher/dispatcher.proto` (after `StepRunResult.task_nam`), `openapi/components/schemas/_index.yaml` (after `V1TaskStatus`), `openapi/components/schemas/workflow_run.yaml` (after `StepRun.timeoutAt`), `openapi/openapi.yaml` (after `/api`), `openapi/paths/event/event.yaml` (mid cancel-events), `openapi/paths/tenant/tenant.yaml`, `openapi/paths/user/user.yaml`, `openapi/paths/v1/tasks/tasks.yaml`, `openapi/paths/v1/workflow-runs/workflow_run.yaml`, and `openapi/paths/workflow/workflow.yaml`; claims above cover only the visible portions.

**Covers:** `api-contracts/dispatcher/dispatcher.proto`, `api-contracts/events/events.proto`, `api-contracts/v1/dispatcher.proto`, `api-contracts/v1/operator.proto`, `api-contracts/v1/shared/condition.proto`, `api-contracts/v1/shared/trigger.proto`, `api-contracts/v1/streams.proto`, `api-contracts/v1/workflows.proto`, `api-contracts/workflows/workflows.proto`, `api-contracts/openapi/openapi.yaml`, `api-contracts/openapi/components/schemas/` (`_index`, `api_tokens`, `event`, `logs`, `metadata`, `rate_limits`, `slack`, `sns`, `tenant`, `user`, `v1/cel`, `v1/event`, `v1/feature_flags`, `v1/filter`, `v1/logs`, `v1/otel`, `v1/streams`, `v1/task`, `v1/webhook`, `v1/workflow_run`, `webhook_worker`, `worker`, `workflow`, `workflow_run`), `api-contracts/openapi/paths/` (`api-tokens`, `event`, `feature-flags`, `info`, `ingestors`, `metadata`, `monitoring`, `rate-limits`, `slack`, `step-run`, `tenant`, `user`, `v1/cel`, `v1/events`, `v1/filters`, `v1/logs`, `v1/observability`, `v1/streams`, `v1/tasks`, `v1/webhooks`, `v1/workflow-runs`, `webhook-worker`, `worker`, `workflow`, `workflow-run`)
