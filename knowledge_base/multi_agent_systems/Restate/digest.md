> [[index|Wiki]] | [[summary|Summary]]

# restatedev/restate — Digest

## 1. [[wiki/01-overview|Overview]]
**In one sentence:** Restate is a distributed durable-execution platform that provides resilient building blocks for agents, workflows, orchestration, event processing, and async tasks.

- Restate is described as "the simplest way to build resilient applications" (`README.md:25`) and "Building resilient applications made easy!" (`README.md:15`).
- Restate provides "a distributed durable version of your everyday building blocks" for Durable AI Agents, Workflows-as-Code, Microservice Orchestration, Event Processing, Async Tasks, and stateful actors/state machines (`README.md:27`, `01-overview.md:29-34`).
- The entry path is the Quickstart ("up and running within 2 minutes") plus the Tour of Restate for the most important features (`01-overview.md:40-41`).
- Five SDKs are supported: TypeScript, Java and Kotlin, Python, Go, and Rust (`01-overview.md:49-53`).
- Pre-built server and CLI binaries are offered for MacOS and Linux, with Homebrew, npx, npm, Docker, and release-page installs (`01-overview.md:59-60`, `01-overview.md:67-102`).
- Six core primitives are Reliable Execution, Reliable Communication, Durable Promises and Timers, Consistent State, Suspending User Code, and Observability & Introspection (`01-overview.md:116-125`).
- Restate follows Semantic Versioning with automatic data migration on `x.y` to `x.(y+1)` upgrades, plus per-SDK version matrices (`01-overview.md:131-141`).

## 2. [[wiki/02-crates|Crates]]
**In one sentence:** `crates/` is the core Rust workspace (1092 source files) implementing the runtime, durable log, invocation/worker, storage, ingress, and admin layers.

- `crates/` contains 1092 source files forming the core Rust workspace (`08-crates.md:5`).
- `restate-admin` exposes the Admin REST/gRPC control plane with `serve-web-ui`, `metadata-api`, and `all-metadata-providers` feature flags (`08-crates.md:24`, `08-crates.md:36`).
- The cluster controller elects as leader the alive admin node holding the smallest `PlainNodeId` and drives partition placement through `Scheduler` (`08-crates.md:744`, `08-crates.md:1051`).
- `Bifrost` is the durable-log abstraction with `local-loglet`, `memory`, and `replicated-loglet` providers plus `Appender`/`BackgroundAppender` APIs (`08-crates.md:8865`, `08-crates.md:8918`).
- `restate-core` provides `TaskCenter`, `Metadata`/`MetadataWriter`/`MetadataManager`, networking, and partitions routing (`08-crates.md:28468`, `08-crates.md:28523`).
- `restate-types` holds shared core types for identifiers, invocation, journals, logs, nodes config, partition tables, and per-subsystem `config/` modules (`08-crates.md:135658`, `08-crates.md:135671`).
- `restate-worker` runs partition processors gated behind the `expose-internals` feature and wired by `crates/node` roles (`08-crates.md:166418`, `08-crates.md:71403`).

## 3. [[wiki/03-server|Server]]
**In one sentence:** The `server/` crate is the `restate-server` binary bootstrap that parses CLI/config, initializes tracing, TaskCenter, RocksDB, telemetry and signals, then creates and starts a `restate-node::Node`.

- The crate is named `restate-server` with `publish = false` and binary entry `server/src/main.rs` plus build script `server/build.rs` (`server/Cargo.toml:1-12`).
- Default Cargo features are `no-trace-logging` and `kafka-oidc`, with opt-in `console`, `options_schema`, `memory-loglet`, and `metadata-api` (`server/Cargo.toml:25-42`).
- `build.rs` emits Cargo build metadata and git metadata (branch, commit date/timestamp, SHA) via `vergen-gitcl` (`server/build.rs:1-20`).
- `build_info.rs` exposes `RESTATE_SERVER_VERSION`, build date/time, commit SHA/date/branch, target triple, `build_info()` and `is_debug()`, plus async `check_if_latest_version()` against GitHub releases (`server/src/build_info.rs:1-40`).
- `RestateArguments` CLI defines `--config-file`/`RESTATE_CONFIG`, `--dump-config`, `--production`, `--no-logo`, flattened `CommonOptionCliOverride`, and `--metadata-migration-mode` (`server/src/main.rs:60-93`).
- `main()` starts `ClockUpkeep`, installs the `aws_lc_rs` rustls provider, loads config via `ConfigLoaderBuilder` (env + path + CLI override + migration mode), installs Prometheus, raises fd limits, creates data dir, builds `TaskCenter`, binds `AddressBook` ports early, spawns latest-release check, sets panic hook, inits `RocksDbManager`, starts config watcher and `Telemetry`, then creates `Node` and spawns `node.start()` with a SIGINT/SIGTERM + config-update + SIGHUP/SIGUSR1/SIGUSR2 select loop (`server/src/main.rs:97-305`).
- `signal.rs` handles `SIGINT`/`SIGTERM` shutdown, `SIGUSR1` config dump to stderr, `SIGHUP` RocksDB flush+compaction, and `SIGUSR2` Tokio task dump via `TaskCenter::dump_tasks` (`server/src/signal.rs:1-107`).
- `telemetry.rs` sends a daily GET to `https://restate.gateway.scarf.sh/restate-server/` with `target`, `version`, `debug`, `uptime`, `session` unless `common.disable_telemetry`, using `HttpClient` from worker invoker options (`server/src/telemetry.rs:1-40`).

## 4. [[wiki/04-service-protocol|Service-protocol]]
**In one sentence:** The `service-protocol/` component is the versioned SDK contract defining the Restate invocation protocol (protobuf frames) and the endpoint discovery manifest (JSON schema).

