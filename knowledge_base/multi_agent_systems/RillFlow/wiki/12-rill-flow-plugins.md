> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# rill-flow-plugins
**In one sentence:** Pluggable PF4J `DispatcherExtension` task executors that call external LLM APIs (Aliyun DashScope and OpenAI ChatGPT) from workflow function tasks.
## Key points
- Parent POM `rill-flow-plugins/pom.xml:1-14` aggregates exactly two modules, `aliyun-ai-plugin` and `chatgpt-plugin` (`rill-flow-plugins/pom.xml:11-14`).
- Both plugins ship as self-contained `jar-with-dependencies` assemblies with PF4J manifest entries `Plugin-Id`, `Plugin-Version`, `Plugin-Provider` (`rill-flow-plugins/aliyun-ai-plugin/pom.xml:50-76`, `rill-flow-plugins/chatgpt-plugin/pom.xml:43-77`).
- `AliyunAiDispatcherExtension` registered as `@Extension` returns dispatcher name `aliyun_ai` (`rill-flow-plugins/aliyun-ai-plugin/src/main/java/com/rill/plugin/dispatcher/AliyunAiDispatcherExtension.java:156-197`).
- Aliyun path requires non-empty `input` with `apikey`, defaults `model` to `Conversation.Models.QWEN_PLUS`, and builds the prompt from body keys `message`, `message_prefix`, `message_suffix` (`rill-flow-plugins/aliyun-ai-plugin/src/main/java/com/rill/plugin/dispatcher/AliyunAiDispatcherExtension.java:160-184`).
- `ChatGPTDispatcherExtension` registered as `@Extension` returns dispatcher name `chatgpt` and POSTs to `https://api.openai.com/v1/chat/completions` (`rill-flow-plugins/chatgpt-plugin/src/main/java/com/rill/plugin/dispatcher/ChatGPTDispatcherExtension.java:412-454`).
- ChatGPT path supports sync and `TASK_ASYNC` patterns: async submits to `ThreadPoolHolder` pool, returns `{"result": {"err_msg": "success"}}`, then POSTs `result_type`/`result` to the `X-Callback-Url` header (`rill-flow-plugins/chatgpt-plugin/src/main/java/com/rill/plugin/dispatcher/ChatGPTDispatcherExtension.java:438-503`).
- ChatGPT request uses exact input/body keys `apikey`, `model` (default `gpt-3.5-turbo`), `prompt`, `prompt_prefix`, `prompt_suffix` with `Authorization: Bearer <apikey>` header (`rill-flow-plugins/chatgpt-plugin/src/main/java/com/rill/plugin/dispatcher/ChatGPTDispatcherExtension.java:505-531`).
---
## Aliyun AI plugin
Aliyun DashScope generation dispatcher built on `dashscope-sdk-java:2.7.0` (`rill-flow-plugins/aliyun-ai-plugin/pom.xml:20-39`).

Verbatim registration and entry point (`rill-flow-plugins/aliyun-ai-plugin/src/main/java/com/rill/plugin/dispatcher/AliyunAiDispatcherExtension.java:156-197`):
```java
@Extension
public class AliyunAiDispatcherExtension implements DispatcherExtension {
    @Override
    public String handle(Resource resource, DispatchInfo dispatchInfo) {
        TaskInfo taskInfo = dispatchInfo.getTaskInfo();
        Map<String, Object> input = dispatchInfo.getInput();
        if (input == null || input.isEmpty()) {
            throw new RuntimeException("input cannot be empty");
        }

        String apikey = input.get("apikey").toString();
        String model = Optional.ofNullable(input.get("model")).map(Object::toString).orElse(Conversation.Models.QWEN_PLUS);
```

Prompt assembly and call (`rill-flow-plugins/aliyun-ai-plugin/src/main/java/com/rill/plugin/dispatcher/AliyunAiDispatcherExtension.java:173-192`):
```java
HttpParameter requestParams = HttpUtil.functionRequestParams(executionId, taskInfoName, input);
Map<String, Object> body = requestParams.getBody();
String prompt = String.valueOf(body.get("message"));
if (body.get("message_prefix") != null) {
    prompt = body.get("message_prefix") + prompt;
}
Object messageSuffix = body.get("message_suffix");
if (messageSuffix != null) {
    prompt = prompt + messageSuffix;
}
GenerationResult result = tokenizer(prompt, apikey, model);
return JsonUtils.toJson(result);
```

