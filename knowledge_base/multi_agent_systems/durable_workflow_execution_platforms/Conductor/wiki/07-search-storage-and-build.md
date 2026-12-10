> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# ES8 Persistence + File/GCS Storage + Gradle Build
**In one sentence:** This macro-component is the Elasticsearch 8 index DAO plus the pluggable external file-storage backends (local Conductor filesystem and GCS) and the pinned Gradle wrapper.
## Key points
- ES8 persistence indexes workflows/tasks via the `elasticsearch-java` Java API client (`8.19.11`, Docker `8.19.x`), selected at build time with `./gradlew :conductor-server:bootJar -PindexingBackend=elasticsearch8` (`es8` also accepted) and at runtime with `conductor.indexing.type=elasticsearch8` (07-es8-persistence-and-file-storage-and-gcs-storage.md:32-44, 07-es8-persistence-and-file-storage-and-gcs-storage.md:48-50).
- Activation is Spring-conditional: `ElasticSearchV8Enabled extends AllNestedConditions` requires `conductor.indexing.enabled=true` (missing counts as true) plus `conductor.indexing.type=elasticsearch8` (07-es8-persistence-and-file-storage-and-gcs-storage.md:180-212); wiring exposes `@Primary IndexDAO es8IndexDAO`, `RestClient`/`RestClientBuilder`, and `es8RetryTemplate` with `FixedBackOffPolicy` 1000ms (07-es8-persistence-and-file-storage-and-gcs-storage.md:644-664).
- Index management uses composable templates, write aliases, and an ILM policy: `${indexPrefix}-default-ilm-policy`, hot-phase rollover `max_primary_shard_size=50gb`, aliases `${indexPrefix}_workflow|_task|_task_log|_message|_event`, bootstrap `${alias}-000001`, refresh `30s` (07-es8-persistence-and-file-storage-and-gcs-storage.md:17-24, 07-es8-persistence-and-file-storage-and-gcs-storage.md:1273, 07-es8-persistence-and-file-storage-and-gcs-storage.md:1315-1325).
- `ElasticSearchRestDAOV8 implements IndexDAO` splits work across `Es8IndexManagementSupport`, `Es8SearchSupport`, `Es8BulkIngestionSupport`, with a 6-core indexing pool and a 1-core/2-max log pool, per-doc-type `BulkIngester` keyed by `(docType, Refresh)`, and refresh policy `refreshOnWrite→Refresh.True`, else `waitForIndexRefresh→Refresh.WaitFor`, else async bulk (07-es8-persistence-and-file-storage-and-gcs-storage.md:750-792, 07-es8-persistence-and-file-storage-and-gcs-storage.md:822-879, 07-es8-persistence-and-file-storage-and-gcs-storage.md:1051-1084).
- Structured search is a hand-rolled parser (`Expression`/`GroupedExpression`/`NameValue` + `internal/{AbstractNode,BooleanOp,ComparisonOp,ConstValue,ListConst,Name,Range}`) emitting ES8 `Query` DSL: `=`→`term` (or `wildcard` on `*`, `missingField` for `null`), `!=`→`mustNot(term)`, `IN`→`terms`, `BETWEEN`/`>`/`<`→`range`, `STARTS_WITH`→`prefix`, `IS null|not null`→`missing|exists`, plus legacy `classifier=workflow` backfill via `should(classifierQuery, missingField)` (07-es8-persistence-and-file-storage-and-gcs-storage.md:1824-1902, 07-es8-persistence-and-file-storage-and-gcs-storage.md:2105-2234, 07-es8-persistence-and-file-storage-and-gcs-storage.md:2544-2563).
- `ConductorFileStorage implements FileStorage` (`StorageType.CONDUCTOR`) stores under `conductor/{workflowId}/{fileId}`, serves `/api/files/content/{workflowId}/{fileId}` with optional HMAC (`?op=&exp=&kid=&sig=`), commits via temp `*.part` + `ATOMIC_MOVE`, enforces `maxSize`, rejects path escape, and throws `UnsupportedOperationException` for all multipart ops (07-es8-persistence-and-file-storage-and-gcs-storage.md:5237-5244, 07-es8-persistence-and-file-storage-and-gcs-storage.md:5292-5358, 07-es8-persistence-and-file-storage-and-gcs-storage.md:5360-5434).
- `GcsFileStorage implements FileStorage` (`StorageType.GCS`, `google-cloud-storage:2.36.1`) signs V4 URLs (`PUT` upload / `GET` download), reads info via `storage.get(BlobId)`, and stubs multipart as generate-URL / return-`uploadId` / no-op; the Gradle wrapper is pinned to `gradle-8.14.3-bin.zip` (07-es8-persistence-and-file-storage-and-gcs-storage.md:5770-5776, 07-es8-persistence-and-file-storage-and-gcs-storage.md:5948-6002, 07-es8-persistence-and-file-storage-and-gcs-storage.md:6036-6040).
- Truncated in chunk (contents not fully visible, not guessed): `ElasticSearchRestDAOV8.java` cut after `doesResourceExist` (~44711 more chars), `Es8BulkIngestionSupport.java` (~1720 more chars), `Es8IndexManagementSupport.java` (~7921 more chars), `Es8SearchSupport.java` (~1734 more chars), `TestElasticSearchRestDAOV8.java` (~23493 more chars) (07-es8-persistence-and-file-storage-and-gcs-storage.md:953, 07-es8-persistence-and-file-storage-and-gcs-storage.md:1215, 07-es8-persistence-and-file-storage-and-gcs-storage.md:1513, 07-es8-persistence-and-file-storage-and-gcs-storage.md:1781, 07-es8-persistence-and-file-storage-and-gcs-storage.md:4296).
---
## ES8 persistence (`es8-persistence/`)
48 source files (07-es8-persistence-and-file-storage-and-gcs-storage.md:5).

