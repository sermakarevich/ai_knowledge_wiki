---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: langgraph4j/langgraph4j

### Q1. What is the core execution model of LangGraph4j: how are graphs defined, run, and persisted?

> [!tip]- Answer
> You define a `StateGraph<S extends AgentState>` with nodes that receive state and return update maps applied via schema reducers, connected by normal, conditional, and conditional-entry-point edges, then `compile()` produces a validated immutable `CompiledGraph`. Persistence uses `Checkpoint` snapshots with a `CheckpointSaver` such as `MemorySaver` wired through `CompileConfig` for debugging, resuming, and long-running processes. See [[wiki/01-overview|Overview]].

### Q2. What does the `.agent` directory configure for automation and planned work?

> [!tip]- Answer
> It holds agent-automation configuration: an empty `mcpServers` settings object, reusable skills for git-flow releases, Spring AI docs, and README shape, plus filed feature specs for docs, JSON DSL/visualizer, checkpoint savers, Javelit, and Studio web UI work. The skills gate releases on user confirmation and scope doc edits to specific Spring AI modules verified against `pom.xml` artifacts. See [[wiki/02-agent|.agent]].

### Q3. How do GitHub Actions automation and the Maven wrapper pin how this repo builds?

> [!tip]- Answer
> Six files define funding (`github: bsorrentino`) and five workflows for secret scanning with gitleaks, lint/build/test auto-detection, MkDocs/`mike` docs deployment, and Maven snapshot/release publishing including a JDK 22 `deploy-javelit` job. The `.mvn` side pins parallel builds with `--threads=1C` and wrapper 3.3.2 fetching only the Maven 4.0.0-rc-3 launch script distribution. See [[wiki/03-github|.github]] and [[wiki/04-mvn|.mvn]].

### Q4. How does the `ag-ui` component let a CopilotKit browser UI run a LangGraph4j graph?

> [!tip]- Answer
> A `CompiledGraph` speaks the AG-UI protocol over SSE via `AGUIAgent`/`AGUIAgentBase` adapters, a Jackson serializer that ignores unknown properties and omits nulls, and a single `POST /sse/{agentId}` controller streaming named event messages. The reference backend registers `INTERRUPT` and `HITL` agents contrasting native AG-UI interrupt/resume with a CopilotKit approval flow, rendered by a Next.js starter with `HttpAgent` and `CopilotChat` hooks. See [[wiki/05-ag-ui|ag-ui]].

### Q5. What do the `how-tos` notebooks demonstrate, and how are their tests split for CI?

> [!tip]- Answer
> Java notebooks built on `rapaio-jupyter-kernel` cover RAG variants (Adaptive, Agentic, Corrective), agent patterns (executor, MCP, ReACT, supervisor, plan-and-execute, reflection, prompt chaining), and graph mechanics (persistence, time travel, interrupts, parallel branches, streaming, subgraphs, PlantUML, hooks, LLM streaming). CI-friendly tests mirror notebooks as deterministic `*StubTest` classes versus live-model `*ITest` classes excluded from surefire, with `.env` loading and logging hooks. See [[wiki/06-how-tos|how-tos]].

### Q6. What does the `javelit` module add for Java data apps?

> [!tip]- Answer
> It integrates LangGraph4j with the Javelit data-app framework (Java 21, Javelit 0.89.0) via typed `JtCacheValue`/`JtSessionValue` state wrappers, four Mustache/Lit widgets (`JtDataTable`, `JtIFrame`, `JtJsonEditor`, `JtMultiSelect`), and a two-layer `JtSpinner` running async work in `afterUse()`. LangGraph-specific helpers render a `GraphRepresentation` to a base64 PlantUML PNG and build a cloud/local AI-model picker, with five runnable demo apps. See [[wiki/07-javelit|Javelit]].

### Q7. How is the `langchain4j` integration split, and what are its key agent mechanisms?

> [!tip]- Answer
> Reusable adapters live in `langchain4j-core` while `langchain4j-agent` ships ready-made ReAct executors, with `AgentExecutor.State` adding `FINAL_RESPONSE` and `ACTIVE_SKILLS` channels and its builder rejecting conflicting or missing chat models. `AgentExecutorEx` fans each tool out to its own node with approval gates, `SkillInjector` injects skill bodies as transient `SystemMessage`s only after successful tool results, `UnloadTarget` controls skill eviction, and `LC4jToolService` plus `StreamingChatGenerator` bridge tool execution and token streaming. See [[wiki/08-langchain4j|langchain4j]].

