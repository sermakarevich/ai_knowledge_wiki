> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# langgraph4j-postgres-saver
**In one sentence:** JDBC-backed PostgreSQL checkpoint saver for LangGraph4j that persists graph thread and checkpoint state as serialized payloads with V1 (UUID threads) and V2 (identity threads plus release tags, error flags, and interruption state) schemas.
## Key points
- Publishes Maven artifact `langgraph4j-postgres-saver` (`langgraph4j::postgres::saver`, parent `langgraph4j-parent:1.9.3`) with `jar` packaging (langgraph4j-postgres-saver/pom.xml:10).
- Depends on `langgraph4j-core` plus `org.postgresql:postgresql:42.7.7` via `PGSimpleDataSource` for JDBC access (langgraph4j-postgres-saver/pom.xml:44).
- `AbstractPostgresSaver` owns datasource construction, multi-serializer map, schema init, checkpoint load/insert/update, and transaction handling, while concrete savers supply SQL paths and release logic (AbstractPostgresSaver.java:19).
- `PostgresSaver` (V1) pins SQL to `db/v1.1__commands.sql` and `db/migration/v1.1__init.sql`, stores threads by UUID, releases by setting `is_released`, and returns `Optional.empty()` from `tag(...)` (PostgresSaver.java:43).
- `PostgresSaverV2` (V2) pins SQL to `db/v2.1__commands.sql` and `db/migration/v2.1__init.sql`, stores live threads by `BIGINT` identity, archives releases into `LG4JThreadTag` with versioned tags, and persists interruptions (PostgresSaverV2.java:40).
- `PostgresSaverV2Dashboard` is a read-oriented V2 variant exposing `selectAllThreads()` / `selectAllTags()` via `db/v2.0__commands.sql` with no-op release/interrupt/insert paths (PostgresSaverV2Dashboard.java:51).
- V1 DDL uses `LG4JThread` + `LG4JCheckpoint` with `JSONB` (v1.0) / `TEXT` (v1.1) payloads; V2 DDL adds `LG4JThreadTag` with `JSONB` (v2.0) / `TEXT` (v2.1) payloads and a commented-out checkpoint foreign key (v2.0__init.sql:1).
- Source chunk notes `AbstractPostgresSaver.java` was truncated (355 lines declared, content cut after `updatedCheckpoint2` return); all other listed files were present in full.
---
## Build and dependencies
Depends on `langgraph4j-core` (compile), `jspecify`, and PgJDBC; test scope adds JUnit 5, `junit-jupiter-params`, `slf4j-jdk14`, `testcontainers:postgresql:1.21.3`, `langgraph4j-studio-jetty`, and `jackson-databind:2.21.1` plus the `langgraph4j-core` test-jar (langgraph4j-postgres-saver/pom.xml:29).

| Dependency | Version / scope | Purpose |
|---|---|---|
| `org.bsc.langgraph4j:langgraph4j-core` | `${project.parent.version}`, compile | checkpoint saver contract, `AgentState`, serializers (langgraph4j-postgres-saver/pom.xml:29) |
| `org.jspecify:jspecify` | managed, compile | `@Nullable` annotations (langgraph4j-postgres-saver/pom.xml:32) |
| `org.postgresql:postgresql` | `42.7.7`, compile | `PGSimpleDataSource` JDBC driver (langgraph4j-postgres-saver/pom.xml:44) |
| `org.testcontainers:postgresql` | `1.21.3`, test | `PostgreSQLContainer` integration tests (langgraph4j-postgres-saver/pom.xml:69) |
| `com.fasterxml.jackson.core:jackson-databind` | `2.21.1`, test | Jackson serializer on test classpath (langgraph4j-postgres-saver/pom.xml:82) |

Surefire excludes `**/*ITest.java` and the compiler plugin excludes `**/Jt*` from test compilation (langgraph4j-postgres-saver/pom.xml:100).

```xml
<artifactId>langgraph4j-postgres-saver</artifactId>
<packaging>jar</packaging>
<description>PostgreSQL Saver for LangGraph4j</description>
```

**Covers:** `langgraph4j-postgres-saver/pom.xml`

