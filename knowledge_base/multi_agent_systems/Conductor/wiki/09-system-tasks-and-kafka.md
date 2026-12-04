> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# HTTP Task + JSON-JQ Task + Kafka Publish + Kafka Event Queue
**In one sentence:** This macro-component provides the `HTTP` system task for calling external endpoints, the `JSON_JQ_TRANSFORM` system task for JQ-based JSON reshaping, the `KAFKA_PUBLISH` system task with a cached producer manager plus its task mapper, and the `kafka` event-queue provider (`KafkaObservableQueue`) for consuming workflow-triggering events.
## Key points
- `HttpTask` (`@Component(TASK_TYPE_HTTP)`, `REQUEST_PARAMETER_NAME="http_request"`) reads `http_request` or falls back to raw `inputData`, fails on missing `uri`/`method`, and writes `response` output as `{body,headers,statusCode,reasonPhrase}` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:86-94, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:121-168, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:293-300).
- `DefaultRestTemplateProvider` builds a per-call `RestTemplate` from a `ThreadLocal<RestTemplateBuilder>` with `conductor.tasks.http.readTimeout` (default `150ms`) and `connectTimeout` (default `100ms`), overridable per-task by `Input.connectionTimeOut/readTimeOut` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:428-460, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:496-509).
- `JsonJqTransform` (`NAME="JSON_JQ_TRANSFORM"`) requires `queryExpression`, compiles via Caffeine `LoadingCache<String,JsonQuery>` (`maximumSize(1000)`, `expireAfterWrite(1,HOURS)`, loader `JsonQuery::compile`), and emits `result` (first hit), `resultList`, `error` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1148-1158, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1168-1200, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1214-1220).
- `KafkaPublishTask` (`@Component(TASK_TYPE_KAFKA_PUBLISH)`, `REQUEST_PARAMETER_NAME="kafka_request"`) validates `bootStrapServers`/`topic`/`value`, serializes `value` with `objectMapper.writeValueAsString`, maps headers to `RecordHeader`, converts `key` by `keySerializer` (Long/Integer/String), and returns `COMPLETED` or `IN_PROGRESS` on `asyncComplete` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1856-1912, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1953-2002, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:2019-2029).
- `KafkaProducerManager` caches `Producer` in a Guava `Cache<Properties,Producer>` (`maximumSize(cacheSize)`, `expireAfterAccess(cacheTime)`, close-on-evict) configured by `conductor.tasks.kafka-publish.requestTimeout/maxBlock/cacheSize/cacheTime` (defaults `100ms/500ms/10/120000ms`), always forcing `VALUE_SERIALIZER=StringSerializer` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1750-1763, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1780-1803).
- `KafkaPublishTaskMapper.getTaskType()` returns `KAFKA_PUBLISH.name()` and `getMappedTasks()` emits one `SCHEDULED` `TaskModel` via `parametersUtils.getTaskInputV2`, copying `startDelay`, `executionNameSpace`, `isolationGroupId`, rate-limit fields (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:2173-2219).
- `kafka-event-queue` exposes `EventQueueProvider.getQueueType()="kafka"` with `ConcurrentHashMap` cache and `Builder.build(queueURI)` queues, plus a `Map<Status,ObservableQueue>` for `COMPLETED`/`FAILED` (`<prefix><STATUS>`) when `conductor.default-event-queue.type=kafka`; `KafkaObservableQueue.observe()` polls on `pollTimeDuration`, builds `partition-offset` message ids and `{key,headers,payload}` JSON, and `ack()` is skipped when `enable.auto.commit=true` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3559-3617, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3839-3861, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3969-4052, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:4106-4112).
- Truncated in chunk (contents not fully visible, not guessed): `HttpTask.java` `Input` tail cut at chunk line 377 (`...2382 more characters`), `HttpTaskTest.java` cut at chunk line 779 (`...4968 more characters`), `kafka/.../output.json` cut at chunk line 3279 (`...3874 more characters`), `KafkaObservableQueue.java` cut at chunk line 4121 (`...15638 more characters`), `KafkaObservableQueueTest.java` cut at chunk line 4456 (`...8015 more characters`) (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:377-379, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:778-780, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3277-3280, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:4117-4123, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:4452-4458).
---
## http-task
System task that performs an outbound HTTP call inside a workflow (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3-5).