Build selection and client (07-es8-persistence-and-file-storage-and-gcs-storage.md:28-36, 07-es8-persistence-and-file-storage-and-gcs-storage.md:96-143):
```sh
./gradlew :conductor-server:bootJar -PindexingBackend=elasticsearch8
```
- `-PindexingBackend=es8` is also accepted (07-es8-persistence-and-file-storage-and-gcs-storage.md:36).
- `es8-persistence/build.gradle` excludes `elasticsearch-rest-high-level-client`, pins `ext['elasticsearch.version'] = revElasticSearch8`, depends on `elasticsearch-rest-client` + `co.elastic.clients:elasticsearch-java`, and replaces the jar with a `shadowJar` merging `META-INF/services/*` + `META-INF/maven/*` (07-es8-persistence-and-file-storage-and-gcs-storage.md:110-157).

Runtime config (`conductor.elasticsearch.*`, defaults shown) (07-es8-persistence-and-file-storage-and-gcs-storage.md:58-83):
```properties
conductor.indexing.type=elasticsearch8
conductor.elasticsearch.url=localhost:9200
conductor.elasticsearch.indexPrefix=conductor
conductor.elasticsearch.indexRefreshInterval=30s
conductor.elasticsearch.refreshOnWrite=false
conductor.elasticsearch.trustCertPath=
conductor.elasticsearch.asyncWorkerQueueSize=100
conductor.elasticsearch.asyncMaxPoolSize=12
conductor.elasticsearch.asyncBufferFlushTimeout=10
conductor.elasticsearch.username=someusername
conductor.elasticsearch.password=somepassword
```
| Property (`ElasticSearchProperties`, `@ConfigurationProperties("conductor.elasticsearch")`) | Default (07-es8-persistence-and-file-storage-and-gcs-storage.md:245-327) |
|---|---|
| `url` | `localhost:9200` |
| `indexPrefix` | `conductor` |
| `clusterHealthColor` | `green` |
| `indexBatchSize` | `1` |
| `asyncWorkerQueueSize` | `100` |
| `asyncMaxPoolSize` | `12` |
| `asyncBufferFlushTimeout` | `Duration.ofSeconds(10)` (`@DurationUnit(SECONDS)`) |
| `indexShardCount` | `5` |
| `indexReplicasCount` | `1` |
| `taskLogResultLimit` | `10` |
| `indexRefreshInterval` | `Duration.ofSeconds(30)` (`@DurationUnit(SECONDS)`) |
| `trustCertPath` | unset (PEM path for HTTPS) |
| `restClientConnectionRequestTimeout` | `-1` |
| `autoIndexManagementEnabled` | `true` |
| `documentTypeOverride` | `""` (ES6 use; only when auto management is off) |
| `username` / `password` | unset (BASIC auth) |
| `waitForIndexRefresh` | `false` |
| `refreshOnWrite` | `false` |

