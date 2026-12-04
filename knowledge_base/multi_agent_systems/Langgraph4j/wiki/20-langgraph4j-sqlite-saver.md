> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# langgraph4j-sqlite-saver
**In one sentence:** JDBC-backed SQLite checkpoint saver for LangGraph4j that persists resumable graph threads and checkpoints in a local SQLite file via two versioned schemas (V1 `SQLiteSaver` and V2 `SQLiteSaverV2`).
## Key points
- Ships Maven artifact `org.bsc.langgraph4j:langgraph4j-sqlite-saver:1.9.3` (`langgraph4j::sqlite::saver`, `jar` packaging) on Java 17+ with bundled `org.xerial:sqlite-jdbc:3.53.2.0` (langgraph4j-sqlite-saver/pom.xml:14, langgraph4j-sqlite-saver/pom.xml:456, langgraph4j-sqlite-saver/README.md:29).
- Provides two saver implementations: V1 `SQLiteSaver` (active/released thread rows, simple release) and V2 `SQLiteSaverV2` (live rows plus release tags, error tags, interruption metadata) (langgraph4j-sqlite-saver/README.md:13).
- Shared base `AbstractSQLiteSaver extends AbstractCheckpointSaver implements LG4JLoggable` owns `DataSource` construction, multi-serializer state codec, and schema init, while concrete savers supply versioned SQL resource paths (AbstractSQLiteSaver.java:21, AbstractSQLiteSaver.java:652).
- Persists `LG4JThread` + `LG4JCheckpoint` in V1 and `LG4JThread` + `LG4JThreadTag` + `LG4JCheckpoint` in V2, with Base64-encoded `state_data TEXT` plus `state_content_type` serializer selection and `PRAGMA foreign_keys = ON` on every connection (langgraph4j-sqlite-saver/SAVER_V1.md:40, langgraph4j-sqlite-saver/SAVER_V2.md:35, AbstractSQLiteSaver.java:829).
- V1 release flips `LG4JThread.is_released` to `1` and `tag(config, version)` returns `Optional.empty()`; V2 release copies the live row into `LG4JThreadTag` with next `released_version`, deletes the live row, and serves history via `tag(config, version)` (SQLiteSaver.java:981, SQLiteSaverV2.java:1065, AbstractSQLiteSaverV2.java:891).
- V1 `registerInterruption(...)` is a no-op returning `completedFuture(interruptionMetadata)`; V2 `registerInterruption(...)` sets `is_interrupted = 1` and stores the reason in `message` (SQLiteSaver.java:1003, SQLiteSaverV2.java:1129).
- Read-only `SQLiteSaverV2Dashboard` exposes `selectAllThreads()` / `selectAllTags()` with `ThreadRecord` / `TagRecord` and performs no schema init or release writes (SQLiteSaverV2Dashboard.java:1212, SQLiteSaverV2Dashboard.java:1281).
- One test source was truncated in the chunk: `src/test/java/JtSQLiteSaverDashboardApp.java` (559 lines, `... (truncated, 8524 more characters)` at chunk line 1885); all other 20 files were present in full.
---
## Build and dependencies
Artifact `langgraph4j-sqlite-saver`, `jar` packaging, `SQLite Saver for LangGraph4j` (langgraph4j-sqlite-saver/pom.xml:20):

```xml
<artifactId>langgraph4j-sqlite-saver</artifactId>
<packaging>jar</packaging>
```

Parent `org.bsc.langgraph4j:langgraph4j-parent:1.9.3` (langgraph4j-sqlite-saver/pom.xml:414). Compile dependencies are `langgraph4j-core`, `org.xerial:sqlite-jdbc:3.53.2.0`, and `org.jspecify:jspecify` (langgraph4j-sqlite-saver/pom.xml:446). Requires Java 17+, SQLite via `sqlite-jdbc`, and a LangGraph4j `StateSerializer` for the persisted state (langgraph4j-sqlite-saver/README.md:29). Test scope adds `spring-boot-starter-web`, `langgraph4j-ag-ui-springboot`, `langgraph4j-core` test-jar, `jackson-databind:2.21.1`, JUnit 5 (`junit-jupiter`, `junit-jupiter-params`), `slf4j-jdk14`, and `com.ag-ui.community:java-client:0.1.1` (langgraph4j-sqlite-saver/pom.xml:464). Compiler config excludes `**/Jt*` from tests; profile `javelit` on JDK `[21,)` adds test-scoped `langgraph4j-javelit` (langgraph4j-sqlite-saver/pom.xml:516, langgraph4j-sqlite-saver/pom.xml:531).

