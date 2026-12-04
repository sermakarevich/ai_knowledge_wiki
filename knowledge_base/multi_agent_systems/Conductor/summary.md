# Technical Analysis: conductor-oss/conductor

**Repository:** https://github.com/conductor-oss/conductor
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Conductor solves durable execution of distributed workflows: multi-step processes over microservices, human approvals, events, timers, retries, and AI tool calls must survive crashes, restarts, and network failures without embedding orchestration state in worker code. Failure modes addressed are partial execution, lost callbacks, non-deterministic worker logic, uninspectable runtime branching, and unrecoverable mid-graph faults.

The repo addresses this with a server-side deterministic engine plus declarative versioned workflow graphs. The engine persists definition snapshots, workflow/task state, and queue state before advancing (`core`, `docs/architecture/durable-execution.md`). Workers are plain polyglot processes that poll, execute, and report; orchestration stays a JSON graph supporting loops, branching, fan-out, dynamic forks, sub-workflows, WAIT/event joins, retries, timeouts, rate/concurrency limits, restart/rerun/retry/pause/resume/terminate recovery, and scheduler-driven cron starts. AI orchestration (LLM tasks, MCP tool calling, vector/RAG, A2A agents, guardrails, human gates) runs as system tasks inside the same durable graph.

Primary user: backend/platform engineer operating self-hosted workflow infrastructure, plus polyglot service developers writing workers and AI engineers composing agent graphs.

## 2. High-Level Architecture

```
                    ┌──────────────┐
                    │  UI (ui/ CRA │  ui-next/ Vite+lib) │
                    └───────│──────┘
                            │  REST /api/* ─ gRPC :8090 ─ /api/scheduler
                            ▼
 ┌──────────┐   ┌─────────────────────────┐   ┌──────────────────┐
 │ Clients /│──►│ Server (Spring Boot)    │──►│ Execution core   │
 │ Workers  │◄──│ rest + grpc-server +    │   │ DeciderService + │
 │ (7 SDKs) │   │ scheduler + ai/agentspan│   │ TaskMappers +    │
 └──────────┘   └────────────│────────────┘   │ SystemTask workers│
                             │                └────────┬─────────┘
                             ▼                         │
              ┌──────────────────────────┐              ▼
              │ Event queues (pluggable) │◄── ObservableQueue providers:
              │ conductor/amqp/sqs/kafka │    amqp / sqs / kafka / nats /
              │ /nats/jsm/nats_stream    │    jsm / nats_stream
              └────────────│─────────────┘
                           ▼
        ┌──────────────────────────────────────┐
        │ Persistence (one backend selected)     │
        │ Redis / Postgres / MySQL / Cassandra /│
        │ SQLite + Index (ES7/ES8/OS2/OS3/pg/   │
        │ sqlite/memory/noop) + Payload/File    │
        │ (S3/Azure/GCS/Postgres/local)        │
        └──────────────────────────────────────┘
```

Data-flow narrative:

1. Definition registration: workflow/task definitions (canonical JSON, SDK output == API JSON) are validated and stored via `MetadataService` onto `MetadataDAO` (`core/src/main/java/com/netflix/conductor/dao/MetadataDAO.java:15296`), with JSON-Schema validation against `schemas/WorkflowDef.json`, `schemas/TaskDef.json`.
2. Execution start: `WorkflowService`/`WorkflowExecutor` creates a workflow record through `ExecutionDAO` (`core/src/main/java/com/netflix/conductor/dao/ExecutionDAO.java:14819`) via `ExecutionDAOFacade` (`core/src/main/java/com/netflix/conductor/core/dal/ExecutionDAOFacade.java:1698`); input over threshold is externalized by `ExternalPayloadStorageUtils` (`core/src/main/java/com/netflix/conductor/core/utils/ExternalPayloadStorageUtils.java:13799`).
3. Decide-map-enqueue: `DeciderService.decide(workflow)` (`core/src/main/java/com/netflix/conductor/core/execution/DeciderService.java:4555`) evaluates state against the blueprint; `TaskMapper.getMappedTasks(TaskMapperContext)` (`core/src/main/java/com/netflix/conductor/core/execution/mapper/TaskMapper.java:8153`) emits executable `TaskModel`s; tasks land in `QueueDAO` (`core/src/main/java/com/netflix/conductor/dao/QueueDAO.java:15491`) under names from `QueueUtils.getQueueName` (`core/src/main/java/com/netflix/conductor/core/utils/QueueUtils.java:14422`).
4. Poll-execute-report: external workers poll `/api/tasks/poll/{tasktype}` or gRPC `TaskService.Poll` (`grpc/src/main/proto/grpc/task_service.proto:748`); async system tasks run in `AsyncSystemTaskExecutor.execute` (`core/src/main/java/com/netflix/conductor/core/execution/AsyncSystemTaskExecutor.java:4334`) fed by `SystemTaskWorker` (`core/src/main/java/com/netflix/conductor/core/execution/tasks/SystemTaskWorker.java:11217`); results return via task-update endpoints.
5. Event/schedule ingress: `DefaultEventProcessor.handle` (`core/src/main/java/com/netflix/conductor/core/events/DefaultEventProcessor.java:2312`) and `SimpleActionProcessor.execute` (`core/src/main/java/com/netflix/conductor/core/events/SimpleActionProcessor.java:3125`) fire `start_workflow`/`complete_task`/`fail_task`/`start_agent` from queue messages; `SchedulerService` polls `conductor_system_scheduler` queues and starts cron runs (`scheduler/core/src/main/java/io/orkes/conductor/scheduler/service/SchedulerService.java:3035`).
6. Index-observe-recover: `IndexDAO` (`core/src/main/java/com/netflix/conductor/dao/IndexDAO.java:15043`) implementations (ES7/ES8/OS2/OS3/Postgres/SQLite/noop) index for search; listeners (`TaskStatusListener`, `WorkflowStatusListener`) fan out webhooks/archive/queue/Kafka; operators inspect then restart/rerun/retry/pause/resume/terminate.

