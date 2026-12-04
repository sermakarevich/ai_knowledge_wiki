[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# gRPC transport, client/server and hooks
**In one sentence:** The `grpc` / `grpc-client` / `grpc-server` modules expose Conductor's workflow, task, metadata and event APIs over Protocol Buffers/gRPC with a POJO↔proto mapper, blocking-stub clients and Spring-wired server services, plus a Spotless pre-commit hook.
## Key points
- The `grpc` module generates Java/gRPC stubs from `.proto` files with pinned `protoc:3.25.5` and `protoc-gen-grpc-java:${revGrpc}`, depending on `conductor-common`, `grpc-protobuf/stub/xds` and Jackson (`grpc/build.gradle:38-50`).
- `ProtoMapper extends AbstractProtoMapper` is the singleton (`ProtoMapper.INSTANCE`) that converts POJOs↔protos, with custom `Value`/`Any`/`WorkflowTask` handling including `NO_RETRY_VALUE = -1` for null `retryCount` (`grpc-client/src/main/java/com/netflix/conductor/client/grpc/ClientBase.java:2028`, `grpc/src/main/java/com/netflix/conductor/grpc/ProtoMapper.java:418-419`).
- Four gRPC services are defined: `EventService`, `MetadataService`, `TaskService`, `WorkflowService`, plus a shared `search.Request{start,size,sort,free_text,query}` message (`grpc/src/main/proto/grpc/event_service.proto:576`, `grpc/src/main/proto/grpc/metadata_service.proto:632`, `grpc/src/main/proto/grpc/task_service.proto:748`, `grpc/src/main/proto/grpc/workflow_service.proto:887`).
- `grpc-client` provides blocking-stub wrappers `EventClient`, `MetadataClient`, `TaskClient`, `WorkflowClient` extending `ClientBase` (plaintext `ManagedChannel`, 5s `shutdown`, nullable search-request builder) over `grpc-netty` (`grpc-client/src/main/java/com/netflix/conductor/client/grpc/ClientBase.java:2032-2057`).
- `grpc-server` runs a `ServerBuilder.forPort(port)` with injected `List<BindableService>`, started `@PostConstruct` and stopped `@PreDestroy`, enabled only when `conductor.grpc-server.enabled=true` with optional `ProtoReflectionService` (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/GRPCServer.java:3372-3390`, `grpc-server/src/main/java/com/netflix/conductor/grpc/server/GrpcConfiguration.java:3468-3481`).
- Server services (`EventServiceImpl`, `MetadataServiceImpl`, `TaskServiceImpl`, `WorkflowServiceImpl`, `HealthServiceImpl`) delegate to `MetadataService`/`TaskService`/`ExecutionService`/`WorkflowService`, translate missing entities to `Status.NOT_FOUND` and internal failures via `GRPCHelper` (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/service/MetadataServiceImpl.java:3874-3889`, `grpc-server/src/main/java/com/netflix/conductor/grpc/server/service/GRPCHelper.java:3677-3680`).
- `GRPCHelper` maps proto3 missing-value rules (`""`→`null`, `0`→`null`/default) via `optional`/`optionalOr` overloads and caps polling/search (`POLL_TIMEOUT_MS=100`, `MAX_POLL_TIMEOUT_MS=5000`, `workflow.max.search.size:5000`) (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/service/GRPCHelper.java:3696-3742`, `grpc-server/src/main/java/com/netflix/conductor/grpc/server/service/TaskServiceImpl.java:3991-4005`).
- `hooks/pre-commit` runs `./gradlew spotlessApply` and re-adds cached files touched by Spotless (`hooks/pre-commit:5270-5274`).
---
## grpc proto models (`grpc/src/main/proto/model/`)
Model protos in `package conductor.proto` map 1:1 to `conductor-common` POJOs; dynamic payloads use `map<string, google.protobuf.Value>` and `google.protobuf.Any`:

```proto
message Task {
    enum Status { IN_PROGRESS=0; CANCELED=1; FAILED=2; FAILED_WITH_TERMINAL_ERROR=3;
      COMPLETED=4; COMPLETED_WITH_ERRORS=5; SCHEDULED=6; TIMED_OUT=7; SKIPPED=8; }
    string task_type = 1;
    Task.Status status = 2;
    map<string, google.protobuf.Value> input_data = 3;
    // ...
    google.protobuf.Any input_message = 29;
    google.protobuf.Any output_message = 30;
}
```
(`grpc/src/main/proto/model/task.proto:1422-1479`).

Other models (`grpc/src/main/proto/model/cacheconfig.proto:1063`, `grpc/src/main/proto/model/dynamicforkjointask.proto:1081`, `grpc/src/main/proto/model/eventexecution.proto:1120`, `grpc/src/main/proto/model/eventhandler.proto:1151`, `grpc/src/main/proto/model/taskdef.proto:1494`, `grpc/src/main/proto/model/workflow.proto:1660`, `grpc/src/main/proto/model/workflowdef.proto:1710`, `grpc/src/main/proto/model/workflowtask.proto:1815`):

| Proto file | Message | Notable fields |
|---|---|---|
| `model/eventhandler.proto` | `EventHandler.Action` | `Type{START_WORKFLOW=0; COMPLETE_TASK=1; FAIL_TASK=2; TERMINATE_WORKFLOW=3; UPDATE_WORKFLOW_VARIABLES=4; START_AGENT=5}`, `start_workflow=2`, `complete_task=3`, `fail_task=4`, `expand_inline_json=5`, `terminate_workflow=6`, `update_workflow_variables=7`, `start_agent=8` |
| `model/workflowtask.proto` | `WorkflowTask` | `decision_cases=9`, `fork_tasks=13`, `sub_workflow_param=15`, `retry_count=26`, `join_mode=34`, nested `WorkflowTaskList{tasks=1}` |
| `model/taskdef.proto` | `TaskDef` | `TimeoutPolicy{RETRY=0;TIME_OUT_WF=1;ALERT_ONLY=2}`, `RetryLogic{FIXED=0;EXPONENTIAL_BACKOFF=1;LINEAR_BACKOFF=2}` |
| `model/startworkflowrequest.proto` | `StartWorkflowRequest` | `name=1`, `version=2`, `correlation_id=3`, `input=4`, `task_to_domain=5`, `workflow_def=6`, `external_input_payload_storage_path=7`, `priority=8`, `created_by=9` |
| `model/taskresult.proto` | `TaskResult` | `Status{IN_PROGRESS=0;FAILED=1;FAILED_WITH_TERMINAL_ERROR=2;COMPLETED=3;CANCELED=4}`, `output_message=8`, `extend_lease=13`, `supports_cancellation=14` |

## grpc service protos (`grpc/src/main/proto/grpc/`)
```proto
service EventService {
    rpc AddEventHandler(AddEventHandlerRequest) returns (AddEventHandlerResponse);
    rpc UpdateEventHandler(UpdateEventHandlerRequest) returns (UpdateEventHandlerResponse);
    rpc RemoveEventHandler(RemoveEventHandlerRequest) returns (RemoveEventHandlerResponse);
    rpc GetEventHandlers(GetEventHandlersRequest) returns (stream conductor.proto.EventHandler);
    rpc GetEventHandlersForEvent(GetEventHandlersForEventRequest) returns (stream conductor.proto.EventHandler);
}
```
(`grpc/src/main/proto/grpc/event_service.proto:576-591`).

```proto
service MetadataService {
    rpc CreateWorkflow(CreateWorkflowRequest) returns (CreateWorkflowResponse);
    rpc ValidateWorkflow(ValidateWorkflowRequest) returns (ValidateWorkflowResponse);
    rpc UpdateWorkflows(UpdateWorkflowsRequest) returns (UpdateWorkflowsResponse);
    rpc GetWorkflow(GetWorkflowRequest) returns (GetWorkflowResponse);
    rpc CreateTasks(CreateTasksRequest) returns (CreateTasksResponse);
    rpc UpdateTask(UpdateTaskRequest) returns (UpdateTaskResponse);
    rpc GetTask(GetTaskRequest) returns (GetTaskResponse);
    rpc DeleteTask(DeleteTaskRequest) returns (DeleteTaskResponse);
}
```
(`grpc/src/main/proto/grpc/metadata_service.proto:632-656`).

`TaskService` RPCs (`grpc/src/main/proto/grpc/task_service.proto:748-781`): `Poll`, `BatchPoll→stream Task`, `UpdateTask`, `AddLog`, `GetTaskLogs`, `GetTask`, `GetQueueSizesForTasks`, `GetQueueInfo`, `GetQueueAllInfo`, `Search`, `SearchV2`; `WorkflowService` RPCs (`grpc/src/main/proto/grpc/workflow_service.proto:887-937`): `StartWorkflow`, `GetWorkflows`, `GetWorkflowStatus`, `RemoveWorkflow(workflod_id)`, `GetRunningWorkflows`, `DecideWorkflow`, `PauseWorkflow`, `ResumeWorkflow`, `SkipTaskFromWorkflow`, `RerunWorkflow`, `RestartWorkflow`, `RetryWorkflow`, `ResetWorkflowCallbacks`, `TerminateWorkflow`, `Search/SearchByTasks/SearchV2/SearchByTasksV2`.

## ProtoMapper (`grpc/src/main/java/com/netflix/conductor/grpc/`)
`AbstractProtoMapper` (generated by `com.netflix.conductor.annotationsprocessor.protogen`, `grpc/src/main/java/com/netflix/conductor/grpc/AbstractProtoMapper.java:175`) holds `toProto`/`fromProto` per model plus enum switches (e.g. `EventExecution.Status IN_PROGRESS/COMPLETED/FAILED/SKIPPED`, `grpc/src/main/java/com/netflix/conductor/grpc/AbstractProtoMapper.java:286-308`).

`ProtoMapper` custom logic (`grpc/src/main/java/com/netflix/conductor/grpc/ProtoMapper.java:417-561`):
```java
public static final ProtoMapper INSTANCE = new ProtoMapper();
private static final int NO_RETRY_VALUE = -1;
public Value toProto(Object val) { // null→NullValue, Boolean→bool, Double→number,
    // String→string, Map→Struct, List→ListValue; else ClassCastException
}
public Object fromProto(Value any) { // KIND_CASE switch: NULL/BOOL/NUMBER/STRING/STRUCT/LIST
}
public WorkflowTaskPb.WorkflowTask toProto(final WorkflowTask from) {
    // super.toProto then: if (from.getRetryCount() == null) to.setRetryCount(NO_RETRY_VALUE);
}
```
`Any` passes through unchanged (`toProto(Any in){return in;}`, `grpc/src/main/java/com/netflix/conductor/grpc/ProtoMapper.java:553-560`). Tests pin `null→-1`, unset proto `retryCount(0)→0`, `-1→null`, and metadata round-trip (`grpc/src/test/java/com/netflix/conductor/grpc/TestProtoMapper.java:1891-1945`).

## grpc-client (`grpc-client/src/main/java/com/netflix/conductor/client/grpc/`)
`ClientBase` (`grpc-client/src/main/java/com/netflix/conductor/client/grpc/ClientBase.java:2025-2058`):
```java
public ClientBase(String address, int port) {
    this(ManagedChannelBuilder.forAddress(address, port).usePlaintext());
}
public void shutdown() throws InterruptedException {
    channel.shutdown().awaitTermination(5, TimeUnit.SECONDS);
}
SearchPb.Request createSearchRequest(@Nullable Integer start, @Nullable Integer size,
    @Nullable String sort, @Nullable String freeText, @Nullable String query)
```
`EventClient` (`grpc-client/src/main/java/com/netflix/conductor/client/grpc/EventClient.java:2091-2157`): `registerEventHandler`, `updateEventHandler`, `getEventHandlers(String event, boolean activeOnly)→Iterator<EventHandler>`, `unregisterEventHandler(String name)`. `MetadataClient` (`grpc-client/src/main/java/com/netflix/conductor/client/grpc/MetadataClient.java:2190-2302`): `registerWorkflowDef`, `updateWorkflowDefs`, `getWorkflowDef(name, version)`, `registerTaskDefs`, `updateTaskDef`, `getTaskDef(taskType)`, `unregisterTaskDef`. `TaskClient` (`grpc-client/src/main/java/com/netflix/conductor/client/grpc/TaskClient.java:2344-2532`): `pollTask(taskType, workerId, domain)`, `batchPollTasksByTaskType(Async)(taskType, workerId, count, timeoutInMillisecond)`, `updateTask`, `logMessageForTask`, `getTaskLogs`, `getTaskDetails`, `getQueueSizeForTask`, `search/searchV2` overloads. `WorkflowClient` (`grpc-client/src/main/java/com/netflix/conductor/client/grpc/WorkflowClient.java:2572-2825`): `startWorkflow`, `getWorkflow(workflowId, includeTasks)`, `getWorkflows(name, correlationId, includeClosed, includeTasks)`, `deleteWorkflow` (sends `setWorkflodId`), `getRunningWorkflow`, `getWorkflowsByTimePeriod` (stub `return null`), `runDecider`, `pauseWorkflow`, `resumeWorkflow`, `skipTaskFromWorkflow`, `rerunWorkflow`, `restart`, `retryLastFailedTask`, `resetCallbacksForInProgressTasks`, `terminateWorkflow`. README notes relocation to `conductor-clients/java/conductor-java-sdk/sdk` expected `2024-10-15` (`grpc-client/README.md:1955-1960`).

## grpc-server (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/`)
Bootstrap (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/GRPCServer.java:3372-3390`, `grpc-server/src/main/java/com/netflix/conductor/grpc/server/GRPCServerProperties.java:3413-3437`, `grpc-server/src/main/java/com/netflix/conductor/grpc/server/GrpcConfiguration.java:3467-3482`):

| Config key | Default | Meaning |
|---|---|---|
| `conductor.grpc-server.enabled` | — | `GrpcConfiguration` active only when `true` |
| `conductor.grpc-server.port` (`GRPCServerProperties.port`) | `8090` | `ServerBuilder.forPort(port)` listen port |
| `conductor.grpc-server.reflectionEnabled` | `true` | add `ProtoReflectionService` to `bindableServices` |

`EventServiceImpl` delegates add/update/remove/list to `MetadataService` (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/service/EventServiceImpl.java:3527-3572`). `MetadataServiceImpl` delegates create/validate/update/get workflow and task defs, mapping `NotFoundException→Status.NOT_FOUND` for `getWorkflow`/`getTask` (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/service/MetadataServiceImpl.java:3836-3940`). `TaskServiceImpl(maxSearchSize)` (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/service/TaskServiceImpl.java:3998-4005`): `poll` via `executionService.poll(...,1,POLL_TIMEOUT_MS)`; `batchPoll` rejects `timeout>5000` with `INVALID_ARGUMENT`; `search/searchV2` reject `size>maxSearchSize`; queue mappers build `QueueSizesResponse/QueueInfoResponse/QueueAllInfoResponse{ShardInfo{size,uacked}}` (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/service/TaskServiceImpl.java:4007-4235`). `WorkflowServiceImpl(maxSearchSize)` (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/service/WorkflowServiceImpl.java:4292-4525`): `startWorkflow` unpacks `StartWorkflowRequestPb` into `workflowService.startWorkflow(name, version, correlationId, priority, input, externalInputPayloadStoragePath, taskToDomain, workflowDef)`; `getWorkflows` loops `correlationIdList` into `workflows_by_id`; `doSearch`/`searchByTasks(V2)` enforce `maxSearchSize`. `HealthServiceImpl.check` always returns `SERVING` (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/service/HealthServiceImpl.java:3774-3782`). `GRPCHelper.onError` logs and returns `Status.INTERNAL` with `DebugInfo{stackEntries, detail}` in `grpc-status-details-bin` (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/service/GRPCHelper.java:3664-3680`).

## hooks (`hooks/pre-commit`)
```sh
echo "Running Spotless formatter..."
./gradlew spotlessApply
git diff --name-only --cached | xargs git add
exit 0
```
(`hooks/pre-commit:5270-5276`); install via `ln -s ../../hooks/pre-commit .git/hooks/pre-commit`.

## Truncated sources (not guessed)
Per chunk truncation markers, full bodies were not available for: `grpc/.../AbstractProtoMapper.java` (truncated at chunk line 374, `77037 more characters`); `WorkflowClient.java` tail after `terminateWorkflow(String wo` (chunk line 2825, `3125 more characters`); `TaskServiceImpl.java` tail of `searchV2` (chunk line 4234, `79 more characters`); `WorkflowServiceImpl.java` `doSearch` onwards (chunk line 4537, `3619 more characters`); `WorkflowServiceImplTest.java` tail (chunk line 5223, `1374 more characters`). Claims above use only the visible portion.

**Covers:** `grpc/build.gradle`, `grpc/src/main/java/com/netflix/conductor/grpc/AbstractProtoMapper.java`, `grpc/src/main/java/com/netflix/conductor/grpc/ProtoMapper.java`, `grpc/src/main/proto/grpc/`, `grpc/src/main/proto/model/`, `grpc/src/test/java/com/netflix/conductor/grpc/TestProtoMapper.java`, `grpc-client/`, `grpc-server/`, `hooks/pre-commit`
