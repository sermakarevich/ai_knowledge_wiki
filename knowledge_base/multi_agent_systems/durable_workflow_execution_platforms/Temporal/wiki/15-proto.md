> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Proto
**In one sentence:** The `proto/` tree is the protobuf contract layer for Temporal's internal server-to-server APIs, defining the Admin, History, Matching, persistence, replication, and supporting message schemas plus the buf build/lint configuration that governs them.
## Key points
- `proto/` holds 59 source files rooted at `proto/internal`, built as a buf v1 workspace with a `googleapis` dependency and WIRE breaking-change checks (`proto/buf.work.yaml:7`, `proto/internal/buf.yaml:8`).
- `adminservice/v1` defines debug/ops RPC payloads (`RebuildMutableStateRequest{namespace, execution}`, `DescribeMutableStateResponse{cache_mutable_state, database_mutable_state}`, `DescribeClusterResponse`, DLQ get/purge/merge messages) and an `AdminService` where every RPC is tagged `API_CATEGORY_SYSTEM` (`proto/internal/temporal/server/api/adminservice/v1/request_response.proto:36`, `proto/internal/temporal/server/api/adminservice/v1/request_response.proto:64`, `proto/internal/temporal/server/api/adminservice/v1/service.proto:11`).
- `historyservice/v1` defines shard-routed workflow RPCs via a `RoutingOptions` message option (`routing.workflow_id`, `routing.task_token`, `routing.shard_id`) with `StartWorkflowExecutionRequest/Response`, `GetMutableState`, long-poll `PollMutableState`, and batched `ExecuteMultiOperation` (`proto/internal/temporal/server/api/historyservice/v1/request_response.proto:39`, `proto/internal/temporal/server/api/historyservice/v1/request_response.proto:66`).
- `matchingservice/v1` defines poll/add dispatch payloads including the wire-compatible `PollWorkflowTaskQueueResponse` / `PollWorkflowTaskQueueResponseWithRawHistory` pair (field 22 `History raw_history` vs `repeated bytes raw_history`) and `GrantEagerDispatch` rate-limit grants (`proto/internal/temporal/server/api/matchingservice/v1/request_response.proto:31`, `proto/internal/temporal/server/api/matchingservice/v1/request_response.proto:69`).
- `persistence/v1` defines the storage schema: `WorkflowMutableState` maps (`activity_infos`, `timer_infos`, `child_execution_infos`, `chasm_nodes`), `TaskInfo`/`TaskQueueInfo` with subqueues and `PartitionScaleState`, queue slices with `Predicate`s, HSM `StateMachineNode`/`VersionedTransition`, and CHASM `ChasmNode` with cluster-local state (`proto/internal/temporal/server/api/persistence/v1/workflow_mutable_state.proto:8`, `proto/internal/temporal/server/api/persistence/v1/tasks.proto:12`, `proto/internal/temporal/server/api/persistence/v1/hsm.proto:7`, `proto/internal/temporal/server/api/persistence/v1/chasm.proto:8`).
- `replication/v1` defines cross-cluster replication (`ReplicationTask` oneof over namespace/sync-shard/sync-activity/history/sync-workflow-state/user-data/HSM/backfill/versioned-transition attributes, `ReplicationToken`, `SyncReplicationState` with isolated per-namespace lanes) consumed by the admin `GetReplicationMessages`/`GetNamespaceReplicationMessages`/`GetDLQReplicationMessages` RPCs (`proto/internal/temporal/server/api/replication/v1/message.proto:13`, `proto/internal/temporal/server/api/replication/v1/message.proto:31`).
- `enums/v1` plus `common/v1/api_category.proto` provide the shared vocabularies (`TaskType` 0–36, `ReplicationTaskType`, `WorkflowExecutionState`, `ClusterMemberRole`, `HealthState`, `PredicateType`, `NexusOperationState`) and the `ApiCategory` health-classification option (`API_CATEGORY_STANDARD`/`LONG_POLL`/`SYSTEM`) attached to every history/matching/admin RPC (`proto/internal/temporal/server/api/enums/v1/task.proto:16`, `proto/internal/temporal/server/api/common/v1/api_category.proto:18`).
---
## Build and lint config (`proto/buf.work.yaml`, `proto/internal/buf.yaml`, `proto/api-linter.yaml`)
Workspace root (`proto/buf.work.yaml:1`):
```
version: v1
directories:
  - internal
```
Module (`proto/internal/buf.yaml:1`):
```
version: v1
deps:
  - buf.build/googleapis/googleapis
breaking:
  use:
    - WIRE
lint:
  use:
    - DEFAULT
  except:
    - PACKAGE_SAME_JAVA_MULTIPLE_FILES
    - PACKAGE_SAME_JAVA_PACKAGE
```
So the only buf module is `internal`, it depends on `buf.build/googleapis/googleapis`, breaking checks are wire-compat only, and default lint runs minus the two Java package rules (`proto/internal/buf.yaml:8`).

api-linter suppressions (`proto/api-linter.yaml:1`):

