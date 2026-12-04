> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Executors
**In one sentence:** Executors are sample Python (FastAPI) and Java (Spring Boot) HTTP task services that receive Rill Flow dispatches at `executor.json` and run custom business logic synchronously or asynchronously with callback (05-executors.md:3-5, 05-executors.md:88-89, 05-executors.md:510-513).
## Key points
- The component bundles 20 source files split into `executors/fastapi/` and `executors/spring-boot/` sample services (05-executors.md:5).
- Both executors expose `POST executor.json` / `/executor.json` and are invoked via the Rill Flow HTTP dispatcher (05-executors.md:54, 05-executors.md:88-89, 05-executors.md:250, 05-executors.md:510).
- Sync/async mode is selected by the `X-Mode` and `X-Callback-Url` headers: `async` plus a callback URL runs in the background and returns `{"result_type": "SUCCESS"}`, otherwise execution is blocking (05-executors.md:95-106, 05-executors.md:511-515, 05-executors.md:717-724).
- Async completion is delivered by HTTP POST of the JSON result to the callback URL, with `Content-Type: application/json` (05-executors.md:135-144, 05-executors.md:799-803, 05-executors.md:814-830).
- The default business logic is an echo that adds `"executor_tag": "executor"` to the request body and rejects empty/null bodies with `FAILED` / `RuntimeException` (05-executors.md:125-132, 05-executors.md:561-568).
- The Python executor additionally supports `language_type: shell`, writing `request_body["data"]` to a `uuid`-named `.sh` file and running it with `/bin/bash`, returning `stdout`/`stderr` and deleting the temp file (05-executors.md:128-129, 05-executors.md:147-170).
- Packaging is Docker-based: FastAPI on `python:3` with `uvicorn main:app --host 0.0.0.0 --port 8000`, Spring Boot on `openjdk:17` with `java -jar /app/spring-boot-executor.jar`, with thread pools of 8 (Python) and 10 (Java) (05-executors.md:9, 05-executors.md:24, 05-executors.md:85, 05-executors.md:256, 05-executors.md:266, 05-executors.md:708).
---
## FastAPI executor
Python executor letting users customize business processing logic using the SDK (05-executors.md:30-31).

Entry point, verbatim (05-executors.md:88-109):

```python
@app.post('/executor.json')
async def executor_api(request: Request):
    body_raw = {}
    try:
        body_raw = await request.json()
        mode = request.headers.get("X-Mode")
        callbackUrl = request.headers.get("X-Callback-Url")
        if mode is not None and mode == "async" and callbackUrl is not None:
            # 函数异步执行
            executor.submit(async_processor, body_raw, request)
            result = {"result_type": "SUCCESS"}
            return result
        else:
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(executor, processor, body_raw, request)
            return result
    except Exception as e:
        return {"result_type": "FAILED", "error_msg": "Executor processing failed"}
```

Dispatch logic, verbatim (05-executors.md:125-132):

```python
def processor(request_body: dict, request: Request):
    if len(request_body) == 0:
        raise Exception("request body is empty")
    if request.headers.get("language_type") is not None and request.headers.get("language_type") == "shell":
        return processor_shell(request_body)
    else:
        request_body["executor_tag"] = "executor"
        return request_body
```

Shell branch, verbatim (05-executors.md:147-170):

```python
def processor_shell(request_body: dict):
    file_name = file_directory + str(uuid.uuid1()) + ".sh"
    try:
        write_file(file_name, request_body)
        result = subprocess.run(["/bin/bash", file_name], capture_output=True, text=True)
        if result.returncode == 0:
            return {"result": result.stdout}
        else:
            return {"result": result.stderr}
    finally:
        if os.path.exists(file_name):
            os.remove(file_name)

def write_file(file_name, request_body: dict):
    file = open(file_name, "w")
    file.write(request_body["data"])
```

Runtime facts: `file_directory = "/data1/executor/src/"` (05-executors.md:79); `executor = ThreadPoolExecutor(max_workers=8)` (05-executors.md:85); `async_processor` calls `processor`, sets `result_type` to `SUCCESS`/`FAILED`, then `callback(executor_response, request.headers.get("X-Callback-Url"))` (05-executors.md:112-122); `callback` does `requests.post(callback_url, headers={"Content-Type": "application/json"}, data=json.dumps(executor_response))` (05-executors.md:135-144); service starts with `uvicorn.run('main:app', host='0.0.0.0', port=8000)` (05-executors.md:173-174).

