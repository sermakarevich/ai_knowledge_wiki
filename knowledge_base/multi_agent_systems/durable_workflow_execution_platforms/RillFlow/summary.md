# Technical Analysis: weibocom/rill-flow

**Repository:** https://github.com/weibocom/rill-flow
**Version analyzed:** 0.1.21-SNAPSHOT
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Rill Flow is a distributed workflow orchestration service for heterogeneous systems: it parses YAML/JSON flow descriptors into validated DAGs and schedules their tasks against external HTTP executors, LLM services, and sub-flows. The problem space is high-throughput task orchestration (claimed tens of millions of tasks/day, <100ms dispatch latency) with visual editing, plugin dispatch, and cloud-native deployment (01-overview.md:9-15). The repo addresses it with a Java Spring backend (DAG engine + orchestration service + WAR entrypoint), Redis/MySQL persistence, FastAPI/Spring sample executors, a Vue3 DAG editor (flow-graph) and admin console (rill-flow-ui), event triggers (Kafka/cron), and PF4J LLM plugins. The primary user is a platform/backend engineer who defines flows in YAML, registers them via HTTP, and operates executions through the admin console.

## 2. High-Level Architecture

```
 rill-flow-ui (Vue3/vben) ──► rill-flow-web WAR (/flow REST) ──► rill-flow-service (facades/dispatchers)
         │                             │                                    │
         │ qiankun props               │ FlowParams                           ▼
         ▼                             ▼                      olympicene DAG engine (rill-flow-dag)
 flow-graph (Vue3/X6 editor) ──► descriptor YAML ──► Redis (runtime) + MySQL (templates)
                                                                      │
                                                                      ▼
                                              HTTP executors / LLM plugins / sub-flows
                                                                      │
                                                                      ▼
                                              callback /finish.json ► traversal ► archive (Pika/long-term)
```

1. Operator draws a DAG in flow-graph or imports YAML; rill-flow-ui registers it via `POST /flow/bg/manage/descriptor/add_descriptor.json` (descriptor versioned in Redis as business → feature → alias → zset-of-md5).
2. Client submits with `POST /flow/submit.json?descriptor_id=...`; `OlympiceneFacade.submit` builds a size-checked context, generates an execution ID, runs `DAGSubmitChecker` gates, and calls `olympicene.submit`.
3. The traversal layer (`DAGTraversal`/`DAGOperations`) computes ready-to-run tasks via `DAGWalkHelper.getReadyToRunTasks`, marks them READY, and dispatches each through `FunctionTaskDispatcher` by protocol (`function/http/https/rillflow/resource/resourceRef`).
4. Function tasks are invoked as HTTP calls carrying `X-Mode`/`X-Callback-Url` headers; sync tasks return results inline, async tasks complete later via POST to `/flow/finish.json` or `/flow/trigger.json`.
5. Completion events flow through `OlympiceneCallback.onEvent`, which archives DAG info plus context to long-term storage and POSTs the configured completion callback on `DAG_SUCCEED`/`DAG_FAILED`.

Persistent state lives in Redis (runtime DAG info/context/descriptors, trigger registrations, traffic counters) with a Pika-backed swap fallback and long-term archive, plus MySQL `rill_flow.task_template` for reusable task templates.

## 3. The DAG and Task Graph

The central concept is the versioned DAG descriptor executed as a runtime `TaskInfo` graph. Statically, `DAG` carries `workspace`, `dagName`, `version`, `type` (`flow`/`resource`), `timeline`, `tasks`, `resources`, `callbackConfig`, `defaultContext`, `commonMapping`, `inputSchema`, `output`, `endTaskName` (rill-flow-dag/olympicene-core/.../model/dag/DAG.java:1100). Its `@JsonCreator` maps `timer` to `timeline`, `callback`/`callback_config`/`callbackConfig` to `callbackConfig`, and falls back `workspace <- namespace`, `dagName <- service`:

```java
this.workspace = StringUtils.isBlank(workspace) ? namespace : workspace;
this.dagName = StringUtils.isBlank(dagName) ? service : dagName;
```

