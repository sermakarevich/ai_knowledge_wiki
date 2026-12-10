> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# rill-flow-web
**In one sentence:** rill-flow-web is the WAR-packaged Spring Boot web entrypoint that wires Olympicene executors/storage/callbacks and exposes the `/flow` REST controllers for submit/finish/trigger/descriptor/runtime/template operations (18-rill-flow-web.md:34-35, 18-rill-flow-web.md:756-764, 18-rill-flow-web.md:1416-1417).
## Key points
- rill-flow-web builds as `war` artifact `rill-flow-web` under parent `com.weibo:rill-flow:0.1.21-SNAPSHOT` and depends on `rill-flow-service`, `rill-flow-trigger`, and `rill-flow-impl` (18-rill-flow-web.md:27-35, 18-rill-flow-web.md:41-50, 18-rill-flow-web.md:82-90).
- `WebStarter` is the Spring Boot entrypoint scanning `com.weibo.rill.flow`, excluding `DataSourceAutoConfiguration`, importing `spring/web.xml` and `OlympiceneConfiguration`, with `@EnableAsync` and `@MapperScan("com.weibo.rill.flow.task.template.dao.mapper")` (18-rill-flow-web.md:756-764).
- `OlympiceneConfiguration` wires `LongTermStorage`, `OlympiceneCallback`, `FunctionTaskDispatcher`, `JsonValueMapping`, `RuntimeRedisClients`/`RuntimeStorage`, `RedisStorageProcedure`, `BusinessTimeChecker`, and `notify/traversal/runner/callback` executors, plus registers task subtypes `function/choice/foreach/pass/suspense/return` (18-rill-flow-web.md:513-529, 18-rill-flow-web.md:531-571, 18-rill-flow-web.md:574-625, 18-rill-flow-web.md:627-637).
- `BeanPostConfig` registers async statistic plugins on `SystemConfig.NOTIFY_CUSTOMIZED_PLUGINS`, `TRAVERSAL_CUSTOMIZED_PLUGINS`, `DAG_FINISH_CUSTOMIZED_PLUGINS`, `TASK_RUN_CUSTOMIZED_PLUGINS`, and `TASK_FINISH_CUSTOMIZED_PLUGINS` gated by switchers `ENABLE_FLOW_CONCURRENT_TASK_INDEPENDENT_CONTEXT` and `ENABLE_RECORD_COMPLIANCE_WHEN_TASK_FINISHED` (18-rill-flow-web.md:239-240, 18-rill-flow-web.md:270-271, 18-rill-flow-web.md:304-305, 18-rill-flow-web.md:343-344, 18-rill-flow-web.md:368-369, 18-rill-flow-web.md:252-256, 18-rill-flow-web.md:314-315).
- `FlowController` at `/flow` exposes `submit.json` (`descriptor_id`, `callback`, `resource_check`), `finish.json` (`execution_id`, `task_name`), `trigger.json` (`execution_id`, `task_name`, `status`, `context`), `wakeup.json`, `redo.json`, and `multi_redo.json` (`service_id`, `type` default `failed`), all wrapped in `profileRecordService.runNotifyAndRecordProfile` (18-rill-flow-web.md:1416-1417, 18-rill-flow-web.md:1457-1472, 18-rill-flow-web.md:1475-1493, 18-rill-flow-web.md:1495-1514, 18-rill-flow-web.md:1558-1589, 18-rill-flow-web.md:1591-1596).
- `BgController` (`/flow/bg`), `DAGDescriptorController` (`/flow/bg/manage/descriptor`), `DAGRuntimeController` (`/flow`), and `TaskTemplateController` (`/flow/template`) expose admin/descriptor/runtime/template APIs including stub `user/login.json` and `user/currentUser.json` returning `fakeToken1` admin JSON (18-rill-flow-web.md:823-824, 18-rill-flow-web.md:956-971, 18-rill-flow-web.md:973-990, 18-rill-flow-web.md:1042-1044, 18-rill-flow-web.md:1238-1239, 18-rill-flow-web.md:1638-1639).
- Defaults live in `application.properties` (`rill_flow_descriptor_redis_host/port`, `rill_flow_default_redis_host/port`, `rill.flow.server.host=http://127.0.0.1:8080`, `rill_flow_dag_redo_uri=/flow/redo.json`, `rill.flow.function.trigger.uri=/flow/trigger.json`, submit context max `1048576`) with auto-config via `spring.factories` pointing at `OlympiceneConfiguration` (18-rill-flow-web.md:1728-1754, 18-rill-flow-web.md:1721-1722).
---
## Build packaging
Maven coordinates and packaging are verbatim (18-rill-flow-web.md:27-38):

