[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SQL
**In one sentence:** The `sql/` component holds Hatchet's Postgres durability layer — Atlas-to-Goose migration converter, sqlc stub views, and the v0 / v1-core / v1-OLAP schema definitions.
## Key points
- The `atlas-to-goose` tool walks `./sql/atlas` and writes converted Goose files to `./cmd/hatchet-migrate/migrate/migrations`, renaming `.` to `_` and skipping existing targets (`sql/atlas-to-goose/main.go:20-21`, `sql/atlas-to-goose/main.go:36-43`).
- Every converted file starts with `-- +goose Up` and maps `-- atlas:txmode none` to `-- +goose NO TRANSACTION` (`sql/atlas-to-goose/main.go:74`, `sql/atlas-to-goose/main.go:82-84`).
- `CREATE OR REPLACE FUNCTION` bodies and `DO $$` blocks are wrapped in `-- +goose StatementBegin` / `-- +goose StatementEnd`, closed on `$$ LANGUAGE plpgsql;` and `END $$;` respectively (`sql/atlas-to-goose/main.go:87-107`).
- `pg-stubs.sql` defines six `WHERE false` stub views (e.g. `pg_stat_user_tables`, `pg_statio_user_tables`, `pg_available_extensions`, `pg_stat_statements`, `pg_stat_progress_vacuum`, `pg_stat_activity`) solely "to satisfy the sqlc generator for pg features" (`sql/schema/pg-stubs.sql:1`, `sql/schema/pg-stubs.sql:4-110`).
- `v0.sql` is the legacy Prisma-style baseline defining ~25 enums (e.g. `ConcurrencyLimitStrategy`, `StepRunStatus`, `WorkflowRunStatus`, `TenantEnvironment`) and core tables (`APIToken`, `Event`, `JobRun`, `QueueItem`, `Step`, …) (`sql/schema/v0.sql:1-114`, `sql/schema/v0.sql:148-260`).
- `v1-core.sql` adds daily/weekly/monthly/hourly range-partition helpers (`get_v1_partitions_before_date`, `create_v1_range_partition`, `create_v1_hourly_range_partition`, `get_v1_hourly_partitions_before`, …), `unnest_nd_1d`, and `convert_duration_to_interval`, plus `v1_queue` and concurrency tables (`sql/schema/v1-core.sql:1-147`, `sql/schema/v1-core.sql:221-341`).
- `v1-olap.sql` defines the append-only analytics tier: `v1_tasks_olap`, `v1_dags_olap`, `v1_runs_olap`, `v1_lookup_table_olap`, `v1_dag_to_task_olap`, `v1_statuses_olap`, all `PARTITION BY RANGE (inserted_at)`, with status-priority helpers and hash-partition/event enums (`sql/schema/v1-olap.sql:1-37`, `sql/schema/v1-olap.sql:197-319`).
- Truncated in the source chunk and not fully verifiable here: `sql/schema/v0.sql` cuts off mid-`Step.retryMaxBackoff` (~line 458 of 1929), `sql/schema/v1-core.sql` cuts off mid-`v1_step_concurrency` (~line 341 of 3202), and `sql/schema/v1-olap.sql` cuts off at the hash-partitioned events-table comment (~line 352 of 1414).
---
## Atlas-to-Goose migration converter
Walks the Atlas migration directory and emits one Goose file per `.sql` input (`sql/atlas-to-goose/main.go:19-55`):
```go
sourceDir := "./sql/atlas"
targetDir := "./cmd/hatchet-migrate/migrate/migrations"
```
Rename and skip-existing logic (`sql/atlas-to-goose/main.go:33-43`):
```go
ext := filepath.Ext(info.Name())
base := strings.TrimSuffix(info.Name(), ext)
newBase := strings.ReplaceAll(base, ".", "_")
newFileName := newBase + ext
newFilePath := filepath.Join(targetDir, newFileName)
if _, err := os.Stat(newFilePath); err == nil {
    fmt.Printf("Skipping existing file: %s\n", newFilePath)
    return nil
}
```
Line-by-line conversion rules in `convertMigrationFile(sourcePath, targetPath string)` (`sql/atlas-to-goose/main.go:57-115`):

| Source line pattern | Emitted Goose annotation |
|---|---|
| file start | `-- +goose Up` |
| `-- atlas:txmode none` | `-- +goose NO TRANSACTION` |
| `CREATE OR REPLACE FUNCTION` | `-- +goose StatementBegin` … closed by `-- +goose StatementEnd` after `$$ LANGUAGE plpgsql;` |
| `DO $$` | `-- +goose StatementBegin` … closed by `-- +goose StatementEnd` after `END $$;` |

Verbatim excerpt (`sql/atlas-to-goose/main.go:82-107`):
```go
if strings.HasPrefix(line, "-- atlas:txmode none") {
    write(writer, "-- +goose NO TRANSACTION")
    continue
}
if strings.HasPrefix(line, "CREATE OR REPLACE FUNCTION") {
    write(writer, "-- +goose StatementBegin")
    insideFunction = true
}
if strings.HasPrefix(line, "DO $$") {
    write(writer, "-- +goose StatementBegin")
    insideDoBlock = true
}
```

## Postgres stub views for sqlc
File header (`sql/schema/pg-stubs.sql:1`):
```sql
--  these are stub views to satisfy the sqlc generator for pg features
```
All six views return zero rows via `WHERE false`:

| View | Representative columns |
|---|---|
| `pg_stat_user_tables` (`sql/schema/pg-stubs.sql:4-30`) | `relid oid`, `schemaname name`, `seq_scan bigint`, `n_live_tup bigint`, `last_vacuum timestamptz` |
| `pg_statio_user_tables` (`sql/schema/pg-stubs.sql:32-46`) | `heap_blks_read/hit`, `idx_blks_read/hit`, `toast_blks_read/hit`, `tidx_blks_read/hit` |
| `pg_available_extensions` (`sql/schema/pg-stubs.sql:48-55`) | `name`, `default_version`, `installed_version`, `comment` |
| `pg_stat_statements` (`sql/schema/pg-stubs.sql:57-79`) | `userid`, `dbid`, `queryid`, `query`, `calls`, `total_exec_time`, `rows`, `shared/local/temp_blks_*`, `blk_read/write_time` |
| `pg_stat_progress_vacuum` (`sql/schema/pg-stubs.sql:81-96`) | `pid`, `datid`, `phase`, `heap_blks_total/scanned/vacuumed/frozen`, `index_vacuum_count` |
| `pg_stat_activity` (`sql/schema/pg-stubs.sql:98-110`) | `pid`, `usename`, `application_name`, `client_addr inet`, `state`, `query_start`, `wait_event_type`, `wait_event`, `query` |

## v0 legacy schema (truncated)
**Truncation:** the chunk contains only the first ~458 of 1929 lines, ending mid-column comment on `Step.retryMaxBackoff`; indexes, foreign keys, and later tables are not visible here.
Enum baseline, verbatim (`sql/schema/v0.sql:1-145`):
```sql
CREATE TYPE "ConcurrencyLimitStrategy" AS ENUM (
    'CANCEL_IN_PROGRESS',
    'DROP_NEWEST', -- DEPRECATED
    'QUEUE_NEWEST', -- DEPRECATED
    'GROUP_ROUND_ROBIN',
    'CANCEL_NEWEST'
);
CREATE TYPE "InternalQueue" AS ENUM (
    'WORKER_SEMAPHORE_COUNT',
    'STEP_RUN_UPDATE',
    'WORKFLOW_RUN_UPDATE',
    'WORKFLOW_RUN_PAUSED',
    'STEP_RUN_UPDATE_V2'
);
CREATE TYPE "StepRunStatus" AS ENUM (
    'PENDING', 'PENDING_ASSIGNMENT', 'ASSIGNED', 'RUNNING',
    'SUCCEEDED', 'FAILED', 'CANCELLED', 'CANCELLING', 'BACKOFF'
);
-- IMPORTANT: keep values in sync with api-contracts/openapi/components/schemas/tenant.yaml#TenantEnvironment
CREATE TYPE "TenantEnvironment" AS ENUM ('local', 'development', 'production');
CREATE TYPE "WorkflowRunStatus" AS ENUM ('PENDING', 'RUNNING', 'SUCCEEDED', 'FAILED', 'QUEUED', 'CANCELLING', 'CANCELLED', 'BACKOFF');
```
Visible tables include `APIToken` (`sql/schema/v0.sql:148-160`), `Action`, `ControllerPartition`, `Dispatcher`, `Event` (with `createdAt TIMESTAMP(6) DEFAULT clock_timestamp()`, `sql/schema/v0.sql:195-209`), `EventKey`, `GetGroupKeyRun`, `InternalQueueItem`, `Job`, `JobRun`, `JobRunLookupData`, `Lease` (kind `LeaseKind`: `WORKER`, `QUEUE`, `CONCURRENCY_STRATEGY`, `TABLE_PARTITION_MAINTENANCE`, `BATCH`), `LogLine` plus index `LogLine_tenantId_stepRunId_idx`, `Queue`, `QueueItem` (with `sticky "StickyStrategy"`), `RateLimit`, `SNSIntegration`, `SchedulerPartition`, `SecurityCheckIdent`, `SemaphoreQueueItem`, `Service`, `SlackAppWebhook`, and `Step` (cut off at `retryBackoffFactor`).

## v1 core schema and partition helpers (truncated)
**Truncation:** the chunk contains only the first ~341 of 3202 lines, ending mid-comment inside `v1_step_concurrency`; the bulk of the v1 table bodies is not visible here.
Daily lookup (`sql/schema/v1-core.sql:1-18`):
```sql
CREATE OR REPLACE FUNCTION get_v1_partitions_before_date(
    targetTableName text,
    targetDate date
) RETURNS TABLE(partition_name text)
```
Weekly/monthly variants add a recency guard or month arithmetic: `get_v1_weekly_partitions_before_date(targetTableName text, targetDate date)` also requires partition date `< NOW() - INTERVAL '1 week'` (`sql/schema/v1-core.sql:20-39`); `get_v1_monthly_partitions_before_date(targetTableName text, targetDate date)` uses `(partition_date + INTERVAL '1 month') <= targetDate` (`sql/schema/v1-core.sql:41-59`).
Range constructors and their exact signatures:

| Function | Key behavior |
|---|---|
| `create_v1_range_partition(targetTableName text, targetDate date, fillfactor integer DEFAULT 100)` (`sql/schema/v1-core.sql:61-97`) | names partition `<table>_YYYYMMDD` (lowercased), returns `0` if it exists, else `CREATE TABLE … (LIKE … INCLUDING INDEXES INCLUDING CONSTRAINTS)`, sets `fillfactor` + aggressive autovacuum (`scale_factor 0.1/0.05`, `threshold 25/25`, `cost_delay 10`, `cost_limit 1000`), attaches `FOR VALUES FROM (date) TO (date+1 day)`; returns `1` |
| `create_v1_hourly_range_partition(targetTableName text, targetTime timestamptz)` (`sql/schema/v1-core.sql:103-126`) | truncates to UTC hour, names `<table>_YYYYMMDDHH24`, keeps default autovacuum (table is insert-only apart from retention deletes), attaches `FOR VALUES FROM (hourStart) TO (hourStart + 1 hour)` |
| `get_v1_hourly_partitions_before(targetTableName text, targetTime timestamptz)` (`sql/schema/v1-core.sql:129-146`) | matches 10-digit suffix and requires `partition_hour + INTERVAL '1 hour' <= targetTime` |
| `create_v1_weekly_range_partition(targetTableName text, targetDate date)` (`sql/schema/v1-core.sql:148-182`) | `date_trunc('week', …)`, `LIKE … INCLUDING INDEXES`, autovacuum-tuned, `FOR VALUES FROM (week) TO (week+1 week)` |
| `create_v1_monthly_range_partition(targetTableName text, targetDate date)` (`sql/schema/v1-core.sql:184-218`) | `date_trunc('month', …)`, same autovacuum block, `FOR VALUES FROM (month) TO (next month)` |

Utilities (`sql/schema/v1-core.sql:221-299`): `unnest_nd_1d(a anyarray, OUT a_1d anyarray)` (`IMMUTABLE PARALLEL SAFE STRICT`, StackOverflow-derived one-level unnest) and `convert_duration_to_interval(duration text)` (`IMMUTABLE PARALLEL SAFE`; empty/NULL → `'5 minutes'::interval`; `^[0-9]{1,8}(d|w|y)$` → days / 7×days / 12×months; otherwise `ms|s|m|h` segments summed to seconds with 15-digit and ~292-year guards).
Visible v1 tables: `v1_queue (tenant_id, name PK; last_active)` (`sql/schema/v1-core.sql:302-308`); enums `v1_sticky_strategy ('NONE','SOFT','HARD')`, `v1_task_initial_state ('QUEUED','CANCELLED','SKIPPED','FAILED')`, `v1_concurrency_strategy ('NONE','GROUP_ROUND_ROBIN','CANCEL_IN_PROGRESS','CANCEL_NEWEST','CANCEL_QUEUED_EXCEPT_NEWEST','CANCEL_QUEUED_EXCEPT_OLDEST')` (`sql/schema/v1-core.sql:310-316`); `v1_workflow_concurrency` with identity `id` for stable deadlock-free ordering, `child_strategy_ids BIGINT[]`, PK `(workflow_id, workflow_version_id, id)` (`sql/schema/v1-core.sql:318-332`); `v1_step_concurrency` whose identity sequence is borrowed by `v1_tenant_concurrency` (cut off, `sql/schema/v1-core.sql:334-341`).

## v1 OLAP schema (truncated)
**Truncation:** the chunk contains only the first ~352 of 1414 lines, ending at the comment introducing the hash-partitioned events table; event-table DDL, later partitions, and indexes are not visible here.
Status model (`sql/schema/v1-olap.sql:1-37`):
```sql
CREATE TYPE v1_sticky_strategy_olap AS ENUM ('NONE', 'SOFT', 'HARD');
CREATE TYPE v1_readable_status_olap AS ENUM (
    'QUEUED', 'RUNNING', 'CANCELLED', 'FAILED', 'COMPLETED', 'EVICTED'
);
```
Canonical priority helpers (EVICTED ranks below terminal statuses, `sql/schema/v1-olap.sql:14-37`):
```sql
CREATE OR REPLACE FUNCTION v1_status_to_priority(s v1_readable_status_olap) RETURNS int ...
-- QUEUED→1, RUNNING→2, EVICTED→3, CANCELLED→4, FAILED→5, COMPLETED→6
CREATE OR REPLACE FUNCTION v1_status_from_priority(p int) RETURNS v1_readable_status_olap ...
```
`convert_duration_to_interval(duration text)` is duplicated here with a "keep both definitions in sync" comment for sqlc codegen (`sql/schema/v1-olap.sql:40-101`). Partition helpers: `get_v1_partitions_before_date(targetTableName text, targetDate date)` (`sql/schema/v1-olap.sql:104-121`), `create_v1_partition_with_status(newTableName text, status v1_readable_status_olap)` creating `<table>_<status>` list partitions (`sql/schema/v1-olap.sql:123-154`), and `create_v1_hash_partitions(targetTableName text, num_partitions INT)` which refuses to shrink (`RAISE EXCEPTION 'Cannot decrease the number of partitions…'`) and attaches `FOR VALUES WITH (modulus …, remainder …)` (`sql/schema/v1-olap.sql:156-194`).
Range-partitioned fact tables (all `PARTITION BY RANGE (inserted_at)`):

| Table | Primary key | Notable columns |
|---|---|---|
| `v1_tasks_olap` (`sql/schema/v1-olap.sql:197-234`) | `(inserted_at, id)` | `tenant_id`, `external_id DEFAULT gen_random_uuid()`, `queue`, `action_id`, `readable_status DEFAULT 'QUEUED'`, `sticky`, `dag_id`, `parent_task_external_id`, `is_durable DEFAULT FALSE`, `idempotency_key`; GIN index on `additional_metadata jsonb_path_ops` for `@>` containment |
| `v1_dags_olap` (`sql/schema/v1-olap.sql:237-256`) | `(inserted_at, id)` | `external_id`, `readable_status`, `total_tasks DEFAULT 1`, `is_dag_operator DEFAULT FALSE` |
| `v1_runs_olap` (`sql/schema/v1-olap.sql:261-284`) | `(inserted_at, id)` | `kind v1_run_kind ('TASK','DAG')`, `readable_status`, `parent_task_external_id`, composite index `(tenant_id, inserted_at DESC, readable_status, workflow_id)` |
| `v1_lookup_table_olap` (`sql/schema/v1-olap.sql:287-295`) | `(external_id, inserted_at)` | `task_id`, `dag_id` (per-partition `UNIQUE(external_id)`, not on parent) |
| `v1_dag_to_task_olap` (`sql/schema/v1-olap.sql:297-303`) | `(dag_id, dag_inserted_at, task_id, task_inserted_at)` | partitioned on `dag_inserted_at` |
| `v1_statuses_olap` (`sql/schema/v1-olap.sql:308-317`) | `(external_id, inserted_at)` | `kind v1_run_kind`, `readable_status`, `workflow_id` |

Event taxonomy `v1_event_type_olap` (`sql/schema/v1-olap.sql:321-348`) enumerates `RETRYING, REASSIGNED, RETRIED_BY_USER, CREATED, QUEUED, REQUEUED_NO_WORKER, REQUEUED_RATE_LIMIT, ASSIGNED, ACKNOWLEDGED, SENT_TO_WORKER, SLOT_RELEASED, STARTED, TIMEOUT_REFRESHED, SCHEDULING_TIMED_OUT, FINISHED, FAILED, CANCELLED, TIMED_OUT, RATE_LIMIT_ERROR, SKIPPED, COULD_NOT_SEND_TO_WORKER, DURABLE_EVICTED, DURABLE_RESTORING, BATCH_BUFFERED, WAITING_FOR_BATCH, BATCH_FLUSHED`; the following events table is described only as "a hash-partitioned table on the task_id, so that we can process batches of events in parallel without needing to place conflicting locks on tasks" (`sql/schema/v1-olap.sql:350-352`) before truncation.
**Covers:** `sql/atlas-to-goose/main.go`, `sql/schema/pg-stubs.sql`, `sql/schema/v0.sql`, `sql/schema/v1-core.sql`, `sql/schema/v1-olap.sql`
