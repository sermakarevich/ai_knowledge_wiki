# Technical Analysis: restatedev/restate

**Repository:** https://github.com/restatedev/restate
**Version analyzed:** v1.8.0 (latest consolidated notes in `release-notes/v1.8.0.md`; workspace `Cargo.toml` version not quoted in wiki)
**Date:** 2026-10-10
**Wiki:** [[index]]

## 1. Overview

Problem space: distributed application code fails partway — crashes, deploys, network partitions — leaving workflows, queues, sagas, and agent loops half-executed with lost messages, duplicated side effects, or inconsistent per-entity state. Developers reimplement retries, idempotency, state persistence, timers, and observability per service.

What the repo does: Restate is a distributed durable-execution runtime in Rust that persists invocation progress (a journal) together with key/value state in RocksDB behind a replicated durable log, then drives retries and resume without re-executing completed steps. Six primitives define the surface (`01-overview.md:116-125`): Reliable Execution, Reliable Communication (exactly-once request-response, one-way, scheduled tasks), Durable Promises and Timers, Consistent State (per-entity K/V attached on invocation, written back on completion), Suspending User Code (await on promise suspends, resumes on resolution), Observability & Introspection (UI, CLI, OpenTelemetry traces).

Primary user: a backend developer building durable agents, workflows-as-code, microservice orchestration, event processing, or async tasks who deploys user handlers in one of five SDKs — TypeScript, Java/Kotlin, Python, Go, Rust (`01-overview.md:47-53`) — and operates a `restate-server` cluster via the `restate` CLI / `restatectl`.

## 2. High-Level Architecture

```
                  SDK service (TS/Java/Py/Go/Rust)
                     │  service-protocol V1─V7 / discovery V1─V5
                     ▼
  ┌─ HTTP ingress ─► Partition router ─► Bifrost durable log ─► Partition processor ─► Invoker ─► SDK ─┐
  │        │               │                      │                        │               │          │
  │  Kafka ingress ────────┘        local / memory / replicated-loglet     │    RocksDB    │          │
  │                                     providers                          │  partition-   │          │
  │  Admin REST/gRPC ◄── cluster controller (leader = smallest PlainNodeId)┘  store      │          │
  │        │                                    │                                            │          │
  │   restate CLI / Web UI / DataFusion /query ─┴── MetadataServer / LogServer / Node roles ─┘          │
  └────────────────────────────── suspension (Future tree) / resume ◄──────────────────────────────────┘
```

Data flow:

1. Ingress accepts work. `crates/ingress-http` and `crates/ingress-kafka` normalize HTTP calls, one-way messages, and Kafka records into invocations keyed by service/handler/key (`02-crates.md:224-226`).
2. Durable append. The invocation and each journal command are appended to Bifrost (`crates/bifrost`), which selects `local-loglet`, `memory-loglet`, or `replicated-loglet` and batches past `SMALL_BATCH_THRESHOLD_COUNT = 4` (`02-crates.md:170-178`).
3. Partitioned execution. The cluster controller assigns partitions to nodes (`Scheduler` in `08-crates.md:1051` cited at `02-crates.md:75-86`); each partition processor applies `StateMachine::apply()` to a RocksDB `PartitionStore` transactionally with journal progress (`06-tools.md:103-113`).
4. Invocation dispatch. The partition processor hands ready tasks to `crates/invoker-impl`, which opens a bidirectional stream to the SDK endpoint speaking `service-protocol/dev/restate/service/protocol.proto:92` frames (`StartMessage`, commands, `SuspensionMessage`, completions).
5. Suspend/resume. When user code awaits, the SDK returns a `SuspensionMessage { awaiting_on: Future }` (`service-protocol/dev/restate/service/protocol.proto:215` per `04-service-protocol.md:122-138`); the processor persists the await-point tree and frees the task, resuming on promise/timer/signal notification.
6. Control and introspection. `restate-admin` serves REST/gRPC, the `/query` DataFusion endpoint, and the Web UI; the controller leader (smallest alive `PlainNodeId`, `02-crates.md:60-70`) handles placement, sealing/trimming, and snapshots while `restate-core` `TaskCenter`/`MetadataManager` coordinate shutdown and config propagation (`02-crates.md:179-192`).

