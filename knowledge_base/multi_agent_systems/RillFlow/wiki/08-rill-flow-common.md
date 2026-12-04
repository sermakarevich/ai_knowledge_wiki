> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# rill-flow-common
**In one sentence:** rill-flow-common is the shared library that provides the cross-module error model, HTTP response envelope, DAG/node DTOs, profiling constants, resource-check types, and stateless utilities (auth/signing, serialization, CRC, bean conversion) used by the rest of rill-flow.
## Key points
- Declares Maven module `rill-flow-common` (parent `com.weibo:rill-flow:0.1.21-SNAPSHOT`) depending on `rill-flow-interfaces`, `spring-web`, `guava`, `fastjson`, `jackson-databind`, `servlet-api` (provided), `json-lib:jdk15`, `commons-codec`, and `olympicene-ddl` (08-rill-flow-common.md:26-77).
- Provides `concurrent/BaseExecutorService.java`, an `AbstractExecutorService` whose `shutdown()` is a no-op, `shutdownNow()` returns `Collections.emptyList()`, `awaitTermination()` returns `false`, and `isShutdown()`/`isTerminated()` return `false` (08-rill-flow-common.md:108-134).
- Defines the error model `exception/TaskException.java` (`@ResponseStatus(HttpStatus.BAD_REQUEST)`) carrying `errorCode:int` plus `executionId:String` with eight constructors taking `errorCode`, `BizError`, `errorMsg`, `executionId`, and/or `cause` (08-rill-flow-common.md:253-313).
- Defines `model/BizError.java` enum with `BASE_ERROR_CODE = 30100`, wire code `getCode() = 30100 + code`, `valueOf(int)` subtracting the base (defaulting to `ERROR_INTERNAL`), and `toJson()` producing `{"error","error_code"}` keys (08-rill-flow-common.md:482-519).
- Defines the HTTP envelope `model/HttpResponse.java` with `@JsonProperty` fields `request_id`, `error_code`, `error`, `pass_through`, `data`, private constructor, and factories `error(code,msg)`, `error(bizError)`, `error(code,msg,passThrough)`, `data(object)` (08-rill-flow-common.md:715-771).
- Defines resource-governance types `function/ResourceCheckConfig.java` (`check_type`/`key_resources`, `CheckType` values `short_board`/`long_board`/`key_resource`/`skip` with unknown strings parsed to `SKIP`) and `function/ResourceStatus.java` (`resourceName`, `taskNames`, `resourceLimitedTime`, `updateTime`, `resourceScore`, `isLimited()` comparing `resourceLimitedTime >= System.currentTimeMillis()`) (08-rill-flow-common.md:350-431).
- Provides stateless utilities: `util/AuthHttpUtil.java` (URL encode/decode, sorted `paramToQueryString`, `calculateSign`/`addSignToParam` via `HmacSHA1Signature`), `util/HmacSHA1Signature.java` (`HmacSHA1`, Base64 output, cloned-prototype `Mac`), `util/SerializerUtil.java` (Jackson `ObjectMapperFactory.getJSONMapper()`, failures wrapped as `TaskException(ERROR_DATA_FORMAT)`), `util/Crc32Util.java` (`ThreadLocal<CRC32>`), and `util/CommonUtil.java` (`str2IntList`/`str2int`/`str2long`/`beanToMap`) (08-rill-flow-common.md:1093-1470).
- Defines DAG/UI DTOs and profiling constants: `model/DAGDetail.java`, `model/DAGRecord.java`, `model/Node.java`, `model/NodeType.java`, `model/BusinessHeapStatus.java`, `model/User.java`, `model/UserLoginRequest.java`, plus `constant/AccessStatisticResult.java`, `constant/ProfileConstants.java` (`STATISTIC_PERIOD = 10`), `constant/ReservedConstant.java` (`EXECUTION_ID_CONNECTOR = "_c_"`, `COLON = ":"`), `model/ProfileType.java` (default intervals `50/200/500/1000`, `slowThreshold 200`), and `model/HttpFeature.java` / `model/HttpResponseFlag.java` (08-rill-flow-common.md:158-166, 190-192, 216-223, 550-559, 592-602, 634-641, 668-687, 795-797, 829-843, 871-889, 925-940, 989-991, 1020-1032).
---
## Build module (pom.xml)
`rill-flow-common/pom.xml` (08-rill-flow-common.md:6-80):
```xml
<parent>
    <artifactId>rill-flow</artifactId>
    <groupId>com.weibo</groupId>
    <version>0.1.21-SNAPSHOT</version>
</parent>
<modelVersion>4.0.0</modelVersion>
<artifactId>rill-flow-common</artifactId>
```
Dependencies (08-rill-flow-common.md:36-77):

