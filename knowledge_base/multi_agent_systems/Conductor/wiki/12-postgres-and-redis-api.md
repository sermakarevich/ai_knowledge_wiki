> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# postgres-external-storage-and-postgres-persistence-and-redis-api-and-redis-concurrency-limit
**In one sentence:** PostgreSQL-backed external payload storage plus full PostgreSQL persistence (execution/metadata/queue/index/lock/poll/file/schema/skill DAOs with Flyway migrations), a `JedisCommands` abstraction over `UnifiedJedis`, and a Redis-set-based concurrent-execution-limit DAO.
## Key points
- `postgres-external-storage` stores over-threshold workflow/task payloads in `external.external_payload` (`id TEXT`, `data bytea`) and serves them via `GET /api/external/postgres/{externalPayloadPath}` as `application/json` (postgres-external-storage/src/main/java/com/netflix/conductor/postgres/storage/PostgresPayloadStorage.java:350-517, postgres-external-storage/src/main/java/com/netflix/conductor/postgres/controller/ExternalPostgresPayloadResource.java:288-348, postgres-external-storage/src/main/resources/db/migration_external_postgres/R__initial_schema.sql:519-578).
- Payload keys are either `idGenerator.generate() + ".json"` or content-hashed `DigestUtils.sha256Hex(payloadBytes) + ".hashed.json"` under `conductorUrl + "/api/external/postgres/"`, uploads use `INSERT ... ON CONFLICT(id) DO UPDATE SET created_on=CURRENT_TIMESTAMP`, and missing keys return a default JSON error message (postgres-external-storage/src/main/java/com/netflix/conductor/postgres/storage/PostgresPayloadStorage.java:392-517).
- Retention is enforced inside the database by trigger `tr_keep_row_number_steady`/`keep_row_number_steady()`, which loops deleting the oldest `created_on` row while `count(id) > maxDataRows` or `min(created_on)` is older than `maxDataYears/maxDataMonths/maxDataDays` (postgres-external-storage/src/main/resources/db/migration_external_postgres/R__initial_schema.sql:553-578).
- `postgres-persistence` activates on `conductor.db.type=postgres`, runs Flyway from `classpath:db/migration_postgres` (+ `migration_postgres_notify` when `experimentalQueueNotify`, + `migration_postgres_data` when `applyDataMigrations`), and retries only deadlock/serialization SQL states `40P01`/`40001` with max 3 attempts (postgres-persistence/src/main/java/com/netflix/conductor/postgres/config/PostgresConfiguration.java:1076-1304).
- `PostgresExecutionDAO` implements `ExecutionDAO`, `RateLimitingDAO` (dummy `exceedsRateLimitPerFrequency` returns `false`), and `ConcurrentExecutionLimitDAO` (`exceedsLimit` compares `getInProgressTaskCount` against `TaskDef.concurrencyLimit()` and releases a postponed queue head via `queueDAO.resetOffsetTime` on terminal update), while `PostgresQueueDAO` provides long-poll `pollMessages`, `peekFirstIds`, `setUnackTimeoutIfShorter` with Redis-`ZADD LT` semantics, and optional `PostgresQueueListener` (LISTEN `conductor_queue_state`) (postgres-persistence/src/main/java/com/netflix/conductor/postgres/dao/PostgresExecutionDAO.java:1732-2058, postgres-persistence/src/main/java/com/netflix/conductor/postgres/dao/PostgresQueueDAO.java:2992-3274, postgres-persistence/src/main/java/com/netflix/conductor/postgres/util/PostgresQueueListener.java:3711-3944).
- `PostgresIndexDAO` upserts `workflow_index`/`task_index` with `ON CONFLICT ... DO UPDATE ... WHERE EXCLUDED.update_time >= ...` (plus `AND status !=` when `onlyIndexOnStatusChange`), and `PostgresIndexQueryBuilder` maps `query`/`freeText`/`sort` to `= > < IN`, `LIKE` for `*`, `= ANY(?)`, `@@ to_tsquery(?)`, `@> ?::JSONB`, and `LIMIT ? OFFSET ?` (postgres-persistence/src/main/java/com/netflix/conductor/postgres/dao/PostgresIndexDAO.java:2060-2317, postgres-persistence/src/main/java/com/netflix/conductor/postgres/util/PostgresIndexQueryBuilder.java:3387-3710).
- `redis-api` defines the `JedisCommands` interface (string/hash/set/sorted-set/list/scan/scripting) with a `UnifiedJedisCommands` delegate that explicitly does not support cluster commands and stubs `waitReplicas` to return `replicas`; `redis-concurrency-limit` tracks in-progress tasks in a Redis Set keyed `namespace:taskDefName` (`SADD`/`SREM`/`SISMEMBER`+`SCARD`, `exceedsLimit = !isMember && size >= limit`) behind `conductor.redis-concurrent-execution-limit.enabled=true` (redis-api/src/main/java/com/netflix/conductor/redis/jedis/JedisCommands.java:8635-8783, redis-api/src/main/java/com/netflix/conductor/redis/jedis/UnifiedJedisCommands.java:8785-9124, redis-concurrency-limit/src/main/java/com/netflix/conductor/redis/limit/RedisConcurrentExecutionLimitDAO.java:9156-9332).
---
## postgres-external-storage
Stores payloads that exceed `conductor.[workflow|task].[input|output].payload.threshold.kb` in PostgreSQL (postgres-external-storage/README.md:6-33).

