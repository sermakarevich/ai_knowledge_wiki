[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Server
**In one sentence:** The `server/` crate is the `restate-server` binary bootstrap that parses CLI/config, initializes tracing, TaskCenter, RocksDB, telemetry and signals, then creates and starts a `restate-node::Node`.
## Key points
- The crate is named `restate-server` with `publish = false` and binary entry `server/src/main.rs` plus build script `server/build.rs` (`server/Cargo.toml:1-12`).
- Default Cargo features are `no-trace-logging` and `kafka-oidc`, with opt-in `console`, `options_schema`, `memory-loglet`, and `metadata-api` (`server/Cargo.toml:25-42`).
- `build.rs` emits Cargo build metadata and git metadata (branch, commit date/timestamp, SHA) via `vergen-gitcl` (`server/build.rs:1-20`).
- `build_info.rs` exposes `RESTATE_SERVER_VERSION`, build date/time, commit SHA/date/branch, target triple, `build_info()` and `is_debug()`, plus async `check_if_latest_version()` against GitHub releases (`server/src/build_info.rs:1-40`).
- `RestateArguments` CLI defines `--config-file`/`RESTATE_CONFIG`, `--dump-config`, `--production`, `--no-logo`, flattened `CommonOptionCliOverride`, and `--metadata-migration-mode` (`server/src/main.rs:60-93`).
- `main()` starts `ClockUpkeep`, installs the `aws_lc_rs` rustls provider, loads config via `ConfigLoaderBuilder` (env + path + CLI override + migration mode), installs Prometheus, raises fd limits, creates data dir, builds `TaskCenter`, binds `AddressBook` ports early, spawns latest-release check, sets panic hook, inits `RocksDbManager`, starts config watcher and `Telemetry`, then creates `Node` and spawns `node.start()` with a SIGINT/SIGTERM + config-update + SIGHUP/SIGUSR1/SIGUSR2 select loop (`server/src/main.rs:97-305`).
- `signal.rs` handles `SIGINT`/`SIGTERM` shutdown, `SIGUSR1` config dump to stderr, `SIGHUP` RocksDB flush+compaction, and `SIGUSR2` Tokio task dump via `TaskCenter::dump_tasks` (`server/src/signal.rs:1-107`).
- `telemetry.rs` sends a daily GET to `https://restate.gateway.scarf.sh/restate-server/` with `target`, `version`, `debug`, `uptime`, `session` unless `common.disable_telemetry`, using `HttpClient` from worker invoker options (`server/src/telemetry.rs:1-40`).
---
## Package manifest and features
`server/Cargo.toml` (101 lines):
```toml
[package]
name = "restate-server"
version.workspace = true
description = "Restate Server"
build = "build.rs"
[package.metadata.dist]
dist = true
```

| Feature | Enables (`server/Cargo.toml:25-42`) |
|---|---|
| `default = ["no-trace-logging", "kafka-oidc"]` | release log-level cap + Kafka OIDC |
| `console` | `tokio/full`, `tokio/tracing`, `restate-tracing-instrumentation/console-subscriber`, `restate-types/console` |
| `options_schema` | `restate-node/options_schema`, `restate-tracing-instrumentation/options_schema`, `restate-types/schemars` |
| `memory-loglet` | `restate-node/memory-loglet` |
| `no-trace-logging` | `tracing/max_level_trace`, `tracing/release_max_level_debug` |
| `metadata-api` | `restate-admin/metadata-api` |
| `kafka-oidc` | `restate-node/kafka-oidc` |

Key runtime dependencies (`server/Cargo.toml:44-74`): `restate-admin` (with `all-metadata-providers`), `restate-bifrost`, `restate-clock`, `restate-core`, `restate-errors`, `restate-metadata-server`, `restate-node` (with `all-metadata-providers`), `restate-rocksdb`, `restate-service-client`, `restate-tracing-instrumentation` (with `rt-tokio`, `prometheus`), `restate-types` (with `clap`), plus `clap`, `codederror`, `enumset`, `futures-util`, `http`, `http-body-util`, `octocrab`, `regex`, `rlimit`, `rustls` (`aws-lc-rs`), `tokio`, `tokio-util`, `tracing`, `tracing-panic`, `ulid`, `url`; non-MSVC uses `tikv-jemallocator` (`server/Cargo.toml:101-102`).

## Build script
`server/build.rs` (35 lines):
```rust
let cargo = Cargo::builder()
    .features(true)
    .opt_level(true)
    .target_triple(true)
    .debug(true)
    .build();
let git = Gitcl::builder()
    .branch(true)
    .commit_date(true)
    .commit_timestamp(true)
    .sha(true)
    .build();
Emitter::default()
    .add_instructions(&Build::all_build())?
    .add_instructions(&cargo)?
    .add_instructions(&git)?
    .emit()?;
```
(`server/build.rs:15-33`)

## Build info library
`server/src/lib.rs` (12 lines) exposes only `pub mod build_info;` (`server/src/lib.rs:12`).

`server/src/build_info.rs` (85 lines):
```rust
pub const RESTATE_SERVER_VERSION: &str = env!("CARGO_PKG_VERSION");
pub const RESTATE_SERVER_VERSION_MAJOR: &str = env!("CARGO_PKG_VERSION_MAJOR");
pub const RESTATE_SERVER_VERSION_MINOR: &str = env!("CARGO_PKG_VERSION_MINOR");
pub const RESTATE_SERVER_VERSION_PATCH: &str = env!("CARGO_PKG_VERSION_PATCH");
pub const RESTATE_SERVER_VERSION_PRE: &str = env!("CARGO_PKG_VERSION_PRE");
pub const RESTATE_SERVER_BUILD_DATE: &str = env!("VERGEN_BUILD_DATE");
pub const RESTATE_SERVER_BUILD_TIME: &str = env!("VERGEN_BUILD_TIMESTAMP");
pub const RESTATE_SERVER_COMMIT_SHA: &str = env!("VERGEN_GIT_SHA");
pub const RESTATE_SERVER_COMMIT_DATE: &str = env!("VERGEN_GIT_COMMIT_DATE");
pub const RESTATE_SERVER_BRANCH: &str = env!("VERGEN_GIT_BRANCH");
pub const RESTATE_SERVER_TARGET_TRIPLE: &str = env!("VERGEN_CARGO_TARGET_TRIPLE");
pub fn build_info() -> String {
    format!(
        "{RESTATE_SERVER_VERSION}{} ({RESTATE_SERVER_COMMIT_SHA} {RESTATE_SERVER_TARGET_TRIPLE} {RESTATE_SERVER_BUILD_DATE})",
        if is_debug() { " (debug)" } else { "" }
    )
}
```
(`server/src/build_info.rs:8-37`). `is_debug()` returns `VERGEN_CARGO_DEBUG == "true" && option_env!("DEBUG_STRIPPED") != Some("true")` (`server/src/build_info.rs:42-45`). `check_if_latest_version()` queries `octocrab::repos("restatedev", "restate").releases().get_latest()`, strips leading `v`, compares via `SemanticRestateVersion::cmp_precedence`, and logs `📣⬆️New Version Notice` with published date and URL (`server/src/build_info.rs:48-85`).

## Binary bootstrap (`main.rs`)
Allocator and jemalloc config (`server/src/main.rs:45-57`):
```rust
#[cfg(not(target_env = "msvc"))]
#[global_allocator]
static GLOBAL: Jemalloc = Jemalloc;
#[cfg(target_os = "linux")]
#[unsafe(export_name = "malloc_conf")]
pub static MALLOC_CONF: &[u8] = b"prof:true,prof_active:false,lg_prof_sample:19\0";
```

| CLI flag / field | Definition (`server/src/main.rs:60-93`) |
|---|---|
| `--config-file FILE` (`RESTATE_CONFIG`, `-c`) | `config_file: Option<PathBuf>`, canonicalized before base-dir change |
| `--dump-config` | prints `config.dump()` (TOML) and exits 0 |
| `--production` | seeds `ConfigLoaderBuilder::custom_default((*PRODUCTION_PROFILE_DEFAULTS).clone())` |
| `--no-logo` | suppresses `render_restate_logo` on TTY stdout |
| flattened `CommonOptionCliOverride` | `opts_overrides` passed to `cli_override()` |
| `--metadata-migration-mode` | limits node roles; required for `restatectl metadata migrate`; warns invocation processing is disabled |

Startup sequence (`server/src/main.rs:97-305`):
```rust
let Ok(_clock) = ClockUpkeep::start() else { /* exit 1 */ };
aws_lc_rs::default_provider().install_default().expect("...");
let cli_args = RestateArguments::parse();
let config_loader = ConfigLoaderBuilder::default()
    .load_env(true).path(config_path)
    .cli_override(cli_args.opts_overrides.clone())
    .metadata_migration_mode(cli_args.metadata_migration_mode)
    .build().unwrap();
let mut prometheus = Prometheus::install(&config.common);
restate_types::config::set_current_config(config);
rlimit::increase_nofile_limit(u64::MAX);
let tc = TaskCenterBuilder::default().options(Configuration::pinned().common.clone()).build()?;
tc.block_on(async move {
    let tracing_guard = init_tracing_and_logging(&Configuration::pinned().common)?;
    let mut address_book = AddressBook::new(data_dir);
    // logo, migration-mode warns, address_book.bind_from_config(), print_address_book()
    TaskCenter::spawn_unmanaged(TaskKind::Background, "check-latest-release", build_info::check_if_latest_version());
    prometheus.start_upkeep_task();
    // panic hook -> eprintln + tracing_panic::panic_hook + prev_hook
    let rocksdb_manager = RocksDbManager::init();
    TaskCenter::set_on_shutdown(Box::pin(async { rocksdb_manager.shutdown().await; }));
    config_loader.start();
    let telemetry = telemetry::Telemetry::create(&Configuration::pinned()); telemetry.start();
    let node = Node::create(Configuration::live(), prometheus, address_book).await;
    let _ = TaskCenter::spawn(TaskKind::SystemBoot, "init", node.unwrap().start());
    // select: signal::shutdown() -> TaskCenter::shutdown_node(); config watcher -> memory_controller().notify_config_update() + tracing_guard.on_config_update(); sighup_compact(); sigusr1_dump_config(); sigusr2_tokio_dump()
})
```
Early port binding fails fast with `handle_error(err)` before serious work (`server/src/main.rs:206-212`).

Truncated in chunk: `server/src/main.rs` tail after the `tokio::select!` loop (2612 chars cut), so shutdown/exit-code details beyond the select arms were not visible.

## Signals
`server/src/signal.rs` (107 lines):
```rust
pub(super) async fn shutdown() -> &'static str {
    let signal = tokio::select! {
        () = await_signal(SignalKind::interrupt()) => "SIGINT",
        () = await_signal(SignalKind::terminate()) => "SIGTERM"
    };
    info!(%signal, "Received signal, starting shutdown.");
    signal
}
```
(`server/src/signal.rs:20-28`). `sigusr1_dump_config()` loops on `SignalKind::user_defined1()`, warns, and writes `Configuration::pinned().dump()` to stderr (`server/src/signal.rs:30-47`). `sighup_compact()` loops on `SignalKind::hangup()`, flushes each DB from `RocksDbManager::get().get_all_dbs()` then `compact_all(ManualCompactionOptions::default())`, reporting to stderr (`server/src/signal.rs:49-83`). `sigusr2_tokio_dump()` loops on `SignalKind::user_defined2()` and spawns `tc.dump_tasks(stderr)` as `TaskKind::Disposable` (`server/src/signal.rs:85-100`).

## Telemetry
`server/src/telemetry.rs` (121 lines):
```rust
static TELEMETRY_URI: &str = "https://restate.gateway.scarf.sh/restate-server/";
const TELEMETRY_PERIOD: Duration = Duration::from_secs(3600 * 24);
pub enum Telemetry { Enabled(Box<TelemetryEnabled>), Disabled }
pub struct TelemetryEnabled { client: HttpClient, session_id: String, start_time: Instant }
```
(`server/src/telemetry.rs:12-25`). `Telemetry::create(config)` returns `Disabled` if `config.common.disable_telemetry`, else builds `HttpClient::from_options(&config.worker.invoker.service_client.http)` with a fresh `ulid::Ulid` session id (`server/src/telemetry.rs:28-42`). `start()` spawns child `TaskKind::SystemService/"telemetry-service"` running until `cancellation_watcher()` (`server/src/telemetry.rs:44-64`). `run()` ticks every 24h (first tick immediate) and `send_telemetry()` GETs `{TELEMETRY_URI}?target={...}&version={...}&debug={...}&uptime={hours}&session={ulid}` with `User-Agent: restate-server`, logging only at `debug` on success/failure (`server/src/telemetry.rs:66-110`).

## Integration tests
- `server/tests/cluster.rs` (346 lines, tail truncated): `replicated_loglet` provisions 3 full-role nodes with `ReplicationProperty(2)` and waits for `Partition [0-9]+ started` (`server/tests/cluster.rs:1-99`); `cluster_chaos_test` runs 3 nodes, registers a mock-service endpoint via admin `/deployments`, then loops 60s sending `POST http://localhost/Counter/1/add` with `idempotency-key` while randomly restarting nodes with `TerminationSignal::random()` and asserting `successes == counter_value` (`server/tests/cluster.rs:101-230`).
- `server/tests/common/mod.rs` (12 lines): `pub mod replicated_loglet;` (`server/tests/common/mod.rs:12`).
- `server/tests/common/replicated_loglet.rs` (202 lines): `replicated_loglet_client()` joins a role-less `Node` as Bifrost client binding `AddressBook` from cluster metadata-client config (`server/tests/common/replicated_loglet.rs:47-98`); `run_in_test_env()` disables cluster controller and auto-improvement, starts N `MetadataServer|LogServer` nodes, writes a `LogsBuilder` chain with `ProviderKind::Replicated` at version 1336 via `retry_on_retryable_error`, then runs the test future and shuts down (`server/tests/common/replicated_loglet.rs:107-201`).
- `server/tests/fabric_tls.rs` (284 lines, tail partially visible): generates rcgen CA + per-node certs with SANs `node_name, localhost, 127.0.0.1, ::1`, writes `ca.pem/node.pem/node-key.pem`, sets `FabricTlsOptions { mode, cert_file, key_file, ca_files, require_client_auth: true, refresh_interval: 3600s }` (`server/tests/fabric_tls.rs:1-90`); asserts all nodes advertise `https://` fabric addresses, checks `grpc_node_identity` via `get_ident`, and verifies `TlsMode::Require` rejects plaintext while `Prefer` accepts it (`server/tests/fabric_tls.rs:107-180`).
- `server/tests/raft_metadata_cluster.rs` (526 lines, truncated): `raft_metadata_cluster_smoke_test` exercises put/get/get_version/conditional-put/delete with `Precondition::{DoesNotExist, MatchesVersion}` over `GrpcMetadataServerClient` (`server/tests/raft_metadata_cluster.rs:41-151`); `raft_metadata_cluster_chaos_test` interleaves writes and `Reconcile` reads while restarting metadata-server nodes (`server/tests/raft_metadata_cluster.rs:154-335`).
- `server/tests/replicated_loglet.rs` (364 lines, truncated): append/seal/readstream/trim gapless-loglet suites via `run_in_test_env` (e.g. `enqueue_batch` offsets `LogletOffset(3)/(6)`, `TailState::Open(7)` → `seal()` → `AppendError::Sealed`) plus concurrent append-and-seal with 400 appenders (`server/tests/replicated_loglet.rs:1-120`).
- `server/tests/trim_gap_handling.rs` (384 lines, truncated): `fast_forward_over_trim_gap` provisions 1 node, invokes `Counter/0/get`, snapshots partition 0 with `trim_log: true`, expands a worker without snapshot repo to hit `Partition processor stopped due to a log gap`, then restarts it with a snapshot repo and asserts `Importing partition store snapshot` and LSN convergence (`server/tests/trim_gap_handling.rs:1-120`).

Truncated files (chunk-stated, contents not guessed): `server/src/main.rs` (2612 chars cut), `server/tests/cluster.rs` (610 chars cut), `server/tests/raft_metadata_cluster.rs` (7232 chars cut), `server/tests/replicated_loglet.rs` (2611 chars cut), `server/tests/trim_gap_handling.rs` (277 chars cut).

**Covers:** `server/Cargo.toml`, `server/build.rs`, `server/src/lib.rs`, `server/src/build_info.rs`, `server/src/main.rs`, `server/src/signal.rs`, `server/src/telemetry.rs`, `server/tests/cluster.rs`, `server/tests/common/mod.rs`, `server/tests/common/replicated_loglet.rs`, `server/tests/fabric_tls.rs`, `server/tests/raft_metadata_cluster.rs`, `server/tests/replicated_loglet.rs`, `server/tests/trim_gap_handling.rs`
