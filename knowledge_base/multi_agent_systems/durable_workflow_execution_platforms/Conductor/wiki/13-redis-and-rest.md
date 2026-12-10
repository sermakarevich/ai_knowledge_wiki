> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Redis Configuration + Redis Lock + Redis Persistence + REST
**In one sentence:** This macro-component provides the Redis connection layer (standalone/cluster/sentinel topologies with pooled `JedisCommands` and monitoring), the Redisson-based workflow-execution distributed lock, the Redis DAO implementations for execution/metadata/queues/rate-limits/schemas/skills/files, and the Spring MVC REST API (`/api/*`) that exposes all of Conductor's workflow, task, metadata, event, queue, schema, file, and admin operations.
## Key points
- `redis-configuration` supports three topologies selected by `conductor.db.type` (`redis_standalone` → `JedisPooled` via `RedisStandaloneConfiguration`, `redis_cluster` → `JedisCluster` via `RedisClusterConfiguration`, `redis_sentinel` → `JedisSentineled` via `RedisSentinelConfiguration`), and `AnyRedisConnectionCondition` additionally matches `conductor.queue.type` so connection beans load when Redis serves only as queue backend (13-redis-configuration-and-redis-lock-and-redis-per.md:19-23, 13-redis-configuration-and-redis-lock-and-redis-per.md:240-269).
- Hosts are parsed from `conductor.redis.hosts` in `host:port:rack[:password]` form (`;`-separated) by `ConfigurationHostSupplier`, which splits on `;` then `:` and builds `Host` objects with `Host.Status.Up`, carrying an optional 4th-segment AUTH password (13-redis-configuration-and-redis-lock-and-redis-per.md:55-63, 13-redis-configuration-and-redis-lock-and-redis-per.md:328-357).
- The abstract `RedisConfiguration` runs a daemon `redis-pool-monitor` thread publishing `conductor_redis_connection_active/_waiting/_mean_borrow_wait_time/_max_borrow_wait_time` every 10s, shut down via `@PreDestroy shutdownMonitor()`; sentinel and standalone beans wrap `UnifiedJedisCommands` in `RetryingJedisCommands` when `maxRetryAttempts > 0` (13-redis-configuration-and-redis-lock-and-redis-per.md:607-651, 13-redis-configuration-and-redis-lock-and-redis-per.md:1142-1146, 13-redis-configuration-and-redis-lock-and-redis-per.md:1340-1344).
- `RetryingJedisCommands` is a JDK proxy retrying `JedisConnectionException` and `JedisDataException` messages containing `READONLY/MASTERDOWN/TRYAGAIN/LOADING` with a fixed `RETRY_DELAY_MILLIS = 100L` sleep, bounded by `maxRetryAttempts`; `JedisClusterCommands` implements cross-shard `mget/mgetBytes/mset` via `ClusterPipeline` (13-redis-configuration-and-redis-lock-and-redis-per.md:2929-2932, 13-redis-configuration-and-redis-lock-and-redis-per.md:2955-2996, 13-redis-configuration-and-redis-lock-and-redis-per.md:2078-2128).
- `redis-lock` (Redisson) activates on `conductor.workflow-execution-lock.type=redis`; `RedisLock` namespaces every id as `LOCK_NAMESPACE + "." + lockId`, implements `Lock` (`lock()` / `tryLock(timeToTry[, leaseTime], unit)` / `unlock()` with double-release tolerated, `deleteLock()` noop), and on acquire failure records `Monitors.recordAcquireLockFailure` and returns `properties.isIgnoreLockingExceptions()`; `RedisHealthIndicator` (gated on `management.health.redis.enabled=true`) pings via `SINGLE`/`CLUSTER`/`SENTINEL_MASTER_SLAVE` nodes (13-redis-configuration-and-redis-lock-and-redis-per.md:5693-5696, 13-redis-configuration-and-redis-lock-and-redis-per.md:6001-6066, 13-redis-configuration-and-redis-lock-and-redis-per.md:5623-5657).
- `redis-persistence` DAOs all extend `BaseDynoDAO`, whose `nsKey(...)` builds keys as `[workflowNamespacePrefix.]stack[.domain.]nsValues...` joined with `.`; `RedisExecutionDAO` stores tasks as JSON under `TASK:<taskId>` plus index families (`TASK_LIMIT_BUCKET`, `IN_PROGRESS_TASKS`, `TASKS_IN_PROGRESS_STATUS`, `WORKFLOW_TO_TASKS`, `SCHEDULED_TASKS`, `WORKFLOW`, `PENDING_WORKFLOWS`, `WORKFLOW_DEF_TO_WORKFLOWS`, `CORR_ID_TO_WORKFLOWS`, `EVENT_EXECUTION` with TTL from `eventExecutionPersistenceTTL`) and enforces `concurrencyLimit` via the `TASKS_IN_PROGRESS_STATUS` set / `TASK_LIMIT_BUCKET` zset, releasing a postponed queue task via `queueDAO.peekFirstIds` + `resetOffsetTime` when a slot frees (13-redis-configuration-and-redis-lock-and-redis-per.md:6607-6625, 13-redis-configuration-and-redis-lock-and-redis-per.md:6880-6904, 13-redis-configuration-and-redis-lock-and-redis-per.md:6972-7025, 13-redis-configuration-and-redis-lock-and-redis-per.md:7028-7074).
- Rate limiting uses a Redis sorted set per task-def (`TASK_RATE_LIMIT_BUCKET:<taskDef>`): `zremrangeByScore(key, "-inf", now-frequency)`, `zcount` in-window, then `zadd(now, now:UUID)` + `expire(key, frequencySeconds)` when under `rateLimitPerFrequency`; queues (`BaseRedisQueueDAO`) shard by last char of AZ with keys `<queueNamespace>.QUEUE.<name>.<shard>` (+ `.PAYLOAD` hash), a Caffeine `ConductorQueue` cache, and `setUnackTimeoutIfShorter` via atomic `ZADD XX LT CH` (13-redis-configuration-and-redis-lock-and-redis-per.md:7756-7790, 13-redis-configuration-and-redis-lock-and-redis-per.md:8204-8227, 13-redis-configuration-and-redis-lock-and-redis-per.md:8364-8374).
- The `rest` module maps `RequestMappingConstants` (`/api/admin|event|metadata|queue|tasks|workflow|workflow/bulk|version|files|environment|secrets|schema`, `/health`+`/api/health`) to `*Resource` controllers delegating to `*Service`, with `ApplicationExceptionMapper`/`ValidationExceptionMapper`, `RestConfiguration` (content negotiation, `SpaInterceptor`, `ConductorFileSignatureFilter`), `KitchenSinkInitializer` seed data, and `kitchensink/*.json` workflow fixtures (13-redis-configuration-and-redis-lock-and-redis-per.md:10366-10401, 13-redis-configuration-and-redis-lock-and-redis-per.md:10402-10485, 13-redis-configuration-and-redis-lock-and-redis-per.md:12453-12558, 13-redis-configuration-and-redis-lock-and-redis-per.md:12309-12452).
- Truncated in chunk (contents not fully visible, not guessed): `RedisProperties.java` tail cut at chunk line 1048 (`...1490 more characters`), `InMemoryJedisCommands.java` cut at chunk line 1764 (`...8237 more characters`), `JedisProxy.java` cut at chunk line 2537 (`...1416 more characters`), `RedisExecutionDAO.java` cut at chunk line 7099 (`...21954 more characters`), `RedisMetadataDAO.java` cut at chunk line 7534 (`...2784 more characters`), `JedisCommandsIntegrationTest.java` cut at chunk line 4496 (13-redis-configuration-and-redis-lock-and-redis-per.md:1048-1050, 13-redis-configuration-and-redis-lock-and-redis-per.md:1763-1765, 13-redis-configuration-and-redis-lock-and-redis-per.md:2537-2539, 13-redis-configuration-and-redis-lock-and-redis-per.md:7097-7100, 13-redis-configuration-and-redis-lock-and-redis-per.md:7532-7535).
---
## redis-configuration
Connection and pooling layer; dependency of `redis-persistence` and queues (13-redis-configuration-and-redis-lock-and-redis-per.md:9-13).

