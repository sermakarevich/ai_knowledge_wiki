> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# src
**In one sentence:** The shared `src` component holds the MkDocs site and documentation inputs that describe the visual builder, core execution model, streaming, parallelism, subgraphs, hooks, Studio, and release notes.
## Key points
- `src/site/mkdocs/builder/index.md` documents the visual builder canvas plus a YAML DSL scaffold and a Docker run for `bsorrentino/langgraph4j-builder:1.9.3` on port 3000 (22-src.md:8-62).
- `src/site/mkdocs/core/cancellation.md` documents cancelling a `stream()` `AsyncGenerator` via `cancel(boolean mayInterruptIfRunning)`, with immediate vs. graceful semantics and propagation to subgraphs (22-src.md:77-177).
- `src/site/mkdocs/core/core-library.md` is the conceptual guide for `StateGraph`, `AgentState`, nodes (`AsyncNodeAction`), edges (`AsyncCommandAction`), `compile()`, `invoke()`/`invokeFinal()`/`stream()`, `CompileConfig`, and `RunnableConfig` (22-src.md:182-399).
- `src/site/mkdocs/core/emit-custom-output.md` documents publishing typed `NodeOutput` subclasses mid-node via `config.customDispatcher()` with `dispatchSync`/`dispatchAsync` without changing graph state (22-src.md:404-545).
- `src/site/mkdocs/core/hooks.md` documents `NodeHook`/`EdgeHook` with `BeforeCall`/`AfterCall`/`WrapCall` registration on `StateGraph`, LIFO/FIFO ordering, and a `RetryPolicy` wrap hook (22-src.md:549-687).
- `src/site/mkdocs/core/parallel-branch.md` documents fork-join parallel nodes via `RunnableConfig.addParallelNodeExecutor`, its one-step/no-conditional-edge limits, and the subgraph workaround (22-src.md:691-939).
- `src/site/mkdocs/core/streaming.md` and `subgraph.md` document `graph.stream(...)` LLM token streaming (`StreamingChatGenerator` for LangChain4j and Spring AI) and three subgraph composition modes with visualization/streaming notes (22-src.md:943-1211).
- `src/site/mkdocs/index.md`, `getting-started.md`, `features.md`, `references.md`, `studio/index.md`, and `whats-new-v1.9.md` provide the landing page, install/first-graph guide, feature summary, external links, Studio server docs, and the 1.8.x→1.9 migration notes (22-src.md:1213-2202).
---
## Builder docs
Visual scaffolding entry (22-src.md:9-17):

> Provides a powerful canvas for designing Agentic Workflow as LangGraph4j applications.

> Based on project [langgraph-builder] we have integrate the **Langgraph4j** part (take a look to the [fork][langgraph-builder-fork]) so we can now **visually scaffolding a langchain4j graph** and **generate java code**

DSL scaffold example verbatim (22-src.md:26-39):

```yaml
name: CustomAgent
nodes:
  - name: model
  - name: tool
edges:
  - from: __start__
    to: model
  - from: tool
    to: model
  - from: model
    condition: route after reasoning
    paths: [tool, __end__]
```

Docker setup verbatim (22-src.md:45-60):

```bash
docker pull bsorrentino/langgraph4j-builder:1.9.3
```

```bash
docker run --rm \
  --name langgraph4j-builder-app \
  -p 3000:3000 \
  -v .:/app/workspace \
  -e NODE_ENV=production \
  -e LANGRAPH4J_GEN=generator-1.9.0-jar-with-dependencies.jar \
  -e RUNNING_IN_DOCKER=true \
  bsorrentino/langgraph4j-builder:1.9.3
```

Browser address is `http://localhost:3000` (22-src.md:62).

## Core guides
### Cancellation
Mechanism is built on the `java-async-generator` cancellation capability and `generator.cancel(boolean mayInterruptIfRunning)` (22-src.md:79-85). Consumption modes (22-src.md:89-159):

| Mode | `cancel(true)` | `cancel(false)` |
|---|---|---|
| `forEachAsync` (separate thread) | interrupts execution thread; `CompletableFuture` completes exceptionally with `InterruptedException` | lets current node finish, stops before next node |
| `for`-each iterator (current thread) | `hasNext()` returns `false`, loop stops | `hasNext()` returns `false`, loop stops |