| `included_paths` | `disabled_rules` |
|---|---|
| `**/*.proto` | `core::0192::has-comments`, `core::0191::java-outer-classname`, `core::0191::java-multiple-files`, `core::0191::java-package` |
| `**/message.proto`, `**/persistence/v1/*.proto` | `core::0122::name-suffix`, `core::0123::resource-annotation` |
| `**/*service/v1/request_response.proto` | `core::0122::name-suffix`, `core::0131::request-name-required`, `core::0131::request-unknown-fields`, `core::0132::request-parent-required`, `core::0132::request-unknown-fields`, `core::0132::response-unknown-fields`, `core::0134::request-unknown-fields`, `core::0135::request-name-required`, `core::0135::request-unknown-fields`, `core::0158::*` (page-token/page-size/plural-first/repeated-first), `core::0165::*` (purge-sample/purge-count/filter/parent/force) |
| `**/*service/v1/service.proto` | `core::0127::http-annotation`, `core::0131::method-signature`, `core::0131::response-message-name`, `core::0135::method-signature`, `core::0135::response-message-name` |

## Admin service (`adminservice/v1/`)
Package `temporal.server.api.adminservice.v1`, Go package `go.temporal.io/server/api/adminservice/v1;adminservice` (`proto/internal/temporal/server/api/adminservice/v1/request_response.proto:3`). Verbatim request/response excerpts:
```
message RebuildMutableStateRequest {
  string namespace = 1;
  temporal.api.common.v1.WorkflowExecution execution = 2;
}
message RebuildMutableStateResponse {}
message ImportWorkflowExecutionRequest {
  string namespace = 1;
  temporal.api.common.v1.WorkflowExecution execution = 2;
  repeated temporal.api.common.v1.DataBlob history_batches = 3;
  temporal.server.api.history.v1.VersionHistory version_history = 4;
  bytes token = 5;
}
message DescribeMutableStateRequest {
  string namespace = 1;
  temporal.api.common.v1.WorkflowExecution execution = 2;
  bool skip_force_reload = 3;
  string archetype = 4;
  uint32 archetype_id = 5;
}
message DescribeMutableStateResponse {
  string shard_id = 1;
  string history_addr = 2;
  // CacheMutableState is only available when mutable state is in cache.
  temporal.server.api.persistence.v1.WorkflowMutableState cache_mutable_state = 3;
  // DatabaseMutableState is always available,
  // but only loaded from database when mutable state is NOT in cache or skip_force_reload is false.
  temporal.server.api.persistence.v1.WorkflowMutableState database_mutable_state = 4;
}
```
(`proto/internal/temporal/server/api/adminservice/v1/request_response.proto:36`)

Further messages in the same file: `DescribeHistoryHostRequest{host_address, shard_id, namespace, workflow_execution}` ("At least one of the parameters needs to be provided"), `CloseShard`/`GetShard` (with `persistence.v1.ShardInfo`), `ListHistoryTasksRequest{shard_id, category, task_range, batch_size, next_page_token}` ("The task category. See tasks.TaskCategoryRegistry for more"), `Task{namespace_id, workflow_id, run_id, task_id, task_type, fire_time, version}`, raw-history V2/V1 pairs (`GetWorkflowExecutionRawHistoryV2Request` with `reserved 1` and `namespace_id = 9`), replication getters (`GetReplicationMessagesRequest{tokens, cluster_name}`, `GetNamespaceReplicationMessagesRequest{last_retrieved_message_id, last_processed_message_id, cluster_name}`, `GetDLQReplicationMessagesRequest{task_infos}`), `ReapplyEventsRequest` (`reserved 1`, `namespace_id = 4`), search-attribute admin messages, `DescribeClusterResponse{supported_clients, server_version, membership_info, cluster_id, cluster_name, history_shard_count, persistence_store, visibility_store, version_info, failover_version_increment, initial_failover_version, is_global_namespace_enabled, tags, http_address}`, `AddOrUpdateRemoteClusterRequest{frontend_address, enable_remote_cluster_connection, frontend_http_address [deprecated = true], enable_replication}` ("enable_replication controls whether replication streams are active"), `ListClusterMembersRequest{last_heartbeat_within, rpc_address, host_id, role, session_started_after_time, page_size, next_page_token}`, DLQ `GetDLQMessages`/`PurgeDLQMessages`/`MergeDLQMessages` keyed by `DeadLetterQueueType type, shard_id, source_cluster, inclusive_end_message_id`, `RefreshWorkflowTasksRequest` (`reserved 1`, `namespace_id = 3`, `archetype`, `archetype_id`), `ResendReplicationTasksRequest`, `GetTaskQueueTasksRequest` (`proto/internal/temporal/server/api/adminservice/v1/request_response.proto:75`).

Service surface (`proto/internal/temporal/server/api/adminservice/v1/service.proto:11`):
```
service AdminService {
  rpc RebuildMutableState(RebuildMutableStateRequest) returns (RebuildMutableStateResponse) {
    option (temporal.server.api.common.v1.api_category).category = API_CATEGORY_SYSTEM;
  }
  rpc DescribeMutableState(DescribeMutableStateRequest) returns (DescribeMutableStateResponse) { ... API_CATEGORY_SYSTEM; }
  rpc DescribeHistoryHost(DescribeHistoryHostRequest) returns (DescribeHistoryHostResponse) { ... }
  rpc GetShard / CloseShard / ListHistoryTasks / RemoveTask / GetWorkflowExecutionRawHistoryV2 / GetWorkflowExecutionRawHistory / GetReplicationMessages / GetNamespaceReplicationMessages / GetDLQReplicationMessages / ReapplyEvents / ... { ... }
  // AddSearchAttributes ... Deprecated. Use operatorservice instead.
  rpc DescribeCluster / ListClusters / ListClusterMembers / AddOrUpdateRemoteCluster / RemoveRemoteCluster / GetDLQMessages / PurgeDLQMessages / MergeDLQMessages / RefreshWorkflowTasks / StartAdminBatchOperation / ResendReplicationTasks / GetTaskQueueTasks / DeleteWorkflowExecution / StreamWorkflowReplicationMessages (bidi stream) / GetNamespace / GetDLQTasks / PurgeDLQTasks / MergeDLQTasks / DescribeDLQJob / CancelDLQJob / AddTasks / ListQueues / DeepHealthCheck / SyncWorkflowState / GenerateLastHistoryReplicationTasks / DescribeTaskQueuePartition / ForceUnloadTaskQueuePartition / GetTaskQueueUserData / MigrateSchedule { ... all API_CATEGORY_SYSTEM ... }
}
```