### Q8. What problem does the `langgraph4j-bom` module solve for consumers?

> [!tip]- Answer
> It is a POM-packaged Bill of Materials that pins every LangGraph4j artifact to `${project.version}` under a single `dependencyManagement` block with no direct dependencies, so consumers align core, DSL, AG-UI, OpenTelemetry, LangChain4j, Spring AI, checkpoint savers, Studio variants, and Javelit in one import. It inherits from `langgraph4j-parent:1.9.3` and ships flattened with `ossrh` mode for publishing. See [[wiki/09-langgraph4j-bom|langgraph4j-bom]].

### Q9. How does the CockroachDB saver persist graph checkpoints?

> [!tip]- Answer
> It persists thread and checkpoint state over the PostgreSQL wire protocol using PgJDBC 42.7.7, with `AbstractCockroachDBSaver` owning datasource, serialization, and schema init while `CockroachDBSaver` pins SQL resources to `v1.1` paths and port 26257. Two tables `LG4JThread` and `LG4JCheckpoint` use cascading deletes, a partial unique index on unreleased threads, and transactional insert versus delete-then-insert writes. See [[wiki/10-langgraph4j-cockroachdb-saver|langgraph4j-cockroachdb-saver]].

### Q10. What are the moving parts of the `langgraph4j-core` execution engine?

> [!tip]- Answer
> `StateGraph` defines nodes and edges while `CompiledGraph` executes them with interrupt validation, configured by `CompileConfig` carrying the checkpoint saver, interrupts, release-thread flag, recursion limit, and graph id. State merges through channel-based `AgentState` with reset/removal markers, per-thread `Checkpoint` lists persist via `BaseCheckpointSaver`, and `RunnableConfig` plus `GraphDefinition` constants and diagram rendering complete the runtime. See [[wiki/11-langgraph4j-core|langgraph4j-core]].

### Q11. What does the `langgraph4j-dsl` module export, and in what shape?

> [!tip]- Answer
> `JsonDslGenerator` serializes a compiled `StateGraph` into a versioned JSON DSL document `{"type":"langgraph4j","version":"1.0","nodes":[],"edges":[],"subgraphs":[]}` consumed by visualizers and graph tooling. Nodes carry id, type, label, kind, and subgraph parent metadata while edges carry generated `eN` ids with conditional/parallel types, all validated by a packaged JSON Schema, with a Spring Boot React Flow sample served for preview. See [[wiki/12-langgraph4j-dsl|langgraph4j-dsl]].

### Q12. How does the DynamoDB saver store checkpoints, and when does S3 get involved?

> [!tip]- Answer
> It uses a single-table design keyed by `PK`/`SK` with pay-per-request billing, storing checkpoints, chunks, and release markers under `CHECKPOINT_`, `CHUNK_`, and `RELEASED_` prefixes through `DynamoDBRepository` and a builder requiring table name, serializer, and client. Payloads larger than `S3_OFFLOAD_THRESHOLD` (350 KiB) route to S3 when a bucket and client are configured, with strict content-type-checked serialization that skips failed loads. See [[wiki/13-langgraph4j-dynamodb-saver|langgraph4j-dynamodb-saver]].

### Q13. How does the Hazelcast saver share checkpoints across a cluster?

> [!tip]- Answer
> `HazelcastSaver` stores each thread's checkpoints as one serialized time-ordered list entry keyed by thread id in a distributed map, surviving restarts and visible to all members regardless of embedded or client topology. Serializer selection is automatic with JSON stored directly for Jackson and Base64 binary otherwise, backing selectable as `I_MAP` or Enterprise `CP_MAP`, with warnings about per-append whole-list rewrite cost and pruning. See [[wiki/14-langgraph4j-hazelcast-saver|langgraph4j-hazelcast-saver]].

### Q14. What distinguishes the MySQL saver's V1 and V2 schemas?