URL parsing and client wiring (07-es8-persistence-and-file-storage-and-gcs-storage.md:480-505, 07-es8-persistence-and-file-storage-and-gcs-storage.md:566-642):
- `toURLs()` splits `url` on `,`, trims, drops empties, prepends `http://` when scheme is absent, throws `IllegalArgumentException("conductor.elasticsearch.url must include at least one host")` when empty (07-es8-persistence-and-file-storage-and-gcs-storage.md:480-497).
- `elasticRestClientBuilder` converts to `HttpHost[]`, applies `setConnectionRequestTimeout` only when `> 0`, adds `BasicCredentialsProvider` only when both username and password are set, and builds an `SSLContext` from `trustCertPath` via `CertificateFactory X.509` → `KeyStore` entries `conductor-es-cert-<i>` (07-es8-persistence-and-file-storage-and-gcs-storage.md:572-642).

DAO core, visible portion (07-es8-persistence-and-file-storage-and-gcs-storage.md:746-929):
```java
private static final String WORKFLOW_DOC_TYPE = "workflow";
private static final String TASK_DOC_TYPE = "task";
private static final String LOG_DOC_TYPE = "task_log";
private static final String EVENT_DOC_TYPE = "event";
private static final String MSG_DOC_TYPE = "message";
private static final int TASK_LOG_DELETE_BATCH_SIZE = 500;
private static final int CORE_POOL_SIZE = 6;
```
- Index names come from `getIndexName(documentType)`: blank prefix → `documentType`, trailing `_` → `prefix + documentType`, else `prefix + "_" + documentType` (07-es8-persistence-and-file-storage-and-gcs-storage.md:921-929).
- `setup()` (`@PostConstruct`) delegates to `indexManagementSupport.setup()`; `shutdown()` (`@PreDestroy`) closes bulk ingesters, both executors (30s grace), and the transport (07-es8-persistence-and-file-storage-and-gcs-storage.md:881-915).
- `doesResourceExist(resourcePath)` sends `HEAD`, returns true on 200, false on 404, and on 405 falls back to `GET` (07-es8-persistence-and-file-storage-and-gcs-storage.md:939-953).

Bulk ingestion (07-es8-persistence-and-file-storage-and-gcs-storage.md:1001-1209):
```java
void indexObject(String index, String docType, Object doc) {
    indexObject(index, docType, null, doc, defaultRefreshPolicy());
}
private Refresh defaultRefreshPolicy() {
    if (properties.isRefreshOnWrite()) return Refresh.True;
    return properties.isWaitForIndexRefresh() ? Refresh.WaitFor : null;
}
```
- Non-null refresh → synchronous `elasticSearchClient.index(...refresh(refreshPolicy))` under `retryTemplate` with `Monitors.recordESIndexTime` / queue-size gauges; null → `BulkOperation` index op added to a `BulkIngester` keyed by `(docType, refreshPolicy)` (07-es8-persistence-and-file-storage-and-gcs-storage.md:1055-1113).
- `BulkIngester.of` uses `elasticSearchAsyncClient`, `maxOperations(indexBatchSize)`, `maxConcurrentRequests(max(1,min(4,asyncMaxPoolSize)))`, optional `flushInterval(asyncBufferFlushTimeout, SECONDS, bulkScheduler)` on daemon thread `es8-bulk-flush`, plus `globalSettings(refresh)` when set (07-es8-persistence-and-file-storage-and-gcs-storage.md:1193-1209).

