> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# langgraph4j-redis-saver
**In one sentence:** Redis-backed `BaseCheckpointSaver` that persists LangGraph4j workflow checkpoints and thread metadata in Redis via Redisson.
## Key points
- Provides high-performance persistent workflow-state storage using Redis as the backend (README.md:11).
- Supports two configuration modes: direct Redis connection parameters or injection of an existing `RedissonClient` (README.md:15-16).
- Uses Redisson batches for atomic, thread-safe checkpoint operations (README.md:18).
- Supports a pluggable `KeyNamingStrategy` to customize Redis key patterns (README.md:17).
- Defaults keys to never expire (`ttl = -1`) with opt-in per-key TTL plus manual `cleanupThread()` / `cleanupAll()` resource management (README.md:20-21).
- `RedisSaver extends AbstractCheckpointSaver implements LG4JLoggable` and stores threads as hashes, active-thread lookups as strings, checkpoints as hashes, and ordered checkpoint IDs in a sorted set (RedisSaver.java:565).
---
## README — features and dependency
> Redis-based checkpoint saver for LangGraph4j. Provides high-performance, persistent storage of workflow state using Redis as the backend. (README.md:11)

Features claimed (README.md:15-21):

- High Performance: in-memory Redis operations for sub-millisecond checkpoint access
- Two Configuration Modes: direct Redis configuration or inject an existing RedissonClient
- Customizable Key Naming: implement `KeyNamingStrategy`
- Atomic Operations: Redisson batches for thread-safe checkpoint operations
- Thread Management: soft-delete mechanism for thread release
- Configurable TTL: default never expire
- Cleanup Methods: manual cleanup for resource management

Maven dependency (README.md:26-30):

```xml
<dependency>
    <groupId>org.bsc.langgraph4j</groupId>
    <artifactId>langgraph4j-redis-saver</artifactId>
    <version>1.9.3</version>
</dependency>
```

## Builder — two configuration modes
Direct configuration (README.md:40-45):

```java
var saver = RedisSaver.builder()
        .host("localhost")
        .port(6379)
        .password("your-password")
        .database(0)
        .build();
```

Inject existing client (README.md:64-73):

```java
Config config = new Config();
config.useSingleServer()
        .setAddress("redis://localhost:6379")
        .setPassword("your-password");

RedissonClient redissonClient = Redisson.create(config);

var saver = RedisSaver.builder()
        .redissonClient(redissonClient)
        .build();
```

Direct-mode options (README.md:80-91):

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `host(String)` | String | "localhost" | Redis host |
| `port(int)` | int | 6379 | Redis port |
| `username(String)` | String | null | Redis username (for Redis 6+ ACL) |
| `password(String)` | String | null | Redis password |
| `database(int)` | int | 0 | Redis database index |
| `connectionTimeout(int)` | int | 3000 | Connection timeout (ms) |
| `retryInterval(int)` | int | 1500 | Retry interval (ms) |
| `retryAttempts(int)` | int | 3 | Number of retry attempts |
| `keyNamingStrategy(KeyNamingStrategy)` | KeyNamingStrategy | DefaultKeyNamingStrategy | Custom key naming strategy |
| `ttl(long, TimeUnit)` | long, TimeUnit | -1, MINUTES | Time-to-live for keys (-1 = never expire) |

Injection-mode options (README.md:95-99):

| Option | Type | Required | Description |
|--------|------|----------|-------------|
| `redissonClient(RedissonClient)` | RedissonClient | Yes | Existing RedissonClient to reuse |
| `keyNamingStrategy(KeyNamingStrategy)` | KeyNamingStrategy | No | Custom key naming strategy |
| `ttl(long, TimeUnit)` | long, TimeUnit | No | Time-to-live for keys (default: -1 = never expire) |

Builder defaults and rule (RedisSaver.java:628-641):

```java
private String host = "localhost";
private int port = 6379;
private String username = null;
private String password = null;
private int database = 0;
private int connectionTimeout = 3000;
private int retryInterval = 1500;
private int retryAttempts = 3;
private RedissonClient redissonClient = null;
private KeyNamingStrategy keyNamingStrategy = null;
private long ttl = -1;
private TimeUnit ttlUnit = TimeUnit.MINUTES;
```

> If `redissonClient()` is called, direct config options are ignored. (RedisSaver.java:625)

Direct-mode client construction (RedisSaver.java:789-813):

```java
Config config = new Config();
config.useSingleServer()
        .setAddress("redis://" + host + ":" + port)
        .setDatabase(database)
        .setConnectionPoolSize(10)
        .setConnectionMinimumIdleSize(2)
        .setConnectTimeout(connectionTimeout)
        .setRetryInterval(retryInterval)
        .setRetryAttempts(retryAttempts);
```

