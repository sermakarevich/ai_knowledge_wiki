> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# rill-flow-test
**In one sentence:** rill-flow-test is the end-to-end integration-test harness that registers sample flow descriptors on a live service and drives full submit-and-poll executions to `SUCCEED`.
## Key points
- Maven module `rill-flow-test` inherits parent `com.weibo:rill-flow:0.1.21-SNAPSHOT` (`rill-flow-test/pom.xml:12-18`).
- The module is excluded from release/deploy pipelines via `skipITs=true` (`rill-flow-test/pom.xml:21`), `maven.deploy.skip=true` (`rill-flow-test/pom.xml:22`), and `central-publishing-maven-plugin` with `skipPublishing=true` (`rill-flow-test/pom.xml:42-48`).
- Its only declared dependencies are HTTP/JSON test clients: `org.apache.httpcomponents:httpclient:4.5.14` (`rill-flow-test/pom.xml:25-29`), `com.alibaba:fastjson` (`rill-flow-test/pom.xml:30-33`), and `net.sf.json-lib:json-lib:jdk15` (`rill-flow-test/pom.xml:34-38`).
- The single test class is the ordered Spock spec `com.weibo.rill.flow.sample.SampleApiIT` annotated `@Stepwise` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:72-73`), whose `setup()` reads the target service from system property `api.url` into `domain` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:79-81`).
- The `"run choice sample task"` test (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:85`) posts `../docs/samples/choice-sample.yaml` to `add_descriptor.json?business_id=rillFlowSample&feature_name=choiceSample&alias=release` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:87`), then submits `{"input_num":10}` to `submit.json?descriptor_id=rillFlowSample:choiceSample` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:94`) and asserts `checkDagStatus(execution_id)` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:101`).
- The `"run call api sample task"` test (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:104`) repeats the same register → submit → poll pattern for `call-api-sample.yaml` with `feature_name=callApiSample` and `descriptor_id=rillFlowSample:callApiSample` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:106-120`).
- Completion polling is `checkDagStatus(executionId)` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:133`), which GETs `/flow/get.json?execution_id=` up to 10 times (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:135-136`), returns `true` on `dag_status == "SUCCEED"` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:137-139`), logs on `"FAILED"` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:142-144`), and sleeps 1000 ms between polls (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:145`).
- HTTP helpers `sendPostRequest(url, contentType, requestData)` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:150`) and `sendGetRequest(url, contentType)` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:173`) build clients via `HttpClientBuilder.create().build()` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:151`), parse bodies with `new JsonSlurper().parse(entity.content)` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:163`), and return `{status, content}` maps (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:164-166`).
---
## Build config
Module coordinates and no-publish flags come verbatim from `rill-flow-test/pom.xml:12-23`:

```
<parent>
    <groupId>com.weibo</groupId>
    <artifactId>rill-flow</artifactId>
    <version>0.1.21-SNAPSHOT</version>
</parent>

<artifactId>rill-flow-test</artifactId>

<properties>
    <skipITs>true</skipITs>
    <maven.deploy.skip>true</maven.deploy.skip>
</properties>
```

Publishing skip (`rill-flow-test/pom.xml:42-48`):

```
<plugin>
    <groupId>org.sonatype.central</groupId>
    <artifactId>central-publishing-maven-plugin</artifactId>
    <configuration>
        <skipPublishing>true</skipPublishing>
    </configuration>
</plugin>
```

| Flag | Value | Location |
|---|---|---|
| `skipITs` | `true` | `rill-flow-test/pom.xml:21` |
| `maven.deploy.skip` | `true` | `rill-flow-test/pom.xml:22` |
| `skipPublishing` (central-publishing-maven-plugin) | `true` | `rill-flow-test/pom.xml:46` |

| Dependency | Version / classifier | Location |
|---|---|---|
| `org.apache.httpcomponents:httpclient` | `4.5.14` | `rill-flow-test/pom.xml:25-29` |
| `com.alibaba:fastjson` | (managed) | `rill-flow-test/pom.xml:30-33` |
| `net.sf.json-lib:json-lib` | classifier `jdk15` | `rill-flow-test/pom.xml:34-38` |