Activation and Flyway (postgres-external-storage/src/main/java/com/netflix/conductor/postgres/config/PostgresPayloadConfiguration.java:96-147):

```java
@ConditionalOnProperty(name = "conductor.external-payload-storage.type", havingValue = "postgres")
@Import(DataSourceAutoConfiguration.class)
public class PostgresPayloadConfiguration {
    @Bean(initMethod = "migrate")
    public Flyway flywayForExternalDb() {
        return Flyway.configure()
                .locations("classpath:db/migration_external_postgres")
                .schemas("external")
                .baselineOnMigrate(true)
                .dataSource(dataSource)
                .load();
    }
    @Bean
    @DependsOn({"flywayForExternalDb"})
    public ExternalPayloadStorage postgresExternalPayloadStorage(
            PostgresPayloadProperties properties) {
        return new PostgresPayloadStorage(
                properties, dataSource, idGenerator, DEFAULT_MESSAGE_TO_USER);
    }
}
```

Default `DEFAULT_MESSAGE_TO_USER = "{\"Error\": \"Data with this ID does not exist or has been deleted from the external storage.\"}"` (postgres-external-storage/src/main/java/com/netflix/conductor/postgres/config/PostgresPayloadConfiguration.java:105-106).

Config prefix `conductor.external-payload-storage.postgres` (postgres-external-storage/src/main/java/com/netflix/conductor/postgres/config/PostgresPayloadProperties.java:149-286):

| Property | Default | Description |
|---|---|---|
| `tableName` | `external.external_payload` | Schema + table for payloads |
| `url` / `username` / `password` | _(none)_ | JDBC connection |
| `conductorUrl` | `""` | Base URL prepended to `/api/external/postgres/{key}`, e.g. `http://localhost:8080` |
| `maxDataRows` | `Long.MAX_VALUE` | Row cap; oldest rows deleted past it |
| `maxDataDays` | `0` | Age cap in days |
| `maxDataMonths` | `0` | Age cap in months |
| `maxDataYears` | `1` | Age cap in years |

Example from README (postgres-external-storage/README.md:22-32):

```properties
conductor.external-payload-storage.type=postgres
conductor.external-payload-storage.postgres.conductor-url=http://localhost:8080
conductor.external-payload-storage.postgres.url=jdbc:postgresql://postgresql:5432/conductor?charset=utf8&parseTime=true&interpolateParams=true
conductor.external-payload-storage.postgres.username=postgres
conductor.external-payload-storage.postgres.password=postgres
conductor.external-payload-storage.postgres.max-data-rows=1000000
conductor.external-payload-storage.postgres.max-data-days=0
conductor.external-payload-storage.postgres.max-data-months=0
conductor.external-payload-storage.postgres.max-data-years=1
```