Constructor wiring (RedisSaver.java:832-838):

```java
this.redissonClient = Objects.requireNonNull(builder.redissonClient, "redissonClient cannot be null");
this.keyNamingStrategy = builder.keyNamingStrategy != null ? builder.keyNamingStrategy : new DefaultKeyNamingStrategy();
this.stateSerializer = builder.stateSerializer;
this.objectMapper = (builder.stateSerializer == null) ? new ObjectMapper() : null;
```

Extra builder method present in code: `<State extends AgentState> Builder stateSerializer(StateSerializer<State> stateSerializer)` (RedisSaver.java:643-646).

## Key naming — `KeyNamingStrategy` and `DefaultKeyNamingStrategy`
Interface methods (KeyNamingStrategy.java:452-486):

```java
String threadKey(String threadId);
String threadNameKey(String threadName);
String checkpointKey(String checkpointId);
String checkpointsKey(String threadId);
String keyPrefix();
```

Default implementation (DefaultKeyNamingStrategy.java:386-416):

```java
private static final String PREFIX = "langgraph4j:";
private static final String THREAD_SUFFIX = "thread:";
private static final String THREAD_NAME_SUFFIX = "thread:name:";
private static final String THREAD_ACTIVE_SUFFIX = ":active";
private static final String CHECKPOINT_SUFFIX = "checkpoint:";
private static final String CHECKPOINTS_SUFFIX = ":checkpoints";
```

```java
public String threadKey(String threadId) {
    return PREFIX + THREAD_SUFFIX + threadId;
}
public String threadNameKey(String threadName) {
    return PREFIX + THREAD_NAME_SUFFIX + threadName + THREAD_ACTIVE_SUFFIX;
}
public String checkpointKey(String checkpointId) {
    return PREFIX + CHECKPOINT_SUFFIX + checkpointId;
}
public String checkpointsKey(String threadId) {
    return threadKey(threadId) + CHECKPOINTS_SUFFIX;
}
public String keyPrefix() {
    return PREFIX;
}
```

Resulting default patterns (DefaultKeyNamingStrategy.java:377-381):

- Thread: `langgraph4j:thread:{thread_id}`
- Thread name: `langgraph4j:thread:name:{thread_name}:active`
- Checkpoint: `langgraph4j:checkpoint:{checkpoint_id}`
- Checkpoints: `langgraph4j:thread:{thread_id}:checkpoints`
- Key prefix: `langgraph4j:`

Custom example from docs (README.md:159-184): implement all five methods (e.g. `myapp:threads:` + threadId, `myapp:thread_names:` + threadName, `myapp:checkpoints:` + checkpointId, `myapp:thread_checkpoints:` + threadId, prefix `myapp:`) and pass via `.keyNamingStrategy(customNaming)` (README.md:186-189).

## RedisSaver — storage model, encoding, TTL, cleanup
Class declaration (RedisSaver.java:565):

```java
public class RedisSaver extends AbstractCheckpointSaver implements LG4JLoggable {
```

Hash field constants (RedisSaver.java:568-582):

```java
private static final String THREAD_ID_FIELD = "thread_id";
private static final String THREAD_NAME_FIELD = "thread_name";
private static final String IS_RELEASED_FIELD = "is_released";
private static final String CREATED_AT_FIELD = "created_at";
private static final String CHECKPOINT_ID_FIELD = "checkpoint_id";
private static final String THREAD_ID_REF_FIELD = "thread_id";
private static final String NODE_ID_FIELD = "node_id";
private static final String NEXT_NODE_ID_FIELD = "next_node_id";
private static final String STATE_DATA_FIELD = "state_data";
private static final String STATE_CONTENT_TYPE_FIELD = "state_content_type";
private static final String STATE_ENCODING_FIELD = "state_encoding";
private static final String STATE_SCHEMA_VERSION_FIELD = "schema_version";
private static final String SAVED_AT_FIELD = "saved_at";
private static final String CURRENT_STATE_SCHEMA_VERSION = "1";
```

Redis data structures with default naming (README.md:198-201):

| Key Pattern | Type | Purpose |
|-------------|------|---------|
| `langgraph4j:thread:{thread_id}` | Hash | Thread metadata (thread_id, thread_name, is_released, created_at) |
| `langgraph4j:thread:name:{thread_name}:active` | String | Active thread lookup by name |
| `langgraph4j:checkpoint:{checkpoint_id}` | Hash | Checkpoint data (checkpoint_id, thread_id, node_id, next_node_id, state_data, saved_at) |
| `langgraph4j:thread:{thread_id}:checkpoints` | Sorted Set | Ordered checkpoint IDs by timestamp (score) |

