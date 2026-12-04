> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmarks
**In one sentence:** The `benchmarks/` crate spins up a local Restate node plus mock service endpoint and drives `Counter/add` load through Criterion to measure sequential and parallel ingress throughput.
## Key points
- Defines the non-published `restate-benchmarks` package with `[[bench]]` targets `throughput_parallel` and `throughput_sequential` using `harness = false` (`benchmarks/Cargo.toml:1`, `benchmarks/Cargo.toml:43-49`).
- Documents exactly two benchmarks: `throughput_sequential.rs` ingests `counter.Counter/GetAndAdd` sequentially on the same key and `throughput_parallel.rs` ingests concurrently on random keys (`benchmarks/README.md:5-6`).
- Runs all benches via `cargo bench --package restate-benchmarks` or one bench via `--bench throughput_parallel`, and profiles via external `samply`/`cargo-flamegraph` with Criterion `--profile-time` (`benchmarks/README.md:11-13`, `benchmarks/README.md:23-29`).
- Parallel bench parses `BenchmarkSettings` and reports `Throughput::Elements(num_requests)` with configurable `sample_size` under group `"throughput"/"parallel"` (`benchmarks/benches/throughput_parallel.rs:27-42`, `benchmarks/benches/throughput_parallel.rs:59-66`).
- Parallel load fans out with `FuturesUnordered` up to `num_parallel_requests`, posting `http://localhost:8080/Counter/{counter_name}/add` with body `"10"` and random 8-char `Alphanumeric` keys (`benchmarks/benches/throughput_parallel.rs:73-94`).
- Sequential bench hard-codes `num_requests = 1` and posts `http://localhost:8080/Counter/1/add` in a loop, asserting success (`benchmarks/benches/throughput_sequential.rs:48-55`, `benchmarks/benches/throughput_sequential.rs:62-73`).
- Shared `src/lib.rs` helpers `spawn_restate`, `spawn_mock_service_endpoint`, `discover_deployment`, `restate_configuration`, and `parse_benchmark_settings` set up TaskCenter/Node/RocksDB, deployment discovery, health gating, and env-var tuning (`benchmarks/src/lib.rs:39-97`, `benchmarks/src/lib.rs:99-225`).
---
## Package manifest
Crate `restate-benchmarks` (`benchmarks/Cargo.toml:2`) is `publish = false` (`benchmarks/Cargo.toml:8`) with `default = ["no-trace-logging"]` (`benchmarks/Cargo.toml:11`).

Verbatim features and benches:
```toml
[features]
default = ["no-trace-logging"]
no-trace-logging = ["tracing/max_level_trace", "tracing/release_max_level_debug"]
```
(`benchmarks/Cargo.toml:10-12`)

```toml
[[bench]]
name = "throughput_parallel"
harness = false

[[bench]]
name = "throughput_sequential"
harness = false
```
(`benchmarks/Cargo.toml:43-49`)

Runtime dependencies couple the harness to the node (`benchmarks/Cargo.toml:17-23`):
```toml
mock-service-endpoint = { workspace = true }
restate-clock = { workspace = true }
restate-core = { workspace = true, features = ["test-util"] }
restate-node = { workspace = true, features = ["memory-loglet"] }
restate-rocksdb = { workspace = true }
```

## Running and profiling
Run commands (`benchmarks/README.md:11-18`):
```shell
cargo bench --package restate-benchmarks
cargo bench --package restate-benchmarks --bench throughput_parallel
```

Profiling uses the bench executable, not Cargo (`benchmarks/README.md:31-36`):
```shell
BENCHMARK=$(cargo bench -p restate-benchmarks --bench throughput_parallel --no-run --message-format=json |
    jq -r 'select(.reason == "compiler-artifact" and .target.name == "throughput_parallel" and .executable != null) | .executable')
samply record "$BENCHMARK" --bench 'throughput/parallel' --profile-time=30
```
```shell
cargo flamegraph -p restate-benchmarks --bench throughput_parallel -- --bench 'throughput/parallel' --profile-time=30
```
(`benchmarks/README.md:38-41`). The workspace bench profile enables debug symbols, and the old embedded `pprof`/`frame-pointer` integration was removed (`benchmarks/README.md:27`, `benchmarks/README.md:46-48`).

Restate config override inside benches (`benchmarks/README.md:52-53`):
```shell
RESTATE_WORKER__PARTITIONS=1337
```

### Benchmark parameters
| Env var | Meaning | Default |
|---|---|---|
| `BENCHMARK_REQUESTS` | Number of requests to send | `4000` |
| `BENCHMARK_PARALLEL_REQUESTS` | Number of parallel requests | `1000` |
| `BENCHMARK_SAMPLE_SIZE` | Number of Criterion samples | `20` |
(`benchmarks/README.md:57-61`, `benchmarks/src/lib.rs:207-218`)

Parsing (`benchmarks/src/lib.rs:206-225`):
```rust
pub struct BenchmarkSettings {
    pub num_requests: u32,
    pub num_parallel_requests: usize,
    pub sample_size: usize,
}
pub fn parse_benchmark_settings() -> BenchmarkSettings {
    let num_requests = std::env::var("BENCHMARK_REQUESTS")
        .ok()
        .and_then(|requests| requests.parse().ok())
        .unwrap_or(4000);
```