Persistent state lives in the selected execution backend (Redis key families / Postgres tables / MySQL tables / Cassandra tables+keyspace / SQLite file), the selected index backend (ES/OS/pg/sqlite), queue tables/keys, external payload/file stores, and scheduler tables (`scheduler`, `scheduler_execution`, `scheduler_next_run`) or Redis/TTL equivalents.

## 3. The Workflow Definition and Execution

Representation: canonical JSON is the runtime form; SDK builders serialize to the same JSON accepted by `/api/metadata/*` and rendered by the UIs. `StartWorkflowRequest` can also carry an inline `workflowDef` (`docs/architecture/json-native.md`). A definition snapshot is frozen at start for replay determinism. State machine per task: `SCHEDULED → IN_PROGRESS → COMPLETED/FAILED/TIMED_OUT/CANCELED`, with `FAILED_WITH_TERMINAL_ERROR`, `COMPLETED_WITH_ERRORS`, and `FAILED/TIMED_OUT → SCHEDULED` on retry.

Named kinds/types (`common`, `TaskType` at `04-awssqs-event-queue-and-azureblob-storage-and-cas.md:9052-9128`):

- Control: `SIMPLE`, `DYNAMIC`, `FORK_JOIN`, `FORK_JOIN_DYNAMIC`, `DECISION`, `SWITCH`, `JOIN`, `DO_WHILE`, `SUB_WORKFLOW`, `START_WORKFLOW`, `EXCLUSIVE_JOIN`, `TERMINATE`, `NOOP`, `SET_VARIABLE`, `WAIT`, `HUMAN`, `USER_DEFINED`
- Side-effect/system: `HTTP`, `INLINE`, `LAMBDA`, `KAFKA_PUBLISH`, `JSON_JQ_TRANSFORM`, `EVENT`
- AI/agent: `LLM_TEXT_COMPLETE`, `LLM_CHAT_COMPLETE`, `LLM_INDEX_TEXT`, `LLM_SEARCH_INDEX`, `LLM_GENERATE_EMBEDDINGS`, `LLM_STORE_EMBEDDINGS`, `LLM_GET_EMBEDDINGS`, `LIST_MCP_TOOLS`, `CALL_MCP_TOOL`, `AGENT`, `GET_AGENT_CARD`, `CANCEL_AGENT`, `PULL_WORKFLOW_MESSAGES`
- Media/vector: `GENERATE_IMAGE`, `GENERATE_AUDIO`, `GENERATE_VIDEO`, `LLM_STORE_EMBEDDINGS`, `LLM_SEARCH_EMBEDDINGS`, `LLM_GET_EMBEDDINGS`, `GENERATE_PDF`

Each task node carries `name`, `taskReferenceName`, `type`, `inputParameters` (with `${...}`/JSONPath bindings resolved by `ParametersUtils` at `core/src/main/java/com/netflix/conductor/core/utils/ParametersUtils.java:14159`), plus type-specific keys: `dynamicTaskNameParam` for `DYNAMIC`; `dynamicForkTasksParam`/`dynamicForkTasksInputParamName` for `FORK_JOIN_DYNAMIC`; `loopCondition`/`loopOver` for `DO_WHILE`; `evaluatorType`/`expression`/`decisionCases` for `SWITCH`; `mcpServer`/`method`/`arguments` for MCP; `llmProvider`/`model`/`messages`/`jsonOutput` for `LLM_CHAT_COMPLETE`; `uri`/`method`/`headers`/`body` for `HTTP`; `queryExpression` for `JSON_JQ_TRANSFORM`; `topic`/`bootStrapServers`/`value`/`key` for `KAFKA_PUBLISH`.

Key queries (search-expression language, hand-rolled parser in each index backend, e.g. `es8-persistence/.../dao/query/parser/Expression`, `os-persistence-v2/.../query/parser/NameValue.java:1819-1861`):

