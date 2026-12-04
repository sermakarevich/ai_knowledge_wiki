> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# langgraph4j-cockroachdb-saver
**In one sentence:** CockroachDB-backed checkpoint saver for LangGraph4j that persists graph thread and checkpoint state over the PostgreSQL wire protocol using PgJDBC and versioned SQL resources.
## Key points
- Publishes Maven artifact `langgraph4j-cockroachdb-saver` (`langgraph4j::cockroachdb::saver`, parent `langgraph4j-parent:1.9.3`) with `jar` packaging (langgraph4j-cockroachdb-saver/pom.xml:10).
- Uses the standard PgJDBC driver `org.postgresql:postgresql:42.7.7` because CockroachDB speaks the PostgreSQL wire protocol (langgraph4j-cockroachdb-saver/pom.xml:44).
- `AbstractCockroachDBSaver` owns datasource construction, state serialization, and schema init, while concrete savers supply versioned SQL paths and persistence operations (AbstractCockroachDBSaver.java:22).
- `CockroachDBSaver` pins SQL resources to `db/v1.1__commands.sql` and `db/migration/v1.1__init.sql` and exposes default SQL port `26257` (CockroachDBSaver.java:52).
- Persists two tables, `LG4JThread` and `LG4JCheckpoint`, with `ON DELETE CASCADE`, partial unique index on unreleased threads, and transactional insert/upsert flows (v1.1__init.sql:1).
- Supports insert (`insertedCheckpoint`) and delete-then-insert (`updatedCheckpoint`) checkpoint writes with explicit `setAutoCommit(false)` / `commit()` / `rollback()` handling (CockroachDBSaver.java:166).
- No files were truncated in the source chunk; all 9 files were present in full.
---
## Build and dependencies
Depends on `langgraph4j-core` (compile), `jspecify`, and PgJDBC; test scope adds JUnit 5, `slf4j-jdk14`, `testcontainers:cockroachdb:1.21.3`, `jackson-databind:2.21.1`, and the `langgraph4j-core` test-jar (langgraph4j-cockroachdb-saver/pom.xml:30).

| Dependency | Version / scope | Purpose |
|---|---|---|
| `org.bsc.langgraph4j:langgraph4j-core` | `${project.parent.version}`, compile | `AbstractCheckpointSaver`, `AgentState`, `StateSerializer` (langgraph4j-cockroachdb-saver/pom.xml:30) |
| `org.postgresql:postgresql` | `42.7.7`, compile | PgJDBC driver used unchanged for CockroachDB wire protocol (langgraph4j-cockroachdb-saver/pom.xml:44) |
| `org.testcontainers:cockroachdb` | `${testcontainers.version}` (`1.21.3`), test | `CockroachContainer` integration tests (langgraph4j-cockroachdb-saver/pom.xml:43) |
| `com.fasterxml.jackson.core:jackson-databind` | `2.21.1`, test | Jackson state serializer on test classpath (langgraph4j-cockroachdb-saver/pom.xml:76) |

Surefire excludes `**/*ITest.java` (langgraph4j-cockroachdb-saver/pom.xml:100).

**Covers:** `langgraph4j-cockroachdb-saver/pom.xml`

## AbstractCockroachDBSaver — base class
Common base extending `AbstractCheckpointSaver` and implementing `LG4JLoggable` (AbstractCockroachDBSaver.java:28):

```java
public abstract class AbstractCockroachDBSaver extends AbstractCheckpointSaver implements LG4JLoggable {
```

Holds `protected final DataSource datasource`, `protected final SqlResource.Commands sqlCommands`, and `StateSerializer<? extends AgentState> stateSerializer` (AbstractCockroachDBSaver.java:85).

Nested `AbstractBuilder<B>` fields with defaults (AbstractCockroachDBSaver.java:30):

```java
public StateSerializer<? extends AgentState> stateSerializer;
private String host;
private Integer port = CockroachDBSaver.DEFAULT_PORT;
private String user;
private String password;
private String database;
private boolean createTables;
private boolean dropTablesFirst;
private DataSource datasource;
```

| Builder method | Meaning |
|---|---|
| `stateSerializer(...)` | required serializer (AbstractCockroachDBSaver.java:46) |
| `host(...)` / `port(...)` / `user(...)` / `password(...)` / `database(...)` | connection parts; skipped when `datasource(...)` is supplied (AbstractCockroachDBSaver.java:51) |
| `datasource(...)` | inject existing `DataSource` (AbstractCockroachDBSaver.java:56) |
| `createTables(...)` / `dropTablesFirst(...)` | schema init flags; `validate()` forces `createTables = createTables \|\| dropTablesFirst` (AbstractCockroachDBSaver.java:81) |

