> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# langgraph4j-dynamodb-saver
**In one sentence:** Amazon DynamoDB-backed checkpoint saver for LangGraph4j that persists graph checkpoints in a single DynamoDB table with optional S3 offloading for large payloads.
## Key points
- Publishes Maven artifact `langgraph4j-dynamodb-saver` (`langgraph4j::dynamodb::saver`, parent `langgraph4j-parent:1.9.3`) with `jar` packaging (pom.xml:13).
- Depends on AWS SDK v2 `dynamodb` + `url-connection-client` (compile), optional `s3` for large-payload offloading, plus `langgraph4j-core`, `jspecify`, and `slf4j-api` (pom.xml:60).
- Uses a single-table design with `PK` (HASH) + `SK` (RANGE) composite key and `PAY_PER_REQUEST` billing: `CHECKPOINT_{threadId}` / `{checkpointId}`, `CHUNK_{threadId}#{checkpointId}` / `CHUNK`, `RELEASED_{threadId}` / `MARKER` (DynamoDBRepository.java:37).
- `DynamoDBRepository` is the low-level DynamoDB operator and `DynamoDBSaver extends AbstractCheckpointSaver implements LG4JLoggable` wires serialization, storage routing, and table lifecycle together (DynamoDBSaver.java:72).
- `StorageStrategy` routes payloads larger than `S3_OFFLOAD_THRESHOLD = 350 * 1024` to S3 when an `s3Bucket`/`s3Client` is configured, otherwise keeps them in DynamoDB chunks (StorageStrategy.java:57).
- `DynamoDBSaver.Builder` requires `tableName`, `stateSerializer`, and `dynamoDbClient`, requires `s3Client` when `s3Bucket` is set, and `dropTableFirst(true)` implies `createTableIfNotExists(true)` (DynamoDBSaver.java:179).
- State is serialized via `StateSerializer.writeDataAsString` / `readDataFromString` with a strict `contentType` equality check, and checkpoint loads skip entries that fail deserialization (DynamoDBSaver.java:246).
- No files were read beyond the chunk; in the chunk, 4 files were truncated and are only partially visible: `DynamoDBRepository.java`, `DynamoDBSaver.java`, `StorageStrategy.java`, and `DynamoDBSaverTest.java`.
---
## Build and dependencies
Description is `Amazon DynamoDB Checkpoint Saver for LangGraph4j` (pom.xml:16):

```xml
<artifactId>langgraph4j-dynamodb-saver</artifactId>
<packaging>jar</packaging>
<description>Amazon DynamoDB Checkpoint Saver for LangGraph4j</description>
<name>langgraph4j::dynamodb::saver</name>
```

| Dependency | Version / scope | Purpose |
|---|---|---|
| `org.bsc.langgraph4j:langgraph4j-core` | `${project.parent.version}`, compile | core graph/checkpoint types (pom.xml:48) |
| `org.jspecify:jspecify` | managed, compile | `@Nullable` annotations (pom.xml:54) |
| `software.amazon.awssdk:dynamodb` | `${aws.sdk.version}` (`2.27.21`), compile | `DynamoDbClient` (pom.xml:61) |
| `software.amazon.awssdk:s3` | `${aws.sdk.version}`, optional | large-payload offloading (pom.xml:68) |
| `software.amazon.awssdk:url-connection-client` | `${aws.sdk.version}`, compile | lightweight HTTP client, no Netty (pom.xml:76) |
| `org.slf4j:slf4j-api` | managed, compile | logging (pom.xml:82) |
| `langgraph4j-core` test-jar | `${project.version}`, test | `AbstractCheckpointSaverTest` base (pom.xml:89) |
| `junit-jupiter`, `junit-jupiter-params` | test | unit + parameterized tests (pom.xml:98) |
| `testcontainers`, `junit-jupiter` (testcontainers), `minio` | `1.21.3` BOM, test | DynamoDB Local + MinIO integration tests (pom.xml:120) |

Surefire excludes `**/*ITest.java` and sets `<skipTests>true</skipTests>` (pom.xml:142).

**Covers:** `langgraph4j-dynamodb-saver/pom.xml`

## DynamoDBRepository — low-level table operator
Package-private `class DynamoDBRepository` documented as `Low-level DynamoDB operations for the DynamoDBSaver` (DynamoDBRepository.java:35). Key-naming table verbatim (DynamoDBRepository.java:37):