## Shared builder and configuration
Both saver versions share the same builder options (README.md:53):

| Option | Description |
|---|---|
| `stateSerializer(...)` | Registers a serializer used to encode and decode checkpoint state. At least one serializer is required. (README.md:57) |
| `host(...)`, `port(...)`, `user(...)`, `password(...)`, `database(...)` | Creates an internal PostgreSQL `PGSimpleDataSource`. (README.md:58) |
| `datasource(...)` | Uses an externally managed JDBC `DataSource`. When supplied, direct connection properties are not used. (README.md:59) |
| `property(...)`, `properties(...)` | Adds PostgreSQL driver properties to the internally created datasource. (README.md:60) |
| `createTables(true)` | Runs the selected version's migration SQL during saver construction. (README.md:61) |
| `dropTablesFirst(true)` | Drops existing saver tables before creating them. This also enables `createTables`. (README.md:62) |
| `plainTextStateSerializerLegacyMode(true)` | Compatibility mode for legacy `PlainTextStateSerializer` payloads saved as serialized strings. (README.md:63) |

New applications should use `PostgresSaverV2` (README.md:67):

```java
var saver = PostgresSaverV2.builder()
        .host("localhost")
        .port(5432)
        .user("postgres")
        .password("postgres")
        .database("lg4j-store")
        .stateSerializer(new ObjectStreamStateSerializer<>(AgentState::new))
        .createTables(true)
        .build();
```

Then pass the saver to graph compilation (README.md:88):

```java
var compileConfig = CompileConfig.builder()
        .checkpointSaver(saver)
        .build();
var workflow = graph.compile(compileConfig);
```

**Covers:** `langgraph4j-postgres-saver/README.md`

## AbstractPostgresSaver — base class
Common base extending `AbstractCheckpointSaver` and implementing `LG4JLoggable` (AbstractPostgresSaver.java:19):

```java
public abstract class AbstractPostgresSaver extends AbstractCheckpointSaver implements LG4JLoggable {
```

Nested `AbstractBuilder<B>` holds a serializer map plus connection fields (AbstractPostgresSaver.java:21):

```java
public Map<String, StateSerializer<? extends AgentState>> stateSerializerMap = new LinkedHashMap<>(2);
private String host;
private Integer port;
private String user;
private String password;
private String database;
private boolean createTables;
private boolean dropTablesFirst;
private DataSource datasource;
private final Properties additionalProperties = new Properties();
```

| Builder method | Meaning |
|---|---|
| `stateSerializer(...)` | puts serializer keyed by `stateSerializer.contentType()` (AbstractPostgresSaver.java:38) |
| `host(...)` / `port(...)` / `user(...)` / `password(...)` / `database(...)` | connection parts for internal `PGSimpleDataSource` (AbstractPostgresSaver.java:43) |
| `datasource(...)` | inject existing `DataSource` (AbstractPostgresSaver.java:68) |
| `property(...)` / `properties(...)` | extra driver properties applied via `ds.setProperty(...)` (AbstractPostgresSaver.java:73) |
| `createTables(...)` / `dropTablesFirst(...)` | schema init flags; `validate()` forces `createTables = createTables \|\| dropTablesFirst` (AbstractPostgresSaver.java:83) |

`validate()` throws when `stateSerializerMap` is empty, requires `port > 0` when building the datasource, and rejects blank `host`/`database`/`user` via `requireNotBlank` (AbstractPostgresSaver.java:100). When `datasource == null` it builds a `PGSimpleDataSource` with `setDatabaseName`, `setUser`, `setPassword`, `setPortNumbers`, `setServerNames` (AbstractPostgresSaver.java:106). Constructor calls `builder.validate()`, loads commands via `sqlCommandsResourcePath()`, and runs `initTable(dropTablesFirst, createTables)` (AbstractPostgresSaver.java:134). Abstract hooks (AbstractPostgresSaver.java:144):

```java
protected abstract String sqlCommandsResourcePath();
protected abstract String sqlInitResourcePath();
```

State codec uses the first registered serializer for writes and selects by stored content type on reads (AbstractPostgresSaver.java:168):