Index management, visible portion (07-es8-persistence-and-file-storage-and-gcs-storage.md:1270-1493):
- `setup()` waits for healthy cluster, then (if `autoIndexManagementEnabled`) creates templates + workflow/task/task-log/message/event indices (07-es8-persistence-and-file-storage-and-gcs-storage.md:1315-1325).
- `initIndexesTemplates()` loads `/template_workflow.json`, `/template_task.json`, `/template_task_log.json`, `/template_event.json`, `/template_message.json` and calls `initIndexAliasTemplate` with pattern `<alias>-*` and `priority(500L)` composed of the `common-settings` component template (07-es8-persistence-and-file-storage-and-gcs-storage.md:1333-1409).

Search support, visible portion (07-es8-persistence-and-file-storage-and-gcs-storage.md:1569-1767):
```java
Query boolQueryBuilder(String expression, String queryString) throws ParserException {
    Query queryBuilder = Query.of(q -> q.matchAll(m -> m));
    if (StringUtils.isNotEmpty(expression)) {
        Expression exp = Expression.fromString(expression);
        queryBuilder = exp.getFilterBuilder();
    }
    if (StringUtils.isBlank(queryString) || "*".equals(queryString.trim())) return queryBuilder;
    Query stringQuery = Query.of(q -> q.simpleQueryString(qs -> qs.query(queryString)));
    Query baseQuery = queryBuilder;
    return Query.of(q -> q.bool(b -> b.must(stringQuery).must(baseQuery)));
}
```
- `searchObjectIds` disables `_source` fetch (`src.fetch(false)`), enables `trackTotalHits`, applies `from/start`, `size`, optional sort (07-es8-persistence-and-file-storage-and-gcs-storage.md:1617-1640); `getObjectCounts` uses `elasticSearchClient.count` (07-es8-persistence-and-file-storage-and-gcs-storage.md:1672-1679).
- `searchArchivableWorkflows` ranges `endTime` in `[now-ttl-1d, now-ttl)`, `should(COMPLETED, FAILED, TIMED_OUT, TERMINATED)` with `minimumShouldMatch("1")`, `mustNot(exists(archived))`, top 1000 (07-es8-persistence-and-file-storage-and-gcs-storage.md:1681-1718); `searchRecentRunningWorkflows` ranges `updateTime` in millis with `status=RUNNING`, top 5000 sorted `updateTime:ASC` (07-es8-persistence-and-file-storage-and-gcs-storage.md:1720-1767).

Query parser mapping (`NameValue.getFilterBuilder`, visible) (07-es8-persistence-and-file-storage-and-gcs-storage.md:2040-2198, 07-es8-persistence-and-file-storage-and-gcs-storage.md:2544-2605):
| Operator | ES8 `Query` built |
|---|---|
| `=` | `wildcard` if unquoted value contains `*`, else `term(field, toFieldValue)` (+ legacy `classifier=workflow` backfill) |
| `!=` | `bool.mustNot(term)` |
| `IN (...)` | `terms(field, values)` (+ legacy classifier backfill) |
| `BETWEEN low AND high` | `range.untyped(field).gte(low).lte(high)` |
| `>` / `<` | `range.untyped(field).gt\|lt(value)` |
| `STARTS_WITH` | `prefix(field, unquoted)` |
| `IS null` / `= null` | `bool.mustNot(exists(field))` |
| `IS not null` / `!= null` | `exists(field)` |
- `ComparisonOp.Operators` = `BETWEEN, =, <, >, IN, !=, IS, STARTS_WITH` (07-es8-persistence-and-file-storage-and-gcs-storage.md:2544-2563); `ConstValue.SystemConsts` = `NULL("null"), NOT_NULL("not null")` (07-es8-persistence-and-file-storage-and-gcs-storage.md:2657-2669); `Expression.fromString` wraps bytes in `BufferedInputStream(ByteArrayInputStream)` (07-es8-persistence-and-file-storage-and-gcs-storage.md:1900-1902).

Checked-in mappings (07-es8-persistence-and-file-storage-and-gcs-storage.md:3039-3324): `template_event.json` (46 lines: `action/created/event/id/messageId/name/output.workflowId/status`), `template_message.json` (27 lines: `created/messageId/payload(keyword,index:false,doc_values:false)/queue`), `template_task.json` (76 lines, `dynamic:false`), `template_task_log.json` (23 lines: `createdTime/log(keyword,index:false)/taskId`), `template_workflow.json` (95 lines, `dynamic:false`, incl. `classifier`, `archived`, `rawJSON(keyword,index:false)`, `taskToDomain(object,enabled:false)`).

