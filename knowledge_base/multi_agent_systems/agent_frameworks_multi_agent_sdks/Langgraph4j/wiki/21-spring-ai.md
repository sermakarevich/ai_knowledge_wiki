> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# spring-ai
**In one sentence:** The `spring-ai` tree adds two Maven modules — reusable `spring-ai-core` adapters (streaming, tool execution, serialization) and ready-made `spring-ai-agent` ReAct executors — on top of Spring AI `ChatModel`.
## Key points
- `spring-ai` contains exactly two functional modules: `spring-ai-core` for reusable adapters and `spring-ai-agent` for a ready-made ReAct executor (21-spring-ai.md:8-17).
- `langgraph4j-springai-agentexecutor` provides two executors: compact `AgentExecutor` (`agent -> action -> agent`) and `AgentExecutorEx` with explicit dispatch nodes, approval gates, and richer orchestration (21-spring-ai.md:64-72).
- `DefaultChatService` injects builder-registered `ToolCallback`s into `ToolCallingChatOptions` and always prepends a default `SystemMessage` ("You are a helpful AI Assistant answering questions.") before both blocking and streaming calls (21-spring-ai.md:848-889).
- `CallModelAction` fails fast on empty input, returns a `StreamingChatGenerator` when `streaming=true` (unless running in Studio), and otherwise returns the single `Generation::getOutput` message (21-spring-ai.md:684-716).
- `ExecuteToolsAction` runs `SpringAIToolService.executeFunctions` on the last `AssistantMessage`'s tool calls and routes back to `Agent.AGENT_LABEL`, or to `Agent.END_LABEL` when there are no tool calls (21-spring-ai.md:925-962).
- `AgentExecutorEx.State` extends `MessagesState<Message>` with `tool_execution_requests`, `tool_execution_responses`, and `next_action` channels, plus helpers `toolExecutionRequests$getFirst/$removeFirst` and `nextAction()` (21-spring-ai.md:1513-1566).
- `SpringAIToolService` matches tool calls by tool-definition name, merges per-tool `Command` updates, rejects multiple goto-node targets, and wraps results in a `ToolResponseMessage` under a caller-chosen state property (21-spring-ai.md:9536-9599).
- `StreamingChatGenerator` merges chunked `Flux<ChatResponse>` text by concatenation and tool calls by id, emitting per-chunk `StreamingOutput`, an optional `StreamingOutputEnd`, and a final mapped result (21-spring-ai.md:8329-8459).
---
## spring-ai-core: streaming chat generation
`StreamingChatGenerator<State extends AgentState>` (21-spring-ai.md:8172-8461) converts `Flux<ChatResponse>` into an `AsyncGenerator<StreamingOutput<State>>`.

| Builder parameter | Meaning |
|---|---|
| `mapResult(Function<ChatResponse, Map<String,Object>>)` | required; maps the merged final response into a state update (21-spring-ai.md:8273-8310) |
| `startingNode(String)` | node label attached to emitted streaming outputs (21-spring-ai.md:8284-8287) |
| `startingState(State)` | state attached to emitted streaming outputs (21-spring-ai.md:8295-8298) |
| `emitStreamingOutputEnd(boolean)` | when true, emits a `StreamingOutputEnd` before the final result (21-spring-ai.md:8350-8358) |
| `build(Flux<ChatResponse>)` | requires non-null `mapResult` and `flux` (21-spring-ai.md:8305-8311) |

Verbatim core loop:
```java
flux
    .filter( response -> !response.getResults().isEmpty())
    .handle(new BiConsumer<ChatResponse, SynchronousSink<ChatResponse>>() {
        ChatResponse last = null;
        @Override
        public void accept(ChatResponse current, SynchronousSink<ChatResponse> sink) {
            last = mergeResponses(last, current);
            processor.dispatchAsync( Data.of(
                    new StreamingOutput<>( textFromResponse(current).orElse(""),
                            builder.startingNode,
                            builder.startingState,
                            Metadata.of(current) )));
            sink.next(last);
        }
    })
    .last()
```
(21-spring-ai.md:8329-8349)