- Defines the runtime↔SDK invocation protocol in `dev/restate/service/protocol.proto`, with `ServiceProtocolVersion` V1–V7 and yanked V3/V4 (`service-protocol/dev/restate/service/protocol.proto:92`).
- Opens every invocation with `StartMessage` carrying invocation `id`, `debug_id`, `known_entries`, `state_map`/`partial_state`, key, retry counters, `random_seed`, and V7 `scope`/`limit_key`/`idempotency_key` (`service-protocol/dev/restate/service/protocol.proto:129`).
- Models suspension as a `Future` combinator tree (`FIRST_COMPLETED`, `ALL_COMPLETED`, `FIRST_SUCCEEDED_OR_ALL_FAILED`, `ALL_SUCCEEDED_OR_FIRST_FAILED`) sent via `SuspensionMessage.awaiting_on` and `AwaitingOnMessage` (`service-protocol/dev/restate/service/protocol.proto:184`).
- Controls failure handling with `ErrorMessage` (HTTP `code`, `message`, `stacktrace`, `related_command_*`, `next_retry_delay`) plus `ErrorBehavior` `RETRY=0`/`PAUSE=1`/`FAIL=2` (`service-protocol/dev/restate/service/protocol.proto:233`).
- Journals work as commands vs notifications (`NotificationTemplate` with `completion_id`/`signal_id`/`signal_name` and `void`/`value`/`failure`/`invocation_id`/`state_keys`), including `InputCommandMessage`/`OutputCommandMessage` and `GetLazyStateCommandMessage`/`SetStateCommandMessage` (`service-protocol/dev/restate/service/protocol.proto:352`).
- Versions service discovery separately via `ServiceDiscoveryProtocolVersion` V1–V5 in `dev/restate/service/discovery.proto`, and preserves the superseded V6 suspension shape in `dev/restate/service/legacy.proto` (`service-protocol/dev/restate/service/discovery.proto:26`).
- Describes deployable endpoints in `endpoint_manifest_schema.json` ("Restate endpoint manifest v5") with `protocolMode`, `min/maxProtocolVersion`, `lambdaCompression`, service/handler types, payload schemas, timeouts, retention, lazy-state, privacy, retry policy, and metadata (`service-protocol/endpoint_manifest_schema.json:443`).

## 5. [[wiki/05-cli|CLI]]
**In one sentence:** The `cli/` component is the `restate` command-line client that manages and inspects a Restate server (deployments, services, invocations, state, SQL introspection, rules, vqueues, Kafka, cloud) over the admin API.

- The crate is named `restate-cli` with binary `restate` (`default-run = "restate"`) and feature flags `dev-cmd`, `cloud`, `no-trace-logging` (cli/Cargo.toml:10, cli/Cargo.toml:20, cli/Cargo.toml:29).
- The root `CliApp` parser uses `infer_subcommands = true`, flattens `CommonOpts`/`GlobalOpts`, and dispatches the `Command` enum covering `dev`, `whoami`, `services`, `deployments`, `invocations`, `vqueues`, `rules`, `sql`, `state`, `config`, `cloud`, `lambda` (cli/src/app.rs:193, cli/src/app.rs:196, cli/src/app.rs:287).
- Agent/script contract is explicit in the root help: `--json` yields a single JSON document on stdout with logs on stderr, mutating commands accept `--dry-run`/`--yes`, and non-interactive mode is forced by `--json`, `--non-interactive`, non-terminal stdin, or `$CI` (cli/src/app.rs:206, cli/src/app.rs:210).
- Environment resolution has a fixed precedence: `--environment` argument, then `$RESTATE_ENVIRONMENT`, then the `environment` file, then the `local` profile; env vars `$RESTATE_ADMIN_URL`, `$RESTATE_AUTH_TOKEN`, `$RESTATE_HOST`, `$RESTATE_INGRESS_URL` override the config file (cli/src/cli_env.rs:656, cli/src/cli_env.rs:703).
- `AdminClient` negotiates the admin API version at connect time, supporting `MIN_ADMIN_API_VERSION = V2` through `MAX_ADMIN_API_VERSION = V5` and building versioned URLs (`v2`…`v5` path prefixes) via `versioned_url`/`choose_api_version` (cli/src/clients/admin_client.rs:906, cli/src/clients/admin_client.rs:1072, cli/src/clients/admin_client.rs:1100).
- SQL introspection goes through `DataFusionHttpClient` (`run_json_query`, `run_arrow_query`, `run_count_agg_query`, `check_columns_exists`) POSTing `SqlQueryRequest { query }` to the versioned `query` endpoint (cli/src/clients/datafusion_http_client.rs:2837, cli/src/clients/datafusion_http_client.rs:2881, cli/src/clients/datafusion_http_client.rs:2955).
- Failures are classified by `ErrorKind` (`NotFound`, `BadInput`, `Auth`, `Network`, `Server`, `ConfirmationRequired`, `Aborted`, `Generic`) each mapping to a process exit code, rendered by `report_error` with per-command next steps (cli/src/error.rs:14642, cli/src/error_report.rs:15000).
- The chunk truncates 14 sections, so their full contents are not covered here: `cli_env.rs` tests, `admin_client.rs` tests, `admin_interface.rs` tail, `datafusion_helpers/v2.rs` tail, `cloud/postlogin.html`, `deployments/register.rs` tail, `commands/examples.rs` tail, `invocations/journal.rs` tail, `services/config/view.rs` tail, `services/status/detailed_status.rs`, `sql_tables.rs`, `error.rs` tail, `ui/fmt.rs`, `ui/invocations.rs` (07-cli.md:866, 07-cli.md:1213, 07-cli.md:1578, 07-cli.md:2775, 07-cli.md:5094, 07-cli.md:6185, 07-cli.md:6926, 07-cli.md:7587, 07-cli.md:11212, 07-cli.md:12101, 07-cli.md:12469, 07-cli.md:14964, 07-cli.md:15907, 07-cli.md:16224).

## 6. [[wiki/06-tools|Tools]]
**In one sentence:** `tools/` collects the offline admin, diagnostic, load-benchmark and developer-codegen binaries that operate on Restate's log, storage and protocol layers without running a full cluster.

- `bifrost-benchpress` benchmarks Bifrost loglet append and write-to-read paths with two subcommands, `WriteToRead` and `AppendLatency`, driven by clap `Arguments`/`Command` (tools/bifrost-benchpress/src/lib.rs:17, tools/bifrost-benchpress/src/lib.rs:27).
- `logserver-bench` drives the `LogletWorker -> LogStoreWriter -> WriteBatch -> RocksDB` pipeline via `ServiceMessage::fake_rpc()`, bypassing networking, with `write-throughput`, `mixed-workload` and `generate-payload` modes (tools/logserver-bench/README.md:5, tools/logserver-bench/src/lib.rs:28).
- `pp-bench` replays `StateMachine::apply()` directly against a RocksDB `PartitionStore` in follower mode (`is_leader: false`) on a single-threaded `LocalRuntime`, with `generate`/`extract`/`run`/`inspect` subcommands (tools/pp-bench/README.md:5, tools/pp-bench/src/lib.rs:62).
- `mock-service-endpoint` is a minimal Counter virtual-object (`get`/`add`) speaking service-protocol V5 over HTTP/2, used for manual/exploratory testing (tools/mock-service-endpoint/src/handler.rs:15, tools/mock-service-endpoint/src/listener.rs:25).
- `restate-doctor` inspects offline or secondary-mode RocksDB `db/` and `log-server/` databases via `partition-store`, `log-server`, `partition-table`, `id` and `snapshot` subcommands (tools/restate-doctor/src/app.rs:32, tools/restate-doctor/src/app.rs:51).
- `restatectl` administers live clusters over the node-to-node fabric (default port 5122) with `provision`, `status`, `nodes`, `partitions`, `logs`, `metadata`, `replicated-loglet`, `sql` and `storage` groups (tools/restatectl/src/app.rs:17, tools/restatectl/src/app.rs:45).
- `service-protocol-wireshark-dissector` (cdylib + `dissector.lua`) and `xtask` codegen tasks plus `scripts/check-license-headers` round out developer tooling (tools/service-protocol-wireshark-dissector/Cargo.toml:10, tools/xtask/src/main.rs:195, tools/scripts/check-license-headers:16).

