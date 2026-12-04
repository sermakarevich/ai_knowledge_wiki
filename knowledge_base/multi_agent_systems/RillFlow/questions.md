---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: weibocom/rill-flow

### Q1. What is Rill Flow and what are its five advertised traits with performance targets?
> [!tip]- Answer
> Rill Flow is a high-performance, scalable distributed workflow orchestration service for heterogeneous distributed systems. It targets tens of millions of tasks per day with task execution latency under 100ms, plus distributed scheduling, visual orchestration with plug-in access, cloud-native deployment, and rapid LLM integration. Local deployment is Docker-Compose based and verified via `docker-compose ps` against six expected containers. See [[wiki/01-overview|Overview]].

### Q2. What CI/CD automation lives in `.github/workflows/` and what does each workflow do?
> [!tip]- Answer
> The `.github` component holds four GitHub Actions workflows that build, analyze, test, and release the backend, UI, and Maven artifacts. `build.yml` runs SonarCloud analysis on JDK 17 with conditional sonar scanning and Codecov upload, while `deploy-run-test.yml` brings up the Docker stack and runs `mvn verify -pl rill-flow-test` against localhost. `release.yml` and `release-ui.yml` multi-arch build-push Docker images and publish versioned Java artifacts with GPG signing. See [[wiki/02-github|.github]].

### Q3. How does the `docker` component package and run the full Rill Flow stack?
> [!tip]- Answer
> The application image builds from `tomcat:9.0.58-jdk17-openjdk-slim`, clears default webapps, and deploys plugin jars plus `rill-flow-web.war` as `ROOT.war` with the OpenTelemetry agent and `TZ=Asia/Shanghai`. `docker-compose.yml` defines six services — `rill-flow`, `cache`, `jaeger`, `ui`, `sample-executor`, `rill-flow-mysql` — with `rill-flow` configured purely by environment and tracing enabled only when `RILL_FLOW_TRACE_ENDPOINT` is set. DB seeding creates the `rill_flow` database and `task_template` table. See [[wiki/03-docker|docker]].

### Q4. What do the `docs/samples` flow YAMLs and mock executor demonstrate?
> [!tip]- Answer
> All sample flows declare `version`, `type: flow`, `workspace`, `dagName`, and a `tasks` list with `category`, `name`, and `next` chaining, using `inputMappings`/`outputMappings` for data wiring. They demonstrate choice/switch branching with JsonPath conditions, `foreach` fan-out/fan-in with sub-context aggregation, and flow-to-flow reuse via `rillflow://` resource names. The mock FastAPI executor on port 8000 serves ten POST plus one GET endpoint with sync-by-default and `X-Mode: async` callback dispatch. See [[wiki/04-docs|docs]].

### Q5. How do the sample executors receive dispatches and select sync versus async mode?
> [!tip]- Answer
> Both the FastAPI and Spring Boot sample executors expose `POST executor.json` and are invoked via the Rill Flow HTTP dispatcher. Sync/async mode is selected by the `X-Mode` and `X-Callback-Url` headers: `async` plus a callback URL runs in the background returning `{"result_type": "SUCCESS"}`, otherwise execution blocks. Async completion is POSTed as JSON to the callback URL, and the default logic echoes the body with an `executor_tag` while the Python variant also supports `language_type: shell`. See [[wiki/05-executors|Executors]].

### Q6. What can operators do in the flow-graph visual DAG editor and how is it built?
> [!tip]- Answer
> flow-graph is a Vue3 + AntV X6 DAG editor run as a QianKun micro-app that lets operators draw nodes/edges, edit input/output mappings, and save, preview, test-run, and inspect executions. All backend access goes through one axios instance exposing `queryDagInfo`, `queryTemplateNodes`, `submitDagInfo`, and `submitDagTask`, with the domain model centered on `X6FlowGraph` and node semantics from `NodePrototypeRegistry`. A toolbar gates actions by create/edit/display mode and a CustomEvent bus wires graph events to model updates. See [[wiki/06-flow-graph|flow-graph]].

### Q7. What does the flow-let sidecar do and how does it forward requests?
> [!tip]- Answer
> flow-let is a FastAPI reverse-proxy sidecar in front of a custom executor, listening on port 8002 and configured only by the required `upstream_url` variable. Its catch-all route reads the JSON body plus `X-Mode` and `X-Callback-Url` headers, running synchronously through `dispatcher` by default or via a 40-worker pool with an immediate success reply in async mode. Forwarding rebuilds the target URL, strips mode/callback headers, and POSTs stamped `SUCCESS`/`FAILED` results to the callback URL. See [[wiki/07-flow-let|flow-let]].

