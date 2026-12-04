# Technical Analysis: langgraph4j/langgraph4j

**Repository:** https://github.com/langgraph4j/langgraph4j
**Version analyzed:** 1.9.3
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: Java applications that orchestrate LLMs, tools, and human approvals as stateful, resumable workflows. Python LangGraph solves this with cyclical graphs, checkpointed state, and interrupts; Java lacked an equivalent runtime, forcing ad-hoc chains without shared state, cycle support, or persistence across restarts.

What the repo does: `langgraph4j` ports the LangGraph execution model to Java 17+ (`langgraph4j-core`) as `StateGraph<S extends AgentState>` compiled to an immutable `CompiledGraph<S>` with normal, conditional, and parallel edges, channel-reduced shared state, hooks, subgraphs, streaming, and pluggable `CheckpointSaver` backends (01-overview.md:85-143). Around the core it ships framework adapters (`langchain4j/`, `spring-ai/`), eight JDBC/NoSQL checkpoint savers, AG-UI SSE bridging for CopilotKit, OpenTelemetry hooks, a JSON DSL exporter, an embeddable Studio debugger (Jetty/Quarkus/Spring Boot), a Javelit data-app bridge, BOM version alignment, and notebook/test how-tos (01-overview.md:149-180).

Primary user: Java backend/AI engineer building multi-agent, tool-calling, human-in-the-loop systems on LangChain4j or Spring AI who needs explicit control flow, persistence, and visual debugging rather than an opaque agent loop.

## 2. High-Level Architecture

```
User Input (GraphInput.args / resume / noArgs)
  │
  ▼
StateGraph<S extends AgentState> ── addNode / addEdge / addConditionalEdges ──► compile(CompileConfig)
  │                                                                                  │
  ▼                                                                                  ▼
AgentState + Channels (reducers)                                              CompiledGraph<S> ──► invoke / stream / streamSnapshots
  │                                                                                  │
  │                        ┌─── NodeAction / AsyncNodeActionWithConfig (LLM, tool, logic) ──┐
  │                        │                                                               │
  └─► CheckpointSaver ◄────┴─── EdgeAction / AsyncCommandAction (Command → gotoNode) ──────┘
         │
         ▼
  Persistent state (Memory / FileSystem / JDBC / Redis / Hazelcast / DynamoDB)
```

Data-flow narrative:

1. Definition: caller creates `StateGraph<>(SCHEMA, factory)` and registers nodes (`NodeAction`/`AsyncNodeActionWithConfig`) and edges (`addEdge`, `addConditionalEdges`, `addConditionalEntryPoint`); `START="__START__"` / `END="__END__"` are fixed sentinels (01-overview.md:85-119; 11-langgraph4j-core.md:60-80).
2. Compilation: `compile()` / `compile(CompileConfig)` validates structure (orphaned nodes, interrupt ids) and materializes node factories, folding multi-target fan-out into `ParallelNode` (11-langgraph4j-core.md:82-92). `CompileConfig` carries `checkpointSaver`, `interruptsBefore/After`, `releaseThread=true`, `recursionLimit=25` (11-langgraph4j-core.md:30-56).
3. Execution: `invoke` / `stream` / `streamSnapshots` iterate nodes, threading `RunnableConfig` (`threadId`, `checkPointId`, `streamMode`, reserved `LG4j_*` keys) and merging each node's `Map<String,Object>` update via per-key `Channel` reducers (11-langgraph4j-core.md:96-137).
4. Branching/extensions: conditional edges return the next node name via `EdgeAction`; `Command(gotoNode, update)` supports dynamic jumps; `NodeHook`/`EdgeHook` (`BeforeCall`/`AfterCall`/`WrapCall`) and `RetryPolicy` wrap evaluation; subgraphs attach as compiled graph, node action, or merged state graph (22-src.md:161-248).
5. Observation/output: `stream()` yields `NodeOutput` per step plus custom `NodeOutput` subclasses via `config.customDispatcher()`; diagram reducers emit PlantUML/Mermaid/JSON-DSL; OpenTelemetry hooks emit `evaluateNode`/`evaluateEdge` spans (22-src.md:132-160; 16-langgraph4j-opentelemetry.md:62-118).
6. Persistence: every checkpoint (`Checkpoint(id, state, nodeId, nextNodeId)`) is written through `BaseCheckpointSaver.put/list/get/release`; release archives or deletes the thread. Persistent state lives outside the JVM in the configured saver: in-memory `MemorySaver` maps, `thread-*.saver` files (`FileSystemSaver`), JDBC tables (`LG4JThread`/`LG4JCheckpoint` plus `LG4JThreadTag` in V2 savers), Redis hashes/sorted-sets via Redisson, Hazelcast `IMap`/`CPMap` entries keyed by `threadId`, or DynamoDB single-table items (`CHECKPOINT_*`/`CHUNK_*`/`RELEASED_*`) with optional S3 offload above 350 KiB (11-langgraph4j-core.md:141-160; 18-langgraph4j-postgres-saver.md:248-264; 19-langgraph4j-redis-saver.md:180-236; 14-langgraph4j-hazelcast-saver.md:14-73; 13-langgraph4j-dynamodb-saver.md:40-103).

