> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# studio
**In one sentence:** Studio is an embeddable agent IDE — a Java servlet backend plus a Lit/React web frontend — that visualizes a `StateGraph`, runs it, streams per-step state, and supports edit-state-resume and interruption management.
## Key points
- Studio's whole job is visualization, interaction, and debugging of a running LangGraph4j workflow: graph diagram, run, current-step highlight, per-step state, edit-and-resume, interruptions (23-studio.md:9-23).
- The base SDK (`langgraph4j-studio`) hosts one or more `StateGraph` instances as `LangGraphStudioServer.Instance` objects and exposes `GraphInitServlet` (`GET /init`) and `GraphStreamServlet` (`POST /stream/<instance_id>`) with HTTP-streamed `NodeOutput` events (23-studio.md:34-36, 23-studio.md:65-88).
- `Instance.Builder` configures `title`, `graph`, `compileConfig` (a `CheckpointSaver` is required; defaults to `MemorySaver`), and string/image input args with optional converters (23-studio.md:58-63, 23-studio.md:688-809).
- The init payload (`InitGraphData`: `id`, `title`, `diagram`, `args`, `threads`) carries a `JsonDslGenerator` diagram (Mermaid only when `LEGACY_MERMAID_SUPPORT` is true) plus input args and thread entries; the stream payload (`NodeOutputSerializer`) is `[threadId, {checkpoint?, node, subgraphNode?, state, next?}]` (23-studio.md:243-260, 23-studio.md:662-682, 23-studio.md:922-975).
- Three server bindings reuse the same servlets: Jetty (`LangGraphStudioServer4Jetty`, port 8080, `/init` + `/stream/*`, `webapp` resource handler), Quarkus (servlet proxies + Vert.x static handler), Spring Boot (`LangGraphStudioConfig` beans on `/init` and `/stream/*`) (23-studio.md:1815-1953, 23-studio.md:3711-3802, 23-studio.md:4790-4824).
- The `webui` frontend (Lit + React + React Flow + dagre + mermaid, Parcel-built, copied into each backend via `deploy.sh`) provides `lg4j-workbench` / `lg4j-graph` / `lg4j-result` / `lg4j-executor` (+ `lg4j-viewer-executor`) with Submit/Resume/Cancel against `/init` and `/stream/{id}?thread=&resume=&node=&checkpoint=` (23-studio.md:5934-5961, 23-studio.md:6052-6095, 23-studio.md:7003-7064).
- A parallel read-only viewer path (`LG4JEmbedViewerService` on `/viewer/*`) serves a pre-rendered diagram and fans out `dispatchAsync(NodeOutput)` through a `BlockingQueueProcessor`, closing the stream on non-subgraph `END` (23-studio.md:514-547).
---
## Base SDK (`studio/base`)
Maven coordinates verbatim (23-studio.md:99-116):

```xml
<artifactId>langgraph4j-studio</artifactId>
<packaging>jar</packaging>
<name>langgraph4j::studio</name>
<description>an embed playground webapp to run a Langgraph4j workflow in visual way</description>
```

Build/runtime facts (23-studio.md:111-146):

| Item | Value |
|---|---|
| `maven.compiler.source/target` | `17` |
| `jackson.version` | `2.17.2` |
| `langgraph4j-core`, `langgraph4j-dsl` | compile deps, `${project.version}` |
| `jakarta.servlet-api` `6.1.0` | `provided` scope |
| `jackson-databind` | compile dep |
| `jsonschema-generator`, `jackson-module-jsonSchema` | test scope only |

Setup sequence verbatim (23-studio.md:40-46): create `StateGraph` instance(s) → create `LangGraphStudioServer.Instance` per graph → implement `LangGraphStudioServer` → register `GraphInitServlet` and `GraphStreamServlet` → start the servlet engine.

### `ArgumentMetadata`, `InitGraphData`, `ThreadEntry`
`ArgumentMetadata` verbatim (23-studio.md:207-222):

```java
public record ArgumentMetadata(
        String name,
        ArgumentType type,
        boolean required,
        @JsonIgnore Function<Object,Object> converter
) {
    public enum ArgumentType { STRING, IMAGE };
}
```

`name` and `type` are null-checked; the 3-arg constructor passes `converter=null` (23-studio.md:213-219). `InitGraphData` verbatim shape (23-studio.md:243-260):

