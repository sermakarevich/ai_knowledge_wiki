---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: restatedev/restate

### Q1. What is Restate and what are its six core primitives?
> [!tip]- Answer
> Restate is a distributed durable-execution platform described as "the simplest way to build resilient applications," offering durable building blocks for agents, workflows, orchestration, event processing, and async tasks. Its six core primitives are Reliable Execution, Reliable Communication, Durable Promises and Timers, Consistent State, Suspending User Code, and Observability & Introspection. SDKs exist for TypeScript, Java/Kotlin, Python, Go, and Rust, with SemVer upgrades and automatic data migration on minor bumps. See [[wiki/01-overview|Overview]].

### Q2. What does `crates/` implement and what are the roles of Bifrost, restate-core, and restate-types?
> [!tip]- Answer
> `crates/` is the core Rust workspace of about 1092 source files implementing the runtime, durable log, invocation/worker, storage, ingress, and admin layers. Bifrost is the durable-log abstraction with local, memory, and replicated loglet providers, while restate-core provides TaskCenter, metadata management, networking, and partition routing. Shared identifiers, invocation/journal/log types, and per-subsystem config live in restate-types, and restate-worker runs partition processors wired by node roles. See [[wiki/02-crates|Crates]].

### Q3. What does the `restate-server` binary do at startup?
> [!tip]- Answer
> The `server/` crate builds the unpublished `restate-server` binary whose `main()` parses CLI/config, installs the rustls provider, loads layered config, installs Prometheus, raises fd limits, and builds TaskCenter with early port binding. It initializes RocksDB, starts the config watcher and telemetry, then creates a `restate-node::Node` and runs it inside a SIGINT/SIGTERM plus config-update and SIGHUP/SIGUSR1/SIGUSR2 select loop. Build metadata and git info come from `build.rs`/`build_info.rs`, including an async latest-release check against GitHub. See [[wiki/03-server|Server]].

### Q4. How does the service protocol frame invocations, suspension, and failures?
> [!tip]- Answer
> The `service-protocol/` contract defines the runtime↔SDK invocation protocol in protobuf with ServiceProtocolVersion V1–V7 (V3/V4 yanked), opening each invocation with a StartMessage carrying IDs, keys, retry counters, seed, and V7 scope/idempotency fields. Suspension is modeled as a Future combinator tree sent via SuspensionMessage/AwaitingOnMessage, and failures use ErrorMessage plus ErrorBehavior RETRY/PAUSE/FAIL. Journal work splits into commands versus notifications, with service discovery versioned separately (V1–V5) and endpoints described by the v5 manifest JSON schema. See [[wiki/04-service-protocol|Service-protocol]].

### Q5. What can the `restate` CLI manage and how does it talk to the server?
> [!tip]- Answer
> The `restate-cli` binary manages deployments, services, invocations, state, SQL introspection, rules, vqueues, Kafka, and cloud resources over the admin API. It negotiates the admin API version at connect time (V2–V5 with versioned URL prefixes) and runs SQL introspection through a DataFusion HTTP client POSTing to the versioned query endpoint. Its agent-friendly contract emits a single JSON document on stdout with `--json`, supports `--dry-run`/`--yes` for mutations, and resolves environment with fixed CLI-arg/env-var/file precedence. See [[wiki/05-cli|CLI]].

### Q6. Which offline and live admin tools live in `tools/`?
> [!tip]- Answer
> `tools/` collects binaries that operate on the log, storage, and protocol layers without a full cluster, including `restate-doctor` for offline RocksDB inspection, `restatectl` for live cluster admin over the node fabric, and benches (`bifrost-benchpress`, `logserver-bench`, `pp-bench`) plus a mock V5 service endpoint. Developer tooling adds a service-protocol Wireshark dissector, `xtask` codegen tasks, and license-header checks. These tools let operators diagnose storage and log issues directly instead of going through the running cluster. See [[wiki/06-tools|Tools]].

### Q7. What developer guidance lives in `docs/dev/`?
> [!tip]- Answer
> `docs/dev/` documents build/CI matrices, local development prerequisites, Rust and bilrost migration guidelines, the DataFusion query engine, debugging/profiling, and release plus release-testing processes. Key rules include bilrost-friendly type constraints (e.g., banning `u128`), DataFusion planning on the admin node with worker-side RocksDB scans, and SemVer with independent runtime/SDK versioning plus rc/final tagging flows. It is the entry point for contributing to the Rust workspace. See [[wiki/07-docs|Docs]].

