---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: conductor-oss/conductor

### Q1. What is Conductor's durable execution model and how do engine and workers divide responsibilities?

> [!tip]- Answer
> Conductor keeps orchestration as a versioned, inspectable graph while workers are plain polyglot code in Java, Python, Go, JavaScript, C#, Ruby, or Rust that poll, execute, and report from anywhere. Every step is persisted with configurable retries and timeouts, so crashes, restarts, and network failures are recovered via inspect-then-restart, rerun, retry, pause, resume, or terminate. The engine is deterministic so worker code does not have to be, and AI orchestration (LLM tasks, MCP tool calling, approvals, vector/RAG flows) runs inside the same governed durable graph. See [[wiki/01-overview|Overview]].

### Q2. How do the `.claude` agent, GitHub playback actions, CI gates, and the `agentspan`/`ai` modules support agent authoring and verification?

> [!tip]- Answer
> The `.claude` docs-writer agent documents workflow definitions, REST APIs, and SDK usage, while `start-playback` boots a SQLite-backed server with LLM mocks and `check-playback` validates SDK examples, passing failed workflows only when a guardrail decision with `passed == false` and `on_fail == raise` caused the failure. CI gates on Zulu JDK 21, Gradle wrapper validation, persistence-gated tests, and a 2-approval policy at 2000+ changed lines. The `ai` module provides 13 LLM and 3 vector-DB providers behind task types like `LLM_CHAT_COMPLETE` and `CALL_MCP_TOOL`, and `agentspan` exposes native agents over A2A JSON-RPC, both gated by `conductor.integrations.ai.enabled`. See [[wiki/02-agent-tooling-and-ci|Agent Tooling and CI]].

### Q3. How do RabbitMQ event queues, proto annotations, and S3 storage fit together in this macro-component?

> [!tip]- Answer
> `AMQPConnection` holds separate publisher/subscriber connections with channel pools and retry settings, while `AMQPObservableQueue` supports queue and exchange modes with queue-only ack/nack, and `AMQPSettings.fromURI()` parses `amqp_queue`/`amqp_exchange` URIs with exchange, durability, and priority params. The `annotations` module defines only `@ProtoEnum`, `@ProtoField(id)`, and `@ProtoMessage`, which `annotations-processor` scans into `<Name>.proto` files and an `AbstractProtoMapper` via Handlebars and JavaPoet. The `awss3-storage` module implements `ExternalPayloadStorage` and `FileStorage` on S3 with presigned PUT/GET URLs and `workflow/input|output/` key prefixes. See [[wiki/03-messaging-amqp-and-annotations|AMQP and Annotations]].

### Q4. What do the SQS queue, Azure Blob storage, Cassandra DAOs, and `common` module each provide?

> [!tip]- Answer
> The `sqs` event-queue provider lazily caches one `SQSObservableQueue` per URI with batch, poll, and visibility-timeout tuning, resolving queue URLs via list-or-create and adjusting visibility via receipt handles. Azure Blob provides `ExternalPayloadStorage` and `FileStorage` backends with SAS-signed URLs, gated on payload-type and file-storage flags. Cassandra implements `ExecutionDAO`/`MetadataDAO`/`EventHandlerDAO`/`RateLimitingDAO` with auto-created keyspaces, cached metadata reads, and TTL timeuuid rate-limit rows, while `CassandraPollDataDAO` is a dummy throwing `UnsupportedOperationException`. The `common` module defines the shared domain model (`Task`, `WorkflowDef`, `EventHandler`, validation, Jackson setup) and the `TaskType` enum spanning `SIMPLE`/`WAIT`/`HUMAN` through `LLM_*`, MCP, and `AGENT` types. See [[wiki/04-event-queues-and-cassandra|SQS, Azure Blob, Cassandra and common]].

### Q5. How does the core engine decide, map, execute, and persist workflow work?

> [!tip]- Answer
> `DeciderService` evaluates workflow state against the blueprint to schedule more tasks or complete/fail the workflow, while `TaskMapper.getMappedTasks` converts each `WorkflowTask` into executable models via per-type mappers like `TerminateTaskMapper` and `WaitTaskMapper`. `WorkflowSystemTask` defines the `start`/`execute`/`cancel` lifecycle with async hooks, and `SimpleActionProcessor` handles `start_workflow`, `complete_task`, `fail_task`, and `start_agent` event actions. `ExecutionDAOFacade` fronts execution, queue, index, rate-limit, concurrency-limit, and poll-data DAOs, and `ConductorProperties` centralizes sweeper, locking, payload-size, and event-queue tuning. See [[wiki/05-core-engine-and-clients|Core engine and clients]].

