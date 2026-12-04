> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# rill-flow-service

**In one sentence:** rill-flow-service is the orchestration service layer that submits, dispatches, stores, monitors, and manages the lifecycle of DAG workflow executions.

## Key points

- The module builds on `olympicene-spring-boot-starter`, `olympicene-storage`, `rill-flow-interfaces`, `rill-flow-common`, and `olympicene-traversal` plus Hystrix, OkHttp, Aviator, and Prometheus dependencies (`rill-flow-service/pom.xml:36-170`).
- Task execution is fanned out by protocol: `FunctionTaskDispatcher` routes each `FunctionTask` to a per-protocol handler via `protocolDispatcherMap` keyed `function`, `http`, `https`, `rillflow`, `resource`, `resourceRef` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/dispatcher/FunctionTaskDispatcher.java:2215-2222`).
- Flow completion is observed asynchronously by `OlympiceneCallback.onEvent`, which archives DAG info plus context to long-term storage and POSTs a completion callback only on `DAG_SUCCEED`/`DAG_FAILED` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/component/OlympiceneCallback.java:626-640`).
- Submissions are gated by `DAGSubmitChecker`, which sequentially enforces runtime-storage usage, dependency resource status, traffic rate, and flow health (complete/success rate, heap) limits (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/statistic/DAGSubmitChecker.java:4801-5057`).
- Runtime state lives in a two-tier store: `RuntimeStorage` fronts Redis (`DAGRedisStorage`) with a locked swap fallback (`RuntimeSwapStorage`/`DAGPikaDAO`), while finished flows are archived by `LongTermStorage` only for configured business IDs (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/storage/RuntimeStorage.java:5544-5800`, `rill-flow-service/src/main/java/com/weibo/rill/flow/service/storage/LongTermStorage.java:5343-5474`).
- Descriptors are versioned in Redis as business → feature → alias → zset-of-md5 with gray/AB-test routing evaluated per `(uid, input)` by Aviator expressions (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/storage/dao/DAGDescriptorDAO.java:6251-6408`, `rill-flow-service/src/main/java/com/weibo/rill/flow/service/service/DAGDescriptorService.java:4125-4309`).
- Execution isolation is by sharding key: `ExecutionIsolatableExecutorService` pins `ExecutionRunnable.getExecutionId()` to one pool via `Crc32Sharding`, and `RuntimeExecutorServiceProxy` picks a per-biz pool when switcher `ENABLE_THREAD_ISOLATION` is on (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/component/ExecutionIsolatableExecutorService.java:318-384`, `rill-flow-service/src/main/java/com/weibo/rill/flow/service/component/RuntimeExecutorServiceProxy.java:774-861`).

---

## pom.xml — module wiring

Declares `artifactId` `rill-flow-service` under parent `com.weibo:rill-flow:0.1.21-SNAPSHOT` (`rill-flow-service/pom.xml:26-34`).

Key internal dependencies (`rill-flow-service/pom.xml:36-50`, `rill-flow-service/pom.xml:107-114`, `rill-flow-service/pom.xml:156-161`):

```xml
<artifactId>olympicene-spring-boot-starter</artifactId>
<artifactId>olympicene-storage</artifactId>
<artifactId>rill-flow-interfaces</artifactId>
<artifactId>rill-flow-common</artifactId>
<artifactId>olympicene-traversal</artifactId>
<artifactId>olympicene-ddl</artifactId>
```

External stack: `spring-boot-starter-web`, `spring-jdbc`, `springfox-swagger2/ui/boot-starter`, `hystrix-core/javanica/metrics-event-stream/codahale-metrics-publisher`, `metrics-statsd`, `aviator`, `java-uuid-generator`, `okhttp`, `httpclient`, `micrometer-registry-prometheus` (`rill-flow-service/pom.xml:51-170`).

## auth — AuthHeaderGenerator

Single-method extension point (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/auth/AuthHeaderGenerator.java:201-203`):

```java
void appendRequestHeader(HttpHeaders httpHeaders, String executionId, TaskInfo task, Map<String, Object> input);
```

Called by `FunctionTaskDispatcher.dispatch` before routing, and by `OlympiceneCallback.flowCompletedCallback` with `(httpHeaders, executionId, null, dagCallbackInfo.getContext())` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/dispatcher/FunctionTaskDispatcher.java:2236-2238`, `rill-flow-service/src/main/java/com/weibo/rill/flow/service/component/OlympiceneCallback.java:719`).

## component — shared runtime pieces

### CorsInterceptor

`preHandle` sets permissive CORS headers and short-circuits `OPTIONS` with `204` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/component/CorsInterceptor.java:244-257`):

```java
response.setHeader("Access-Control-Allow-Origin", "*");
response.setHeader("Access-Control-Allow-Methods", "GET, HEAD, POST, PUT, PATCH, DELETE, OPTIONS");
response.setHeader("Access-Control-Allow-Headers", "*");
if (HttpMethod.OPTIONS.toString().equals(request.getMethod())) {
    response.setStatus(HttpStatus.NO_CONTENT.value());
    return false;
}
```

### DAGToolConverter

`convertTaskInfo(TaskInfo)` returns a map with keys `name`, `status`, `contains_sub`, `next`, `invoke_msg`, `sub_group_index_to_status`, `sub_group_key_judgement_mapping`, `sub_group_index_to_identity`, `task`; `SUCCEED` is remapped to `SUCCEEDED` via `statusMapper`, and `contains_sub` is true for `FOREACH`/`CHOICE` categories (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/component/DAGToolConverter.java:292-310`).

