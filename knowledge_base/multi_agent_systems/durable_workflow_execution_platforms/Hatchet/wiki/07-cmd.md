> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# cmd
**In one sentence:** `cmd` holds every runnable binary — `hatchet-admin`, `hatchet-api`, `hatchet-cli` (`hatchet`), `hatchet-engine`, `hatchet-lite`, `hatchet-loadtest`, `hatchet-migrate`, and `hatchet-staticfileserver` — each a cobra entrypoint that loads config and starts one slice of the system.
## Key points
- `hatchet-admin` (`cmd/hatchet-admin/cli/root.go:19`, `cmd/hatchet-admin/main.go:7`) is the operator CLI (`Use: "hatchet-admin"`) whose `Execute()` wires `--version` and `--config` persistent flags and dispatches to `quickstart`, `seed`, `token`, `keyset`, `k8s`, and hidden `authdisabled` subcommands.
- `hatchet-admin quickstart` (`cmd/hatchet-admin/cli/quickstart.go:34`, `cmd/hatchet-admin/cli/quickstart.go:61`) runs three skippable stages — `certs`, `keys`, `seed` (`StageCerts`/`StageKeys`/`StageSeed`) — generating TLS certs via the embedded `generate-certs.sh`, cookie secrets via `random.Generate(16)`, and keysets via `encryption.GenerateLocalKeys()`, then writing `database.yaml`/`server.yaml` into `--generated-config-dir`.
- `hatchet-admin` seeds identity: `seed`/`seed-cypress` (`cmd/hatchet-admin/cli/seed.go:9`, `cmd/hatchet-admin/cli/seed/seed.go:1`) create the admin user plus default tenant (and a fixed `authdisabled-default` API token expiring 2100-01-01 when `authmode.IsDisabled`), while `token create` (`cmd/hatchet-admin/cli/token.go:32`) mints tenant JWTs with `--tenant-id`, `--name`, `--expiresIn/-e` (default `90*24*time.Hour`).
- `hatchet-api` and `hatchet-engine` are the split server processes: `hatchet-api` (`cmd/hatchet-api/main.go:21`, `cmd/hatchet-api/api/run.go:41`) builds an `APIServer` via `CreateServerFromConfig` and blocks on `interruptCh`, while `hatchet-engine` (`cmd/hatchet-engine/main.go:21`, `cmd/hatchet-engine/engine/run.go:81`) runs `Run`/`RunWithConfig`, dispatching to `runV1Config` vs `runV0Config` by `sc.HasService(...)` and starting scheduler, dispatcher, ingestor, ticker, retention, OLAP/task controllers plus the in-process DAG operator claimer (`cmd/hatchet-engine/engine/operators.go:27`).
- `hatchet` (the client CLI, `cmd/hatchet-cli/cli/root.go:22`, `cmd/hatchet-cli/main.go:1`) is `Use: "hatchet"` ("the client CLI for Hatchet") with `-v/--version`, profile-driven (`--profile/-p`) `runs`, `cron`, `scheduled`, `worker`, `trigger`, `workflows`, `webhooks`, `rate-limits` commands that all share a dual TUI-vs-`--output json` mode plus a local MCP server (`mcp serve|auth|install`) and `docs install` for Cursor/Claude Code.
- `hatchet server start/stop` and `hatchet worker dev` (`cmd/hatchet-cli/cli/server.go:6`, `cmd/hatchet-cli/cli/worker.go:47`) manage local development: `server start` runs hatchet-lite Postgres+engine containers through `DockerDriver.RunHatchetLite` (flags `--dashboard-port/-d`, `--grpc-port/-g`, `--project-name/-p`, `--profile/-n`, `--tag/-t`, `--pull-policy`, `--disable-auth`) and writes a CLI profile, while `worker dev` requires `hatchet.yaml` (`WorkerConfig` with `triggers[]`, `dev{preCmds,runCmd,files,reload}`) and supports `--no-reload`/`--run-cmd/-r`.
- `hatchet-lite`, `hatchet-migrate`, `hatchet-loadtest`, `hatchet-staticfileserver` are single-purpose binaries: `hatchet-lite` (`cmd/hatchet-lite/main.go:20`) co-runs API + engine + static-file server behind one reverse proxy (`/api` → API, else → frontend, defaults `LITE_RUNTIME_PORT=8082`, msgqueue falls back to `postgres`); `hatchet-migrate` (`cmd/hatchet-migrate/main.go:18`) runs goose migrations with `--down`, `--up-to`, `--up-to-penultimate`; `loadtest` (`cmd/hatchet-loadtest/main.go:42`) drives event throughput with `--events/-e`, `--concurrency/-c`, `--duration/-d`, `--eventFanout/-F`, `--externalWorker`; `hatchet-staticfileserver` (`cmd/hatchet-staticfileserver/main.go:11`) serves `index.html` SPA fallback with `--port`, `--static-asset-dir`, `--base-path`/`$BASE_PATH`.
---
## hatchet-admin: root, authdisabled, certs
Root command wires version/config and subcommands verbatim (`cmd/hatchet-admin/cli/root.go:11`):

