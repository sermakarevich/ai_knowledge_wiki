> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# AWS SQS event queue, Azure Blob storage, Cassandra persistence, and common
**In one sentence:** This bundle wires AWS SQS as an event queue, Azure Blob as external-payload/file storage, Cassandra as the primary DAO backend, and `common` as the shared model/validation library every other module builds on.
## Key points
- `awssqs-event-queue` exposes an `EventQueueProvider` of type `"sqs"` that lazily builds one cached `SQSObservableQueue` per queue URI with configured `batchSize`, `pollTimeInMS`, `visibilityTimeout`, and Rx `Scheduler` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:296-315).
- SQS wiring is Spring-conditional on `conductor.event-queues.sqs.enabled=true`, builds `SqsClient` from `DefaultCredentialsProvider` with `AWS_REGION` (fallback `US_EAST_1`) plus an optional test endpoint override, and registers default `COMPLETED`/`FAILED` listener queues named `<appId>_sqs_notify_<stack>_<STATUS>` (or `listenerQueuePrefix`) with per-account `sqs:SendMessage` policies (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:71-104, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:117-150).
- `SQSObservableQueue` implements `ObservableQueue` (`observe`/`ack`/`publish`/`size`/`setUnackTimeout`/`start`/`stop`), resolves the queue URL via list-or-create, sizes via `APPROXIMATE_NUMBER_OF_MESSAGES` (returning `-1` on error), and adjusts visibility via `ChangeMessageVisibility` on the message receipt handle (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:411-456, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:569-579).
- `azureblob-storage` provides two backends: `AzureBlobPayloadStorage` (`ExternalPayloadStorage`, gated on `conductor.external-payload-storage.type=azureblob`) for large workflow/task JSON payloads with SAS-signed READ/WRITE URLs, and `AzureBlobFileStorage` (`FileStorage`, gated on `conductor.file-storage.enabled=true` + `type=azure-blob`) returning `StorageType.AZURE_BLOB` with SAS upload/download URLs and block-list multipart completion (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1129-1138, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1375-1418, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1648-1697).
- `cassandra-persistence` implements `ExecutionDAO`/`MetadataDAO`/`EventHandlerDAO`/`RateLimitingDAO` on DataStax `Cluster`/`Session` (gated on `conductor.db.type=cassandra`), auto-creates the keyspace and all tables on DAO construction, wraps metadata/event-handler reads in `ConcurrentMapCacheManager` caches refreshed on a fixed delay, and rate-limits via timeuuid rows in `task_rate_limit` with TTL (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1982-2023, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2775-2799, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2352-2358, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:3801-3811).
- `CassandraPollDataDAO` is explicitly a dummy that throws `UnsupportedOperationException` from every method, directing callers to `ExecutionDAOFacade` instead (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:3735-3758).
- `common` defines the shared domain model — `Task`, `TaskDef`, `TaskResult`, `TaskType`, `WorkflowDef`, `WorkflowTask`, `Workflow`, `EventHandler`, `ExternalPayloadStorage`, file/agent/AI types, validation constraints, and the Jackson `ObjectMapper` setup — with `TaskType` enumerating system tasks from `SIMPLE`/`WAIT`/`HUMAN` through `LLM_*`, `LIST_MCP_TOOLS`/`CALL_MCP_TOOL`, and `AGENT`/`CANCEL_AGENT` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:13398-13457, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:9052-9088).
- Truncated in chunk (contents not fully visible, not guessed): `SQSObservableQueue.java` tail, `CassandraBaseDAO.java` tail, `CassandraExecutionDAO.java` body, `CassandraMetadataDAO.java` body, `Statements.java` body, `CassandraExecutionDAOSpec.groovy`, `EventHandler.java` tail, `Task.java` body, `TaskDef.java` tail, `WorkflowDef.java` tail, `WorkflowTask.java` body, `TaskSummary.java` tail, `Workflow.java` tail, `WorkflowSummary.java` tail, `AgentConfig.java` tail, `ConstraintParamUtilTest.java` tail, `WorkflowDefValidatorTest.java` tail (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:653, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2875, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:3268, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:3710, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:4222, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:4821, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:7257, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:8106, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:8537, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:10685, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:11262, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:12083, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:12557, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:12998, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:14303, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:19410, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:19971).
---
## awssqs-event-queue
AWS SQS implementation of the event-queue SPI used by WAIT tasks and event handlers (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:3-5).

