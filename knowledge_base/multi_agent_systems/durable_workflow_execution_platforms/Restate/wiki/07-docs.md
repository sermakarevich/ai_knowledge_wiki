> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs
**In one sentence:** The `docs/` component is the developer-documentation tree (`docs/dev/`) covering build/CI, local development, Rust and bilrost guidelines, the DataFusion query engine, debugging/profiling, and the release and release-testing processes.
## Key points
- `docs/dev/README.md` defines the directory as "documentation relevant for Restate developers" with a table of contents linking development, local-development, Rust, debug, release, release-testing, and bilrost-migration guides (`docs/dev/README.md:1-12`).
- `bilrost-migration-guidelines.md` prescribes bilrost-friendly network/storage types, Rule #1 banning `u128` in favor of `::restate_encoding::U128`, and `BilrostAs`/newtype workarounds for incompatible or foreign types (`docs/dev/bilrost-migration-guidelines.md:3-8`, `docs/dev/bilrost-migration-guidelines.md:17-21`, `docs/dev/bilrost-migration-guidelines.md:232-258`).
- `build-and-ci.md` documents the full build/distribution matrix (multi-arch Docker images, MUSL/macOS binaries, Helm chart, GitHub Releases, GHCR/Docker Hub, Homebrew tap, npm, Helm OCI) and the sync set `Cargo.toml` / `rust-toolchain.toml` / `.cargo/config.toml` / hakari / nextest / deny / clippy (`docs/dev/build-and-ci.md:8-11`, `docs/dev/build-and-ci.md:19-31`).
- `datafusion.md` describes a two-tier DataFusion SQL engine over internal state, exposed via the admin `/query` endpoint and used by `restate sql` and the Web UI, where the admin node plans/aggregates and workers only scan RocksDB plus post-scan filters (`docs/dev/datafusion.md:1-11`, `docs/dev/datafusion.md:17-46`).
- `local-development.md` pins required native deps (Clang, CMake, OpenSSL, forked RocksDB, protobuf-compiler >= 3.15, optional `just`), `just build --bin restate-server/restate`, `cargo nextest run --workspace`, sccache, Jaeger tracing, and config/OpenAPI doc generation (`docs/dev/local-development.md:6-19`, `docs/dev/local-development.md:46-71`).
- `release.md` plus `release-testing.md` define SemVer versioning, independent runtime/SDK versioning via service-protocol intersection, `release/X.Y` branches, rc/final tagging flows, and the CI/Jepsen/e2e-verification/long-lived-load validation suites with an umbrella "Testing Restate X.Y" issue (`docs/dev/release.md:13-25`, `docs/dev/release-testing.md:11-17`, `docs/dev/release-testing.md:63-69`).
- `rust-guidelines.md` plus `development-guidelines.md` require PR review for non-trivial changes, tests for new changes, rebase-no-merge-commits history, meaningful commit messages, and the `Options`/`Service`/`Handle`/`Error` component shape with `_api`/`_impl` splits and `Handle`-only channel access (`docs/dev/development-guidelines.md:6-19`, `docs/dev/rust-guidelines.md:36-50`).
---
## Developer README and table of contents
Directory purpose verbatim (`docs/dev/README.md:1-3`):
> # Developer documentation
> This directory contains documentation relevant for Restate developers.
Contents mapping (`docs/dev/README.md:5-12`):

| Guide | What it contains |
|---|---|
| `development-guidelines.md` | guidelines for the development in this repository |
| `local-development.md` | recommendations for how to set up the local development environment |
| `rust-guidelines.md` | guidelines for coding Rust |
| `debug.md` | some tips for debugging the runtime |
| `release.md` | explanation for how to release the runtime |
| `release-testing.md` | release testing checklist and process for testing before a major/minor release |
| `bilrost-migration-guidelines` | guidelines on how to create bilrost messages and how to migrate current serde messages to bilrost without breaking compatibility |

## Bilrost migration guidelines
Objective verbatim (`docs/dev/bilrost-migration-guidelines.md:1-5`):
> Over the course of integrating bilrost into our project—particularly for network serialization and storage encoding—we've developed a few guidelines to streamline its usage. Our primary objective has been to adopt bilrost in a way that preserves compatibility with existing serde-based structures.
> To avoid the overhead of maintaining parallel DTOs, we recommend designing new structures to be bilrost-friendly from the start.