## 3. StateGraph — The Core Abstraction

Representation: `StateGraph<S extends AgentState>` is the mutable definition object parameterized by shared state; `AgentState` wraps a `Map<String,Object>` plus a schema `Map<String, Channel<?>>`; `CompiledGraph<S>` is the immutable, runnable product of `compile()` (01-overview.md:62-107; 11-langgraph4j-core.md:59-92).

Named kinds/types with file:line:

- `StateGraph<S>` — definition; constructors take `(channels, StateSerializer | AgentStateFactory)` (11-langgraph4j-core.md:70).
- `AgentState` — shared state; `value(key)`, `MARK_FOR_RESET` / `MARK_FOR_REMOVAL` honored before reducers (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/state/AgentState.java:137`; 11-langgraph4j-core.md:96-108).
- `Channel` / `AppenderChannel` / `Channels` / `MessagesState` — `Channel.update(key, old, new)`; `Channels.appender(ArrayList::new)` backs `MessagesState.SCHEMA` (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/state/Channel.java:16`; 11-langgraph4j-core.md:96-108).
- `CompiledGraph<S>` — runner; `getStateHistory` / `getState` / `updateState` (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/CompiledGraph.java:191`; 11-langgraph4j-core.md:82-92).
- `Command(gotoNode, update)` — dynamic jump plus state update (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/action/Command.java:3282`; 11-langgraph4j-core.md:110-122).
- `Checkpoint(id, state, nodeId, nextNodeId)` + `BaseCheckpointSaver` / `AbstractCheckpointSaver` / `MemorySaver` / `FileSystemSaver` (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/checkpoint/BaseCheckpointSaver.java:4884`; 11-langgraph4j-core.md:141-160).
- `RunnableConfig` + `GraphInput(GraphArgs, GraphResume)` + `NodeOutput` / `GraphResult` / `StreamMode(VALUES, SNAPSHOTS)` (11-langgraph4j-core.md:124-139).
- `NodeHook` / `EdgeHook` (`BeforeCall`, `AfterCall`, `WrapCall`) + `RetryPolicy` (11-langgraph4j-core.md:167-170; 22-src.md:161-218).
- `GraphDefinition` sealed `permits StateGraph, CompiledGraph` with `START`/`END` constants (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/GraphDefinition.java:23`; 11-langgraph4j-core.md:59-68).

Key queries (verbatim snippet):

```java
StateGraph<S extends AgentState>
```

(01-overview.md:65-67). Node contract: receives current `AgentState`, performs computation, returns `Map<String,Object>` updates applied per schema reducers, sync or `CompletableFuture` (01-overview.md:78-84). Compilation: `compile() // -> CompiledGraph<S extends AgentState>` with orphan validation (01-overview.md:103-107). Persistence wiring: `CompileConfig.builder().checkpointSaver(...)` (01-overview.md:120-122).

## 4. LLM / External Service Integration

Core engine calls no LLM/API: `langgraph4j-core` executes caller-supplied `NodeAction`s and serializes state; all model/network calls live in adapters, how-tos, and test/demo apps.

Providers (via adapters):

