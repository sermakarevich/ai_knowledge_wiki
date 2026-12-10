> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# sql
**In one sentence:** The `sql` component holds Hatchet's Postgres persistence layer — Atlas-to-Goose migration converter, sqlc stub views, and the v0 / v1-core / v1-olap schema definitions.
## Key points
- Converts Atlas SQL migrations in `./sql/atlas` into Goose migrations in `./cmd/hatchet-migrate/migrate/migrations`, renaming `.` to `_` in basenames and skipping existing targets (`sql/atlas-to-goose/main.go:12-35`).
- Prepends `-- +goose Up` to every converted file and maps `-- atlas:txmode none` to `-- +goose NO TRANSACTION` (`sql/atlas-to-goose/main.go:66-77`).
- Wraps `CREATE OR REPLACE FUNCTION` bodies ending in `$$ LANGUAGE plpgsql;` and `DO $$` blocks ending in `END $$;` in `-- +goose StatementBegin` / `-- +goose StatementEnd` pairs (`sql/atlas-to-goose/main.go:79-99`).
- Provides stub `WHERE false` views (`pg_stat_user_tables`, `pg_statio_user_tables`, `pg_available_extensions`, `pg_stat_statements`, `pg_stat_progress_vacuum`, `pg_stat_activity`) to satisfy the sqlc generator for Postgres features (`sql/schema/pg-stubs.sql:1-3`).
- Defines the legacy v0 baseline schema with ~25 enums (e.g. `ConcurrencyLimitStrategy`, `InternalQueue`, `StepRunStatus`, `WorkflowRunStatus`) and core tables (`APIToken`, `Event`, `Job`, `JobRun`, `Step`, `QueueItem`, `LogLine`) (`sql/schema/v0.sql:1-148`).
- Defines v1-core range/hourly/weekly/monthly partition helpers (`create_v1_range_partition`, `create_v1_hourly_range_partition`, `get_v1_hourly_partitions_before`, `create_v1_weekly_range_partition`, `create_v1_monthly_range_partition`) plus `convert_duration_to_interval(duration text)` and `unnest_nd_1d(a anyarray, ...)` (`sql/schema/v1-core.sql:1-237`).
- Defines the v1 OLAP layer with `v1_readable_status_olap` priority helpers, hash/range partition helpers, and `RANGE(inserted_at)` tables `v1_tasks_olap`, `v1_dags_olap`, `v1_runs_olap` plus lookup/status/event tables (`sql/schema/v1-olap.sql:1-318`).
- Truncated in this chunk: `sql/schema/v0.sql` cuts off mid-`Step` definition, `sql/schema/v1-core.sql` cuts off mid-`v1_step_concurrency` comment, and `sql/schema/v1-olap.sql` cuts off mid-`v1_task_events_olap_tmp`, so contents past those points are not covered here.
---
## Atlas-to-Goose converter (`sql/atlas-to-goose/`)
Walks `sourceDir` and converts each `.sql` file to Goose format in `targetDir` (`sql/atlas-to-goose/main.go:12-13`):

```go
sourceDir := "./sql/atlas"
targetDir := "./cmd/hatchet-migrate/migrate/migrations"
```

```go
ext := filepath.Ext(info.Name())
base := strings.TrimSuffix(info.Name(), ext)
newBase := strings.ReplaceAll(base, ".", "_")
newFileName := newBase + ext
```

Skips targets that already exist (`sql/atlas-to-goose/main.go:32-35`):

```go
if _, err := os.Stat(newFilePath); err == nil {
    fmt.Printf("Skipping existing file: %s\n", newFilePath)
    return nil
}
```

Entry points and signatures (`sql/atlas-to-goose/main.go:11-109`):

| Function | Signature |
|---|---|
| `main` | `func main()` |
| `convertMigrationFile` | `func convertMigrationFile(sourcePath, targetPath string) error` |
| `write` | `func write(writer *bufio.Writer, line string)` |

Line-by-line conversions applied by `convertMigrationFile` (`sql/atlas-to-goose/main.go:66-99`):

| Atlas input prefix/suffix | Goose output |
|---|---|
| start of file | `-- +goose Up` |
| `-- atlas:txmode none` | `-- +goose NO TRANSACTION` |
| `CREATE OR REPLACE FUNCTION` ... `$$ LANGUAGE plpgsql;` | wrapped in `-- +goose StatementBegin` / `-- +goose StatementEnd` |
| `DO $$` ... `END $$;` | wrapped in `-- +goose StatementBegin` / `-- +goose StatementEnd` |

