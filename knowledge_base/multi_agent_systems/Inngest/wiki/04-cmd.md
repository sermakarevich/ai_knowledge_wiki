> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Cmd
**In one sentence:** `cmd/` is the Inngest CLI and server entrypoint layer that bootstraps the `inngest` binary and exposes `dev`, `start`, `api`, `login/logout/auth`, `debug`, `conformance`, `doctor`, and `version` commands over `urfave/cli/v3`.
## Key points
- The binary forces UTC (`os.Setenv("TZ","UTC")`, `time.Local = time.UTC`) then calls `execute()` in `cmd/main.go:7258`.
- The root `inngest` command in `cmd/root.go:7325` registers `login`, `logout`, `auth`, `api`, `dev`, `version`, `start`, and hidden `alpha` subcommands (`cmd/root.go:7370`).
- Global flags `--json`, `--verbose`, and `--log-level/-l` (`cmd/root.go:7307`) drive `LOG_HANDLER`/`LOG_LEVEL` env setup in `Before` (`cmd/root.go:7334`).
- `inngest dev` (`cmd/devserver/cmd.go:3717`) runs the local Dev Server while `inngest start` (`cmd/start/cmd.go:7410`) runs the server with external persistence requiring `--signing-key` and `--event-key` (`cmd/start/start.go:7673`).
- `inngest api` (`cmd/apiv2cli/cmd.go:90`) auto-generates one subcommand per discovered API v2 endpoint via `discoverEndpoints()` and `endpointCommands()` (`cmd/apiv2cli/cmd.go:119`), defaulting to `http://localhost:8288/api/v2` (`cmd/apiv2cli/cmd.go:68`).
- `login` uses OAuth Device Authorization with `--no-browser`, `--force`, `--insecure-storage` flags (`cmd/auth/cmd.go:915`), storing sessions in `~/.config/inngest` or `INNGEST_CONFIG_DIR` with OS keyring fallback (`cmd/auth/README.md:877`).
- `debug` (`cmd/debug/cmd.go:2179`, `--addr localhost:7777`) opens a gRPC `DebugClient` in `Before` and closes it in `After` (`cmd/debug/cmd.go:2192`), grouping `queue`, `pause`, `constraintapi`, `batch`, `singleton`, `debounce` subcommands (`cmd/debug/cmd.go:2222`).
- Hidden `alpha` (`cmd/alpha.go:19`) only groups experimental commands `api` (moved stub), `conformance`, `debug`, `doctor` (`cmd/alpha.go:24`).
---
## Root bootstrap
`cmd/main.go:7258`:
```go
func main() {
	if err := os.Setenv("TZ", "UTC"); err != nil {
		panic(err)
	}
	time.Local = time.UTC
	execute()
}
```
`cmd/root.go:7324` builds `&cli.Command{Name: "inngest", ...}` with `Flags: globalFlags` and `Commands:` (`cmd/root.go:7370`):
```go
Commands: []*cli.Command{
	authcmd.LoginCommand(),
	authcmd.LogoutCommand(),
	authcmd.AuthCommand(),
	apiv2cli.Command(),
	devserver.Command(),
	version.Command(),
	start.Command(),
	alpha(),
},
```
Global flags (`cmd/root.go:7307`):
| Flag | Default | Usage |
|---|---|---|
| `--json` | false | Output logs as JSON |
| `--verbose` | false | Enable verbose logging |
| `--log-level, -l` | `info` | `trace, debug, info, warn, error` |
`Before` sets `LOG_HANDLER=json` when `--json` or non-TTY (`cmd/root.go:7337`, `cmd/root.go:7382`), sets `LOG_LEVEL` from `--log-level`/`--verbose` (`cmd/root.go:7341`), skips telemetry for `api` then `tel.SendCmdExecutedEvent` otherwise (`cmd/root.go:7352`), and spawns `go update.Check` (`cmd/root.go:7359`); `After` calls `tel.Wait()` (`cmd/root.go:7363`). Help output is wrapped to append `update.Notify` (`cmd/root.go:7295`). Errors of type `*authcmd.ReportedError` exit silently with code 1, others are printed (`cmd/root.go:7387`).
`cmd/alpha.go:19`:
```go
return &cli.Command{
	Name:   "alpha",
	Hidden: true,
	Usage:  "experimental CLI commands",
	Commands: []*cli.Command{
		apiv2cli.MovedCommand(),
		conformance.Command(),
		debug.Command(),
		doctor.Command(),
	},
}
```
## API v2 CLI (`cmd/apiv2cli/`)
`Command()` (`cmd/apiv2cli/cmd.go:90`) declares `Name: "api"`, `Usage: "Call Inngest REST API v2 endpoints (beta)"`, `UsageText: "inngest api [target/auth flags] <endpoint> [endpoint flags]"` (`cmd/apiv2cli/cmd.go:91`). Constants (`cmd/apiv2cli/cmd.go:68`): `defaultDevServerOrigin = "http://localhost:8288"`, `defaultDevServerURL = defaultDevServerOrigin + "/api/v2"`, `cloudAPIURL = "https://api.inngest.com/v2"`, `defaultTimeout = 30 * time.Second`, `maxResponseBytes = 25 << 20`.
Common flags from `commonFlags()` (`cmd/apiv2cli/cmd.go:157`):
| Category | Flag | Notes |
|---|---|---|
| Target | `--prod` | Target Cloud Production unless `--api-host`/`--api-port` set |
| Target | `--config` | Path to config file |
| Target | `--api-host` | Custom host/origin; may include `/api/v2` or `/v2` |
| Target | `--api-port` | Custom port |
| Auth | `--api-key` | Bearer token; `Sources: cli.EnvVars("INNGEST_API_KEY")` |
| Auth | `--signing-key` | Bearer token |
| Auth | `--env` | Env slug; `Sources: cli.EnvVars("INNGEST_ENV")` |
| Target | `--timeout` | Default `30s` |
| Output | `--raw` | Print body without JSON formatting |
Each endpoint becomes a `cli.Command` with `Action` sending telemetry then `callEndpoint` (`cmd/apiv2cli/cmd.go:124`). Path params become positional `cli.StringArg` plus `Path`-category flags via `endpointArguments`/`endpointFlags` (`cmd/apiv2cli/cmd.go:219`, `cmd/apiv2cli/cmd.go:234`); body handling adds `--body`/`--body-file` (`cmd/apiv2cli/cmd.go:238`); proto fields map via `flagForField`: lists → `StringSliceFlag`, bool → `BoolFlag`, else `StringFlag`, deprecated → `Hidden` (`cmd/apiv2cli/cmd.go:301`); `rerun` adds special `--from-step` and `--input` flags (`cmd/apiv2cli/cmd.go:280`, `cmd/apiv2cli/cmd.go:290`). `canonicalCommandEndpoints` drops derived duplicates when an explicit `CommandNameExplicit` owner exists (`cmd/apiv2cli/cmd.go:351`). `callEndpoint` (`cmd/apiv2cli/cmd.go:403`) rejects extra positionals, disables timeout for streaming (`cmd/apiv2cli/cmd.go:413`), hints `start it with 'inngest dev'` on local failure (`cmd/apiv2cli/cmd.go:420`), prints login guidance on bare 401 (`cmd/apiv2cli/cmd.go:435`), caps bodies at `maxResponseBytes`, and pretty-prints JSON unless `--raw` or streaming (`cmd/apiv2cli/cmd.go:445`). `MovedCommand()` under alpha prints `The alpha api command has moved. Use 'inngest api' instead.` (`cmd/apiv2cli/cmd.go:106`).
## Auth (`cmd/auth/`, `cmd/internal/auth/`)
Commands (`cmd/auth/cmd.go:915`): `login` (`Usage: "Log in to Inngest Cloud"` with `--no-browser`, `--force`, `--insecure-storage`), `logout`, and `auth status`. `README` flow (`cmd/auth/README.md:867`): `inngest login` starts OAuth Device Authorization, opens Dashboard approval, user picks account/env/session duration; `--no-browser` prints URL manually, `--force` replaces login and revokes prior session, `--json` emits newline-delimited events without tokens (`cmd/auth/README.md:875`). Storage (`cmd/auth/README.md:877`): OS credential store, `--insecure-storage` opts into user-only plaintext file, metadata in `~/.config/inngest`, overridable by `INNGEST_CONFIG_DIR`. Precedence (`cmd/auth/README.md:881`): 1. `--api-key`/`INNGEST_API_KEY`, 2. explicit `--signing-key`, 3. stored login for target resource, 4. `INNGEST_SIGNING_KEY`.
`login` action (`cmd/auth/cmd.go:959`): skips when valid session exists unless `--force` (`cmd/auth/cmd.go:969`), starts `DeviceAuth` with `resource` param (`cmd/auth/cmd.go:984`), writes verification (`cmd/auth/cmd.go:988`), opens browser unless `--no-browser` (`cmd/auth/cmd.go:991`), polls `DeviceAccessToken` (`cmd/auth/cmd.go:998`), derives `MetadataFromToken` (`cmd/auth/cmd.go:1002`), locks store, saves new login before revoking old (`cmd/auth/cmd.go:1009`). `logout` (`cmd/auth/cmd.go:1043`): locks, deletes locally even if revoke fails, emits `{"type":"logout","revoked":...,"local_credentials_removed":true}` in JSON mode (`cmd/auth/cmd.go:1075`). `status` (`cmd/auth/cmd.go:1090`): refreshes via `AccessToken`, validates, `writeStatus` prints `Logged in to %s with access to %s. Session expires %s.` or JSON `auth_status` (`cmd/auth/cmd.go:1138`). `jsonAction` wrapper converts errors to `{"type":"error",...}` plus `ReportedError` to avoid double-print (`cmd/auth/cmd.go:1191`).
`cmd/internal/auth/client.go:4699`: `ClientID = "inngest-cli"`, `cloudIssuer = "https://api.inngest.com"`, `refreshLeeway = 30s`, `httpTimeout = 30s`; OAuth endpoints `/oauth/device/code`, `/oauth/token` (`cmd/internal/auth/client.go:4738`); `Issuer()` parses `INNGEST_API_HOST`, strips `/api/v2|/v2|/api` suffixes (`cmd/internal/auth/client.go:4751`); `Resource(issuer) = issuer + "/v2"` (`cmd/internal/auth/client.go:4776`); `AccessToken` returns cached token or serializes refresh under `Store.Lock`, rejects cross-resource tokens, saves rotated refresh tokens (`cmd/internal/auth/client.go:4784`); `Validate` GETs `<resource>/account`, treats 403 as valid, 401 as invalid (`cmd/internal/auth/client.go:4861`); `Revoke` POSTs `<issuer>/oauth/revoke` with `refresh_token` hint (`cmd/internal/auth/client.go:4889`).
`cmd/internal/auth/storage.go:5294`: keyring service `inngest-cli`, `auth.json` metadata, `auth-refresh.lock`, `storageKeyring="keyring"`, `storageFile="file"`; `Metadata` holds issuer/resource/client/session/account/boundary/workspace/scopes/storage (`cmd/internal/auth/storage.go:5304`); `Store.Lock` uses `flock` with 1-minute timeout (`cmd/internal/auth/storage.go:5366`); `Save` writes secret before metadata, cleans up on failure (`cmd/internal/auth/storage.go:5384`); credential files require `0600` (`cmd/internal/auth/storage.go:5571`). `OpenBrowser` validates URL then runs `open` (darwin), `rundll32` (windows), `xdg-open` (default) (`cmd/internal/auth/browser.go:4657`). `validateOAuthURL` requires HTTPS except loopback `localhost`/loopback IP over HTTP (`cmd/internal/auth/url.go:5781`).
## Dev server and start (`cmd/devserver/`, `cmd/start/`)
`dev` (`cmd/devserver/cmd.go:3717`, `Usage: "Run the Inngest Dev Server for local development."`):
| Flag | Default | Notes |
|---|---|---|
| `--sdk-url, -u` | — | App serve URLs to sync |
| `--no-discovery` / `--no-poll` | false | Disable autodiscovery/polling |
| `--config` / `--host` | — | Config file / server host |
| `--port, -p` | `api.DefaultAPIPort` | Server port |
| `--persist` | false | Persist between restarts (Advanced) |
| `--poll-interval` | `devserver.DefaultPollInterval` | Seconds between app polls |
| `--retry-interval` | 0 | Linear backoff ≥1 |
| `--queue-workers` | `devserver.DefaultQueueWorkers` | Executor workers |
| `--tick` | `devserver.DefaultTick` | Executor poll ms |
| `--connect-gateway-port` / `--connect-gateway-grpc-port` / `--connect-executor-grpc-port` | devserver defaults | Connect ports |
| `--connect-gateway-grpc-ip` / `--connect-executor-grpc-ip` | `connectgrpc.DefaultConnectGRPCIP` | Must be IPs (`ValidateConnectGRPCIPs`) |
| `--sqlite-dir`, `--postgres-uri*` | hidden | Persistence incl. pool sizes 10/100, idle 5m, lifetime 30m |
| `--debug-api-port`, `--system-trace-*` | hidden | Internal |
`action` (`cmd/devserver/devserver.go:3939`): installs SIGINT/SIGTERM exit handler, loads `config.Dev`, `InitDevConfig`, maps `port`/`host` onto `EventAPI`/`CoreAPI`, builds `devserver.StartOpts` with autodiscover/poll/tick/queue/connect/SQLite/Postgres/debug-port/cloud-sandbox bridge, resolves port conflicts, attaches OTLP user+system tracers, calls `devserver.New` (`cmd/devserver/devserver.go:4005`).
`start` (`cmd/start/cmd.go:7410`, `Usage: "Run the Inngest server with external persistence."`) reuses dev flags plus `Persistence` (`--sqlite-dir`, `--redis-uri`, `--postgres-uri*`) and `--signing-key` (even-length hex), `--event-key`, `--no-ui` (`cmd/start/cmd.go:7418`). `action` (`cmd/start/start.go:7621`) requires `signing-key` (hex-decodable via `authn.HashedSigningKey`) and ≥1 `event-key` (`cmd/start/start.go:7673`), validates `postgres-max-open-conns > 1` and `idle ≤ open` (`cmd/start/start.go:7699`), sets `ServerKindCloud`, forces `Persist: true, RequireKeys: true` (`cmd/start/start.go:7726`).
## Debug (`cmd/debug/`)
Root (`cmd/debug/cmd.go:2179`): `Name: "debug", Aliases: ["dbg"]`, flag `--addr` default `localhost:7777`; `Before` dials `grpc.NewClient(addr, insecure)` and stores `&DebugContext{Client, Conn}` under `DbgCtxKey`; `After` closes conn (`cmd/debug/cmd.go:2192`). Subcommands (`cmd/debug/cmd.go:2222`): `queue`, `pause`, `constraintapi`, `batch`, `singleton`, `debounce`. Compat re-export in `cmd/debug/client.go:2159`: `DbgCtxKey = debugpkg.CtxKey`, `DebugContext = debugpkg.Context`.
- `queue` (`cmd/debug/queue.go:3524`, alias `q`): `partition <uuid>` fetches partition+status (`cmd/debug/queue/partition.go:3466`); `item --id|--run-id` (mutually exclusive) with `--account-id/--env-id/--function-id/--queue-shard` for run lookups (`cmd/debug/queue/item.go:3354`); `backlog shadow|list|size` with `shadow <partition-id>`, `list <partition-id> --limit 100`, `size [backlog-id]` constructible from `--fn/--start/--throttle-expr/--throttle-value/--ck1-*/--ck2-*` via `resolveBacklogID`/`BuildBacklogID` and scopes `fn|env|account` (`cmd/debug/queue/backlog.go:3074`).
- `pause` (`cmd/debug/pause.go:3041`, alias `p`): `item --id/--event/--workspace-id` (`cmd/debug/pause/item.go:2892`); `describe --event/--workspace-id` (`cmd/debug/pause/index.go:2822`); `bselect/bs --event/--workspace-id/--block-id` (`cmd/debug/pause/peek.go:2977`); `btombstones/bt --event/--workspace-id/--block-id` (`cmd/debug/pause/deleted.go:2732`).
- `batch` (`cmd/debug/batch.go:2135`, alias `b`): `info|delete|run <function-uuid> [--key/-k]` mapping to `BatchInfoRequest/DeleteBatchRequest/RunBatchRequest` (`cmd/debug/batch/info.go:1994`, `cmd/debug/batch/delete.go:1928`, `cmd/debug/batch/run.go:2074`).
- `singleton` (`cmd/debug/singleton.go:3693`, alias `s`): `info|delete <function-uuid> [--key/-k]` plus required `--account-id/--env-id` validated as UUIDs via `debugflags` (`cmd/debug/singleton/info.go:3625`, `cmd/debug/singleton/delete.go:3553`); `debugflags` provides `AccountEnvFlags`, `FunctionFlag`, `RequiredUUID` (`cmd/debug/debugflags/scope.go:2669`).
- `debounce` (`cmd/debug/debounce.go:2642`, alias `db`): `info|delete|run <function-uuid> [--key/-k]` plus `delete-by-id/rmid <debounce-id...>` requiring `--function-id` (`cmd/debug/debounce/info.go:2493`, `cmd/debug/debounce/delete.go:2343`, `cmd/debug/debounce/run.go:2575`, `cmd/debug/debounce/delete_by_id.go:2416`).
- `constraintapi` (`cmd/debug/constraintapi.go:2316`, alias `c`): `check --account-id/--workspace-id/--function-id` → `CapacityCheckRequest{AccountId,EnvId,FunctionId}` → `output.TextCheckConstraints` (`cmd/debug/constraintapi/check.go:2269`).
## Conformance (`cmd/conformance/`)
`Command()` (`cmd/conformance/cmd.go:1507`): `Name: "conformance", Aliases: ["cft"]`, subcommands `run`, `list`, `doctor`, `report`. Shared flags `conformanceRunFlags()` (`cmd/conformance/common.go:1540`): `--config`, `--transport (serve|connect)`, `--suite/--case/--feature` slices, `--timeout`, `--sdk-url`, `--introspect-path`, `--dev-url`, `--api-url`, `--event-url`, `--event-key`, `--signing-key`, `--report-format (pretty|json|junit|markdown, default pretty)`, `--report-out`. `loadExecutionConfig` merges file config with CLI overrides then `Validate` (`cmd/conformance/common.go:1607`); `resolveExecutionPlan` builds runtime + `selection.Resolve(DefaultRegistry())` (`cmd/conformance/common.go:1660`). `run` executes serve transport via `serve.NewRunner(nil)`, writes artifact if `--report-out`, renders via `renderReport` (`cmd/conformance/run.go:1866`); `doctor` runs `serve.Runner.Doctor` for serve, exits 2 for connect (`cmd/conformance/doctor.go:1732`); `list` prints transports/suites/cases/features or JSON (`cmd/conformance/list.go:1780`); `report --path` loads artifact and re-renders, junit/markdown return not-implemented (`cmd/conformance/report.go:1825`, `cmd/conformance/common.go:1681`).
## Doctor (`cmd/doctor/`)
`Command()` (`cmd/doctor/cmd.go:4148`): `Name: "doctor", Aliases: ["dr"]`, currently only `healthcheck.Command()`; bare `doctor` runs `runAllChecks` printing `• <name> ... OK/FAIL` and `cli.Exit("<n> check(s) failed: ...",1)` (`cmd/doctor/cmd.go:4160`); `runSubCheck` drives `PreParse/PostParse` so env `Sources` resolve without `os.Exit` (`cmd/doctor/cmd.go:4193`). Agent contract (`cmd/doctor/AGENTS.md:4093`): each subcommand is one check, `Commands:` slice is the registry, success silent, failure prints to stderr + `cli.Exit("",1)`, reuse `INNGEST_*` env, non-interactive.
`healthcheck` (`cmd/doctor/healthcheck/cmd.go:4313`): probes `http(s)://<host>:<port><api.HealthPath>` and, unless `--skip-connect-gateway`, `...:<connect-gateway-port><connect.ReadyPath>` concurrently via `errgroup` (`cmd/doctor/healthcheck/cmd.go:4361`); flags (`cmd/doctor/healthcheck/cmd.go:4317`): `--host (127.0.0.1, INNGEST_HOST)`, `--port (DefaultAPIPort, INNGEST_PORT)`, `--connect-gateway-port (DefaultGatewayPort, INNGEST_CONNECT_GATEWAY_PORT)`, `--scheme http`, `--timeout 5s`, `--skip-connect-gateway`, `--verbose` (adds `status + 200-byte body`).
## Internal helpers (`cmd/internal/`)
- `config` (`cmd/internal/config/config.go:6516`): `Config` struct with `sdk-url/no-discovery/no-poll/host/api-host/api-port/prod/port`, advanced/connect, `signing-key/event-key`, DB, tracing keys (`cmd/internal/config/config.go:6517`); koanf priority file < `INNGEST_*` env < CLI flag via `GetValue/GetIntValue/GetStringSlice/GetBoolValue` (`cmd/internal/config/config.go:6730`); searches `inngest.json|yaml|yml` upward + `~/.config/inngest` (`cmd/internal/config/config.go:6634`); `INNGEST_SDK_URL/EVENT_KEY` split on commas into slices (`cmd/internal/config/config.go:6692`).
- `cloudsandboxes` (`cmd/internal/cloudsandboxes/cloudsandboxes.go:5844`): `Bridge` proxies only `sandboxes:`-permission API routes (both `/v2` and `/api/v2`) plus `GET /dev/cloud/status` (`cmd/internal/cloudsandboxes/cloudsandboxes.go:5955`); enforces loopback `RemoteAddr`, loopback `Host:port`, same-origin `Origin`, rejects `..`/escaped paths (`cmd/internal/cloudsandboxes/cloudsandboxes.go:5970`); requires stored login with single-env `WorkspaceID`, rewrites 403 plan-denial to paid-plan upgrade message, journals sandbox IDs per identity to disk (`cmd/internal/cloudsandboxes/cloudsandboxes.go:6019`).
## Version and tygo-collect
`version.Command()` (`cmd/version/version.go:8464`) prints `version.Print()` to stdout and `update.Notify` to stderr. `cmd/tygo-collect/main.go:7881` (`tygo-collect -o output.go [--pkg types] pkg...`) scans packages for `//tygo:generate`, collects type/const decls (skipping `_test.go`), errors on duplicates, strips const type annotations, writes gofmt-stable barrel file with `// Code generated by tygo-collect. DO NOT EDIT.` (`cmd/tygo-collect/main.go:8152`); annotation must be within 3 lines above decl with no intervening comment (`cmd/tygo-collect/main.go:8091`).
**Covers:** `cmd/main.go`, `cmd/root.go`, `cmd/alpha.go`, `cmd/apiv2cli/`, `cmd/auth/`, `cmd/conformance/`, `cmd/debug/`, `cmd/devserver/`, `cmd/doctor/`, `cmd/internal/auth/`, `cmd/internal/cloudsandboxes/`, `cmd/internal/config/`, `cmd/start/`, `cmd/tygo-collect/`, `cmd/version/`
*Truncated in chunk, not fully verified here: `cmd/apiv2cli/cmd.go` (from `buildRequest`), `cmd/apiv2cli/cmd_test.go`, `cmd/internal/cloudsandboxes/cloudsandboxes.go` (tail), `cmd/internal/cloudsandboxes/cloudsandboxes_test.go` (tail), `cmd/internal/config/config_test.go` (tail).*
