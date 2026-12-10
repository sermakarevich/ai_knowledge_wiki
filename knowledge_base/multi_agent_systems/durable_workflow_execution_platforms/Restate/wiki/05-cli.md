> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# CLI
**In one sentence:** The `cli/` component is the `restate` command-line client that manages and inspects a Restate server (deployments, services, invocations, state, SQL introspection, rules, vqueues, Kafka, cloud) over the admin API.
## Key points
- The crate is named `restate-cli` with binary `restate` (`default-run = "restate"`) and feature flags `dev-cmd`, `cloud`, `no-trace-logging` (cli/Cargo.toml:10, cli/Cargo.toml:20, cli/Cargo.toml:29).
- The root `CliApp` parser uses `infer_subcommands = true`, flattens `CommonOpts`/`GlobalOpts`, and dispatches the `Command` enum covering `dev`, `whoami`, `services`, `deployments`, `invocations`, `vqueues`, `rules`, `sql`, `state`, `config`, `cloud`, `lambda` (cli/src/app.rs:193, cli/src/app.rs:196, cli/src/app.rs:287).
- Agent/script contract is explicit in the root help: `--json` yields a single JSON document on stdout with logs on stderr, mutating commands accept `--dry-run`/`--yes`, and non-interactive mode is forced by `--json`, `--non-interactive`, non-terminal stdin, or `$CI` (cli/src/app.rs:206, cli/src/app.rs:210).
- Environment resolution has a fixed precedence: `--environment` argument, then `$RESTATE_ENVIRONMENT`, then the `environment` file, then the `local` profile; env vars `$RESTATE_ADMIN_URL`, `$RESTATE_AUTH_TOKEN`, `$RESTATE_HOST`, `$RESTATE_INGRESS_URL` override the config file (cli/src/cli_env.rs:656, cli/src/cli_env.rs:703).
- `AdminClient` negotiates the admin API version at connect time, supporting `MIN_ADMIN_API_VERSION = V2` through `MAX_ADMIN_API_VERSION = V5` and building versioned URLs (`v2`…`v5` path prefixes) via `versioned_url`/`choose_api_version` (cli/src/clients/admin_client.rs:906, cli/src/clients/admin_client.rs:1072, cli/src/clients/admin_client.rs:1100).
- SQL introspection goes through `DataFusionHttpClient` (`run_json_query`, `run_arrow_query`, `run_count_agg_query`, `check_columns_exists`) POSTing `SqlQueryRequest { query }` to the versioned `query` endpoint (cli/src/clients/datafusion_http_client.rs:2837, cli/src/clients/datafusion_http_client.rs:2881, cli/src/clients/datafusion_http_client.rs:2955).
- Failures are classified by `ErrorKind` (`NotFound`, `BadInput`, `Auth`, `Network`, `Server`, `ConfirmationRequired`, `Aborted`, `Generic`) each mapping to a process exit code, rendered by `report_error` with per-command next steps (cli/src/error.rs:14642, cli/src/error_report.rs:15000).
- The chunk truncates 14 sections, so their full contents are not covered here: `cli_env.rs` tests, `admin_client.rs` tests, `admin_interface.rs` tail, `datafusion_helpers/v2.rs` tail, `cloud/postlogin.html`, `deployments/register.rs` tail, `commands/examples.rs` tail, `invocations/journal.rs` tail, `services/config/view.rs` tail, `services/status/detailed_status.rs`, `sql_tables.rs`, `error.rs` tail, `ui/fmt.rs`, `ui/invocations.rs` (07-cli.md:866, 07-cli.md:1213, 07-cli.md:1578, 07-cli.md:2775, 07-cli.md:5094, 07-cli.md:6185, 07-cli.md:6926, 07-cli.md:7587, 07-cli.md:11212, 07-cli.md:12101, 07-cli.md:12469, 07-cli.md:14964, 07-cli.md:15907, 07-cli.md:16224).
---
## Packaging and bootstrap
Crate manifest (cli/Cargo.toml:9):
```
[package]
name = "restate-cli"
default-run = "restate"
build = "build.rs"
```
Features (cli/Cargo.toml:28):
```
[features]
default = ["cloud", "no-trace-logging"]
dev-cmd = ["restate-lite", "mock-service-endpoint"]
cloud = []
```
| Item | Value |
|---|---|
| Binary | `restate`, path `src/main.rs` (cli/Cargo.toml:114) |
| Dist formula | `restate`, features `["dev-cmd"]` (cli/Cargo.toml:24) |
| Build script | `vergen-gitcl` emitting build/cargo/git instructions (cli/build.rs:138) |