### Q8. What shared building blocks does rill-flow-common provide?
> [!tip]- Answer
> rill-flow-common is the shared library with the cross-module error model (`TaskException`, `BizError` with base code 30100), the `HttpResponse` envelope, DAG/node DTOs, and resource-governance types like `ResourceCheckConfig` and `ResourceStatus`. It also provides stateless utilities for auth signing (`HmacSHA1`), serialization, CRC32, and bean conversion, plus profiling constants and UI DTOs. Downstream modules depend on it instead of duplicating these contracts. See [[wiki/08-rill-flow-common|rill-flow-common]].

### Q9. How does the rill-flow-dag engine parse, validate, and schedule workflows?
> [!tip]- Answer
> rill-flow-dag aggregates five `olympicene-*` modules that parse YAML/JSON descriptors via `DAGStringParser` and enforce structural rules with `FlowDAGValidator` (non-empty tasks, depth limits, unique names, acyclic routes). Scheduling centers on `DAGWalkHelper.getReadyToRunTasks` with block-input versus stream-input readiness, and `calculateDAGStatus` derives `RUNNING`/`FAILED`/`SUCCEED`/`KEY_SUCCEED`. State persists sharded across Redis `dag_info_`/`context_` key families via Lua scripts, fronted by the `Olympicene` facade. See [[wiki/09-rill-flow-dag|rill-flow-dag]].

### Q10. What concrete services does rill-flow-impl contribute behind the orchestration layer?
> [!tip]- Answer
> rill-flow-impl provides request auth via `AuthUserResolver` (switcher-gated sign/timestamp checks) and outbound callback signing via `FlowAuthHeaderGenerator`, plus ~30 per-business dynamic configs in `BizDConfsImpl`. Task HTTP dispatch splits between the thin `FlowWebHttpClient` wrapper and retried `HttpInvokeHelperImpl`, with persistence on Jedis Redis plus MySQL for templates. Runtime behavior is gated by 26 `AtomicBoolean` flags in `Switchers`, and web errors are centralized in `WebExceptionHandler`. See [[wiki/10-rill-flow-impl|rill-flow-impl]].

### Q11. What contracts does rill-flow-interfaces define for tasks, dispatch, and HTTP calls?
> [!tip]- Answer
> rill-flow-interfaces defines the PF4J plugin contract `DispatcherExtension` with `handle`, `getName`, and default icon/schema methods. It models runtime nodes as `TaskInfo` and static descriptors as polymorphic `BaseTask`/`FunctionTask`, with per-task `Retry`/`Timeline`/`Progress`/`Degrade` knobs and a `DispatchInfo` envelope. The `FlowHttpClient` contract plus its Apache implementation and `HttpUtil`/`WebHttpClientUtil` parameter-splitting utilities standardize outbound function calls. See [[wiki/11-rill-flow-interfaces|rill-flow-interfaces]].

### Q12. What LLM task executors do the rill-flow-plugins provide?
> [!tip]- Answer
> The plugins parent aggregates exactly two PF4J `DispatcherExtension` modules shipped as `jar-with-dependencies`: `aliyun-ai-plugin` (name `aliyun_ai`) and `chatgpt-plugin` (name `chatgpt`). The Aliyun path requires `apikey`, defaults to `QWEN_PLUS`, and builds prompts from `message`/`message_prefix`/`message_suffix` keys. The ChatGPT path POSTs to the OpenAI chat-completions endpoint with `apikey`/`model`/`prompt` keys and supports sync plus `TASK_ASYNC` via a thread pool with callback POST. See [[wiki/12-rill-flow-plugins|rill-flow-plugins]].

### Q13. How does rill-flow-service submit, dispatch, store, and isolate executions?
> [!tip]- Answer
> rill-flow-service fans out each `FunctionTask` by protocol via `FunctionTaskDispatcher` (`function`, `http`, `https`, `rillflow`, `resource`, `resourceRef`) and observes completion asynchronously in `OlympiceneCallback` with archiving plus callback only on terminal states. Submissions pass `DAGSubmitChecker` gates on storage, resources, traffic, and flow health, while descriptors version in Redis by business/feature/alias with Aviator gray-routing. Runtime state uses Redis fronted with a swap fallback and per-execution sharded pools for isolation. See [[wiki/13-rill-flow-service|rill-flow-service]].