Supported-types rule (`docs/dev/bilrost-migration-guidelines.md:6-10`):
> Luckily bilrost supports a wide range of built-in types and 3rd party types as well (for example `ByteString`, `Bytes`, and more) **but** it lacks support for something native like `u128` (same as protobuf btw).
> *Rule #1*: Avoid using u128 for network/storage types, If you must, use our `::restate_encoding::U128` type.
> *Note*: All Ulid based types in restate repo already can be used in bilrost Messages with no issues. They leverage on `U128` and `BilrostAs` to serialize itself.

Numeric (slim) enums (`docs/dev/bilrost-migration-guidelines.md:26-48`):
```rust
#[derive(PartialEq, Eq, bilrost::Enumeration)]
enum MySlimEnum {
    Unknown = 0,
    FirstVariant = 1,
    SecondVariant = 2,
}
```
- Enum variants must be assigned tags via `=` or `#[bilrost(<tag>)]` (`docs/dev/bilrost-migration-guidelines.md:50`).
- Enum must have an empty state of value `0`, otherwise the field must be `Option<MySlimEnum>` (`docs/dev/bilrost-migration-guidelines.md:51-67`).

Fat enums / `Oneof` (`docs/dev/bilrost-migration-guidelines.md:104-146`):
```rust
#[derive(bilrost::Oneof)]
enum MyFatEnum {
    Unknown,
    #[bilrost(2)]
    FirstVariant(u64),
    #[bilrost(3)]
    SecondVariant((u64, u64)),
    #[bilrost(4)]
    ThirdVariant { name: String },
    #[bilrost(tag=5, message)]
    FourthVariant { name: String, age: u32 },
}
```
- Must derive `bilrost::Oneof`; exactly one untagged empty variant at the top as empty state; every other variant carries exactly one value, multi-value variants need `message` (`docs/dev/bilrost-migration-guidelines.md:108-112`).
- Plain use requires flattened `#[bilrost(oneof(2, 3, 4))]` with tags unique in the container message, which blocks reuse when tag `2` is taken (`docs/dev/bilrost-migration-guidelines.md:150-184`).
- Reusable form derives both traits and becomes a normal sub-message field (`docs/dev/bilrost-migration-guidelines.md:186-222`):
```rust
#[derive(bilrost::Oneof, bilrost::Message)]
enum MyFatEnum { Unknown, #[bilrost(2)] FirstVariant { name: String }, #[bilrost(tag=3, message)] SecondVariant { name: String, age: u32 } }
struct MyStruct { #[bilrost(1)] id: String, #[bilrost(2)] fat: MyFatEnum }
```
- *Rule #2*: "If your Fat enums are reusable, they need to be wrapped in a special wrapper that can be used in all container messages." (`docs/dev/bilrost-migration-guidelines.md:227-230`).

Backward compatibility (`docs/dev/bilrost-migration-guidelines.md:232-258`): serde (flexbuffer/serde) serialization must not change; incompatible enums such as `InputContentType { Any, MimeType(ByteString), MimeTypeAndSubtype(ByteString, ByteString) }` and foreign types such as `humantime::Duration` are fixed with the `BilrostAs` macro or a newtype wrapper plus `BilrostAs`, with usage examples in `crates/encoding/tests/bilrost.rs`.

## Build infrastructure and CI (`build-and-ci.md`)
Outputs and channels (`docs/dev/build-and-ci.md:8-18`): multi-arch (`linux/amd64`, `linux/arm64`) `restate-server`/`restate-cli` Docker images, MUSL-linked Linux plus macOS `x86_64`/`aarch64` binaries, Helm chart; distributed via GitHub Releases (with checksums), GHCR (`ghcr.io/restatedev/restate`, `ghcr.io/restatedev/restate-cli`) + Docker Hub (`docker.io/restatedev/restate`), Homebrew `restatedev/homebrew-tap`, npm (`@restatedev/restate`, `@restatedev/restate-server`, `@restatedev/restatectl`), Helm OCI `ghcr.io/restatedev/restate-helm`.

Rust build sync table (`docs/dev/build-and-ci.md:22-31`):