```java
public record InitGraphData(
        String id,
        String title,
        String diagram,
        List<ArgumentMetadata> args,
        List<ThreadEntry> threads)
```

The 4-arg constructor defaults threads to `List.of(new ThreadEntry("default", List.of()))`; the 3-arg constructor defaults args to `List.of()` (23-studio.md:253-259). `ThreadEntry` is `record ThreadEntry(String id, List<? extends NodeOutput<? extends AgentState>> entries)` (23-studio.md:995).

### Serializers
`InitGraphDataSerializer` writes (23-studio.md:291-311): `id`, `graph` (= diagram), `title`, `args`, then `threads` as an array of `[threadId, [entries...]]` pairs. `NodeOutputSerializer` writes (23-studio.md:926-975):

```
[ threadId, { checkpoint?, node, subgraphNode?, state, next? } ]
```

Details: `threadId` comes from `serializerProvider.getAttribute("threadId")`, default `"default"` (23-studio.md:926-931); `checkpoint` only for `StateSnapshot` with non-null `checkpointId()` (23-studio.md:935-941); `subgraphNode` only for `SubGraphOutput`, resolved via `RunnableConfig.GRAPH_NODE_PATH` + `JsonDslGenerator.nodeIdFromNodePath` (non-legacy path) (23-studio.md:944-964); `state` is `nodeOutput.state().data()` and `next` (`snapshot.nextNodeId()`) only for `StateSnapshot` (23-studio.md:968-972). `LEGACY_MERMAID_SUPPORT = false` gates the old Mermaid-id path (23-studio.md:597, 23-studio.md:948-953).

### `LangGraphStudioServer.Instance`
Record shape verbatim (23-studio.md:624-630):

```java
record Instance( String title,
                 StateGraph<? extends AgentState> graph,
                 CompileConfig compileConfig,
                 List<ArgumentMetadata> args,
                 ObjectMapper objectMapper,
                 Map<PersistentConfig, CacheEntry> cache
)
```

`graph`, `compileConfig`, `args` are null-checked (23-studio.md:631-635). `objectMapperFromGraph` copies the graph's `JacksonStateSerializer.objectMapper()` when present, else creates an `ObjectMapper` with field visibility `ANY`, then registers `NodeOutputSerializer` (23-studio.md:637-653). The public 4-arg constructor adds a `ConcurrentHashMap` cache (23-studio.md:655-660). `toInitGraphData(id)` compiles the graph and reduces it with `new JsonDslGenerator<>()` (or Mermaid when the legacy flag is on); on `GraphStateException` it returns a `flowchart TD error["..."]` diagram (23-studio.md:662-682).

Builder methods (23-studio.md:688-809):

| Method | Exact signature in chunk |
|---|---|
| `title` | `title(String title)` (23-studio.md:701-704) |
| `addInputStringArgs` | `addInputStringArgs(List<ArgumentMetadata> args)` (23-studio.md:706-709) |
| `addInputStringArg` | `addInputStringArg(String name, boolean required, Function<Object,Object> converter)`, plus `(name, required)` and `(name)` overloads defaulting `required=true`, converter `null` (23-studio.md:711-735) |
| `addInputImageArg` | `addInputImageArg(String name, boolean required, Function<Object,Object> converter)`, plus `(name, required)` and `(name)` overloads (23-studio.md:744-763) |
| `compileConfig` | `compileConfig(CompileConfig compileConfig)` (23-studio.md:771-774) |
| `graph` | `<State extends AgentState> Builder graph(StateGraph<State> stateGraph)` (23-studio.md:783-786) |
| `build` | throws if `compileConfig.checkpointSaver()` is empty; defaults to `CompileConfig.builder().checkpointSaver(new MemorySaver()).build()`; defaults title to `"LangGraph Studio"` (23-studio.md:788-808) |

Also present but chunk-truncated past `GraphInitServlet.initGraphDataFromRequest`: `PersistentConfig(sessionId, instanceId, threadId)` (23-studio.md:605-610) and `CacheEntry(compiledGraph, generator)` (23-studio.md:615-622). `GraphInitServlet` holds `Map<String,Instance> instanceMap`, reads `request.getParameter("instance")`, and maps it via `instance.toInitGraphData(instanceId)` (23-studio.md:820-845).