Dependencies (`awssqs-event-queue/build.gradle`) (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:9-24):
```
dependencies {
    implementation project(':conductor-common')
    implementation project(':conductor-core')
    compileOnly 'org.springframework.boot:spring-boot-starter'
    implementation "org.apache.commons:commons-lang3"
    implementation "com.google.guava:guava:${revGuava}"
    implementation "software.amazon.awssdk:sqs:${revAwsSdk}"
    implementation "io.reactivex:rxjava:${revRxJava}"
}
```

### SQSEventQueueConfiguration
Enabled only when `conductor.event-queues.sqs.enabled=true` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:71-74):
```
@Configuration
@EnableConfigurationProperties(SQSEventQueueProperties.class)
@ConditionalOnProperty(name = "conductor.event-queues.sqs.enabled", havingValue = "true")
```
Client construction (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:86-104):
```
SqsClientBuilder builder = SqsClient.builder().credentialsProvider(credentialsProvider);
String region = System.getenv("AWS_REGION");   // fallback Region.US_EAST_1
if (!sqsProperties.getEndpoint().isEmpty()) {
    builder.endpointOverride(URI.create(sqsProperties.getEndpoint()));
}
```
Default listener queues fire only for `conductor.default-event-queue.type=sqs` (`matchIfMissing = true`), cover `Status.COMPLETED` and `Status.FAILED`, and name each queue `<prefix><STATUS>` where the prefix defaults to `conductorProperties.getAppId() + "_sqs_notify_" + stack` (`stack = getStack() + "_"` when set) unless `listenerQueuePrefix` is blank-checked otherwise; each non-blank comma-split entry of `authorizedAccounts` is added via `builder.addAccountToAuthorize(...)` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:112-150).

### SQSEventQueueProperties
Prefix `conductor.event-queues.sqs` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:177):

| Property | Default | Meaning |
|---|---|---|
| `batchSize` | `1` | max messages fetched per request (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:181) |
| `pollTimeDuration` | `Duration.ofMillis(100)` | polling interval (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:184) |
| `visibilityTimeout` | `Duration.ofSeconds(60)` (`@DurationUnit(SECONDS)`) | SQS visibility timeout (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:187-188) |
| `listenerQueuePrefix` | `""` | prefix for default listener queues (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:191) |
| `authorizedAccounts` | `""` | comma-separated AWS account ids allowed to send (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:194) |
| `endpoint` | `""` | custom endpoint for a local SQS test server (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:197) |

### SQSEventQueueProvider and SQSObservableQueue
Provider (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:296-315):
```
public String getQueueType() { return "sqs"; }
public ObservableQueue getQueue(String queueURI) {
    return queues.computeIfAbsent(queueURI, q -> new SQSObservableQueue.Builder()
        .withBatchSize(this.batchSize).withClient(client)
        .withPollTimeInMS(this.pollTimeInMS).withQueueName(queueURI)
        .withVisibilityTimeout(this.visibilityTimeoutInSeconds)
        .withScheduler(scheduler).build());
}
```
`SQSObservableQueue` reports `getType() == "sqs"`, maps `ack(messages)` to batch delete, `publish(messages)` to batch send, `size()` to `GetQueueAttributes(APPROXIMATE_NUMBER_OF_MESSAGES)` with `-1` fallback, and `setUnackTimeout` to `ChangeMessageVisibilityRequest` with `(int)(unackTimeout/1000)` seconds on `message.getReceipt()` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:382, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:417-456). `Builder` defaults are `visibilityTimeout = 30` (seconds), `batchSize = 5`, `pollTimeInMS = 100` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:502-510). Queue resolution is list-by-prefix or create (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:569-579). Cross-account access is granted by attaching a generated policy `Effect=Allow, Action=sqs:SendMessage, Resource=<queueARN>, Principal={AWS:[...]}`, serialized with Jackson `Version=2012-10-17`; no policy is attached when the account list is empty (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:591-636). The publish/receive loop body is truncated in the chunk and not described here (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:653).