## Integration spec
Spec header and service address wiring (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:72-81`):

```
@Stepwise
class SampleApiIT extends Specification {
    String domain;
    def setup(){
        domain = System.getProperty("api.url")
    }
```

Choice-sample flow (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:85-102`):

```
def "run choice sample task"() {
    when:
    def responseJson = sendPostRequest(domain + "/flow/bg/manage/descriptor/add_descriptor.json?business_id=rillFlowSample&feature_name=choiceSample&alias=release", "text/plain", readFileContent("../docs/samples/choice-sample.yaml"))
    then:
    responseJson.status == 200
    responseJson.content.ret == true
    when:
    def submitResponseJson = sendPostRequest(domain + "/flow/submit.json?descriptor_id=rillFlowSample:choiceSample", "application/json", "{\"input_num\":10}")
    then:
    submitResponseJson.status == 200
    submitResponseJson.content.execution_id != ""
    expect:
    assert checkDagStatus(submitResponseJson.content.execution_id)
}
```

Call-API-sample flow (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:104-122`):

```
def "run call api sample task"() {
    when:
    def responseJson = sendPostRequest(domain + "/flow/bg/manage/descriptor/add_descriptor.json?business_id=rillFlowSample&feature_name=callApiSample&alias=release", "text/plain", readFileContent("../docs/samples/call-api-sample.yaml"))
    then:
    responseJson.status == 200
    responseJson.content.ret == true
    when:
    def submitResponseJson = sendPostRequest(domain + "/flow/submit.json?descriptor_id=rillFlowSample:callApiSample", "application/json", "{\"input_num\":10}")
    then:
    submitResponseJson.status == 200
    submitResponseJson.content.execution_id != ""
    expect:
    assert checkDagStatus(submitResponseJson.content.execution_id)
}
```

| Step | Endpoint / parameter | Exact value |
|---|---|---|
| Register choice descriptor | `POST /flow/bg/manage/descriptor/add_descriptor.json` | `business_id=rillFlowSample&feature_name=choiceSample&alias=release`, body `readFileContent("../docs/samples/choice-sample.yaml")`, content-type `text/plain` |
| Submit choice execution | `POST /flow/submit.json` | `descriptor_id=rillFlowSample:choiceSample`, body `{"input_num":10}`, content-type `application/json` |
| Register call-API descriptor | `POST /flow/bg/manage/descriptor/add_descriptor.json` | `business_id=rillFlowSample&feature_name=callApiSample&alias=release`, body `readFileContent("../docs/samples/call-api-sample.yaml")`, content-type `text/plain` |
| Submit call-API execution | `POST /flow/submit.json` | `descriptor_id=rillFlowSample:callApiSample`, body `{"input_num":10}`, content-type `application/json` |
| Poll execution | `GET /flow/get.json` | `execution_id=<execution_id>`, success `dag_status == "SUCCEED"` |

Poll and I/O helpers (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:124-148`):

```
private String readFileContent(String filePath) {
    try {
        return new File(filePath).text
    } catch (IOException e) {
        e.printStackTrace()
        return null
    }
}

private boolean checkDagStatus(String executionId) {
    def i = 0
    while (i < 10) {
        def getResponseJson = sendGetRequest(domain + "/flow/get.json?execution_id=" + executionId, "application/json")
        if (getResponseJson.content.ret.dag_status == "SUCCEED") {
            return true
        }
        i++
        println getResponseJson.content.ret.dag_status
        if (getResponseJson.content.ret.dag_status == "FAILED") {
            println getResponseJson.content.ret
        }
        Thread.sleep(1000)
    }
    return false
}
```

POST/GET senders (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:150-171` and `rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:173-192`):

```
private Map<String, Object> sendPostRequest(String url, String contentType, String requestData) {
    HttpClient httpClient = HttpClientBuilder.create().build()
    ...
    HttpPost httpPost = new HttpPost(url)
    httpPost.addHeader("Content-Type", contentType)
    httpPost.setEntity(new StringEntity(requestData, ContentType.create(contentType)))
    HttpResponse response = httpClient.execute(httpPost)
    ...
}
private Map<String, Object> sendGetRequest(String url, String contentType) {
    HttpClient httpClient = HttpClientBuilder.create().build()
    ...
    HttpGet httpGet = new HttpGet(url)
    httpGet.addHeader("Content-Type", contentType)
    HttpResponse response = httpClient.execute(httpGet)
    ...
}
```

Choice test carries `@Timeout(30)` (`rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy:83`); no truncated files were noted in the chunk — both listed source files were complete.

**Covers:** `rill-flow-test/pom.xml`, `rill-flow-test/src/test/groovy/com/weibo/rill/flow/sample/SampleApiIT.groovy`