### Q6. What are the docs site, E2E harness, and ES6/ES7 persistence roles?

> [!tip]- Answer
> The `docs/` module is a 227-file MkDocs site whose architecture pages define durable execution (definition snapshot, workflow/task/queue state persisted before advancing, at-least-once delivery) and canonical JSON definitions with inline, `DYNAMIC`, `FORK_JOIN_DYNAMIC`, and `AGENT` modes. The `e2e` module is skipped in normal builds and runs only with `RUN_E2E=true` against a live server, covering control, task, workflow, processing, event, and metadata packages with 18 documented `@Disabled` tests. `es6-persistence` is only a deprecation stub that throws on `elasticsearch_v6` and directs migration to ES7, while `es7-persistence` is the live `IndexDAO` with async bulk indexing, a hand-rolled search parser, and checked-in mappings. See [[wiki/06-docs-e2e-and-es-persistence|Docs, E2E and ES persistence]].

### Q7. How are ES8 indexing, local/GCS file storage, and the Gradle wrapper configured?

> [!tip]- Answer
> ES8 indexing uses the `elasticsearch-java` client, selected at build time with `-PindexingBackend=elasticsearch8` and at runtime with `conductor.indexing.type=elasticsearch8` under the `ElasticSearchV8Enabled` condition, with composable templates, write aliases, ILM rollover, thread pools, and per-doc-type bulk ingesters. Structured search is a hand-rolled parser mapping `=`, `!=`, `IN`, `BETWEEN`, ranges, `STARTS_WITH`, and `IS null` to ES8 `Query` DSL with legacy classifier backfill. `ConductorFileStorage` stores under `conductor/{workflowId}/{fileId}` with HMAC URLs, atomic temp-file commits, and no multipart support, while `GcsFileStorage` signs V4 PUT/GET URLs and stubs multipart; the Gradle wrapper is pinned to `gradle-8.14.3-bin.zip`. See [[wiki/07-search-storage-and-build|ES8, file storage and build]].

### Q8. How does Conductor expose its APIs over gRPC?

> [!tip]- Answer
> The `grpc` module generates Java stubs from `.proto` files with pinned `protoc:3.25.5`, defining `EventService`, `MetadataService`, `TaskService`, `WorkflowService`, and a shared search request message. `ProtoMapper` (singleton `INSTANCE`) converts POJOs to protos with custom `Value`/`Any`/`WorkflowTask` handling including `NO_RETRY_VALUE = -1`. Blocking-stub clients (`EventClient`, `MetadataClient`, `TaskClient`, `WorkflowClient`) extend `ClientBase` over `grpc-netty`, while `grpc-server` starts a `ServerBuilder` only when `conductor.grpc-server.enabled=true`, delegating to core services and mapping misses to `Status.NOT_FOUND` with `GRPCHelper` normalizing proto3 missing values and capping poll/search sizes. See [[wiki/08-grpc-and-hooks|gRPC transport]].

### Q9. How do the HTTP and JSON-JQ system tasks call out and reshape data?

> [!tip]- Answer
> `HttpTask` reads `http_request` (falling back to raw input), fails on missing `uri`/`method`, and writes `response` as `{body, headers, statusCode, reasonPhrase}`, built per-call from a `ThreadLocal` `RestTemplateBuilder` with 150ms read and 100ms connect defaults overridable per task. `JsonJqTransform` (`JSON_JQ_TRANSFORM`) requires `queryExpression`, compiles it through a Caffeine cache of 1000 entries expiring after one hour, and emits `result` (first hit), `resultList`, and `error`. Both run as async-capable system tasks inside the durable graph with timeouts and retries. See [[wiki/09-system-tasks-and-kafka|HTTP, JSON-JQ and Kafka]].

### Q10. How do Kafka publishing and Kafka event consumption work?

> [!tip]- Answer
> `KafkaPublishTask` validates `bootStrapServers`/`topic`/`value`, serializes `value` to JSON, maps headers to `RecordHeader`, converts keys by `keySerializer`, and returns `COMPLETED` or `IN_PROGRESS` on `asyncComplete`, with producers cached in a Guava cache (size, expiry, and timeout tunables) forcing `StringSerializer`. Its mapper emits one `SCHEDULED` model copying delay, namespace, isolation-group, and rate-limit fields. The `kafka` event-queue provider (`getQueueType()="kafka"`) caches queues by URI, serves `COMPLETED`/`FAILED` default queues, polls on `pollTimeDuration` into `partition-offset` message ids with `{key, headers, payload}` JSON, and skips `ack()` when auto-commit is enabled. See [[wiki/09-system-tasks-and-kafka|HTTP, JSON-JQ and Kafka]].

