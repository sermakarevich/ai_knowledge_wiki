[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# ag-ui
**In one sentence:** The `ag-ui` component makes a LangGraph4j `CompiledGraph` speak the AG-UI protocol so CopilotKit browser UIs can run it over SSE as a stream of AG-UI events.
## Key points
- The integration bridges `User → CopilotKit widget → CopilotKit server → HttpAgent → LG4J AGUI Adapter → Agent` with the response streaming back through the same chain (`ag-ui/README.md:17-49`).
- The declared tech stack is AG-UI community SDK for Java version `0.1.1` plus CopilotKit `4` (`ag-ui/README.md:54-55`).
- The component is split into four modules: `langgraph4j-ag-ui-sdk`, `langgraph4j-ag-ui-json`, `langgraph4j-ag-ui-springboot`, and the `copilot-app` Next.js starter (`ag-ui/README.md:59-79`).
- `AGUIAgent` exposes `id()` plus `run(RunAgentInput)` returning `Flow.Publisher<? extends Event>`, and `AGUIAgentBase` lazily compiles the graph via abstract `newGraph()` and builds graph input via abstract `graphInput(RunAgentInput)` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgent.java:25-26`, `ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2336-2344`).
- `AGUIJacksonSerializer` implements AG-UI `Serializer` with an `ObjectMapper` that disables `FAIL_ON_UNKNOWN_PROPERTIES` and omits nulls via `ALL_NON_NULL`, registering Jackson mixins only when absent (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/AGUIJacksonSerializer.java:1421-1449`).
- `AGUISSEController` exposes a single `POST /sse/{agentId}` SSE endpoint that resolves the agent from `AGUIAgentRegistry`, deserializes the body into `AGUIRunAgentInput`, and streams each event as a named `"event"` SSE message (`ag-ui/langgraph4j-ag-ui-springboot/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUISSEController.java:3296-3310`).
- The reference backend registers two agents under ids `"INTERRUPT"` and `"HITL"`, demonstrating the CopilotKit HITL approval flow (`resume` state flag + `StateDeltaEvent`) versus the native AG-UI `Interrupt`/`Resume` flow (`InterruptOutcome` + `resume` payload) (`ag-ui/langgraph4j-ag-ui-springboot/src/test/java/org/bsc/langgraph4j/agui/sdk/AGUIApplication.java:3859-3863`, `ag-ui/langgraph4j-ag-ui-springboot/README.md:3040-3052`).
- The `copilot-app` starter wires `HttpAgent` instances per agent id (`INTERRUPT`, `HITL`) behind `/api/copilotkit` and renders them with `CopilotChat` plus `useHumanInTheLoop` (`sendEmail`) and `useInterrupt` hooks (`ag-ui/copilot-app/src/app/api/copilotkit/[[...slug]]/route.ts:596-601`, `ag-ui/copilot-app/src/app/component/chatHITL.tsx:644-664`, `ag-ui/copilot-app/src/app/component/chatInterrupt.tsx:681-702`).
---
## langgraph4j-ag-ui-sdk — graph-to-event bridge
Core Java SDK implementing the AG-UI protocol on top of LangGraph4j: `AGUIAgent`/`AGUIAgentBase`, `AGUIAgentRegistry`, `AGUIHook`, `AGUINodeOutput`, `AGUIRunAgentInput` (`ag-ui/README.md:59-64`).

### AGUIAgent — `id()` + `run(RunAgentInput)`
Interface extending `LG4JLoggable` that bridges a langgraph4j graph to the AG-UI event model (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgent.java:2249`):
```java
String id();
Flow.Publisher<? extends Event> run(RunAgentInput input);
```
`id()` is referenced in the AG-UI protocol to distinguish agents and runs (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgent.java:2257`); `run(RunAgentInput input)` streams the resulting AG-UI `Event`s as they are produced (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgent.java:2266`).

### AGUIAgentBase — lazy graph, runAsync/runSync, event translation
Abstract base bridging `CompiledGraph<? extends AgentState>` execution to `Flow.Publisher<? extends Event>` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2302-2306`):
```java
abstract protected CompiledGraph<? extends AgentState> newGraph() throws Exception;
abstract protected GraphInput graphInput(RunAgentInput input);
```
The graph is lazily created on the first `run(RunAgentInput)` and cached (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2457-2464`); `run()` first emits `RunStartedEvent(threadId, runId, ..., System.currentTimeMillis(), null)` then delegates to `runAsync(subscriber, input)` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2466-2475`).

