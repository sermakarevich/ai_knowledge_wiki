> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# rill-flow-impl
**In one sentence:** `rill-flow-impl` provides the concrete service implementations behind the orchestration layer — auth, dynamic config, HTTP invocation, Redis storage clients, template CRUD, statistics, and feature switches.
## Key points
- Maven module `rill-flow-impl` (`packaging: jar`) depends on `rill-flow-service`, `rill-flow-task-template`, `jedis`, and `c3p0`, and disables deploy/publishing via `maven.deploy.skip=true` and `skipPublishing=true` (`pom.xml:34-56`, `pom.xml:60-66`).
- Request auth is a `HandlerMethodArgumentResolver` for `User` parameters that bypasses with a fixed `FlowUser(uid=127001L)` when switcher `ENABLE_AUTH_RESOLVER` is off, otherwise enforces `sign`/`ts` with a 24h (`ONE_DAY_MS`) expiry and `AuthHttpUtil.calculateSign(TreeMap, authSecret)` comparison, returning `FlowUser(uid=0L)` on success (`AuthUserResolver.java:136-148`, `AuthUserResolver.java:127-173`, `AuthUserResolver.java:179-181`).
- Outbound callback auth is added by `@Service("authHeaderGenerator")` `FlowAuthHeaderGenerator.appendRequestHeader(executionId, task, input)`, which signs only for whitelisted business IDs or `generate_auth=1/true` and always sets `X-Flow-Server` and `X-Callback-Url` headers (`FlowAuthHeaderGenerator.java:225-259`).
- Business dynamic config `BizDConfsImpl` exposes ~30 `@Value`-injected per-business maps (Redis client selection, reserve times, context limits, traffic limits, blacklists) and `getFlowDAGMaxDepth()` hard-returns `5` (`BizDConfsImpl.java:353-467`).
- Task HTTP dispatch is split between `FlowWebHttpClient` (thin Apache `CloseableHttpClient` wrapper returning `response.toString()` / `null` on error) and `HttpInvokeHelperImpl` (header/param/URL building plus retried `invokeRequest(..., maxInvokeTime)`) (`FlowWebHttpClient.java:564-605`, `HttpInvokeHelperImpl.java:1617-1709`).
- Persistence is Redis via `JedisFlowClient` (JedisPool-backed `RedisClient` with `doExecute` borrow/return/broken handling) plus MySQL for task templates via `service-mysql.xml` (`ComboPooledDataSource`, MyBatis `sqlSessionFactory`) (`JedisFlowClient.java:1044-1071`, `service-mysql.xml:2694-2725`).
- Runtime behavior is gated by 26 `AtomicBoolean` flags in `Switchers` read reflectively by `SwitcherManagerImpl.getSwitcherState(name)` (missing flag returns `false`) (`Switchers.java:2629-2657`, `SwitcherManagerImpl.java:2586-2601`).
- Web errors are centralized in `@ControllerAdvice @ResponseBody WebExceptionHandler` with pass-through codes for degraded/data-format/data-restriction and distinct HTTP statuses per handler (`WebExceptionHandler.java:667-781`).

