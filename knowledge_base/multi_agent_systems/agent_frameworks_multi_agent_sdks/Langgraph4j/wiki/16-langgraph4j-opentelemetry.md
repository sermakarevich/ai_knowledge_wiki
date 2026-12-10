[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# langgraph4j-opentelemetry
**In one sentence:** OpenTelemetry instrumentation for LangGraph4j that wraps node/edge execution in spans with state/config attributes plus local collectors for testing.
## Key points
- Emits spans, span events, and logs for node and edge execution via wrap-call hooks (`langgraph4j-opentelemetry/README.md:9-12`).
- `OTELWrapCallTraceHook` creates `evaluateNode`/`evaluateEdge` spans carrying `RunnableConfig` fields and serialized state (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceHook.java:55-58`).
- `OTELWrapCallTraceSetParentHook` creates one parent/group span whose scope parents all child node/edge spans (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceSetParentHook.java:18-24`).
- `OTELObservable` serializes workflow state, `Command`, `RunnableConfig`, `GraphInput`, and `Baggage` into span/log `Attributes` under `lg4j.*` keys (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELObservable.java:66-80`).
- `OTELInternalHttpCollector` is a JDK-`HttpServer` OTLP/HTTP receiver on `/logs`, `/traces`, `/metrics` that writes `otlp-logs.json`, `otlp-spans.json`, `otlp-metric.json` for local testing (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/internal/OTELInternalHttpCollector.java:22-31`).
- Ships Jaeger all-in-one and Grafana+Loki+Collector Docker Compose setups plus SDK autoconfiguration via `otel-config.properties` (`langgraph4j-opentelemetry/README.md:80-98`; `langgraph4j-opentelemetry/src/test/resources/otel-config.properties:1-30`).
- Requires Java 17+, depends on `langgraph4j-core` plus OpenTelemetry SDK/autoconfigure/OTLP-exporter artifacts, and excludes `**/*ITest.java` from default Surefire runs (`langgraph4j-opentelemetry/pom.xml:17-24`; `langgraph4j-opentelemetry/pom.xml:104-112`).
---
## Overview, requirements and install
Module purpose (verbatim, `langgraph4j-opentelemetry/README.md:1-12`):
```markdown
# LangGraph4j OpenTelemetry

[OpenTelemetry] instrumentation for LangGraph4j workflows. This module provides hooks that emit spans, events, and logs for nodes and edges, plus helpers to attach attributes from workflow state.
```
Scope (verbatim, `langgraph4j-opentelemetry/README.md:13-20`):
```markdown
- Hook implementations to wrap node/edge execution with spans.
- Attribute helpers to serialize state and config into [OpenTelemetry] attributes.
- A simple internal OTLP/HTTP collector for local testing.
- Docker compose setups for [Jaeger](https://www.jaegertracing.io) or Grafana/Loki + [OpenTelemetry] Collector.
```
Requirements (verbatim, `langgraph4j-opentelemetry/README.md:22-26`):
```markdown
- Java 17+
- OpenTelemetry SDK (provided by this module)
- A configured OTLP exporter (Jaeger, Collector, etc.)
```
Maven coordinates (verbatim, `langgraph4j-opentelemetry/README.md:32-38`):
```xml
<dependency>
  <groupId>org.bsc.langgraph4j</groupId>
  <artifactId>langgraph4j-opentelemetry</artifactId>
  <version>1.9.3</version>
</dependency>
```
Parent/artifact identity (`langgraph4j-opentelemetry/pom.xml:3-16`):
```xml
<parent>
    <groupId>org.bsc.langgraph4j</groupId>
    <artifactId>langgraph4j-parent</artifactId>
    <version>1.9.3</version>
</parent>
<artifactId>langgraph4j-opentelemetry</artifactId>
<packaging>jar</packaging>
<name>langgraph4j::opentelemetry</name>
<description>Open Telemetry Experimentation</description>
```

## Tracing hooks
Two built-in hooks (`langgraph4j-opentelemetry/README.md:40-47`):
```markdown
- `OTELWrapCallTraceHook` creates spans for node and edge evaluation.
  - Span attributes include `RunnableConfig` fields and serialized state.
  - Span events are emitted at start/end with state or command details.
- `OTELWrapCallTraceSetParentHook` creates a parent span to group node/edge calls within its scope.
```
`OTELWrapCallTraceHook<State extends AgentState> implements NodeHook.WrapCall<State>, EdgeHook.WrapCall<State>, OTELObservable` (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceHook.java:26-28`):
```java
final StateSerializer<?> stateSerializer;
final TracerHolder tracer;

public OTELWrapCallTraceHook(StateSerializer<?> stateSerializer) {
    this.stateSerializer = requireNonNull(stateSerializer, "stateSerializer cannot be null");
    tracer = new TracerHolder(otel(), getClass().getName() );
}
```
Node wrap creates span `evaluateNode` (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceHook.java:55-68`):
```java
var span = tracer.spanBuilder("evaluateNode")
        .setAttribute("nodeId", nodeId)
        .setAllAttributes( OTELObservable.attrsOf( config ) )
        .startSpan();
```
Exact node signature (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceHook.java:51-54`):
```java
public CompletableFuture<Map<String, Object>> applyWrap(String nodeId,
                                                        State state,
                                                        RunnableConfig config,
                                                        AsyncNodeActionWithConfig<State> action) {
```
Node start/end events and logging (verbatim, `langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceHook.java:67-81`):
```java
span.addEvent( "start", OTELObservable.attrsOf( state.data(), stateSerializer) );

return action.apply( state, config )
    .whenComplete( (result, ex ) -> {
        if( ex != null ) {
            return;
        }
        span.addEvent( "end", OTELObservable.attrsOf( result, stateSerializer) );
```
Edge wrap creates span `evaluateEdge` (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceHook.java:96-104`):
```java
public CompletableFuture<Command> applyWrap(String sourceId,
                                            State state,
                                            RunnableConfig config,
                                            AsyncCommandAction<State> action) {

    var span = tracer.spanBuilder("evaluateEdge")
            .setAttribute("sourceId", sourceId)
            .setAllAttributes( OTELObservable.attrsOf( config ) )
            .startSpan();
```
Edge start/end events (verbatim, `langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceHook.java:112-120`):
```java
span.addEvent("start", OTELObservable.attrsOf(state.data(), stateSerializer));

return action.apply(state, config).whenComplete((result, ex) -> {
    if (ex != null) {
        return;
    }
    span.addEvent("end", OTELObservable.attrsOf(result, stateSerializer));
```
`OTELWrapCallTraceSetParentHook<State extends AgentState> implements NodeHook.WrapCall<State>, EdgeHook.WrapCall<State>, OTELObservable` with `final TracerHolder tracer; final Span groupSpan;` (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceSetParentHook.java:29-31`). Builder parameters are exactly `scope`, `groupName`, `groupAttributes` (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceSetParentHook.java:33-55`):
```java
public static class Builder<State extends AgentState> {
    String scope;
    String groupName;
    Attributes groupAttributes;

    public Builder<State> scope(String scope) {
        this.scope = scope;
        return this;
    }
    public Builder<State> groupName(String groupName) {
        this.groupName = groupName;
        return this;
    }
    public Builder<State> groupAttributes(Attributes groupAttributes) {
        this.groupAttributes = groupAttributes;
        return this;
    }
```
`groupName` is required; `scope` defaults to `"LG4J"` (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceSetParentHook.java:52-64`):
```java
public OTELWrapCallTraceSetParentHook<State> build() {
    requireNonNull(groupName, "groupName cannot be null");
    return new OTELWrapCallTraceSetParentHook<>(this);
}
```
```java
tracer = new TracerHolder(otel(), ofNullable(builder.scope).orElse( "LG4J") );
groupSpan = tracer.spanBuilder(builder.groupName)
        .setAllAttributes( ofNullable(builder.groupAttributes).orElseGet(Attributes::empty) )
        .startSpan();
```
Both `applyWrap` overloads run the delegate action with `groupSpan.makeCurrent()` inside `tracer.applySpan(groupSpan, ...)` (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceSetParentHook.java:80-113`).
Hook registration order matters — parent hook last because wrap hooks use LIFO (`langgraph4j-opentelemetry/README.md:67-85`):
```java
var workflow = new StateGraph<>(MyState.SCHEMA, stateSerializer)
    .addWrapCallNodeHook(otelHook)
    .addWrapCallEdgeHook(otelHook)
    // IMPORTANT !!! REMEMBER TO ADD THIS AFTER CHILDREN HOOKS BECAUSE WRAP HOOKS ARE ADDED USING LIFO STRATEGY
    .addWrapCallNodeHook(parentHook)
    .addWrapCallEdgeHook(parentHook)
```

## Attribute and telemetry helpers (`OTELObservable`)
`OTELObservable extends LG4JLoggable` resolves `GlobalOpenTelemetry.get()` falling back to `OpenTelemetry::noop` (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELObservable.java:34-38`):
```java
default OpenTelemetry otel() {
    return Optional.ofNullable( io.opentelemetry.api.GlobalOpenTelemetry.get() )
            .orElseGet(OpenTelemetry::noop);
}
```
Baggage helpers (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELObservable.java:39-64`):
```java
static Baggage sharedBaggage() {
    return Baggage.fromContext(Context.current());
}
```
Attribute keys emitted:

| Helper input | Attribute keys | Source |
|---|---|---|
| `Map<String,Object>` state | `lg4j.state` (via `PlainTextStateSerializer.writeDataAsString` or `CollectionsUtils.toString`) | `OTELObservable.java:66-80` |
| `InterruptionMetadata` | `lg4j.nodeId`, `lg4j.metadata.<key>`, `lg4j.state` | `OTELObservable.java:82-102` |
| `Command` | `lg4j.command.gotoNode`, `lg4j.command.update` (non-text serializer writes update under key `lg4j.state`) | `OTELObservable.java:104-120` |
| `RunnableConfig` | `lg4j.runnableConfig.isRunningStudio`, `lg4j.runnableConfig.threadId`, `lg4j.runnableConfig.streamMode`, `lg4j.runnableConfig.checkPointId` (optional) | `OTELObservable.java:122-130` |
| `GraphInput` | `input.args` (when `GraphArgs`) else `input.resume=true` | `OTELObservable.java:132-137` |
| `Baggage` | one attribute per baggage entry key | `OTELObservable.java:54-64` |

Verbatim config/input examples (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELObservable.java:122-137`):
```java
final var attrsBuilder = Attributes.builder()
        .put("lg4j.runnableConfig.isRunningStudio", config.isRunningInStudio())
        .put("lg4j.runnableConfig.threadId", config.threadId().orElse(BaseCheckpointSaver.THREAD_ID_DEFAULT))
        .put("lg4j.runnableConfig.streamMode", config.streamMode().name());
```
`TracerHolder` wraps `otel.getTracer(scope)` with `spanBuilder(spanName)`, `currentSpan()`, `tryApplySpan(span, TryFunction)` (sets `StatusCode.OK`, `recordException(e)` then `span.end()`), and `applySpan(span, Function)` (sets `OK`, then `span.end()`) (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELObservable.java:139-193`). `MeterHolder` wraps `otel.getMeter(scope)` exposing `countBuilder`, `gaugeBuilder`, `histogramBuilder`, `upDownCounterBuilder` (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELObservable.java:195-224`).

## Internal HTTP collector and Docker collectors
`OTELInternalHttpCollector` endpoints and output files:

| Path constant | OTLP request type | Output file |
|---|---|---|
| `/logs` (`LOGS`) | `ExportLogsServiceRequest` | `otlp-logs.json` |
| `/traces` (`TRACES`) | `ExportTraceServiceRequest` | `otlp-spans.json` |
| `/metrics` (`METRICS`) | `ExportMetricsServiceRequest` | `otlp-metric.json` |

Constants and server creation (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/internal/OTELInternalHttpCollector.java:22-34`):
```java
public static final String LOGS = "/logs";
public static final String TRACES = "/traces";
private static final String METRICS = "/metrics";
```
Usage (verbatim, `langgraph4j-opentelemetry/README.md:114-118`):
```java
var collector = OTELInternalHttpCollector.builder()
    .outputDir(Path.of("build/otel"))
    .port(4318)
    .buildAndStart();
```
Builder defaults and validation (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/internal/OTELInternalHttpCollector.java:185-224`):
```java
public static class Builder {
    private int port = 4318;
    private Path outputDir;
```
`build()` requires non-null `outputDir`, an existing path must be a writable directory, and `port > 0` (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/internal/OTELInternalHttpCollector.java:199-217`); `buildAndStart()` calls `build()` then `start()` (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/internal/OTELInternalHttpCollector.java:219-223`). Accessors are `logsEndpoint()`, `tracerEndpoint()`, `metricEndpoint()` (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/internal/OTELInternalHttpCollector.java:244-254`). Error responses are `{"error": "<message>"}` with status 500 and CORS/JSON headers (`langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/internal/OTELInternalHttpCollector.java:61-65`; `...:164-183`).
Docker setups (`langgraph4j-opentelemetry/README.md:88-106`):

| Compose file | Stack | Ports |
|---|---|---|
| `src/docker/docker-compose-jaeger.yml` | Jaeger all-in-one `jaegertracing/all-in-one:1.69.0` with `COLLECTOR_OTLP_ENABLED=true` | `4317`, `4318`, `16686` (Jaeger UI) |
| `src/docker/docker-compose.yml` | `grafana/loki`, `grafana/grafana`, `otel/opentelemetry-collector-contrib` | Grafana `3000`, Loki `3100`, collector `4317/4318` |

Collector pipeline forwards OTLP logs to Loki (`langgraph4j-opentelemetry/src/docker/collector-config.yml:1-22`):
```yaml
receivers:
  otlp:
    protocols:
      grpc:
        endpoint: 0.0.0.0:4317
      http:
        endpoint: 0.0.0.0:4318
exporters:
  otlphttp/loki:
    endpoint: http://loki:3100/otlp
service:
  pipelines:
    logs:
      receivers: [otlp]
      processors: [batch]
      exporters: [otlphttp/loki]
```

## Build, SDK config and tests
Key dependencies (`langgraph4j-opentelemetry/pom.xml:34-90`):

| Artifact | Version / scope | Purpose |
|---|---|---|
| `org.bsc.langgraph4j:langgraph4j-core` | `${project.parent.version}` | Graph engine |
| `io.opentelemetry:opentelemetry-sdk` | via `opentelemetry-instrumentation-bom:2.21.0` | SDK |
| `io.opentelemetry:opentelemetry-sdk-extension-autoconfigure` | `1.55.0` | `AutoConfiguredOpenTelemetrySdk` |
| `io.opentelemetry:opentelemetry-exporter-otlp` | via BOM | OTLP export |
| `opentelemetry-logback-appender-1.0` | `2.21.0-alpha` | Log-to-OTel bridge |
| `ch.qos.logback:logback-classic` | `1.5.20` | SLF4j implementation |
| `io.opentelemetry.proto:opentelemetry-proto` | `1.8.0-alpha`, optional | `OTELInternalHttpCollector` |
| `com.google.protobuf:protobuf-java-util` | `4.33.0`, optional | `JsonFormat` printing |

Surefire excludes integration tests (`langgraph4j-opentelemetry/pom.xml:104-112`):
```xml
<excludes>
    <exclude>**/*ITest.java</exclude>
</excludes>
```
SDK bootstrap loads `otel-config.properties` into system properties, then installs the Logback appender (`langgraph4j-opentelemetry/src/test/java/org/bsc/langgraph4j/otel/OTELObservationLangraph4jITest.java:37-54`):
```java
var props = new java.util.Properties();
try (var input = OTELObservationLangraph4jITest.class.getResourceAsStream("/otel-config.properties")) {
    assertNotNull(input, "/otel-config.properties not found in classpath");
    props.load(new java.io.InputStreamReader(input, StandardCharsets.UTF_8));
}
System.getProperties().putAll(props);
var autoConfig = AutoConfiguredOpenTelemetrySdk.initialize();
var otel = autoConfig.getOpenTelemetrySdk();
OpenTelemetryAppender.install(otel);
```
Effective test defaults (`langgraph4j-opentelemetry/src/test/resources/otel-config.properties:18-128`): `otel.service.name=langgraph4j-test`, `otel.propagators=tracecontext,baggage`, `otel.traces.sampler=always_on`, `otel.exporter.otlp.protocol=grpc`, `otel.exporter.otlp.endpoint=http://localhost:4317`, exporters `otel.traces.exporter=otlp`, `otel.metrics.exporter=otlp`, `otel.logs.exporter=otlp`. Logback wires console plus `OpenTelemetryAppender` with experimental/code/marker/key-value/logger-context capture (`langgraph4j-opentelemetry/src/test/resources/logback.xml:8-17`). `OTELObservationLangraph4jITest.simpleWorkflow` registers both hooks (parent hook last), builds a 4-node `StateGraph` with conditional edge back to `node_1`, and asserts `workflow.invoke(...).isPresent()` (`langgraph4j-opentelemetry/src/test/java/org/bsc/langgraph4j/otel/OTELObservationLangraph4jITest.java:57-102`).

**Covers:** `langgraph4j-opentelemetry/README.md`, `langgraph4j-opentelemetry/pom.xml`, `langgraph4j-opentelemetry/src/docker/collector-config.yml`, `langgraph4j-opentelemetry/src/docker/docker-compose-jaeger.yml`, `langgraph4j-opentelemetry/src/docker/docker-compose.yml`, `langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELObservable.java`, `langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceHook.java`, `langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceSetParentHook.java`, `langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/internal/OTELInternalHttpCollector.java`, `langgraph4j-opentelemetry/src/test/java/org/bsc/langgraph4j/otel/OTELObservationAutoconfigureAITest.java`, `langgraph4j-opentelemetry/src/test/java/org/bsc/langgraph4j/otel/OTELObservationLangraph4jITest.java`, `langgraph4j-opentelemetry/src/test/resources/logback.xml`, `langgraph4j-opentelemetry/src/test/resources/otel-config.properties`