```go
var Version = "v0.1.0-alpha.0"
var rootCmd = &cobra.Command{
	Use:   "hatchet-admin",
	Short: "hatchet-admin performs administrative tasks for a Hatchet instance.",
}
```

`Execute()` registers the two global flags (`cmd/hatchet-admin/cli/root.go:52`):

| Flag | Default | Meaning |
|---|---|---|
| `--version` | `false` | print version and exit |
| `--config` | `""` | path to the config folder |

Hidden probe (`cmd/hatchet-admin/cli/authdisabled.go:5`):

```go
var authDisabledCmd = &cobra.Command{
	Use:    "authdisabled",
	Short:  "exit 0 if this is an authdisabled build, 1 otherwise",
	Hidden: true,
	Run: func(cmd *cobra.Command, args []string) {
		if !authmode.IsDisabled {
			os.Exit(1)
		}
	},
}
```

TLS fixtures are checked-in OpenSSL configs plus a generator (`cmd/hatchet-admin/cli/certs/cluster-cert.conf:1`, `cmd/hatchet-admin/cli/certs/generate-certs.sh:8`):

```ini
[dn]
C = US
ST = NY
O = Hatchet
CN = cluster
```

```bash
openssl genrsa -out $CERTS_DIR/ca.key 4096
openssl req -new -x509 -key $CERTS_DIR/ca.key -sha256 -subj "/C=US/ST=NY/O=Hatchet" -days 365 -out $CERTS_DIR/ca.cert
```

The three identities are `CN = cluster`, `CN = internal-admin`, `CN = worker` (`cmd/hatchet-admin/cli/certs/cluster-cert.conf:9`, `cmd/hatchet-admin/cli/certs/internal-admin-client-cert.conf:10`, `cmd/hatchet-admin/cli/certs/worker-client-cert.conf:10`), all with `DNS.1 = localhost|cluster` and `IP.1 = ::1, IP.2 = 127.0.0.1` SANs.

## hatchet-admin: quickstart, keyset, k8s
`quickstart` flags (`cmd/hatchet-admin/cli/quickstart.go:49`):

| Flag | Default | Meaning |
|---|---|---|
| `--cert-dir` | `./certs` | where certificates are stored |
| `--generated-config-dir` | `./generated` | where generated config is written |
| `--skip` | `[]` | steps to skip: `certs`, `keys`, `seed` |
| `--overwrite` | `true` | overwrite generated files if they exist |

Pipeline verbatim (`cmd/hatchet-admin/cli/quickstart.go:81`):

```go
if !shouldSkip(StageCerts) { setupCerts(generated) }
if !shouldSkip(StageKeys)  { generateKeys(generated) }
writeGeneratedConfig(generated)
if !shouldSkip(StageSeed)  { runSeed(configLoader) }
```