- Verbatim shape: `scheduleName IN (val1,val2) AND state IN (POLLED,EXECUTED) AND scheduledTime>12345 AND workflowName=my-wf AND executionId=abc-123` (`scheduler/core/.../dao/archive/SchedulerSearchQuery.java:1456`)
- Operators: `= != < > IN BETWEEN IS STARTS_WITH` with `AND`/`OR`; `*` maps to wildcard/`LIKE`, `classifier=workflow` is widened to include legacy NULL rows. `PostgresIndexQueryBuilder` maps fragments to `= ANY(?)`, `@@ to_tsquery(?)`, `@> ?::JSONB`, `LIKE ?`, `LIMIT ? OFFSET ?` (`postgres-persistence/src/main/java/com/netflix/conductor/postgres/util/PostgresIndexQueryBuilder.java:3387-3710`).

## 4. LLM / External Service Integration

Providers: the `ai` module implements 13 LLM providers (OpenAI, Anthropic, Google Gemini, Azure OpenAI, AWS Bedrock, Mistral, Cohere, Grok, Perplexity, HuggingFace, Ollama, LiteLLM, Stability AI) plus 3 vector-database providers (PostgreSQL pgvector, Pinecone, MongoDB Atlas), MCP tool calling, A2A agent transport, PDF rendering, and JDBC/document access (`ai/README.md:86-101`, `ai/README.md:103-111`, `ai/README.md:114-131`). `agentspan` adds compiler/normalizer/runtime layers mapping agent definitions (Google ADK, LangGraph, OpenAI, Vercel AI, Claude SDK, LangChain via `NormalizerRegistry`) into Conductor workflow tasks, and exposes agents over A2A JSON-RPC (`A2AAgentServerResource.java:15-26`).

Required vs optional calls: no LLM call is required to run the engine. LLM/media/vector/MCP/A2A calls occur only when a workflow contains the corresponding task types (`LLM_CHAT_COMPLETE`, `LLM_TEXT_COMPLETE`, `LLM_GENERATE_EMBEDDINGS`, `LLM_INDEX_TEXT`/`LLM_STORE_EMBEDDINGS`/`LLM_SEARCH_INDEX`/`LLM_SEARCH_EMBEDDINGS`/`LLM_GET_EMBEDDINGS`, `GENERATE_IMAGE`/`GENERATE_AUDIO`/`GENERATE_VIDEO`, `GENERATE_PDF`, `LIST_MCP_TOOLS`/`CALL_MCP_TOOL`, `AGENT`/`GET_AGENT_CARD`/`CANCEL_AGENT`). Deterministic CI avoids paid calls via `conductor.ai.enable-llm-mocks=true` with `conductor.ai.recordings-directory` playback fixtures (request-content matched; unmatched requests fail non-retryably) and guardrail-rejection verification in `check-playback`.

Env vars / flags:

| Var / property | Purpose |
|---|---|
| `conductor.integrations.ai.enabled=true` | master gate for `ai` + `agentspan` bridges (`ai/src/main/java/org/conductoross/conductor/config/AIIntegrationEnabledCondition.java:24-28`) |
| `conductor.a2a.server.enabled=true` (+ `agentspan.embedded=true`) | A2A server facade (`ai/src/main/java/org/conductoross/conductor/config/A2AServerEnabledCondition.java:19-23`, `A2AAgentServerResource.java:15-26`) |
| `conductor.a2a.callback.url` | A2A push-callback base; per-task webhook `/api/a2a/callback/<taskId>` |
| `conductor.ai.enable-llm-mocks`, `conductor.ai.recordings-directory` | fixture playback for tests |
| `OPENAI_API_KEY` | gates live LLM E2E in `ui-next-integration-ci` |
| `CONDUCTOR_SECRET_GITHUB_TOKEN`, `CONDUCTOR_SECRET_HTTP_TEST_API_KEY`, `CONDUCTOR_SECRET_MCP_TEST_API_KEY=playback-test-key` | playback HTTP/MCP fixtures (`:3001`/`:3002`) |
| Provider keys (OpenAI/Anthropic/Gemini/Azure/Bedrock/etc.) | only needed when workflows actually call those providers |

## 5. The Workflow Execution Pipeline

