> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Schema
**In one sentence:** The `schema/` component owns every versioned database definition and migration for Temporal — Cassandra CQL, MySQL/PostgreSQL/SQLite SQL, and Elasticsearch visibility templates — plus the Go embedding layer that exposes them to setup tooling.
## Key points
- `schema/` is organized per backend (`cassandra/`, `mysql/v8/`, `postgresql/v12/`, `sqlite/v3/`, `elasticsearch/`) with `temporal/` and `visibility/` keyspaces/databases each carrying a `schema.sql`/`schema.cql` snapshot plus a `versioned/vX.Y/` migration chain (schema/cassandra/README.md:11, schema/embed_test.go:14).
- Every migration version is described by a `manifest.json` with exact fields `CurrVersion`, `MinCompatibleVersion`, `Description`, `SchemaUpdateCqlFiles` (schema/cassandra/temporal/versioned/v1.0/manifest.json:2, schema/cassandra/temporal/versioned/v1.1/manifest.json:2, schema/mysql/v8/temporal/versioned/v1.1/manifest.json:2).
- The Cassandra `temporal` keyspace snapshot defines `executions`, `history_node`, `history_tree`, `tasks`, `tasks_v2`, `task_queue_user_data`, `namespaces`, `queue`/`queue_metadata`, `queues`/`queue_messages`, `cluster_membership`, and `nexus_endpoints` (schema/cassandra/temporal/schema.cql:7, schema/cassandra/temporal/schema.cql:58, schema/cassandra/temporal/schema.cql:83, schema/cassandra/temporal/schema.cql:119).
- SQL backends (MySQL/PostgreSQL/SQLite) normalize the same domain into per-shard tables (`shards`, `executions`, `current_executions`, `history_node`, `history_tree`, task tables, `*_info_maps`, `chasm_node_maps`, `nexus_endpoints`) with `BINARY(16)`/`BYTEA` IDs and `data`+`data_encoding` blob columns (schema/mysql/v8/temporal/schema.sql:21, schema/mysql/v8/temporal/schema.sql:30, schema/mysql/v8/temporal/schema.sql:212).
- Visibility is a separate store in every backend: SQL `executions_visibility` with generated search-attribute columns and per-column indexes, and Elasticsearch `temporal_visibility_v1*` index templates `v0`–`v14` evolved only by additive `upgrade.sh` mappings plus `v1/reindex`/`rollback` scripts (schema/mysql/v8/visibility/schema.sql:1, schema/elasticsearch/visibility/versioned/v1/reindex.sh:1, schema/elasticsearch/visibility/versioned/v14/upgrade.sh:24).
- Pinned release versions are `cassandra Version = "1.13"` (schema/cassandra/version.go:6), `mysql/v8 Version = "1.19"` / `VisibilityVersion = "1.14"` (schema/mysql/v8/version.go:6, schema/mysql/v8/version.go:9), `postgresql/v12 Version = "1.19"` / `VisibilityVersion = "1.14"` (schema/postgresql/v12/version.go:6, schema/postgresql/v12/version.go:10), and `sqlite Version = "0.11"` / `VisibilityVersion = "0.1"` (schema/sqlite/version.go:5).
- `schema/embed.go` embeds everything (`//go:embed *`, `var assets embed.FS`, `func Assets()`, `func PathsByDir(dbSubDir string)`, `func PathsByDB(dbName string)`, `func ElasticsearchClusterSettings()`, `func ElasticsearchIndexTemplate()` pinned to `v14/index_template_v7.json`) and `schema/sqlite/setup.go` embeds `v3/temporal/schema.sql` / `v3/visibility/schema.sql` with `SetupSchema`, `SetupSchemaOnDB`, `CreateNamespaces`, `NewNamespaceConfig` (schema/embed.go:12, schema/embed.go:16, schema/embed.go:21, schema/embed.go:43, schema/embed.go:59, schema/sqlite/setup.go:12).
- Truncated in this chunk (contents not fully visible, not guessed): `schema/mysql/v8/temporal/schema.sql`, `schema/mysql/v8/visibility/schema.sql`, `schema/postgresql/v12/temporal/schema.sql`, `schema/postgresql/v12/visibility/schema.sql`, `schema/postgresql/v12/visibility/versioned/v1.2/advanced_visibility.sql`, `schema/sqlite/v3/visibility/schema.sql`.
---
## Cassandra core snapshot
Holds the live keyspace plus the base `v1.0` image and the `README` workflow (schema/cassandra/README.md:9, schema/cassandra/temporal/keyspace.cql:1, schema/cassandra/temporal/schema.cql:1, schema/cassandra/temporal/versioned/v1.0/schema.cql:1).