```xml
<artifactId>rill-flow-web</artifactId>
<packaging>war</packaging>
```

Parent is verbatim (18-rill-flow-web.md:27-31):

```xml
<artifactId>rill-flow</artifactId>
<groupId>com.weibo</groupId>
<version>0.1.21-SNAPSHOT</version>
```

Direct module dependencies (18-rill-flow-web.md:41-50, 18-rill-flow-web.md:82-95):

| artifactId | version / note |
|---|---|
| `rill-flow-service` | `${project.version}` (18-rill-flow-web.md:41-45) |
| `rill-flow-trigger` | `${project.version}` (18-rill-flow-web.md:46-50) |
| `rill-flow-impl` | default version, excludes `redis.clients:jedis` (18-rill-flow-web.md:82-90) |
| `redis.clients:jedis` | `4.4.3` (18-rill-flow-web.md:91-95) |

Other dependencies present: `spring-kafka`, `reflections:0.9.10`, `commons-beanutils:1.9.4` (excludes `commons-collections`), `commons-collections4`, `snakeyaml:2.0`, `spring-boot-starter-actuator`, `micrometer-registry-prometheus`, `spring-context`, `spring-boot-autoconfigure` (18-rill-flow-web.md:51-75, 18-rill-flow-web.md:77-80, 18-rill-flow-web.md:97-112). Publishing is disabled via `central-publishing-maven-plugin` with `<skipPublishing>true</skipPublishing>` (18-rill-flow-web.md:114-124).

## Web entrypoint
`WebStarter` annotations are verbatim (18-rill-flow-web.md:756-764):

```java
@SpringBootApplication(scanBasePackages = {"com.weibo.rill.flow"}, exclude = {DataSourceAutoConfiguration.class})
@ImportResource({"classpath:spring/web.xml"})
@EnableAsync
@MapperScan("com.weibo.rill.flow.task.template.dao.mapper")
@Import(OlympiceneConfiguration.class)
public class WebStarter extends SpringBootServletInitializer {
    public static void main(String[] args) {
        SpringApplication.run(WebStarter.class, args);
    }
}
```

## Spring configuration
### BeanPostConfig statistic plugins
`BeanPostConfig` is `@Configuration` with constant `EXECUTION_ID = "executionId"` (18-rill-flow-web.md:184-187). It wires `flowDispatcher.setOlympicene(olympicene)` and `businessTimeChecker.setTimeCheckRunner(timeCheckRunner)` (18-rill-flow-web.md:196-208).

Notify plugin records `recordNotify(executionCost, executionId, notifyType)` plus `finishNotifyCount` on `FINISH` and `dagSubmitCount` on `SUBMIT` (18-rill-flow-web.md:211-240). Traversal plugin syncs `ENABLE_FLOW_CONCURRENT_TASK_INDEPENDENT_CONTEXT` switcher into `ContextHelper.isIndependentContext()` and records `recordTraversal(executionCost, executionId)` (18-rill-flow-web.md:242-271). DAG-finish plugin records `recordDAGFinish(executionId, executionCost, dagStatus, dagInfo)` and `dagFinishCount` (18-rill-flow-web.md:281-305). Task-run plugin records `recordTaskRun(executionCost, executionId, taskInfo)` on both `systemMonitorStatistic` and `tenantTaskStatistic` (18-rill-flow-web.md:346-369). Task-finish compliance plugin is gated by `ENABLE_RECORD_COMPLIANCE_WHEN_TASK_FINISHED`, computes `actualCost = endTime - startTime` and `timeoutPartPercentage = (actualCost - expectedCost) * 100 / expectedCost`, and records `recordTaskCompliance` (18-rill-flow-web.md:307-344). Truncated: tail of `getParam` helper is cut after `filter(it -> paramType.isAssignableFrom(it.getClass()))` with 515 characters missing, so its return/fallback is not visible (18-rill-flow-web.md:371-378).

### NormalConfig executors
Three beans, each wrapped in `TaskDecoratingExecutorServiceDecorator` with `ShareMdcFeatureDecoratorAssembler` (18-rill-flow-web.md:411-443):