| File | Purpose | Sync requirement |
|---|---|---|
| `Cargo.toml` | workspace members, shared version/edition/rust-version, deps, release profile | `workspace.package.version` on release; `rust-version` matches `rust-toolchain.toml` |
| `rust-toolchain.toml` | pins Rust + rustfmt/clippy | matches dev-tools image Rust version |
| `.cargo/config.toml` | `RUST_TEST_THREADS=1`, `xtask` alias, per-target RUSTFLAGS (unwind, `uuid_unstable`, `tokio_unstable`, frame pointers, static linking) | RUSTFLAGS duplicated in `release-build-setup.yml` |
| `.config/hakari.toml` | workspace-hack generation | see hakari section |
| `.config/nextest.toml` | nextest timeouts | — |
| `deny.toml` | license/advisory/ban/source checks | update on new licenses/Git sources |
| `clippy.toml` | interior-mutability/module-inception lints | — |

Rust-version bump order verbatim: `rust-toolchain.toml` → `workspace.package.rust-version` in `Cargo.toml` → Rust version in dev-tools Dockerfile → release dev-tools image and update pins in `docker/Dockerfile` and `dist-workspace.toml` (`docs/dev/build-and-ci.md:33-37`).

cargo-hakari (`docs/dev/build-and-ci.md:39-65`): solves workspace feature-unification recompiles by generating a `workspace-hack` crate depending on all deps with unified features; maintain with `cargo hakari generate` and `cargo hakari manage-deps`; CI checks `cargo hakari generate --diff`; disable via `cargo hakari disable` before Docker/release builds for cross-compilation safety.

dev-tools image (`docs/dev/build-and-ci.md:67-88`): `ghcr.io/restatedev/dev-tools` used for Docker build stage, cargo-dist MUSL builds, and `just cross-build`; contains Rust toolchain with `x86_64-unknown-linux-musl`, `aarch64-unknown-linux-musl`, `x86_64-unknown-linux-gnu`, `aarch64-unknown-linux-gnu` targets, GCC GNU/MUSL cross toolchains, `just`, `cargo-chef`, `cargo-license`, `cargo-hakari`, `protobuf-compiler`, `sccache`, `buf`, `parca-debuginfo`, plus cross env vars; versioned by tag (e.g. `v1.15.0`), pins updated in `docker/Dockerfile`, `debug.Dockerfile`, `dist-workspace.toml`.

CI (`docs/dev/build-and-ci.md:92-196`): `ci.yml` on PRs, pushes to `main`/`release/*`, called by generated `release.yml` via `local-artifacts-jobs = ["./ci", ...]` in `dist-workspace.toml`; jobs `workspace-hack-check`, `build-and-test` (`just verify`), `docker` (tarball artifact), then SDK-Java/Python/Go/TypeScript/Rust, `e2e` (`restatedev/e2e`), `jepsen` (main, non-fork); experimental `e2e-vqueues`/`e2e-experimental-kafka-ingestion` run `continue-on-error: true`. Docker artifact flow saves OCI tarball `restate.tar` (retention 1 day), SDK `integration.yaml` workflows fetch it cross-workflow with `restateCommit: ${{ github.sha }}`, e2e re-tags to `localhost/restatedev/restate-commit-download:latest` and needs the containerd snapshotter; Jepsen instead pulls the GHCR commit-SHA tag. Reusable `docker.yml` inputs are `uploadImageAsTarball`, `platforms` (default `linux/arm64,linux/amd64`), `parca`, `buildIndividually`, `features`, `pushToDockerHub`, `profile`, `runnerSize` (`16x`/`32x`/`auto`).

Note: this source file was truncated in the chunk after the `sccache` build-optimization line, so macOS signing/notarization, npm/Homebrew/Helm distribution, WarpBuild runners, analytics, and secrets sections are not covered here.

## CLA (`cla.md`)
Restate GmbH CLA grants a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright and patent license over submitted Contributions (code, docs, authorship, modifications/additions via mailing lists, VCS, issue trackers unless marked "Not a Contribution"), with patent retaliation on litigation, authority/original-work/third-party-license representations, "AS IS" disclaimer, third-party submissions marked "Submitted on behalf of a third-party: [name here]", and duty to notify on inaccurate representations (`docs/dev/cla.md:1-49`).

## DataFusion query engine (`datafusion.md`)
Exposed via the admin `/query` endpoint; powers CLI `restate sql` and Web UI introspection of invocations, state, journals (`docs/dev/datafusion.md:5-11`). Key principle verbatim: "The query engine (accumulations, joins, operators) always runs on the admin node. Workers are 'dumb' - they only scan data from RocksDB and apply post-scan filters." (`docs/dev/datafusion.md:44-46`).