---
## Build and wiring
Module coordinates and persistence wiring, verbatim:
```xml
<artifactId>rill-flow-impl</artifactId>
<packaging>jar</packaging>
<properties>
    <maven.deploy.skip>true</maven.deploy.skip>
</properties>
```
(`pom.xml:34-39`). Dependencies (`pom.xml:40-57`):
| groupId | artifactId |
|---|---|
| com.weibo | rill-flow-service |
| com.weibo | rill-flow-task-template |
| redis.clients | jedis |
| com.mchange | c3p0 |
Publishing is skipped (`pom.xml:60-66`):
```xml
<configuration>
    <skipPublishing>true</skipPublishing>
</configuration>
```
MySQL/MyBatis wiring (`service-mysql.xml:2694-2725`): `sqlSessionFactory` (`SqlSessionFactoryBean`, `typeAliasesPackage=com.weibo.rill.flow.task.template.dao.model`), `mybatisConfiguration` (`mapUnderscoreToCamelCase=true`, `cacheEnabled=false`, `lazyLoadingEnabled=false`, `defaultStatementTimeout=30`, `useGeneratedKeys=true`), `taskTemplateMasterDataSource` parent `taskTemplateDataSource` (`ComboPooledDataSource`, `driverClass=com.mysql.jdbc.Driver`, URLs/users from `${rill.flow.task.template.datasource...}`), pool keys `rill.flow.swap.jdbc.minPoolSize:5`, `maxPoolSize:30`, `idleConnectionTestPeriod:20`, `maxIdleTime:25`, `maxConnectionAge:60`, `breakAfterAcquireFailure:false`, `checkoutTimeout:3000`, `acquireRetryAttempts:50`, `acquireRetryDelay:1000`.
**Covers:** `rill-flow-impl/pom.xml`, `rill-flow-impl/src/main/resources/spring/service-mysql.xml`
## Auth
`AuthUserResolver implements HandlerMethodArgumentResolver` (`AuthUserResolver.java:121-122`) with constants (`AuthUserResolver.java:123-127`):
```java
private static final String SIGN = "sign";
private static final String TS = "ts";
private static final long ONE_DAY_MS = 24 * 60 * 60 * 1000L;
@Value("${rill_flow_auth_secret_key}")
private String authSecret;
```
`supportsParameter` is exactly `parameter.getParameterType() == User.class` (`AuthUserResolver.java:136-138`). Bypass path (`AuthUserResolver.java:144-148`):
```java
if (!switcherManager.getSwitcherState("ENABLE_AUTH_RESOLVER")) {
    FlowUser flowUser = new FlowUser();
    flowUser.setUid(127001L);
    return flowUser;
}
```
Otherwise: null request, empty params, or missing `sign` throw `AuthException`; `ts` older than one day throws `AUTH_EXPIRED`; server sign is `AuthHttpUtil.calculateSign(new TreeMap<>(paramsMap), authSecret)` and mismatch logs `auth failed, invalid sign, clientSign:{}, serverSign:{}, paramMap:{}` and throws `AUTH_FAILED`; success returns `FlowUser` with `uid=0L` (`AuthUserResolver.java:149-186`). Error codes (`FlowErrorCode.java:284-291`):
| name | code | message |
|---|---|---|
| AUTH_FAILED | 1 | auth failed. |
| AUTH_EXPIRED | 2 | auth expired. |
| NO_SIGN | 3 | no SIGN. |
`FlowUser implements User` holds only `Long uid` with no-arg and `FlowUser(long uid)` constructors plus `getUid()/setUid()` (`FlowUser.java:842-858`).
`FlowAuthHeaderGenerator` (`FlowAuthHeaderGenerator.java:225-238`):
```java
@Service("authHeaderGenerator")
public class FlowAuthHeaderGenerator implements AuthHeaderGenerator {
    @Value("${rill.flow.function.trigger.uri}")
    private String flowCallbackUri;
    @Value("${rill.flow.server.host}")
    private String flowServerHost;
    @Value("${rill_flow_auth_secret_key}")
    private String authSecret;
```
`appendRequestHeader(HttpHeaders httpHeaders, String executionId, TaskInfo task, Map<String, Object> input)` builds `TreeMap` with `execution_id`, `task_name`, `ts=System.currentTimeMillis()`, signs via `AuthHttpUtil.addSignToParam(paramMap, authSecret)` (and removes `generate_auth` from input) only when `executionId != null && authBusinessWhiteList.contains(ExecutionIdUtil.getBusinessId(executionId)) || "1".equals(generateAuth) || "true".equals(generateAuth)`, then always adds `X-Flow-Server` and `X-Callback-Url = flowServerHost + flowCallbackUri + "?" + paramToQueryString(paramMap)` (`FlowAuthHeaderGenerator.java:240-259`).
**Covers:** `impl/auth/AuthUserResolver.java`, `impl/auth/FlowAuthHeaderGenerator.java`, `impl/constant/FlowErrorCode.java`, `impl/model/FlowUser.java`
## Dynamic config (BizDConfs)
`BizDConfsImpl implements BizDConfs` is a `@Component @Getter @Setter` holding `resourceCheckIdToConfigBean` (`ConcurrentHashMap`) plus injected maps/sets (`BizDConfsImpl.java:349-356`). Exact `@Value` keys (`BizDConfsImpl.java:356-462`):
| field | key | default |
|---|---|---|
| redisBusinessIdToClientId | `weibo.flow.runtime.redis.storage.business.id.to.client.id` | `{:}` |
| redisServiceIdToClientId | `weibo.flow.runtime.redis.storage.service.id.to.client.id` | `{:}` |
| redisBusinessIdToFinishReserveSecond | `...business.id.to.finish.reserve.time` | `{:}` |
| redisBusinessIdToUnfinishedReserveSecond | `...business.id.to.unfinished.reserve.time` | `{:}` |
| redisBusinessIdToContextMaxLength | `...business.id.to.context.max.length` | `{:}` |
| redisBusinessIdToRuntimeSubmitContextMaxSize | `weibo.flow.business.id.to.runtime.submit.context.max.size` | `{:}` |
| redisBusinessIdToRuntimeCallbackContextMaxSize | `weibo.flow.business.id.to.runtime.callback.context.max.size` | `{:}` |
| redisBusinessIdToDAGInfoMaxLength | `...business.id.to.dag.info.max.length` | `{:}` |
| swapBusinessIdToClientId / finish / unfinished | `weibo.flow.runtime.swap.storage.business.id.to.*` | `{:}` |
| taskScoreExpWhenPop | `weibo.flow.task.score.exp.when.pop.service.id.to.exp` | `{:}` |
| runtimeRedisUsageCheckIDs | `weibo.flow.runtime.redis.storage.usage.check.ids` | `` (split `,`) |
| runtimeRedisStorageIdToMaxUsage | `weibo.flow.runtime.redis.storage.id.to.max.usage` | `{:}` |
| runtimeRedisDefaultStorageMaxUsage | `weibo.flow.runtime.redis.default.storage.max.usage` | `90` |
| runtimeRedisCustomizedStorageMaxUsage | `weibo.flow.runtime.redis.customized.storage.max.usage` | `95` |
| resourceStatusStatisticTimeInSecond | `weibo.flow.runtime.resource.status.statistic.time` | `10800` |
| resourceCheckIdToConfig | `weibo.flow.runtime.resource.check.id.to.config` | `{:}` |
| submitTrafficLimitIdToConfig | `weibo.flow.runtime.submit.traffic.limit.id.to.config` | `{:}` |
| runtimeHttpInvokeUrlBlackList | `weibo.flow.rumtime.http.invoke.url.black.list` | `/2/flow/submit.json,/2/flow/redo.json` |
| runtimeSubmitContextMaxSize | `weibo.flow.runtime.submit.context.max.size` | `10240` |
| runtimeCallbackContextMaxSize | `weibo.flow.runtime.callback.context.max.size` | `6144` |
| businessIdToStatisticLogSaveTimeInMinute / logStart/EndTimeOffsetInMinute | `weibo.flow.statistic.info.*` | `{:}` |
| sysExpFilterIgnoreLogs | `weibo.flow.sys.exp.filter.ignore.logs` | `` |
| generateAuthHeaderBusinessIds | `weibo.flow.generate.auth.header.business.ids` | `` |
| tenantDefinedTaskInvokeProfileLog | `weibo.flow.tenant.defined.task.invoke.profile.log` | `{:}` |
| weiboFlowDAGMaxDepth | `weibo.flow.dag.max.depth.config` | `5` |
| longTerm/customized/http/auth maps | `weibo.flow.long.term.storage...`, `weibo.flow.customized.storage...`, `weibo.flow.http.client...`, `weibo.flow.auth.source.to.key` | `{:}` |
Note: `getFlowDAGMaxDepth()` hard-returns `5` and ignores the injected `weiboFlowDAGMaxDepth` field (`BizDConfsImpl.java:465-467`). `@PostConstruct generateResourceCheckIdToConfigBean()` clears the bean map, returns early on empty config, otherwise `SerializerUtil.deserialize(value.getBytes(UTF_8), ResourceCheckConfig.class)` per entry with warn `BizDConfs resourceCheckIdToConfigBean fails, key:{}, value:{}` (`BizDConfsImpl.java:469-485`).
`DynamicClientConfsImpl implements DynamicClientConfs` holds exactly four `ConcurrentHashMap<String, BeanConfig>` fields: `runtimeStorage`, `longTermStorage`, `customizedStorage`, `httpConfig`, `submitConfig` (five fields counting submit) (`DynamicClientConfsImpl.java:521-527`).
**Covers:** `impl/dconfs/BizDConfsImpl.java`, `impl/dconfs/DynamicClientConfsImpl.java`
## HTTP invocation
`FlowWebHttpClient implements FlowHttpClient` uses `private static final CloseableHttpClient httpClient = HttpClients.createDefault()` (`FlowWebHttpClient.java:564-568`). Signatures and behavior (`FlowWebHttpClient.java:571-617`): `get(url, header, param, uid)` → `executeGetRequest` else log `http get error...` and return `null`; `postWithBody(url, header, param, body, uid)` → `WebHttpClientUtil.httpPost(...)` + `httpClient.execute` returning `response.toString()` else `null`; `post(url, header, param, uid)` delegates to `post(url, header, param)`; private `executeGetRequest/executePostRequest` build via `WebHttpClientUtil.httpGet/httpPost` and return `response.toString()`.
`HttpInvokeHelperImpl implements HttpInvokeHelper` injects `@Qualifier("rillFlowHttpTemplate") RestTemplate defaultRestTemplate` and `@Qualifier("authHeaderGenerator") AuthHeaderGenerator` plus `Logger httpclientaccess` (`HttpInvokeHelperImpl.java:1607-1614`). `appendRequestHeader` first delegates to `authHeaderGenerator` then adds `X-Mode: async` when `task.getTask() instanceof FunctionTask` with pattern `TASK_SCHEDULER` or `TASK_ASYNC` (`HttpInvokeHelperImpl.java:1617-1625`). `functionRequestParams(executionId, taskInfoName, resource, input)` calls `buildRequestParams` then `queryParams.put("name", taskInfoName)` (`HttpInvokeHelperImpl.java:1628-1634`). `buildRequestParams(executionId, input)` verbatim routing (`HttpInvokeHelperImpl.java:1638-1664`): seeds `queryParams`/`body` with `execution_id`; non-`Map` values → `body`; `request_config_*`/`body` → `body.putAll`; `query_params_*`/`query` → `queryParams.putAll`; `request_callback_*` → `callback`; `request_header_*`/`header` → `header`; else → `body`. `buildUrl(resource, queryParams)` only accepts `resource.isHttpResource()` (else `TaskException(ERROR_DATA_FORMAT, "scheme protocol:... unsupported")`), appends params via `URIBuilder.addParameter`, else throws `TaskException(ERROR_URI, "originalUrl value:... not http format")` (`HttpInvokeHelperImpl.java:1667-1686`). `invokeRequest(executionId, taskInfoName, url, requestEntity, method, maxInvokeTime)` loops `1..maxInvokeTime`, `GET` via `restTemplate.exchange(new URI(url), method, requestEntity, String.class)` else `postForEntity`, returns `getBody()`, always calls `postHttpProcess`; on exhaustion throws `TaskException(ERROR_INVOKE_URI, "dispatchTask http fails due to %s")` (`HttpInvokeHelperImpl.java:1689-1709`). `postHttpProcess` logs to `httpclientaccess` as `timeout method code responseLength url requestBody responseBody(truncated to 1000 via StringUtils.substring)` (`HttpInvokeHelperImpl.java:1712-1724`).
`OkHttpClientFeaturesManager implements OkHttpFeaturesManager` is a no-op (`OkHttpClientFeaturesManager.java:810-815`):
```java
public OkHttpClient.Builder addFeatures(OkHttpClient.Builder builder, HttpFeature... features) {
    return builder;
}
```
registered via SPI file containing `com.weibo.rill.flow.impl.manager.OkHttpClientFeaturesManager` (`META-INF/services/...OkHttpFeaturesManager:2668`).
**Covers:** `impl/http/FlowWebHttpClient.java`, `impl/service/HttpInvokeHelperImpl.java`, `impl/manager/OkHttpClientFeaturesManager.java`, `src/main/resources/META-INF/services/com.weibo.rill.flow.service.manager.OkHttpFeaturesManager`
## Web exception mapping
`@ControllerAdvice @ResponseBody public class WebExceptionHandler` with `PASS_THROUGH_ERROR_CODE = ImmutableSet.of(ERROR_DEGRADED, ERROR_DATA_FORMAT, ERROR_DATA_RESTRICTION)` (`WebExceptionHandler.java:667-672`). Handlers (`WebExceptionHandler.java:677-781`):
| handler | HTTP status | input | mapping |
|---|---|---|---|
| handleRequestException | 422 UNPROCESSABLE_ENTITY | TypeMismatch/ServletRequestBinding/HttpMessageConversion/MethodNotSupported/MediaType/ServletException | TypeMismatch→ERROR_DATA_FORMAT; MissingServletRequestParameter→ERROR_DATA_FORMAT (message only); HttpMessageNotReadable→ERROR_DATA_FORMAT; ServletRequestBinding→ERROR_DATA_FORMAT; MethodNotSupported/MediaType→ERROR_UNSUPPORTED; else ERROR_INTERNAL |
| handleBizException | 400 BAD_REQUEST | TaskException | pass-through with `true` flag if code in set, else plain error; logs `publish error message, executionId` |
| handleHystrixRuntimeException | 500 | HystrixRuntimeException | logs message/failureType/fallback/command/request, returns ERROR_HYSTRIX |
| handleDAGException | 500 | DAGException | `error(ex.getErrorCode(), ex.getMessage())` |
| handleSpringValidCheckException | 400 | BindException | ERROR_MISSING_PARAMETER |
| handleGeneralException | 500 | Exception/Throwable | ERROR_INTERNAL, logs `internal server error` |
**Covers:** `impl/interceptor/WebExceptionHandler.java`
## Redis and storage clients
`JedisFlowClient implements RedisClient` borrows from `JedisPool` via `doExecute(Function<Jedis,R>)` with `returnBrokenResource` on exception and `returnResource` in finally (`JedisFlowClient.java:1044-1071`). Constructors: `JedisFlowClient(String host, int port)` → `new JedisPool(host, port)`; `JedisFlowClient(JedisPool jedisPool)` (`JedisFlowClient.java:1047-1053`). Covers hash (`hmset/hmget/hgetAll/hdel/hset/hkeys/hget`), string (`get/set/setex/setnx/del/expire/exists`), set (`sadd/srem/smembers`), sorted-set (`zadd/zrem/zremrangeByScore/zrange/zrangeWithScores/zrangeByScore/zcount/zcard/zrevrangeByScoreWithScores`), `incr`, `configGet` (returns empty list), `eval` (converts String results to UTF-8 bytes via `turnStringToByteArray`), and `pipelined()` returning `Consumer<Consumer<Pipeline>>` that opens `jedis.pipelined()` in try-with-resources (`JedisFlowClient.java:1073-1352`).
`RedisClientGeneratorImpl` (`RedisClientGeneratorImpl.java:1383-1398`): `@Component("redisClientGeneratorImpl")`, `accept(targetBeanType)` true when `RedisClient.class.equals || isAssignableFrom`, `newInstance(BeanConfig)` → `new JedisFlowClient(beanConfig.getRedis().getMaster(), Integer.parseInt(beanConfig.getRedis().getPort()))`.
`RedisConfiguration` (`RedisConfiguration.java:1430-1466`): `@Value` hosts/ports `rill_flow_descriptor_redis_host/port` and `rill_flow_default_redis_host/port`; beans `descriptorRedisClient` and `dagDefaultStorageRedisClient` each build `BeanConfig+Redis{master,port}` and delegate to `redisClientGeneratorImpl.newInstance`.
`CustomizedStorageImpl implements CustomizedStorage` (`CustomizedStorageImpl.java:906-1005`): `initBucket(bucketName, fieldToValues)` writes `expire=currentSecond+reserveTime`, all fields, then `expire(bucket, reserveTime)` in one pipeline and returns `bucketName`; `store` hsets non-empty maps; `load(bucket, hGetAll, fieldNames, fieldPrefix)` filters `hkeys` by exact-name list or prefix, double-`hmget` retry when nulls appear; `remove(bucket)` dels; `remove(bucket, fieldNames)` pipeline-hdels. Default reserve `86400` via `ValueExtractor.getConfiguredValue(bucketName, getCustomizedBusinessIdToReserveSecond(), 86400)`; client lookup tries `getCustomizedServiceIdToClientId().get(serviceId)` then `getCustomizedBusinessIdToClientId().get(businessId)` (via `ExecutionIdUtil`), throws `TaskException(ERROR_DATA_RESTRICTION, "client not configured"/"type nonsupport")` when missing or not a `JedisFlowClient`.
`DagInfoDeserializeServiceImpl implements DAGInfoDeserializeService` (`DagInfoDeserializeServiceImpl.java:1507-1551`): `deserializeBaseDagInfo(List<List<byte[]>>)` returns null unless size==2 with non-empty index 1, then maps `EXECUTION_ID→executionId`, `DAG_DESCRIBER→dag`, `DAG_INVOKE_MSG→dagInvokeMsg`, `DAG_STATUS→dagStatus`, `TASK_FIELD_PREFIX*→setTask(name, TaskInfo)`; `getTaskNameToSubTasksMap` skips index 0 and filters for `[parent(2 bytes), subInfos(non-empty)]` entries, keying by `getString(parent[1])`.
**Covers:** `impl/redis/JedisFlowClient.java`, `impl/redis/RedisClientGeneratorImpl.java`, `impl/redis/RedisConfiguration.java`, `impl/redis/CustomizedStorageImpl.java`, `impl/service/DagInfoDeserializeServiceImpl.java`
## Template, URL, switcher, and statistics services
`TaskTemplateServiceImpl implements TaskTemplateService` paginates with `minPage=1, minPageSize=10, maxPageSize=500`, clamping out-of-range `page/pageSize` (`TaskTemplateServiceImpl.java:1786-1813`). Both `getTemplatePrototypes` and `getTaskTemplates` fill the page first from enabled `AbstractTaskRunner` meta entries (filtered by `nodeType/meta`, `enable`, id/name/category/type rules in `getTaskRunners`) then from `taskTemplateDAO.getTaskTemplateList` with `offset=preSize-metaSize, limit=remaining`; conversions set `nodeType meta/template`, `typeStr` from `TaskTemplateTypeEnum`, icons/fields from the matching `<category>TaskRunner` (throwing `IllegalArgumentException` on unknown category) (`TaskTemplateServiceImpl.java:1807-1981`). Create/update/enable/disable paths delegate to `taskTemplateDAO.insert/update/enable/disable` after `checkTaskTemplateDOValid`/`setTemplateDOBeforeCreate` — full bodies beyond the chunk cut are not described here.
`UrlBuildServiceImpl implements UrlBuildService` injects `rill_flow_dag_redo_uri` and `rill.flow.server.host`, and `buildRedoUrl(executionId, taskNamesString)` returns `serverHost+redoUri+?execution_id=...+(&task_names=...)`, falling back to bare `redoUrl` on `URISyntaxException` (`UrlBuildServiceImpl.java:2033-2053`).
`Switchers` holds the 26 static `AtomicBoolean` flags (`Switchers.java:2628-2658`); `SwitcherManagerImpl implements SwitcherManager` caches `Field` objects in `switcherFieldMap` and returns `atomicBoolean.get()`, `false` on `NoSuchFieldException/IllegalAccessException` with warn (`SwitcherManagerImpl.java:2582-2601`):
| flag | default |
|---|---|
| ENABLE_DAG_CONTEXT_LENGTH_CHECK / ENABLE_DAG_INFO_LENGTH_CHECK / ENABLE_FUNCTION_DISPATCH_RET_CHECK / ENABLE_RUNTIME_STORAGE_USAGE_CHECK / ENABLE_RUNTIME_RESOURCE_STATUS_CHECK / ENABLE_RUNTIME_SUBMIT_TRAFFIC_CONTROL / ENABLE_RUNTIME_SUBMIT_DAG_CHECK / ENABLE_GET_DESCRIPTOR_FROM_CACHE / ENABLE_AVIATOR_COMPILE_EXPRESSION_CACHE | true |
| ENABLE_TENANT_TASK_FLOW_AGGREGATE | false |
| ENABLE_TENANT_TASK_BUSINESS_AGGREGATE | true |
| ENABLE_FLOW_DAG_MULTI_REDO / ENABLE_FLOW_CONCURRENT_TASK_INDEPENDENT_CONTEXT / ENABLE_THREAD_ISOLATION | true |
| ENABLE_RECORD_COMPLIANCE_WHEN_TASK_FINISHED | false |
| ENABLE_FLOW_STASH / ENABLE_FLOW_STASH_SCHEDULED_TASK_POP / ENABLE_FLOW_STASH_SCHEDULED_RESOURCE_SCORE_FETCH | true |
| ENABLE_EXTREME_STRATEGY_WITH_FLOW_RESOURCE_SCORE | false |
| ENABLE_CONSERVATIVE_STRATEGY_WITH_FLOW_RESOURCE_SCORE / ENABLE_AB_RESOURCE_WHEN_STASH | true |
| ENABLE_UPDATE_TASK_SCORE_WHEN_POP | false |
| ENABLE_AUTH_RESOLVER | false |
| ENABLE_OPEN_PROMETHEUS / ENABLE_SET_INPUT_OUTPUT | true |
`SystemMonitorStatisticImpl implements SystemMonitorStatistic` uses key format `sta_rate_%s<connector>%s` (`SystemMonitorStatisticImpl.java:2116-2119`): `recordNotify(cost, executionId, notifyType)` updates execution status on SUBMIT (and init+update on REDO) then records DAG time to both `ProfileActions` and `PrometheusActions`; `recordTraversal/recordTaskRun/recordTaskCompliance/recordDAGFinish/logExecutionStatus/businessHeapMonitor/getExecutionCountByStatus/getExecutionCountByCode/getExecutionIdsByStatus/getExecutionIdsByCode` query `runtimeRedisClients` zsets (`SystemMonitorStatisticImpl.java:2133-2294`). `TenantTaskStatisticImpl implements TenantTaskStatistic` aggregates with key formats `"%s_%s"`, `"%s_task_%s_count"`, `"%s_resource_%s_count"`, `"%s_resource_%s_execute_time"`, `"%s_resource_%s_wait_time"`, `fa_%s`, `task_%s_%s_%s`, `stash_%s_%s_%s_%s`, `stash_%s_%s_%s`, expiry `180*24*3600`, and `ProfileType("tenant")`; `recordTaskRun` → `taskProfileLog(..., "submit")` + `taskRunCount` (function tasks also count `resourceName`), `dagSubmitCount/dagFinishCount/finishNotifyCount/getBusinessAggregate/getFlowAggregate/setBusinessValue` batch in-memory `fieldIncrValue` into Redis (`TenantTaskStatisticImpl.java:2355-2547`). Details past the chunk truncation points are not claimed.
**Covers:** `impl/service/TaskTemplateServiceImpl.java`, `impl/service/UrlBuildServiceImpl.java`, `impl/switcher/SwitcherManagerImpl.java`, `impl/switcher/Switchers.java`, `impl/statistic/SystemMonitorStatisticImpl.java`, `impl/statistic/TenantTaskStatisticImpl.java`
## Tests
Spock coverage present in-chunk (`FlowAuthHeaderGeneratorTest.groovy:2739-2798` signs only for whitelisted business or `generate_auth 1/true`; `BizDConfsImplTest.groovy:2831-2911` asserts parsed maps and `runtimeSubmitContextMaxSize=1024`/`callback=2048`; `JedisFlowClientTest.groovy:2926-2985` verifies `returnResource` vs `returnBrokenResource` and pipeline close; `DagInfoDeserializeServiceImplTest.groovy:3004-3052` checks conditional expire-eval and `getDagInfo` mapping; `HttpInvokeHelperImplTest.groovy:3071-3138` tables `functionRequestParams` query/body/header splits and `invokeRequest` GET/POST/null/exception paths; `TaskTemplateServiceImplTest.groovy:3163-3445` covers meta-list/template paging, CRUD, and runner filtering; `TestConfig.java:2811-2818` loads `application.properties`; `application.properties:3451-3471` supplies the `testBusiness01/02` fixture values).
**Covers:** `src/test/groovy/.../FlowAuthHeaderGeneratorTest.groovy`, `src/test/groovy/.../TestConfig.java`, `src/test/groovy/.../BizDConfsImplTest.groovy`, `src/test/groovy/.../JedisFlowClientTest.groovy`, `src/test/groovy/.../DagInfoDeserializeServiceImplTest.groovy`, `src/test/groovy/.../HttpInvokeHelperImplTest.groovy`, `src/test/groovy/.../TaskTemplateServiceImplTest.groovy`, `src/test/resources/application.properties`
## Truncated sources (not guessed)
The chunk truncates four files, so contents past the cut are not described: `impl/service/TaskTemplateServiceImpl.java` cuts mid-`checkTaskTemplateDOValid` (`10-rill-flow-impl.md:1996-1999`); `impl/statistic/SystemMonitorStatisticImpl.java` cuts mid-`initExecutionStatus` (`10-rill-flow-impl.md:2293-2295`); `impl/statistic/TenantTaskStatisticImpl.java` cuts mid-`setBusinessValue` (`10-rill-flow-impl.md:2545-2548`); `impl/service/TaskTemplateServiceImplTest.groovy` cuts mid-`checkTaskTemplateDOValid` case (`10-rill-flow-impl.md:3440-3446`).
**Covers:** `rill-flow-impl` (32 source files per `10-rill-flow-impl.md:5`)