Persistent state lives in RocksDB: per-partition `PartitionStore` (`db/`) holding journals, K/V state, inbox/promises/timers, plus the log-server store (`log-server/`) holding Bifrost segments. Metadata (partition table, logs configuration, schema) lives in the replicated `MetadataServer` (Raft) or file/object-store/etcd/DynamoDB providers gated by `all-metadata-providers` (`02-crates.md:20-28`). Snapshots (`latest.json`, V2 always-on since 1.7) permit replay past trimmed LSNs; without a snapshot repo a follower stops on a trim gap (`03-server.md:164-171`).

## 3. Durable Invocations, Journals, and Services

Representation: the unit of work is an invocation identified by `id`/`debug_id`, opened by `StartMessage` and advanced by appending journal entries. The journal is two disjoint sets (`04-service-protocol.md:195-214`): commands (operations the runtime executes: input, output, get/set state, call/send, sleep, awakeable, run) and notifications (command completions, unnamed signals by `completion_id`/`signal_id`, named signals by `signal_name`). Replay reconstructs handler state from `known_entries` without re-executing completed commands.

Named kinds/types with file:line:

- `ServiceProtocolVersion` V1–V7 with V3/V4 yanked in `service-protocol/dev/restate/service/protocol.proto:92` (`04-service-protocol.md:53-90`).
- `ServiceDiscoveryProtocolVersion` V1–V5 in `service-protocol/dev/restate/service/discovery.proto:26` (`04-service-protocol.md:14-34`).
- `ServiceType`: `VIRTUAL_OBJECT`, `SERVICE`, `WORKFLOW`; `HandlerType`: `WORKFLOW`, `EXCLUSIVE`, `SHARED` in `service-protocol/endpoint_manifest_schema.json:443` (`04-service-protocol.md:258-272`).
- Core frames: `StartMessage` (`protocol.proto:129`), `SuspensionMessage`/`Future`/`CombinatorType` (`protocol.proto:184`), `ErrorMessage` + `ErrorBehavior RETRY=0/PAUSE=1/FAIL=2` (`protocol.proto:233`), `EndMessage`, `CommandAckMessage`, `ProposeRunCompletionMessage`, `AwaitingOnMessage` (`04-service-protocol.md:92-193`).
- Journal entries: `InputCommandMessage (0x0400+0)`, `OutputCommandMessage (0x0400+1)`, `GetLazyStateCommandMessage (0x0400+2)`, `SetStateCommandMessage (0x0400+3)` and `NotificationTemplate` (`protocol.proto:352`) (`04-service-protocol.md:216-256`).
- Shared core types in `crates/types`: `identifiers`, `invocation`, `journal`, `journal_v2`, `journal_events`, `logs`, `partition_table`, `service_protocol`, `state_mut`, `timer`, `vqueues` (`02-crates.md:193-196`).
- Queryable projections: `sys_invocation_status`, `sys_invocation_state`, `sys_journal`, `sys_inbox`, `sys_promise`, `sys_locks` (replaces `sys_keyed_service_status` in 1.8), `sys_vqueue_meta`, `sys_vqueue_entry_status`, `state` (`07-docs.md:121-131`).

Key queries with a verbatim snippet: introspection is SQL over DataFusion via admin `/query`, CLI `restate sql`, and the Web UI; planning runs on the admin node while workers only scan RocksDB (`07-docs.md:106-112`). Upgrade gate query verbatim (`18-release-notes.md:126-131`):

```sql
SELECT id, target, pinned_deployment_id, pinned_service_protocol_version
FROM sys_invocation_status
WHERE pinned_service_protocol_version <= 3;
```

## 4. LLM / External Service Integration

The runtime calls no LLM or model API. There are no provider adapters, prompt templates, or inference keys in the analyzed tree. User handlers (including durable AI agents in `restatedev/ai-examples` referenced at `01-overview.md:20-27`) may call arbitrary LLM APIs from SDK code; such calls are ordinary journaled side effects (`Run`/`Call` commands), not runtime integrations.

Non-model external calls made by the binaries themselves:

