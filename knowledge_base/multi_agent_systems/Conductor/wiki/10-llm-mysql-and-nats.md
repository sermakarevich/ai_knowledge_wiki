[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# LLM Recordings + MySQL Persistence + NATS + NATS Streaming
**In one sentence:** This macro-component bundles shared-SDK LLM playback recordings (mock `mock/mockLLM` request/response fixtures), MySQL-backed execution/metadata/queue persistence with Flyway migrations and deadlock-retry DAOs, and NATS core / JetStream (`jsm`) / NATS-Streaming (`nats_stream`) event-queue providers.
## Key points
- `llm-recordings` holds 94 JSON fixtures capturing normalized `{schemaVersion: 3, request, response}` model calls (prompts, `tools`, `generationOptions`, usage, `finishReason`); playback matches request content, and unmatched requests fail the LLM task non-retryably (10-llm-recordings-and-mysql-persistence-and-nats-an.md:9589-9599, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:6-72).
- Tool-call recordings cover `get_weather`/`get_stock_price` single- and multi-turn flows (`TOOL_CALLS` → `STOP`), `call_external_api`/`query_database`/`process_data` retry scenarios, HTTP/MCP tools, handoffs, pipelines, guardrails, and swarm orchestration (10-llm-recordings-and-mysql-persistence-and-nats-an.md:74-170, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:642-750, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:7149-7278).
- `mysql-persistence` (34 files) wires `DataSource` + Flyway only when `conductor.db.type=mysql`, exposes `MySQLMetadataDAO`/`MySQLExecutionDAO`/`MySQLQueueDAO` (+ file/skill/schema DAOs) behind `@DependsOn({"flyway","flywayInitializer"})`, and retries only `ER_LOCK_DEADLOCK` via `CustomRetryPolicy` capped by `deadlockRetryMax` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:9653-9711, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:9711-9830).
- MySQL access goes through `MySQLBaseDAO` (shared `RetryTemplate`/`ObjectMapper`/`DataSource`) and a `Query` helper wrapping `PreparedStatement` parameter binding plus `ExecuteFunction`/`QueryFunction`/`ResultSetHandler`/`TransactionalFunction`/`LazyToString` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:9876-9930, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:11055-11180).
- Schema is Flyway-managed (`V1__initial_schema.sql` … `V11__schema_registry.sql`: meta/event/queue tables, queue priority/timestamps/index fixes, file metadata, agentspan skills, schema registry); tests use Testcontainers `jdbc:tc:mysql:8.0.29:///conductor` with `hikari.maximum-pool-size=8, auto-commit=false` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:12229-12260, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:13521-13530).
- `nats` (13 files, `io.nats:jnats`) provides core-NATS (`nats`) and JetStream (`jsm`) `ObservableQueue` providers; `nats-streaming` (legacy STAN, `java-nats-streaming`) provides `nats_stream`; all split `queueURI` on `subject:queue`, buffer into `LinkedBlockingQueue<Message>`, and poll via `Observable.interval(100ms)` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:13535-13551, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:14766-14830, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:15197-15270).
- Queue-type wiring is flag-gated: `conductor.event-queues.nats.enabled`, `conductor.event-queues.jsm.enabled` (+ `conductor.default-event-queue.type=jsm` → COMPLETED/FAILED queues), `conductor.event-queues.nats-stream.enabled` (+ `conductor.default-event-queue.type=nats_stream`); JetStream defaults include `durableName=defaultQueue`, `defaultQueueGroup=wait-group`, `replicas=3`, `ackWait=60s`, `maxDeliver=5` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:14423-14497, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:14579-14672, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:15872-15961).
- Truncated in chunk (contents not fully visible, not guessed): most large recording JSONs and the big DAO/util/queue files — see note under each section (10-llm-recordings-and-mysql-persistence-and-nats-an.md:475, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:10467, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:10777, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:11052, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:11478, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:13862, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:15121).
---
## LLM recordings (mock playback fixtures)
Shared SDK playback recordings; each example folder holds one example's recordings, numbered by save order, matched by request content (10-llm-recordings-and-mysql-persistence-and-nats-an.md:9589-9599):
```
# Shared SDK playback recordings
Each example folder holds the recordings for one shared SDK example. Each file captures a normalized model request and its recorded response. Numbered filenames show save order within a folder; playback matches request content rather than file order.
Configure the server's `conductor.ai.recordings-directory` to this directory and enable `conductor.ai.enable-llm-mocks=true`. The mock provider loads JSON recordings recursively. SDK examples select `mock/mockLLM` and use the same prompts, tool definitions, and tool results as these recordings. A request with no matching recording fails its LLM task with a non-retryable error instead of calling a real provider.
After the SDK runs its examples, use the [shared playback action](../.github/actions/check-playback/README.md) to confirm through the standard workflow API that every workflow completed.
```
Envelope (every fixture) (10-llm-recordings-and-mysql-persistence-and-nats-an.md:6-72):
```
{ "schemaVersion": 3,
  "request": { "messages": [ {"role":"system"|"user"|"assistant"|"tool", "text", "toolCalls", "toolResults"} ],
               "tools": [ {"name", "description", "inputSchema"} ],
               "jsonOutput": false, "outputSchema": null,
               "generationOptions": { "temperature": 0.0, "maxTokens": 16384, "thinkingTokenLimit": 0 } },
  "response": { "metadata": { "id": "resp_...", "model": "gpt-5.6-luna"|"gpt-5.6-sol",
                              "usage": { "promptTokens", "completionTokens", "totalTokens" } },
                "results": [ { "output": { "text", "metadata": {"messageType": "ASSISTANT"}, "toolCalls", "media": [] },
                               "metadata": { "finishReason": "STOP"|"TOOL_CALLS" } } ] } }
```
Representative flows visible in full:
- `01_basic_agent`: system `"You are a friendly assistant. Keep responses brief."` + user `"Say hello and tell me a fun fact about Python."` → `"Hello! Fun fact: Python was named after the comedy group Monty Python, not the snake."`, `finishReason STOP` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:6-72).
- `02a_simple_tools`: tools `get_weather {city}`, `get_stock_price {symbol}`; turn 1 emits `toolCalls [{name: get_weather, arguments: {"city":"San Francisco"}}]` with `TOOL_CALLS`; turn 2 replays the `tool` result `{city, temp_f: 72, condition: Sunny}` and answers `"San Francisco is currently sunny and 72°F."` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:74-170, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:172-293).
- `02c_tool_retry_config`: tools `call_external_api {query}`, `query_database {sql}`, `process_data {data}`; fans out 1 → 2 → 3 parallel `call_external_api` queries against `https://www.python.org/api/v2/downloads/release/?is_published=true` and `https://endoflife.date/api/python.json` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:642-750, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:752-894).
Truncated recordings (not quoted beyond what is visible): `02c` files `10_…` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:475), `11_…` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:639), `04_http_and_mcp_tools/4_…` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:2381), `06_sequential_pipeline/2_…,3_…`, `07_parallel_agents/*`, `13_hierarchical_agents/*`, `66_handoff_to_parallel/6_…` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:3566, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:3583, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:3600, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:3655, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:3710, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:3765, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:5335, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:5352, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:5369, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:5593, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:9312).