Named kinds: `DAGStatus` values `not_started`, `running`, `key_succeed`, `succeed`, `failed` with `isCompleted()` as `ordinal() >= SUCCEED.ordinal()` (09-rill-flow-dag.md:1497); `DAGType` `flow`, `resource`; `TaskCategory` `function`(0), `choice`(1), `foreach`(1), `suspense`(2), `pass`(2), `return`(2), `switch`(2) where type 0 is compute, 1 spawns sub-tasks, 2 is ordering control (09-rill-flow-dag.md:2546); runtime `TaskStatus` `NOT_STARTED`, `READY`, `RUNNING`, `STASHED`, `KEY_SUCCEED`, `SUCCEED`, `FAILED`, `SKIPPED` (rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/task/TaskStatus.java:1355-1408); `FunctionPattern` `task_async`, `task_scheduler`, `task_sync`, `flow_async`, `flow_sync` (rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/task/FunctionPattern.java:862-868); `TaskInputOutputType` `BLOCK("block")` default, `STREAM("stream")` only on case-insensitive match (rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/task/TaskInputOutputType.java:1216-1228).

Key queries: `DAGWalkHelper.getReadyToRunTasks` (block-input `NOT_STARTED` tasks run only when all dependencies succeed/are skipped; stream-input tasks run when any dependency is ready) (09-rill-flow-dag.md:568); `DAGWalkHelper.calculateDAGStatus` (`RUNNING` while runnable/running exist, `FAILED` on any failure, `SUCCEED` when all succeed/are skipped, `KEY_SUCCEED` for key-path early completion) (09-rill-flow-dag.md:708); scheduling heart verbatim:

```java
public Set<TaskInfo> getReadyToRunTasks(Collection<TaskInfo> taskInfos) {
    boolean isKeyMode = isKeyMode(taskInfos);
    Set<TaskInfo> readyToRunTasks = getReadyToRunBlockInputTasks(taskInfos, isKeyMode);
    addReadyToRunStreamInputTasks(taskInfos, readyToRunTasks, isKeyMode);
    return readyToRunTasks;
}
```

## 4. LLM / External Service Integration

LLM calls are optional, provided by two PF4J `DispatcherExtension` plugins selected by task `resourceName` scheme. `AliyunAiDispatcherExtension` (`getName() == "aliyun_ai"`, rill-flow-plugins/aliyun-ai-plugin/src/main/java/com/rill/plugin/dispatcher/AliyunAiDispatcherExtension.java:156-197) requires non-empty `input` with `apikey`, defaults `model` to `Conversation.Models.QWEN_PLUS`, builds the prompt from body keys `message`/`message_prefix`/`message_suffix`, and calls DashScope `Generation` with `GenerationParam(model, prompt, apiKey)`. `ChatGPTDispatcherExtension` (`getName() == "chatgpt"`, rill-flow-plugins/chatgpt-plugin/src/main/java/com/rill/plugin/dispatcher/ChatGPTDispatcherExtension.java:412-454) POSTs `https://api.openai.com/v1/chat/completions` with `Authorization: Bearer <apikey>`, input keys `apikey` (required), `model` (default `gpt-3.5-turbo`), `prompt`/`prompt_prefix`/`prompt_suffix` from `HttpUtil.functionRequestParams(dispatchInfo)` body; `TASK_ASYNC` pattern submits to `ThreadPoolHolder` pool, returns `{"result": {"err_msg": "success"}}`, then POSTs `result_type`/`result` JSON to the `X-Callback-Url` header. Non-LLM external calls are the required path: every `function`/`http` task is dispatched as an HTTP request to the executor URL in `resourceName`, with sync (`task_sync`) versus async (`task_async`/`task_scheduler` + `X-Callback-Url`) selected per task. No environment variables are required for the plugins themselves; API keys arrive per-task in `input` (`apikey`). Tracing is env-gated: `RILL_FLOW_TRACE_ENDPOINT` enables the OpenTelemetry javaagent (`OTEL_EXPORTER_OTLP_ENDPOINT`, `OTEL_SERVICE_NAME=rill-flow`) (docker/setenv.sh:3).

## 5. The Submit-Traverse-Dispatch-Finish Pipeline