`setupCerts` requires `openssl` and `bash` on `$PATH`, writes the three embedded `*.conf` blobs (`//go:embed certs/...`), and runs the embedded `GenerateCertsScript` via `bash -s - <certDir>` only when `overwrite` or `ca.key`/`ca.cert` are missing (`cmd/hatchet-admin/cli/quickstart.go:148`). `generateKeys` creates two `random.Generate(16)` cookie secrets (`"%s %s"`) and, unless CloudKMS is enabled, `encryption.GenerateLocalKeys()` master + JWT keysets (`cmd/hatchet-admin/cli/quickstart.go:214`); `writeGeneratedConfig` marshals `database.yaml` + `server.yaml` with `0600` perms (`cmd/hatchet-admin/cli/quickstart.go:330`).

`keyset` manages encryption key material (`cmd/hatchet-admin/cli/keyset.go:19`): `keyset create-local-keys` prints or writes `master.key`, `private_ec256.key`, `public_ec256.key`, `public_handle_unencrypted_ec256.key` into `--key-dir`; `keyset create-cloudkms-jwt` requires `--credentials` (JSON file) and `--key-uri` and writes only the three JWT files (`cmd/hatchet-admin/cli/keyset.go:126`).

`k8s` bootstraps in-cluster config (`cmd/hatchet-admin/cli/k8s.go:31`): `k8s quickstart` (defaults `--resource-type secret`, `--namespace default`, `--resource-name hatchet-config`, plus `--skip`, `--overwrite`) generates `SERVER_AUTH_COOKIE_SECRETS` and `SERVER_ENCRYPTION_{MASTER_KEYSET,JWT_PRIVATE_KEYSET,JWT_PUBLIC_KEYSET}` into a Secret/ConfigMap via the `configModifier` get/set/create/update helper; `k8s create-worker-token` (default `--resource-name hatchet-client-config`) loads server config with RabbitMQ and security checks disabled, mints a 100-year `GenerateTenantToken`, and stores it as `HATCHET_CLIENT_TOKEN` (`cmd/hatchet-admin/cli/k8s.go:120`, `cmd/hatchet-admin/cli/k8s.go:195`).

## hatchet-admin: seed and token
`seed` / `seed-cypress` (`cmd/hatchet-admin/cli/seed.go:9`):

```go
var seedCmd = &cobra.Command{Use: "seed", Short: "seed create initial data in the database."}
var seedCypressCmd = &cobra.Command{Use: "seed-cypress", Short: "seed-cypress create initial data in the database for cypress."}
```

Both go through `loader.NewConfigLoader(configDirectory).InitDataLayer()`; `runSeed` additionally swaps in a console `info` logger so seeding output is visible (`cmd/hatchet-admin/cli/seed.go:53`). `SeedDatabase` (`cmd/hatchet-admin/cli/seed/seed.go:1`) validates `ADMIN_PASSWORD` (`8–64 chars, upper+lower+number`), creates the admin user (`EmailVerified=true`), creates the default tenant by `DefaultTenantID`, adds the user as `OWNER`, and in `authmode.IsDisabled` inserts the embedded API token (`name="authdisabled-default"`, `ExpiresAt: 2100-01-01`, `Internal: true`) after asserting `DefaultTenantID == EmbeddedTokenTenantID` (`cmd/hatchet-admin/cli/seed/seed.go:88`, `cmd/hatchet-admin/cli/seed/seed.go:108`).

`SeedDatabaseForCypress` (`cmd/hatchet-admin/cli/seed/seed-cypress.go:41`) is deterministic and idempotent: three users (`owner@example.com` OWNER on both tenants, `admin@example.com` ADMIN, `member@example.com` MEMBER), two tenants (`tenant1`, `tenant2`), membership reconciliation that deletes disallowed memberships, and codegen of `frontend/app/cypress/support/seeded-users.generated.ts` exporting `seededUsers`, `seededUsersList`, `seedUsersForEnv` (`cmd/hatchet-admin/cli/seed/seed-cypress.go:302`, `cmd/hatchet-admin/cli/seed/seed-cypress.go:305`).

