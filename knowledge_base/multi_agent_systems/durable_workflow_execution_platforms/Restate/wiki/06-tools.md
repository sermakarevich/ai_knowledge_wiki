[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tools
**In one sentence:** `tools/` collects the offline admin, diagnostic, load-benchmark and developer-codegen binaries that operate on Restate's log, storage and protocol layers without running a full cluster.
## Key points
- `bifrost-benchpress` benchmarks Bifrost loglet append and write-to-read paths with two subcommands, `WriteToRead` and `AppendLatency`, driven by clap `Arguments`/`Command` (tools/bifrost-benchpress/src/lib.rs:17, tools/bifrost-benchpress/src/lib.rs:27).
- `logserver-bench` drives the `LogletWorker -> LogStoreWriter -> WriteBatch -> RocksDB` pipeline via `ServiceMessage::fake_rpc()`, bypassing networking, with `write-throughput`, `mixed-workload` and `generate-payload` modes (tools/logserver-bench/README.md:5, tools/logserver-bench/src/lib.rs:28).
- `pp-bench` replays `StateMachine::apply()` directly against a RocksDB `PartitionStore` in follower mode (`is_leader: false`) on a single-threaded `LocalRuntime`, with `generate`/`extract`/`run`/`inspect` subcommands (tools/pp-bench/README.md:5, tools/pp-bench/src/lib.rs:62).
- `mock-service-endpoint` is a minimal Counter virtual-object (`get`/`add`) speaking service-protocol V5 over HTTP/2, used for manual/exploratory testing (tools/mock-service-endpoint/src/handler.rs:15, tools/mock-service-endpoint/src/listener.rs:25).
- `restate-doctor` inspects offline or secondary-mode RocksDB `db/` and `log-server/` databases via `partition-store`, `log-server`, `partition-table`, `id` and `snapshot` subcommands (tools/restate-doctor/src/app.rs:32, tools/restate-doctor/src/app.rs:51).
- `restatectl` administers live clusters over the node-to-node fabric (default port 5122) with `provision`, `status`, `nodes`, `partitions`, `logs`, `metadata`, `replicated-loglet`, `sql` and `storage` groups (tools/restatectl/src/app.rs:17, tools/restatectl/src/app.rs:45).
- `service-protocol-wireshark-dissector` (cdylib + `dissector.lua`) and `xtask` codegen tasks plus `scripts/check-license-headers` round out developer tooling (tools/service-protocol-wireshark-dissector/Cargo.toml:10, tools/xtask/src/main.rs:195, tools/scripts/check-license-headers:16).
---
## bifrost-benchpress
Benchmarks Bifrost `memory-loglet` / `local-loglet` implementations (tools/bifrost-benchpress/Cargo.toml:29).

```rust
pub struct Arguments {
    pub config_file: Option<PathBuf>,       // --config-file, env RESTATE_CONFIG
    pub no_prometheus_stats: bool,          // --no-prometheus-stats
    pub no_rocksdb_stats: bool,             // --no-rocksdb-stats
    pub retain_test_dir: bool,              // --retain-test-dir
    pub opts_overrides: CommonOptionCliOverride,
    pub command: Command,
}
pub enum Command {
    WriteToRead(WriteToReadOpts),
    AppendLatency(AppendLatencyOpts),
}
```
(tools/bifrost-benchpress/src/lib.rs:17, tools/bifrost-benchpress/src/lib.rs:27)

| Flag / opt | Default | Meaning |
|---|---|---|
| `--config-file FILE` | none | Restate TOML config (tools/bifrost-benchpress/src/lib.rs:24) |
| `write-to-read --max-batch-size` | `2000` | records per append attempt (tools/bifrost-benchpress/src/write_to_read.rs:41) |
| `write-to-read --write-buffer-size` | `2500000` | background-appender bytes before back-pressure (tools/bifrost-benchpress/src/write_to_read.rs:46) |
| `write-to-read --num-records` | `400000` | records in test (tools/bifrost-benchpress/src/write_to_read.rs:50) |
| `append-latency --num-records` | `1000000` | records to write (tools/bifrost-benchpress/src/append_latency.rs:27) |
| `--payload-size` (both) | `500` | bytes per record (tools/bifrost-benchpress/src/append_latency.rs:31) |

`main.rs` canonicalizes `--config-file` before chdir, loads via `ConfigLoaderBuilder`, installs a Prometheus recorder, and calls `spawn_environment(Configuration::live(), 1)` which boots an in-memory metadata store, `RocksDbManager`, and `BifrostService` with memory + local loglets (tools/bifrost-benchpress/src/main.rs:31, tools/bifrost-benchpress/src/main.rs:53). `write_to_read::run` spawns a `test-log-reader` (`create_reader(LOG_ID, KeyFilter::Any, Lsn::OLDEST, Lsn::MAX)`) and a `test-log-appender` using `create_background_appender(..., write_buffer_size, max_batch_size)` with `quanta::Clock`-stamped `DummyPayload { precise_ts, blob }` records (tools/bifrost-benchpress/src/write_to_read.rs:28, tools/bifrost-benchpress/src/write_to_read.rs:66). `append_latency::run` loops `appender.append(record.with_no_keys())` on `LogId::new(0)` with `ErrorRecoveryStrategy::ExtendChainPreferred` and HDR histograms printed by `print_latencies` (P50/P90/P99/P999/P9999/P100) (tools/bifrost-benchpress/src/append_latency.rs:22, tools/bifrost-benchpress/src/util.rs:26).

## logserver-bench
Isolated RocksDB log-server benchmark; README invocation (tools/logserver-bench/README.md:31):

```sh
cargo run --profile=bench --bin logserver-bench -- \
  write-throughput --num-records 5000000 --records-per-batch 10 --payload-size 512
```

```rust
pub struct Arguments {
    pub config_file: Option<PathBuf>,
    pub raw_rocksdb_stats: bool,      // --raw-rocksdb-stats
    pub retain_test_dir: bool,        // --retain-test-dir
    pub metrics_port: u16,            // --metrics-port, default 9090
    pub report_interval: FriendlyDuration, // --report-interval, default "5s"
    pub command: Command,
}
pub enum Command {
    WriteThroughput(write_throughput::WriteThroughputOpts),
    MixedWorkload(mixed_workload::MixedWorkloadOpts),
    GeneratePayload(payload::GeneratePayloadOpts),
}
```
(tools/logserver-bench/src/lib.rs:21, tools/logserver-bench/src/lib.rs:35)

| Subcommand flag | Default | Meaning |
|---|---|---|
| `write-throughput --records-per-batch` | `10` | records per `Store` batch (tools/logserver-bench/src/write_throughput.rs:32) |
| `write-throughput --num-loglets` | `1` | concurrent loglets (tools/logserver-bench/src/write_throughput.rs:35) |
| `write-throughput --warmup-records` | `50000` | unmeasured warmup (tools/logserver-bench/src/write_throughput.rs:39) |
| `write-throughput --num-records/--duration` | `1000000` / none | mutually exclusive stop condition (tools/logserver-bench/src/write_throughput.rs:23) |
| `mixed-workload --duration` | `60s` | run time (tools/logserver-bench/src/mixed_workload.rs:32) |
| `mixed-workload --num-loglets` | `10` | loglet count (tools/logserver-bench/src/mixed_workload.rs:36) |
| `mixed-workload --enable-reads/--read-lag` | off / `10000` | trailing `GetRecords` readers (tools/logserver-bench/src/mixed_workload.rs:40) |
| `mixed-workload --enable-trims/--trim-interval/--trim-lag` | off / `10s` / `100000` | periodic `Trim` tasks (tools/logserver-bench/src/mixed_workload.rs:45) |
| `--payload-size/--entropy/--key-style/--seed` | `512` / `1.0` / `none` / random | `PayloadSpec` in-memory generation (tools/logserver-bench/src/payload.rs:31) |
| `--payload-file` | none | pre-generated `RSBENCH` file; overrides RNG flags (tools/logserver-bench/README.md:46) |

Payload file is a 40-byte header (`magic "RSBENCH\0"`, version 1, payload_size, key_style, batch_size, count, seed) plus raw records; keys encode as 0/8/16 bytes per `None/Single/Pair|Range` style (tools/logserver-bench/src/payload.rs:24, tools/logserver-bench/README.md:41). `main.rs` handles `GeneratePayload` offline then builds `RocksDbLogStoreBuilder` + `LogletStateMap::load_all` inside a TaskCenter; benchmark runs as a `TaskKind::Disposable` task (tools/logserver-bench/src/main.rs:16, tools/logserver-bench/src/main.rs:58). `metrics_server.rs` serves `/metrics` on `0.0.0.0:<port>` merging Prometheus output with RocksDB tickers/histograms/CF properties (`ROCKSDB_TICKERS`, `ROCKSDB_HISTOGRAMS`, `ROCKSDB_CF_PROPERTIES`) (tools/logserver-bench/src/metrics_server.rs:22, tools/logserver-bench/src/metrics_server.rs:41). `report.rs` provides `BenchCounters { ops, payload_bytes }`, `LatencyCollector`/`IntervalReporter` periodic lines, and `SystemSnapshot { cpu, jemalloc, rocksdb }` end tables (tools/logserver-bench/src/report.rs:40, tools/logserver-bench/src/report.rs:86).

## pp-bench
State-machine replay benchmark with file format (tools/pp-bench/src/command_gen.rs:11):

```text
magic "PPBENCH\0" | version 1 | workload_source (0=PatchState,1=Invoke,2=Extracted)
num_commands | seed | start_lsn | end_lsn | partition_id | flags (bit0 has_real_lsns)
body per record: [lsn u64 LE if flagged] + len u32 LE + StorageCodec Envelope
```

```rust
pub enum BenchCommand {
    Generate(GenerateOpts), Run(RunOpts), Inspect(InspectOpts), Extract(ExtractOpts),
}
pub enum WorkloadType { PatchState, Invoke }
pub struct WorkloadSpec { pub workload: WorkloadType, pub num_keys: u32,
  pub state_entries: u32, pub value_size: ByteCount, pub seed: u64 }
pub struct RunOpts { pub command_file: Option<PathBuf>, pub snapshot: Option<PathBuf>,
  pub batch_size: usize, pub num_commands: u64, pub warmup: u64,
  pub restart_every: Option<u64>, pub spec: WorkloadSpec }
```
(tools/pp-bench/src/lib.rs:62, tools/pp-bench/src/lib.rs:74, tools/pp-bench/src/lib.rs:133)

| `run` flag | Default | Meaning |
|---|---|---|
| `--batch-size` | `1` | commands per RocksDB commit (tools/pp-bench/src/lib.rs:146) |
| `--num-commands` | `1000000` | measured commands (tools/pp-bench/src/lib.rs:150) |
| `--warmup` | `50000` | warmup commands (tools/pp-bench/src/lib.rs:154) |
| `--workload/--num-keys/--seed` | `patch-state` / `10000` / `42` | synthetic shape (tools/pp-bench/src/lib.rs:88) |
| `--command-file/--snapshot` | none | replay file / extracted bundle (tools/pp-bench/src/lib.rs:138) |

`workload.rs::run` loads a `CommandPool` (cycling `next_envelope()`), opens `PartitionStoreManager` + `ProcessorRawContext::create`, warms up, then applies batches via `StateMachine::apply(..., DataRecord::new(..., Keys::None, lsn, cmd), &mut action_collector, false, &mut arena)` + `txn.commit()` measuring per-batch HDR latency (tools/pp-bench/src/workload.rs:42, tools/pp-bench/src/workload.rs:130). `extract.rs::extract_snapshot_bundle` checkpoints `db/` read-only (hardlinked SSTs), scans `log-store/` `DATA_CF` via `DataRecordKey` from `applied_lsn.next()`, writes `partition-store/` + `commands.bin` + `metadata.json { applied_lsn, partition_id, start_lsn, end_lsn, num_commands }` (tools/pp-bench/src/extract.rs:32, tools/pp-bench/src/extract.rs:74). `main.rs` handles `generate`/`inspect`/`extract` offline and otherwise assigns a unique `pp-bench-<timestamp>` node name under `./restate-data` (tools/pp-bench/src/main.rs:27, tools/pp-bench/src/main.rs:42).

## mock-service-endpoint
Hyper HTTP/2 endpoint exposing `Counter` virtual object with `add`/`get` handlers; `/discover` advertises `BIDI_STREAM`, protocol 5, `EXCLUSIVE` handlers (tools/mock-service-endpoint/src/listener.rs:19, tools/mock-service-endpoint/src/handler.rs:30). `serve()` decodes `application/vnd.restate.invocation.v5` frames with `Decoder::new(V5, MAX, MAX)`, expects `Start` + `InputCommand`, replays `known_entries - 1` messages, dispatches `Handler::Get | Add`, and re-encodes with `Encoder::new(V5)` (tools/mock-service-endpoint/src/handler.rs:34, tools/mock-service-endpoint/src/handler.rs:65). `handle_get` replays GetState→Output→End sequences keyed on `counter` state; `handle_add` parses JSON `i32` input, adds to stored counter, emits `SetStateCommand` + output (tools/mock-service-endpoint/src/handler.rs:83, tools/mock-service-endpoint/src/handler.rs:113). `main.rs` binds `127.0.0.1:9080` (tools/mock-service-endpoint/src/main.rs:22).

## restate-doctor
`CliApp` (cling) with global `--data-dir/-d` (`RESTATE_DATA_DIR`) auto-discovering `db/` and `log-server/` (tools/restate-doctor/src/app.rs:32, tools/restate-doctor/src/app.rs:44):

```rust
pub enum Command {
    PartitionStore(partition_store::PartitionStoreCommand),
    PartitionTable(partition_table::PartitionTableCommand),
    LogServer(log_server::LogServerCommand),
    Id(id::IdCommand),
    Snapshot(snapshot::SnapshotArgs),
    Completions(Completions),
}
pub enum PartitionStoreCommand { Scan(Scan), Get(Get), Info(Info), Sst(Sst) }
```
(tools/restate-doctor/src/app.rs:51, tools/restate-doctor/src/commands/partition_store.rs:27)

`PartitionStoreOpts { path, read_only }` opens secondary (safe) by default, read-only only when server stopped (tools/restate-doctor/src/commands/partition_store.rs:40). `partition-table find --num-partitions <u16> <keys...>` resolves key→id via `PartitionTable::with_equally_sized_partitions` (tools/restate-doctor/src/commands/partition_table.rs:39). Log-server commands cover `info`/`metadata`/`scan`; `snapshot` runs offline SQL over a partition snapshot repository (tools/restate-doctor/src/commands/log_server/mod.rs:20, tools/restate-doctor/src/commands/snapshot/README.md:1). `util/rocksdb.rs` centralizes open logic; `util/decode_value.rs` + `colorize*.rs` decode and pretty-print keys/values (tools/restate-doctor/src/util/rocksdb.rs:10, tools/restate-doctor/src/util/decode_value.rs:15).

## restatectl
Live-cluster admin CLI (cling, multi-thread tokio, aws-lc-rs provider) (tools/restatectl/src/main.rs:22, tools/restatectl/src/app.rs:32):

```rust
pub enum Command {
    Provision(ProvisionOpts), Status(ClusterStatusOpts), Nodes(Nodes),
    Partitions(Partitions), Logs(Logs), Snapshots(Snapshot), Config(ConfigOpts),
    Metadata(Metadata), ReplicatedLoglet(ReplicatedLoglet),
    MetadataServer(MetadataServer), Sql(SqlOpts),
    Lambda(LambdaOpts), Completions(Completions), Storage(Storage),
}
pub enum Logs { List, GenerateMetadata, Describe, Trim, Reconfigure, Seal, ForcedSeal(hidden), FindTail }
```
(tools/restatectl/src/app.rs:45, tools/restatectl/src/commands/log/mod.rs:28)

`ConnectionInfo` + TLS `client_identity`/CA wiring happens in `init()` before `set_as_global()` (tools/restatectl/src/app.rs:80). Representative leaf commands: `log describe/trim/seal/reconfigure/find-tail`, `metadata get/put/patch/migrate`, `partition list/leadership/{pin,unpin,freeze,unfreeze,show}/placement/{set,show,freeze,unfreeze}`, `node list/storage-state/worker-state/remove/disable-checker`, `config get/set`, `replicated-loglet info/digest/list-servers`, `snapshot create`, `storage compact`, `status`, `sql` (DataFusion introspection) (tools/restatectl/src/commands/log/mod.rs:28, tools/restatectl/src/commands/metadata/mod.rs:20, tools/restatectl/src/commands/partition/mod.rs:15). `connection.rs` (~781 lines) implements fabric dialing/retries used by all live commands (tools/restatectl/src/connection.rs:1).

## wireshark dissector, xtask, scripts
`service-protocol-wireshark-dissector` builds a `cdylib` (`mlua` lua54 module) exposing `decode_packages(buf)` which pushes bytes into `Decoder::new(V7, MAX, MAX)` and returns `{ ty, ty_name, len, message, requested_ack?, start_message_* }` tables; `dissector.lua` registers `restate_service_protocol` on `media_type`/`streaming_content_type` for `application/vnd.restate.invocation.v1..v7` (tools/service-protocol-wireshark-dissector/src/lib.rs:30, tools/service-protocol-wireshark-dissector/dissector.lua:30, tools/service-protocol-wireshark-dissector/README.md:9). `xtask` tasks: `generate-config-schema` (schemars draft2020-12 of `Configuration`), `generate-default-config`, `generate-rest-api-doc` (boots `AdminService` on unix socket, GETs `/openapi`), `generate-table-docs` / `generate-cli-sql-tables` (from `storage-query-datafusion table_docs`) (tools/xtask/src/main.rs:44, tools/xtask/src/main.rs:100, tools/xtask/src/main.rs:195). `scripts/check-license-headers` fails unless every `crates|cli|server` `*.rs` head matches the Restate BSL header (tools/scripts/check-license-headers:16).

**Covers:** `tools/bifrost-benchpress/`, `tools/logserver-bench/`, `tools/pp-bench/`, `tools/mock-service-endpoint/`, `tools/restate-doctor/`, `tools/restatectl/`, `tools/service-protocol-wireshark-dissector/`, `tools/xtask/`, `tools/scripts/`