`validate()` requires non-null `stateSerializer`, requires `port > 0` when building a `PGSimpleDataSource`, and rejects blank `host`/`database`/`user` via `requireNotBlank` (AbstractCockroachDBSaver.java:67). Constructor calls `builder.validate()`, loads SQL via `sqlCommandsResourcePath()`, then `initTable(dropTablesFirst, createTables)` (AbstractCockroachDBSaver.java:89). Abstract hooks (AbstractCockroachDBSaver.java:97):

```java
protected abstract String sqlCommandsResourcePath();
protected abstract String sqlInitResourcePath();
```

State codec (AbstractCockroachDBSaver.java:104):

```java
protected String encodeState(Map<String, Object> data) throws IOException {
    return stateSerializer.writeDataAsString(data);
}
```

`decodeState(payload, contentType)` throws `IllegalStateException` when stored `contentType` differs from `stateSerializer.contentType()` (AbstractCockroachDBSaver.java:108). `initTable` executes `sqlDropTables` then `sqlCreateTables` command groups over a single `Connection`/`Statement` (AbstractCockroachDBSaver.java:126). `rollback(conn, checkpoint, threadId)` guards null connections and logs `Transaction rolled back for checkpoint {}` (AbstractCockroachDBSaver.java:150); `getConnection()` delegates to `datasource.getConnection()` (AbstractCockroachDBSaver.java:162).

**Covers:** `langgraph4j-cockroachdb-saver/src/main/java/org/bsc/langgraph4j/checkpoint/AbstractCockroachDBSaver.java`

## CockroachDBSaver — concrete saver
Class javadoc states it uses `org.postgresql.Driver` and the same DDL as `PostgresSaver` (two tables `LG4JThread` and `LG4JCheckpoint`), and that every SQL construct requires CockroachDB v22.1+ (`JSONB`, `UUID`, partial unique indexes with `WHERE`, `ON CONFLICT ... WHERE ... DO NOTHING`, `ON DELETE CASCADE`) (CockroachDBSaver.java:21). Canonical usage (CockroachDBSaver.java:38):

```java
CockroachDBSaver saver = CockroachDBSaver.builder()
        .host("localhost")
        .port(26257)
        .database("defaultdb")
        .user("root")
        .password("")
        .stateSerializer(new ObjectStreamStateSerializer<>(AgentState::new))
        .createTables(true)
        .build();
```

Defines `public static final int DEFAULT_PORT = 26257`, a `Builder extends AbstractBuilder<Builder>` with `build() throws SQLException`, and `builder()` factory (CockroachDBSaver.java:52). Resource pins (CockroachDBSaver.java:70):

```java
protected String sqlCommandsResourcePath() { return "db/v1.1__commands.sql"; }
protected String sqlInitResourcePath() { return "db/migration/v1.1__init.sql"; }
```

`loadCheckpoints(config)` checks `sqlCheckThread` count, returns empty on `0`, throws on `> 1`, then runs `sqlSelectCheckpoints` mapping columns to `Checkpoint.builder().id(...).nodeId(...).nextNodeId(...).state(decodeState(...)).build()` (CockroachDBSaver.java:80). `insertCheckpoint` upserts the thread (`sqlUpsertThread`, binding random `UUID`, `threadId`, `threadId`, reading `thread_id`) then inserts the checkpoint (`sqlInsertCheckpoint`, binding checkpoint `UUID`, null parent, thread `UUID`, `nodeId`, `nextNodeId`, `encodeState(...)`, `contentType`) (CockroachDBSaver.java:124). `insertedCheckpoint` wraps `insertCheckpoint` in `setAutoCommit(false)` + `commit()`, rolling back on `SQLException | IOException` (CockroachDBSaver.java:166). `updatedCheckpoint` additionally deletes `config.checkPointId()` via `sqlDeletePreviousCheckpoint` before re-inserting in the same transaction (CockroachDBSaver.java:187). `releaseCheckpoints` selects the active thread via `sqlSelectThread` (throws when `0` rows or `> 1` rows), runs `sqlReleaseThread`, and returns `new Tag(threadId, checkpoints)` (CockroachDBSaver.java:227); `releaseCheckpointsOnError` delegates with `exception.getMessage()` (CockroachDBSaver.java:266). `registerInterruption` returns `completedFuture(interruptionMetadata)` and `tag` returns `Optional.empty()` (CockroachDBSaver.java:271). Deprecated no-op `clearCheckpointsCache(String threadId)` returns `List.of()` for PostgreSQL-saver source compatibility (CockroachDBSaver.java:289).

