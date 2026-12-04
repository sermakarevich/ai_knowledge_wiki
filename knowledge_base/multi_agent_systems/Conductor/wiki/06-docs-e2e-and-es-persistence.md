[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs + E2E + ES6/ES7 Persistence
**In one sentence:** This macro-component is the MkDocs documentation site plus the Docker-backed end-to-end test harness and the Elasticsearch index-persistence modules, where ES6 is only a migration-error stub and ES7 is the live `IndexDAO` implementation.
## Key points
- The `docs/` module is a 227-file MkDocs site (theme CSS, AI/agent guides, architecture, API/CLI/SDK references, cookbook, how-tos) whose two architecture pages define durable execution and JSON-native definitions (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:5, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:6, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:158).
- Durable execution persists the definition snapshot, workflow state, every task execution, and queue state to Redis/PostgreSQL/MySQL/Cassandra before advancing, with at-least-once delivery and `SCHEDULED → IN_PROGRESS → COMPLETED/FAILED/TIMED_OUT/CANCELED` transitions (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:19-26, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:45-52, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:85-96).
- Workflow definitions are canonical JSON (SDK output == API/UI JSON, no compiled intermediate form) supporting inline `StartWorkflowRequest.workflowDef`, `DYNAMIC` (`dynamicTaskNameParam`), and `FORK_JOIN_DYNAMIC` (`dynamicForkTasksParam`/`dynamicForkTasksInputParamName`) plus `AGENT` `agentType: "a2a"|"conductor"` client/server modes (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:167-178, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:222-259, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:879-884).
- The `e2e` module is skipped during normal `./gradlew build` and runs only with `RUN_E2E=true` or `-PrunE2E` against a live server (`SERVER_ROOT_URI`, default `http://localhost:8000`), with one convenience script per backend and `maxParallelForks = 4` (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:29928-29934, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:29904-29914, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:30069-30093).
- `e2e` covers `control` (DO_WHILE/SWITCH/SUB_WORKFLOW/DYNAMIC_FORK), `task` (AGENT/WAIT/HTTP/timeout/backoff/concurrency), `workflow` (retry/restart/rerun/search/priority), `processing`, `event`, and `metadata` packages, with 18 `@Disabled` tests documented for rerun-behavior, infrastructure, SDK-isolation, and Postgres-timing reasons (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:29998-30006, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:30009-30045).
- `es6-persistence` is a deprecation stub only: `conductor.indexing.type=elasticsearch_v6` activates `ElasticSearch6DeprecationConfiguration`, whose `@PostConstruct failWithMigrationMessage()` always throws `IllegalStateException` directing migration to `conductor.indexing.type=elasticsearch` (ES7) (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:43523-43531, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:43648-43676).
- `es7-persistence` is the live ES7 `IndexDAO` (`ElasticSearchRestDAOV7` via REST/`RestHighLevelClient`, `@Primary es7IndexDAO`, `es7RetryTemplate` with 1000ms fixed backoff), gated by `ElasticSearchV7Enabled` (`indexing.enabled=true`, `elasticsearch.version=7`, `indexing.type=elasticsearch`) and configured by `ElasticSearchProperties`, with async bulk indexing, a hand-rolled search-expression parser, and checked-in task/workflow/event/message/task-log mappings (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:44073-44095, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:44333-44453, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:44763-44811).
- Truncated in chunk (contents not fully visible, not guessed): `docs/css/custom.css` cut after ~line 823 (80078 more characters noted) and `docs/devguide/ai/a2a-integration.md` cut after ~line 1107 (16436 more characters noted) (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:824, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:1108).
---
## Docs site (MkDocs)
227 source files (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:5). Includes `docs/architecture/durable-execution.md` (148 lines), `docs/architecture/json-native.md` (161 lines), `docs/css/custom.css` (3198 lines), AI devguide (`a2a-integration.md` 654 lines, `agent-configuration.md`, `agent-evals.md`, `agent-framework-recipes.md`, `agent-guardrails.md`, `conductor-agents.md`, `conductor-for-ai-assistants.md`, cookbook recipes), plus devguide concepts/workflows/cookbook/how-tos, `documentation/api|cli|clientsdks|configuration|advanced|metrics`, `quickstart/`, `resources/`, `wmq/`, `llms.txt` manifest files, and theme overrides (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:6, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:158, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:366, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:827-28940).

### Durable execution semantics (`docs/architecture/durable-execution.md`)
What persists (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:19-26):
```
- The workflow definition snapshot used for this execution (immutable after start).
- The workflow state: status, input, output, correlation ID, and variables.
- Every task execution: status, input, output, timestamps, retry count, and worker ID.
- The task queue state: which tasks are scheduled, in progress, or completed.
```
> "All state is written to the configured persistence store (Redis, PostgreSQL, MySQL, or Cassandra) before the next step proceeds." (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:26)

State machine (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:85-96):
```
SCHEDULED ──→ IN_PROGRESS ──→ COMPLETED
     │              │
     │              ├──→ FAILED ──→ SCHEDULED (retry)
     │              ├──→ FAILED_WITH_TERMINAL_ERROR
     │              └──→ TIMED_OUT ──→ SCHEDULED (retry)
     └──→ CANCELED (workflow terminated)
```
Terminal states: `COMPLETED`, `FAILED` (retries exhausted), `FAILED_WITH_TERMINAL_ERROR`, `CANCELED`, `COMPLETED_WITH_ERRORS` (optional tasks) (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:96).

Per-task durability knobs (`taskdef`) (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:105-113):
| Parameter | What it controls |
|---|---|
| `timeoutSeconds` | Maximum wall-clock time for the task to reach a terminal state |
| `responseTimeoutSeconds` | Maximum time to wait for a worker status update before requeuing |
| `pollTimeoutSeconds` | Maximum time a scheduled task waits to be polled before timeout |
| `retryCount` | Number of retry attempts on failure or timeout |
| `retryLogic` | `FIXED`, `EXPONENTIAL_BACKOFF`, or `LINEAR_BACKOFF` |
| `retryDelaySeconds` | Base delay between retries |
| `timeoutPolicy` | `RETRY`, `TIME_OUT_WF`, or `ALERT_ONLY` |

Replay operations (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:130-136):
| Operation | What it does | When to use |
|---|---|---|
| **Restart** | Re-executes the entire workflow from the beginning | Definition changed, need a clean run |
| **Rerun** | Re-executes from a specific task, reusing outputs of prior tasks | Fix a task in the middle without re-running everything |
| **Retry** | Retries the last failed task and continues from that point | Transient failure, external dependency was down |

### JSON-native definitions (`docs/architecture/json-native.md`)
> "Conductor stores workflow definitions as JSON. ... JSON is the canonical runtime representation." (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:167). Dynamic call (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:188-217):
```json
{
  "name": "dynamic_agent_plan",
  "workflowDef": { "name": "dynamic_agent_plan", "tasks": [ { "name": "search_web", "taskReferenceName": "search", "type": "HTTP" } ] },
  "input": { "query": "conductor workflow engine" }
}
```
Dynamic dispatch excerpts (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:222-259):
```json
{ "type": "DYNAMIC", "inputParameters": { "taskToExecute": "${plan.output.nextTool}" }, "dynamicTaskNameParam": "taskToExecute" }
{ "type": "FORK_JOIN_DYNAMIC", "inputParameters": { "dynamicTasks": "${plan.output.parallelTasks}", "dynamicTasksInput": "${plan.output.taskInputs}" }, "dynamicForkTasksParam": "dynamicTasks", "dynamicForkTasksInputParamName": "dynamicTasksInput" }
```

### AI/agent docs
`agentType` selects runtime, not framework (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:879-884, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:1738-1743):
- `agentType: "a2a"` (default) — remote Agent2Agent endpoint (`agentUrl`)
- `agentType: "conductor"` — deployed Conductor Agent by `name`
Server gate: `conductor.integrations.ai.enabled=true` (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:875-877, 06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:1716-1720). A2A push callbacks require `conductor.a2a.callback.url`, per-task webhook `/api/a2a/callback/<conductorTaskId>` with `{uuid}:{expiryEpochMillis}` 24h bearer token and `pushBackstopPollSeconds` default 300 (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:963-1014). Agent definition vs run settings: definition-only (`max_turns` default 25, `tools`, `guardrails`, `agents`, `strategy`, `cli_allowed_commands`, `credentials` widening) vs run-only (`session_id`, `idempotency_key`, `media`, `context`, `reasoning_effort`, `thinking_budget_tokens`); shared `model`/`temperature`/`max_tokens` resolve run-wins (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:1120-1210).

### Theme and assets
Zinc + Orange theme, Inter × IBM Plex Mono, light `:root` + `[data-md-color-scheme="slate"]` tokens, `.md-header`/`.md-tabs`/`.concept-hero`/`.page-summary` rules in `docs/css/custom.css` (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:368-440). Logo/provenance notes only: Simple Icons CC0-1.0 (`google-adk.svg`, `langchain.svg`, `langgraph.svg`, `vercel.svg`, `mcp.svg`), OpenAI wordmark via brand resources, A2A black SVG from `google-a2a/A2A` (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:332-364).

## E2E test harness (`e2e/`)
Prerequisites: Docker + Compose, Java 21+, `./gradlew` wrapper (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:29891-29895). Backend matrix (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:29904-29914):
```bash
./e2e/run_tests-postgres.sh       # Postgres + Elasticsearch 7 (recommended)
./e2e/run_tests.sh                # Redis + Elasticsearch 7 (default)
./e2e/run_tests-es8.sh            # Redis + Elasticsearch 8
./e2e/run_tests-postgres-es7.sh   # Postgres + Elasticsearch 7 (explicit)
./e2e/run_tests-redis-os2.sh      # Redis + OpenSearch 2.x
./e2e/run_tests-redis-os3.sh      # Redis + OpenSearch 3.x
./e2e/run_tests-mysql.sh          # MySQL
```
Each script builds `conductor-server`, `up -d`, polls `$SERVER_ROOT_URI/health` up to 60×5s, runs gradle, then `down -v` (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:30158-30194). Cassandra flavor disables missing capabilities: `-DE2E_DISABLED_CAPABILITIES=ai,filestorage` (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:30187-30190).

Gradle gating (`e2e/build.gradle`) (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:30069-30093):
```
test { useJUnitPlatform(); maxParallelForks = 4; minHeapSize='512m'; maxHeapSize='2g'
  onlyIf { System.getenv('RUN_E2E') == 'true' || project.hasProperty('runE2E') } }
```
Run shapes (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:29924-29965):
```bash
RUN_E2E=true SERVER_ROOT_URI=http://localhost:6000 ./gradlew :conductor-e2e:test
./gradlew :conductor-e2e:test --tests "io.conductor.e2e.control.SubWorkflowTests"
./gradlew :conductor-e2e:test -PrunE2E -PexcludeTests="**/HTTPTaskTests*,**/GraaljsTests*"
```
Suite table (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:29998-30006):
| Package | What it covers |
|---|---|
| `control` | DO_WHILE, SWITCH, SUB_WORKFLOW, DYNAMIC_FORK |
| `task` | AGENT lifecycle, WAIT, HTTP, concurrency limit, task timeout, backoff |
| `workflow` | Retry, restart, rerun, search, priority, failure workflows |
| `processing` | GraalJS inline tasks, SET_VARIABLE, JSON_JQ |
| `event` | Event handlers |
| `metadata` | Workflow/task definition CRUD, event handler registration |

Notable suites/resources: `AgentTaskTests` (deterministic, no LLM credentials; callback/poll intervals, multi-turn, `CANCEL_AGENT`, deadlines) (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:29967-29977); `WorkflowRetryTests` (3142 lines), `SubWorkflowInlineTests` (1442 lines), `DynamicForkTests` (802 lines), `sync_workflows.json` (1067 lines), `workflow_data.json` (458 lines) (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:31255-41994). Postgres WAIT-sweeper overhead ≈10s accounted for with extended timeouts (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:30044-30045).

## ES6 persistence (deprecated stub)
Module is deprecated, EOL November 2020, archive at `github.com/conductor-oss/conductor-es6-persistence`; migrate `conductor.indexing.type=elasticsearch_v6` → `conductor.indexing.type=elasticsearch`, all other `conductor.elasticsearch.*` unchanged (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:43523-43569). Wiring (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:43648-43676):
```java
@Configuration
@ConditionalOnProperty(name = "conductor.indexing.type", havingValue = "elasticsearch_v6")
public class ElasticSearch6DeprecationConfiguration {
    @PostConstruct
    public void failWithMigrationMessage() { throw new IllegalStateException(message); }
}
```
Legacy `ElasticSearchConditions.ElasticSearchV6Enabled` requires `indexing.enabled=true` (missing→true) + `elasticsearch.version=6` (missing→true) + `indexing.type=elasticsearch` (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:43701-43728). Tests assert the message contains `CONFIGURATION ERROR`, `deprecated`, both `elasticsearch_v6` and `elasticsearch` keys, `7.x`, EOL/November 2020, box borders `╔/╚`, and the archive link (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:43773-43868).

## ES7 persistence (live index DAO)
Breaking changes vs ES6: mapping-type deprecation, templates API, TransportClient deprecation (REST transport only) (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:43899-43906). Defaults (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:43960-43977):
```properties
conductor.elasticsearch.url=
conductor.elasticsearch.indexPrefix=conductor
conductor.elasticsearch.asyncWorkerQueueSize=100
conductor.elasticsearch.asyncMaxPoolSize=12
conductor.elasticsearch.asyncBufferFlushTimeout=10
conductor.elasticsearch.username=someusername
conductor.elasticsearch.password=somepassword
```

Activation (`ElasticSearchConditions.ElasticSearchV7Enabled`) (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:44073-44095):
```java
@ConditionalOnProperty(name="conductor.indexing.enabled", havingValue="true", matchIfMissing=true)
@ConditionalOnProperty(name="conductor.elasticsearch.version", havingValue="7", matchIfMissing=true)
@ConditionalOnProperty(name="conductor.indexing.type", havingValue="elasticsearch")
```

`ElasticSearchProperties` (`@ConfigurationProperties("conductor.elasticsearch")`) defaults (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:44128-44197):
| Property | Default |
|---|---|
| `url` | `localhost:9300` |
| `indexPrefix` | `conductor` |
| `clusterHealthColor` | `green` |
| `indexBatchSize` | `1` |
| `asyncWorkerQueueSize` | `100` |
| `asyncMaxPoolSize` | `12` |
| `asyncBufferFlushTimeout` | `Duration.ofSeconds(10)` (`@DurationUnit(SECONDS)`) |
| `indexShardCount` | `5` |
| `indexReplicasCount` | `1` |
| `taskLogResultLimit` | `10` |
| `restClientConnectionRequestTimeout` | `-1` |
| `autoIndexManagementEnabled` | `true` |
| `documentTypeOverride` | `""` (ES6 use; effective only when auto index management is off) |
| `username` / `password` | unset (null) |
| `waitForIndexRefresh` | `false` (true guarantees visibility, costs 20–30s) |

`toURLs()` prepends `http://` when scheme is absent and throws `IllegalArgumentException("<url>can not be converted to java.net.URL")` on `MalformedURLException` (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:44327-44345).

Spring wiring (`ElasticSearchV7Configuration`) (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:44392-44453):
```java
@Bean RestClient restClient(RestClientBuilder b) { return b.build(); }
@Bean RestClientBuilder elasticRestClientBuilder(ElasticSearchProperties p) // HttpHost[] + optional connection-request timeout + optional BASIC auth
@Primary @Bean IndexDAO es7IndexDAO(RestClientBuilder b, @Qualifier("es7RetryTemplate") RetryTemplate r, ElasticSearchProperties p, ObjectMapper m)
@Bean RetryTemplate es7RetryTemplate() // FixedBackOffPolicy 1000L
```

DAO layer: `ElasticSearchRestDAOV7 extends ElasticSearchBaseDAO implements IndexDAO`, doc types `workflow`/`task`/`task_log`/`event`/`message`, pool `CORE_POOL_SIZE=6`, `KEEP_ALIVE_TIME=1L`, date format `yyyyMMWW` GMT, `ConcurrentHashMap<Pair<String, WriteRequest.RefreshPolicy>, BulkRequests>` (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:44763-44811). `ElasticSearchBaseDAO.getIndexName(documentType)` returns `indexPrefix + "_" + documentType`; `loadTypeMappingSource` rewrites `index_patterns` with the prefix; `boolQueryBuilder(expression, queryString)` parses `expression` via `Expression.fromString` or `matchAllQuery` and ANDs it with a `queryStringQuery` (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:44620-44670). `BulkRequestBuilderWrapper`/`BulkRequestWrapper` synchronize `add(UpdateRequest|IndexRequest)`, `numberOfActions()`, `execute()/get()` on the underlying bulk object (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:44489-44576).

Search-expression parser (`es7.dao.query.parser`): `Expression.fromString` wraps bytes in `BufferedInputStream`; `_parse()` takes `NameValue` or parenthesized `GroupedExpression`, then optional `BooleanOp` + right `Expression`; `getFilterBuilder()` emits `must/must` for AND, `should/should` for OR (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:44996-45084). `FilterProvider.getFilterBuilder()` is the single-method contract (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:45110-45116). Index mappings use `keyword` for ids/status (`taskId`, `taskDefName`, `taskType`, `workflowId`, `workflowType`, `status`, `correlationId`), `text` for `input`/`output`, `date: strict_date_optional_time||epoch_millis` for `startTime`/`endTime`/`updateTime`/`scheduledTime` (06-docs-and-e2e-and-es6-persistence-and-es7-persist.md:46095-46211).

**Covers:** `docs/` (architecture, `devguide/ai` + cookbook, concepts, workflows, cookbook, how-tos, `documentation/api|cli|clientsdks|configuration|advanced|metrics`, `quickstart`, `resources`, `wmq`, `css/overrides/assets`, `llms.txt`); `e2e/` (README, `build.gradle`, `run_tests*.sh`, `docker/config`, `src/test/java/io/conductor/e2e/{control,task,workflow,processing,schema,metadata,filestorage,util}`, `src/test/resources` + `metadata/*.json`); `es6-persistence/` (README, deprecation configuration + conditions + tests); `es7-persistence/` (README, `config/ElasticSearch{Conditions,Properties,V7Configuration}`, `dao/index/{BulkRequestWrapper,BulkRequestBuilderWrapper,ElasticSearchBaseDAO,ElasticSearchRestDAOV7}`, `dao/query/parser[/internal]`, `resources/mappings_docType_*.json` + `template_{event,message,task_log}.json`, config/DAO/parser tests)