DashScope invocation (`rill-flow-plugins/aliyun-ai-plugin/src/main/java/com/rill/plugin/dispatcher/AliyunAiDispatcherExtension.java:234-242`):
```java
Generation generation = new Generation();
GenerationParam param = GenerationParam.builder()
        .model(model)
        .prompt(prompt)
        .apiKey(apikey)
        .build();
return generation.call(param);
```

Exposed metadata (`rill-flow-plugins/aliyun-ai-plugin/src/main/java/com/rill/plugin/dispatcher/AliyunAiDispatcherExtension.java:194-232`):
```java
public String getName() { return "aliyun_ai"; }
public String getSchema() {
    return "{\"type\":\"object\",\"properties\":{\"apikey\":{\"type\":\"string\",\"description\":\"apikey\"},\"required\":[\"apikey\"]}}";
}
```

| Input / body key | Meaning | Required / default |
|---|---|---|
| `apikey` | DashScope API key, `input.get("apikey").toString()` | required; empty `input` throws `input cannot be empty` |
| `model` | Generation model | optional, defaults to `Conversation.Models.QWEN_PLUS` |
| `message` | Base prompt from `requestParams.getBody()` | used via `String.valueOf(body.get("message"))` |
| `message_prefix` | Prepended to `message` | optional |
| `message_suffix` | Appended to prompt | optional |

## ChatGPT plugin
OpenAI chat-completions dispatcher over HTTP with sync/async dual mode (`rill-flow-plugins/chatgpt-plugin/src/main/java/com/rill/plugin/dispatcher/ChatGPTDispatcherExtension.java:412-449`).

Verbatim constants and dispatch (`rill-flow-plugins/chatgpt-plugin/src/main/java/com/rill/plugin/dispatcher/ChatGPTDispatcherExtension.java:414-454`):
```java
private static final RillFlowWebHttpClient FLOW_WEB_HTTP_CLIENT = new RillFlowWebHttpClient();
private static final String OPENAI_URL = "https://api.openai.com/v1/chat/completions";
private static final ThreadPoolExecutor THREAD_POOL_EXECUTOR = ThreadPoolHolder.getThreadPoolExecutor();

public String handle(Resource resource, DispatchInfo dispatchInfo) {
    Map<String, Object> input = dispatchInfo.getInput();
    FunctionTask functionTask = (FunctionTask) dispatchInfo.getTaskInfo().getTask();
    if (MapUtils.isEmpty(input)) {
        throw new RuntimeException("parameters is empty");
    }
    if (StringUtils.isBlank((String) input.get("apikey"))) {
        throw new RuntimeException("apikey is empty");
    }
    if (TASK_ASYNC.equals(functionTask.getPattern())) {
        THREAD_POOL_EXECUTOR.submit(() -> asyncExecute(dispatchInfo));
        return "{\"result\": {\"err_msg\": \"success\"}}";
    } else {
        return execute(dispatchInfo);
    }
}
public String getName() { return "chatgpt"; }
```

Synchronous execution (`rill-flow-plugins/chatgpt-plugin/src/main/java/com/rill/plugin/dispatcher/ChatGPTDispatcherExtension.java:505-536`):
```java
String apiKey = (String) input.get("apikey");
Map<String, String> header = new HashMap<>();
header.put("Authorization", "Bearer " + apiKey);
header.put("Content-Type", "application/json");
HttpParameter httpParameter = HttpUtil.functionRequestParams(dispatchInfo);
String promptPrefix = (String) httpParameter.getBody().get("prompt_prefix");
String promptSuffix = (String) httpParameter.getBody().get("prompt_suffix");
String prompt = (String) httpParameter.getBody().get("prompt");
if (StringUtils.isBlank(prompt)) {
    throw new RuntimeException("prompt is empty");
}
String model = (String) input.getOrDefault("model", "gpt-3.5-turbo");
String body = "{\"model\": \"" + model + "\", \"messages\": [{\"role\": \"user\", \"content\": \"" + prompt + "\"}]}";
String result = FLOW_WEB_HTTP_CLIENT.postWithBody(OPENAI_URL, header, null, body, null);
```