Component table (`docs/dev/datafusion.md:48-57`):

| Component | Location | Description |
|---|---|---|
| `QueryContext` | `storage-query-datafusion/src/context.rs` | orchestrator wrapping DataFusion `SessionContext` |
| `PartitionedTableProvider` | `storage-query-datafusion/src/table_providers.rs` | `TableProvider` for partitioned tables |
| `RemoteScannerManager` | `storage-query-datafusion/src/remote_query_scanner_manager.rs` | routes local vs remote scans |
| `RemotePartitionsScanner` | `storage-query-datafusion/src/remote_query_scanner_manager.rs` | per-partition local/remote decision |
| `LocalPartitionsScanner` | `storage-query-datafusion/src/partition_store_scanner.rs` | local RocksDB scans |
| `ScanLocalPartition` | `storage-query-datafusion/src/partition_store_scanner.rs` | per-table scan trait |
| `ScannerTask` | `storage-query-datafusion/src/scanner_task.rs` | server-side remote-scan handler |

Registered SQL tables (`docs/dev/datafusion.md:61-94`): partitioned `sys_invocation_status`, `sys_invocation_state`, `sys_scheduler`, `sys_user_limits`, `sys_locks` (replaces removed `sys_keyed_service_status`), `state`, `sys_journal`, `sys_journal_events`, `sys_inbox`, `sys_promise`, `sys_vqueue_meta`, `sys_vqueue_entry_status`, `sys_vqueues`; non-partitioned `sys_deployment`, `sys_service`, `sys_rules`, `nodes`, `partitions`, `partition_replica_set`, `partition_state`, `logs`; node fan-out `loglet_workers`, `bifrost_read_streams`, `config` (disabled with `disable-config-sql-table`); views `sys_invocation` (joins status+state with computed status) and `logs_tail_segments`.

Query path for `SELECT * FROM sys_invocation_status WHERE id = 'inv_1abc...'` (`docs/dev/datafusion.md:96-184`):
```rust
let statement = state.sql_to_statement(sql, &Dialect::PostgreSQL)?;
let plan = state.statement_to_plan(statement).await?;
let df = self.datafusion_context.execute_logical_plan(plan).await?;
df.execute_stream().await
```
`FirstMatchingPartitionKeyExtractor` (`partition_filter.rs`) extracts keys from `partition_key`, `target_service_key` (hashed), or `id` (embedded key); `physical_partitions_to_logical` (`table_providers.rs`) maps 1:1 below `target_partitions` else round-robins, with `IN` lists becoming single-key ranges for multi-point reads; `RemotePartitionsScanner::scan_partition` branches on `PartitionLocation::Local` (`LocalPartitionsScanner`) vs `Remote { node_id }` (`remote_scan_as_datafusion_stream`); local path gets `PartitionStore` from `PartitionStoreManager`, calls `ScanLocalPartition::for_each_row` (e.g. `for_each_invocation_status_lazy`), deserializes on background storage threads, returns Arrow batches by channel; remote path sends `RemoteQueryScannerOpen` (table, schema, range, predicate, batch size) → `ScannerId`, loops `RemoteQueryScannerNext` (optional `next_predicate`) with server `ScannerTask` post-scan filter + Arrow IPC encode, and auto-closes on drop with a 60-second inactivity timeout plus peer-health disposal. Filters apply at three points: partition pruning pre-scan, remote post-scan filter, DataFusion `FilterExec` (`docs/dev/datafusion.md:182-188`).

Optimizations (`docs/dev/datafusion.md:190-242`): partition pruning on `id`/`target_service_key`/`partition_key`; `IN`-list multi-point RocksDB point lookups; two-query UI/CLI pattern (minimal `SELECT id, modified_at ... ORDER BY modified_at DESC LIMIT 100` then point-read `SELECT * ... WHERE id IN (...)`, trading consistency for speed); dynamic filter pushdown tightening `modified_at` top-k thresholds via `next_predicate` to cut network traffic; IO-thread execution via `iterator_for_each`/`run_background_iterator` in `restate-rocksdb` with channel batching back to tokio.