`token create` flags (`cmd/hatchet-admin/cli/token.go:44`):

| Flag | Default | Meaning |
|---|---|---|
| `--tenant-id` | `""` (falls back to seed default) | tenant UUID for the token |
| `--name` | `"default"` | token name |
| `--expiresIn/-e` | `90*24*time.Hour` | token lifetime |

In `authdisabled` builds it just prints `authmode.EmbeddedToken()` without minting; otherwise it builds a server with `MessageQueue.Enabled=false`, `SecurityCheck.Enabled=false`, resolves the tenant via `tenantIDForTokenCreate`, and prints `defaultTok.Token` (`cmd/hatchet-admin/cli/token.go:68`).

## hatchet-api and hatchet-engine entrypoints
`hatchet-api` root (`cmd/hatchet-api/main.go:21`, `cmd/hatchet-api/api/run.go:41`):

```go
var rootCmd = &cobra.Command{Use: "hatchet-api", Short: "hatchet-api runs a Hatchet instance."}
```

`Run: printVersion → NewConfigLoader(configDirectory) → api.Start(cf, interruptChan, Version)`. `api.Start` initializes OTEL from `SERVER_OTEL_{SERVICE_NAME,COLLECTOR_URL,INSECURE,TRACE_ID_RATIO,COLLECTOR_AUTH}`, calls `CreateServerFromConfig`, runs `run.NewAPIServer(server)`, blocks on `<-interruptCh`, then runs teardowns (`cmd/hatchet-api/api/run.go:1`).

`hatchet-engine` root adds one extra flag (`cmd/hatchet-engine/main.go:21`):

| Flag | Default | Meaning |
|---|---|---|
| `--version` | `false` | print version and exit |
| `--config` | `""` | path to config folder |
| `--no-graceful-shutdown` | `false` | skip graceful shutdown (nodemon/air) |

`engine.Run(ctx, cf, version, overrides...)` → `CreateServerFromConfig` → `RunWithConfig` → `runV1Config` if `HasService("all"|"scheduler"|"controllers"|"grpc-api")` else `runV0Config` (`cmd/hatchet-engine/engine/run.go:35`, `cmd/hatchet-engine/engine/run.go:81`). `runV0Config` conditionally starts partitions, `schedulerv1`, `ticker`, `task`, `olap`, `retention`, `dispatcher` + `ingestor`, gRPC services, and health/prometheus probes, all registered on a `cleanup.Cleanup` chain (`cmd/hatchet-engine/engine/run.go:55`). The operator claimer hosts DAG operators in-process (`claimer.WithFactory(sqlcv1.V1OperatorKindDAG, ...)`) with a 60s `operatorStopTimeout` ordered shutdown before dispatcher drain (`cmd/hatchet-engine/engine/operators.go:8`). Fallback version constant is `DefaultVersion = "v0.94.16"` (`cmd/hatchet-engine/engine/version.go:6`).

## hatchet CLI: root, client, profiles, worker-dev config
Client root (`cmd/hatchet-cli/cli/root.go:22`):

```go
var rootCmd = &cobra.Command{Use: "hatchet", Short: "hatchet is the client CLI for Hatchet."}
```

`Execute()` wraps `rootCmd.Execute()` with `telemetry.Report(Version)`; only persistent flag is `-v/--version` (`cmd/hatchet-cli/cli/root.go:40`). Global CLI state (`~/.hatchet/{config.yaml,profiles}`, `0700` dir, `0600` files) is initialized in `internal/config/cli/init.go`, with telemetry default-on and endpoint `https://security.hatchet.run` plus a persisted `telemetry_id` (`cmd/hatchet-cli/cli/internal/config/cli/init.go:8`, `cmd/hatchet-cli/cli/internal/config/cli/telemetry.go:7`).