Key naming and HTTP (postgres-external-storage/src/main/java/com/netflix/conductor/postgres/storage/PostgresPayloadStorage.java:394-455, postgres-external-storage/src/main/java/com/netflix/conductor/postgres/controller/ExternalPostgresPayloadResource.java:325-347):

```java
public static final String URI_SUFFIX_HASHED = ".hashed.json";
public static final String URI_SUFFIX = ".json";
public static final String URI_PREFIX_EXTERNAL = "/api/external/postgres/";
// random key:
getLocationInternal(path, () -> idGenerator.generate() + URI_SUFFIX);
// content-addressed key:
getLocationInternal(path, () -> DigestUtils.sha256Hex(payloadBytes) + URI_SUFFIX_HASHED);
```

```java
@RestController
@RequestMapping(value = "/api/external/postgres")
public class ExternalPostgresPayloadResource {
    @GetMapping("/{externalPayloadPath}")
    public ResponseEntity<InputStreamResource> getExternalStorageData(
            @PathVariable("externalPayloadPath") String externalPayloadPath) {
        InputStream inputStream = postgresService.download(externalPayloadPath);
        return ResponseEntity.ok().contentType(MediaType.APPLICATION_JSON).body(new InputStreamResource(inputStream));
    }
}
```

SQL (postgres-external-storage/src/main/java/com/netflix/conductor/postgres/storage/PostgresPayloadStorage.java:467-515):

```sql
INSERT INTO <tableName> (id, data) VALUES (?, ?) ON CONFLICT(id) DO UPDATE SET created_on=CURRENT_TIMESTAMP
SELECT data FROM <tableName> WHERE id = ?
```

Schema + retention trigger (postgres-external-storage/src/main/resources/db/migration_external_postgres/R__initial_schema.sql:543-578):

```sql
CREATE TABLE IF NOT EXISTS ${tableName} (id TEXT, data bytea NOT NULL, created_on TIMESTAMP DEFAULT CURRENT_TIMESTAMP, PRIMARY KEY (id));
ALTER TABLE ${tableName} ALTER COLUMN data SET STORAGE EXTERNAL;
CREATE TRIGGER tr_keep_row_number_steady AFTER INSERT ON ${tableName} FOR EACH ROW EXECUTE PROCEDURE keep_row_number_steady();
```

## postgres-persistence
Wiring (postgres-persistence/src/main/java/com/netflix/conductor/postgres/config/PostgresConfiguration.java:1123-1270): `@ConditionalOnProperty(name = "conductor.db.type", havingValue = "postgres")`, `@Import(DataSourceAutoConfiguration.class)`; beans `postgresMetadataDAO`, `postgresExecutionDAO`, `postgresPollDataDAO`, `postgresQueueDAO`, conditional `postgresIndexDAO` (`conductor.indexing.type=postgres`), `postgresLockDAO` (`conductor.workflow-execution-lock.type=postgres`), `postgresFileMetadataDAO` (`conductor.file-storage.enabled=true`), `postgresSkillMetadataDAO`/`postgresSkillPackageDAO` (`conductor.integrations.ai.enabled=true`), always-on `postgresSchemaDAO`; `postgresRetryTemplate` with `CustomRetryPolicy` max 3 attempts retrying only `40P01` (deadlock) and `40001` (serialization failure):

```java
private static final String ER_LOCK_DEADLOCK = "40P01";
private static final String ER_SERIALIZATION_FAILURE = "40001";
```

Config prefix `conductor.postgres` (postgres-persistence/src/main/java/com/netflix/conductor/postgres/config/PostgresProperties.java:1306-1468):