Note: this source file was truncated in the chunk at the `invocation_status` deserialization bottleneck section, so remaining limitations/future-improvement details are not covered here.

## Debugging tips (`debug.md`)
Suggested tools: `grpcurl`, `docker`/`podman`, a Rust debugger (e.g. CLion), Wireshark (`docs/dev/debug.md:4-8`). Wireshark setup verbatim: sniff `loopback` (root on Linux), add proto-contract search paths, decode ports as HTTP/2 under Analyze > Decode as, filter `http2` to see deserialized gRPC messages (`docs/dev/debug.md:10-19`).

## Profiling and debugging (`profiling-debugging.md`)
- Heap profiling on Linux: start with `MALLOC_CONF=prof_active:true` or `curl -XPUT localhost:5122/debug/pprof/heap/activate`; from v1.6.0 the path is `/debug/heap/dump` (`/debug/heap/activate`) with the `pprof` prefix deprecated; fetch with `curl localhost:5122/debug/pprof/heap > heap.pb.gz`, evaluate with `pprof heap.pb.gz` (`go install github.com/google/pprof@latest`), fetch release-image symbols from the PolarSignals debuginfod URL by build ID (`docs/dev/profiling-debugging.md:1-11`).
- GDB/debug symbols: set `DEBUGINFOD_URLS=https://4bafe29d-dd3e-4c65-ba1d-54be833b2b69.debuginfod.polarsignals.com,https://debuginfod.elfutils.org/`, or resolve `readelf -n restate-server` build ID then `curl -sL .../buildid/$BUILD_ID/debuginfo -o restate-server`; inside release images run `download-restate-debug-symbols.sh` to fetch to `/usr/local/bin/.debug/restate-server.debug` (`docs/dev/profiling-debugging.md:13-20`).
- jemalloc Prometheus metrics at `/metrics` (`docs/dev/profiling-debugging.md:22-30`):

| Metric | Meaning |
|---|---|
| `restate_jemalloc_allocated_bytes` | bytes allocated by the application |
| `restate_jemalloc_active_bytes` | bytes in active pages |
| `restate_jemalloc_resident_bytes` | physically resident memory |
| `restate_jemalloc_retained_bytes` | retained, not returned to OS |
| `restate_jemalloc_mapped_bytes` | total mapped memory |
| `restate_jemalloc_metadata_bytes` | internal metadata |

Gap between `allocated` and `resident` is jemalloc performance headroom; manual purge via `curl -X POST http://localhost:9070/debug/jemalloc/purge` is expensive, blocks allocations, causes latency spikes, and is debug/one-off only (`docs/dev/profiling-debugging.md:32-41`).
- Tokio task backtraces via `kill -usr2 <restate-pid>`, running `download-restate-debug-symbols.sh` first in release images (`docs/dev/profiling-debugging.md:43-45`).

## Development guidelines
- Non-trivial changes (beyond typo fixes): open a PR and get review before merging, spreading knowledge and catching bugs (`docs/dev/development-guidelines.md:6-8`).
- Write tests for new changes to guard contracts against future breakage (`docs/dev/development-guidelines.md:10-13`).
- Merge by rebasing onto latest master then pushing; merge commits are discouraged (`docs/dev/development-guidelines.md:15-18`).
- Write proper, meaningful commit messages, per the linked commit-message discussion (`docs/dev/development-guidelines.md:20-24`).
- Link fix PRs to issues per the GitHub linking guide (`docs/dev/development-guidelines.md:26-28`).