Dependencies (`http-task/build.gradle`) (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:21-35):
```
implementation project(':conductor-common')
implementation project(':conductor-core')
compileOnly 'org.springframework.boot:spring-boot-starter'
compileOnly 'org.springframework.boot:spring-boot-starter-web'
implementation "javax.ws.rs:jsr311-api:${revJsr311Api}"
implementation("org.apache.httpcomponents.client5:httpclient5:${revApacheHttpComponentsClient5}")
```

### HttpTask
Declaration (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:86-118):
```
@Component(TASK_TYPE_HTTP)
public class HttpTask extends WorkflowSystemTask {
    public static final String REQUEST_PARAMETER_NAME = "http_request";
    static final String MISSING_REQUEST = "Missing HTTP request. Task input MUST have a '"
        + REQUEST_PARAMETER_NAME + "' key with HttpTask.Input as value OR provide the input parameters directly. ...";
```

`start()` flow (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:121-184):
```
Object request = task.getInputData().get(requestParameter);
if (request == null) { request = task.getInputData(); }
task.setWorkerId(Utils.getServerId());
Input input = objectMapper.convertValue(request, Input.class);
if (input.getUri() == null) { FAILED "Missing HTTP URI. ..."; return; }
if (input.getMethod() == null) { FAILED "No HTTP method specified"; return; }
HttpResponse response = httpCall(input);
if (2xx) { if (isAsyncComplete(task)) IN_PROGRESS else COMPLETED }
else { FAILED reason=response.body.toString() or "No response from the remote service" }
task.addOutput("response", response.asMap());
catch (Exception e) { FAILED "Failed to invoke " + getTaskType() + " task due to: " + e; addOutput("response", e.toString()); }
```

`httpCall(Input)` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:192-238):
```
RestTemplate restTemplate = restTemplateProvider.getRestTemplate(input);
headers.setContentType(MediaType.valueOf(input.getContentType()));
headers.setAccept(input.getAcceptList().stream().map(MediaType::valueOf).collect(Collectors.toList()));
input.headers.forEach((key,value) -> { if (value != null) headers.add(key, value.toString()); });
HttpEntity<Object> request = new HttpEntity<>(input.getBody(), headers);
ResponseEntity<String> responseEntity = restTemplate.exchange(input.getUri(), HttpMethod.valueOf(input.getMethod()), request, String.class);
if (2xx && hasBody) response.body = extractBody(getBody());
response.statusCode = getStatusCodeValue(); response.reasonPhrase = HttpStatus.valueOf(...).getReasonPhrase(); response.headers = getHeaders();
catch (RestClientException ex) { throw new Exception(reason); }
```

Body coercion `extractBody` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:240-256):
```
JsonNode node = objectMapper.readTree(responseBody);
if (node.isArray()) return convertValue(node, listOfObj);
else if (node.isObject()) return convertValue(node, mapOfObj);
else if (node.isNumber()) return convertValue(node, Double.class);
else return node.asText();
catch (IOException jpe) { return responseBody; }
```

Lifecycle (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:258-271):
```
execute(...) { return false; }
cancel(...) { task.setStatus(CANCELED); }
isAsync() { return true; }
```

`HttpResponse` / `asMap` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:273-301):
```
public Object body; public MultiValueMap<String,String> headers; public int statusCode; public String reasonPhrase;
asMap() -> {"body":body, "headers":headers, "statusCode":statusCode, "reasonPhrase":reasonPhrase}
```