| Method | Exact behavior (verbatim names) |
|---|---|
| `newMessageId()` | Returns `String.valueOf(System.currentTimeMillis())` by default (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2354-2356`) |
| `runnableConfig(RunAgentInput input)` | `RunnableConfig.builder().threadId(input.threadId()).build()` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2364-2368`) |
| `onNextEvents(input, output)` | Returns `aguiNodeOutput.events()` when `output instanceof AGUINodeOutput`, else `List.of()` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2379-2385`) |
| `onErrorEvents(input, error)` | Extracts `GraphRunnerException` cause message, else `error.getMessage()`, wrapped in `List.of(new RunErrorEvent(msg))` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2395-2401`) |
| `onCompleteEvents(input, result)` | `List.of(new RunFinishedEvent(input.threadId(), input.runId(), new SuccessOutcome(), null, System.currentTimeMillis(), null))` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2411-2419`) |
| `releaseOnError(input, error)` | Logs then calls `graph.compileConfig.checkpointSaver().get().releaseOnError(runnableConfig, error)` when present (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2429-2441`) |

Streaming translation in `runAsync` uses `AtomicReference<String> streamingId` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2306`): first `StreamingOutput` opens with `TextMessageStartEvent(messageId, Role.ASSISTANT, ...)` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2491-2501`); `output.isStreamingEnd()` closes with `TextMessageEndEvent(messageId, ...)` and resets `streamingId` to null (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2503-2510`); non-empty `output.chunk()` emits `TextMessageContentEvent(messageId, output.chunk(), ...)` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2513-2523`); other outputs go through `onNextEvents(input, event).forEach(subscriber::onNext)` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2526-2527`); completion emits `onCompleteEvents` or `onErrorEvents` then `subscriber.onComplete()` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2531-2543`). A synchronous variant `runSync(Flow.Subscriber<? super Event> subscriber, RunAgentInput input)` iterates `graph.stream(graphInput(input), runnableConfig(input))` the same way (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java:2556-2560`).

> Truncation note: the chunk cuts `AGUIAgentBase.java` mid-`runSync` at chunk line 2565 (`messageId = streamingId.updat...`); the remainder of `runSync` is not present in the chunk, so its tail is not documented here.

### AGUIAgentRegistry — `Map<String, AGUIAgent>`
```java
public record AGUIAgentRegistry(Map<String, AGUIAgent> map) { ... }
```
(`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentRegistry.java:2588`); `agent(String agentId)` returns `ofNullable(map.get(agentId))` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentRegistry.java:2597-2599`); varargs constructor indexes agents via `Collectors.toMap(AGUIAgent::id, agent -> agent)` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentRegistry.java:2606-2608`).

### AGUIHook — `stepEvents()` NodeHook
`static <State extends AgentState> NodeHook.WrapCall<State> stepEvents()` wraps node execution to dispatch `StepStartedEvent` before and `StepFinishedEvent` after success via `config.customDispatcher().dispatchAsync(...)`, with no `StepFinishedEvent` on exceptional completion (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIHook.java:2647-2666`):
```java
config.customDispatcher().dispatchAsync(AGUINodeOutput.builder()
        .stepStartedEvent(nodeId)
        .build( nodeId, state));
return action.apply(state, config)
        .whenComplete( ( result, exception ) -> {
            if( exception == null ) {
                config.customDispatcher().dispatchAsync(AGUINodeOutput.builder()
                        .stepFinishedEvent(nodeId)
                        .build( nodeId, state));
            }
        });
```

### AGUINodeOutput — `NodeOutput` carrying `List<Event>`
`public class AGUINodeOutput<State extends AgentState> extends NodeOutput<State>` with `protected AGUINodeOutput(String node, State state, List<Event> events)` requiring non-null events and `public List<Event> events()` accessor (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUINodeOutput.java:2699-2842`); instances are created via `AGUINodeOutput.builder()` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUINodeOutput.java:2816-2818`).