Spring metadata documents `conductor.event-queues.sqs.enabled` and `conductor.default-event-queue.type` (hint value `sqs` for WAIT tasks) (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:659-685). Tests mock `SQSObservableQueue` (`getOrCreateQueue()="junit_queue_url"`, real `getOnSubscribe`/`observe`) to drive `DefaultEventQueueProcessor.updateByTaskRefName/updateByTaskId`, and verify observe fan-out, receive-exception recovery, and the capitalized `Version/Statement/Effect/Principal/Action/Resource/AWS` policy JSON shape (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:747-803, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:930-962, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1002-1032).

## azureblob-storage
Azure Blob backend for oversized workflow/task payloads and for the generic file-storage API (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1037-1046).

The README states payloads over `conductor.[workflow|task].[input|output].payload.threshold.kb` are offloaded, warns the SDK is pinned/tested at **v12.2.0** with possible jackson/netty conflicts, suggests Azurite for tests, and requires `es.set.netty.runtime.available.processors=false` under ES5 persistence (or okhttp as alternate HTTP client) (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1045-1087). Example (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1061-1068):
```properties
conductor.additional.modules=com.netflix.conductor.azureblob.AzureBlobModule
workflow.external.payload.storage=AZURE_BLOB
workflow.external.payload.storage.azure_blob.connection_string=DefaultEndpointsProtocol=http;AccountName=devstoreaccount1;...
workflow.external.payload.storage.azure_blob.signedurlexpirationseconds=360
```

### Payload storage (`com.netflix.conductor.azureblob`)
`AzureBlobConfiguration` fires on `conductor.external-payload-storage.type=azureblob` and builds `AzureBlobPayloadStorage(idGenerator, properties)` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1129-1138). `AzureBlobProperties` prefix is `conductor.external-payload-storage.azureblob` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1165):

| Property | Default |
|---|---|
| `connectionString` | `null` |
| `containerName` | `"conductor-payloads"` |
| `endpoint` | `null` |
| `sasToken` | `null` |
| `signedUrlExpirationDuration` (`@DurationUnit(SECONDS)`) | `Duration.ofSeconds(5)` |
| `workflowInputPath` / `workflowOutputPath` | `"workflow/input/"` / `"workflow/output/"` |
| `taskInputPath` / `taskOutputPath` | `"task/input/"` / `"task/output/"` |

(04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1168-1194). Auth prefers `connectionString`; else `endpoint` (+ optional SAS token); else throws `NonTransientException("Missing property for connectionString OR endpoint")` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1344-1367). `getLocation` reuses an explicit `path` or generates `<basePath><idGenerator.generate()>.json` per `PayloadType` (`WORKFLOW_INPUT/WORKFLOW_OUTPUT/TASK_INPUT/TASK_OUTPUT`), then returns a SAS URL: the raw `sasToken` when configured, otherwise a generated SAS with read-only permission for `Operation.READ` or write+create for `WRITE`, expiring `now + expirationSec` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1375-1418, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1483-1501). `upload` uses `uploadWithResponse(payload, payloadSize, Content-Type: application/json, ...)` and `download` buffers via `ByteArrayOutputStream` into a `ByteArrayInputStream`; both wrap `BlobStorageException`/IO errors in `NonTransientException("Error communicating with Azure")` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1429-1475). Tests cover missing-credentials failure, connection-string vs endpoint construction, and fixed vs generated paths for all four payload types (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1797-1893).

### File storage (`org.conductoross.conductor.azureblob`)
`AzureBlobFileStorageConfiguration` fires on `conductor.file-storage.enabled=true`, builds `BlobServiceClient` from `connectionString` when `conductor.file-storage.type=azure-blob`, and injects its container client into `AzureBlobFileStorage` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1535-1558). Properties prefix `conductor.file-storage.azure-blob` carries only `containerName` and `connectionString` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1581-1602, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1717-1731). `AzureBlobFileStorage.getStorageType()` returns `StorageType.AZURE_BLOB`; upload/download URLs are container SAS URLs (write+create vs read); `getStorageFileInfo` returns exists/contentHash(base64 md5)/contentSize or `null` on error; `initiateMultipartUpload` returns `idGenerator.generate()` as the upload id ("Azure uses block IDs"); `completeMultipartUpload` calls `commitBlockList(partETags)` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1648-1711).