Verbatim layout (schema/cassandra/README.md:11):
```
./schema
   - keyspace1/
   - keyspace2/
        - keyspace.cql     -- Contains the keyspace definition
        - schema.cql       -- Contains the latest & greatest snapshot of the schema for the keyspace
        - versioned
             - v0.1/
             - v0.2/       -- One directory per schema version change
             - v1.0/
                - manifest.json   -- json file describing the change
                - changes.cql     -- changes in this version, only [CREATE, ALTER] commands are allowed
```

Verbatim keyspace (schema/cassandra/temporal/keyspace.cql:1):
```cql
CREATE KEYSPACE IF NOT EXISTS temporal WITH replication = { 'class' : 'SimpleStrategy', 'replication_factor' : 1};
```

Core tables in the snapshot (schema/cassandra/temporal/schema.cql:7, schema/cassandra/temporal/schema.cql:58, schema/cassandra/temporal/schema.cql:72, schema/cassandra/temporal/schema.cql:83, schema/cassandra/temporal/schema.cql:101):
```cql
CREATE TYPE serialized_event_batch (
  encoding_type text,
  version       int,
  data          blob
);
CREATE TABLE executions (
  shard_id                       int,
  type                           int, -- enum RowType { Shard, Execution, TransferTask, TimerTask, ReplicationTask, VisibilityTask}
  ...
  PRIMARY KEY  (shard_id, type, namespace_id, workflow_id, run_id, visibility_ts, task_id)
) WITH COMPACTION = {
    'class': 'org.apache.cassandra.db.compaction.LeveledCompactionStrategy'
  };
CREATE TABLE history_node (
  tree_id           uuid,
  branch_id         uuid,
  node_id           bigint,
  txn_id            bigint,
  prev_txn_id       bigint, -- point to the previous node: event chaining
  data                blob,
  data_encoding       text,
  PRIMARY KEY ((tree_id), branch_id, node_id, txn_id )
) WITH CLUSTERING ORDER BY (branch_id ASC, node_id ASC, txn_id DESC)
```

## Cassandra versioned migrations (v1.0–v1.13)
Each version carries a `manifest.json`; the chain ends at `Version = "1.13"` (schema/cassandra/version.go:6).