### Q8. How is Restate monitored with Grafana and Prometheus?
> [!tip]- Answer
> Monitoring provides two linked Grafana dashboards: `restate-overview.json` for high-level health, resources, and throughput, and `restate-internals.json` for Bifrost, Invoker, and RocksDB deep dives. The server exposes Prometheus metrics on `/metrics` (default port 5122), requiring Grafana 9.0+ with shared datasource/cluster/node variables. Cross-dashboard drill-down depends on stable UIDs, and some panels only populate with Kafka ingress, active partitions, or live traffic. See [[wiki/08-monitoring|Monitoring]].

### Q9. How are Restate's Docker images built and what do they contain?
> [!tip]- Answer
> The release Dockerfile is a multi-stage planner/base/builder/upload/runtime pipeline compiling `restate-cli`, `restate-server`, and `restatectl` with multi-arch amd64/arm64 stages and per-arch sccache ports. Runtime stages are minimal `debian:trixie-slim` images with only `jq`/`curl` plus the binaries and an entrypoint on `restate-server`. Debug symbols are optionally split and uploaded to PolarSignals, and a refresh Dockerfile rebuilds only the runtime layer for security updates. See [[wiki/09-docker|Docker]].

### Q10. Should you run Restate in production with the Helm chart's default single-node values?
> [!tip]- Answer
> No, you should treat the default `replicaCount: 1` StatefulSet as a starting point and override toward the replicated setup for production, since single-node offers no metadata-cluster redundancy. Adopt the documented replicated path (`replicaCount: 3`, named cluster, explicit metadata address, auto-provision off) plus the manual `restatectl provision --replication 2` step, keeping the centralized image-tag/digest helpers and 64Gi storage defaults unless you have reason to change them. This trades a small provisioning step for resilient, rolling-update-safe operation. See [[wiki/10-charts|Charts]].

### Q11. What do the `benchmarks/` Criterion benches measure?
> [!tip]- Answer
> The unpublished `restate-benchmarks` package spins up a local Restate node plus mock service endpoint and drives `Counter/add` ingress load through two benches: sequential `GetAndAdd` on one key and parallel adds on random keys. The parallel bench fans out with `FuturesUnordered` up to a configurable concurrency and reports `Throughput::Elements`, while the sequential bench loops single requests asserting success. Shared helpers handle TaskCenter/Node/RocksDB setup, deployment discovery, and env-var tuning, with profiling via samply or flamegraph. See [[wiki/11-benchmarks|Benchmarks]].

### Q12. What is `restate-lite` and what are its fixed defaults?
> [!tip]- Answer
> `lite/` packages an unpublished embeddable single-node runtime created via `Restate::create(Options)` with fixed local defaults: node name "embedded", single partition, replication factor 1, and the local Bifrost provider. Options expose only random ports, TCP, memory budget (default 512 MiB), and data dir, with bound/advertised address accessors and Unix-socket deployment discovery. Only one instance may run at a time, enforced by a global running guard. See [[wiki/12-lite|Lite]].

### Q13. How does the `npm/` packaging deliver native Restate binaries?
> [!tip]- Answer
> `npm/` ships three wrappers — `@restatedev/restate`, `@restatedev/restate-server`, and `@restatedev/restatectl` — each fronted by a tiny Node launcher that resolves a platform-specific optional dependency (linux/darwin × x64/arm64). The CLI shims forward args synchronously via `spawnSync`, while the server shim spawns asynchronously and forwards SIGINT/SIGTERM/SIGUSR1/SIGUSR2 to the child. All share the same TypeScript build settings and Scarf telemetry configuration. See [[wiki/13-npm|npm]].

### Q14. What does the `loadtest-environment` CDK project provision?
> [!tip]- Answer
> `scripts/loadtest-environment/` is a CDK project creating reproducible AWS EC2 performance testbeds with three Restate nodes on Ubuntu plus a separate Grafana/Prometheus instance scraping node-exporter and `/metrics`. It defines instance and EBS presets, provisions keys, roles, and a reference multi-partition config, and drives load with `wrk` scripts and Lua generators against ingress. Glue scripts fetch SSH keys and node info from CDK outputs for test runs. See [[wiki/14-scripts|Scripts]].