```java
protected String encodeState(Map<String, Object> data) throws IOException {
    final var stateSerializer = encoderStateSerializer();
    return stateSerializer.writeDataAsString(data);
}
```

```java
protected Map<String, Object> decodeState(String payload, String contentType) throws IOException, ClassNotFoundException {
    final var stateSerializer = stateSerializerMap.get(contentType);
    if (stateSerializer == null) {
        throw new IllegalStateException(
                "Content Type used for store state '%s' has not been provided!".formatted(contentType));
    }
    return stateSerializer.readDataFromString(payload).data();
}
```

`initTable` executes the `sqlDropTables` then `sqlCreateTables` command groups (AbstractPostgresSaver.java:183). `loadCheckpoints` checks `sqlCheckThread` count, returns empty on `0`, throws `there are more than one Thread '%s' open (not released yet)` on `> 1`, then runs `sqlSelectCheckpoints` mapping to `Checkpoint.builder().id(...).nodeId(...).nextNodeId(...).state(decodeState(...)).build()` (AbstractPostgresSaver.java:207). `insertedCheckpoint` wraps abstract `insertCheckpoint` in a transaction; `updatedCheckpoint` runs `sqlUpdateCheckpoint` when `config.checkPointId()` is present else re-inserts (AbstractPostgresSaver.java:255). `updatedCheckpoint2` deletes via `sqlDeletePreviousCheckpoint` before re-inserting (AbstractPostgresSaver.java:289). The chunk truncates the tail of `updatedCheckpoint2` after the insert log line, so its return/commit lines are not visible.

**Covers:** `langgraph4j-postgres-saver/src/main/java/org/bsc/langgraph4j/checkpoint/AbstractPostgresSaver.java`

## PostgresSaver — V1
Implements the original schema: each active thread in `LG4JThread`, history in `LG4JCheckpoint` (SAVER_V1.md:3). Resource pins (PostgresSaver.java:43):

```java
protected String sqlCommandsResourcePath() {
    return "db/v1.1__commands.sql";
}
protected String sqlInitResourcePath() {
    return "db/migration/v1.1__init.sql";
}
```

`insertCheckpoint` upserts the thread then inserts the checkpoint (PostgresSaver.java:53):

```java
ps.setObject(++field, UUID.randomUUID(), Types.OTHER);
ps.setString(++field, threadId);
ps.setString(++field, threadId);
```

reads `thread_id` as `UUID`, then binds checkpoint `UUID`, null parent (`setNull(..., Types.OTHER)`), thread `UUID`, `nodeId`, `nextNodeId`, `encodeState(...)`, and `encoderStateSerializer().contentType()` (PostgresSaver.java:74). `tag(config, version)` returns `Optional.empty()` (PostgresSaver.java:112). `releaseCheckpoints` selects the active thread via `sqlSelectThread` (throws `active Thread '%s' not found` on 0 rows, `duplicate active Thread '%s' found` on > 1), runs `sqlReleaseThread` (`UPDATE LG4JThread SET is_released = TRUE`), and returns `new Tag(threadId, checkpoints)` (PostgresSaver.java:117); `releaseCheckpointsOnError` delegates to the same path (PostgresSaver.java:153). `registerInterruption` is a no-op returning `completedFuture(interruptionMetadata)` (PostgresSaver.java:158):

```java
public <State extends AgentState> CompletableFuture<InterruptionMetadata<State>> registerInterruption(RunnableConfig config, InterruptionMetadata<State> interruptionMetadata) {
    return completedFuture(interruptionMetadata);
}
```

V1 limitations: no release tag table or versioned lookup, no persistent interruption state, at most one active row per `thread_name`, UUID thread keys (SAVER_V1.md:60).

**Covers:** `langgraph4j-postgres-saver/src/main/java/org/bsc/langgraph4j/checkpoint/PostgresSaver.java`, `langgraph4j-postgres-saver/SAVER_V1.md`

## PostgresSaverV2 — V2 with tags and interruptions
Extends `AbstractPostgresSaverV2` with release tags, error metadata, and interruption state (SAVER_V2.md:2). Resource pins (PostgresSaverV2.java:40):