Verbatim excerpt (`sql/atlas-to-goose/main.go:74-99`):

```go
write(writer, "-- +goose Up")

insideFunction := false
insideDoBlock := false

for scanner.Scan() {
    line := scanner.Text()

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

## sqlc stub views (`sql/schema/pg-stubs.sql`)
File header states purpose (`sql/schema/pg-stubs.sql:1`):

```sql
--  these are stub views to satisfy the sqlc generator for pg features
```

All six views return zero rows via `WHERE false` with `NULL::` typed columns (`sql/schema/pg-stubs.sql:3-110`):

| View | Representative columns |
|---|---|
| `pg_stat_user_tables` | `relid oid`, `seq_scan bigint`, `n_live_tup bigint`, `last_vacuum timestamptz` |
| `pg_statio_user_tables` | `heap_blks_read bigint`, `idx_blks_hit bigint`, `toast_blks_read bigint` |
| `pg_available_extensions` | `name name`, `default_version text`, `installed_version text` |
| `pg_stat_statements` | `queryid bigint`, `query text`, `calls bigint`, `total_exec_time double precision` |
| `pg_stat_progress_vacuum` | `pid integer`, `phase text`, `heap_blks_scanned bigint`, `num_dead_tuples bigint` |
| `pg_stat_activity` | `pid integer`, `usename name`, `state text`, `query text` |

Verbatim excerpt (`sql/schema/pg-stubs.sql:3-29`):

```sql
CREATE VIEW pg_stat_user_tables AS
SELECT
    NULL::oid AS relid,
    NULL::name AS schemaname,
    NULL::name AS relname,
    NULL::bigint AS seq_scan,
    NULL::bigint AS seq_tup_read,
    NULL::bigint AS idx_scan,
    NULL::bigint AS idx_tup_fetch,
    NULL::bigint AS n_tup_ins,
    NULL::bigint AS n_tup_upd,
    NULL::bigint AS n_tup_del,
    NULL::bigint AS n_tup_hot_upd,
    NULL::bigint AS n_live_tup,
    NULL::bigint AS n_dead_tup,
    NULL::bigint AS n_mod_since_analyze,
    NULL::bigint AS n_ins_since_vacuum,
    NULL::bigint AS vacuum_count,
    NULL::bigint AS autovacuum_count,
    NULL::bigint AS analyze_count,
    NULL::bigint AS autoanalyze_count,
    NULL::timestamp with time zone AS last_vacuum,
    NULL::timestamp with time zone AS last_autovacuum,
    NULL::timestamp with time zone AS last_analyze,
    NULL::timestamp with time zone AS last_autoanalyze
WHERE
    false;
```

## Legacy baseline (`sql/schema/v0.sql`)
Prisma-style `-- CreateEnum` / `-- CreateTable` / `-- CreateIndex` schema (`sql/schema/v0.sql:1-335`):

```sql
CREATE TYPE "ConcurrencyLimitStrategy" AS ENUM (
    'CANCEL_IN_PROGRESS',
    'DROP_NEWEST', -- DEPRECATED
    'QUEUE_NEWEST', -- DEPRECATED
    'GROUP_ROUND_ROBIN',
    'CANCEL_NEWEST'
);
```

```sql
CREATE TYPE "InternalQueue" AS ENUM (
    'WORKER_SEMAPHORE_COUNT',
    'STEP_RUN_UPDATE',
    'WORKFLOW_RUN_UPDATE',
    'WORKFLOW_RUN_PAUSED',
    'STEP_RUN_UPDATE_V2'
);
```

Enums defined before truncation (`sql/schema/v0.sql:1-145`): `ConcurrencyLimitStrategy`, `InternalQueue`, `InviteLinkStatus` (`PENDING/ACCEPTED/REJECTED`), `JobKind` (`DEFAULT/ON_FAILURE`), `JobRunStatus`, `LeaseKind`, `LimitResource`, `LogLineLevel`, `StepExpressionKind`, `StepRateLimitKind`, `StepRunEventReason` (20 values including `REQUEUED_NO_WORKER`, `SCHEDULING_TIMED_OUT`, `ACKNOWLEDGED`), `StepRunEventSeverity`, `StepRunStatus`, `StickyStrategy` (`SOFT/HARD`), `TenantMemberRole`, `TenantEnvironment` (`local/development/production`), `TenantResourceLimitAlertType`, `VcsProvider` (`GITHUB`), `WebhookWorkerRequestMethod`, `WorkerLabelComparator`, `WorkerSDKS`, `WorkerType`, `WorkflowKind`, `WorkflowRunStatus`.

Tables defined before truncation (`sql/schema/v0.sql:147-458`): `APIToken`, `Action`, `ControllerPartition`, `Dispatcher`, `Event` (with `"createdAt" TIMESTAMP(6) NOT NULL DEFAULT clock_timestamp()`), `EventKey`, `GetGroupKeyRun`, `InternalQueueItem`, `Job`, `JobRun`, `JobRunLookupData`, `Lease`, `LogLine` (indexed by `CREATE INDEX "LogLine_tenantId_stepRunId_idx" ON "LogLine" ("tenantId", "stepRunId" ASC)`), `Queue`, `QueueItem`, `RateLimit`, `SNSIntegration`, `SchedulerPartition`, `SecurityCheckIdent`, `SemaphoreQueueItem`, `Service`, `SlackAppWebhook`, `Step` (cut off at `"retryM`).