### ExecutionIsolatableExecutorService

`execute` shards on the runnable's execution ID; non-`ExecutionRunnable` submissions get a random UUID key with a warn log (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/component/ExecutionIsolatableExecutorService.java:364-382`):

```java
public void execute(Runnable runnable) {
    choose(getShardingKey(runnable), this.executors).execute(runnable);
}
```

### FlowSchedulerJobs

Three cron jobs (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/component/FlowSchedulerJobs.java:426-440`):

| Cron | Method | Delegates to |
|---|---|---|
| `0/3 * * * * *` | `businessTimeCheck()` | `businessTimeChecker.timeCheckWithRequestId()` |
| `0/10 * * * * *` | `executionRateMonitor()` | `systemMonitorStatistic.logExecutionStatus()` |
| `0/10 * * * * *` | `tenantTaskRecord()` | `tenantTaskStatistic.setBusinessValue()` |

### OkHttpClientFactoryBean

`FactoryBean<OkHttpClient>` holding `connectTimeOut`, `readTimeOut`, `writeTimeOut`, `connectionPool`; `getObject()` applies millisecond timeouts, loads an `OkHttpFeaturesManager` via `ServiceLoader`, adds features `ACCESS_LOG, PROFILE, CONN_FAILFAST, SERVER_ERROR_FAILFAST`, and is a singleton (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/component/OkHttpClientFactoryBean.java:474-523`).

### OlympiceneCallback

Implements `Callback<DAGCallbackInfo>`; `onEvent` no-ops on null event/data, then runs async on `callbackExecutor`: always `monitorLog`, and only for `DAG_SUCCEED`/`DAG_FAILED` calls `longTermStorage.storeDAGInfoAndContext` plus `flowCompletedCallback` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/component/OlympiceneCallback.java:625-640`).

`monitorLog` splits into `logCompleteEvent` (task cost from last `InvokeTimeInfo` end−start, or DAG cost; records to both `ProfileActions` and `PrometheusActions` plus `tenantTaskStatistic.taskProfileLog(..., "complete")`) and `logTaskCode` (only `TASK_FAILED`/`TASK_SKIPPED`, records code under `"total"` and base task name) (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/component/OlympiceneCallback.java:642-690`).

Completion POST details (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/component/OlympiceneCallback.java:701-761`): resolves `CallbackConfig` (invoke-msg override else DAG default), returns early when `resourceName` is blank; builds `HttpParameter` from `callbackConfig.getInputMappings()`; body always gains `execution_id` and `dag_status`, gains `error_info` (`dag_invoke_info` + `failed_tasks_invoke_info`) on `FAILED`, and optionally `dag_info` / `data` when `fullDAGInfo` / `fullContext` are set; retries twice (`maxInvokeTime = 2`) when switcher `ENABLE_FUNCTION_DISPATCH_RET_CHECK` is on, else once.

### RuntimeExecutorServiceProxy

`execute` resolves the pool only when switcher `ENABLE_THREAD_ISOLATION` is on *and* the command is an `ExecutionRunnable`; resolution is `ExecutionIdUtil.getServiceId` → `bizDConfs.getRedisServiceIdToClientId()`, falling back to `getBusinessId` → `getRedisBusinessIdToClientId()`, else the default pool; a missing pool logs `choose by biz and type:{} not found in config` and returns null (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/component/RuntimeExecutorServiceProxy.java:826-859`).

## configuration — BeanConfig / generators

`BeanConfig` has nested `Redis {master, slave, port, threadIsolation}`, `Http {conTimeOutMs, writeTimeoutMs, readTimeoutMs, maxIdleConnections, keepAliveDurationMs, retryTimes}`, `Submit {completeRateThreshold, successRateThreshold, heapThreshold}` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/configuration/BeanConfig.java:888-917`).

`BeanGenerator<T>` contract: `accept(Class<?> targetBeanType)` + `newInstance(BeanConfig)` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/configuration/BeanGenerator.java:942-946`); `RedisClientGenerator<T> extends BeanGenerator<T>` repeats the same two methods (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/configuration/RedisClientGenerator.java:1023-1027`).

`RestTemplateGenerator.accept` matches exactly `RestTemplate.class`; `newInstance` defaults are `conTimeOutMs=500`, `writeTimeoutMs=1500`, `readTimeoutMs=1500`, `maxIdleConnections=10`, `keepAliveDurationMs=10000`, builds a `ConnectionPool`, an `OkHttpClient` via `OkHttpClientFactoryBean`, and a `RestTemplate` with six message converters (`ByteArray`, `String` UTF-8, `Resource`, `Source`, `AllEncompassingForm`, `MappingJackson2`) over `OkHttp3ClientHttpRequestFactory` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/configuration/RestTemplateGenerator.java:1075-1102`).

`BeanInitCost` (commented-out `@Component`) is a `BeanPostProcessor` recording per-bean init start time and logging `beanName:{} init cost:{}` after initialization (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/configuration/BeanInitCost.java:983-999`).

## context — DAGContextInitializer

`@Component` building `DAGContextBuilder` for four flows; submit builders attach `contextInitializeHookList`, callback/wakeup/redo builders do not (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/context/DAGContextInitializer.java:1172-1229`):

