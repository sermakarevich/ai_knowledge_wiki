> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# rill-flow-trigger
**In one sentence:** rill-flow-trigger is the event-entry module that registers persistent Kafka-consumer and cron-schedule trigger tasks and submits a new workflow instance to `OlympiceneFacade` whenever a message arrives or a cron fires.
## Key points
- Exposes three HTTP endpoints under `/flow/trigger` (`add_trigger.json`, `cancel_trigger.json`, `get_trigger_tasks.json`) and dispatches by `type` to the bean named `<type>_trigger` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/controller/TriggerController.java:93-140`).
- Defines the `Trigger` SPI with exactly four methods — `initTriggerTasks`, `addTriggerTask(uid, descriptorId, callback, resourceCheck, body)`, `cancelTriggerTask(taskId)`, `getTriggerTasks` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/Trigger.java:559-564`).
- `KafkaTrigger` (`@Service("kafka_trigger")`) runs one `KafkaConsumer` per `topic#descriptorId` task on a fixed thread pool sized by `kafka.trigger.thread.pool.size` (default `500`) and parses each record value as the workflow input context (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:200-224`, `rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:332-354`).
- `ScheduleTrigger` (`@Service("cron_trigger")`) schedules cron runnables on a `ThreadPoolTaskScheduler` with pool size `500`, persisting each task as a Redis hash and allocating numeric task ids via `INCR` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/ScheduleTrigger.java:399-423`, `rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/ScheduleTrigger.java:502-514`).
- Persists trigger registrations in Redis (`dagDefaultStorageRedisClient`) under hash keys `kafka_trigger_topics` and `scheduled_tasks` plus counter `scheduled_task_id`, and restores all of them at startup via `initTriggerTasks()` called from `TriggerController.initTriggers()` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:236-291`, `rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/ScheduleTrigger.java:477-490`, `rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/controller/TriggerController.java:98-107`).
- `TriggerUtil.buildCommonDetail(uid, descriptorId, callback, resourceCheck)` builds the common persisted detail object with `descriptor_id` and `uid` fields (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/util/TriggerUtil.java:596-607`).
- Ships as `jar` artifact `rill-flow-trigger` (parent `com.weibo:rill-flow:0.1.21-SNAPSHOT`, `maven.deploy.skip=true`) depending on `spring-boot-starter-web`, `rill-flow-service`, `rill-flow-impl`, and `spring-kafka` (`rill-flow-trigger/pom.xml:8-41`).
---
## Controller — `TriggerController`
Dispatches trigger management over HTTP (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/controller/TriggerController.java:91-141`):

```java
@RestController
@RequestMapping("/flow/trigger")
public class TriggerController {
    @Autowired
    private Map<String, Trigger> triggerMap;
```

| Endpoint | Method | Exact parameters | Behavior |
|---|---|---|---|
| `/flow/trigger/add_trigger.json` | `POST` | `User flowUser`, `@RequestParam("type") String type`, `@RequestParam("descriptor_id") String descriptorId`, `@RequestParam("callback") String callback` (optional), `@RequestParam("resource_check") String resourceCheck` (optional), `@RequestBody JSONObject body` (optional) | Resolves `triggerMap.get(type + "_trigger")`, throws `TaskException(ERROR_PROCESS_FAIL, "do not support type: " + type)` when absent; else delegates to `trigger.addTriggerTask(uid, descriptorId, callback, resourceCheck, body)` with `uid` defaulting to `0L` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/controller/TriggerController.java:109-121`) |
| `/flow/trigger/cancel_trigger.json` | `POST` | `User flowUser`, `@RequestParam("type") String type`, `@RequestParam("task_id") String taskId` | Delegates to `trigger.cancelTriggerTask(taskId)`, returns `{"code": res ? 0 : -1}` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/controller/TriggerController.java:123-131`) |
| `/flow/trigger/get_trigger_tasks.json` | `GET` | `User flowUser`, `@RequestParam("type") String type` | Returns `{"code": -1, "message": ...}` for unknown type, else `{"code": 0, "data": trigger.getTriggerTasks()}` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/controller/TriggerController.java:133-140`) |