Client construction (`cmd/hatchet-cli/cli/client.go:22`): `NewClientFromProfile` defaults empty `TLSStrategy` to `"tls"`, derives `tlsServerName` via `net.SplitHostPort(profile.GrpcHostPort)`, pins TLS via `loaderutils.LoadClientTLSConfig` so ambient `HATCHET_CLIENT_TLS_*` env cannot override the profile, and tags gRPC with `analytics.SourceCLI`. `newClientFromProfileOnly` (used by MCP) never reads `HATCHET_CLIENT_*` env, falls back missing tenant/server/gRPC fields to JWT claims via `GetConfFromJWT`, and fails closed if `hatchetClient.TenantId() != cfg.TenantId` (`cmd/hatchet-cli/cli/client.go:76`). Per-command `clientFromCmd` reads `--profile` or prompts via `selectProfileForm(true)` (`cmd/hatchet-cli/cli/client.go:171`).

`hatchet.yaml` worker config (`cmd/hatchet-cli/cli/internal/config/worker/config.go:10`):

```yaml
triggers:
  - command: "npm run worker"   # name:, description: optional
dev:
  preCmds: ["npm install"]
  runCmd: "npm run dev"
  files: ["src/**/*.ts"]
  reload: true
```

`LoadWorkerConfig()` returns `nil, nil` when no `hatchet.yaml` exists; `worker` parent command exits with `workerConfigMissingView()` unless the subcommand overrides `PersistentPreRun` (list/get do) (`cmd/hatchet-cli/cli/worker.go:7`).

## hatchet CLI: runs, crons, scheduled, trigger, workers, workflows
All resource commands share the pattern: default interactive BubbleTea TUI, `--output/-o json` for raw JSON; destructive ops add `--yes` (`cmd/hatchet-cli/cli/crons.go:29`, `cmd/hatchet-cli/cli/runs.go:10`).

- `cron` (aliases `crons,cron-job,cron-jobs`): `list [--limit 50 --offset 0]`, `get <cron-id>`, `create --workflow/-w --cron/-c --name/-n --input/-i --input-file`, `delete [cron-id] [--yes]`, `enable <cron-id>`, `disable <cron-id> [--yes]`; create resolves workflow name (not UUID) and defaults `cronName = workflowName + "-cron"` (`cmd/hatchet-cli/cli/crons.go:28`).
- `runs` (alias `run`): `list [-o json --since --until --workflow --status --limit --offset --only-tasks]`, `get <run-id>`, `cancel [run-id]`, `replay [run-id]`, `logs <run-id>`; single cancel/replay sends `ExternalIds`, bulk requires `--since` and sends `Filter` after counting matches (`cmd/hatchet-cli/cli/runs.go:40`).
- `scheduled` (aliases `schedule,scheduled-runs,schedules`): `list|get|create|delete` over scheduled runs with the same TUI/JSON split (`cmd/hatchet-cli/cli/scheduled.go:10`).
- `trigger`, `workflows`, `webhooks`, `rate-limits`: workflow trigger/inspect plus e2e harnesses (`h.RunJSON(...)`, `NewTUI(t,h)` with `//go:build e2e_cli`) asserting `rows` arrays and TUI headers (`cmd/hatchet-cli/cli/trigger.go:1`, `cmd/hatchet-cli/cli/crons_e2e_test.go:11`).
- `worker dev [--profile/-p --no-reload --run-cmd/-r]`, `worker list|get [-o json]`: dev runs `preCmds` via `pm.Exec`, then `RunWorkerDev` with file watching; list/get call `WorkerListWithResponse`/`WorkerGetWithResponse` (`cmd/hatchet-cli/cli/worker.go:46`).

`trigger.go` (698 lines, tail truncated in chunk) and `runs.go` (1139 lines, tail truncated in chunk) both resolve workflow by name-or-ID helpers (`resolveWorkflowName`/`resolveWorkflowID`) before calling REST create/list endpoints.