### Deployment modes (`redis-configuration/README.md`) (13-redis-configuration-and-redis-lock-and-redis-per.md:19-23)
```
| Value             | Mode                | Configuration Class          | Jedis Client     |
| redis_standalone  | Single node         | RedisStandaloneConfiguration | JedisPooled      |
| redis_cluster     | Cluster (sharded)   | RedisClusterConfiguration    | JedisCluster     |
| redis_sentinel    | Sentinel (HA)       | RedisSentinelConfiguration   | JedisSentineled  |
```
Quick start (13-redis-configuration-and-redis-lock-and-redis-per.md:29-49):
```properties
conductor.db.type=redis_standalone
conductor.redis.hosts=localhost:6379:us-east-1c
conductor.db.type=redis_cluster
conductor.redis.hosts=node1:6379:us-east-1a;node2:6379:us-east-1b;node3:6379:us-east-1c
conductor.db.type=redis_sentinel
conductor.redis.hosts=sentinel1:26379:us-east-1a;sentinel2:26379:us-east-1b;sentinel3:26379:us-east-1c
conductor.redis.sentinel-master-name=mymaster
```

### Configuration properties (`conductor.redis.*`) (13-redis-configuration-and-redis-lock-and-redis-per.md:76-104)
| Property | Description | Default |
|---|---|---|
| `hosts` | `host:port:rack[:password]`, `;`-separated | *required* (`null`) |
| `user` | Redis ACL username | none |
| `ssl` / `ignore-ssl` | TLS / trust-all certs (cluster+sentinel, dev/test) | `false` / `false` |
| `database` | DB number 0–15 (standalone/sentinel) | `0` |
| `sentinel-master-name` | Sentinel master name | `mymaster` |
| `sentinel-password` | AUTH for sentinel nodes only; data-node password stays in `hosts` | none |
| `max-connections-per-host` / `max-idle-connections` / `min-idle-connections` | Pool sizing | `10` / `8` / `5` |
| `min-evictable-idle-time-millis` / `time-between-eviction-runs-millis` | Eviction | `180000` / `60000` |
| `test-while-idle` / `fairness` / `max-timeout-when-exhausted` | Validation/ordering/borrow wait | `true` / `true` / `800ms` |
| `max-total-retries-duration` | Cluster op retry budget | `10000ms` |