## cassandra-persistence
Cassandra DAO backend over the DataStax driver (`cassandra-driver-core`), plus Spock/testcontainers tests (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1917-1935).

`CassandraConfiguration` fires on `conductor.db.type=cassandra`; `cluster(properties)` builds `Cluster.builder().addContactPoint(host).withPort(port)` with optional `withCredentials(username, password)` and logs cluster/host metadata; `session(cluster)` returns `cluster.connect()` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:1982-2023). Beans: `MetadataDAO` = `CacheableMetadataDAO(CassandraMetadataDAO)`, `CassandraExecutionDAO`, `EventHandlerDAO` = `CacheableEventHandlerDAO(CassandraEventHandlerDAO)`, `CassandraPollDataDAO`, conditional `CassandraFileMetadataDAO`, `CassandraRateLimitingDAO`, and `Statements(keyspace)` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2025-2084).

`CassandraProperties` prefix `conductor.cassandra` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2112):

| Property | Default |
|---|---|
| `hostAddress` / `port` | `"127.0.0.1"` / `9142` |
| `cluster` / `keyspace` | `""` / `"conductor"` |
| `username` / `password` | `""` / `""` |
| `shardSize` | `100` (tasks per partition for workflow sharding) |
| `replicationStrategy` / `replicationFactorKey` / `replicationFactorValue` | `"SimpleStrategy"` / `"replication_factor"` / `3` |
| `readConsistencyLevel` / `writeConsistencyLevel` | `LOCAL_QUORUM` / `LOCAL_QUORUM` |
| `taskDefCacheRefreshInterval` / `eventHandlerCacheRefreshInterval` (`@DurationUnit(SECONDS)`) | `60s` / `60s` |
| `eventExecutionPersistenceTtl` | `Duration.ZERO` |

(04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2115-2164).

### Schema and statements
`Constants.DAO_NAME = "cassandra"`; tables `workflows, task_lookup, task_def_limit, task_rate_limit, workflow_definitions, workflow_defs_index, task_definitions, event_handlers, event_executions, file_metadata, file_metadata_by_workflow, file_metadata_by_task`; `DEFAULT_SHARD_ID = 1`, `DEFAULT_TOTAL_PARTITIONS = 1`, entity types `"workflow"`/`"task"` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:3920-3966). `CassandraBaseDAO` constructor calls `init()`, which executes `CREATE KEYSPACE IF NOT EXISTS` (strategy/factor from properties, durable writes) and every `CREATE TABLE IF NOT EXISTS`, including `workflows((workflow_id, shard_id), entity, task_id)` with static `total_tasks`/`total_partitions`, `file_metadata(file_id)` plus by-workflow/by-task index tables (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2775-2799, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2801-2859). The remainder of `CassandraBaseDAO` is truncated in the chunk (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2875). `Statements` documents the full DML list in its javadoc (workflow/task/event-handler/event-execution inserts, selects, updates with `USING TTL ?` for event executions, deletes) and exposes them as prepared-statement builders; its method bodies are truncated in the chunk (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:4028-4102, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:4222).