## 7. [[wiki/07-docs|Docs]]
**In one sentence:** The `docs/` component is the developer-documentation tree (`docs/dev/`) covering build/CI, local development, Rust and bilrost guidelines, the DataFusion query engine, debugging/profiling, and the release and release-testing processes.

- `docs/dev/README.md` defines the directory as "documentation relevant for Restate developers" with a table of contents linking development, local-development, Rust, debug, release, release-testing, and bilrost-migration guides (`docs/dev/README.md:1-12`).
- `bilrost-migration-guidelines.md` prescribes bilrost-friendly network/storage types, Rule #1 banning `u128` in favor of `::restate_encoding::U128`, and `BilrostAs`/newtype workarounds for incompatible or foreign types (`docs/dev/bilrost-migration-guidelines.md:3-8`, `docs/dev/bilrost-migration-guidelines.md:17-21`, `docs/dev/bilrost-migration-guidelines.md:232-258`).
- `build-and-ci.md` documents the full build/distribution matrix (multi-arch Docker images, MUSL/macOS binaries, Helm chart, GitHub Releases, GHCR/Docker Hub, Homebrew tap, npm, Helm OCI) and the sync set `Cargo.toml` / `rust-toolchain.toml` / `.cargo/config.toml` / hakari / nextest / deny / clippy (`docs/dev/build-and-ci.md:8-11`, `docs/dev/build-and-ci.md:19-31`).
- `datafusion.md` describes a two-tier DataFusion SQL engine over internal state, exposed via the admin `/query` endpoint and used by `restate sql` and the Web UI, where the admin node plans/aggregates and workers only scan RocksDB plus post-scan filters (`docs/dev/datafusion.md:1-11`, `docs/dev/datafusion.md:17-46`).
- `local-development.md` pins required native deps (Clang, CMake, OpenSSL, forked RocksDB, protobuf-compiler >= 3.15, optional `just`), `just build --bin restate-server/restate`, `cargo nextest run --workspace`, sccache, Jaeger tracing, and config/OpenAPI doc generation (`docs/dev/local-development.md:6-19`, `docs/dev/local-development.md:46-71`).
- `release.md` plus `release-testing.md` define SemVer versioning, independent runtime/SDK versioning via service-protocol intersection, `release/X.Y` branches, rc/final tagging flows, and the CI/Jepsen/e2e-verification/long-lived-load validation suites with an umbrella "Testing Restate X.Y" issue (`docs/dev/release.md:13-25`, `docs/dev/release-testing.md:11-17`, `docs/dev/release-testing.md:63-69`).
- `rust-guidelines.md` plus `development-guidelines.md` require PR review for non-trivial changes, tests for new changes, rebase-no-merge-commits history, meaningful commit messages, and the `Options`/`Service`/`Handle`/`Error` component shape with `_api`/`_impl` splits and `Handle`-only channel access (`docs/dev/development-guidelines.md:6-19`, `docs/dev/rust-guidelines.md:36-50`).

## 8. [[wiki/08-monitoring|Monitoring]]
**In one sentence:** The monitoring component provides two linked Grafana dashboards backed by Prometheus scrapes of the Restate Server `/metrics` endpoint for cluster health and deep internals troubleshooting.

- Monitoring consists of two Grafana dashboards, `restate-overview.json` (high-level health, resources, throughput) and `restate-internals.json` (Bifrost, Invoker, RocksDB deep-dive), linked for drill-down navigation (monitoring/grafana/README.md:9).
- Restate Server must expose metrics on the `/metrics` endpoint (default port 5122) with Prometheus configured to scrape it, requiring Grafana 9.0+ (tested with 10.x) (monitoring/grafana/README.md:26).
- The Overview dashboard covers Cluster Health & Errors, Resources & Memory, Ingress Traffic, and Processing Pipeline sections (monitoring/grafana/README.md:72).
- The Internals dashboard covers Errors & Diagnostics, Ingress (HTTP & Kafka), Invoker detail, Bifrost log system, Partition Processor, RocksDB, and Metadata Server sections (monitoring/grafana/README.md:79).
- Both dashboards share `datasource`, `cluster`, and `node` template variables, with Internals adding `partition` and `db` filters for per-partition and per-RocksDB selection (monitoring/grafana/README.md:55).
- Cross-dashboard navigation depends on preserving stable UIDs `restate-overview` and `restate-internals`; both dashboards must be imported or links break (monitoring/grafana/README.md:100).
- Some panels only populate conditionally: Kafka metrics need Kafka ingress configured, partition metrics need active partitions, and latency histograms need traffic (monitoring/grafana/README.md:118).

## 9. [[wiki/09-docker|Docker]]
**In one sentence:** The `docker/` component defines multi-stage, multi-arch Docker builds that compile the `restate-server`, `restate` CLI, `restatectl` (and `restate-doctor`) Rust binaries and package them into minimal `debian:trixie-slim` (or Fedora) runtime images.