`main.rs` installs the `aws_lc_rs` rustls default provider, parses via `restate_cli::command()` keeping the failed command for error refinement, runs through `Cling`, prints the Kafka-integration notice after `KafkaClusters`/`Subscriptions`, and maps results through `report_error` (cli/src/main.rs:15149). `lib.rs` re-exports `CliApp, Command, command`, `kafka_integration_notice`, `report_error`, and holds the Ctrl-C `EXIT_HANDLER` (cli/src/lib.rs:15086).
## Root command (`app.rs`)
```rust
#[derive(Run, Parser, Clone)]
#[command(author, version = crate::build_info::version(), infer_subcommands = true)]
pub struct CliApp {
    pub common_opts: CommonOpts,
    pub global_opts: GlobalOpts,
    pub cmd: Command,
}
```
(cli/src/app.rs:196). `GlobalOpts` carries only `environment: Option<Profile>` as `-e/--environment`, global (cli/src/app.rs:278, cli/src/app.rs:282). Subcommand help is trimmed to `["json", "yes", "environment"]` via `command()`/`trim_global_help` (cli/src/app.rs:241, cli/src/app.rs:253). The `Command` enum variants are `Dev`, `WhoAmI`, `Services`, `Deployments`, `KafkaClusters`, `Subscriptions`, `Invocations`, `VQueues` (`vqueues`), `Rules`, `Sql`, `Search`, `OpenApi` (`openapi`), `Examples` (`example`), `State` (`state`, alias `kv`), `Completions`, `Config` (alias `conf`), `Cloud`, `Lambda` (cli/src/app.rs:287). `init` sets the global `CliContext` and loads `CliEnv`, logging the `EnvironmentSource` (`Argument`/`Environment`/`File`/`None`) (cli/src/app.rs:388).
## Environment and config (`cli_env.rs`)
Key constants (cli/src/cli_env.rs:541):
| Constant | Value |
|---|---|
| `CONFIG_FILENAME` | `config.toml` |
| `ENVIRONMENT_FILENAME` / `ENVIRONMENT_ENV` | `environment` / `RESTATE_ENVIRONMENT` |
| `CLI_CONFIG_HOME_ENV` / `CLI_CONFIG_FILE_ENV` | `RESTATE_CLI_CONFIG_HOME` / `RESTATE_CLI_CONFIG` |
| `RESTATE_AUTH_TOKEN_ENV` / `ADMIN_URL_ENV` / `INGRESS_URL_ENV` | `RESTATE_AUTH_TOKEN` / `RESTATE_ADMIN_URL` / `RESTATE_INGRESS_URL` |
| `EDITOR_ENV` | `RESTATE_EDITOR` (fallback `VISUAL`, `EDITOR`, default `vi`) |
| `RESTATE_HOST_ENV` / scheme default | `RESTATE_HOST`, `http` → ports `8080`/`9070` |