Status check verbatim (22-src.md:163-169):

```java
if (generator.isCancelled()) {
    // Handle cancellation
}
```

Cancellation of a parent graph propagates to any currently executing subgraph (22-src.md:171-173).

### Core library (conceptual guide, truncated)
Graph triad verbatim (22-src.md:187-199): `State` (`AgentState`), `Nodes` (`AsyncNodeAction`), `Edges` (`AsyncCommandAction`); "nodes do the work. edges tell what to do next". Compile step validates structure (no orphaned nodes) and accepts checkpointers/interruptions; `graphBuilder.compile(CompileConfig)` must be called before use (22-src.md:210-220).

`CompileConfig` builder verbatim (22-src.md:227-234):

```java
var compileConfig = CompileConfig.builder()
                    .checkpointSaver(mySaver)
                    .recursionLimit(50)
                    .interruptBefore("nodeA", "nodeB")
                    .build();
```

Configuration attributes (22-src.md:238-247):

| Attribute | Type | Default | Description |
|---|---|---|---|
| **checkpointSaver** | `BaseCheckpointSaver` | `null` | persistence for human-in-the-loop/resume |
| **interruptBefore** | `Set<String>` | empty | pause before named nodes |
| **interruptsAfter** | `Set<String>` | empty | pause after named nodes |
| **interruptBeforeEdge** | `boolean` | `false` | interrupt after node but before conditional edges |
| **recursionLimit** | `int` | `25` | max steps per invocation; `RunnableConfig` overrides |
| **releaseThread** | `boolean` | `false` | release thread data acquired during execution |
| **graphId** | `String` | `null` | identifier exposed via `RunnableConfig.graphId()` |

Sync execution (22-src.md:256-272): `graph.invoke(GraphInput.noArgs(), config)` returns final state; `graph.invokeFinal(...)` returns final node output. Async streaming (22-src.md:276-301): `stream()` returns `AsyncGenerator` yielding state updates per node, with `GraphResult.from` for the final result; used for streaming updates, real-time feedback, debugging, and interruption metadata.

`RunnableConfig` builder methods (22-src.md:325-336):

| Method | Description |
|---|---|
| `threadId(String)` | session id for checkpoint persistence/resume |
| `checkPointId(String)` | resume from a specific checkpoint; managed by saver |
| `nextNode(String)` | next node on resume (internal) |
| `streamMode(CompiledGraph.StreamMode)` | default `VALUES`; `SNAPSHOTS` for checkpoint snapshots |
| `recursionLimit(Integer)` | per-invocation step cap; rejects values ≤ 0 |
| `addParallelNodeExecutor(String nodeId, Executor)` | stores executor under key `__PARALLEL__(nodeId)` |
| `disableCloneState()` | disables state cloning during run |
| `putMetadata(String, Object)` / `addMetadata(String, Object)` | upsert vs. insert-only custom metadata |

Reserved metadata keys (22-src.md:339-350):

| Metadata key | Accessor | Purpose |
|---|---|---|
| `LG4j_STUDIO_MDK` | `config.isRunningInStudio()` | running-in-Studio flag |
| `LG4j_NODE_ID` | `config.nodeId()` | current node id |
| `LG4j_GRAPH_PATH` | `config.graphPath()` (deprecated) | legacy subgraph path; use `nodePath()` |
| `LG4j_GRAPH_NODE_PATH` | `config.nodePath()` | current node path |
| `LG4j_GRAPH_ID` | `config.graphId()` | runtime graph id for tracing |
| `LG4j_SUBGRAPH_UPDATE_DATA` | internal | subgraph resume/update data |
| `LG4J_CUSTOM_DISPATCHER` | `config.customDispatcher()` | custom node-output dispatcher |
| `LG4j_DISABLE_CLONE_STATE` | `config.isCloneStateDisabled()` | disables state cloning when `true` |

Node/edge access pattern uses `AsyncNodeActionWithConfig` `(state, config) -> ...` and `AsyncCommandAction` `(state, config) -> nextNodeName`, e.g. `config.threadId()`, `config.metadata("userId")`, `config.graphId()` (22-src.md:356-390).