## History service (`historyservice/v1/`, `history/v1/`, `workflow/v1/`, `token/v1/`)
Package `temporal.server.api.historyservice.v1` (`proto/internal/temporal/server/api/historyservice/v1/request_response.proto:3`). Routing is declared as a message option extension:
```
extend google.protobuf.MessageOptions {
  optional RoutingOptions routing = 7234;
}
message RoutingOptions {
  bool custom = 1;          // custom, implemented in non-generated client/history/client.go
  bool any_host = 2;        // routed to a random host
  string shard_id = 3;      // routed according to shard ID field
  string namespace_id = 4;  // how to obtain namespace ID, default "namespace_id" field
  string workflow_id = 5;   // resolve namespace ID + workflow ID to a shard
  string task_token = 6;    // resolve namespace ID + workflow ID from task token
  string task_infos = 7;    // resolve from first task info element
  string chasm_component_ref = 8; // resolve from chasm ref; empty ref falls back to workflow ID
}
```
(`proto/internal/temporal/server/api/historyservice/v1/request_response.proto:39`)

Start path (`proto/internal/temporal/server/api/historyservice/v1/request_response.proto:66`):
```
message StartWorkflowExecutionRequest {
  option (routing).workflow_id = "start_request.workflow_id";
  string namespace_id = 1;
  temporal.api.workflowservice.v1.StartWorkflowExecutionRequest start_request = 2;
  temporal.server.api.workflow.v1.ParentExecutionInfo parent_execution_info = 3;
  int32 attempt = 4;
  google.protobuf.Timestamp workflow_execution_expiration_time = 5;
  temporal.api.enums.v1.ContinueAsNewInitiator continue_as_new_initiator = 6;
  temporal.api.failure.v1.Failure continued_failure = 7;
  temporal.api.common.v1.Payloads last_completion_result = 8;
  google.protobuf.Duration first_workflow_task_backoff = 9;
  ...
  temporal.server.api.workflow.v1.RootExecutionInfo root_execution_info = 11;
  string inherited_build_id = 12; // Deprecated
  temporal.api.workflow.v1.VersioningOverride versioning_override = 13;
  bool child_workflow_only = 14;
  temporal.api.deployment.v1.WorkerDeploymentVersion inherited_pinned_version = 15;
  temporal.api.deployment.v1.InheritedAutoUpgradeInfo inherited_auto_upgrade_info = 16;
  temporal.api.history.v1.DeclinedTargetVersionUpgrade declined_target_version_upgrade = 17;
  reserved 18;
  temporal.api.common.v1.TimeSkippingStatePropagation time_skipping_state_propagation = 19;
  OrphanedChildReplacementInfo orphaned_child_replacement_info = 20;
}
message StartWorkflowExecutionResponse {
  string run_id = 1;
  temporal.server.api.clock.v1.VectorClock clock = 2;
  temporal.api.workflowservice.v1.PollWorkflowTaskQueueResponse eager_workflow_task = 3;
  bool started = 4;
  temporal.api.enums.v1.WorkflowExecutionStatus status = 5;
  temporal.api.common.v1.Link link = 6;
  string first_execution_run_id = 7;
}
```
Mutable-state reads (`proto/internal/temporal/server/api/historyservice/v1/request_response.proto:131`): `GetMutableStateRequest{namespace_id, execution, expected_next_event_id, current_branch_token, version_history_item, versioned_transition}` routed by `execution.workflow_id`; `GetMutableStateResponse` returns `execution, workflow_type, next_event_id, previous_started_event_id, last_first_event_id, task_queue, sticky_task_queue, sticky_task_queue_schedule_to_start_timeout, current_branch_token, workflow_state, workflow_status, version_histories, is_sticky_task_queue_enabled, last_first_event_txn_id, first_execution_run_id, most_recent_worker_version_stamp, assigned_build_id, inherited_build_id, transition_history, versioning_info, transient_or_speculative_tasks, nexus_serialization_context`. `PollMutableStateRequest/Response` is the narrower long-poll variant. `ExecuteMultiOperationRequest{namespace_id, workflow_id, operations}` carries a nested `Operation{oneof {start_workflow, update_workflow}}` with a mirrored `Response` oneof.