| Bean | Thread factory | core/max, keepAlive, queue, rejection |
|---|---|---|
| `clientPoolExecutor` | `flow-client-%d` | `100/100`, `100000` ms, `LinkedBlockingQueue(100)`, `CallerRunsPolicy` (18-rill-flow-web.md:413-421) |
| `multiRedoExecutor` | `flow-redo-%d` | `3/100`, `100000` ms, `LinkedBlockingQueue(60000)`, `CallerRunsPolicy` (18-rill-flow-web.md:424-431) |
| `statisticExecutor` | `olympicene-statistic-%d` | `20/100`, `100000` ms, `LinkedBlockingQueue(10000)`, `AbortPolicy` (18-rill-flow-web.md:434-442) |

### OlympiceneConfiguration wiring
Bean methods and exact signatures (18-rill-flow-web.md:513-571):

```java
LongTermStorage longTermStorage(BizDConfs bizDConfs, DAGClientPool dagClientPool)
Callback<DAGCallbackInfo> dagCallback(HttpInvokeHelper httpInvokeHelper, LongTermStorage longTermStorage, JSONPathInputOutputMapping inputOutputMapping, ExecutorService callbackExecutor, TenantTaskStatistic tenantTaskStatistic, SwitcherManager switcherManagerImpl)
DAGDispatcher dagTaskDispatcher(FunctionTaskDispatcher functionTaskDispatcher)
JSONPathInputOutputMapping inputOutputMapping()  // returns new JsonValueMapping()
RuntimeRedisClients runtimeRedisClients(BizDConfs bizDConfs, DAGClientPool dagClientPool, RedisClient defaultRedisClient)
RuntimeStorage runtimeStorage(...) // bean names {"dagInfoStorage", "dagContextStorage"}
DAGStorageProcedure dagStorageProcedure(RedisClient redisClient) // instanceId = IpUtils.getLocalIpv4Address() + UUID no-dash + RedisDistributedLocker
BusinessTimeChecker timeChecker(RedisClient redisClient)
```

Executor beans (18-rill-flow-web.md:574-625):

| Bean | Implementation |
|---|---|
| `notifyExecutor` | `RuntimeExecutorServiceProxy(bizDConfs, dagClientPool.getRuntimeExecutorClientMapping(), SameThreadExecutorService.INSTANCE)` (18-rill-flow-web.md:574-582) |
| `traversalExecutor` | `olympicene-traversal-%d`, `20/100`, queue `1000`, `AbortPolicy`, wrapped in `RuntimeExecutorServiceProxy` (18-rill-flow-web.md:584-599) |
| `runnerExecutor` | `olympicene-taskRun-%d`, `30/100`, queue `6000`, `AbortPolicy`, wrapped in `RuntimeExecutorServiceProxy` (18-rill-flow-web.md:601-615) |
| `callbackExecutor` | `olympicene-callback-%d`, `30/100`, queue `6000`, `AbortPolicy` (18-rill-flow-web.md:617-625) |

Subtype registration at `@PostConstruct` is verbatim (18-rill-flow-web.md:627-637):

```java
ObjectMapperFactory.registerSubtypes(
    new NamedType(FunctionTask.class, "function"),
    new NamedType(ChoiceTask.class, "choice"),
    new NamedType(ForeachTask.class, "foreach"),
    new NamedType(PassTask.class, "pass"),
    new NamedType(SuspenseTask.class, "suspense"),
    new NamedType(ReturnTask.class, "return")
);
```

### SwaggerConfig
`Docket` scans only `com.weibo.rill.flow.controller` with info title `rill-flow接口文档`, description `接口文档描述`, version `1.0.0` (18-rill-flow-web.md:688-704). It also defines a `WebMvcEndpointHandlerMapping` bean merging web/servlet/controller endpoints with `EndpointMapping(basePath)` and `shouldRegisterLinksMapping` based on discovery-enabled plus basePath/management-port check (18-rill-flow-web.md:706-721).

## Controllers
### FlowController (`/flow`)
Class prefix is `@RequestMapping("/flow")` with constants `EXECUTION_ID="execution_id"`, `TASK_NAME="task_name"`, `TASK_NAMES="task_names"`, `SERVICE_ID="service_id"`, `TYPE="type"`, `CODE="code"`, `PASSTHROUGH="passthrough"` (18-rill-flow-web.md:1416-1424).