| Property | Default | Description |
|---|---|---|
| `taskDefCacheRefreshInterval` | `60s` (`@DurationUnit(SECONDS)`) | In-memory task-def cache refresh |
| `deadlockRetryMax` | `3` | Deadlock retry ceiling |
| `pollDataFlushInterval` | `0ms` | `>0` enables write-behind cache + `flushExecutor.scheduleWithFixedDelay` |
| `pollDataCacheValidityPeriod` | `0ms` | `>0` enables read cache (`useReadCache`) |
| `experimentalQueueNotify` | `false` | Adds `classpath:db/migration_postgres_notify` + `PostgresQueueListener` |
| `experimentalQueueNotifyStalePeriod` | `5000` | Staleness threshold (ms) for LISTEN/NOTIFY stats |
| `onlyIndexOnStatusChange` | `false` | Appends `AND status != EXCLUDED.status` to index upserts |
| `applyDataMigrations` | `true` | Adds `classpath:db/migration_postgres_data` |
| `schema` | `public` | Flyway schema |
| `allowFullTextQueries` | `true` | `freeText` → `jsonb_to_tsvector @@ to_tsquery` |
| `allowJsonQueries` | `true` | `{...}` freeText → `json_data @> ?::JSONB` |
| `asyncMaxPoolSize` | `12` | Index async pool max |
| `asyncWorkerQueueSize` | `100` | Index async queue size |

Base DAO (postgres-persistence/src/main/java/com/netflix/conductor/postgres/dao/PostgresBaseDAO.java:1471-1730): `PostgresBaseDAO(RetryTemplate, ObjectMapper, DataSource)` with `toJson`/`readValue`, `getWithTransaction` (commit/rollback, restore `autoCommit`, trace timing), `getWithRetriedTransactions` (`retryTemplate.execute`), `withTransaction`, `queryWithTransaction`, `query`, `execute`, `executeWithTransaction`, and `getWithTransactionWithOutErrorPropagation` (rollback + `return null`).

Execution DAO (postgres-persistence/src/main/java/com/netflix/conductor/postgres/dao/PostgresExecutionDAO.java:1732-2058): `PostgresExecutionDAO extends PostgresBaseDAO implements ExecutionDAO, RateLimitingDAO, ConcurrentExecutionLimitDAO`; task key is `referenceTaskName + "_" + retryCount`; `createTasks` does `addScheduledTask` → `insertOrUpdateTaskData` → `addWorkflowToTaskMapping` → `addTaskInProgress` → `updateTask`; `updateTask` frees a concurrency slot via `queueDAO.peekFirstIds` + `resetOffsetTime` when a `concurrencyLimit > 0` task reaches terminal state; `exceedsRateLimitPerFrequency` is a documented dummy returning `false` ("not for Postgres backed Conductor"); `exceedsLimit` returns true when `getInProgressTaskCount(taskDefName) >= limit` and the task is not among the first-`limit` arrivals.

Index DAO (postgres-persistence/src/main/java/com/netflix/conductor/postgres/dao/PostgresIndexDAO.java:2060-2317): async `ThreadPoolExecutor(CORE_POOL_SIZE=6, maximumPoolSize=asyncMaxPoolSize, KEEP_ALIVE_TIME=1 MINUTES, LinkedBlockingQueue(workerQueueSize))` discarding with `Monitors.recordDiscardedIndexingCount("indexQueue")`; `toTimestampOrEpoch` stores unfinished `end_time` as epoch; upserts:

```sql
INSERT INTO workflow_index (workflow_id, correlation_id, workflow_type, start_time, end_time, update_time, status, parent_workflow_id, classifier, json_data)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?::JSONB) ON CONFLICT (workflow_id) DO UPDATE SET ... WHERE EXCLUDED.update_time >= workflow_index.update_time;
INSERT INTO task_index (task_id, task_type, task_def_name, status, start_time, end_time, update_time, workflow_type, json_data)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?::JSONB) ON CONFLICT (task_id) DO UPDATE SET ... WHERE EXCLUDED.update_time >= task_index.update_time;
```

Search delegates to `PostgresIndexQueryBuilder(table, query, freeText, start, count, sort, properties)` with separate count query (`SELECT COUNT(json_data)`).