### Q15. What shared helpers does `util/` provide to the Rust crates?
> [!tip]- Answer
> `util/` is the shared helper layer with typed `ByteCount`/`NonZeroByteCount` (human-readable serde, JSON-schema names, bilrost proxy encodings), `Duration` with friendly display styles and jitter helpers, and compact/interned/validated strings. `ReString` inlines short strings versus `Arc<str>` sharing, `Interned` deduplicates long-lived strings in thread-local pools, and `RestrictedValue` validates charset and length. A dependency-free xorshift generator supplies explicitly non-cryptographic pseudo-randomness and shuffling. See [[wiki/15-util|Util]].

### Q16. What is the purpose of the `workspace-hack` crate?
> [!tip]- Answer
> `restate-workspace-hack` is an unpublished stub package whose generated Cargo.toml unifies workspace dependency features via `cargo hakari` to speed up builds. Its managed sections pin shared crates (e.g., axum, tonic, arrow, clap) in both `[dependencies]` and mirrored `[build-dependencies]`, with an empty `build.rs` and stub `lib.rs`. The generated manifest is marked merge-binary to avoid conflicts breaking Cargo or hakari. See [[wiki/16-workspace-hack|workspace-hack]].

### Q17. Which top-level files govern builds, lint, supply chain, and agent workflow?
> [!tip]- Answer
> Eleven root files set defaults: Docker/Watchman/git ignores, identical `AGENTS.md`/`CLAUDE.md` agent instructions mandating `cargo nextest` and evidence-based answers with file citations, plus `clippy.toml` lint pins and `deny.toml` cargo-deny policy. Protocol lint, the cargo-dist release matrix, and the minimal Rust toolchain with rustfmt/clippy are pinned in `buf.yaml`, `dist-workspace.toml`, and `rust-toolchain.toml`. Together they define the repo's build, quality, and automation baseline. See [[wiki/17-top-level-files|Top-level files]].

### Q18. How does the release-notes process work and what landed in v1.6–v1.8?
> [!tip]- Answer
> Contributors add per-change files under `unreleased/` named `<issue>-<description>.md` with What Changed/Why/Impact/Migration sections, consolidated at release into one `vX.Y.Z.md` and then deleted. Notes are required for breaking, behavioral, feature, important fix, and deprecation changes but skipped for refactors, tests, and docs-only work. Recent history includes v1.6 SDK minimums with `RT0020` rejections, v1.6.x stability patches, and v1.7–v1.8 flow-control/VQueues, Cloud Run OIDC, and protocol v7 changes. See [[wiki/18-release-notes|Release-notes]].

### Q19. What CI, release, and maintenance automation lives in `.github/`?
> [!tip]- Answer
> `.github/` holds a protoc-install composite action plus workflows for CI fan-out (build/test, Docker, per-SDK integration, e2e), reusable Docker builds, and the cargo-dist release pipeline publishing to Docker Hub/GHCR, npm, Homebrew, macOS notarization, Helm OCI, and amended release notes. Scheduled jobs run clippy freshness, tools-image builds, Docker refreshes, and Jepsen nightly dispatch, alongside CLA and cargo-deny gating. It is the repo's full build-to-publish automation surface. See [[wiki/19-github|.github]].

### Q20. What build and test-runner defaults do `.cargo/config.toml` and `.config/` set?
> [!tip]- Answer
> `.cargo/config.toml` forces single-threaded tests, vergen git-metadata fallbacks for sourceless checkouts, an `xtask` alias, global unwind/cfg rustflags, and per-target CPU tuning (broadwell/neoverse-n1) with frame pointers and static musl linking. Complementing it, `.config/` holds only `hakari.toml`, designating the workspace-hack package with its platforms and exclusions, and `nextest.toml`, setting a 60s slow-timeout with terminate-after 3. Together they make local, Docker, and CI builds behave consistently. See [[wiki/20-cargo|.cargo]] and [[wiki/21-config|.config]].