Service categories (`proto/internal/temporal/server/api/historyservice/v1/service.proto:1`): `StartWorkflowExecution`, `GetMutableState`, `ResetStickyTaskQueue`, `RecordWorkflowTaskStarted`, `RecordActivityTaskStarted`, `RespondWorkflowTaskCompleted/Failed`, `IsWorkflowTaskValid`, heartbeats, activity completions, `SignalWorkflowExecution`, `SignalWithStartWorkflowExecution`, `Terminate/Delete/ResetWorkflowExecution`, `UpdateWorkflowExecutionOptions` are `API_CATEGORY_STANDARD`; `PollMutableState` and `ExecuteMultiOperation` are `API_CATEGORY_LONG_POLL`.

Helpers: `history/v1/message.proto` defines `TransientWorkflowTaskInfo{history_suffix}`, `VersionHistoryItem{event_id, version}`, `VersionHistory{branch_token, items}`, `VersionHistories{current_version_history_index, histories}`, `TaskKey{task_id, fire_time}`, `TaskRange{inclusive_min_task_key, exclusive_max_task_key}`, `StrippedHistoryEvent/Event`s (`proto/internal/temporal/server/api/history/v1/message.proto:11`). `workflow/v1/message.proto` defines `ParentExecutionInfo{namespace_id, namespace, execution, initiated_id, clock, initiated_version, pinned_worker_deployment_version [deprecated]}` plus `RootExecutionInfo` and `BaseExecutionInfo` (`proto/internal/temporal/server/api/workflow/v1/message.proto:9`). `token/v1/message.proto` defines continuation/task tokens: `HistoryContinuation`, `RawHistoryContinuation`, `Task{namespace_id, workflow_id, run_id, scheduled_event_id, attempt, activity_id, ..., clock, started_event_id, version, started_time, start_version, component_ref, activity_attempt_stamp}`, `QueryTask`, `NexusTask`, `HistoryEventRef`, `NexusOperationCompletion` (`proto/internal/temporal/server/api/token/v1/message.proto:13`).

## Matching service (`matchingservice/v1/`, `taskqueue/v1/`)
Poll/add payloads (`proto/internal/temporal/server/api/matchingservice/v1/request_response.proto:1`): `PollWorkflowTaskQueueRequest{namespace_id, poller_id, poll_request, forwarded_source, conditions}` / `PollActivityTaskQueueRequest` (same shape); `AddWorkflowTaskRequest{namespace_id, execution, task_queue, scheduled_event_id, schedule_to_start_timeout, clock, version_directive, forward_info, priority, stamp}` and `AddActivityTaskRequest` (adds `component_ref` for CHASM/standalone activities); `GrantEagerDispatchRequest{namespace_id, task_queue_partition, items}` where each `Item{count (>0), priority, version}` requests a batch grant and the response returns per-item `granted_count` in the same order.

Wire-compat optimization, verbatim comment (`proto/internal/temporal/server/api/matchingservice/v1/request_response.proto:69`):
```
message PollWorkflowTaskQueueResponse { ... History history = 19; ... History raw_history = 22; }
message PollWorkflowTaskQueueResponseWithRawHistory {
  ... // fields 1-21 identical ...
  repeated bytes raw_history = 22; // each element a proto-encoded batch of history events
}
```
"Matching service serializes ...WithRawHistory with raw_history as [][]byte ... Protobuf concatenates repeated message fields into a single message ... avoids deserialization in matching service ... Field numbers and all other fields must remain identical."

Service surface (`proto/internal/temporal/server/api/matchingservice/v1/service.proto:9`): `PollWorkflowTaskQueue`, `PollActivityTaskQueue`, `QueryWorkflow`, `PollNexusTaskQueue` are `API_CATEGORY_LONG_POLL`; `AddWorkflowTask`, `AddActivityTask`, `GrantEagerDispatch` ("persists nothing and enqueues nothing ... A grant is permission to dispatch, not a reservation ... History treats any failure, including Unimplemented from an older matching host, as 'do not dispatch eagerly'"), `RespondQueryTaskCompleted`, `DispatchNexusTask`, `RespondNexusTaskCompleted/Failed`, `CancelOutstandingPoll` (zombie-poller unblock), `CancelOutstandingWorkerPolls(Partition)`, `DescribeTaskQueue(Partition)`, `DescribeVersionedTaskQueues`, `ListTaskQueuePartitions`, build-ID compat/versioning-rules/user-data RPCs (`UpdateWorkerBuildIdCompatibility`, `GetTaskQueueUserData`, `UpdateWorkerVersioningRules`, `SyncDeploymentUserData`, `ApplyTaskQueueUserDataReplicationEvent`, `GetBuildIdTaskQueueMapping`) are `API_CATEGORY_STANDARD`.

Task-queue vocabulary (`proto/internal/temporal/server/api/taskqueue/v1/message.proto:9`): `TaskVersionDirective{build_id oneof {use_assignment_rules, assigned_build_id} [deprecated], behavior, deployment [deprecated], deployment_version, revision_number, use_ramping_version}` with ramp formula `if calcRampThreshold(workflow_id) <= ramp_percentage: target=ramping_version else: target=current_version`; `FairLevel{task_pass, task_id}`; `InternalTaskQueueStatus{read_level, fair_read_level, ack_level, fair_ack_level, task_id_block, loaded_tasks, approximate_backlog_count, max_read_level, draining, backlog_drained}`; `TaskQueuePartition{task_queue, task_queue_type, oneof {normal_partition_id, sticky_name, worker_commands}}`; `TaskForwardInfo{source_partition, task_source, origin_partition, create_time, redirect_info/dispatch_build_id/dispatch_version_set [deprecated]}`; `EphemeralData{ByVersion{version, backlog_priority_levels}, ByPartition, scale}` / `PartitionScaleInfo{read, write, backlog_counts, backlog_cap, version}` / `ClientPartitionCounts`.

