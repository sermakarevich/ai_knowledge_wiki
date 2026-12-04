> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# langgraph4j-mysql-saver
**In one sentence:** Persists LangGraph4j checkpoints in MySQL via a JDBC-backed saver so graph executions can be resumed, inspected, or released across JVM restarts.
## Key points
- Provides two saver implementations, V1 `MysqlSaver` and V2 `MySQLSaverV2`, with different table names that are not schema-compatible and require explicit migration (15-langgraph4j-mysql-saver.md:15-16, 15-langgraph4j-mysql-saver.md:101-104).
- Shares one builder contract requiring an application-managed JDBC `DataSource` plus at least one `StateSerializer`, with repeatable `stateSerializer(...)` calls for additional read content types (15-langgraph4j-mysql-saver.md:58-59, 15-langgraph4j-mysql-saver.md:555-558).
- Controls schema lifecycle only through `CreateOption`: `CREATE_NONE`, `CREATE_IF_NOT_EXISTS` (default), `CREATE_OR_REPLACE` which drops and deletes saver data (15-langgraph4j-mysql-saver.md:60-62, 15-langgraph4j-mysql-saver.md:596-608).
- V1 stores each active thread in `LANGRAPH4J_THREAD` and history in `LANGRAPH4J_CHECKPOINT`, resolves the row id via `LAST_INSERT_ID()`, and filters loads to unreleased rows (15-langgraph4j-mysql-saver.md:117-123, 15-langgraph4j-mysql-saver.md:158-160).
- V2 keeps only active executions in `LG4JThread`, archives releases into `LG4JThreadTag` with incrementing `released_version`, and leaves `LG4JCheckpoint` rows pointing at the archived numeric `thread_id` (15-langgraph4j-mysql-saver.md:264-279).
- Serializes state through the configured `StateSerializer`, Base64/text-encodes it into `state_data`, and selects the decoder by `state_content_type` on read (15-langgraph4j-mysql-saver.md:162-164, 15-langgraph4j-mysql-saver.md:624-632).
- V1 `tag(config, version)` always returns `Optional.empty()` and `registerInterruption(...)` is a no-op, while V2 implements versioned `tag(...)`, persistent interruption flags, error tags, and a read-only `MySQLSaverV2Dashboard` with `selectAllThreads()`/`selectAllTags()` (15-langgraph4j-mysql-saver.md:168-175, 15-langgraph4j-mysql-saver.md:287-303).
- Requires Java 17+, MySQL 8.0+, MySQL Connector/J, and a state serializer; declared as `org.bsc.langgraph4j:langgraph4j-mysql-saver:1.9.3` with `langgraph4j-core`, `mysql-connector-j`, and `jackson-databind` dependencies (15-langgraph4j-mysql-saver.md:29-44, 15-langgraph4j-mysql-saver.md:409-424).
---
## Builder configuration and CreateOption
Shared `AbstractMySQLSaver.AbstractBuilder` options (15-langgraph4j-mysql-saver.md:516-559):

```java
public B dataSource(DataSource dataSource) {
    this.dataSource = dataSource;
    return this$();
}
public B createOption(CreateOption createOption) {
    this.createOption = createOption;
    return this$();
}
public B stateSerializer(StateSerializer<? extends AgentState> stateSerializer) {
    this.stateSerializerMap.put(stateSerializer.contentType(), stateSerializer);
    return this$();
}
```

Exact parameter names are `dataSource`, `createOption`, `stateSerializer` (15-langgraph4j-mysql-saver.md:533-556). Constructor rejects empty serializer map (15-langgraph4j-mysql-saver.md:575-576):

```java
if( builder.stateSerializerMap.isEmpty() ) {
    throw new IllegalArgumentException("no stateSerializer provided");
}
```

| Option | Meaning (15-langgraph4j-mysql-saver.md:60-62) |
|---|---|
| `dataSource(...)` | Supplies the JDBC `DataSource` used for all database operations. |
| `stateSerializer(...)` | Registers a serializer used to encode/decode checkpoint state; at least one required. |
| `createOption(CREATE_NONE)` | Does not create or modify schema objects. |
| `createOption(CREATE_IF_NOT_EXISTS)` | Creates the selected version's tables when absent; the default (`protected CreateOption createOption = CreateOption.CREATE_IF_NOT_EXISTS;` at 15-langgraph4j-mysql-saver.md:518). |
| `createOption(CREATE_OR_REPLACE)` | Drops the selected version's tables and recreates them; deletes existing saver data. |

