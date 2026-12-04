[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scheduler, Schemas, Scripts and Server
**In one sentence:** The scheduler runs cron-triggered workflows behind `/api/scheduler`, persisted per-backend (Cassandra/MySQL/Postgres/Redis/SQLite), validated against JSON schemas, operated by `scripts/`, and booted by the `server/` Spring Boot application.
## Key points
- `SchedulerService` polls `conductor_system_scheduler` and `conductor_system_scheduler_archival` queues with configurable thread pools and advances cron next-run pointers on each firing (scheduler/core/src/main/java/io/orkes/conductor/scheduler/service/SchedulerService.java:3035).
- `SchedulerDAO` (12 methods: `updateSchedule`, `saveExecutionRecord`, `readExecutionRecord`, `getNextRunTimeInEpoch`, `searchSchedules`, …) is the live-schedule contract while `SchedulerArchivalDAO` (5 methods: `saveExecutionRecord`, `searchScheduledExecutions`, `getExecutionsByIds`, `getExecutionById`, `cleanupOldRecords`) is the completed-execution history contract (scheduler/core/src/main/java/io/orkes/conductor/dao/scheduler/SchedulerDAO.java:1863, scheduler/core/src/main/java/io/orkes/conductor/dao/archive/SchedulerArchivalDAO.java:1418).
- `SchedulerSearchQuery.parse(query)` accepts `scheduleName IN (…)`, `state IN (…)`, `scheduledTime>`/`<`, `workflowName=`, `executionId=` clauses split on ` AND `, treating anything else as a literal schedule name (scheduler/core/src/main/java/io/orkes/conductor/dao/archive/SchedulerSearchQuery.java:1489).
- `CachingSchedulerDAO` is write-through on `updateSchedule`, cache-first on `findScheduleByName`, invalidate-then-delete on `deleteWorkflowSchedule`, and cache-only for `get/setNextRunTimeInEpoch`; `NoOpSchedulerCacheDAO` always misses (`null` / `-1L`) (scheduler/core/src/main/java/io/orkes/conductor/dao/scheduler/CachingSchedulerDAO.java:1668, scheduler/core/src/main/java/io/orkes/conductor/dao/scheduler/NoOpSchedulerCacheDAO.java:1780).
- Whole scheduler stack is gated on `conductor.scheduler.enabled=true` via `SchedulerConditions`/`@ConditionalOnExpression` per backend, with an optional `conductor.scheduler.cache.enabled=true` caching decorator (scheduler/core/src/main/java/io/orkes/conductor/scheduler/config/SchedulerConditions.java:1954, scheduler/mysql-persistence/src/main/java/org/conductoross/conductor/scheduler/mysql/config/MySQLSchedulerConfiguration.java:6344).
- `schemas/` ships Draft-07 JSON Schemas (`Task.json`, `TaskDef.json`, `Workflow.json`, `WorkflowDef.json`, v1.0 for Conductor 3.x) mapping 1:1 to `com.netflix.conductor.common.*` Java models (schemas/README.md:11101, schemas/README.md:11120).
- `server/` boots `com.netflix.conductor.Conductor` (`bootJar.mainClass`), scans `com.netflix.conductor`, `io.orkes.conductor`, `dev.agentspan`, `org.conductoross.conductor`, defaults to `sqlite/memory` on port `8080`, and overrides via `CONDUCTOR_CONFIG_FILE` (server/src/main/java/com/netflix/conductor/Conductor.java:13702, server/src/main/java/com/netflix/conductor/Conductor.java:13728, server/build.gradle:13640).
- `scripts/` are doc/cookbook/SDK maintenance tools (`lychee` link check, `check-workflows-docs.py`, `fetch-sdk-docs.py`, `generate-llm-context.py`, `capture_cookbook_verification.py` driven by `COOKBOOK_WORKFLOW_IDS`) plus scheduler live examples under `scheduler/examples/` (scripts/check-doc-links.sh:12662, scripts/capture_cookbook_verification.py:12611).

---
## Scheduler core: models
`WorkflowSchedule` carries `name`, `cronExpression`, `runCatchupScheduleInstances`, `paused`/`pausedReason`, `startWorkflowRequest`, `zoneId` (default `"UTC"`), `cronSchedules` list, `scheduleStartTime`/`scheduleEndTime`, `createTime`/`updatedTime`, `createdBy`/`updatedBy`, `description`, `nextRunTime` (scheduler/core/src/main/java/io/orkes/conductor/scheduler/model/WorkflowSchedule.java:2328).
```java
@Builder.Default private String zoneId = "UTC";
public List<CronSchedule> getEffectiveCronSchedules() { // scheduler/.../WorkflowSchedule.java:2379
    if (cronSchedules != null && !cronSchedules.isEmpty()) return cronSchedules;
    if (cronExpression != null) return Collections.singletonList(
        CronSchedule.builder().cronExpression(cronExpression)
            .zoneId(zoneId != null ? zoneId : "UTC").build());
    return Collections.emptyList();
}
public boolean hasMultipleCronSchedules() { return cronSchedules != null && !cronSchedules.isEmpty(); } // :2394
```
Other models (all Lombok `@Getter/@Setter`):
| Model | Shape |
|---|---|
| `CronSchedule` | `cronExpression`, `zoneId="UTC"` (WorkflowSchedule.java sibling file:2238) |
| `NextScheduleResult` | `nextRunTime: ZonedDateTime`, `zoneId`, `of(...)`, `hasNextRunTime()` (:2270) |
| `WorkflowScheduleExecutionModel` | `executionId`, `scheduleName`, `scheduledTime`, `executionTime`, `workflowName`, `workflowId`, `reason`, `stackTrace`, `startWorkflowRequest`, `state`, `zoneId="UTC"`; `State {POLLED, FAILED, EXECUTED}`; `@JsonIgnore getQueueMsgId()` returns `executionId` (:2429) |
| `WorkflowScheduleModel extends WorkflowSchedule` | `from(schedule)` via `BeanUtils.copyProperties`; `@JsonIgnore getQueueMsgId()` returns `getName()` (:2483) |

## Scheduler core: DAO contracts and search query
```java
public interface SchedulerDAO { // scheduler/core/.../dao/scheduler/SchedulerDAO.java:1863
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
public interface SchedulerArchivalDAO { // .../dao/archive/SchedulerArchivalDAO.java:1418
    void saveExecutionRecord(WorkflowScheduleExecutionModel executionModel);
    SearchResult<String> searchScheduledExecutions(String query, String freeText, int start, int count, List<String> sort);
    Map<String, WorkflowScheduleExecutionModel> getExecutionsByIds(Set<String> executionIds);
    WorkflowScheduleExecutionModel getExecutionById(String executionId);
    void cleanupOldRecords(int archivalMaxRecords, int archivalMaxRecordThreshold);
}
```
`SchedulerSearchQuery` UI format (scheduler/core/.../dao/archive/SchedulerSearchQuery.java:1456):
```
scheduleName IN (val1,val2) AND state IN (POLLED,EXECUTED) AND scheduledTime>12345
    AND workflowName=my-wf AND executionId=abc-123
```
Split rule: `query.split("\\s+AND\\s+")` (:1501); sort mapping `scheduledTime→scheduled_time`, `executionTime→execution_time`, `scheduleName→schedule_name`, `workflowName→workflow_name`, `state→state`, default `scheduled_time` (:1603).

Cache layer:
```java
public void updateSchedule(WorkflowScheduleModel w) { cache.updateSchedule(w); delegate.updateSchedule(w); } // CachingSchedulerDAO.java:1669
public WorkflowScheduleModel findScheduleByName(String name) { // :1675
    WorkflowScheduleModel cached = cache.findScheduleByName(name);
    if (cached != null) return cached; return delegate.findScheduleByName(name); }
public long getNextRunTimeInEpoch(String n) { return cache.getNextRunTimeInEpoch(n); } // cache ONLY :1690
```
`NoOpSchedulerCacheDAO.findScheduleByName` returns `null`, `getNextRunTimeInEpoch` returns `-1L`, `exists` returns `false` (:1780).

## Scheduler core: config and tuning
Gate: `SchedulerConditions extends AllNestedConditions` requires `conductor.scheduler.enabled=true`, `matchIfMissing=false` (:1954). `SchedulerOssConfiguration` (`@Conditional(SchedulerConditions.class)`, :2006) provides `noOpSchedulerCacheDAO()` (`@ConditionalOnMissingBean`), `@Primary cachingSchedulerDAO(...)` only when `conductor.scheduler.cache.enabled=true`, `schedulerService(...)` (`@ConditionalOnMissingBean`), and `scheduleChangeListener()` stub when `conductor.schedule-change-listener.type=stub` (`matchIfMissing=true`, :2055).
`SchedulerProperties` (`@ConfigurationProperties("conductor.scheduler")`, :2089):
| Property | Default |
|---|---|
| `pollingThreadCount` | `1` |
| `archivalThreadCount` | `2` |
| `schedulerTimeZone` | `"UTC"` |
| `pollingInterval` | `100` (ms) |
| `pollBatchSize` / `archivalPollBatchSize` | `5` / `5` |
| `archivalMaintenanceIntervalRecordCount` | `5000` |
| `archivalMaintenanceLockSeconds` / `archivalMaintenanceLockTrySeconds` | `600` / `1` |
| `archivalMaxRecords` / `archivalMaxRecordThreshold` | `5` / `10` |
| `maxScheduleJitterMs` | `1000` |
| `initialDelayMs` | `15000` |
| `userCacheExpireAfterWriteSeconds` / `userCacheMaxSize` | `120` / `1000` |
| `cacheEnabled` | `false` |

`ScheduleChangeListener` defaults are no-ops (`onScheduleRegistered/Updated/Deleted/Paused/Resumed`); `ScheduleChangeListenerStub` logs each at debug (`Schedule {} registered/updated/deleted/paused/resumed`, :2181). `SchedulerServiceExecutor` names threads `scheduler-thread-%d` / `scheduler-archival-thread-%d` (:3257); `SchedulerServiceExecutorImpl` is a bare `@Component`; `SchedulerTimeProvider.getUtcTime(zoneId)` returns `Instant.now().atZone(zoneId)` (:3317).

## Scheduler core: service runtime
Constants: `LOCK_CLEANUP_KEY="SCHEDULER_ARCHIVAL_RECORDS_CLEANUP"`, `CONDUCTOR_SYSTEM_SCHEDULER_QUEUE_NAME="conductor_system_scheduler"`, `CONDUCTOR_SYSTEM_SCHEDULER_ARCHIVAL_QUEUE_NAME="conductor_system_scheduler_archival"` (:3029). Constructor takes `(schedulerArchivalDAO, schedulerDAO, workflowService, queueDAO, schedulerServiceExecutor, Optional<RedisMonitor>, properties, schedulerTimeProvider, lock, objectMapper, scheduleChangeListener)` and calls `startPolling()` (:3064). `startPolling()` schedules `runSchedulerMain` with `initialDelayMs`/`pollingInterval` on `sesMain` and archival poll + `readyForMaintenance()/runArchivalTableMaintenance()` on `sesArchival` (:3185). `runSchedulerMain` skips on backoff, unhealthy Redis, or `pauseScheduler=true`, then `pollAndExecute(queue, handler, pollBatchSize)` with AIMD `burstEstimate` (`maxBurst = maxScheduleJitterMs*10/3+1`, halve on empty poll, :3156). Enterprise hooks (`setRequestOrgId`, `checkExecutionPermission`, `checkScheduleLimit`, …) are no-ops in OSS (:3100). `RedisMonitor { getUsagePercentage(); isMemoryCritical(); getMemoryUsage(); }` (:1919).

## Scheduler core: REST and bulk
`SchedulerResource` (`/api/scheduler`, :2615) maps 1:1 to `SchedulerService`:
| Method | Path | Binds to |
|---|---|---|
| `POST` | `/schedules` | `createOrUpdateWorkflowSchedule(schedule)` (:2632) |
| `GET` | `/schedules?workflowName=` | `getAllSchedules([workflowName])` (:2638) |
| `GET` | `/schedules/search?workflowName=&scheduleName=&paused=&freeText=(*)&start=(0)&size=(100)&sort=` | `searchSchedules(...)`, comma-split `sort` (:2646) |
| `GET` | `/schedules/{name}` | `getSchedule(name)` (:2669) |
| `DELETE` | `/schedules/{name}` | `deleteSchedule(name)` (:2676) |
| `PUT` | `/schedules/{name}/pause?reason=` | `pauseSchedule(name, reason)` (:2687) |
| `PUT` | `/schedules/{name}/resume` | `resumeSchedule(name)` (:2696) |
| `GET` | `/nextFewSchedules?cronExpression=&scheduleStartTime=&scheduleEndTime=&limit=(5)` | `getListOfNextSchedules(...)` (:2706) |
| `GET` | `/admin/requeue` | `requeueAllExecutionRecords()` (:2721) |
| `GET` | `/admin/pause` / `/admin/resume` | `pauseScheduler(true/false)`, returns `{"status":"done"}` (:2727) |
| `GET` | `/search/executions?query=&freeText=(*)&start=(0)&size=(100)&sort=` | `searchScheduledExecutions(...)` (:2745) |

`SchedulerBulkResource` (`/api/scheduler/bulk`, :2537): `PUT /pause` and `PUT /resume` take `List<String> scheduleNames`, return `BulkResponse` (:2547). `SchedulerBulkService.MAX_REQUEST_ITEMS=1000`, `@NotEmpty @Size(max=1000)` on both methods (:2793); `SchedulerBulkServiceImpl` loops names, `appendSuccessResponse`/`appendFailedResponse(name, e.getMessage())` per item (:2863). `SchedulerException(message, scheduleName)` is a `RuntimeException` with `scheduleName` getter (:2949).

## Scheduler persistence backends
| Backend | Enable condition | DAO classes | Migration / tables |
|---|---|---|---|
| Cassandra | `conductor.db.type=cassandra` + `conductor.scheduler.enabled=true` (`CassandraSchedulerConfiguration`, :64) | `CassandraSchedulerDAO`, `CassandraSchedulerArchivalDAO` | `scheduler_schedules (scheduler_name PK, workflow_name, json_data, next_run_time)`, `scheduler_executions (execution_id PK, …)`, lookups `scheduler_exec_by_schedule/state`, `scheduler_sched_by_workflow` (:406); archival `scheduler_archival_executions (PK (schedule_name), scheduled_time, execution_id) CLUSTERING ORDER BY (scheduled_time DESC…)` + `scheduler_archival_by_id (execution_id PK)` (:171); constants `CLEANUP_BATCH_CHUNK_SIZE=100`, `FREE_TEXT_SCAN_LIMIT=10_000` (:147) |
| MySQL | `'${conductor.db.type:}'=='mysql' && '${conductor.scheduler.enabled:false}'=='true'` (:6344) | `MySQLSchedulerDAO`, `MySQLSchedulerArchivalDAO` via `mysqlRetryTemplate`; Flyway `locations="classpath:db/migration_scheduler_mysql"`, `table="flyway_schema_history_scheduler"` (:6351) | `V1`: `scheduler`, `scheduler_execution`, `workflow_scheduled_executions` with `*_idx` indexes; `V2`: `scheduler_next_run (\`key\` VARCHAR(512) PK, epoch_millis BIGINT)` for multi-cron keys |
| Postgres | same expression with `postgres` | `PostgresSchedulerDAO`, `PostgresSchedulerArchivalDAO` | `db/migration_scheduler/V1__scheduler_tables.sql` + `V2__scheduler_next_run_table.sql` (same 3-table + next-run shape) |
| Redis | `@Conditional(AnyRedisCondition)` + `conductor.scheduler.enabled=true`; cache bean additionally needs `conductor.scheduler.cache.enabled=true` | `RedisSchedulerDAO`, `RedisSchedulerArchivalDAO(ttlSeconds = archival-ttl-days*86400, default 7d)`, `RedisSchedulerCacheDAO` | Hot-path cache + TTL archival, not Flyway tables |
| SQLite | `sqlite` + enabled | `SqliteSchedulerDAO`, `SqliteSchedulerArchivalDAO`; Flyway `db/migration_scheduler_sqlite`, same history table | Same 3-table + next-run shape for local/dev |

MySQL archival write is upsert: `INSERT INTO workflow_scheduled_executions (…) VALUES (…) ON DUPLICATE KEY UPDATE …` (:6442); search builds `WHERE 1=1 [AND schedule_name IN …] [AND state IN …] [AND scheduled_time >/< ?] [AND workflow_name LIKE %x%] [AND execution_id = ?]`, `SELECT COUNT(*)` + `SELECT execution_id … ORDER BY … LIMIT ? OFFSET ?`, default `ORDER BY scheduled_time DESC` (:6488). Auto-config smoke tests assert `hasSingleBean(SchedulerDAO)` only when both `conductor.db.type=<backend>` and `conductor.scheduler.enabled=true`, and no bean when either is absent/false/wrong (e.g. `CassandraSchedulerAutoConfigurationTest`, :701).

## Scheduler examples and quickstart
`scheduler/examples/README.md` (:5378) lifecycle on `:8080`: register workflow (`POST /api/metadata/workflow`), create schedule (`POST /api/scheduler/schedules`), preview (`GET /api/scheduler/nextFewSchedules?cronExpression=&limit=5`), history (`GET /api/scheduler/search/executions?freeText=&size=`), pause (`PUT /schedules/{name}/pause?reason=`), resume, list (`?workflowName=`), delete. Cron is 6-field Spring (second precision), e.g. `0 * * * * *` every minute, `0 0 9 * * MON-FRI` weekdays 9 AM (:5517). Example schedules (`every-minute`, `daily-report` `0 0 9 * * MON-FRI America/New_York`, `catchup runCatchupScheduleInstances:true`, `bounded` with `__START_MS__/__END_MS__` placeholders, `concurrent` 90s WAIT vs 60s tick, `input-param` static input + injected `_startedByScheduler/_scheduledTime/_executedTime/_executionId/_schedulerCron`, `dowhile`, `multistep` FORK_JOIN, `retry` 404) pair with matching `*-workflow.json` (:5733). `seed.sh` posts `daily-report-workflow.json` + `every-minute-schedule.json` to `http://conductor-server:8080` (:6241).

## Schemas
`schemas/README.md` (:10908): Draft-07 (`http://json-schema.org/draft-07/schema#`, :11101), files `WorkflowDef.json` (recursive `WorkflowTask`: `decisionCases/defaultCase/forkTasks/loopOver/subWorkflowParam`), `TaskDef.json` (retry `FIXED/EXPONENTIAL_BACKOFF/LINEAR_BACKOFF`; timeout `RETRY/TIME_OUT_WF/ALERT_ONLY`), `Workflow.json` (statuses `RUNNING/COMPLETED/FAILED/…`, recursive `history`, `workflowId`, priority 0–99), `Task.json` (`required: ["taskType","taskId","workflowInstanceId"]`, :11149; statuses `IN_PROGRESS/CANCELED/FAILED/…/SKIPPED`). Common: `Auditable{ownerApp,createTime,updateTime,createdBy,updatedBy}` + `Metadata{name,version}` (:11024); validate via `ajv validate -s schemas/WorkflowDef.json -d my-workflow.json` or `jsonschema.validate` (:11064); VS Code `$schema: ./schemas/WorkflowDef.json` (:11090). Mapping table `WorkflowDef→common.metadata.workflow.WorkflowDef`, `TaskDef→common.metadata.tasks.TaskDef`, `Workflow→common.run.Workflow`, `Task→common.metadata.tasks.Task` (:11120); version `1.0`, Conductor `3.x`, Oct 2025 (:11133).

## Scripts
| Script | Job (verbatim evidence) |
|---|---|
| `capture_cookbook_verification.py` (62 lines, :12581) | `fetch(base_url, workflow_id)` GETs `{base}/workflow/{id}?includeTasks=true` with `X-Authorization: CONDUCTOR_AUTH_TOKEN` (:12601); `main()` reads `CONDUCTOR_SERVER_URL` (default `http://localhost:8080/api`) and `COOKBOOK_WORKFLOW_IDS`, prints markdown row per workflow with AGENT/`CALL_MCP_TOOL` refs and HUMAN policy-gate check (:12609) |
| `check-doc-links.sh` (14 lines) | `lychee --cache=false --config docs/linkcheck.toml --scheme http --scheme https docs`, not in CI (:12662) |
| `check-workflows-docs.py` (158 lines) | `check_nav/check_cookbook_nav/check_compatibility_routes/check_local_links/check_json_fixtures` then prints `Workflows and Cookbook documentation checks passed` (:12814); fixtures include `scheduler/examples/*.json` (:12807) |
| `check_ai_cookbook.py` (77 lines) | Enforces AI Cookbook compact-title contract: prefix `devguide/ai/cookbook/`, `MAX_TITLE_WORDS=4` (:12846) |
| `fetch-sdk-docs.py` (301 lines) | `github_get/fetch_readme/rewrite_paths/strip_title/strip_preamble/strip_toc/fetch_examples/build_examples_table/process_sdk` per SDK repo |
| `generate-llm-context.py` (106 lines) | `source_paths/expand_snippets/render` → LLM context; covered by `test_generate_llm_context.py` (63 lines) |
| `validate_cookbook_ai_examples.py` (108 lines) | `replace/normalized/declared_copies` checks on cookbook AI examples |

## Server bootstrap
`server/build.gradle` (`:13505`): Spring Boot app aggregating `conductor-core/rest/grpc-server/ai/agentspan`, event queues (`amqp/nats/nats-streaming/awssqs/kafka-event-queue`), storage (`azureblob/postgres-external/awss3/file/gcs`), persistence (`redis-configuration/redis/cassandra/postgres/mysql/sqlite`), `indexingBackend` property switch (`opensearch3|os|es8|es7|elasticsearch` default es7, :13558), `redis-lock`, `redis-concurrency-limit`, system tasks (`http-task/json-jq-task/kafka`), all five `conductor-scheduler-*-persistence` (:13581), micrometer registries (`cloudwatch2/azure-monitor/prometheus/otlp`), `workflow-event-listener`; `bootJar { mainClass='com.netflix.conductor.Conductor' }` (:13640), epoll natives for both `linux-x86_64` + `linux-aarch_64` (:13624).
`Conductor.java` (:13665): `@SpringBootApplication(exclude={DataSourceAutoConfiguration, MongoAutoConfiguration})`, `@ComponentScan({com.netflix.conductor, io.orkes.conductor, dev.agentspan, org.conductoross.conductor})` (:13703); `run()` defaults `conductor.db.type=memory`, `conductor.queue.type=memory`, `conductor.indexing.type=memory`, `server.port=8080` (:13728), prints config box + `swagger-ui/index.html` URL; `loadExternalConfig()` promotes `CONDUCTOR_CONFIG_FILE` (system property or env) properties to system properties (:13775). `AgentSpanUiContextController` serves `/context.js` (only when `conductor.enable.ui.serving=true`, default true) by appending `window.conductor.CONDUCTOR_INTEGRATIONS_AI_ENABLED=<conductor.integrations.ai.enabled:false>` onto bundled `static/context.js` (:13841). Metrics configs: `AzureMonitorMetricsConfiguration`, `CloudWatchMetricsConfiguration`, `LoggingMetricsConfiguration`, `ForwardedHeaderConfiguration`; resources: `application.properties` (292 lines, defaults `conductor.db.type=sqlite`, `queue/type=sqlite`, `indexing/type=sqlite`, `scheduler.enabled=true`), `banner.txt`, `log4j2.xml`, `additional-spring-configuration-metadata.json` (184 lines).

**Truncated in source chunk — contents not verified here:** `CassandraSchedulerArchivalDAO` body past line 354, `CassandraSchedulerDAO` body past line 628, `SchedulerService` body past line 3228 (1227-line file), `SchedulerBulkServiceTest` past line 3779, `SchedulerServiceTest` (1564 lines) past line 4052, `AbstractSchedulerArchivalDAOTest` past line 4472, `AbstractSchedulerDAOTest` (599 lines) past line 4771, `AbstractSchedulerServiceIntegrationTest` past line 5047, scheduler `README.md` tail past line 5730, and several DAO/test bodies elided with `(truncated, … more characters)` markers — claims above use only the visible excerpts.
**Covers:** `scheduler/cassandra-persistence`, `scheduler/core` (dao/archive, dao/scheduler, health, scheduler/config, scheduler/listener, scheduler/model, scheduler/rest, scheduler/service), `scheduler/examples` (+`seed.sh`), `scheduler/mysql-persistence`, `scheduler/postgres-persistence`, `scheduler/redis-persistence`, `scheduler/sqlite-persistence`, `schemas/{README,Task,TaskDef,Workflow,WorkflowDef}.md|json`, `scripts/capture_cookbook_verification.py`, `scripts/check-doc-links.sh`, `scripts/check-workflows-docs.py`, `scripts/check_ai_cookbook.py`, `scripts/fetch-sdk-docs.py`, `scripts/generate-llm-context.py`, `scripts/test_generate_llm_context.py`, `scripts/validate_cookbook_ai_examples.py`, `server/build.gradle`, `server/src/main/java/com/netflix/conductor/Conductor.java`, `server/src/main/java/com/netflix/conductor/server/{AgentSpanUiContextController,config}`, `server/src/main/resources/{application.properties,banner.txt,log4j2.xml,additional-spring-configuration-metadata.json}`