### Q11. What do LLM recordings, MySQL persistence, and NATS providers contribute?

> [!tip]- Answer
> `llm-recordings` holds 94 JSON fixtures of normalized `{schemaVersion: 3, request, response}` calls covering prompts, tools (`get_weather`, `get_stock_price`, HTTP/MCP, handoffs, guardrails, swarms), where playback matches request content and unmatched requests fail non-retryably. MySQL persistence wires `DataSource` plus Flyway only when `conductor.db.type=mysql`, exposes metadata/execution/queue/file/skill/schema DAOs behind Flyway dependencies, and retries only `ER_LOCK_DEADLOCK` up to `deadlockRetryMax` across `V1`–`V11` migrations. NATS core (`nats`), JetStream (`jsm`), and legacy STAN (`nats_stream`) providers split URIs on `subject:queue`, buffer into `LinkedBlockingQueue`, poll every 100ms, and gate on per-type enabled flags with JetStream defaults like `durableName=defaultQueue` and `maxDeliver=5`. See [[wiki/10-llm-mysql-and-nats|LLM, MySQL and NATS]].

### Q12. How are OpenSearch index backends versioned and how do polyglot clients relate?

> [!tip]- Answer
> The generic `os-persistence` module is only a deprecation stub that throws `IllegalStateException` on `conductor.indexing.type=opensearch` and directs users to `opensearch2` or `opensearch3`. The v2 and v3 modules activate on `type=opensearch2`/`opensearch3` with `indexing.enabled=true`, share the `conductor.opensearch.*` namespace with legacy Elasticsearch fallback, and build shaded clients (`opensearch-java:2.18.0` over HttpClient 4 vs `3.5.0` over HttpClient 5). Each `OpenSearchRestDAO` implements `IndexDAO` with fixed doc types, `yyyyMMWW` rolling log/event/message indices, async pools with bulk flush, and a shared expression parser mapping `= != IN BETWEEN IS STARTS_WITH` with `AND`/`OR` to version-specific queries. The `polyglot-clients` module contains only a README pointing to external `conductor-sdk` repos with no implementation code. See [[wiki/11-opensearch-and-polyglot-clients|OpenSearch and polyglot clients]].

### Q13. How do Postgres storage/persistence and the Redis API abstractions work?

> [!tip]- Answer
> `postgres-external-storage` stores over-threshold payloads in `external.external_payload` (`id TEXT`, `data bytea`) keyed by generated or SHA-256-hashed names, served via `GET /api/external/postgres/{path}`, with in-database retention enforced by a trigger deleting oldest rows past count or age limits. `postgres-persistence` activates on `conductor.db.type=postgres`, runs Flyway migrations with optional notify/data sets, retries only deadlock states `40P01`/`40001` up to 3 times, and implements execution, queue (long-poll, `ZADD LT` semantics, LISTEN), and index DAOs mapping search clauses to SQL (`LIKE` for `*`, `ANY`, full-text, JSONB, `LIMIT/OFFSET`). The `redis-api` module defines the `JedisCommands` interface with a `UnifiedJedis` delegate lacking cluster commands, and `redis-concurrency-limit` tracks in-progress tasks in a Redis Set per task-def where `exceedsLimit = !isMember && size >= limit`. See [[wiki/12-postgres-and-redis-api|Postgres and Redis API]].

### Q14. How do Redis topology, locking, persistence, and the REST API fit together?

> [!tip]- Answer
> `redis-configuration` selects standalone (`JedisPooled`), cluster (`JedisCluster`), or sentinel (`JedisSentineled`) from `conductor.db.type` (or queue type), parses `host:port:rack[:password]` hosts, runs a daemon pool-monitor thread, and wraps clients in retrying proxies for `READONLY`/`MASTERDOWN`/`TRYAGAIN`/`LOADING` with 100ms sleeps. `redis-lock` uses Redisson when `workflow-execution-lock.type=redis`, namespacing ids as `LOCK_NAMESPACE.lockId` with tolerated double-release, plus a health indicator pinging by topology. `redis-persistence` builds namespaced keys in `BaseDynoDAO`, stores tasks as JSON with task-limit/in-progress/correlation/event indexes, enforces concurrency via sets/zsets with queue-head release, and rate-limits via per-task-def sorted sets with `zremrangeByScore`/`zcount`/`zadd`. The `rest` module maps `/api/admin|event|metadata|queue|tasks|workflow|...` to `*Resource` controllers with exception mappers, content negotiation, file-signature filters, and kitchensink seed fixtures. See [[wiki/13-redis-and-rest|Redis and REST]].

