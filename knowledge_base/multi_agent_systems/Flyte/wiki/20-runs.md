[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# runs
**In one sentence:** The runs service is the Flyte v2 execution-record store and `RunService`/`TaskService`/`TriggerService` API front end that persists runs (as root actions), actions, events, tasks, triggers, and settings in Postgres/SQLite and streams live updates to watchers.
## Key points
- Runs are root actions: `GetRun` selects the row with `parent_action_name IS NULL` (`runs/repository/impl/action.go:9`), `type Run = Action` aliases the two (`runs/repository/models/action.go:176`), and the root action name constant is `"a0"` (`runs/repository/impl/action.go:6`, `runs/service/run_service.go:18`).
- `runs/setup.go:Setup` mounts all handlers on one mux — `RunService`, `InternalRunService`, `TaskService`, `IdentityService`, `AuthMetadataService`, `TriggerService`, `ProjectService`, `SettingsService` — plus the `/.well-known/oauth-authorization-server` endpoint (`runs/setup.go:111-160`).
- `CreateRun` accepts a `RunId`, `ProjectId` (auto-generates `r<suffix>` via `generateRunName`), `TaskId`, `TaskSpec`, or `TriggerName`, stamps `runSpec.RunStartTime` only for SDK >= 2.3.6, and computes `inputPrefix`/`runOutputBase` from `storagePrefix` or `runSpec.runBaseDir` before insert (`runs/service/run_service.go:31-65`, `runs/service/run_service.go:153-180`).
- Aborts only mark the targeted row `ABORTED` plus `abort_requested_at`; K8s cascades CRD deletion to descendants via OwnerReferences and the action-service informer marks them `ABORTED` in the DB (`runs/repository/interfaces/action.go:5-6`, `runs/repository/impl/action.go:22-29`).
- Live updates use Postgres `LISTEN/NOTIFY` with subscriber maps (`runSubscribers`, `actionSubscribers`), bounded pending queues (`pendingActions`/`pendingRuns`, `pendingCh`), and a `NotificationConfig` of `bufferLimit`/`retryMinBackoff`/`retryMaxBackoff` (`runs/repository/impl/action.go:40-58`, `runs/repository/impl/action.go:16-23`).
- The trigger scheduler resyncs active `TYPE_SCHEDULE` triggers every `ResyncInterval`, reconciles one cron job per trigger keyed `project/domain/taskName/name`, and fires rate-limited idempotent `CreateRun` calls with deterministic `r<fnv64>` names (`runs/scheduler/core/schedule_syncer.go:35-79`, `runs/scheduler/core/scheduler.go:50-145`, `runs/scheduler/executor/trigger_executor.go:33-48`, `runs/scheduler/executor/trigger_executor.go:104-112`).
- Identity is attribution-only and proxy-trusting: `identityFromHeaders` reads `ClaimsJWTHeader` (`X-Amzn-Oidc-Data`), `SubjectHeader` (`X-Amzn-Oidc-Identity`), `EmailHeader`, or `Authorization: Bearer`, decoding JWTs without re-verifying, gated by `trustForwardedIdentityHeaders` (`runs/service/identity.go:19-80`, `runs/config/config.go:96-113`).
- Settings are one row per scope keyed `v1::<domain>:<project>` with optimistic-locking `version` and protojson `data`; `GetSettings` merges org→domain→project levels (`runs/repository/models/settings.go:11-18`, `runs/repository/interfaces/settings.go:19-29`).

---
## Entrypoint and setup (`runs/cmd`, `runs/setup.go`)
Covers `runs/cmd/main.go`, `runs/setup.go`.

`runs/cmd/main.go` builds an `app.App{Name: "runs-service"}` whose `Setup` reads `runsconfig.GetConfig()`, sets `sc.Host`/`sc.Port` from `cfg.Server`, opens the DB via `database.GetDB`, labels metrics, builds a `storage.DataStore`, and calls `runs.Setup` (`runs/cmd/main.go:19-29`):

```go
a := &app.App{
    Name:  "runs-service",
    Short: "Runs Service for Flyte",
```

`runs/setup.go:Setup` runs migrations, registers OTEL + Sentry interceptors, builds the repository and settings repo, wires the actions client (unified-mode override via `sc.BaseURL`), starts the `abort-reconciler` worker, mounts all services, seeds projects, optionally starts the trigger scheduler, and adds a DB-ping ready check (`runs/setup.go:30-180`):

```go
func Setup(ctx context.Context, sc *app.SetupContext) error {
	cfg := config.GetConfig()
	if err := migrations.RunMigrations(ctx, sc.DB); err != nil {
```

Mounted handlers and exact call sites (`runs/setup.go:111-160`):

| Handler | Constructor | Mount log |
|---|---|---|
| RunService | `service.NewRunService(repo, settingsRepo, actionsClient, projectClient, cfg.StoragePrefix, sc.DataStore, abortReconciler, cfg.AuthMetadata.ExternalAuthServerBaseURL, cfg.TrustForwardedIdentityHeaders, cfg.IdentityHeaders)` | `Mounted RunService at %s` |
| InternalRunService | same `runsSvc` via `NewInternalRunServiceHandler` | `Mounted InternalRunService at %s` |
| TaskService | `service.NewTaskService(repo, projectClient)` | `Mounted TaskService at %s` |
| IdentityService | `service.NewIdentityService(cfg.AuthMetadata.ExternalAuthServerBaseURL, cfg.TrustForwardedIdentityHeaders, cfg.IdentityHeaders)` | `Mounted IdentityService at %s` |
| AuthMetadataService | `service.NewAuthMetadataService(sc.BaseURL, cfg.AuthMetadata)` | `Mounted AuthMetadataService at %s` |
| TriggerService | `service.NewTriggerService(repo)` | `Mounted TriggerService at %s` |
| ProjectService | `service.NewProjectService(impl.NewProjectRepo(sc.DB), domains)` | `Mounted ProjectService at %s` |
| SettingsService | `service.NewSettingsService(settingsRepo)` | `Mounted SettingsService at %s` |

Sentry operation names must match the SDK (`runs/setup.go:3-7`, `runs/setup_test.go:100-107`):

```go
var sentryOperations = map[string]string{
	workflowconnect.RunServiceCreateRunProcedure:        "create_run",
	taskconnect.TaskServiceDeployTaskProcedure:          "deploy_task",
	triggerconnect.TriggerServiceDeployTriggerProcedure: "deploy_trigger",
}
```

`seedProjects` skips `""` ids and ignores `ErrProjectAlreadyExists` (`runs/setup.go:182-206`).

## Configuration (`runs/config`, `config.yaml`, `config-postgres.yaml`)
Covers `runs/config/config.go`, `runs/config/config_flags.go`, `runs/config.yaml`, `runs/config-postgres.yaml`.

Section key is `"runs"`, defaults live in `defaultConfig` (`runs/config/config.go:11-54`):

```go
const configSectionKey = "runs"
var defaultConfig = &Config{
	Server: ServerConfig{Port: 8090, Host: "0.0.0.0"},
	WatchBufferSize:         100,
	NotificationBufferLimit: 65_000,
	NotifyRetryMinBackoff:   config.Duration{Duration: 50 * time.Millisecond},
	NotifyRetryMaxBackoff:   config.Duration{Duration: 5 * time.Second},
	ActionsService: serviceclient.ServiceConfig{URL: "http://localhost:8090"},
	StoragePrefix: "file:///tmp/flyte/data",
	SeedProjects:  []string{"flytesnacks"},
	Domains: []DomainConfig{
		{ID: "development", Name: "Development"},
		{ID: "production", Name: "Production"},
		{ID: "staging", Name: "Staging"},
	},
```

| Field (json) | Default | Notes |
|---|---|---|
| `server.port` / `server.host` | `8090` / `"0.0.0.0"` | `ServerConfig` (`runs/config/config.go:187-190`) |
| `watchBufferSize` | `100` | watch-stream buffer (`runs/config/config.go:15-18`) |
| `notificationBufferLimit` | `65000` | max pending entries per queue; normalized up to min `256` in `NewNotificationConfig` (`runs/config/config.go:17`, `runs/repository/impl/action.go:57-77`) |
| `notifyRetryMinBackoff` / `notifyRetryMaxBackoff` | `50ms` / `5s` | delivery retry bounds (`runs/config/config.go:19-20`) |
| `actionsService` | `URL: "http://localhost:8090"` | `serviceclient.ServiceConfig` (`runs/config/config.go:21-23`) |
| `storagePrefix` | `"file:///tmp/flyte/data"` (sample `config.yaml`: `"s3://flyte-data"`) | run input/output base URI (`runs/config/config.go:27`, `runs/config.yaml:12`) |
| `seedProjects` | `["flytesnacks"]` | created at startup (`runs/config/config.go:30`) |
| `domains` | development/production/staging | injected into project responses, file-only (`pflag:"-"`) (`runs/config/config.go:32-35`) |
| `triggerScheduler.enabled` / `resyncInterval` / `maxCatchupRunsPerLoop` / `executionQps` / `executionBurst` | `true` / `30s` / `100` / `10.0` / `20` | cron worker tuning; `resyncInterval` and `executionQps` are file-only (`runs/config/config.go:36-62`) |
| `authMetadata.externalAuthServerBaseUrl` (+ `externalMetadataUrl`, `retryAttempts`, `retryDelay`, `authorizationMetadataKey`, `flyteClient.{clientId,redirectUri,scopes,audience}`) | empty/disabled | proxies external IdP metadata; empty returns `Unimplemented` (`runs/config/config.go:132-164`) |
| `trustForwardedIdentityHeaders` | `true` | attribution-only trust in proxy headers (`runs/config/config.go:96-105`) |
| `identityHeaders.claimsJwtHeader` / `subjectHeader` / `emailHeader` | `"X-Amzn-Oidc-Data"` / `"X-Amzn-Oidc-Identity"` / unset | ALB defaults; oauth2-proxy uses `X-Auth-Request-User`/`X-Auth-Request-Email` (`runs/config/config.go:112-130`) |

Generated pflags expose the same names (`server.port`, `database.postgres.host`, `watchBufferSize`, `triggerScheduler.enabled`, `identityHeaders.claimsJwtHeader`, …) (`runs/config/config_flags.go:11-47`). `Domains`, `TriggerScheduler.ResyncInterval`, and `TriggerScheduler.ExecutionQPS` are excluded from pflags (`runs/config/config.go:34`, `runs/config/config.go:51-58`).

`config-postgres.yaml` sets `runs.watchBufferSize: 100`, `notificationBufferLimit: 65000`, `notifyRetry*`, and `database.postgres.{host: "postgres", port: 5432, dbname: "flyte_runs", username/password, extraOptions: "sslmode=disable"}` plus pool `maxIdleConnections: 10`, `maxOpenConnections: 100`, `connMaxLifeTime: 1h` (`runs/config-postgres.yaml:4-25`).

## Migrations and schema (`runs/migrations`)
Covers `runs/migrations/migrations.go`, `runs/migrations/sql/*.sql`.

```go
//go:embed sql/*.sql
var migrationFS embed.FS
func RunMigrations(ctx context.Context, db *sqlx.DB) error {
	return database.Migrate(ctx, db, "runs", migrationFS)
}
```
(`runs/migrations/migrations.go:11-18`).

- `20260408110000_init_schema.sql` creates `projects`, `actions` (PK `(project, domain, run_name, name)`, phase default `1`), `action_events` (PK `(project, domain, run_name, name, attempt, phase, version)`), `tasks`, `task_specs` (PK `digest`), `triggers` (latest-state row, unique `(project, domain, task_name, name)`), and `trigger_revisions` (append-only, PK adds `revision`) (`runs/migrations/sql/20260408110000_init_schema.sql:3-149`).
- `20260618130000_add_actions_created_by.sql` adds `actions.created_by BYTEA` for the serialized `EnrichedIdentity` surfaced as `ActionMetadata.executed_by` (`runs/migrations/sql/20260618130000_add_actions_created_by.sql:1-5`).
- `20260618140000_add_actions_created_by_subject.sql` adds indexed `actions.created_by_subject TEXT` for owner filtering (`runs/migrations/sql/20260618140000_add_actions_created_by_subject.sql:1-8`).
- `20260714180000_add_actions_run_snapshot_index.sql` adds `(project, domain, run_name, created_at, name)` for `WatchActions` snapshot pagination (`runs/migrations/sql/20260714180000_add_actions_run_snapshot_index.sql:1-9`).
- `20260722100000_add_actions_paused_idx.sql` adds partial index `ON actions (project, domain, run_name) WHERE phase = 9` (`ACTION_PHASE_PAUSED`) for the `ListRuns` paused-action filter (`runs/migrations/sql/20260722100000_add_actions_paused_idx.sql:1-8`).
- `20260812100000_add_settings_table.sql` creates `settings (id, key UNIQUE, data JSONB, version, …)` (`runs/migrations/sql/20260812100000_add_settings_table.sql:1-13`).

## Repository interfaces (`runs/repository/interfaces`, `runs/repository/repository.go`)
Covers `runs/repository/interfaces/*.go`, `runs/repository/repository.go`.

`Repository` aggregates exactly three repos (`runs/repository/interfaces/repository.go:3-7`):

```go
type Repository interface {
	ActionRepo() ActionRepo
	TaskRepo() TaskRepo
	TriggerRepo() TriggerRepo
}
```

`NewRepository` builds `actionRepo` via `impl.NewActionRepo(db, dbConfig, notificationConfig, meterProvider)` plus `impl.NewTaskRepo(db)` and `impl.NewTriggerRepo(db)` (`runs/repository/repository.go:33-54`). `NotificationConfig` is a type alias with normalizing constructor (`runs/repository/repository.go:15-21`).

- `ActionRepo`: `GetRun`/`AbortRun`, `CreateAction`/`GetAction`/`ListActions`/`UpdateActionPhase`/`UpdateActionDetailedInfo`/`AbortAction`, abort-reconciliation (`ListPendingAborts`, `MarkAbortAttempt`, `ClearAbortRequest`), events (`InsertEvents`, `ListEvents`, `ListEventsSince`, `GetLatestEventByAttempt`), watches (`WatchRunUpdates`, `WatchAllRunUpdates`, `WatchAllActionUpdates`, `WatchActionUpdates`), state (`UpdateActionState`, `GetActionState`, `NotifyStateUpdate`, `WatchStateUpdates`), `ListRootActions` (`runs/repository/interfaces/action.go:1-45`).
- `TaskRepo.CreateTask` upserts a task and its triggers in one transaction (`runs/repository/interfaces/task.go:1-11`); also `GetTask`, `ListTasks`, `ListVersions`, `CreateTaskSpec`, `GetTaskSpec`.
- `TriggerRepo` manages mutable `triggers` + append-only `trigger_revisions`, mirroring Action/ActionEvent; `SaveTrigger` takes `expectedRevision` (0 = create) for optimistic locking; `DeleteTriggers` soft-deletes (`runs/repository/interfaces/trigger.go:11-48`).
- `SettingsRepo`: `CreateSettings`, `GetSettings`, `GetSettingsByKeys` (missing keys absent, not an error), `UpdateSettings` (requires matching `Version`, else `ErrSettingsVersionConflict`) (`runs/repository/interfaces/settings.go:19-29`).
- `ProjectRepo`: `CreateProject`, `GetProject`, `UpdateProject`, `ListProjects` with `ErrProjectNotFound`/`ErrProjectAlreadyExists` (`runs/repository/interfaces/project.go:18-22`).
- `ListResourceInput` carries `Limit`, `Offset` (RPC page token), keyset cursor (`KeysetAfterCreatedAt`/`KeysetAfterName`), `Filter`, `ScopeByFilter`, `SortParameters`; `CursorToken` is reserved/unused (`runs/repository/interfaces/common.go:1-29`).
- `FilterExpression` enum: `Equal`, `NotEqual`, `GreaterThan`, `GreaterThanOrEqual`, `LessThan`, `LessThanOrEqual`, `Contains`, `ValueIn`, `EndsWith`, `NotEndsWith`, `ContainsCaseInsensitive` (`runs/repository/interfaces/filter.go:5-16`).

## Repository impl: actions, events, notifications, filters, sorting (`runs/repository/impl`)
Covers `runs/repository/impl/action.go`, `filters.go`, `sorting.go`, `string_filters.go`, `requests.go`, `project.go`, `task.go`, `trigger.go`, `settings.go`.

- Root name and queue tunables (`runs/repository/impl/action.go:5-13`):

```go
const (
	rootActionName                                   = "a0"
	defaultNotificationBufferSize                    = 256
	notifyRetryMinBackoff                            = 50 * time.Millisecond
	notifyRetryMaxBackoff                            = 5 * time.Second
```

- `NewActionRepo(db, dbConfig, notificationConfig, meterProviders...)` derives the Postgres DSN, initializes subscriber maps and pending queues, and starts the Postgres listener + notify loop; metrics counter is `runs.notification.evictions` (`runs/repository/impl/action.go:59-110`).
- `InsertEvents` chunk-inserts at 5000 rows/chunk (9 bind params/row, under the 65535 cap) with `ON CONFLICT DO NOTHING`, then notifies each distinct action once (`runs/repository/impl/action.go:50-99`).
- `GetRun` is `SELECT * FROM actions WHERE project/domain/run_name AND parent_action_name IS NULL` (`runs/repository/impl/action.go:1-16`); `CreateAction` is idempotent on duplicate run name (test asserts second create returns the existing row) (`runs/repository/impl/action_test.go:32-38`).
- `UpdateActionPhase` persists `attempts`/`cacheStatus`/`endedAt` and computes `duration_ms` from a supplied start time (CRD creationTimestamp) or falls back to `created_at` (`runs/repository/impl/action_test.go:29-56`, `runs/repository/impl/action_test.go:58-109`); retry `FAILED → QUEUED` is allowed (`runs/repository/impl/action_test.go:131-165`).
- `WatchActionUpdates` streams only the targeted action (`runs/repository/impl/action_test.go:59-70`).
- Filters: `NewIsRootActionFilter` (`parent_action_name IS NULL`), `NewHasPausedActionFilter` (`EXISTS … phase = ACTION_PHASE_PAUSED`), `NewRunActionsFilter`, `NewProjectIdFilter`, `NewTaskNameFilter`, `NewRunTaskNameFilter`, `NewRunTaskIdFilter`, `NewTriggerNameFilter`, `NewDeployedByFilter` (`runs/repository/impl/filters.go:14-60`); `LIKE`/`= ANY(?)`/`LOWER(…) LIKE` operators and `And`/`Or` composition (`runs/repository/impl/filters.go:46-105`); `ConvertProtoFilters` allow-lists columns to block SQL injection (`runs/repository/impl/filters.go:233-250`, `runs/repository/impl/filters_test.go:125-139`).
- Synthetic `search` field matches `run_name OR task_name` for `EQUAL`/`CONTAINS`/`CONTAINS_CASE_INSENSITIVE`, split out by `SplitSearchFilters` before allow-list validation (`runs/repository/impl/filters.go:169-231`).

## Repository models and transformers (`runs/repository/models`, `runs/repository/transformers`)
Covers `runs/repository/models/{action,action_event,project,settings,task,task_spec,trigger}.go`, `runs/repository/transformers/*.go`.

- `Action` (alias `Run`): identity `(project, domain, run_name, name)`, `ParentActionName NULL` = run, `Phase` stores the proto enum int, `CreatedBy` (identity blob) + indexed `CreatedBySubject`, trigger denorm columns, task reference columns, `ActionSpec`/`ActionDetails`/`DetailedInfo` (RunInfo)/`RunSpec` blobs, abort tracking, `attempts`/`cacheStatus` (`runs/repository/models/action.go:26-113`); `ActionColumnsSet` allow-lists filterable columns (`runs/repository/models/action.go:1-24`); `NewActionModel` defaults phase to `QUEUED` (`runs/repository/models/action.go:153-161`).
- `ActionEvent`: PK `(project, domain, run_name, name, attempt, phase, version)`, `Info` proto bytes, denormalized `ErrorKind` (`runs/repository/models/action_event.go:1-21`).
- `Task`: `TaskKey{project,domain,name,version}`, `environment`/`functionName`, `task_spec` bytes, trigger summary counters, `TriggerTypes BIT(10)` (`runs/repository/models/task.go:28-64`); `TaskSpec` keyed by `Digest` computed via `pbhash` (`runs/repository/models/task_spec.go:13-37`).
- `Trigger`: mutable latest row + `LatestRevision` counter; `TriggerRevision` is the immutable snapshot (`runs/repository/models/trigger.go:23-60`).
- `Settings.EncodeSettingsKey(domain, project)` → `"v1::<domain>:<project>"`, org always empty (`runs/repository/models/settings.go:11-18`).
- Transformers marshal/unmarshal proto↔model: `NewProjectModel`/`ProjectModelToProject` (domains injected, not stored) (`runs/repository/transformers/project.go:12-45`); `NewTaskModel` (extracts `environment`, `functionName` via `ExtractFunctionName`, descriptions) and `TaskModelsToTaskDetails`/`TaskModelsToTasks` (`runs/repository/transformers/task.go:35-70`); `ToTaskSpec`/`ToTraceSpec` (`runs/repository/transformers/task_spec.go:10-26`).

## Services: runs, tasks, triggers, projects, settings (`runs/service`)
Covers `runs/service/{run_service,internal_run_service,run_state_manager,task_service,trigger_service,project_service,settings_*,abort_reconciler,utils}.go`.

`RunService` struct holds `repo`, `settingsRepo`, `actionsClient`, `projectClient`, `storagePrefix`, `dataStore`, `abortReconciler`, `enricher`, `trustHeaders`, `identityHeaders` (`runs/service/run_service.go:1-15`); `RootActionName = "a0"`, auto names `r<19 random chars>`, SDK gating `>= 2.3.6` with `v?(\d+\.\d+\.\d+)` regex (`runs/service/run_service.go:16-55`).

- `CreateRun`: validates, resolves `RunId` vs `ProjectId` (generates name), checks project exists, resolves task via `TaskId`/`TaskSpec`/`TriggerName` (restores trigger `runSpec` and offloaded inputs), applies hierarchical settings, stamps `runStartTime` only when `meetsRunStartTimeSDKVersion`, computes storage prefixes (`runs/service/run_service.go:31-65`, `runs/service/run_service.go:65-95`).
- `GetRunDetails` hydrates the stored `TaskSpecDigest` + `InputsUri` from `DetailedInfo`/`task_specs`; `WatchClusterEvents` replays persisted `action_events` via `ListEventsSince` then streams new ones on `WatchActionUpdates` (`runs/service/run_service_test.go:122-148`, `runs/service/run_service_test.go:187-250`).
- `WatchGroups` sends an initial `Sentinel: true` response and either closes (historical `EndDate`) or polls every `5s` (`runs/service/run_service.go:57-103`).
- `AbortReconcilerConfig{Workers: 5, MaxAttempts: 10, QueueSize: 1000, InitialDelay: 1s, MaxDelay: 5m}` with a key-deduplicated channel queue and backoff requeue (`runs/service/abort_reconciler.go:19-75`, `runs/setup.go:97-106`).
- `TaskService` (`NewTaskService(repo, projectClient)`), `TriggerService` (`NewTriggerService(repo)`), `ProjectService` (`NewProjectService(repo, domains)`), `SettingsService` (`NewSettingsService(settingsRepo)`) are all constructed in `Setup` (`runs/setup.go:108-160`); the customer settings flow test replays org→domain→project merge with version bumps (`runs/test/api/settings_flow_test.go:35-206`).
- Identity: `identityFromHeaders`/`resolveIdentity` (proxy headers win; userinfo enrichment only for the Bearer path), `authorizationHeader = "Authorization"`, `bearerPrefix = "Bearer "` (`runs/service/identity.go:1-80`); `identityEnricher` caches by token hash (`runs/service/identity_enricher.go:1-20`).
- `AuthMetadataService` proxies external IdP metadata or returns `Unimplemented`; the well-known handler serves RFC 8414 discovery (`runs/setup.go:128-138`, `runs/service/auth_metadata_service.go:1-30`).

## Scheduler (`runs/scheduler`, `runs/schedule`)
Covers `runs/schedule/cron.go`, `runs/scheduler/core/{job,schedule_syncer,schedule_time,scheduler}.go`, `runs/scheduler/executor/trigger_executor.go`, `runs/scheduler/start.go`.

- `ParseCron` handles `CronExpression` or `Cron{expression, timezone}` (`CRON_TZ=<tz> <expr>`) via `cron.ParseStandard` (`runs/schedule/cron.go:11-25`).
- `Executor.Execute(ctx, trigger, scheduledAt)`; `GoCronJob.Run(scheduledAt)` passes the exact cron time in UTC (`runs/scheduler/core/job.go:1-35`); `TriggerKey = project/domain/taskName/name` (`runs/scheduler/core/job.go:43-48`).
- `ScheduleSyncer.Run` syncs immediately then on `resyncInterval` ticks; `ListActiveScheduleTriggers` filters `active = true AND automation_type = "TYPE_SCHEDULE"` with `Limit: 10000` (`runs/scheduler/core/schedule_syncer.go:35-79`).
- `ParseSchedule` unmarshals `AutomationSpec` and supports cron or `FixedRate{MINUTE,HOUR,DAY}`; `StartTime` advances fixed-rate `start_time` past last execution; `startTimeFallback` is `max(UpdatedAt, TriggeredAt)` so re-activation does not backfill inactive windows; `GetCatchUpTimes` lists `(lastExec, to]` (`runs/scheduler/core/schedule_time.go:18-119`).
- `GoCronScheduler.UpdateSchedules` adds/removes/replaces by `LatestRevision` and advances the first fire strictly past `now` (no immediate fire on deploy); `CatchupAll` caps at `maxRunsPerLoop` (default 100) (`runs/scheduler/core/scheduler.go:50-145`).
- `TriggerExecutor.Execute` rate-limits (`QPS`/`Burst` token bucket), builds `CreateRunRequest{RunId: deterministic r<hex>, TriggerName, Source: RUN_SOURCE_SCHEDULE_TRIGGER, RunStartTime: scheduledAt}`, injects `kickoffTimeInputArg` datetime literal when set, and treats `AlreadyExists` as success (`runs/scheduler/executor/trigger_executor.go:33-112`).
- Started from `Setup` only when `cfg.TriggerScheduler.Enabled`, via `scheduler.Start(ctx, repo.TriggerRepo(), cfg.TriggerScheduler, http.DefaultClient, runsServiceURL, …)` (`runs/setup.go:166-170`).

## API surface, health, and clients
Covers `runs/README.md`, `runs/test/scripts/*`, `runs/testclient/main.go`, `runs/test/api/*`.

Buf-connect endpoints (`runs/README.md:239-271`):

| Group | Endpoints |
|---|---|
| Run | `POST /flyteidl2.workflow.RunService/CreateRun`, `GetRunDetails`, `ListRuns`, `AbortRun` |
| Action | `GetActionDetails`, `GetActionData`, `ListActions`, `AbortAction` |
| Task | `POST /flyteidl2.workflow.TaskService/CreateTask`, `GetTask`, `ListTasks`, `UpdateTask` |
| Streaming | `WatchRunDetails`, `WatchActionDetails`, `WatchRuns`, `WatchActions`, `WatchClusterEvents` |
| Health | `GET /healthz`, `GET /readyz` |

Scripts in `runs/test/scripts/` wrap `buf curl` (`create_task.sh`, `list_tasks.sh`, `create_run.sh`, `get_run_details.sh`, `watch_actions.sh`, …) (`runs/README.md:186-192`); `runs/testclient/main.go` exercises create/get/list/abort over SQLite and Postgres (`runs/README.md:136-184`, `runs/testclient/main.go:1-20`); API tests run against an embedded-Postgres server on port `8091` (`runs/test/api/setup_test.go:1-14`).

## Build, deploy, and local run (`Dockerfile`, `Makefile`, `docker-compose.yaml`, configs)
Covers `runs/Dockerfile`, `runs/Makefile`, `runs/docker-compose.yaml`, `runs/.gitignore`, `runs/start-postgres.sh`, `runs/test.sh`.

- `Dockerfile` builds with `golang:1.26.5-alpine` (`CGO_ENABLED=1 go build -o runs-service ./cmd/main.go`), ships `runs-service` + `config.yaml` on `alpine`, exposes `8090`, health-checks `http://localhost:8090/healthz`, entrypoint `["./runs-service"] CMD ["--config", "config.yaml"]` (`runs/Dockerfile:1-45`).
- `Makefile` (`SERVICE_NAME := runs-service`, `CMD_PATH := cmd/main.go`) adds `build-client`, `run-postgres` (`--config config-postgres.yaml`), `run-testclient`, `clean-db` (`rm -f runs.db`), `docker-postgres[-stop]` (`postgres:15`, `-p 5433:5432`), `test` (excludes `test/`), `api-test`, `integration-test[-postgres]`, `docker-{build,run,stop,logs,up,down}` (`runs/Makefile:4-9`, `runs/Makefile:17-125`).
- `docker-compose.yaml` runs `postgres:15` (`flyte-runs-postgres`, `5433:5432`, `pg_isready` healthcheck) + `runs-service` built from `runs/Dockerfile`, gated on `service_healthy`, mounting `config-postgres.yaml` (`runs/docker-compose.yaml:3-42`).
- Quick start: `./runs-service --config config.yaml` creates `runs.db`, runs migrations, serves `:8090`; Postgres via `docker run … postgres:15` + `--config config-postgres.yaml` (`runs/README.md:28-66`, `runs/start-postgres.sh:8-18`).
- DB selection is config-driven (`database.sqlite.file` → SQLite, `database.postgres` → Postgres) with no code change (`runs/README.md:405-409`); `SELECT … FROM runs/actions ORDER BY created_at DESC` inspects state (`runs/README.md:204-236`).

**Covers:** `runs/cmd/main.go`, `runs/config/config.go`, `runs/config/config_flags.go`, `runs/config.yaml`, `runs/config-postgres.yaml`, `runs/setup.go`, `runs/migrations/migrations.go`, `runs/migrations/sql/`, `runs/repository/repository.go`, `runs/repository/interfaces/`, `runs/repository/models/`, `runs/repository/transformers/`, `runs/repository/impl/`, `runs/service/run_service.go`, `runs/service/internal_run_service.go`, `runs/service/run_state_manager.go`, `runs/service/task_service.go`, `runs/service/trigger_service.go`, `runs/service/project_service.go`, `runs/service/settings_service.go`, `runs/service/settings_apply.go`, `runs/service/settings_merge.go`, `runs/service/settings_prune.go`, `runs/service/settings_resolve.go`, `runs/service/identity.go`, `runs/service/identity_enricher.go`, `runs/service/identity_service.go`, `runs/service/auth_metadata_service.go`, `runs/service/abort_reconciler.go`, `runs/service/utils.go`, `runs/schedule/cron.go`, `runs/scheduler/`, `runs/Dockerfile`, `runs/Makefile`, `runs/docker-compose.yaml`, `runs/README.md`, `runs/testclient/main.go`, `runs/test/`

Note on chunk truncation: the source chunk embeds cut-off excerpts (marked `... (truncated, N more characters)`) for `runs/config/config_flags_test.go`, `runs/repository/impl/action.go`, `runs/repository/impl/action_test.go`, `runs/repository/impl/filters.go`, `runs/repository/impl/trigger.go`, `runs/repository/mocks/mocks.go`, `runs/service/get_action_details_test.go`, `runs/service/internal_run_service.go`, `runs/service/run_service.go`, `runs/service/run_service_test.go`, `runs/service/settings_merge_test.go`, and `runs/service/settings_service_test.go`; claims above use only the visible excerpts and do not guess the cut portions.