New-app Quick Start (15-langgraph4j-mysql-saver.md:82-86):

```java
var saver = MySQLSaverV2.builder()
        .dataSource(dataSource)
        .stateSerializer(new ObjectStreamStateSerializer<>(AgentState::new))
        .createOption(CreateOption.CREATE_IF_NOT_EXISTS)
        .build();
```

`CreateOption` enum verbatim (15-langgraph4j-mysql-saver.md:891-901):

```java
public enum CreateOption {
    CREATE_NONE,
    CREATE_IF_NOT_EXISTS,
    CREATE_OR_REPLACE
}
```

The saver never creates a datasource itself; connection, credentials, TLS, and pool settings belong on the supplied datasource (15-langgraph4j-mysql-saver.md:64).

## V1 saver (MysqlSaver)
Class `org.bsc.langgraph4j.checkpoint.MysqlSaver` uses `db/v1.1__commands.sql` and `db/migration/v1.1__init.sql` (15-langgraph4j-mysql-saver.md:1281-1288). V1.1 schema excerpt (15-langgraph4j-mysql-saver.md:1354-1404):

```sql
CREATE TABLE IF NOT EXISTS LANGRAPH4J_THREAD (
    thread_id BIGINT NOT NULL AUTO_INCREMENT,
    thread_name VARCHAR(255),
    is_released TINYINT NOT NULL DEFAULT 0,
    unreleased_thread_name VARCHAR(255)
        GENERATED ALWAYS AS (
            CASE
                WHEN is_released = 0 THEN thread_name
                ELSE NULL
            END
        ) STORED,
    PRIMARY KEY (thread_id),
    UNIQUE KEY idx_unique_lg4jthread_thread_name_unreleased
        (unreleased_thread_name)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS LANGRAPH4J_CHECKPOINT (
    checkpoint_id VARCHAR(255) NOT NULL UNIQUE,
    parent_checkpoint_id VARCHAR(255),
    thread_id BIGINT NOT NULL,
    node_id VARCHAR(255),
    next_node_id VARCHAR(255),
    state_data LONGTEXT NOT NULL,
    state_content_type VARCHAR(255),
    saved_at TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
    ...
) ENGINE=InnoDB;
```

Save path inserts an unreleased thread row if absent, obtains the id with `LAST_INSERT_ID()`, then inserts the checkpoint row (15-langgraph4j-mysql-saver.md:156-160). Upsert verbatim (15-langgraph4j-mysql-saver.md:1518-1524):

```sql
INSERT INTO LANGRAPH4J_THREAD (thread_name)
VALUES (?)
ON DUPLICATE KEY UPDATE
    thread_id = LAST_INSERT_ID(thread_id);
-- sqlUpsertThread_last_insert_id
SELECT LAST_INSERT_ID();
```

Release updates `is_released` to `1`; checkpoints remain but normal loading only searches unreleased rows (15-langgraph4j-mysql-saver.md:168-169):

```sql
UPDATE LANGRAPH4J_THREAD
SET is_released = 1
WHERE thread_name = ?
  AND is_released = 0;
```

V1 gaps verbatim (15-langgraph4j-mysql-saver.md:1291-1303):

```java
public Optional<Tag> tag(RunnableConfig config, Integer version) throws Exception {
    return Optional.empty();
}
protected Tag releaseCheckpointsOnError(RunnableConfig config, LinkedList<Checkpoint> checkpoints, Throwable exception) throws Exception {
    return releaseCheckpoints(config, checkpoints, exception.getMessage());
}
public <State extends AgentState> CompletableFuture<InterruptionMetadata<State>> registerInterruption(RunnableConfig config, InterruptionMetadata<State> interruptionMetadata) {
    return completedFuture(interruptionMetadata);
}
```

Deprecated no-op cache hook (15-langgraph4j-mysql-saver.md:1313-1315):

```java
@Deprecated(forRemoval = true)
public Collection<Checkpoint> clearCheckpointsCache(String threadId ) {
    return List.of();
}
```

Superseded V1.0 schema used `VARCHAR(36)` thread ids and a `JSON` payload column and is not compatible with V1.1 (15-langgraph4j-mysql-saver.md:177-178, 15-langgraph4j-mysql-saver.md:1324-1347).

## V2 saver (MySQLSaverV2) and dashboard
Class `org.bsc.langgraph4j.checkpoint.MySQLSaverV2` uses `db/v2.0__commands.sql` and `db/migration/v2.0__init.sql` (15-langgraph4j-mysql-saver.md:831-833, 15-langgraph4j-mysql-saver.md:944-946). Schema excerpt (15-langgraph4j-mysql-saver.md:1411-1441):

