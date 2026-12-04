[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# api-contracts
**In one sentence:** api-contracts defines every wire contract — gRPC services and OpenAPI schemas/paths — that workers, operators, ingestors, and REST clients use to talk to the engine.
## Key points
- The legacy `Dispatcher` gRPC service in `api-contracts/dispatcher/dispatcher.proto:15` exposes worker lifecycle RPCs (`Register`, `Listen`/`ListenV2`, `Heartbeat`, `Unsubscribe`) plus task reporting RPCs (`SendStepActionEvent`, `SendBatchActionEvent`, `SendGroupKeyActionEvent`, `PutOverridesData`, `RefreshTimeout`, `ReleaseSlot`, `RestoreEvictedTask`, `UpsertWorkerLabels`, `GetVersion`).
- `WorkerRegisterRequest` in `api-contracts/dispatcher/dispatcher.proto:79` carries `worker_name`, `actions`, `services`, deprecated `slots`, `labels`, `webhook_id`, `runtime_info`, and `slot_config` map, and returns `tenant_id`/`worker_id`/`worker_name` in `api-contracts/dispatcher/dispatcher.proto:107`.
- Task assignment and progress use `AssignedAction` with `action_type` (`START_STEP_RUN`, `CANCEL_STEP_RUN`, `START_GET_GROUP_KEY`, `START_BATCH`) in `api-contracts/dispatcher/dispatcher.proto:135`, reported via `StepActionEvent`/`BatchActionEvent` with `StepActionEventType` (`STARTED`, `COMPLETED`, `FAILED`, `ACKNOWLEDGED`, `CANCELLED`) in `api-contracts/dispatcher/dispatcher.proto:283`.
- Event ingestion is a separate `EventsService` in `api-contracts/events/events.proto:475` with `Push`, `BulkPush`, `ReplaySingleEvent`, `PutLog`, and `PutStreamEvent`, keyed by `PushEventRequest` fields `key`, `payload`, `event_timestamp`, `additional_metadata`, `priority`, `scope` in `api-contracts/events/events.proto:561`.
- V1 durable execution adds `V1Dispatcher.DurableTask` bidirectional streaming plus deprecated `RegisterDurableEvent`/`ListenForDurableEvent` in `api-contracts/v1/dispatcher.proto:58`, with `DurableTaskRequest`/`DurableTaskResponse` oneofs (`register_worker`, `memo`, `trigger_runs`, `wait_for`, `evict_invocation`, `worker_status`, `complete_memo`) in `api-contracts/v1/dispatcher.proto:10991`.
- `OperatorService` in `api-contracts/v1/operator.proto:11079` exposes `Register`, bidirectional `Listen`, `SendStepActionEvent`, and `DurableTask` for out-of-process operators authenticated via `hatchet-operator-id` gRPC metadata, with `OperatorListenRequest` oneof (`start`, `heartbeat`, `actions`, `pause`) in `api-contracts/v1/operator.proto:11180`.
- The REST surface is declared in `api-contracts/openapi/openapi.yaml:5122` (`openapi: 3.1.0`, `title: Hatchet API`, `bearerAuth`/`cookieAuth`) with schema registry `api-contracts/openapi/components/schemas/_index.yaml:586` and per-resource path files under `api-contracts/openapi/paths/` (e.g. `event/event.yaml`, `workflow/workflow.yaml`, `v1/tasks/tasks.yaml`), and V1 task/event/webhook/filter/CEL/otel/stream REST schemas under `api-contracts/openapi/components/schemas/v1/`.
---
## Dispatcher gRPC (legacy worker protocol)
`service Dispatcher` verbatim (`api-contracts/dispatcher/dispatcher.proto:15`):
```proto
service Dispatcher {
    rpc Register(WorkerRegisterRequest) returns (WorkerRegisterResponse) {}
    rpc Listen(WorkerListenRequest) returns (stream AssignedAction) {}
    rpc ListenV2(WorkerListenRequest) returns (stream AssignedAction) {}
    rpc Heartbeat(HeartbeatRequest) returns (HeartbeatResponse) {}
    rpc SubscribeToWorkflowEvents(SubscribeToWorkflowEventsRequest) returns (stream WorkflowEvent) {}
    rpc SubscribeToWorkflowRuns(stream SubscribeToWorkflowRunsRequest) returns (stream WorkflowRunEvent) {}
    rpc SendStepActionEvent(StepActionEvent) returns (ActionEventResponse) {}
    rpc SendBatchActionEvent(BatchActionEvent) returns (ActionEventResponse) {}
    rpc SendGroupKeyActionEvent(GroupKeyActionEvent) returns (ActionEventResponse) {}
    rpc PutOverridesData(OverridesData) returns (OverridesDataResponse) {}
    rpc Unsubscribe(WorkerUnsubscribeRequest) returns (WorkerUnsubscribeResponse) {}
    rpc RefreshTimeout(RefreshTimeoutRequest) returns (RefreshTimeoutResponse) {}
    rpc ReleaseSlot(ReleaseSlotRequest) returns (ReleaseSlotResponse) {}
    rpc RestoreEvictedTask(RestoreEvictedTaskRequest) returns (RestoreEvictedTaskResponse) {}
    rpc UpsertWorkerLabels(UpsertWorkerLabelsRequest) returns (UpsertWorkerLabelsResponse) {}
    rpc GetVersion(GetVersionRequest) returns (GetVersionResponse) {}
}
```
Exact parameter names: `WorkerRegisterRequest { worker_name, actions, services, slots (deprecated: use slot_config), labels, webhook_id, runtime_info, slot_config }` (`api-contracts/dispatcher/dispatcher.proto:79`); `RuntimeInfo { sdk_version, language, language_version, os, extra }` (`api-contracts/dispatcher/dispatcher.proto:71`); `SDKS { UNKNOWN, GO, PYTHON, TYPESCRIPT, RUBY }` (`api-contracts/dispatcher/dispatcher.proto:63`); `ActionType { START_STEP_RUN, CANCEL_STEP_RUN, START_GET_GROUP_KEY, START_BATCH }` (`api-contracts/dispatcher/dispatcher.proto:135`).
`AssignedAction` carries `tenant_id, workflow_run_id, get_group_key_run_id, job_id, job_name, job_run_id, task_id, task_run_external_id, action_id, action_type, action_payload, task_name, retry_count, additional_metadata, child_workflow_index, child_workflow_key, parent_workflow_run_id, priority, workflow_id, workflow_version_id, durable_task_invocation_count, triggering_event_external_id, triggering_event_key, batchId, batchSize, batchIndex, batchStartPayload, batchKey, task_inserted_at` (`api-contracts/dispatcher/dispatcher.proto:142`).

| Event enum | Values |
|---|---|
| `StepActionEventType` (`api-contracts/dispatcher/dispatcher.proto:283`) | `STEP_EVENT_TYPE_UNKNOWN, STARTED, COMPLETED, FAILED, ACKNOWLEDGED, CANCELLED` |
| `GroupKeyActionEventType` (`api-contracts/dispatcher/dispatcher.proto:255`) | `GROUP_KEY_EVENT_TYPE_UNKNOWN, STARTED, COMPLETED, FAILED` |
| `ResourceType` (`api-contracts/dispatcher/dispatcher.proto:386`) | `RESOURCE_TYPE_UNKNOWN, STEP_RUN, WORKFLOW_RUN` |
| `ResourceEventType` (`api-contracts/dispatcher/dispatcher.proto:392`) | `UNKNOWN, STARTED, COMPLETED, FAILED, CANCELLED, TIMED_OUT, STREAM` |

Truncation note: the chunk cuts the tail of `api-contracts/dispatcher/dispatcher.proto` at `OverridesData.task_run_external_id` (chunk line 463, "995 more characters"), so `HeartbeatRequest/Response`, `RefreshTimeout*`, `ReleaseSlot*`, `RestoreEvictedTask*`, `GetVersion*`, and `OverridesDataResponse` bodies are not visible and not claimed here.

## Events ingestion gRPC
`service EventsService` verbatim (`api-contracts/events/events.proto:475`):
```proto
service EventsService {
    rpc Push(PushEventRequest) returns (Event) {}
    rpc BulkPush(BulkPushEventRequest) returns (Events) {}
    rpc ReplaySingleEvent(ReplayEventRequest) returns (Event) {}
    rpc PutLog(PutLogRequest) returns (PutLogResponse) {}
    rpc PutStreamEvent(PutStreamEventRequest) returns (PutStreamEventResponse) {}
}
```
Exact names: `Event { tenant_id, event_id, key, payload, event_timestamp, additional_metadata, scope }` (`api-contracts/events/events.proto:487`); `PutLogRequest { task_run_external_id, created_at, message, level, metadata, task_retry_count }` (`api-contracts/events/events.proto:515`); `PutStreamEventRequest { task_run_external_id, created_at, message (bytes), metadata, event_index }` (`api-contracts/events/events.proto:537`); `ReplayEventRequest { event_id }` (`api-contracts/events/events.proto:580`).

## V1 durable dispatcher
`service V1Dispatcher` verbatim (`api-contracts/v1/dispatcher.proto:10858`):
```proto
service V1Dispatcher {
    rpc DurableTask(stream DurableTaskRequest) returns (stream DurableTaskResponse) {}
    rpc RegisterDurableEvent(RegisterDurableEventRequest) returns (RegisterDurableEventResponse) {}
    rpc ListenForDurableEvent(stream ListenForDurableEventRequest) returns (stream DurableEvent) {}
}
```
Exact names: `DurableTaskRequest oneof { register_worker, memo, trigger_runs, wait_for, evict_invocation, worker_status, complete_memo }` (`api-contracts/v1/dispatcher.proto:10991`); `DurableTaskResponse oneof { register_worker, memo_ack, trigger_runs_ack, wait_for_ack, entry_completed, error, eviction_ack, server_evict }` (`api-contracts/v1/dispatcher.proto:11014`); `DurableEventLogEntryRef { durable_task_external_id, invocation_count, branch_id, node_id }` (`api-contracts/v1/dispatcher.proto:10874`); `DurableTaskErrorType { UNSPECIFIED, NONDETERMINISM }` (`api-contracts/v1/dispatcher.proto:11003`).

## Operator service
`service OperatorService` RPCs verbatim (`api-contracts/v1/operator.proto:11079`): `Register(OperatorRegisterRequest)`, `Listen(stream OperatorListenRequest) returns (stream OperatorListenResponse)`, `SendStepActionEvent(.StepActionEvent)`, `DurableTask(stream DurableTaskRequest) returns (stream DurableTaskResponse)`. Exact names: `OperatorRegisterRequest { name, slot_config, labels, runtime_info, worker_id }` (`api-contracts/v1/operator.proto:11142`); `OperatorRegisterResponse { tenant_id, operator_id, worker_id, resumed }` (`api-contracts/v1/operator.proto:11162`); `OperatorListenRequest oneof { start, heartbeat, actions, pause }` (`api-contracts/v1/operator.proto:11180`); `OperatorActionsDelta { add, remove, sequence }` max 1000 ids (`api-contracts/v1/operator.proto:11207`); `OperatorListenResponse oneof { action (.AssignedAction), ack, pause_ack }` (`api-contracts/v1/operator.proto:11231`); heartbeat every 4s in-stream (`api-contracts/v1/operator.proto:11195`).

## V1 shared condition and trigger
`TaskConditions { parent_override_conditions, sleep_conditions, user_event_conditions }` and `DurableEventListenerConditions { sleep_conditions, user_event_conditions }` (`api-contracts/v1/shared/condition.proto:11300`); `BaseMatchCondition { readable_data_key, action, or_group_id, expression }` with `Action { CREATE, QUEUE, CANCEL, SKIP }` (`api-contracts/v1/shared/condition.proto:11269`); `TriggerWorkflowRequest { name, input, parent_id, parent_task_run_external_id, child_index, child_key, additional_metadata, desired_worker_id, priority, desired_worker_labels }` (`api-contracts/v1/shared/trigger.proto:11357`); `DesiredWorkerLabels { str_value, int_value, required, comparator, weight }` with `WorkerLabelComparator { EQUAL, NOT_EQUAL, GREATER_THAN, GREATER_THAN_OR_EQUAL, LESS_THAN, LESS_THAN_OR_EQUAL }` (`api-contracts/v1/shared/trigger.proto:11321`).

## V1 streams
`service V1Streams` verbatim (`api-contracts/v1/streams.proto:11405`): `Publish(PublishStreamMessageRequest)`, `Subscribe(SubscribeStreamRequest) returns (stream StreamMessage)`, `GetTopicMetadata(GetStreamTopicMetadataRequest)`. Exact names: `PublishStreamMessageRequest { namespace, topic, payload, producer_id, producer_seq, payload_ref }` (`api-contracts/v1/streams.proto:11411`); `StreamMessage { entries, hangup, cursor }`, `StreamEntry { payload, cursor, created_at, payload_ref }` (`api-contracts/v1/streams.proto:11430`); `StreamTopicMetadata { namespace, topic, tenant_id, latest_cursor, message_count, last_published_at }` (`api-contracts/v1/streams.proto:11450`).

## V1 admin workflows and legacy workflows
`service AdminService` verbatim (`api-contracts/v1/workflows.proto:11476`): `PutWorkflow`, `CancelTasks`, `ReplayTasks`, `TriggerWorkflowRun`, `GetRunDetails`, `BranchDurableTask`. Exact names: `CreateWorkflowVersionRequest { name, description, version, event_triggers, cron_triggers, tasks, concurrency (deprecated), cron_input, on_failure_task, sticky, default_priority, concurrency_arr, default_filters, input_json_schema, idempotency }` (`api-contracts/v1/workflows.proto:11561`); `CreateTaskOpts { readable_id, action, timeout, inputs, parents, retries, rate_limits, worker_labels, backoff_factor, backoff_max_seconds, concurrency, conditions, schedule_timeout, is_durable, slot_requests, batch }` (`api-contracts/v1/workflows.proto:11645`); `ConcurrencyLimitStrategy { CANCEL_IN_PROGRESS, DROP_NEWEST (deprecated), QUEUE_NEWEST (deprecated), GROUP_ROUND_ROBIN, CANCEL_NEWEST, CANCEL_QUEUED_EXCEPT_NEWEST, CANCEL_QUEUED_EXCEPT_OLDEST }` (`api-contracts/v1/workflows.proto:11609`); `RunStatus { QUEUED, RUNNING, COMPLETED, FAILED, CANCELLED, EVICTED }` (`api-contracts/v1/workflows.proto:11550`).
`service WorkflowService` verbatim (`api-contracts/workflows/workflows.proto:11713`): `PutWorkflow`, `ScheduleWorkflow`, `TriggerWorkflow`, `BulkTriggerWorkflow`, `PutRateLimit`. Exact names: `CreateWorkflowVersionOpts { name, description, version, event_triggers, cron_triggers, scheduled_triggers, jobs, concurrency, schedule_timeout, cron_input, on_failure_job, sticky, kind, default_priority }` (`api-contracts/workflows/workflows.proto:11737`); `WorkflowKind { FUNCTION, DURABLE, DAG }`, `StickyStrategy { SOFT, HARD }` (`api-contracts/workflows/workflows.proto:11725`); `PutRateLimitRequest { key, limit, duration }` with `RateLimitDuration { SECOND, MINUTE, HOUR, DAY, WEEK, MONTH, YEAR }` (`api-contracts/workflows/workflows.proto:11876`).

## OpenAPI schemas (REST)
Registry `api-contracts/openapi/components/schemas/_index.yaml:586` re-exports every resource (`User`, `Tenant*`, `Event*`, `Workflow*`, `WorkflowRun*`, `Worker*`, `LogLine*`, `RateLimit*`, `SNS*`, `SlackWebhook*`, `WebhookWorker*`, `V1Task*`, `V1Event*`, `V1Filter*`, `V1Webhook*`, etc.). Shared envelope: `APIResourceMeta { id, createdAt, updatedAt }`, `PaginationResponse { current_page, next_page, num_pages }`, `APIError { code, field, description, docs_link }` (`api-contracts/openapi/components/schemas/metadata.yaml:1244`). Representative exact names: `CreateEventRequest { key (required), data (required) }`, `EventOrderByField { createdAt }`, `EventOrderByDirection { asc, desc }` (`api-contracts/openapi/components/schemas/event.yaml:1013`); `TenantMemberRole { OWNER, ADMIN, MEMBER, VIEWER }`, `TenantEnvironment { local, development, production }`, `TenantResource { WORKER, WORKER_SLOT, EVENT, TASK_RUN, CRON, SCHEDULE, INCOMING_WEBHOOK }` (`api-contracts/openapi/components/schemas/tenant.yaml:1564`); `V1TaskStatus { QUEUED, RUNNING, COMPLETED, CANCELLED, FAILED }`, `V1TaskEventType` (24 values incl. `REQUEUED_NO_WORKER … DURABLE_RESTORING`) (`api-contracts/openapi/components/schemas/v1/task.yaml:2626`); `V1WebhookSourceName { GENERIC, GITHUB, STRIPE, SLACK, LINEAR, SVIX }`, `V1WebhookAuthType { BASIC, API_KEY, HMAC }` (`api-contracts/openapi/components/schemas/v1/webhook.yaml:3157`); `FeatureFlagId { tenant-log-workflow-filter-enabled, trace-minimap-enabled, organization-sso-enabled, operator-details-enabled }` (`api-contracts/openapi/components/schemas/v1/feature_flags.yaml:2326`).
Truncation note: the chunk cuts `_index.yaml` tail (chunk line 955, "2688 more characters") and `workflow_run.yaml` schema tail (chunk line 5116, "5010 more characters"), so claims above cover only the visible schema excerpts.

## OpenAPI root and paths
Root `api-contracts/openapi/openapi.yaml:5119` sets `openapi: 3.1.0`, `title: Hatchet API`, `security: bearerAuth + cookieAuth`, `schemas: ./components/schemas/_index.yaml`, and maps paths such as `/api/v1/stable/tasks/{task}`, `/api/v1/stable/tenants/{tenant}/workflow-runs`, `/api/v1/stable/tenants/{tenant}/events`, `/api/v1/stable/tenants/{tenant}/cel/debug`, `/api/v1/users/login`, `/api/v1/tenants`, `/api/v1/tenants/{tenant}/api-tokens`, `/api/v1/workflows/{workflow}/trigger`. Path-file operationIds use exact names: `api-token:create`, `api-token:list`, `api-token:update:revoke` (`api-contracts/openapi/paths/api-tokens/api_tokens.yaml:5381`); `event:list`, `event:create`, `event:create:bulk`, `event:get`, `event-data:get`, `event-key:list`, `event:update:replay`, `event:update:cancel` (`api-contracts/openapi/paths/event/event.yaml:5500`); `tenant:feature-flag:evaluate` with params `tenant`, `featureFlagId`, `isEnabledIfNoPosthog` (`api-contracts/openapi/paths/feature-flags/feature_flags.yaml:5948`).
Truncation note: the chunk truncates `openapi.yaml` tail (chunk line 5378, "181 more characters"), `paths/event/event.yaml` tail (chunk line 5945, "1438 more characters"), `paths/tenant/tenant.yaml` body (chunk line 7377, "13135 more characters"), `paths/user/user.yaml` tail (chunk line 7811, "456 more characters"), `paths/v1/tasks/tasks.yaml` tail (chunk line 9214, "4045 more characters"), `paths/v1/workflow-runs/workflow_run.yaml` body (chunk line 9961, "7939 more characters"), and `paths/workflow/workflow.yaml` body (chunk line 10733, "37582 more characters"); no claims are made about those cut sections.

**Covers:** api-contracts/dispatcher/dispatcher.proto, api-contracts/events/events.proto, api-contracts/v1/dispatcher.proto, api-contracts/v1/operator.proto, api-contracts/v1/shared/condition.proto, api-contracts/v1/shared/trigger.proto, api-contracts/v1/streams.proto, api-contracts/v1/workflows.proto, api-contracts/workflows/workflows.proto, api-contracts/openapi/openapi.yaml, api-contracts/openapi/components/schemas/, api-contracts/openapi/paths/