1. `FlowController.submit.json` (`rill-flow-web/.../controller/FlowController.java:1457-1472`): reads `descriptor_id`, optional `callback`/`resource_check`, body `data`; builds context via `dagContextInitializer.newSubmitContextBuilder(businessId).withData(data).withIdentity(descriptorId)`; delegates to `olympiceneFacade.submit`.
2. `DAGStringParser.parse` (`rill-flow-dag/.../parser/DAGStringParser.java:3451`): rejects empty text with `DAG_DESCRIPTOR_EMPTY`, deserializes UTF-8 bytes to `DAG.class` via `YAMLMapper`/`ObjectMapperFactory`, then runs only validators whose `match(dag)` passes, throwing `DAG_TYPE_INVALID` when none match.
3. `FlowDAGValidator.validate` (`rill-flow-dag/.../validation/FlowDAGValidator.java:3876`): enforces non-empty task list, nesting depth against `SystemConfig.getTaskMaxDepth()`, alphanumeric unique names (`^[a-zA-Z0-9]+$`, ≤100 chars), acyclic `next` routes (`circle found: ...` / `TASK_NEXT_INVALID`), `reference` entries against `commonMapping`, and choice/foreach-only sub-tasks.
4. `OlympiceneFacade.submit` (`rill-flow-service/.../facade/OlympiceneFacade.java:3025-3281`): resolves the DAG via `dagDescriptorService.getDAG`, generates the execution ID via `ExecutionIdUtil`, runs `dagSubmitChecker.check` (storage-usage → resource-status → traffic → flow health), attaches optional `CallbackConfig`, puts `flow_execution_id` into context, calls `olympicene.submit(..., DAGSettings.DEFAULT, ...)`, returns `execution_id`.
5. `DAGTraversal.submitTraversal` + `DAGOperations.runTasks` (`rill-flow-dag/.../traversal/DAGTraversal.java:9609`, `rill-flow-dag/.../traversal/DAGOperations.java:9387`): executes on `traversalExecutor`, chains `TRAVERSAL_CUSTOMIZED_PLUGINS`, locks via `lockAndRun(buildDagInfoLockName(executionId), ...)`; wraps each task in `ExecutionRunnable` on `runnerExecutor`, routes through `selectRunner(taskInfo)` plus `TASK_RUN_CUSTOMIZED_PLUGINS`; completed tasks trigger `submitTraversal` plus task callback, `RUNNING` registers timeout, `READY + needRetry` re-runs delayed, non-empty `subTaskInfosAndContext` fans out per group.
6. `FunctionTaskDispatcher.dispatch` (`rill-flow-service/.../dispatcher/FunctionTaskDispatcher.java:2215-2222`): requires a `FunctionTask` with `resourceName`/`resource`, appends headers via `AuthHeaderGenerator`, fills `parameters` defaults, routes by `new Resource(name, protocol)` scheme through `protocolDispatcherMap` (`function`, `http`, `https`, `rillflow`, `resource`, `resourceRef`); sub-flow (`rillflow://biz:dag`) resolves via `dagDescriptorService.getDAG` and submits with `ignoreExist=false`.
7. `OlympiceneFacade.finish` / `FlowController.finish.json` (`rill-flow-service/.../facade/OlympiceneFacade.java:3025-3281`, `rill-flow-web/.../controller/FlowController.java:1475-1493`): maps `result_type == SUCCESS` to `SUCCEED` else `FAILED`, calls `olympicene.finish`; suspense-category triggers route to `wakeup` instead.
8. `OlympiceneCallback.onEvent` (`rill-flow-service/.../component/OlympiceneCallback.java:625-640`): runs async on `callbackExecutor`; always `monitorLog`; only for `DAG_SUCCEED`/`DAG_FAILED` calls `longTermStorage.storeDAGInfoAndContext` plus `flowCompletedCallback` (builds `HttpParameter` from `CallbackConfig.inputMappings`, adds `execution_id`/`dag_status`/`error_info`, retries twice when `ENABLE_FUNCTION_DISPATCH_RET_CHECK` is on, else once).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `rill-flow-dag/olympicene-traversal/.../traversal/DAGTraversal.java` | ~150 | Traversal loop: lock, ancestor/nested routing, READY/STASHED marking, dispatch |
| `rill-flow-dag/olympicene-traversal/.../traversal/DAGOperations.java` | ~180 | Retry wrapper, `runTasks` fan-out, `submitDAG`/`finishDAG`, callback invocation |
| `rill-flow-dag/olympicene-core/.../helper/DAGWalkHelper.java` | ~230 | Ready-task computation, DAG status derivation, route/name parsing |
| `rill-flow-dag/olympicene-ddl/.../parser/DAGStringParser.java` | ~60 | Descriptor text → DAG deserialization + validator selection |
| `rill-flow-service/.../facade/OlympiceneFacade.java` | ~250 | Submit/finish/wakeup/redo/degrade entry path with checker gates |
| `rill-flow-service/.../dispatcher/FunctionTaskDispatcher.java` | ~100 | Protocol fan-out map and scheme routing for function tasks |
| `rill-flow-service/.../component/OlympiceneCallback.java` | ~140 | Async completion handler: monitoring, archiving, completion POST |
| `rill-flow-service/.../storage/RuntimeStorage.java` | ~260 | Two-tier runtime store: Redis front with locked Pika swap fallback |
| `rill-flow-service/.../service/DAGDescriptorService.java` | ~190 | Descriptor versioning, gray/AB routing via Aviator expressions |
| `rill-flow-web/.../controller/FlowController.java` | ~180 | `/flow` REST: submit/finish/trigger/wakeup/redo/multi_redo |
| `rill-flow-web/.../configuration/OlympiceneConfiguration.java` | ~130 | Spring wiring of executors, storage, callback, dispatchers |
| `rill-flow-interfaces/.../model/task/TaskInfo.java` | ~130 | Runtime graph node with update/merge and cycle-checked clone |
| `rill-flow-trigger/.../triggers/KafkaTrigger.java` | ~160 | Kafka-consumer trigger: consume loop → facade submit per record |
| `rill-flow-trigger/.../triggers/ScheduleTrigger.java` | ~130 | Cron trigger on `ThreadPoolTaskScheduler` with Redis persistence |
| `rill-flow-plugins/*/dispatcher/*DispatcherExtension.java` | ~90 each | PF4J LLM dispatchers (Aliyun DashScope, OpenAI chat-completions) |
| `flow-graph/src/models/X6FlowGraph.ts` | ~310 | Visual editor domain model: nodes/edges, serialization to YAML |
| `docker/docker-compose.yml` | ~55 | Six-service local stack (app, Redis, Jaeger, UI, executor, MySQL) |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `org.springframework.boot:spring-boot-starter-web` | managed (parent) | REST controllers and web wiring (required) |
| `redis.clients:jedis` | `4.4.3` (web) | Redis runtime storage client (required) |
| `com.mysql:mysql-connector-java` | managed | MySQL task-template persistence (required) |
| `org.mybatis:mybatis` / `mybatis-spring` | managed | Template DAO SQL mapping (required) |
| `com.alibaba:fastjson` | managed | JSON body/context handling (required) |
| `com.fasterxml.jackson.core:jackson-databind` | managed | DAG JSON/YAML (de)serialization (required) |
| `com.fasterxml.jackson.dataformat:jackson-dataformat-yaml` | managed | YAML descriptor parsing (required) |
| `org.pf4j:pf4j` | `3.10.0` (provided) | Plugin loading for LLM dispatchers (required) |
| `org.apache.httpcomponents:httpclient` | `4.5.14` (test/pinned) | Outbound executor HTTP calls (required) |
| `com.squareup.okhttp3:okhttp` | managed | RestTemplate transport via factory bean (required) |
| `com.googlecode.aviator:aviator` | managed | Gray/AB rules, transform and progress expressions (required) |
| `com.netflix.hystrix:hystrix-core` | managed | Failure isolation hooks (required) |
| `io.micrometer:micrometer-registry-prometheus` | managed | Metrics export (required) |
| `org.springframework.kafka:spring-kafka` | managed | Kafka trigger consumer (optional, trigger only) |
| `com.aliyun:darabonba` / `dashscope-sdk-java` | `2.7.0` (aliyun plugin) | Aliyun DashScope generation calls (optional) |
| `vue` | `^3.3.4` (flow-graph, rill-flow-ui) | Frontend framework (build-time) |
| `@antv/x6` | `^1.31.0` (flow-graph) | Graph editing engine (build-time) |
| `qiankun` | `^2.10.16` (frontends) | Micro-frontend embedding (build-time) |
| `fastapi` (Python executors) | `==0.100.0` | Sample executor HTTP services (samples only) |
| `uvicorn` (Python executors) | `==0.22.0` | Sample executor server (samples only) |