Startup restore (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/controller/TriggerController.java:98-107`):

```java
@PostConstruct
private void initTriggers() {
    for (Map.Entry<String, Trigger> triggerEntry: triggerMap.entrySet()) {
        try {
            triggerEntry.getValue().initTriggerTasks();
        } catch (Exception e) {
            log.warn("init trigger error, trigger type: {}, ", triggerEntry.getKey(), e);
        }
    }
}
```

## SPI — `Trigger`
The whole extension contract (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/Trigger.java:559-564`):

```java
public interface Trigger {
    void initTriggerTasks();
    JSONObject addTriggerTask(Long uid, String descriptorId, String callback, String resourceCheck, JSONObject body);
    boolean cancelTriggerTask(String taskId);
    Map<String, JSONObject> getTriggerTasks();
}
```

## Kafka trigger — `KafkaTrigger`
Bean `@Service("kafka_trigger")` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:199-201`). Key state and wiring (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:203-219`):

```java
@Value("${kafka.trigger.thread.pool.size:500}")
private int kafkaTriggerThreadPoolSize;
private static final Map<String, JSONObject> taskInfos = new HashMap<>();
private static ThreadPoolExecutor threadPoolExecutor;
```

Consumer properties (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:226-234`):

| ConsumerConfig key | Value |
|---|---|
| `BOOTSTRAP_SERVERS_CONFIG` | `servers` argument (from body field `kafka_server`) |
| `KEY_DESERIALIZER_CLASS_CONFIG` | `StringDeserializer` |
| `VALUE_DESERIALIZER_CLASS_CONFIG` | `StringDeserializer` |
| `GROUP_ID_CONFIG` | `groupId` argument (from body field `group_id`) |
| `AUTO_OFFSET_RESET_CONFIG` | `"earliest"` |

Add path (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:239-272`):

```java
public JSONObject addTriggerTask(Long uid, String descriptorId, String callback, String resourceCheck, JSONObject body) {
    return addTrigger(uid, descriptorId, callback, resourceCheck, body, false);
}
```

Required body fields are exact names `topic`, `group_id`, `kafka_server`; blank `topic`/`descriptorId`/`kafkaServer`/`groupId` throws `TaskException(ERROR_MISSING_PARAMETER, "kafka trigger add trigger error")` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:244-251`). Task key is verbatim `topic + "#" + descriptorId`; duplicates return `{"code": -1, "message": "task has already existed"}`, success returns `{"code": 0}` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:259-271`). Unless `isInit`, the detail JSON is written with `redisClient.hset(KAFKA_TRIGGER_TOPICS, topic + "#" + descriptorId, jsonDetails.toJSONString())` where `KAFKA_TRIGGER_TOPICS = "kafka_trigger_topics"` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:236-266`).

Restore path splits the Redis hash key on `#` and re-adds with `isInit=true` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:275-291`):

```java
String[] keyInfos = key.split("#");
if (keyInfos.length < 2) { continue; }
```

Cancel/list (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:294-306`): `cancelTriggerTask(taskId)` returns `false` when absent, else `hdel` + `taskInfos.remove` and returns `true`; `getTriggerTasks()` returns the static `taskInfos` map.

Consume loop (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:308-330`): subscribes to `Collections.singletonList(topic)`, polls `Duration.ofMillis(100)`, and exits/closes the consumer when `taskInfos.get(taskKey) == null`. Per record (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java:332-354`):

```java
JSONObject context = JSON.parseObject(message);
ResourceCheckConfig resourceCheckConfig = JSON.parseObject(resourceCheck, ResourceCheckConfig.class);
String businessId = DescriptorIdUtil.changeDescriptorIdToBusinessId(descriptorId);
Map<String, Object> contextMap = dagContextInitializer.newSubmitContextBuilder(businessId).withData(context).withIdentity(descriptorId).build();
Map<String, Object> result = olympiceneFacade.submit(new FlowUser(uid), descriptorId, contextMap, callback, resourceCheckConfig);
```

wrapped in `profileRecordService.runNotifyAndRecordProfile("kafka trigger", descriptorId, submitActions)`.

## Cron trigger — `ScheduleTrigger`
Bean `@Service("cron_trigger")`, also `@RestController @EnableScheduling` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/ScheduleTrigger.java:399-403`). State (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/ScheduleTrigger.java:404-423`):

```java
private final ThreadPoolTaskScheduler taskScheduler; // setPoolSize(500), initialize()
private final Map<String, ScheduledFuture<?>> scheduledTaskMap; // ConcurrentHashMap
private final Map<String, JSONObject> taskInfoMap;              // ConcurrentHashMap
private static final String SCHEDULED_TASK_ID_KEY = "scheduled_task_id";
private static final String SCHEDULED_TASKS = "scheduled_tasks";
```

Scheduling primitive (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/ScheduleTrigger.java:425-443`): `scheduleTask(taskId, cronTime, task)` throws `"task id exists"` if present, else `taskScheduler.schedule(task, new CronTrigger(cronTime))` under `synchronized (scheduledTaskMap)`; the source carries a `fixme` comment that distributed multi-machine concurrency is not handled.