### DAO behavior
- `CassandraEventHandlerDAO` prepares insert/select-all/delete with write/read/write consistency levels; `addEventHandler` and `updateEventHandler` share one upsert; `removeEventHandler` binds by name; `getEventHandlersForEvent(event, activeOnly)` filters the full list in memory by event and `isActive`, wrapping driver failures in `TransientException` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2930-2968, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2976-3027).
- `CassandraExecutionDAO implements ExecutionDAO, ConcurrentExecutionLimitDAO`, derives `eventExecutionsTTL` from `getEventExecutionPersistenceTtl().getSeconds()`, prepares ~20 insert/select/update/delete statements with per-operation consistency levels, and implements `getPendingTasksByWorkflow` as an in-memory filter on `taskType` + `IN_PROGRESS`; one method is noted as a deliberately unimplemented dummy; the bulk of the class is truncated in the chunk (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:3078-3122, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:3194-3207, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:3268).
- `CassandraMetadataDAO` and `CassandraFileMetadataDAO` bodies are truncated in the chunk and not described here (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:3710).
- `CassandraRateLimitingDAO` records one `task_rate_limit` row per execution keyed by timeuuid with TTL expiry; `exceedsRateLimitPerFrequency` reads the `rateLimitPerFrequency`/`rateLimitFrequencyInSeconds` pair from the `TaskDef` (falling back to the task) and is documented as approximate because count-then-insert is not atomic, mirroring the Redis implementation (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:3801-3842).
- `CassandraPollDataDAO` throws `UnsupportedOperationException("...not implemented in CassandraPollDataDAO. Please use ExecutionDAOFacade instead.")` from `updateLastPollData` and both `getPollData` overloads (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:3739-3758).
- `CachingConfig` enables Spring caching with `TASK_DEF_CACHE = "taskDefCache"`, `EVENT_HANDLER_CACHE = "eventHandlerCache"` on a `ConcurrentMapCacheManager` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2626-2636). Both cacheable DAOs schedule refresh with `Executors.newSingleThreadScheduledExecutor().scheduleWithFixedDelay(refresh, 0, intervalSeconds, SECONDS)`; use positional SpEL keys `#p0.name` (required because the module is not compiled with `-parameters`); serve `getAll*` from the native `ConcurrentHashMap` when non-empty and fall back to a clear-and-repopulate refresh that records `Monitors.error` on failure (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2352-2367, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2381-2426, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2496-2543, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2586-2599). Workflow-def methods on `CacheableMetadataDAO` pass straight through to the underlying DAO (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:2551-2584).

## common
Shared library: domain/DTO model, validation, Jackson setup, and utilities consumed by `core`, persistence, queues, and clients (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:5318-5381).