## 8. CLI / Usage Surface

Entry points: Docker Compose stack (`docker/docker-compose.yml`), WAR `WebStarter.main` (`rill-flow-web/.../WebStarter.java:756-764`), Vue frontends (`pnpm serve` / `pnpm build:prod`), sample executors (`uvicorn main:app --host 0.0.0.0 --port 8000`).

| Command | Purpose |
|---|---|
| `cd rill-flow/docker; docker-compose up -d` | Start full stack (or `docker compose` on V2) |
| `docker-compose ps` | Verify six containers (mysql, cache, jaeger, rill-flow, sample-executor, ui) |
| `mvn test` | Run internal unit tests |
| `mvn verify -pl rill-flow-test -DskipITs=false -Dapi.url=http://localhost:8080` | Run live API integration tests |
| `mvn -B clean javadoc:javadoc verify org.sonarsource.scanner.maven:sonar-maven-plugin:sonar -P coverage` | Build with Sonar analysis |
| `POST /flow/bg/manage/descriptor/add_descriptor.json?business_id=&feature_name=&alias=` (`text/plain` YAML) | Register a flow descriptor |
| `POST /flow/submit.json?descriptor_id=biz:feature` (`application/json` input) | Start an execution, returns `execution_id` |
| `GET /flow/get.json?execution_id=` | Poll execution (`dag_status` `SUCCEED`/`FAILED`) |
| `POST /flow/finish.json?execution_id=&task_name=` | Deliver async task result |
| `POST /flow/trigger/add_trigger.json?type=&descriptor_id=` | Register Kafka/cron trigger |