## hatchet CLI: server, embedded-ui, mcp, docs, skills, TUI
`server start` (`cmd/hatchet-cli/cli/server.go:7`) provisions Docker `hatchet-lite` (`ghcr.io/hatchet-dev/hatchet/hatchet-lite`, dev variant `hatchet-lite-dev` via `--disable-auth`) with auto-detect ports from 8888/7077, `WithImageTag`/`WithPullPolicy(always|missing|never)`/`WithProjectName`, captures token + bound ports via callbacks, then writes the CLI profile and sets it default-if-unset; `server stop [--project-name/-p]` calls `StopHatchetLite`. Success view prints dashboard URL plus `admin@example.com / Admin123!!` (or "Authentication is disabled") (`cmd/hatchet-cli/cli/server.go:155`).

`embedded-ui` (`cmd/hatchet-cli/cli/embedded_ui.go:30`) serves the CLI-bundled dashboard for embedded instances only: resolves target from `--api-url` | `--profile` | default `http://localhost:28243`, verifies `GET /api/v1/meta` has `Embedded=true`, auto-signs-in as seeded admin (`admin@example.com`/`Admin123!!`, overridable by `ADMIN_EMAIL`/`ADMIN_PASSWORD`), gates browser access with a 32-byte hex `ui_token` cookie + `Host`/CSRF `Origin` checks, and proxies `/api` with a `sessionTransport` that replays buffered bodies (≤8MiB), backs off logins by 2s, and never forwards the ui-token upstream (`cmd/hatchet-cli/cli/embedded_ui.go:124`, `cmd/hatchet-cli/cli/embedded_ui_session.go:37`).

`mcp` (`cmd/hatchet-cli/cli/mcp.go:21`): `mcp serve` (stdio server from `mcp.NewServer` with profile-source + grant-store + `newClientFromProfileOnly` factory), `mcp auth [--grant --revoke --all --list]` (interactive multi-select; `'*'` grants future profiles), `mcp install [--target claude-code,cursor,vscode,codex --user --grant --print]`; MCP engine layer lives in `cli/internal/mcp/{engine,server,resolve,grants,feedback}.go`.

`docs` (`cmd/hatchet-cli/cli/docs.go:22`): constants `defaultMCPURL = "https://docs.hatchet.run/api/mcp"`, `docsBaseURL = "https://docs.hatchet.run"`; `docs install [cursor|claude-code] [--url]` writes `.cursor/rules/hatchet-docs.mdc` or runs `claude mcp add --transport http hatchet-docs <url>`.

Agent skills ship as `cli/skill-assets/hatchet-cli/SKILL.md` + `references/{setup-cli,local-dev-embedded,start-worker,trigger-and-watch,debug-run,replay-run}.md`, teaching `-p PROFILE`, `-o json`, temp-file inputs, and embedded-mode defaults (`cmd/hatchet-cli/cli/skill-assets/hatchet-cli/SKILL.md:1`). The BubbleTea TUI tree (`cli/tui*.go`, `cli/tui/{runs_list,run_details,workers,workflows,cron_jobs,scheduled_runs,rate_limits,webhooks,dag/*}.go`) renders lists/details/DAG canvas with `--output json` bypasses.

## hatchet-lite, loadtest, migrate, staticfileserver
`hatchet-lite` (`cmd/hatchet-lite/main.go:20`): `Use: "hatchet-lite"`, requires `LITE_STATIC_ASSET_DIR` + `LITE_FRONTEND_PORT` (optional `LITE_FRONTEND_BASE_PATH=/`, `LITE_RUNTIME_PORT=8082`), defaults `SERVER_MSGQUEUE_KIND=postgres` when no MQ env is set, disables security checks, then concurrently runs `api.Start` + static file server + `engine.Run` behind a reverse proxy routing `/api*` → API port and everything else → frontend (`cmd/hatchet-lite/main.go:58`).