- `annotations.protogen` contributes `@ProtoEnum`, `@ProtoField(id)`, `@ProtoMessage` for POJO-to-protobuf mapping (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:5381-5509).
- Jackson is centralized in `ObjectMapperBuilderConfiguration`/`ObjectMapperConfiguration`/`ObjectMapperProvider` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:5509-5665); `JsonProtoModule` bridges Jackson and protobuf (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:6087-6240).
- Validation constraints: `NoSemiColonConstraint`, `OwnerEmailMandatoryConstraint`, `TaskReferenceNameUniqueConstraint`, `TaskTimeoutConstraint`, `ValidNameConstraint`, applied via `ConstraintParamUtil`, with `ErrorResponse`/`ValidationError` types (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:5665-6087, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:13166-13321, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:13584-13742; test tail truncated at 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:19410).
- Core model (fully or partly visible): `Auditable`/`BaseDef`/`EnvironmentVariable`/`SchemaDef`, `Permission`, `EventExecution`, `ExecutionMetadata`, `PollData`, `TaskExecLog`, `TaskResult` (380 lines), `BulkResponse`, `WorkflowMessage`, `AggregateTokenUsage`, `ExternalStorageLocation`, `SearchResult`, `WorkflowTestRequest`, `EnvUtils`, `SummaryUtil`, `TaskUtils` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:6240-6557, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:7260-7619, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:8540-9029, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:11265-11625, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:13001-13584). `Task.java` (1154 lines), `EventHandler.java` (711 lines), `TaskDef.java` (618 lines), `WorkflowDef.java` (597 lines), `WorkflowTask.java` (825 lines), `TaskSummary.java` (466 lines), `Workflow.java` (588 lines), `WorkflowSummary.java` (470 lines) are truncated in the chunk; only their headers/visible portions ground claims here (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:7257, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:8106, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:8537, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:10685, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:11262, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:12083, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:12557, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:12998).
- `TaskType` enumerates `SIMPLE, DYNAMIC, FORK_JOIN, FORK_JOIN_DYNAMIC, DECISION, SWITCH, JOIN, DO_WHILE, SUB_WORKFLOW, START_WORKFLOW, EVENT, WAIT, HUMAN, USER_DEFINED, HTTP, LAMBDA, INLINE, EXCLUSIVE_JOIN, TERMINATE, KAFKA_PUBLISH, JSON_JQ_TRANSFORM, SET_VARIABLE, NOOP, LLM_TEXT_COMPLETE, LLM_CHAT_COMPLETE, LLM_INDEX_TEXT, LLM_SEARCH_INDEX, LLM_GENERATE_EMBEDDINGS, LLM_STORE_EMBEDDINGS, LLM_GET_EMBEDDINGS, LIST_MCP_TOOLS, CALL_MCP_TOOL, PULL_WORKFLOW_MESSAGES, AGENT, GET_AGENT_CARD, CANCEL_AGENT` with `TASK_TYPE_*` string constants and a built-in-tasks set (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:9052-9128).
- Workflow-definition support types: `CacheConfig`, `DynamicForkJoinTask(List)`, `IdempotencyStrategy`, `RateLimitConfig`, `RerunWorkflowRequest`, `SkipTaskRequest`, `StartWorkflowRequest` (198 lines), `StateChangeEvent`, `SubWorkflowParams`, `UpgradeWorkflowRequest`, `WorkflowClassifier`, `WorkflowDefSummary` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:9159-9882, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:9882-10809).
- `ExternalPayloadStorage` contract: `Operation{READ, WRITE}`, `PayloadType{WORKFLOW_INPUT, WORKFLOW_OUTPUT, TASK_INPUT, TASK_OUTPUT}`, `getLocation(operation, payloadType, path)` (+ digest-based overload defaulting to the 3-arg form), `upload(path, payload, payloadSize)`, `download(path)` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:13398-13457).
- `org.conductoross.conductor` additions: AI/agent metadata (`AgentConfig` — tail truncated — `AgentExecutionDetail/Summary`, `AgentRun`, `AgentSSEEvent`, `AgentStartRequest/Response`, `AgentStatusResponse`, `CallbackConfig`, `CliConfig`, `CodeExecutionConfig`, `CompileResponse`, tracking-workflow, `GuardrailConfig`, `HandoffConfig`, inject-task, plan-inspection, `MemoryConfig`, `ModelParser`, `OutputTypeConfig`, `PrefillToolCallConfig`, `PromptTemplateRef`, skill deploy/detail/file/summary, `TaskListResponse`, `TerminationConfig`, `ThinkingConfig`, `ToolConfig`, `WorkerRef`), `StringTemplate`/`TextUtils`, task execution helpers, `SignalResponse`/`TaskRun`/`WorkflowRun`/`WorkflowStatus`, file-model DTOs (`FileHandle`, `FileUpload*`, `Multipart*`, `StorageType`), `CredentialMeta`, `TokenUsageLog`, `Documented`, `JsonSchemaValidator` (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:13779-17512).
- Tests live under `common/src/test` (constraints, `EventHandlerTest`, metadata, agent, workflow-validator, task/summary utils) with `TestObjectMapperConfiguration` and `application.properties`; `ConstraintParamUtilTest` and `WorkflowDefValidatorTest` tails are truncated in the chunk (04-awssqs-event-queue-and-azureblob-storage-and-cas.md:17512-20121, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:19410, 04-awssqs-event-queue-and-azureblob-storage-and-cas.md:19971).

**Covers:** `awssqs-event-queue/` (config, `SQSObservableQueue`, spring metadata, tests); `azureblob-storage/` (README, payload + file storage, configs, properties, spring metadata, payload-storage test); `cassandra-persistence/` (config, cache wrappers, all DAOs, `Constants`, `Statements`, spring metadata, Spock specs); `common/` (annotations, config, constraints, Jackson module, `common.metadata.*`, `common.model.*`, `common.run.*`, `common.utils.*`, `common.validation.*`, `sdk/workflow/executor/task`, `org.conductoross.conductor.{ai,common,core.execution.tasks,model}`, tests)