State encodings (RedisSaver.java:592-613):

```java
private enum StateEncoding {
    SERIALIZER_BYTES("serializer-bytes"),
    PLAIN_TEXT_UTF8("plain-text-utf8");
}
```

```java
private record EncodedState(String payload, String contentType, String encodingValue) {}
```

TTL application rules (README.md:127-130):

| Key Type | TTL Applied | Reason |
|----------|-------------|---------|
| Checkpoint keys (`checkpoint:{id}`) | ✅ Yes | Individual checkpoints expire independently |
| Thread name lookup (`thread:name:{name}:active`) | ✅ Yes | Active thread reference expires |
| Thread hash (`thread:{id}`) | ❌ No | Must persist for thread consistency |
| Checkpoints sorted set (`thread:{id}:checkpoints`) | ❌ No | Must persist for thread consistency |

Docs note: thread metadata must remain consistent with checkpoints; if thread hash expires but checkpoints remain, data becomes orphaned — use `cleanupThread()` or `cleanupAll()` instead (README.md:132-135). Code javadoc matches: TTL is applied to checkpoint keys and thread name lookup keys; thread hash and checkpoints sorted set are not directly TTL'd (RedisSaver.java:747-757).

Cleanup API (README.md:142-147):

```java
// Cleanup all data for a specific thread
saver.cleanupThread(threadId);

// Cleanup ALL langgraph4j keys (use with caution!)
saver.cleanupAll();
```

Comparison with relational savers (README.md:205-214):

| Feature | MySQL/PostgreSQL/Oracle | Redis (Redisson) |
|---------|-------------------------|------------------|
| **Performance** | Medium (disk I/O) | Very Fast (in-memory) |
| **Persistence** | Durable (ACID) | Durable (with Redis persistence config) |
| **Schema** | Tables (DDL required) | No schema (dynamic keys) |
| **Transactions** | ACID | Atomic (via Redisson batches) |
| **JSON Support** | Native JSON columns | String (JSON via Jackson) |
| **Scalability** | Vertical scaling | Horizontal (Redis Cluster) |
| **TTL Support** | No (manual cleanup required) | Yes (configurable per key) |
| **Use Case** | Traditional apps | Caching, real-time, high-throughput |

## Build and tests
`pom.xml` parent/artifact (pom.xml:263-273): parent `org.bsc.langgraph4j:langgraph4j-parent:1.9.3`, artifact `langgraph4j-redis-saver`. Runtime deps (pom.xml:301-316): `langgraph4j-core`, `org.jspecify:jspecify`, `org.redisson:redisson:3.22.0` (property at pom.xml:285). Test deps (pom.xml:317-348): `langgraph4j-core` test-jar, junit-jupiter, junit-platform-launcher, junit-vintage-engine, testcontainers + junit-jupiter. Surefire excludes `**/*ITest.java` (pom.xml:357-359).

`RedisSaverTest extends AbstractCheckpointSaverTest` uses Testcontainers `redis:7-alpine` on port 6379 (RedisSaverTest.java:877-884). Default saver under test (RedisSaverTest.java:899-906):

```java
return RedisSaver.builder()
        .host(redisContainer.getHost())
        .port(redisContainer.getMappedPort(REDIS_PORT))
        .stateSerializer( stateSerializer )
        .ttl(30, TimeUnit.MINUTES)
        .build();
```

Covered scenarios: injected-`RedissonClient` persistence check via `workflow.getStateHistory()` non-empty (RedisSaverTest.java:909-939), and custom `KeyNamingStrategy` (`myapp:` prefix) persistence plus `saver.release(RunnableConfig.empty())` (RedisSaverTest.java:943-1001).

Truncated source: `RedisSaver.java` body is cut in the chunk after the private constructor (chunk line 839 notes 16637 more characters truncated), so put/get/list/release/cleanup internals beyond that point are not covered here.

**Covers:** langgraph4j-redis-saver/README.md, langgraph4j-redis-saver/pom.xml, langgraph4j-redis-saver/src/main/java/org/bsc/langgraph4j/checkpoint/DefaultKeyNamingStrategy.java, langgraph4j-redis-saver/src/main/java/org/bsc/langgraph4j/checkpoint/KeyNamingStrategy.java, langgraph4j-redis-saver/src/main/java/org/bsc/langgraph4j/checkpoint/RedisSaver.java (truncated), langgraph4j-redis-saver/src/test/java/org/bsc/langgraph4j/checkpoint/RedisSaverTest.java