1. Register definitions — `MetadataService.createWorkflowDef` / `registerTaskDefs` → `MetadataDAO.createWorkflowDef/createTaskDef` (`core/src/main/java/com/netflix/conductor/dao/MetadataDAO.java:15296`); schema-validated; task-def cache refreshed on write + periodic refresh.
2. Start execution — `WorkflowService.startWorkflow(name, version, correlationId, priority, input, externalInputPayloadStoragePath, taskToDomain, workflowDef)` (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/service/WorkflowServiceImpl.java:4292-4525`); builds `StartWorkflowInput` (`core/src/main/java/com/netflix/conductor/core/execution/StartWorkflowInput.java:4914`); `ExecutionDAO.createWorkflow/updateWorkflow` (`core/src/main/java/com/netflix/conductor/dao/ExecutionDAO.java:14819`).
3. Decide next steps — `DeciderService.decide(workflow)` (`core/src/main/java/com/netflix/conductor/core/execution/DeciderService.java:4607`); filters unprocessed tasks, routes new workflows through `startWorkflow`, emits `DeciderOutcome` (scheduled/updated/terminate sets).
4. Map to runnable tasks — `TaskMapper.getMappedTasks(TaskMapperContext)` (`core/src/main/java/com/netflix/conductor/core/execution/mapper/TaskMapper.java:8153`); context built by `TaskMapperContext.createTaskModel` (`core/src/main/java/com/netflix/conductor/core/execution/mapper/TaskMapperContext.java:8189`); per-type mappers e.g. `TerminateTaskMapper` (`core/src/main/java/com/netflix/conductor/core/execution/mapper/TerminateTaskMapper.java:8530`), `WaitTaskMapper` (`core/src/main/java/com/netflix/conductor/core/execution/mapper/WaitTaskMapper.java:8729`), `UserDefinedTaskMapper` (`core/src/main/java/com/netflix/conductor/core/execution/mapper/UserDefinedTaskMapper.java:8622`), `KafkaPublishTaskMapper.getMappedTasks` (`09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:2188-2219`).
5. Resolve inputs — `ParametersUtils.getTaskInput / getTaskInputV2` (`core/src/main/java/com/netflix/conductor/core/utils/ParametersUtils.java:14159`); `${workflow.secrets.*}` substituted only for inline input; oversized payloads externalized by `ExternalPayloadStorageUtils.verifyAndUpload` (`core/src/main/java/com/netflix/conductor/core/utils/ExternalPayloadStorageUtils.java:13799`).
6. Enqueue — `QueueDAO.push/pushIfNotExists` (`core/src/main/java/com/netflix/conductor/dao/QueueDAO.java:15491`); queue name from `QueueUtils.getQueueName` (`core/src/main/java/com/netflix/conductor/core/utils/QueueUtils.java:14422`); `_deciderQueue` via `Utils.DECIDER_QUEUE` (`core/src/main/java/com/netflix/conductor/core/utils/Utils.java:14585`).
7. Execute system tasks — `AsyncSystemTaskExecutor.execute(systemTask, taskId)` (`core/src/main/java/com/netflix/conductor/core/execution/AsyncSystemTaskExecutor.java:4334`); lifecycle `WorkflowSystemTask.start/execute/cancel` (`core/src/main/java/com/netflix/conductor/core/execution/tasks/WorkflowSystemTask.java:11590`); concrete `Terminate.execute` (`core/src/main/java/com/netflix/conductor/core/execution/tasks/Terminate.java:11425`), `Wait.start/cancel/execute` (`core/src/main/java/com/netflix/conductor/core/execution/tasks/Wait.java:11513`), `HttpTask.start/httpCall` (`09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:121-184`), `JsonJqTransform.start` (`09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1168-1212`), `KafkaPublishTask.start/kafkaPublish` (`09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1886-1946`); polling by `SystemTaskWorker`/`SystemTaskWorkerCoordinator` (`core/src/main/java/com/netflix/conductor/core/execution/tasks/SystemTaskWorker.java:11217`).
8. Poll/complete external tasks — workers call `TaskResource` poll/update (`/api/tasks/poll/{tasktype}`, `POST /api/tasks`) or gRPC `TaskService.Poll/BatchPoll/UpdateTask` (`grpc/src/main/proto/grpc/task_service.proto:748`); `TaskServiceImpl` caps `timeout>5000` and `size>maxSearchSize` (`grpc-server/src/main/java/com/netflix/conductor/grpc/server/service/TaskServiceImpl.java:3998-4005`).
9. Handle events — `EventQueues.getQueue` (`core/src/main/java/com/netflix/conductor/core/events/EventQueues.java:2761`) → `DefaultEventProcessor.handle/executeEvent` (`core/src/main/java/com/netflix/conductor/core/events/DefaultEventProcessor.java:2312`) → `SimpleActionProcessor.execute` (`core/src/main/java/com/netflix/conductor/core/events/SimpleActionProcessor.java:3125`); `DefaultEventQueueProcessor` completes matching `WAIT` tasks (`core/src/main/java/com/netflix/conductor/core/events/queue/DefaultEventQueueProcessor.java:3628`).
10. Sweep/reconcile/recover — `WorkflowSweeper`/`WorkflowReconciler`/`WorkflowRepairService` re-drive stuck executions; operators use `WorkflowExecutor.rerun/restart/retry/terminateWorkflow/decide` (`core/src/main/java/com/netflix/conductor/core/execution/WorkflowExecutor.java:5155`); scheduler path uses `SchedulerService.startPolling/runSchedulerMain/pollAndExecute` (`scheduler/core/src/main/java/io/orkes/conductor/scheduler/service/SchedulerService.java:3064`).
11. Index/notify/archive — `IndexDAO.indexWorkflow/indexTask` per backend; `TaskStatusListener.onTask*IfEnabled` (`core/src/main/java/com/netflix/conductor/core/listener/TaskStatusListener.java:11920`); `WorkflowStatusListener` archive/queue/Kafka/webhook/composite fan-out; `SchedulerArchivalDAO.saveExecutionRecord/searchScheduledExecutions` (`scheduler/core/.../dao/archive/SchedulerArchivalDAO.java:1418`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `core/src/main/java/com/netflix/conductor/core/execution/DeciderService.java` | ~1060 | Evaluates workflow state vs blueprint; schedules tasks or completes/fails workflow |
| `core/src/main/java/com/netflix/conductor/core/execution/mapper/TaskMapper.java` | interface | `getTaskType` + `getMappedTasks` contract for all task-type mappers |
| `core/src/main/java/com/netflix/conductor/core/execution/tasks/WorkflowSystemTask.java` | ~base | `start`/`execute`/`cancel`, `isAsync`, `getEvaluationOffset` lifecycle hooks |
| `core/src/main/java/com/netflix/conductor/core/execution/AsyncSystemTaskExecutor.java` | large | Runs async system tasks; limits, lease, secret substitution, queue ack/postpone |
| `core/src/main/java/com/netflix/conductor/core/dal/ExecutionDAOFacade.java` | 843 | Facade over execution/queue/index/rate-limit/poll DAOs with index fallback |
| `core/src/main/java/com/netflix/conductor/core/config/ConductorProperties.java` | large | `conductor.app` defaults: sweepers, locks, payload thresholds, worker pools |
| `core/src/main/java/com/netflix/conductor/core/events/SimpleActionProcessor.java` | large | `start_workflow`/`complete_task`/`fail_task`/`start_agent` event actions |
| `core/src/main/java/com/netflix/conductor/core/events/DefaultEventProcessor.java` | large | Condition evaluation, execution records, fan-out futures, ack/nack |
| `core/src/main/java/com/netflix/conductor/core/utils/ParametersUtils.java` | large | `${...}`/JSONPath input resolution, V1/V2, secret/env substitution |
| `core/src/main/java/com/netflix/conductor/dao/ExecutionDAO.java` | contract | Task/workflow/event-execution CRUD + pending/running queries |
| `core/src/main/java/com/netflix/conductor/dao/QueueDAO.java` | contract | `push/pop/pollMessages/ack/setUnackTimeout/postpone/queuesDetail` |
| `core/src/main/java/com/netflix/conductor/dao/IndexDAO.java` | contract | Sync/async index, search, counts, logs, messages, archivable scan |
| `server/src/main/java/com/netflix/conductor/Conductor.java` | ~boot | Spring Boot entry; component scan; defaults `sqlite/memory`, port 8080, `CONDUCTOR_CONFIG_FILE` override |
| `grpc/src/main/java/com/netflix/conductor/grpc/ProtoMapper.java` | ~140 | POJO↔proto conversion; `Value`/`Any`/`WorkflowTask` null-`retryCount` handling |
| `scheduler/core/src/main/java/io/orkes/conductor/scheduler/service/SchedulerService.java` | 1227 | Cron polling, jitter/burst control, execution + archival queues |
| `es8-persistence/.../dao/index/ElasticSearchRestDAOV8.java` | large | ES8 `IndexDAO`: bulk ingesters, ILM aliases, hand-rolled query parser |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| JDK (`Zulu JDK`) | `21` | Build/runtime toolchain (CI + Docker + server launchers) |
| Gradle wrapper | `gradle-8.14.3-bin.zip` | Pinned build runner |
| `com.rabbitmq:amqp-client` | `${revAmqpClient}` (deps pin `5.35.0`) | RabbitMQ event queues |
| `com.google.guava:guava` | `${revGuava}` (protogen pins `33.5.0-jre`) | Caches, collections, queue/provider caches |
| `io.reactivex:rxjava` | `${revRxJava}` | `ObservableQueue.observe()` polling streams |
| `software.amazon.awssdk:sqs` | `${revAwsSdk}` | SQS event queues |
| `org.apache.kafka:kafka-clients` | (kafka modules) | `KAFKA_PUBLISH` task + Kafka event queues |
| `io.nats:jnats` | `${revNats}` | Core NATS + JetStream queues |
| `io.nats:java-nats-streaming` | `${revStan}` | Legacy STAN (`nats_stream`) queues |
| `com.datastax.cassandra:cassandra-driver-core` | (cassandra module) | Cassandra DAO backend |
| `mysql:mysql-connector-java` | `8.0.33` | MySQL persistence |
| `org.flywaydb:flyway-mysql` / `flyway-core` | `${revFlyway}` / `11.3.1` | MySQL/SQLite migrations |
| `org.xerial:sqlite-jdbc` | `3.49.0.0` | SQLite persistence |
| `com.google.protobuf:protobuf-java` | `${revProtoBuf}` (pins `3.25.5`) | gRPC models + protogen |
| `io.grpc:grpc-protobuf/stub/xds`, `grpc-netty` | `${revGrpc}` | gRPC transport, stubs, server |
| `org.opensearch.client:opensearch-java` | `2.18.0` (v2) / `3.5.0` (v3) | OpenSearch index backends (shaded) |
| `co.elastic.clients:elasticsearch-java` | `8.19.11` (Docker `8.19.x`) | ES8 index backend |
| `redis.clients:jedis` | `6.0.0` (`revJedis`; concurrency-limit pins `3.6.0`) | Redis DAOs, queues, locks |
| `org.redisson:redisson` | `${revRedisson}` | Redis distributed lock |
| `com.google.cloud:google-cloud-storage` | `2.36.1` | GCS file storage |
| `net.thisptr:jackson-jq` | `${revJq}` | `JSON_JQ_TRANSFORM` task |
| `com.github.ben-manes.caffeine:caffeine` | (managed) | JQ query cache, queue cache, schema cache, local lock |
| `org.apache.httpcomponents.client5:httpclient5` | `${revApacheHttpComponentsClient5}` | `HttpTask` RestTemplate transport |
| Node.js / pnpm | `Node 18+` (README quickstart `v16+`), `pnpm 10.32.0`, `Node 22` (ui-next CI) | UI builds; `ui-next` dev `:1234` |

## 8. CLI / Usage Surface

Entry points: `conductor` CLI (`npm install -g @conductor-oss/conductor-cli`), Docker images (`conductoross/conductor:next`, `:latest`, versioned; deprecated `conductor-standalone:3.15.0`), `server` Spring Boot JAR (`conductor-server.jar` / `*-boot.jar`), gRPC server (port 8090), UIs (`ui/` `:5000`, `ui-next/` `:1234` dev, `:8080` served), scheduler REST (`/api/scheduler`), 7 external SDKs.

| Command | Effect |
|---|---|
| `conductor server start [latest]` | Boots server with built-in `ui-next`; `latest` refreshes `~/.conductor-cli/conductor-server-latest.jar` |
| `conductor workflow create workflow.json` | Registers workflow (second identical create errors; use `update`) |
| `conductor workflow start -w hello_workflow --sync` | Starts workflow synchronously |
| `docker run -p 5000:5000 -p 8080:8080 conductoross/conductor:next` | UI `:5000` + API `:8080` default stack |
| `./gradlew build` / `cd server; ../gradlew bootRun` | From-source build / local server |
| `./gradlew :conductor-server:bootJar -PindexingBackend=elasticsearch8` (`es8` accepted) | Selects ES8 index backend at build time |
| `RUN_E2E=true SERVER_ROOT_URI=http://localhost:6000 ./gradlew :conductor-e2e:test` | Runs Docker-backed E2E harness |
| `./e2e/run_tests*.sh` (postgres/redis-es7/es8/redis-os2/os3/mysql) | Per-backend E2E stacks |

REST surface (`rest`, `RequestMappingConstants`): `/api/admin` (config, sweep, consistency, queues), `/api/metadata` (workflow/taskdef CRUD+validate), `/api/tasks` (poll/batch-poll/update/update-v2/signal/log), `/api/workflow` + `/api/workflow/bulk` (start/get/search/pause/resume/retry/restart/terminate/skip/signal), `/api/event`, `/api/queue`, `/api/files`, `/api/environment`, `/api/secrets`, `/api/schema`, `/api/version`, `/health`+`/api/health`, `/api/scheduler/schedules`, `/api/scheduler/search/executions`. gRPC mirrors workflow/task/metadata/event services plus `HealthService.check → SERVING`.

Env-var / config tables (selected):

| Key | Default | Meaning |
|---|---|---|
| `conductor.db.type` | `sqlite` (server default; `memory` in `Conductor.run` fallback) | Execution backend: `redis_standalone/cluster/sentinel`, `postgres`, `mysql`, `cassandra`, `sqlite`, `memory` |
| `conductor.queue.type` | `sqlite`/`memory` | Queue backend when split from DB |
| `conductor.indexing.type` | `sqlite`/`memory`/`elasticsearch`/`elasticsearch8`/`opensearch2`/`opensearch3`/`postgres` | Index backend |
| `conductor.indexing.enabled` | `true` (match-if-missing) | `false` selects `NoopIndexDAO` |
| `conductor.workflow-execution-lock.type` | `noop_lock`/`local_only`/`redis`/`postgres`/`sqlite` | Distributed execution lock |
| `conductor.event-queues.{amqp,sqs,kafka,nats,jsm,nats-stream}.enabled` | per-module | Enables that `EventQueueProvider` |
| `conductor.default-event-queue.type` | `amqp/sqs/kafka/jsm/nats_stream/...` | Backend for WAIT/default `COMPLETED`/`FAILED` queues |
| `conductor.external-payload-storage.type` | `dummy/s3/azureblob/postgres` | Oversize payload store |
| `conductor.file-storage.enabled` + `.type` | `false`; `conductor/s3/azure-blob/gcs` | File API backend |
| `conductor.scheduler.enabled` | `false` (`true` in server `application.properties`) | Scheduler stack gate; cache via `conductor.scheduler.cache.enabled` |
| `conductor.grpc-server.enabled` / `.port` / `.reflectionEnabled` | unset / `8090` / `true` | gRPC server |
| `conductor.tasks.http.readTimeout` / `.connectTimeout` | `150ms` / `100ms` | `HttpTask` defaults when input timeouts null |
| `conductor.tasks.kafka-publish.requestTimeout/maxBlock/cacheSize/cacheTime` | `100ms/500ms/10/120000ms` | Producer defaults + cache |
| `CONDUCTOR_CONFIG_FILE` | unset | External properties file promoted to system properties |
| `WF_SERVER` / `VITE_WF_SERVER` | `http://localhost:8080` | Legacy/UI-Next API target |
| `TZ=America/Los_Angeles` | test JVM | Aligns SQLite `localtime` with JVM zone |

## 9. Extensibility Points

- New system task: extend `WorkflowSystemTask` (`core/src/main/java/com/netflix/conductor/core/execution/tasks/WorkflowSystemTask.java:11590`), annotate `@Component(<TASK_TYPE>)`, implement `start`/`execute`/`cancel` + `isAsync`; register mapper via `TaskMapper` (`core/src/main/java/com/netflix/conductor/core/execution/mapper/TaskMapper.java:8153`) and wire in `ConductorCoreConfiguration` (`core/src/main/java/com/netflix/conductor/core/config/ConductorCoreConfiguration.java:1027`). Examples: `HttpTask`, `JsonJqTransform`, `KafkaPublishTask`, `Wait`, `Terminate`.
- New expression evaluator: implement `Evaluator` (`GraalJSEvaluator`, `JavascriptEvaluator`, `PythonEvaluator`, `ValueParamEvaluator` in `core/.../events/`); conditions flow through `DefaultEventProcessor.executeEvent` and `ScriptEvaluator` (`core/src/main/java/com/netflix/conductor/core/events/ScriptEvaluator.java:2810`).
- New event-queue backend: implement `EventQueueProvider.getQueue/getQueueType` (`core/src/main/java/com/netflix/conductor/core/events/EventQueueProvider.java:2689`) + `ObservableQueue`; gate with `@ConditionalOnProperty("conductor.event-queues.<name>.enabled")`; default queues via `getQueues()` when `conductor.default-event-queue.type=<name>`. Reference: AMQP/SQS/Kafka/NATS/JetStream/STAN providers.
- New persistence backend: implement `ExecutionDAO` (`core/src/main/java/com/netflix/conductor/dao/ExecutionDAO.java:14819`), `MetadataDAO`, `QueueDAO`, `IndexDAO`, `RateLimitingDAO`, `ConcurrentExecutionLimitDAO`, `PollDataDAO`, `EventHandlerDAO`, scheduler `SchedulerDAO`/`SchedulerArchivalDAO`, skill/file/schema DAOs; add Flyway migrations + `@ConditionalOnProperty("conductor.db.type", ...)` configuration. Reference: Postgres/MySQL/Cassandra/Redis/SQLite modules.
- New payload/file store: implement `ExternalPayloadStorage` (`getLocation/upload/download`) or `FileStorage` (single/multipart presigned URLs); gate on `conductor.external-payload-storage.type` / `conductor.file-storage.type`. Reference: `S3PayloadStorage`/`S3FileStorage`, `AzureBlobPayloadStorage`, `GcsFileStorage`, `ConductorFileStorage`, `PostgresPayloadStorage`.
- New lock: implement `Lock` (`core/src/main/java/com/netflix/conductor/core/sync/Lock.java:13395`); see `NoopLock`, `LocalOnlyLock`, `RedisLock`, `PostgresLockDAO`.
- Listeners/sidecars: implement `TaskStatusListener` (`core/src/main/java/com/netflix/conductor/core/listener/TaskStatusListener.java:11920`) or `WorkflowStatusListener`; select via `conductor.task-status-listener.type=task_publisher` / `conductor.workflow-status-listener.type=archive|queue_publisher|kafka|composite`; factory validates required queue/topic/URL in `WorkflowStatusListenerFactory`.
- AI/agent extensions: add provider/vector-DB under `ai/` per `ai/CONTRIBUTING.md`; add compiler in `agentspan/.../runtime/` (`AgentCompiler`, `MultiAgentCompiler`, `ToolCompiler`, `GuardrailCompiler`, `GateCompiler`) or normalizer behind `NormalizerRegistry` (`GoogleADKNormalizer`, `LangGraphNormalizer`, `OpenAINormalizer`, `VercelAINormalizer`); expose via `AgentController`/`ProviderController`/`SkillController`.
- API/UI: add `*Resource` controller under `rest` with `RequestMappingConstants` path + `*Service` delegate; legacy UI hooks live in `ui/src/plugins/`, ui-next routes in `utils/constants/route.ts`.

## 10. Limitations and Gotchas

- **Removed index types fail fast instead of falling back.** `conductor.indexing.type=elasticsearch_v6` always throws `IllegalStateException` from `ElasticSearch6DeprecationConfiguration.failWithMigrationMessage`, and generic `conductor.indexing.type=opensearch` throws from `OpenSearchDeprecationConfiguration`; must migrate to `elasticsearch` (ES7), `elasticsearch8`, `opensearch2`, or `opensearch3`. There is no automatic data migration.
- **Rate limiting is not enforced on Postgres/SQLite.** `PostgresExecutionDAO.exceedsRateLimitPerFrequency` and `SqliteExecutionDAO.exceedsRateLimitPerFrequency` are documented dummies returning `false`; only Redis/Cassandra paths approximate it (Cassandra count-then-insert is non-atomic). Do not rely on per-frequency caps on those backends.
- **Cassandra poll-data DAO is intentionally unimplemented.** Every `CassandraPollDataDAO` method throws `UnsupportedOperationException` directing callers to `ExecutionDAOFacade`; poll-data reads must go through the facade.
- **HTTP task timeouts default to milliseconds-scale.** `conductor.tasks.http.readTimeout=150ms` and `connectTimeout=100ms` apply unless each task sets `Input.readTimeOut/connectionTimeOut`; slow endpoints fail unless explicitly raised.
- **SQLite tests depend on timezone alignment.** Test JVM sets `TZ=America/Los_Angeles` so SQLite `localtime` agrees with the JVM; running without it skews timestamp-sensitive index/query assertions.
- ** Proto3/gRPC nullability is lossy with a sentinel.** `ProtoMapper` maps null `WorkflowTask.retryCount` to `NO_RETRY_VALUE = -1` (`grpc/src/main/java/com/netflix/conductor/grpc/ProtoMapper.java:418-419`); unset proto `retryCount(0)` reads back as `0`, so `-1 ↔ null` round-trip logic must be preserved by hand.
- **Kafka ack is a no-op under auto-commit and queue URIs are positional.** `KafkaObservableQueue.ack()` returns empty when `enable.auto.commit=true`; subjects/groups split on `subject:queue`, so a missing `:` silently yields a null queue/group rather than an error.
- **Oversize-payload retention differs by backend.** Postgres external storage enforces `maxDataRows/maxDataDays/maxDataMonths/maxDataYears` inside DB triggers (oldest-row deletes); S3/Azure/GCS/local paths have no equivalent built-in TTL — retention must be managed externally.

## 11. How It Compares to Alternatives

- **Temporal (temporalio/temporal):** code-first durable execution with replay requiring deterministic workflow code; Conductor inverts this (deterministic engine, non-deterministic worker code allowed) and keeps the graph as inspectable JSON with polyglot poll-based workers and native MCP/LLM/A2A tasks.
- **Apache Airflow:** Python-DAG batch scheduler centered on timed ETL; Conductor is event-driven microservice/agent orchestration with per-task retries/timeouts, WAIT/event joins, sub-workflows, versioning, and multi-backend persistence plus scheduler as one ingress among events/queues/API.
- **Camunda 8 / Zeebe (BPMN):** BPMN/DMN process modeling with brokered job workers; Conductor uses JSON-native definitions, broader queue/index/payload backend matrix, and AI-agent primitives (adaptive graphs, guardrails, human gates, vector tasks) without a BPMN toolchain.
- **Prefect (or Dagster):** Pythonic dataflow orchestration with strong observability for data pipelines; Conductor targets long-lived service orchestration and agent tool loops with explicit durable state, pluggable queues/locks, and language-agnostic workers.

Positioning: Conductor fits teams needing self-hosted, backend-pluggable, JSON-inspectable durable orchestration of services and AI agents with independent scaling of servers and workers, rather than code-replay frameworks, cron-batch DAGs, BPMN suites, or Python data-pipeline runners.

## Appendix: Selected Code Snippets

1. Opt-in AI gating (`agentspan/.../runtime/config/AgentSpanAutoConfiguration.java:38-44`):

```java
@AutoConfiguration
@ConditionalOnProperty(name = "conductor.integrations.ai.enabled", havingValue = "true")
```

2. Queue/cache key namespacing (`redis-persistence`, `BaseDynoDAO.nsKey` at `13-redis-configuration-and-redis-lock-and-redis-per.md:6607-6625`):

```java
nsKey(String... nsValues) = [workflowNamespacePrefix "."] [stack "."] [domain "."] nsValues... (joined ".")
```

3. Postgres advisory rate-limit gap (`postgres-persistence/src/main/java/com/netflix/conductor/postgres/dao/PostgresExecutionDAO.java:1732-2058`, behavior note):

```java
// exceedsRateLimitPerFrequency is a documented dummy returning false
// ("not for Postgres backed Conductor")
```

4. Scheduler DAO contracts (`scheduler/core/.../dao/scheduler/SchedulerDAO.java:1863`, `scheduler/core/.../dao/archive/SchedulerArchivalDAO.java:1418`):

```java
public interface SchedulerDAO {
    void updateSchedule(WorkflowScheduleModel workflowSchedule);
    void saveExecutionRecord(WorkflowScheduleExecutionModel executionModel);
    WorkflowScheduleExecutionModel readExecutionRecord(String executionId);
    void removeExecutionRecord(String executionId);
    WorkflowScheduleModel findScheduleByName(String name);
    List<WorkflowScheduleModel> findAllSchedules(String workflowName);
    void deleteWorkflowSchedule(String name);
    List<String> getPendingExecutionRecordIds();
    List<WorkflowScheduleModel> getAllSchedules();
    Map<String, WorkflowScheduleModel> findAllByNames(Set<String> workflowScheduleNames);
    long getNextRunTimeInEpoch(String scheduleName);
    void setNextRunTimeInEpoch(String name, long toEpochMilli);
    SearchResult<WorkflowScheduleModel> searchSchedules(String workflowName, String scheduleName,
        Boolean paused, String freeText, int start, int size, List<String> sortOptions);
}
```