## Persistence schema (`persistence/v1/`)
`WorkflowMutableState` and its mutation diff (`proto/internal/temporal/server/api/persistence/v1/workflow_mutable_state.proto:8`):
```
message WorkflowMutableState {
  map<int64, ActivityInfo> activity_infos = 1;
  map<string, TimerInfo> timer_infos = 2;
  map<int64, ChildExecutionInfo> child_execution_infos = 3;
  map<int64, RequestCancelInfo> request_cancel_infos = 4;
  map<int64, SignalInfo> signal_infos = 5;
  map<string, ChasmNode> chasm_nodes = 12;
  repeated string signal_requested_ids = 6;
  WorkflowExecutionInfo execution_info = 7;
  WorkflowExecutionState execution_state = 8;
  int64 next_event_id = 9;
  repeated temporal.api.history.v1.HistoryEvent buffered_events = 10;
  Checksum checksum = 11;
}
```
`WorkflowMutableStateMutation` carries only `updated_*` maps plus `signal_requested_ids`, partial `execution_info`/`execution_state`, and `sub_state_machine_tombstone_batches`. (`executions.proto`, 1003 lines with `ActivityInfo`, `TimerInfo`, `ChildExecutionInfo`, `WorkflowExecutionInfo/State`, `Checksum`, is truncated beyond its header — contents beyond the shown excerpt are not claimed.)

Tasks and queues: `AllocatedTaskInfo{data, task_pass, task_id}`; `TaskInfo{namespace_id, workflow_id, run_id, scheduled_event_id, create_time, expiry_time, clock, version_directive, stamp, priority, component_ref}` ("Stamp field allows to differentiate between different instances of the same task"); `TaskQueueInfo` with subqueues (`SubqueueInfo{key, ack_level, fair_ack_level, approximate_backlog_count, fair_max_read_level, top_k_fairness_counts}`), `other_has_tasks` v1/v2 transition flag, and `PartitionScaleState{target, max_target, target_version, backlog_state (bit field), backlog_counts (compact8), backlog_cap, private_scaler_state}` (`proto/internal/temporal/server/api/persistence/v1/tasks.proto:12`). Durable-queue state: `TaskKey{fire_time, task_id}`, `QueueState{reader_states, exclusive_reader_high_watermark}`, `QueueReaderState{scopes}`, `QueueSliceScope{range, predicate}`, `QueueSliceRange{inclusive_min, exclusive_max}`, `HistoryTask{shard_id, blob}` ("no common proto for all task proto types ... custom switch on the task category"), `Queue{partitions}`, `QueueMetadata{cluster_ack_levels}` (`proto/internal/temporal/server/api/persistence/v1/queues.proto:9`). Queue predicates: `Predicate{predicate_type, oneof {universal, empty, and, or, not, namespace_id, outbound_task, + 3 deprecated (task_type, destination, outbound_task_group)}}`; `OutboundTaskPredicateAttributes.Group{task_group, namespace_id, destination}` (`proto/internal/temporal/server/api/persistence/v1/predicates.proto:8`).

HSM/CHASM: `StateMachineNode{data, children, initial_versioned_transition, last_update_versioned_transition, transition_count = 100 (cluster-specific, cannot be replicated)}`; `StateMachineRef{path, mutable_state_versioned_transition, machine_initial/last_update_versioned_transition, machine_transition_count = 100}`; `StateMachineTombstone{oneof {activity_scheduled_event_id, timer_id, child_execution_initiated_event_id, request_cancel_initiated_event_id, signal_external_initiated_event_id, update_id, state_machine_path, chasm_node_path}}`; `VersionedTransition{namespace_failover_version, transition_count}` (`proto/internal/temporal/server/api/persistence/v1/hsm.proto:7`). CHASM: `ChasmNode{metadata, data}`; `ChasmNodeMetadata{initial/last_update_versioned_transition, oneof {component_attributes, data_attributes, collection_attributes, pointer_attributes}}`; `ChasmComponentAttributes.Task{type_id, destination, scheduled_time, data, versioned_transition, versioned_transition_offset, physical_task_status (cluster-local, not replicated)}` with `side_effect_tasks` (insertion order) vs `pure_tasks` (deadline order), `detached`, per-`request_id` `RequestMetadata{links}`, `user_metadata`; `ChasmNodeLocalState`/`ChasmLocalState`; `ChasmTaskInfo`; `ChasmComponentRef{namespace_id, business_id, run_id, archetype_id, execution_versioned_transition, component_path, component_initial_versioned_transition}`; `ChasmNexusCompletion{oneof {success, failure}, close_time, request_id, links, operation_token, start_time}` (`proto/internal/temporal/server/api/persistence/v1/chasm.proto:8`); `ChasmVisibilityData/TaskData{transition_count}` (`proto/internal/temporal/server/api/persistence/v1/chasm_visibility.proto:5`).