```java
protected final String sqlCommandsResourcePath() {
    return "db/v2.1__commands.sql";
}
protected final String sqlInitResourcePath() {
    return "db/migration/v2.1__init.sql";
}
```

`AbstractPostgresSaverV2` defines the tag-read path and a thread-row metadata key (AbstractPostgresSaverV2.java:8):

```java
public static final String POSTGRES_THREAD_ROW_ID = "POSTGRES_THREAD_ROW_ID";
```

```java
public final RunnableConfig addThreadRowId(RunnableConfig config, long threadRowId) {
    return RunnableConfig.builder(config)
            .addMetadata(POSTGRES_THREAD_ROW_ID, threadRowId)
            .build();
}
```

Its `tag(config, version)` formats `sqlSelectTag` with `t.thread_id = ? AND` when the metadata is present, binds the row id / thread name / version (null version via `setNull(..., Types.INTEGER)`), and returns `Optional.of(new Tag(threadId(config), version, checkpoints))` decoding `state_data` / `state_content_type` (AbstractPostgresSaverV2.java:24).

Release flow copies the live row into `LG4JThreadTag` with the next `released_version`, records release/error status plus message and creation time, then deletes the live row; checkpoint rows keep the same numeric `thread_id` now represented by the tag row (SAVER_V2.md:22). Implementation binds error flag plus message in `internalReleaseCheckpoints`, extracting `GraphRunnerException` messages via `ExceptionUtils.findCauseByType` (PostgresSaverV2.java:49). `releaseCheckpoints` passes `(message, null)` and `releaseCheckpointsOnError` passes `(null, exception)` (PostgresSaverV2.java:100). `registerInterruption` runs `sqlInterruptThread` setting `is_interrupted = TRUE` and the reason (default `No reason provided`), returning `completedFuture` or `failedFuture` (PostgresSaverV2.java:110):

```java
ps.setString(++index, interruptionMetadata.reason().orElse("No reason provided"));
ps.setString(++index, threadId);
```

`insertCheckpoint` upserts by `thread_name` (`sqlUpsertThread` binding `threadId, threadId`), reads identity `thread_id` via `rs.getLong("thread_id")`, then inserts the checkpoint binding `UUID`, null parent, `setLong(thread id)`, `nodeId`, `nextNodeId`, `encodeState(...)`, `contentType` (PostgresSaverV2.java:131). Released-version lookup example (SAVER_V2.md:42):

```java
var config = RunnableConfig.builder()
        .threadId("customer-support-thread")
        .build();
var releasedVersion = saver.tag(config, 1);
```

**Covers:** `langgraph4j-postgres-saver/src/main/java/org/bsc/langgraph4j/checkpoint/PostgresSaverV2.java`, `langgraph4j-postgres-saver/src/main/java/org/bsc/langgraph4j/checkpoint/AbstractPostgresSaverV2.java`, `langgraph4j-postgres-saver/SAVER_V2.md`

## PostgresSaverV2Dashboard — read-only view
Dashboard variant extending `AbstractPostgresSaverV2` pinned to `db/v2.0__commands.sql` (PostgresSaverV2Dashboard.java:51):

```java
protected String sqlCommandsResourcePath() {
    return "db/v2.0__commands.sql";
}
```

Exposes records (PostgresSaverV2Dashboard.java:26):

```java
public record ThreadRecord(
        long id,
        String name,
        boolean isInterrupted,
        String message,
        String createdAt) {
}
public record TagRecord(
        long id,
        String name,
        int version,
        long parentId,
        boolean isReleased,
        boolean isError,
        String message,
        String createdAt
) {
}
```

`selectAllThreads()` runs `sqlSelectAllThreads` mapping `thread_id`, `thread_name`, `is_interrupted`, `message`, `created_at` (PostgresSaverV2Dashboard.java:55); `selectAllTags()` runs `sqlSelectAllTags` mapping `thread_id`, `thread_name`, `released_version`, `parent_thread_id`, `is_released`, `is_error`, `message`, `created_at` (PostgresSaverV2Dashboard.java:76). Lifecycle overrides are stubs: `sqlInitResourcePath()` returns `null`, `releaseCheckpoints` / `releaseCheckpointsOnError` / `registerInterruption` return `null`, and both `initTable` and `insertCheckpoint` are empty (PostgresSaverV2Dashboard.java:101).