Truncation note: `sql/schema/v0.sql` (1929 lines) was cut in this chunk at the `Step.retryBackoffFactor` / `retryM` lines, so the remainder of `Step` and all later objects are not covered here.

## v1 core partitions and helpers (`sql/schema/v1-core.sql`)
Daily-partition lookup by `pg_inherits` name suffix (`sql/schema/v1-core.sql:1-18`):

```sql
CREATE OR REPLACE FUNCTION get_v1_partitions_before_date(
    targetTableName text,
    targetDate date
) RETURNS TABLE(partition_name text)
```

Weekly variant additionally requires partition date `< NOW() - INTERVAL '1 week'` (`sql/schema/v1-core.sql:20-39`); monthly variant requires `(partition_date + INTERVAL '1 month') <= targetDate` (`sql/schema/v1-core.sql:41-59`).

Partition creators (`sql/schema/v1-core.sql:61-218`):

| Function | Parameters | Partition naming / range |
|---|---|---|
| `create_v1_range_partition` | `targetTableName text, targetDate date, fillfactor integer DEFAULT 100` | `<table>_YYYYMMDD`, `FOR VALUES FROM ('YYYYMMDD') TO ('YYYYMMDD+1day')`, `LIKE ... INCLUDING INDEXES INCLUDING CONSTRAINTS` |
| `create_v1_hourly_range_partition` | `targetTableName text, targetTime timestamptz` | `<table>_YYYYMMDDHH24`, hour-truncated UTC range `FROM (hourStart) TO (hourStart + 1 hour)` |
| `get_v1_hourly_partitions_before` | `targetTableName text, targetTime timestamptz` | lists `_<10 digits>` partitions whose hour-end `<= targetTime` |
| `create_v1_weekly_range_partition` | `targetTableName text, targetDate date` | week-truncated `<table>_YYYYMMDD`, 1-week range |
| `create_v1_monthly_range_partition` | `targetTableName text, targetDate date` | month-truncated `<table>_YYYYMMDD`, 1-month range |

New daily/weekly/monthly partitions set `autovacuum_vacuum_scale_factor='0.1'`, `autovacuum_analyze_scale_factor='0.05'`, thresholds `25/25`, `cost_delay='10'`, `cost_limit='1000'`; all creators return `0` if the partition table already exists else `1` (`sql/schema/v1-core.sql:76-127`).

Other helpers: `unnest_nd_1d(a anyarray, OUT a_1d anyarray) RETURNS SETOF anyarray ... IMMUTABLE PARALLEL SAFE STRICT` (`sql/schema/v1-core.sql:221-236`) and `convert_duration_to_interval(duration text) RETURNS interval ... IMMUTABLE PARALLEL SAFE` parsing `d/w/y` and `ms/s/m/h` components, defaulting empty input to `'5 minutes'::interval` (`sql/schema/v1-core.sql:239-299`).

Base v1 tables visible before truncation (`sql/schema/v1-core.sql:301-341`): `v1_queue` (`PRIMARY KEY (tenant_id, name)`), enums `v1_sticky_strategy` (`NONE/SOFT/HARD`), `v1_task_initial_state` (`QUEUED/CANCELLED/SKIPPED/FAILED`), `v1_concurrency_strategy` (`NONE/GROUP_ROUND_ROBIN/CANCEL_IN_PROGRESS/CANCEL_NEWEST/CANCEL_QUEUED_EXCEPT_NEWEST/CANCEL_QUEUED_EXCEPT_OLDEST`), and `v1_workflow_concurrency` / `v1_step_concurrency` with stable-order `id bigint GENERATED ALWAYS AS IDENTITY`.

