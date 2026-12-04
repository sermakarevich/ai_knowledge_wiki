> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# rill-flow-interfaces
**In one sentence:** rill-flow-interfaces is the shared `jar` module that defines the DAG task/resource/strategy model POJOs, the PF4J dispatcher extension point, the HTTP client contract plus its Apache HttpClient implementation, and the request-building utilities consumed by the engine and plugins.
## Key points
- Packs as `jar` artifact `rill-flow-interfaces` under parent `com.weibo:rill-flow:0.1.21-SNAPSHOT` with dependencies on `fastjson`, `jackson-annotations`, `httpclient`, `pf4j`, and `spring-core` (rill-flow-interfaces/pom.xml:25-56).
- Defines the PF4J dispatcher plugin contract `DispatcherExtension extends ExtensionPoint` with `handle(Resource, DispatchInfo)`, `getName()`, and default `getIcon()` / `getSchema()` (dispatcher/DispatcherExtension.java:88-96).
- Provides the HTTP invocation contract `FlowHttpClient` with `get(url, header, param, uid)`, `postWithBody(url, header, param, body, uid)`, and two `post(...)` overloads, implemented by `RillFlowWebHttpClient` over Apache `CloseableHttpClient` returning `null` on logged exceptions (http/FlowHttpClient.java:154-164, http/RillFlowWebHttpClient.java:202-253).
- Defines the runtime task graph node `TaskInfo` holding a `BaseTask`, `name`, `routeName`, `taskStatus`, sub-group maps, `taskInvokeMsg`, and `next`/`parent`/`children`/`dependencies` references plus `update`, `doUpdate(depth<=3)`, and cycle-checked `cloneToSave` (model/task/TaskInfo.java:1068-1186).
- Defines the static task descriptors `BaseTask` (abstract, `subTasks()`) and `FunctionTask` (`@JsonTypeName("function")`, `resourceName`/`resource`/`pattern`/`retry`/`successConditions`/`failConditions`) with Jackson `@JsonTypeInfo(property="category")` polymorphic binding (model/task/BaseTask.java:808-831, model/task/FunctionTask.java:927-984).
- Defines the per-task strategy knobs `Retry`, `Timeline`, `Progress`, and `Degrade`, and the dispatch envelope `DispatchInfo{executionId, taskInfo, input, headers}` (model/strategy/Retry.java:703-719, model/strategy/Timeline.java:751-767, model/strategy/DispatchInfo.java:613-620).
- Splits outbound function-call parameters in `HttpUtil` by key prefix (`query_params_`, `request_config_`, `request_callback_`, else `data`) with fixed `execution_id`/`group_id`/`name` wiring, and builds form-encoded `HttpPost` / query-string `HttpGet` in `WebHttpClientUtil` (utils/HttpUtil.java:1465-1506, utils/WebHttpClientUtil.java:1549-1599).
---
## Build packaging and dependencies
`rill-flow-interfaces/pom.xml:25-60`:
```xml
<parent>
    <groupId>com.weibo</groupId>
    <artifactId>rill-flow</artifactId>
    <version>0.1.21-SNAPSHOT</version>
</parent>
<artifactId>rill-flow-interfaces</artifactId>
<packaging>jar</packaging>
```
| Dependency | Artifact (from `pom.xml:34-55`) |
|---|---|
| JSON | `com.alibaba:fastjson` |
| JSON annotations | `com.fasterxml.jackson.core:jackson-annotations` |
| HTTP | `org.apache.httpcomponents:httpclient` |
| Plugins | `org.pf4j:pf4j` |
| Spring | `org.springframework:spring-core` |
```xml
<build>
    <finalName>rill-flow-interfaces</finalName>
</build>
```

## Dispatcher extension point
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/dispatcher/DispatcherExtension.java:82-96`:
```java
public interface DispatcherExtension extends ExtensionPoint {
    String handle(Resource resource, DispatchInfo dispatchInfo);

    String getName();

    default String getIcon() { return null; }

    default String getSchema() { return null; }
}
```
- Takes `com.weibo.rill.flow.interfaces.model.resource.Resource` and `com.weibo.rill.flow.interfaces.model.strategy.DispatchInfo`, returns `String` (DispatcherExtension.java:84-89).

## Executor
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/executor/ThreadPoolHolder.java:125-128`:
```java
public class ThreadPoolHolder {
    @Getter
    private static final ThreadPoolExecutor threadPoolExecutor = (ThreadPoolExecutor) Executors.newFixedThreadPool(50);
}
```
- Single static fixed pool of size `50` exposed via Lombok `@Getter` (ThreadPoolHolder.java:120-127).

