[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# langgraph4j-dsl
**In one sentence:** The `langgraph4j-dsl` module exports a compiled `StateGraph` to a JSON DSL document for visualizers and graph tooling via `JsonDslGenerator` plus a validating JSON Schema.
## Key points
- The module contains utilities for exporting LangGraph4j graphs to a JSON DSL consumed by visualizers and other graph tooling (`langgraph4j-dsl/README.md:3-4`).
- `JsonDslGenerator` is a `GraphDefinition.Reducer` that serializes a compiled `StateGraph` to JSON (`langgraph4j-dsl/README.md:8-9`, `langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:22`).
- Generated documents use top-level shape `{"type":"langgraph4j","version":"1.0","nodes":[],"edges":[],"subgraphs":[]}` with `VERSION = "1.0"` constant (`langgraph4j-dsl/README.md:89-99`, `langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:28`).
- Nodes carry `id`, `type` (`input`/`output`/`default`/`group`), `data.label`, `data.kind` (`start`/`end`/`node`/`parallel`/`subgraph`), plus `parentId` and `extent` when in a subgraph; child ids are prefixed as `tool_executor-call_tool` (`langgraph4j-dsl/README.md:101-120`, `langgraph4j-dsl/src/main/resources/langgraph4j-dsl.schema.json:55-105`).
- Edges carry generated id `e1`, `source`/`target`, `type` (`default`/`conditional`/`parallel`), `label` + `data.condition` for conditional edges, and `data.kind` (`langgraph4j-dsl/README.md:110-117`, `langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:160-180`).
- The schema is packaged as classpath resource `/langgraph4j-dsl.schema.json` and validates document type, version, node/edge kinds, required fields, subgraph parent metadata, and `^e[0-9]+$` edge-id format (`langgraph4j-dsl/README.md:124-131`, `langgraph4j-dsl/src/main/resources/langgraph4j-dsl.schema.json:1-15`).
- Test sources include a Spring Boot sample serving `/api/graph`, `/index.html` (`lg4j-dsl-view`), and `/dsl-view.js` (React Flow visualizer), run with `spring-boot-maven-plugin:3.4.2:run` and `LangGraphDslVisualizerApplication`; module tests run with `mvn -pl langgraph4j-dsl test` and require Java 17+ (`langgraph4j-dsl/README.md:50`, `langgraph4j-dsl/README.md:134-161`).
---
## JsonDslGenerator — `GraphDefinition.Reducer<State, String>`
Exports `StateGraph` definitions to external DSL representations (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/package-info.java:1-10`):

```java
public class JsonDslGenerator<State extends AgentState> implements GraphDefinition.Reducer<State, String> {
```
(`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:22`).

### Entry point — `apply()` + `nodeIdFromNodePath()`
```java
public static String nodeIdFromNodePath(GraphPath nodePath ) {
    return nodePath.stream().collect(Collectors.joining("-"));
}
```
(`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:24-26`).

```java
public String apply(GraphDefinition.Nodes<State> graphNodes, GraphDefinition.Edges<State> graphEdges) {
    nodes.clear();
    edges.clear();
    subgraphs.clear();
    edgeCounter = 0;
    appendGraph(graphNodes, graphEdges, GraphPath.empty(), 0);
    return Json.toJson(Map.of(
        "type", "langgraph4j",
        "version", VERSION,
        "nodes", nodes,
        "edges", edges,
        "subgraphs", subgraphs
    ));
}
```
(`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:36-51`); state held in `List<Map<String,Object>> nodes/edges/subgraphs` plus `int edgeCounter` (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:30-33`).

### Graph walk — `appendGraph()`
```java
private void appendGraph(GraphDefinition.Nodes<State> graphNodes,
                         GraphDefinition.Edges<State> graphEdges,
                         @NonNull GraphPath nodePath,
                         int depth) {
```
(`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:53-56`); it emits `appendSpecialNode(nodePath.append(START), START, "start", "input", depth, 0)` and `appendSpecialNode(nodePath.append(END), END, "end", "output", depth, 1)` (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:59-60`), then iterates `graphNodes.elements` from `index = 2` (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:62-63`).

`SubGraphNode<?>` becomes `appendNode(currentNodeId, node.id(), "subgraph", "group", depth, index++)` + `appendSubgraph(currentNodeId)`, then recurses via `subGraph.reduce((nodes, edges) -> { appendGraph(nodes, edges, currentNodeId, depth + 1); return null; })` (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:66-84`); ordinary nodes use `appendNode(currentNodeId, node.id(), nodeKind(node), "default", depth, index++)` where `nodeKind` returns `node.isParallel() ? "parallel" : "node"` (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:85-87`, `langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:135-137`).

### Nodes — `appendNode()` / `appendSubgraph()`
```java
private void appendNode(GraphPath nodePath, String label, String kind, String type, int depth, int index) {
    var node = new LinkedHashMap<String, Object>();
    node.put("id", nodeIdFromNodePath(nodePath));
    node.put("type", type);
    node.put("data", Map.of("label", label, "kind", kind));
    final var parent = nodePath.parent();
    if (!parent.isEmpty()) {
        node.put("parentId", nodeIdFromNodePath(parent));
        node.put("extent", "parent");
    }
    nodes.add(node);
}
```
(`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:102-123`); wrapper `appendSpecialNode(GraphPath nodePath, String label, String kind, String type, int depth, int index)` just delegates to `appendNode` (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:93-100`).

```java
private void appendSubgraph(GraphPath nodePath) {
    var subgraph = new LinkedHashMap<String, Object>();
    subgraph.put("id", nodeIdFromNodePath(nodePath));
    final var parent = nodePath.parent();
    if (!parent.isEmpty()) {
        subgraph.put("parentId", nodeIdFromNodePath(parent));
    }
    subgraphs.add(subgraph);
}
```
(`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:125-134`).

### Edges — `appendEdges()` / `appendEdge()`
```java
private void appendEdges(StateGraph.Edges<State> graphEdges, GraphPath nodePath) {
```
(`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:139`); parallel edges fan out with `appendEdge(nodePath, edge.sourceId(), target, "parallel", null)` (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:141-145`); direct targets use `"default"` when `target.id() != null` (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:148-150`); conditional mappings expand per entry with `appendEdge(nodePath, edge.sourceId(), new EdgeValue<>(mapping.getValue()), "conditional", mapping.getKey())` (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:151-155`).

```java
private void appendEdge(GraphPath nodePath, String source, EdgeValue<State> target, String kind, String condition) {
    var edge = new LinkedHashMap<String, Object>();
    edge.put("id", "e%d".formatted(++edgeCounter));
    edge.put("source", nodeIdFromNodePath(nodePath.append(source)));
    edge.put("target", nodeIdFromNodePath(nodePath.append(target.id())));
    edge.put("type", kind);
    var data = new LinkedHashMap<String, Object>();
    data.put("kind", kind);
    if (condition != null) {
        edge.put("label", condition);
        data.put("condition", condition);
    }
    edge.put("data", data);
    edges.add(edge);
}
```
(`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:160-180`).

### Hand-rolled JSON writer — `Json`
Private `static final class Json` with `static String toJson(Object value)` using `StringBuilder` + `append(out, value)` (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:182-189`); handles `null` → `null`, `String`, `Number`/`Boolean`, `Map`, `Iterable`, else `value.toString()` quoted (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:192-211`); `appendMap`/`appendIterable` join with `,` (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:213-239`); `appendString` escapes `"`, `\`, `\b`, `\f`, `\n`, `\r`, `\t`, and `\u%04x` for `c < 0x20` (`langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java:241-265`).

### Usage
```java
GraphDefinition.Reducer<AgentState, String> jsonDslGenerator = new JsonDslGenerator<>();
var workflow = new StateGraph<>(AgentState::new)
    .addNode("agent", state -> CompletableFuture.completedFuture(Map.of()))
    .addNode("action", state -> CompletableFuture.completedFuture(Map.of()))
    .addEdge(START, "agent")
    .addConditionalEdges("agent",
        state -> CompletableFuture.completedFuture("continue"),
        EdgeMappings.builder().to("action", "continue").toEND("end").build())
    .addEdge("action", END);
String json = workflow.compile().reduce(jsonDslGenerator);
```
(`langgraph4j-dsl/README.md:57-85`).

## DSL document format and JSON Schema
Top-level shape (`langgraph4j-dsl/README.md:89-99`):
```json
{
  "type": "langgraph4j",
  "version": "1.0",
  "nodes": [],
  "edges": [],
  "subgraphs": []
}
```

| Section | Fields / enums |
|---|---|
| nodes | `id` (minLength 1), `type` ∈ `input`,`output`,`default`,`group`, `data.label`, `data.kind` ∈ `start`,`end`,`node`,`parallel`,`subgraph`, optional `parentId` + `extent: parent` with `dependentRequired` both ways (`langgraph4j-dsl/src/main/resources/langgraph4j-dsl.schema.json:42-105`) |
| edges | `id` pattern `^e[0-9]+$`, `source`/`target`, `type` ∈ `default`,`conditional`,`parallel`, optional `label`, `data.kind` ∈ same three, optional `data.condition` (`langgraph4j-dsl/src/main/resources/langgraph4j-dsl.schema.json:106-164`) |
| subgraphs | `id` required, optional `parentId`; listed separately while also represented as `group` nodes; child ids prefixed e.g. `tool_executor-call_tool` (`langgraph4j-dsl/README.md:118-120`, `langgraph4j-dsl/src/main/resources/langgraph4j-dsl.schema.json:165-183`) |
| header | `type` const `langgraph4j`, `version` const `1.0`, `required: [type, version, nodes, edges, subgraphs]`, `additionalProperties: false`, `$schema: https://json-schema.org/draft/2020-12/schema` (`langgraph4j-dsl/src/main/resources/langgraph4j-dsl.schema.json:1-15`) |

## Build, install, and visualizer demo
`pom.xml`: `artifactId langgraph4j-dsl`, `packaging jar`, `name langgraph4j::dsl`, `description Domain-Specific Language (DSL) for Langgraph4j`, parent `langgraph4j-parent:1.9.3` (`langgraph4j-dsl/pom.xml:5-14`).

| Property / dependency | Value |
|---|---|
| `maven.compiler.source/target` | `17` (`langgraph4j-dsl/pom.xml:16-17`) |
| `jackson.annotations.version` | `2.21` (`langgraph4j-dsl/pom.xml:19`) |
| `spring-boot.version` | `3.4.2` (`langgraph4j-dsl/pom.xml:20`) |
| compile | `org.bsc.langgraph4j:langgraph4j-core:${project.version}`, `org.jspecify:jspecify` (`langgraph4j-dsl/pom.xml:25-34`) |
| provided | `com.fasterxml.jackson.core:jackson-annotations:${jackson.annotations.version}` (`langgraph4j-dsl/pom.xml:36-41`) |
| test | `junit-jupiter`, `junit-jupiter-params`, `slf4j-jdk14`, `spring-boot-starter-web` (minus `spring-boot-starter-logging`), `spring-boot-starter-test` (minus logging) (`langgraph4j-dsl/pom.xml:44-81`) |

BOM install (`langgraph4j-dsl/README.md:17-37`) vs. explicit version (`langgraph4j-dsl/README.md:40-47`); Java 17+ required (`langgraph4j-dsl/README.md:50`).

Visualizer demo serves `/api/graph`, `/index.html` (`lg4j-dsl-view`), `/dsl-view.js` (React Flow module) (`langgraph4j-dsl/README.md:134-139`):
```shell
mvn -pl langgraph4j-dsl test-compile org.springframework.boot:spring-boot-maven-plugin:3.4.2:run \
  -Dspring-boot.run.main-class=org.bsc.langgraph4j.dsl.LangGraphDslVisualizerApplication \
  -Dspring-boot.run.useTestClasspath=true
```
(`langgraph4j-dsl/README.md:143-147`); open `http://localhost:8080/index.html` (`langgraph4j-dsl/README.md:151-153`); dev test command `mvn -pl langgraph4j-dsl test` (`langgraph4j-dsl/README.md:159-161`).

## Tests — `StateGraphDslTest`
`private static final GraphDefinition.Reducer<AgentState,String> jsonDslGenerator = new JsonDslGenerator<>();` with `dummyNodeAction` returning `Map.of()` and `dummyCondition` returning `""` (`langgraph4j-dsl/src/test/java/org/bsc/langgraph4j/dsl/StateGraphDslTest.java:24-32`).
- `testCompiledGraphToJson` builds agent/action graph with `EdgeMappings.builder().to("action","continue").toEND("end")`, reduces via `workflow.compile().reduce(jsonDslGenerator)`, asserts `type langgraph4j`, `version 1.0`, 4 nodes, 4 edges, and conditional edge `agent→action` with `type conditional` and `data.condition continue` (`langgraph4j-dsl/src/test/java/org/bsc/langgraph4j/dsl/StateGraphDslTest.java:35-64`).
- `testLangGraphDslSchemaResource` loads `/langgraph4j-dsl.schema.json` via `getResourceAsStream`, asserts `$schema https://json-schema.org/draft/2020-12/schema` and `required` contains all five keys, then checks every emitted node/edge `type`/`kind` is contained in the schema enums and every edge has `source`/`target` (`langgraph4j-dsl/src/test/java/org/bsc/langgraph4j/dsl/StateGraphDslTest.java:67-112`).
- `testCompiledGraphToJsonWithSubgraph` embeds compiled `bar1→bar2` subgraph as `subgraph1` between `main1`/`main2`, asserts 1 subgraph with id `subgraph1`, group node `type group`/`kind subgraph`, child `subgraph1-bar1` with `parentId subgraph1` + `extent parent`, and `main1→subgraph1` edge `type default` (`langgraph4j-dsl/src/test/java/org/bsc/langgraph4j/dsl/StateGraphDslTest.java:115-152`); helpers `firstNodeById`, `firstEdgeByLabel`, `firstEdge`, `arrayContains` (`langgraph4j-dsl/src/test/java/org/bsc/langgraph4j/dsl/StateGraphDslTest.java:154-189`).
- Test resources: `src/test/resources/.gitignore` ignores `node_modules/`, `.parcel-cache/`, `dist/`, lockfiles, `*.map` (`langgraph4j-dsl/src/test/resources/.gitignore:1-8`); `logging.properties` sets `.level SEVERE`, `ConsoleHandler` + `SimpleFormatter.format=%5$s %6$s%n`, `org.bsc.langgraph4j.level FINEST` (`langgraph4j-dsl/src/test/resources/logging.properties:1-32`).

**Covers:** `langgraph4j-dsl/README.md`, `langgraph4j-dsl/pom.xml`, `langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/JsonDslGenerator.java`, `langgraph4j-dsl/src/main/java/org/bsc/langgraph4j/dsl/package-info.java`, `langgraph4j-dsl/src/main/resources/langgraph4j-dsl.schema.json`, `langgraph4j-dsl/src/test/java/org/bsc/langgraph4j/dsl/StateGraphDslTest.java`, `langgraph4j-dsl/src/test/resources/.gitignore`, `langgraph4j-dsl/src/test/resources/logging.properties`