```
PK                                     SK                Description
─────────────────────────────────────  ────────────────  ─────────────────────────────
CHECKPOINT_{threadId}                  {checkpointId}    Checkpoint metadata item
CHUNK_{threadId}#{checkpointId}        CHUNK             Serialized state payload
RELEASED_{threadId}                    MARKER            Thread-released sentinel
```

Item attributes are `PK`, `SK`, `checkpointId`, `nodeId`, `nextNodeId`, `contentType`, `parentCheckpointId` (optional lineage), `ref_loc` (`"DYNAMODB"` or `"S3"`), `ref_key`, `payload` (binary, CHUNK items only), and `ttl` (optional epoch-second DynamoDB TTL) (DynamoDBRepository.java:47).

PK/SK generators (DynamoDBRepository.java:76):

```java
static String checkpointPK(String threadId) {
    return "CHECKPOINT_" + threadId;
}
static String checkpointSK(String checkpointId) {
    return checkpointId;
}
static String chunkPK(String threadId, String checkpointId) {
    return format("CHUNK_%s#%s", threadId, checkpointId);
}
static String chunkSK() {
    return "CHUNK";
}
static String releasedPK(String threadId) {
    return "RELEASED_" + threadId;
}
static String releasedSK() {
    return "MARKER";
}
```

Record returned to the saver (DynamoDBRepository.java:115):

```java
record CheckpointRecord(
        String threadId,
        String checkpointId,
        String nodeId,
        String nextNodeId,
        byte[] payload,
        String contentType,
        Long savedAt,
        String parentCheckpointId,
        String refLoc,
        String refKey
        ) {
}
```

Fields are `client`, `tableName`, `ttlSeconds`, `storageStrategy` with constructor `DynamoDBRepository(DynamoDbClient client, String tableName, Long ttlSeconds, StorageStrategy storageStrategy)` (DynamoDBRepository.java:131).

| Operation | Behavior visible in chunk |
|---|---|
| `createTableIfNotExists()` | `createTable` with `PK` HASH + `SK` RANGE, `PAY_PER_REQUEST`; waits via `waitUntilTableExists`; no-ops on `ResourceInUseException` (DynamoDBRepository.java:151) |
| `dropTable()` | `deleteTable` + `waitUntilTableNotExists`; no-ops on `ResourceNotFoundException` (DynamoDBRepository.java:184) |
| `putCheckpoint(threadId, checkpointId, nodeId, nextNodeId, payload, contentType, parentCheckpointId, allowOverwrite)` | stores payload via `storageStrategy.storeData(chunkKey, s3Key, payload, allowOverwrite)`, sets `refKey = "S3".equals(refLoc) ? s3Key : chunkKey`, writes metadata item with `savedAt`, optional `parentCheckpointId` and `ttl`, and `attribute_not_exists(PK)` when `!allowOverwrite` (DynamoDBRepository.java:208) |
| `loadCheckpointRecords(threadId)` | queries `PK = :pk` with `scanIndexForward(false)` (newest SK first) and paginates; per-record payload fetch is past the chunk truncation point (DynamoDBRepository.java:275) |

Batch constants are `BATCH_WRITE_MAX_ITEMS = 25`, `BATCH_RETRY_MAX_ROUNDS = 3`, `BATCH_RETRY_BACKOFF_MS = 100` (DynamoDBRepository.java:66). Remainder of `DynamoDBRepository.java` (588 lines) past `QueryRequest.Builder reqBuilde` is truncated in the chunk, so delete/release-query paths are not described here.

**Covers:** `langgraph4j-dynamodb-saver/src/main/java/org/bsc/langgraph4j/checkpoint/DynamoDBRepository.java`

## DynamoDBSaver — checkpoint-saver facade
Class javadoc: stores all checkpoints in a single DynamoDB table using composite primary key (`PK` + `SK`); state serialized via supplied `StdStateSerializer` and stored as a separate chunk item to stay within DynamoDB's 400 KB limit (DynamoDBSaver.java:26). Table layout verbatim (DynamoDBSaver.java:33):

```
PK                                    SK                   Purpose
─────────────────────────────────     ─────────────────    ─────────────────────────────
CHECKPOINT_{threadId}                 {checkpointId}       Checkpoint metadata
CHUNK_{threadId}#{checkpointId}       CHUNK                Serialized state payload
RELEASED_{threadId}                   MARKER               Thread-released sentinel
```