`CliConfig` holds `environment_type`, `ingress_base_url`, `admin_base_url`, `bearer_token`, plus `cloud: CloudConfig` under `cloud` (cli/src/cli_env.rs:561); `CliConfig::local()` defaults both URLs to loopback (cli/src/cli_env.rs:576). `CliEnv` holds `config_home`, `config_file`, `environment_file`, `editor`, `environment`, `environment_source`, `config` (cli/src/cli_env.rs:600). `merge_with_env` maps `$RESTATE_HOST` to `{scheme}://{host}:8080/` and `:9070/` URLs and merges ingress/admin/token overrides (cli/src/cli_env.rs:703). `open_default_editor` refuses in non-interactive mode and suggests the `patch` alternative (cli/src/cli_env.rs:747). `bearer_token()` returns the env token for `Default` environments but requires `restate cloud login` credentials for `Cloud` ones (cli/src/cli_env.rs:806). Default config home is `~/.config/restate` (non-Windows) (cli/src/cli_env.rs:844).
## Clients
`clients/mod.rs` re-exports `AdminClient`, `MIN/MAX_ADMIN_API_VERSION`, `AdminClientInterface`, `batch_execute`, `DataFusionHttpClient`, `ApiError/ClientError/error_docs_url` (cli/src/clients/mod.rs:3090).
### Admin client
`AdminClient { inner, base_url, bearer_token, request_timeout, admin_api_version, restate_server_version, advertised_ingress_address, experimental_features }` (cli/src/clients/admin_client.rs:990). `new(env)` sets a `CARGO_PKG_NAME/version OS-ARCH` user agent, supports Unix-domain-socket addresses, probes `/version` then falls back to `/health` with a "make sure it is running" error (cli/src/clients/admin_client.rs:1002). `versioned_url` prefixes `v2`…`v5` (V1/unversioned unprefixed) (cli/src/clients/admin_client.rs:1072). `choose_api_version` picks the max mutually supported version or bails to update the CLI (cli/src/clients/admin_client.rs:1100). `prepare` attaches timeout and bearer auth; `run`/`run_with_body` send and wrap responses in lazy `Envelope<T>` (cli/src/clients/admin_client.rs:1134, cli/src/clients/admin_client.rs:1160). `Envelope` decodes `ApiError` on non-2xx via `into_success_response`/`into_body`/`into_success_status` (cli/src/clients/admin_client.rs:929).
### Admin interface
`AdminClientInterface` declares `health`, service CRUD (`get_services`, `get_service`, `patch_service`), deployment CRUD (`get_deployments`, `get_deployment`, `remove_deployment(id, force)`, `discover_deployment`), invocation lifecycle (`cancel/resume/kill/purge/restart/pause`), vqueue `pause/resume_vqueue`, `patch_state`, `version`, Kafka-cluster and subscription CRUD, and `upsert/delete_rules` (cli/src/clients/admin_interface.rs:1251). Implementations map to versioned paths, e.g. `PATCH invocations/{id}/cancel|kill|purge|pause`, `PATCH invocations/{id}/resume?deployment=…`, `POST vqueues/{id}/pause|resume`, `POST services/{service}/state` (cli/src/clients/admin_interface.rs:1468).
### DataFusion / SQL client
`DataFusionHttpClient { inner: AdminClient }` (cli/src/clients/datafusion_http_client.rs:2813), constructed from `AdminClient::new` (cli/src/clients/datafusion_http_client.rs:2824). `run_json_query` requires `Content-Type: application/json` else `ClientError::JSONSupport` (cli/src/clients/datafusion_http_client.rs:2837); `run_arrow_query` decodes Arrow IPC `SqlResponse { schema, batches }` (cli/src/clients/datafusion_http_client.rs:2881, cli/src/clients/datafusion_http_client.rs:2959); `run_count_agg_query` reads the first `Int64` cell (cli/src/clients/datafusion_http_client.rs:2918). Helpers define `InvocationState` (`Unknown/Scheduled/Pending/Ready/Running/Suspended/BackingOff/Completed/Paused`), the `Invocation` projection, `JournalFetch` (`Preview/All/One/Range`), `LockedKey`/`LockedKeysMap` from `sys_locks`/`sys_vqueue*`, and status-filter SQL refined through VQueue tables (cli/src/clients/datafusion_helpers/mod.rs:2101, cli/src/clients/datafusion_helpers/mod.rs:2278, cli/src/clients/datafusion_helpers/locks.rs:1924, cli/src/clients/datafusion_helpers/v2.rs:2732).
### Cloud client
`CloudClient { inner, base_url, access_token, request_timeout }` with JSON content-type and bearer auth (cli/src/clients/cloud/client.rs:1659, cli/src/clients/cloud/client.rs:1696). `CloudClientInterface` offers `list_accounts`, `list_environments(account_id)`, `describe_environment(account_id, environment_id)` against `/cloud/…` paths (cli/src/clients/cloud/interface.rs:1779).
### Client errors
`ClientError` variants: `Api`, `Serialization`, `Network`, `JSONSupport(Url, String)`, `Arrow`, `UrlParse` (cli/src/clients/errors.rs:2996). `ApiErrorBody { restate_code, message }` parses raw text fallback and strips repeated `[CODE]` prefixes; `error_docs_url(code)` links `https://docs.restate.dev/references/errors#…` (cli/src/clients/errors.rs:3025, cli/src/clients/errors.rs:3071).
## Commands
`commands/mod.rs` declares modules `cloud, completions, config, deployments, dev, examples, invocations, kafkaclusters, openapi, rules, search, services, sql, state, subscriptions, vqueues, whoami` (cli/src/commands/mod.rs:9319).
| Command group | Subcommands / notes |
|---|---|
| `deployments` | `describe`, `list`, `register` (alias `discover`, `add`), `remove`; register discovers services at the endpoint, `--breaking`/`--force`/`--dry-run` control overwrites (cli/src/commands/deployments/mod.rs:5843, cli/src/commands/deployments/register.rs:5878) |
| `services` | `describe`, `list`, `config edit/patch/view`, `status` (agg/detailed) (cli/src/commands/services/mod.rs:11582) |
| `invocations` | `list/describe/journal/cancel/kill/purge/restart-as-new/resume/pause`; target query `Service`, `Service/handler`, `Object/key`, `Object/key/handler` or `inv_…` id, batch limit 500 (cli/src/commands/invocations/mod.rs:7970, cli/src/commands/invocations/mod.rs:8007) |
| `state` (`kv`) | `get/edit/patch/clear`; keyed-service check rejects plain services, allows missing services for leftover state (cli/src/commands/state/mod.rs:12901, cli/src/commands/state/util.rs:13122) |
| `sql` | positional `query`, `--jsonl`, watch mode, `describe <table>` subcommand; tables generated by `cargo xtask generate-cli-sql-tables` into `sql_tables.rs` (`SqlColumnDoc/SqlTableDoc/SQL_TABLES`) (cli/src/commands/sql.rs:12158, cli/src/commands/sql.rs:12385) |
| `vqueues` (`vqueue_columns` incl. `is_active, queue_is_paused, scope, limit_key, num_inbox/running/suspended/paused/finished`) | `list/describe` plus hidden `pause/resume` (cli/src/commands/vqueues/mod.rs:14103) |
| `rules` (`rule`) | `list/set/enable/disable/delete`; pattern parsed via `RulePattern::from_str`, concurrency shown as `unlimited`/`null` (cli/src/commands/rules/mod.rs:9702) |
| `kafka-clusters` / `subscriptions` | `create/delete/describe/edit/list`, `patch`, `utils`; trigger the Kafka-integration notice on stderr (cli/src/commands/kafkaclusters/mod.rs:9043, cli/src/commands/subscriptions/mod.rs:13781, cli/src/commands/mod.rs:9319) |
| `config` (`conf`) | `list-environments/use-environment/view/edit` (cli/src/commands/config/mod.rs:5294) |
| `cloud` (`c`) | `login`, `environments …`; `CloudConfig` defaults to `https://api.us.restate.cloud`, JWT expiry checked from `exp` claim (cli/src/commands/cloud/mod.rs:4667) |
| `dev`/`up` (feature `dev-cmd`) | flags `--use-random-ports/-r`, `--use-unix-sockets/-u`, `--retain`; spins up `restate_lite::Restate` in a temp data dir, warns dev-only (cli/src/commands/dev.rs:6399, cli/src/commands/dev.rs:6429) |
| `search` | BM25 over commands+SQL tables, `LIMIT 10`, `FUZZY_THRESHOLD 0.9`, boosts `[8.0, 5.0, 2.0, 0.5]` (cli/src/commands/search.rs:10100) |
| `openapi` | prints admin spec JSON from versioned `openapi` path (cli/src/commands/openapi.rs:9365) |
| `whoami` | reports connection URLs (token presence only), environment name/source, config paths, build info, supported admin API range; exit 5 network / 8 server (cli/src/commands/whoami.rs:14309) |
| `completions` / `examples` | shell completions (cli/src/commands/completions/mod.rs:5097); project templates (cli/src/commands/examples.rs:6566, truncated) |
## Errors and help
`ErrorKind::exit_code` maps `NotFound/BadInput/Auth/Network/Server/ConfirmationRequired/Aborted/Generic` to `exit::NOT_FOUND/USAGE/AUTH/NETWORK/SERVER/CONFIRMATION_REQUIRED/ABORTED/GENERIC_ERROR`; HTTP mapping is 404→NotFound, 401/403→Auth, 400/422→BadInput, 5xx→Server, with per-command `list` next-steps (cli/src/error.rs:14607). `report_error` passes through clap exit codes, treats `DryRunComplete` as success, and renders `RestateCliError` with next steps (cli/src/error_report.rs:15039). Help text is built by `heading!`/`after_help!` macros (`Examples:` + `Learn more:`) (cli/src/help.rs:15039).
## UI and util
`ui/mod.rs` exposes `datetime, deployments, fmt, invocations, service_handlers` plus `with_progress` spinner (cli/src/ui/mod.rs:16227). `service_handlers` renders `HANDLER/INPUT/OUTPUT` tables (cli/src/ui/service_handlers.rs:16261). `ui/datetime.rs`, `ui/deployments.rs`, `ui/fmt.rs`, `ui/invocations.rs` cover time display, deployment rendering, and the human/JSON output formatter (truncated for `fmt`/`invocations`) (cli/src/ui/datetime.rs:15207, cli/src/ui/deployments.rs:15258). `util/properties.rs` holds property helpers (cli/src/util/properties.rs:16427).

**Covers:** `cli/Cargo.toml`, `cli/build.rs`, `cli/src/main.rs`, `cli/src/lib.rs`, `cli/src/app.rs`, `cli/src/build_info.rs`, `cli/src/cli_env.rs`, `cli/src/clients/` (`admin_client.rs`, `admin_interface.rs`, `cloud/`, `datafusion_helpers/`, `datafusion_http_client.rs`, `errors.rs`, `mod.rs`), `cli/src/commands/` (`cloud/`, `completions/`, `config/`, `deployments/`, `dev.rs`, `examples.rs`, `invocations/`, `kafkaclusters/`, `openapi.rs`, `rules/`, `search.rs`, `services/`, `sql.rs`, `sql_tables.rs`, `state/`, `subscriptions/`, `vqueues/`, `whoami.rs`, `mod.rs`), `cli/src/error.rs`, `cli/src/error_report.rs`, `cli/src/help.rs`, `cli/src/ui/`, `cli/src/util/`