Further `RedisProperties` fields visible in chunk (13-redis-configuration-and-redis-lock-and-redis-per.md:695-814): `dataCenterRegion="us-east-1"`, `availabilityZone="us-east-1c"`, `clusterName=""`, `maxTotalRetriesDuration=5*2000ms`, `eventExecutionPersistenceTTL=60s`, `workflowNamespacePrefix/queueNamespacePrefix/keyspaceDomain=null`, `maxTimeoutWhenExhausted=800ms`, `maxRetryAttempts=0`, `queuesNonQuorumPort=22122`, `taskDefCacheRefreshInterval/metadataCacheRefreshInterval=60s`, `workflowDefCacheEnabled=false`, `numTestsPerEvictionRun=3`, `replicasToSync=1`, `replicaSyncWaitTime=5000`, `queueCacheExpireAfterAccessSeconds=3600`, `queueCacheMaxSize=4000`, plus `executionProperties` (`workflowDefCacheMaxSize=10000`, `taskCacheMaxSize=1000`, `taskCacheExpireAfterWriteSeconds=10`) (13-redis-configuration-and-redis-lock-and-redis-per.md:3755-3776). `getQueuePrefix()` returns `queueNamespacePrefix.stack[.domain]` (13-redis-configuration-and-redis-lock-and-redis-per.md:992-998).

### Spring conditions (13-redis-configuration-and-redis-lock-and-redis-per.md:190-208, 13-redis-configuration-and-redis-lock-and-redis-per.md:240-270)
- `AnyRedisCondition`: matches `conductor.db.type` ∈ {`memory`, `redis_cluster`, `redis_sentinel`, `redis_standalone`} — persistence beans.
- `AnyRedisConnectionCondition`: additionally matches `conductor.queue.type` ∈ {`redis_cluster`, `redis_sentinel`, `redis_standalone`} — connection/pool/proxy beans.
- Per-topology `RedisClusterCondition` / `RedisSentinelCondition` / `RedisStandaloneCondition` each OR `db.type` with `queue.type` (13-redis-configuration-and-redis-lock-and-redis-per.md:427-432, 13-redis-configuration-and-redis-lock-and-redis-per.md:1083-1087, 13-redis-configuration-and-redis-lock-and-redis-per.md:1282-1286).