- The release build (`docker/Dockerfile`) is a multi-stage `planner → base → builder → upload-* → runtime` pipeline that compiles `restate-cli`, `restate-server`, and `restatectl` with `just chef-cook`/`just build` (docker/Dockerfile:14, docker/Dockerfile:62, docker/Dockerfile:72).
- The build is multi-arch via `base-amd64`/`base-arm64` stages selected by `base-$TARGETARCH`, with per-arch sccache ports `4226` (amd64) and `4227` (arm64) (docker/Dockerfile:24, docker/Dockerfile:27, docker/Dockerfile:29).
- Build behaviour is controlled by `ARG`s `UPLOAD_DEBUGINFO=false`, `CARGO_PROFILE=release`, `BUILD_INDIVIDUALLY=false`, and `RESTATE_FEATURES=''` (docker/Dockerfile:11, docker/Dockerfile:53, docker/Dockerfile:55, docker/Dockerfile:56).
- The `upload-false` vs `upload-true` stages (selected by `FROM upload-$UPLOAD_DEBUGINFO`) decide whether debug symbols are discarded or split out with `objcopy`, uploaded to PolarSignals with `parca-debuginfo upload`, and shipped with a `download-restate-debug-symbols.sh` helper (docker/Dockerfile:70, docker/Dockerfile:87, docker/Dockerfile:116).
- Every runtime stage is `debian:trixie-slim`, installs only `jq` and `curl` for health checks, copies `NOTICE`/`LICENSE`, `/etc/ssl`, and the three binaries to `/usr/local/bin`, and sets `ENTRYPOINT ["/usr/local/bin/restate-server"]` (docker/Dockerfile:125, docker/Dockerfile:127, docker/Dockerfile:131, docker/Dockerfile:140).
- `docker/Dockerfile.refresh` rebuilds only the runtime layer from `SOURCE_IMAGE` plus `BASE_IMAGE` to pick up security updates without recompiling binaries (docker/Dockerfile.refresh:20, docker/Dockerfile.refresh:25).
- `docker/tools.Dockerfile` builds a diagnostics image containing `restatectl`, `restate`, and `restate-doctor` plus `iproute2`, `tcpdump`, `procps`, `htop`, `rocksdb-tools` and friends, defaulting to `CMD ["/bin/bash"]` (docker/tools.Dockerfile:40, docker/tools.Dockerfile:51, docker/tools.Dockerfile:63).

## 10. [[wiki/10-charts|Charts]]
**In one sentence:** The `charts/` component packages Restate as a Helm chart (`restate-helm`) that deploys a single-node StatefulSet by default and a 3-node replicated cluster via override values.

- The chart is declared as Helm `apiVersion: v2`, `type: application` named `restate-helm` at version `1.8.0-rc.2` with home/sources pointing at Restate (charts/restate-helm/Chart.yaml:1-8).
- The README documents single-node install via `helm install restate oci://ghcr.io/restatedev/restate-helm` and image selection via `image.tag`, date-suffixed tags, `image.digest`, or alternate `image.repository` (charts/restate-helm/README.md:5-50).
- Default deployment is `replicaCount: 1` as a StatefulSet, with `podManagementPolicy: Parallel` and `RollingUpdate` so multiple pods start together for metadata-cluster availability (charts/restate-helm/values.yaml:1, charts/restate-helm/templates/statefulset.yaml:39-142).
- Image resolution is centralized in `_helpers.tpl` helpers `restate.tag` (`image.tag` → deprecated `version` → `Chart.Version`) and `restate.image` (digest `@sha256:` form takes precedence over `repository:tag`, failing unless digest starts with `sha256:`) (charts/restate-helm/templates/_helpers.tpl:20-40).
- Networking exposes three ports on both the headless cluster Service (`clusterIP: None`, `publishNotReadyAddresses: true`, port `5122/node`) and the load-balancing Service (`9070/admin`, `8080/ingress`, `5122/node`) (charts/restate-helm/templates/service.yaml:12-45).
- Pod identity and clustering use `POD_NAME`/`SERVICE_NAME` field refs plus defaults `nodeName: $(POD_NAME)` and `advertisedAddress: http://$(POD_NAME).$(SERVICE_NAME):5122`, overridable via `.Values.nodeName` and `.Values.advertisedAddress` (charts/restate-helm/values.yaml:39-40, charts/restate-helm/templates/statefulset.yaml:70-90).
- Persistence defaults to a `64Gi` `ReadWriteOnce` `volumeClaimTemplates` entry named `storage` mounted at `/restate-data` (plus `emptyDir` `/tmp`), or an externally supplied claim via `storage.existingClaim`, with `storageClassName` tristate semantics (`null`/value/`"-"`) (charts/restate-helm/values.yaml:66-74, charts/restate-helm/templates/statefulset.yaml:100-159).
- Replicated operation is driven by `replicated-values.yaml` (`replicaCount: 3`, `RESTATE_CLUSTER_NAME=helm-replicated`, metadata address `http://restate-cluster:5122`, `RESTATE_AUTO_PROVISION=false`) plus an explicit manual `restatectl provision --replication 2 --yes` step (charts/restate-helm/replicated-values.yaml:1-13, charts/restate-helm/README.md:71-84).

## 11. [[wiki/11-benchmarks|Benchmarks]]
**In one sentence:** The `benchmarks/` crate spins up a local Restate node plus mock service endpoint and drives `Counter/add` load through Criterion to measure sequential and parallel ingress throughput.

- Defines the non-published `restate-benchmarks` package with `[[bench]]` targets `throughput_parallel` and `throughput_sequential` using `harness = false` (`benchmarks/Cargo.toml:1`, `benchmarks/Cargo.toml:43-49`).
- Documents exactly two benchmarks: `throughput_sequential.rs` ingests `counter.Counter/GetAndAdd` sequentially on the same key and `throughput_parallel.rs` ingests concurrently on random keys (`benchmarks/README.md:5-6`).
- Runs all benches via `cargo bench --package restate-benchmarks` or one bench via `--bench throughput_parallel`, and profiles via external `samply`/`cargo-flamegraph` with Criterion `--profile-time` (`benchmarks/README.md:11-13`, `benchmarks/README.md:23-29`).
- Parallel bench parses `BenchmarkSettings` and reports `Throughput::Elements(num_requests)` with configurable `sample_size` under group `"throughput"/"parallel"` (`benchmarks/benches/throughput_parallel.rs:27-42`, `benchmarks/benches/throughput_parallel.rs:59-66`).
- Parallel load fans out with `FuturesUnordered` up to `num_parallel_requests`, posting `http://localhost:8080/Counter/{counter_name}/add` with body `"10"` and random 8-char `Alphanumeric` keys (`benchmarks/benches/throughput_parallel.rs:73-94`).
- Sequential bench hard-codes `num_requests = 1` and posts `http://localhost:8080/Counter/1/add` in a loop, asserting success (`benchmarks/benches/throughput_sequential.rs:48-55`, `benchmarks/benches/throughput_sequential.rs:62-73`).
- Shared `src/lib.rs` helpers `spawn_restate`, `spawn_mock_service_endpoint`, `discover_deployment`, `restate_configuration`, and `parse_benchmark_settings` set up TaskCenter/Node/RocksDB, deployment discovery, health gating, and env-var tuning (`benchmarks/src/lib.rs:39-97`, `benchmarks/src/lib.rs:99-225`).

## 12. [[wiki/12-lite|Lite]]
**In one sentence:** `lite/` packages a single-node embedded Restate runtime (`restate-lite`) with fixed single-partition local defaults that can be created, inspected, and stopped from in-process Rust code.