Merge rules (21-spring-ai.md:8396-8459):
```java
var mergedMessage = AssistantMessage.builder()
        .content(requireNonNullElse(mergeText(lastMessage.getText(), currentMessage.getText()), ""))
        .properties(currentMessage.getMetadata())
        .toolCalls(mergeToolCalls(lastMessage.getToolCalls(), currentMessage.getToolCalls()))
        .media(currentMessage.getMedia())
        .build();
```
- `mergeText` concatenates non-null texts and returns whichever side is non-null otherwise (21-spring-ai.md:8420-8428).
- `mergeToolCalls` unions calls by `id`, keeping the first-seen entry per id (21-spring-ai.md:8436-8459).

Typical use from `spring-ai-core/README.md` (21-spring-ai.md:8017-8028):
```java
var generator = StreamingChatGenerator.<MyState>builder()
        .startingNode("agent")
        .startingState(state)
        .mapResult(response -> Map.of("messages", response.getResult().getOutput()))
        .emitStreamingOutputEnd(true)
        .build(chatService.streamingExecute(messages));
```

## spring-ai-core: tool execution (`SpringAIToolService`)
`SpringAIToolService(List<ToolCallback> agentFunctions)` (21-spring-ai.md:9471-9634):
- `agentFunction(String name)` looks up a callback by `tool.getToolDefinition().name()` (21-spring-ai.md:9522-9528).
- `executeFunctions(List<AssistantMessage.ToolCall>, Map<String,Object> toolContextData)` executes each call via `toolCallback.call(toolCall.arguments(), new ToolContext(mergedContext))`, collects `ToolResponse(id, name, result)`, merges `Command` updates with `mergeMap`, and fails on unknown tools or multiple goto targets (21-spring-ai.md:9536-9572).
- `executeFunctions(toolCalls, toolContextData, propertyNameToUpdate)` additionally wraps responses in `ToolResponseMessage.builder().responses(...).build()` and merges under `propertyNameToUpdate` via `result.command.withMergedUpdate(...)` (21-spring-ai.md:9582-9599).
- `scopedToolCall` injects `COMMAND_RESULT -> AtomicReference<Command>` into the `ToolContext` so tools can return state updates/goto via `SpringAIToolResponseBuilder` (21-spring-ai.md:9615-9632).
- `SpringAIToolResponseBuilder.of(ToolContext)` adapts the context map into `ToolResponseBuilder` (21-spring-ai.md:9450-9468).

## spring-ai-core: state serializers
Two serializers persist state containing Spring AI messages (21-spring-ai.md:7998-8001):
- `SpringAIJacksonStateSerializer<State extends AgentState> extends JacksonStateSerializer<State>` registers Jackson (de)serializers for `SystemMessage`, `UserMessage`, `AssistantMessage`, `AssistantMessage.ToolCall`, `ToolResponseMessage`, `ToolResponseMessage.ToolResponse`, and `Media`, plus `TypeMapper.Reference` entries keyed by `MessageType` names (21-spring-ai.md:8710-8792).
- `SpringAIStateSerializer<State extends AgentState> extends ObjectStreamStateSerializer<State>` registers `MessageSerializer`, `ToolCallSerializer`, `ToolResponseSerializer`, and `MediaSerializer` on the object-stream mapper (21-spring-ai.md:9229-9261).

| Handler file | Fields written |
|---|---|
| `AssistantMessageHandler` | `text`, `toolCalls` (id/type/name/arguments), `metadata` (21-spring-ai.md:8501-8600) |
| `SystemMessageHandler` | `text`, `metadata` (21-spring-ai.md:8827-8863) |
| `UserMessageHandler` | `text`, optional `media[]`, `metadata` (21-spring-ai.md:9032-9088) |
| `ToolResponseMessageHandler` | `responses[]` (id/name/responseData), `metadata` (21-spring-ai.md:8906-8995) |
| `MediaHandler` | `id`, `name`, `mimetype` (`type/subtype`), binary `data` (21-spring-ai.md:8624-8666) |
| `std/MessageSerializer` | dispatches on `MessageType`: USER/ASSISTANT/SYSTEM/TOOL (21-spring-ai.md:9182-9226) |

