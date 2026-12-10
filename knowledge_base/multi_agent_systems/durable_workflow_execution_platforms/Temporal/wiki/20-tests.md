[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tests
**In one sentence:** The `tests/` tree is the end-to-end functional test bed for the Temporal server, pairing ~200 suite files that drive the live API with the `testcore` / `testutils` / `xdc` / `ndc` harnesses that boot in-process clusters.
## Key points
- `tests/acquire_shard_test.go:89` builds a dedicated single-shard cluster per test via `testcore.NewEnv` with `WithHistoryShardCount(1)` and `WithPersistenceFaultInjection(fi)` to assert shard-acquisition retry logging.
- Ownership-loss is non-retryable while deadline-exceeded is retryable: `TestOwnershipLost_DoesNotRetry` expects one `tag.IsRetryable(false)` error then `couldn't acquire shard` in `tests/acquire_shard_test.go:105`, and `TestDeadlineExceeded_DoesRetry` requires two `tag.IsRetryable(true)` errors in `tests/acquire_shard_test.go:140`.
- Standalone-activity batch suites share one env builder and one target-selector matrix: `newStandaloneActivityBatchEnv` in `tests/activity_api_batch_terminate_test.go:965` enables the `batch operations` worker service plus CHASM/activity flags, and `batchTargetSelectors()` in `tests/activity_api_batch_terminate_test.go:1100` parametrizes `VisibilityQuery` vs `Executions` vs `TargetExecutions`.
- Batch cancel adds an open-status filter while batch delete does not: `TestActivityBatchCancel_TargetsRunningAndPaused` expects `TotalOperationCount==2` in `tests/activity_api_batch_cancel_test.go:362`, whereas `TestActivityBatchDelete_IncludesNonRunning` expects count 2 including the completed activity in `tests/activity_api_batch_delete_test.go:515`.
- `TestEnv` in `tests/testcore/test_env.go:625` is the central harness interface (`Namespace()`, `FrontendClient()`, `AdminClient()`, `GetTestCluster()`, `OverrideDynamicConfig()`, `InjectHook()`), configured by `TestOption` functions such as `WithDedicatedCluster()` in `tests/testcore/test_env.go:690` and `WithWorkerService()` in `tests/testcore/test_env.go:732`.
- `tests/testcore/clients.go:70` lazily dials per-service gRPC clients (`AdminClient`, `FrontendClient`, `HistoryClient`, `MatchingClient`) behind `sync.Once` guards (`ensureFrontend`, `ensureHistory`, `ensureMatching`).
- Cross-cluster replication is exercised by dedicated sub-packages: `clustersConfig()` in `tests/ndc/cluster_config.go:15` builds multi-cluster configs with `EnableGlobalNamespace:true`, and `tests/xdc/base.go` plus `tests/ndc/ndc_test.go` drive failover/replication flows (contents truncated in chunk, see note below).
- Test-run tuning is explicit flags/constants/fault hooks: `persistenceType` / `persistenceDriver` / `enableFaultInjection` in `tests/testcore/flag.go:22`, `DefaultPageSize=5`, `ClientSuiteLimit=10`, `WaitForESToSettle=4s` in `tests/testcore/constants.go:4`, and `RequestFault` / `ResponseFault` / `HTTPRequestFault` / `HTTPResponseFault` plus never-fired fault detection in `tests/testcore/fault_injection.go:51`.
---
## Functional suites (top-level `*_test.go`)
Top-level suites each declare a `parallelsuite.Suite` and drive the public `WorkflowService` API through `testcore.NewEnv`, e.g.:

```go
logs := s.newEnv((&config.FaultInjection{}).
    WithError(config.ShardStoreName, "UpdateShard", "ShardOwnershipLost", 1.0))
```
`tests/acquire_shard_test.go:106`

```go
func (s *MaxBufferedEventSuite) opts() []testcore.TestOption {
    return []testcore.TestOption{
        testcore.WithSdkWorker(),
        testcore.WithDynamicConfig(dynamicconfig.MaximumBufferedEventsSizeInBytes, 10*1024*1024),
        testcore.WithDynamicConfig(dynamicconfig.MutableStateSizeLimitError, 410*1024),
    }
}
```
`tests/max_buffered_event_test.go:166`

Fully observed in chunk: `tests/acquire_shard_test.go:1`, `tests/activity_api_batch_cancel_test.go:1`, `tests/activity_api_batch_delete_test.go:1`, `tests/activity_api_batch_security_test.go:1` (per-namespace task-queue guard asserting `WORKFLOW_TASK_FAILED_CAUSE_BAD_SCHEDULE_ACTIVITY_ATTRIBUTES` at `tests/activity_api_batch_security_test.go:59`), `tests/activity_driver_test.go:1` (model-refusal and synctest driver-context tests), `tests/matching_utils.go:1` (`runWithMatchingBehaviors`, `syncDeploymentVersionToTaskQueues` at `tests/matching_utils.go:73`), `tests/max_buffered_event_test.go:1` (101-signal buffered-event limit).

## Activity API and batch operations
`tests/activity_api_batch_terminate_test.go:959` defines the shared helpers reused by the cancel/delete/terminate batch suites:

```go
func newStandaloneActivityBatchEnv(t *testing.T) *standaloneActivityEnv {
    return newStandaloneActivityBatchEnvWithBatchOperations(t, true)
}
```
`tests/activity_api_batch_terminate_test.go:965`

```go
type batchTargetSelector struct {
    name string
    apply func(t *testing.T, env *standaloneActivityEnv, ctx context.Context, activityType string, activities []startedActivity, req *workflowservice.StartBatchOperationRequest) (expectedQuery string, expectedExecutions []*commonpb.Execution)
}
```
`tests/activity_api_batch_terminate_test.go:1091`

Target matrix (`tests/activity_api_batch_terminate_test.go:1100`): `VisibilityQuery` (`ActivityType = '<type>'`, waits via `ListActivityExecutions` until `WaitForESToSettle`), `Executions` (deprecated `req.Executions` of `WorkflowExecution{WorkflowId, RunId}`), `TargetExecutions` (`req.TargetExecutions` of `Execution{Type: EXECUTION_TYPE_ACTIVITY, BusinessId, RunId}`). Type checking is covered by `TestActivityBatchTerminate_TargetExecutionTypeMismatch` (`tests/activity_api_batch_terminate_test.go:1213`, truncated). Reset/unpause suites use `BatchOperationResetActivities{Activity, KeepPaused}` with `VisibilityQuery: WorkflowType='<name>'` (`tests/activity_api_batch_reset_test.go:661`).

## Harness: `tests/testcore/`
`testcore` boots the in-process server and exposes it to suites:

```go
type Env interface {
    Namespace() namespace.Name
    FrontendClient() workflowservice.WorkflowServiceClient
    AdminClient() adminservice.AdminServiceClient
    GetTestCluster() *TestCluster
    OverrideDynamicConfig(setting dynamicconfig.GenericSetting, value any) (cleanup func())
    InjectHook(hook testhooks.Hook) (cleanup func())
}
```
`tests/testcore/test_env.go:625`

| File | Role |
|---|---|
| `tests/testcore/test_env.go:642` | `TestEnv` struct, `TestOption` / `testOptions`, `WithDedicatedCluster`, `WithWorkerService`, `WithDynamicConfig`, `WithPersistenceFaultInjection` |
| `tests/testcore/clients.go:46` | Lazy `frontend` / `history` / `matching` gRPC clients via `newConn`, `ensureFrontend`, `ensureHistory`, `ensureMatching` |
| `tests/testcore/constants.go:4` | `DefaultPageSize=5`, `PprofTestPort=7000`, `TlsCertCommonName`, `ClientSuiteLimit=10`, `WaitForESToSettle=4s` |
| `tests/testcore/context.go:23` | `NewContext(parent...)` with RPC timeout/version headers |
| `tests/testcore/dynamic_config_overrides.go:69` | Cluster-wide `defaultDynamicConfigOverrides` map (RPS limits, scanner disables, scheduler worker counts of 64) |
| `tests/testcore/flag.go:22` | CLI flags (see config table below) |
| `tests/testcore/fault_injection.go:51` | `RequestFault`, `ResponseFault`, `HTTPRequestFault`, `HTTPResponseFault`, `faultTracker` never-fired check |
| `tests/testcore/onebox.go`, `test_cluster.go`, `test_cluster_pool.go`, `functional_test_base.go`, `taskpoller.go`, `metric_capture.go`, `history_task_recorder.go`, `matching_behavior.go` | Cluster lifecycle, polling, metrics/history capture (truncated in chunk) |

Config/flag table:

| Setting / flag | Default / value in chunk | Source |
|---|---|---|
| `-persistenceType` | `sql` (`nosql` or `sql`) | `tests/testcore/flag.go:22` |
| `-persistenceDriver` | `sqlite` (`cassandra`, `mysql8`, `postgres12`, `sqlite`) | `tests/testcore/flag.go:23` |
| `-enableFaultInjection` | `""` | `tests/testcore/flag.go:24` |
| `FrontendRPS` override | `3000` | `tests/testcore/dynamic_config_overrides.go:70` |
| `WorkflowTaskHeartbeatTimeout` override | `5 * time.Second` | `tests/testcore/dynamic_config_overrides.go:80` |
| `LEAK_ITERS`, `LEAK_ITERS_WARMUP`, `LEAK_OUTPUT_DIR`, `LEAK_GC_SETTLE_TIMEOUT`, `LEAK_HEAP_DUMP` | required env for `TestClusterShutdownLeak` | `tests/leakcheck/leak_test.go:78` |

## Replication: `tests/xdc/` and `tests/ndc/`
`tests/ndc/cluster_config.go:15` builds the NDC topology fully visible in chunk:

```go
func clustersConfig(clusterNames ...string) []*testcore.TestClusterConfig {
    clusterInformation[cn] = cluster.ClusterInformation{
        Enabled: true, InitialFailoverVersion: int64(i + 1),
        RPCAddress: fmt.Sprintf("nowhere%d:7134", i+1),
    }
    // ...
    ClusterMetadata: cluster.Config{EnableGlobalNamespace: true, FailoverVersionIncrement: 10, ...}
    HistoryConfig: testcore.HistoryConfig{NumHistoryShards: 1},
}
```
`tests/ndc/cluster_config.go:15`

All other `xdc/` and `ndc/` bodies (`ndc_test.go`, `replication_*`, `failover_test.go`, `base.go`, `parent_child_harness.go`, stream/timeskipping/user-data suites) were truncated in the chunk; only file names and line counts are attested, so no behavioral claims are made about them here.

## Small helpers: `testutils`, `leakcheck`, `mixedbrain`, `passivepath`
- `tests/testutils/certificate.go:1` generates 1-day test X.509 CAs/server certs (`generateSelfSignedX509CA`, `generateServerX509UsingCAAndSerialNumber`); `tls.go`, `io.go`, `source_root.go` are small companions (`tests/testutils/tls.go:1`, `tests/testutils/io.go:1`, `tests/testutils/source_root.go:1`).
- `tests/leakcheck/leak_test.go:78` (`TestClusterShutdownLeak`) builds/tears down one dedicated cluster per iteration (`buildRunTeardownCluster` at `tests/leakcheck/leak_test.go:167` with `WithDedicatedCluster()`) and asserts no goroutine/object leaks via `goleak` + `objectleak`.
- `tests/mixedbrain/` is a separate Go module (`go.mod`, `go.sum`) with `build_util.go`, `log_scan_util.go`, `proxy_util.go`, `server_util.go`, `mixed_brain_test.go` (fully visible small files in chunk).
- `tests/passivepath/` (`cluster.go`, `context.go`, `harness.go`, `harness_test.go`, `server_test.go`, `worker_versioning_test.go`) and `tests/activity_driver.go`, `tests/activity_standalone_driver.go`, `tests/activity_workflow_driver.go`, `tests/workflow_utils.go`, `tests/update_workflow_utils.go` provide driver/harness helpers; their bodies beyond headers were truncated except `tests/activity_driver_test.go:1` and `tests/matching_utils.go:1`.

## Truncation note
The chunk attests 201 source files but renders full bodies only for small files (all files named under Key points / subsections above plus `mixedbrain/*`, `testcore/constants.go`, `testcore/context.go`, `testcore/flag.go`, `testcore/fault_injection.go`, `ndc/cluster_config.go`). Every other file body was cut with a `... (truncated, N more characters)` marker, including but not limited to: `activity_api_batch_reset_test.go`, `activity_api_batch_terminate_test.go` (past line ~1218), `activity_api_batch_unpause_test.go`, `activity_api_batch_update_options_test.go`, `activity_api_pause_test.go`, `activity_api_reset_test.go`, `activity_api_rules_test.go`, `activity_api_update_test.go`, `activity_driver.go`, `activity_metrics_parity_test.go`, `activity_parity_test.go`, `activity_standalone_driver.go`, `activity_test.go`, `activity_workflow_driver.go`, `advanced_visibility_test.go`, `archival_test.go`, `callbacks_test.go`, `chasm_test.go`, `child_workflow_test.go`, `client_misc_test.go`, `continue_as_new_test.go`, `cron_test.go`, `gethistory_test.go`, `links_test.go`, `ndc/ndc_test.go`, `nexus_workflow_test.go`, `nexus_workflow_update_test.go`, `nexus_standalone_test.go`, `partition_scaling_test.go`, `pause_workflow_execution_test.go`, `priority_fairness_test.go`, `reset_workflow_test.go`, `schedule_migration_test.go`, `signal_workflow_test.go`, `sizelimit_test.go`, `task_queue_stats_test.go`, `task_queue_test.go`, `testcore/functional_test_base.go`, `testcore/test_env.go` (past line ~160), `testcore/test_cluster.go`, `testcore/onebox.go`, `timeskipping_*`, `versioning_test.go`, `versioning_test_env.go`, `worker_deployment_test.go`, `worker_deployment_version_test.go`, `workflow_test.go`, `xdc/failover_test.go`, `xdc/parent_child_harness.go`, and all remaining `xdc/*` suites. No claims about cut bodies are made above.

**Covers:** `tests/` functional suites, `tests/testcore/`, `tests/testutils/`, `tests/leakcheck/`, `tests/mixedbrain/`, `tests/passivepath/`, `tests/ndc/`, `tests/xdc/`
