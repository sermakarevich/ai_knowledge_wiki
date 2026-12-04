> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# langgraph4j-core
**In one sentence:** The stateful graph-execution engine for LangGraph4j — `StateGraph` definition, `CompiledGraph` runner, channel-based `AgentState`, checkpoint savers, serializers, hooks, and diagram generators.
## Key points
- Maven artifact `langgraph4j-core` (`langgraph4j::core`, parent `langgraph4j-parent:1.9.3`) targets Java 17 and depends on `async-generator:5.0.0`, `jspecify`, `slf4j-api`, plus provided `gson:2.10.1` / `jackson-databind:2.21.1` (pom.xml:27).
- `StateGraph` defines nodes/edges and `CompiledGraph` executes them, validating interrupt node ids and rebuilding the compile config from processed interrupts (CompiledGraph.java:473).
- `CompileConfig` carries `checkpointSaver`, `interruptsBefore/After`, `releaseThread=true`, `interruptBeforeEdge=false`, `recursionLimit=25`, `graphId` with a `Builder` (CompileConfig.java:287).
- `AgentState` merges partial updates through `Channel`s and honors identity markers `MARK_FOR_RESET` / `MARK_FOR_REMOVAL` before any reducer runs (AgentState.java:34).
- `BaseCheckpointSaver` persists per-thread `Checkpoint(id, state, nodeId, nextNodeId)` lists with `list/get/put/release/releaseOnError/registerInterruption/tag` plus subgraph-saver maps (BaseCheckpointSaver.java:55).
- `RunnableConfig` carries `threadId`, `checkPointId`, `nextNode`, `streamMode=VALUES`, `recursionLimit`, and reserved metadata keys (`LG4j_NODE_ID`, `LG4j_GRAPH_PATH`, `LG4J_CUSTOM_DISPATCHER`, …) (RunnableConfig.java:228).
- `GraphDefinition` seals to `StateGraph, CompiledGraph`, fixes `START="__START__"` / `END="__END__"`, and renders diagrams via `getGraph(GraphRepresentation.Type, title, printConditionalEdges)` (GraphDefinition.java:25).
- Truncated in the source chunk (contents not fully visible): `CompiledGraph.java`, `DiagramGenerator.java`, `RunnableConfig.java`, `StateGraph.java`, `AgentEx.java`, `CompiledSubGraphTest.java`, `LG4JTest.java`, `LG4JRepresentationTest.java`, `LG4JMemorySaverTest.java`, `StateSubGraphTest.java`, `ParallelNodeTest.java`, `dsl-view.js`, plus small tails of `LG4JCustomOutputTest.java`, `LG4JFileSystemSaverTest.java`, `LG4JInterruptionTest.java`.
---
## Build and dependencies
`langgraph4j-core` is "the core library for LangGraph4j" (README.md:1) described as "A library for building stateful, multi-agents applications with LLMs" (pom.xml:30).

| Dependency | Version / scope | Purpose |
|---|---|---|
| `org.bsc.async:async-generator` | `5.0.0`, compile | `AsyncGenerator` streams for `stream()`/`Dispatcher` (pom.xml:44) |
| `org.jspecify:jspecify` | managed, compile | `@Nullable` annotations (pom.xml:50) |
| `org.slf4j:slf4j-api` | managed, compile | `LG4JLoggable.log` (pom.xml:55) |
| `com.google.code.gson:gson` | `2.10.1`, provided | `GsonStateSerializer` (pom.xml:60) |
| `com.fasterxml.jackson.core:jackson-databind` | `2.21.1`, provided | `JacksonStateSerializer` (pom.xml:67) |
| `junit-jupiter`, `junit-jupiter-params`, `slf4j-jdk14` | test | test classpath (pom.xml:74) |

Build also produces a `test-jar` including `**/LG4JTestUtil*.class` and `**/AbstractCheckpointSaverTest*.class` (pom.xml:100).

