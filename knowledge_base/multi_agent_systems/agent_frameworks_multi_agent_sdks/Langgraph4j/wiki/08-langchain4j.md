> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# langchain4j
**In one sentence:** The `langchain4j` component integrates LangChain4j `ChatModel`/`StreamingChatModel` chat models, `@Tool` methods, skills, serializers, and streaming helpers into LangGraph4j via two Maven modules: reusable adapters in `langchain4j-core` and ready-made ReAct agent executors in `langchain4j-agent`.
## Key points
- Splits into two modules: `langchain4j-core` for reusable adapters (streaming chat generation, tool execution helpers, message/state serializers) and `langchain4j-agent` for a ready-made ReAct-style agent executor on top of LangGraph4j (langchain4j/README.md:9-17).
- `AgentExecutor.State extends MessagesState<ChatMessage>` adds `FINAL_RESPONSE = "agent_response"` and `ACTIVE_SKILLS = "active_skills"` channels, extending `MessagesState.SCHEMA` with a replacing `active_skills` base channel seeded by `ArrayList::new` (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/AgentExecutor.java:478-520).
- `AgentExecutor.Builder.build()` rejects mutually exclusive or missing models (`chatModel` vs `streamingChatModel` both set or both null throw `IllegalArgumentException`) and wires `LC4jToolService`, `CallModel`, `executeTool`, JSON-default serializer, and `State.SCHEMA` through `Agent.Builder` (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/AgentExecutor.java:669-687).
- `AgentExecutorEx` is a dispatcher variant where a per-tool node fan-out (`tool_name 1..N`), an `action_dispatcher` node, `stop`, approval nodes (`approval_<tool>`), and `next_action` / `tool_execution_requests` / `agent_response` state route each tool request to its own node with human-approval support (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/AgentExecutorEx.java:815-894).
- `SkillInjector` activates skill ids in Graph State only after successful tool results (`ToolExecutionResultMessage` with `isError != true`), merges them into `active_skills` via `Command.update`, and injects skill bodies into the next model request as `SystemMessage`s through `ConversationContextPolicy` without persisting bodies in state (langchain4j/langchain4j-agent/README.md:111-150).
- `UnloadTarget` is a sealed interface over exactly four records (`None`, `All`, `Ids`, `Matching`) with factories `none()`, `all()`, `ids(String...)`, `matching(predicate)`; shorthand `singleTurn()`/`ephemeral()` means clear every id after each successful `callModel` return, while exceptions skip unload (fail-open) (langchain4j/langchain4j-agent/README.md:169-267).
- `LC4jToolService.execute(requests, context, propertyNameToUpdate)` runs each `ToolExecutionRequest` against the `ToolSpecification -> ToolExecutor` map, merges per-tool `Command` updates, fails on multiple distinct `gotoNode` targets, and appends all `ToolExecutionResultMessage`s under the named property (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/tool/LC4jToolService.java:7233-7273).
- `StreamingChatGenerator` bridges `StreamingChatResponseHandler` (`onPartialResponse` dispatches `StreamingOutput`, `onCompleteResponse` optionally emits `StreamingOutputEnd` then `Data.done(mapResult)`, `onError` dispatches `Data.error`) and is configured by `mapResult`/`startingNode`/`startingState`/`emitStreamingOutputEnd` (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/generators/StreamingChatGenerator.java:5704-5788).
---
## Module layout and build
Two modules under `langchain4j/` (langchain4j/README.md:9-17):
```md
- [langchain4j-core](langchain4j-core/README.md): Streaming chat generation, Spring AI tool execution helpers, and serializers for Spring AI messages and agent state.
- [langchain4j-agent](langchain4j-agent/README.md): ReAct agent executors for `ChatModel`-based agents, including tool callbacks, streaming output, approvals, and LangGraph Studio integration.
```
`langchain4j-core` (`artifactId langgraph4j-langchain4j`, Java 17) depends on `dev.langchain4j:langchain4j`, `langchain4j-skills` (compile), `langchain4j-mcp` (provided), and `langgraph4j-core` (langchain4j/langchain4j-core/pom.xml:5522-5561). It advertises Serializer (Java Stream based), Tools, and Streaming (langchain4j/langchain4j-core/README.md:5489-5494).
`langchain4j-agent` (`artifactId langgraph4j-agent-executor`, Java 17, Jackson 2.17.2) imports the `dev.langchain4j:langchain4j-bom`, depends on `langgraph4j-core` + `langgraph4j-langchain4j`, and keeps OpenAI/Azure/Gemini/Ollama providers plus studio-springboot as test-scope deps (langchain4j/langchain4j-agent/pom.xml:299-392).
## langchain4j-agent: ReAct executor
The agent loop is `__START__ -> agent -> {end | continue -> action -> agent}` (langchain4j/langchain4j-agent/README.md:31-48). Minimal usage (langchain4j/langchain4j-agent/README.md:74-109):
```java
var agentExecutor = AgentExecutor.graphBuilder()
        .chatModel(chatModel)
        .toolsFromObject(new TestTool())          // @Tool-annotated object
        .tool(toolSpecification, toolExecutor)   // dynamic tool
        .build();
var workflow = agentExecutor.compile();
var state = workflow.stream( Map.of( "messages", UserMessage.from("Run my test!") ) );
```
### AgentExecutor.State and Serializers
```java
public static final String FINAL_RESPONSE = "agent_response";
public static final String ACTIVE_SKILLS = "active_skills";
public static final Map<String, Channel<?>> SCHEMA;
static {
    var schema = new java.util.HashMap<String, Channel<?>>(MessagesState.SCHEMA);
    schema.put(ACTIVE_SKILLS, Channels.base(ArrayList::new));
    SCHEMA = Map.copyOf(schema);
}
public Optional<String> finalResponse() { return value(FINAL_RESPONSE); }
public List<String> activeSkills() {
    return this.<List<String>>value(ACTIVE_SKILLS).orElseGet(List::of);
}
```
(langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/AgentExecutor.java:478-520). Serializer choices are `Serializers.STD` (`LC4jStateSerializer`) and `Serializers.JSON` (`LC4jJacksonStateSerializer`), defaulting to JSON in `Builder.build()` (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/AgentExecutor.java:525-549).
### AgentExecutor.executeTool and Builder
`executeTool(LC4jToolService)` reads the last `AiMessage` with tool requests, builds an `InvocationContext` from `state.data()`, delegates to `toolService.execute(..., "messages")`, and routes back to `Agent.AGENT_LABEL`; with no requests it ends, writing `"no tool execution request found!"` into `agent_response` when no final response exists (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/AgentExecutor.java:552-580). Builder surface (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/AgentExecutor.java:585-697):
| Method | Effect |
|---|---|
| `toolSpecification(Object)` / `toolSpecification(spec, executor)` / `toolSpecification(Specification)` | Deprecated aliases for `toolsFromObject` / `tool` |
| `stateSerializer(StateSerializer<State>)` | Overrides serializer (default JSON) |
| `addCallModelHook(NodeHook.WrapCall<State>)` | Wraps the `agent` (call-model) node |
| `addExecuteToolsHook(EdgeHook.WrapCall<State>)` | Wraps the `action` (execute-tools) edge |
| `skillInjector(SkillInjector)` | Adds execute-tools activation hook, optional callModel unload hook, composes conversation policy |
| `build()` | Validates model exclusivity/presence, builds `LC4jToolService`, returns `StateGraph<State>` |
```java
if (streamingChatModel != null && chatModel != null) {
    throw new IllegalArgumentException("chatLanguageModel and streamingChatLanguageModel are mutually exclusive!");
}
if (streamingChatModel == null && chatModel == null) {
    throw new IllegalArgumentException("a chatLanguageModel or streamingChatLanguageModel is required!");
}
```
### AgentExecutorBuilder options
`AgentExecutorBuilder<State, B> extends LC4jToolMapBuilder<B>` holds `stateSerializer`, `chatModel`, `streamingChatModel`, `systemMessage`, `responseFormat`, `conversationContextPolicy`, `emitStreamingOutputEnd` (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/AgentExecutorBuilder.java:717-730):
| Setter | Guard/behaviour |
|---|---|
| `chatModel(ChatModel)` | First-set-wins (`if (this.chatModel == null)`) |
| `chatModel(StreamingChatModel)` | First-set-wins, forces `emitStreamingOutputEnd = false` |
| `chatModel(StreamingChatModel, boolean emitStreamingOutputEnd)` | First-set-wins with explicit flag |
| `systemMessage(SystemMessage)` | First-set-wins |
| `responseFormat(ResponseFormat)` | Overwrites |
| `conversationContextPolicy(ConversationContextPolicy<ChatMessage>)` | Overwrites |
### CallModel node
`CallModel<State>(AgentExecutorBuilder)` defaults the system message to `"You are a helpful assistant"`, appends the static skills catalog (`skills.formatAvailableSkills()`) when present, and binds `toolSpecifications` plus optional `responseFormat` into `ChatRequestParameters` (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/CallModel.java:1127-1155). Result mapping (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/CallModel.java:1169-1192):
```java
if (response.finishReason() == FinishReason.TOOL_EXECUTION || content.hasToolExecutionRequests()) {
    return Map.of("messages", content,
            AgentExecutor.State.FINAL_RESPONSE, MARK_FOR_REMOVAL);
}
if (response.finishReason() == FinishReason.STOP || response.finishReason() == null) {
    String responseText = content.text();
    if (responseText == null) { responseText = ""; }
    return Map.of("messages", content,
            AgentExecutor.State.FINAL_RESPONSE, responseText);
}
throw new IllegalStateException("Unsupported finish reason: " + response.finishReason());
```
Request preparation prepends the system message and applies the `conversationContextPolicy` view when set, throwing `IllegalArgumentException("no input provided!")` on empty input; streaming models (outside Studio) return `Map.of("_generator", generator)` via `StreamingChatGenerator`, otherwise a blocking `chatModel.chat(...)` result (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/CallModel.java:1194-1251).
### AgentExecutorEx dispatcher variant
`AgentExecutorEx.State` schema merges `TOOL_EXECUTION_REQUESTS` (base `LinkedList`), `AgentEx.APPROVAL_RESULT` (stores `ApprovalState.name()`), plus `NEXT_ACTION` and `FINAL_RESPONSE = "agent_response"` keys (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/AgentExecutorEx.java:840-894). Per-tool behaviour is `record FunctionToolBehaviour(LC4jToolService, ToolSpecification, ToolExecutor)` adding one graph node per tool name (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/AgentExecutorEx.java:896-911). Routing helpers: `dispatchTools(approvals)` maps the head request to `approval_<name>` or `<name>` (falling back to `FINAL_RESPONSE="no tool execution request found!"` + `MARK_FOR_REMOVAL`/`MARK_FOR_RESET`); `approvalAction()` resumes `APPROVED` or writes a `"tool '%s' execution has been DENIED!"` result and routes to dispatcher or call-model; `shouldContinue()`/`dispatchAction()` branch on `AiMessage.hasToolExecutionRequests` / `nextAction` (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/AgentExecutorEx.java:980-1073). The chunk truncates the `AgentExecutorEx.Builder` body after the approvals-map field, so approval-registration setters and `build()` wiring are not visible (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/AgentExecutorEx.java:1078-1081).
## SkillInjector, resolvers, and unload targets
Setup (langchain4j/langchain4j-agent/README.md:117-135):
```java
var injector = SkillInjector.builder()
    .resolver(new MapToolSkillResolver().bind("query_logistics", "order-reply"))
    .skillsFromClassPath("skills")
    .build();
var graph = AgentExecutor.builder()
    .chatModel(model)
    .toolsFromObject(businessTools)
    .skillInjector(injector)
    .build();
```
Behaviour and lifetime (langchain4j/langchain4j-agent/README.md:137-150):
| Step | What happens |
|------|----------------|
| Tool succeeds (`ToolExecutionResultMessage` and `isError != true`) | Resolver maps tool -> skill ids -> merge into `active_skills` via `Command.update` |
| Tool fails / missing result | **No** activation |
| Next `CallModel` | Policy prepends skill bodies to the request message view |
| Graph State `messages` | Unchanged by injection (no skill body persisted) |
`active_skills` follows Graph State / checkpoint / `threadId`: sticky without `releaseThread`, ephemeral with a new thread or `CompileConfig.releaseThread(true)`. Hooks-only wiring composes `injector.executeToolsHook()` and `injector.asConversationContextPolicy(existingPolicy)` (langchain4j/langchain4j-agent/README.md:152-160).
`ToolSkillResolver` maps a successful tool name to skill ids (`resolve` never returns null) (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/ToolSkillResolver.java:1658-1669); `MapToolSkillResolver.bind(toolName, skillId|skillIds)` appends into a `LinkedHashMap` and `resolve` returns a copy or `List.of()` (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/MapToolSkillResolver.java:1267-1286). `SkillInjector.executeToolsHook()` post-processes the tools edge via `activate(state, command)`; `callModelUnloadHook()` is identity when no unload target is set, else applies `unloadMap` to the node result; static `unloadCommand`/`unloadMap` share a no-alloc short-circuit when nothing changes; the conversation policy prepends non-blank `skillBody` results as `SystemMessage`s ahead of the (optionally pre-filtered) base view (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/SkillInjector.java:1420-1545). Success gating inspects `command.update().get("messages")` as `List<ToolExecutionResultMessage>` and collects only `!Boolean.TRUE.equals(msg.isError())` names; activation merges via `LinkedHashSet` and no-ops when membership is unchanged (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/SkillInjector.java:1547-1579). Builder offers `resolver`, `skillBody`, `skills(...)`, `skillsFromClassPath`, `skillsFromPath`, `unloadAfterCallModel`, `singleTurn()`, and `ephemeral()` alias; the chunk truncates the tail of `Builder.skills(...)` so the exact classpath/path loader wiring lines are not shown (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/SkillInjector.java:1589-1648).
Unload flavours (langchain4j/langchain4j-agent/README.md:169-176):
| Flavour | When `active_skills` survive | How to enable |
|---------|-------------------------------|---------------|
| **Sticky** (default) | across every `callModel` node until the thread is released | omit unload config |
| **Single-turn** (recommended) | cleared after *each* `callModel` node returns | `singleTurn()` or `unloadAfterCallModel(UnloadTarget.all())` / `ephemeral()` |
| **Selective** | drop specific ids / ids matching a predicate, keep the rest | `unloadAfterCallModel(UnloadTarget.ids(...) / matching(...))` |
`UnloadTarget` factories and Java-17 dispatch notes (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/UnloadTarget.java:1698-1773):
| Factory | Meaning |
|---------|---------|
| `UnloadTarget.none()` | keep everything (no-op) |
| `UnloadTarget.all()` | drop every active id (ephemeral) |
| `UnloadTarget.ids("a","b")` | drop the listed ids (null-safe, unique'd) |
| `UnloadTarget.matching(predicate)` | drop every id accepted by predicate |
Dispatch uses an `if-else instanceof` chain plus a reflective `assertPermitsCoverExpected()` self-check verified by `UnloadTargetTest#sealedPermitsCoversAllFourSubtypes`, because Java 21 switch patterns are unavailable on the Java 17 target (langchain4j/langchain4j-agent/README.md:244-250).
## Message-window context policy
`MessageWindowConversationContextPolicy(maxMessages)` keeps at most `maxMessages` graph messages, preserving a leading `SystemMessage` while evicting, and evicting orphan `ToolExecutionResultMessage`s that follow an evicted `AiMessage` with tool requests; it rejects `maxMessages < 1` and never mutates the input list (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/MessageWindowConversationContextPolicy.java:1307-1355). `CallModel` applies it as `policy.filter(state, config)` before building the `ChatRequest`, falling back to `state.messages()` when unset (langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/CallModel.java:1214-1223).
## langchain4j-core: streaming, serializers, tools, utils
### StreamingChatGenerator
`StreamingChatGenerator.Builder` exposes `mapResult(Function<ChatResponse, Map<String,Object>>)`, `startingNode(String)`, `startingState(State)`, and `emitStreamingOutputEnd(boolean)`; `handler()` returns the `StreamingChatResponseHandler` passed to `streamingChatModel.chat(request, handler)` (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/generators/StreamingChatGenerator.java:5644-5706). Metadata exposes `chatResponseMetadata` plus `AiMessage.attributes()` keys (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/generators/StreamingChatGenerator.java:5604-5638).
### Jackson serializers
`LC4jJacksonStateSerializer` registers (de)serializers for `SystemMessage`, `UserMessage`, `AiMessage`, `ToolExecutionResultMessage`, plus `ToolExecutionRequest` and `Content`, with `TypeMapper` references keyed by `ChatMessageType` names, `ContentType.IMAGE`, and the `ToolExecutionRequest` class name (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/jackson/LC4jJacksonStateSerializer.java:6116-6189). Field contracts:
- `AiMessage`: `@type`, `text`, `toolExecutionRequests`, `thinking`, `attributes` (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/jackson/AiMessageHandler.java:5861-5879).
- `SystemMessage`: `@type`, `text` (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/jackson/SystemMessageHandler.java:6210-6246).
- `UserMessage`: `@type` plus `text` (single-text) or `contents` (multi-content) (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/jackson/UserMessageHandler.java:6438-6455).
- `ToolExecutionRequest`: `@type` (class name), nullable `id`, `name`, `arguments` (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/jackson/ToolExecutionRequestHandler.java:6268-6317).
- `ToolExecutionResultMessage`: `@type`, `id`, `toolName`, `text`, `isError` (default false) (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/jackson/ToolExecutionResultMessageHandler.java:6341-6381).
- `Content`: `@type` discriminator; `TEXT -> text`, `IMAGE -> url/mimeType/base64data/detailLevel` (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/jackson/ContentHandler.java:5905-5976).
`GenericListDeserializer`/`GenericMapDeserializer` route object nodes carrying `@type` to `ChatMessage`, ints/text to primitives, and the rest to generic `Object` mapping (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/jackson/GenericListDeserializer.java:5995-6028). `JacksonMessagesStateSerializer` is a deprecated subclass of `LC4jJacksonStateSerializer` (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/jackson/JacksonMessagesStateSerializer.java:6104-6110).
### Java object-stream serializers
`LC4jStateSerializer extends ObjectStreamStateSerializer` registers `ToolExecutionRequest`, `ChatMessage`, and `Content` mappers (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/std/LC4jStateSerializer.java:6688-6698). `ChatMesssageSerializer` dispatches on `ChatMessageType` (`AI/USER/SYSTEM/TOOL_EXECUTION_RESULT`) to `AiMessageSerializer`/`UserMessageSerializer`/`SystemMessageSerializer`/`ToolExecutionResultMessageSerializer` (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/std/ChatMesssageSerializer.java:6567-6610). `AiMessageSerializer` always writes both tool requests (guarded by a boolean) and text, since providers such as Gemini can return both in one turn (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/std/AiMessageSerializer.java:6488-6532). `ContentSerializer` supports `TEXT`/`IMAGE` only and throws `UnsupportedOperationException` otherwise (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/std/ContentSerializer.java:6630-6673). `ToolExecutionRequestSerializer` writes nullable `id`, `name`, `arguments`; `ToolExecutionResultMessageSerializer` writes nullable `id`, `toolName`, `text`, `isError` (default false), `attributes`; `SystemMessageSerializer` writes `text`; `UserMessageSerializer` writes single-text or contents list plus nullable `name` and `attributes`, with an `EOFException` fallback path for backward compatibility (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/serializer/std/ToolExecutionRequestSerializer.java:6777-6801).
### Tool map builder, service, and utils
`LC4jToolMapBuilder` scans `@Tool`-annotated declared methods (walking synthetic superclasses) into `ToolSpecification -> ToolExecutor` via `DefaultToolExecutor` and `toolSpecificationFrom`; supports `toolsFromObject(...)`, `tool(spec, executor)`, `tool(entry)`, `tool(McpClient)` (executing through `mcpClient.executeTool(request).resultText()`), and one-shot `skills(...)` which also publishes skill tools from `Skills.toolProvider()` and rejects dynamic providers (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/tool/LC4jToolMapBuilder.java:6999-7091). `LC4jToolService.execute` injects `COMMAND_RESULT` (`AtomicReference<Command>`) into each tool's `InvocationParameters` so tools can return state updates via `LC4jToolResponseBuilder.of(context).update(...).buildAndReturn(...)` (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/tool/LC4jToolService.java:7288-7320). `ChatMessageUtil` provides `is*/as*` helpers for tool-result, AI, system, and user messages (langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/util/ChatMessageUtil.java:7339-7390).
## Tests, demos, and fixtures
Abstract executor tests stream `Map.of("messages", UserMessage.from(prompt))` and assert 6 steps plus a present `finalResponse()` for single/double tool invocations, plus checkpointed second-turn reuse (langchain4j/langchain4j-agent/src/test/java/org/bsc/langgraph4j/agentexecutor/AbstractAgentExecutorTest.java:2086-2196). Provider variants cover Azure OpenAI, Gemini (sync + streaming), GitHub Models, and Ollama (sync + streaming); hook passthrough asserts the `NODE_WRAP/EDGE_WRAP` timeline over `Agent.AGENT_LABEL`/`Agent.ACTION_LABEL`; multi-turn checkpoint tests guard stale `agent_response` invalidation and dangling tool requests (langchain4j/langchain4j-agent/src/test/java/org/bsc/langgraph4j/agentexecutor/AgentExecutorAzureOpenAITest.java:2234-2254). Skill tests prove activation only on success, no duplicate rewrites, classpath body injection (`skills/agent-commit` conventional-commit text), ephemeral/selective unload persistence across `MemorySaver` checkpoints, and untouched activations when `callModel` throws (langchain4j/langchain4j-agent/src/test/java/org/bsc/langgraph4j/agentexecutor/SkillInjectorActivationTest.java:3761-3795). Test fixtures include the `agent-commit` skill (`SKILL.md` + `conventional-commit.md`), PlantUML expected/wrong diagram pairs, prompt templates (`convert_*`, `describe_*`, `review_diagram.txt`), and `application.yaml` (spring profile `ollama`) (langchain4j/langchain4j-agent/src/test/resources/skills/agent-commit/SKILL.md:5392-5452). Demos include `JtAgentExecutorApp` (Javelit UI + `MemorySaver` + streaming filter), `DemoConsoleController` (plain and approval-gated runs), and `LangGraphStudioConfiguration` (sample instance titled "LangGraph Studio (LangChain4j)") (langchain4j/langchain4j-agent/src/test/java/JtAgentExecutorApp.java:1989-2002).
## Truncated sources in this chunk
The chunk marks four files as truncated, so claims above avoid their cut regions: `AgentExecutorEx.java` Builder body after line 1081 (2321 chars cut); `SkillInjector.java` Builder tail after `skills(...)` near line 1648 (1040 chars cut); `SkillInjectorUnloadCheckpointTest.java` after line 4213 (3985 chars cut); `SkillInjectorUnloadWiringTest.java` after line 4464 (3786 chars cut).
**Covers:** `langchain4j/README.md`, `langchain4j/langchain4j-agent/README.md`, `langchain4j/langchain4j-agent/pom.xml`, `langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/` (`AgentExecutor`, `AgentExecutorBuilder`, `AgentExecutorEx`, `CallModel`, `MapToolSkillResolver`, `MessageWindowConversationContextPolicy`, `SkillInjector`, `ToolSkillResolver`, `UnloadTarget`), `langchain4j/langchain4j-agent/src/test/`, `langchain4j/langchain4j-core/README.md`, `langchain4j/langchain4j-core/pom.xml`, `langchain4j/langchain4j-core/src/main/java/org/bsc/langgraph4j/langchain4j/generators/`, `.../serializer/jackson/`, `.../serializer/std/`, `.../tool/`, `.../util/`, `langchain4j/langchain4j-core/src/test/`