Add path (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/ScheduleTrigger.java:502-520`):

```java
JSONObject context = body.getJSONObject("context");
String cron = body.getString("cron");
Runnable runnable = () -> olympiceneFacade.submit(uid, descriptorId, callback, resourceCheck, context, "add_scheduler.json");
if (StringUtils.isEmpty(taskId)) {
    taskId = String.valueOf(redisClient.incr(SCHEDULED_TASK_ID_KEY));
    insertCronDetailToRedis(uid, descriptorId, callback, resourceCheck, taskId, context, cron);
}
taskInfoMap.put(taskId, body);
```

Success returns `{"code": 0, "data": {"task_id": taskId}}`; scheduling failure calls `cancelScheduler(taskId)` and returns `{"code": -1, "err_msg": e.getMessage()}` (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/ScheduleTrigger.java:512-519`). Persisted detail adds exact fields `cron` and `context` to the common detail object (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/ScheduleTrigger.java:522-529`).

Restore path (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/ScheduleTrigger.java:477-490`) reads `hgetAll(SCHEDULED_TASKS)` and re-calls `addCronTrigger` with stored `uid`, `descriptor_id`, `callback`, `resource_check`, `context`, and the stored `taskId` (which skips the Redis insert). Cancel path (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/ScheduleTrigger.java:445-469`): `cancelTask` cancels the `ScheduledFuture` with `cancel(false)` under lock and returns `false` when absent/already cancelled; `cancelScheduler` does `hdel(SCHEDULED_TASKS, taskId)` then calls `cancelTask(taskId)`, and `cancelTriggerTask(taskId)` delegates to `cancelTask`.

## Util — `TriggerUtil`
Single helper (`rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/util/TriggerUtil.java:596-607`):

```java
public static JSONObject buildCommonDetail(Long uid, String descriptorId, String callback, String resourceCheck) {
    JSONObject jsonDetails = new JSONObject();
    jsonDetails.put("descriptor_id", descriptorId);
    jsonDetails.put("uid", uid);
    if (jsonDetails.containsKey("callback")) {
        jsonDetails.put("callback", callback);
    }
    if (jsonDetails.containsKey("resource_check")) {
        jsonDetails.put("resource_check", resourceCheck);
    }
    return jsonDetails;
}
```

Note the guards test the just-created object (which only contains `descriptor_id`/`uid`), so `callback`/`resource_check` are effectively never added by this method as written.

## Build — `pom.xml`
Coordinates `com.weibo:rill-flow-trigger`, packaging `jar`, `finalName rill-flow-trigger`, `maven.deploy.skip=true`, `central-publishing-maven-plugin` with `skipPublishing=true` (`rill-flow-trigger/pom.xml:8-54`). Dependencies (`rill-flow-trigger/pom.xml:24-41`):

| Dependency | Notes |
|---|---|
| `org.springframework.boot:spring-boot-starter-web` | REST controller |
| `com.weibo:rill-flow-service` | `OlympiceneFacade`, context initializer |
| `com.weibo:rill-flow-impl` | `FlowUser` |
| `org.springframework.kafka:spring-kafka` | `KafkaConsumer` |

**Covers:** `rill-flow-trigger/pom.xml`; `rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/controller/TriggerController.java`; `rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/Trigger.java`; `rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/KafkaTrigger.java`; `rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/triggers/ScheduleTrigger.java`; `rill-flow-trigger/src/main/java/com/weibo/rill/flow/trigger/util/TriggerUtil.java`