| Env var | Default | Effect |
|---|---|---|
| `RILL_FLOW_DESCRIPTOR_REDIS_HOST` | `cache` (compose) | Descriptor Redis host |
| `RILL_FLOW_DEFAULT_REDIS_HOST` | `cache` (compose) | Runtime Redis host |
| `RILL_FLOW_TRACE_ENDPOINT` | `http://jaeger:4317` (compose) | Enables OpenTelemetry javaagent when set |
| `RILL_FLOW_CALLBACK_URL` | `http://rill-flow:8080/flow/finish.json` | Async completion target |
| `RILL_FLOW_TRACE_QUERY_HOST` | `http://jaeger:16686` | Trace UI lookup host |
| `upstream_url` (flow-let) | required, no default | Forward target for sidecar proxy |
| `VITE_FLOW_API_HOST` | `http://localhost:8080` (dev) | UI backend host |
| `VITE_FLOW_GRAPH_ENTRY` | `http://localhost:7001/flow-graph/` (dev) | Micro-app entry URL |

| Config key | Default | Effect |
|---|---|---|
| `rill_flow_descriptor_redis_host/port` | `127.0.0.1`/`6379` | Descriptor Redis endpoint |
| `rill_flow_default_redis_host/port` | `127.0.0.1`/`6379` | Runtime Redis endpoint |
| `rill.flow.server.host` | `http://127.0.0.1:8080` | Callback URL host prefix |
| `weibo.flow.runtime.submit.context.max.size` | `1048576` | Submit context size cap |
| `weibo.flow.dag.max.depth.config` | `5` (field; getter hard-returns `5`) | Max DAG nesting depth |

## 9. Extensibility Points