### Emit custom output
Stream model: `graph.stream(...)` yields `START`, per-node, then `END` `NodeOutput`; nodes can publish extra values through the same stream before returning their state update (22-src.md:407-417). Custom type example verbatim (22-src.md:425-438):

```java
public final class ElapsedOutput extends NodeOutput<State> {
    private final Duration elapsed;

    public ElapsedOutput(String node, State state, Instant start) {
        super(node, state);
        this.elapsed = Duration.between(start, Instant.now());
    }

    public Duration elapsed() {
        return elapsed;
    }
}
```

Dispatch from a node (22-src.md:444-461):

```java
final var dispatcher = config.<State, ElapsedOutput>customDispatcher();
dispatcher.dispatchSync(
        new ElapsedOutput(config.nodeId(), state, startTime));
// The returned map is still the node's normal state update.
return completedFuture(Map.of("result", "....."));
```

`dispatchSync` waits for acceptance; `dispatchAsync` submits without waiting (22-src.md:440-442). Consumers pattern-match with `instanceof`; sequence for one `process` node is `START`, custom output, `process`, `END` (22-src.md:465-485). Rules: custom outputs do not update/replace state — the returned map drives the graph; `customDispatcher()` outside node-stream execution raises `IllegalStateException`; do not retain the dispatcher; `dispatchSync` may throw `InterruptedException`; custom output is not persisted state and does not change `graph.invoke(...)` (22-src.md:487-506). Also available in graph hooks, e.g. `NodeHook.WrapCall` with `dispatchAsync` plus `addAfterCallNodeHook(new ElapsedNodeHook())` (22-src.md:508-544).

### Hooks
Purposes: logging/tracing, metrics, state modification between steps, debugging tools, dynamic control-flow changes (22-src.md:552-558). Interfaces: `org.bsc.langgraph4j.hook.NodeHook` for nodes, `org.bsc.langgraph4j.hook.EdgeHook` for conditional edges (22-src.md:564-566). Hook kinds: `BeforeCall` (nodeId, state, config), `AfterCall` (plus last result), `WrapCall` (plus action; may skip original call) (22-src.md:571-573).

Node hooks verbatim (22-src.md:579-593):

```java
public interface NodeHook {
    @FunctionalInterface
    interface BeforeCall<State extends AgentState> {
        CompletableFuture<Map<String, Object>> applyBefore( String nodeId, State state, RunnableConfig config );
    }
    @FunctionalInterface
    interface AfterCall<State extends AgentState> {
        CompletableFuture<Map<String, Object>> applyAfter( String nodeId, State state, RunnableConfig config, Map<String, Object> lastResult ) ;
    }
    @FunctionalInterface
    interface WrapCall<State extends AgentState> {
        CompletableFuture<Map<String, Object>> applyWrap( String nodeId, State state, RunnableConfig config, AsyncNodeActionWithConfig<State> action);
    }
}
```

Edge hooks verbatim (22-src.md:598-612):

```java
public interface EdgeHook {
    @FunctionalInterface
    interface BeforeCall<State extends AgentState> {
        CompletableFuture<Command> applyBefore( String sourceId, State state, RunnableConfig config );
    }
    @FunctionalInterface
    interface AfterCall<State extends AgentState> {
        CompletableFuture<Command> applyAfter( String sourceId, State state, RunnableConfig config, Command lastResult ) ;
    }
    @FunctionalInterface
    interface WrapCall<State extends AgentState> {
        CompletableFuture<Command> applyWrap( String sourceId, State state, RunnableConfig config, AsyncCommandAction<State> action);
    }
}
```

Registration: global (all nodes/edges) vs. id-specific, multiple hooks allowed; methods `addBeforeCallNodeHook`, `addAfterCallNodeHook`, `addWrapCallNodeHook` (each with/without `nodeId`) and the `Edge` counterparts with `edgeId` (22-src.md:615-640). Ordering: `BeforeCall` LIFO, `AfterCall` LIFO, `WrapCall` FIFO (first added wraps outermost) (22-src.md:644-648).