**Covers:** `langgraph4j-cockroachdb-saver/src/main/java/org/bsc/langgraph4j/checkpoint/CockroachDBSaver.java`

## SQL schema and commands (v1.0 vs v1.1)
v1.0 DDL creates `LG4JThread(thread_id UUID PRIMARY KEY, thread_name, is_released)` and `LG4JCheckpoint(... state_data JSONB NOT NULL ...)` with `fk_thread ... ON DELETE CASCADE` plus indexes `idx_lg4jcheckpoint_thread_id`, `idx_lg4jcheckpoint_thread_id_saved_at_desc`, and partial unique `idx_unique_lg4jthread_thread_name_unreleased ... WHERE is_released = FALSE` (v1.0__init.sql:1). v1.1 DDL is identical except `state_data TEXT NOT NULL` (v1.1__init.sql:13).

| SQL key | Statement shape |
|---|---|
| `sqlDropTables` | `DROP TABLE IF EXISTS LG4JCheckpoint CASCADE;` + `LG4JThread` (v1.1__commands.sql:1) |
| `sqlCheckThread` | `SELECT COUNT(*) FROM LG4JThread WHERE thread_name = ? AND is_released = FALSE` (v1.1__commands.sql:5) |
| `sqlSelectCheckpoints` | `matched_thread` CTE + join ordered by `saved_at DESC`; v1.0 extracts `state_data->>'binaryPayload' AS base64_data`, v1.1 selects raw `state_data` (v1.0__commands.sql:11, v1.1__commands.sql:11) |
| `sqlUpsertThread` | `INSERT ... ON CONFLICT (thread_name) WHERE is_released = FALSE DO NOTHING RETURNING thread_id UNION ALL SELECT ... LIMIT 1` (v1.1__commands.sql:26) |
| `sqlInsertCheckpoint` | 7-column insert; v1.0 casts payload `?::jsonb`, v1.1 binds plain `?` (v1.0__commands.sql:42, v1.1__commands.sql:42) |
| `sqlDeletePreviousCheckpoint` | `DELETE FROM LG4JCheckpoint WHERE checkpoint_id = ?` (v1.1__commands.sql:52) |
| `sqlSelectThread` / `sqlReleaseThread` | select active thread by name; `UPDATE LG4JThread SET is_released = TRUE WHERE thread_id = ?` (v1.1__commands.sql:56) |

**Covers:** `langgraph4j-cockroachdb-saver/src/main/resources/db/migration/v1.0__init.sql`, `langgraph4j-cockroachdb-saver/src/main/resources/db/migration/v1.1__init.sql`, `langgraph4j-cockroachdb-saver/src/main/resources/db/v1.0__commands.sql`, `langgraph4j-cockroachdb-saver/src/main/resources/db/v1.1__commands.sql`

## Tests
`CockroachDBSaverTest extends AbstractCheckpointSaverTest` spins up `new CockroachContainer("cockroachdb/cockroach:latest-v25.2")` in `@BeforeAll init()` (after loading `/logging.properties`) and stops it in `@AfterAll shutdown()` (CockroachDBSaverTest.java:16). Helpers `buildSaver()` (host/port/user/password/database from container) and `buildSaverWithExistedDatasource()` (explicit `PGSimpleDataSource`) cover both builder paths (CockroachDBSaverTest.java:31). Override `buildCheckpointSaver(stateSerializer, threadId)` builds via injected `PGSimpleDataSource` with `.createTables(true).stateSerializer(stateSerializer).build()` (CockroachDBSaverTest.java:51). Test logging sets root `.level = SEVERE` with console handler at `ALL` and `org.bsc.langgraph4j.level = FINEST` (logging.properties:1).

**Covers:** `langgraph4j-cockroachdb-saver/src/test/java/org/bsc/langgraph4j/checkpoint/CockroachDBSaverTest.java`, `langgraph4j-cockroachdb-saver/src/test/resources/logging.properties`

**Covers:** `langgraph4j-cockroachdb-saver/pom.xml`, `langgraph4j-cockroachdb-saver/src/main/java/org/bsc/langgraph4j/checkpoint/`, `langgraph4j-cockroachdb-saver/src/main/resources/db/`, `langgraph4j-cockroachdb-saver/src/test/`