Namespaces/cluster/Nexus/task-queues: `NamespaceDetail{info, config, replication_config, config_version, failover_notification_version, failover_version, failover_end_time}`; `NamespaceReplicationConfig{active_cluster_name, clusters, state, failover_history, cluster_replication_ramps}` ("Source-local schedules; namespace replication must not copy this field") (`proto/internal/temporal/server/api/persistence/v1/namespaces.proto:9`). `ClusterMetadata{cluster_name, history_shard_count, cluster_id, version_info, index_search_attributes, cluster_address, http_address, failover_version_increment, initial_failover_version, is_global_namespace_enabled, is_connection_enabled, use_cluster_id_membership, tags, is_replication_enabled}` (`proto/internal/temporal/server/api/persistence/v1/cluster_metadata.proto:9`). `NexusEndpointSpec/Target/Endpoint/Entry` (worker target stores namespace ID, not name, "to prevent namespace renames from breaking references"; clock is cluster-local HLC) (`proto/internal/temporal/server/api/persistence/v1/nexus.proto:9`). `HistoryTreeInfo{branch_info, fork_time, info, branch_token [deprecated]}` / `HistoryBranch{tree_id, branch_id, ancestors}` / `HistoryBranchRange{branch_id, begin_node_id, end_node_id}` (`proto/internal/temporal/server/api/persistence/v1/history_tree.proto:7`). `VersioningData{version_sets, assignment_rules, redirect_rules}` with `BuildId{id, state, state_update_timestamp, became_default_timestamp}` HLC timestamps, `CompatibleVersionSet{set_ids (first is primary; demoted IDs stay)}, AssignmentRule/RedirectRule{rule, create_timestamp, delete_timestamp (present = deleted)}`; `DeploymentData` (deprecated v1 fields + `deployments_data` map), `TaskQueueTypeUserData{deployment_data, config, fairness_state}`, `TaskQueueUserData{clock, versioning_data, per_type}` ("must all fit in a single DB column") (`proto/internal/temporal/server/api/persistence/v1/task_queues.proto:7`). Updates: `UpdateInfo{oneof {acceptance, completion, admission}, last_update_versioned_transition}` with event-ID pointers (`proto/internal/temporal/server/api/persistence/v1/update.proto:8`).

## Replication, DLQ, and cross-cutting messages
Replication (`proto/internal/temporal/server/api/replication/v1/message.proto:13`):
```
message ReplicationTask {
  temporal.server.api.enums.v1.ReplicationTaskType task_type = 1;
  int64 source_task_id = 2;
  oneof attributes { ... namespace_task_attributes ... sync_shard_status ... sync_activity ... history_task ... sync_workflow_state ... task_queue_user_data ... sync_hsm ... backfill_history ... verify_versioned_transition ... sync_versioned_transition ... }
  temporal.api.common.v1.DataBlob data = 12; // All attributes should be deprecated and replaced by this field
  google.protobuf.Timestamp visibility_time = 9;
  temporal.server.api.enums.v1.TaskPriority priority = 13;
  temporal.server.api.persistence.v1.VersionedTransition versioned_transition = 15;
  temporal.server.api.persistence.v1.ReplicationTaskInfo raw_task_info = 17;
}
```
Plus `ReplicationToken{shard_id, last_retrieved_message_id, last_processed_message_id, last_processed_visibility_time}`, `SyncReplicationState{inclusive_low_watermark [deprecated], high/low_priority_state, throttle_high_namespace_ids, isolated_lane_states, supports_namespace_isolation}`, `ReplicationMessages{replication_tasks, last_retrieved_message_id, has_more, sync_shard_status}`, `WorkflowReplicationMessages{..., isolated_namespace_id, retire_isolated_lane}`, deprecated `ReplicationTaskInfo`, `NamespaceTaskAttributes`, `SyncShardStatusTaskAttributes` (tail of this 294-line file is truncated — contents beyond the shown excerpt are not claimed).

DLQ plumbing: `common/v1/dlq.proto` defines `HistoryTask{shard_id, blob}`, `HistoryDLQTaskMetadata{message_id}`, `HistoryDLQTask{metadata, payload ("named payload to prevent stuttering")}`, `HistoryDLQKey{task_category (int, not enum, to support runtime-registered categories), source_cluster, target_cluster (both non-empty; equal for non-cross-DC)}` (`proto/internal/temporal/server/api/common/v1/dlq.proto:9`).

## Enums, health, clock, and domain messages
`ApiCategory` option (`proto/internal/temporal/server/api/common/v1/api_category.proto:9`):
```
extend google.protobuf.MethodOptions { optional ApiCategoryOptions api_category = 50001; }
message ApiCategoryOptions { ApiCategory category = 1; }
enum ApiCategory { API_CATEGORY_UNSPECIFIED = 0; API_CATEGORY_STANDARD = 1; API_CATEGORY_LONG_POLL = 2; API_CATEGORY_SYSTEM = 3; }
```
`API_CATEGORY_LONG_POLL` ("PollMutableState, PollWorkflowExecutionUpdate, QueryWorkflow") "should be excluded from health signal tracking because their latency reflects client wait times."