**Covers:** `langgraph4j-core/README.md`, `langgraph4j-core/pom.xml`

## CompileConfig — compile-time options
Builder methods with exact parameter names (CompileConfig.java:150):

```java
public Builder checkpointSaver(BaseCheckpointSaver checkpointSaver)
public Builder recursionLimit(int recursionLimit) // throws if <= 0
public Builder interruptBefore(String... interruptBefore)
public Builder interruptAfter(String... interruptAfter)
public Builder interruptsBefore(Collection<String> interruptsBefore)
public Builder interruptsAfter(Collection<String> interruptsAfter)
public Builder releaseThread(boolean releaseThread)
public Builder interruptBeforeEdge(boolean interruptBeforeEdge)
public Builder graphId(String graphId)
public CompileConfig build()
```

| Field | Default | Accessor |
|---|---|---|
| `graphId` | null | `graphId()` → `Optional<String>` (CompileConfig.java:300) |
| `checkpointSaver` | null | `checkpointSaver()` → `Optional<BaseCheckpointSaver>` (CompileConfig.java:328) |
| `interruptsBefore` / `interruptsAfter` | `Set.of()` | `interruptsBefore()` / `interruptsAfter()` (CompileConfig.java:309) |
| `releaseThread` | `true` | `releaseThread()` (CompileConfig.java:338) |
| `interruptBeforeEdge` | `false` | `interruptBeforeEdge()` (CompileConfig.java:348) |
| `recursionLimit` | `25` | `recursionLimit()` (CompileConfig.java:296) |

`interruptBeforeEdge=true` interrupts after a node finishes but before its conditional edges are evaluated (CompileConfig.java:248).

**Covers:** `langgraph4j-core/src/main/java/org/bsc/langgraph4j/CompileConfig.java`

## GraphDefinition, StateGraph, CompiledGraph
Sealed contract (GraphDefinition.java:23):

```java
public sealed interface GraphDefinition<State extends AgentState> permits StateGraph, CompiledGraph {
    String END = "__END__";
    String START = "__START__";
```

Containers: `Nodes.elements` (`LinkedHashSet`) with `anyMatchById`, `onlySubStateGraphNodes`, `exceptSubStateGraphNodes`, `isSubgraphNode`, `hasSubGraphs` (GraphDefinition.java:1045); `Edges.elements` (`LinkedList`) with `edgeBySourceId`, `edgesByTargetId` (GraphDefinition.java:1134). `reduce(Reducer<State,Output>)` plus `getGraph(Type, title, printConditionalEdges)` defaulting to `("Graph Diagram", true)` (GraphDefinition.java:1206). `Dispatcher.dispatchSync/dispatchAsync` wrap `AsyncGenerator.Data.of(data)` (GraphDefinition.java:1187).

`StateGraph` constructors take `(Map<String, Channel<?>> channels, StateSerializer<State> | AgentStateFactory<State>)`, defaulting serializer to `ObjectStreamStateSerializer` (StateGraph.java:2703). Node overloads (StateGraph.java:211):

```java
addNode(String id, Node.ActionFactory<State> actionFactory)
addNode(String id, AsyncNodeAction<State> action)
addNode(String id, AsyncNodeActionWithConfig<State> action)
addNode(String id, AsyncCommandAction<State> action, Map<String, String> mappings)
addNode(String id, CompiledGraph<State> subGraph) // SubCompiledGraphNode, shared state
```

Rejects id `__END__`, throws `duplicateNodeError("node with id: %s already exist!")` (StateGraph.java:2825). Hook registration: `addWrapCallNodeHook([nodeId,] hook)`, `addBeforeCallNodeHook`, `addAfterCallNodeHook`, and the same three for edges (StateGraph.java:2765). `Errors` enum covers `missingEntryPoint`, `entryPointNotExist`, `finishPointNotExist`, `unsupportedConditionalEdgeOnParallelNode`, `illegalMultipleTargetsOnParallelNode`, `interruptionNodeNotExist` (StateGraph.java:2652).

