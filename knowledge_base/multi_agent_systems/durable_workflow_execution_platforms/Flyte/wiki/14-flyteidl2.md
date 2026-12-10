[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# flyteidl2
**In one sentence:** flyteidl2 is the versioned Protobuf IDL tree plus Go literal helpers that defines every Flyte v2 API contract (services, messages, enums) and its multi-language codegen scaffolding.
## Key points
- Defines `ActionsService` with `Enqueue`, `WatchForUpdates` (at-least-once streaming), `Update`, `Abort` (cascading), and `Signal` for conditions in `flyteidl2/actions/actions_service.proto:26` (chunk 26).
- Defines `AppService` (`Create/Get/Update/UpdateStatus/Delete/List/Watch/Lease`) and `AppLogsService.TailLogs` streaming in `flyteidl2/app/app_service.proto:43` and `flyteidl2/app/app_logs_service.proto:28` (chunk 843, 628).
- Defines typed artifact CRUD, partition-schema declaration, lineage (`parent_artifacts`), and partition listing in `flyteidl2/artifact/artifact.proto:1054` and `flyteidl2/artifact/artifact_service.proto:1148` (chunk 1054, 1148).
- Defines cache Get/Put/Delete plus `GetOrExtendReservation`/`ReleaseReservation` with `heartbeat_interval`/`expires_at`, and an org/project/domain-scoped v2 wrapper in `flyteidl2/cacheservice/cacheservice.proto:1567` and `flyteidl2/cacheservice/v2/cacheservice.proto:1717` (chunk 1567, 1717).
- Defines shared `common` identifiers (`ProjectIdentifier`, `QueueIdentifier`, `ActionIdentifier`), `ListRequest`/`Sort`/`Filter`, phases, roles, and policies in `flyteidl2/common/identifier.proto:11`, `flyteidl2/common/list.proto:21` (chunk 3302, 3555).
- Defines `core` primitives (`Primitive`, `Literal`, `Blob`, `SimpleType`, `Resources.ResourceName`, task/container schemas) and Go constructors `MakePrimitive`/`MakeLiteral`/`ExtractFromLiteral` in `flyteidl2/core/literals.proto:12`, `flyteidl2/core/types.proto:9`, `flyteidl2/clients/go/coreutils/literals.go:2199`, `flyteidl2/clients/go/coreutils/extract_literal.go:1817` (chunk 4865, 5624, 2199, 1817).
- Defines run/action lifecycle services: `RunService`, `TrackedRunService`, `InternalRunService`, `QueueService`, `StateService`, `TranslatorService`, plus `TaskService`, `TriggerService`, `DomainService`, `ProjectService`, `SecretService`, `SettingsService`, `DataProxyService`, `Connector` services in `flyteidl2/workflow/run_service.proto:11636`, `flyteidl2/workflow/tracked_run_service.proto:12126`, `flyteidl2/task/task_service.proto:10413`, `flyteidl2/trigger/trigger_service.proto:10681` (chunk 11636, 12126, 10413, 10681).
---
## Actions (`flyteidl2/actions`)
`ActionsService` replaces `StateService`+`QueueService` with one state+execution interface (`flyteidl2/actions/actions_service.proto:23`):
```proto
service ActionsService {
  rpc Enqueue(EnqueueRequest) returns (EnqueueResponse) {}
  rpc WatchForUpdates(WatchForUpdatesRequest) returns (stream WatchForUpdatesResponse) {}
  rpc Update(UpdateRequest) returns (UpdateResponse) {}
  rpc Abort(AbortRequest) returns (AbortResponse) {}
  rpc Signal(SignalRequest) returns (SignalResponse) {}
}
```
Exact parameters and semantics:
- `Action` carries `action_id`, `parent_action_name`, `input_uri`, `run_output_base`, `group`, `subject`, `oneof spec { task = 7; trace = 8; condition = 9; }`, `recovered_from` (`flyteidl2/actions/actions_service.proto:53`).
- `UpdateRequest` carries `action_id`, `attempt` (`uint32 gt 0`), `status`; field 4/`state` is reserved (`flyteidl2/actions/actions_service.proto:112`).
- `WatchForUpdatesRequest` filters by `oneof filter { parent_action_id = 1 }`; response is `oneof message { action_update = 1; control_message = 2 }` (`flyteidl2/actions/actions_service.proto:134`).
- `AbortRequest` carries `action_id`, `reason`, `aborted_by`; `SignalRequest` carries `action_id`, `parent_action_name`, `value`, `signalled_by` (`flyteidl2/actions/actions_service.proto:161`, `flyteidl2/actions/actions_service.proto:182`).

## App (`flyteidl2/app`)
App identity, lifecycle state machine, payloads, and services (`flyteidl2/app/app_definition.proto:223`, `flyteidl2/app/app_payload.proto:650`, `flyteidl2/app/app_service.proto:843`):
```proto
service AppService {
  rpc Create(CreateRequest) returns (CreateResponse) {}
  rpc Get(GetRequest) returns (GetResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
  rpc Update(UpdateRequest) returns (UpdateResponse) {}
  rpc UpdateStatus(UpdateStatusRequest) returns (UpdateStatusResponse) {}
  rpc Delete(DeleteRequest) returns (DeleteResponse) {}
  rpc List(ListRequest) returns (ListResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
  rpc Watch(WatchRequest) returns (stream WatchResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
  rpc Lease(LeaseRequest) returns (stream LeaseResponse) {}
}
service AppLogsService {
  rpc TailLogs(TailLogsRequest) returns (stream TailLogsResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
}
```
Exact parameters:
- `Identifier` = `org, project, domain, name` with `name` DNS-1123 `^[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?$`, max 30 (`flyteidl2/app/app_definition.proto:223`).
- `Spec` has `oneof app_payload { container = 1; pod = 2; }`, `autoscaling`, `ingress`, `DesiredState desired_state`, `cluster_pool`, `cluster`, `images`, `security_context`, `extended_resources`, `runtime_metadata`, `profile`, `creator`, `inputs`, `links`, `timeouts` (`flyteidl2/app/app_definition.proto:470`).
- `Status.DeploymentStatus` = `UNSPECIFIED/UNASSIGNED/ASSIGNED/PENDING/STOPPED/STARTED[deprecated]/FAILED/ACTIVE/SCALING_UP[deprecated]/SCALING_DOWN[deprecated]/DEPLOYING`; `Substate` = `UNSPECIFIED/PULLING_IMAGE/INITIALIZING/WEBHOOK_ERROR/IMAGE_PULL_ERROR/SECRET_MOUNT_ERROR/CRASH_LOOP/OOM_KILLED/RUNNING/SCALED_TO_ZERO/SCALING_FROM_ZERO/SCALING_UP/SCALING_DOWN` (`flyteidl2/app/app_definition.proto:341`, `flyteidl2/app/app_definition.proto:369`).
- `ListRequest` filters by `oneof filter_by { org = 2; cluster_id = 3; project = 4; artifact = 7; }` plus `disable_identity_enrichment`, `include_total_count` (`flyteidl2/app/app_payload.proto:718`).
- `TailLogsRequest` targets `oneof target { app_id = 1; replica_id = 2; }` plus `source`; `TailLogsResponse` is `oneof resp { replicas = 1; log_lines = 2 [deprecated]; batches = 3; }` (`flyteidl2/app/app_logs_payload.proto:562`).

## Artifact (`flyteidl2/artifact`)
Typed versioned artifacts with partitions, lineage, and provenance (`flyteidl2/artifact/artifact.proto:942`, `flyteidl2/artifact/artifact_service.proto:1148`):
```proto
service ArtifactService {
  rpc CreateArtifact(CreateArtifactRequest) returns (CreateArtifactResponse) {}
  rpc GetArtifact(GetArtifactRequest) returns (GetArtifactResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
  rpc ListArtifacts(ListArtifactsRequest) returns (ListArtifactsResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
  rpc ListArtifactNames(ListArtifactNamesRequest) returns (ListArtifactNamesResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
  rpc ListArtifactMetadataKeys(ListArtifactMetadataKeysRequest) returns (ListArtifactMetadataKeysResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
  rpc DeleteArtifact(DeleteArtifactRequest) returns (DeleteArtifactResponse) { option idempotency_level = IDEMPOTENT; }
  rpc DeclareArtifact(DeclareArtifactRequest) returns (DeclareArtifactResponse) { option idempotency_level = IDEMPOTENT; }
  rpc GetArtifactSchema(GetArtifactSchemaRequest) returns (GetArtifactSchemaResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
  rpc ListPartitionValues(ListPartitionValuesRequest) returns (ListPartitionValuesResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
}
```
Exact parameters:
- `ArtifactName` = `org/project/domain/name` with `name` pattern `^[A-Za-z0-9._-]+$`; `ArtifactIdentifier` = `name + version` (`flyteidl2/artifact/artifact.proto:942`, `flyteidl2/artifact/artifact.proto:968`).
- `ArtifactSpec` = `value`, `type`, `info`, `source`, `parent_artifacts` (max 32), `partitions`, `time_partition` (`flyteidl2/artifact/artifact.proto:1054`).
- `ArtifactSource oneof source { task_action = 1; external_ref = 2 }`; `TaskActionSource` = `action + attempt` (0-based) (`flyteidl2/artifact/artifact.proto:1030`, `flyteidl2/artifact/artifact.proto:1040`).
- `ListArtifactsRequest` supports `latest_per_partition` (requires `name`), sort keys `created_at/version/created_by/time_partition`, filters on `name/created_at/created_by/source_run/source_action/source_external_ref/parent_name+parent_version/partition.<key>/time_partition/schema_mismatch` (`flyteidl2/artifact/artifact_service.proto:1237`).
- `DeleteArtifactRequest` requires explicit `version` (`latest` rejected); offloaded blob data untouched (`flyteidl2/artifact/artifact_service.proto:1405`).

## Auth (`flyteidl2/auth`)
Anonymously accessible OAuth2 metadata plus OIDC user info (`flyteidl2/auth/auth_service.proto:1489`, `flyteidl2/auth/identity.proto:1544`):
```proto
service AuthMetadataService {
  rpc GetOAuth2Metadata(GetOAuth2MetadataRequest) returns (GetOAuth2MetadataResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
  rpc GetPublicClientConfig(GetPublicClientConfigRequest) returns (GetPublicClientConfigResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
}
service IdentityService {
  rpc UserInfo(UserInfoRequest) returns (UserInfoResponse) {}
}
```
Exact parameters: `GetOAuth2MetadataResponse` = `issuer, authorization_endpoint, token_endpoint, response_types_supported, scopes_supported, token_endpoint_auth_methods_supported, jwks_uri, code_challenge_methods_supported, grant_types_supported, device_authorization_endpoint` (`flyteidl2/auth/auth_service.proto:1427`); `GetPublicClientConfigResponse` = `client_id, redirect_uri, scopes, authorization_metadata_key, service_http_endpoint, audience, dataplane_domain` (`flyteidl2/auth/auth_service.proto:1466`); `UserInfoResponse` = `subject, name, preferred_username, given_name, family_name, email, picture, additional_claims` (`flyteidl2/auth/identity.proto:1516`).

## CacheService (`flyteidl2/cacheservice`)
Keyed cached outputs with reservations; v2 adds org/project/domain scoping (`flyteidl2/cacheservice/cacheservice.proto:1567`, `flyteidl2/cacheservice/v2/cacheservice.proto:1717`):
```proto
service CacheService {
  rpc Get(GetCacheRequest) returns (GetCacheResponse);
  rpc Put(PutCacheRequest) returns (PutCacheResponse);
  rpc Delete(DeleteCacheRequest) returns (DeleteCacheResponse);
  rpc GetOrExtendReservation(GetOrExtendReservationRequest) returns (GetOrExtendReservationResponse);
  rpc ReleaseReservation(ReleaseReservationRequest) returns (ReleaseReservationResponse);
}
```
Exact parameters: `CachedOutput oneof output { output_literals = 1; output_uri = 2; } + metadata`; `Metadata` = `source_identifier, key_map, created_at, last_updated_at` (`flyteidl2/cacheservice/cacheservice.proto:1594`, `flyteidl2/cacheservice/cacheservice.proto:1604`); `PutCacheRequest` = `key, output, overwrite { overwrite, delete_blob, max_age }` (`flyteidl2/cacheservice/cacheservice.proto:1635`); `Reservation` = `key, owner_id, heartbeat_interval, expires_at` (`flyteidl2/cacheservice/cacheservice.proto:1663`); v2 wraps each base request with required `Identifier { org, project, domain }` (`flyteidl2/cacheservice/v2/cacheservice.proto:1738`).

## Go coreutils (`flyteidl2/clients/go/coreutils`)
Constructors and extractors bridging Go natives and `core.Literal` (`flyteidl2/clients/go/coreutils/literals.go:2199`, `flyteidl2/clients/go/coreutils/extract_literal.go:1817`):
```go
func MakePrimitive(v interface{}) (*core.Primitive, error)
func MakeLiteral(v interface{}) (*core.Literal, error)
func ExtractFromLiteral(literal *core.Literal) (interface{}, error)
```
Exact behavior: `MakePrimitive` accepts `int/int64/float64/time.Time/time.Duration/string/bool` (`flyteidl2/clients/go/coreutils/literals.go:2199`); `MakeLiteral` maps `nil` to `Scalar_NoneType`, `[]interface{}` to collection, `map[string]interface{}` to map, `[]byte` to binary (`MESSAGEPACK` tag), `*structpb.Struct` to generic (`flyteidl2/clients/go/coreutils/literals.go:2340`); `MakeBinaryLiteral` tags `MESSAGEPACK`; `MakeLiteralForSimpleType` trims `" \n\t"` and parses primitives/STRUCT/BINARY/ERROR/NONE (`flyteidl2/clients/go/coreutils/literals.go:2314`, `flyteidl2/clients/go/coreutils/literals.go:2546`); `ExtractFromLiteral` unwraps scalar primitives, binary/blob/schema URIs, generic structs, unions (value only), collections, maps, and returns `OffloadedMetadata.Uri` for offloaded literals (`flyteidl2/clients/go/coreutils/extract_literal.go:1817`).

## Cluster (`flyteidl2/cluster`)
Single routing endpoint (`flyteidl2/cluster/payload.proto:3080`, `flyteidl2/cluster/service.proto:3146`):
```proto
service ClusterService {
  rpc SelectCluster(SelectClusterRequest) returns (SelectClusterResponse) {}
}
```
Exact parameters: `SelectClusterRequest oneof resource { org_id = 1; project_id = 2; task_id = 3; action_id = 4; action_attempt_id = 5; app_id = 6; cluster_pool_id = 7; domain_id = 9; cluster_id = 10; queue_id = 11; }` with `Operation { UNSPECIFIED/CREATE_UPLOAD_LOCATION/UPLOAD_INPUTS/GET_ACTION_DATA/QUERY_RANGE_METRICS/CREATE_DOWNLOAD_LINK/TAIL_LOGS/GET_ACTION_ATTEMPT_METRICS/USE_SECRETS/UPLOAD_TRIGGER/GET_IMAGE/TRACKED_RUN_DATA/GET_CLUSTER_CONFIG }` (`flyteidl2/cluster/payload.proto:3080`); response = `cluster_endpoint, cluster` (`flyteidl2/cluster/payload.proto:3125`).

## Common (`flyteidl2/common`)
Shared identifiers, pagination, phases, and authz (`flyteidl2/common/identifier.proto:3302`, `flyteidl2/common/list.proto:3555`, `flyteidl2/common/phase.proto:3645`):
```proto
message ListRequest {
  uint32 limit = 1;
  string token = 2;
  Sort sort_by = 3 [deprecated = true];
  repeated Filter filters = 4;
}
```
Exact parameters:
- `ProjectIdentifier { organization, domain, name }`; `QueueIdentifier { organization, domain, project }` with CEL rule project-requires-domain (`flyteidl2/common/identifier.proto:3302`).
- `Sort { key, Direction direction { DESCENDING = 0; ASCENDING = 1 } }` (default descending) (`flyteidl2/common/list.proto:3555`).
- `User { id, spec, roles [deprecated], policies }`; `UserSpec { first_name, last_name, email, organization, user_handle, groups, photo_url }` (`flyteidl2/common/identity.proto:3486`).
- Satellite files: `authorization.proto` (98 lines), `cache.proto` (14 lines), `configuration.proto` (27 lines), `phase.proto` (49 lines), `policy.proto` (28 lines), `role.proto` (63 lines), `run.proto` (55 lines), `runtime_version.proto` (25 lines) (chunk 3151–3885).

## Connector (`flyteidl2/connector`)
External plugin task lifecycle plus discovery (`flyteidl2/connector/connector.proto:3885`, `flyteidl2/connector/service.proto:4119`):
```proto
service AsyncConnectorService {
  rpc CreateTask(flyteidl2.connector.CreateTaskRequest) returns (flyteidl2.connector.CreateTaskResponse) {}
  rpc GetTask(flyteidl2.connector.GetTaskRequest) returns (flyteidl2.connector.GetTaskResponse) {}
  rpc DeleteTask(flyteidl2.connector.DeleteTaskRequest) returns (flyteidl2.connector.DeleteTaskResponse) {}
  rpc GetTaskMetrics(flyteidl2.connector.GetTaskMetricsRequest) returns (flyteidl2.connector.GetTaskMetricsResponse) {}
  rpc GetTaskLogs(flyteidl2.connector.GetTaskLogsRequest) returns (stream flyteidl2.connector.GetTaskLogsResponse) {}
}
service ConnectorMetadataService {
  rpc GetConnector(flyteidl2.connector.GetConnectorRequest) returns (flyteidl2.connector.GetConnectorResponse) {}
  rpc ListConnectors(flyteidl2.connector.ListConnectorsRequest) returns (flyteidl2.connector.ListConnectorsResponse) {}
}
```
Exact parameters: `TaskExecutionMetadata` = `task_execution_id, namespace, labels, annotations, k8s_service_account, environment_variables, max_attempts, interruptible, interruptible_failure_threshold` (`flyteidl2/connector/connector.proto:3885`).

## Core (`flyteidl2/core`)
Type system, literals, execution, and container specs (`flyteidl2/core/literals.proto:4865`, `flyteidl2/core/types.proto:5624`, `flyteidl2/core/tasks.proto:5327`):
```proto
message Primitive {
  oneof value {
    int64 integer = 1;
    double float_value = 2;
    string string_value = 3;
    bool boolean = 4;
    google.protobuf.Timestamp datetime = 5;
    google.protobuf.Duration duration = 6;
  }
}
enum SimpleType { NONE = 0; INTEGER = 1; FLOAT = 2; STRING = 3; BOOLEAN = 4; DATETIME = 5; DURATION = 6; BINARY = 7; ERROR = 8; STRUCT = 9; }
```
Details: `Blob { metadata, uri }`; `SchemaType.SchemaColumn { name, SchemaColumnType }`; `Resources.ResourceName { UNKNOWN/CPU/GPU/MEMORY/STORAGE/EPHEMERAL_STORAGE }` with `ResourceEntry { name, value }` as k8s quantity (`flyteidl2/core/literals.proto:4865`, `flyteidl2/core/types.proto:5624`, `flyteidl2/core/tasks.proto:5327`); satellite files `artifact_id.proto` (173 lines), `catalog.proto` (64 lines), `execution.proto` (276 lines), `identifier.proto` (81 lines), `interface.proto` (71 lines), `metrics.proto` (21 lines), `security.proto` (149 lines) (chunk 4180–5327).

## DataProxy (`flyteidl2/dataproxy`)
Blob upload/download/link indirection (`flyteidl2/dataproxy/dataproxy_service.proto:5837`):
```proto
service DataProxyService {
  rpc CreateUploadLocation(CreateUploadLocationRequest) returns (CreateUploadLocationResponse) {}
  rpc UploadInputs(UploadInputsRequest) returns (UploadInputsResponse) {}
  rpc CreateDownloadLink(CreateDownloadLinkRequest) returns (CreateDownloadLinkResponse) {}
  rpc GetActionData(GetActionDataRequest) returns (GetActionDataResponse) {}
  rpc TailLogs(TailLogsRequest) returns (stream TailLogsResponse) {}
}
```

## Event (`flyteidl2/event`)
CloudEvents envelope plus execution event stream (327-line `event.proto` truncated; headers at chunk 6098, 6182):
- `cloudevents.proto` (80 lines) carries the CloudEvents envelope; `event.proto` (327 lines) carries execution events. Full bodies were truncated in the chunk, so field lists are not claimed here.

## Codegen scaffolding (`flyteidl2/gen_utils`)
Publishable per-language generation configs (`flyteidl2/gen_utils/python/pyproject.toml:6495`, `flyteidl2/gen_utils/rust/Cargo.toml:6556`, `flyteidl2/gen_utils/ts/package.json:7228`):
- Python: `pyproject.toml` (46 lines), `setup.py` (6 lines), `README.md` (1 line); Rust: `Cargo.toml` (50 lines), `build.rs` (517 lines, truncated), `pyproject.toml` (18 lines), `src/google.rpc.rs` (163 lines, truncated), `src/lib.rs` (121 lines); TS: `Makefile` (7 lines), `package.json` (27 lines), `tsconfig.json` (24 lines) (chunk 6489–7287).

## ImageBuilder (`flyteidl2/imagebuilder`)
Image build contract (`flyteidl2/imagebuilder/service.proto:7507`, `flyteidl2/imagebuilder/definition.proto:7287`, `flyteidl2/imagebuilder/payload.proto:7463`):
```proto
service ImageService {
  rpc GetImage(GetImageRequest) returns (GetImageResponse) {}
}
```

## Logs dataplane (`flyteidl2/logs/dataplane`)
Log line envelope used by app/run tail APIs (`flyteidl2/logs/dataplane/payload.proto:7514`):
- Referenced as `flyteidl2.logs.dataplane.LogsSource`, `LogLine`, `LogLineSource`, `LogLines` by `TailLogsRequest`/`LogLines`/`TailLogsResponse` (`flyteidl2/app/app_logs_payload.proto:562`).

## Notification (`flyteidl2/notification`)
Notification definitions consumed by task run specs (`flyteidl2/notification/definition.proto:7689`, 156 lines), imported by `flyteidl2/task/run.proto` (chunk 9885).

## Org / Project (`flyteidl2/org`, `flyteidl2/project`)
Domain and project management (`flyteidl2/org/domain_service.proto:7894`, `flyteidl2/project/project_service.proto:8647`):
```proto
service DomainService {
  rpc ListDomains(ListDomainsRequest) returns (ListDomainsResponse) {}
  rpc CreateDomain(CreateDomainRequest) returns (CreateDomainResponse) {}
  rpc GetDomain(GetDomainRequest) returns (GetDomainResponse) {}
  rpc UpdateDomain(UpdateDomainRequest) returns (UpdateDomainResponse) {}
  rpc DeleteDomain(DeleteDomainRequest) returns (DeleteDomainResponse) {}
}
service ProjectService {
  rpc CreateProject(CreateProjectRequest) returns (CreateProjectResponse) {}
  rpc UpdateProject(UpdateProjectRequest) returns (UpdateProjectResponse) {}
  rpc GetProject(GetProjectRequest) returns (GetProjectResponse) {}
  rpc ListProjects(ListProjectsRequest) returns (ListProjectsResponse) {}
}
```

## Plugins (`flyteidl2/plugins`)
Per-backend task config messages (chunk 8018–8647): `clustered.proto` (90), `common.proto` (28), `dask.proto` (41), `kubeflow/common.proto` (27), `kubeflow/mpi.proto` (49), `kubeflow/pytorch.proto` (55), `kubeflow/tensorflow.proto` (48), `mpi.proto` (21), `presto.proto` (15), `pytorch.proto` (25), `qubole.proto` (27), `ray.proto` (85), `spark.proto` (43), `tensorflow.proto` (19).

## Secret (`flyteidl2/secret`)
Secret CRUD over org-scoped storage format (`flyteidl2/secret/definition.proto:8790`, `flyteidl2/secret/secret.proto:8983`):
```proto
service SecretService {
  rpc CreateSecret(CreateSecretRequest) returns (CreateSecretResponse) {}
  rpc UpdateSecret(UpdateSecretRequest) returns (UpdateSecretResponse) {}
  rpc GetSecret(GetSecretRequest) returns (GetSecretResponse) {}
  rpc DeleteSecret(DeleteSecretRequest) returns (DeleteSecretResponse) {}
  rpc ListSecrets(ListSecretsRequest) returns (ListSecretsResponse) {}
}
```
Exact parameters: `SecretType { SECRET_TYPE_GENERIC = 0; SECRET_TYPE_IMAGE_PULL_SECRET = 1 }`; `SecretSpec oneof value { string_value = 1; binary_value = 2; } + type`; `SecretIdentifier { name }` pattern `^[-a-zA-Z0-9_]+$`, org-scoped storage `org:<org-name>:name:secret-name` (`flyteidl2/secret/definition.proto:8790`).

## Settings (`flyteidl2/settings`)
Hierarchical org/project/domain settings with a `desc` field-option extension (`flyteidl2/settings/settings_definition.proto:9316`, `flyteidl2/settings/settings_service.proto:9547`):
```proto
service SettingsService {
  rpc GetSettings(GetSettingsRequest) returns (GetSettingsResponse) {}
  rpc GetSettingsForEdit(GetSettingsForEditRequest) returns (GetSettingsForEditResponse) {}
  rpc CreateSettings(CreateSettingsRequest) returns (CreateSettingsResponse) {}
  rpc UpdateSettings(UpdateSettingsRequest) returns (UpdateSettingsResponse) {}
}
```
Exact parameters: extension numbers 1364–1373 reserved for Flyte (`desc` moved off colliding 50000); customer flow doc `settings_customer_flow.md` (393 lines) walks `GetSettings` at org scope → update project → `GetSettings` at project scope → `CreateSettings` at domain scope (chunk 9020–9547).

## Task (`flyteidl2/task`)
Task registration and execution inputs (`flyteidl2/task/task_definition.proto:10149`, `flyteidl2/task/run.proto:9885`, `flyteidl2/task/task_service.proto:10396`):
```proto
service TaskService {
  rpc DeployTask(DeployTaskRequest) returns (DeployTaskResponse) {}
  rpc GetTaskDetails(GetTaskDetailsRequest) returns (GetTaskDetailsResponse) {}
  rpc ListTasks(ListTasksRequest) returns (ListTasksResponse) {}
  rpc ListVersions(ListVersionsRequest) returns (ListVersionsResponse) {}
}
```
Exact parameters: `TaskName { org, project, domain, name }` (name max 255, opaque; use `short_name`/`environment_name` for display) (`flyteidl2/task/task_definition.proto:10149`); `Labels { map values }`, `Annotations { map values }`, `Envs { repeated KeyValuePair values }`, `RawDataStorage` in `run.proto` (`flyteidl2/task/run.proto:9885`); satellite files `common.proto` (194 lines), `environment.proto` (20 lines) (chunk 9663–9885).

## Trigger (`flyteidl2/trigger`)
Scheduled/activatable task launches (`flyteidl2/trigger/trigger_definition.proto:10538`, `flyteidl2/trigger/trigger_service.proto:10664`):
```proto
service TriggerService {
  rpc DeployTrigger(DeployTriggerRequest) returns (DeployTriggerResponse) {}
  rpc GetTriggerDetails(GetTriggerDetailsRequest) returns (GetTriggerDetailsResponse) {}
  rpc GetTriggerRevisionDetails(GetTriggerRevisionDetailsRequest) returns (GetTriggerRevisionDetailsResponse) {}
  rpc ListTriggers(ListTriggersRequest) returns (ListTriggersResponse) {}
  rpc GetTriggerRevisionHistory(GetTriggerRevisionHistoryRequest) returns (GetTriggerRevisionHistoryResponse) {}
  rpc UpdateTriggers(UpdateTriggersRequest) returns (UpdateTriggersResponse) {}
  rpc DeleteTriggers(DeleteTriggersRequest) returns (DeleteTriggersResponse) {}
}
```
Exact parameters: `TriggerSpec oneof input_wrapper { inputs = 2; offloaded_input_data = 7; } + run_spec = 3 + active = 4`; `TriggerMetadata { deployed_by = 1 (required); updated_by = 2 (required) }` (`flyteidl2/trigger/trigger_definition.proto:10538`).

## Workflow (`flyteidl2/workflow`)
Run/action orchestration surface (`flyteidl2/workflow/run_service.proto:11613`, `flyteidl2/workflow/state_service.proto:11980`, `flyteidl2/workflow/queue_service.proto:11039`):
```proto
service RunService {
  rpc CreateRun(CreateRunRequest) returns (CreateRunResponse) {}
  rpc AbortRun(AbortRunRequest) returns (AbortRunResponse) {}
  rpc GetRunDetails(GetRunDetailsRequest) returns (GetRunDetailsResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
  rpc WatchRunDetails(WatchRunDetailsRequest) returns (stream WatchRunDetailsResponse) {}
  rpc GetActionDetails(GetActionDetailsRequest) returns (GetActionDetailsResponse) { option idempotency_level = NO_SIDE_EFFECTS; }
  rpc WatchActionDetails(WatchActionDetailsRequest) returns (stream WatchActionDetailsResponse) {}
}
service StateService {
  rpc Put(PutRequest) returns (PutResponse) {}
  rpc Get(GetRequest) returns (GetResponse) {}
  rpc Watch(WatchRequest) returns (stream WatchResponse) {}
}
service QueueService {
  rpc EnqueueAction(EnqueueActionRequest) returns (EnqueueActionResponse) {}
  rpc AbortQueuedRun(AbortQueuedRunRequest) returns (AbortQueuedRunResponse) {}
  rpc AbortQueuedAction(AbortQueuedActionRequest) returns (AbortQueuedActionResponse) {}
}
```
Further services (same package): `TrackedRunService` (`CreateRun/ReportActions/GetRunDetails/WatchRunDetails/GetActionDetails/WatchActionDetails/ListRuns/WatchRuns/ListActions/WatchActions/AbortRun`) (`flyteidl2/workflow/tracked_run_service.proto:12126`); `InternalRunService` (`RecordAction/RecordActionStream/UpdateActionStatus/UpdateActionStatusStream/RecordActionEvents/RecordActionEventStream`) (`flyteidl2/workflow/internal_run_service.proto:10872`); `EventsProxyService.Record` (`flyteidl2/workflow/events_proxy_service.proto:10837`); `RunLogsService.TailLogs` (`flyteidl2/workflow/run_logs_service.proto:11583`); `TranslatorService.LiteralsToLaunchFormJson` (`flyteidl2/workflow/translator_service.proto:12270`); `Run { action, labels }` with request-labels-merge semantics (`flyteidl2/workflow/run_definition.proto:11123`).

**Truncated in chunk — contents not claimed:** `flyteidl2/app/app_definition.proto` (517 lines, body cut after `Link`), `flyteidl2/clients/go/coreutils/literals.go` (666 lines, cut mid-`MakeLiteralForType`), `flyteidl2/clients/go/coreutils/literals_test.go` (867 lines), `flyteidl2/core/tasks.proto` (605 lines), `flyteidl2/event/event.proto` (327 lines), `flyteidl2/gen_utils/rust/build.rs` (517 lines), `flyteidl2/gen_utils/rust/src/google.rpc.rs` (163 lines), `flyteidl2/settings/settings_customer_flow.md` step-4 tail, `flyteidl2/workflow/run_definition.proto` (582 lines), `flyteidl2/workflow/run_service.proto` (633 lines).

**Covers:** `flyteidl2/actions`, `flyteidl2/app`, `flyteidl2/artifact`, `flyteidl2/auth`, `flyteidl2/cacheservice` (+`v2`), `flyteidl2/clients/go/coreutils`, `flyteidl2/cluster`, `flyteidl2/common`, `flyteidl2/connector`, `flyteidl2/core`, `flyteidl2/dataproxy`, `flyteidl2/event`, `flyteidl2/gen_utils/{python,rust,ts}`, `flyteidl2/imagebuilder`, `flyteidl2/logs/dataplane`, `flyteidl2/notification`, `flyteidl2/org`, `flyteidl2/plugins` (+`kubeflow`), `flyteidl2/project`, `flyteidl2/secret`, `flyteidl2/settings`, `flyteidl2/task`, `flyteidl2/trigger`, `flyteidl2/workflow` (101 source files).
