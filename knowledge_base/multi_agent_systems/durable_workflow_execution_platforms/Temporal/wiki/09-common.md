[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Common
**In one sentence:** The `common/` component is Temporal's shared library layer providing activity-option merges, resilience primitives, API metadata, archival, auth/authz, caches, collections, clocks, config, and persistence helpers used by all server services.
## Key points
- `MergeActivityOptions(mergeInto, mergeFrom *activitypb.ActivityOptions, updateFields map[string]struct{})` applies only the field-mask paths in `updateFields` in place and returns `InvalidArgument` when a required parent (`TaskQueue`, `Priority`, `RetryPolicy`) is nil in `mergeFrom` (common/activityoptions/merge.go:15).
- `MovingWindowAvgImpl` records timestamped `int64` values in a bounded ring buffer and `Average()` expires entries older than `windowSize` under a mutex, returning `0` when `count == 0`; a noop implementation always records nothing and returns `0` (common/aggregate/moving_window_average.go:12, common/aggregate/moving_window_average.go:41, common/aggregate/noop_moving_window_average.go:10).
- `common/api` classifies every RPC with `MethodMetadata{Scope, Access, Polling}`, where `Scope` is `ScopeNamespace`/`ScopeCluster`, `Access` is `ReadOnly`/`Write`/`Admin` (advisory), and `Polling` is `None`/`Capable`/`Always`, keyed by service prefixes such as `WorkflowServicePrefix` and `HistoryServicePrefix` (common/api/metadata.go:11, common/api/metadata.go:31, common/api/metadata.go:61).
- `common/archiver` defines `HistoryArchiver{Archive, Get, ValidateURI}` and `VisibilityArchiver{Archive, Query, ValidateURI}` over a `URI` interface (`Scheme/Path/Hostname/Port/Username/Password/String/Opaque/Query`), with built-in `filestore`/`gcloud`/`s3store` backends plus `WithCustomHistoryArchiverFactory`/`WithCustomVisibilityArchiverFactory` injection (common/archiver/interface.go:34, common/archiver/uri.go:11, common/archiver/README.md:10).
- `common/authorization` authorizes via `Authorizer.Authorize(ctx, caller *Claims, target *CallTarget)` returning `Result{Decision, Reason, Principal}`, with `CallTarget{APIName, Namespace, NexusEndpointName, Request}`, bitmask `Role{Worker, Reader, Writer, Admin}`, and `GetAuthorizerFromConfig` selecting `noop` vs `default` (common/authorization/authorizer.go:19, common/authorization/roles.go:8, common/authorization/authorizer.go:60).
- `common/cache` exposes `Cache{Get, Put, PutIfNotExist, Delete, Release, Iterator, Size}` with `Options{TTL, Pin, TimeSource, OnPut, OnEvict, BackgroundEvict}`, while `common/collection` provides generic `Queue[T]`, `ConcurrentTxMap`, `MapIterator/MapEntry`, and `common/clock` provides testable `TimeSource{Now, Since, AfterFunc, NewTimer}` (common/cache/cache.go:11, common/collection/interface.go:5, common/clock/time_source.go:10).
- `common/config` validates archival with `Archival{History, Visibility}` states `"enabled"/"disabled"/"paused"` and `isArchivalConfigValid`, and `common/constants.go` fixes shared IDs and timeouts such as `FirstEventID=1`, `BufferedEventID=-123`, `DefaultLongPollTimeout=60s`, `MinLongPollTimeout=2s` (common/config/archival.go:9, common/constants.go:9, common/constants.go:27).
---
## Activity options merge (`activityoptions/`)
`MergeActivityOptions` signature and contract, verbatim (common/activityoptions/merge.go:9):

```go
// MergeActivityOptions applies the fields specified in updateFields from mergeFrom into mergeInto in-place.
// updateFields is a map of camelCase JSON field paths, as returned by util.ParseFieldMask
// Returns an error if a required parent field (TaskQueue, Priority, RetryPolicy) is nil in mergeFrom
// when a sub-field of that parent is listed in updateFields.
//
//nolint:revive // cyclomatic: field-mask application requires explicit handling of each supported field
func MergeActivityOptions(mergeInto, mergeFrom *activitypb.ActivityOptions, updateFields map[string]struct{}) error {
```

Supported paths with exact parameter names (common/activityoptions/merge.go:16):

| `updateFields` path | Effect on `mergeInto` | Missing-parent error |
|---|---|---|
| `taskQueue.name` | copies `Name` or whole `TaskQueue` when nil | `TaskQueue is not provided` |
| `scheduleToCloseTimeout`, `scheduleToStartTimeout`, `startToCloseTimeout`, `heartbeatTimeout`, `startDelay` | direct assignment from `mergeFrom` | none |
| `priority` | whole-message assignment | none |
| `priority.priorityKey`, `priority.fairnessKey`, `priority.fairnessWeight` | per-field copy, allocating `&commonpb.Priority{}` when nil | `Priority is not provided` |
| `retryPolicy` | whole-message assignment | `RetryPolicy is not provided` |
| `retryPolicy.initialInterval`, `retryPolicy.backoffCoefficient`, `retryPolicy.maximumInterval`, `retryPolicy.maximumAttempts` | per-field copy, allocating `&commonpb.RetryPolicy{}` when nil | `RetryPolicy is not provided` |

Intentionally not offered for update per the reflection coverage test (common/activityoptions/merge_test.go:190): `taskQueue`, `taskQueue.kind`, `taskQueue.normalName` (internal routing), and `retryPolicy.nonRetryableErrorTypes` (repeated-field set/clear semantics).

## Resilience primitives (`aggregate/`, `backoff/`, `circuitbreaker/`)
Moving-window average interface and constructor, verbatim (common/aggregate/moving_window_average.go:8):

```go
MovingWindowAverage interface {
    Record(val int64)
    Average() float64
}
```

```go
func NewMovingWindowAvgImpl(
    windowSize time.Duration,
    maxBufferSize int,
) *MovingWindowAvgImpl {
```

`Record(val int64)` appends `timestampedData{timestamp: time.Now(), value: val}` at `tailIdx`, advances modulo `maxBufferSize`, and on wrap evicts the oldest entry (`sum`/`count` adjusted, `headIdx` advanced) (common/aggregate/moving_window_average.go:23). `Average()` locks, calls `expireOldValuesLocked()` (drops entries with `time.Since(timestamp) >= windowSize`), and returns `float64(sum)/float64(count)` or `0` (common/aggregate/moving_window_average.go:33).

Cron backoff helpers, verbatim signatures (common/backoff/cron.go:12):

```go
const NoBackoff = time.Duration(-1)
func ValidateSchedule(cronSchedule string) error
func GetBackoffForNextSchedule(cronSchedule string, scheduledTime time.Time, now time.Time) time.Duration
func GetBackoffForNextScheduleNonNegative(cronSchedule string, scheduledTime time.Time, now time.Time) time.Duration
```

`ValidateSchedule` returns nil for `""`, otherwise `cron.ParseStandard` and rejects unsatisfiable schedules with `InvalidArgument`; `GetBackoffForNextSchedule` returns `NoBackoff` for empty/unparseable/unsatisfiable schedules and otherwise rounds up to whole seconds via `convert.Int64Ceil` (common/backoff/cron.go:12, common/backoff/cron.go:29).

## API metadata (`api/`)
`MethodMetadata` struct and enums, verbatim (common/api/metadata.go:11):

```go
MethodMetadata struct {
    Scope Scope
    Access Access
    Polling Polling
}
```

| Enum | Values |
|---|---|
| `Scope` | `ScopeUnknown`, `ScopeNamespace` (request has string `Namespace`), `ScopeCluster` (request must not) (common/api/metadata.go:31) |
| `Access` | `AccessUnknown`, `AccessReadOnly`, `AccessWrite`, `AccessAdmin` — advisory, default authorizer checks roles in claims (common/api/metadata.go:37) |
| `Polling` | `PollingUnknown`, `PollingNone`, `PollingCapable`, `PollingAlways` (common/api/metadata.go:44) |

Service prefixes, verbatim (common/api/metadata.go:50):

```go
WorkflowServicePrefix = "/temporal.api.workflowservice.v1.WorkflowService/"
OperatorServicePrefix = "/temporal.api.operatorservice.v1.OperatorService/"
HistoryServicePrefix  = "/temporal.server.api.historyservice.v1.HistoryService/"
AdminServicePrefix    = "/temporal.server.api.adminservice.v1.AdminService/"
MatchingServicePrefix = "/temporal.server.api.matchingservice.v1.MatchingService/"
NexusServicePrefix = "/temporal.api.nexusservice.v1.NexusService/"
```

Examples: `PollWorkflowTaskQueue` and `PollActivityTaskQueue` are `{ScopeNamespace, AccessWrite, PollingAlways}`; `GetWorkflowExecutionHistory` is `{ScopeNamespace, AccessReadOnly, PollingCapable}`; `ListNamespaces`/`GetClusterInfo` are `ScopeCluster` (common/api/metadata.go:61). Tests enforce that every `WorkflowServiceServer`/`OperatorServiceServer` method has metadata and that `ScopeNamespace` methods carry a string `Namespace` field (common/api/metadata_test.go:16, common/api/metadata_test.go:26).

## Archiver framework (`archiver/`)
Core interfaces, verbatim (common/archiver/interface.go:34):

```go
HistoryArchiver interface {
    Archive(ctx context.Context, uri URI, request *ArchiveHistoryRequest, opts ...ArchiveOption) error
    Get(ctx context.Context, url URI, request *GetHistoryRequest) (*GetHistoryResponse, error)
    ValidateURI(uri URI) error
}
```

```go
VisibilityArchiver interface {
    Archive(ctx context.Context, uri URI, request *archiverspb.VisibilityRecord, opts ...ArchiveOption) error
    Query(ctx context.Context, uri URI, request *QueryVisibilityRequest, saTypeMap searchattribute.NameTypeMap) (*QueryVisibilityResponse, error)
    ValidateURI(uri URI) error
}
```

Request shapes: `ArchiveHistoryRequest{ShardID, NamespaceID, Namespace, WorkflowID, RunID, BranchToken, NextEventID, CloseFailoverVersion}`; `GetHistoryRequest{NamespaceID, WorkflowID, RunID, CloseFailoverVersion, NextPageToken, PageSize}` → `GetHistoryResponse{HistoryBatches, NextPageToken}`; `QueryVisibilityRequest{NamespaceID, PageSize, NextPageToken, Query}` → `QueryVisibilityResponse{Executions, NextPageToken}` (common/archiver/interface.go:12). `HistoryArchiver.Archive` runs after retention; `VisibilityArchiver.Archive` runs on close, may run multiple times after conflict resolution, and must be lossless (no in-memory batching lost on restart); `Query` accepts SQL-like strings with a 3-minute context budget (common/archiver/interface.go:34).

`URI` interface, verbatim (common/archiver/uri.go:11):

```go
URI interface {
    Scheme() string
    Path() string
    Hostname() string
    Port() string
    Username() string
    Password() string
    String() string
    Opaque() string
    Query() map[string][]string
}
```

`NewURI(s string)` parses via `url.ParseRequestURI` (common/archiver/uri.go:27). Archival cluster state is `ArchivalDisabled`/`ArchivalPaused`/`ArchivalEnabled` with `ArchivalConfig{ClusterConfiguredForArchival, GetClusterState, ReadEnabled, GetNamespaceDefaultState, GetNamespaceDefaultURI, StaticClusterState}` built by `NewArchivalMetadata(dc, historyState, historyReadEnabled, visibilityState, visibilityReadEnabled, namespaceDefaults)` (common/archiver/archival_metadata.go:40, common/archiver/archival_metadata.go:62). Custom injection uses `CustomHistoryArchiverFactory` / `CustomVisibilityArchiverFactory` with `NewCustomHistoryArchiverParams{Scheme, ExecutionManager, Logger, MetricsHandler, Configs}` and `NewCustomVisibilityArchiverParams{Scheme, Logger, MetricsHandler, Configs}`, registered via `temporal.WithCustomHistoryArchiverFactory` / `temporal.WithCustomVisibilityArchiverFactory`; custom factories take precedence, `ErrUnknownScheme` falls back to built-ins (common/archiver/README.md:88).

| Backend dir | Contents in chunk |
|---|---|
| `archiver/filestore/` | `history_archiver.go`, `visibility_archiver.go`, `query_parser.go`, `util.go` + tests/mocks (common/archiver/filestore/history_archiver_test.go:1, common/archiver/filestore/visibility_archiver_test.go:1) |
| `archiver/gcloud/` | `history_archiver.go`, `visibility_archiver.go`, `query_parser.go`, `util.go`, `connector/client.go`, `connector/client_delegate.go` + tests/mocks |
| `archiver/s3store/` | `history_archiver.go`, `visibility_archiver.go`, `query_parser.go`, `util.go`, `s3iface.go`, `mocks/s3api.go` + tests |
| `archiver/provider/` | `ArchiverProvider` wiring built-ins to URI schemes (common/archiver/README.md:72) |

## Auth and authorization (`auth/`, `authorization/`)
`CallTarget` and `Authorizer`, verbatim (common/authorization/authorizer.go:19):

```go
type CallTarget struct {
    APIName string
    Namespace string
    NexusEndpointName string
    Request any
}
```

```go
type Authorizer interface {
    Authorize(ctx context.Context, caller *Claims, target *CallTarget) (Result, error)
}
```

`Result{Decision, Reason, Principal}` with `DecisionDeny = iota+1` / `DecisionAllow`; `GetAuthorizerFromConfig` maps `""` → `NewNoopAuthorizer()`, `"default"` → `NewDefaultAuthorizer()`, else `unknown authorizer` error (common/authorization/authorizer.go:12, common/authorization/authorizer.go:60). Roles and claims, verbatim (common/authorization/roles.go:8):

```go
const (
    RoleWorker = Role(1 << iota)
    RoleReader
    RoleWriter
    RoleAdmin
    RoleUndefined = Role(0)
)
```

```go
type Claims struct {
    Subject string
    System Role
    Namespaces map[string]Role
    Extensions any
    AuthType string
}
```

TLS helpers live in `common/auth/tls.go` and `common/auth/tls_config_helper.go` with `testdata/` certs (`ca.crt`, `localhost.crt`, `localhost.cnf`); the authz `interceptor.go` (418 lines) enforces decisions on RPCs (common/auth/tls_config_helper.go:1, common/authorization/interceptor.go:1).

## Cache, collections, clock (`cache/`, `collection/`, `clock/`)
`Cache` interface, verbatim (common/cache/cache.go:11):

```go
type Cache interface {
    Get(key any) any
    Put(key any, value any) any
    PutIfNotExist(key any, value any) (any, error)
    Delete(key any)
    Release(key any)
    Iterator() Iterator
    Size() int
}
```

`Options{TTL, Pin, TimeSource, OnPut, OnEvict, BackgroundEvict}` and `SimpleOptions{RemovedFunc}` tune eviction; `Iterator{Close, HasNext, Next}` yields `Entry{Key, Value, CreateTime}` (common/cache/cache.go:40). `collection` adds `Queue[T]{Peek, Add, Remove, IsEmpty, Len}`, `ConcurrentTxMap{Get, Contains, Put, PutIfNotExist, Remove, GetAndDo, PutOrDo, RemoveIf, Iter, Len}`, plus `PriorityQueue`, `PagingIterator`, `OnceMap`, `SyncMap`, `IndexedTakeList`, `SortedSetManager` (common/collection/interface.go:5). `clock.TimeSource`, verbatim (common/clock/time_source.go:10):

```go
TimeSource interface {
    Now() time.Time
    Since(t time.Time) time.Duration
    AfterFunc(d time.Duration, f func()) Timer
    NewTimer(d time.Duration) (<-chan time.Time, Timer)
}
```

with `RealTimeSource` UTC implementation and `EventTimeSource`/`TimeSkippingTimeSource`/`HybridLogicalClock` variants for tests (common/clock/time_source.go:28, common/clock/event_time_source.go:1, common/clock/hybrid_logical_clock/hybrid_logical_clock.go:1).

## Config, constants, shared helpers (`config/`, `dynamicconfig/`, `contextutil/`, `convert/`, `checksum/`, `callbacks/`)
Archival validation, verbatim (common/config/archival.go:9):

```go
const (
    ArchivalEnabled = "enabled"
    ArchivalDisabled = "disabled"
    ArchivalPaused = "paused"
)
```

`Archival.Validate(namespaceDefaults)` requires history and visibility each satisfy `isArchivalConfigValid(clusterStatus, enableRead, namespaceDefaultStatus, namespaceDefaultURI, specifiedProvider)` or returns `invalid history/visibility archival config` (common/config/archival.go:16). Shared event/time constants, verbatim (common/constants.go:9):

```go
FirstEventID int64 = 1
LastEventID int64 = math.MaxInt64
EmptyEventID int64 = 0
EmptyVersion int64 = 0
EndEventID int64 = 1<<63 - 1
BufferedEventID int64 = -123
TransientEventID int64 = -124
```

Long-poll defaults: `DefaultLongPollTimeout = 60s`, `DefaultLongPollBuffer = 1s`, `MinLongPollTimeout = 2s`, `CriticalLongPollTimeout = 10s`; schedule limits `ScheduleNotesSizeLimit = 1000`, `ScheduledTaskMinPrecision = Millisecond` (common/constants.go:27). `contextutil` propagates deadlines/metadata, `convert` does numeric coercions, `checksum/crc.go` computes CRCs, `callbacks/{address,kind,validator}.go` validates callback addresses, and `common/util.go` (819 lines) holds misc helpers (common/contextutil/deadline.go:1, common/convert/convert.go:1, common/checksum/crc.go:1, common/callbacks/validator.go:1).

## Truncation note
The chunk contains 1254 source files but most large files were truncated in the chunk excerpt; the following were cut instead of guessed (representative, 194 truncated sections total): `common/api/metadata.go`, `common/archiver/filestore/*_test.go`, `common/archiver/gcloud/*`, `common/archiver/s3store/*`, `common/authorization/interceptor.go`, `common/backoff/retrypolicy.go`, `common/cache/lru.go`, `common/cluster/metadata.go`, `common/config/config.go`, `common/dynamicconfig/constants.go` (3862 lines), `common/dynamicconfig/collection.go`, `common/log/tag/tags.go`, `common/metrics/*`, `common/namespace/**/*`, `common/nexus/**/*`, and the bulk of `common/persistence/**/*` (406 files including `data_interfaces.go`, `execution_manager.go`, `cassandra/*`, `nosql/*`), plus `common/rpc/*`, `common/quotas/*`, `common/tasks/*`, `common/telemetry/*`, `common/testing/*`, and `common/util.go`.

**Covers:** `common/activityoptions/`, `common/aggregate/`, `common/api/`, `common/archiver/` (`archival_metadata.go`, `constants.go`, `history_iterator.go`, `interface.go`, `options.go`, `uri.go`, `util.go`, `filestore/`, `gcloud/`, `s3store/`, `provider/`), `common/auth/`, `common/authorization/`, `common/backoff/`, `common/cache/`, `common/callbacks/`, `common/channel/`, `common/checksum/`, `common/circuitbreaker/`, `common/client_cache.go`, `common/clock/`, `common/cluster/`, `common/codec/`, `common/collection/`, `common/config/`, `common/constants.go`, `common/contextutil/`, `common/convert/`, `common/daemon.go`, `common/deadlock/`, `common/debug/`, `common/definition/`, `common/dynamicconfig/`, `common/effect/`, `common/enums/`, `common/failure/`, `common/fastrand/`, `common/finalizer/`, `common/future/`, `common/goro/`, `common/headers/`, `common/health/`, `common/limiter/`, `common/links/`, `common/locks/`, `common/log/`, `common/masker/`, `common/membership/`, `common/metrics/`, `common/namespace/`, `common/nexus/`, `common/number/`, `common/payload/`, `common/payloads/`, `common/persistence/` (406 files, largely truncated), `common/pingable/`, `common/pprof/`, `common/predicates/`, `common/primitives/`, `common/priorities/`, `common/protocol/`, `common/quotas/`, `common/resolver/`, `common/resource/`, `common/retrypolicy/`, `common/routing/`, `common/rpc/`, `common/sdk/`, `common/searchattribute/`, `common/serviceerror/`, `common/shuffle/`, `common/softassert/`, `common/sqlquery/`, `common/stats/`, `common/stream_batcher/`, `common/taskqueue/`, `common/tasks/`, `common/tasktoken/`, `common/telemetry/`, `common/testing/`, `common/timer/`, `common/tqid/`, `common/util.go`, `common/versioninfo/`, `common/wideevents/`, `common/worker_versioning/`, `common/workercommands/`