Query builder (postgres-persistence/src/main/java/com/netflix/conductor/postgres/util/PostgresIndexQueryBuilder.java:3387-3710): `VALID_FIELDS = {workflow_id, correlation_id, workflow_type, start_time, end_time, status, task_id, task_type, task_def_name, update_time, json_data, parent_workflow_id, classifier, jsonb_to_tsvector('english', json_data, '["all"]')}`, `VALID_SORT_ORDER = {ASC, DESC}`; `Condition` regex `^([a-zA-Z]++)\s*(=|>|<|IN)\s*(.*)$`; fragments `= ANY(?)`, `@@ to_tsquery(?)`, `@> ?::JSONB`, `?::TIMESTAMPTZ` for `*_time`, `LIKE ?` for `*` wildcards (converted to `%`); `getQuery()` is `SELECT json_data::TEXT FROM <table> ... LIMIT ? OFFSET ?`; `agent_hierarchy` sort expands to a recursive-CTE depth-first ordering.

Queue DAO (postgres-persistence/src/main/java/com/netflix/conductor/postgres/dao/PostgresQueueDAO.java:2992-3274): `UNACK_SCHEDULE_MS = 60_000L` with `scheduleAtFixedRate(this::processAllUnacks, ...)`; `queueListener` only when `experimentalQueueNotify`; `push(queueName, messageId, priority, offsetTimeInSecond)`, `pushIfNotExists`, `pop`/`pollMessages` (long-poll loop with 100ms sleep, immediate empty return when `count <= 0`), `peekFirstIds` (`SELECT message_id ... WHERE popped=false ORDER BY deliver_on, priority DESC, created_on LIMIT ?`), `setUnackTimeout` vs `setUnackTimeoutIfShorter` (`... AND deliver_on > (current_timestamp + (?||' seconds')::interval)`), `getSize` prefers listener stats, `queuesDetail` uses `FOR SHARE SKIP LOCKED`.

Poll-data DAO (postgres-persistence/src/main/java/com/netflix/conductor/postgres/dao/PostgresPollDataDAO.java:2758-2990): `updateLastPollData` defaults null domain to `"DEFAULT"` and either buffers in `pollDataCache` (flushed by `flushData()` over all queues/domains) or writes through via `insertOrUpdatePollData` (tries `UPDATE` first to avoid sequence burn, falls back to `INSERT ... ON CONFLICT (queue_name,domain) DO UPDATE`, swallowing `lastPollTime cannot be set to a lower value` from trigger `V10__poll_data_check`).

Lock DAO (postgres-persistence/src/main/java/com/netflix/conductor/postgres/dao/PostgresLockDAO.java:2319-2459): `implements Lock` with reentrant `ThreadLocal<Map<String,Hold>>` (`Hold{count, leaseExpiresAtMillis}`); `acquireLock(lockId)` defaults both `timeToTry` and `leaseTime` to `DAY_MS`; DB attempt loops until deadline with 100ms sleep:

```sql
INSERT INTO locks(lock_id, lease_expiration) VALUES (?, now() + (?::text || ' milliseconds')::interval)
ON CONFLICT (lock_id) DO UPDATE SET lease_expiration = EXCLUDED.lease_expiration WHERE locks.lease_expiration <= now()
```

Metadata DAO (postgres-persistence/src/main/java/com/netflix/conductor/postgres/dao/PostgresMetadataDAO.java:2461-2756): `ConcurrentHashMap<String,TaskDef> taskDefCache` refreshed by `scheduleWithFixedDelay(this::refreshTaskDefs, cacheRefreshTime, ...)`; `getTaskDef` serves cache with DB fallback; workflow defs keyed `(name, version)` with `latest_version` column; tables `meta_task_def`, `meta_workflow_def`, `meta_event_handler`.