- New task protocol: implement `DispatcherExtension` (`rill-flow-interfaces/.../dispatcher/DispatcherExtension.java:82-96` — `handle(Resource, DispatchInfo)`, `getName()`, default `getIcon()`/`getSchema()`), package as PF4J `jar-with-dependencies` with `Plugin-Id`/`Plugin-Version` manifest entries (pattern: `rill-flow-plugins/*/pom.xml`), drop into `/usr/local/rill_flow/plugins/` for `PluginLoader` (`rill-flow-service/.../plugin/PluginLoader.java:4056-4124`) to register by name.
- New task category/runner: add a `TaskRunner` bean for the category and register its Jackson subtype in `OlympiceneConfiguration` `@PostConstruct` (`rill-flow-web/.../configuration/OlympiceneConfiguration.java:627-637`); add a `FunctionTask`-style model in `rill-flow-interfaces/.../model/task/` plus a `TaskValidator` in `ALL_TASK_VALIDATORS`.
- New executor business logic: copy `executors/fastapi/main.py` (`@app.post('/executor.json')` with `X-Mode`/`X-Callback-Url` branching) or `executors/spring-boot/.../SampleExecutor.java` (`Function<ExecutorContext, Map>` + `ExecutorWrapper`), serve on port 8000, reference via `resourceName: http://host:8000/executor.json`.
- New trigger source: implement `Trigger` (`rill-flow-trigger/.../triggers/Trigger.java:559-564` — `initTriggerTasks`, `addTriggerTask`, `cancelTriggerTask`, `getTriggerTasks`) as a `<type>_trigger` bean; it is auto-dispatched by `TriggerController` (`/flow/trigger/...`).
- Traversal/notify hooks: append to `SystemConfig.TRAVERSAL_CUSTOMIZED_PLUGINS` / `NOTIFY_CUSTOMIZED_PLUGINS` / `TASK_RUN_CUSTOMIZED_PLUGINS` / `TASK_FINISH_CUSTOMIZED_PLUGINS` / `DAG_FINISH_CUSTOMIZED_PLUGINS` (pattern: `BeanPostConfig`, `rill-flow-web/.../configuration/BeanPostConfig.java:239-369`).
- Reusable node types: add rows to MySQL `task_template` via `TaskTemplateService` (`createTaskTemplate`/`updateTaskTemplate`) or seed SQL (`docker/setup.sql:41-42`); they appear in the editor palette via `get_template_prototypes.json`.

## 10. Limitations and Gotchas

- **Auth is off by default and stubbed in the console.** `ENABLE_AUTH_RESOLVER` defaults to `false`, so `AuthUserResolver` bypasses with fixed `FlowUser(uid=127001L)` (rill-flow-impl/.../auth/AuthUserResolver.java:144-148); the UI `user/login.json` and `user/currentUser.json` return hardcoded `fakeToken1` admin JSON (18-rill-flow-web.md:956-990). Do not expose the stock stack without enabling the resolver and replacing stub auth.
- **`getFlowDAGMaxDepth()` ignores its config.** `BizDConfsImpl` injects `weibo.flow.dag.max.depth.config` (default `5`) but the getter hard-returns `5` (rill-flow-impl/.../dconfs/BizDConfsImpl.java:465-467). Raising the property has no effect; depth is effectively capped at 5 regardless of configuration.
- **Cron trigger is single-machine only.** `ScheduleTrigger.scheduleTask` carries a `fixme` noting distributed multi-machine concurrency is not handled (rill-flow-trigger/.../triggers/ScheduleTrigger.java:425-443). Running two web replicas double-fires cron-triggered flows; Kafka triggers share the same static-map and fixed-pool (default 500 threads) pressure.
- **Async callback contract is strict and unforgiving.** Executors must POST `result_type` (`SUCCESS`/`FAILED`) JSON to `X-Callback-Url` with `Content-Type: application/json`; Python `async_dispatcher` stamps `executor_response["result_type"]` unconditionally, so a non-dict executor response crashes the callback path (flow-let/fastapi/main.py:42-55). A missing or malformed callback leaves the execution stuck in `RUNNING` until timeout.
- **Frontend trigger page is a placeholder.** The `/flow-trigger/index` route renders an `ExceptionPage` with `DEVELOPING` status instead of trigger management (17-rill-flow-ui.md:46243-46268); triggers are HTTP-API only.
- **ChatGPT plugin string-builds JSON.** The request body is concatenated as `"{\"model\": \"" + model + "\", ...\"content\": \"" + prompt + "\"}]}"` (rill-flow-plugins/chatgpt-plugin/src/main/java/com/rill/plugin/dispatcher/ChatGPTDispatcherExtension.java:505-536), so prompts containing quotes or control characters produce invalid JSON; the Aliyun path has the same unescaped `message` handling.