| `Builder` method | Exact signature / effect |
|---|---|
| `addEvent(Event event)` | Appends one event, returns `this` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUINodeOutput.java:2715-2718`) |
| `addEvents(Event ...event)` | `events.addAll(List.of(event))` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUINodeOutput.java:2726-2729`) |
| `singleTextContentEvents(String messageId, Role role, String content)` | Adds `TextMessageStartEvent` + `TextMessageContentEvent` + `TextMessageEndEvent` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUINodeOutput.java:2741-2745`) |
| `stepStartedEvent(String stepName, @Nullable Object rawEvent)` | Adds `StepStartedEvent(stepName, System.currentTimeMillis(), rawEvent)` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUINodeOutput.java:2754-2759`); one-arg overload passes `null` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUINodeOutput.java:2767-2769`) |
| `stepFinishedEvent(String stepName, @Nullable Object rawEvent)` | Adds `StepFinishedEvent(stepName, System.currentTimeMillis(), rawEvent)` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUINodeOutput.java:2778-2783`); one-arg overload passes `null` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUINodeOutput.java:2791-2793`) |
| `build(String nodeId, State state)` | `new AGUINodeOutput<>(nodeId, state, events)` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUINodeOutput.java:2804-2806`) |

### AGUIRunAgentInput — mutable bean + `toRunAgentParameters()`
Mutable wrapper with fields `threadId`, `runId`, `tools`, `context`, `forwardedProps`, `messages`, `resume`, `state` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIRunAgentInput.java:2862-2869`), bean getters/setters `setThreadId/getThreadId`, `setRunId/getRunId`, `setTools/getTools`, `setContext/getContext`, `setForwardedProps/getForwardedProps`, `setMessages/getMessages`, `setResume/getResume`, `setState/getState` (`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIRunAgentInput.java:2871-2993`), converted via:
```java
public RunAgentInput toRunAgentParameters() {
    return new RunAgentInput(
            this.threadId,
            this.runId,
            state,
            this.messages ,
            this.tools ,
            this.context ,
            this.forwardedProps,
            this.resume
    );
}
```
(`ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIRunAgentInput.java:2995-3006`).

SDK dependencies: `com.ag-ui.community:java-server:${ag-ui.version}`, `org.bsc.langgraph4j:langgraph4j-core:${project.version}`, `org.jspecify:jspecify`, `logback-classic:1.5.37` (provided) (`ag-ui/langgraph4j-ag-ui-sdk/pom.xml:2195-2221`).

## langgraph4j-ag-ui-json — Jackson serialization protocol
Jackson implementation of the AG-UI `Serializer` for events, messages, interrupt/resume outcomes to/from JSON (`ag-ui/langgraph4j-ag-ui-json/README.md:1301-1305`); depends on `jackson-databind:2.21.4` and `com.ag-ui.community:java-core:${ag-ui.version}` (`ag-ui/langgraph4j-ag-ui-json/pom.xml:1345-1358`).

### AGUIJacksonSerializer
```java
JsonFactory factory = JsonFactory.builder()
        .enable(StreamReadFeature.INCLUDE_SOURCE_IN_LOCATION)
        .build();
objectMapper = JsonMapper.builder(factory)
        .disable(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES)
        .defaultPropertyInclusion(JsonInclude.Value.ALL_NON_NULL)
        .build();