| File | Enum and values |
|---|---|
| `enums/v1/task.proto:16` | `TaskSource{HISTORY, DB_BACKLOG}`; `TaskType` 0–36 incl. `TRANSFER_*`, `REPLICATION_*`, `STATE_MACHINE_OUTBOUND/TIMER`, `CHASM_PURE/CHASM`, `WORKER_COMMANDS`, `TIMESKIPPING_TIMER`; `TaskPriority{HIGH=1, LOW=10}` |
| `enums/v1/replication.proto:7` | `ReplicationTaskType{NAMESPACE, HISTORY, SYNC_SHARD_STATUS, SYNC_ACTIVITY, HISTORY_METADATA, HISTORY_V2, SYNC_WORKFLOW_STATE, TASK_QUEUE_USER_DATA, SYNC_HSM, BACKFILL_HISTORY, VERIFY/SYNC_VERSIONED_TRANSITION, DELETE_EXECUTION}`; `NamespaceOperation{CREATE, UPDATE}`; `ReplicationFlowControlCommand{RESUME, PAUSE}` |
| `enums/v1/workflow.proto:8` | `WorkflowExecutionState{CREATED, RUNNING, COMPLETED, ZOMBIE, VOID, CORRUPTED}`; `WorkflowBackoffType{RETRY, CRON, DELAY_START}`; `PausedWorkflowEntityType{ACTIVITY, WORKFLOW}` |
| `enums/v1/cluster.proto:6` | `ClusterMemberRole{FRONTEND, HISTORY, MATCHING, WORKER}`; `HealthState{SERVING, NOT_SERVING, DECLINED_SERVING, INTERNAL_ERROR}` |
| `enums/v1/common.proto:7` | `DeadLetterQueueType{REPLICATION, NAMESPACE}`; `ChecksumFlavor{IEEE_CRC32_OVER_PROTO3_BINARY}`; `CallbackState{STANDBY, SCHEDULED, BACKING_OFF, FAILED, SUCCEEDED}` |
| `enums/v1/dlq.proto:5` | `DLQOperationType{MERGE, PURGE}`; `DLQOperationState{RUNNING, COMPLETED, FAILED}` |
| `enums/v1/nexus.proto:6` | `NexusOperationState{SCHEDULED, BACKING_OFF, STARTED, SUCCEEDED, FAILED, CANCELED, TIMED_OUT}` |
| `enums/v1/predicate.proto:6` | `PredicateType{UNIVERSAL, EMPTY, AND, OR, NOT, NAMESPACE_ID, TASK_TYPE, DESTINATION, OUTBOUND_TASK_GROUP, OUTBOUND_TASK}` |
| `enums/v1/workflow_task_type.proto:5` | `WorkflowTaskType{NORMAL, TRANSIENT, SPECULATIVE}` |
| `enums/v1/fairness_state.proto:5` | `FairnessState{V0, V1, V2}` |

Other domain messages: `clock/v1` `VectorClock{shard_id, clock, cluster_id}` and `HybridLogicalClock{wall_clock, version, cluster_id}` ("Guarantees strict total ordering for conflict resolution"; wall clock "MUST guarantee ... monotonically non-decreasing"; cluster ID tie-breaks per NDC design) (`proto/internal/temporal/server/api/clock/v1/message.proto:7`). `cluster/v1` `HostInfo/RingInfo/MembershipInfo/ClusterMember{role, host_id, rpc_address, rpc_port, session_start_time, last_heartbit_time, record_expiry_time}` (`proto/internal/temporal/server/api/cluster/v1/message.proto:7`). `health/v1` `HealthCheck{check_type (string, not enum — "grpc_health", "rpc_latency", "rpc_error_ratio", "persistence_latency", "persistence_error_ratio", "host_availability", "task_queue_backlog"; new types without proto changes), state, value, threshold, message, enforced}` + `HostHealthDetail` / `ServiceHealthDetail` (`proto/internal/temporal/server/api/health/v1/message.proto:8`). `checksum/v1` `MutableStateChecksumPayload` (cancel_requested, state/status, write versions, event IDs, signal/activity/child/timer/cancel/signal-external counts, workflow-task attempt/version/scheduled/started IDs, pending started-event-ID lists, `pending_chasm_node_paths`, sticky queue name, version_histories) (`proto/internal/temporal/server/api/checksum/v1/message.proto:11`). `archiver/v1` `HistoryBlobHeader/HistoryBlob` + `VisibilityRecord` (`proto/internal/temporal/server/api/archiver/v1/message.proto:11`). `batch/v1` `BatchOperationInput{namespace_id, concurrency, attempts_on_retryable_error, activity_heartbeat_timeout, non_retryable_errors, batch_type, request vs admin_request (mutually exclusive)}` (`proto/internal/temporal/server/api/batch/v1/request_response.proto:11`). `chasm/v1` `VisibilityExecutionInfo{business_id, run_id, start/close_time, history_length/size_bytes, state_transition_count, chasm/custom_search_attributes, memo, chasm_memo}` (`proto/internal/temporal/server/api/chasm/v1/message.proto:9`). `cli/v1` `DescribeWorkflowExecutionResponse/PendingActivityInfo/SearchAttributes{indexed_fields}/Failure/AddSearchAttributesResponse` (`proto/internal/temporal/server/api/cli/v1/message.proto:7`). `contextpropagation/v1` `ContextMetadata{entries}` serialized into gRPC trailer `contextmetadata-bin` ("-bin suffix causes gRPC to base64-encode") (`proto/internal/temporal/server/api/contextpropagation/v1/message.proto:8`). `deployment/v1` (628 lines): `WorkerDeploymentVersion{deployment_name, build_id}`, deprecated `DeploymentVersionData`, `WorkerDeploymentVersionData{revision_number, update_time, deleted [deprecated], status}`, `VersionLocalState` (routing times, `ramp_percentage` [0,100], `drainage_info`, `task_queue_families`, `sync_batch_size`, `revision_number`, `last_modifier_identity`, `compute_config/status`), `WorkerDeploymentLocalState{create_time, routing_config, versions, conflict_token, sync_batch_size, manager_identity, propagating_revisions, create_request_id}`, `PropagatingRevisions`, `WorkerDeploymentVersionSummary`, register/describe args (tail truncated — not claimed). `errordetails/v1` failure details (`TaskAlreadyStarted`, `CurrentBranchChanged{current/request_branch_token, versioned_transitions}`, `ShardOwnershipLost{owner_host, current_host}`, `RetryReplication`, `SyncState`, `StickyWorkerUnavailable`, `ObsoleteDispatchBuildId [deprecated, WV2 only]`, `ObsoleteMatchingTask`, `ActivityStartDuringTransition`, `StalePartitionCounts` trailer-based) (`proto/internal/temporal/server/api/errordetails/v1/message.proto:9`). `metrics/v1` `Baggage{counters_int}` (`proto/internal/temporal/server/api/metrics/v1/message.proto:5`). `namespace/v1` `NamespaceCacheInfo{items_in_cache_by_id/name_count}` (`proto/internal/temporal/server/api/namespace/v1/message.proto:7`). `routing/v1` `extend MethodOptions { RoutingOptions routing = 50234; }` with `RoutingOptions{random, namespace_id, business_id (first non-empty wins)}` (`proto/internal/temporal/server/api/routing/v1/extension.proto:9`). `schedule/v1` `BufferedStart{nominal/actual/desired_time, overlap_policy, manual, request_id, attempt, backoff_time, workflow_id, run_id, start_time, completed, has_callback}`, `CompletedResult`, `InternalState{namespace, namespace_id, schedule_id, last_processed_time, buffered_starts, ongoing_backfills, last_completion_result, continued_failure, conflict_token, need_refresh, pending_migration}`, `StartScheduleArgs/FullUpdateRequest/DescribeResponse/WatchWorkflow*/StartWorkflow*/Cancel/TerminateWorkflow*/NextTimeCache` (`proto/internal/temporal/server/api/schedule/v1/message.proto:11`). `testservice/v1` `SendHello` RPC (`proto/internal/temporal/server/api/testservice/v1/service.proto:9`). `visibilityservice/v1` (no gRPC service; `VisibilityManager` types) `List/CountChasmExecutions{archetype_id, namespace_id, namespace, query, page_size, next_page_token}` (`proto/internal/temporal/server/api/visibilityservice/v1/request_response.proto:9`).

