[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# cmd
**In one sentence:** `cmd/` holds every runnable Hatchet binary — the `hatchet-admin`, `hatchet-api`, `hatchet-cli` (`hatchet`), `hatchet-engine`, `hatchet-lite`, `hatchet-loadtest`, `hatchet-migrate`, and `hatchet-staticfileserver` entrypoints plus their cobra commands.

## Key points
- `hatchet-admin` (`Use: "hatchet-admin"`) is the operator CLI for bootstrapping an instance: `quickstart`, `k8s quickstart`/`create-worker-token`, `keyset`, `seed`/`seed-cypress`, `token create`, and hidden `authdisabled` (cmd/hatchet-admin/cli/root.go:1106).
- `hatchet-api` is a thin cobra wrapper whose `Run` builds a `loader.NewConfigLoader(configDirectory)` and calls `api.Start(cf, interruptChan, Version)`; `api.Start` loads the server config, runs `run.NewAPIServer(server)`, and blocks on `interruptCh` before teardown (cmd/hatchet-api/main.go:2037, cmd/hatchet-api/api/run.go:1952).
- `hatchet-engine` (`Use: "hatchet-engine"`) calls `engine.Run(context, cf, Version)` with `--config` and `--no-graceful-shutdown` flags; `engine.Run` fans out to `runV1Config`/`runV0Config` service sets (scheduler, tasks/OLAP controllers, dispatcher, ingestor, gRPC, ticker, retention, partition, health) selected by `sc.HasService(...)` (cmd/hatchet-engine/main.go:28411, cmd/hatchet-engine/engine/run.go:27990).
- `hatchet` (the `hatchet-cli`, `Use: "hatchet"`) is the user-facing client CLI with `trigger`, `worker dev`, `cron`, `runs`, `scheduled`, `profile`, `server start`, `quickstart`, `mcp`, `docs`, `embedded-ui`, `skills`, plus `workflows`/`workers`/`rate_limits`/`webhooks` list commands, each pairing a `--profile` selector with `--output json` or an interactive Bubble Tea TUI (cmd/hatchet-cli/cli/root.go:14368, cmd/hatchet-cli/cli/trigger.go:16949, cmd/hatchet-cli/cli/worker.go:27202, cmd/hatchet-cli/cli/crons.go:2443).
- `hatchet-lite` runs static files, API, and engine in one process behind a reverse proxy (`/api` → API port, else → frontend port), defaulting `SERVER_MSGQUEUE_KIND` to `postgres` and requiring `LITE_STATIC_ASSET_DIR` / `LITE_FRONTEND_PORT` env vars (cmd/hatchet-lite/main.go:28493).
- `hatchet-migrate` (`Use: "hatchet-migrate"`) applies the embedded `migrations/*.sql` (+ Go migrations) via goose through `migrate.RunMigrations`, with `--up-to-penultimate` / `--up-to` and down-migration flags (cmd/hatchet-migrate/main.go:31596, cmd/hatchet-migrate/migrate/run.go:52224).
- `hatchet-loadtest` (`Use: "loadtest"`) drives synthetic load with a `LoadTestConfig` (events, emit workers, concurrency, slots, fanout, failure rate, payload size, rate-limit keys) plus `do`/`emit`/`gate`/`rampup`/`slack`/`timing` helpers and a separate `cmd/hatchet-loadtest/go` SDK worker (cmd/hatchet-loadtest/main.go:30085, cmd/hatchet-loadtest/do.go:28683).
- `hatchet-staticfileserver` serves the built frontend with chi: `/assets/*` gets `Cache-Control: public, max-age=31536000, immutable`, html/js gets `no-cache`, unknown paths fall back to `index.html` templated with `BasePath` (cmd/hatchet-staticfileserver/staticfileserver/server.go:52656).

---
## hatchet-admin — instance bootstrap CLI
`cmd/hatchet-admin/main.go` only calls `cli.Execute()` (cmd/hatchet-admin/main.go:1938). The root command is (cmd/hatchet-admin/cli/root.go:1106):

```go
var rootCmd = &cobra.Command{
	Use:   "hatchet-admin",
	Short: "hatchet-admin performs administrative tasks for a Hatchet instance.",
}
```

with persistent flags (cmd/hatchet-admin/cli/root.go:1106):

| Flag | Variable | Default | Meaning |
|---|---|---|---|
| `--version` | `printVersion` | `false` | print version and exit |
| `--config` | `configDirectory` | `""` | path to the config folder |

Subcommands (each `rootCmd.AddCommand(...)` in its file's `init()`):

| Command | File | Job |
|---|---|---|
| `quickstart` | cmd/hatchet-admin/cli/quickstart.go:732 | three-stage local bootstrap: certs → keys → seed |
| `k8s quickstart` / `k8s create-worker-token` | cmd/hatchet-admin/cli/k8s.go:129 | in-pod generation of cookie secrets + encryption keysets, or a 100-year worker token, into a Secret/ConfigMap |
| `keyset create-local-keys` / `keyset create-cloudkms-jwt` | cmd/hatchet-admin/cli/keyset.go:549 | `encryption.GenerateLocalKeys()` or `GenerateJWTKeysetsFromCloudKMS()` → stdout or `--key-dir/*.key` files |
| `seed` / `seed-cypress` | cmd/hatchet-admin/cli/seed.go:1720 | `seed.SeedDatabase` (admin user + default tenant + owner membership, optional authdisabled token) vs `SeedDatabaseForCypress` (owner/admin/member + tenant1/tenant2 + `seeded-users.generated.ts`) |
| `token create` | cmd/hatchet-admin/cli/token.go:1809 | mints a tenant JWT via `srv.Auth.JWTManager.GenerateTenantToken`, or prints `authmode.EmbeddedToken()` when auth is disabled |
| `authdisabled` (hidden) | cmd/hatchet-admin/cli/authdisabled.go:6 | `exit 0 if this is an authdisabled build, 1 otherwise` via `authmode.IsDisabled` |

`quickstart` flags (cmd/hatchet-admin/cli/quickstart.go:732):

| Flag | Variable | Default |
|---|---|---|
| `--cert-dir` | `certDir` | `./certs` |
| `--generated-config-dir` | `generatedConfigDir` | `./generated` |
| `--skip` | `skip` | `[]` (`"certs"`, `"keys"`, or `"seed"`) |
| `--overwrite` | `overwrite` | `true` |

The cert stage embeds `certs/cluster-cert.conf`, `certs/internal-admin-client-cert.conf`, `certs/worker-client-cert.conf`, and `certs/generate-certs.sh` via `//go:embed` and shells out to `bash`+`openssl` to mint a CA, cluster cert (`CN = cluster`), internal-admin cert, and worker cert (cmd/hatchet-admin/cli/quickstart.go:732, cmd/hatchet-admin/cli/certs/generate-certs.sh:57). The keys stage writes `SERVER_AUTH_COOKIE_SECRETS` (two `random.Generate(16)` strings) and `SERVER_ENCRYPTION_MASTER_KEYSET` / JWT private/public keysets into the generated `server.yaml`/`database.yaml` (cmd/hatchet-admin/cli/k8s.go:129, cmd/hatchet-admin/cli/quickstart.go:732).

`k8s` flags (cmd/hatchet-admin/cli/k8s.go:129):

| Flag | Variable | Default |
|---|---|---|
| `--resource-type` | `k8sConfigResourceType` | `"secret"` (`secret` or `configmap`) |
| `--namespace` | `namespace` | `"default"` |
| `quickstart --resource-name` | `k8sQuickstartConfigName` | `"hatchet-config"` |
| `quickstart --skip` | `k8sQuickstartSkip` | `[]` (`"keys"`) |
| `quickstart --overwrite` | `k8sQuickstartOverwrite` | `false` |
| `create-worker-token --resource-name` | `k8sClientConfigName` | `"hatchet-client-config"` |

The shared `configModifier` wraps either a `*corev1.Secret` or `*corev1.ConfigMap` with `set`/`get`/`createResource`/`updateResource` helpers (cmd/hatchet-admin/cli/k8s.go:129).

`token create` flags (cmd/hatchet-admin/cli/token.go:1809):

| Flag | Variable | Default |
|---|---|---|
| `--tenant-id` | `tokenTenantIdStr` | `""` (falls back to seed default via `tenantIDForTokenCreate`) |
| `--name` | `tokenName` | `"default"` |
| `--expiresIn` / `-e` | `expiresIn` | `90*24*time.Hour` |

## hatchet-api — API-only server binary
`cmd/hatchet-api/main.go` defines `Use: "hatchet-api"` with `--version`/`--config` flags and calls `api.Start(cf, interruptChan, Version)` where `interruptChan := cmdutils.InterruptChan()` (cmd/hatchet-api/main.go:2037). `cmd/hatchet-api/api/run.go` initializes the OpenTelemetry tracer from `SERVER_OTEL_*` env vars in `init()`, then `Start(cf, interruptCh, version, overrides...)` does `cf.CreateServerFromConfig`, `run.NewAPIServer(server)`, `runner.Run()`, blocks on `<-interruptCh`, and runs the teardown chain (cmd/hatchet-api/api/run.go:1952):

```go
runner := run.NewAPIServer(server)
apiCleanup, err := runner.Run()
```

## hatchet-engine — engine service runner
`cmd/hatchet-engine/main.go` defines `Use: "hatchet-engine"`, `Version = engine.DefaultVersion` (`"v0.94.16"` in `engine/version.go`), and flags `--version`, `--config`, `--no-graceful-shutdown` (cmd/hatchet-engine/main.go:28411, cmd/hatchet-engine/engine/version.go:28400). `engine.Run(ctx, cf, version, overrides...)` loads the server config, defers `serverCleanup` + `server.Disconnect`, and dispatches on `sc.HasService(...)`: `all`/`scheduler`/`controllers`/`grpc-api` → `runV1Config`, else `runV0Config` (cmd/hatchet-engine/engine/run.go:27990).

`runV0Config` starts, each guarded by its service name (cmd/hatchet-engine/engine/run.go:27990):

- partitioner (`partition.NewPartition`) + controller/scheduler partitions
- `schedulerv1` when `queue`/`jobscontroller`/`workflowscontroller` (plus `retention`/`ticker` for partitions)
- `ticker` (`ticker.New`)
- `task` + `olap` controllers when `queue`/`jobscontroller`/`workflowscontroller`
- `retention` when `retention`
- `dispatcher` + `ingestor` when `grpc`
- gRPC / gRPC-operator servers, admin services, health probes, Prometheus, OTEL, o11y-usage aggregator

`cmd/hatchet-engine/engine/operators.go` adds the operator claimer: `operatorsvc.New` + `hostinproc.New` + `claimer.New(... claimer.DAGFactory(&l, sc.V1, d, sc.Runtime.DagOperatorDefaultSlots))`, with a 60s `operatorStopTimeout` shutdown that stops the claimer before the dispatcher drains (cmd/hatchet-engine/engine/operators.go:27886).

## hatchet-cli — user client (`hatchet`)
Root: `Use: "hatchet"`, `Short: "hatchet is the client CLI for Hatchet."`, single persistent flag `--version/-v`, `Execute()` wraps `rootCmd.Execute()` with `telemetry.Report(Version)` (cmd/hatchet-cli/cli/root.go:14368, cmd/hatchet-cli/main.go:27886). Release is built by `cmd/hatchet-cli/.goreleaser.yml` (CGO_ENABLED=0, linux/darwin/windows × amd64/arm64, ldflags set `cli.Version`, plus macOS quill sign/notarize, Homebrew cask, SBOM) (cmd/hatchet-cli/.goreleaser.yml:2102).

Client construction (`cmd/hatchet-cli/cli/client.go:2222`): `NewClientFromProfile` builds a `ClientConfigFile` from the profile (default `tlsStrategy = "tls"`) and injects the TLS config explicitly so ambient `HATCHET_CLIENT_TLS_*` env vars cannot override the profile; `newClientFromProfileOnly` (MCP path) additionally falls back to JWT claims (`GetConfFromJWT`) for tenant/server/gRPC fields and fail-closes if `hatchetClient.TenantId() != cfg.TenantId`. `clientFromCmd` resolves `--profile` or an interactive `selectProfileForm`, and `clientTenantUUID` parses the tenant id (cmd/hatchet-cli/cli/client.go:2222).

Command inventory (all under `cmd/hatchet-cli/cli/`):

| Command | File | Notes |
|---|---|---|
| `trigger [trigger-name]` (+ `manual`) | trigger.go:16949 | runs `hatchet.yaml` triggers or manual workflow trigger; flags `--profile/-p`, `--workflow/-w`, `--json/-j`, `--output/-o`; `ReservedTriggerManual = "manual"` |
| `worker dev` / `worker list` (+ `workers`, `wrk`) | worker.go:27202 | `dev` needs `hatchet.yaml` (`worker.LoadWorkerConfig`), supports `--no-reload`, `--run-cmd`; `list` overrides `PersistentPreRun` to skip config and offers TUI vs `-o json` |
| `cron` (`crons`, `cron-job`, `cron-jobs`) → `list/get/create/delete/enable/disable` | crons.go:2443 | `create` flags `--workflow/-w`, `--cron/-c`, `--name/-n`, `--input/-i`, `--input-file`; delete prompts with a huh selector and `--yes` |
| `runs` | runs.go:14430 | run inspection/replay surface over the REST client (chunk-truncated; see cut list) |
| `scheduled` | scheduled.go:14919 | scheduled-run listing/triggering with TUI + JSON modes |
| `profile` (`profiles`, `prof`) → `add/remove/list/show/env/update/set-default/unset-default` | profile.go:12367 | stores address+token per environment; `env --name` prints `HATCHET_CLIENT_*` exports (chunk-truncated) |
| `server start` (`servers`, `srv`) | server.go:15377 | Docker-based local `hatchet-lite` + Postgres; flags `--dashboard-port`, `--grpc-port`, `--project-name`, `--profile`, `--tag`, `--pull-policy`, `--disable-auth` (dev image) |
| `quickstart` | quickstart.go:13070 | scaffolds a worker project from `hatchet-quickstarts.TemplatesFS()`; flags `--use-case`, `--language/-l`, `--package-manager/-m`, `--project-name/-p`, `--directory/-d` (chunk-truncated) |
| `mcp` → `serve/auth/install` | mcp.go:11012 | local MCP server for AI coding agents over stdio; `auth --grant/--revoke/--all/--list`, `install --target/--user/--grant/--print`; only explicitly granted profiles usable |
| `docs` → `install [cursor\|claude-code]` | docs.go:2967 | `defaultMCPURL = "https://docs.hatchet.run/api/mcp"`; writes `.cursor/rules/hatchet-docs.mdc` or runs `claude mcp add --transport http hatchet-docs <url>`; `--url` override |
| `embedded-ui` | embedded_ui.go:3272 | serves the UI bundled in the binary (`ui.Bundled()`) and reverse-proxies `/api` to an embedded instance; flags `--api-url`, `--profile`, `--port`, `--host`, `--no-open`; token gate (`ui_token` query → `hatchet-ui-token` cookie, constant-time compare) + Host/Origin gate; auto-login as seeded admin (`admin@example.com` / `Admin123!!` unless `ADMIN_EMAIL`/`ADMIN_PASSWORD` set) (chunk-truncated) |
| `skills` | skills.go:16254 | installs `skill-assets/hatchet-cli` agent skills (`SKILL.md`, `agents-entry.md`, `references/*.md`: `debug-run`, `local-dev-embedded`, `replay-run`, `setup-cli`, `start-worker`, `trigger-and-watch`) |
| `workflows`, `workers`, `rate_limits`, `webhooks` | workflows.go:27655, workers_e2e_test.go:27584, rate_limits.go:13896, webhooks.go:27082 | list/detail TUI views (`tui.NewWorkflowsView`, `NewWorkersView`, ...) with `--profile` + `--output json` |
| `tui` | tui.go:26665 | shared Bubble Tea shell (`newTUIModel`, `ViewTypeCronJobs/Workers/...`) hosting `tui/` views: `runs_list`, `run_details`, `single_task`, `cron_jobs`, `scheduled_runs`, `workflow_details`, `worker_details`, `dag/` canvas/graph/layout/renderer, `content_viewer`, `events_util`, `help`, `status`, `table_custom`, `view`, `logo` (several chunk-truncated) |

`internal/` helpers for the CLI (all under `cmd/hatchet-cli/cli/internal/`):

| Helper | File | Job |
|---|---|---|
| `config/cli`, `config/worker` | config/cli/init.go:4662, config/worker/config.go:4828 | profile store + `hatchet.yaml` worker config loading |
| `drivers/docker` | docker.go:4911, ensure.go:4975, hatchet_lite.go:5336, network.go:6297, token.go:6344, image_pull_progress.go:5757 | `server start` container orchestration + image pull progress (hatchet_lite.go chunk-truncated) |
| `mcp/` | engine.go:6410, grants.go:6884, resolve.go:7210, server.go:7888, feedback.go:6638 | MCP engine, profile grants, resolver, stdio server (server.go chunk-truncated) |
| `patternmatcher/` | patternmatcher.go:8869, dir.go:8599 | dockerignore-style matching for the dev file watcher (chunk-truncated) |
| `pm/` | pm.go:9930, filewatcher.go:9714, process_unix.go:10053, process_windows.go:10129 | dev-loop process manager + file watcher |
| `styles/`, `telemetry/`, `templater/`, `ui/` | styles.go:10185, telemetry.go:10405, templater.go:10812, selection.go:10471, ui.go:10981 | Lipgloss theme, CLI telemetry report, quickstart template selection/validation, embedded-UI `Bundled()` flag |

## hatchet-lite — all-in-one binary
`Use: "hatchet-lite"`, `Short: "hatchet-lite runs a Hatchet instance with static files, API and engine all served on the same instance."` (cmd/hatchet-lite/main.go:28493). `start()` requires `LITE_STATIC_ASSET_DIR` and `LITE_FRONTEND_PORT` (`LITE_RUNTIME_PORT` defaults to `8082`, `LITE_FRONTEND_BASE_PATH` to `/`), defaults `SERVER_MSGQUEUE_KIND=postgres` when no queue env is set, launches `api.Start` + static file server + `engine.Run` as goroutines, and serves a reverse proxy routing `/api*` to the API port and everything else to the frontend (cmd/hatchet-lite/main.go:28493).

## hatchet-loadtest — synthetic load driver
`LoadTestConfig` fields: `Namespace, Events, EmitWorkers, Concurrency, Duration, Wait, Delay, WorkerDelay, RegistrationTimeout, Slots, FailureRate, PayloadSize, EventFanout, DagSteps, RlKeys, RlLimit, RlDurationUnit, AverageDurationThreshold, PlotDir, SelectEventKeys, ExcludeEventKeys, EventKeys, ExternalWorker, TimingSampleRate` (cmd/hatchet-loadtest/main.go:30085). Helpers: `do.go` (run execution, chunk-truncated), `emit.go` (event emission), `gate.go` (16-line gate), `run.go` (runner), `timing.go` (timing analysis, chunk-truncated), `slack.go` (reporting), `rampup/` (ramped variant with its own `do/emit/gate/run`), `go/main.go` (external SDK worker registering `load-test-0..N`, chunk-truncated) (cmd/hatchet-loadtest/do.go:28683, cmd/hatchet-loadtest/emit.go:29100, cmd/hatchet-loadtest/gate.go:29366, cmd/hatchet-loadtest/run.go:30797, cmd/hatchet-loadtest/timing.go:31218, cmd/hatchet-loadtest/slack.go:31076, cmd/hatchet-loadtest/rampup/do.go:30224, cmd/hatchet-loadtest/go/main.go:29431).

## hatchet-migrate — schema migration runner
`Use: "hatchet-migrate"`, `Short: "hatchet-migrate runs database migrations for Hatchet."`, with `--version`, down-migration string, `--up-to-penultimate`, `--up-to` (mutually exclusive) flags (cmd/hatchet-migrate/main.go:31596). `migrate/run.go` embeds `migrations/*.sql` (`//go:embed migrations/*.sql`), imports Go migrations for side effects (`_ ".../migrate/migrations"`), and exposes `RunMigrations(ctx, WithUpToPenultimate(), WithUpToVersion(v), WithDatabaseURL(url), WithLogger(l))` over goose+pgx with retry; the standalone command logs at debug/console while the library default is info/JSON stderr (cmd/hatchet-migrate/migrate/run.go:52224, chunk-truncated). The chunk contains ~200 versioned migration files from `20240115180414_init.sql` through `20261008180511_v1_0_170.sql`, including Go data migrations such as `20251226153622_v1_0_66.go`, `20260216000003_v1_0_79_c_backfill_slots.go`, `20260324135804_v1_0_92.go`, `20260424190713_v1_0_99.go`, `20260511164037_v1_0_107.go`, `20260608141858_v1_0_116.go`, `20260715190323_v1_0_130.go`, `20260806002346_v1_0_137.go`, `20260814121501_v1_0_142.go`, `20260925164500_v1_0_158.go`, `20261007093000_v1_0_162.go` (cmd/hatchet-migrate/migrate/migrations/:31704–52221).

## hatchet-staticfileserver — frontend file server
`main.go` takes `-port` (default `80`), `-static-asset-dir` (default `.`), `-base-path` (default `$BASE_PATH` or `/`) and serves `staticfileserver.NewStaticFileServer(dir, basePath)` with a 5s `ReadHeaderTimeout` (cmd/hatchet-staticfileserver/main.go:52612). `NewStaticFileServer` builds a chi router: `/` renders `index.html` as a Go template with `{BasePath}`, missing files fall back to index (SPA), `X-Frame-Options: DENY` is set, `/assets/*` is immutable-cached and html/js is `no-cache`, with `routePrefix(basePath)` mounting under a sub-path when configured (cmd/hatchet-staticfileserver/staticfileserver/server.go:52656).

## Truncation note
The chunk cuts the bodies of these files; claims above avoid their internals: `cli/crons.go`, `cli/embedded_ui.go`, `cli/embedded_ui_session.go`, `cli/embedded_ui_session_test.go`, `cli/embedded_ui_test.go`, `internal/drivers/docker/hatchet_lite.go`, `internal/mcp/server.go`, `internal/mcp/tools_test.go`, `internal/patternmatcher/patternmatcher.go`, `internal/patternmatcher/patternmatcher_test.go`, `cli/mcp_install.go`, `cli/mcp_install_test.go`, `cli/profile.go`, `cli/quickstart.go`, `cli/quickstart_e2e_test.go`, `cli/runs.go`, `cli/trigger.go`, `cli/tui/help.go`, `cli/tui/run_details.go`, `cli/tui/runs_list.go`, `cli/tui/runs_list_filters.go`, `cli/tui/single_task.go`, `cli/tui/worker_details.go`, `cli/tui/workers.go`, `cli/tui/workflow_details.go`, `cli/tui/workflows.go`, `cli/tui.go`, `cli/worker.go`, `engine/engine/run.go`, `loadtest/do.go`, `loadtest/go/main.go`, `loadtest/timing.go`, `migrate/migrations/20240115180414_init.sql`, `migrate/migrations/20250224171706_v1_0_0.sql`, `migrate/migrations/20250407012633_v1_0_11.sql`, `migrate/migrations/20260302193424_v1_0_83.sql`, `migrate/migrations/20260424190713_v1_0_99.go`, `migrate/migrations/20260509015727_v1_0_106.sql`, `migrate/migrations/20260511174313_v1_0_108.sql`, `migrate/migrations/20260722000000_batching_consolidated_v1_0_133.sql`, `migrate/migrations/20260817211000_v1_0_144.sql`, `migrate/migrations/20260901120000_v1_0_151.sql`, `migrate/migrations/20261007165555_v1_0_164.sql`, `migrate/migrations/20261008173835_v1_0_168.sql`, `migrate/migrations/20261008180511_v1_0_170.sql`, `migrate/run.go` (cmd chunk:2443–52609).

**Covers:** `cmd/hatchet-admin/` (cli: `authdisabled.go`, `k8s.go`, `keyset.go`, `quickstart.go`, `root.go`, `seed.go`, `token.go`, `seed/`, `certs/`; `main.go`), `cmd/hatchet-api/` (`api/run.go`, `main.go`), `cmd/hatchet-cli/` (`main.go`, `.goreleaser.yml`, `cli/`: `client.go`, `crons.go`, `docs.go`, `embedded_ui.go`, `embedded_ui_session.go`, `mcp.go`, `mcp_install.go`, `profile.go`, `quickstart.go`, `rate_limits.go`, `root.go`, `runs.go`, `scheduled.go`, `server.go`, `skills.go`, `trigger.go`, `tui.go`, `tui/`, `worker.go`, `workflows.go`, `webhooks.go`, `skill-assets/`, `testharness/`, `internal/`), `cmd/hatchet-engine/` (`engine/run.go`, `engine/operators.go`, `engine/version.go`, `main.go`), `cmd/hatchet-lite/main.go`, `cmd/hatchet-loadtest/` (`main.go`, `do.go`, `emit.go`, `gate.go`, `run.go`, `timing.go`, `slack.go`, `rampup/`, `go/`), `cmd/hatchet-migrate/` (`main.go`, `migrate/run.go`, `migrate/migrations/`), `cmd/hatchet-staticfileserver/` (`main.go`, `staticfileserver/server.go`)