## spring-ai-core: utilities and packaging
- `MessageUtil` offers `isToolResponseMessage / asToolResponseMessage`, `isAssistantMessage / asAssistantMessage`, `isSystemMessage / asSystemMessage`, `isUserMessage / asUserMessage` (21-spring-ai.md:9637-9702).
- Artifact `langgraph4j-spring-ai` targets Java 17, depends on `langgraph4j-core` plus Spring AI `commons`, `model`, `client-chat` via the Spring AI BOM, with ollama/google-genai/openai test-scoped (21-spring-ai.md:8057-8170).
- Core README install coordinate: `org.bsc.langgraph4j:langgraph4j-spring-ai:1.9.3` (21-spring-ai.md:8003-8011).

## spring-ai-agent: builders and chat plumbing
- `BaseReactAgentBuilder<B, State extends MessagesState<Message>>` holds `chatService`, `stateSerializer`, `chatModel`, `systemMessage`, `streaming`, `tools:Set<ToolCallback>`, `schema` (default `MessagesState.SCHEMA`), `emitStreamingOutputEnd`, `conversationContextPolicy`, with registration via `tool(ToolCallback)`, `tools(List)`, `tools(ToolCallbackProvider)`, `toolsFromObject(Object via ToolCallbacks.from)` (21-spring-ai.md:468-636).
- `chatModel(ChatModel, ...)` overloads taking streaming flags are `@Deprecated` in favor of `chatModel(ChatModel)` + `streaming(boolean)` + `emitStreamingEnd(boolean)` (21-spring-ai.md:563-603).
- `ChatService` defaults build a `Prompt` from `messages` + `chatOptions().orElseGet(() -> chatModel().getOptions())` and call `chatModel().call(prompt)` / `chatModel().stream(prompt)` (21-spring-ai.md:721-760).
- `CallModelAction(B builder)` defaults to `new DefaultChatService(builder)` when no `chatService` is set, applies `conversationContextPolicy.filter(state, config)` when present, and maps the streaming result via `Map.of("messages", response.getResult().getOutput())` with `startingNode("agent")` (21-spring-ai.md:639-718).
- `AgentExecutor.Builder.build()` wires `CallModelAction` + `ExecuteToolsAction(tools())` into `agentBuilder` with a default `SpringAIJacksonStateSerializer<>(State::new)` and `MessagesState.SCHEMA` fallback; `AgentExecutor.State extends MessagesState<Message>` takes only `initData` (21-spring-ai.md:1354-1450).
- `ReactAgentBuilder` adds `addCallModelHook(NodeHook.WrapCall)` and `addExecuteToolsHook(EdgeHook.WrapCall)`; `ReactAgentBuilderEx` adds node/edge hook passthroughs plus `addCallModelHook/addDispatchToolsHook/addApprovalActionHook/addDispatchActionHook/addShouldContinueHook` and `approvalOn(String actionId, BiFunction<String,State,InterruptionMetadata<State>>)` storing `AgentEx.ApprovalNodeAction` in an ordered map (21-spring-ai.md:965-1096).

