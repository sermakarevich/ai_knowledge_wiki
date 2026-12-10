> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** LangGraph4j is a Java library for building stateful, cyclical multi-agent LLM applications, inspired by LangGraph and built to work with LangChain4j and Spring AI.
## Key points
- LangGraph4j is a Java library for building stateful, multi-agent applications with LLMs, working with LangChain4j and Spring AI (01-overview.md:11).
- It is inspired by the LangGraph solution, part of the LangChain AI project (01-overview.md:12).
- Its core model defines cyclical graphs where agents, tools, or custom logic interact in a stateful manner with memory, context, and handoff (01-overview.md:46).
- The primary structure type is `StateGraph<S extends AgentState>`, parameterized by an `AgentState`, where nodes and edges are added (01-overview.md:85-87).
- Nodes receive the current `AgentState` and return a `Map<String, Object>` of state updates applied via schema reducers, synchronously or as `CompletableFuture` (01-overview.md:104-109).
- Edges are normal (`addEdge(sourceNodeName, destinationNodeName)`), conditional (`addConditionalEdges(...)` with `EdgeAction<S>`), or conditional entry points (`addConditionalEntryPoint(...)`) (01-overview.md:117-119).
- Compiling a `StateGraph` with `compile()` produces an immutable runnable `CompiledGraph<S extends AgentState>` and validates structure such as orphaned nodes (01-overview.md:125).
- Persistence uses `Checkpoint` snapshots and a `CheckpointSaver` (e.g. `MemorySaver`), wired via `CompileConfig.builder().checkpointSaver(...)`, for debugging, resuming, and long-running processes (01-overview.md:131-143).
## Identity and releases
Tagline and positioning (01-overview.md:7-12):

> *Enabling Graph Engineering for Agentic AI Workflows in Java*

> LangGraph for Java. A library for building stateful, multi-agents applications with LLMs, built for work with [langchain4j] and [Spring AI]

Release status (01-overview.md:18-24):

| Date | Release | info |
|---|---|---|
| Oct 01, 2026 | `1.9.3` | last release |

> ‼️ **the repo has been updated to `1.9`, the version `1.8` has been moved to the branch `support/1.8.x`.** (01-overview.md:18)

Java baselines and release lines (01-overview.md:27-31):

| Release line | Java baseline | Notes |
|---|---|---|
| 1.9.x | Java 17+ | Release with new (experimental) features and improvements for preparing move to `2.0` |
| `1.9.3` development builds | Java 17+ | Snapshot users should expect active development and pre-release changes |
| `1.8.x` LTS release | Java 17+ | This release will be maintained for LTS support in branch `support/1.8.x`. Only bugfix and/or minor improvement |

## Core features
Offered features and benefits (01-overview.md:54-63):

*   **Stateful Execution:** Manage and update a shared state across graph nodes, enabling memory and context awareness.
*   **Cyclical Graphs:** Unlike traditional DAGs, LangGraph4j supports cycles, essential for agent-based architectures where control flow can loop back (e.g., an agent retrying a task or asking for clarification).
*   **Explicit Control Flow:** Clearly define the paths and conditions for transitions between nodes in your graph.
*   **Modularity:** Build complex systems from smaller, reusable components (nodes).
*   **Flexibility:** Integrate with various LLM providers and custom Java logic.
*   **Observability & Debugging:**
    *   **Checkpoints:** Save the state of your graph at any point and replay or inspect it later. This is invaluable for debugging and understanding complex interactions.
    *   **Graph Visualization:** Generate visual representations of your graph using PlantUML or Mermaid to understand its structure.
*   **Asynchronous & Streaming Support:** Build responsive applications with non-blocking operations and stream results from LLMs.
*   **Playground & Studio:** A web UI to visually inspect, run, and debug your graphs.

## Pattern matrix
Recommended starting points per pattern (01-overview.md:69-75):

| Pattern | Best for | Main abstraction | Start here |
|---|---|---|---|
| First graph / linear flow | Learning the core execution model | `StateGraph`, normal edges, shared state | `## Your First Graph - A Simple Example` |
| Conditional routing | Router-style decisions and dynamic control flow | Conditional edges | `### Edges` |
| Stateful checkpointed flow | Long-running or resumable workflows | `CheckpointSaver`, `CompileConfig` | `### Checkpoints (Persistence)` |
| Framework-integrated agents | Using LangGraph4j with Java AI frameworks | LangChain4j / Spring AI integrations | `## BONUS: built-in integrations` |
| Visual debugging and inspection | Observing and iterating on graphs interactively | Studio | `## Studio 🤩 - Running Your Graph visually` |

## Core concepts
### `StateGraph<S extends AgentState>`
The `StateGraph` is the primary class used to define application structure, adding nodes and edges to create the graph, parameterized by an `AgentState` (01-overview.md:85-87):

```java
StateGraph<S extends AgentState>
```

### `AgentState`
The `AgentState` (or a subclass) is the shared graph state, essentially a `Map<String, Object>` passed from node to node where each node reads state and returns updates (01-overview.md:91-93). Schema and channel mechanics (01-overview.md:95-98):