| Endpoint | Exact parameters |
|---|---|
| `submit.json` POST | `descriptor_id`, `callback?`, `resource_check?`, body `data?`; builds context via `dagContextInitializer.newSubmitContextBuilder(businessId).withData(data).withIdentity(descriptorId)` and calls `olympiceneFacade.submit` (18-rill-flow-web.md:1457-1472) |
| `finish.json` POST | `execution_id`, `task_name`, body `result`; wraps as `response` + `result_type` (default `SUCCESS`) + `passthrough{execution_id,task_name}`, calls `olympiceneFacade.finish` (18-rill-flow-web.md:1475-1493) |
| `trigger.json` GET/POST | `execution_id`, `task_name`, `status?`, `context?` query string plus body `context?`; merges via `parseTriggerContext`; suspense category calls `wakeup`, else `finishFunction` with `result_type = status ?? SUCCESS` and `passthrough{execution_id,task_name}` (18-rill-flow-web.md:1495-1555) |
| `wakeup.json` POST | `execution_id`, `task_name`, body `data?`; throws `ERROR_DATA_FORMAT` when `task_name` empty; calls `olympiceneFacade.wakeup` (18-rill-flow-web.md:1558-1574) |
| `redo.json` POST | `execution_id`, `task_names?` list, body `data?`; calls `olympiceneFacade.redo` (18-rill-flow-web.md:1576-1589) |
| `multi_redo.json` POST | `service_id`, `type` default `failed` (truncated after this point) (18-rill-flow-web.md:1591-1596) |

All above wrap the action in `profileRecordService.runNotifyAndRecordProfile("<name>.json", <id>, <supplier>)` (18-rill-flow-web.md:1471-1472, 18-rill-flow-web.md:1492-1493, 18-rill-flow-web.md:1513-1514, 18-rill-flow-web.md:1573-1574, 18-rill-flow-web.md:1588-1589). Truncated: `FlowController.java` is cut at `multi_redo.json` params (`service_id`, `type`) with 12882 further characters missing, so remaining endpoints/helpers of that file are not visible (18-rill-flow-web.md:1591-1597).

### DAGRuntimeController (`/flow`)
Class prefix `@RequestMapping("/flow")` with `EXECUTION_ID="execution_id"` (18-rill-flow-web.md:1238-1240).

| Endpoint | Behavior |
|---|---|
| `complete.json` POST | `execution_id`, `success` default `true`; sets `SUCCEED`/`FAILED`; returns `{"code":"0","message":"success"}` or `{"code":"-1","message":e.getMessage()}` (18-rill-flow-web.md:1245-1255) |
| `service_check.json` GET | returns `{"ret":"ok"}` (18-rill-flow-web.md:1257-1260) |
| `get.json` GET | `execution_id`, `brief` default `false`; returns `{"ret": getBasicDAGInfo}` (18-rill-flow-web.md:1262-1267) |
| `get_by_parent.json` GET | `execution_id`, `parent`, `group_index` (18-rill-flow-web.md:1269-1275) |
| `convert.json` POST | body `dagDescriptor?`; returns `convertDAGInfo` (18-rill-flow-web.md:1277-1281) |
| `get_context.json` GET | `execution_id?`; empty returns `{"code":-1,"msg":"executionId is empty!"}` (18-rill-flow-web.md:1283-1291) |
| `get_sub_context.json` GET | `execution_id?`, `parent?`, `group_index?`; missing returns `code -1 "executionId or parent is empty or missing group_index!"` (18-rill-flow-web.md:1293-1304) |
| `mapping_evaluation.json` POST | `type?`, `mapping_rules?`, `execution_id?`, `task_name?`, body `data?` (defaults `{}`) (18-rill-flow-web.md:1306-1315) |
| `function_dispatch_params.json` POST | `execution_id?`, `task_name?`, body `data?` (defaults `{}`) (18-rill-flow-web.md:1317-1324) |
| `dependency_check.json` GET/POST | `descriptor_id?`, body `descriptor?` (18-rill-flow-web.md:1326-1331) |
| `runtime_dependent_resources.json` GET | `service_ids` list; empty throws `ERROR_DATA_FORMAT "service_ids cannot empty"` (18-rill-flow-web.md:1333-1342) |
| `clear_runtime_resources.json` POST | `service_id`, `clear_all` default `false`, `resource_names?` (18-rill-flow-web.md:1344-1350) |
| `business_invoke_summary.json` GET | `business_key` (18-rill-flow-web.md:1352-1356) |