`RetryPolicy` is a node-specific `WrapCall` for transient failures; failed attempts skip state merging/checkpointing (22-src.md:652). Builder verbatim (22-src.md:655-663):

```java
var retry = RetryPolicy.builder()
        .maxAttempts(3)
        .retryDelay(Duration.ofMillis(500))
        .backoffFactor(2.0)
        .maxInterval(Duration.ofSeconds(128))
        .jitter(true)
        .retryOn(IOException.class, TimeoutException.class)
        .retryOn(error -> error instanceof RemoteServiceException)
        .build();
```

Attached via `.addWrapCallNodeHook("call_api", retry.asHook())` (22-src.md:665-670). `retryOn(...)` is required (classes and/or predicate, OR-combined); `maxAttempts` default `3` (includes initial call), `retryDelay` default `500 ms`, `backoffFactor` default `2.0`, `maxInterval` default `128 s`, `jitter` default `true` (actual delay can be ~2× `maxInterval`); apply only to idempotent operations (22-src.md:672-682).

### Parallel branches
Managed concurrency requires an `Executor` per parallel node via `RunnableConfig` (22-src.md:698-704):

```java
var runnableConfig = RunnableConfig.builder()
        .addParallelNodeExecutor( "<parallel node id>", ForkJoinPool.commonPool() )
        .build( );
```

Without an executor, parallel nodes are scheduled sequentially and concurrency must come from `CompletableFuture`/`AsyncNodeAction` (22-src.md:706-707). Limits: only Fork-Join supported; only one parallel step allowed; no conditional edges in the parallel section (22-src.md:711-757). Parallel nodes are declared by fanning multiple edges out of one node (`A→A1`, `A→A2`, `A→A3`) and joining into `B`, with `addParallelNodeExecutor("A", ...)` making `A` the fork point; the `RunnableConfig` must be passed at invocation or execution is sequential (22-src.md:760-797). Multi-step parallelism is worked around with compiled subgraphs as branch nodes (mix of nodes and subgraphs, or only subgraphs) (22-src.md:841-926).

### Streaming LLM chunks
Base: streaming via `java-async-generator`; `AsyncGenerator` is composable (embeddable), so a node-returned generator is embedded in the graph stream (22-src.md:946-955). LangChain4j path uses `StreamingChatLanguageModel.generate` with `StreamingResponseHandler` (`onNext`/`onComplete`/`onError`); `StreamingChatGenerator` converts the handler into an `AsyncGenerator`, requiring `Function<CompletionResult, Map<String,Object>>` (`mapResult`) producing a partial state update (22-src.md:959-1000). Node pattern returns the embed generator as a state value, e.g. `Map.of("agent_outcome", generator)` after `streamingChatLanguageModel.generate(messages, tools, generator.handler())`, with optional `.startingNode("agent")`/`.startingState(state)` (22-src.md:1002-1040). Spring AI path uses `ChatClient` `Flux<ChatResponse>` with `SpringStreamingChatGenerator`, e.g. `.build(flux)` plus `mapResult(response -> Map.of("messages", response.getResult().getOutput()))`, returned as `Map.of("messages", generator)` (22-src.md:1042-1093).

### Subgraphs
A subgraph is a graph used as a node (encapsulation/composition); reasons: multi-agent systems, node-set reuse across graphs, independent team ownership behind input/output schemas (22-src.md:1115-1123). Three attachment modes (22-src.md:1127-1157):

```java
stateGraph.addNode( "subgraph", workflowChild.compile() );  // compiled subgraph; shares state
stateGraph.addNode( "subgraph",  state -> {                  // node action; different schemas with transform
    var input =  Map.<String,Object>of( "subgraphKey", state.lastMessage().orElseThrow() );
    return compiledWorkflowChild.stream( input )
        .forEachAsync( System.out::println )
        .thenApply( ( res ) -> state.data() );
    });
stateGraph.addNode( "subgraph", workflowChild );             // state subgraph; merged into parent
```