| Builder | Size source |
|---|---|
| `newSubmitContextBuilder()` | `bizDConfs.getRuntimeSubmitContextMaxSize()` |
| `newSubmitContextBuilder(businessId)` | `getRedisBusinessIdToRuntimeSubmitContextMaxSize().get(businessId)` or default |
| `newCallbackContextBuilder()` / `newWakeupContextBuilder()` / `newRedoContextBuilder()` (+`businessId` overloads) | `getRuntimeCallbackContextMaxSize()` / `getRedisBusinessIdToRuntimeCallbackContextMaxSize()` |

`DAGContextBuilder.build()` returns an empty `JSONObject` for null data, throws `TaskException(ERROR_DATA_FORMAT, identity, "context size nonsupport")` when `jsonObject.toJSONString().length() > maxSize`, then runs each `ContextInitializeHook.initialize` in order (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/context/DAGContextInitializer.java:1257-1273`). Hook interface: `T initialize(T context)` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/context/ContextInitializeHook.java:1127-1129`).

## converter — DAGDescriptorConverter

Interface maps storage ↔ processing ↔ display models (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/converter/DAGDescriptorConverter.java:1306-1311`):

```java
DAG convertDescriptorVOToDAG(DescriptorVO descriptorVO);
DAG convertDescriptorPOToDAG(DescriptorPO descriptorPO);
DescriptorVO convertDAGToDescriptorVO(DAG dag);
DescriptorPO convertDAGToDescriptorPO(DAG dag);
```

`DAGDescriptorConverterImpl` (`@Component`, uses `DAGStringParser`) defines `CONTEXT_PREFIX = "$.context"`, `INPUT_PREFIX = "$.input."`, `DAG_END_TASK_NAME = "endTask"`; `convertDescriptorPOToDAG` just parses, `convertDAGToDescriptorPO` just serializes, while the VO directions synthesize/strip `inputMappings`/`outputMappings` and the synthetic end task (rewriting `$.task.x` sources to `$.context.task.x`, wiring `next` to the end task, generating `new Mapping("$.output" + path, "$.context." + taskName + path)`) (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/converter/DAGDescriptorConverterImpl.java:1356-1531`). **Chunk truncates this file mid-method (`generateOriginInputMappingsByInput` region, chunk line ~1595); details after that point are not covered here.**

## dconfs — BizDConfs / DynamicClientConfs

`BizDConfs` declares per-business/per-service maps: `getRedisBusinessIdToClientId`, `getRedisServiceIdToClientId`, finish/unfinished reserve seconds, context/DAG-info max lengths, swap mappings, storage-usage check IDs and max usages, `getResourceCheckIdToConfigBean`, `getSubmitTrafficLimitIdToConfig`, `getRuntimeHttpInvokeUrlBlackList`, submit/callback context max sizes and their per-business overrides, statistic log windows, `getSysExpFilterIgnoreLogs`, tenant profile log config, `getFlowDAGMaxDepth`, long-term/customized/http-client mappings, `getAuthSourceToKeyMap`, `getTaskScoreExpWhenPop`, `getGenerateAuthHeaderBusinessIds` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/dconfs/BizDConfs.java:1627-1666`).

`DynamicClientConfs` exposes `getRuntimeStorage()`, `getLongTermStorage()`, `getCustomizedStorage()`, `getHttpConfig()`, `getSubmitConfig()` each as `Map<String, BeanConfig>` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/dconfs/DynamicClientConfs.java:1694-1700`).

## decorator — executor decoration

`TaskDecoratorAssembler` contract: `Runnable assembleDecorator(Runnable task)` (before/after logic `|--- B -->| real task |--- A -->|`) (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/decorator/TaskDecoratorAssembler.java:1930-1938`).

`ShareMdcFeatureDecoratorAssembler.assembleDecorator` snapshots `MDC.getCopyOfContextMap()` and restores/clears MDC around `command.run()`, reinstating the previous map in `finally` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/decorator/ShareMdcFeatureDecoratorAssembler.java:1734-1771`).

`TaskDecoratingExecutorServiceDecorator extends AbstractExecutorService` wraps an underlying pool, applies assemblers from the deque's tail inward (list head = outermost), and delegates lifecycle methods (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/decorator/TaskDecoratingExecutorServiceDecorator.java:1809-1891`).

## dispatcher — protocol fan-out