Auxiliary DAOs: `PostgresFileMetadataDAO` on `file_metadata` (`INSERT_FILE`, `SELECT_BY_ID/WORKFLOW/TASK`, `UPDATE_STATUS`, `UPDATE_UPLOAD_COMPLETE`) (postgres-persistence/src/main/java/org/conductoross/conductor/postgres/dao/PostgresFileMetadataDAO.java:4440-4596); `PostgresSchemaDAO` on `meta_schema_def` (`UPSERT ... ON CONFLICT (name, version)`, `SELECT_LATEST_BY_NAME ORDER BY version DESC LIMIT 1`, batched `DELETE ... WHERE name IN (<bindings>)` via `Query.generateInBindings`) (postgres-persistence/src/main/java/org/conductoross/conductor/postgres/dao/PostgresSchemaDAO.java:4598-4767); `PostgresSkillMetadataDAO` on `skill_metadata` (`CLEAR_LATEST` + `UPSERT_LATEST` when `makeLatest`, else `UPSERT_NO_LATEST`; `SELECT_DETAIL/LATEST_VERSION/VERSIONS/ALL`, delete-then-promote-newest via `SELECT_NEWEST_REMAINING ... ORDER BY updated_at DESC NULLS LAST LIMIT 1`) (postgres-persistence/src/main/java/org/conductoross/conductor/postgres/dao/PostgresSkillMetadataDAO.java:4769-4958); `PostgresSkillPackageDAO` on `skill_package` storing Base64 `data` with `UPSERT/SELECT/EXISTS/DELETE` by `handle` (postgres-persistence/src/main/java/org/conductoross/conductor/postgres/dao/PostgresSkillPackageDAO.java:4958-5044).

Migrations: `V1__initial_schema` creates `meta_event_handler`, `meta_task_def`, `meta_workflow_def`, `event_execution`, `poll_data`, `task_scheduled`, `task_in_progress`, `task`, `workflow`, `workflow_def_to_workflow`, `workflow_pending`, `workflow_to_task`, `queue`, `queue_message` (postgres-persistence/src/main/resources/db/migration_postgres/V1__initial_schema.sql:5204-5380); `V5/V6` replace surrogate `id` keys with natural primary keys (e.g. `queue_message(queue_name,message_id)`, `task(task_id)`, `poll_data(queue_name,domain)`) (postgres-persistence/src/main/resources/db/migration_postgres/V5__new_queue_message_pk.sql:5405-5419, postgres-persistence/src/main/resources/db/migration_postgres/V6__update_pk.sql:5421-5501); `V8` adds `workflow_index`, `task_index` (JSONB + GIN full-text), `task_execution_logs`, fixed by `V9` (postgres-persistence/src/main/resources/db/migration_postgres/V8__indexing.sql:5511-5562, postgres-persistence/src/main/resources/db/migration_postgres/V9__indexing_index_fix.sql:5563-5578); later deltas add `locks` (`V11`), widen task-index text columns (`V12`), `update_time` (`V13.1`), `parent_workflow_id` (`V14`), `file_metadata` (`V15`), agent skills (`V16`), `classifier` (`V17`), `end_time` (`V18`), schema registry (`V19`), notify function `queue_notify()` + `LISTEN conductor_queue_state` (`migration_postgres_notify/V10.1__notify`), and optional data backfills (`migration_postgres_data/V13.2`, `V18.1`) (postgres-persistence/src/main/resources/db/migration_postgres/V11__locking.sql:5062-5071 through postgres-persistence/src/main/resources/db/migration_postgres_notify/V10.1__notify.sql:5620-5684).

## redis-api
Thin `api "redis.clients:jedis:${revJedis}"` module (redis-api/build.gradle:8627-8633). `JedisCommands` is the common string/hash/set/zset/list/scan/scripting surface (`set/get/exists/persist/expire/ttl/setnx/incrBy`, `hset/hget/hsetnx/hincrBy/hexists/hdel/hlen/hvals`, `sadd/smembers/srem/scard/sismember`, `zadd/zrange/zrem/zrangeWithScores/zcard/zcount/zscore/zrangeByScore/zremrangeByScore`, `del/llen/rpush/lrange/ltrim`, `hscan/sscan/scan/zscan`, `mset/mget/getBytes/evalsha/scriptLoad/info/waitReplicas/ping`) (redis-api/src/main/java/com/netflix/conductor/redis/jedis/JedisCommands.java:8635-8783). `UnifiedJedisCommands(UnifiedJedis)` delegates every method through `executeInJedis(jedis -> ...)` and documents `Do NOT use it for the cluster commands`; `scan(keyPrefix, cursor, count)` builds `new ScanParams().count(count).match(keyPrefix)`, and `waitReplicas` is a no-op returning `replicas` ("Nothing to replicate") (redis-api/src/main/java/com/netflix/conductor/redis/jedis/UnifiedJedisCommands.java:8785-9124).

