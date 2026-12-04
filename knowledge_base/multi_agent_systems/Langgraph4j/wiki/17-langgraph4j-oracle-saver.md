> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# langgraph4j-oracle-saver
**In one sentence:** Persists LangGraph4j checkpoints in Oracle Database via a JDBC-backed saver so graph executions can be resumed, inspected, or released across JVM restarts.
## Key points
- Provides two saver implementations, V1 `OracleSaver` and V2 `OracleSaverV2`, with different table names that are not schema-compatible and require an explicit migration plan (17-langgraph4j-oracle-saver.md:13-16, 17-langgraph4j-oracle-saver.md:301-303).
- Shares one builder contract requiring an application-managed JDBC `DataSource` plus at least one `StateSerializer`, with repeatable `stateSerializer(...)` calls keyed by content type for reading mixed payloads (17-langgraph4j-oracle-saver.md:58-59, 17-langgraph4j-oracle-saver.md:529-532).
- Controls schema lifecycle only through `CreateOption`: `CREATE_NONE`, `CREATE_IF_NOT_EXISTS` (default), `CREATE_OR_REPLACE` which drops and deletes saver data (17-langgraph4j-oracle-saver.md:60-62, 17-langgraph4j-oracle-saver.md:498-527).
- V1 stores each thread in `LANGRAPH4J_THREAD` and history in `LANGRAPH4J_CHECKPOINT`, merges an unreleased thread row on save, and releases by setting `is_released=TRUE` while keeping checkpoint rows (17-langgraph4j-oracle-saver.md:115-116, 17-langgraph4j-oracle-saver.md:148-162).
- V2 keeps only active executions in `LG4JThread`, archives releases into `LG4JThreadTag` with incrementing `released_version`, deletes the live row, and leaves `LG4JCheckpoint` rows pointing at the archived numeric `thread_id` with no foreign key (17-langgraph4j-oracle-saver.md:261-275, 17-langgraph4j-oracle-saver.md:255).
- Serializes state through the first-registered `StateSerializer`, stores the payload as `CLOB` text in `state_data`, and selects the decoder by `state_content_type` on read (17-langgraph4j-oracle-saver.md:155-157, 17-langgraph4j-oracle-saver.md:578-595).
- V1 `tag(config, version)` always returns `Optional.empty()` and `registerInterruption(...)` is a no-op, while V2 implements versioned `tag(...)`, persistent interruption flags, error tags, and a read-only `OracleSaverV2Dashboard` with `selectAllThreads()`/`selectAllTags()` (17-langgraph4j-oracle-saver.md:161-169, 17-langgraph4j-oracle-saver.md:281-299).
- Requires Java 17+, Oracle Database 23ai (or compatible), Oracle JDBC 11 plus Jackson OSON provider, and a state serializer; declared as `org.bsc.langgraph4j:langgraph4j-oracle-saver:1.9.3` with `langgraph4j-core`, `ojdbc11:23.9.0.25.07`, and `ojdbc-provider-jackson-oson:1.0.6` dependencies (17-langgraph4j-oracle-saver.md:29-33, 17-langgraph4j-oracle-saver.md:354-415).
---
## Builder configuration and CreateOption
Shared `AbstractOracleSaver.AbstractBuilder` options (17-langgraph4j-oracle-saver.md:496-533):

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

Exact parameter names are `dataSource`, `createOption`, `stateSerializer` (17-langgraph4j-oracle-saver.md:513-532). Default is `protected CreateOption createOption = CreateOption.CREATE_IF_NOT_EXISTS;` (17-langgraph4j-oracle-saver.md:498).

| Option | Meaning (17-langgraph4j-oracle-saver.md:58-62) |
|---|---|
| `dataSource(...)` | Supplies the JDBC `DataSource` used for all Oracle connections. |
| `stateSerializer(...)` | Registers a serializer used to encode/decode checkpoint state; register at least one before saving. |
| `createOption(CREATE_NONE)` | Reuses an existing schema without issuing DDL. |
| `createOption(CREATE_IF_NOT_EXISTS)` | Creates the selected version's tables when they do not exist; the default. |
| `createOption(CREATE_OR_REPLACE)` | Drops the selected version's saver tables and recreates them; removes existing saver data. |

New-app Quick Start (17-langgraph4j-oracle-saver.md:82-86):