## Benches: `throughput_parallel`
Setup sequence (`benchmarks/benches/throughput_parallel.rs:27-52`):
```rust
let config = restate_benchmarks::restate_configuration();
let tc = restate_benchmarks::spawn_restate(config);
restate_benchmarks::spawn_mock_service_endpoint(&tc);
let BenchmarkSettings { num_requests, num_parallel_requests, sample_size } = parse_benchmark_settings();
let current_thread_rt = Builder::new_current_thread().enable_all().build().expect("current thread runtime must build");
restate_benchmarks::discover_deployment(&current_thread_rt, Uri::from_static("http://localhost:9080"));
```

Measurement (`benchmarks/benches/throughput_parallel.rs:59-66`):
```rust
let mut group = criterion.benchmark_group("throughput");
group
    .sample_size(sample_size)
    .throughput(Throughput::Elements(u64::from(num_requests)))
    .bench_function("parallel", |bencher| {
        bencher.to_async(&current_thread_rt).iter(|| {
            send_parallel_counter_requests(client.clone(), num_requests, num_parallel_requests)
        })
    });
```

Request fan-out (`benchmarks/benches/throughput_parallel.rs:73-94`):
```rust
let counter_name = Alphanumeric.sample_string(&mut rand::rng(), 8);
pending_requests.push(async move {
    client
        .post(format!("http://localhost:8080/Counter/{counter_name}/add"))
        .header(CONTENT_TYPE, "application/json")
        .body("10")
        .send()
        .await
});
```
Completion counts only `response.status().is_success()`, otherwise `panic!("request failed: {response:?}")` (`benchmarks/benches/throughput_parallel.rs:101-111`).

## Benches: `throughput_sequential`
Setup is the same minus settings parsing, discovering `http://localhost:9080` and building a `reqwest::Client` (`benchmarks/benches/throughput_sequential.rs:29-46`).

Measurement hard-codes one element (`benchmarks/benches/throughput_sequential.rs:48-55`):
```rust
let num_requests = 1;
let mut group = criterion.benchmark_group("throughput");
group
    .throughput(Throughput::Elements(num_requests))
    .bench_function("sequential", |bencher| {
        bencher
            .to_async(&current_thread_rt)
            .iter(|| send_sequential_counter_requests(&client, num_requests))
    });
```

Request body (`benchmarks/benches/throughput_sequential.rs:62-73`):
```rust
async fn send_sequential_counter_requests(client: &reqwest::Client, num_requests: u64) {
    for _ in 0..num_requests {
        let response = client
            .post("http://localhost:8080/Counter/1/add")
            .header(CONTENT_TYPE, "application/json")
            .body("10")
            .send()
            .await
            .expect("Counter/1/add should not fail");
        assert!(response.status().is_success());
    }
}
```

Both benches shut down via `tc.shutdown_node("completed", 0)` and `RocksDbManager::get().shutdown()` (`benchmarks/benches/throughput_parallel.rs:68-70`, `benchmarks/benches/throughput_sequential.rs:58-60`).

## Support library `src/lib.rs`
### `discover_deployment`
Posts `{"uri": address}` to `http://localhost:9070/deployments` with `RetryPolicy::fixed_delay(Duration::from_millis(200), Some(50))`, then polls `http://localhost:8080/restate/health` the same way (`benchmarks/src/lib.rs:39-97`):
```rust
pub fn discover_deployment(current_thread_rt: &Runtime, address: Uri) {
    let discovery_payload = serde_json::json!({"uri": address.to_string()}).to_string();
```

### `spawn_restate`
Raises fd limits, builds `TaskCenterBuilder` from `config.common`, installs `Prometheus`, sets current config, binds `AddressBook`, inits `RocksDbManager`, and spawns `TaskKind::SystemBoot` `Node::create(...)/node.start()` (`benchmarks/src/lib.rs:99-135`):
```rust
pub fn spawn_restate(config: Configuration) -> task_center::Handle {
    if rlimit::increase_nofile_limit(u64::MAX).is_err() {
        warn!("Failed to increase the number of open file descriptors limit.");
    }
```

### `spawn_mock_service_endpoint`
Binds `127.0.0.1:9080` via `TcpListener` under `TaskKind::TestRunner`, runs `mock_service_endpoint::listener::run_listener` until `cancellation_token()` fires, and gates on a `oneshot` ready signal (`benchmarks/src/lib.rs:137-161`):
```rust
let addr: SocketAddr = ([127, 0, 0, 1], 9080).into();
```

### `restate_configuration`
Builds temp-dir config with `CommonOptionsBuilder::default_num_partitions(10)`, default worker/metadata-server options, `BifrostOptionsBuilder::default_provider(ProviderKind::Replicated)`, then reloads through `ConfigLoaderBuilder::load_env(true)` (`benchmarks/src/lib.rs:163-198`):
```rust
pub fn restate_configuration() -> Configuration {
    let common_options = CommonOptionsBuilder::default()
        .base_dir(tempfile::tempdir().expect("tempdir failed").keep())
        .default_num_partitions(10)
```

**Covers:** `benchmarks/Cargo.toml`, `benchmarks/README.md`, `benchmarks/benches/throughput_parallel.rs`, `benchmarks/benches/throughput_sequential.rs`, `benchmarks/src/lib.rs`