`Input` fields and defaults (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:303-315):
```
private String method; // PUT, POST, GET, DELETE, OPTIONS, HEAD
private String vipAddress; private String appName;
private Map<String,Object> headers = new HashMap<>();
private String uri; private Object body;
private List<String> accept = new ArrayList<>(Collections.singletonList(MediaType.APPLICATION_JSON_VALUE));
private String contentType = MediaType.APPLICATION_JSON_VALUE;
private Integer connectionTimeOut = 3000; private Integer readTimeOut = 3000;
```
Remainder of `Input` (vipAddress/appName getters, `getAccept`/`getAcceptList`/`setAccept` overloads for String vs List, timeout getters) is cut in the chunk and not described (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:377-379).

### RestTemplate wiring + config
`RestTemplateProvider` functional interface (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:486-490):
```
public interface RestTemplateProvider { RestTemplate getRestTemplate(@NonNull HttpTask.Input input); }
```

`DefaultRestTemplateProvider` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:421-460):
```
public DefaultRestTemplateProvider(
  @Value("${conductor.tasks.http.readTimeout:150ms}") Duration readTimeout,
  @Value("${conductor.tasks.http.connectTimeout:100ms}") Duration connectTimeout)
// ThreadLocal.withInitial(RestTemplateBuilder::new); defaultReadTimeout/connectTimeout = toMillis()
// getRestTemplate: timeout = ofMillis(input.getReadTimeOut() or defaultReadTimeout)
// builder.setReadTimeout(timeout).build(); RequestConfig.setResponseTimeout(...); HttpClients.custom()...
// SocketConfig.setSoTimeout(input.getReadTimeOut() or default); requestFactory.setConnectTimeout(input.getConnectionTimeOut() or defaultConnectTimeout)
```

| Property | Default | Meaning (from metadata + provider) |
|---|---|---|
| `conductor.tasks.http.readTimeout` | `150ms` | Default read/response/so timeout when `Input.readTimeOut` is null (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:428-433, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:496-503) |
| `conductor.tasks.http.connectTimeout` | `100ms` | Default connect timeout when `Input.connectionTimeOut` is null (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:428-433, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:503-508) |

Tests in chunk: `HttpTaskTest` (MockServer via Testcontainers, `/post`, `/post2` 204, `/failure` 500, `/text`, `/numeric`, `/json`, asyncComplete→`IN_PROGRESS`) and `HttpTaskUnitTest` (accept String-vs-List deserialization, `http_request` vs direct input, missing uri/method→`FAILED`) and `DefaultRestTemplateProviderTest` (different objects per thread; same-thread reuse test `@Ignore`) (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:582-635, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:637-738, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:840-907, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:911-1008, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1041-1073).

## json-jq-task
JQ transform system task (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1076-1078).

Dependencies (`json-jq-task/build.gradle`) (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1095-1102):
```
implementation project(':conductor-common')
implementation project(':conductor-core')
implementation "net.thisptr:jackson-jq:${revJq}"
implementation "com.github.ben-manes.caffeine:caffeine"
```

`JsonJqTransform` constants and state (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1145-1165):
```
@Component(JsonJqTransform.NAME)
public static final String NAME = "JSON_JQ_TRANSFORM";
private static final String QUERY_EXPRESSION_PARAMETER = "queryExpression";
private static final String OUTPUT_RESULT = "result";
private static final String OUTPUT_RESULT_LIST = "resultList";
private static final String OUTPUT_ERROR = "error";
rootScope = Scope.newEmptyScope(); rootScope.loadFunctions(Scope.class.getClassLoader());
LoadingCache<String,JsonQuery> queryCache = createQueryCache();
```

`start()` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1168-1212):
```
final String queryExpression = (String) taskInput.get("queryExpression");
if (queryExpression == null) { FAILED "Missing 'queryExpression' in input parameters"; return; }
final JsonNode input = objectMapper.valueToTree(taskInput);
final JsonQuery query = queryCache.get(queryExpression);
final Scope childScope = Scope.newChildScope(rootScope);
final List<JsonNode> result = query.apply(childScope, input);
COMPLETED; if (result == null) { result=null; resultList=null; }
else { extractedResults=extractBodies(result); result = isEmpty ? null : get(0); resultList=extractedResults; }
catch (Exception e) { FAILED extractFirstValidMessage(e); addOutput("error", message); }
```