### `RedisConfiguration` pool monitor (13-redis-configuration-and-redis-lock-and-redis-per.md:605-651)
```
private final ScheduledExecutorService monitorExecutor = Executors.newSingleThreadScheduledExecutor(
    r -> { Thread t = new Thread(r, "redis-pool-monitor"); t.setDaemon(true); return t; });
protected void monitorJedisPool(Pool<Connection> pool) {
    monitoredPools.add(pool);
    if (monitoredPools.size() == 1) {
        monitorExecutor.scheduleAtFixedRate(this::recordPoolMetrics, 10, 10, TimeUnit.SECONDS);
    }
}
// recordPoolMetrics: Monitors.recordGauge("conductor_redis_connection_active"|"_waiting"),
//   Monitors.getTimer("conductor_redis_connection_mean_borrow_wait_time"|"_max_borrow_wait_time")
@PreDestroy void shutdownMonitor() { monitorExecutor.shutdownNow(); }
```

### Topology clients
- Cluster `createUnifiedJedis`: `GenericObjectPoolConfig` from properties, `HostAndPort` set from `ConfigurationHostSupplier`, password = first host's, `DEFAULT_MAX_ATTEMPTS = 5`, `JedisCluster(hosts, config, 5, maxTotalRetriesDuration, poolConfig)`; monitors each node pool; optional naive trust-all SSL when `ssl && ignoreSsl` (13-redis-configuration-and-redis-lock-and-redis-per.md:484-561).
- Sentinel `createUnifiedJedis`: separate master vs sentinel client configs (both 30s timeouts + SSL); master gets `database()` + `user/password` from `hosts`; sentinel gets AUTH only when `sentinel-password` is non-blank (`createSentinelClientConfig_doesNotSendAuthByDefault`); `new JedisSentineled(masterName, masterConfig, poolConfig, sentinels, sentinelConfig)` (13-redis-configuration-and-redis-lock-and-redis-per.md:1148-1205, 13-redis-configuration-and-redis-lock-and-redis-per.md:3828-3860).
- Standalone `createUnifiedJedis`: first host only, 30s timeouts, `database()`, ACL `user` + host password, `new JedisPooled(poolConfig, hp, clientConfig)` + `monitorJedisPool(pooled.getPool())` (13-redis-configuration-and-redis-lock-and-redis-per.md:1346-1397).
- `InMemoryRedisConfiguration` (`conductor.db.type=memory`) exposes `new InMemoryJedisCommands()` as `JedisCommands` (13-redis-configuration-and-redis-lock-and-redis-per.md:385-393). `Host` equality/hash use hostname+rack only; `toString` masks password; `HostBuilder` defaults `port/securePort=8102`, `datastorePort=22122`, `status=Down` (13-redis-configuration-and-redis-lock-and-redis-per.md:3178-3212, 13-redis-configuration-and-redis-lock-and-redis-per.md:3273-3283).

### `jedis` package (13-redis-configuration-and-redis-lock-and-redis-per.md:118-124)
- `JedisCommands` interface; `UnifiedJedisCommands` (standalone/sentinel); `JedisClusterCommands` (batch `mget/mgetBytes/mset` via `ClusterPipeline`); `JedisStandalone` legacy `JedisPool` wrapper (`executeInJedis`, `waitReplicas` returns `replicas`); `OrkesJedisProxy`/`JedisProxy` (`@Conditional(AnyRedisConnectionCondition)`) adds `hgetAll/hkeys/hscan` loops, `setWithExpiry/setWithExpiryInMilliIfNotExists/zaddnx/optionalHget`, scan-based `smembers`, metered `smembers2/set/mset/getBytes`, `evalsha/scriptLoad` (13-redis-configuration-and-redis-lock-and-redis-per.md:2210-2222, 13-redis-configuration-and-redis-lock-and-redis-per.md:2316-2334, 13-redis-configuration-and-redis-lock-and-redis-per.md:2494-2536, 13-redis-configuration-and-redis-lock-and-redis-per.md:2879-2883).
- `InMemoryJedisCommands`: `ConcurrentHashMap` strings/bytes/hashes + `ConcurrentHashMap.newKeySet` sets + `ConcurrentSkipListSet<ScoredMember>` zsets + `AtomicLong` counters + `LinkedList` lists; simplified NX handling; no TTL tracking (`ttl` → `-1L`); scans return all entries with cursor `"0"` (13-redis-configuration-and-redis-lock-and-redis-per.md:1435-1464, 13-redis-configuration-and-redis-lock-and-redis-per.md:1550-1559, 13-redis-configuration-and-redis-lock-and-redis-per.md:1670-1679).