| File | `Description` / change |
|---|---|
| `schema/cassandra/temporal/versioned/v1.0/manifest.json:3` | `base version of schema` → `schema.cql` |
| `schema/cassandra/temporal/versioned/v1.1/manifest.json:4` | `schema update for cluster metadata` → `ALTER TABLE cluster_metadata ADD data blob;` (schema/cassandra/temporal/versioned/v1.1/cluster_metadata.cql:1) |
| `schema/cassandra/temporal/versioned/v1.2/manifest.json:4` | `schema update for RPC replication` → `ALTER TABLE queue ADD message_encoding text;` (schema/cassandra/temporal/versioned/v1.2/queue.cql:1) |
| `schema/cassandra/temporal/versioned/v1.3/manifest.json:4` | `Schema update to deprecate Kafka` → `ALTER TABLE executions ADD visibility_task_data blob;` (schema/cassandra/temporal/versioned/v1.3/visibility.cql:1) |
| `schema/cassandra/temporal/versioned/v1.4/manifest.json:4` | `schema update for cluster metadata cleanup` → drops `replication_metadata` (schema/cassandra/temporal/versioned/v1.4/executions.cql:1) |
| `schema/cassandra/temporal/versioned/v1.5/manifest.json:4` | `schema update for execution & history node table version` → `ALTER TABLE history_node ADD prev_txn_id bigint;` (schema/cassandra/temporal/versioned/v1.5/event.cql:1) and `ALTER TABLE executions Add db_record_version bigint;` (schema/cassandra/temporal/versioned/v1.5/executions.cql:1) |
| `schema/cassandra/temporal/versioned/v1.6/manifest.json:4` | `create cluster metadata info table … and add tiered storage queue into executions` (schema/cassandra/temporal/versioned/v1.6/cluster_metadata_info.cql:1, schema/cassandra/temporal/versioned/v1.6/executions.cql:1) |
| `schema/cassandra/temporal/versioned/v1.7/manifest.json:4` | `drop unused columns and add history task columns in executions` → `ADD task_data blob;` (schema/cassandra/temporal/versioned/v1.7/executions.cql:1) |
| `schema/cassandra/temporal/versioned/v1.8/manifest.json:4` | `add storage for update records and create task_queue_user_data table` (schema/cassandra/temporal/versioned/v1.8/task_queue_user_data.cql:1) |
| `schema/cassandra/temporal/versioned/v1.9/manifest.json:4` | `Add queues and queue_messages tables for Queue V2` (schema/cassandra/temporal/versioned/v1.9/queues.cql:1) |
| `schema/cassandra/temporal/versioned/v1.10/manifest.json:4` | `create nexus_incoming_services table` (schema/cassandra/temporal/versioned/v1.10/nexus_incoming_services.cql:1) |
| `schema/cassandra/temporal/versioned/v1.11/manifest.json:4` | `Replace nexus_incoming_services table with nexus_endpoints table` → `DROP TABLE nexus_incoming_services;` (schema/cassandra/temporal/versioned/v1.11/nexus_endpoints.cql:1) |
| `schema/cassandra/temporal/versioned/v1.12/manifest.json:4` | `Add the chasm_node_map to the executions table` → `ALTER TABLE executions ADD chasm_node_map map<text, blob>;` (schema/cassandra/temporal/versioned/v1.12/chasm_node_map.cql:1) |
| `schema/cassandra/temporal/versioned/v1.13/manifest.json:4` | `Adds tasks_v2 table for fairness tasks` with `(pass, task_id) are monotonically increasing` and stride-scheduling comment (schema/cassandra/temporal/versioned/v1.13/tasks_v2.cql:1) |

`manifest.json` format (schema/cassandra/README.md:37, schema/cassandra/temporal/versioned/v1.0/manifest.json:1):
```json
{
    "CurrVersion": "1.0",
    "MinCompatibleVersion": "1.0",
    "Description": "base version of schema",
    "SchemaUpdateCqlFiles": [
        "schema.cql"
    ]
}
```

| Manifest field | Meaning per README |
|---|---|
| `CurrVersion` | This change's schema version (schema/cassandra/README.md:40) |
| `MinCompatibleVersion` | Minimum schema version the code can handle (schema/cassandra/README.md:40) |
| `Description` | Human-readable change summary (schema/cassandra/temporal/versioned/v1.1/manifest.json:4) |
| `SchemaUpdateCqlFiles` | List of `.cql` files with `CREATE`/`ALTER` commands (schema/cassandra/README.md:41) |

Verbatim fairness table (schema/cassandra/temporal/versioned/v1.13/tasks_v2.cql:8):
```cql
CREATE TABLE tasks_v2
(
  namespace_id        uuid,
  task_queue_name     text,
  task_queue_type     int, -- enum TaskQueueType {ActivityTask, WorkflowTask}
  type                int, -- enum rowType {Task, TaskQueue} and subqueue id
  pass                bigint, -- pass for tasks (see stride scheduling algorithm for fairness)
  task_id             bigint, -- unique identifier for tasks
  range_id            bigint, -- used to ensure that only one process can write to the table
  ack_level           bigint, -- ack level for the task queue
  task                blob,
  task_encoding       text,
  task_queue          blob,
  task_queue_encoding text,
  PRIMARY KEY ((namespace_id, task_queue_name, task_queue_type), type, pass, task_id)
) WITH COMPACTION = {
    'class': 'org.apache.cassandra.db.compaction.LeveledCompactionStrategy'
    };
```