- The crate is named `restate-lite` with `description = "Restate Lite"` and `publish = false`, so it is an unpublished internal distribution crate (lite/Cargo.toml:2, lite/Cargo.toml:11, lite/Cargo.toml:18).
- Its default feature `no-trace-logging` caps tracing via `tracing/max_level_trace` and `tracing/release_max_level_debug` (lite/Cargo.toml:25-27).
- `Options` configures embedding with exactly four fields — `use_random_ports: bool`, `enable_tcp: bool`, `memory_budget: NonZero<usize>`, `data_dir: Option<PathBuf>` — defaulting to 512 MiB, no random ports, no TCP, and no data dir (lite/src/lib.rs:311-327).
- `Restate::create(opts: Options)` hard-codes a single-node setup: node name `"embedded"`, `PlainNodeId::new(1)`, roles `Worker | HttpIngress | MetadataServer | Admin`, one partition, replication factor 1, and Bifrost provider `Local` with auto-improvement disabled (lite/src/lib.rs:398, lite/src/lib.rs:415-438).
- `Restate` exposes bound versus advertised addresses through `get_bound_addresses()` over `HttpIngressPort`, `AdminPort`, `FabricPort`, `ControlPort` and `get_advertised_addresses()` gated by `Role::HttpIngress`/`Role::Admin` plus fabric (lite/src/lib.rs:338-396).
- `discover_deployment(url: &str)` registers a service by finding the Unix `AdminPort` bound address and `POST`ing `{"uri": url}` to `http://local/deployments` over a Unix socket with `reqwest` (lite/src/lib.rs:524-548).
- Only one `Restate` instance may run at a time, enforced by the `RESTATE_RUNNING: Mutex<bool>` guard that returns `Err("Restate already running")` and is cleared on RocksDB shutdown (lite/src/lib.rs:294, lite/src/lib.rs:464-467, lite/src/lib.rs:596-602).
- `build_info.rs` exposes version, build, and git constants plus `build_info()` and `is_debug()` helpers, fed by `build.rs` emitting `vergen-gitcl` `Build`, `Cargo`, and `Gitcl` instructions (lite/src/build_info.rs:210-239, lite/build.rs:83-101).

## 13. [[wiki/13-npm|npm]]
**In one sentence:** The `npm/` component packages the prebuilt Restate binaries (`restate`, `restate-server`, `restatectl`) as platform-specific npm distributions fronted by tiny Node.js launcher shims.

- `npm/` ships three user-facing npm wrappers — `@restatedev/restate` (CLI), `@restatedev/restate-server` (server), `@restatedev/restatectl` (admin tools) — each with `bin: lib/index.js` as its entry point (npm/restate/package.json:44, npm/restate-server/package.json:151, npm/restatectl/package.json:273).
- Each wrapper declares four platform `optionalDependencies` (`linux-x64`, `linux-arm64`, `darwin-x64`, `darwin-arm64`) pinned at version `0.5.1` so npm installs only the matching native binary package (npm/restate/package.json:79-84, npm/restate-server/package.json:186-191, npm/restatectl/package.json:309-314).
- Each `src/index.ts` shim resolves its native binary at runtime via `os.arch()` / `os.platform()` and `require.resolve('@restatedev/<pkg>-${op}-${arch}/bin/<exe>')`, throwing `Couldn't find application binary inside node_modules for ${op}-${arch}` when absent (npm/restate/src/index.ts:108-119, npm/restate-server/src/index.ts:215-228, npm/restatectl/src/index.ts:338-351).
- The `restate` and `restatectl` shims forward CLI args synchronously with `spawnSync(getExePath(), args, { stdio: "inherit" })` and exit with `processResult.status ?? 0` (npm/restate/src/index.ts:121-125, npm/restatectl/src/index.ts:353-357).
- The `restate-server` shim instead uses async `spawn(getExePath(), args, { stdio: "inherit" })`, re-exits on child `close`, and forwards `SIGINT`, `SIGTERM`, `SIGUSR1`, `SIGUSR2` to the child unless it already exited (npm/restate-server/src/index.ts:230-248).
- `npm/package.json.tmpl` is the template for the generated per-platform packages, parameterised by `${node_pkg}`, `${node_version}`, `${node_os}`, `${node_arch}` in `name`, `os`, and `cpu` fields (npm/package.json.tmpl:18-36).
- All three packages share identical toolchain settings: TypeScript `target es2016` / `module commonjs` compiled to `outDir lib`, plus `@scarf/scarf ^1.4.0` telemetry with `scarfSettings.skipTraversal: true` (npm/restate/tsconfig.json:134-144, npm/restate/package.json:66-71).
- `npm/.gitignore` excludes `node_modules`, `package-lock.json`, and the compiled `lib` output directory from version control (npm/.gitignore:9-11).

## 14. [[wiki/14-scripts|Scripts]]
**In one sentence:** `scripts/` in this chunk is the `scripts/loadtest-environment/` CDK project that provisions a reproducible AWS EC2 testbed plus reference configs and `wrk` drivers for Restate performance testing.

- The component is scoped to `scripts/loadtest-environment/`, described as a CDK project that “creates reproducible environments for testing Restate performance” requiring an AWS account bootstrapped for CDK and `npm` (`scripts/loadtest-environment/README.md:1`).
- The CDK entrypoint `bin/loadtest-env.ts` defines three instance presets and three EBS presets and instantiates `LoadTestEnvironmentStack` as `restate-ebs-testbed` with `INSTANCE_TYPE_X86_4_VCPU_8GB_RAM` and `EBS_VOLUME_MID` (`scripts/loadtest-environment/bin/loadtest-env.ts:19`).
- `lib/loadtest-environment-stack.ts` extends `cdk.Stack` with props `instanceType: ec2.InstanceType`, `vpcId: string | undefined`, `ebsVolume: ec2.EbsDeviceProps | undefined` and builds SSH `KeyPair`, EC2 `InstanceRole`/`InstanceProfile`, `InvokerRole`, and `AssumeInvokerRolePolicy` (`scripts/loadtest-environment/lib/loadtest-environment-stack.ts:7`).
- The same stack provisions exactly three Restate nodes (`for (let n = 1; n <= 3; n++)`) on Ubuntu 24.04 AMIs with a 200 GiB GP2 root volume, plus a separate `T4G LARGE` Grafana/Prometheus instance that scrapes node-exporter `:9100` and Restate `:5122`/`/metrics` (`scripts/loadtest-environment/lib/loadtest-environment-stack.ts:60`).
- The reference config `config/restate-1.1.0.toml` pins `roles = ["worker", "admin", "metadata-store"]`, `cluster-name = "perftest"`, `bootstrap-num-partitions = 24`, and section blocks `[worker]`, `[admin]`, `[ingress]`, `[bifrost]`, `[metadata-store]`, `[networking]`, `[log-server]` (`scripts/loadtest-environment/config/restate-1.1.0.toml:1`).
- The load drivers are `tests/get.lua` (per-thread `Counter/<key>/get` GET generator) and `run-test-200c-5m.sh` (`wrk -t 8 -c 200 --latency -d5m`) / `run-test-400c-5m.sh` (`wrk -t 16 -c 400 --latency -d5m`) against `http://127.0.0.1:8080` (`scripts/loadtest-environment/tests/get.lua:17`).
- Operations glue is `get-node-info.sh` (reads `cdk-outputs.json` via `jq`, fetches the SSH key with `aws ssm get-parameters`, writes `private-key.pem`/`nodes.txt`) and `package.json` script `deploy: npx cdk deploy --outputs-file cdk-outputs.json --require-approval never` (`scripts/loadtest-environment/get-node-info.sh:16`).