### BgController (`/flow/bg`)
Class prefix `@RequestMapping("/flow/bg")`, tag `管理后台接口`, field `rill_flow_trace_query_host` default empty (18-rill-flow-web.md:821-828). Endpoints: `get_descriptor.json?id` returns `{data,message,success:true}` (18-rill-flow-web.md:851-859); `get_descriptor_ids.json?current&pageSize` walks `dagBusinessDAO/dagFeatureDAO/dagAliasDAO`, builds `DAGRecord(businessId,featureId,alias,descriptorId,createTime,updateTime)` sorted by `createTime` desc, returns `{items,total}` (18-rill-flow-web.md:868-899); `get_execution_ids.json` params `id?`, `business?`, `feature?`, `status?`, `code?`, `startTime` default `0`, `endTime?`, `page` default `1`, `pageSize` default `20` delegates to `dagRuntimeFacade.getExecutionIds` (18-rill-flow-web.md:910-924); `get_execution.json?id` returns `{data,message,success:true}` plus `trace_url = traceQueryHost + "/trace/" + traceId` when host configured (18-rill-flow-web.md:932-953). Stub auth endpoints return hardcoded admin JSON with `"token": "fakeToken1"`: `user/login.json` POST logs `userName/password` (18-rill-flow-web.md:956-971); `user/currentUser.json` GET includes `homePath /flow-definition/list` (18-rill-flow-web.md:973-990). `get_business_options.json` GET returns `{business_ids: [{id,name}]}` (18-rill-flow-web.md:993-998).

### DAGDescriptorController (`/flow/bg/manage/descriptor`)
Class prefix `@RequestMapping("/flow/bg/manage/descriptor")` with `FUNCTION_AB_PROTOCOLS = {rillflow, http, https, resourceRef}` (18-rill-flow-web.md:1042-1044). Endpoints all take `User flowUser` plus (18-rill-flow-web.md:1049-1195): `modify_business.json` POST (`add`, `business_id`); `get_business.json` GET; `modify_feature.json` POST (`add`, `business_id`, `feature_name`); `get_feature.json` GET (`business_id`); `modify_alias.json` POST (`add`, `business_id`, `feature_name`, `alias`); `get_alias.json` GET (`business_id`, `feature_name`); `modify_gray.json` POST (`identity?`, `add`, `business_id`, `feature_name`, `alias`, `gray_rule?`, throws when `add && grayRule` blank); `get_gray.json` GET (`business_id`, `feature_name`); `get_ab_key.json` GET (`business_id`); `modify_function_ab.json` POST (`identity?`, `add`, `business_id`, `config_key`, `resource_name`, `ab_rule?`, validates `ab_rule` non-blank on add and `resourceName.split(Resource.CONNECTOR)[0]` in allowed protocols); `get_function_ab.json` GET (`business_id`, `config_key`); `get_version.json` GET (`business_id`, `feature_name`, `alias`); `add_descriptor.json` POST (`identity?`, `business_id`, `feature_name`, `alias`, body `descriptor` yaml); `get_descriptor.json` GET/POST (`uid?`, `descriptor_id`, body `data?`) (18-rill-flow-web.md:1049-1195).

### TaskTemplateController (`/flow/template`)
Class prefix `@RequestMapping("/flow/template")`, tag `任务模板相关接口` (18-rill-flow-web.md:1636-1639). Endpoints: `get_meta_data_list.json` GET returns `{data: metaDataList}` (18-rill-flow-web.md:1643-1650); `get_template_prototypes.json` GET and `get_task_templates.json` GET share params `page` default `1`, `page_size` default `500`, `id?`, `name?`, `category?`, `type?`, `node_type?`, `enable?` built into `TaskTemplateParams(id,name,category,type,nodeType,enable)` and return `{data: [...]}` (18-rill-flow-web.md:1652-1686); `disable_task_template.json` / `enable_task_template.json` POST (`id`) return `{code: num>0?0:1}` (18-rill-flow-web.md:1688-1700); `create_task_template.json` POST (body `taskTemplate`) returns `{code:0,data:{id}}` (18-rill-flow-web.md:1702-1707); `update_task_template.json` POST (body `taskTemplate`) returns `{code: num>0?0:1}` (18-rill-flow-web.md:1709-1714).