`FunctionTaskDispatcher implements DAGDispatcher`: constructor registers `protocolDispatcherMap` (`ConcurrentHashMap`) entries `function→functionDispatcher`, `http/https→httpDispatcher`, `rillflow→flowDispatcher`, `resource→resourceDispatcher`, `resourceRef→resourceRefDispatcher`; `dispatch` requires a `FunctionTask` with `resourceName` or `resource`, appends request headers, fills `parameters` defaults via `putIfAbsent`, delegates embedded `resource` objects to the `resource` handler else routes by `new Resource(name, protocol)` scheme (AB resources resolved via `functionTaskService.calculateResourceName`, recorded under ext key `calculated_resource_name`) (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/dispatcher/FunctionTaskDispatcher.java:2204-2300`).

| Dispatcher | `getName()` | Behavior |
|---|---|---|
| `FlowProtocolDispatcher` (`@Service`) | `rill-flow` | Builds `NotifyInfo` with parent execution/task/pattern, resolves sub-DAG via `dagDescriptorService.getDAG(uid, data, schemeValue)`, submits with `ignoreExist=false, dagMaxDepth`, returns `{"execution_id": ...}` (`.../dispatcher/FlowProtocolDispatcher.java:1992-2034`) |
| `FunctionProtocolDispatcher` (`@Service("functionDispatcher")`) | `function` | Builds params via `httpInvokeHelper.functionRequestParams`, merges headers, resolves method from `requestType` default `POST`, retries per `ENABLE_FUNCTION_DISPATCH_RET_CHECK`; wraps `RestClientResponseException` into `TaskException(ERROR_INVOKE_URI)`; `buildHttpEntity` serializes Map/List bodies to JSON strings for form-urlencoded POSTs (`.../dispatcher/FunctionProtocolDispatcher.java:2086-2154`) |
| `HttpProtocolDispatcher` (`@Service("httpDispatcher")`) | inherits `function` | Empty subclass of `FunctionProtocolDispatcher` (`.../dispatcher/HttpProtocolDispatcher.java:2328-2331`) |
| `ResourceProtocolDispatcher` (`@Service("resourceDispatcher")`) | `resource` | Looks up `resourceDispatcherMap` by `baseResource.getCategory()`; throws `ERROR_PROCESS_FAIL` on null resource/category (`.../dispatcher/ResourceProtocolDispatcher.java:2399-2424`) |
| `ResourceRefProtocolDispatcher` (`@Service("resourceRefDispatcher")`) | `resourceRef` | Resolves `BaseResource` via `functionTaskService.getTaskResource(uid, data, resource.getScheme())`, sets it on the task, delegates to `resourceProtocolDispatcher` (`.../dispatcher/ResourceRefProtocolDispatcher.java:2465-2486`) |

`ResourceDispatcher` interface: `String dispatch(DispatchInfo dispatchInfo)` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/dispatcher/ResourceDispatcher.java:2358-2360`).

## facade — DAGDescriptorFacade / DAGRuntimeFacade / OlympiceneFacade

`DAGDescriptorFacade` (`@Service`) manages descriptor metadata and publishes `DAGDescriptorEvent`s: `modifyBusiness/getBusiness`, `modifyFeature/getFeature`, `modifyAlias/getAlias`, `modifyGray/getGray` (+ `getABConfigKey`, `modifyFunctionAB/getFunctionAB` with `default_resource_name`/`rules`), `getVersion`, `addDescriptor` (length-checks, persists via `DAGDescriptorService.saveDescriptorVO`, publishes event with `descriptor-<biz>_<feature>_<alias>.txt` attachment), and `getDescriptor` overloads returning `descriptor_id/uid/descriptor` or a JSONObject with `tasks` keyed by name plus a `next` list (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/facade/DAGDescriptorFacade.java:2489-2755`). **Chunk truncates the tail of this file (~1316 chars); the YAML→JSON tail is not covered.**

`DAGRuntimeFacade` (`@Service`) reads/mutates runtime state: `updateDagStatus` (monotonic ordinal guard, stamps last invoke-time end, saves, then clears info+context when completed); `convertDAGInfo`/`getBasicDAGInfo` (workspace, dag_name, version, type, input_schema, dag_invoke_msg, dag_status, execution_id, process, tasks via `DAGToolConverter`, plus context and `invoke_summary`); progress = 100 when completed else weight-based (`Progress.weight/calculation` via Aviator with `params`+`taskRunningTimeInMillis`, else subgroup completion fraction, else completed/total fallback); `getContext(executionId, taskName)` returns whole context for blank/ancestor names else the `sub-context` field slice, falling back runtime → long-term (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/facade/DAGRuntimeFacade.java:2756-3024`). **Chunk truncates this file (~13607 chars); remaining methods are not covered.**

`OlympiceneFacade` (`@Service`) is the submit path: `submit(uid, descriptorId, callback, resourceCheck, data, url)` builds the submit context sized by business and records via `profileRecordService.runNotifyAndRecordProfile`; core `submit` resolves the DAG, generates the execution ID, runs `dagSubmitChecker.check`, attaches optional `CallbackConfig` notify info, puts `flow_execution_id` into context, and calls `olympicene.submit(..., DAGSettings.DEFAULT, ...)` returning `execution_id`; `finish` maps `result_type == SUCCESS` to `SUCCEED` else `FAILED` and calls `olympicene.finish`; `wakeup`/`redo`/`multiRedo`/`taskDegrade` cover resume, single and traffic-limited bulk redo (reload from long-term on `DAG_NOT_FOUND`), and degrade-flag edits (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/facade/OlympiceneFacade.java:3025-3281`). **Chunk truncates the tail of this file (~7225 chars); the degrade tail is not covered.**

## interceptor — HTTP plumbing

- `CrossOriginFilter` (`@Component implements Filter`) sets `Access-Control-Allow-Origin: *`, `Allow-Headers: Content-Type,dsf-token`, `Max-Age: 3600`, `Allow-Credentials: false`, `Allow-Methods: GET,POST,OPTIONS,HEAD,PUT` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/interceptor/CrossOriginFilter.java:3282-3334`).
- `HttpResponseBodyAdvice` (`@Order(1)`, basePackages `com.weibo.rill.flow`) wraps `HttpResponse` bodies and stamps `requestId` from `MDC("request_id")` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/interceptor/HttpResponseBodyAdvice.java:3335-3391`).
- `MapResponseBodyAdvice` (`@Order(2)`) merges `request_id` from MDC into returned maps under key `REQUEST_ID_KEY = "request_id"` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/interceptor/MapResponseBodyAdvice.java:3392-3447`).

## invoke — DAGFlowRedo / HttpInvokeHelper