## 15. [[wiki/15-util|Util]]
**In one sentence:** `util/` is the shared Rust helper layer providing typed byte counts, durations, compact/interned/validated strings, and dependency-free pseudo-random utilities used across Restate crates.

- `util/bytecount` defines `ByteCount<const CAN_BE_ZERO: bool = true>(u64)` with alias `NonZeroByteCount = ByteCount<false>`, plus `ZERO`, `new`, `saturating_add`/`saturating_mul`, `Add`/`Mul`, cross-zero/non-zero `PartialEq`/`PartialOrd`, `Display` via `ByteSize`, and `FromStr`/`From` conversions (`util/bytecount/src/lib.rs:212`).
- `ByteCount` serializes as a human-readable string when `serializer.is_human_readable()` and as a raw `u64` otherwise, deserializing via `ByteCountVisitor` with `visit_i64`/`visit_u64`/`visit_str` and zero-rejection when `CAN_BE_ZERO` is false, plus `SerializeAs`/`DeserializeAs` impls for `u64`, `usize`, `NonZeroUsize`, and `NonZeroU64` (`util/bytecount/src/serde.rs:499`).
- `ByteCount` has JSON-schema names `HumanBytes` and `NonZeroHumanBytes` with pattern `^\d+(\.\d+)? ?[KMG]B$`, and bilrost proxied encodings with `type Proxy = u64` via `encode_proxy`/`decode_proxy` delegated to `Varint` and `Fixed` for both `ByteCount<true>` and `ByteCount<false>` (`util/bytecount/src/schema.rs:431`).
- `util/random` is a dependency-free thread-local xorshift* generator seeded from a process-wide `AtomicUsize` counter hashed with `DefaultHasher`, exposing `pseudo_random() -> u64` and `psuedo_shuffle<T>(slice: &mut [T])` (Fisher–Yates via `gen_index`), explicitly not cryptographically secure and not reproducible across threads (`util/random/src/lib.rs:817`).
- `util/string` centers on 24-byte `ReString(Inner)` with `Inner::Inlined(CompactString)` vs `Inner::RefCounted(Arc<str>)`, `INLINE_CAPACITY = size_of::<String>()`, zero-copy `from_static`, `dispatch_str`/`dispatch_compact` promotion rules, and `from_utf8_buf`/`from_utf8_buf_unchecked` paths; `Option<ReString>` is the same size via niche optimization (`util/string/src/string.rs:1938`).
- `Interned<S>` deduplicates long-lived strings in a per-`S` thread-local `RefCell<HashSet<ReString>>` pool via the `Internable` trait, bypassing the pool for short strings (`s.len() <= INLINE_CAPACITY`) and already-owned `Arc<str>`/`ReString`/`'static str` inputs, with `ThreadInterner::try_get_or_intern`/`get_or_intern_unchecked` as the only insert paths (`util/string/src/interned.rs:1008`).
- `RestrictedValue` validates non-empty, `MAX_LEN = 36` bytes, charset `[a-zA-Z0-9_.-]` via a 256-entry const byte table, with `RestrictedValueError::{Empty, Invalid, Utf8Error, TooLong}` and `RestateString`/`FromStr`/`new` constructors; `Duration<const CAN_BE_ZERO>` with `FriendlyDuration`/`NonZeroFriendlyDuration` plus `DurationExt::{friendly, friendly_non_zero, add_jitter(factor: f32), jitter(factor: f32)}` and display styles `Days`/`Seconds`/`Hms`/`Iso8601` complete the layer (`util/string/src/restricted_value.rs:1579`).

## 16. [[wiki/16-workspace-hack|workspace-hack]]
**In one sentence:** The `workspace-hack` crate is a publish-disabled stub package whose generated `Cargo.toml` unifies workspace dependency features via `cargo hakari` to speed up builds.

- The crate is named `restate-workspace-hack` at version `0.0.1` with `edition = "2021"` and `publish = false` (workspace-hack/Cargo.toml:22-29).
- The `Cargo.toml` header states the file is generated by `cargo hakari` and regenerated with `cargo hakari generate` (workspace-hack/Cargo.toml:1-3).
- The managed dependency list sits between `BEGIN HAKARI SECTION` and `END HAKARI SECTION` comments (workspace-hack/Cargo.toml:31-34).
- The unified `[dependencies]` section pins shared crates such as `axum 0.8`, `tonic 0.14`, `arrow 59`, and `clap 4` with explicit feature sets (workspace-hack/Cargo.toml:35-53).
- A duplicate `[build-dependencies]` section mirrors the same unified dependency set for build scripts (workspace-hack/Cargo.toml:176-186).
- `build.rs` is an empty `fn main() {}` stub, present only so Cargo considers the build dependencies (workspace-hack/build.rs:204-205).
- `src/lib.rs` is a stub library file carrying only the license header and a `// This is a stub lib.rs.` comment (workspace-hack/src/lib.rs:221).
- `.gitattributes` marks the generated `Cargo.toml` as `merge=binary -crlf` to avoid conflict markers and CRLF checkouts breaking Cargo/hakari (workspace-hack/.gitattributes:1-4).

## 17. [[wiki/17-top-level-files|Top-level files]]
**In one sentence:** The repository root defines build, lint, supply-chain, release, and agent-workflow defaults through eleven top-level config and instruction files.