## MySQL persistence
34 source files; `build.gradle` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:9604-9651):
```
implementation project(':conductor-common-persistence')
implementation project(':conductor-common')
implementation project(':conductor-core')
compileOnly 'org.springframework.boot:spring-boot-starter'
compileOnly 'org.springframework.retry:spring-retry'
implementation "mysql:mysql-connector-java:8.0.33"
implementation "org.springframework.boot:spring-boot-starter-jdbc"
implementation "org.flywaydb:flyway-mysql:${revFlyway}"
testImplementation "org.testcontainers:elasticsearch:${revTestContainer}"
testImplementation "org.testcontainers:mysql:${revTestContainer}"
test { maxParallelForks = 1 } // share the same embedded DB
```
### Spring wiring + deadlock retry
`MySQLConfiguration` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:9653-9711):
```
@Configuration(proxyBeanMethods = false)
@EnableConfigurationProperties(MySQLProperties.class)
@ConditionalOnProperty(name = "conductor.db.type", havingValue = "mysql")
@Import({DataSourceAutoConfiguration.class, FlywayAutoConfiguration.class})
public class MySQLConfiguration {
```
- `mysqlFlywayCustomizer()`: `configuration.baselineOnMigrate(true).baselineVersion("0")` so the scheduler Flyway share can't fail the non-empty-schema check (10-llm-recordings-and-mysql-persistence-and-nats-an.md:9711-9718).
- DAO beans, all `@DependsOn({"flyway","flywayInitializer"})`: `mySqlMetadataDAO`, `mySqlExecutionDAO`, `mySqlQueueDAO`, plus conditional `mySqlFileMetadataDAO` (`conductor.file-storage.enabled=true`), `mySqlSkillMetadataDAO`/`mySqlSkillPackageDAO` (`conductor.integrations.ai.enabled=true`), and `mySqlSchemaDAO` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:9711-9830).
- `mysqlRetryTemplate`: `SimpleRetryPolicy/CustomRetryPolicy` with `setMaxAttempts(properties.getDeadlockRetryMax())` + `NoBackOffPolicy`; `canRetry` only when the cause chain contains `SQLException` with `ER_LOCK_DEADLOCK` (`import static com.mysql.cj.exceptions.MysqlErrorNumbers.ER_LOCK_DEADLOCK`) (10-llm-recordings-and-mysql-persistence-and-nats-an.md:9711-9830).
- `MySQLProperties` (`@ConfigurationProperties("conductor.mysql")`): `taskDefCacheRefreshInterval = Duration.ofSeconds(60)`, `deadlockRetryMax = 3` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:9829-9876).