Canonical usage (DynamoDBSaver.java:44):

```java
DynamoDBSaver saver = DynamoDBSaver.builder()
    .tableName("lg4j-checkpoints")
    .dynamoDbClient(client)
    .stateSerializer(new ObjectStreamStateSerializer<>(AgentState::new))
    .createTableIfNotExists(true)
    .build();
```

Builder fields (DynamoDBSaver.java:83):

```java
private String tableName;
private StateSerializer<? extends AgentState> stateSerializer;
private Long ttlSeconds;
private boolean createTableIfNotExists = false;
private boolean dropTableFirst = false;
private DynamoDbClient dynamoDbClient;
private String s3Bucket;
private String s3KeyPrefix;
private S3Client s3Client;
```

| Builder method | Meaning |
|---|---|
| `tableName(...)` | required table name (DynamoDBSaver.java:98) |
| `stateSerializer(...)` | required `StateSerializer<State>` (DynamoDBSaver.java:107) |
| `ttlSeconds(long)` | optional TTL; every item carries `ttl` epoch-seconds for DynamoDB TTL expiry (DynamoDBSaver.java:117) |
| `createTableIfNotExists(boolean)` | `CreateTable` when missing (DynamoDBSaver.java:127) |
| `dropTableFirst(boolean)` | delete + recreate on startup; implies `createTableIfNotExists = true`; useful for tests (DynamoDBSaver.java:135) |
| `dynamoDbClient(...)` | required injected client (DynamoDBSaver.java:145) |
| `s3Bucket(...)` | S3 bucket; payloads exceeding 350KB go to S3 (DynamoDBSaver.java:155) |
| `s3KeyPrefix(...)` | prefix for bucket-level isolation (DynamoDBSaver.java:163) |
| `s3Client(...)` | required when `s3Bucket` is set (DynamoDBSaver.java:171) |

`build()` enforces `requireNonNull(tableName)`, `requireNonNull(stateSerializer)`, `requireNonNull(dynamoDbClient)`, `requireNonNull(s3Client)` when bucket set, then `new DynamoDBSaver(this)` (DynamoDBSaver.java:178). Constructor builds a `StorageStrategy(client, tableName, s3Client, s3Bucket, s3KeyPrefix, ttlSeconds)` plus a `DynamoDBRepository`, then runs `dropTable()` and/or `createTableIfNotExists()` per flags (DynamoDBSaver.java:209).

Serialization helpers (DynamoDBSaver.java:246):

```java
private byte[] encodeState(Map<String, Object> data) throws IOException {
    return stateSerializer.writeDataAsString(data).getBytes(StandardCharsets.UTF_8);
}
```

`decodeState(payload, contentType)` throws `IllegalStateException` when `contentType` differs from `stateSerializer.contentType()` (DynamoDBSaver.java:253). `loadCheckpoints(config)` returns empty when `repository.isThreadReleased(threadId)`, otherwise loads `CheckpointRecord`s, decodes each, builds `Checkpoint.builder().id(...).nodeId(...).nextNodeId(...).state(state).build()`, and skips entries that fail deserialization (DynamoDBSaver.java:267). `insertedCheckpoint(config, checkpoints, checkpoint)` uses `config.checkPointId()` as `parentCheckpointId` and calls `putCheckpoint(..., allowOverwrite=false)` (DynamoDBSaver.java:300). Remainder of `DynamoDBSaver.java` (397 lines) past the `insertedCheckpoint` payload-encode block is truncated in the chunk.

**Covers:** `langgraph4j-dynamodb-saver/src/main/java/org/bsc/langgraph4j/checkpoint/DynamoDBSaver.java`

## StorageStrategy — DynamoDB vs S3 routing
Class javadoc: 350KB threshold gives safety margin below DynamoDB's 400KB item limit; follows Python reference `langchain-aws/checkpoint/dynamodb/storage_strategy.py` (StorageStrategy.java:52). Threshold and batch constants (StorageStrategy.java:57):

```java
static final int S3_OFFLOAD_THRESHOLD = 350 * 1024;
private static final int BATCH_WRITE_MAX_ITEMS = 25;
private static final int S3_DELETE_MAX_OBJECTS = 1000;
private static final int BATCH_RETRY_MAX_ROUNDS = 3;
private static final long BATCH_RETRY_BACKOFF_MS = 100;
```