| artifact | notes |
|---|---|
| `com.weibo:rill-flow-interfaces` | sibling module |
| `org.springframework:spring-web` | e.g. `HttpStatus`, `ResponseStatus` used by `TaskException` |
| `com.google.guava:guava` | — |
| `com.alibaba:fastjson` | `JSONObject` in `BizError`, `DAGDetail` |
| `com.fasterxml.jackson.core:jackson-databind` | `ObjectMapper` in `SerializerUtil`, `@JsonProperty`/`@JsonCreator` |
| `javax.servlet:servlet-api` (provided) | — |
| `net.sf.json-lib:json-lib:jdk15` | classifier `jdk15` |
| `commons-codec:commons-codec` | `Base64` in `HmacSHA1Signature` |
| `com.weibo:olympicene-ddl:${project.version}` | `ObjectMapperFactory` in `SerializerUtil` |

## concurrent
`concurrent/BaseExecutorService.java` (08-rill-flow-common.md:82-135):
```java
public abstract class BaseExecutorService extends AbstractExecutorService {
    @Override
    public void shutdown() {
        // do nothing
    }
    @Override
    public List<Runnable> shutdownNow() {
        return Collections.emptyList();
    }
    @Override
    public boolean awaitTermination(long timeout, TimeUnit unit) throws InterruptedException {
        return false;
    }
    @Override
    public boolean isShutdown() {
        return false;
    }
    @Override
    public boolean isTerminated() {
        return false;
    }
}
```
No `execute()` implementation; subclasses supply it, lifecycle methods are inert.

## constant
`constant/AccessStatisticResult.java` (08-rill-flow-common.md:137-167):
```java
public class AccessStatisticResult {
    public int totalCount = 0;
    public int maxCount = -1;
    public int minCount = -1;
    public int slowCount = 0;
    public double costTime = 0;
    public long slowThreshold = 200;
    public long[] intervalCounts = new long[5];
}
```
`constant/ProfileConstants.java` (08-rill-flow-common.md:169-193):
```java
public class ProfileConstants {
    public static final int STATISTIC_PERIOD = 10;
}
```
`constant/ReservedConstant.java` (08-rill-flow-common.md:195-224):
```java
public class ReservedConstant {
    public static final String EXECUTION_ID_CONNECTOR = "_c_";
    public static final String COLON = ":";
    private ReservedConstant() {
    }
}
```

## exception
`exception/TaskException.java` (08-rill-flow-common.md:226-314):
```java
@ResponseStatus(HttpStatus.BAD_REQUEST)
public class TaskException extends RuntimeException {
    private final int errorCode;
    private final String executionId;
    public TaskException(final int errorCode, final String errorMsg) { ... }
    public TaskException(final int errorCode, final String errorMsg, final Throwable cause) { ... }
    public TaskException(final int errorCode, final Throwable cause) { ... }
    public TaskException(final BizError bizError, final String errorMsg) { ... }
    public TaskException(BizError bizError, String executionId, String errorMsg) {
        super(errorMsg);
        this.errorCode = bizError.getCode();
        this.executionId = executionId;
    }
    public TaskException(final BizError bizError) { super(bizError.getCauseMsg()); ... }
    public TaskException(final BizError bizError, final String errorMsg, final Throwable cause) { ... }
    public TaskException(final BizError bizError, final Throwable cause) { ... }
    public int getErrorCode() { return errorCode; }
    public String getExecutionId() { return executionId; }
}
```
Constructors without an explicit `executionId` set it to `StringUtils.EMPTY` (08-rill-flow-common.md:258-303).

## function (resource governance)
`function/ResourceCheckConfig.java` (08-rill-flow-common.md:316-387):
```java
public ResourceCheckConfig(@JsonProperty("check_type") CheckType checkType,
                           @JsonProperty("key_resources") List<String> keyResources)
```
| `CheckType` enum | `@JsonValue` |
|---|---|
| `SHORT_BOARD` | `short_board` |
| `LONG_BOARD` | `long_board` |
| `KEY_RESOURCE` | `key_resource` |
| `SKIP` | `skip` |
`parse(String type)` returns the matching `CheckType`, else `SKIP` (08-rill-flow-common.md:370-379). Class Lombok annotations: `@Builder @Getter @Setter @ToString @NoArgsConstructor` (08-rill-flow-common.md:345-350).
`function/ResourceStatus.java` (08-rill-flow-common.md:389-431):
```java
@Getter @Setter @Builder
public class ResourceStatus {
    private String resourceName;
    private List<String> taskNames;
    private volatile long resourceLimitedTime;
    private volatile long updateTime;
    private volatile Long resourceScore;
    public boolean isLimited() {
        return resourceLimitedTime >= System.currentTimeMillis();
    }
}
```