`DAGFlowRedo.redoFlowWithTrafficLimit(executionIds, taskNames, rate)` no-ops on empty input, joins task names with `,`, rate-limits with Guava `RateLimiter.create(rate)`, skips when switcher `ENABLE_FLOW_DAG_MULTI_REDO` is off, and POSTs `{}` JSON to `urlBuildService.buildRedoUrl(executionId, taskNamesString)` via `FlowHttpClient` on `multiRedoExecutor` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/invoke/DAGFlowRedo.java:3448-3536`).

`HttpInvokeHelper` interface methods: `appendRequestHeader`, `functionRequestParams(executionId, taskInfoName, resource, input)`, `buildRequestParams(executionId, input)`, `buildUrl(resource, queryParams)`, `invokeRequest(executionId, taskInfoName, url, requestEntity, method, maxInvokeTime)` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/invoke/HttpInvokeHelper.java:3537-3581`).

## manager — DAGClientPool / AviatorCache / OkHttpFeaturesManager

`DAGClientPool` (`@Component implements ApplicationContextAware`) holds five concurrent maps (runtime/long-term/customized Redis clients, runtime executors, http `RestTemplate`s) with bean-name prefixes `runtimeStorage_`, `runtimeStorage_exec_`, `longTermStorage_`, `customizedStorage_`, `restTemplate_`; each `update*` is lock-guarded, skips existing names, creates beans via the matching `BeanGenerator` concurrently on `clientPoolExecutor`, and registers singletons in the Spring factory (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/manager/DAGClientPool.java:3653-3818`).

`AviatorCache` (`@Service`) caches compiled expressions in a Guava `LoadingCache` (`maximumSize=1000`); `getAviatorExpression` bypasses the cache when switcher `ENABLE_AVIATOR_COMPILE_EXPRESSION_CACHE` is off and throws `TaskException(ERROR_DATA_RESTRICTION)` on `ExecutionException` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/manager/AviatorCache.java:3582-3652`).

`OkHttpFeaturesManager.addFeatures(OkHttpClient.Builder builder, HttpFeature... features)` is the `ServiceLoader` hook consumed by `OkHttpClientFactoryBean` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/manager/OkHttpFeaturesManager.java:3819-3847`).

`JsonValueMapping extends JSONPathInputOutputMapping` (`@Service`) implements `doTransform(transform, env)` by executing the cached Aviator expression (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/mapping/JsonValueMapping.java:3848-3890`).

## plugin — CustomizedExceptionFilter / PluginLoader

`CustomizedExceptionFilter` (log4j2 `@Plugin(name="CustomizedExceptionFilter", category="Core", elementType="filter")`) ignores below-`WARN`, extracts `serviceId` from any `ExecutionIdUtil.isExecutionId` param, skips sys-profile when a message contains an entry of `SYS_IGNORE_LOGS`, and counts `dag_sys_exception_*` / `dag_tenant_exception_*` totals plus per-exception-type names in both `ProfileUtil` and Prometheus (`flow_meter_`-prefixed) (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/plugin/CustomizedExceptionFilter.java:3891-4055`).

`PluginLoader` (`@Service`, `@PostConstruct`) sets `pf4j.pluginsDir=/usr/local/rill_flow/plugins`, loads/starts a `JarPluginManager`, adds each `DispatcherExtension` to `TASK_EXTENSION_SET` and `FunctionTaskDispatcher.protocolDispatcherMap` by `getName()` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/plugin/PluginLoader.java:4056-4124`). `ProtocolPluginService.getProtocolPlugins()` lists that set as `{name, icon?, schema?}` JSONObjects (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/service/ProtocolPluginService.java:4398-4448`); `UrlBuildService` is just `String buildRedoUrl(String executionId, String taskNamesString)` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/service/UrlBuildService.java:4449-4474`).

## service — DAGDescriptorService / FunctionTaskService

`DAGDescriptorService` (`@Service`) caches `descriptorId→redisKey` (max 300, 60s); `getDAG(uid, input, id)` uses `useCache=false` ("实时取最新"), while `FunctionTaskService.getTaskResource` uses `true`; `saveDescriptorVO` validates names, requires `businessId==dag.workspace && featureName==dag.dagName`, ensures business/feature/alias exist, then persists; descriptor-ID forms are `biz:feature:alias`, `biz:feature` (gray-rule alias, default `release`), `biz:feature:md5_<md5>`; gray/AB rules are Aviator expressions over env `{uid, input}`, first sorted matching key wins (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/service/DAGDescriptorService.java:4125-4310`).

`FunctionTaskService.getTaskResource` parses `resourceName` as URI, takes `authority` as descriptor ID, loads that DAG, and picks `dag.resources` by `?name=` query param; `calculateResourceName` reads `dagABTestDAO.getFunctionAB(businessId, configKey)` and applies `getValueFromRuleMap` with the stored default (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/service/FunctionTaskService.java:4310-4397`).

## statistic — checkers and recorders