`CompiledGraph` constructor processes nodes/edges, checks every `interruptsBefore/After` id exists, rebuilds the config via `CompileConfig.builder(compileConfig).interruptsBefore(...).interruptsAfter(...).build()`, then materializes node factories and folds multi-target sources into a `ParallelNode` (rejecting conditional branches on parallel nodes) (CompiledGraph.java:473). History/state API (CompiledGraph.java:191):

```java
Collection<StateSnapshot<State>> getStateHistory(RunnableConfig config)
StateSnapshot<State> getState(RunnableConfig config) // throws "Missing Checkpoint!"
Optional<StateSnapshot<State>> stateOf(RunnableConfig config)
Optional<StateSnapshot<State>> lastStateOf(RunnableConfig config)
RunnableConfig updateState(RunnableConfig config, Map<String,Object> values, String asNode)
```

`updateState` copies the checkpoint, merges via `Checkpoint.updateState(values, channels)`, resolves `nextNodeId(asNode, ...)`, puts it, and sets `checkPointId`/`nextNode` (plus `SUBGRAPH_RESUME_UPDATE_DATA` when subgraphs exist) (CompiledGraph.java:245). `RunErrors` are `missingNodeInEdgeMapping`, `missingNode`, `missingEdge`, `executionError` (CompiledGraph.java:430); `StreamMode` is `VALUES, SNAPSHOTS` (CompiledGraph.java:454). The execution/streaming/invoke bodies of `CompiledGraph.java` were truncated in the chunk, so step-loop details are not covered here.

**Covers:** `langgraph4j-core/src/main/java/org/bsc/langgraph4j/GraphDefinition.java`, `langgraph4j-core/src/main/java/org/bsc/langgraph4j/StateGraph.java` (partial — tail truncated), `langgraph4j-core/src/main/java/org/bsc/langgraph4j/CompiledGraph.java` (partial — body truncated)

## State: AgentState, Channel, AppenderChannel
`AgentState(Map<String,Object> initData)` stores a `HashMap` copy; `data()` is unmodifiable; `value(String key)` returns `Optional<T>` (AgentState.java:137). Deprecated overloads `value(key, defaultValue)` and `value(key, defaultProvider)` and `mergeWith` are marked `forRemoval = true` (AgentState.java:9060).

```java
public static final Object MARK_FOR_RESET = new Object() { ... "MARK_FOR_RESET" };
public static final Object MARK_FOR_REMOVAL = new Object() { ... "MARK_FOR_REMOVAL" };
public static Map<String, Object> updateState(Map<String, Object> state, Map<String, Object> partialState, Map<String, Channel<?>> channels)
public static Map<String, Object> updateState(AgentState state, Map<String, Object> partialState, Map<String, Channel<?>> channels)
```

Channel resolution: for each partial entry with a registered channel, `channel.update(key, oldValue, newValue)`; markers are handled before reducers, nulls allowed via `toMapAllowingNulls` (AgentState.java:8989). `Channel` pairs an optional `Supplier<T> getDefault()` with an optional `Reducer<T> getReducer()` plus `update(String, Object, Object)` (Channel.java:16). `AppenderChannel<T> implements Channel<List<T>>` accumulates lists, with `RemoveIdentifier.compareTo(element, atIndex)`, `ReplaceAllWith.of(...)`, and `ReducerDisallowDuplicate` (AppenderChannel.java:22). `Channels.appender(ArrayList::new)` builds the `messages` schema used by `MessagesState.SCHEMA = Map.of("messages", Channels.appender(ArrayList::new))` (MessagesState.java:19); `MessagesState.messages()` throws `"messages not found"` when absent, plus `lastMessage()` / `lastMinus(int n)` (MessagesState.java:36). `AgentStateFactory` creates states from maps (AgentStateFactory.java:19); `StateSnapshot.of(checkpoint, factory)` extends `NodeOutput` with `checkpointId` / `nextNodeId` (StateSnapshot.java:16).