```java
var saver = OracleSaverV2.builder()
        .dataSource(dataSource)
        .stateSerializer(new ObjectStreamStateSerializer<>(AgentState::new))
        .createOption(CreateOption.CREATE_IF_NOT_EXISTS)
        .build();
```

`CreateOption` enum verbatim (17-langgraph4j-oracle-saver.md:848-858):

```java
public enum CreateOption {
    CREATE_NONE,
    CREATE_IF_NOT_EXISTS,
    CREATE_OR_REPLACE
}
```

The JDBC URL must enable the Jackson JSON provider, e.g. `?oracle.jdbc.provider.json=jackson-json-provider` (17-langgraph4j-oracle-saver.md:64). V1 build example uses `OracleSaver.builder()` with the same three calls (17-langgraph4j-oracle-saver.md:186-190); V2 test builds use `OracleSaverV2.builder()` with `CREATE_IF_NOT_EXISTS` (17-langgraph4j-oracle-saver.md:1810-1814).

## V1 saver (OracleSaver)
Class `org.bsc.langgraph4j.checkpoint.OracleSaver` uses `db/v1.1__commands.sql` and `db/migration/v1.1__init.sql` (17-langgraph4j-oracle-saver.md:967-974). V1.1 schema excerpt (17-langgraph4j-oracle-saver.md:1310-1334):

```sql
CREATE TABLE IF NOT EXISTS LANGRAPH4J_THREAD (
   thread_id VARCHAR2(36) PRIMARY KEY,
   thread_name VARCHAR(255),
   is_released BOOLEAN DEFAULT FALSE NOT NULL
);
CREATE INDEX IF NOT EXISTS IDX_LANGRAPH4J_THREAD_NAME_RELEASED
  ON LANGRAPH4J_THREAD(thread_name, is_released)
;
CREATE TABLE IF NOT EXISTS LANGRAPH4J_CHECKPOINT (
   checkpoint_id VARCHAR2(36) PRIMARY KEY,
   thread_id VARCHAR2(36) NOT NULL,
   node_id VARCHAR(255),
   next_node_id VARCHAR(255),
   state_data CLOB NOT NULL,
   state_content_type VARCHAR(255) NOT NULL,
   saved_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
   CONSTRAINT LANGRAPH4J_FK_THREAD
       FOREIGN KEY(thread_id)
       REFERENCES LANGRAPH4J_THREAD(thread_id)
       ON DELETE CASCADE
)
```

The older V1.0 resource lacks `state_content_type` and is retained only for legacy schema compatibility (17-langgraph4j-oracle-saver.md:170, 17-langgraph4j-oracle-saver.md:1281-1304).

Save path merges an unreleased `LANGRAPH4J_THREAD` row for the thread name, then inserts a `LANGRAPH4J_CHECKPOINT` row with checkpoint id, node ids, serialized payload, and serializer content type (17-langgraph4j-oracle-saver.md:148-157). Upsert/insert verbatim (17-langgraph4j-oracle-saver.md:1434-1445):

```sql
MERGE INTO LANGRAPH4J_THREAD existing
USING (SELECT ? AS THREAD_ID, ? AS THREAD_NAME, FALSE AS IS_RELEASED FROM DUAL) new
ON (existing.THREAD_NAME = new.THREAD_NAME AND existing.IS_RELEASED = new.IS_RELEASED)
WHEN NOT MATCHED THEN INSERT (THREAD_ID, THREAD_NAME, IS_RELEASED)
VALUES (new.THREAD_ID, new.THREAD_NAME, new.IS_RELEASED)
-- sqlInsertCheckpoint
INSERT INTO LANGRAPH4J_CHECKPOINT(checkpoint_id, thread_id, node_id, next_node_id, state_data, state_content_type)
SELECT ?, thread_id, ?, ?, ?, ?
FROM LANGRAPH4J_THREAD
WHERE THREAD_NAME = ? AND IS_RELEASED = FALSE
```

Release sets `is_released=TRUE`; checkpoint rows remain but normal loading searches only unreleased rows (17-langgraph4j-oracle-saver.md:161-162):

```sql
UPDATE LANGRAPH4J_THREAD SET is_released = TRUE WHERE thread_name = ? AND is_released = FALSE
```

V1 gaps verbatim (17-langgraph4j-oracle-saver.md:977-990):