Tests (07-es8-persistence-and-file-storage-and-gcs-storage.md:3326-5120): `ElasticSearchConditionsTest` (enabled only for `indexing.enabled=true` + `type=elasticsearch8`; rejects `enabled=false`, `elasticsearch.version=8` alone, `type=elasticsearch`), `ElasticSearchPropertiesTest` (both refresh flags default false; `toURLs` trims + defaults to http; blank URL throws naming `conductor.elasticsearch.url`), `ElasticSearchRestDAOV8ResourceExistenceTest` (HEAD 404→false, HEAD 405→GET fallback, HEAD 200→true; search failures → empty lists for logs/messages/events), `ElasticSearchTest` container `elasticsearch:8.19.11` with `xpack.security.enabled=false`, `discovery.type=single-node`, `ES_JAVA_OPTS -Xms512m -Xmx512m`.

## File storage (`file-storage/`)
5 source files (07-es8-persistence-and-file-storage-and-gcs-storage.md:5121-5123); `build.gradle` depends on `conductor-common`, `conductor-core`, `spring-webmvc` (+ `spring-boot-starter`/`spring-web` compileOnly) (07-es8-persistence-and-file-storage-and-gcs-storage.md:5124-5134).

Activation (07-es8-persistence-and-file-storage-and-gcs-storage.md:5164-5186):
```java
@ConditionalOnProperty(name = "conductor.file-storage.enabled", havingValue = "true")
public class ConductorFileStorageConfiguration {
    @Bean @ConditionalOnProperty(name = "conductor.file-storage.type", havingValue = "conductor")
    public FileStorage conductorFileStorage(ConductorFileStorageProperties properties) { ... }
    @Bean public ForwardedHeaderFilter forwardedHeaderFilter() { return new ForwardedHeaderFilter(); }
}
```
Keys (`additional-spring-configuration-metadata.json`) (07-es8-persistence-and-file-storage-and-gcs-storage.md:5453-5484):
| Property | Note |
|---|---|
| `conductor.file-storage.conductor.directory` | shared by all server nodes in multi-node deployments |
| `conductor.file-storage.conductor.base-url` | absolute HTTP(S) public base; else derived from current request |
| `conductor.file-storage.conductor.max-size` | default `104857600` bytes per upload |
| `conductor.file-storage.conductor.signing.enabled` | default `false` |
| `conductor.file-storage.conductor.signing.keys` | ordered HMAC keys; first signs, all verify |

Behavior (`ConductorFileStorage`) (07-es8-persistence-and-file-storage-and-gcs-storage.md:5237-5448): `CONTENT_PATH = "/api/files/content/"`, `BUFFER_SIZE = 8192`; constructor normalizes `directory`, `Files.createDirectories`, wraps failure in `NonTransientException`; `getStorageType()` returns `StorageType.CONDUCTOR`; `writeContent` streams with `maxSize` guard into `*.part` temp file then `moveIntoPlace` (`ATOMIC_MOVE, REPLACE_EXISTING`); `readContent` returns `Files.newInputStream`; `getStorageFileInfo` returns null unless regular file, else `exists=true`, `contentHash=null`, `contentSize=Files.size`; `contentUrl` requires 3-segment `conductor/{workflowId}/{fileId}` else `NonTransientException("Unexpected Conductor file storage path: ...")`, signs via `FileStorageUrlSigner` when enabled; `resolveStoragePath`/`validatedRelativePath` reject blank/absolute/`..` and escapes outside `baseDirectory`.

## GCS storage (`gcs-storage/`)
5 source files (07-es8-persistence-and-file-storage-and-gcs-storage.md:5764-5766); `build.gradle` depends on `conductor-common`, `conductor-core`, `com.google.cloud:google-cloud-storage:2.36.1` (+ `spring-boot-starter` compileOnly) (07-es8-persistence-and-file-storage-and-gcs-storage.md:5767-5777).