Notes: compiled form requires at least one shared state key, extra keys are ignored, interruptions supported (22-src.md:1161-1167); node-action form has caller-owned interruption support (22-src.md:1170-1177); state-subgraph form merges at compile time, node ids are renamed — use `SubGraphNode.formatId(subgraphId, subgraphNodeId)` for ids/interruptions (22-src.md:1181-1187). Visualization via `StateGraph.getGraph()` (pre-merge) vs. `CompiledGraph.getGraph()` (post-merge) to PlantUML/Mermaid (22-src.md:1192-1195); streaming is automatic for compiled/state subgraphs, caller-owned for node-action form (22-src.md:1199).

## Site landing, install, and references
Landing tagline (22-src.md:1605-1614): *Enabling Graph Engineering for Agentic AI Workflows in Java*; "LangGraph for Java. A library for building stateful, multi-agents applications with LLMs, built for work with Langchain4j and Spring AI". Feature list (22-src.md:1620-1634): StateGraph (nodes, conditional/normal edges, entry points, state schema); async/streaming (`CompletableFuture`, java-async-generator); checkpoints/breakpoints; Studio integrated with Spring Boot/Quarkus/Jetty; PlantUML/Mermaid visualization; multi-agent/threads/subgraphs/parallel execution; LangChain4j and Spring AI integrations; visual builder.

`features.md` restates these for beginners with the same set: graph nodes/edges/entry-point/schema, `CompletableFuture`/async generators, checkpoints/breakpoints, Studio, PlantUML/Mermaid, multi-agent/parallel, LangChain4j/Spring AI, Builder with banking-agent and supervisor-agent diagrams (22-src.md:1216-1335).

Install (22-src.md:1415-1470): Java 17+, stable `langgraph4j.version` `1.9.3` with optional `langgraph4j-bom` import plus `langgraph4j-core` dependency; snapshot variants use the Sonatype OSS snapshots repository. First-graph example (22-src.md:1474-1596): `SimpleState extends AgentState` with `MESSAGES_KEY` + `Channels.appender(ArrayList::new)`, `GreeterNode`/`ResponderNode` implementing `NodeAction<SimpleState>`, wiring `START → greeter → responder → END`, `stateGraph.compile()`, then `compiledGraph.stream(Map.of(...))`.

`references.md` lists videos (LangGraph4j live discussion with Johannes Rabauer), projects using LangGraph4j (agentic-cicd-orchestrator, hiring workflow, OpenHuskyAgent, spring-ai-alibaba graph core, ACP bridge, deep researcher, research4j, banking assistant, java-async-generator, AIDEEPIN, dynamo multi-agent starter, langchain4j-langfuse), articles (agentic harness, State-Management/Hooks/Adapter series, 5 Practical Steps, hiring workflow, Spring AI recipe, skill-based sub-agents, Studio/approval/handoff/generator pieces, JDConf 2025 talk), useful links (Shypd, DeepWiki, Content7, olud.ai), and the Red Hat Applied AI e-book (22-src.md:1688-1741).

## Studio docs
Studio is a specialized agent IDE for visualizing, interacting with, and debugging a running LangGraph4j workflow (22-src.md:1746-1750). Features (22-src.md:1754-1760): multi-graph support, diagram display, workflow runs, current-step highlight, per-step state data, edit-state-and-resume, interruption management. Server model: one server hosts multiple `StateGraph` instances; browser↔server uses HTTP with HTTP-streamed results (22-src.md:1764-1766). `LangGraphStudioServer` is the SDK interface; `Instance` (via `Instance.Builder`) configures `title`, `graph`, `compileConfig` (a `CheckpointSaver` is required), and `input arguments` (string/image fields) (22-src.md:1768-1781). `GraphInitServlet` registers on `/init`, handles `GET /init?instance=<id>`, returns title, Mermaid diagram, input args, and thread list (22-src.md:1783-1793). `GraphStreamServlet` registers on `/stream/*`, handles `POST /stream/<instance_id>` with a JSON input body, uses `jakarta.servlet.AsyncContext`, calls `compiledGraph.streamSnapshots(...)`, streams each `NodeOutput` as a server-sent event, and supports resume/human-in-the-loop (22-src.md:1795-1806). Open via `http://localhost:<port>/?instance=<instance_id>` (22-src.md:1808-1816). Jetty wiring verbatim in essence (22-src.md:1836-1861):