```java
protected Tag releaseCheckpointsOnError(RunnableConfig config, LinkedList<Checkpoint> checkpoints, Throwable exception) throws Exception {
    return releaseCheckpoints(config, checkpoints, exception.getMessage());
}
public <State extends AgentState> CompletableFuture<InterruptionMetadata<State>> registerInterruption(RunnableConfig config, InterruptionMetadata<State> interruptionMetadata) {
    return completedFuture(interruptionMetadata);
}
public Optional<Tag> tag(RunnableConfig config, Integer version) throws Exception {
    return Optional.empty();
}
```

V1 limitations: no release tag table or versioned lookup, no persistent interruption state, `thread_name` not declared unique so concurrent active executions with the same name must be avoided (17-langgraph4j-oracle-saver.md:165-170). Deprecated no-op cache hook (17-langgraph4j-oracle-saver.md:999-1002):

```java
@Deprecated(forRemoval = true)
public Collection<Checkpoint> clearCheckpointsCache(String threadId) {
    return List.of();
}
```

## V2 saver (OracleSaverV2) and dashboard
Class `org.bsc.langgraph4j.checkpoint.OracleSaverV2` uses `db/v2.0__commands.sql` and `db/migration/v2.0__init.sql` (17-langgraph4j-oracle-saver.md:788-790, 17-langgraph4j-oracle-saver.md:1047-1049). Schema excerpt (17-langgraph4j-oracle-saver.md:1341-1375):

```sql
CREATE TABLE IF NOT EXISTS LG4JThread (
    thread_id NUMBER(19) GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    thread_name VARCHAR2(255) UNIQUE NOT NULL,
    parent_thread_id NUMBER(19),
    is_interrupted NUMBER(1) DEFAULT 0 NOT NULL CHECK (is_interrupted IN (0, 1)),
    message CLOB,
    created_at TIMESTAMP(6) WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (parent_thread_id) REFERENCES LG4JThread(thread_id)
);
CREATE TABLE IF NOT EXISTS LG4JThreadTag (
    thread_id NUMBER(19) PRIMARY KEY,
    thread_name VARCHAR2(255),
    released_version NUMBER(10),
    parent_thread_id NUMBER(19),
    is_released NUMBER(1) DEFAULT 0 NOT NULL CHECK (is_released IN (0, 1)),
    is_error NUMBER(1) DEFAULT 0 NOT NULL CHECK (is_error IN (0, 1)),
    message CLOB,
    created_at TIMESTAMP(6) WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL
);
CREATE TABLE IF NOT EXISTS LG4JCheckpoint (
    checkpoint_id VARCHAR2(255) PRIMARY KEY,
    parent_checkpoint_id VARCHAR2(255),
    thread_id NUMBER(19) NOT NULL,
    node_id VARCHAR2(255),
    next_node_id VARCHAR2(255),
    state_data CLOB NOT NULL,
    state_content_type VARCHAR2(255) NOT NULL,
    saved_at TIMESTAMP(6) WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_lg4jcheckpoint_thread_id ON LG4JCheckpoint(thread_id);
CREATE INDEX IF NOT EXISTS idx_lg4jcheckpoint_thread_id_saved_at_desc ON LG4JCheckpoint(thread_id, saved_at DESC);
```

`LG4JCheckpoint.thread_id` intentionally has no foreign key so released checkpoints can keep referencing the archived row id after the live thread is deleted (17-langgraph4j-oracle-saver.md:255). `thread_id` is an Oracle identity value and `thread_name` is unique among live threads (17-langgraph4j-oracle-saver.md:261).

Release copies the live row into `LG4JThreadTag`, assigns `MAX(released_version)+1`, records release/error/message/creation time, then deletes the live row (17-langgraph4j-oracle-saver.md:268-275). Insert-tag verbatim (17-langgraph4j-oracle-saver.md:1529-1560):

```sql
INSERT INTO LG4JThreadTag (
    thread_id, thread_name, released_version, parent_thread_id,
    is_released, is_error, message, created_at
)
SELECT
    t.thread_id, t.thread_name,
    COALESCE((SELECT MAX(tag.released_version) FROM LG4JThreadTag tag
              WHERE tag.thread_name = t.thread_name), 0) + 1,
    t.parent_thread_id, 1, ?, ?, t.created_at
FROM LG4JThread t
WHERE t.thread_name = ?
-- sqlReleaseThread_deleteThread
DELETE FROM LG4JThread WHERE thread_id = ?
```