| Property | Default |
|---|---|
| `conductor.mysql.task-def-cache-refresh-interval` | `60s` |
| `conductor.mysql.deadlock-retry-max` | `3` |

### DAO + query utilities
`MySQLBaseDAO` (abstract, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:9876-9930): holds `objectMapper`, `dataSource`, `retryTemplate`; `EXCLUDED_STACKTRACE_CLASS = [MySQLBaseDAO, Thread]`; JSON via Jackson (`JsonProcessingException`, `TypeReference`).
- `MySQLExecutionDAO` (1090 lines, truncated at 10-llm-recordings-and-mysql-persistence-and-nats-an.md:10467), `MySQLMetadataDAO` (562 lines, truncated at 10-llm-recordings-and-mysql-persistence-and-nats-an.md:10777), `MySQLQueueDAO extends MySQLBaseDAO implements QueueDAO` (448 lines, truncated at 10-llm-recordings-and-mysql-persistence-and-nats-an.md:11052) — only headers/imports visible, bodies not quoted.
- `Query` (629 lines, truncated at 10-llm-recordings-and-mysql-persistence-and-nats-an.md:11478): `implements AutoCloseable`, wraps `PreparedStatement`; *"simulates a parameter building pattern and all `addParameter(*)` methods must be called in the proper order of their expected binding sequence"*; handles `Date/Timestamp/Types`, JSON via `ObjectMapper`, `NonTransientException`.
- Small utils fully visible: `ExecuteFunction.apply(Query) throws SQLException` (`@FunctionalInterface`, "no expected result"), `QueryFunction`, `ResultSetHandler`, `TransactionalFunction` (functional interfaces), `LazyToString(Supplier<String>)` with lazy `toString()` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:11055-11576).
- Extra DAOs: `MySQLFileMetadataDAO` (154 lines), `MySQLSchemaDAO` (169 lines), `MySQLSkillMetadataDAO` (183 lines), `MySQLSkillPackageDAO` (82 lines) (10-llm-recordings-and-mysql-persistence-and-nats-an.md:11576-12180).
### Migrations + tests
`db/migration/` files: `V1__initial_schema.sql` (173 lines) creates `meta_event_handler (name/event/active/json_data)`, `meta_task_def (unique_task_def_name)`, `meta_workflow_def…` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:12229-12405); then `V2__queue_message_timestamps`, `V3__queue_add_priority`, `V4__1009_Fix_MySQLExecutionDAO_Index`, `V5__correlation_id_index`, `V6__new_qm_index_with_priority`, `V7__new_queue_message_pk`, `V8__update_pk` (103 lines), `V9__file_metadata`, `V10__agentspan_skills`, `V11__schema_registry` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:12405-12229).
Test wiring (`src/test/resources/application.properties`) (10-llm-recordings-and-mysql-persistence-and-nats-an.md:13521-13530):
```
conductor.db.type=mysql
spring.datasource.url=jdbc:tc:mysql:8.0.29:///conductor
spring.datasource.username=root
spring.datasource.password=root
spring.datasource.hikari.maximum-pool-size=8
spring.datasource.hikari.auto-commit=false
```
Tests: `MySQLExecutionDAOTest` (82 lines), `MySQLMetadataDAOTest` (323 lines), `MySQLQueueDAOTest` (563 lines), `MySQLGrpcEndToEndTest` (52 lines), `MySQLSchemaDAOTest` (91 lines); `MySQLMetadataDAOTest`/`MySQLGrpcEndToEndTest` tails truncated in chunk (10-llm-recordings-and-mysql-persistence-and-nats-an.md:12650-13521).