- `BusinessTimeChecker extends DefaultTimeChecker`: key property `weibo.flow.time.check.all.redis.key` (default `all_time_check_redis_key`), per-execution key via `ExecutionIdUtil.changeExecutionIdToFixedSuffix(executionId, "time_check")`, and `timeCheckWithRequestId()` stamps a random MDC `request_id` around `timeCheck()` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/statistic/BusinessTimeChecker.java:4475-4547`).
- `DAGResourceStatistic` (`@Service`): `usagePercentCache` (1000 entries, 30s) over `INFO memory`/`configGet maxmemory`; `serviceResourceCache` per-service `ResourceStatus` maps pruned by `getResourceStatusStatisticTimeInSecond()`; `updateUrlTypeResourceStatus` reads `retry_interval_seconds` from `data.sys_info` or `error_detail` and extends `resourceLimitedTime`; `updateFlowTypeResourceStatus` propagates the max limited time of the nested flow's service; `CACHED_TASK_NAME_FORMAT = "%s#%s"` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/statistic/DAGResourceStatistic.java:4548-4800`). **Chunk truncates the tail (~1287 chars).**
- `DAGSubmitChecker` (`@Service`, `DAG_INFO_MAX_LENGTH_CONFIG = 30*1024 + 600*1024`): `doCheck` order is storage-usage → resource-status → traffic (only if `ENABLE_RUNTIME_SUBMIT_TRAFFIC_CONTROL`) → flow health; storage check is skipped unless `ENABLE_RUNTIME_STORAGE_USAGE_CHECK` and consults service- then business-level client/max-usage maps; resource check is skipped unless `ENABLE_RUNTIME_RESOURCE_STATUS_CHECK`, defaulting to `SHORT_BOARD`, with `LONG_BOARD` (all limited) and `KEY_RESOURCE` variants; `getCheckRet` returns `{storage_check, resource_check, flow_check}` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/statistic/DAGSubmitChecker.java:4801-5057`). **Chunk truncates the tail (~4377 chars); traffic/flow-check tails are not covered.**
- `ProfileRecordService.runNotifyAndRecordProfile(url, id, notifyActions)` times the supplier and records success/failure to both `ProfileActions` and `PrometheusActions` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/statistic/ProfileRecordService.java:5058-5108`).
- `SystemMonitorStatistic` interface: `recordNotify/recordTraversal/recordTaskRun/recordTaskCompliance/recordDAGFinish/logExecutionStatus/businessHeapMonitor/getExecutionCountByStatus/getExecutionCountByCode/getExecutionIdsByStatus/getExecutionIdsByCode/getExecutionIds/calculateTimePeriod` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/statistic/SystemMonitorStatistic.java:5109-5172`); `TenantTaskStatistic` interface: `recordTaskRun/taskProfileLog/recordTaskStashProfileLog/recordFlowStashProfileLog/dagFinishCount/dagSubmitCount/finishNotifyCount/getBusinessAggregate/getFlowAggregate/setBusinessValue` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/statistic/TenantTaskStatistic.java:5173-5224`).
- `TrafficRateLimiter.tryAcquire(executionId, id, maxRate)` evals `traffic_rate_limit.lua` (`incrby` + 1s `expire`, returns 1 iff `max_permits >= result`) against key `rate_<id>_<yyyyMMddHHmmss>`; on error returns `true` (no limiting) (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/statistic/TrafficRateLimiter.java:5225-5302`, `rill-flow-service/src/main/resources/lua/traffic_rate_limit.lua:8565-8582`).

Switcher flags referenced in this component:

| Flag | Effect site |
|---|---|
| `ENABLE_THREAD_ISOLATION` | Per-biz executor routing (`RuntimeExecutorServiceProxy.java:829`) |
| `ENABLE_FUNCTION_DISPATCH_RET_CHECK` | 2-try invoke/callback (`FunctionProtocolDispatcher.java:2110`, `OlympiceneCallback.java:721`) |
| `ENABLE_FLOW_DAG_MULTI_REDO` | Bulk-redo gate (`DAGFlowRedo.java`) |
| `ENABLE_AVIATOR_COMPILE_EXPRESSION_CACHE` | Aviator cache bypass (`AviatorCache.java`) |
| `ENABLE_GET_DESCRIPTOR_FROM_CACHE` | Descriptor YAML cache (`DAGDescriptorDAO.java`) |
| `ENABLE_DAG_CONTEXT_LENGTH_CHECK` | Context length check (`ContextRedisDAO.java`) |
| `ENABLE_RUNTIME_SUBMIT_TRAFFIC_CONTROL` | Submit traffic gate (`DAGSubmitChecker.java`) |
| `ENABLE_RUNTIME_STORAGE_USAGE_CHECK` | Storage usage gate (`DAGSubmitChecker.java`) |
| `ENABLE_RUNTIME_RESOURCE_STATUS_CHECK` | Resource status gate (`DAGSubmitChecker.java`) |
| `ENABLE_OPEN_PROMETHEUS` | Prometheus on/off (`PrometheusUtil.java`) |

## storage — runtime, swap, long-term, DAOs

`RuntimeStorage implements DAGInfoStorage, DAGContextStorage` fans every write to both `runtimeRedisStorage` (Redis) and `runtimeSwapStorage` (Pika) via `setAction(executionId, redisOperation, swapOperation)`; reads try Redis first and backfill Redis from swap on hit (`getAction`); swap reads of full `DAGInfo` strip `children` (`new LinkedHashMap<>()`) in the basic variants; context reads filter out `SUB_CONTEXT_PREFIX` keys (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/storage/RuntimeStorage.java:5544-5800`). **Chunk truncates the tail (~2982 chars).**

`RuntimeRedisClients extends GroupedRedisClient.choose(shardingKey)`: `serviceId → getRedisServiceIdToClientId()`, else `businessId → getRedisBusinessIdToClientId()`, else default client; unknown configured client throws `TaskException(ERROR_DATA_RESTRICTION)` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/storage/RuntimeRedisClients.java:5475-5543`).

`RuntimeSwapStorage` builds `instanceId = localIp + randomUUID`, uses `RedisStorageProcedure` + `RedisDistributedLocker` with lock names `swap_lock_dag_info_<id>` / `swap_lock_context_<id>`, delegating to `DAGPikaDAO(true, ...)` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/storage/RuntimeSwapStorage.java:5801-5917`).