Cache + execute + error helpers (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1214-1238):
```
LoadingCache: loader JsonQuery::compile; Caffeine.newBuilder().expireAfterWrite(1,HOURS).maximumSize(1000).build(loader);
execute(...) { this.start(...); return true; }
extractFirstValidMessage: walk cause chain, first message not containing "N/A" else ""
```

`extractBody` coercion (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1248-1266):
```
null->null; object->Map; array->List; boolean->asBoolean; integral number->asLong; other number->asDouble; else asText
```

Example from `kafka/README.md` (also documents this task): `type: JSON_JQ_TRANSFORM`, `queryExpression: "{ key3: (.key1.value1 + .key2.value2) }"` over `inputParameters`, output `{result:{key3:[...]}, resultList:[...]}` plus optional `error` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1486-1569); input/output attribute table (`name`, `taskReferenceName`, `type=JSON_JQ_TRANSFORM`, `inputParameters` with user keys + `queryExpression`; outputs `result`, `resultList`, `error`) (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1571-1589).

## kafka (publish task)
Community publish task + mapper (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1468-1470).

Dependencies (`kafka/build.gradle`) include `conductor-common`, `conductor-core`, `commons-lang3`, `guava`, `jsr311-api`, `rxjava`, `kafka-clients`, plus groovy/spock/test-util/redis test deps (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1662-1690).

### KafkaPublishTask
Declaration (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1856-1883):
```
@Component(TASK_TYPE_KAFKA_PUBLISH)
static final String REQUEST_PARAMETER_NAME = "kafka_request";
MISSING_REQUEST/MISSING_BOOT_STRAP_SERVERS="No boot strap servers specified"/MISSING_KAFKA_TOPIC/MISSING_KAFKA_VALUE/FAILED_TO_INVOKE="Failed to invoke kafka task due to: "
```

`start()` validation + publish (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1886-1946):
```
task.setWorkerId(Utils.getServerId()); request = inputData.get("kafka_request");
if null -> FAILED MISSING_REQUEST; convertValue(request, Input.class)
if blank bootStrapServers -> FAILED; if blank topic -> FAILED; if null value -> FAILED
Future<RecordMetadata> f = kafkaPublish(input); f.get();
if (isAsyncComplete(task)) IN_PROGRESS else COMPLETED
catch (ExecutionException ec) FAILED "Failed to invoke kafka task due to: "+ec.getMessage()
catch (Exception e) FAILED "Failed to invoke kafka task due to: "+e.getMessage()
```

`kafkaPublish` + `getKey` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1953-2002):
```
Producer producer = producerManager.getProducer(input);
Object key = getKey(input); // LongSerializer->Long.parseLong, IntegerSerializer->Integer.parseInt, else String.valueOf
headers = input.getHeaders().entrySet().stream().map(h -> new RecordHeader(key, String.valueOf(value).getBytes())).collect(toList());
ProducerRecord rec = new ProducerRecord(input.getTopic(), null, null, key, objectMapper.writeValueAsString(input.getValue()), headers);
return producer.send(rec);
execute()->false; cancel()->CANCELED; isAsync()->true;
```

`Input` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:2019-2029):
```
headers(HashMap), bootStrapServers, key, value, requestTimeoutMs(Integer), maxBlockMs(Integer), topic, keySerializer=StringSerializer canonical
```

`kafka_request` contract from README (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1600-1649):
```json
{"name":"call_kafka","taskReferenceName":"call_kafka","inputParameters":{"kafka_request":{"topic":"userTopic","value":"Message to publish","bootStrapServers":"localhost:9092","headers":{"x-Auth":"Auth-key"},"key":"123","keySerializer":"org.apache.kafka.common.serialization.IntegerSerializer"}},"type":"KAFKA_PUBLISH"}
```
| Field | Values / default |
|---|---|
| `bootStrapServers` | required |
| `key` / `keySerializer` | `IntegerSerializer` / `LongSerializer` / `StringSerializer`; default `StringSerializer` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1625-1632, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1991-2002) |
| `value` | required, JSON-serialized |
| `requestTimeoutMs` | input else `kafka.publish.request.timeout.ms` else `100 ms` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1634-1637, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1787-1791) |
| `maxBlockMs` | input else `kafka.publish.max.block.ms` else `500 ms` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1638-1640, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1793-1797) |
| `headers` | `Map` of extra Kafka headers (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1641-1642, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1965-1972) |
| `topic` | required |
Producer cache defaults: size `10` (`kafka.publish.producer.cache.size`), expiry `120000 ms` (`kafka.publish.producer.cache.time.ms`) (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1645-1649). Output: `COMPLETED` on publish, `FAILED` if not published (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1651-1656).