## MySQL (v8 temporal + visibility)
`CREATE DATABASE temporal CHARACTER SET utf8mb4;` (schema/mysql/v8/temporal/database.sql:1) and `CREATE DATABASE temporal_visibility CHARACTER SET utf8mb4;` (schema/mysql/v8/visibility/database.sql:1); pinned at `Version = "1.19"`, `VisibilityVersion = "1.14"` (schema/mysql/v8/version.go:6, schema/mysql/v8/version.go:9).

Temporal tables in the snapshot (schema/mysql/v8/temporal/schema.sql:1, schema/mysql/v8/temporal/schema.sql:21, schema/mysql/v8/temporal/schema.sql:30, schema/mysql/v8/temporal/schema.sql:96):
```sql
CREATE TABLE namespaces(
  partition_id INT NOT NULL,
  id BINARY(16) NOT NULL,
  name VARCHAR(255) UNIQUE NOT NULL,
  notification_version BIGINT NOT NULL,
  data MEDIUMBLOB NOT NULL,
  data_encoding VARCHAR(16) NOT NULL,
  is_global TINYINT(1) NOT NULL,
  PRIMARY KEY(partition_id, id)
);
CREATE TABLE shards (
  shard_id INT NOT NULL,
  range_id BIGINT NOT NULL,
  data MEDIUMBLOB NOT NULL,
  data_encoding VARCHAR(16) NOT NULL,
  PRIMARY KEY (shard_id)
);
CREATE TABLE executions(
  shard_id INT NOT NULL,
  namespace_id BINARY(16) NOT NULL,
  workflow_id VARCHAR(255) NOT NULL,
  run_id BINARY(16) NOT NULL,
  next_event_id BIGINT NOT NULL,
  last_write_version BIGINT NOT NULL,
  data MEDIUMBLOB NOT NULL,
  data_encoding VARCHAR(16) NOT NULL,
  state MEDIUMBLOB NOT NULL,
  state_encoding VARCHAR(16) NOT NULL,
  db_record_version BIGINT NOT NULL DEFAULT 0,
  PRIMARY KEY (shard_id, namespace_id, workflow_id, run_id)
);
```

Later temporal deltas include `v1.10/task_queue_user_data.sql` + `build_id_to_task_queue` (schema/mysql/v8/temporal/versioned/v1.10/task_queue_user_data.sql:1), `v1.11/queues.sql` Queue V2 (schema/mysql/v8/temporal/versioned/v1.11/queues.sql:1), `v1.12/nexus_incoming_services.sql` then `v1.13/nexus_endpoints.sql` with `DROP TABLE nexus_incoming_services;` (schema/mysql/v8/temporal/versioned/v1.13/nexus_endpoints.sql:1), `v1.14 add_current_executions_start_time.sql: ALTER TABLE current_executions ADD COLUMN start_time DATETIME(6) NULL;` (schema/mysql/v8/temporal/versioned/v1.14/add_current_executions_start_time.sql:1), `v1.17/add_chasm_node_maps.sql` (schema/mysql/v8/temporal/versioned/v1.17/add_chasm_node_maps.sql:1), `v1.18/tasks_v2.sql` fairness pair `tasks_v2`/`task_queues_v2` (schema/mysql/v8/temporal/versioned/v1.18/tasks_v2.sql:1), and `v1.19/current_chasm_executions.sql` (schema/mysql/v8/temporal/versioned/v1.19/current_chasm_executions.sql:1).

Visibility head (schema/mysql/v8/visibility/schema.sql:1):
```sql
CREATE TABLE executions_visibility (
  namespace_id            CHAR(64)      NOT NULL,
  run_id                  CHAR(64)      NOT NULL,
  _version                BIGINT        NOT NULL DEFAULT 0, -- increasing version, used to reject upserts which are out of order
  start_time              DATETIME(6)   NOT NULL,
  ...
  search_attributes       JSON          NULL,
```