Error path sets `is_error=1` and extracts the `GraphRunnerException` message via `ExceptionUtils.findCauseByType` else `exception.getMessage()`; normal path sets `is_error=0` with nullable message (17-langgraph4j-oracle-saver.md:1075-1099). Method dispatch verbatim (17-langgraph4j-oracle-saver.md:1113-1122):

```java
protected BaseCheckpointSaver.Tag releaseCheckpoints(RunnableConfig config, LinkedList<Checkpoint> checkpoints, @Nullable String message) throws Exception {
    return internalReleaseCheckpoints(threadId(config), checkpoints, message, null);
}
protected BaseCheckpointSaver.Tag releaseCheckpointsOnError(RunnableConfig config, LinkedList<Checkpoint> checkpoints, Throwable exception) throws Exception {
    return internalReleaseCheckpoints(threadId(config), checkpoints, null, exception);
}
```

Interruption sets `is_interrupted=1` with reason on the live row (17-langgraph4j-oracle-saver.md:295, 17-langgraph4j-oracle-saver.md:1562-1563):

```sql
UPDATE LG4JThread SET is_interrupted = 1, message = ? WHERE thread_name = ? AND is_interrupted = 0
```

Versioned read example (17-langgraph4j-oracle-saver.md:285-291):

```java
var config = RunnableConfig.builder()
        .threadId("customer-support-thread")
        .build();
var releasedVersion = saver.tag(config, 1);
```

`AbstractOracleSaverV2.tag(...)` supports optional `THREAD_ROW_ID` metadata key `"MYSQL_THREAD_ROW_ID"` to scope the tag query by `thread_id` (17-langgraph4j-oracle-saver.md:775, 17-langgraph4j-oracle-saver.md:793-801). `addThreadRowId` verbatim (17-langgraph4j-oracle-saver.md:781-785):

```java
public final RunnableConfig addThreadRowId(RunnableConfig config, int threadRowId) {
    return RunnableConfig.builder(config)
            .addMetadata(THREAD_ROW_ID, threadRowId)
            .build();
}
```

`OracleSaverV2Dashboard` is read-only: exposes `selectAllThreads()` and `selectAllTags()`, returns `ThreadRecord(id, name, isInterrupted, message, createdAt)` / `TagRecord(id, name, version, parentId, isReleased, isError, message, createdAt)`, never initializes tables, and its `releaseCheckpoints`, `releaseCheckpointsOnError`, `registerInterruption` return null with a no-op `initTables` (17-langgraph4j-oracle-saver.md:299, 17-langgraph4j-oracle-saver.md:1179-1197, 17-langgraph4j-oracle-saver.md:1251-1273).

V2 limitations: not schema-compatible with V1, no active foreign key on `LG4JCheckpoint.thread_id`, unique live `thread_name` shared by concurrent executions, released history only via `tag(...)`, boolean-like fields are checked `NUMBER(1)` with `0`/`1` (17-langgraph4j-oracle-saver.md:301-307).

## Shared persistence base
`AbstractOracleSaver` holds `dataSource`, `stateSerializerMap` (`LinkedHashMap(2)`), and `sqlCommands`, loads `sqlCommandsResourcePath()` plus `sqlInitResourcePath()`, and applies `CREATE_OR_REPLACE` drops then creates (17-langgraph4j-oracle-saver.md:496-499, 17-langgraph4j-oracle-saver.md:535-576). Oracle-specific read tuning verbatim (17-langgraph4j-oracle-saver.md:611-623):

```java
OracleStatement oracleStatement = preparedStatement.unwrap(OracleStatement.class);
oracleStatement.defineColumnType(1, OracleTypes.VARCHAR); // checkpoint_id
oracleStatement.defineColumnType(2, OracleTypes.VARCHAR); // node_id
oracleStatement.defineColumnType(3, OracleTypes.VARCHAR); // next_node_id
oracleStatement.defineColumnType(4, OracleTypes.CLOB); // state_data
oracleStatement.defineColumnType(5, OracleTypes.VARCHAR); // state_data_type
oracleStatement.setLobPrefetchSize(Integer.MAX_VALUE); // Workaround for Oracle JDBC bug 37030121
```