```
(`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/AGUIJacksonSerializer.java:1417-1424`); then conditionally registers mixins for `Role`, `OutcomeType`, `ResumeStatus` → `EnumWithValueMixin`, plus `Message` → `MessageMixin`, `Event` → `EventMixin`, `RunOutcome` → `OutcomeMixin`, `Resume` → `ResumeMixin` only if `findMixInClassFor(...)` is null (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/AGUIJacksonSerializer.java:1427-1449`); exposes `objectMapper()`, `serialize(Object value)`, `deserialize(String json, Class<T> type)`, `deserializeList(String json, Class<T> elementType)` (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/AGUIJacksonSerializer.java:1456-1510`), each failure wrapped as `RuntimeException("Failed to serialize object to JSON" / "Failed to deserialize JSON...")`.

| Mixin | Discriminator / config | Mappings |
|---|---|---|
| `EventMixin` | `@JsonTypeInfo(use = NAME, property = "type")` (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/mixins/EventMixin.java:1592-1595`) | `CUSTOM`, `MESSAGES_SNAPSHOT`, `RAW`, `RUN_ERROR`, `RUN_FINISHED`, `RUN_STARTED`, `STATE_DELTA`, `STATE_SNAPSHOT`, `STEP_FINISHED`, `STEP_STARTED`, `TEXT_MESSAGE_CHUNK/CONTENT/END/START`, `REASONING_*` (7 variants), `ACTIVITY_DELTA/SNAPSHOT`, `TOOL_CALL_ARGS/CHUNK/END/RESULT/START`, `META_EVENT` (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/mixins/EventMixin.java:1596-1626`) |
| `MessageMixin` | `@JsonTypeInfo(use = NAME, property = "role")` + `@JsonIgnoreProperties("role")` (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/mixins/MessageMixin.java:1696-1700`) | `assistant→AssistantMessage`, `developer→DeveloperMessage`, `user→UserMessage`, `system→SystemMessage`, `tool→ToolMessage` (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/mixins/MessageMixin.java:1701-1707`) |
| `OutcomeMixin` | `property = "type"`, `As.PROPERTY` (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/mixins/OutcomeMixin.java:1725-1729`) | `success→SuccessOutcome`, `interrupt→InterruptOutcome` (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/mixins/OutcomeMixin.java:1730-1733`) |
| `ResumeMixin` | `@JsonPropertyOrder({"interruptId", "status", "payload"})`, no polymorphic discrimination (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/mixins/ResumeMixin.java:1765-1766`) | `status` uses `EnumWithValueMixin` for lowercase wire values `resolved`/`cancelled` (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/mixins/ResumeMixin.java:1759-1761`) |
| `StateMixin` | `@JsonAnyGetter Map<String,Object> getState()` + `@JsonAnySetter void set(String key, Object value)` for flat top-level JSON (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/mixins/StateMixin.java:1853-1874`) | Dynamic keys, e.g. `currentUser`, `sessionId`, `preferences`, `counters` (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/mixins/StateMixin.java:1815-1829`) |
| `EnumWithValueMixin` | `@JsonValue String value()` + `@JsonCreator static Role fromValue(String value)` (body never called) (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/mixins/EnumWithValueMixin.java:1523-1531`) | Applied to `Role`, `OutcomeType`, `ResumeStatus` (`ag-ui/langgraph4j-ag-ui-json/src/main/java/com/agui/json/AGUIJacksonSerializer.java:1427-1435`) |

Verified wire examples from tests: `{"type":"TEXT_MESSAGE_START","messageId":"1","role":"assistant"}` (`ag-ui/langgraph4j-ag-ui-json/src/test/java/com/agui/json/AGUIJacksonSerializerEventTest.java:1908-1909`); `{"role":"assistant","id":"1","content":"Hello, World!","toolCalls":[]}` and with tool call `{"id":"tool1","function":{"name":"tool_1","arguments":"{}"}}` (`ag-ui/langgraph4j-ag-ui-json/src/test/java/com/agui/json/AGUIJacksonSerializerMessageTest.java:1972-1989`); `{"interruptId":"int-1","status":"resolved","payload":{"confirmed":true}}` and `{"interruptId":"int-2","status":"cancelled"}` with null payload omitted (`ag-ui/langgraph4j-ag-ui-json/src/test/java/com/agui/json/AGUIJacksonSerializerResumeTest.java:2099-2116`).

## langgraph4j-ag-ui-springboot — SSE endpoint + reference agents
Spring Boot web/SSE integration for the SDK (`ag-ui/langgraph4j-ag-ui-springboot/README.md:3013-3015`).