## redis-lock
Redisson-based `Lock` provider; `implementation "org.redisson:redisson:${revRedisson}"` (13-redis-configuration-and-redis-lock-and-redis-per.md:5585-5594).

### `RedisLockProperties` (`conductor.redis-lock`) (13-redis-configuration-and-redis-lock-and-redis-per.md:5798-5953)
| Property | Default |
|---|---|
| `server-type` (`SINGLE`/`CLUSTER`/`SENTINEL`) | `SINGLE` |
| `server-address` | `redis://127.0.0.1:6379` |
| `server-username` / `server-password` | `null` / `null` |
| `server-master-name` | `master` |
| `namespace` | `""` |
| `num-netty-threads` | unset (`Integer`) |
| `cluster-replica-connection-min-idle-size` / `-pool-size` | `24` / `64` |
| `cluster-primary-connection-min-idle-size` / `-pool-size` | `24` / `64` |
| `ignore-locking-exceptions` | `false` |
| `dns-monitoring-interval` | `5000L` |

### `RedisLockConfiguration` (13-redis-configuration-and-redis-lock-and-redis-per.md:5693-5776)
```
@ConditionalOnProperty(name = "conductor.workflow-execution-lock.type", havingValue = "redis")
getRedisson: switch serverType {
  SINGLE:   useSingleServer().setAddress(addr).setUsername/setPassword.setTimeout(10000).setDnsMonitoringInterval(...)
  CLUSTER:  useClusterServers().setScanInterval(2000).addNodeAddress(addr.split(",")).setUsername/setPassword
             .setSlaveConnectionMinimumIdleSize/PoolSize(...).setMasterConnectionMinimumIdleSize/PoolSize(...)
  SENTINEL: useSentinelServers().setScanInterval(2000).setMasterName(master).addSentinelAddress(addr.split(";"))...
}
provideLock(redisson, properties) -> new RedisLock(redisson, properties)
```
Invalid `serverType` throws `RuntimeException("Invalid Redis server type: ...")`; cluster splits addresses on `,`, sentinel on `;`.

### `RedisLock` (13-redis-configuration-and-redis-lock-and-redis-per.md:5987-6066)
```
acquireLock(lockId) { redisson.getLock(parseLockId(lockId)).lock(); }
acquireLock(lockId, timeToTry, unit) { try { return lock.tryLock(timeToTry, unit); }
    catch (Exception e) { return handleAcquireLockFailure(lockId, e); } }
acquireLock(lockId, timeToTry, leaseTime, unit) { ... tryLock(timeToTry, leaseTime, unit) ... }
releaseLock(lockId) { try { lock.unlock(); } catch (IllegalMonitorStateException e) { /* ignore double release */ } }
deleteLock(lockId) { /* Noop ... releaseLock / unlock deletes it */ }
parseLockId: empty -> IllegalArgumentException; else LOCK_NAMESPACE + "." + lockId
handleAcquireLockFailure: LOGGER.error + Monitors.recordAcquireLockFailure(class) + return isIgnoreLockingExceptions()
```

## redis-persistence
DAO layer over `JedisProxy`; `implementation project(':conductor-redis-configuration')`, `conductor-redis-api`, `io.orkes.queues:orkes-conductor-queues`, `jedis`, `xstream`, `caffeine` (13-redis-configuration-and-redis-lock-and-redis-per.md:6477-6496).

### `BaseDynoDAO.nsKey` (13-redis-configuration-and-redis-lock-and-redis-per.md:6607-6625)
```
nsKey(String... nsValues) = [workflowNamespacePrefix "."] [stack "."] [domain "."] nsValues... (joined ".")
getDyno() -> jedisProxy; toJson/readValue via ObjectMapper; recordRedisDaoRequests/recordRedisDaoEventRequests/recordRedisDaoPayloadSize with DAO_NAME "redis"
```