First-registered serializer encodes; decode looks up by stored content type (17-langgraph4j-oracle-saver.md:578-595):

```java
private StateSerializer<? extends AgentState> encoderStateSerializer() {
    return stateSerializerMap.values().iterator().next(); // get first added state serializer;
}
protected final Map<String, Object> decodeState(String binaryPayload, String contentType) throws IOException, ClassNotFoundException {
    final var stateSerializer = stateSerializerMap.get(contentType);
    if (stateSerializer == null) {
        throw new IllegalStateException(
                "Content Type used for store state '%s' has not been provided!".formatted(contentType));
    }
    return stateSerializer.readDataFromString(binaryPayload).data();
}
```

`loadCheckpoints` builds `Checkpoint(id, nodeId, nextNodeId, state)` from the `sqlSelectCheckpoints` query (17-langgraph4j-oracle-saver.md:606-638). `updatedCheckpoint` updates when `config.checkPointId()` is present else inserts (17-langgraph4j-oracle-saver.md:716-736). `exec` uses auto-commit; `execTransaction` disables auto-commit with rollback on error (17-langgraph4j-oracle-saver.md:738-758). Note: the chunk truncates the tail of `AbstractOracleSaver.java` at 17-langgraph4j-oracle-saver.md:760 (`... (truncated, 101 more characters)`), so contents after that point are not covered here.

## SQL commands, dependencies, and tests
Command resources in chunk: `src/main/resources/db/v1.0__commands.sql`, `db/v1.1__commands.sql`, `db/v2.0__commands.sql` (17-langgraph4j-oracle-saver.md:1378-1611). V1 checkpoint select joins `LANGRAPH4J_CHECKPOINT` to `LANGRAPH4J_THREAD` and filters `is_released != TRUE` ordered by `saved_at DESC` (17-langgraph4j-oracle-saver.md:1408-1417); V2 live select reads only `LG4JThread` via `matched_thread` CTE while tag select joins `LG4JThreadTag` with `WHERE %s thread_name = ? AND t.released_version = ?` (17-langgraph4j-oracle-saver.md:1481-1495, 17-langgraph4j-oracle-saver.md:1568-1587).

`pom.xml` (`artifactId langgraph4j-oracle-saver`, parent `1.9.3`) depends on `langgraph4j-core`, `com.oracle.database.jdbc:ojdbc11:23.9.0.25.07`, `ojdbc-provider-jackson-oson:1.0.6`, `jspecify`, plus test-scoped `langgraph4j-core[test-jar]`, JUnit (`jupiter`, `platform-launcher`, `vintage-engine`), and Testcontainers `testcontainers`/`junit-jupiter`/`oracle-free`, with surefire excluding `**/*ITest.java` (17-langgraph4j-oracle-saver.md:354-468).

Tests `OracleSaverTest` and `OracleSaverV2Test` extend `AbstractCheckpointSaverTest`, start `gvenzl/oracle-free:23.7-slim-faststart` Testcontainers (`OracleSaverTest` / `OracleSaverV2Test` database names) or reuse `ORACLE_JDBC_URL`/`ORACLE_JDBC_USER`/`ORACLE_JDBC_PASSWORD` env, append `?oracle.jdbc.provider.json=jackson-json-provider` to the URL, and build the matching saver with `CREATE_IF_NOT_EXISTS` (17-langgraph4j-oracle-saver.md:1636-1710, 17-langgraph4j-oracle-saver.md:1741-1815).

**Covers:** langgraph4j-oracle-saver/README.md, SAVER_V1.md, SAVER_V2.md, pom.xml, src/main/java/org/bsc/langgraph4j/checkpoint/AbstractOracleSaver.java, AbstractOracleSaverV2.java, CreateOption.java, OracleSaver.java, OracleSaverV2.java, OracleSaverV2Dashboard.java, src/main/resources/db/migration/v1.0__init.sql, src/main/resources/db/migration/v1.1__init.sql, src/main/resources/db/migration/v2.0__init.sql, src/main/resources/db/v1.0__commands.sql, src/main/resources/db/v1.1__commands.sql, src/main/resources/db/v2.0__commands.sql, src/test/java/org/bsc/langgraph4j/checkpoint/OracleSaverTest.java, OracleSaverV2Test.java