### AGUISSEController — `POST /sse/{agentId}`
```java
@PostMapping(value = "/sse/{agentId}", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
public ResponseEntity<SseEmitter> streamDataWithSseEmitter(
        @PathVariable("agentId") String agentId,
        @RequestBody String params) throws JsonProcessingException
```
(`ag-ui/langgraph4j-ag-ui-springboot/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUISSEController.java:3296-3302`); creates `new SseEmitter(0L)` (no timeout), deserializes body via `aguiSerializer.deserialize(params, AGUIRunAgentInput.class)`, looks up `agents.agent(agentId)` or throws `IllegalArgumentException("Agent '%s' not found")` (`ag-ui/langgraph4j-ag-ui-springboot/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUISSEController.java:3304-3308`); runs `agent.run(parameters.toRunAgentParameters())` with a subscriber requesting `Long.MAX_VALUE`, serializing each event and sending `SseEmitter.event().name("event").data(data, APPLICATION_JSON)`, completing or `completeWithError` on failure (`ag-ui/langgraph4j-ag-ui-springboot/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUISSEController.java:3310-3341`); responds with `TEXT_EVENT_STREAM`, `CacheControl.noCache()`, header `X-Accel-Buffering: no` (`ag-ui/langgraph4j-ag-ui-springboot/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUISSEController.java:3343-3347`).

| Config | Value |
|---|---|
| `server.port` | `8081` (`ag-ui/langgraph4j-ag-ui-springboot/src/test/resources/application.yml:4009-4010`) |
| `spring.application.name` | `langgraph4j::ag-ui` (`ag-ui/langgraph4j-ag-ui-springboot/src/test/resources/application.yml:4004-4006`) |
| `ag-ui.agent` | `agentExecutor` (`ag-ui/langgraph4j-ag-ui-springboot/src/test/resources/application.yml:4011-4012`) |
| Log `org.bsc.langgraph4j` | `TRACE` to STDOUT pattern `%msg%n`, root `INFO` (`ag-ui/langgraph4j-ag-ui-springboot/src/test/resources/logback.xml:4023-4048`) |

### Reference implementations (test sources)
`AGUIApplication` wires `AGUIJacksonSerializer` bean plus `AGUIAgentRegistry(new AGUIAgentExecutorINTERRUPT("INTERRUPT"), new AGUIAgentExecutorHITL("HITL"))` (`ag-ui/langgraph4j-ag-ui-springboot/src/test/java/org/bsc/langgraph4j/agui/sdk/AGUIApplication.java:3851-3864`). Both executors build `AgentExecutorEx` with `AiModel.OLLAMA.chatModel("qwen3.5")`, `emitStreamingEnd(true)`, `streaming(true)`, `toolsFromObject(new Tools())`, `approvalOn("sendEmail", ...InterruptionMetadata...)`, compiled with `MemorySaver` (`ag-ui/langgraph4j-ag-ui-springboot/src/test/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentExecutorHITL.java:3560-3579`, `ag-ui/langgraph4j-ag-ui-springboot/src/test/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentExecutorINTERRUPT.java:3714-3733`).

HITL variant: `graphInput` resumes with `GraphInput.resume(Map.of(APPROVAL_RESULT, lastUserMessage))` when `input.state()` map has `resume=true`, else `GraphInput.args(Map.of("messages", new UserMessage(lastUserMessage)))` (`ag-ui/langgraph4j-ag-ui-springboot/src/test/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentExecutorHITL.java:3582-3595`); on interruption emits pending tool calls as `ToolCallChunkEvent` plus `StateDeltaEvent([add /resume true])` then `RunFinishedEvent(..., new SuccessOutcome(), ...)`; on normal completion emits `StateDeltaEvent([add /resume false, remove /resume])` plus `RunFinishedEvent` (`ag-ui/langgraph4j-ag-ui-springboot/src/test/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentExecutorHITL.java:3597-3663`).

INTERRUPT variant: `graphInput` resumes from `input.resume().get(0).payload()` reading `APPROVAL_RESULT` (errors if more than one resume), else same last-user-message args (`ag-ui/langgraph4j-ag-ui-springboot/src/test/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentExecutorINTERRUPT.java:3737-3762`); on interruption emits `ToolCallChunkEvent` per tool call plus `RunFinishedEvent(..., new InterruptOutcome(interrupts), ...)` where each `Interrupt` is `new Interrupt("int-1", reason, "", toolCallId, null, null, metadata)` with metadata deserialized from `toolCall.arguments()` (`ag-ui/langgraph4j-ag-ui-springboot/src/test/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentExecutorINTERRUPT.java:3766-3818`).