### `RedisExecutionDAO` (`@Conditional(AnyRedisCondition)`, also `ConcurrentExecutionLimitDAO`) (13-redis-configuration-and-redis-lock-and-redis-per.md:6873-6906)
Key families: `TASK_LIMIT_BUCKET`, `IN_PROGRESS_TASKS`, `TASKS_IN_PROGRESS_STATUS`, `WORKFLOW_TO_TASKS`, `SCHEDULED_TASKS`, `TASK`, `WORKFLOW`, `PENDING_WORKFLOWS`, `WORKFLOW_DEF_TO_WORKFLOWS`, `CORR_ID_TO_WORKFLOWS`, `EVENT_EXECUTION` (TTL `ttlEventExecutionSeconds = eventExecutionPersistenceTTL.getSeconds()`). Behaviors: `createTasks` dedups via `hset(SCHEDULED_TASKS:<wfId>, refName+retryCount, taskId)` (`added < 1` → skip), stamps `scheduledTime` when non-terminal and unset, correlates `WORKFLOW_TO_TASKS`, `sadd(IN_PROGRESS_TASKS:<taskDef>)`, then `updateTask` (13-redis-configuration-and-redis-lock-and-redis-per.md:6972-7025); `updateTask` maintains `TASKS_IN_PROGRESS_STATUS` set + `TASK_LIMIT_BUCKET` zset for `concurrencyLimit > 0` defs, and on terminal status `srem(IN_PROGRESS_TASKS)`, `set(TASK:<id>, json)`, and unblocks one postponed task via `queueDAO.peekFirstIds(queueName,1)` → `resetOffsetTime` (13-redis-configuration-and-redis-lock-and-redis-per.md:7028-7074).

### `RedisMetadataDAO` (13-redis-configuration-and-redis-lock-and-redis-per.md:7277-7319)
Keys: `TASK_DEFS` hash (name→json), `WORKFLOW_DEF_NAMES`, `WORKFLOW_DEF:<name>` hash (version→json plus `latest` field skipped by `getAllVersions`/`getWorkflowMaxVersion` via `hkeys` filter `!LATEST`). In-memory `taskDefCache` refreshed on every write + periodic `scheduleWithFixedDelay(taskCacheRefreshTime)`; optional `workflowDefCache` (`workflowDefCacheEnabled`) refreshed on `metadataCacheRefreshInterval`; `@PreDestroy shutdown()` with 5s await. `getTaskDef` prefers cache, falls back to `hget`; `setDefaults` fills `responseTimeoutSeconds` (`ONE_HOUR` or `timeoutSeconds-1`) (13-redis-configuration-and-redis-lock-and-redis-per.md:7344-7401).