*   **Schema:** a `Map<String, Channel.Reducer>`; each key is a state attribute.
*   **`Channel.Reducer`:** defines how updates are handled (overwrite vs. accumulate).
*   **`Channel.Default<T>`:** provides a default value when the attribute is unset.
*   **`Channel.Appender<T>` / `MessageChannel.Appender<M>`:** appends the new value to a list for the attribute; `MessageChannel.Appender` is for chat messages and can handle message deletion by ID.

### `Nodes`
Nodes perform actions and are typically a function or a class implementing `NodeAction<S>` or `AsyncNodeAction<S>` (01-overview.md:104). Node contract (01-overview.md:104-109):

1.  Receives the current `AgentState` as input.
2.  Performs computation (e.g., calls an LLM, executes a tool, runs custom business logic).
3.  Returns a `Map<String, Object>` of state updates, applied per the schema's reducers.

Nodes can be synchronous or asynchronous (`CompletableFuture`) (01-overview.md:109).

### `Edges`
Edges define control flow between nodes (01-overview.md:115). Edge kinds (01-overview.md:117-119):

*   **Normal Edges:** unconditional transition; after node A, control always passes to node B:
```java
addEdge(sourceNodeName, destinationNodeName)
```
*   **Conditional Edges:** next node chosen dynamically by an `EdgeAction<S>` (or `AsyncEdgeAction<S>`) receiving current state and returning the next node name (e.g., `execute_tool` vs. `respond_to_user`):
```java
addConditionalEdges(...)
```
*   **Entry Points:** conditional entry points via:
```java
addConditionalEntryPoint(...)
```

### `Compilation`
Defining all nodes and edges in a `StateGraph`, then calling `compile()`, yields a `CompiledGraph<S extends AgentState>`, an immutable runnable representation; compilation validates structure (e.g., orphaned nodes) (01-overview.md:125):

```java
compile() // -> CompiledGraph<S extends AgentState>
```

### `Checkpoints (Persistence)`
Checkpoints save (`Checkpoint`) graph state at any step, used for debugging state at points in time, resuming from a prior state, and persisting long-running agent interactions (01-overview.md:131-135). Storage is via a `CheckpointSaver` (e.g., `MemorySaver` in memory, or a custom implementation for persistent storage) (01-overview.md:135). Persistence entry points named in the chunk (01-overview.md:139-143):

| Backend | Starting point |
|---|---|
| MySQL | `langgraph4j-mysql-saver/README.md` |
| PostgreSQL | `langgraph4j-postgres-saver/README.md` |
| Redis | `langgraph4j-redis-saver/README.md` |

Minimal integration point before full storage details (01-overview.md:143):

```java
CompileConfig.builder().checkpointSaver(...)
```

## Project structure
Top-level module layout verbatim from the chunk (01-overview.md:149-180):

```
langgraph4j/
├── langgraph4j-bom/                     # LangGraph4j dependency management
├── langgraph4j-core/                    # LangGraph4j core components
├── langgraph4j-opentelemetry/           # LangGraph4j Hook & OpenTelemetry integration module
├── langgraph4j-mysql-saver              # LangGraph4j persistent checkpoint saver based on MySQL
├── langgraph4j-oracle-saver             # LangGraph4j persistent checkpoint saver based on OracleDB
├── langgraph4j-postgres-saver           # LangGraph4j persistent checkpoint saver based on PostgresSQL
├── langgraph4j-dynamodb-saver           # LangGraph4j persistent checkpoint saver based on Amazon DynamoDB
├── langgraph4j-cockroachdb-saver        # LangGraph4j persistent checkpoint saver based on CockroachDB
├── langgraph4j-redis-saver              # LangGraph4j persistent checkpoint saver based on Redis
├── langgraph4j-hazelcast-saver          # LangGraph4j persistent checkpoint saver based on Hazelcast
├── langgraph4j-sqlite-saver             # LangGraph4j persistent checkpoint saver based on SQLite
├── langgraph4j-dsl                      # LangGraph4j domain-specific language (DSL) module
├── ag-ui                                # [AG UI protocol](https://docs.ag-ui.com/introduction) integration
│   ├── langgraph4j-ag-ui-json           # LangGraph4j AG UI JSON module
│   ├── langgraph4j-ag-ui-sdk            # LangGraph4j AG UI SDK module
│   └── langgraph4j-ag-ui-springboot     # LangGraph4j AG UI Spring Boot module
├── langchain4j/                         # LangChain4j integration
│   ├── langchain4j-core/                # LangChain4j core components (integration required)
│   └── langchain4j-agent/               # LangChain4j agent executor
├── spring-ai/                           # Spring AI integration
│   └── spring-ai-core/                  # Spring AI core components (integration required)
│   └── spring-ai-agent/                 # Spring AI agent executor
├── studio/                              # LangGraph4j Studio (web UI)
│   └── base/                            # Base classes and interfaces
│   └── jetty/                           # Jetty server implementation
│   └── quarkus/                         # Quarkus server implementation
│   └── springboot/                      # Spring Boot implementation
├── how-tos/                             # How-tos and examples
├── javelit/                             # LangGraph4j & Javelit
```

No truncated files are noted in this chunk, so no cut-file list is given.
**Covers:** repo purpose, features, and core concepts (`StateGraph`, `AgentState`, nodes, edges, compilation, checkpoints) grounded in `chunks/01-overview.md:1-206` (README tagline, releases, getting-started, pattern matrix, core concepts, project structure)