- Required at runtime: none beyond user-configured ingress/Kafka clusters, deployments (user SDK endpoints), and metadata providers (etcd/object-store `gs://`/DynamoDB) when selected.
- Optional/conditional: daily telemetry GET to `https://restate.gateway.scarf.sh/restate-server/` with `target`, `version`, `debug`, `uptime`, `session` unless `common.disable_telemetry` (`server/src/telemetry.rs:12-25` per `03-server.md:154-162`); latest-release check via `octocrab::repos("restatedev", "restate").releases().get_latest()` logging a new-version notice (`server/src/build_info.rs:48-85` per `03-server.md:64-84`); npm Scarf telemetry via `@scarf/scarf ^1.4.0` in wrappers (`13-npm.md:11`); PolarSignals debuginfod upload/fetch of `restate-server.debug` by build ID (`07-docs.md:139-142`, `09-docker.md:174-190`).
- Env vars touching external endpoints: `RESTATE_CONFIG`/`--config-file` (config path), `RESTATE_ADMIN_URL`, `RESTATE_INGRESS_URL`, `RESTATE_AUTH_TOKEN`, `RESTATE_HOST`, `RESTATE_ENVIRONMENT`, `RESTATE_CLI_CONFIG_HOME`, `RESTATE_CLI_CONFIG`, `RESTATE_DATA_DIR` (`05-cli.md:47-58`, `06-tools.md:119-134`).

## 5. Invocation Lifecycle: Ingress to Journal to Invoker