### KafkaProducerManager
Ctor + cache (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1750-1768):
```
public KafkaProducerManager(
  @Value("${conductor.tasks.kafka-publish.requestTimeout:100ms}") Duration requestTimeout,
  @Value("${conductor.tasks.kafka-publish.maxBlock:500ms}") Duration maxBlock,
  @Value("${conductor.tasks.kafka-publish.cacheSize:10}") int cacheSize,
  @Value("${conductor.tasks.kafka-publish.cacheTime:120000ms}") Duration cacheTime)
// CacheBuilder.newBuilder().removalListener(LISTENER -> value.close()).maximumSize(cacheSize).expireAfterAccess(cacheTime.toMillis(), MILLISECONDS).build()
getProducer(input) -> getFromCache(getProducerProperties(input), () -> new KafkaProducer(props))
getProducerProperties: BOOTSTRAP_SERVERS=input.bootStrapServers; KEY_SERIALIZER=input.keySerializer; REQUEST_TIMEOUT_MS=input.requestTimeoutMs or requestTimeoutConfig; MAX_BLOCK_MS=input.maxBlockMs or maxBlockMsConfig; VALUE_SERIALIZER=STRING_SERIALIZER
```
(09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:1765-1803).

### KafkaPublishTaskMapper
Maps `KAFKA_PUBLISH` workflow tasks to schedulable task models (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:2123-2125):
```
getTaskType() -> TaskType.KAFKA_PUBLISH.name() (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:2173-2176)
getMappedTasks: input=parametersUtils.getTaskInputV2(workflowTask.getInputParameters(), workflowModel, taskId, taskDefinition);
kafkaPublishTask.setInputData(input); setStatus(SCHEDULED); setRetryCount; setCallbackAfterSeconds(startDelay);
if taskDefinition != null: executionNameSpace/isolationGroupId/rateLimitPerFrequency/rateLimitFrequencyInSeconds (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:2188-2219)
```

Tests in chunk: `KafkaPublishTaskSpec.groovy` (template workflow `template_kafka_workflow` with `${STACK_KAFKA}`/`${workflow.input.*}` templating, `KAFKA_PUBLISH` poll/ack/FAIL-vs-COMPLETE decide paths), `KafkaProducerManagerTest` (timeout/maxBlock from input vs default, cache-eviction close), `KafkaPublishTaskTest` (missing request/value/bootstrap→`FAILED`, `ExecutionException`/unknown→`FAILED` with `Failed to invoke kafka task due to: ...`, success→`COMPLETED`, `asyncComplete`→`IN_PROGRESS`, key coercion), `KafkaPublishTaskMapperTest` (one mapped task, namespace/isolation propagation) (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:2251-2399, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:2435-2539, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:2593-2766, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:2823-2894).

## kafka-event-queue
Consume-events-from-Kafka queue provider (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3319-3343).

Dependencies (`kafka-event-queue/build.gradle`): `conductor-common`, `conductor-core`, `spring-boot-starter`, `commons-lang3`, `rxjava`, `guava`, `kafka-clients`, `slf4j-api`, `logback-classic` runtime (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3462-3497).

Usage (event handler prefix `kafka:` + topic) (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3345-3369):
```json
{"name":"kafka_test_event_handler","event":"kafka:conductor-event","actions":[{"action":"start_workflow","start_workflow":{"name":"workflow_triggered_by_kafka","input":{"payload":"${payload}"}},"expandInlineJSON":true}],"active":true}
```
Consumed message shape (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3371-3391):
```json
{"key":"key-1","headers":{"header-1":"value1"},"payload":{"first":"Marcelo","middle":"Billie","last":"Mertz"}}
```