## Runtime resources and logging
`spring.factories` enables `com.weibo.rill.flow.configuration.OlympiceneConfiguration` (18-rill-flow-web.md:1718-1723). Key `application.properties` entries (18-rill-flow-web.md:1728-1754):

| Key | Value |
|---|---|
| `spring.main.allow-bean-definition-overriding` | `true` (18-rill-flow-web.md:1728) |
| `rill_flow_descriptor_redis_host/port` | `127.0.0.1` / `6379` (18-rill-flow-web.md:1731-1732) |
| `rill_flow_default_redis_host/port` | `127.0.0.1` / `6379` (18-rill-flow-web.md:1735-1736) |
| `management.endpoints.web.exposure.include` | `metrics,prometheus` with `metrics.enabled=true`, tag `application=rill-flow-web` (18-rill-flow-web.md:1738-1740) |
| `rill.flow.server.host` | `http://127.0.0.1:8080` (18-rill-flow-web.md:1742) |
| `rill_flow_dag_redo_uri` | `/flow/redo.json` (18-rill-flow-web.md:1744) |
| `rill.flow.function.trigger.uri` | `/flow/trigger.json` (18-rill-flow-web.md:1745) |
| `rill_flow_auth_secret_key` | `a819796893fad1350e6bc17548e8f02e` (18-rill-flow-web.md:1747) |
| `weibo.flow.runtime.submit.context.max.size` | `1048576` (18-rill-flow-web.md:1749) |
| `spring.mvc.pathmatch.matching-strategy` | `ant_path_matcher` (18-rill-flow-web.md:1750) |
| `rill.flow.task.template.datasource.jdbc.master.url/user/password` | `jdbc:mysql://rill-flow-mysql:3306/rill_flow?...`, `root` / `secret` (18-rill-flow-web.md:1752-1754) |

`bootstrap.properties` sets `spring.application.name=rill_flow_web` (18-rill-flow-web.md:1757-1761); `log4j2.component.properties` sets `log4j2.formatMsgNoLookups=True` (18-rill-flow-web.md:1763-1767). `log4j2.xml` is `Configuration status="warn" name="rill-flow"` with `CustomizedExceptionFilter` and appenders `console-log`, `debug-log`, `info-log`, `access-log`, `warn-log`, `api-log`, `profile-log`, `rpc-log`, `http-access` (hourly/daily rolling) and loggers for `com.weibo.rill.flow`/`com.rill` info, `serviceStatsLog`/`accessLog` rpc, `profile`, `warn`, `error`, root warn (18-rill-flow-web.md:1789-1799, 18-rill-flow-web.md:1800-1883, 18-rill-flow-web.md:1885-1926). `spring/web-mvc.xml` defines `mappingObjectMapper = ObjectMapperFactory.createMvcObjectMapper` and `authResolver = AuthUserResolver` wired as MVC argument resolver (18-rill-flow-web.md:1954-1968); `spring/web.xml` imports `web-mvc.xml`, `service-httpclient.xml`, `service-mysql.xml` (18-rill-flow-web.md:1996-2000); `WEB-INF/web.xml` display-name is `Archetype Created Web Application` (18-rill-flow-web.md:2003-2013).

## Tests
`DAGRuntimeControllerTest` mocks `DAGRuntimeFacade`: `complete` returns `["code":"0","message":"success"]` for both statuses, and `["code":"-1","message":"test exception message"]` when `updateDagStatus` throws (18-rill-flow-web.md:2015-2048). `TaskTemplateControllerTest` covers `getMetaDataList`, `getTaskTemplates` valid/invalid, `disable/enable` returning `code 0/1`, and `create/update` returning `code 0` with `data.id` or `code 0/1` (18-rill-flow-web.md:2081-2175).

**Covers:** rill-flow-web pom, configuration/BeanPostConfig/NormalConfig/OlympiceneConfiguration/SwaggerConfig/WebStarter, controllers Bg/DAGDescriptor/DAGRuntime/Flow/TaskTemplate, resources spring.factories/application.properties/bootstrap.properties/log4j2/web-mvc/web.xml, tests DAGRuntimeControllerTest/TaskTemplateControllerTest (18-rill-flow-web.md:5-6, 18-rill-flow-web.md:129-766, 18-rill-flow-web.md:768-1716, 18-rill-flow-web.md:1718-2013, 18-rill-flow-web.md:2015-2177)