Constructor `StorageStrategy(DynamoDbClient dynamoDbClient, String tableName, S3Client s3Client, String s3Bucket, String s3KeyPrefix, Long ttlSeconds)` strips leading/trailing slashes from `s3KeyPrefix`, sets `s3Enabled = s3Client != null && s3Bucket != null`, and calls `ensureS3LifecyclePolicy()` when S3 + positive TTL (StorageStrategy.java:88).

| Method | Contract visible in chunk |
|---|---|
| `shouldOffloadToS3(byte[] data)` | `false` when S3 disabled; else `data.length > S3_OFFLOAD_THRESHOLD` (StorageStrategy.java:118) |
| `storeData(chunkKey, s3Key, data, allowOverwrite)` | returns `"S3"` after `storeToS3`, else `"DYNAMODB"` after `storeToDynamoDB` (StorageStrategy.java:143) |
| `retrieveData(refKey, refLocation)` | `"DYNAMODB"` → `retrieveFromDynamoDB`, `"S3"` → `retrieveFromS3`, else logs `Invalid storage location` and returns `null` (StorageStrategy.java:164) |
| `batchDeleteData(items)` | groups `(refKey, refLocation)` pairs by location, batch-deletes each group, returns `Map.of("failed", failedKeys)` (StorageStrategy.java:183) |
| `storeToDynamoDB(chunkKey, data, allowOverwrite)` | `PK`/`SK=CHUNK`/`payload` item plus `ttl` when set; `attribute_not_exists(PK)` when `!allowOverwrite`; silently skips on `ConditionalCheckFailedException` when insert-only (StorageStrategy.java:225) |
| `retrieveFromDynamoDB(chunkKey)` | `getItem` with `projectionExpression("payload")`; `null` when missing (StorageStrategy.java:254) |

Remainder of `StorageStrategy.java` (550 lines) past `processBatchWithRetry` request-builder setup is truncated in the chunk, so batch-retry, S3 store/retrieve/delete, and lifecycle-policy bodies are not described here.

**Covers:** `langgraph4j-dynamodb-saver/src/main/java/org/bsc/langgraph4j/checkpoint/StorageStrategy.java`

## Tests
`DynamoDBRepositoryTest` checks key patterns without a DynamoDB instance: `CHECKPOINT_t1`, `CHUNK_t1#cp1`, `CHUNK`, `RELEASED_t1`, `MARKER`, plus `CheckpointRecord` with parent/ref fields and nullable parent (DynamoDBRepositoryTest.java:15).

`DynamoDBSaverTest extends AbstractCheckpointSaverTest` uses DynamoDB Local (`amazon/dynamodb-local:latest`) and MinIO (`minio/minio:latest`) Testcontainers; each test builds a fresh table via `dropTableFirst=true` and `buildSaverReuse` reuses the table to prove cross-instance persistence (DynamoDBSaverTest.java:52). `buildCheckpointSaver(stateSerializer, threadId)` points a `DynamoDbClient` at the container endpoint with dummy credentials and builds with `.createTableIfNotExists(true)` (DynamoDBSaverTest.java:166). Graph helpers `singleNodeGraph()` and `chatGraph()` and the `testMultiTurnChatbot` / `testWithTTL` bodies past the TTL client-builder are truncated in the chunk. `StorageStrategyTest` covers threshold logic (100KB stays, 400KB offloads, disabled S3 never offloads) and store/retrieve/batch-delete plus `allowOverwrite` conditional writes for both backends (StorageStrategyTest.java:104). Test logging sets `.level = SEVERE` with `org.bsc.langgraph4j.level = FINEST` (logging.properties:1).

**Covers:** `langgraph4j-dynamodb-saver/src/test/java/org/bsc/langgraph4j/checkpoint/DynamoDBRepositoryTest.java`, `langgraph4j-dynamodb-saver/src/test/java/org/bsc/langgraph4j/checkpoint/DynamoDBSaverTest.java`, `langgraph4j-dynamodb-saver/src/test/java/org/bsc/langgraph4j/checkpoint/StorageStrategyTest.java`, `langgraph4j-dynamodb-saver/src/test/resources/logging.properties`

**Covers:** `langgraph4j-dynamodb-saver/pom.xml`, `langgraph4j-dynamodb-saver/src/main/java/org/bsc/langgraph4j/checkpoint/`