- LangChain4j (`langchain4j-core` + `langchain4j-agent`): `ChatModel` / `StreamingChatModel` with `CallModel`, `StreamingChatGenerator`, `LC4jToolService`, Jackson and object-stream serializers; test matrix covers OpenAI, Azure OpenAI, Gemini (sync + streaming), GitHub Models, Ollama (08-langchain4j.md:4-21, 08-langchain4j.md:133-150).
- Spring AI (`spring-ai-core` + `spring-ai-agent`): `ChatModel` via `DefaultChatService` / `CallModelAction` / `ExecuteToolsAction`, `StreamingChatGenerator` over `Flux<ChatResponse>`, `SpringAIToolService`, `SpringAIJacksonStateSerializer`; test models Ollama `qwen2.5:7b`, OpenAI, Gemini, GitHub Models (21-spring-ai.md:14-23, 21-spring-ai.md:95-137).
- AG-UI reference agents: `AiModel.OLLAMA.chatModel("qwen3.5")` behind `AgentExecutorEx` with `MemorySaver` (05-ag-ui.md:145-152).
- How-to RAG/web: `OpenAiChatModel` (`gpt-3.5-turbo-0125`, `gpt-4o-mini`, `gpt-5.4-mini`), `OpenAiEmbeddingModel` (`text-embedding-3-small`), Tavily `WebSearchContentRetriever`, MCP via `langchain4j-mcp`, Ollama `qwen2.5-coder:latest` at `http://localhost:11434` (06-how-tos.md:104-156, 06-how-tos.md:236-242).
- Javelit picker: Ollama listing at `http://localhost:11434/` plus cloud OpenAI/GitHub (`gpt-4o-mini`), Vertex (`gemini-2.5-pro`) (07-javelit.md:233-241).

Required vs optional calls:

| Call | Required? | Notes |
|---|---|---|
| Node `AsyncNodeAction` body (LLM `chat`/`stream`, tool `execute`, custom logic) | Required per node | Core only orchestrates; adapter `CallModel` throws `IllegalArgumentException("no input provided!")` on empty input (08-langchain4j.md:78-92) |
| Embedding/retrieval ingest + `retrieve` tool | Optional | Only RAG how-tos; `EmbeddingStoreIngestor.ingest` then `EmbeddingStoreContentRetriever(maxResults 3)` (06-how-tos.md:130-156) |
| Tavily web search / MCP tool execution | Optional | Corrective-RAG fallback and `agentexecutor-mcp` variants (06-how-tos.md:158-163) |
| OTLP export to Jaeger/Collector/Loki | Optional | Tracing hooks degrade to noop without configured exporter (16-langgraph4j-opentelemetry.md:13-32) |

Env vars and config:

| Variable | Purpose |
|---|---|
| `OPENAI_API_KEY` | OpenAI chat/embeddings; template in `.env.sample:1-2` (24-top-level-files.md:14-20; 06-how-tos.md:128-156) |
| `TAVILY_API_KEY` | Tavily web search; template in `.env.sample:1-2` (24-top-level-files.md:14-20) |
| `GITHUB_MODELS_TOKEN` | GitHub Models cloud path in `AiModel`/picker (05-ag-ui.md:152; 07-javelit.md:241) |
| `GOOGLE_CLOUD_PROJECT` / `GOOGLE_CLOUD_LOCATION` | Vertex Gemini path in picker (07-javelit.md:241) |
| `HZ_LICENSEKEY` / `hazelcast.enterprise.license.key` | Enterprise Hazelcast `*ITest` gate (14-langgraph4j-hazelcast-saver.md:212-220) |
| `MYSQL_JDBC_URL` / `MYSQL_JDBC_USER` / `MYSQL_JDBC_PASSWORD`, `ORACLE_JDBC_URL` / `ORACLE_JDBC_USER` / `ORACLE_JDBC_PASSWORD` | Reuse external DB instead of Testcontainers (15-langgraph4j-mysql-saver.md:260; 17-langgraph4j-oracle-saver.md:268-270) |
| `AGENT_URL` (`http://localhost:8123`), `HTTP_URL` (`http://localhost:8081/sse`) | CopilotKit starter backend addresses (05-ag-ui.md:154-166) |

## 5. Compile-and-Run — The Main Pipeline

Step by step (every function with file:line from wiki evidence):

