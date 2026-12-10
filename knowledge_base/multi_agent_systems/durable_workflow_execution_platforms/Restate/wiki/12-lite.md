[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Lite
**In one sentence:** `lite/` packages a single-node embedded Restate runtime (`restate-lite`) with fixed single-partition local defaults that can be created, inspected, and stopped from in-process Rust code.
## Key points
- The crate is named `restate-lite` with `description = "Restate Lite"` and `publish = false`, so it is an unpublished internal distribution crate (lite/Cargo.toml:2, lite/Cargo.toml:11, lite/Cargo.toml:18).
- Its default feature `no-trace-logging` caps tracing via `tracing/max_level_trace` and `tracing/release_max_level_debug` (lite/Cargo.toml:25-27).
- `Options` configures embedding with exactly four fields — `use_random_ports: bool`, `enable_tcp: bool`, `memory_budget: NonZero<usize>`, `data_dir: Option<PathBuf>` — defaulting to 512 MiB, no random ports, no TCP, and no data dir (lite/src/lib.rs:311-327).
- `Restate::create(opts: Options)` hard-codes a single-node setup: node name `"embedded"`, `PlainNodeId::new(1)`, roles `Worker | HttpIngress | MetadataServer | Admin`, one partition, replication factor 1, and Bifrost provider `Local` with auto-improvement disabled (lite/src/lib.rs:398, lite/src/lib.rs:415-438).
- `Restate` exposes bound versus advertised addresses through `get_bound_addresses()` over `HttpIngressPort`, `AdminPort`, `FabricPort`, `ControlPort` and `get_advertised_addresses()` gated by `Role::HttpIngress`/`Role::Admin` plus fabric (lite/src/lib.rs:338-396).
- `discover_deployment(url: &str)` registers a service by finding the Unix `AdminPort` bound address and `POST`ing `{"uri": url}` to `http://local/deployments` over a Unix socket with `reqwest` (lite/src/lib.rs:524-548).
- Only one `Restate` instance may run at a time, enforced by the `RESTATE_RUNNING: Mutex<bool>` guard that returns `Err("Restate already running")` and is cleared on RocksDB shutdown (lite/src/lib.rs:294, lite/src/lib.rs:464-467, lite/src/lib.rs:596-602).
- `build_info.rs` exposes version, build, and git constants plus `build_info()` and `is_debug()` helpers, fed by `build.rs` emitting `vergen-gitcl` `Build`, `Cargo`, and `Gitcl` instructions (lite/src/build_info.rs:210-239, lite/build.rs:83-101).
---
## Package manifest and features
Verbatim excerpt (lite/Cargo.toml:9-28):
```toml
[package]
name = "restate-lite"
version.workspace = true
authors.workspace = true
edition.workspace = true
repository.workspace = true
homepage.workspace = true
rust-version.workspace = true
license.workspace = true
publish = false
description = "Restate Lite"
build = "build.rs"
```
Features table (lite/Cargo.toml:25-27):

| Feature | Enables |
|---|---|
| `default` | `no-trace-logging` |
| `no-trace-logging` | `tracing/max_level_trace`, `tracing/release_max_level_debug` |

Key dependencies declared in the manifest (lite/Cargo.toml:30-50): `restate-admin`, `restate-bifrost`, `restate-clock`, `restate-core`, `restate-errors`, `restate-metadata-server`, `restate-node`, `restate-rocksdb`, `restate-service-client`, `restate-types`, plus `anyhow`, `http`, `reqwest`, `rlimit`, `serde_json`, `tokio`, `tracing`. Dev-dependencies are `tracing-subscriber`, `tempfile`, and (non-msvc) `tikv-jemallocator` (lite/Cargo.toml:52-57); build-dependency is `vergen-gitcl` (lite/Cargo.toml:59-60).

## Build script (`build.rs`)
Verbatim excerpt (lite/build.rs:83-101):
```rust
fn main() -> Result<(), Box<dyn Error>> {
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
    Ok(())
}
```
The script emits build, cargo, and git metadata consumed as `VERGEN_*`/`CARGO_*` environment values by `build_info.rs` (lite/build.rs:96-100, lite/src/build_info.rs:218-224).

## Example binary (`examples/restate-lite.rs`)
The example starts a multi-thread Tokio runtime, initializes `tracing_subscriber::fmt`, creates a temporary data dir, and boots with defaults plus that dir (lite/examples/restate-lite.rs:135-143):
```rust
#[tokio::main(flavor = "multi_thread")]
async fn main() -> anyhow::Result<()> {
    tracing_subscriber::fmt::init();

    let temp_dir = tempfile::tempdir()?;
    let options = Options {
        data_dir: Some(temp_dir.path().to_path_buf()),
        ..Default::default()
    };
```
It then prints bound and advertised addresses via `Restate::create(options)`, `get_bound_addresses()`, and `get_advertised_addresses()` (lite/examples/restate-lite.rs:150-155), and shuts down on `SIGINT`/`SIGTERM` through `restate.stop().await` (lite/examples/restate-lite.rs:176-184). Non-msvc builds set `tikv_jemallocator::Jemalloc` as the global allocator (lite/examples/restate-lite.rs:128-133). Terminal-only address printing is done by `print_addresses(addresses: &[AddressMeta])`, which writes `[name]: address` lines and returns early when stdout is not a terminal (lite/examples/restate-lite.rs:163-174).

## Build info (`src/build_info.rs`)
Verbatim excerpt (lite/src/build_info.rs:210-232):
```rust
/// The version of restate server.
pub const RESTATE_SERVER_VERSION: &str = env!("CARGO_PKG_VERSION");
pub const RESTATE_SERVER_VERSION_MAJOR: &str = env!("CARGO_PKG_VERSION_MAJOR");
pub const RESTATE_SERVER_VERSION_MINOR: &str = env!("CARGO_PKG_VERSION_MINOR");
pub const RESTATE_SERVER_VERSION_PATCH: &str = env!("CARGO_PKG_VERSION_PATCH");
/// Pre-release version of restate.
pub const RESTATE_SERVER_VERSION_PRE: &str = env!("CARGO_PKG_VERSION_PRE");

pub const RESTATE_SERVER_BUILD_DATE: &str = env!("VERGEN_BUILD_DATE");
pub const RESTATE_SERVER_BUILD_TIME: &str = env!("VERGEN_BUILD_TIMESTAMP");
pub const RESTATE_SERVER_COMMIT_SHA: &str = env!("VERGEN_GIT_SHA");
pub const RESTATE_SERVER_COMMIT_DATE: &str = env!("VERGEN_GIT_COMMIT_DATE");
pub const RESTATE_SERVER_BRANCH: &str = env!("VERGEN_GIT_BRANCH");
// The target triple.
pub const RESTATE_SERVER_TARGET_TRIPLE: &str = env!("VERGEN_CARGO_TARGET_TRIPLE");

/// Returns build information, e.g: 0.5.0-dev (debug) (2ba1491 aarch64-apple-darwin 2023-11-21)
pub fn build_info() -> String {
    format!(
        "{RESTATE_SERVER_VERSION}{} ({RESTATE_SERVER_COMMIT_SHA} {RESTATE_SERVER_TARGET_TRIPLE} {RESTATE_SERVER_BUILD_DATE})",
        if is_debug() { " (debug)" } else { "" }
    )
}
```
Debug detection (lite/src/build_info.rs:234-239):
```rust
const RESTATE_SERVER_DEBUG_STRIPPED: Option<&str> = option_env!("DEBUG_STRIPPED");
const RESTATE_SERVER_DEBUG: &str = env!("VERGEN_CARGO_DEBUG");
/// Was the binary compiled with debug symbols
pub fn is_debug() -> bool {
    RESTATE_SERVER_DEBUG == "true" && RESTATE_SERVER_DEBUG_STRIPPED != Some("true")
}
```

## Embedded runtime (`src/lib.rs`)
Address types (lite/src/lib.rs:296-308):
```rust
#[derive(Debug, Clone, Copy, Hash, PartialEq, Eq)]
pub enum AddressKind {
    Tcp,
    Unix,
    Http,
}

#[derive(Debug, Clone, Hash, PartialEq, Eq)]
pub struct AddressMeta {
    pub kind: AddressKind,
    pub name: String,
    pub address: String,
}
```
`Options` table (lite/src/lib.rs:310-327):

| Parameter | Type | Default |
|---|---|---|
| `use_random_ports` | `bool` | `false` |
| `enable_tcp` | `bool` | `false` |
| `memory_budget` | `NonZero<usize>` | `512 * 1024 * 1024` (512 MiB) |
| `data_dir` | `Option<PathBuf>` | `None` |

`Options` verbatim (lite/src/lib.rs:310-327):
```rust
#[derive(Debug)]
pub struct Options {
    pub use_random_ports: bool,
    pub enable_tcp: bool,
    pub memory_budget: NonZero<usize>,
    pub data_dir: Option<PathBuf>,
}

impl Default for Options {
    fn default() -> Self {
        Self {
            memory_budget: NonZero::new(512 * 1024 * 1024).unwrap(),
            use_random_ports: false,
            enable_tcp: false,
            data_dir: None,
        }
    }
}
```
`Restate` struct (lite/src/lib.rs:329-335):
```rust
pub struct Restate {
    config: Configuration,
    task_center: task_center::OwnedHandle,
    clock_guard: Option<restate_clock::ClockUpkeep>,
    task: Option<TaskHandle<Result<()>>>,
    has_stopped: Option<oneshot::Receiver<Result<()>>>,
}
```
Creation maps `Options` to listeners and `CommonOptions` (lite/src/lib.rs:403-427):
```rust
let listener_options = ListenerOptionsBuilder::default()
    .use_random_ports(Some(opts.use_random_ports))
    .listen_mode(Some(if opts.enable_tcp {
        ListenMode::All
    } else {
        ListenMode::Unix
    }))
    .build()
    .unwrap();
```
plus `roles(Role::Worker | Role::HttpIngress | Role::MetadataServer | Role::Admin)`, `rocksdb_total_memory_size` from `opts.memory_budget`, `node_name(Some("embedded"))`, `force_node_id(Some(PlainNodeId::new(1)))`, `disable_telemetry(true)`, `default_num_partitions(1)`, `default_replication(ReplicationProperty::new(NonZero::new(1).unwrap()))`, `disable_prometheus(true)` (lite/src/lib.rs:415-426), with `base_dir(data_dir)` only when `opts.data_dir` is `Some` (lite/src/lib.rs:428-430). Bifrost is fixed to `default_provider(ProviderKind::Local)` with `disable_auto_improvement(true)` (lite/src/lib.rs:434-438). Derived values are then propagated via `set_derived_values`, `apply_cascading_values()`, and `validate()` before `ClockUpkeep::start()` and `TaskCenterBuilder` with the current runtime handle (lite/src/lib.rs:446-462).

Startup binds ports early via `AddressBook::new(data_dir)` plus `bind_from_config(&config)` before spawning the unmanaged `SystemBoot` child running `run_restate(config, data_dir, address_book, started, stopped)` (lite/src/lib.rs:483-498); the chunk truncates `lite/src/lib.rs` after the `tokio::select!` over the task and TaskCenter cancellation tokens, so the tail of `run_restate` (shutdown continuation) is not visible.

Lifecycle helpers: `tokio_dump()` spawns a disposable task dumping TaskCenter tasks to stderr (lite/src/lib.rs:515-522); `stop(mut self)` cancels the boot task, drops the clock guard, and awaits `has_stopped` (lite/src/lib.rs:550-559); `Drop` repeats async-drop cancellation only when the task is unfinished and cancellation was requested, blocking on `has_stopped` via the current runtime handle (lite/src/lib.rs:562-577). `run_restate` logs `Starting Restate {build_info()}`, inits `RocksDbManager`, registers an on-shutdown hook that shuts down RocksDB, clears `RESTATE_RUNNING`, signals `stopped`, then creates and starts `Node` and signals `started` (lite/src/lib.rs:586-612).

**Covers:** `lite/Cargo.toml`, `lite/build.rs`, `lite/examples/restate-lite.rs`, `lite/src/build_info.rs`, `lite/src/lib.rs` (truncated at end of `run_restate`; remaining ~1244 characters not in chunk)