```java
var instance = LangGraphStudioServer.Instance.builder()
        .title("LangGraph4j Studio")
        .addInputStringArg("input")
        .graph(workflow)
        .compileConfig(CompileConfig.builder()
                .checkpointSaver(saver)
                .build())
        .build();
LangGraphStudioServer4Jetty.builder()
        .port(8080)
        .instance("default", instance)
        .build()
        .start()
        .join();
```

Spring Boot wiring uses `langgraph4j-studio-springboot` plus a `LangGraphStudioConfig` subclass returning `Map.of("default", instance)` from `instanceMap()` and a standard `@SpringBootApplication` (22-src.md:1863-1911).

## Release notes (whats-new v1.9, truncated)
Streaming engine refactor to `AsyncGeneratorFlow` from async-generator 5.0 (closer to Reactive Streams; path to Reactor Flow 2.0) plus custom node-output events; `stream()` iteration stays source-compatible but streaming-generator subclasses, `BlockingQueue` suppliers, and `AsyncGenerator.WithResult` dependents must migrate (22-src.md:1922-1941). Release-thread-by-default: completed runs with a saver auto-release the thread (archives/tags per saver); not released on interruption (HITL) or exception (caller chooses via `saver.releaseThread(config)`); post-completion `updateState` + re-invoke needs `CompileConfig.builder().releaseThread(false)` (22-src.md:1943-2005). Checkpoint upgrades: experimental `BaseCheckpointSaver.Tag` versioning (`threadId()`, `version()`, `checkpoints()`, `lastCheckpoint()`; `tag(config, version)`, `lastTag(config)`; `MemorySaver`/`FileSystemSaver` retain released runs as numbered tags), subgraph-saver registration (`putSubGraphSaver`, `listSubGraphSaver`, cascaded release), explicit `registerInterruption`/`releaseCheckpointsOnError` hooks aligned across in-memory/file-system/Redis/Postgres/Oracle/MySQL/CockroachDB/DynamoDB/Hazelcast savers, plus `SQLiteSaverV2` and `PostgresSaverV2` alongside V1 schemas (22-src.md:2008-2079). Execution API: `GraphInput` (`args(...)`, `resume()`, `resume(map)`, `noArgs()`) replaces null-map resume; Map-based `stream`/`streamSnapshots`/`invoke` overloads deprecated; `RunnableConfig.empty()` for id-less runs (22-src.md:2081-2112). Diagnostics: `GraphRunnerException.config()`/`nodeId()`, `RunnableConfig.nodePath()` replacing partial `graphPath()`; new `GraphInterruptException` for intentional in-node stops (22-src.md:2114-2128). State handling: opt-out cloning via `RunnableConfig.builder().disableCloneState()` (`isCloneStateDisabled()`; emitted state may alias later mutations; avoids serialization requirements during early development) and `StateSerializer.declareTransientAttributes(...)` (in-memory-only, same-process restore; `GsonStateSerializer` deprecated for removal) (22-src.md:2130-2169). Skills/agent changes and Spring AI sub-agent types (`SubAgent`, `CustomSubAgent`, `SkilledReactSubAgent`, `SkillResource`; `AgentEx.ToolBehaviour`) are noted but the chunk truncates this file (22-src.md:2172-2202).

Truncated files in this chunk (content after the noted point was not provided, so details beyond the visible lines are not claimed): `src/site/mkdocs/core/core-library.md` (22-src.md:399 notes 29457 more characters), `src/site/mkdocs/getting-started.md` (22-src.md:1597 notes 7718 more characters), `src/site/mkdocs/whats-new-v1.9.md` (22-src.md:2202 notes 4166 more characters).
**Covers:** shared `src` sources and site/docs inputs grounded in `chunks/22-src.md:1-2203` — `src/site/mkdocs/builder/index.md`, `core/cancellation.md`, `core/core-library.md`, `core/emit-custom-output.md`, `core/hooks.md`, `core/parallel-branch.md`, `core/streaming.md`, `core/subgraph.md`, `features.md`, `getting-started.md`, `index.md`, `references.md`, `studio/index.md`, `whats-new-v1.9.md`