## model (errors, HTTP, DAG/node DTOs)
`model/BizError.java` (08-rill-flow-common.md:433-520):
```java
private static final int BASE_ERROR_CODE = 30100;
public int getCode() { return BASE_ERROR_CODE + code; }
public static BizError valueOf(int code) {
    int realCode = code - BASE_ERROR_CODE;
    ...
    return BizError.ERROR_INTERNAL;
}
public static JSONObject toJson(BizError bizError) {
    JSONObject errorInfo = new JSONObject();
    errorInfo.put("error", bizError.causeMsg);
    errorInfo.put("error_code", bizError.getCode());
    return errorInfo;
}
```
| enum constant | code | causeMsg |
|---|---|---|
| `ERROR_INTERNAL` | 1 | `internal server error` |
| `ERROR_URI` | 2 | `incorrect uri` |
| `ERROR_AUTH` | 4 | `auth failed` |
| `ERROR_UNSUPPORTED` | 5 | `unsupported` |
| `ERROR_PROCESS_FAIL` | 6 | `process fail` |
| `ERROR_DEGRADED` | 7 | `feature degraded` |
| `ERROR_FORBIDDEN` | 8 | `forbidden` |
| `ERROR_DATA_FORMAT` | 9 | `error data format` |
| `ERROR_DATA_RESTRICTION` | 10 | `restriction violation` |
| `ERROR_HYSTRIX` | 11 | `hystrix` |
| `ERROR_MISSING_PARAMETER` | 12 | `missing parameter args` |
| `ERROR_INVOKE_URI` | 13 | `error invoke uri` |
| `ERROR_REDIRECT_URL` | 14 | `error redirect url` |
| `ERROR_RUNTIME_STORAGE_USAGE_LIMIT` | 100 | `dag runtime storage usage limit` |
| `ERROR_RUNTIME_RESOURCE_STATUS_LIMIT` | 101 | `dag runtime resource status limit` |

`model/HttpResponse.java` (08-rill-flow-common.md:690-772):
```java
@JsonProperty("request_id") private String requestId;
@JsonProperty("error_code") private Integer errorCode;
@JsonProperty("error") private String errorMsg;
@JsonProperty("pass_through") private Boolean passThrough;
@JsonProperty("data") private Object data;
private HttpResponse() { }
public static HttpResponse error(final int errorCode, final String errorMsg) { ... }
public static HttpResponse data(final Object object) { ... }
public static HttpResponse error(BizError bizError) { ... }
public static HttpResponse error(final int errorCode, final String errorMsg, final Boolean passThrough) { ... }
```
`model/HttpResponseFlag.java` (08-rill-flow-common.md:774-798): `public enum HttpResponseFlag { OK, ERROR }`.
`model/HttpFeature.java` (08-rill-flow-common.md:644-688): `ACCESS_LOG`, `CONN_FAILFAST`, `SERVER_ERROR_FAILFAST`, `PROFILE`.
`model/DAGDetail.java` (08-rill-flow-common.md:562-603): `@Builder @Data` with `workspace`, `dagName`, `type`, `version`, `commonMapping:JSONObject`, `defaultContext:JSONObject`, `status`, `dagData:String`, `id:int`.
`model/DAGRecord.java` (08-rill-flow-common.md:605-642): `@Builder @Data` with `businessId`, `featureId`, `alias`, `descriptorId`, `createTime:Long`, `updateTime:Long`.
`model/Node.java` (08-rill-flow-common.md:800-844): `@Builder @Data` with `id:int`, `name`, `category`, `status`, `resourceName`, `pattern`, `inputMappings`, `outputMappings`, `conditions`, `keyExp`, `tolerance`, `icon`, `schema` (all `String` except `id`).
`model/NodeType.java` (08-rill-flow-common.md:846-889):
| enum | `getType()` |
|---|---|
| `FUNCTION` | `function` |
| `HTTP_HTTPS` | `http/https` |
| `RILL_FLOW` | `rillflow` |
| `AB` | `ab` |
| `FOREACH` | `foreach` |
| `RETURN` | `return` |
`model/BusinessHeapStatus.java` (08-rill-flow-common.md:522-560): `@Getter @Setter @Builder` with `serviceId:String`, `collectTime:long`, `statisticDuration:int`, `statisticTimePeriodStartTime:long`, `statisticTimePeriodEndTime:long`, `runningCount:Long`, `successCount:Long`, `failedCount:Long`.
`model/ProfileType.java` (08-rill-flow-common.md:891-966):
```java
public ProfileType() { this("DEFAULT"); }
public ProfileType(String type) { this(type, 50, 200, 500, 1000, 200); }
public ProfileType(String type, long interval1, long interval2, long interval3, long interval4, long slowThreshold)
```
Getters: `getType/getInterval1..4/getSlowThreshold`.
`model/User.java` (08-rill-flow-common.md:968-992): `public interface User { long getUid(); }`.
`model/UserLoginRequest.java` (08-rill-flow-common.md:994-1033): `@Data implements Serializable` with `username:String`, `password:String`, `autoLogin:boolean`, `type:String` (NotNull annotations commented out).