## HTTP client contract and implementation
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/http/FlowHttpClient.java:154-164`:
```java
public interface FlowHttpClient {
    String get(String url, Map<String, String> header, Map<String, Object> param, Long uid);
    String postWithBody(String url, Map<String, String> header, Map<String, Object> param, String body, Long uid);
    String post(String url, Map<String, String> header, Map<String, Object> param, Long uid);
    String post(String url, Map<String, String> header, Map<String, Object> param);
}
```
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/http/RillFlowWebHttpClient.java:201-214`:
```java
public class RillFlowWebHttpClient implements FlowHttpClient {
    private static final CloseableHttpClient DEFAULT_HTTP_CLIENT = HttpClients.createDefault();
    private CloseableHttpClient httpClient;
    public RillFlowWebHttpClient() {
        this.httpClient = DEFAULT_HTTP_CLIENT;
    }
    public RillFlowWebHttpClient(CloseableHttpClient httpClient) {
        this.httpClient = httpClient;
    }
```
- `get(...)` delegates to `executeGetRequest(url, param, header)` via `WebHttpClientUtil.httpGet`, logs `http get error. url:{}, header:{}, param:{}, uid:{}` and returns `null` on exception (RillFlowWebHttpClient.java:217-224, 255-261).
- `postWithBody(...)` builds via `WebHttpClientUtil.httpPost(url, header, param, body)`, executes, converts with `httpEntityToString(entity)` (`EntityUtils.toString(entity)`, `null` when entity is `null`); logs `http post with body error...` and returns `null` on exception (RillFlowWebHttpClient.java:227-238, 271-277).
- `post(url, header, param, uid)` delegates to `post(url, header, param)`; the 3-arg form delegates to `executePostRequest` (`httpPost(url, header, param, null)`), logs `http post error...`, returns `null` on exception (RillFlowWebHttpClient.java:241-253, 263-269).

## Model — exception
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/exception/DAGException.java:305-330`:
```java
public class DAGException extends RuntimeException {
    private final int errorCode;
    public DAGException(int errorCode, String message) { super(message); this.errorCode = errorCode; }
    public DAGException(int errorCode, Throwable cause) { super(cause); this.errorCode = errorCode; }
    public DAGException(int errorCode, String message, Throwable cause) { super(message, cause); this.errorCode = errorCode; }
}
```
- Code-prefix convention in comment: `303xx` core, `304xx` ddl, `305xx` storage, `306xx` traversal (DAGException.java:307-312).

## Model — HTTP parameter envelope
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/http/HttpParameter.java:360-367`:
```java
@Builder
@Data
public class HttpParameter {
    private Map<String, Object> queryParams;
    private Map<String, Object> body;
    private Map<String, Object> callback;
    private Map<String, String> header;
}
```