> [!tip]- Answer
> Both require an application-managed `DataSource` plus at least one `StateSerializer` and manage schema only via `CreateOption`, but V1 (`MysqlSaver`) keeps threads in `LANGRAPH4J_THREAD` with simple release flags while V2 (`MySQLSaverV2`) keeps only live rows in `LG4JThread` and archives releases into versioned `LG4JThreadTag` rows. V1 `tag()` returns empty and interruptions are no-ops, whereas V2 implements versioned tags, persistent interruptions, error tags, and a read-only dashboard with thread/tag listings. See [[wiki/15-langgraph4j-mysql-saver|langgraph4j-mysql-saver]].

### Q15. What observability does the OpenTelemetry module add to graph runs?

> [!tip]- Answer
> Wrap-call hooks emit `evaluateNode`/`evaluateEdge` spans carrying `RunnableConfig` fields and serialized state, optionally grouped under one parent span, with workflow state, commands, config, input, and baggage serialized as `lg4j.*` span attributes. A JDK-`HttpServer` OTLP collector plus Jaeger and Grafana/Loki Docker setups support local testing, configured via `otel-config.properties` on Java 17+. See [[wiki/16-langgraph4j-opentelemetry|langgraph4j-opentelemetry]].

### Q16. What V1-versus-V2 pattern do the Oracle and PostgreSQL savers share?

> [!tip]- Answer
> Both ship V1 savers storing UUID-keyed threads with simple `is_released` flags and no-op `tag()` alongside V2 savers using numeric identity live-thread tables, archived versioned release tags, interruption persistence, and read-only dashboards. Payloads serialize through the registered `StateSerializer` selected by content type on read, with schema lifecycle gated solely by `CreateOption` and PostgreSQL V2 adding JSONB/TEXT payload variants. See [[wiki/17-langgraph4j-oracle-saver|langgraph4j-oracle-saver]] and [[wiki/18-langgraph4j-postgres-saver|langgraph4j-postgres-saver]].

### Q17. How does the Redis saver persist checkpoints with Redisson?

> [!tip]- Answer
> `RedisSaver` stores threads as hashes, active-thread lookups as strings, checkpoints as hashes, and ordered checkpoint ids in a sorted set, using Redisson batches for atomic thread-safe operations. It accepts either direct connection parameters or an injected `RedissonClient`, supports a pluggable key-naming strategy, and defaults keys to never expire with opt-in TTL plus manual cleanup methods. See [[wiki/19-langgraph4j-redis-saver|langgraph4j-redis-saver]].

### Q18. How do the SQLite saver's V1 and V2 differ in release and interruption handling?

> [!tip]- Answer
> V1 (`SQLiteSaver`) flips `is_released` in place with `tag()` returning empty and `registerInterruption()` as a no-op, while V2 (`SQLiteSaverV2`) copies live rows into `LG4JThreadTag` with incrementing versions, deletes the live row, serves history via `tag()`, and persists interruption flags with reasons. Both share Base64 `state_data` with content-type serializer selection and per-connection foreign-key enforcement, plus a read-only V2 dashboard for threads and tags. See [[wiki/20-langgraph4j-sqlite-saver|langgraph4j-sqlite-saver]].

### Q19. What do the two Spring AI modules provide on top of `ChatModel`?

> [!tip]- Answer
> Reusable `spring-ai-core` adapters handle streaming, tool execution, and serialization, while `spring-ai-agent` ships compact `AgentExecutor` and dispatch-based `AgentExecutorEx` ReAct loops with approval gates and `tool_execution_requests`/`next_action` state. `DefaultChatService` injects tool callbacks and a default system message, `CallModelAction` switches between blocking and streaming generation, and `ExecuteToolsAction` plus `SpringAIToolService` route tool calls back to the agent or to end. See [[wiki/21-spring-ai|spring-ai]].

### Q20. Should a Java team building stateful agents adopt LangGraph4j with Studio and file-based checkpoints to start?

> [!tip]- Answer
> Yes for prototyping, because the MkDocs core guides, `how-tos` patterns, and Studio's visualize-run-edit-and-resume loop with required `CheckpointSaver` give fast feedback before committing to server databases, while the root `AGENT.md` build loop and `.env.sample` secrets template standardize onboarding. Prefer starting with memory/SQLite persistence and graduating to versioned JDBC/Redis/DynamoDB savers plus BOM-aligned versions and CI publishing only once resumability, audit, and release needs demand it. See [[wiki/22-src|src]], [[wiki/23-studio|studio]], and [[wiki/24-top-level-files|Top-Level Files]].