Activation and credentials (07-es8-persistence-and-file-storage-and-gcs-storage.md:5812-5848):
```java
@ConditionalOnProperty(name = "conductor.file-storage.enabled", havingValue = "true")
@ConditionalOnProperty(name = "conductor.file-storage.type", havingValue = "gcs")
public Storage fileStorageGcsStorage(GcsFileStorageProperties p) {
    StorageOptions.Builder builder = StorageOptions.newBuilder().setProjectId(p.getProjectId());
    GoogleCredentials credentials = getCredentials(p); // FileInputStream(credentialsFile) or null
    if (credentials != null) builder.setCredentials(credentials);
    return builder.build().getService();
}
```
- Missing/blank `credentialsFile` → null (falls back to `GOOGLE_APPLICATION_CREDENTIALS`/ADC); `IOException` → `FileStorageException("Failed to load GCS credentials from: ...")` (07-es8-persistence-and-file-storage-and-gcs-storage.md:5837-5847).
- `@ConfigurationProperties("conductor.file-storage.gcs")`: `bucketName`, `projectId`, `credentialsFile` (07-es8-persistence-and-file-storage-and-gcs-storage.md:5870-5900); metadata descriptions name the bucket, owning project, and service-account JSON fallback chain (07-es8-persistence-and-file-storage-and-gcs-storage.md:6009-6027).

`GcsFileStorage` (07-es8-persistence-and-file-storage-and-gcs-storage.md:5932-6003):
```java
public StorageType getStorageType() { return StorageType.GCS; }
BlobInfo blobInfo = BlobInfo.newBuilder(BlobId.of(bucketName, storagePath)).build();
storage.signUrl(blobInfo, expiration.getSeconds(), TimeUnit.SECONDS,
    Storage.SignUrlOption.httpMethod(httpMethod), Storage.SignUrlOption.withV4Signature());
```
- Upload = signed `PUT`, download = signed `GET`; `getStorageFileInfo` returns null when `blob == null || !blob.exists()`, else `exists=true`, `md5`, `size` (07-es8-persistence-and-file-storage-and-gcs-storage.md:5948-5973); `initiateMultipartUpload` returns `generateUploadUrl(..., Duration.ofHours(1))`, `generatePartUploadUrl` returns `uploadId`, `completeMultipartUpload` is a no-op (07-es8-persistence-and-file-storage-and-gcs-storage.md:5975-5993).

## Gradle wrapper (`gradle/`)
1 source file (07-es8-persistence-and-file-storage-and-gcs-storage.md:6030-6032); `gradle/wrapper/gradle-wrapper.properties` (07-es8-persistence-and-file-storage-and-gcs-storage.md:6034-6041):
```
distributionBase=GRADLE_USER_HOME
distributionPath=wrapper/dists
distributionUrl=https\://services.gradle.org/distributions/gradle-8.14.3-bin.zip
zipStoreBase=GRADLE_USER_HOME
zipStorePath=wrapper/dists
```

**Covers:** `es8-persistence/` (README, `build.gradle`, `config/ElasticSearch{Conditions,Properties,V8Configuration}`, `dao/index/{ElasticSearchRestDAOV8,Es8BulkIngestionSupport,Es8IndexManagementSupport,Es8SearchSupport}`, `dao/query/parser/{Expression,FilterProvider,GroupedExpression,NameValue}`, `dao/query/parser/internal/{AbstractNode,BooleanOp,ComparisonOp,ConstValue,FunctionThrowingException,ListConst,Name,ParserException,Range}`, `resources/template_{workflow,task,task_log,event,message}.json`, config/DAO/parser tests + `utils/TestUtils` + `task_summary.json`/`workflow_summary.json`/`expected_template_task_log.json`); `file-storage/` (`build.gradle`, `filestorage/config/ConductorFileStorageConfiguration`, `filestorage/storage/ConductorFileStorage`, spring metadata, `ConductorFileStorageTest`); `gcs-storage/` (`build.gradle`, `gcs/config/{GcsFileStorageConfiguration,GcsFileStorageProperties}`, `gcs/storage/GcsFileStorage`, spring metadata); `gradle/wrapper/gradle-wrapper.properties`