Dependencies, verbatim (05-executors.md:180-182):

| Package | Version |
|---|---|
| fastapi | 0.100.0 |
| Requests | 2.31.0 |
| uvicorn | 0.22.0 |

## Spring Boot executor
Java executor letting users customize business processing logic using the SDK (05-executors.md:226).

Boot class, verbatim (05-executors.md:449-458):

```java
@SpringBootApplication
public class WebApplication {
	public static void main(String[] args) {
		SpringApplication.run(WebApplication.class, args);
	}
}
```

Controller, verbatim (05-executors.md:510-521):

```java
@RequestMapping(value = "executor.json", method = {RequestMethod.POST}, produces = APPLICATION_JSON_VALUE)
public Map<String, Object> executorApi(@RequestBody Map<String, Object> data,
                                       @RequestHeader(value = "X-Mode", defaultValue = "sync") String mode,
                                       @RequestHeader(value = "X-Callback-Url", defaultValue = "") String callbackUrl) {
    try {
        ExecutorContext executorContext = ExecutorContext.builder().body(data).callbackUrl(callbackUrl).mode(mode).build();
        return executorWrapper.execute(executorContext, sampleExecutor);
    } catch (Exception e) {
        return Map.of("result_type", "FAILED", "error_msg", "Executor processing failed");
    }
}
```

The controller autowires `ExecutorWrapper` and `SampleExecutor` (05-executors.md:504-507) and is annotated `@RestController` with `@Slf4j` (05-executors.md:500-501).

Sample business logic, verbatim (05-executors.md:560-569):

```java
public Map<String, Object> apply(ExecutorContext executorContext) {
    Map<String, Object> requestBody = executorContext.getBody();
    if (requestBody == null) {
        throw new RuntimeException("request body is empty");
    }
    // your business here
    requestBody.put("executor_tag", "executor");
    return requestBody;
}
```

`SampleExecutor` is a `@Service` implementing `Function<ExecutorContext, Map<String, Object>>` (05-executors.md:557-558).

Wrapper types: `ExecutorContext` holds `callbackUrl`, `mode`, `body` with Lombok `@Data`/`@Builder` (05-executors.md:656-661); `CallbackData` holds `url` (`@JSONField(serialize = false)`) and `result` (`Map<String, Object>`) (05-executors.md:614-617); `ExecutorWrapper` is a `@Service` with `Executors.newFixedThreadPool(10)` plus an injectable-`ExecutorService` constructor (05-executors.md:700-713).

Wrapper execution, verbatim (05-executors.md:715-743):

```java
public Map<String, Object> execute(ExecutorContext context, Function<ExecutorContext, Map<String, Object>> function) {
    boolean isAsyncMode = Optional.ofNullable(context).map(ExecutorContext::getMode).map(it -> it.equals("async")).orElse(false);
    if (isAsyncMode) {
        executor.submit(() -> asyncExecute(context, function));
        return Map.of("result_type", "SUCCESS");
    } else {
        return doExecute(context, function);
    }
}
```

`asyncExecute` builds `CallbackData` with the context callback URL, puts `result_type` `SUCCESS`/`FAILED`, and calls `callback.onCompletion` in `finally` (05-executors.md:727-739). `TaskFinishCallback.onCompletion` serializes `callbackData.getResult()` via `JSONObject.toJSONString`, sets `Content-Type` to `APPLICATION_JSON_VALUE`, and posts via `postWithBody` using Apache `HttpPost` + `StringEntity(body, ContentType.APPLICATION_JSON)` + `EntityUtils.toString(entity)` (05-executors.md:795-840).

## Execution modes and callback contract
Header and result contract (both stacks):