## 11. How It Compares to Alternatives

- **Apache Airflow:** Python-DAG batch scheduler with rich operator ecosystem and cron semantics; Rill Flow instead uses YAML descriptors, sub-100ms HTTP task dispatch targets, and inline async callbacks rather than worker polling.
- **Netflix Conductor:** JSON-workflow microservice orchestrator with similar HTTP worker/callback model; Rill Flow adds visual X6 editing, gray/AB descriptor routing, and PF4J LLM plugins where Conductor relies on separate worker SDKs.
- **Temporal:** code-first durable execution with replay and strong consistency; Rill Flow is descriptor-first with Redis-hash state sharded per execution and Lua-script locking, trading determinism guarantees for simpler HTTP-executor integration.
- **Argo Workflows / Tekton:** Kubernetes-native container-step orchestration; Rill Flow targets generic HTTP executors and function services (plus K8s sidecar/proxy deployment) rather than pod-per-step execution.

Positioning: Rill Flow fits teams that need a self-hosted, low-latency HTTP-task orchestration service with a visual DAG editor and quick LLM-service wiring, and that accept Redis-centered runtime state and Java/Maven operations over code-first or Kubernetes-native alternatives.

## Appendix: Selected Code Snippets

1. Sync/async executor entry point (`executors/fastapi/main.py` pattern, 05-executors.md:88-109):

```python
@app.post('/executor.json')
async def executor_api(request: Request):
    body_raw = {}
    try:
        body_raw = await request.json()
        mode = request.headers.get("X-Mode")
        callbackUrl = request.headers.get("X-Callback-Url")
        if mode is not None and mode == "async" and callbackUrl is not None:
            # 函数异步执行
            executor.submit(async_processor, body_raw, request)
            result = {"result_type": "SUCCESS"}
            return result
        else:
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(executor, processor, body_raw, request)
            return result
    except Exception as e:
        return {"result_type": "FAILED", "error_msg": "Executor processing failed"}
```

2. PF4J dispatcher contract (`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/dispatcher/DispatcherExtension.java:82-96`):

```java
public interface DispatcherExtension extends ExtensionPoint {
    String handle(Resource resource, DispatchInfo dispatchInfo);

    String getName();

    default String getIcon() { return null; }

    default String getSchema() { return null; }
}
```

3. Minimal two-task flow descriptor (`docs/samples` greet pattern, 01-overview.md:88-114):

```yaml
version: 1.0.0
workspace: rillFlowSimple
dagName: greet
alias: release
type: flow
inputSchema: >-
  [{"required":true,"name":"Bob","type":"String"},{"required":true,"name":"Alice","type":"String"}]
tasks:
  - category: function
    name: Bob
    resourceName: http://sample-executor:8000/greet.json?user=Bob
    pattern: task_sync
    tolerance: false
    next: Alice
    inputMappings:
      - source: "$.context.Bob"
        target: "$.input.Bob"
  - category: function
    name: Alice
    resourceName: http://sample-executor:8000/greet.json?user=Alice
    pattern: task_sync
    tolerance: false
    inputMappings:
      - source: "$.context.Alice"
        target: "$.input.Alice"
```

4. Conditional tracing gate (`docker/setenv.sh:3-11`):

```sh
if [ ! -z "$RILL_FLOW_TRACE_ENDPOINT" ]; then
  export JAVA_TOOL_OPTIONS=-javaagent:/usr/local/tomcat/temp/opentelemetry-javaagent.jar
  export OTEL_EXPORTER_OTLP_ENDPOINT=$RILL_FLOW_TRACE_ENDPOINT
  export OTEL_SERVICE_NAME=rill-flow
  export OTEL_INSTRUMENTATION_MICROMETER_ENABLED=false
  export OTEL_METRICS_EXPORTER=none
  export OTEL_EXPORTER=jaeger
  export OTEL_INSTRUMENTATION_JEDIS_ENABLED=false
  export JAVA_OPTS="$JAVA_OPTS -Dotel.java.global-autoconfigure.enabled=true"
fi
```