Truncation note: `sql/schema/v1-core.sql` (3176 lines) was cut in this chunk mid-comment in `v1_step_concurrency`, so all later objects are not covered here.

## v1 OLAP schema (`sql/schema/v1-olap.sql`)
Status enums and canonical priority mapping (`sql/schema/v1-olap.sql:1-37`):

```sql
CREATE TYPE v1_sticky_strategy_olap AS ENUM ('NONE', 'SOFT', 'HARD');

CREATE TYPE v1_readable_status_olap AS ENUM (
    'QUEUED',
    'RUNNING',
    'CANCELLED',
    'FAILED',
    'COMPLETED',
    'EVICTED'
);
```

```sql
CREATE OR REPLACE FUNCTION v1_status_to_priority(s v1_readable_status_olap)
RETURNS int IMMUTABLE LANGUAGE sql AS $$
    SELECT CASE s
        WHEN 'QUEUED'    THEN 1
        WHEN 'RUNNING'   THEN 2
        WHEN 'EVICTED'   THEN 3
        WHEN 'CANCELLED' THEN 4
        WHEN 'FAILED'    THEN 5
        WHEN 'COMPLETED' THEN 6
    END;
$$;
```

Inverse `v1_status_from_priority(p int) RETURNS v1_readable_status_olap` maps `1..6` back to `QUEUED/RUNNING/EVICTED/CANCELLED/FAILED/COMPLETED` (`sql/schema/v1-olap.sql:27-37`); the file notes `EVICTED` is non-terminal and should rank below terminal statuses (`sql/schema/v1-olap.sql:12-14`).

Also mirrors `convert_duration_to_interval(duration text)` for sqlc codegen with a keep-in-sync comment (`sql/schema/v1-olap.sql:39-101`), plus `get_v1_partitions_before_date(targetTableName text, targetDate date)`, `create_v1_partition_with_status(newTableName text, status v1_readable_status_olap)` (list partitions `<table>_<status>`), and `create_v1_hash_partitions(targetTableName text, num_partitions INT)` which refuses to decrease partition count (`sql/schema/v1-olap.sql:104-194`).

Range-partitioned fact tables (`sql/schema/v1-olap.sql:197-286`):

| Table | Key / partitioning | Indexes |
|---|---|---|
| `v1_tasks_olap` | `PRIMARY KEY (inserted_at, id) PARTITION BY RANGE(inserted_at)` | `v1_tasks_olap_workflow_id_idx(tenant_id, workflow_id)`, partial `latest_worker_id` and `idempotency_key` indexes, GIN `additional_metadata jsonb_path_ops` |
| `v1_dags_olap` | `PRIMARY KEY (inserted_at, id) PARTITION BY RANGE(inserted_at)` | `v1_dags_olap_workflow_id_idx(tenant_id, workflow_id)` |
| `v1_runs_olap` | `PRIMARY KEY (inserted_at, id) PARTITION BY RANGE(inserted_at)`, `kind v1_run_kind NOT NULL` (`TASK/DAG`) | partial `parent_task_external_id` and `idempotency_key` indexes, `ix_v1_runs_olap_tenant_ins_at_status_wf`, GIN `additional_metadata jsonb_path_ops` |

Lookup/status/event objects (`sql/schema/v1-olap.sql:287-358`): `v1_lookup_table_olap PRIMARY KEY (external_id)`, `v1_dag_to_task_olap PRIMARY KEY (dag_id, dag_inserted_at, task_id, task_inserted_at)`, `v1_status_kind` enum (`TASK/DAG`), `v1_statuses_olap PRIMARY KEY (external_id, inserted_at)`, `v1_event_type_olap` enum (25 values including `RETRYING`, `DURABLE_EVICTED`, `BATCH_BUFFERED`, `WAITING_FOR_BATCH`, `BATCH_FLUSHED`), and hash-partitioned `v1_task_events_olap_tmp` (cut off at `id bigint GENERATED ALWAYS AS IDENTITY`).

Truncation note: `sql/schema/v1-olap.sql` (1416 lines) was cut in this chunk inside `v1_task_events_olap_tmp`, so the remainder is not covered here.

**Covers:** `sql/atlas-to-goose/main.go`, `sql/schema/pg-stubs.sql`, `sql/schema/v0.sql` (truncated), `sql/schema/v1-core.sql` (truncated), `sql/schema/v1-olap.sql` (truncated)