**Covers:** `langgraph4j-postgres-saver/src/main/java/org/bsc/langgraph4j/checkpoint/PostgresSaverV2Dashboard.java`

## SQL schemas and commands
V1 `LG4JThread(thread_id UUID PRIMARY KEY, thread_name, is_released)` plus `LG4JCheckpoint(... state_data JSONB ...)` in v1.0 and `state_data TEXT` in v1.1, with `fk_thread ... ON DELETE CASCADE` and partial unique `idx_unique_lg4jthread_thread_name_unreleased ... WHERE is_released = FALSE` (v1.0__init.sql:1, v1.1__init.sql:1). V2 `LG4JThread(thread_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, thread_name UNIQUE NOT NULL, parent_thread_id, is_interrupted, message, created_at)` plus `LG4JThreadTag(thread_id BIGINT PRIMARY KEY, thread_name, released_version, parent_thread_id, is_released, is_error, message, created_at)` plus `LG4JCheckpoint(thread_id BIGINT ...)` with the foreign key left commented out so released checkpoints can keep referencing archived ids; payload is `JSONB` in v2.0 and `TEXT` in v2.1 (v2.0__init.sql:1, v2.1__init.sql:1).

| SQL key | Statement shape |
|---|---|
| `sqlDropTables` | V1 drops `LG4JCheckpoint`, `LG4JThread`; V2 additionally drops `LG4JThreadTag` (v1.1__commands.sql:1, v2.1__commands.sql:1) |
| `sqlCheckThread` | V1 filters `thread_name = ? AND is_released = FALSE`; V2 filters only `thread_name = ?` (v1.1__commands.sql:5, v2.1__commands.sql:6) |
| `sqlSelectCheckpoints` | `matched_thread` CTE + join ordered by `saved_at DESC`; v1.0/v2.0 extract `state_data->>'binaryPayload' AS base64_data`, v1.1/v2.1 select raw `state_data` (v1.0__commands.sql:11, v2.1__commands.sql:13) |
| `sqlUpsertThread` | V1 inserts `(thread_id, thread_name, FALSE)` with `ON CONFLICT (thread_name) WHERE is_released = FALSE DO NOTHING`; V2 inserts `(thread_name)` with `ON CONFLICT(thread_name) DO UPDATE` (v1.1__commands.sql:26, v2.1__commands.sql:29) |
| `sqlInsertCheckpoint` | 7-column insert; v1.0/v2.0 cast payload `?::jsonb`, v1.1/v2.1 bind plain `?` (v1.0__commands.sql:42, v2.1__commands.sql:43) |
| `sqlUpdateCheckpoint` | sets `checkpoint_id`, null parent, `node_id`, `next_node_id`, `state_data` where `checkpoint_id = ?` (v1.1__commands.sql:33, v2.1__commands.sql:54) |
| `sqlSelectThread` / `sqlReleaseThread` (V1) | select active thread by name; `UPDATE LG4JThread SET is_released = TRUE WHERE thread_id = ?` (v1.1__commands.sql:42) |
| `sqlReleaseThread_insertTag` / `sqlReleaseThread_deleteThread` (V2) | `INSERT INTO LG4JThreadTag ... SELECT ... COALESCE(MAX(released_version),0)+1 ... RETURNING thread_id` then `DELETE FROM LG4JThread WHERE thread_id = ?` (v2.1__commands.sql:64) |
| `sqlInterruptThread` (V2) | `UPDATE LG4JThread SET is_interrupted = TRUE, message = ? WHERE thread_name = ? AND is_interrupted = FALSE` (v2.1__commands.sql:98) |
| `sqlSelectTag` / `sqlSelectAllThreads` / `sqlSelectAllTags` (V2) | tag join filtered by `WHERE %s thread_name = ? AND t.released_version = ?`; full listings ordered by `created_at DESC` (v2.1__commands.sql:101) |