Servlet contract table (from `studio/base/README.md`, 23-studio.md:65-88):

| Servlet | Registration | Endpoint | Behavior |
|---|---|---|---|
| `GraphInitServlet` | `/init` path spec | `GET /init?instance=<instance_id>` | returns title, Mermaid/JSON diagram, input args, thread list (23-studio.md:65-75) |
| `GraphStreamServlet` | `/stream/*` path spec | `POST /stream/<instance_id>` with JSON body | `AsyncContext` async, `compiledGraph.streamSnapshots(...)`, streams each `NodeOutput` as server-sent event, supports resume/human-in-the-loop (23-studio.md:77-88) |

### `LG4JEmbedViewerService` (read-only viewer)
Builder verbatim fields/defaults (23-studio.md:472-512):

```java
private String id = "graph_instance";
private String title;
private String diagram;
private long asyncContextTimeout = 300_000;
id(String) / title(String) / diagram(StateGraph) / asyncContextTimeout(long[, TimeUnit][, Duration]) / build()
```

`diagram(StateGraph)` null-checks and runs `stateGraph.reduce(new JsonDslGenerator<>())` (23-studio.md:488-492). `doGet` returns `objectMapper.writeValueAsString(initGraphData)` as `application/json` (23-studio.md:378-390); `doPost` requires `?thread=` (else `IllegalStateException("Missing thread id!")`), streams `NodeOutput` lines with a 1s sleep via `AsyncGeneratorFlow` on `ForkJoinPool.commonPool()` (23-studio.md:423-468). `registerServlet` binds to `"/viewer/*"` (23-studio.md:535-537); `dispatchAsync` pushes `AsyncGenerator.Data.of(output)` and appends `Data.done()` when `output.isEND()` and not a `SubGraphOutput` (23-studio.md:539-546).

## Jetty binding (`studio/jetty`)
`LangGraphStudioServer4Jetty` builder (23-studio.md:1882-1952): `port(int)` default `8080` (23-studio.md:1883-1896), `instance(String id, Instance)`, `instance(Map.Entry<String,Instance>)` (23-studio.md:1898-1906), `filter(Consumer<ServletContextHandler>)` (23-studio.md:1908-1911). `build()` wires a Jetty `Server` + `ServerConnector(port)`, a `ResourceHandler` serving classloader resource `"webapp"` with `setDirAllowed(true)`, a `ServletContextHandler(SESSIONS)`, `GraphInitServlet` on `/init`, `GraphStreamServlet` on `/stream/*`, then `Handler.Sequence(resourceHandler, context)` (23-studio.md:1920-1952). `start()` runs `server.start()` inside `CompletableFuture.runAsync(..., Runnable::run)` (23-studio.md:1860-1868).

Usage verbatim in essence (23-studio.md:1593-1609):

```java
LangGraphStudioServer4Jetty.builder()
        .port(8080)
        .instance("default", instance)
        .build()
        .start()
        .join();
```

Open at `http://localhost:<port>/?instance=<instance_id>` (23-studio.md:1612-1620). The bundled `webapp/index.html` shell mounts `lg4j-graph` + `lg4j-result` + `lg4j-executor`; `index_viewer.html` uses `node-gap=30` and `lg4j-viewer-executor` (23-studio.md:1956-1976). Test-only helpers: `DotEnvConfig.load()` walks up 3 parents for `.env` into `System.properties` (23-studio.md:2651-2693); `TestTool.execTest` (`@Tool("tool for test AI agent executor")`) (23-studio.md:2708-2721); `CorsFilter` whitelists `http://localhost:1234`, sets `GET, POST, PUT, DELETE, OPTIONS` + `MAX_AGE 1800`, short-circuits `OPTIONS`, wraps others in a `FakeSession("SESSION1")` (23-studio.md:2747-2886).

## Quarkus binding (`studio/quarkus`)
Two proxy servlets delegate to the base servlets (23-studio.md:3711-3780):

```java
@WebServlet(name = "GraphInitServlet", urlPatterns = "/init")       // GraphInitServletProxy (23-studio.md:3724-3732)
@WebServlet(name = "GraphStreamServlet", urlPatterns = "/stream/*", asyncSupported = true) // GraphStreamServletProxy (23-studio.md:3759-3767)
```