### Other DAOs
- `RedisEventHandlerDAO`: `EVENT_HANDLERS` hash (name→json) + `EVENT_HANDLERS_BY_EVENT:<event>` sets; `addEventHandler` throws `ConflictException` on duplicate; `updateEventHandler` re-indexes when event changes; `removeEventHandler`/`updateEventHandler` throw `NotFoundException` when missing; `getEventHandlersForEvent(event, activeOnly)` filters by equality + `isActive()` (13-redis-configuration-and-redis-lock-and-redis-per.md:6710-6824).
- `RedisPollDataDAO`: `POLL_DATA:<queueName>` hash, field `domain` or `"DEFAULT"`, `PollData(taskDefName, domain, workerId, now)` JSON (13-redis-configuration-and-redis-lock-and-redis-per.md:7586-7617).
- `RedisRateLimitingDAO`: algorithm quoted in Key points; returns `false` (not limited) when `rateLimitPerFrequency <= 0 || rateLimitFrequencyInSeconds <= 0` (13-redis-configuration-and-redis-lock-and-redis-per.md:7737-7791).
- `RedisQueueDAO` / `ClusteredRedisQueueDAO` / `RedisQueueConfiguration`: `@Primary QueueDAO` beans on `conductor.queue.type` = `redis_standalone`/`redis_sentinel` (→ `ConductorRedisQueue`) / `redis_cluster` (→ `ConductorRedisClusterQueue`); base builds `queueNamespace = queueNamespacePrefix.stack`, `queueShard` = last char of AZ, Caffeine queue cache (`expireAfterAccess(queueCacheExpireAfterAccessSeconds)`, `maximumSize(queueCacheMaxSize)`), 10-thread `queue-monitor-prefetch` pool; payloads in `<ns>.QUEUE.<name>.<shard>.PAYLOAD` hash tracked by `queuesWithPayload` (13-redis-configuration-and-redis-lock-and-redis-per.md:8563-8591, 13-redis-configuration-and-redis-lock-and-redis-per.md:8196-8237, 13-redis-configuration-and-redis-lock-and-redis-per.md:8264-8289).
- `RedisWorkflowMessageQueueDAO` + `RedisWorkflowMessageQueueConfiguration` (`conductor.workflow-message-queue.enabled=true` + `AnyRedisCondition`, wins over core in-memory fallback via `@ConditionalOnMissingBean`): list key `wmq:<workflowId>`; `push` enforces `wmqProperties.getMaxQueueSize()`, `rpush` + `expire(ttlSeconds)`; `pop` = `lrange(0,maxCount-1)` + `ltrim(size,-1)` (non-atomic, safe under per-workflow execution lock) (13-redis-configuration-and-redis-lock-and-redis-per.md:6540-6555, 13-redis-configuration-and-redis-lock-and-redis-per.md:8067-8127).
- `RedisFileMetadataDAO` (`conductor.file-storage.enabled=true`): `FILE_METADATA` hash + `WORKFLOW_FILES:<wfId>` / `TASK_FILES:<taskId>` sets; `createFileMetadata` indexes both; `updateUploadStatus/updateUploadComplete` stamp `Instant.now()` (13-redis-configuration-and-redis-lock-and-redis-per.md:7138-7222).
- `RedisSkillMetadataDAO` / `RedisSkillPackageDAO` (`conductor.integrations.ai.enabled=true`): `SKILL_META` hash keyed `name<U+0000>version` + `SKILL_LATEST` hash (name→version); `delete` recomputes latest by max `updatedAt`; packages as Base64 in `SKILL_PKG` hash keyed by handle (13-redis-configuration-and-redis-lock-and-redis-per.md:7836-7851, 13-redis-configuration-and-redis-lock-and-redis-per.md:7910-7950, 13-redis-configuration-and-redis-lock-and-redis-per.md:7988-8023).
- `RedisSchemaDAO`: `SCHEMA_DEF:<name>` hash (version→json) + `SCHEMA_DEF_NAMES` set; `deleteAllByName` returns `hlen` count (DEL counts keys); `deleteAllByNames` non-atomic loop; `getAllShortenedSchemas` builds name+version-only `SchemaDef`s from `hkeys` (13-redis-configuration-and-redis-lock-and-redis-per.md:8639-8661, 13-redis-configuration-and-redis-lock-and-redis-per.md:8690-8751).

## rest
Spring Web MVC API (`spring-boot-starter-web`, `springdoc-openapi`, `reactor-netty-http`); path constants in `RequestMappingConstants` (13-redis-configuration-and-redis-lock-and-redis-per.md:10348-10364, 13-redis-configuration-and-redis-lock-and-redis-per.md:10366-10401):
```
API_PREFIX="/api/"; ADMIN=/api/admin; EVENT=/api/event; METADATA=/api/metadata; QUEUE=/api/queue;
TASKS=/api/tasks; WORKFLOW_BULK=/api/workflow/bulk; WORKFLOW=/api/workflow; VERSION=/api/version;
FILES=/api/files; ENVIRONMENT=/api/environment; SECRETS=/api/secrets; SCHEMA=/api/schema
```