```sql
CREATE TABLE IF NOT EXISTS LG4JThread (
    thread_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    thread_name VARCHAR(255) UNIQUE NOT NULL,
    parent_thread_id BIGINT,
    is_interrupted BOOLEAN DEFAULT FALSE NOT NULL,
    message TEXT,
    created_at TIMESTAMP(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
    FOREIGN KEY (parent_thread_id) REFERENCES LG4JThread(thread_id)
);
CREATE TABLE IF NOT EXISTS LG4JThreadTag (
    thread_id BIGINT PRIMARY KEY,
    thread_name VARCHAR(255),
    released_version INTEGER,
    parent_thread_id BIGINT,
    is_released BOOLEAN DEFAULT FALSE NOT NULL,
    is_error BOOLEAN DEFAULT FALSE NOT NULL,
    message TEXT,
    created_at TIMESTAMP(6)
);
CREATE TABLE IF NOT EXISTS LG4JCheckpoint (
    checkpoint_id VARCHAR(255) PRIMARY KEY,
    parent_checkpoint_id VARCHAR(255),
    thread_id BIGINT NOT NULL,
    node_id VARCHAR(255),
    next_node_id VARCHAR(255),
    state_data TEXT NOT NULL,
    state_content_type VARCHAR(255) NOT NULL,
    saved_at TIMESTAMP(6) DEFAULT CURRENT_TIMESTAMP(6)
);
```

`LG4JCheckpoint.thread_id` intentionally has no foreign key so released checkpoints can keep referencing the archived row id after the live thread is deleted (15-langgraph4j-mysql-saver.md:260).

Release copies the live row into `LG4JThreadTag`, assigns `MAX(released_version)+1`, records release/error/message/creation time, then deletes the live row (15-langgraph4j-mysql-saver.md:272-279). Insert-tag verbatim (15-langgraph4j-mysql-saver.md:1616-1643):

```sql
INSERT INTO LG4JThreadTag (
    thread_id, thread_name, released_version, parent_thread_id,
    is_released, is_error, message, created_at
)
SELECT
    t.thread_id, t.thread_name,
    COALESCE((SELECT MAX(tag.released_version) FROM LG4JThreadTag AS tag
              WHERE tag.thread_name = t.thread_name), 0) + 1,
    t.parent_thread_id, TRUE, ?, ?, t.created_at
FROM LG4JThread AS t
WHERE t.thread_name = ?;
```

Error path extracts `GraphRunnerException` message via `ExceptionUtils.findCauseByType` else `exception.getMessage()` and sets `is_error=1` (15-langgraph4j-mysql-saver.md:975-988). Interruption sets `is_interrupted=TRUE` with reason (15-langgraph4j-mysql-saver.md:299-300, 15-langgraph4j-mysql-saver.md:1649):

```sql
UPDATE LG4JThread SET is_interrupted = TRUE, message = ? WHERE thread_name = ? AND is_interrupted = FALSE;
```

Versioned read example (15-langgraph4j-mysql-saver.md:290-295):

```java
var config = RunnableConfig.builder()
        .threadId("customer-support-thread")
        .build();
var releasedVersion = saver.tag(config, 1);
```

`AbstractMySQLSaverV2.tag(...)` supports optional `THREAD_ROW_ID` metadata key `"MYSQL_THREAD_ROW_ID"` to scope the tag query by `thread_id` (15-langgraph4j-mysql-saver.md:818-843). `addThreadRowId` verbatim (15-langgraph4j-mysql-saver.md:824-828):

```java
public final RunnableConfig addThreadRowId(RunnableConfig config, int threadRowId) {
    return RunnableConfig.builder(config)
            .addMetadata(THREAD_ROW_ID, threadRowId)
            .build();
}
```

`MySQLSaverV2Dashboard` is read-only: exposes `selectAllThreads()` and `selectAllTags()`, returns `ThreadRecord`/`TagRecord`, never initializes tables, and its `releaseCheckpoints`, `releaseCheckpointsOnError`, `registerInterruption`, and `initTables` are null/no-op (15-langgraph4j-mysql-saver.md:302-303, 15-langgraph4j-mysql-saver.md:1100-1170):

```java
var dashboard = MySQLSaverV2Dashboard.builder()
        .dataSource(dataSource)
        .stateSerializer(new ObjectStreamStateSerializer<>(AgentState::new))
        .build();
var activeThreads = dashboard.selectAllThreads();
var releasedTags = dashboard.selectAllTags();
```