| Name | Location | Values / behavior |
|---|---|---|
| `X-Mode` | request header | `"async"` selects background execution; `"sync"` (Java default), `""`, `null`, or absent selects blocking execution (05-executors.md:95-97, 05-executors.md:511-513, 05-executors.md:892-909) |
| `X-Callback-Url` | request header | target for async result POST; Python requires non-`None`, Java defaults to `""` (05-executors.md:95-97, 05-executors.md:511-513) |
| `language_type` | request header (Python only) | `"shell"` runs `data` as bash script; otherwise echo with `executor_tag` (05-executors.md:128-132) |
| `result_type` | response/result map | `"SUCCESS"` on accept or success, `"FAILED"` with `error_msg` on failure (05-executors.md:99-109, 05-executors.md:517-520, 05-executors.md:730-734) |
| `executor_tag` | response body field | always `"executor"` in default echo path (05-executors.md:131, 05-executors.md:567, 05-executors.md:859) |

## Build, packaging, and deployment
Build commands, verbatim: FastAPI `docker buildx build -t weibocom/rill-flow-sample:fastapi-executor .` (05-executors.md:60); Java copies `../target/*.jar` to `spring-boot-executor.jar`, then `docker build -t weibocom/rill-flow-sample:spring-boot-executor .`, then `sh clean.sh` which runs `rm -f spring-boot-executor.jar` (05-executors.md:273-277, 05-executors.md:286).

Runtime images:

| Executor | Base | Artifact layout | Start command |
|---|---|---|---|
| FastAPI | `FROM python:3` (05-executors.md:9) | `COPY main.py` and `requirements.txt` to `/data1/executor/src/`, `WORKDIR /data1/executor/src`, `PYTHONPATH='/data1/executor/src/:$PYTHONPATH'`, `pip install -i https://mirrors.aliyun.com/pypi/simple/ -r /data1/executor/src/requirements.txt`, `TZ=PRC` (05-executors.md:11-22) | `CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]` (05-executors.md:24) |
| Spring Boot | `FROM openjdk:17` (05-executors.md:256) | `COPY spring-boot-executor.jar /app/`, `ENV TZ=Asia/Shanghai` (05-executors.md:260-262) | `CMD ["java", "-jar", "/app/spring-boot-executor.jar"]` (05-executors.md:266) |

Deployment: both READMEs point to `docs/samples/executor/deploy-sample-executor.yaml` for Kubernetes plus a `docker-compose` alternative using `weibocom/rill-flow-sample:sample-executor` (Python doc) or `weibocom/rill-flow-sample:spring-boot-executor` (Java doc), invoked via `sh build_image.sh` (05-executors.md:34-51, 05-executors.md:230-247). Java build is Maven `com.weibo:java-executor-web:0.0.1-SNAPSHOT` on `spring-boot-starter-parent:3.2.0` with `java.version 17` (but `maven-compiler-plugin` `source/target 9`), deps `spring-boot-starter`, `spring-boot-starter-web`, `httpclient:4.5.14`, `fastjson:1.2.83`, `lombok:1.18.30`, Spock `spock-core` + `spock-bom:2.3-groovy-4.0` with `gmavenplus-plugin:3.0.2` and Surefire includes `**/*Test`, `**/*Spec` (05-executors.md:294-412).

## Tests
Spock specs cover the echo and mode branches (05-executors.md:845-912): `SampleExecutorTest` asserts `apply(new ExecutorContext('','',[:]))['executor_tag'] == 'executor'` and that a `null` body throws `RuntimeException` (05-executors.md:857-868); `ExecutorWrapperTest` with a mocked `ExecutorService` asserts `mode='async'` triggers `1 * executorService.submit(_)` while `mode` in `['sync','',null]` triggers `0 * submit` and `1 * emptyFunction.apply(_)` (05-executors.md:892-909). No truncated files are noted in the chunk; all 20 files above are fully quoted (05-executors.md:5).

**Covers:** executors/fastapi/Dockerfile, README.md, build_image.sh, main.py, requirements.txt; executors/spring-boot/README.md, docker/Dockerfile, docker/build_image.sh, docker/clean.sh, pom.xml, src/main/java/com/rill/flow/executor/WebApplication.java, controller/ExecutorController.java, executor/SampleExecutor.java, wrapper/CallbackData.java, wrapper/ExecutorContext.java, wrapper/ExecutorWrapper.java, wrapper/TaskFinishCallback.java, .gitignore; src/test/groovy SampleExecutorTest.groovy, wrapper/ExecutorWrapperTest.groovy (05-executors.md:6-913)