**Covers:** `langgraph4j-sqlite-saver/pom.xml`

## Configuration (both versions)
Both savers share the same builder options (langgraph4j-sqlite-saver/README.md:53):

| Option | Description |
|---|---|
| `stateSerializer(...)` | Registers a serializer for checkpoint state; at least one is required (langgraph4j-sqlite-saver/README.md:57) |
| `databasePath(...)` | Creates internal datasource as `jdbc:sqlite:<databasePath>` (langgraph4j-sqlite-saver/README.md:58) |
| `url(...)` | Creates internal datasource from a full JDBC URL (langgraph4j-sqlite-saver/README.md:59) |
| `config(...)` | Supplies `SQLiteConfig` for the internally created datasource (langgraph4j-sqlite-saver/README.md:60) |
| `datasource(...)` | Uses an externally managed `DataSource`; when supplied, `databasePath`, `url`, and `config` are not used (langgraph4j-sqlite-saver/README.md:61) |
| `createTables(true)` | Runs the version's migration SQL during construction (langgraph4j-sqlite-saver/README.md:62) |
| `dropTablesFirst(true)` | Drops saver tables before creating them; also enables `createTables` (langgraph4j-sqlite-saver/README.md:63) |
| `plainTextStateSerializerLegacyMode(true)` | Compatibility mode for legacy `PlainTextStateSerializer` payloads saved as serialized strings (langgraph4j-sqlite-saver/README.md:64) |

The saver enables foreign-key enforcement on its own connections with `PRAGMA foreign_keys = ON` (langgraph4j-sqlite-saver/README.md:66). New applications should use V2; use V1 only for compatibility with an existing V1 schema or `SQLiteSaver`-based code (langgraph4j-sqlite-saver/README.md:96). Quick start for V2 (langgraph4j-sqlite-saver/README.md:77):

```java
var saver = SQLiteSaverV2.builder()
        .databasePath("target/lg4j-store.db")
        .stateSerializer(new ObjectStreamStateSerializer<>(AgentState::new))
        .createTables(true)
        .build();
```

then `CompileConfig.builder().checkpointSaver(saver).build()` and `graph.compile(compileConfig)` (langgraph4j-sqlite-saver/README.md:87).

**Covers:** `langgraph4j-sqlite-saver/README.md`

## AbstractSQLiteSaver — shared base
`public abstract class AbstractSQLiteSaver extends AbstractCheckpointSaver implements LG4JLoggable` (AbstractSQLiteSaver.java:21). Nested `AbstractBuilder<B>` holds (AbstractSQLiteSaver.java:23):

```java
public Map<String, StateSerializer<? extends AgentState>> stateSerializerMap = new LinkedHashMap<>(2);
String url;
String databasePath;
boolean createTables;
boolean dropTablesFirst;
DataSource datasource;
boolean plainTextStateSerializerLegacyMode = false;
SQLiteConfig config;
```

Builder methods are `stateSerializer(...)` (keyed by `stateSerializer.contentType()`), `plainTextStateSerializerLegacyMode(mode)`, `url(url)`, `config(config)`, `databasePath(databasePath)`, `datasource(datasource)`, `createTables(createTables)`, `dropTablesFirst(dropTablesFirst)` (AbstractSQLiteSaver.java:590). The legacy-mode javadoc states it saves the JSON payload as binary format (a serialized java String) and is ignored when the serializer is not a `PlainTextStateSerializer` implementation (AbstractSQLiteSaver.java:595). Constructor: when `builder.datasource != null` use it, else build `new SQLiteDataSource(ofNullable(builder.config).orElseGet(SQLiteConfig::new))` with `url` or `"jdbc:sqlite:".concat(databasePath)` (both `requireNotBlank`-checked); throws `IllegalArgumentException("no stateSerializer provided")` when the map is empty; then `SqlResource.Commands.load(sqlCommandsResourcePath())` and `initTable(dropTablesFirst, createTables || dropTablesFirst)` (AbstractSQLiteSaver.java:652).

Abstract hooks (AbstractSQLiteSaver.java:678):