### Q15. How do scheduling, schemas, scripts, and server boot operate Conductor?

> [!tip]- Answer
> `SchedulerService` polls `conductor_system_scheduler` and archival queues with configurable pools and advances cron next-run pointers on each firing, behind `SchedulerDAO` (live schedules) and `SchedulerArchivalDAO` (execution history) contracts with `CachingSchedulerDAO` and `NoOpSchedulerCacheDAO` variants. The whole stack is gated on `conductor.scheduler.enabled=true` with per-backend configs and an optional cache decorator, and `SchedulerSearchQuery.parse` handles `IN`, time-comparison, and name clauses split on ` AND `. JSON Schemas in `schemas/` (Draft-07, v1.0 for Conductor 3.x) map 1:1 to `com.netflix.conductor.common.*` models, `scripts/` maintains docs/cookbook/SDK checks plus scheduler examples, and `server/` boots the Spring Boot `com.netflix.conductor.Conductor` app defaulting to SQLite in-memory on port 8080. See [[wiki/14-scheduler-server-and-schemas|Scheduler, schemas and server]].

### Q16. What does SQLite persistence cover and how are task-status events and tests harnessed?

> [!tip]- Answer
> SQLite wires all DAOs behind `conductor.db.type=sqlite` with Flyway `migration_sqlite` scripts, WAL/busy-timeout/foreign-key PRAGMAs, and a 10-attempt exponential-backoff retry template for BUSY/LOCKED codes 5/6, running every access as `TRANSACTION_SERIALIZABLE`. `SqliteExecutionDAO` dedupes via `taskKey` with a dummy rate-limit check but a real concurrency check plus queue-offset release, `SqliteIndexDAO` upserts on `update_time` with UTC text timestamps and classifier-NULL widening, and `SqliteQueueDAO` polls `queue_message` with 60s unack processing and `deliver_on`/priority ordering. The task-status listener filters `SUB_WORKFLOW` and posts notifications over HTTP through a bounded deque (default 50), while `test-harness`/`test-util` run Spock specs via `ConductorTestApp` with Redis Testcontainers and `pollAndCompleteTask` helpers. See [[wiki/15-sqlite-and-test-harness|SQLite and test harness]].

### Q17. How do the two UIs, workflow-event listeners, and top-level files deliver and operate Conductor?

> [!tip]- Answer
> Legacy `ui/` is a CRA React 18 SPA on port 5000 calling the Server API directly via `fetchWithContext` (`basename+"api/"+path`) with a `/api`-to-`WF_SERVER` proxy, routing executions, definitions, scheduler, queues, workbench, and kitchensink demos. `ui-next/` is the Vite + pnpm 10 + Node 18 successor shipping as both standalone app (`:1234`, `VITE_WF_SERVER`) and npm library with runtime `window.conductor` flags. `workflow-event-listener` fans out lifecycle events via `archive`, `queue_publisher`, `kafka`, `composite`, and webhook `workflow_publisher` types validated by `WorkflowStatusListenerFactory`. Top-level files pin versions, ship UI builds into `server` static assets, launch via `conductor_server.sh/.bat/.ps1` on JDK 21, and govern agents via `AGENTS.md`/`CLAUDE.md`. See [[wiki/16-ui-and-top-level|UI and top-level]].

### Q18. For a self-hosted team needing durable AI-agent graphs with human approvals and multi-backend persistence, would you recommend Conductor and what trade-offs decide it?

> [!tip]- Answer
> Recommend Conductor when the team needs durable versioned graphs with native LLM/MCP/A2A tasks, guardrails, human gates, and a choice of Redis, Postgres, MySQL, Cassandra, or SQLite plus ES/OpenSearch indexing behind one DAO/REST surface. The trade-offs are operational breadth (many backends, topologies, workers, scheduler, and two UIs to run and tune) versus embedding lighter orchestration in code, so choose it when crash recovery, inspectability, and polyglot workers outweigh running the full server stack. Pilot with SQLite/Postgres plus playback fixtures and E2E before committing to a production backend. See [[wiki/01-overview|Overview]].