`Tools` exposes `@Tool("Send an email to someone") sendEmail(to, subject, body)` returning `"mail sent to %s with subject %s"` and `@Tool("Get the weather in location") queryWeather(query)` returning `"Cold, with a low of 13 degrees"` (`ag-ui/langgraph4j-ag-ui-springboot/src/test/java/org/bsc/langgraph4j/agui/sdk/Tools.java:3983-3997`); `AiModel` enum offers `OPENAI`/`OLLAMA`/`GITHUB_MODEL` factories via `chatModel(String model)` / `chatModel(String model, Map<String,String> extra)` reading keys from env/system properties (`ag-ui/langgraph4j-ag-ui-springboot/src/test/java/org/bsc/langgraph4j/agui/sdk/AiModel.java:3893-3961`).

## copilot-app — Next.js/CopilotKit starter UI
Starter template for building AI agents with LangGraph4J + CopilotKit (`ag-ui/copilot-app/README.md:206-209`).

| Item | Value |
|---|---|
| `AGENT_URL` (`.env.example`) | `http://localhost:8123` (`ag-ui/copilot-app/.env.example:102-103`) |
| `HTTP_URL` fallback in `src/agent.ts` | `http://localhost:8081/sse` (`ag-ui/copilot-app/src/agent.ts:562`) |
| `createDefaultAgent(agentId)` | `new HttpAgent({ url: ${HTTP_URL}/${agentId}, initialState: { language: 'NL' }, initialMessages: [...] })` (`ag-ui/copilot-app/src/agent.ts:564-584`) |
| Runtime route | `CopilotRuntime({ agents: { INTERRUPT: ..., HITL: ... } })` via `createCopilotHonoHandler({ runtime, basePath: "/api/copilotkit" })`, exporting `GET/POST/PATCH/DELETE` (`ag-ui/copilot-app/src/app/api/copilotkit/[[...slug]]/route.ts:596-613`) |
| Layout | `<CopilotKit runtimeUrl="/api/copilotkit">` (`ag-ui/copilot-app/src/app/layout.tsx:965-969`) |
| Default page | Renders `<SimpleChatINTERRUPT/>` (`ag-ui/copilot-app/src/app/page.tsx:1058-1062`) |

Chat variants: `SimpleChat` renders `CopilotChat` with `modalHeaderTitle: "Your Assistant"` (`ag-ui/copilot-app/src/app/component/chat.tsx:621-630`); `SimpleChatHITL` calls `useHumanInTheLoop({ agentId: "HITL", name: "sendEmail", description: "Ask the user to approve sending an email.", parameters: z.object({ to, subject, body }) })` rendering `EmailApprovalCard` and `<CopilotChat agentId="HITL">` (`ag-ui/copilot-app/src/app/component/chatHITL.tsx:644-667`); `SimpleChatINTERRUPT` calls `useInterrupt({ agentId: "INTERRUPT", render: ({ interrupt, resolve }) => ... interrupt?.metadata { to, subject, body } ... resolve({ approval_result: result }) })` rendering `EmailApprovalCard status="executing"` (`ag-ui/copilot-app/src/app/component/chatInterrupt.tsx:681-704`); `EmailApprovalCard({ to, subject, body, status, onSubmit })` with `canRespond = status === "executing"`, Approve/Reject emitting `"APPROVED"`/`"REJECTED"` (`ag-ui/copilot-app/src/app/component/emailApprovalCard.tsx:712-786`). Channel host (`channel-host.mts` + `channels.mts`) holds one `createChannel({ identifyUser: "platform", name: channelName, agent: (threadId) => ... })` open via `handler.channels.ready({ timeoutMs: 30_000 })`, dispatching `thread.runAgent({ prompt })` on `onMessage` (`ag-ui/copilot-app/channel-host.mts:254-302`, `ag-ui/copilot-app/channels.mts:419-450`). Package pins `@ag-ui/* 0.0.59` overrides and `@copilotkit/* 1.72.0` with `next 16.1.6` (`ag-ui/copilot-app/package.json:498-536`).

**Covers:** `ag-ui/README.md`, `ag-ui/langgraph4j-ag-ui-sdk/`, `ag-ui/langgraph4j-ag-ui-json/`, `ag-ui/langgraph4j-ag-ui-springboot/`, `ag-ui/copilot-app/`