```java
protected abstract String sqlCommandsResourcePath();
protected abstract String sqlInitResourcePath();
```

`initTable` loads `sqlInitResourcePath()` and in one transaction executes `sqlDropTables` and/or `sqlCreateTables` command groups via `Statement` (AbstractSQLiteSaver.java:682). State codec: `encodeState` uses the first-added serializer via `stateSerializer.writeDataAsString(data)`; `decodeState(binaryPayload, contentType)` looks up `stateSerializerMap.get(contentType)` and throws `IllegalStateException("Content Type used for store state '%s' has not been provided!")` when absent (AbstractSQLiteSaver.java:713, AbstractSQLiteSaver.java:720). `loadCheckpoints` binds `threadId(config)` to `sqlQueryCheckpoints` and maps columns to `Checkpoint.builder().id(rs.getString(1)).nodeId(...).nextNodeId(...).state(decodeState(...)).build()` (AbstractSQLiteSaver.java:731). `insertCheckpoint` runs `sqlUpsertThread` (binds logical thread name, reads `thread_id` via `RETURNING`, throws `SQLException("No LG4JThread found ...")` when empty) then `sqlInsertCheckpoint` binding `checkpoint.id()`, null parent, numeric row id, `nodeId`, `nextNodeId`, `encodeState(...)`, `encoderStateSerializer().contentType()` (AbstractSQLiteSaver.java:759). `insertedCheckpoint` wraps `insertCheckpoint` in `execTransaction`; `updatedCheckpoint` runs `sqlUpdateCheckpoint` (rebinding id/node/next/state by `config.checkPointId()`) when a checkpoint id is present, else inserts (AbstractSQLiteSaver.java:799, AbstractSQLiteSaver.java:807). `exec` sets auto-commit true plus `sqlEnableForeignKeys`; `execTransaction` sets auto-commit false, rolls back and logs `Error executing statement` on failure, then commits and restores the prior auto-commit mode (AbstractSQLiteSaver.java:829, AbstractSQLiteSaver.java:840).

**Covers:** `langgraph4j-sqlite-saver/src/main/java/org/bsc/langgraph4j/checkpoint/AbstractSQLiteSaver.java`

## SQLiteSaver (V1)
`public class SQLiteSaver extends AbstractSQLiteSaver` with `Builder extends AbstractBuilder<Builder>` (`build() throws Exception`) and `builder()` factory (SQLiteSaver.java:954). Pins (SQLiteSaver.java:972):

```java
protected final String sqlCommandsResourcePath() { return "db/v1.0__commands.sql"; }
protected final String sqlInitResourcePath() { return "db/migration/v1.0__init.sql"; }
```

V1 stores each active thread in `LG4JThread` and history in `LG4JCheckpoint`; schema defined in `src/main/resources/db/migration/v1.0__init.sql` (langgraph4j-sqlite-saver/SAVER_V1.md:110, langgraph4j-sqlite-saver/SAVER_V1.md:116). `thread_name` is the logical name while the row id is `INTEGER PRIMARY KEY AUTOINCREMENT` referenced by checkpoints (langgraph4j-sqlite-saver/SAVER_V1.md:148). Save flow: insert unreleased `LG4JThread` row if absent, read the row id with `RETURNING`, insert `LG4JCheckpoint` with checkpoint/node ids, Base64-encoded payload in `state_data TEXT`, and serializer content type (langgraph4j-sqlite-saver/SAVER_V1.md:150). `releaseCheckpoints` executes `sqlReleaseThread` (`UPDATE LG4JThread SET is_released = 1 WHERE thread_name = ?`) and returns `new Tag(threadId, checkpoints)`; `releaseCheckpointsOnError` delegates with null message (SQLiteSaver.java:981, SQLiteSaver.java:998). Release keeps checkpoint rows but normal V1 loading only searches unreleased rows (`WHERE thread_name = ? AND is_released = 0`) (langgraph4j-sqlite-saver/SAVER_V1.md:162). `registerInterruption` completes without touching the database and `tag(config, version)` returns `Optional.empty()` (SQLiteSaver.java:1003, SQLiteSaver.java:1008). V1 limits: no release-tag table or versioned lookup, no persistent interruption state, at most one active row per `thread_name`, booleans as checked `0`/`1` integers, `checkpoint_id` unique but not the table primary key (langgraph4j-sqlite-saver/SAVER_V1.md:167). Builder by path, URL, or existing `SQLiteDataSource`, then `CompileConfig.builder().checkpointSaver(saver).releaseThread(false).build()` (langgraph4j-sqlite-saver/SAVER_V1.md:176).