## util
`util/AuthHttpUtil.java` (08-rill-flow-common.md:1035-1155):
```java
public static String urlEncode(String value, String encoding)  // null -> "", "+"->"%20", "*"->"%2A", "~"->"%7E", "/"->"%2F"; wraps UnsupportedEncodingException as IllegalArgumentException("FailedToEncodeUri")
public static String urlDecode(String value, String encoding)  // blank -> value as-is; failure -> IllegalArgumentException("FailedToDecodeUrl")
public static String paramToQueryString(Map<String, String> params, String charset)  // null/empty -> null; keys sorted, "k=v" joined with "&"
public static void addSignToParam(Map<String, String> params, String key)  // null/empty -> return; else params.put("sign", sign)
public static String calculateSign(Map<String, String> params, String key)  // null/empty -> null; signs paramToQueryString(params,"utf-8") via new HmacSHA1Signature().computeSignature(key, paramStr)
```
`util/HmacSHA1Signature.java` (08-rill-flow-common.md:1309-1419): constants `DEFAULT_ENCODING = "UTF-8"`, `ALGORITHM = "HmacSHA1"`, `VERSION = "1"`; shared `volatile Mac macInstance` prototype cloned per `sign(key,data)` with `SecretKeySpec`; `computeSignature(String key, String data)` Base64-encodes the HMAC bytes.
`util/SerializerUtil.java` (08-rill-flow-common.md:1421-1471):
```java
private static final ObjectMapper MAPPER = ObjectMapperFactory.getJSONMapper();
public static String serializeToString(Object object) // MAPPER.writeValueAsString, catch -> TaskException(BizError.ERROR_DATA_FORMAT, e)
public static <T> T deserialize(byte[] bytes, Class<T> type) // MAPPER.readValue, catch -> TaskException(BizError.ERROR_DATA_FORMAT, e)
```
`util/Crc32Util.java` (08-rill-flow-common.md:1270-1307):
```java
private static final ThreadLocal<CRC32> crc32 = ThreadLocal.withInitial(CRC32::new);
public static long crc32(byte[] b) { CRC32 c = crc32.get(); c.reset(); c.update(b); return c.getValue(); }
```
`util/CommonUtil.java` (08-rill-flow-common.md:1157-1268): `str2IntList(String s)` splits on `","`, trims, keeps `> 0`; `str2int(s)` defaults `0`, `str2long(s)` defaults `0L` (null-safe, exception-safe via `NumberUtils.toLong` / `Integer.parseInt`); `beanToMap(Object obj, Set<String> ignoreFields)` always ignores `"class"`, skips null-valued properties via `Introspector` getters, returns `Collections.emptyMap()` with `log.warn` on failure.

**Covers:** rill-flow-common/pom.xml; `concurrent/BaseExecutorService.java`; `constant/AccessStatisticResult.java`, `constant/ProfileConstants.java`, `constant/ReservedConstant.java`; `exception/TaskException.java`; `function/ResourceCheckConfig.java`, `function/ResourceStatus.java`; `model/BizError.java`, `model/BusinessHeapStatus.java`, `model/DAGDetail.java`, `model/DAGRecord.java`, `model/HttpFeature.java`, `model/HttpResponse.java`, `model/HttpResponseFlag.java`, `model/Node.java`, `model/NodeType.java`, `model/ProfileType.java`, `model/User.java`, `model/UserLoginRequest.java`; `util/AuthHttpUtil.java`, `util/CommonUtil.java`, `util/Crc32Util.java`, `util/HmacSHA1Signature.java`, `util/SerializerUtil.java`