## spring-ai-agent: `AgentExecutorEx` graph and approvals
- `AgentExecutorEx.State.SCHEMA = mergeMap(MessagesState.SCHEMA, {tool_execution_requests: Channels.base(LinkedList::new), tool_execution_responses: Channels.appender(LinkedList::new), ApprovalResultChannelEntry})` with constants `TOOL_EXECUTION_REQUESTS/TOOL_EXECUTION_RESPONSES/NEXT_ACTION` (21-spring-ai.md:1513-1534).
- `Builder.build()` creates one `FunctionToolBehaviour(toolService, tool)` node per tool (passing through `AgentEx.ToolBehaviour` instances unwrapped), defaults the serializer to `SpringAIJacksonStateSerializer<>(AgentExecutorEx.State::new)`, and wires `callModelAction/dispatchToolsAction/shouldContinueEdge/approvalActionEdge/dispatchActionEdge` before `build(toolsInfo, approvals)`; `build(CompileConfig)` compiles directly (21-spring-ai.md:1587-1639).
- `dispatchAction()` routes on `state.nextAction()` or falls back to `AgentEx.CALL_MODEL_NODE` (21-spring-ai.md:1650-1656).
- `approvalAction()` reads `AgentEx.APPROVAL_RESULT`: APPROVED goes to `new Command(resumeState, {APPROVAL_RESULT: MARK_FOR_REMOVAL})`; DENIED fabricates `ToolResponse(id, name, "tool '%s' execution has been DENIED!")`, pops the request queue, and routes to `ACTION_DISPATCHER_NODE` (21-spring-ai.md:1658-1704).
- `dispatchTools(Set<String> approvals)`: pending requests map to `nextAction = "approval_<name>"` when the tool name is in the approvals set else the tool name; drained responses are folded into a `ToolResponseMessage` with `TOOL_EXECUTION_RESPONSES: MARK_FOR_RESET`, `NEXT_ACTION: MARK_FOR_REMOVAL`, `TOOL_EXECUTION_REQUESTS: MARK_FOR_RESET` (21-spring-ai.md:1706-1736).
- NOTE: the chunk truncates `AgentExecutorEx.java` at chunk line 1740 mid-`dispatchTools` (`final var toolExecutionRequests = state.lastMessage()`), so the tail of that method plus `shouldContinue()` in this file are not covered here (21-spring-ai.md:1738-1741).

## spring-ai-agent: sub-agents and skills
- `SubAgent extends ToolCallback, AgentEx.ToolBehaviour<Message, AgentExecutorEx.State>` with `record Input(@ToolParam("all information extracted by conversation...") String context)`; `SubAgentImpl(delegate, subGraph)` registers the subgraph as a node named after the tool, wrapping pending tool-call arguments in `new UserMessage(toolCall.arguments())` before the call and converting the last sub-agent message back into `ToolResponseMessage(responses=[ToolResponse(id, name, lastMessage.getText())])` after (21-spring-ai.md:1200-1318).
- `CustomSubAgent.Builder extends ReactAgentBuilderEx` takes `name/description` and builds a `FunctionToolCallback<Input,String>` that invokes the compiled sub-graph with `GraphInput.args({messages: UserMessage(input.context())})` and returns the last message text (21-spring-ai.md:763-820).
- `SkilledReactSubAgent.Builder.build(SkillSource, CompileConfig)` parses the skill markdown, requires front-matter `name` and `description`, filters `tools` by `allowed-tools` when present, sets the markdown body as `defaultSystem`, compiles via `AgentExecutorEx.Builder`, and exposes the same `FunctionToolCallback<Input,String>` shape (21-spring-ai.md:1099-1197).
- `SkillResource(Resource skillRootPath) implements SkillSource` loads `skillRootPath.createRelative("SKILL.md")` as UTF-8 (21-spring-ai.md:1321-1351).
- Test skills in-chunk: `agent-commit` (front-matter `allowed-tools: git-diff, git-commit`, conventional-commit body) (21-spring-ai.md:3894-3991); `agent-marketplace` (`allowed-tools: searchByProduct`) (21-spring-ai.md:4024-4041); `agent-payment` (`allowed-tools: submit-payment, retrieve-iban`) (21-spring-ai.md:4043-4071).