1. `serve()`: mock-shape reference — decode `application/vnd.restate.invocation.v5` frames with `Decoder::new(V5, MAX, MAX)`, expect `Start` + `InputCommand`, replay `known_entries - 1` messages (`tools/mock-service-endpoint/src/handler.rs:34`, `tools/mock-service-endpoint/src/handler.rs:65` per `06-tools.md:115-116`).
2. `schedule_refresh()`: cluster-controller state refresher coalesces placement updates via `pub fn schedule_refresh(&mut self) -> Result<(), ShutdownError>` (`08-crates.md:195` per `02-crates.md:71-73`).
3. `append_to_bifrost()`: journal/command appended durably via `pub async fn append_to_bifrost<T>(bifrost: &Bifrost, envelope: Arc<T>) -> Result<(LogId, Lsn), AppendError>` (`08-crates.md:8918` per `02-crates.md:175-178`).
4. `StateMachine::apply()`: partition processor applies each `DataRecord` (`Keys::None`, LSN, codec envelope) to the RocksDB transaction and commits in batches (`tools/pp-bench/src/workload.rs:42`, `tools/pp-bench/src/workload.rs:130` per `06-tools.md:105-113`).
5. `handle_get()` / `handle_add()`: handler dispatch on replayed state — `Get` replays GetState→Output→End keyed on `counter`; `Add` parses JSON `i32`, emits `SetStateCommand` + output (`tools/mock-service-endpoint/src/handler.rs:83`, `tools/mock-service-endpoint/src/handler.rs:113` per `06-tools.md:115-116`).
6. `RestateArguments::parse()` → `main()`: `server/src/main.rs:60-93` defines `--config-file`/`RESTATE_CONFIG`, `--dump-config`, `--production`, `--no-logo`, `CommonOptionCliOverride`, `--metadata-migration-mode`; `server/src/main.rs:97-305` runs ClockUpkeep → rustls provider → `ConfigLoaderBuilder` (env+path+override) → Prometheus → `TaskCenterBuilder` → early `AddressBook` bind → `RocksDbManager::init()` → `Telemetry::create/start()` → `Node::create/start()` with SIGINT/SIGTERM + config-update + SIGHUP/SIGUSR1/SIGUSR2 select loop (`03-server.md:97-136`).
7. `Restate::create()`: embedded single-node path hard-codes node `"embedded"`, `PlainNodeId::new(1)`, roles `Worker|HttpIngress|MetadataServer|Admin`, 1 partition, replication 1, Bifrost `Local` with auto-improvement off (`lite/src/lib.rs:398`, `lite/src/lib.rs:415-438` per `12-lite.md:8-10`).
8. `discover_deployment()`: lite registers a service by POSTing `{"uri": url}` to the Unix `AdminPort` `http://local/deployments` (`lite/src/lib.rs:524-548` per `12-lite.md:10-12`).
9. `run_json_query()` / `run_arrow_query()`: CLI introspection POSTs `SqlQueryRequest { query }` to the versioned `query` endpoint, requiring `Content-Type: application/json` (`cli/src/clients/datafusion_http_client.rs:2837`, `cli/src/clients/datafusion_http_client.rs:2881` per `05-cli.md:65-66`).
10. `check_if_latest_version()` / `send_telemetry()`: background keep-fresh tasks — GitHub release compare with `SemanticRestateVersion::cmp_precedence` (`server/src/build_info.rs:48-85`), 24h telemetry tick (`server/src/telemetry.rs:66-110`) (`03-server.md:64-84`, `03-server.md:154-162`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `crates/bifrost/src/lib.rs` (mod/appender/background_appender/bifrost/bifrost_admin) | n/a (workspace) | Durable-log abstraction, `Appender`/`BackgroundAppender`, providers local/memory/replicated (`02-crates.md:156-178`) |
| `crates/core/src/lib.rs` | n/a | `TaskCenter`, `Metadata`/`MetadataWriter`/`MetadataManager`, networking, partition routing (`02-crates.md:179-192`) |
| `crates/types/src/` | n/a | Shared IDs, invocation/journal/logs/config/partition-table/service-protocol types (`02-crates.md:193-208`) |
| `crates/admin/src/cluster_controller/service.rs` + `scheduler.rs` | n/a | Leader election (smallest `PlainNodeId`), `Scheduler`, `ChainExtension`, controller commands (`02-crates.md:53-109`) |
| `crates/worker/src/` | n/a | Partition processors, feature-gated `partition` module (`02-crates.md:209-221`) |
| `crates/node/src/` | n/a | Role wiring (`admin`/`ingress`/`worker`), failure detector, network server (`02-crates.md:209-221`) |
| `server/src/main.rs` | ~305 | Binary bootstrap: config, tracing, TaskCenter, RocksDB, Node start, signal select (`03-server.md:106-138`) |
| `server/src/build_info.rs` | 85 | Version/build/git constants, `build_info()`, `is_debug()`, GitHub latest check (`03-server.md:64-84`) |
| `server/src/signal.rs` | 107 | SIGINT/SIGTERM shutdown, SIGUSR1 config dump, SIGHUP flush+compact, SIGUSR2 task dump (`03-server.md:140-152`) |
| `server/src/telemetry.rs` | 121 | Daily Scarf GET, disable flag, session id, 24h service task (`03-server.md:154-162`) |
| `service-protocol/dev/restate/service/protocol.proto` | truncated | Invocation frames V1–V7, journal commands/notifications (`04-service-protocol.md:53-256`) |
| `service-protocol/endpoint_manifest_schema.json` | truncated | Deployment manifest v5: services/handlers, timeouts, retention, retry policy (`04-service-protocol.md:258-295`) |
| `cli/src/app.rs` | 388+ | `CliApp` parser, `Command` enum, agent contract (`--json`, `--dry-run`/`--yes`) (`05-cli.md:36-46`) |
| `cli/src/cli_env.rs` | 844+ | Env precedence, `CliConfig`/`CliEnv`, token/URL resolution (`05-cli.md:47-58`) |
| `lite/src/lib.rs` | ~612 | Embedded single-partition runtime, `Options`, `Restate::create/stop` (`12-lite.md:117-191`) |
| `tools/restatectl/src/app.rs` | n/a | Live-cluster fabric admin: logs/metadata/partitions/nodes/sql/storage (`06-tools.md:136-151`) |
| `tools/restate-doctor/src/app.rs` | n/a | Offline RocksDB inspector: partition-store/log-server/snapshot (`06-tools.md:118-134`) |
| `storage-query-datafusion/src/context.rs` + scanners | n/a | DataFusion `/query` engine: plan on admin, scan on workers (`07-docs.md:106-134`) |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `rust-toolchain` | `"1.98.1"` (`rust-toolchain.toml:1-5`) | Pinned compiler + rustfmt/clippy |
| `cargo-dist` | `"0.30.3"` (`dist-workspace.toml:7-21`) | Release matrix, installers, Homebrew tap |
| `protoc` (CI action input `protoc-version`) | `"21.12"` (`.github/actions/install-protoc/action.yml:3-7`) | Protobuf codegen for protocol/network protos |
| `@restatedev/restate(-server\|ctl)` platform deps | `"0.5.1"` (`npm/restate/package.json:79-84` and server/ctl equivalents) | Pinned per-OS/arch native binary packages |
| `@scarf/scarf` | `"^1.4.0"` (`npm/restate/package.json:66-71`) | npm install telemetry |
| `typescript` target/module (build, not a version pin) | `target es2016`, `module commonjs`, `outDir lib` (`npm/restate/tsconfig.json:134-144`) | Launcher shim compilation |
| `restate-admin` + `all-metadata-providers` | workspace (path, `server/Cargo.toml:44-74`) | Admin REST/gRPC, replicated/etcd/objstore/dynamodb metadata |
| `restate-bifrost` / `restate-core` / `restate-node` / `restate-types` / `restate-rocksdb` / `restate-service-client` / `restate-metadata-server` | workspace (path) | Log, runtime, node roles, shared types, storage, SDK client, metadata |
| `tokio` (full, unstable cfg) | `--cfg tokio_unstable` (`.cargo/config.toml:10-18`) | Async runtime; unstable features enabled |
| `tracing` (+ `max_level_trace` / `release_max_level_debug`) | feature `no-trace-logging` (`server/Cargo.toml:25-42`, `lite/Cargo.toml:25-27`) | Release log-level cap |
| `tikv-jemallocator` (non-MSVC) | conditional dep (`server/Cargo.toml:101-102`) | Global allocator, heap profiling |
| `aws-lc-rs` (rustls provider) | dep (`server/Cargo.toml:44-74`) | TLS for fabric/server/CLI |
| `octocrab` | dep (`server/Cargo.toml:44-74`) | GitHub latest-release check |
| `reqwest` (lite) | dep (`lite/Cargo.toml:30-50`) | `discover_deployment` POST over Unix socket |
| `vergen-gitcl` (build) | build-dep (`lite/Cargo.toml:59-60`, `server/build.rs:15-33`) | Build/git metadata constants |

## 8. CLI / Usage Surface

Entry points: `restate-server` binary (`server/src/main.rs`), `restate` CLI (`cli/`, `default-run = "restate"`), `restatectl` fabric admin (`tools/restatectl/`), `restate-doctor` offline inspector (`tools/restate-doctor/`), `restate-lite` embedded crate (`lite/`, `Restate::create(Options)`), npm shims `npx @restatedev/restate-server` / `npx @restatedev/restate`, Docker `docker.restate.dev/restatedev/restate:latest` (ports `8080:8080`, `9070:9070`, `9071:9071`), Homebrew `restatedev/tap/restate-server` and `restatedev/tap/restate` (`01-overview.md:46-60`).

Selected commands:

| Command | Effect |
|---|---|
| `restate-server [--config-file FILE] [--dump-config] [--production] [--no-logo] [--metadata-migration-mode]` | Boot node; `--dump-config` prints TOML and exits (`03-server.md:97-105`) |
| `restate deployments list/describe/register/remove` | Register discovers endpoint services; `--breaking`/`--force`/`--dry-run` gate overwrites (`05-cli.md:73-75`) |
| `restate services list/describe/config edit\|patch\|view/status` | Service/Handler config and status (`05-cli.md:73-76`) |
| `restate invocations list/describe/journal/cancel/kill/purge/restart-as-new/resume/pause` | Lifecycle ops; batch limit 500; target `Service`, `Service/handler`, `Object/key[/handler]`, or `inv_…` (`05-cli.md:73-77`, `18-release-notes.md:125-136`) |
| `restate state get/edit/patch/clear` (alias `kv`) | Per-key state on keyed services (`05-cli.md:73-78`) |
| `restate sql "<query>" [--jsonl]`, `restate sql describe <table>` | DataFusion introspection; tables generated by `cargo xtask generate-cli-sql-tables` (`05-cli.md:73-79`) |
| `restate vqueues list/describe` (+ hidden `pause/resume`), `restate rules list/set/enable/disable/delete` | Flow-control queues and routing rules (`05-cli.md:73-81`) |
| `restate dev/up [-r/--use-random-ports] [-u/--use-unix-sockets] [--retain]` | Ephemeral single-node dev cluster in temp dir (`05-cli.md:73-85`) |
| `restate whoami`, `restate completions`, `restate openapi`, `restate search`, `restate cloud login/environments`, `restate config list-environments/use-environment/view/edit` | Diagnostics, completions, spec dump, BM25 help search, cloud, profiles (`05-cli.md:73-89`) |
| `restatectl provision/status/nodes/partitions/logs/metadata/replicated-loglet/sql/storage/config` | Fabric-level ops: seal/trim/reconfigure logs, placement pin/freeze, snapshot create, compact (`06-tools.md:136-151`) |
| `restate-doctor -d <data-dir> partition-store/log-server/partition-table/id/snapshot` | Offline/secondary-mode DB inspection (`06-tools.md:118-134`) |

Env vars:

| Var | Effect |
|---|---|
| `RESTATE_CONFIG` / `--config-file` | Config file path, canonicalized before chdir (`03-server.md:97-105`) |
| `RESTATE_ENVIRONMENT` / `--environment` | Profile select; precedence arg > env > file > `local` (`05-cli.md:8-10`) |
| `RESTATE_ADMIN_URL` / `RESTATE_INGRESS_URL` / `RESTATE_AUTH_TOKEN` / `RESTATE_HOST` | Override config-file URLs/token; `HOST` expands to `:8080`/`:9070` (`05-cli.md:47-58`) |
| `RESTATE_CLI_CONFIG_HOME` / `RESTATE_CLI_CONFIG` | Config home/file override (default `~/.config/restate`) (`05-cli.md:47-58`) |
| `RESTATE_DATA_DIR` / `-d` | Doctor data dir auto-discovering `db/` + `log-server/` (`06-tools.md:119-134`) |
| `RESTATE_EDITOR` (fallback `VISUAL`, `EDITOR`, `vi`) | Editor for `config edit` / `state edit` (`05-cli.md:47-58`) |

Config (representative keys evidenced in wiki): `[invocation.default-retry-policy]` (`initial-interval`, `exponentiation-factor`, `max-attempts` default 70, `max-interval` 60s, `on-max-attempts = "pause"\|"kill"`), `[worker.invoker] concurrent-invocations-limit` (default 1000/partition), `[worker.storage]` per-DB `rocksdb-max-background-flushes/compactions`, `[worker.snapshots] export-concurrency-limit`/`num-retained`, `[admin.query-engine.rate-limiting]` (`rate = "100/s"`, `capacity = 200`), `[common] rocksdb-low/high-priority-threads`, `[worker.invoker] http2-data-frame-budget = "2 MiB"` (`18-release-notes.md:88-136`). Admin API versions negotiated V2–V5 (`cli/src/clients/admin_client.rs:906` per `05-cli.md:9-11`); protocol versions V1–V7 with V3/V4 yanked (`04-service-protocol.md:53-90`).

## 9. Extensibility Points

- New service/handler type or ingress source: extend `service-protocol/endpoint_manifest_schema.json` (`ServiceType`/`HandlerType`, timeouts, retention, retry policy) and the discovery emitter in the SDK plus `crates/admin` schema registry (`04-service-protocol.md:258-295`, `02-crates.md:29-44`).
- New journal command/notification: add proto messages in `service-protocol/dev/restate/service/protocol.proto` (next `0x0400+N` / `0x8000+N` type id), codec in `crates/types/src/journal*`, applier in partition state machine, and invoker mapping in `crates/invoker-impl/src/lib.rs` (`04-service-protocol.md:216-256`, `02-crates.md:193-208`).
- New Bifrost loglet provider: implement the `loglet` trait beside `local_loglet`/`memory_loglet`/`replicated_loglet` under `crates/bifrost` and register `ProviderKind` in `crates/types/src/config/bifrost.rs` plus chain-extension params (`02-crates.md:87-109`, `02-crates.md:156-178`).
- New node role or subsystem: add role in `crates/node` (`admin`/`ingress`/`worker` wiring), `Options`/`Service`/`Handle`/`Error` component per `docs/dev/rust-guidelines.md:34-50`, and config section under `crates/types/src/config/` (`02-crates.md:197-208`, `07-docs.md:206-216`).
- New SQL introspection table: add `ScanLocalPartition` impl + `PartitionedTableProvider` in `crates/storage-query-datafusion`, regenerate `cargo xtask generate-cli-sql-tables` into `cli/src/commands/sql_tables.rs` (`07-docs.md:109-133`, `05-cli.md:73-79`).
- New CLI command: add module under `cli/src/commands/`, variant in `Command` enum (`cli/src/app.rs:287`), client method on `AdminClientInterface` (`cli/src/clients/admin_interface.rs:1251`), output renderer in `cli/src/ui/` (`05-cli.md:36-66`, `05-cli.md:90-94`).
- New admin REST route: add handler in `crates/admin/src/rest_api/` (e.g. `deployments`, `invocations`, `vqueues`, `subscriptions`), model in `crates/admin-rest-model`, regenerate OpenAPI via `cargo xtask generate-rest-api-doc` (`02-crates.md:45-52`, `02-crates.md:110-138`).
- New benchmark/workload: add subcommand to `tools/pp-bench` (`Generate/Run/Inspect/Extract`), `tools/logserver-bench` (write/mixed modes), or `tools/bifrost-benchpress` (`WriteToRead/AppendLatency`) (`06-tools.md:13-113`).

## 10. Limitations and Gotchas

- **Trim gaps require a snapshot repo or the partition stops.** Expanding a worker without a snapshot repo after `trim_log: true` hits `Partition processor stopped due to a log gap`; recovery needs a restart with snapshot import and LSN convergence (`server/tests/trim_gap_handling.rs:1-120` per `03-server.md:164-171`).
- **Old protocol versions and SDKs are rejected.** v1.6 rejects new invocations on Java/Kotlin <2.0, TypeScript <=1.4, Go <0.16, Python <0.6, Rust <0.4 with `RT0020`; v1.8 additionally requires draining `pinned_service_protocol_version <= 3` and removes protocol v3 entirely (`release-notes/v1.6.0.md:53`, `release-notes/v1.8.0.md:43` per `18-release-notes.md:9-12`, `18-release-notes.md:125-136`).
- **VQueues are always-on since 1.8 with no opt-out.** Flags `experimental-enable-vqueues`, `-migration-skip-completed`, `-invoker-yield`, `-scoped-virtual-objects`, `-protocol-v7`, `-unique-random-seeds` are ignored; `sys_keyed_service_status` is gone (use `sys_locks`), `/cluster-health` 404s, and SQL `SET`/`RESET`/transactions/`PREPARE` fail with `Statement not supported` (`release-notes/v1.8.0.md:61` per `18-release-notes.md:125-136`).
- **Exactly one embedded instance at a time.** `lite/` enforces `RESTATE_RUNNING: Mutex<bool>` returning `Err("Restate already running")`; Unix-socket-only by default unless `enable_tcp`, 512 MiB memory budget unless overridden (`lite/src/lib.rs:294`, `lite/src/lib.rs:310-327` per `12-lite.md:11-13`).
- **Journal-mismatch class of bugs survives upgrades.** `GetLazyStateKeys` persisted as `GetLazyState` yields code `570`; fix is kill-and-reinvoke (plus SDK-shared-core#60 workaround) (`release-notes/v1.6.2.md:27` per `18-release-notes.md:111`).
- **CLI behavior contract is strict.** `--json` forces single-JSON-document stdout with logs on stderr and non-interactive mode; mutating commands require `--dry-run`/`--yes`; environment precedence (arg > `$RESTATE_ENVIRONMENT` > file > `local`) plus `$RESTATE_HOST` expansion surprises multi-profile users (`cli/src/app.rs:206`, `cli/src/cli_env.rs:656` per `05-cli.md:7-10`).

## 11. How It Compares to Alternatives

- Temporal (workflows-as-code, event-sourced histories): Temporal centers on workflow/activity SDKs with a history service; Restate generalizes the durable primitive to any handler (services, virtual objects, workflows, queues, event handlers) with journal+state co-location and a protocol any SDK can implement, at the cost of operating a partitioned RocksDB/Bifrost cluster rather than Temporal's pluggable SQL/Elasticsearch backend.
- Akka (actors, clustering, persistence): Akka offers typed actors, sharding, and persistence with at-least-once tuning; Restate bakes exactly-once invocation delivery, per-key exclusivity, and suspend/resume into the runtime so handler code stays straight-line, but covers fewer actor-ecosystem pieces (no built-in projections/gRPC codegen parity).
- DBOS (durable execution on Postgres): DBOS persists workflow steps in Postgres for operational simplicity; Restate pursues higher-throughput partitioned execution with its own replicated log and RocksDB state plus flow-control/VQueues, trading a single familiar database for a bespoke storage stack that needs snapshot/trim discipline.
- Dapr + workflow engine / Conductor-style orchestrators (sidecar/API orchestration): Dapr abstracts state/pubsub/bindings while orchestration is an add-on; Restate unifies invocation, messaging, timers, and state in one journaled primitive with SQL introspection, at the cost of requiring SDK-ported services rather than polyglot sidecars.

Positioning: Restate is the durable-execution substrate for service developers who want exactly-once handlers, virtual objects, and workflows from one runtime and are willing to run its Rust/RocksDB/Bifrost cluster, rather than a workflow-only SaaS or a database-backed library.

## Appendix: Selected Code Snippets

1. Bifrost batch threshold and append API (`02-crates.md:170-178`, `08-crates.md:8865`, `08-crates.md:8918`):

```rust
pub const SMALL_BATCH_THRESHOLD_COUNT: usize = 4;
```

```rust
pub async fn append_to_bifrost<T>(bifrost: &Bifrost, envelope: Arc<T>) -> Result<(LogId, Lsn), AppendError>
```

Range: `crates/bifrost/src/lib.rs` exports + threshold const (chunk lines `08-crates.md:8865`, `08-crates.md:8918`).

2. Cluster-controller leader rule and scheduler shape (`02-crates.md:60-86`, `08-crates.md:744`, `08-crates.md:1043`):

```rust
// A Cluster Controller is a leader if the node holds the smallest PlainNodeID
```

```rust
pub struct Scheduler<T> {
    metadata_writer: MetadataWriter,
    networking: Networking<T>,
    partitions: HashMap<PartitionId, PartitionState>,
    replica_set_states: PartitionReplicaSetStates,
    cluster_state: ClusterState,
}
```

Range: `crates/admin/src/cluster_controller/service.rs` + `service/scheduler.rs` (`08-crates.md:744`, `08-crates.md:1043`).

3. Service-protocol suspension combinator tree (`04-service-protocol.md:122-138`, `protocol.proto:184-215`):

```proto
message Future {
  repeated uint32 waiting_completions = 1;
  repeated uint32 waiting_signals = 2;
  repeated string waiting_named_signals = 3;
  repeated Future nested_futures = 4;
  CombinatorType combinator_type = 5;
}
// Type: 0x0000 + 1
// Implementations MUST send this message when suspending an invocation.
message SuspensionMessage {
  reserved 1, 2, 3;
  Future awaiting_on = 4;
}
```

Range: `service-protocol/dev/restate/service/protocol.proto:184-215`.

4. Embedded lite defaults (`12-lite.md:143-186`, `lite/src/lib.rs:310-438`):

```rust
#[derive(Debug)]
pub struct Options {
    pub use_random_ports: bool,
    pub enable_tcp: bool,
    pub memory_budget: NonZero<usize>,
    pub data_dir: Option<PathBuf>,
}
```

Range: `lite/src/lib.rs:310-327` (defaults: `memory_budget = 512 MiB`, `use_random_ports = false`, `enable_tcp = false`, `data_dir = None`).