**Covers:** `langgraph4j-core/src/main/java/org/bsc/langgraph4j/state/AgentState.java`, `langgraph4j-core/src/main/java/org/bsc/langgraph4j/state/AgentStateFactory.java`, `langgraph4j-core/src/main/java/org/bsc/langgraph4j/state/Channel.java`, `langgraph4j-core/src/main/java/org/bsc/langgraph4j/state/AppenderChannel.java`, `langgraph4j-core/src/main/java/org/bsc/langgraph4j/state/Channels.java`, `langgraph4j-core/src/main/java/org/bsc/langgraph4j/state/Reducer.java`, `langgraph4j-core/src/main/java/org/bsc/langgraph4j/state/RemoveByHash.java`, `langgraph4j-core/src/main/java/org/bsc/langgraph4j/state/StateSnapshot.java`

## Actions and Command
`Command` is `record Command(String gotoNode, Map<String,Object> update)`; both-null is rejected, `gotoNode()` is non-null-enforced, `update()` defaults to `Map.of()` (Command.java:3282). `withMergedUpdate(newUpdate[, mergeFunction])` preserves `gotoNode` (Command.java:3332). Node/edge action signatures:

```java
CommandAction<S>.apply(S state, RunnableConfig config) throws Exception
AsyncCommandAction<S> extends BiFunction<S, RunnableConfig, CompletableFuture<Command>>
EdgeAction<S>.apply(S state) throws Exception // returns route String
AsyncNodeActionWithConfig<S>.apply(S state, RunnableConfig config) // CompletableFuture<Map<String,Object>>
```

`AsyncNodeActionWithConfig.NOOP` completes `Map.of()`; `node_async(syncAction)` wraps sync actions and preserves `InterruptibleAction` via a `Proxy` on `interrupt` (AsyncNodeActionWithConfig.java:20). `InterruptibleAction.interrupt(nodeId, state[, config])` returns `Optional<InterruptionMetadata>` (InterruptibleAction.java:3497); `InterruptableAction` is the deprecated alias (InterruptableAction.java:3449). `InterruptionMetadata` holds `nodeId`, `state`, metadata map with key `LG4J_INTERRUPTION_REASON` and `reason()` accessor (InterruptionMetadata.java:3528).

**Covers:** `langgraph4j-core/src/main/java/org/bsc/langgraph4j/action/`

## Runtime configs, inputs, outputs
`RunnableConfig` builder (RunnableConfig.java:2286): `threadId(String)`, `checkPointId(String)`, `nextNode(String)`, `streamMode(StreamMode)`, `recursionLimit(int)`, `graphId(String)`, `addParallelNodeExecutor(nodeId, executor)`, `disableCloneState()`, `build()`; copies via `builder(config)`, `withStreamMode`, `withCheckPointId`, `updateMetadata`, `removeMetadata` (RunnableConfig.java:2531). Reserved keys (RunnableConfig.java:2432):

| Key | Literal |
|---|---|
| `STUDIO_METADATA_KEY` | `LG4j_STUDIO_MDK` |
| `NODE_ID` | `LG4j_NODE_ID` |
| `GRAPH_PATH` / `GRAPH_NODE_PATH` | `LG4j_GRAPH_PATH` / `LG4j_GRAPH_NODE_PATH` |
| `GRAPH_ID` | `LG4j_GRAPH_ID` |
| `SUBGRAPH_RESUME_UPDATE_DATA` | `LG4j_SUBGRAPH_UPDATE_DATA` |
| `CUSTOM_DISPATCHER` | `LG4J_CUSTOM_DISPATCHER` |
| `DISABLE_CLONE_STATE` | `LG4j_DISABLE_CLONE_STATE` |