## spring-ai-agent: packaging, tests, archetype
- Install: `org.bsc.langgraph4j:langgraph4j-springai-agentexecutor:1.9.3`, depends on `langgraph4j-spring-ai`, targets Java 17 (21-spring-ai.md:142-152, 275-299).
- Default run shape (21-spring-ai.md:176-195):
```java
var agent = AgentExecutor.builder()
        .chatModel(chatModel)
        .tools(tools)
        .build()
        .compile();
var result = agent.stream(
        GraphInput.args(Map.of("messages", new UserMessage("what is 234 + 45?"))),
        RunnableConfig.empty());
```
`AgentExecutor.State` is the default state type (21-spring-ai.md:195).
- Streaming + approvals shapes: `.streaming(true).emitStreamingEnd(true).toolsFromObject(new TestTools())` (21-spring-ai.md:197-207); `AgentExecutorEx.builder()...approvalOn("threadCount", (nodeId, state) -> InterruptionMetadata.builder(nodeId, state).addMetadata("label", "confirm thread count execution?").build())` (21-spring-ai.md:209-223).
- Studio: `LG4JStudioConfiguration` exposes `agent_executor` and `agent_executor_ex` instances via `LangGraphStudioConfig` with `MemorySaver` and `addInputStringArg("messages", true, v -> new UserMessage(...))` (21-spring-ai.md:3707-3778).
- Test/demo surface in-chunk: `AgentExecutorITest` (parameterized `runAgentExecutor/runAgentExecutorEx/runAgentWithApproval`, streaming FULL, Gemini `TestTools4Gemini` swap) (21-spring-ai.md:2949-3273); `SubAgentITest` marketplace/commit flows with `FileSystemSaver` and interruption-resume on `APPROVAL_RESULT` (21-spring-ai.md:2764-2946); `AiModel` enum for OPENAI/OLLAMA/GITHUB_MODEL/GEMINI chat models (21-spring-ai.md:3276-3368); `ChatModelConfiguration` profile beans ollama/openai/gemini/github-models (21-spring-ai.md:3521-3558); `application.yaml` defaults to `ollama` / `qwen2.5:7b` (21-spring-ai.md:3857-3892).
- `spring-ai-agent-archetype` (`spring-ai-agent-archetype`, `maven-archetype` packaging) scaffolds the same agent sources via `archetype-resources` plus `META-INF/maven/archetype-metadata.xml`, with `mvn archetype:generate -DarchetypeGroupId=org.bsc.langgraph4j -DarchetypeArtifactId=spring-ai-agent-archetype -DarchetypeVersion=1.9.3` (21-spring-ai.md:4073-4126).

**Covers:** `spring-ai/README.md`; `spring-ai/spring-ai-core/README.md`, `spring-ai/spring-ai-core/pom.xml`, `spring-ai/spring-ai-core/src/main/java/org/bsc/langgraph4j/spring/ai/generators/StreamingChatGenerator.java`, `spring-ai/spring-ai-core/src/main/java/org/bsc/langgraph4j/spring/ai/serializer/jackson/`, `spring-ai/spring-ai-core/src/main/java/org/bsc/langgraph4j/spring/ai/serializer/std/`, `spring-ai/spring-ai-core/src/main/java/org/bsc/langgraph4j/spring/ai/tool/`, `spring-ai/spring-ai-core/src/main/java/org/bsc/langgraph4j/spring/ai/util/MessageUtil.java`; `spring-ai/spring-ai-agent/README.md`, `spring-ai/spring-ai-agent/pom.xml`, `spring-ai/spring-ai-agent/src/main/java/org/bsc/langgraph4j/spring/ai/agent/`, `spring-ai/spring-ai-agent/src/main/java/org/bsc/langgraph4j/spring/ai/agentexecutor/AgentExecutor.java`, `spring-ai/spring-ai-agent/src/main/java/org/bsc/langgraph4j/spring/ai/agentexecutor/AgentExecutorEx.java` (truncated at chunk line 1740 — tail of `dispatchTools`/`shouldContinue` not covered), `spring-ai/spring-ai-agent/src/test/`, `spring-ai/spring-ai-agent-archetype/`