`StaticResources.installRoute` serves `webapp/` via Vert.x `StaticHandler` on path `/*` (23-studio.md:3794-3800). `LangGraphFlowServiceImpl` (`@ApplicationScoped`) builds a demo `agent → action` graph with a counting conditional edge (`"next"` once, then `"end"`) and `@Produces Map<String, Instance>` with entry `"sample"` titled `"LangGraph Studio (Sample)"` (23-studio.md:3825-3880). `LangGraphStudioApp` (`@QuarkusMain`) runs `Quarkus.run(args)` (23-studio.md:3883-3898).

## Spring Boot binding (`studio/springboot`)
`LangGraphStudioConfig` (23-studio.md:4790-4823): abstract `instanceMap()` cached in `@PostConstruct init()`; `initServletBean()` registers `GraphInitServlet(instanceMap)` on `/init`; `streamingServletBean()` registers `GraphStreamServlet(instanceMap)` on `/stream/*` with init param `asyncContextTimeout=300000`. Sample subclass pattern verbatim (23-studio.md:4629-4646):

```java
public Map<String, LangGraphStudioServer.Instance> instanceMap() {
    ...
    var instance = LangGraphStudioServer.Instance.builder()
            .title("LangGraph Studio")
            .graph(workflow)
            .build();
    return Map.of("default", instance);
}
```

`LG4JEmbedViewerConfig` exposes `viewerService().registerServlet(...)` as a `ServletRegistrationBean` with `setLoadOnStartup(1)` (23-studio.md:4761-4775). Test config `LG4JStudioConfig` registers `issue241`, `issue216`, `nested_subgraph`, `sample`, `state_subgraph`, `compiled_subgraph` (23-studio.md:5821-5840); `LG4JEmbedViewerSampleConfig` builds the viewer from `SampleGraph.withInterruption()` with id `"lg4j-embed-viewer-sample"` (23-studio.md:5765-5782); `application.yml` sets `cors.allowed-origins: "http://localhost:1234"`, `server.port: 8081`, compression off (23-studio.md:5843-5855).

## Web frontend (`studio/webui`)
Toolchain (23-studio.md:6052-6095): `lit ^3.2.1`, `react 19.2.6`, `@xyflow/react 12.8.5`, `@dagrejs/dagre`, `@microlink/react-json-view`, Parcel `parcel build index.html index_viewer.html --public-url '.'`; `build.sh` clears `.parcel-cache`/`dist` and runs `parcel:build` (23-studio.md:5911-5917); `deploy.sh` copies `dist/*` into `jetty/.../webapp`, `springboot/.../static`, `quarkus/.../webapp` (23-studio.md:5919-5932).

Entry pages (23-studio.md:5934-6050): `index.html` / `index_dev.html` (executor optionally `url="http://localhost:8081"`), `index_viewer.html` / `index_viewer_dev.html` (graph `node-gap="30"`, `lg4j-viewer-executor`). All load `lg4j-image-uploader.js`, `lg4j-node-output.js`, `lg4j-workbench.js`, `lg4j-executor.js`, `lg4j-graph.js`, `lg4j-result.js` and mount:

```html
<lg4j-workbench title="LangGraph4j">
  <lg4j-graph slot="graph"></lg4j-graph>
  <lg4j-result slot="result"></lg4j-result>
  <lg4j-executor slot="executor"></lg4j-executor>
</lg4j-workbench>
```

Protocol (client side, 23-studio.md:6946-7038): `_callInit()` does `GET {contextPath}/init{location.search}`, dispatches `CustomEvent('init', {detail: instance})`, stores `instance.id` and `instance.args`; submit does `POST {contextPath}/stream/{instanceId}?thread={t}&resume=...&node=...&checkpoint=...` with `JSON.stringify(updatedState?.data)`, iterates `streamingResponse()` and dispatches `CustomEvent('result', {detail})`. Buttons rendered verbatim (23-studio.md:5440-5451): `Submit` (primary), `Resume (from <node>)` (secondary, disabled unless `#updatedState` and not executing), `Cancel` (danger). Executor maps `args` metadata: `STRING → <textarea>`, `IMAGE → <lg4j-image-uploader>` (23-studio.md:5438-5439).