## Model — mapping rule
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/mapping/Mapping.java:415-426`:
```java
public class Mapping {
    private String reference;
    private Boolean tolerance;
    private String source;
    private String transform;
    private String target;
    private String variable;
    public Mapping(String source, String target) {
        this.source = source;
        this.target = target;
    }
```
- Semantics from class Javadoc: copy value at `source` JSON-path key onto `target` JSON-path key, e.g. input `{"key1":"value1"}` with `source:'key1', target:'key3'` yields `{"key1":"value2","key3":"value1"}` in context (Mapping.java:400-413).
- `equals`/`hashCode` cover `reference, source, transform, target, variable` only (excludes `tolerance`) (Mapping.java:428-442).

## Model — resources
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/resource/BaseResource.java:476-485`:
```java
@JsonTypeInfo(use = JsonTypeInfo.Id.NAME, include = JsonTypeInfo.As.EXISTING_PROPERTY, property = "category", visible = true)
public class BaseResource {
    private String name;
    private List<Mapping> inputMappings;
    private String category;
}
```
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/resource/Resource.java:513-547`:
```java
public class Resource {
    public static final String CONNECTOR = "://";
    private final String resourceName;
    private String schemeProtocol;
    private final String schemeValue;
    public Resource(String resourceName) {
        this.resourceName = resourceName;
        int connectorIndex = resourceName.indexOf(CONNECTOR);
        this.schemeProtocol = connectorIndex == -1 ? "" : resourceName.substring(0, connectorIndex);
        this.schemeValue = connectorIndex == -1 ? resourceName : resourceName.substring(connectorIndex + CONNECTOR.length());
    }
    public Resource(String resourceName, String resourceProtocol) {
        this(resourceName);
        if (StringUtils.isNotBlank(resourceProtocol)) {
            this.schemeProtocol = resourceProtocol;
        }
    }
    public String getScheme() {
        return String.format("%s%s%s", schemeProtocol, CONNECTOR, schemeValue);
    }
    public boolean isHttpResource() {
        return "http".equals(schemeProtocol) ||
                "https".equals(schemeProtocol);
    }
    public boolean isAbResource() {
        return "ab".equals(schemeProtocol);
    }
}
```

## Model — strategy knobs
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/strategy/Degrade.java:579-582`:
```java
public class Degrade {
    private Boolean followings;
    private Boolean current;
}
```
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/strategy/DispatchInfo.java:613-620`:
```java
@Data
@Builder
public class DispatchInfo {
    String executionId;
    TaskInfo taskInfo;
    Map<String, Object> input;
    MultiValueMap<String,String> headers;
}
```
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/strategy/Progress.java:655-668`:
```java
public class Progress {
    private Integer weight;
    private String calculation;
    private List<Mapping> args;
    @JsonCreator
    public Progress(@JsonProperty("weight") Integer weight,
                    @JsonProperty("calculation") String calculation,
                    @JsonProperty("args") List<Mapping> args) {
```
| Retry field (`model/strategy/Retry.java:704-718`) | JSON property |
|---|---|
| `Integer intervalInSeconds` | `intervalInSeconds` |
| `Integer maxRetryTimes` | `maxRetryTimes` |
| `Double multiplier` | `multiplier` |
| `List<String> conditions` | `conditions` |
| Timeline field (`model/strategy/Timeline.java:752-766`) | JSON property |
|---|---|
| `String timeoutInSeconds` | `timeoutInSeconds` |
| `String skipOnTimeout` | `skipOnTimeout` |
| `String suspenseIntervalSeconds` | `suspenseIntervalSeconds` |
| `String suspenseTimestamp` | `suspenseTimestamp` |

## Model — tasks
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/task/BaseTask.java:804-831`:
```java
@JsonTypeInfo(use = JsonTypeInfo.Id.NAME, include = JsonTypeInfo.As.EXISTING_PROPERTY, property = "category", visible = true)
public abstract class BaseTask {
    private String name;
    private String title;
    private String description;
    private String category;
    private String next;
    private boolean tolerance = false;
    private List<Mapping> inputMappings;
    private List<Mapping> outputMappings;
    private Progress progress;
    private Degrade degrade;
    private Timeline timeline;
    private boolean keyCallback = false;
    private String keyExp;
    private Map<String,Object> parameters;
    private String templateId;
    private Map<String, Object> input;
    private String inputType;
    private String outputType;
    public abstract List<BaseTask> subTasks();
}
```
| `FunctionPattern` value (`model/task/FunctionPattern.java:862-868`) | Meaning comment |
|---|---|
| `task_async` (`TASK_ASYNC`) | task-level async |
| `task_scheduler` (`TASK_SCHEDULER`) | task-level async |
| `task_sync` (`TASK_SYNC`) | task-level sync |
| `flow_async` (`FLOW_ASYNC`) | flow-level async |
| `flow_sync` (`FLOW_SYNC`) | flow-level sync |
- `@JsonValue getValue()` serializes to the string; `@JsonCreator forValues(String)` returns matching enum or `null` (FunctionPattern.java:872-886).
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/task/FunctionTask.java:927-940` (`@JsonTypeName("function")`):
```java
public class FunctionTask extends BaseTask {
    String resourceName;
    String resourceProtocol;
    BaseResource resource;
    String requestType;
    FunctionPattern pattern;
    List<String> successConditions;
    List<String> failConditions;
    Retry retry;
```
- `@JsonCreator` constructor binds `name, title, description, category, next, tolerance, resourceName, resourceProtocol, resource, pattern, inputMappings, outputMappings, successConditions, failConditions, retry, progress, degrade, timeline, requestType, keyCallback, keyExp, parameters, templateId, input, inputType, outputType` and passes the `BaseTask` subset to `super(...)` (FunctionTask.java:941-978); `subTasks()` returns `new ArrayList<>()` (FunctionTask.java:980-983).
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/task/InvokeTimeInfo.java:1018-1027`:
```java
public class InvokeTimeInfo {
    @JsonProperty("start_time") private Long startTimeInMillisecond;
    @JsonProperty("expected_cost") private Long expectedCostInMillisecond;
    @JsonProperty("end_time") private Long endTimeInMillisecond;
}
```
| `TaskInputOutputType` (`model/task/TaskInputOutputType.java:1216-1228`) | Rule in `getTypeByValue` |
|---|---|
| `BLOCK("block")` | default for any value not equalIgnoreCase `"stream"` (including `null`) |
| `STREAM("stream")` | returned only when value equalsIgnoreCase `"stream"` |

## Model — runtime state (TaskInfo / TaskInvokeMsg / TaskStatus)
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/task/TaskInfo.java:1061-1101`:
```java
@JsonIdentityInfo(generator = ObjectIdGenerators.UUIDGenerator.class, property = "@json_id")
@EqualsAndHashCode(of = {"name", "routeName", "taskStatus"})
public class TaskInfo {
    private BaseTask task;
    private String name;      // runtime name; one BaseTask may map to many TaskInfos (e.g. foreach)
    private String routeName; // route path name
    private TaskStatus taskStatus;
    private Map<String, TaskStatus> subGroupIndexToStatus;
    private Map<String, Boolean> subGroupKeyJudgementMapping;
    private Map<String, String> subGroupIndexToIdentity;
    private TaskInvokeMsg taskInvokeMsg;
    private List<TaskInfo> next = new LinkedList<>();
    private TaskInfo parent;
    private Map<String, TaskInfo> children = new LinkedHashMap<>();
    private List<TaskInfo> dependencies = new LinkedList<>();
    private Set<String> skipNextTaskNames = new HashSet<>();
```
- `updateInvokeMsg` merges (creates if absent, else `taskInvokeMsg.updateInvokeMsg`); `update`/`doUpdate(depth, taskInfo)` copies non-null status/maps/msgs/skip-sets and merges `children` recursively only while `depth <= 3`, else puts and re-parents (TaskInfo.java:1112-1151).
- `cloneToSave`/`doCloneToSave` copies `name, routeName, taskStatus, skipNextTaskNames`, the three sub-group maps, `taskInvokeMsg`, and children recursively, throwing `DAGException(-1, "name duplicated: " + taskName)` on a repeated name via an `allTaskNames` guard set (TaskInfo.java:1153-1186).
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/model/task/TaskInvokeMsg.java:1267-1295` fields with JSON names: `invoke_id→invokeId`, `code`, `msg`, `input`, `output`, `referenced_dag_execution_id→referencedDAGExecutionId`, `invoke_time_infos→invokeTimeInfos`, `progress_args→progressArgs`, `ext`.
- `updateInvokeMsg` overwrites `invokeId/code/msg/output/referencedDAGExecutionId` when non-null, prepends incoming `invokeTimeInfos` before existing ones, and merges `ext` via `putAll` (or replaces when empty) (TaskInvokeMsg.java:1296-1319); `copy()` rebuilds via builder with `invokeId, code, msg, referencedDAGExecutionId, invokeTimeInfos, ext` only — omitting `input, output, progressArgs` (TaskInvokeMsg.java:1321-1330).
| `TaskStatus` (`model/task/TaskStatus.java:1355-1408`) | Declared meaning |
|---|---|
| `NOT_STARTED` | initial state of a newly built TaskInfo |
| `READY` | traversal reached readyToRun; set by TaskRunners with immediate store update |
| `RUNNING` | inside TaskRun `run()`; set by Run object with immediate store update |
| `STASHED` | swapped-out state |
| `KEY_SUCCEED` | key-path done for foreach / sub_flow |
| `SUCCEED` | success after outputMappings (sync function / control tasks, FinishNotify) |
| `FAILED` | failure after outputMappings |
| `SKIPPED` | condition false / tolerance true path after outputMappings |
- Helpers: `isCompleted()` = `ordinal() >= SUCCEED.ordinal()`; `isSuccessOrSkip()`; `isSuccessOrKeySuccessOrSkip()`; `isKeyModeStatus()` (`KEY_SUCCEED‖STASHED`); `isFailed()` (TaskStatus.java:1413-1431).

## Utils — HttpUtil and WebHttpClientUtil
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/utils/HttpUtil.java:1465-1506`:
```java
public static HttpParameter functionRequestParams(DispatchInfo dispatchInfo) {
    String executionId = dispatchInfo.getExecutionId();
    Map<String, Object> input = dispatchInfo.getInput();
    String taskInfoName = dispatchInfo.getTaskInfo().getTask().getName();
    return functionRequestParams(executionId, taskInfoName, input);
}
public static HttpParameter functionRequestParams(String executionId, String taskInfoName, Map<String, Object> input) {
    HttpParameter httpParameter = buildRequestParams(executionId, input);
    Map<String, Object> queryParams = httpParameter.getQueryParams();
    queryParams.put("name", taskInfoName);
    Map<String, Object> body = httpParameter.getBody();
    httpParameter.setBody(Optional.ofNullable((Map<String, Object>) body.get("data")).orElse(new HashMap<>()));
    return httpParameter;
}
public static HttpParameter buildRequestParams(String executionId, Map<String, Object> input) {
    ...
    queryParams.put("execution_id", executionId);
    body.put("data", functionInput);
    body.put("group_id", executionId);
    Optional.ofNullable(input).ifPresent(inputMap -> inputMap.forEach((key, value) -> {
        if (key.startsWith("query_params_") && value instanceof Map) {
            queryParams.putAll((Map<String, Object>) value);
        } else if (key.startsWith("request_config_") && value instanceof Map) {
            body.putAll((Map<String, Object>) value);
        } else if (key.startsWith("request_callback_") && value instanceof Map) {
            callback.putAll((Map<String, Object>) value);
        } else {
            functionInput.put(key, value);
        }
    }));
    return HttpParameter.builder().queryParams(queryParams).body(body).callback(callback).build();
}
```
- Note the `functionRequestParams(executionId, taskInfoName, input)` overload unwraps `body.data` so the returned `HttpParameter.body` is the inner `functionInput` map itself (HttpUtil.java:1474-1481).
`rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/utils/WebHttpClientUtil.java:1549-1599`:
```java
public static HttpPost httpPost(String url, Map<String, String> header, Map<String, Object> param, String body) throws UnsupportedEncodingException {
    HttpPost httpPost = new HttpPost(url);
    if (param != null && !param.isEmpty()) {
        List<NameValuePair> pairs = new ArrayList<>();
        for (Map.Entry<String, Object> entry : param.entrySet()) {
            pairs.add(new BasicNameValuePair(entry.getKey(), entry.getValue().toString()));
        }
        httpPost.setEntity(new UrlEncodedFormEntity(pairs));
    }
    if (header != null && !header.isEmpty()) {
        for (Map.Entry<String, String> headerEntry : header.entrySet()) {
            httpPost.addHeader(headerEntry.getKey(), headerEntry.getValue());
        }
    }
    if (StringUtils.isNotBlank(body)) {
        httpPost.setEntity(new StringEntity(body, ContentType.APPLICATION_JSON));
    }
    return httpPost;
}
public static HttpGet httpGet(String url, Map<String, Object> param, Map<String, String> header) {
    StringBuilder reqUrl = new StringBuilder(url);
    if (param != null && !param.isEmpty()) {
        StringBuilder params = new StringBuilder();
        for (Map.Entry<String, Object> entry : param.entrySet()) {
            params.append("&").append(entry.getKey()).append("=").append(entry.getValue());
        }
        String paramConnector = "?";
        if (!url.contains(paramConnector)) {
            reqUrl.append(paramConnector);
            reqUrl.append(params.substring(1));
        } else {
            reqUrl.append(params);
        }
    }
    ...
}
```
- A non-blank `body` replaces the form entity with a JSON `StringEntity`; `httpGet` appends `?k=v...` when the URL has no `?`, else appends `&k=v...` verbatim without encoding (WebHttpClientUtil.java:1549-1599).
- No truncated files in this chunk: all 25 claimed source files are fully present.

**Covers:** `rill-flow-interfaces/pom.xml`; `rill-flow-interfaces/src/main/java/com/weibo/rill/flow/interfaces/dispatcher/DispatcherExtension.java`; `executor/ThreadPoolHolder.java`; `http/FlowHttpClient.java`; `http/RillFlowWebHttpClient.java`; `model/exception/DAGException.java`; `model/http/HttpParameter.java`; `model/mapping/Mapping.java`; `model/resource/BaseResource.java`; `model/resource/Resource.java`; `model/strategy/Degrade.java`; `model/strategy/DispatchInfo.java`; `model/strategy/Progress.java`; `model/strategy/Retry.java`; `model/strategy/Timeline.java`; `model/task/BaseTask.java`; `model/task/FunctionPattern.java`; `model/task/FunctionTask.java`; `model/task/InvokeTimeInfo.java`; `model/task/TaskInfo.java`; `model/task/TaskInputOutputType.java`; `model/task/TaskInvokeMsg.java`; `model/task/TaskStatus.java`; `utils/HttpUtil.java`; `utils/WebHttpClientUtil.java`