`GraphInput` seals to `GraphArgs, GraphResume` with factories `resume()`, `resume(value|checkpoint)`, `args(value)`, `noArgs()` (GraphInput.java:1259); `GraphArgs(Map value)` defaults to `Map.of()` (GraphArgs.java:987); `GraphResume(value, checkpoint)` defaults to `(Map.of(), null)` (GraphResume.java:1892). `NodeOutput(node, state[, metadataSupplier])` with `isSTART()/isEND()` and `HasMetadata` delegation (NodeOutput.java:2168). `GraphResult(result, type)` types are `EMPTY, INTERRUPTION_METADATA, NODE_OUTPUT, CHECKPOINT_SAVER_TAG, STATE_DATA, CANCELLED`; `from(Object|AsyncGenerator)` maps `Map→STATE_DATA`, `NodeOutput→NODE_OUTPUT`, `InterruptionMetadata→INTERRUPTION_METADATA`, `Tag→CHECKPOINT_SAVER_TAG` (GraphResult.java:1663). `GraphPath` uses `DELIMITER='/'`, `of(...)` (null/empty ignored, delimiter in element throws), `parent/root/startsWith/append/replaceLast/stream` (GraphPath.java:1321). Exceptions: `GraphRunnerException(config, message|cause)` with `config()` and `nodeId()` via `RunnableConfig.NODE_ID` (GraphRunnerException.java:1929); `GraphInterruptException extends GraphRunnerException` with `of(throwable)` (GraphInterruptException.java:1291); `GraphStateException(String)` (GraphStateException.java:1980). `HasMetadata` adds typed `metadata(key, typeRef)` plus `Builder.put/add/removeMetadata` (HasMetadata.java:2009). `SnapshotOutput.nextNodeId()/checkpointId()/config(runnableConfig)` (SnapshotOutput.java:2592); `StreamingOutput(chunk, node, state, metadata)` with `chunk()`, `isStreamingEnd()=false` (StreamingOutput.java:14); subgraph outputs in `subgraph/`; `LG4JLoggable` exposes `LoggerFactory.getLogger("org.bsc.langgraph4j")` (LG4JLoggable.java:2140). The tail of `RunnableConfig.java` was truncated, so remaining helpers are not covered.

**Covers:** `langgraph4j-core/src/main/java/org/bsc/langgraph4j/RunnableConfig.java` (partial), `GraphInput.java`, `GraphArgs.java`, `GraphResume.java`, `NodeOutput.java`, `GraphResult.java`, `GraphPath.java`, `GraphRunnerException.java`, `GraphInterruptException.java`, `GraphStateException.java`, `HasMetadata.java`, `SnapshotOutput.java`, `LG4JLoggable.java`, `metadata/MetadataBag.java`, `streaming/`, `subgraph/`

## Checkpoints
`Checkpoint(id, state, nodeId, nextNodeId)` — all non-null; `copyOf` assigns a fresh `UUID`; `Builder` defaults `id=UUID.randomUUID()`; `updateState(values, channels[, nextNodeId])` returns a new immutable checkpoint via `AgentState.updateState` (Checkpoint.java:5020). `BaseCheckpointSaver` interface (BaseCheckpointSaver.java:4884):

```java
String THREAD_ID_DEFAULT = "$default";
Collection<Checkpoint> list(RunnableConfig config);
Optional<Checkpoint> get(RunnableConfig config);
RunnableConfig put(RunnableConfig config, Checkpoint checkpoint) throws Exception;
Tag release(RunnableConfig config) throws Exception;
Tag release(RunnableConfig config, @Nullable String message) throws Exception;
Tag releaseOnError(RunnableConfig config, Throwable exception) throws Exception;
CompletableFuture<InterruptionMetadata<State>> registerInterruption(...);
Optional<Tag> tag(RunnableConfig config, @Nullable Integer version) throws Exception;
void putSubGraphSaver(RunnableConfig parentConfig, RunnableConfig subGraphConfig, BaseCheckpointSaver subGraphSaver);
Collection<SubGraphSaver> listSubGraphSaver(RunnableConfig parentConfig);
```

