[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Release-notes
**In one sentence:** The `release-notes/` directory documents Restate's user-facing release process and version history through per-change `unreleased/` notes consolidated into per-version `vX.Y.Z.md` files.
## Key points
- The process requires a per-change file in `unreleased/` named `<issue-number>-<short-description>.md` for significant user-facing changes (`release-notes/README.md:28`).
- Each unreleased note must use `# Release Notes for Issue #<number>: <Title>` plus `What Changed / Why This Matters / Impact on Users / Migration Guidance / Related Issues` sections (`release-notes/README.md:34`).
- At release time all `unreleased/*.md` files are consolidated into one `v<version>.md` with Highlights, TOC, Breaking Changes, Deprecations, New Features, Improvements, Bug Fixes, then the individual files are deleted with `rm release-notes/unreleased/*.md` (`release-notes/README.md:72`).
- Notes are required for breaking, behavioral, new-feature, important bug-fix and deprecation changes, and skipped for internal refactoring, tests, docs-only, minor deps and build changes (`release-notes/README.md:119`).
- v1.6.0 rejected new invocations on deprecated SDKs (Java/Kotlin <2.0, TypeScript <=1.4, Go <0.16, Python <0.6, Rust <0.4) with error `RT0020`, and migrated `worker.invoker.retry-policy` to `[invocation.default-retry-policy]` with new `on-max-attempts` pause default (`release-notes/v1.6.0.md:53`).
- v1.6.1–v1.6.2 were stability patches (offload RocksDB rebalancing to background threads, GC RPC reply tracker, fix `GetLazyStateKeys` journal mismatch, Helm `image.tag`/`image.digest`) (`release-notes/v1.6.1.md:35`, `release-notes/v1.6.2.md:27`).
- v1.7.x introduced flow-control/VQueues, native Google Cloud Run OIDC auth, dynamic Kafka clusters, bounded invoker memory pool, per-database RocksDB budgets, mandatory batch ingestion and graduated snapshot retention, then made VQueues migratable/always-on in v1.8.0 (`release-notes/v1.7.0.md:5`, `release-notes/v1.7.3.md:49`, `release-notes/v1.8.0.md:5`).
---
## Release process (`README.md`)
Template for a new unreleased note (`release-notes/README.md:32`):
```markdown
# Release Notes for Issue #<number>: <Title>

## Behavioral Change / New Feature / Bug Fix / Breaking Change

### What Changed
Brief description of what changed

### Why This Matters
Explain the impact and reasoning

### Impact on Users
- How this affects existing deployments
- How this affects new deployments
- Any migration considerations

### Migration Guidance
Steps users should take if needed, including:
- Configuration changes
- Code changes
- Upgrade considerations

### Related Issues
- Issue #XXX: Description
```
Commit with (`release-notes/README.md:59`):
```bash
git add release-notes/unreleased/<your-file>.md
git commit -m "Add release notes for <change>"
```
Consolidated `v<version>.md` structure (`release-notes/README.md:72`):
```markdown
# Restate v<version> Release Notes

## Highlights
- 3-5 bullet points summarizing the most important changes

## Table of Contents
(Links to all sections below)

## Breaking Changes
(Items sorted by impact, most impactful first)

## Deprecations

## New Features
(Items sorted by impact, most impactful first)

## Improvements
### Behavioral Changes
### Observability
### Stability and Security
### CLI Improvements
### Helm Chart

## Bug Fixes
(Grouped by area: Kafka, Invocations, Memory, CLI, UI, Metadata, etc.)
```
Consolidation rules are sort-by-impact, preserve migration guidance/snippets/links, and place multi-category items in the primary category (`release-notes/README.md:101`). Style rules require user-perspective wording (behavior, defaults, config, upgrade steps, observable effects) with implementation details kept in commits/comments, not notes (`release-notes/README.md:140`).

## Consolidated history v1.6.x
v1.6.0 highlights are pause/resume on max-retries exhaustion, restart-from-journal-prefix, safer deployment registration (`force=false`, `breaking` flag, Update API), and automatic partition-store memory balancing with RocksDB 2 GiB/85% memtables (`release-notes/v1.6.0.md:5`).

| SDK | Deprecated versions rejected with RT0020 | Upgrade target |
|-----|---------------------|----------------|
| Java/Kotlin | < 2.0 | >= 2.0 |
| TypeScript | <= 1.4 | >= 1.5 |
| Go | < 0.16 | >= 0.16 |
| Python | < 0.6 | >= 0.6 |
| Rust | < 0.4 | >= 0.4 |

In-flight invocations on old deployments keep running; only new invocations are rejected (`release-notes/v1.6.0.md:53`).

Retry-policy migration (`release-notes/v1.6.0.md:95`):
```toml
# Before (no longer supported):
[worker.invoker]
retry-policy = { type = "exponential", initial-interval = "50ms", factor = 2.0, max-attempts = 200, max-interval = "20s" }

# After:
[invocation.default-retry-policy]
initial-interval = "50ms"
exponentiation-factor = 2.0
max-attempts = 200
max-interval = "20s"
on-max-attempts = "kill"  # Use "kill" to match previous behavior, or "pause" (new default)
```

| Parameter | Old default | New default |
|-----------|-------------|-------------|
| `max-attempts` | 200 | 70 |
| `max-interval` | 20s | 60s |
| `on-max-attempts` | kill (implicit) | pause |

Helm defaults grew from 3Gi/1Gi memory limit/request and 1/500m CPU limit/request to 8Gi/8Gi and 6/4, plus `RESTATE_ROCKSDB_TOTAL_MEMORY_SIZE=3Gi`; custom `resources` values are still honored (`release-notes/v1.6.0.md:144`). Automatic memory management removed `worker.storage.num-partitions-to-share-memory-budget`, `common.rocksdb-write-stall-threshold`, `common.rocksdb-enable-stall-on-memory-limit` and switched partition-store compression from LZ4 to ZSTD (`release-notes/v1.6.0.md:235`).

v1.6.1 fixed leadership thrashing by offloading rebalancing to background threads, added 5s GC of the RPC reply tracker, `OTEL_RESOURCE_ATTRIBUTES` merging, `services` column on `sys_deployment`, weekly dated Docker tags, lazy journal/state reads, and changed `worker.trim-delay-interval` default from `0s` to `10m` (`release-notes/v1.6.1.md:35`). v1.6.2 fixed `GetLazyStateKeys` stored as `GetLazyState` (journal mismatch `570`; kill-and-reinvoke or SDK-shared-core#60 workaround), DataFusion predicate tolerance, and deprecated Helm `version` for `image.tag`/`image.digest` with precedence `image.digest > image.tag > version` (`release-notes/v1.6.2.md:27`).

## Consolidated history v1.7.x
v1.7.0 highlights are scope-driven concurrency-limit flow control via `/restate/` ingress, native Google OIDC for HTTP deployments, dynamic Kafka clusters via Admin API/CLI, bounded invoker memory pool, and UI 1.0 (`release-notes/v1.7.0.md:5`). Breaking changes include per-database `rocksdb-max-background-flushes`/`rocksdb-max-background-compactions` plus `[worker.snapshots] export-concurrency-limit` replacing shared `rocksdb-max-background-jobs`, renamed `[common] rocksdb-bg-threads → rocksdb-low-priority-threads` and `rocksdb-high-priority-bg-threads → rocksdb-high-priority-threads`, mandatory batch ingestion (flags `experimental-kafka-batch-ingestion`/`experimental-shuffler-batch-ingestion` removed), `worker.snapshots.experimental-num-retained → num-retained` default `1` with always-V2 `latest.json`, and clamped `ingress.request-size-limit` defaulting to `networking.message-size-limit` (32 MiB, 413 on exceed) (`release-notes/v1.7.0.md:52`):
```toml
[worker.storage]
rocksdb-max-background-flushes = 4
rocksdb-max-background-compactions = 8

[worker.snapshots]
export-concurrency-limit = 4
```
v1.7.1 added `sys_vqueue_entry_status`, optional `[admin.query-engine.rate-limiting]` token bucket (`rate = "100/s"`, `capacity = 200`, 429+`Retry-After`), `/query` client errors as 400, `worker.max-command-batch-bytes = "1 MiB"` and graceful ingress drain (`release-notes/v1.7.1.md:23`). v1.7.2 fixed `UpsertSchema` persistence (`release-notes/v1.7.2.md:11`). v1.7.3 enabled one-way VQueue migration on existing clusters via `experimental_enable_vqueues = true` (monitor `[VQueues Migration Progress/Completed]`, `partition_state.enabled_features`), `restatectl partitions placement freeze/show/unfreeze/set`, `restatectl storage compact --bottommost-level-compaction/--recalculate-level/--timeout`, parked `Broken (ahead-of-log)` processors with `partition_state.broken_reason`, and shuffle-metric renames `restate_partition_shuffle_inflight_count → restate_partition_shuffle_inflight` / `restate_partition_shuffle_message_count → restate_partition_shuffle_message_total` (`release-notes/v1.7.3.md:49`). v1.7.4 added `x-restate-error-source: ingress|invocation` plus JSON `source`/`code`, `restate invocations pause` for suspended invocations, and 512 GiB soft / 2 TiB hard partition-store compaction limits (`release-notes/v1.7.4.md:27`). v1.7.5 added `experimental_enable_vqueues_migration_skip_completed`, `[worker.invoker] http2-data-frame-budget = "2 MiB"` (floor 25,600 bytes) for RUSTSEC-2026-0258, and `[worker.storage] rocksdb-max-sub-compactions = 4` default `1` (`release-notes/v1.7.5.md:27`). v1.7.6 moved bottom-most compactions to the low-priority pool (`release-notes/v1.7.6.md:12`). v1.7.7 added `restate vqueues list|describe`, RocksDB knobs `rocksdb-writable-file-max-buffer-size` (1 MiB), `rocksdb-l0-num-compaction-trigger` (8 log-server / 2 worker.storage), `rocksdb-max-open-files` (unset), `rocksdb-partition-sst-by-log` (true), `rocksdb-partition-sst-by-loglet` (false) (`release-notes/v1.7.7.md:43`). v1.7.8 added opt-in `[common] experimental-enable-preflight-invocation-termination-retention = true`, disabled `SIGUSR2` tokio dumps, `rocksdb-max-successive-merges = 5000`, and fail-safe orphaned journal-index cleanup (`release-notes/v1.7.8.md:29`). v1.7.9 defaulted VQueue refills to synchronous (`[common] experimental-enable-vqueues-async-refill = true` to revert), deferred orphaned-index cleanup to 1.8, and enabled Lambda HTTP/2 keep-alive via `worker.invoker.http2-keep-alive-interval/timeout` (40s/20s) (`release-notes/v1.7.9.md:27`).

## v1.8.0 upgrade and CLI revamp
Upgrade gates are: all nodes on v1.7.3+ first, drain `pinned_service_protocol_version <= 3` invocations (else immediate `RT0020`), review per-node `worker.invoker.concurrent-invocations-limit` (default 1000/partition → 24000/node), and remove SQL `SET`/`RESET`/transaction/`PREPARE`/`EXECUTE`/`DEALLOCATE` (now `Statement not supported`) (`release-notes/v1.8.0.md:43`). Breaking removals are service-protocol v3-, always-on VQueues (flags `experimental-enable-vqueues`, `...-migration-skip-completed`, `...-invoker-yield`, `...-scoped-virtual-objects`, `...-protocol-v7`, `...-unique-random-seeds` ignored), `sys_keyed_service_status → sys_locks` (`lock_name`, `acquired_by`, `acquired_at`), `/cluster-health → 404` (use `:9070/health`, `/restate/health`), dropped client `x-restate-*` headers, and removed `tracing-runtime-endpoint`/`tracing-json-path`/`tracing-filter` plus `worker.invoker.tmp-dir`/`in-memory-queue-length-limit`/`networking.http2-adaptive-window` (`release-notes/v1.8.0.md:61`):
```sql
SELECT id, target, pinned_deployment_id, pinned_service_protocol_version
FROM sys_invocation_status
WHERE pinned_service_protocol_version <= 3;
```
```toml
[worker.invoker]
concurrent-invocations-limit = 24000
```
New features are global `--json` + `--dry-run`/`--yes` + distinct exit codes with `invocations journal` and `sql describe`/`search`, `gs://` object-store metadata, default protocol v7 with unique `ctx.rand()` seeds, and experimental compact schema encoding (`release-notes/v1.8.0.md:5`).

Truncated sources not fully visible in chunk: `release-notes/v1.6.0.md` cuts off at chunk line 469 mid-migration-guidance; `release-notes/v1.7.0.md` cuts off at chunk line 991 mid-ingress-impact; `release-notes/v1.8.0.md` cuts off at chunk line 2006 mid-CLI-revamp; no `unreleased/*.md` individual notes were included in the chunk.
**Covers:** `release-notes/README.md`, `release-notes/v1.6.0.md`, `release-notes/v1.6.1.md`, `release-notes/v1.6.2.md`, `release-notes/v1.7.0.md`, `release-notes/v1.7.1.md`, `release-notes/v1.7.2.md`, `release-notes/v1.7.3.md`, `release-notes/v1.7.4.md`, `release-notes/v1.7.5.md`, `release-notes/v1.7.6.md`, `release-notes/v1.7.7.md`, `release-notes/v1.7.8.md`, `release-notes/v1.7.9.md`, `release-notes/v1.8.0.md`