`LongTermStorage` wraps `DAGPikaDAO(false, ...)`; every getter first checks `bizDConfs.getLongTermStorageBusinessIdToClientId().containsKey(businessId)` and returns null/empty when unconfigured; `storeDAGInfoAndContext` saves both info and context on completion callbacks (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/storage/LongTermStorage.java:5343-5474`). `CustomizedStorage` interface: `initBucket`, `store`, `load(bucketName, hGetAll, fieldNames, fieldPrefix)`, `remove(bucket)`, `remove(bucket, fieldNames)` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/storage/CustomizedStorage.java:5303-5342`).

DAO layer (all descriptor DAOs use `@Qualifier("descriptorRedisClient")`):

| DAO | Key scheme / ops |
|---|---|
| `DAGBusinessDAO` | set `business_id`: `sadd/srem/smembers` (`.../dao/DAGBusinessDAO.java:6185-6250`) |
| `DAGFeatureDAO` | set `feature_<biz>` (`.../dao/DAGFeatureDAO.java:6409-6473`) |
| `DAGAliasDAO` | set `alias_<biz>_<feature>`; version via `zrange(version_<biz>_<feature>_<alias>, -1, -1)` → `descriptor_<biz>_<feature>_<md5>`; `getVersion` maps zset members to `{descriptor_id: <biz>:<feature>:md5_<md5>, create_time}` sorted desc (`.../dao/DAGAliasDAO.java:6082-6184`) |
| `DAGGrayDAO` | hash `gray_<biz>_<feature>` field alias → rule (`.../dao/DAGGrayDAO.java:6474-6541`) |
| `DAGABTestDAO` | set `abConfigKey_<biz>`; hash `functionAB_<biz>_<cfg>` with `default<name>` marker for the default resource; requires the default to exist before non-default rules (`.../dao/DAGABTestDAO.java:5979-6081`) |
| `DAGDescriptorDAO` | string `descriptor_<biz>_<feature>_<md5>` + zset `version_...`; Lua `VERSION_ADD` evicts oldest beyond `versionMaxCount = 300` then `zadd`+`set`; read-through Guava cache (300 entries, 60s) gated by `ENABLE_GET_DESCRIPTOR_FROM_CACHE` (`.../dao/DAGDescriptorDAO.java:6251-6408`) |
| `DAGInfoRedisDAO extends DAGInfoDAO` | finish reserve default `86400`s, unfinished `259200`s via `ValueExtractor.getConfiguredValue` on `getRedisBusinessIdToFinishReserveSecond/UnfinishedReserveSecond` (`.../dao/DAGInfoRedisDAO.java:6542-6590`) |
| `ContextRedisDAO extends ContextDAO` | same reserve defaults + `enableContextLengthCheck` from `ENABLE_DAG_CONTEXT_LENGTH_CHECK` and max `36*1024` from `getRedisBusinessIdToContextMaxLength` (`.../dao/ContextRedisDAO.java:5918-5978`) |
| `DAGPikaDAO(swapStorage, clients, bizDConfs)` | key prefixes `swap_` vs `long_`; `saveDAGInfo` splits the `dag` node into a separate descriptor keyed by content MD5; context save/get with `SUB_CONTEXT_PREFIX` filtering and field selection (`.../dao/DAGPikaDAO.java:6591-6891`). **Chunk truncates the tail (~1539 chars).** |

## trace — ContextTraceHook / tracers