**Covers:** `langgraph4j-sqlite-saver/src/main/java/org/bsc/langgraph4j/checkpoint/SQLiteSaver.java`, `langgraph4j-sqlite-saver/SAVER_V1.md`

## SQLiteSaverV2 (V2)
`public class SQLiteSaverV2 extends AbstractSQLiteSaverV2` with matching `Builder`/`builder()` (SQLiteSaverV2.java:1038). Pins `db/v2.0__commands.sql` and `db/migration/v2.0__init.sql` (SQLiteSaverV2.java:1056). V2 keeps only active executions in `LG4JThread` (`thread_name` unique), archives releases in `LG4JThreadTag`, and leaves `LG4JCheckpoint.thread_id` without an active foreign key so released rows keep referencing the archived numeric id after the live row is deleted (langgraph4j-sqlite-saver/SAVER_V2.md:289, langgraph4j-sqlite-saver/SAVER_V2.md:280). Save flow inserts/refreshes the live row and reads `thread_id` with `RETURNING` before inserting the checkpoint (langgraph4j-sqlite-saver/SAVER_V2.md:291). Release (`internalReleaseCheckpoints`) in one `execTransaction`: execute `sqlReleaseThread_insertTag` (computes `MAX(released_version)+1` per `thread_name`, sets `is_error` 0/1, message from `GraphRunnerException` cause or raw exception, copies `created_at`), read `thread_id` from `RETURNING`, then `sqlReleaseThread_deleteThread` (`DELETE FROM LG4JThread WHERE thread_id = ?`); `releaseCheckpoints` passes the message with null exception and `releaseCheckpointsOnError` passes the exception (SQLiteSaverV2.java:1065, SQLiteSaverV2.java:1118, SQLiteSaverV2.java:1124). `registerInterruption` runs `sqlInterruptThread` (`UPDATE LG4JThread SET is_interrupted = 1, message = ? WHERE thread_name = ? AND is_interrupted = 0`), binding `interruptionMetadata.reason().orElse("No reason provided")`, returning `completedFuture` or `failedFuture(e)` (SQLiteSaverV2.java:1129). `tag(config, version)` (in `AbstractSQLiteSaverV2`) loads released checkpoints from `LG4JThreadTag`, honoring optional `THREAD_ROW_ID = "SQLITE_THREAD_ROW_ID"` metadata via `addThreadRowId(config, threadRowId)` and null-version binding (AbstractSQLiteSaverV2.java:879, AbstractSQLiteSaverV2.java:891). Usage: `saver.tag(RunnableConfig.builder().threadId("customer-support-thread").build(), 1)` (langgraph4j-sqlite-saver/SAVER_V2.md:314). V2 limits: not schema-compatible with V1, no FK on checkpoint `thread_id` (intentional, cleanup must account for it), unique live `thread_name` shared by concurrent executions, live loads read `LG4JThread` while released loads go through `tag(...)`, booleans as `0`/`1`, `checkpoint_id` unique but not PK (langgraph4j-sqlite-saver/SAVER_V2.md:326). Managed-migration resource is `src/main/resources/db/migration/v2.0__init.sql`, also used by `createTables(true)` (langgraph4j-sqlite-saver/SAVER_V2.md:399).

**Covers:** `langgraph4j-sqlite-saver/src/main/java/org/bsc/langgraph4j/checkpoint/SQLiteSaverV2.java`, `langgraph4j-sqlite-saver/src/main/java/org/bsc/langgraph4j/checkpoint/AbstractSQLiteSaverV2.java`, `langgraph4j-sqlite-saver/SAVER_V2.md`

## SQLiteSaverV2Dashboard (read-only view)
`public class SQLiteSaverV2Dashboard extends AbstractSQLiteSaverV2` with its own `Builder` (SQLiteSaverV2Dashboard.java:1169). Records (SQLiteSaverV2Dashboard.java:1183):

```java
public record ThreadRecord(int id, String name, boolean isInterrupted, String message, String createdAt) {}
public record TagRecord(int id, String name, int version, int parentId, boolean isReleased, boolean isError, String message, String createdAt) {}
```