| Controller | Base path | Endpoints (verbatim) |
|---|---|---|
| `AdminResource` | `/api/admin` | `GET /config`, `GET /task/{tasktype}?start&count`, `POST /sweep/requeue/{workflowId}`, `POST /consistency/verifyAndRepair/{workflowId}`, `GET /queues?verbose` |
| `MetadataResource` | `/api/metadata` | `POST /workflow`, `POST /workflow/validate`, `PUT /workflow`, `GET /workflow/{name}?...`, `GET /workflow`, `GET /workflow/names-and-versions`, `GET /workflow/names`, `GET /workflow/{name}/versions`, `GET /workflow/latest-versions`, `DELETE /workflow/{name}/{version}`, `POST /taskdefs`, `PUT /taskdefs`, `GET /taskdefs`, `GET /taskdefs/{tasktype}`, `DELETE /taskdefs/{tasktype}` |
| `TaskResource` | `/api/tasks` | `GET /poll/{tasktype}`, `GET /poll/batch/{tasktype}`, `POST` (update `TaskResult`), `POST /update-v2`, `POST /{workflowId}/{taskRefName}/{status}`, sync `POST` → `Workflow`, `POST /{workflowId}/{status}/signal`, `POST /{workflowId}/{status}/signal/sync` → `Mono<SignalResponse>`, `POST /{taskId}/log` |
| `WorkflowResource` | `/api/workflow` | `POST` (`StartWorkflowRequest` → id), `POST /{name}?...`, `POST execute/{name}/{version}` → `Mono<SignalResponse>`, `GET /{name}/correlated/{correlationId}`, `GET /{workflowId}/tasks`, `POST /{name}/correlated` (+ search/skip/terminate/pause/resume/retry/restart/delete/signal variants in file) |
| `WorkflowBulkResource` | `/api/workflow/bulk` | `PUT /pause`, `PUT /resume`, `POST /restart`, `POST /retry`, `POST /terminate`, `DELETE /remove`, `DELETE /terminate-remove`, `POST /search` (all `BulkResponse`) |
| `WorkflowMessageQueueResource` | `/api/workflow` | `POST` push message → `ResponseEntity<String>` |
| `EventResource` | `/api/event` | `POST` add, `PUT` update, `DELETE /{name}`, `GET` all, `GET /{event}?activeOnly` |
| `QueueAdminResource` | `/api/queue` | queue admin ops (file at 10952) |
| `EnvironmentResource` | `/api/environment` | `GET` all, `GET /{key}` (plain text) |
| `SecretResource` | `/api/secrets` | `GET` list names |
| `HealthCheckResource` | `/health`, `/api/health` | `GET` → `HealthCheckStatus` |
| `FileResource` | `/api/files` | `POST` create, `GET /{workflowId}/{fileId}/upload-url`, `PUT /content/...`, `GET /content/...` (stream), `POST .../upload-complete`, `GET .../download-url`, `GET /{workflowId}/{fileId}`, multipart init/part/complete/abort |
| `SchemaResource` | `/api/schema` | `POST` save, `GET` list, `GET /{name}`, `GET /{name}/{version}`, `DELETE /{name}`, `DELETE /{name}/{version}` |
| `VersionResource` | `/api/version` | `GET` → version string (plain text) |

Cross-cutting: `ApplicationExceptionMapper` + `ValidationExceptionMapper` translate service exceptions to HTTP responses; `WorkflowSignalResponder` handles signal fan-out; `RestConfiguration implements WebMvcConfigurer` registers `ConductorFileSignatureFilter`, `fileStorageUrlSigner`, content negotiation, `SpaInterceptor` (SPA fallback) and static resource handlers; `SpaInterceptor.preHandle`; `ConductorFileSignatureFilter extends OncePerRequestFilter` signs/verifies file URLs; `KitchenSinkInitializer` loads `kitchensink/*.json` (`kitchensink.json`, `wf1.json`, `wf2.json`, `sub_flow_1.json`, ephemeral variants) on startup; `OpenApiDocsTest` guards the OpenAPI surface (13-redis-configuration-and-redis-lock-and-redis-per.md:10486-10596, 13-redis-configuration-and-redis-lock-and-redis-per.md:11348-11508, 13-redis-configuration-and-redis-lock-and-redis-per.md:12093-12308, 13-redis-configuration-and-redis-lock-and-redis-per.md:12453-12638, 13-redis-configuration-and-redis-lock-and-redis-per.md:13001-13119, 13-redis-configuration-and-redis-lock-and-redis-per.md:12309-12452, 13-redis-configuration-and-redis-lock-and-redis-per.md:13120-13738).

**Covers:** `redis-configuration/` (config, jedis, dyno `Host`/`HostBuilder`/`HostSupplier`, README, build.gradle, tests), `redis-lock/` (Redisson config, `RedisLock`, health indicator, tests), `redis-persistence/` (execution/metadata/event-handler/poll-data/rate-limiting/queue/message-queue/schema/skill/file DAOs, queue configuration, tests), `rest/` (controllers, `RequestMappingConstants`, `RestConfiguration`, `SpaInterceptor`, file-signature filter, `KitchenSinkInitializer`, kitchensink fixtures, static `index.html`, tests)