## Chunk completeness
The chunk holds 59 files; 9 carry a `(truncated, … more characters)` marker so only leading excerpts are visible — contents beyond the shown excerpts are not claimed: `proto/internal/temporal/server/api/adminservice/v1/request_response.proto` (10075 chars cut), `proto/internal/temporal/server/api/adminservice/v1/service.proto` (14-char tail cut), `proto/internal/temporal/server/api/deployment/v1/message.proto` (12723 chars cut), `proto/internal/temporal/server/api/historyservice/v1/request_response.proto` (44797 chars cut), `proto/internal/temporal/server/api/historyservice/v1/service.proto` (20248 chars cut), `proto/internal/temporal/server/api/matchingservice/v1/request_response.proto` (23980 chars cut), `proto/internal/temporal/server/api/matchingservice/v1/service.proto` (7769 chars cut), `proto/internal/temporal/server/api/persistence/v1/executions.proto` (31888 chars cut), `proto/internal/temporal/server/api/replication/v1/message.proto` (242-char tail cut). All other files are fully visible and cited verbatim above.

**Covers:** `proto/api-linter.yaml`, `proto/buf.work.yaml`, `proto/internal/buf.yaml`, `proto/internal/temporal/server/api/adminservice/v1/`, `proto/internal/temporal/server/api/archiver/v1/`, `proto/internal/temporal/server/api/batch/v1/`, `proto/internal/temporal/server/api/chasm/v1/`, `proto/internal/temporal/server/api/checksum/v1/`, `proto/internal/temporal/server/api/cli/v1/`, `proto/internal/temporal/server/api/clock/v1/`, `proto/internal/temporal/server/api/cluster/v1/`, `proto/internal/temporal/server/api/common/v1/`, `proto/internal/temporal/server/api/contextpropagation/v1/`, `proto/internal/temporal/server/api/deployment/v1/`, `proto/internal/temporal/server/api/enums/v1/`, `proto/internal/temporal/server/api/errordetails/v1/`, `proto/internal/temporal/server/api/health/v1/`, `proto/internal/temporal/server/api/history/v1/`, `proto/internal/temporal/server/api/historyservice/v1/`, `proto/internal/temporal/server/api/matchingservice/v1/`, `proto/internal/temporal/server/api/metrics/v1/`, `proto/internal/temporal/server/api/namespace/v1/`, `proto/internal/temporal/server/api/persistence/v1/`, `proto/internal/temporal/server/api/replication/v1/`, `proto/internal/temporal/server/api/routing/v1/`, `proto/internal/temporal/server/api/schedule/v1/`, `proto/internal/temporal/server/api/taskqueue/v1/`, `proto/internal/temporal/server/api/testservice/v1/`, `proto/internal/temporal/server/api/token/v1/`, `proto/internal/temporal/server/api/visibilityservice/v1/`, `proto/internal/temporal/server/api/workflow/v1/`