- `.dockerignore` excludes build outputs and packaging inputs (`**/target`, `target`, `restate.tar`, `charts`, `docker/Dockerfile`) from Docker build context (`.dockerignore:2-7`).
- `.gitignore` and `.ignore` are identical 32-line exclusion lists covering `/target/`, `/restate-data`, `node_modules`, `.restate`, `*.rs.bk`, `.idea`, tracing artifacts, `.sl`, and agent directories (`.gitignore:1-32`, `.ignore:1-32`).
- `.watchmanconfig` tells Watchman to ignore only the `target` directory via `"ignore_dirs": ["target"]` (`.watchmanconfig:2`).
- `AGENTS.md` and `CLAUDE.md` are identical 85-line agent instructions mandating `cargo nextest run` instead of `cargo test`, evidence-based answers with `file:line` citations, and a fixed Rust style plus pre-commit validation sequence (`AGENTS.md:5`, `AGENTS.md:27`, `CLAUDE.md:5`, `CLAUDE.md:27`).
- `clippy.toml` pins four Clippy lints including `ignore-interior-mutability`, `allow-private-module-inception = true`, `future-size-threshold = 32768`, and `avoid-breaking-exported-api = false` (`clippy.toml:2-8`).
- `deny.toml` configures `cargo-deny` with `advisories`, `licenses`, `bans`, and `sources` sections, denying yanked crates and unknown registries/git sources while allowing only permissive plus MPL-2.0/CDDL-1.0 licenses (`deny.toml:1-8`, `deny.toml:16-44`, `deny.toml:74-105`, `deny.toml:107-117`).
- `buf.yaml`, `dist-workspace.toml`, and `rust-toolchain.toml` pin the service-protocol lint/breaking-change policy (`v2`/`DEFAULT`/`FILE`), the `cargo-dist 0.30.3` release matrix and CI jobs, and the `1.98.1` minimal Rust toolchain with `rustfmt` and `clippy` (`buf.yaml:1-8`, `dist-workspace.toml:7-21`, `rust-toolchain.toml:1-5`).

## 18. [[wiki/18-release-notes|Release-notes]]
**In one sentence:** The `release-notes/` directory documents Restate's user-facing release process and version history through per-change `unreleased/` notes consolidated into per-version `vX.Y.Z.md` files.

- The process requires a per-change file in `unreleased/` named `<issue-number>-<short-description>.md` for significant user-facing changes (`release-notes/README.md:28`).
- Each unreleased note must use `# Release Notes for Issue #<number>: <Title>` plus `What Changed / Why This Matters / Impact on Users / Migration Guidance / Related Issues` sections (`release-notes/README.md:34`).
- At release time all `unreleased/*.md` files are consolidated into one `v<version>.md` with Highlights, TOC, Breaking Changes, Deprecations, New Features, Improvements, Bug Fixes, then the individual files are deleted with `rm release-notes/unreleased/*.md` (`release-notes/README.md:72`).
- Notes are required for breaking, behavioral, new-feature, important bug-fix and deprecation changes, and skipped for internal refactoring, tests, docs-only, minor deps and build changes (`release-notes/README.md:119`).
- v1.6.0 rejected new invocations on deprecated SDKs (Java/Kotlin <2.0, TypeScript <=1.4, Go <0.16, Python <0.6, Rust <0.4) with error `RT0020`, and migrated `worker.invoker.retry-policy` to `[invocation.default-retry-policy]` with new `on-max-attempts` pause default (`release-notes/v1.6.0.md:53`).
- v1.6.1–v1.6.2 were stability patches (offload RocksDB rebalancing to background threads, GC RPC reply tracker, fix `GetLazyStateKeys` journal mismatch, Helm `image.tag`/`image.digest`) (`release-notes/v1.6.1.md:35`, `release-notes/v1.6.2.md:27`).
- v1.7.x introduced flow-control/VQueues, native Google Cloud Run OIDC auth, dynamic Kafka clusters, bounded invoker memory pool, per-database RocksDB budgets, mandatory batch ingestion and graduated snapshot retention, then made VQueues migratable/always-on in v1.8.0 (`release-notes/v1.7.0.md:5`, `release-notes/v1.7.3.md:49`, `release-notes/v1.8.0.md:5`).

## 19. [[wiki/19-github|.github]]
**In one sentence:** The `.github` component defines all CI, Docker, release, and repo-automation workflows for Restate, building and testing Rust, publishing Docker/npm/Homebrew/Helm artifacts, and running scheduled checks.

- The component contains 18 source files: one composite action `.github/actions/install-protoc/action.yml` and 17 workflow files under `.github/workflows/` including `steps/release-build-setup.yml` (`.github/actions/install-protoc/action.yml:1`, `.github/workflows/steps/release-build-setup.yml:1`).
- The composite `install-protoc` action installs `protoc` default version `21.12` for Linux (`linux-x86_64`) and macOS (`osx-x86_64`), exports `PROTOC` and `PROTOC_INCLUDE`, and fails on other OSes (`.github/actions/install-protoc/action.yml:3-7`, `.github/actions/install-protoc/action.yml:24-31`).
- `ci.yml` runs on `pull_request`, `push` to `main`/`release/*`/`release-*`, `workflow_dispatch`, and `workflow_call` with a `plan` input, and fans out to `workspace-hack-check`, `cli-sql-tables-check`, `build-and-test`, `docker`, per-SDK integration jobs, and `e2e` jobs (`.github/workflows/ci.yml:3-17`, `.github/workflows/ci.yml:19-21`).
- `docker.yml` is an explicitly reusable workflow consumed by this repo and external repos (e.g. `restate-operator`), exposing generic inputs (`uploadImageAsTarball`, `platforms`, `parca`, `buildIndividually`, `features`, `profile`, `runnerSize`, `pushToDockerHub`, `cargoPackage`) defaulting to restate-server values (`.github/workflows/docker.yml:1-9`, `.github/workflows/docker.yml:10-55`).
- The `cargo-dist` release pipeline in `release.yml` (autogenerated by dist v0.30.3) runs `plan`, `build-local-artifacts`, `custom-ci`, `custom-docker-build-release`, `build-global-artifacts`, and downstream publish jobs, passing the JSON `plan` between jobs (`.github/workflows/release.yml:1-16`, `.github/workflows/release.yml:49-64`).
- Distribution jobs publish the same build outputs to Docker Hub/GHCR (`docker-push-release.yml`, `docker-build-release.yml`), npm binary plus base packages (`npm.yml`), Homebrew tap (`homebrew.yml` with Scarf URL rewrite, skipping prereleases), macOS notarization (`notarize.yml`), Helm OCI chart (`helm.yml`), and amended GitHub release notes (`release-notes.yml`) (`.github/workflows/docker-push-release.yml:1-11`, `.github/workflows/npm.yml:1-14`, `.github/workflows/homebrew.yml:1-13`, `.github/workflows/notarize.yml:1-11`, `.github/workflows/helm.yml:1-8`, `.github/workflows/release-notes.yml:1-10`).
- Scheduled/maintenance automation runs daily or weekly: `hack-clippy` (`0 0 * * *`), `docker-tools` (`0 2 * * *`), `docker-refresh` (Mondays `0 0 * * 1`), and Jepsen nightly dispatch (`0 0 * * *`), plus gating jobs for CLA signatures, cargo-deny advisories/bans/licenses/sources, and workspace-hack freshness (`.github/workflows/hack-clippy.yml:6-9`, `.github/workflows/docker-tools.yml:10-14`, `.github/workflows/docker-refresh.yml:18-22`, `.github/workflows/jepsen-nightly-dispatch.yml:4-6`, `.github/workflows/cla.yml:1-6`, `.github/workflows/deps.yml:1-15`).
- Truncated in the chunk and not fully verifiable here: `ci.yml` (514 lines, cut after the `e2e-bilrost-schema` job), `docker.yml` (341 lines, cut mid `build-args`), and `release.yml` (454 lines, cut mid `custom-notarize` needs); claims about those tails are omitted (`chunks/04-github.md:434`, `chunks/04-github.md:1369`, `chunks/04-github.md:2185`).