## NATS (core + JetStream)
13 source files; `nats/build.gradle` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:13535-13551):
```
implementation project(':conductor-common')
implementation project(':conductor-core')
implementation "io.nats:jnats:${revNats}"
implementation "org.apache.commons:commons-lang3:"
implementation "com.google.guava:guava:${revGuava}"
implementation "io.reactivex:rxjava:${revRxJava}"
compileOnly 'org.springframework.boot:spring-boot-starter'
compileOnly 'org.springframework.boot:spring-boot-starter-web'
```
### Core NATS (`nats` queue type)
- `NATSConfiguration`: `@ConditionalOnProperty(name = "conductor.event-queues.nats.enabled", havingValue = "true")`, bean `natsEventQueueProvider(Environment, Scheduler)` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:14729-14766).
- `NATSEventQueueProvider.getQueueType() → "nats"`; `getQueue(queueURI)` caches in `ConcurrentHashMap` via `computeIfAbsent(queueURI → new NATSObservableQueue(queueURI, scheduler))` and re-`open()`s when `isClosed()` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:14766-14830).
- `NATSAbstractQueue(queueURI, queueType, scheduler)`: splits `subject:queue` on `:` (else `queue = null`), buffers via `LinkedBlockingQueue<Message> messages` + `ReentrantLock mu`, `onMessage` assigns `NUID.nextGlobal()` ids, `observe()` drains on `Observable.interval(100, MILLISECONDS, scheduler)` when running (10-llm-recordings-and-mysql-persistence-and-nats-an.md:13954-14020, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:15197-15327).
- `NATSObservableQueue extends NATSAbstractQueue` with `super(queueURI, "nats", scheduler)` + `open()` in ctor; holds `Subscription subs`, `Connection conn` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:14260-14379); `JsmMessage` (31 lines), `LoggingNatsErrorListener` (50 lines), `NatsException` (40 lines) present (10-llm-recordings-and-mysql-persistence-and-nats-an.md:13865-13954, 10-llm-recordings-and-mysql-persistence-and-nats-an.md:14379-14423).
### JetStream (`jsm` queue type)
- `JetStreamConfiguration`: `@ConditionalOnProperty(name = "conductor.event-queues.jsm.enabled", havingValue = "true")`; bean `jsmEventQueueProvider(...)`; when `conductor.default-event-queue.type=jsm`, `getQueues()` builds `EnumMap COMPLETED/FAILED → jsmEventQueueProvider.getQueue(status.name() + (":" + defaultQueueGroup)?)` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:14423-14497).
- `JetStreamEventQueueProvider.QUEUE_TYPE = "jsm"`; same `ConcurrentHashMap` + `computeIfAbsent` pattern over `JetStreamObservableQueue(conductorProperties, properties, queueType, queueURI, scheduler, eventPublisher)` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:14500-14577).
- `JetStreamObservableQueue` (344 lines, body truncated at 10-llm-recordings-and-mysql-persistence-and-nats-an.md:13862): ctor splits `subject:queueGroup` and prefixes with `getQueuePrefix` (`conductorProperties.getStack() + "_"` when set); `streamName = streamNameFromSubject(subject)`; holds `JetStreamSubscription sub`, `ApplicationEventPublisher eventPublisher`, `AtomicBoolean running` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:13553-13650).
- `JetStreamProperties` (`@ConfigurationProperties("conductor.event-queues.jsm")`) (10-llm-recordings-and-mysql-persistence-and-nats-an.md:14579-14729):