Component roles: `lg4j-workbench` routes `init`/`result`/`graph-active`/`thread-updated`/`node-updated`/`state-updated` events between `graph`/`result`/`executor` slots with a spinner and `INTERRUPTED` message (23-studio.md:4308-4345); `lg4j-graph.js` is a React Flow + dagre viewer with session-storage layout key `lg4j-studio.graph-layout.<hash>` and `INTERRUPTED_NODE = '__INTERRUPTED__'` (chunk evidence at 23-studio.md:7338+); `lg4j-graph-mermaid.js` is the legacy Mermaid element (`mermaid.initialize({logLevel:'none', startOnLoad:false, theme:'dark'})`) (23-studio.md:7100-7112); `lg4j-result` keeps `threadMap: Map<thread, Stack>` with tab UI, `graph-active` dispatch on `next ?? node`, and `lg4j-node-output` per entry (23-studio.md:4057-4092); `lg4j-node-output` parses `value` JSON and on edit dispatches `node-updated {node, checkpoint, data: updated_src}` only when `result.checkpoint` exists (chunk evidence around 23-studio.md:7883-8033); `lg4j-image-uploader` exposes `get value(): base64|null` from an `image/*` file input (chunk evidence around 23-studio.md:7744-7883); `types.js` defines `Instance{id,title,graph,args,threads}`, `ResultData{node,next,subgraphNode?,checkpoint?,state,cancelled?}`, `UpdatedState{node,checkpoint,data}`, `GraphState 'start'|'stop'|'interrupted'|'error'` (23-studio.md:8974+); `stack.js` is a LIFO over `items` with `push→unshift`, `pop→shift`, `peek→items[0]` (23-studio.md:8889-8974).

## Samples and test-only prompt assets
`SampleGraph` (test-jar, 23-studio.md:1258-1561) builds `Instance`s: `issue216`, `baseAgent`, `withInterruption` (`interruptAfter("B")`, `interruptBeforeEdge(true)`), `withSubgraph`, `withNestedSubgraphs`, `withConditionalEdge`, `issue241` (`interruptBefore("claudeNode")`), `withStateSubgraph`. Jetty `LG4JStreamingServerTest.main` wires `no_release_thread` / `auto_release_thread` (`releaseThread(true)`) / `with_interruption` (`releaseThread(true) + interruptBefore("action")`) on port 8080 with the CORS filter (23-studio.md:3000-3045). `LG4JStudioApplication` wires `agent_executor` (Ollama `qwen2.5:7b` + `TestTool`) plus `issue216/issue241/nested_subgraph/sample/state_subgraph/compiled_subgraph` on port 8081 (23-studio.md:3072-3115). Prompt templates under `studio/jetty/src/test/resources` cover generic/sequence diagram→PlantUML, diagram-image description JSON, and PlantUML review (23-studio.md:3118-3224).

Truncated in the chunk (content cut at the noted point; not claimed beyond visible lines): `LangGraphStudioServer.java` second half incl. `GraphStreamServlet` body (23-studio.md:874, 11792 chars), `SampleGraph.java` tail (23-studio.md:1561, 3037 chars), bundled `webui.*.js/.map` minified sources and their Quarkus/Spring copies (23-studio.md:1983, 23-studio.md:2193, 23-studio.md:2408, 23-studio.md:2621 and mirrors at 23-studio.md:3927, 23-studio.md:4137, 23-studio.md:4352, 23-studio.md:4565, 23-studio.md:4853, 23-studio.md:5063, 23-studio.md:5278, 23-studio.md:5491), `lg4j-executor.js` tail incl. cancel path (23-studio.md:7073, 5082 chars), `lg4j-graph.js` body (23-studio.md:7741, 30200 chars), `tsconfig.json` tail (23-studio.md:9250, 308 chars).
**Covers:** `studio` grounded in `chunks/23-studio.md` — `studio/README.md`, `studio/base` (SDK, `ArgumentMetadata`, `InitGraphData`, serializers, `LG4JEmbedViewerService`, `LangGraphStudioServer`, tests/`SampleGraph`), `studio/jetty` (server, webapp bundle, tests, prompts, `logging.properties`), `studio/quarkus` (proxies, static resources, sample flow, webapp bundle), `studio/springboot` (configs, static bundle, test apps, `application.yml`), `studio/webui` (entries, `src/*.js`, `package.json`, build/deploy scripts)