1. `StateGraph.<init>(channels, serializer|factory)` — create definition with state schema; defaults to `ObjectStreamStateSerializer` (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/StateGraph.java:2703`; 11-langgraph4j-core.md:70).
2. `StateGraph.addNode(id, actionFactory|AsyncNodeAction|AsyncNodeActionWithConfig|AsyncCommandAction|subGraph)` — register work units; rejects `__END__`, throws on duplicates (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/StateGraph.java:211`; 11-langgraph4j-core.md:70-80).
3. `StateGraph.addEdge(source, dest)` / `addConditionalEdges(...)` / `addConditionalEntryPoint(...)` — wire unconditional and `EdgeAction`-routed transitions (`01-overview.md:117-119`; 01-overview.md:86-100).
4. `StateGraph.addWrapCallNodeHook([nodeId,] hook)` / `addBeforeCallNodeHook` / `addAfterCallNodeHook` (and edge counterparts) — attach observability/retry; Before/After LIFO, Wrap FIFO (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/StateGraph.java:2765`; 22-src.md:202-218).
5. `StateGraph.compile()` / `compile(CompileConfig)` — validate (missing entry/finish, orphan, parallel-branch, interruption ids) and build `CompiledGraph` (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/CompiledGraph.java:473`; 11-langgraph4j-core.md:82-92).
6. `CompileConfig.builder().checkpointSaver(...).recursionLimit(...).interruptBefore(...).build()` — set persistence, step cap (default 25), HITL pauses (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/CompileConfig.java:150`; 11-langgraph4j-core.md:30-56).
7. `CompiledGraph.stream(input, RunnableConfig)` / `streamSnapshots` / `invoke` / `invokeFinal` — run; `GraphInput.args/resume/noArgs` selects fresh vs resumed input (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/GraphInput.java:1259`; 22-src.md:101-114).
8. `AgentState.updateState(state, partial, channels)` — merge each node map via reducers; `MARK_FOR_RESET`/`MARK_FOR_REMOVAL` processed first (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/state/AgentState.java:8989`; 11-langgraph4j-core.md:96-108).
9. `BaseCheckpointSaver.put/get/list/release/releaseOnError/registerInterruption/tag` — persist `Checkpoint` per `threadId`, handle interrupts and versioned tags (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/checkpoint/BaseCheckpointSaver.java:4884`; 11-langgraph4j-core.md:141-160).
10. `CompiledGraph.getState/updateState/getStateHistory` — inspect and time-travel: copy checkpoint, merge, resolve `nextNodeId`, set `checkPointId`/`nextNode` (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/CompiledGraph.java:191`; 11-langgraph4j-core.md:82-92).
11. `GraphDefinition.getGraph(Type, title, printConditionalEdges)` / `reduce(new JsonDslGenerator<>())` — render PlantUML/Mermaid or JSON DSL for Studio/visualizer (`langgraph4j-core/src/main/java/org/bsc/langgraph4j/GraphDefinition.java:1206`; 12-langgraph4j-dsl.md:116-129).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `langgraph4j-core/src/main/java/org/bsc/langgraph4j/StateGraph.java` | definition, node/edge/hooks API | Mutable graph definition, validation errors, hook registration |
| `langgraph4j-core/src/main/java/org/bsc/langgraph4j/CompiledGraph.java` | runner, history/state API | Immutable executable, interrupt processing, `updateState`, stream/invoke |
| `langgraph4j-core/src/main/java/org/bsc/langgraph4j/state/AgentState.java` | state merge | Shared map state, reducer dispatch, reset/removal markers |
| `langgraph4j-core/src/main/java/org/bsc/langgraph4j/CompileConfig.java` | compile options | Saver, interrupts, recursion limit, releaseThread, graphId builder |
| `langgraph4j-core/src/main/java/org/bsc/langgraph4j/RunnableConfig.java` | runtime config | threadId/checkpoint/streamMode/metadata keys, parallel executors |
| `langgraph4j-core/src/main/java/org/bsc/langgraph4j/checkpoint/BaseCheckpointSaver.java` | saver contract | list/get/put/release/tag/interruption interface plus `Tag` |
| `langgraph4j-core/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java` | DSL export | `StateGraph` to JSON DSL (`type`/`version`/`nodes`/`edges`/`subgraphs`) |
| `langchain4j/langchain4j-agent/src/main/java/org/bsc/langgraph4j/agentexecutor/AgentExecutor.java` | ReAct executor | `agent→action` loop, `State` schema, builder validation, tool routing |
| `spring-ai/spring-ai-agent/src/main/java/org/bsc/langgraph4j/spring/ai/agentexecutor/AgentExecutorEx.java` | Spring dispatcher executor | Per-tool nodes, approvals, `next_action` routing |
| `langgraph4j-opentelemetry/src/main/java/org/bsc/langgraph4j/otel/OTELWrapCallTraceHook.java` | tracing hook | `evaluateNode`/`evaluateEdge` spans with state/config attributes |
| `studio/base/src/main/java/.../LangGraphStudioServer.java` | Studio backend | `Instance` records, `GraphInitServlet`/`GraphStreamServlet` contracts |
| `ag-ui/langgraph4j-ag-ui-sdk/src/main/java/org/bsc/langgraph4j/agui/sdk/AGUIAgentBase.java` | AG-UI bridge | `CompiledGraph` to `Flow.Publisher<Event>` translation |
| `langgraph4j-bom/pom.xml` | version catalog | `dependencyManagement` pinning all modules to `${project.version}` |
| `.github/workflows/deploy.yaml` + `deploy-snapshot.yaml` | release automation | Maven Central publish, GPG, snapshot gating, javelit JDK-22 job |
| `mkdocs.yml` + `site-run.sh` | docs site | Material/Mike versioned site staging and serve |

## 7. Dependencies

Required (compile) first, exact constraint strings from wiki:

| Package | Version constraint | Purpose |
|---|---|---|
| `org.bsc.async:async-generator` | `5.0.0` | `AsyncGenerator` streams for `stream()`/dispatcher (`langgraph4j-core/pom.xml:44`) |
| `org.jspecify:jspecify` | managed (parent BOM) | `@Nullable` annotations |
| `org.slf4j:slf4j-api` | managed | `LG4JLoggable` logging |
| `com.google.code.gson:gson` | `2.10.1`, provided | `GsonStateSerializer` |
| `com.fasterxml.jackson.core:jackson-databind` | `2.21.1`, provided (core); `2.21.4` (ag-ui-json); `2.18.2` (mysql saver) | JSON state/event serialization |
| `org.postgresql:postgresql` | `42.7.7` | PgJDBC for Postgres and CockroachDB savers |
| `com.mysql:mysql-connector-j` | `9.2.0` | MySQL saver JDBC driver |
| `org.xerial:sqlite-jdbc` | `3.53.2.0` | SQLite saver JDBC driver |
| `org.redisson:redisson` | `3.22.0` | Redis saver client/batches |
| `com.hazelcast:hazelcast` / `hazelcast-enterprise` | `5.7.0`, provided | Hazelcast saver `IMap` (CE) / `CPMap` (Enterprise) |
| `software.amazon.awssdk:dynamodb` + `url-connection-client` | `2.27.21` | DynamoDB saver client |
| `software.amazon.awssdk:s3` | `2.27.21`, optional | DynamoDB large-payload S3 offload |
| `com.oracle.database.jdbc:ojdbc11` | `23.9.0.25.07` | Oracle saver JDBC driver |
| `dev.langchain4j:langchain4j` / `langchain4j-bom` | `${langchain4j.version}` | Chat models, tools, embeddings |
| `org.springframework.ai:spring-ai-bom` (via `commons`, `model`, `client-chat`) | Spring AI BOM | Spring `ChatModel`/`ToolCallback` integration |
| `io.opentelemetry:opentelemetry-sdk` (+ autoconfigure `1.55.0`, exporter-otlp) | via `opentelemetry-instrumentation-bom:2.21.0` | Tracing/metrics/logs |
| `com.ag-ui.community:java-server` / `java-core` | `0.1.1` (SDK), `0.0.59` overrides (copilot-app) | AG-UI protocol types |
| `io.javelit:javelit` | `0.89.0` | Javelit data-app framework (JDK 21+) |
| `net.sourceforge.plantuml:plantuml-mit` | `1.2025.10` (javelit), `1.2025.3` (how-to notebook) | Graph-to-PNG rendering |
| `io.github.ollama4j:ollama4j` | `1.1.6` | Local Ollama model listing in picker |
| `jakarta.servlet-api` | `6.1.0`, provided | Studio servlet backend |
| `org.springframework.boot:spring-boot-starter-web` | `3.4.2` | DSL visualizer / Studio Spring Boot binding |

Test/build only: JUnit 5 (`junit-jupiter`, params, vintage), `slf4j-jdk14`, Testcontainers (`cockroachdb`/`postgresql`/`mysql`/`dynamodb-local`/`minio`/`oracle-free` at `1.21.3` BOM), `spring-boot-starter-test`, `maven-deploy-plugin` skip in how-tos, `flatten-maven-plugin` (`ossrh`), Maven wrapper `3.3.2` with Maven `4.0.0-rc-3`, `.mvn/maven.config` `--threads=1C`.

## 8. CLI / Usage Surface

No standalone CLI binary; surface is Java API + servers + build/docs commands.

Entry points:

| Entry | Invocation | Effect |
|---|---|---|
| `StateGraph` Java API | `new StateGraph<>(SCHEMA, factory).addNode(...).addEdge(...).compile()` then `invoke/stream` | Define and run a graph (01-overview.md:62-107) |
| `AgentExecutor` (LangChain4j/Spring) | `AgentExecutor.graphBuilder().chatModel(m).toolsFromObject(t).build().compile()` | Ready ReAct loop `__START__→agent→{end\|action→agent}` (08-langchain4j.md:22-32; 21-spring-ai.md:118-135) |
| Studio server (Jetty) | `LangGraphStudioServer4Jetty.builder().port(8080).instance("default", instance).build().start().join()` | Serve debugger at `http://localhost:<port>/?instance=<id>` (22-src.md:262-277) |
| Studio server (Spring Boot) | Subclass `LangGraphStudioConfig.instanceMap()` + `@SpringBootApplication` | Same servlets on `/init`, `/stream/*` (22-src.md:279) |
| AG-UI SSE endpoint | `POST /sse/{agentId}` (`AGUISSEController`) | Stream AG-UI events as SSE `name:"event"` (05-ag-ui.md:129-143) |
| DSL visualizer demo | `mvn -pl langgraph4j-dsl test-compile ...spring-boot:run -Dmain-class=...LangGraphDslVisualizerApplication` → `http://localhost:8080/index.html` | Serve `/api/graph` + React Flow view (12-langgraph4j-dsl.md:164-170) |
| Visual builder | `docker run -p 3000:3000 bsorrentino/langgraph4j-builder:1.9.3` → `http://localhost:3000` | Canvas scaffolding + Java codegen (22-src.md:38-55) |
| How-to notebooks | `rapaio-jupyter-kernel` + `jupyter nbconvert --to markdown $NB --output-dir=src/site/markdown` | Author/convert Java notebook demos (06-how-tos.md:14-36) |
| Build/test | `./mvnw -q -DskipTests install`; `./mvnw -q test`; `./mvnw -q -pl <module> -am test` | Standard loop per `AGENT.md:17-19` (24-top-level-files.md:50-56) |

Env-var table: see Section 4 (`OPENAI_API_KEY`, `TAVILY_API_KEY`, `GITHUB_MODELS_TOKEN`, `GOOGLE_CLOUD_PROJECT/LOCATION`, `HZ_LICENSEKEY`, `MYSQL_/ORACLE_JDBC_*`, `AGENT_URL`/`HTTP_URL`).

Config tables:

| `CompileConfig` field | Default | Meaning |
|---|---|---|
| `checkpointSaver` | `null` (Studio `Instance.build` defaults to `MemorySaver`) | Persistence backend |
| `recursionLimit` | `25` | Max steps; per-run override via `RunnableConfig` |
| `interruptsBefore/After` | `Set.of()` | HITL pause node sets |
| `interruptBeforeEdge` | `false` | Pause after node before conditional edges |
| `releaseThread` | `true` (core) | Auto-release on completion; not on interrupt/error |

| `RunnableConfig` method | Meaning |
|---|---|
| `threadId(String)` | Checkpoint thread; `$default` when absent |
| `checkPointId(String)` | Resume from specific checkpoint |
| `streamMode(VALUES\|SNAPSHOTS)` | Per-update vs snapshot streaming |
| `addParallelNodeExecutor(nodeId, executor)` | Required for real fork-join concurrency |
| `disableCloneState()` | Alias-risk opt-out of state cloning |

| Saver `CreateOption` | Meaning |
|---|---|
| `CREATE_NONE` | Reuse existing schema, no DDL |
| `CREATE_IF_NOT_EXISTS` | Default; create versioned tables when absent |
| `CREATE_OR_REPLACE` | Drop + recreate; deletes saver data |

## 9. Extensibility Points

| Extension | Where to extend |
|---|---|
| New node behavior | Implement `NodeAction<S>` / `AsyncNodeAction<S>` / `AsyncNodeActionWithConfig<S>` and register via `StateGraph.addNode(id, action)` (01-overview.md:78-84; 11-langgraph4j-core.md:70-80) |
| New routing rule | Implement `EdgeAction<S>` / `AsyncEdgeAction<S>` / `AsyncCommandAction<S>` returning node name or `Command`; wire via `addConditionalEdges` (01-overview.md:86-100; 11-langgraph4j-core.md:110-122) |
| New state channel | Implement `Channel.Reducer<T>` / extend `AppenderChannel<T>`; declare in schema map alongside `AgentState` (01-overview.md:70-76; 11-langgraph4j-core.md:96-108) |
| New checkpoint backend | Extend `AbstractCheckpointSaver` (implement `loadCheckpoints/insertedCheckpoint/updatedCheckpoint/release*`) or `BaseCheckpointSaver` directly; wire via `CompileConfig.checkpointSaver` (11-langgraph4j-core.md:141-160) |
| New state codec | Implement `StateSerializer` (`writeDataAsString`/`readDataFromString`/`cloneObject`/`declareTransientAttributes`); register in saver builder `stateSerializer(...)` (11-langgraph4j-core.md:172-176) |
| Cross-cutting concern (logging, tracing, retry) | Implement `NodeHook.WrapCall/BeforeCall/AfterCall` and `EdgeHook.*`; register globally or per-id via `StateGraph.add*Hook`; parent-span hook last (LIFO) (22-src.md:161-218; 16-langgraph4j-opentelemetry.md:153-161) |
| Tool-calling agent on new model stack | Reuse `Agent.Builder`/`AgentEx` core plus `CallModel`/`ExecuteToolsAction` pattern; see `langchain4j-agent` and `spring-ai-agent` executors (08-langchain4j.md:22-109; 21-spring-ai.md:95-109) |
| Skill-gated knowledge | Implement `ToolSkillResolver` (e.g. extend `MapToolSkillResolver.bind`) and configure `SkillInjector` (`resolver`, `skillsFromClassPath/Path`, `unloadAfterCallModel`) (08-langchain4j.md:95-130) |
| AG-UI event shaping | Extend `AGUIAgentBase` (`newGraph()`, `graphInput()`), emit via `AGUINodeOutput.builder()` or `AGUIHook.stepEvents()` WrapCall (05-ag-ui.md:25-79) |
| Studio input type | Add `ArgumentMetadata(type STRING|IMAGE, converter)` via `Instance.Builder.addInputStringArg/addInputImageArg` (23-studio.md:87-99) |
| Diagram/export format | Implement `GraphDefinition.Reducer<State,Output>` (cf. `JsonDslGenerator`, `MermaidGenerator`, `PlantUMLGenerator`) and call `graph.reduce(reducer)` (11-langgraph4j-core.md:162-165; 12-langgraph4j-dsl.md:13-45) |
| Redis key layout | Implement `KeyNamingStrategy` (five methods) and pass via `RedisSaver.builder().keyNamingStrategy(...)` (19-langgraph4j-redis-saver.md:129-177) |

## 10. Limitations and Gotchas

- **V1 vs V2 saver schemas are not compatible — plan an explicit migration.** `MysqlSaver`/`OracleSaver`/`PostgresSaver`/`SQLiteSaver` use `LANGRAPH4J_*` or UUID-thread tables while `*SaverV2` uses `LG4JThread`/`LG4JThreadTag`/`LG4JCheckpoint` with different keys and release semantics; V1 `tag()` returns `Optional.empty()` and `registerInterruption` is a no-op (15-langgraph4j-mysql-saver.md:5-11; 17-langgraph4j-oracle-saver.md:5-11; 18-langgraph4j-postgres-saver.md:4-11; 20-langgraph4j-sqlite-saver.md:5-11).
- **Parallelism is fork-join only with strict limits.** Only one parallel step is supported, conditional edges are rejected in the parallel section, and without `RunnableConfig.addParallelNodeExecutor(nodeId, executor)` branches run sequentially; multi-step parallelism requires compiled-subgraph branch nodes (06-how-tos.md:196-197; 22-src.md:220-229).
- **Completed runs auto-release the thread by default — re-invoke needs opt-out.** With a saver, 1.9 releases the thread on success (archived/tagged per backend), so post-completion `updateState` + re-invoke requires `CompileConfig.builder().releaseThread(false)`; interrupted/error runs stay unreleased for resume (22-src.md:281-282).
- **Serializer kind must match between write and read.** Hazelcast stores the whole per-thread list as JSON (Jackson serializer) or Base64 binary otherwise and fails decode on mismatch; JDBC savers select the decoder by stored `contentType` and throw `IllegalStateException` when that content type was not registered (14-langgraph4j-hazelcast-saver.md:26-54; 15-langgraph4j-mysql-saver.md:237-251).
- **Hazelcast and Redis writes are per-thread whole-list rewrites.** One map entry holds the full time-ordered checkpoint list, so every append re-serializes/rewrites it (`O(n)` amplification); prune released threads and mind `CPMap` size limits (14-langgraph4j-hazelcast-saver.md:4-12).
- **DynamoDB payloads over 350 KiB require S3.** `StorageStrategy.S3_OFFLOAD_THRESHOLD = 350*1024` routes larger payloads to S3 only when `s3Bucket`/`s3Client` are configured; without it large states stay in DynamoDB chunks near the 400 KiB item limit (13-langgraph4j-dynamodb-saver.md:9-10, 13-langgraph4j-dynamodb-saver.md:169-193).
- **Map-based `stream/invoke` overloads are deprecated — use `GraphInput`.** 1.9 replaces null-map resume with `GraphInput.args/resume/noArgs`; `RunnableConfig.empty()` covers id-less runs (22-src.md:281-282).
- **CI defaults exclude `*ITest`; live tests need credentials/containers.** Surefire excludes `**/*ITest.java` in how-tos, savers, and otel modules; `StubTest` is deterministic while `ITest` needs model keys, Docker/Testcontainers, or `HZ_LICENSEKEY` (06-how-tos.md:12; 14-langgraph4j-hazelcast-saver.md:199-220).

## 11. How It Compares to Alternatives

- **langchain/langgraph (Python):** the reference implementation this repo ports. Python LangGraph has the largest ecosystem (prebuilt agents,505 Studio, checkpoint integrations); langgraph4j trades that breadth for JVM deployment, static typing, and Maven versioning, at the cost of tracking upstream features with a lag (e.g. `releaseThread`-by-default and `Tag` versioning land in 1.9).
- **langchain4j (Java):** provides models, embeddings, vector stores, tools/MCP, and `AiServices` but no first-class cyclical graph runtime; langgraph4j sits above it as the orchestration layer (`langchain4j-core`/`langchain4j-agent` adapters reuse its `ChatModel` and serializers).
- **Spring AI (Java):** Spring-portable `ChatModel`/`ToolCallback`/`ChatClient` abstractions with advisors; langgraph4j's `spring-ai-core`/`spring-ai-agent` adds the missing stateful graph, approval-gated dispatch (`AgentExecutorEx`), sub-agents, and Studio integration for Spring stacks.
- **CopilotKit / AG-UI protocol:** browser-agent UI and event protocol rather than a graph engine; langgraph4j's `ag-ui` modules (`ag-ui-sdk`/`ag-ui-json`/`ag-ui-springboot`) make a `CompiledGraph` speak AG-UI SSE events so CopilotKit frontends can drive it, instead of competing with it.

Positioning: langgraph4j is the JVM graph-orchestration complement to model/tool frameworks (LangChain4j, Spring AI) and UI protocols (AG-UI/CopilotKit) — choose it when Java state, cycles, checkpoints, approvals, and embeddable debugging matter more than Python-ecosystem parity.

## Appendix: Selected Code Snippets

1. Stateful graph definition shape (`01-overview.md:62-67`, lines 62-67):

```java
StateGraph<S extends AgentState>
```

with node contract — receives `AgentState`, returns `Map<String,Object>` updates via reducers, sync or `CompletableFuture` (`01-overview.md:104-109`), and persistence wiring `CompileConfig.builder().checkpointSaver(...)` (`01-overview.md:120-122`).

2. Hook interfaces (`22-src.md:164-200`, lines 164-200):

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

3. Minimal ReAct executor (`08-langchain4j.md:22-32`, lines 23-32):

```java
var agentExecutor = AgentExecutor.graphBuilder()
        .chatModel(chatModel)
        .toolsFromObject(new TestTool())          // @Tool-annotated object
        .tool(toolSpecification, toolExecutor)   // dynamic tool
        .build();
var workflow = agentExecutor.compile();
var state = workflow.stream( Map.of( "messages", UserMessage.from("Run my test!") ) );
```

4. V2 saver quick start plus compile wiring (`18-langgraph4j-postgres-saver.md:48-69`, lines 51-68; `20-langgraph4j-sqlite-saver.md:40-50`, lines 42-48):

```java
var saver = PostgresSaverV2.builder()
        .host("localhost")
        .port(5432)
        .user("postgres")
        .password("postgres")
        .database("lg4j-store")
        .stateSerializer(new ObjectStreamStateSerializer<>(AgentState::new))
        .createTables(true)
        .build();
```

```java
var compileConfig = CompileConfig.builder()
        .checkpointSaver(saver)
        .build();
var workflow = graph.compile(compileConfig);
```