## redis-concurrency-limit
Pinned to `redis.clients:jedis:3.6.0` because `revJedis (6.0.0)` does not work with Spring Data Redis in this module (redis-concurrency-limit/build.gradle:9129-9154). Active only on `conductor.redis-concurrent-execution-limit.enabled=true` (redis-concurrency-limit/src/main/java/com/netflix/conductor/redis/limit/RedisConcurrentExecutionLimitDAO.java:9191-9196):

```java
@Trace
@Component
@ConditionalOnProperty(value = "conductor.redis-concurrent-execution-limit.enabled", havingValue = "true")
public class RedisConcurrentExecutionLimitDAO implements ConcurrentExecutionLimitDAO {
    public void addTaskToLimit(TaskModel task) {
        stringRedisTemplate.opsForSet().add(keyName, taskId);   // keyName = [namespace:]taskDefName
    }
    public boolean exceedsLimit(TaskModel task) {
        boolean isMember = ...opsForSet().isMember(keyName, taskId)...;
        long size = ...opsForSet().size(keyName)...;
        return !isMember && size >= limit;
    }
}
```

`createKeyName` prepends `namespace + ':'` only when `StringUtils.isNotBlank(namespace)` (redis-concurrency-limit/src/main/java/com/netflix/conductor/redis/limit/RedisConcurrentExecutionLimitDAO.java:9321-9330); all failures throw `TransientException` with `Monitors.error` (redis-concurrency-limit/src/main/java/com/netflix/conductor/redis/limit/RedisConcurrentExecutionLimitDAO.java:9217-9319).

Config prefix `conductor.redis-concurrent-execution-limit` (redis-concurrency-limit/src/main/java/com/netflix/conductor/redis/limit/config/RedisConcurrentExecutionLimitProperties.java:9409-9506):

| Property | Default | Description |
|---|---|---|
| `type` (`STANDALONE`/`CLUSTER`) | _(none)_ | Selects connection-factory bean |
| `host` / `port` / `password` | _(none)_ | Redis endpoint |
| `maxConnectionsPerHost` | _(none)_ | `GenericObjectPoolConfig.setMaxTotal` (cluster only) |
| `clientName` | _(none)_ | Jedis client name (cluster only) |
| `namespace` | `conductor` | Key prefix; blank/null means bare `taskDefName` |

Connection beans (redis-concurrency-limit/src/main/java/com/netflix/conductor/redis/limit/config/RedisConcurrentExecutionLimitConfiguration.java:9334-9407): `redisClusterConnectionFactory` on `conductor.redis-concurrent-execution-limit.type=cluster` (pooled `JedisClientConfiguration` + `RedisClusterConfiguration(host:port)`); `redisStandaloneConnectionFactory` on `type=standalone` with `matchIfMissing = true`.

## Truncated sources (not guessed)
The chunk truncates these files, so detail beyond the visible lines is omitted: `PostgresPayloadStorageTest.java` after `teardown` line (chunk 945); `PostgresExecutionDAO.java` beyond `getTasksForWorkflow` (chunk 2057); `PostgresIndexDAO.java` beyond task-log fetch (chunk 2316); `PostgresMetadataDAO.java` beyond `removeWorkflowDef` (chunk 2755); `PostgresQueueDAO.java` beyond `queuesDetail` mapper (chunk 3273); `PostgresIndexQueryBuilder.java` hierarchy-CTE tail (chunk 3708); `Query.java` beyond imports/header (chunk 4298); `PostgresExecutionDAOTest`, `PostgresPollDataDAOCacheTest`, `PostgresQueueDAOTest`, `PerformanceTest`, `PostgresIndexQueryBuilderTest` tails (chunks 6392, 6991, 7692, 7976, 8248).

**Covers:** `postgres-external-storage/`, `postgres-persistence/`, `redis-api/`, `redis-concurrency-limit/`