## Local development environment
Required native deps (`docs/dev/local-development.md:6-12`): Rust toolchain via rustup, Clang, CMake, OpenSSL, RocksDB (dynamically link only the `restatedev/rocksdb:restate` fork until upstream PR facebook/rocksdb#12968 merges), protobuf-compiler >= 3.15, optional `just` for the justfile. Fedora and macOS setup verbatim (`docs/dev/local-development.md:16-31`):
```shell
sudo dnf install clang lld lldb libcxx cmake openssl-devel rocksdb-devel protobuf-compiler protobuf-devel just liburing-devel perl
brew install cmake protobuf just
brew install node openjdk
sudo ln -sfn /opt/homebrew/opt/openjdk/libexec/openjdk.jdk /Library/Java/JavaVirtualMachines/openjdk.jdk
```
Build commands (`docs/dev/local-development.md:41-52`):
```shell
just build --bin restate-server [--release]
just build --bin restate [--release]
```
Tests (`docs/dev/local-development.md:54-67`): prefer cargo-nextest via `just test` or `cargo nextest run --workspace`; speed up with sccache; enable tracing and publish to Jaeger, started locally with `docker run --rm -d -p16686:16686 -p4317:4317 -e COLLECTOR_OTLP_ENABLED=true --name jaeger jaegertracing/all-in-one:latest`. Knative setup covers Kind quickstart and Rancher Desktop (disable Traefik, then `KNATIVE_VERSION=1.8.0 curl -sL .../install.sh | bash`) (`docs/dev/local-development.md:86-103`).

Runtime doc generation (`docs/dev/local-development.md:105-150`):
```shell
cargo xtask generate-config-schema > restate_config_schema.json
generate-schema-doc --minify restate_config_schema.json restate_config_doc.html
cargo xtask generate-rest-api-doc > openapi.json
npx @redocly/cli build-docs openapi.json
```
plus JetBrains `restate.yaml` schema association for autocompletion and the CLion macro-expansion disable workaround for intellij-rust#10847. Performance via `just flamegraph --bin restate-server` producing `flamegraph.svg` on stop (`docs/dev/local-development.md:152-166`). gcc/krb5 troubleshooting: rebuild with `CC=clang cargo build` (persist via `~/.cargo/config.toml` `[env] CC="clang" CXX="clang++"`), and for clang > 21 route `CC` through `.cargo/cc-clang-wrapper.sh` (`exec clang "$@" -Wno-error=incompatible-pointer-types-discards-qualifiers`) to override krb5 `-Werror` ordering (`docs/dev/local-development.md:168-214`).

## Release process (`release.md`)
Artifacts to release: Runtime (this repo), Documentation (`restatedev/docs-restate`), Examples (`restatedev/examples`), Operator (`restatedev/restate-operator`), CDK Constructs (`restatedev/cdk`) (`docs/dev/release.md:1-8`). Versioning verbatim: SemVer MAJOR on incompatible API, MINOR on backward-compatible functionality, PATCH on backward-compatible fixes; runtime and SDKs version independently with server/SDK compatibility defined by supported service-protocol intersection; branches use `release/X.Y` (e.g. `release/1.8`), patches/RCs stay in tags (`docs/dev/release.md:13-25`).

Pre-release gates (`docs/dev/release.md:27-38`): clear `release-blocker` issues, confirm needed SDK releases, pass Jepsen, e2e-verification-runner, and e2e suites. Docs staging: cut `release/X.Y` from docs `main` at prep start, target release doc PRs there, refresh generated refs with the docs pre-release workflow against a tagged runtime, then merge `release/X.Y` to docs `main` and delete the branch (`docs/dev/release.md:40-47`).

Runtime release steps (`docs/dev/release.md:49-76`): update `COMPATIBILITY_INFORMATION` in `crates/types/src/cluster_marker.rs`; publish unreleased notes as `release-notes/vX.Y.Z.md` per `release-notes/README.md#release-process`; RCs set `X.Y.Z-rc.N` in `/Cargo.toml` + `charts/restate-helm/Chart.yaml`, `cargo check` to refresh `Cargo.lock`, tag `vX.Y.Z-rc.N` so `release.yml` ships a pre-release (Docker + npm dist-tag `next`, no `latest` move, no Homebrew), then reset to `X.Y.Z-dev`; finals set `X.Y.Z`, tag `vX.Y.Z` for full unit/e2e + binaries/Docker/GitHub-release/npm/Homebrew, verify artifacts, bump to next `-dev` patch, and upload Grafana dashboards via grafana.com revision upload. Create maintenance branch `release/X.Y` only once a storage-format/API/feature change lands for the next MAJOR/MINOR (`docs/dev/release.md:77-79`); publish staged docs post-release for major/minor (`docs/dev/release.md:81-82`).

## Release testing (`release-testing.md`)
Getting started: prepare before freeze, validate the frozen candidate, test the prepared commit/candidate image per `release.md`, and check notes for upgrade/rollback support, config, and one-way changes (`docs/dev/release-testing.md:5-9`). Automated suites (`docs/dev/release-testing.md:11-20`):

| Suite | What to check |
|---|---|
| CI (`.github/workflows/ci.yml`) | build, unit/integration, SDK integration, E2E on the candidate incl. non-blocking failures/exclusions |
| Jepsen | consistency/fault tolerance; nightly dispatch via `jepsen-nightly-dispatch.yml`, candidate selected via workflow inputs |
| E2E verification runner | correctness + upgrade/downgrade with candidate, baselines, config |
| Long-lived load tests | candidate over time vs previous release for degradation/perf/resources |

Use latest supported patch of the prior minor (plus boundary versions) for compatibility, checking `RESTATE_RELEASED_CONTAINER_IMAGE` in the runner script and workflow-matrix overrides (`docs/dev/release-testing.md:20`). Checklist: rolling single-node/cluster upgrade under load with mixed-version progress, rollback/re-upgrade honoring rollback config and one-way changes, older SDKs/deployments with protocol negotiation and in-flight resume, node add/remove/failover, snapshot/restore, new/changed/promoted-experimental features plus config/UI/CLI-restatectl, doc-following with gap collection on docs `release/X.Y`, public API success/invalid-input/status-code checks, Cloud UI/load/introspection plus control-plane snapshot restore, Kubernetes operator deploy/upgrade/scale/recovery, probes/dashboards/queries, and time-boxed Claude/Codex red-teaming of a disposable cluster (`docs/dev/release-testing.md:22-62`). Track with an umbrella issue "Testing Restate X.Y" linked to the milestone, owned tasks per suite/check, short scenario/env/version/outcome comments (run links suffice), bug links with repro, and pre-release pass/deferral accounting; template starts `Testing Restate vX.Y, following .../release-testing.md` (`docs/dev/release-testing.md:63-79`).

## Rust guidelines
Module/naming rules (`docs/dev/rust-guidelines.md:6-18`): follow the Rust API guidelines checklist; don't repeat module names in types (define `invoker::Error`, alias on import); no `pub`/`pub(crate)` fields — use getters/setters except ownership-transfer deconstruction (`pub` or `into_inner(self)`) and passive `restate-types` domain structs; `lib.rs` holds `pub` re-exports; Restate crates are `restate-*` in `Cargo.toml` under `crates/` without the prefix, hyphenated; `Cargo.toml` lists internal deps first, blank line, then others, each block sorted. `restate-types` holds only shared core domain types (IDs); component-interface types live by the interface and move to `restate-types` only when shared; third-party shared helpers go in per-library util modules (e.g. `restate-serde-util`) (`docs/dev/rust-guidelines.md:19-32`).

Component shape (`docs/dev/rust-guidelines.md:34-50`):
- `Options`: serdeable config struct deriving `serde::{Serialize, Deserialize}` + `schemars::JsonSchema`, with `build()` returning the `Service`.
- `Service`: logic struct with `run(self, {...}, drain: drain::Watch)` event loop listening for shutdown.
- `Handle`: cheap-to-`Clone` channel-backed interaction trait from `Service::handle(&self)`.
- `Error`: `thiserror` kinds, optionally `CodedError` codes (auto-embedded in docs; see `restate-errors`).
- Split into `_api` (Handle/Error, no execution) vs `_impl` crates when possible.

Event loops and channels (`docs/dev/rust-guidelines.md:52-76`): never expose raw channels, only `Handle`-like cheap-`Clone` facades (mockable, hides details); the loop owns its channels (`Service::new()` creates `(tx, rx)` internally; peers take `service.handle()`), never injected `(tx, rx)` pairs; multi-channel peer messaging cannot guarantee cross-channel ordering, so expect races. Error design (`docs/dev/rust-guidelines.md:78-85`): prefer `thiserror` kinds, never `Box<dyn std::error::Error` — use `anyhow::Error` only when callers need no discrimination (fine as a hidden `thiserror` source); document troubleshoots with `CodedError`.

**Covers:** `docs/dev/README.md`, `docs/dev/bilrost-migration-guidelines.md`, `docs/dev/build-and-ci.md` (truncated after sccache optimization line), `docs/dev/cla.md`, `docs/dev/datafusion.md` (truncated at invocation_status-deserialization bottleneck), `docs/dev/debug.md`, `docs/dev/development-guidelines.md`, `docs/dev/local-development.md`, `docs/dev/profiling-debugging.md`, `docs/dev/release-testing.md`, `docs/dev/release.md`, `docs/dev/rust-guidelines.md`