## Shared persistence base
`AbstractMySQLSaver` holds `dataSource`, `stateSerializerMap` (`LinkedHashMap(2)`), and `sqlCommands`, loads `sqlCommandsResourcePath()` plus `sqlInitResourcePath()`, and applies `CREATE_OR_REPLACE` drops then creates (15-langgraph4j-mysql-saver.md:562-612). First-registered serializer encodes; decode looks up by stored content type (15-langgraph4j-mysql-saver.md:615-632):

```java
private StateSerializer<? extends AgentState> encoderStateSerializer() {
    return stateSerializerMap.values().iterator().next();
}
protected final Map<String, Object> decodeState(String binaryPayload, String contentType) throws IOException, ClassNotFoundException {
    final var stateSerializer = stateSerializerMap.get(contentType);
    if (stateSerializer==null) {
        throw new IllegalStateException(
                "Content Type used for store state '%s' has not been provided!".formatted(contentType));
    }
    return stateSerializer.readDataFromString(binaryPayload).data();
}
```

Insert binds `checkpoint.id()`, null parent, numeric thread key from `LAST_INSERT_ID()`, node ids, encoded state, and encoder content type (15-langgraph4j-mysql-saver.md:692-700). `loadCheckpoints` builds `Checkpoint(id, nodeId, nextNodeId, state)` from the `sqlSelectCheckpoints` query (15-langgraph4j-mysql-saver.md:643-668). `updatedCheckpoint` updates when `config.checkPointId()` is present else inserts (15-langgraph4j-mysql-saver.md:760-776). `exec` uses auto-commit; `execTransaction` disables auto-commit with rollback on error then commit/restore (15-langgraph4j-mysql-saver.md:779-802). Note: the chunk truncates the tail of `AbstractMySQLSaver.java` at 15-langgraph4j-mysql-saver.md:803 (`... (truncated, 14 more characters)`), so contents after that point are not covered here.

## SQL commands, dependencies, and tests
Command resources in chunk: `src/main/resources/db/v1.0__commands.sql`, `db/v1.1__commands.sql`, `db/v2.0__commands.sql` (15-langgraph4j-mysql-saver.md:1444-1695). V1.1 checkpoint select filters `is_released = 0` and orders by `saved_at DESC` (15-langgraph4j-mysql-saver.md:1497-1514); V2 live select reads only `LG4JThread` while tag select joins `LG4JThreadTag` with `WHERE %s thread_name = ? AND t.released_version = ?` (15-langgraph4j-mysql-saver.md:1569-1570, 15-langgraph4j-mysql-saver.md:1651-1670).

`pom.xml` (`artifactId langgraph4j-mysql-saver`, parent `1.9.3`) depends on `langgraph4j-core`, `com.mysql:mysql-connector-j:9.2.0`, `jackson-databind:2.18.2`, `jspecify`, plus test-scoped `langgraph4j-core[tests]`, `slf4j-simple`, JUnit, and Testcontainers `testcontainers`/`junit-jupiter`/`mysql`, with surefire excluding `**/*ITest.java` (15-langgraph4j-mysql-saver.md:377-490).

Tests `MySQLSaverV2Test` and `MysqlSaverTest` extend `AbstractCheckpointSaverTest`, start `mysql:8.0` Testcontainers (`MySQLSaverV2Test` / `MysqlSaverTest` database names) or reuse `MYSQL_JDBC_URL`/`MYSQL_JDBC_USER`/`MYSQL_JDBC_PASSWORD` env, and build the matching saver with `CREATE_IF_NOT_EXISTS` (15-langgraph4j-mysql-saver.md:1710-1763, 15-langgraph4j-mysql-saver.md:1782-1835).

**Covers:** langgraph4j-mysql-saver/README.md, SAVER_V1.md, SAVER_V2.md, pom.xml, src/main/java/org/bsc/langgraph4j/checkpoint/AbstractMySQLSaver.java, AbstractMySQLSaverV2.java, CreateOption.java, MySQLSaverV2.java, MySQLSaverV2Dashboard.java, MysqlSaver.java, src/main/resources/db/migration/V1.0__init.sql, src/main/resources/db/migration/v1.1__init.sql, src/main/resources/db/migration/v2.0__init.sql, src/main/resources/db/v1.0__commands.sql, src/main/resources/db/v1.1__commands.sql, src/main/resources/db/v2.0__commands.sql, src/test/java/org/bsc/langgraph4j/checkpoint/MySQLSaverV2Test.java, MysqlSaverTest.java