Uses `db/v2.0__commands.sql` for reads but `sqlInitResourcePath()` returns null and `initTable(...)` is a no-op, so construction never creates schema (SQLiteSaverV2Dashboard.java:1208, SQLiteSaverV2Dashboard.java:1281). `selectAllThreads()` runs `sqlSelectAllThreads` mapping `thread_id`/`thread_name`/`is_interrupted`/`message`/`created_at`; `selectAllTags()` runs `sqlSelectAllTags` mapping `thread_id`/`thread_name`/`released_version`/`parent_thread_id`/`is_released`/`is_error`/`message`/`created_at` (SQLiteSaverV2Dashboard.java:1212, SQLiteSaverV2Dashboard.java:1234). `releaseCheckpoints`, `releaseCheckpointsOnError`, and `registerInterruption` all return null (SQLiteSaverV2Dashboard.java:1266). Dashboard-style builder sets `SQLiteConfig.setReadOnly(true)` with `databasePath` + `config` and no `createTables` (langgraph4j-sqlite-saver/SAVER_V2.md:351).

**Covers:** `langgraph4j-sqlite-saver/src/main/java/org/bsc/langgraph4j/checkpoint/SQLiteSaverV2Dashboard.java`

## SQL schemas and commands
V1 DDL (`v1.0__init.sql:1`): `LG4JThread(thread_id INTEGER PRIMARY KEY AUTOINCREMENT, thread_name TEXT, is_released INTEGER DEFAULT 0 NOT NULL CHECK (is_released IN (0, 1)))` and `LG4JCheckpoint(checkpoint_id TEXT NOT NULL UNIQUE, parent_checkpoint_id TEXT, thread_id INTEGER NOT NULL, node_id, next_node_id, state_data TEXT NOT NULL, state_content_type TEXT NOT NULL, saved_at ...)` with `FOREIGN KEY(thread_id) REFERENCES LG4JThread(thread_id)` plus indexes `idx_lg4jcheckpoint_thread_id`, `idx_lg4jcheckpoint_thread_id_saved_at_desc`, and partial unique `idx_unique_lg4jthread_thread_name_unreleased ... WHERE is_released = 0` (v1.0__init.sql:1). V2 DDL (`v2.0__init.sql:1`): `LG4JThread(thread_id PK AUTOINCREMENT, thread_name TEXT UNIQUE NOT NULL, parent_thread_id INTEGER, is_interrupted CHECK (0,1), message TEXT, created_at ...)` with self-FK on `parent_thread_id`; `LG4JThreadTag(thread_id INTEGER PRIMARY KEY, thread_name, released_version, parent_thread_id, is_released, is_error, message, created_at)`; `LG4JCheckpoint(...)` with no FK; indexes `idx_lg4jcheckpoint_thread_id` and `idx_lg4jcheckpoint_thread_id_saved_at_desc` (v2.0__init.sql:1).

| SQL key | V1 shape | V2 shape |
|---|---|---|
| `sqlDropTables` | drops `LG4JCheckpoint`, `LG4JThread` (v1.0__commands.sql:1) | additionally drops `LG4JThreadTag` (v2.0__commands.sql:1) |
| `sqlQueryCheckpoints` | `matched_thread ... WHERE thread_name = ? AND is_released = 0` join ordered by `saved_at DESC` (v1.0__commands.sql:5) | same without the `is_released` filter (v2.0__commands.sql:5) |
| `sqlUpsertThread` | `INSERT ... ON CONFLICT(thread_name) WHERE is_released = 0 DO UPDATE ... RETURNING thread_id` (v1.0__commands.sql:21) | `ON CONFLICT(thread_name) DO UPDATE ... RETURNING thread_id` (v2.0__commands.sql:21) |
| `sqlInsertCheckpoint` / `sqlUpdateCheckpoint` | 7-column insert; update rebinds id/node/next/state by old `checkpoint_id` (v1.0__commands.sql:28) | identical shapes (v2.0__commands.sql:28) |
| `sqlReleaseThread*` | single `UPDATE LG4JThread SET is_released = 1 WHERE thread_name = ? AND is_released = 0` (v1.0__commands.sql:49) | `sqlReleaseThread_insertTag` (`INSERT INTO LG4JThreadTag ... SELECT ... COALESCE(MAX(released_version),0)+1 ... RETURNING thread_id`) + `sqlReleaseThread_deleteThread` (v2.0__commands.sql:49) |
| `sqlInterruptThread` | absent in V1 | `UPDATE LG4JThread SET is_interrupted = 1, message = ? WHERE thread_name = ? AND is_interrupted = 0` (v2.0__commands.sql:84) |
| `sqlSelectTag` | absent in V1 | `LG4JThreadTag JOIN LG4JCheckpoint ... WHERE %s thread_name = ? AND t.released_version = ? ORDER BY c.saved_at DESC` (v2.0__commands.sql:90) |
| `sqlSelectAllThreads` / `sqlSelectAllTags` | absent in V1 | full-table selects ordered by `created_at DESC` for the dashboard (v2.0__commands.sql:111) |
| `sqlEnableForeignKeys` | `PRAGMA foreign_keys = ON` (v1.0__commands.sql:58) | `PRAGMA foreign_keys = ON` (v2.0__commands.sql:87) |