`Tag(threadId[, version], checkpoints)` with `lastCheckpoint()` = first element (BaseCheckpointSaver.java:4887). `AbstractCheckpointSaver` guards all access with a `ReentrantLock`, abstracts `loadCheckpoints/insertedCheckpoint/updatedCheckpoint/releaseCheckpoints/releaseCheckpointsOnError`, and tracks `_subGraphSaversByThread` (AbstractCheckpointSaver.java:4677). `MemorySaver` keeps `_checkpointsByThread` (`Map<String, LinkedList<Checkpoint>>`) and `_tagsByThread` (`Map<String, TreeMap<Integer,Tag>>`); `releaseCheckpoints` bumps the version and removes the thread list (MemorySaver.java:5409). `FileSystemSaver` writes one `thread-<threadId>.saver` file per config (default `thread-$default.saver`) under `targetFolder` (FileSystemSaver.java:5154).

**Covers:** `langgraph4j-core/src/main/java/org/bsc/langgraph4j/checkpoint/`

## Diagrams
`DiagramGenerator.generate(title, printConditionalEdge)` returns a `Reducer` that recurses into `SubGraphNode`s, emits `START` fan-out, parallel vs. plain vs. conditional edges (`condition%d`), and delegates drawing to `call/declareNode/declareConditionalEdge/commentLine/appendHeader/appendFooter` with `CallStyle DEFAULT, START, END, CONDITIONAL, PARALLEL` (DiagramGenerator.java:691). `GraphRepresentation(Type, content)` binds `PLANTUML→PlantUMLGenerator`, `MERMAID→MermaidGenerator` (GraphRepresentation.java:1586). Mermaid emits `flowchart TD` with `((start))`/`((stop))`, `subgraph <title> … end` for subgraphs, and `classDef … fill:black…` footer (MermaidGenerator.java:5499). `Context(title, printConditionalEdge, isSubGraph, rootNodes)` supports `titleToSnakeCase()` (`[^a-zA-Z0-9]→_`) and `anySubGraphWithId` (DiagramGenerator.java:701). Header/body of `DiagramGenerator.java` tail was truncated.

**Covers:** `langgraph4j-core/src/main/java/org/bsc/langgraph4j/DiagramGenerator.java` (partial), `GraphRepresentation.java`, `diagram/MermaidGenerator.java`, `diagram/PlantUMLGenerator.java`

## Hooks and internal machinery
`NodeHook` / `EdgeHook` expose `BeforeCall`, `AfterCall`, `WrapCall` hook points, optionally scoped to a `nodeId` (NodeHook.java:5769, EdgeHook.java:5737); `WrapCallHookSubgraphAware` extends the pattern to subgraphs (WrapCallHookSubgraphAware.java:5995). `RetryPolicy.builder()` fields: `maxAttempts`, `retryDelay` (default 500ms), `backoffFactor` (default 2.0), `maxInterval` (default 128s), `jitter`, `retryOn` predicate; `asHook()` returns a `NodeHook.WrapCall` retrying from attempt 1 (RetryPolicy.java:5802). Internals: `Edge(sourceId, targets)` / `EdgeValue` / `EdgeCondition` model plain, parallel (`isParallel`), and conditional edges (internal/edge/); `Node(id, actionFactory)` plus `ParallelNode` (fan-out with per-node executors via `ParallelNode.formatNodeId`) and `SubCompiledGraphNode` / `SubStateGraphNode` wrappers (internal/node/); `NodeHooks` / `EdgeHooks` / `HookCalls` dispatch before/wrap/after calls (internal/hook/).

**Covers:** `langgraph4j-core/src/main/java/org/bsc/langgraph4j/hook/`, `langgraph4j-core/src/main/java/org/bsc/langgraph4j/internal/`

