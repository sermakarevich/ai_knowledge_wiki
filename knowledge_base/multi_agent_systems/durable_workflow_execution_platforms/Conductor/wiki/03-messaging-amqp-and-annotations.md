[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# AMQP + Annotations + Annotations-Processor + AWSS3-Storage
**In one sentence:** This macro-component provides RabbitMQ-backed event queues (queue/exchange modes with retry and channel pooling), Java-to-protobuf annotations plus the generator that turns them into `.proto` files and mappers, and S3-backed external-payload/file storage via presigned URLs.
## Key points
- AMQP module wires RabbitMQ via `amqp-client` plus `commons-lang3`, `guava`, `rxjava` with Spring Boot compile-only deps (03-amqp-and-annotations-and-annotations-processor-a.md:9-20).
- `AMQPConnection` is a singleton holding separate `publisherConnection`/`subscriberConnection`, two channel pools, and `AMQPRetryPattern retrySettings` (03-amqp-and-annotations-and-annotations-processor-a.md:67-79).
- `AMQPObservableQueue` implements `ObservableQueue` with `useExchange`, `batchSize`, `pollTimeInMS`, sequential vs event-based `observe()`, and queue-only `ack`/`nack` via delivery-tag `basicAck`/`basicNack` (03-amqp-and-annotations-and-annotations-processor-a.md:349-393, 03-amqp-and-annotations-and-annotations-processor-a.md:483-568).
- Queue/exchange addressing is parsed by `AMQPSettings.fromURI()` with regex `^(?<type>amqp_(?:queue|exchange))?:?(?<name>[^?]+)\??(?<params>.*)$` and params `exchangeType,bindQueueName,routingKey,deliveryMode,durable,exclusive,autoDelete,maxPriority` (03-amqp-and-annotations-and-annotations-processor-a.md:1290-1293, 03-amqp-and-annotations-and-annotations-processor-a.md:1419-1488).
- `annotations` defines only three runtime annotations: `@ProtoEnum` (TYPE), `@ProtoField(id)` (FIELD), `@ProtoMessage(toProto/fromProto/wrapper)` (TYPE) for POJO-to-protobuf mapping (03-amqp-and-annotations-and-annotations-processor-a.md:2218-2220, 03-amqp-and-annotations-and-annotations-processor-a.md:2250-2261, 03-amqp-and-annotations-and-annotations-processor-a.md:2292-2317).
- `annotations-processor` scans a jar for `@ProtoMessage` classes and emits `<Name>.proto` under `model/<name>.proto` plus `AbstractProtoMapper.java` via Handlebars `file.proto`/`message.proto` templates and JavaPoet (03-amqp-and-annotations-and-annotations-processor-a.md:2813-2826, 03-amqp-and-annotations-and-annotations-processor-a.md:2917-2971, 03-amqp-and-annotations-and-annotations-processor-a.md:4019-4047).
- `awss3-storage` implements `ExternalPayloadStorage` (`S3PayloadStorage`) with presigned PUT/GET, direct `putObject`/`getObject`, and `workflow/input|output/,task/input|output/` + `idGenerator.generate() + ".json"` keys, plus `FileStorage` (`S3FileStorage`) with single-part and multipart presigned URLs (03-amqp-and-annotations-and-annotations-processor-a.md:4381-4443, 03-amqp-and-annotations-and-annotations-processor-a.md:4455-4514, 03-amqp-and-annotations-and-annotations-processor-a.md:4669-4764).
- Truncated in chunk (contents not fully visible, not guessed): `AMQPConnection.java` cut at ~289, `AMQPObservableQueue.java` cut at ~572, `AMQPSettings.java` tail cut at ~1578, `AMQPObservableQueueTest.java` cut at ~2003 (03-amqp-and-annotations-and-annotations-processor-a.md:289, 03-amqp-and-annotations-and-annotations-processor-a.md:572, 03-amqp-and-annotations-and-annotations-processor-a.md:1578, 03-amqp-and-annotations-and-annotations-processor-a.md:2003).
---
## AMQP event queues
RabbitMQ `ObservableQueue` provider supporting both plain queues and exchanges (03-amqp-and-annotations-and-annotations-processor-a.md:3-5).

Dependencies (`amqp/build.gradle`) (03-amqp-and-annotations-and-annotations-processor-a.md:7-21):
```
dependencies {
    implementation project(':conductor-common')
    implementation project(':conductor-core')
    implementation "com.rabbitmq:amqp-client:${revAmqpClient}"
    implementation "org.apache.commons:commons-lang3:"
    implementation "com.google.guava:guava:${revGuava}"
    implementation "io.reactivex:rxjava:${revRxJava}"
    compileOnly 'org.springframework.boot:spring-boot-starter'
    compileOnly 'org.springframework.boot:spring-boot-starter-web'
}
```

### AMQPConnection (singleton + pools + retry loop)
Holds two connections and two pools (03-amqp-and-annotations-and-annotations-processor-a.md:67-79):
```
private volatile Connection publisherConnection = null;
private volatile Connection subscriberConnection = null;
private static AMQPConnection amqpConnection = null;
private static final Map<ConnectionType, Set<Channel>> availableChannelPool = new ConcurrentHashMap<ConnectionType, Set<Channel>>();
private static final Map<String, Channel> subscriberReservedChannelPool = new ConcurrentHashMap<String, Channel>();
private static AMQPRetryPattern retrySettings = null;
```
Access (03-amqp-and-annotations-and-annotations-processor-a.md:88-102):
```
public static synchronized AMQPConnection getInstance(
        final ConnectionFactory factory,
        final Address[] address,
        final AMQPRetryPattern retrySettings)
public static void setAMQPConnection(AMQPConnection amqpConnection) // Exposed for UT
```
Behavior visible in chunk: `createConnection(connectionPrefix)` loops forever, names connections `System.getenv("HOSTNAME") + "-" + connectionPrefix`, adds `ShutdownListener` + `BlockedListener`, and on `IOException`/`TimeoutException` calls `retry.continueOrPropogate(e, retryIndex)` or throws `RuntimeException` when `retrySettings == null` (03-amqp-and-annotations-and-annotations-processor-a.md:108-195). `getOrCreateChannel(connectionType, queueOrExchangeName)` reuses `subscriberReservedChannelPool` key `connectionType + ";" + queueOrExchangeName` for `SUBSCRIBER` and borrows per `PUBLISHER` (03-amqp-and-annotations-and-annotations-processor-a.md:197-232).

### AMQPObservableQueue
Constructor validates all inputs (03-amqp-and-annotations-and-annotations-processor-a.md:364-393):
```
public AMQPObservableQueue(
        ConnectionFactory factory,
        Address[] addresses,
        boolean useExchange,
        AMQPSettings settings,
        AMQPRetryPattern retrySettings,
        int batchSize,
        int pollTimeInMS)
// throws IllegalArgumentException when factory/addresses/settings null,
// batchSize <= 0, pollTimeInMS <= 0
```
Identity (03-amqp-and-annotations-and-annotations-processor-a.md:456-477):
```
getType() -> useExchange ? AMQP_EXCHANGE_TYPE : AMQP_QUEUE_TYPE
getName() -> settings.getEventName()
getURI()  -> settings.getQueueOrExchangeName()
```
Consume modes in `observe()`: `settings.isSequentialProcessing()` → `receiveMessages()` + `Observable.interval(pollTimeInMS, MILLISECONDS)` draining `LinkedBlockingQueue<Message> messages`; else event-based `receiveMessages(subscriber)` (03-amqp-and-annotations-and-annotations-processor-a.md:396-454). Ack path only when `!useExchange`; `ackMsg` uses `basicAck(Long.parseLong(message.getReceipt()), false)`; `nack` uses `basicNack(..., false, false)`; both retry via `retrySettings.continueOrPropogate` (03-amqp-and-annotations-and-annotations-processor-a.md:483-568).

### Config: properties, provider, Spring wiring
`@ConfigurationProperties("conductor.event-queues.amqp")` defaults (03-amqp-and-annotations-and-annotations-processor-a.md:694-789):
| Property | Default |
|---|---|
| `batchSize` | `1` |
| `pollTimeDuration` | `100ms` |
| `hosts` | `ConnectionFactory.DEFAULT_HOST` |
| `username` / `password` / `virtualHost` | `DEFAULT_USER` / `DEFAULT_PASS` / `DEFAULT_VHOST` |
| `port` | `PROTOCOL.PORT` |
| `connectionTimeoutInMilliSecs` / `handshakeTimeoutInMilliSecs` | `180000` |
| `networkRecoveryIntervalInMilliSecs` | `5000` |
| `requestHeartbeatTimeoutInSecs` | `30` |
| `maxChannelCount` | `5000` |
| `limit` / `duration` / `retryType` | `50` / `1000` / `REGULARINTERVALS` |
| `durable` / `exclusive` / `autoDelete` | `true` / `false` / `false` |
| `contentType` / `contentEncoding` | `application/json` / `UTF-8` |
| `exchangeType` / `queueType` | `topic` / `classic` |
| `sequentialMsgProcessing` | `true` |
| `deliveryMode` | `2` |
| `useExchange` | `true` |
| `listenerQueuePrefix` | `""` |
| `useSslProtocol` | `false` |
| `useNio` | `false` |

Retry (`AMQPRetryPattern`, 03-amqp-and-annotations-and-annotations-processor-a.md:1070-1107):
```
public void continueOrPropogate(Exception ex, int retryIndex)
// if (retryIndex > limit) throw ex;
// REGULARINTERVALS: waitDuration = duration
// INCREMENTALINTERVALS: waitDuration = duration * retryIndex
// EXPONENTIALBACKOFF: waitDuration = (long) Math.pow(2, retryIndex) * duration
// Thread.sleep(waitDuration)
```
Defaults `limit=50, duration=1000, type=REGULARINTERVALS` (03-amqp-and-annotations-and-annotations-processor-a.md:1072-1074); `RetryType` enum is `REGULARINTERVALS, EXPONENTIALBACKOFF, INCREMENTALINTERVALS` (03-amqp-and-annotations-and-annotations-processor-a.md:1622-1626); `ConnectionType` enum is `PUBLISHER, SUBSCRIBER` (03-amqp-and-annotations-and-annotations-processor-a.md:1598-1601).

Spring config (`AMQPEventQueueConfiguration`, 03-amqp-and-annotations-and-annotations-processor-a.md:607-665):
```
@Configuration(proxyBeanMethods = false)
@EnableConfigurationProperties(AMQPEventQueueProperties.class)
@ConditionalOnProperty(name = "conductor.event-queues.amqp.enabled", havingValue = "true")
// QUEUE_TYPE: AMQP_QUEUE("amqp_queue"), AMQP_EXCHANGE("amqp_exchange")
// @Bean amqpEventQueueProvider -> new AMQPEventQueueProvider(properties, "amqp_queue", false)
// @Bean amqpExchangeEventQueueProvider -> new AMQPEventQueueProvider(properties, "amqp_exchange", true)
// @ConditionalOnProperty(name="conductor.default-event-queue.type", havingValue="amqp")
// getQueues(): COMPLETED+FAILED queues named (listenerQueuePrefix or appId+"_amqp_notify_"+stack) + status.name()
```
Provider caches per URI (03-amqp-and-annotations-and-annotations-processor-a.md:1021-1048):
```
protected Map<String, AMQPObservableQueue> queues = new ConcurrentHashMap<>();
getQueue(String queueURI) -> queues.computeIfAbsent(queueURI, q -> new Builder(properties).build(useExchange, q, queueType))
```

### URI + settings + constants
Constants (`AMQPConstants`, 03-amqp-and-annotations-and-annotations-processor-a.md:1177-1248): `AMQP_QUEUE_TYPE="amqp_queue"`, `AMQP_EXCHANGE_TYPE="amqp_exchange"`, `PROPERTY_KEY_TEMPLATE="conductor.event-queues.amqp.%s"`, defaults `DEFAULT_CONTENT_TYPE`, `DEFAULT_CONTENT_ENCODING`, `DEFAULT_EXCHANGE_TYPE="topic"`, `DEFAULT_DURABLE=true`, `DEFAULT_EXCLUSIVE=false`, `DEFAULT_AUTO_DELETE=false`, `DEFAULT_DELIVERY_MODE=2`, `DEFAULT_BATCH_SIZE=1`, `DEFAULT_POLL_TIME_MS=100` plus `INFO_CHANNEL_*` log templates. Param keys (`AMQPConfigurations`, 03-amqp-and-annotations-and-annotations-processor-a.md:1130-1152): `exchangeType, bindQueueName, routingKey, deliveryMode, durable, exclusive, autoDelete, maxPriority`.

URI examples from Javadoc (03-amqp-and-annotations-and-annotations-processor-a.md:1404-1414):
```
amqp_queue:myQueue?deliveryMode=1&autoDelete=true&exclusive=true
amqp_exchange:myExchange?bindQueueName=myQueue&exchangeType=topic&routingKey=myRoutingKey&exclusive=true
```
`AMQPSettings` ctor seeds `durable, exclusive, autoDelete, contentType, contentEncoding, exchangeType, queueType, sequentialProcessing, deliveryMode` from properties, `routingKey=""`, `type=QUEUE` (03-amqp-and-annotations-and-annotations-processor-a.md:1313-1332); `setDeliveryMode` accepts only `1` or `2` (03-amqp-and-annotations-and-annotations-processor-a.md:1389-1395); missing `exchangeBoundQueueName` defaults to `"bound_to_"+queueOrExchangeName` (03-amqp-and-annotations-and-annotations-processor-a.md:1370-1375); `maxPriority` param maps to `arguments.put("x-max-priority", ...)` (03-amqp-and-annotations-and-annotations-processor-a.md:1479-1482). Tests assert `amqp_exchange:` → `EXCHANGE` and `amqp_queue:` → `QUEUE`, defaults `exchangeType=topic`, `bound_to_<name>` fallback, and `deliveryMode=3` throws `IllegalArgumentException` (03-amqp-and-annotations-and-annotations-processor-a.md:2066-2166).

## Annotations
5 source files; purpose: convert Java POJOs to protobuf files (03-amqp-and-annotations-and-annotations-processor-a.md:2173-2182). `build.gradle` has empty `dependencies {}` (03-amqp-and-annotations-and-annotations-processor-a.md:2184-2190).
```
@Retention(RUNTIME) @Target(TYPE) public @interface ProtoEnum {} // 03-amqp-and-annotations-and-annotations-processor-a.md:2218-2220
@Retention(RUNTIME) @Target(FIELD) public @interface ProtoField { int id(); } // id mandatory, never change (03-amqp-and-annotations-and-annotations-processor-a.md:2250-2261)
@Retention(RUNTIME) @Target(TYPE) public @interface ProtoMessage {
  boolean toProto() default true; boolean fromProto() default true; boolean wrapper() default false;
} // 03-amqp-and-annotations-and-annotations-processor-a.md:2292-2317
```

## Annotations-processor (protogen)
22 source files; purpose: generate protobuf files from the annotations (03-amqp-and-annotations-and-annotations-processor-a.md:2323-2327). Deps: `conductor-annotations`, `guava:33.5.0-jre`, `javapoet:1.13.0`, `handlebars:4.5.0`, `protobuf-java:${revProtoBuf}`, `jakarta.annotation-api:2.1.1`, `gradleApi()` (03-amqp-and-annotations-and-annotations-processor-a.md:2329-2348). Example (03-amqp-and-annotations-and-annotations-processor-a.md:2377-2384):
```
@ProtoMessage public class Example {
  @ProtoField(id = 1) public String name;
  @ProtoField(id = 2) public Long count;
}
```
Pipeline: `ProtoGenTask.main(args[8])` order `protoPackage, javaPackage, goPackage, protosDir, mapperDir, mapperPackage, sourceJar, sourcePackage` → `processPackage` → `writeMapper` → `writeProtos` (03-amqp-and-annotations-and-annotations-processor-a.md:3106-3124, 03-amqp-and-annotations-and-annotations-processor-a.md:3095-3104). `ProtoGen.processPackage` scans `ClassPath.from(URLClassLoader(jar)).getTopLevelClassesRecursive(package)` and keeps classes with `@ProtoMessage` (03-amqp-and-annotations-and-annotations-processor-a.md:2973-2995); `ProtoFile` names output `object.getSimpleName()+ "Pb"` at `model/<lowercase>.proto` (03-amqp-and-annotations-and-annotations-processor-a.md:2802-2826); `writeMapper` emits `AbstractProtoMapper.java` with `@Generated("com.netflix.conductor.annotationsprocessor.protogen")` (03-amqp-and-annotations-and-annotations-processor-a.md:2902-2952); templates (03-amqp-and-annotations-and-annotations-processor-a.md:4019-4047):
```
syntax = "proto3"; package {{protoPackageName}};
option java_package = "{{javaPackageName}}"; option java_outer_classname = "{{javaClassName}}"; option go_package = "{{goPackageName}}";
{{protoClass}} {{name}} { ... {{protoTypeDeclaration}}; }
```
`AbstractMessage` asserts `@ProtoMessage|@ProtoEnum`, registers via `TypeMapper.INSTANCE.declare`, collects nested `@ProtoEnum`/`@ProtoMessage` classes (03-amqp-and-annotations-and-annotations-processor-a.md:2422-2447); `Message` collects only fields with `@ProtoField` using `ann.id()` (03-amqp-and-annotations-and-annotations-processor-a.md:2666-2675), skipping `toProto`/`fromProto` generation when `!toProto()||wrapper()` / `!fromProto()||wrapper()` (03-amqp-and-annotations-and-annotations-processor-a.md:2687-2713); `Enum` assigns `protoIndex++` per `isEnumConstant` and emits `toProto/fromProto` switch with `default: throw new IllegalArgumentException("Unexpected enum constant: " + from)` and `"%s = %d"` declarations (03-amqp-and-annotations-and-annotations-processor-a.md:2567-2628). Expected output (`example.proto.txt`, 03-amqp-and-annotations-and-annotations-processor-a.md:4127-4139): `message Example { string name = 1; int64 count = 2; }` with `java_outer_classname "ExamplePb"`.
Type system: `TypeMapper` pre-registers `int/Integer→int32, long/Long→int64, String→string, bool→bool`, `Object→google.protobuf.Value (struct.proto)`, `Any→google.protobuf.Any (any.proto)`; `List/Set/LinkedList→ListType`, `Map→MapType`, else `IllegalArgumentException("Cannot map type: "+t)`; `declare` throws on duplicate (03-amqp-and-annotations-and-annotations-processor-a.md:3828-3919). `MapType.getProtoType` is `map<key,value>` and rejects non-scalar keys (03-amqp-and-annotations-and-annotations-processor-a.md:3624-3632); `ListType.getProtoType` is `repeated <value>` (03-amqp-and-annotations-and-annotations-processor-a.md:3499-3501).

## AWSS3-storage
9 source files; purpose: external payload into S3 blob (03-amqp-and-annotations-and-annotations-processor-a.md:4145-4151). Deps: `conductor-common`, `conductor-core`, Spring Boot compile-only, `s3:${revAwsSdk}`, `sts:${revAwsSdk}`, `commons-lang3` (03-amqp-and-annotations-and-annotations-processor-a.md:4169-4177).

### Payload storage (`com.netflix.conductor.s3`)
`@ConfigurationProperties("conductor.external-payload-storage.s3")` (03-amqp-and-annotations-and-annotations-processor-a.md:4263-4299):
| Property | Default |
|---|---|
| `bucketName` | `conductor_payloads` |
| `signedUrlExpirationDuration` (`@DurationUnit(SECONDS)`) | `Duration.ofSeconds(5)` |
| `region` | `us-east-1` |
`S3Configuration` active only when `conductor.external-payload-storage.type=s3`; default `S3Client`/`S3Presigner` built with `Region.of(properties.getRegion())` when `...s3.use_default_client=true` (or missing) (03-amqp-and-annotations-and-annotations-processor-a.md:4210-4237).
`S3PayloadStorage(IDGenerator, S3Properties, S3Client, S3Presigner)` caches `bucketName` and `expirationSec = signedUrlExpirationDuration.getSeconds()`, `CONTENT_TYPE="application/json"` (03-amqp-and-annotations-and-annotations-processor-a.md:4354-4373). `getLocation(operation, payloadType, path)`: reuses non-blank `path` else `getObjectKey(payloadType)`; `WRITE→presignPutObject` with `contentType`, `READ→presignGetObject`, both `signatureDuration=ofSeconds(expirationSec)`; `SdkException→TransientException`, other `Exception→NonTransientException("Error generating presigned URL")` (03-amqp-and-annotations-and-annotations-processor-a.md:4381-4443). `upload` sets `contentLength(payloadSize)` and `RequestBody.fromInputStream`; `download` returns `s3Client.getObject`; `SdkException→TransientException` (03-amqp-and-annotations-and-annotations-processor-a.md:4454-4494). Key prefixes (03-amqp-and-annotations-and-annotations-processor-a.md:4496-4514): `WORKFLOW_INPUT→workflow/input/`, `WORKFLOW_OUTPUT→workflow/output/`, `TASK_INPUT→task/input/`, `TASK_OUTPUT→task/output/`, suffix `idGenerator.generate()+".json"`.

### File storage (`org.conductoross.conductor.s3`)
`@ConfigurationProperties("conductor.file-storage.s3")`: `bucketName` (no default), `region="us-east-1"` (03-amqp-and-annotations-and-annotations-processor-a.md:4594-4615); metadata JSON documents `conductor.file-storage.s3.bucket-name/region` (03-amqp-and-annotations-and-annotations-processor-a.md:4771-4796). `S3FileStorageConfiguration` requires `conductor.file-storage.enabled=true` and `conductor.file-storage.type=s3` for `fileStorageS3Client/fileStorageS3Presigner/s3FileStorage` beans (03-amqp-and-annotations-and-annotations-processor-a.md:4547-4572). `S3FileStorage` returns `StorageType.S3`, presigns single-part PUT/GET and multipart part URLs, uses `headObject` for `exists/eTag/contentLength` (null on `NoSuchKeyException`), and builds `CompletedPart(partNumber=i+1, eTag)` lists for complete (03-amqp-and-annotations-and-annotations-processor-a.md:4663-4764).

**Covers:** `amqp/` (connection, observable queue, config, util, tests), `annotations/` (protogen annotations), `annotations-processor/` (protogen generator, types, templates, tests), `awss3-storage/` (S3 payload + file storage, configs, metadata)