## PostgreSQL (v12 temporal + visibility)
`CREATE DATABASE temporal_visibility;` (schema/postgresql/v12/visibility/database.sql:1); pinned at `Version = "1.19"`, `VisibilityVersion = "1.14"` (schema/postgresql/v12/version.go:6, schema/postgresql/v12/version.go:10). The `v1.0/schema.sql` base, `v1.1/cluster_metadata.sql`, `v1.2/queue.sql`, `v1.3/visibility_tasks.sql`, `v1.5/event.sql` + `executions.sql` + `cluster_membership.sql`, `v1.7/cluster_metadata_info.sql`, `v1.9/history_tasks_table.sql`, `v1.11/queue_v2.sql`, `v1.12/nexus_incoming_services.sql`, `v1.13/nexus_endpoints.sql`, `v1.17/add_chasm_node_maps.sql`, `v1.18/tasks_v2.sql`, `v1.19/current_chasm_executions.sql` mirror MySQL (schema/postgresql/v12/temporal/versioned/v1.0/manifest.json:2, schema/postgresql/v12/temporal/versioned/v1.11/manifest.json:2, schema/postgresql/v12/temporal/versioned/v1.19/manifest.json:4).

Verbatim endpoint tables (schema/postgresql/v12/temporal/schema.sql:150):
```sql
CREATE TABLE nexus_endpoints (
    id            BYTEA NOT NULL,
    data          BYTEA NOT NULL,  -- temporal.server.api.persistence.v1.NexusEndpoint
    data_encoding VARCHAR(16) NOT NULL, -- Encoding type used for serialization, in practice this should always be proto3
    version       BIGINT NOT NULL,      -- Version of this row, used for optimistic concurrency
    PRIMARY KEY (id)
);
```

Visibility deltas use Postgres-native types: `TSVECTOR`/`JSONB` generated columns and `GIN` indexes, e.g. `v1.2/advanced_visibility.sql` adds `Keyword05 … Keyword10`, `Text01 … Text03`, `KeywordList01 … KeywordList03` and `CREATE INDEX by_text_01 ON executions_visibility USING GIN (namespace_id, Text01);` (schema/postgresql/v12/visibility/versioned/v1.2/advanced_visibility.sql:10).

## SQLite (v3 + setup helpers)
Pinned at `Version = "0.11"`, `VisibilityVersion = "0.1"` (schema/sqlite/version.go:5). Temporal migrations are `v0.2/task_queue_user_data.sql`, `v0.3/queue_v2.sql`, `v0.4/nexus_incoming_services.sql`, `v0.5/nexus_endpoints.sql`, `v0.9/add_chasm_node_maps.sql`, `v0.10/tasks_v2.sql`, `v0.11/current_chasm_executions.sql` (schema/sqlite/v3/temporal/versioned/v0.2/manifest.json:2, schema/sqlite/v3/temporal/versioned/v0.10/manifest.json:2, schema/sqlite/v3/temporal/versioned/v0.11/manifest.json:2). `schema/sqlite/LICENSE` is present (schema/sqlite/LICENSE:1).

Verbatim embedding + setup (schema/sqlite/setup.go:12, schema/sqlite/setup.go:20, schema/sqlite/setup.go:34):
```go
//go:embed v3/temporal/schema.sql
executionSchema []byte
//go:embed v3/visibility/schema.sql
visibilitySchema []byte
func SetupSchema(cfg *config.SQL) error {
func SetupSchemaOnDB(db sqlplugin.AdminDB) error {
type NamespaceConfig struct {
	Detail *persistencespb.NamespaceDetail
	IsGlobal bool
}
func CreateNamespaces(cfg *config.SQL, namespaces ...*NamespaceConfig) error {
func NewNamespaceConfig(
	activeClusterName string,
	namespace string,
	global bool,
	customSearchAttributes map[string]enumspb.IndexedValueType,
) (*NamespaceConfig, error) {
```