### Q14. How are reusable task templates persisted and queried?
> [!tip]- Answer
> The task-template module stores versioned rows in MySQL table `task_template` with `TaskTemplateDO` fields for name, type (function/plugin/logic), category, YAML, schema, output, and enable flag. Five MyBatis provider-backed DAO operations — `insert`, `getTaskTemplateList`, `update`, `disable`, `enable` — handle writes, paged LIKE-filtered listing ordered by id, reflection-based partial updates, and enable toggles. Typed `TaskTemplate`/`TemplatePrototype`/`MetaData` view models and `TaskTemplateTypeEnum`/`NodeCategoryEnum` enums serve the UI. See [[wiki/14-rill-flow-task-template|rill-flow-task-template]].

### Q15. How does the rill-flow-test harness verify the system end to end?
> [!tip]- Answer
> rill-flow-test is an integration-test module excluded from release pipelines that depends only on HTTP/JSON clients. Its single ordered Spock spec `SampleApiIT` reads the target from system property `api.url`, registers sample YAMLs via `add_descriptor.json`, submits inputs via `submit.json`, and polls `GET /flow/get.json` up to ten times with one-second sleeps until `dag_status == "SUCCEED"`. Choice and call-api samples each follow this register-submit-poll pattern with small HTTP helpers. See [[wiki/15-rill-flow-test|rill-flow-test]].

### Q16. How do Kafka and cron triggers launch new workflow instances?
> [!tip]- Answer
> rill-flow-trigger exposes three HTTP endpoints under `/flow/trigger` and dispatches by `type` to the `<type>_trigger` bean implementing the four-method `Trigger` SPI. `KafkaTrigger` runs one consumer per `topic#descriptorId` on a 500-thread pool parsing each record value as workflow input, while `ScheduleTrigger` schedules cron runnables on a 500-slot scheduler with Redis-persisted hashes and `INCR` task ids. Both restore registrations at startup from Redis hashes so triggers survive restarts. See [[wiki/16-rill-flow-trigger|rill-flow-trigger]].

### Q17. What does the rill-flow-ui console do and how does it hand off to the graph editor?
> [!tip]- Answer
> rill-flow-ui is a vben-admin Vue3/Vite/TypeScript console that lists flow definitions and executions, edits node templates, and embeds flow-graph as a qiankun micro-app fed by a `FlowParams` pinia store. Definition rows offer Edit, Versions, ShowYaml, and Create actions routing into the graph with the matching `OptEnum` mode, while instance rows key on `execution_id` with a single Detail action. All backend calls go through `src/api/table.ts` with env-driven hosts and `/flow/` proxying to the backend. See [[wiki/17-rill-flow-ui|rill-flow-ui]].

### Q18. What does the rill-flow-web WAR entrypoint wire and expose?
> [!tip]- Answer
> rill-flow-web builds as a WAR depending on service, trigger, and impl modules, with `WebStarter` scanning `com.weibo.rill.flow` and `OlympiceneConfiguration` wiring storage, dispatchers, executors, callbacks, and task subtypes. Statistic plugins register on notify/traversal/finish hooks gated by switchers, and `FlowController` at `/flow` exposes `submit`/`finish`/`trigger`/`wakeup`/`redo` endpoints with profiling wrappers. Admin, descriptor, runtime, and template controllers plus default Redis/callback properties complete the REST surface. See [[wiki/18-rill-flow-web|rill-flow-web]].

### Q19. What do the top-level files say about hygiene and first-run onboarding?
> [!tip]- Answer
> `.gitignore` excludes Java/Maven outputs, IDE files, OS noise, and the built web frontend under `rill-flow-web/src/main/resources/static/`, while `lombok.config` marks generated code via `addLombokGeneratedAnnotation`. The Chinese README positions Rill Flow with five traits and documents one-command `docker-compose up -d` deployment, `docker-compose ps` verification of six containers, and a first task of opening `http://localhost` as admin/admin to import and test-submit a `greet` flow. See [[wiki/19-top-level-files|top-level-files]].

### Q20. Would you recommend Rill Flow for a team needing high-throughput LLM-augmented workflow orchestration?
> [!tip]- Answer
> Yes, with conditions: recommend it when the team needs visual DAG editing, tens-of-millions-per-day throughput claims, Docker-native local standup, and built-in Aliyun/OpenAI dispatchers plus Kafka/cron triggers. Caveat it when the team lacks capacity to operate Redis/MySQL/Jaeger, the Tomcat WAR stack, and the Vue/qiankun consoles, or needs stronger proof than sample Spock tests before production load. Pilot the `greet` flow and one LLM plugin against measured latency before committing. See [[wiki/01-overview|Overview]].