## Serializers
`StateSerializer` offers `stateFactory()`, `stateOf(data)`, `cloneObject(data)`, `writeDataAsString(data)`, `readDataFromReader(reader)`, `declareTransientAttributes(String...)` (StateSerializer.java:7320); `Serializer` / `CheckpointListSerializer` are the byte/string codec interfaces (Serializer.java:7297, CheckpointListSerializer.java:7271). `StdStateSerializer.write/read` delegate to `writeData/readData` with `dataToBytes/dataFromBytes` helpers (StdStateSerializer.java:8833); concrete pieces are `ObjectStreamStateSerializer`, `StdCheckpointListSerializer`, `CheckpointSerializer`, `SerializerMapper`, `ObjectInput/OutputWithMapper`, `NullableObjectSerializer`, `SetSerializer` (serializer/std/). Plain-text codecs: `GsonStateSerializer` / `JacksonStateSerializer` (+ `JacksonCheckpointListSerializer`, `CheckpointHandler`, `GenericList/MapDeserializer`, `TypeMapper`) (serializer/plain_text/).

**Covers:** `langgraph4j-core/src/main/java/org/bsc/langgraph4j/serializer/`

## Prebuilt agent, skill parsing, utils
`Agent` is a ReAct executor interface with `AGENT_LABEL="agent"`, `ACTION_LABEL="action"`, `END_LABEL="end"` and a `Builder<M, S extends MessagesState<M>>` taking `stateSerializer`, `callModelAction: AsyncNodeActionWithConfig<S>`, `executeToolsAction: AsyncCommandAction<S>`, `schema`, `callModelHooks` (Agent.java:3848). `AgentEx` extends the builder (body truncated) (AgentEx.java:3983). `MessagesStateGraph<S>` wires a messages-state graph (MessagesStateGraph.java:7236). `ConversationContextPolicy` (23 lines), `ToolResponseBuilder` (105 lines), and `skill/SkillParser` (front-matter + body parsing), `SkillPath`, `SkillSource` live in `agent/` (agent/:4267). `utils/` provides `CollectionsUtils.mergeMap/mapOf/listOf/entryOf/toString/lastOf`, `EdgeMappings`, `ExceptionUtils.findCauseByType`, `MetadataUtils`, `SqlResource`, `TryConsumer/TryFunction/TrySupplier`, `TypeRef`, `Types` (utils/:9900).

**Covers:** `langgraph4j-core/src/main/java/org/bsc/langgraph4j/agent/`, `langgraph4j-core/src/main/java/org/bsc/langgraph4j/prebuilt/`, `langgraph4j-core/src/main/java/org/bsc/langgraph4j/utils/`, `langgraph4j-core/src/main/java/org/bsc/langgraph4j/package-info.java`

## Tests and fixtures (not exhaustively covered)
Tests mirror the engine: `LG4JTest`, `LG4JMemorySaverTest`, `LG4JFileSystemSaverTest`, `LG4JInterruptionTest`, `CompiledSubGraphTest`, `StateSubGraphTest`, `ParallelNodeTest`, `RecursionLimitTest`, hook tests (`HookTest`, `RetryPolicyTest`, `Issue336Test`), serializer tests (`GSonSerializerTest`, `JacksonSerializerTest`, `SerializeTest`, `Issue181Test`), `GraphPathTest`, `GraphRunnerExceptionTest`, issue regressions (`Issue105/260/304/309Test`), `AsyncGeneratorTest`, `AsyncNodeTest`, plus `LG4JTestUtil` / `AbstractCheckpointSaverTest` fixtures packaged in the test-jar, `logging.properties`, skill fixtures, and static `dsl-view.js` / `index.html`. Several large test files were truncated in the chunk (see Key points), so individual test claims are omitted.

**Covers:** `langgraph4j-core/src/test/`

**Covers:** `langgraph4j-core/README.md`, `langgraph4j-core/pom.xml`, `langgraph4j-core/src/main/java/org/bsc/langgraph4j/`