`hatchet-loadtest` (`cmd/hatchet-loadtest/main.go:42`, `cmd/hatchet-loadtest/do.go:1`, `cmd/hatchet-loadtest/rampup/do.go:25`): `loadtest` cobra command with `LoadTestConfig{Namespace, Events/-e=10, EmitWorkers, Concurrency/-c, Duration/-d=10s, Wait/-w=10s, Delay/-D, WorkerDelay/-p, RegistrationTimeout=60s, Slots/-s, FailureRate/-f, PayloadSize/-P=0kb, EventFanout/-F=1, DagSteps/-g=1, RlKeys/RlLimit/RlDurationUnit, --select/--exclude event keys, --externalWorker, --timingSampleRate=1}`; `do()` computes rolling averages, plots latency PNGs via `go-charts`, and supports external SDK workers (`cmd/hatchet-loadtest/go/main.go:1`) plus a `rampup` sub-package with escalating emit rates.

`hatchet-migrate` (`cmd/hatchet-migrate/main.go:18`): `Use: "hatchet-migrate"` with `--version`, `--down <goose-version>`, `--up-to <version>`, `--up-to-penultimate` (mutually exclusive); runs `migrate.RunMigrations`/`RunDownMigration` at debug console logging. The bundled history in `cmd/hatchet-migrate/migrate/migrations/` spans `20240115180414_init.sql` (initial `TenantMemberRole`, `WorkflowRunStatus`, `User/Tenant/Event/Workflow/JobRun/StepRun/Worker` tables) through `v1_0_164`, including Go backfills (`..._backfill_slots.go`, `v1_0_99.go`, `v1_0_107.go`, `v1_0_162.go`) and batching/durable-stream/OLAP evolutions.

`hatchet-staticfileserver` (`cmd/hatchet-staticfileserver/main.go:11`, `cmd/hatchet-staticfileserver/staticfileserver/server.go:13`): flags `--port=80`, `--static-asset-dir=.`, `--base-path=$BASE_PATH|/`; chi router falls back to templated `index.html` (with `BasePath`) on missing paths, sets `X-Frame-Options: DENY`, `Cache-Control: public, max-age=31536000, immutable` under `/assets/`, `no-cache` for html/js.

Chunk-truncation notice: the source chunk cut the tails of `crons.go`, `embedded_ui.go`, `embedded_ui_session.go`, `embedded_ui_session_test.go`, `drivers/docker/hatchet_lite.go`, `internal/mcp/server.go`, `internal/mcp/tools_test.go`, `patternmatcher*.go`, `mcp_install.go`, `mcp_install_test.go`, `profile.go`, `quickstart.go`, `quickstart_e2e_test.go`, `runs.go`, `trigger.go`, `tui/help.go`, `tui/run_details.go`, `tui/runs_list.go`, `tui/runs_list_filters.go`, `tui/single_task.go`, `tui/worker_details.go`, `tui/workers.go`, `tui/workflow_details.go`, `tui/workflows.go`, `tui.go`, `worker.go`, `engine/run.go`, `loadtest/do.go`, `loadtest/go/main.go`, `loadtest/timing.go`, `migrate/run.go`, and the large migrations `20240115180414_init.sql`, `20250224171706_v1_0_0.sql`, `20250407012633_v1_0_11.sql`, `20260302193424_v1_0_83.sql`, `20260424190713_v1_0_99.go`, `20260509015727_v1_0_106.sql`, `20260511174313_v1_0_108.sql`, `20260722000000_batching_consolidated_v1_0_133.sql`, `20260817211000_v1_0_144.sql`, `20260901120000_v1_0_151.sql`, `20261007165555_v1_0_164.sql` — claims above use only the visible heads.

**Covers:** `cmd/hatchet-admin/**`, `cmd/hatchet-api/**`, `cmd/hatchet-cli/**`, `cmd/hatchet-engine/**`, `cmd/hatchet-lite/**`, `cmd/hatchet-loadtest/**`, `cmd/hatchet-migrate/**`, `cmd/hatchet-staticfileserver/**`