Legacy `src/main/docker/init_schema.sql` mirrors the V1 `LG4JThread`/`LG4JCheckpoint` DDL with `JSONB` payloads and the partial unique index (init_schema.sql:5). Local Docker setup runs `pgvector/pgvector:pg16` as container `lg4j-store` mapping `5432:5432` with `POSTGRES_DB: lg4j-store`, `POSTGRES_USER: admin` (docker-compose.yml:1).

**Covers:** `langgraph4j-postgres-saver/src/main/resources/db/migration/v1.0__init.sql`, `langgraph4j-postgres-saver/src/main/resources/db/migration/v1.1__init.sql`, `langgraph4j-postgres-saver/src/main/resources/db/migration/v2.0__init.sql`, `langgraph4j-postgres-saver/src/main/resources/db/migration/v2.1__init.sql`, `langgraph4j-postgres-saver/src/main/resources/db/v1.0__commands.sql`, `langgraph4j-postgres-saver/src/main/resources/db/v1.1__commands.sql`, `langgraph4j-postgres-saver/src/main/resources/db/v2.0__commands.sql`, `langgraph4j-postgres-saver/src/main/resources/db/v2.1__commands.sql`, `langgraph4j-postgres-saver/src/main/docker/docker-compose.yml`, `langgraph4j-postgres-saver/src/main/docker/init_schema.sql`

## Tests
`PostgresSaverTest extends AbstractCheckpointSaverTest` uses database `lg4j-store_v1` against `postgres:16-alpine` / `pgvector/pgvector:pg16` via `CustomPostgreSQLWaitStrategy` (PostgresSaverTest.java:22). Helpers cover both builder paths: `buildPostgresSaver()` (host/port/user/password/database from container) and `buildPostgresSaverWithExistedDatasource()` (explicit `PGSimpleDataSource`) (PostgresSaverTest.java:51). `buildCheckpointSaver` builds via the external datasource with `.createTables(true).stateSerializer(stateSerializer)` (PostgresSaverTest.java:80). Builder-property tests verify `property("ApplicationName", ...)` / `properties(props)` reach `SELECT current_setting('application_name')` and that properties are ignored when `datasource()` is supplied (PostgresSaverTest.java:89). `PostgresSaverV2Test` mirrors this with database `lg4j-store_v2` and additionally asserts `SqlResource.Commands.load("db/v2.0__commands.sql")` returns the exact `sqlDropTables` and `sqlReleaseThread_insertTag` texts (PostgresSaverV2Test.java:22). `CustomPostgreSQLWaitStrategy` combines a `LogMessageWaitStrategy` matching `database system is ready to accept connections` (×2, 60s) with `Wait.defaultWaitStrategy()` (CustomPostgreSQLWaitStrategy.java:10). `studio/LangGraphStreamingServerTest` is a manual Jetty-studio harness wiring `PostgresSaver` with `dropTablesFirst(true)` and `no_release_thread` vs `auto_release_thread` instances (LangGraphStreamingServerTest.java:86). Test logging sets root `.level = SEVERE` with `org.bsc.langgraph4j.level = FINEST` (logging.properties:1).

**Covers:** `langgraph4j-postgres-saver/src/test/java/org/bsc/langgraph4j/checkpoint/PostgresSaverTest.java`, `langgraph4j-postgres-saver/src/test/java/org/bsc/langgraph4j/checkpoint/PostgresSaverV2Test.java`, `langgraph4j-postgres-saver/src/test/java/org/bsc/langgraph4j/checkpoint/CustomPostgreSQLWaitStrategy.java`, `langgraph4j-postgres-saver/src/test/java/org/bsc/langgraph4j/checkpoint/studio/LangGraphStreamingServerTest.java`, `langgraph4j-postgres-saver/src/test/resources/logging.properties`

**Covers:** `langgraph4j-postgres-saver/README.md`, `langgraph4j-postgres-saver/SAVER_V1.md`, `langgraph4j-postgres-saver/SAVER_V2.md`, `langgraph4j-postgres-saver/pom.xml`, `langgraph4j-postgres-saver/src/main/docker/`, `langgraph4j-postgres-saver/src/main/java/org/bsc/langgraph4j/checkpoint/`, `langgraph4j-postgres-saver/src/main/resources/db/`, `langgraph4j-postgres-saver/src/test/`