`ContextTraceHook implements ContextInitializeHook<Map<String,Object>>` (`@Component`): when `tracer.isOpenTrace()`, writes `tracer.traceId()` into context key `traceId` via `TraceableContextWrapper` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/trace/ContextTraceHook.java:6892-6936`, `.../trace/TraceableContextWrapper.java:6996-7035`).

`OpenTelemetryTracer implements Tracer` reads `Span.current().getSpanContext().getTraceId()`, returning null for the invalid all-zero ID; `isOpenTrace()` is true iff env `RILL_FLOW_TRACE_ENDPOINT` is non-blank (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/trace/OpenTelemetryTracer.java:6937-6995`); `Tracer` interface: `traceId()` + `isOpenTrace()` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/trace/Tracer.java:7036-7063`).

## util — keys, IDs, metrics

- `DAGStorageKeysUtil`: constants `BUSINESS_ID="business_id"`, `MD5_PREFIX="md5_"`, `RELEASE="release"`, `DEFAULT="default"`; name rule `^[a-zA-Z0-9]+$`; key formats `feature_%s`, `alias_%s_%s`, `version_%s_%s_%s`, `gray_%s_%s`, `abConfigKey_%s`, `functionAB_%s_%s`, `descriptor_%s_%s_%s` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/util/DAGStorageKeysUtil.java:7064-7155`).
- `DescriptorIdUtil.changeDescriptorIdToBusinessId` = substring before `:` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/util/DescriptorIdUtil.java:7156-7192`).
- `ExecutionIdUtil` (135 lines): `generateExecutionId(dag)` / `generateServiceId(dag)`, `getServiceId/getBusinessId/getBusinessIdFromServiceId`, `changeExecutionIdToFixedSuffix`, `getServiceIdAndUUIDFromExecutionId`, `getSubmitTime` via `UuidUtil.timestamp`, `isExecutionId` (contains connector, no whitespace), bucket helpers with `BUCKET_NAME_PREFIX` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/util/ExecutionIdUtil.java:7193-7331`).
- `IpUtils`: IPv4 regex/validation, `IPV4 intranet ranges` 10/8, 172.16/12, 192.168/16, `ipv4ToInt/Long`, `intToIpv4`, local-address enumeration skipping loopback/virtual/down interfaces (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/util/IpUtils.java:7332-7527`).
- `JsonUtil`: shared `ObjectMapper` (+ typing copy); `parseObject` overloads (String/Class, String/TypeReference, File, JsonNode), `toJson/toJsonWithType`, `isJsonStringWithType` = starts with `[` and ends with `]` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/util/JsonUtil.java:7528-7645`).
- `ProfileActions` formats: `cost_<svc>`, `<action>_<svc>`, `flow_<svc>`, `<cat>_<svc>`, `compliance[_percentage]_<cat>_<svc>_<task>`, `sta_rate_<svc><connector><status>`, `code_<svc>_<code>_<suffix>`, `tiny_dag_<svc>`, `<urlPath>_<svc>`; types `dag_http_2xx/4xx_5xx`, `dag`, `dag_complete` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/util/ProfileActions.java:7646-7779`). `PrometheusActions` mirrors them under `METER_PREFIX="flow_meter_"` with `SUCCESS/FAIL` tags for HTTP (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/util/PrometheusActions.java:8082-8220`).
- `ProfileUtil`: in-process `accessStatistics` map of `CostStatistic`/`Counter` ring buffers flushed every `STATISTIC_PERIOD` seconds to the `profile` logger as JSON (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/util/ProfileUtil.java:7780-8081`). **Chunk truncates the tail (~1431 chars).**
- `PrometheusUtil` (`@Component implements ApplicationContextAware`): static `count` / `statisticsTotalTime` no-op unless switcher `ENABLE_OPEN_PROMETHEUS` is on (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/util/PrometheusUtil.java:8221-8328`).
- `SpringContextHelper`: `getBeanSafely` (null on miss) + programmatic `registerBean` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/util/SpringContextHelper.java:8329-8383`).
- `StashUtil`: `CONNECTOR="#"`, `buildStashTaskName = executionId + "#" + taskName`, `getIdc` from env `NAME_CONF` default `UNKNOWN` (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/util/StashUtil.java:8384-8437`).
- `UuidUtil`: time-based (`Generators.timeBasedGenerator()`) UUIDs with Gregorian-epoch (`1582-10-15`) millis conversion; `jobId()` is lowercase (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/util/UuidUtil.java:8438-8515`).
- `ValueExtractor.getConfiguredValue[ByBusinessId]` = per-business map lookup with default fallback (`rill-flow-service/src/main/java/com/weibo/rill/flow/service/util/ValueExtractor.java:8516-8564`).

## resources — lua / spring xml

`traffic_rate_limit.lua` (13 lines, quoted verbatim above in statistic) and `spring/service-httpclient.xml` (64 lines; chunk output for this file was itself cut at shell-preview line 212, so its bean definitions are not covered here) (`rill-flow-service/src/main/resources/lua/traffic_rate_limit.lua:8565-8582`, `rill-flow-service/src/main/resources/spring/service-httpclient.xml:8583-8651`).

## tests (groovy, not production behavior)

Seventeen Spock specs ship in the chunk: `OlympiceneCallbackTest`, `DAGContextInitializerTest`, `DAGDescriptorConverterImplTest`, `FunctionProtocolDispatcherTest`, `DAGDescriptorFacadeTest`, `DAGRuntimeFacadeTest`, `OlympiceneFacadeTest`, `DAGDescriptorServiceTest`, `FunctionTaskServiceTest`, `DAGResourceStatisticTest`, `DAGSubmitCheckerTest`, `DAGABTestDAOTest`, `DAGAliasDAOTest`, `DAGBusinessDAOTest`, `DAGDescriptorDAOTest`, `DAGFeatureDAOTest`, `DAGGrayDAOTest`, `DescriptorIdUtilTest` (`rill-flow-service/src/test/groovy/...:8652-11338`).

**Covers:** `rill-flow-service/pom.xml`; `service/auth/`; `service/component/` (CorsInterceptor, DAGToolConverter, ExecutionIsolatableExecutorService, FlowSchedulerJobs, OkHttpClientFactoryBean, OlympiceneCallback, RuntimeExecutorServiceProxy); `service/configuration/`; `service/context/`; `service/converter/`; `service/dconfs/`; `service/decorator/`; `service/dispatcher/`; `service/facade/`; `service/interceptor/`; `service/invoke/`; `service/manager/`; `service/mapping/`; `service/plugin/`; `service/service/`; `service/statistic/`; `service/storage/` including `storage/dao/`; `service/trace/`; `service/util/`; `src/main/resources/lua/traffic_rate_limit.lua`; `src/main/resources/spring/service-httpclient.xml`; `src/test/groovy/` specs. Truncated in the chunk (contents after the cut are not described): `converter/DAGDescriptorConverterImpl.java`, `facade/DAGDescriptorFacade.java`, `facade/DAGRuntimeFacade.java`, `facade/OlympiceneFacade.java`, `statistic/DAGResourceStatistic.java`, `statistic/DAGSubmitChecker.java`, `statistic/ProfileUtil.java` (util), `storage/RuntimeStorage.java`, `storage/dao/DAGPikaDAO.java`, and the `service-httpclient.xml` preview.