| Property | Default / example |
|---|---|
| `conductor.event-queues.kafka.enabled` | `true` to enable (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3395-3399, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3545-3547) |
| `conductor.default-event-queue.type` | `kafka` to use for WAIT/default queues (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3403-3405, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3564-3570) |
| `conductor.event-queues.kafka.bootstrap-servers` | `kafka:29092` (also `KafkaEventQueueProperties.bootstrapServers`, `@NotBlank`) (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3407-3408, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3653-3655) |
| `conductor.event-queues.kafka.dlq-topic` | `conductor-dlq` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3410-3411, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3657-3658) |
| `conductor.event-queues.kafka.listener-queue-prefix` | `""` (blank falls back to `<appId>_kafka_notify_<stack>`) (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3413-3414, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3660-3661, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3591-3598) |
| `conductor.event-queues.kafka.poll-time-duration` | README example `500ms`; code default `100ms` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3416-3417, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3663-3664) |
| `conductor.event-queues.kafka.consumer.*` | Any `ConsumerConfig` key, e.g. `client.id=consumer-client`, `auto.offset.reset=earliest`, `enable.auto.commit=false`, `fetch.min.bytes=1`, `max.poll.records=500`, `group-id=conductor-group` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3424-3435, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3732-3747) |
| `conductor.event-queues.kafka.producer.*` | Any `ProducerConfig` key, e.g. `client.id=producer-client`, `acks=all`, `retries=5`, `batch.size=16384`, `linger.ms=10`, `compression.type=gzip` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3437-3448, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3752-3765) |
| `conductor.event-queues.kafka.admin.*` | Any `AdminClientConfig` key, e.g. `client.id=admin-client`, `connections.max.idle.ms=10000` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3450-3457, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3771-3775) |

`KafkaEventQueueProperties` helpers always inject `bootstrapServers` and default (de)serializers (`StringDeserializer`/`StringSerializer`, `group-id=conductor-group`, `client-ids`) when blank (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3732-3808).

`KafkaEventQueueConfiguration.getQueues()` builds `COMPLETED`+`FAILED` topics as `queuePrefix + status.name()` with per-topic `CLIENT_ID/GROUP_ID` overrides `<topic>-consumer/<topic>-group` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3569-3617). `KafkaEventQueueProvider` caches with `ConcurrentHashMap.computeIfAbsent(queueURI, q -> new Builder(properties).build(queueURI, null))`, `getQueueType()="kafka"` (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3839-3861).

`KafkaObservableQueue` core visible in chunk (tails cut, not guessed): two ctors (raw `Properties` vs injected `Consumer/Producer/AdminClient`), `pollTimeInMS=properties.getPollTimeDuration().toMillis()`, `autoCommitEnabled` from `ENABLE_AUTO_COMMIT` default `"false"`, `observe()` via `Observable.interval(pollTimeInMS).flatMap(kafkaConsumer.poll)` mapping each `ConsumerRecord` to `Message(partition-offset, constructJsonMessage(key,headers,value))`, `constructJsonMessage` embedding valid-JSON payloads raw else quoting, `ack()` no-op returning `List.of()` when auto-commit (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3926-3966, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:3969-4052, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:4054-4091, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:4106-4112). `ack` offset-commit, `nack`/DLQ, `size/publish/remove/start/stop/close`, `Builder`, and the rest of `KafkaObservableQueueTest` beyond `testAck` setup are cut in the chunk (09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:4117-4123, 09-http-task-and-json-jq-task-and-kafka-and-kafka-e.md:4452-4458).

**Covers:** `http-task/` (HttpTask, providers, config metadata, tests), `json-jq-task/` (JsonJqTransform, tests), `kafka/` (README, KafkaPublishTask, KafkaProducerManager, KafkaPublishTaskMapper, tests/resources), `kafka-event-queue/` (README, config, provider, KafkaObservableQueue, metadata, tests)