## 20. [[wiki/20-cargo|.cargo]]
**In one sentence:** The `.cargo` component centralizes Cargo build behavior for the Restate workspace via `.cargo/config.toml`, fixing test threading, vergen fallbacks, an `xtask` alias, and global plus per-target `rustflags`.

- The component consists of a single file, `.cargo/config.toml` with 67 lines (`.cargo/config.toml:1`).
- The `[env]` section forces single-threaded tests with `RUST_TEST_THREADS = "1"` (`.cargo/config.toml:2`).
- The `[env]` section sets `VERGEN_DEFAULT_ON_ERROR = "1"` so builds without git metadata (e.g. Sapling checkouts, tarballs) fall back to placeholder `VERGEN_GIT_*` values instead of failing (`.cargo/config.toml:3-5`).
- The `[alias]` section defines `xtask = "run --package xtask --"` as the workspace task-runner shortcut (`.cargo/config.toml:7-8`).
- The `[build]` section sets global `rustflags` including `-C force-unwind-tables`, `--cfg uuid_unstable`, `--cfg tokio_unstable`, and `--cfg zerocopy_inline_always` (`.cargo/config.toml:10-18`).
- Per-target `rustflags` scope `-Ctarget-cpu` to Docker image builds only, because the cargo-dist release pipeline sets `RUSTFLAGS` in `.github/workflows/steps/release-build-setup.yml`, which mutually exclusively overrides config `rustflags` (`.cargo/config.toml:20-32`).
- The `x86_64-unknown-linux-gnu` and `x86_64-unknown-linux-musl` targets use `-Ctarget-cpu=broadwell` for SSE4.2/AVX2, while `aarch64-unknown-linux-gnu` and `aarch64-unknown-linux-musl` use `-Ctarget-cpu=neoverse-n1` for NEON (`.cargo/config.toml:35-38`, `.cargo/config.toml:45-47`, `.cargo/config.toml:55-57`, `.cargo/config.toml:65-66`).
- The `aarch64` targets add `-C force-frame-pointers=yes` for Parca support and the `musl` targets add `-C link-self-contained=yes` for static linking (`.cargo/config.toml:51`, `.cargo/config.toml:61`, `.cargo/config.toml:71-72`).

## 21. [[wiki/21-config|.config]]
**In one sentence:** The `.config/` directory holds tooling defaults for `cargo hakari` dependency unification and `cargo nextest` test timeouts.

- `.config/` contains exactly two tooling configuration files, `hakari.toml` and `nextest.toml`, and no service or runtime code (`.config/hakari.toml:1`, `.config/nextest.toml:1`).
- `hakari.toml` designates `restate-workspace-hack` as the `hakari-package` that centralizes unified workspace dependencies (`.config/hakari.toml:4`).
- `hakari.toml` sets `workspace-hack-line-style = "workspace-dotted"` to control how hakari's output references the workspace hack (`.config/hakari.toml:5`).
- `hakari.toml` pins `dep-format-version = "4"` and `resolver = "2"`, with the format version requiring `cargo-hakari 0.9.22` or above (`.config/hakari.toml:7`, `.config/hakari.toml:8`, `.config/hakari.toml:9`).
- `hakari.toml` declares build `platforms` for `x86_64-unknown-linux-gnu` and `aarch64-apple-darwin`, described as platforms commonly used by developers (`.config/hakari.toml:13`, `.config/hakari.toml:14`, `.config/hakari.toml:15`).
- `hakari.toml` leaves exact-version output disabled via the commented-out `# exact-versions = true` line, keeping the default of semver ranges (`.config/hakari.toml:18`, `.config/hakari.toml:19`).
- `hakari.toml` excludes `service-protocol-wireshark-dissector` from workspace traversal and excludes third-party `tokio` to avoid pulling in `feature="test-util"` by default for non-test builds (`.config/hakari.toml:21`, `.config/hakari.toml:22`, `.config/hakari.toml:24`, `.config/hakari.toml:25`).
- `nextest.toml` sets the default profile's `slow-timeout` to a `period` of `60s` with `terminate-after = 3` (`.config/nextest.toml:1`, `.config/nextest.toml:2`).

## The system in five moves
1. Restate frames resilient applications around durable building blocks and six core primitives (reliable execution/communication, durable promises/timers, consistent state, suspension, observability), with SDKs, server/CLI installs, and SemVer upgrades as the entry path.
2. The Rust core in crates/ implements the runtime fabric — admin control plane and cluster-controller scheduling, Bifrost durable log, TaskCenter/metadata core, shared types/config, and worker/node wiring for partitions, ingress, and storage.
3. Execution is driven by explicit contracts: the versioned service-protocol (invocation frames, suspension futures, error behavior, journal commands/notifications, discovery versions, endpoint manifest) bootstrapped by the restate-server binary and configured through files, env, and CLI overrides.
4. Operators and developers touch the system through CLIs and packaging surfaces — restate CLI over the admin API, restatectl/restate-doctor offline and live admin tools, benchmarks and mock endpoints, Docker multi-arch images, Helm chart StatefulSets, npm shims, lite embedding, and loadtest/CDK drivers — all observed via Prometheus/Grafana dashboards.
5. The repo sustains itself with shared engineering defaults: util types, workspace-hack feature unification, Cargo/build flags, hakari/nextest tooling, lint/supply-chain policy, CI/docker/release automation, dev docs (build, DataFusion SQL, bilrost, profiling), and a per-change release-notes process from v1.6 through v1.8 VQueues and protocol v7.