Async callback (`rill-flow-plugins/chatgpt-plugin/src/main/java/com/rill/plugin/dispatcher/ChatGPTDispatcherExtension.java:470-503`):
```java
private void asyncExecute(DispatchInfo dispatchInfo) {
    String resultTye = "SUCCESS";
    // on exception: resultTye = "FAILED"
    callback(dispatchInfo, result, resultTye);
}
String callbackUrl = headers.get("X-Callback-Url").stream().findFirst().get();
String callbackBody = JSON.toJSONString(ImmutableMap.of("result_type", resultType, "result", jsonObject));
FLOW_WEB_HTTP_CLIENT.postWithBody(callbackUrl, null, null, callbackBody, null);
```

| Key | Location | Meaning |
|---|---|---|
| `apikey` | `input` | OpenAI key; blank throws `apikey is empty` |
| `model` | `input` | Optional, default `gpt-3.5-turbo` |
| `prompt` | `httpParameter.getBody()` | Required; blank throws `prompt is empty` |
| `prompt_prefix` / `prompt_suffix` | `httpParameter.getBody()` | Optional wrappers around `prompt` |
| `X-Callback-Url` | `dispatchInfo.getHeaders()` | Async completion POST target with `result_type` + `result` |

## Parent build and PF4J packaging
Aggregator POM (`rill-flow-plugins/pom.xml:1-14`):
```xml
<artifactId>rill-flow-plugins</artifactId>
<packaging>pom</packaging>
<modules>
    <module>aliyun-ai-plugin</module>
    <module>chatgpt-plugin</module>
</modules>
```

Shared provided dependencies (`rill-flow-plugins/pom.xml:18-31`): `rill-flow-interfaces` and `org.pf4j:pf4j:3.10.0` (marked `<!-- !!! VERY IMPORTANT -->` `provided`), plus `junit:3.8.1` test scope (`rill-flow-plugins/pom.xml:33-38`).

| Assembly / manifest flag | Value (both plugins) |
|---|---|
| `descriptorRef` | `jar-with-dependencies` |
| `appendAssemblyId` / `attach` | `false` / `false` |
| `ExtensionAnnotationProcessor` | `org.pf4j.processor.ExtensionAnnotationProcessor` via `maven-compiler-plugin:2.5.1` |
| `maven-deploy-plugin` | `<skip>true</skip>` |
| `central-publishing-maven-plugin` | `<skipPublishing>true</skipPublishing>` |
| `Plugin-Id` | `aliyun-ai-plugin` / `chatgpt-plugin` (`rill-flow-plugins/aliyun-ai-plugin/pom.xml:70-72`, `rill-flow-plugins/chatgpt-plugin/pom.xml:320-322`) |
| `Plugin-Version` | `1.0` (pom) vs `0.0.1` in committed `META-INF/MANIFEST.MF` (`rill-flow-plugins/aliyun-ai-plugin/src/main/resources/META-INF/MANIFEST.MF:6-8`, `rill-flow-plugins/chatgpt-plugin/src/main/resources/META-INF/MANIFEST.MF:6-8`) |
| `Plugin-Provider` | `rill-flow` |
| Aliyun extra deps | `dashscope-sdk-java:2.7.0` (excluding `okio-jvm`, `slf4j-simple`, `slf4j-api`), `spring-web`, `fastjson` |
| ChatGPT extra deps | `rill-flow-interfaces` (provided), `fastjson`, `olympicene-core`, `guava` |

**Covers:** `rill-flow-plugins/pom.xml`, `rill-flow-plugins/aliyun-ai-plugin/pom.xml`, `rill-flow-plugins/aliyun-ai-plugin/src/main/java/com/rill/plugin/dispatcher/AliyunAiDispatcherExtension.java`, `rill-flow-plugins/aliyun-ai-plugin/src/main/resources/META-INF/MANIFEST.MF`, `rill-flow-plugins/chatgpt-plugin/pom.xml`, `rill-flow-plugins/chatgpt-plugin/src/main/java/com/rill/plugin/dispatcher/ChatGPTDispatcherExtension.java`, `rill-flow-plugins/chatgpt-plugin/src/main/resources/META-INF/MANIFEST.MF`
