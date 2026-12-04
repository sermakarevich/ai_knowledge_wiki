> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# os-persistence-and-os-persistence-v2-and-os-persistence-v3-and-polyglot-clients
**In one sentence:** Version-isolated OpenSearch `IndexDAO` backends (a deprecated generic stub plus `opensearch2`/`opensearch3` modules with shaded clients) and pointers to out-of-repo polyglot SDKs.
## Key points
- The generic `os-persistence` module is a deprecation stub that throws `IllegalStateException` on `conductor.indexing.type=opensearch` with a boxed migration message directing users to `opensearch2` or `opensearch3` (os-persistence/src/main/java/com/netflix/conductor/os/config/OpenSearchDeprecationConfiguration.java:135-167).
- `os-persistence-v2` activates only when `conductor.indexing.enabled=true` (default true) plus `conductor.indexing.type=opensearch2`, and `os-persistence-v3` only on `type=opensearch3`, via `AllNestedConditions` subclasses `OpenSearchV2Enabled` / `OpenSearchV3Enabled` (os-persistence-v2/src/main/java/org/conductoross/conductor/os2/config/OpenSearchConditions.java:578-594, os-persistence-v3/src/main/java/org/conductoross/conductor/os3/config/OpenSearchConditions.java:5375-5391).
- Both v2 and v3 share the `conductor.opensearch.*` property namespace with legacy `conductor.elasticsearch.*` fallback (new namespace wins), a `version` default of `2`, `SUPPORTED_VERSIONS = Set.of(1, 2)`, and rejection of unsupported versions (os-persistence-v2/src/main/java/org/conductoross/conductor/os2/config/OpenSearchProperties.java:769-786, os-persistence-v3/src/main/java/org/conductoross/conductor/os3/config/OpenSearchProperties.java:5584-5601).
- v2 builds `RestHighLevelClient` over Apache HttpClient 4 (`org.apache.http`) with `opensearch-java:2.18.0` shaded to `org.conductoross.conductor.os2.shaded.opensearch.client`, while v3 builds `OpenSearchClient` via `RestClientTransport` + `JacksonJsonpMapper` over HttpClient 5 (`org.apache.hc`) with `opensearch-java:3.5.0` shaded to `...os3.shaded...` (os-persistence-v2/build.gradle:499-526, os-persistence-v3/build.gradle:5296-5324).
- Each `OpenSearchRestDAO` implements `IndexDAO` with fixed doc types `workflow`/`task`/`task_log`/`event`/`message`, GMT `yyyyMMWW`-suffixed rolling log/event/message indices, `ThreadPoolExecutor` async pools plus a 60s/30s bulk-flush scheduler, and `@PostConstruct setup()` that waits for `clusterHealthColor` then creates templates and workflow/task indices when `autoIndexManagementEnabled=true` (os-persistence-v2/.../OpenSearchRestDAO.java:1311-1347, os-persistence-v3/.../OpenSearchRestDAO.java:6020-6164).
- The search-expression parser (`Expression`/`GroupedExpression`/`NameValue` plus `internal/AbstractNode`, `BooleanOp`, `ComparisonOp`, `ConstValue`, `ListConst`, `Name`, `Range`) supports `= != < > IN BETWEEN IS STARTS_WITH` with `AND`/`OR`, mapping v2 to `QueryBuilder` via `getFilterBuilder()` and v3 to functional `Query` via `getFilter()` (os-persistence-v2/.../query/parser/NameValue.java:1819-1861, os-persistence-v3/.../query/parser/NameValue.java:6735-6842).
- `polyglot-clients` contains only a README pointing to the external `conductor-sdk` org (Clojure, C#, Go, Python, in-progress JavaScript) and no implementation code (polyglot-clients/README.md:10038-10054).
---
## os-persistence (deprecated stub)
Activates solely on the legacy value and fails fast at startup (os-persistence/src/main/java/com/netflix/conductor/os/config/OpenSearchDeprecationConfiguration.java:135-167):

```java
@Configuration
@ConditionalOnProperty(name = "conductor.indexing.type", havingValue = "opensearch")
public class OpenSearchDeprecationConfiguration {
    @PostConstruct
    public void failWithMigrationMessage() {
        String message = "\n"
            + "║  CONFIGURATION ERROR: Generic 'opensearch' indexing type is deprecated    ║\n"
            // ...
            + "║    conductor.indexing.type=opensearch2  # For OpenSearch 2.x              ║\n"
            + "║    conductor.indexing.type=opensearch3  # For OpenSearch 3.x              ║\n";
        throw new IllegalStateException(message);
    }
}
```

Migration mapping from `os-persistence/README.md:24-43`:

```properties
# FROM
conductor.indexing.type=opensearch
# TO (choose one)
conductor.indexing.type=opensearch2
conductor.indexing.type=opensearch3
# conductor.opensearch.url unchanged, e.g. http://localhost:9200
```

The module ships only `compileOnly 'org.springframework.boot:spring-boot-starter'` (os-persistence/build.gradle:72-78); the archived 1.x code lives at `github.com/conductor-oss/conductor-os-persistence-v1` and is unmaintained (os-persistence/README.md:56-60). Tests assert the message mentions `CONFIGURATION ERROR`, both `opensearch2`/`opensearch3`, issue `678`, shared-properties note, and box formatting under 30 lines (os-persistence/src/test/java/com/netflix/conductor/os/config/OpenSearchDeprecationTest.java:200-344).

## os-persistence-v2 (OpenSearch 2.x backend)
Targets clusters `2.0 through 2.18+` with `opensearch-java 2.18.0` (os-persistence-v2/README.md:358-362). Enable with (os-persistence-v2/README.md:368-377):

```properties
conductor.indexing.enabled=true
conductor.indexing.type=opensearch2
conductor.opensearch.url=http://localhost:9200
conductor.opensearch.indexPrefix=conductor
```

Full property table (os-persistence-v2/README.md:381-396; defaults in os-persistence-v2/src/main/java/org/conductoross/conductor/os2/config/OpenSearchProperties.java:786-845):

| Property | Default | Description |
|---|---|---|
| `conductor.opensearch.url` | `localhost:9201` | Comma-separated node URLs, `http(s)://` |
| `conductor.opensearch.indexPrefix` | `conductor` | Index prefix |
| `conductor.opensearch.clusterHealthColor` | `green` | Health to wait for (`green`, `yellow`) |
| `conductor.opensearch.indexBatchSize` | `1` | Docs per batch in async mode |
| `conductor.opensearch.asyncWorkerQueueSize` | `100` | Async queue size |
| `conductor.opensearch.asyncMaxPoolSize` | `12` | Async pool max threads |
| `conductor.opensearch.asyncBufferFlushTimeout` | `10s` | Async buffer hold before flush |
| `conductor.opensearch.indexShardCount` | `5` | Shards per index |
| `conductor.opensearch.indexReplicasCount` | `0` | Replicas per index |
| `conductor.opensearch.taskLogResultLimit` | `10` | Task-log entries per query |
| `conductor.opensearch.restClientConnectionRequestTimeout` | `-1` | ms, `-1` = unlimited |
| `conductor.opensearch.autoIndexManagementEnabled` | `true` | Conductor manages indices |
| `conductor.opensearch.username` / `password` | _(none)_ | Basic auth |
| `conductor.opensearch.version` | `2` | Version-specific API handling |
| `conductor.opensearch.documentTypeOverride` | `""` | Only when auto-management is off |

Single-node guidance is `clusterHealthColor=yellow` + `indexReplicasCount=0`, and external index management is `autoIndexManagementEnabled=false` (os-persistence-v2/README.md:407-423). Legacy `conductor.elasticsearch.*` still binds with a startup deprecation warning; `indexName` maps to `indexPrefix` and `version=0` (ES7 disable flag) is ignored (os-persistence-v2/src/main/java/org/conductoross/conductor/os2/config/OpenSearchProperties.java:866-994).

Wiring (`os-persistence-v2/src/main/java/org/conductoross/conductor/os2/config/OpenSearchConfiguration.java:655-711`): `RestClientBuilder` from `properties.toURLs()` → `HttpHost(host, port, protocol)`; optional `setConnectionRequestTimeout` when `> 0`; optional `BasicCredentialsProvider(AuthScope.ANY, UsernamePasswordCredentials)`; `@Primary IndexDAO osIndexDAO(...)` returns `new OpenSearchRestDAO(...)`; `osRetryTemplate()` is a `FixedBackOffPolicy` of `1000L` ms. Auto-registration via `AutoConfiguration.imports` (os-persistence-v2/src/main/resources/META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports:2631-2633).

Dependency isolation via Shadow relocate (os-persistence-v2/build.gradle:514-526):

```
relocate 'org.opensearch.client', 'org.conductoross.conductor.os2.shaded.opensearch.client'
```

DAO core (`os-persistence-v2/.../OpenSearchRestDAO.java:1302-1453`): `CORE_POOL_SIZE=6`, `KEEP_ALIVE_TIME=1L`, workflow/task versus hourly-refreshed `log/event/message` indices (`updateIndexesNames` every 1h), `executorService` (core 6) vs `logExecutorService` (1→2, 30s keep-alive) both recording `Monitors.recordDiscardedIndexingCount("indexQueue"/"logQueue")` on rejection, plus `flushBulkRequests` every 60s/30s. Thread-safe bulk wrappers synchronize `add(UpdateRequest)`/`add(IndexRequest)`/`numberOfActions()`/`execute()` (os-persistence-v2/src/main/java/org/conductoross/conductor/os2/dao/index/BulkRequestBuilderWrapper.java:1033-1063, os-persistence-v2/src/main/java/org/conductoross/conductor/os2/dao/index/BulkRequestWrapper.java:1091-1119). Base query combines structured `Expression.fromString(expression).getFilterBuilder()` with `queryStringQuery(queryString)` under `bool().must().must()` (os-persistence-v2/src/main/java/org/conductoross/conductor/os2/dao/index/OpenSearchBaseDAO.java:1199-1209); index names are `indexPrefix + "_" + documentType` (os-persistence-v2/src/main/java/org/conductoross/conductor/os2/dao/index/OpenSearchBaseDAO.java:1211-1213).

Mappings/templates shipped: `mappings_docType_task.json` (keyword/date/long/text fields incl. `taskId`, `workflowId`, `status`), `mappings_docType_workflow.json` (adds `doc_values`, `rawJSON`, `event`, `classifier`), `template_event.json` (`*event*`, priority 2), `template_message.json` (`*message*`, priority 3), `template_task_log.json` (`*task*log*`, priority 1), all `refresh_interval: 1s` (os-persistence-v2/src/main/resources/mappings_docType_task.json:2637-2704 through template_task_log.json:2876-2903). Tests run against `opensearchproject/opensearch:2.18.0` testcontainers with `conductor.indexing.type=opensearch2` (os-persistence-v2/src/test/java/org/conductoross/conductor/os2/dao/index/OpenSearchTest.java:3343-3362) and cover workflow/task CRUD, async variants, log/event/message ops, and batch `indexBatchSize=2` (os-persistence-v2/src/test/java/org/conductoross/conductor/os2/dao/index/TestOpenSearchRestDAOBatch.java:3765-3816).

## os-persistence-v3 (OpenSearch 3.x backend)
Same config surface as v2; only `conductor.indexing.type=opensearch3` differs (os-persistence-v3/README.md:5198-5199), started via `docker compose -f docker/docker-compose-redis-os3.yaml up` with OpenSearch 3.0.0 (os-persistence-v3/README.md:5520-5526). Property defaults, legacy fallback, and `SUPPORTED_VERSIONS = Set.of(1, 2)` are duplicated from v2 (os-persistence-v3/src/main/java/org/conductoross/conductor/os3/config/OpenSearchProperties.java:5592-5660).

Key implementation deltas (os-persistence-v3/README.md:5241-5251; MIGRATION_GUIDE.md:4429-4513):

| v2 | v3 |
|---|---|
| `RestHighLevelClient` | `OpenSearchClient` + `RestClientTransport(restClient, new JacksonJsonpMapper(objectMapper))` |
| `QueryBuilders.*` / `BoolQueryBuilder` | Functional `Query.of(q -> q.bool(...))` |
| `SearchHits` / `SearchHit[]` | Typed `hits().hits()` with `Hit<T>` generics |
| `source(json, XContentType.JSON)` | `.document(typedObject)` via Jackson |
| HttpClient 4 (`org.apache.http`) | HttpClient 5 (`org.apache.hc.core5`, `Timeout.ofMilliseconds`) |

Wiring (`os-persistence-v3/src/main/java/org/conductoross/conductor/os3/config/OpenSearchConfiguration.java:5456-5534`): extra `openSearchTransport(restClient, objectMapper)` and `openSearchClient(transport)` beans; `osIndexDAO(restClient, openSearchClient, retryTemplate, properties, objectMapper)`; credentials via `BasicCredentialsProvider.setCredentials(new AuthScope(null, -1), new UsernamePasswordCredentials(user, password.toCharArray()))`; host mapping `new HttpHost(protocol, host, port)`. Build pins `opensearch-java:3.5.0`, `httpclient5:5.3.1`, `rest-client:3.5.0` plus transitional `rest-high-level-client:3.5.0`, shading `org.opensearch.client → org.conductoross.conductor.os3.shaded.opensearch.client` (os-persistence-v3/build.gradle:5264-5324).

`OpenSearchBaseDAO.boolQuery(expression, queryString)` now returns v3 `Query` (match-all default, `exp.getFilter()`, optional query-string `must`) with a `boolQueryBuilder(...)` bridge for DAO compatibility (os-persistence-v3/src/main/java/org/conductoross/conductor/os3/dao/index/OpenSearchBaseDAO.java:5898-5931). New `QueryHelper` offers `matchQuery`, `termQuery`, `rangeQuery(field).gte/lte/gt/lt().build()`, `queryStringQuery`, `existsQuery`, `matchAllQuery`, and a `BoolQueryBuilder` with `must/should/filter/mustNot/minimumShouldMatch/build` (os-persistence-v3/src/main/java/org/conductoross/conductor/os3/dao/index/QueryHelper.java:6267-6421). v3 `NameValue.getFilter()` maps `=`/`!=` to query-string, `BETWEEN`/`>` to `range(...JsonData.of(...))`, `IN` to `terms(...FieldValue.of(...))`, `IS null/not null` to `mustNot(bool(must(matchAll).mustNot/must(exists))))` (os-persistence-v3/src/main/java/org/conductoross/conductor/os3/dao/query/parser/NameValue.java:6734-6842). `FilterProvider` exposes `Query getFilter()` instead of `getFilterBuilder()` (os-persistence-v3/src/main/java/org/conductoross/conductor/os3/dao/query/parser/FilterProvider.java:6571-6577). The v3 workflow mapping adds `parentWorkflowId` over v2 (os-persistence-v3/src/main/resources/mappings_docType_workflow.json:7686-7771). Tests mirror v2 against `opensearchproject/opensearch:3.0.0` (os-persistence-v3/src/test/java/org/conductoross/conductor/os3/dao/index/OpenSearchTest.java:8903-8922); `QuickV3Test` (localhost:9202) is `@Ignore`d manual-only (os-persistence-v3/src/test/java/org/conductoross/conductor/os3/dao/index/QuickV3Test.java:8993-9026).

Planning docs (not implementation): `MIGRATION_GUIDE.md` details the 2.x→3.x API rewrites with ~40h estimate (os-persistence-v3/MIGRATION_GUIDE.md:4833-4843); `MIGRATION_PLAN.md` lays out 15 commits over ~10 working days with success criteria of 0 compile errors and side-by-side v2/v3 parity (os-persistence-v3/MIGRATION_PLAN.md:4855-5136).

## polyglot-clients
No code; the single README defers to the external `conductor-sdk` org (polyglot-clients/README.md:10038-10054):

```
* Clojure, C#, Go, Python (available)
* JavaScript (in progress, PRs encouraged)
```

## Truncated sources (not guessed)
The chunk marks these files truncated, so method-level detail beyond the visible lines is omitted: v2 `OpenSearchProperties.java` remainder after `validateVersion` (chunk 1004), v2 `OpenSearchRestDAO.java` beyond `updateIndexName` setup (chunk 1508), v2 `OpenSearchPropertiesTest.java` mixed-precedence tail (chunk 3204), v2/v3 `TestOpenSearchRestDAO.java` beyond task-log async assertions (chunks 3729, 9338), v3 `OpenSearchProperties.java` remainder (chunk 5820), v3 `OpenSearchRestDAO.java` beyond workflow-index creation (chunk 6233), v3 `NameValue.java` tail of `IS NOT NULL`/prefix branches (chunk 6842), v3 `OpenSearchPropertiesTest.java` tail (chunk 8753).

**Covers:** `os-persistence/`, `os-persistence-v2/`, `os-persistence-v3/`, `polyglot-clients/`