## Elasticsearch visibility (v0–v14)
`cluster_settings_v7.json` sets `{"persistent": {"action.auto_create_index": "false"}}` (schema/elasticsearch/visibility/cluster_settings_v7.json:2). `v0/index_template_v7.json` uses `temporal-visibility-*` with nested `Attr` (`TemporalChangeVersion`, `CustomNamespace`, `Operator`, `BinaryChecksums`) while `v1/index_template_v7.json` switches to `temporal_visibility_v1*` with flat fields, `date_nanos` times, and `sort.field: [CloseTime, StartTime, RunId]` (schema/elasticsearch/visibility/versioned/v0/index_template_v7.json:4, schema/elasticsearch/visibility/versioned/v1/index_template_v7.json:4, schema/elasticsearch/visibility/versioned/v1/index_template_v7.json:21).

`v1` ships a full reindex/rollback pair driven by env vars `ES_SCHEME`, `ES_SERVER`, `ES_PORT`, `ES_USER`, `ES_PWD`, `ES_VERSION`, `ES_VIS_INDEX_V0`, `ES_VIS_INDEX_V1`, `CUSTOM_SEARCH_ATTRIBUTES`, `AUTO_CONFIRM`, `SLICES_COUNT` (schema/elasticsearch/visibility/versioned/v1/reindex.sh:15, schema/elasticsearch/visibility/versioned/v1/rollback.sh:11). Later versions are additive mapping upgrades only (schema/elasticsearch/visibility/versioned/v2/upgrade.sh:20, schema/elasticsearch/visibility/versioned/v10/upgrade.sh:20, schema/elasticsearch/visibility/versioned/v14/upgrade.sh:24). Notable additions: `v2: TemporalScheduledStartTime/ById/Paused`, `v10: TemporalReportedProblems`, `v11: TemporalBool/Datetime/Double/Int/Keyword*`, `v12: TemporalLowCardinalityKeyword01`, `v13: TemporalUsedWorkerDeploymentVersions`, `v14: TemporalExternalPayloadSizeBytes/Count` (schema/elasticsearch/visibility/versioned/v10/upgrade.sh:1, schema/elasticsearch/visibility/versioned/v11/upgrade.sh:20, schema/elasticsearch/visibility/versioned/v12/upgrade.sh:20, schema/elasticsearch/visibility/versioned/v13/upgrade.sh:20, schema/elasticsearch/visibility/versioned/v14/upgrade.sh:24).

## Embedding and discovery layer
Verbatim (schema/embed.go:12, schema/embed.go:16, schema/embed.go:21, schema/embed.go:43, schema/embed.go:51, schema/embed.go:59):
```go
//go:embed *
var assets embed.FS
func Assets() fs.FS {
func PathsByDir(dbSubDir string) []string {
func PathsByDB(dbName string) []string {
	if dbName == "sql" {
		return append(PathsByDir("mysql"), PathsByDir("postgresql")...)
	}
	return PathsByDir(dbName)
}
func ElasticsearchClusterSettings() (string, error) {
	data, err := assets.ReadFile("elasticsearch/visibility/cluster_settings_v7.json")
func ElasticsearchIndexTemplate() (string, error) {
	data, err := assets.ReadFile("elasticsearch/visibility/versioned/v14/index_template_v7.json")
```
`PathsByDir` walks `dbSubDir` and collects every parent of a `versioned` directory, then `SkipDir` (schema/embed.go:21). `embed_test.go` asserts `cassandra/temporal`, `mysql/v8/temporal`, `mysql/v8/visibility`, `postgresql/v12/temporal`, `postgresql/v12/visibility` and that the embedded template equals the `index_template_v7.json` symlink target (schema/embed_test.go:13, schema/embed_test.go:32).

**Covers:** `schema/cassandra/`, `schema/elasticsearch/visibility/`, `schema/embed.go`, `schema/embed_test.go`, `schema/mysql/v8/`, `schema/postgresql/v12/`, `schema/sqlite/`