| Property | Default |
|---|---|
| `listener-queue-prefix` | `""` |
| `durable-name` | `defaultQueue` |
| `stream-storage-type` | `file` |
| `stream-max-bytes` | `-1` |
| `url` | `Options.DEFAULT_URL` |
| `poll-time-duration` | `100ms` |
| `default-queue-group` | `wait-group` |
| `replicas` | `3` |
| `max-reconnects` | `-1` |
| `ack-wait` | `60s` |
| `max-ack-pending` | `100` |
| `max-deliver` | `5` |

## NATS Streaming (STAN, legacy)
`nats-streaming/README.md` defaults (10-llm-recordings-and-mysql-persistence-and-nats-an.md:15127-15177):
```
conductor.event-queues.nats.enabled=true
conductor.event-queues.nats-stream.clusterId=test-cluster
conductor.event-queues.nats-stream.durableName=
conductor.event-queues.nats-stream.url=nats://localhost:4222
conductor.event-queues.nats-stream.listenerQueuePrefix=
```
`nats-streaming/build.gradle` uses `io.nats:java-nats-streaming:${revStan}` + `io.nats:jnats:${revNatsStreaming}` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:15178-15195).
- `NATSStreamProperties` (`@ConfigurationProperties("conductor.event-queues.nats-stream")`): `clusterId="test-cluster"`, `durableName=null`, `url=Options.DEFAULT_URL`, `listenerQueuePrefix=""`, `defaultQueueGroup="wait-group"` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:16045-16124).
- `NATSStreamEventQueueProvider.getQueueType() → "nats_stream"`; ctor reads `clusterId/durableName/natsUrl` from properties and logs them; `getQueue` caches `NATSStreamObservableQueue(clusterId, natsUrl, durableName, queueURI, scheduler)` and re-opens when closed (10-llm-recordings-and-mysql-persistence-and-nats-an.md:15961-16045).
- `NATSStreamConfiguration`: `@ConditionalOnProperty(name = "conductor.event-queues.nats-stream.enabled", havingValue = "true")`; when `conductor.default-event-queue.type=nats_stream`, builds COMPLETED/FAILED queues named `(listenerQueuePrefix or appId + "_nats_stream_notify_" + stack) + status.name() + (":" + defaultQueueGroup)?` (10-llm-recordings-and-mysql-persistence-and-nats-an.md:15872-15961).
- Queue classes mirror core NATS (`NATSAbstractQueue`/`NATSObservableQueue` in `contribs.queue.stan`) plus `NATSStreamObservableQueue` (145 lines, `clusterId/url/durableName/queueName` ctor); `NATSConfiguration`/`NATSEventQueueProvider` in `stan.config` mirror the `nats` type with `getQueueType()` variants (10-llm-recordings-and-mysql-persistence-and-nats-an.md:15197-15872, truncated `NATSStreamObservableQueueTest`-equivalent `JetStreamObservableQueueTest` tail at 10-llm-recordings-and-mysql-persistence-and-nats-an.md:15121).

**Covers:** `llm-recordings/` (README + `01_basic_agent`, `02a_simple_tools`, `02c_tool_retry_config`, `04_http_and_mcp_tools`, `05_handoffs`, `06_sequential_pipeline`, `07_parallel_agents`, `09_human_in_the_loop`, `09c_hitl_streaming`, `103_plan_and_compile`, `10_guardrails`, `13_hierarchical_agents`, `16e_credentials_http_tool`, `17_swarm_orchestration`, `21_regex_guardrails`, `22_llm_guardrails`, `33_external_workers`, `64_swarm_with_tools`, `66_handoff_to_parallel` fixtures), `mysql-persistence/` (config, `dao/`, `util/`, `db/migration/V1–V11`, tests), `nats/` (core + JetStream queues, configs, `jnats` wiring), `nats-streaming/` (STAN queues, configs, README defaults)