**Covers:** `langgraph4j-sqlite-saver/src/main/resources/db/migration/v1.0__init.sql`, `langgraph4j-sqlite-saver/src/main/resources/db/migration/v2.0__init.sql`, `langgraph4j-sqlite-saver/src/main/resources/db/v1.0__commands.sql`, `langgraph4j-sqlite-saver/src/main/resources/db/v2.0__commands.sql`

## Tests and demo apps
`SQLiteSaverTest extends AbstractCheckpointSaverTest` reuses a static `SQLiteDataSource` at `jdbc:sqlite:target/SQLiteSaverTest.db` (overriding `@TempDir`) and builds via `SQLiteSaver.builder().datasource(ds).stateSerializer(...).createTables(true).build()` (SQLiteSaverTest.java:10). `SQLiteSaverV2Test extends AbstractCheckpointSaverTest` mirrors this at `target/SQLiteSaverV2Test.db` via `SQLiteSaverV2.builder()` and adds `testLoadCommandsFromResource`, asserting the exact text of `sqlDropTables` and `sqlReleaseThread_insertTag` loaded from `db/v2.0__commands.sql` (SQLiteSaverV2Test.java:10, SQLiteSaverV2Test.java:1984). AG-UI fixtures: `AGUIAbstractAgent.buildSaver` points `SQLiteDataSource` at `~/.langgraph4j/SQLiteSaverTest.db` with `SQLiteSaverV2.builder().datasource(ds).stateSerializer(...).createTables(true)` (AGUIAbstractAgent.java:65); `AGUIAgentHITL("agent-hitl")` compiles a `START -> agent_1 -> agent_2 -> END` graph with `interruptBefore("agent_2")`, while `AGUIAgentWithError("agent-error")` adds an `agent_error` node failing with `GraphRunnerException` behind a conditional edge on `route` (AGUIAgentHITL.java:2170, AGUIAgentWithError.java:2272); registry wires both agents plus an `AGUIJacksonSerializer` bean under Spring Boot (AGUIAgentConfigurations.java:2126). `JtSQLiteSaverDashboardApp.java` (559 lines) demo was truncated in the chunk after the `WorkflowManager.newClient` fragment, so its full dashboard/run-agent flow beyond the visible Threads/Tags panels and checkpoint resume logic is not covered here.

**Covers:** `langgraph4j-sqlite-saver/src/test/java/org/bsc/langgraph4j/checkpoint/SQLiteSaverTest.java`, `langgraph4j-sqlite-saver/src/test/java/org/bsc/langgraph4j/checkpoint/SQLiteSaverV2Test.java`, `langgraph4j-sqlite-saver/src/test/java/org/bsc/langgraph4j/checkpoint/agui/`, `langgraph4j-sqlite-saver/src/test/java/JtSQLiteSaverDashboardApp.java`

**Covers:** `langgraph4j-sqlite-saver/README.md`, `langgraph4j-sqlite-saver/SAVER_V1.md`, `langgraph4j-sqlite-saver/SAVER_V2.md`, `langgraph4j-sqlite-saver/pom.xml`, `langgraph4j-sqlite-saver/src/main/java/org/bsc/langgraph4j/checkpoint/`, `langgraph4j-sqlite-saver/src/main/resources/db/`, `langgraph4j-sqlite-saver/src/test/`
