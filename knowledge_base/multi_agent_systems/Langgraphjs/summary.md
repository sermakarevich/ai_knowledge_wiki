# Technical Analysis: langchain-ai/langgraphjs

**Repository:** https://github.com/langchain-ai/langgraphjs
**Version analyzed:** 1.4.21 (`@langchain/langgraph`, `libs/langgraph-core`; checkpoint `@langchain/langgraph-checkpoint` v1.1.6)
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

Problem space: long-running, stateful LLM workflows (multi-step agents, tool-calling loops, multi-agent teams, human-approval gates) fail under plain prompt-chain composition because intermediate state is ephemeral, execution cannot resume after failure, and control flow (branching, cycles, interrupts, time-travel) has no durable substrate. Debugging and deploying such workflows as production services is a second, separate problem.

How the repo addresses it: LangGraph.js is a low-level orchestration framework for building controllable, stateful, long-running agents and workflows (01-overview.md:3). The tagline is "Low-level orchestration framework for building stateful agents" (01-overview.md:20). It models an application as a compiled `StateGraph` executed by the Pregel engine with per-thread checkpoint persistence, short-term working memory plus long-term cross-session store, human-in-the-loop interrupts, and LangSmith tracing of execution paths, state transitions, and runtime metrics (01-overview.md:41-49). Higher-level agent construction sits on top via `createReactAgent` / `ToolNode` / supervisor / swarm rather than in the runtime itself (02-libs.md:9-10). Deployment and serving are part of the repo: `langgraph-api` (serving protocol) plus `langgraph-cli` (`dev`, `deploy`, `up`, `docker`) and the `Client` SDK (`assistants`, `threads`, `runs`, `crons`, `store`) (02-libs.md:11).

Primary user: TypeScript developers building durable agent systems (single ReAct agents through supervisor/swarm multi-agent graphs) who need explicit graph control, checkpointed resume, and a local-to-cloud deploy path, and who accept wiring their own models, tools, and stores.

## 2. High-Level Architecture

```text
User code (StateGraph / createReactAgent / supervisor / swarm)
  │
  ▼
Graph definition (channels, nodes, edges, annotations/zod)
  │
  ▼
Compiled graph (Pregel executor: loop.ts ─ runner.ts ─ algo.ts ─ retry.ts ─ timeout.ts)
  │  ◄──►  Checkpoint savers (memory / mongodb / postgres / redis / sqlite)
  │  ◄──►  Long-term store + cache (BaseStore / BaseCache, serde JsonPlusSerializer)
  │
  ▼
Execution surface (invoke / stream / streamEvents / Command resume / interrupts)
  │
  ▼
Serving + client layer (langgraph-api ─► langgraph-cli dev/deploy/up ─► SDK Client + useStream UI bindings)
  │
  ▼
Observability / docs (LangSmith tracing, MkDocs guides, streaming harness, benchmark + export matrix)
```

Data-flow narrative:

1. Developers declare state (`Annotation.Root`, `MessagesAnnotation`, or Zod schema) and attach nodes/edges with `addNode` / `addEdge` / `addConditionalEdges`; prebuilt helpers (`createReactAgent`, `ToolNode`, `toolsCondition`, `createSupervisor`, `createSwarm`) generate standard agent graphs from an LLM plus tools (02-libs.md:96-110, 04-examples.md:16-47).
2. Compilation produces a Pregel executable. At run time the loop reads/writes typed channels (`LastValue`, `Topic`, `BinaryOperatorAggregate`, `DeltaChannel`, barriers, ephemeral values), schedules node supersteps, and applies retry/timeout policies (02-libs.md:96-104).
3. After each superstep the runtime persists through `BaseCheckpointSaver` (`getTuple`, `list`, `put`, `putWrites`, `deleteThread`) keyed by `thread_id` / `checkpoint_id` / `checkpoint_ns`, with `versions_seen` and `ChannelVersions` tracking; `getDeltaChannelHistory` walks the `parentConfig` chain for `DeltaChannel` reconstruction (02-libs.md:43-53).
4. Cross-conversation memory goes through `BaseStore.batch/get/put/delete/search` (implemented in-memory by `InMemoryStore`) and `BaseCache.get/set/clear`; all payloads pass through `SerializerProtocol.dumpsTyped/loadsTyped`, defaulting to `JsonPlusSerializer` (02-libs.md:68-82).
5. Results surface as return values or streams (`values`, `messages`, `updates`, custom modes; `Durability = "exit" | "async" | "sync"`) with interrupt/resume via `interrupt(...)` and `new Command({ resume })` under a checkpointer plus `thread_id` (02-libs.md:99-103, 04-examples.md:103-134).
6. Graphs deploy via `langgraph.json` (`graphs`, `node_version: 22`, `env: .env`) served by `langgraph-api` and consumed remotely by the SDK `Client` (`threads.stream`, `run.start`) or framework `useStream` hooks (React/Vue/Svelte/Angular) (02-libs.md:140-155, 04-examples.md:135-145).

Persistent state lives in two places: short-term per-thread checkpoints in the configured saver backend (in-memory `MemorySaver` by default; Postgres/MongoDB/Redis/SQLite for durability) and long-term cross-thread data in the store (`BaseStore` implementations, e.g. `MongoDBStore`, Postgres store, Redis store), both serialized through the checkpoint serde layer (02-libs.md:6-8, 02-libs.md:81-94).

## 3. StateGraph, Channels and Checkpointed Persistence — The Core Abstraction

Representation: an application is a `StateGraph` over a channel-typed state schema. State is declared with `Annotation.Root({...})` plus per-key reducers (e.g. message-list concat) or with a Zod object via `withLangGraph`; nodes are `(state) => partial-update` functions and edges are static or conditional transitions including `START`/`END` (04-examples.md:16-47, 05-internal.md:136-149).

Named kinds/types with file:line:

- `Checkpoint` (`libs/checkpoint/src/base.ts`, 09-libs.md:490): `{ v: number; id: string; ts: string; channel_values; channel_versions; versions_seen }`, format version 4; helpers `emptyCheckpoint()` / `copyCheckpoint()` (09-libs.md:546-568) and `uuid6(clockseq)` monotonic IDs (09-libs.md:957) (02-libs.md:16-41).
- `BaseCheckpointSaver` (`libs/checkpoint/src/base.ts`, 09-libs.md:585): abstract `getTuple`, `list(config, { limit?, before?, filter? })`, `put`, `putWrites`, `deleteThread`, concrete `get` and beta `getDeltaChannelHistory` (02-libs.md:43-53).
- `MemorySaver` (`libs/checkpoint/src/memory.ts`, 09-libs.md:1102): in-memory saver with null-prototype `storage`/`writes` and `assertSafeStorageKey` rejecting `__proto__`/`constructor`/`prototype` (02-libs.md:7).
- `SerializerProtocol` (`libs/checkpoint/src/serde`, 09-libs.md:1340): `dumpsTyped` / `loadsTyped`; default `JsonPlusSerializer` handling only a closed `lc:2` set (`Set`, `Map`, `RegExp`, `Error`, `DeltaSnapshot`, undefined) (02-libs.md:68-77).
- `BaseStore` / `InMemoryStore` (`libs/checkpoint/src/store`, 09-libs.md:2784, 09-libs.md:3082): `batch` / `get` / `put` / `delete` / `search` with `Map<namespace, Map<key, Item>>` plus vector map; `BaseCache` (`libs/checkpoint/src/cache`, 09-libs.md:811-857) with `[namespace, key]` keys and TTL expiry (02-libs.md:81-82).
- Channels (`libs/langgraph-core/src/channels/`, 09-libs.md:48694-50319): `BaseChannel` with `isDeltaChannel`/`isBaseChannel` guards; `BinaryOperatorAggregate`, `DeltaChannel`, `DynamicBarrierValue`, `EphemeralValue`, `LastValue`, `Topic`, `NamedBarrierValue`, `UntrackedValue` (02-libs.md:96-97).
- Pregel surface (`libs/langgraph-core/src/pregel/`, 09-libs.md:57171-64514): `Channel`, `PregelInputType`/`PregelOutputType`, `algo.ts`, `loop.ts`, `runner.ts`, `retry.ts`, `timeout.ts`, `stream.ts` / `messages.ts` / `messages-v2.ts`, `remote.ts`; `StreamMode` and `Durability = "exit" | "async" | "sync"` (09-libs.md:64541-64551) (02-libs.md:96-103).
- `StateGraph` (`libs/langgraph-core/src/graph/state.ts`, 09-libs.md:53374-54781): `StateGraphArgs`, node specs/policies, Zod support (`src/graph/zod/`), `messages_annotation.ts` / `messages_reducer.ts` (02-libs.md:104).
- Prebuilt (`libs/langgraph-core/src/prebuilt/index.ts`, 09-libs.md:56045-56079): `createReactAgent` + `createReactAgentAnnotation`, `createAgentExecutor`, `createFunctionCallingExecutor`, `ToolExecutor`, `ToolNode` + `toolsCondition`, human-interrupt types, `withAgentName`; internals `_shouldBindTools`, `_bindTools`, `_getModel` (09-libs.md:56346-56526) (02-libs.md:106-107).
- Multi-agent (`libs/langgraph-supervisor/src/supervisor.ts`, 09-libs.md:93389; `libs/langgraph-swarm`, 09-libs.md:95419-95584): `CreateSupervisorParams { agents, llm, tools?, prompt?, responseFormat?, stateSchema?, contextSchema?, outputMode?, addHandoffMessages?, supervisorName? }`; `SwarmState = Annotation.Root({ ...MessagesAnnotation.spec, activeAgent: Annotation<string> })` with `createSwarm` / `createHandoffTool` (02-libs.md:109-138).

Key queries (verbatim snippets):

```ts
export interface SerializerProtocol {
  dumpsTyped(data: any): Promise<[string, Uint8Array]>;
  loadsTyped(type: string, data: Uint8Array | string): Promise<any>;
}
```
(09-libs.md:1340, via 02-libs.md:68-75)

```ts
export const WRITES_IDX_MAP: Record<string, number> = {
  [ERROR]: -1,
  [SCHEDULED]: -2,
  [INTERRUPT]: -3,
  [RESUME]: -4,
};
```
(09-libs.md:776-808, via 02-libs.md:55-66)

```ts
const SwarmState = Annotation.Root({
  ...MessagesAnnotation.spec,
  activeAgent: Annotation<string>,
});
export { createSwarm, addActiveAgentRouter, SwarmState };
```
(09-libs.md:95419, via 02-libs.md:128-136)

## 4. LLM / External Service Integration

The runtime itself calls no model; every LLM call comes from user-supplied models and tools. Prebuilt agents accept any `LanguageModelLike` via `createReactAgent({ llm, tools, prompt, checkpointer, responseFormat, stateSchema })` and bind tools internally (`_bindTools`, `_getModel`) (02-libs.md:106-107, 03-docs.md:80-82). Supervisor takes `llm: LanguageModelLike` plus optional `tools`, `prompt`, `responseFormat` (02-libs.md:111-126).

Providers observed in docs/examples (all optional, user-chosen): Anthropic (`ChatAnthropic`, `initChatModel("anthropic:claude-3-7-sonnet-latest")`, `claude-3-5-sonnet-20240620`), OpenAI (`ChatOpenAI({ model: "gpt-4o-mini" / "gpt-5-mini" / "gpt-5-nano" / "gpt-4.1-mini" })`, eval judge `openai:o3-mini`), Tavily search (`TavilySearch({ maxResults: 1 })`), MCP servers via `MultiServerMCPClient` (`stdio` and `sse` transports) (03-docs.md:80-90, 04-examples.md:26-36, 04-examples.md:85-99, 04-examples.md:153-166).

Required vs optional: no API key is required by the framework. Model/tool calls require whatever credentials those providers need; persistence backends require their own connection strings only when used; deploy/eval paths optionally use LangSmith.

Env vars seen in wiki:

| Variable | Use |
|---|---|
| `ANTHROPIC_API_KEY` | Anthropic model auth in streaming harness setup (`export ANTHROPIC_API_KEY=sk-...`) (04-examples.md:146) |
| `OPENAI_API_KEY` | OpenAI auth (`your_openai_api_key` placeholder) (04-examples.md:170-179) |
| `OPENAI_MODEL` | Model override (`gpt-4.1-mini`, `gpt-5-mini`, `gpt-5-nano` defaults per example) (04-examples.md:153-179) |
| `ANTHROPIC_MODEL` (implied) | Some agents read model from env alongside `OPENAI_MODEL` (04-examples.md:153-166) |
| `LANGSMITH_API_KEY` | Deployment/evals/tracing (`.env` for `langgraph-cli dev`, LangSmith datasets and trajectory evaluators) (03-docs.md:87-90) |
| `LANGGRAPH_API_URL` / `VITE_LANGGRAPH_API_URL` | SDK / `useStream` server URL (`http://localhost:2024`) (04-examples.md:170-179) |
| `VITE_LANGGRAPH_ASSISTANT_ID` | Frontend assistant selector (e.g. `assistant-ui-claude`) (04-examples.md:170-179) |

External services: LangSmith (tracing, trajectory-match and LLM-as-judge evals, Studio at `https://smith.langchain.com/studio/`); npm registry + `api.npmjs.org` (docs third-party download stats); Postgres/MongoDB/Redis/SQLite backends; MCP servers; Cloudflare/Vercel/Vite/Next.js only as export-test targets (02-libs.md:84-94, 03-docs.md:61-78, 03-docs.md:87-90, 05-internal.md:123-164).

## 5. Graph Definition to Durable Served Run — The Main Pipeline

Step by step (every function with file:line from wiki evidence):

1. Declare state — `Annotation.Root({ messages: Annotation<BaseMessage[]>({ reducer: (x, y) => x.concat(y) }) })` in notebook starters (`examples/agent_executor/base.ipynb`, 07-examples.md:94) (04-examples.md:16-24); or Zod schema plus `withLangGraph(WeatherSchema, ...)` on `new StateGraph(WeatherGraphState)` (`internal/environment_tests/test-exports-tsc/src/zod.ts:2410-2470`) (05-internal.md:163).
2. Construct tools and model binding — `new TavilySearch({ maxResults: 1 })` (`examples/*`, 07-examples.md:123); `new ToolNode<typeof AgentState.State>(tools)` (07-examples.md:123); `new ChatAnthropic({ model: "claude-3-5-sonnet-20240620", temperature: 0 }).bindTools(tools)` (07-examples.md:123); SQL-agent tools `sql_db_list_tables` / `sql_db_schema` / `sql_db_query` with `new ToolNode([getSchemaTool])` (`examples/sql-agent/sql_agent.ts:25860`) (04-examples.md:85-96).
3. Write node functions and router — `callModel` node plus `shouldContinue(data): "executeTools" | typeof END` predicate (07-examples.md:174-177); SQL-agent header pattern lists the enforced sequence list-tables → schema → generate-SQL → check → execute with human review (07-examples.md:25764) (04-examples.md:81-84).
4. Assemble the graph — `new StateGraph(AgentState).addNode("callModel", callModel).addNode("executeTools", toolNode).addEdge(START, "callModel").addConditionalEdges("callModel", shouldContinue).addEdge("executeTools", "callModel")` (`examples/agent_executor`, 07-examples.md:218) (04-examples.md:38-47); canonical smoke form `new StateGraph({ channels: graphState }).addNode("test", ...).addEdge(START, "test").addEdge("test", END)` (`internal/environment_tests/test-exports-esm/src/index.ts:2157-2203`) (05-internal.md:136-149).
5. Compile and invoke/stream — `graph.compile()` then `graph.invoke(input)` / `graph.stream(input, { configurable: { thread_id }, recursionLimit })`; bench helpers `runGraph(graph, input)` and `runFirstEventLatency(graph, input)` use `gatherIterator(graph.stream(...))` (`internal/bench/src/utils.ts:574-596`) and `createSequential(n).compile()` / `reactAgent(nTools, checkpointer)` harnesses (`internal/bench/src/sequential.ts:494-518`, `internal/bench/src/react_agent.ts:400-443`) (05-internal.md:6-9, 05-internal.md:80-94).
6. Persist, interrupt, resume — pass `checkpointer: new MemorySaver()` at construction and `{ configurable: { thread_id: "1" } }` at runtime (03-docs.md:80-82); pause with `interrupt(...)` in tools and resume with `new Command({ resume: { type: "accept" } })` or `{ type: "edit", args }` (03-docs.md:87-90); remote variant `client.threads.stream({ assistantId })` + `thread.run.start({ input })`, in-process `graph.streamEvents(input, { version: "v3" })` with `run.output` / `run.messages` / `run.subgraphs` / `run.values` projections and `run.interrupted` / `run.interrupts` plus second-turn `new Command({ resume })` (04-examples.md:103-134).
7. Serve and consume remotely — scaffold with `create-langgraph path/to/app`, edit `src/agent/graph.ts` exporting `graph = createReactAgent(...)`, set `.env`, run `npx @langchain/langgraph-cli dev` (API `http://localhost:2024`, Studio `https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024`) (03-docs.md:87-90); register assistants in `langgraph.json` (`simple-tool-graph: ./src/agents/simple-tool-graph.ts:graph`, etc., 07-examples.md:26353; `"ai_elements": "./agent.ts:agent"`, `node_version: 22`, `env: .env`, 07-examples.md:899) (04-examples.md:135-179); frontends call `useStream<typeof agent>({ apiUrl, assistantId, threadId })` then `stream.submit({ messages: [new HumanMessage(...)] })` (07-examples.md:977) (04-examples.md:168).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `libs/langgraph-core/src/graph/state.ts` | 09-libs.md:53374-54781 (truncated) | `StateGraph`, `StateGraphArgs`, node specs/policies, Zod support |
| `libs/langgraph-core/src/pregel/loop.ts` | 09-libs.md:59866 (truncated) | Pregel superstep loop driving channel reads/writes |
| `libs/langgraph-core/src/pregel/index.ts` | 09-libs.md:58934 (truncated) | Pregel executor entry, compile/invoke/stream surface |
| `libs/langgraph-core/src/pregel/algo.ts`, `runner.ts`, `retry.ts`, `timeout.ts` | 09-libs.md:57171-64514 | Scheduling, task runner, retry and timeout policies |
| `libs/langgraph-core/src/channels/base.ts` | 09-libs.md:49051 (truncated) | `BaseChannel`, delta/base guards, channel contract |
| `libs/langgraph-core/src/prebuilt/react_agent_executor.ts` | 09-libs.md:56565 (truncated) | `createReactAgent`, model binding, ReAct loop |
| `libs/langgraph-core/src/prebuilt/tool_node.ts` | 09-libs.md:57042 (truncated) | `ToolNode`, `toolsCondition` routing |
| `libs/checkpoint/src/base.ts` | 09-libs.md:585-635 | `Checkpoint` shape, `BaseCheckpointSaver`, `WRITES_IDX_MAP`, metadata keys |
| `libs/checkpoint/src/memory.ts` | 09-libs.md:1334 (truncated) | `MemorySaver`, null-prototype storage, key guard |
| `libs/checkpoint/src/store/base.ts` | 09-libs.md:2833 (truncated) | `BaseStore` batch/get/put/delete/search contract |
| `libs/langgraph-supervisor/src/supervisor.ts` | 09-libs.md:93389 (truncated) | `createSupervisor`, handoff wiring, output modes |
| `libs/langgraph-swarm/src/` (`swarm.ts`, `handoff.ts`) | 09-libs.md:95492-95584, 09-libs.md:92896-93027 | `createSwarm`, `SwarmState.activeAgent`, handoff tools |
| `libs/langgraph-api/src/` (`api/`, `graph/load.mts`, `storage/ops.mts`, `stream.mts`) | 09-libs.md:23863-34611 | Deploy/server protocol, graph loading, storage ops, streaming |
| `libs/langgraph-cli/` (`utils/config.mts`, `docker/`) | 09-libs.md:40815-45268 | `build/dev/deploy/up/docker/new` commands, `Config` type |
| `libs/sdk/src/` (`client/stream/`, `stream/`, `ui/`, `react/stream.tsx`) | 09-libs.md:103222-115407 | `Client` sub-clients, transports, stateful UI streaming, hooks |
| `examples/streaming/` (`README.md`, `langgraph.json`, `src/agents/`) | 07-examples.md:26168, 07-examples.md:26353 | In-process/remote streaming harness, deployed-graph registry |
| `examples/sql-agent/sql_agent.ts` | 07-examples.md:25764-25860 | ReAct SQL agent with list-tables/schema/query tools |
| `internal/bench/src/utils.ts`, `sequential.ts`, `react_agent.ts` | 574-855, 494-547, 400-477 | Benchmark graphs, fake chat models, memory/latency helpers |
| `internal/environment_tests/docker-compose.yml`, `scripts/docker-ci-entrypoint.sh` | 909-1182 | Seven-runtime export matrix, Docker CI staging |
| `docs/mkdocs.yml`, `docs/Makefile`, `docs/_scripts/` | 9751, 28, 78-519 | Site config, notebook-copy/redirect/stats build pipeline |

## 7. Dependencies

Required first (runtime install and peer constraints stated in wiki):

| Package | Version constraint | Purpose |
|---|---|---|
| `@langchain/langgraph` | `1.4.21` (published version of `libs/langgraph-core`) (09-libs.md:47313) | Graph runtime, Pregel executor, prebuilt agents |
| `@langchain/core` | `^1.2.9` (pnpm override) (pnpm-lock.yaml:333) | Messages, runnables, chat-model base classes |
| `@langchain/langgraph-checkpoint` | `workspace:*` (pnpm override) (pnpm-lock.yaml:333) | Checkpoint/store contracts shared by backends |
| `@langchain/langgraph-sdk` | `workspace:*` (pnpm override) (pnpm-lock.yaml:333) | Client SDK consumed by apps and CLI |
| `zod` | `^4.3.5` (pnpm override) (pnpm-lock.yaml:333) | State/tool/response schema validation |
| `node` | `>=18` (checkpoint package engines) (09-libs.md:405-411); CI `22.14.0`, export matrix `node:22` | Runtime |
| `cheerio` | `^1.0.0-rc.12` (pnpm override) (pnpm-lock.yaml:333) | HTML parsing for document tooling |
| `semver` | `^7.0.0` (pnpm override) (pnpm-lock.yaml:333) | Version comparison (incl. dep-sync validator) |

Dev/build/deploy supporting:

| Package | Version constraint | Purpose |
|---|---|---|
| `pnpm` | `10.27.0` via corepack in export-test entrypoint (docker-ci-entrypoint.sh:1047-1057) | Workspace installs in Docker matrix |
| `turbo` | grouped under `vite-vitest` pattern `vite, vite-*, vitest, vitest-*, @vitest/*, rollup, esbuild, esbuild-*, turbo` (dependabot.yml:31-60) | Monorepo task runner (`build`, `test`, `test:int`) (turbo.json:725) |
| `typescript` | `typescript` in `typescript-eslint` group; root `target ES2021`, `module/moduleResolution NodeNext/nodenext`, `strict: true` (tsconfig.json:697) | Type-checking and declaration builds |
| `vitest` | `vitest` / `vitest-*` / `@vitest/*` group (dependabot.yml:31-60) | Unit, bench (`vitest bench`), memory (`NODE_OPTIONS=--expose-gc vitest run`) suites |
| `oxfmt` / `oxlint` | `printWidth: 80`, plugins `eslint, typescript, unicorn, oxc, import` (.oxfmtrc.jsonc:96, .oxlintrc.jsonc:112) | Formatting and linting |
| `@changesets/cli` | schema `https://unpkg.com/@changesets/config@4.0.0/schema.json`, `format: oxfmt` (.changeset/config.json:22-52) | Versioning and npm publishing |
| `typedoc` | `0.28.11` (Yarn patch filename `typedoc-npm-0.28.11-18b71eb2e0.patch:6`) | API-reference generation (patched renderer) |
| `uv` | `UV_VERSION = "0.9.11"` (`libs/langgraph-cli/utils/config.mts`, 09-libs.md:41749) | Python-side CLI asset handling |
| Database drivers | `database` group: `mongodb, pg, postgres, redis, better-sqlite3, testcontainers, @testcontainers/*` (dependabot.yml:31-60) | Checkpoint/store backends and integration tests |
| `pgvector/pgvector:pg16` | Docker image tag (int-test-deps-docker-compose.yml:306) | Postgres integration-test database |

## 8. CLI / Usage Surface

Entry points (library):

| Entry | Import / call |
|---|---|
| Install | `npm install @langchain/langgraph @langchain/core` (01-overview.md:30-32) |
| Graph | `new StateGraph(AgentState).addNode(...).addEdge(...).addConditionalEdges(...).compile()` (04-examples.md:38-47) |
| Prebuilt agent | `createReactAgent({ llm, tools, prompt, checkpointer, responseFormat, stateSchema })` (03-docs.md:80-82) |
| Supervisor / swarm | `createSupervisor({ agents, llm, ... })`; `createSwarm({ agents, defaultActiveAgent, ... })` (02-libs.md:109-138) |
| Execution | `graph.invoke(input)` / `graph.stream(input, config)` / `graph.streamEvents(input, { version: "v3" })` (04-examples.md:103-114, 05-internal.md:80-94) |
| Interrupt/resume | `interrupt(...)` in tool; `new Command({ resume })` in next turn (03-docs.md:87-90, 04-examples.md:133) |
| Remote client | `client.threads.stream({ assistantId })`, `thread.run.start({ input })`; `GraphRunStream` projections `messages/subgraphs/values/extensions` (04-examples.md:114-134) |
| Frontend hooks | `useStream<typeof agent>({ apiUrl, assistantId, threadId })`, `stream.submit({ messages })` from `@langchain/react` / `vue` / `svelte` / `angular` (04-examples.md:168, 04-examples.md:186-201) |
| Scaffolding | `npm install -g create-langgraph`; `create-langgraph path/to/your/app` (03-docs.md:87-90) |

CLI commands (`libs/langgraph-cli`, 09-libs.md:40815-45268):

| Command | Effect stated in wiki |
|---|---|
| `npx @langchain/langgraph-cli dev` | No-Docker local server with hot reload, in-memory plus local persistence; serves API at `http://localhost:2024`, Studio at `https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024` (03-docs.md:87-90, 03-docs.md:93-94) |
| `build` | Build Docker image for deployment (03-docs.md:93-94) |
| `up` | Local Docker server; needs LangSmith/license key (03-docs.md:93-94) |
| `dockerfile` | Regenerate Dockerfile after `langgraph.json` changes (03-docs.md:93-94) |
| `deploy` | Deploy to LangGraph Platform (02-libs.md:140-155) |
| `new` | Scaffold project via `create-langgraph` (`src/cli.ts`, `config.ts`) (02-libs.md:140-155) |
| `sysinfo` | Emit package/platform/Node/package-manager info for bug reports (`npx @langchain/langgraph-cli@latest sysinfo`) (08-github.md:41-49) |

Env-var table: see Section 4 (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY` / `OPENAI_MODEL`, `LANGSMITH_API_KEY`, `LANGGRAPH_API_URL` / `VITE_LANGGRAPH_API_URL`, `VITE_LANGGRAPH_ASSISTANT_ID`).

Config (`langgraph.json`):

| Key | Example value |
|---|---|
| `graphs` | `{ "simple-tool-graph": "./src/agents/simple-tool-graph.ts:graph", "human-in-the-loop": "./src/agents/hitl-agent.ts:agent" }` (07-examples.md:26353) |
| `node_version` | `22` (07-examples.md:899) |
| `env` | `.env` (07-examples.md:899) |

Docs build surface: `make build-docs` (`copy_notebooks.py` + `mkdocs build --strict`), `serve-docs`, `serve-clean-docs`, `generate-prebuilt-page`, `llms-text` (`docs/Makefile:28`) (03-docs.md:14-33); notebook runner `scripts/run_notebook.py filename [--title T] [--keep-env]` compiling `temp.ts` with `npx tsc` plus tsconfig flags and running with `npx node` (07-scripts.md:71-95).

## 9. Extensibility Points

- New graph behavior: subclass or compose `StateGraph` in `libs/langgraph-core/src/graph/state.ts` (09-libs.md:53374-54781); add custom channels by extending `BaseChannel` in `libs/langgraph-core/src/channels/base.ts` (09-libs.md:49051) — e.g. new reducers beyond `BinaryOperatorAggregate` / `LastValue` / `Topic` / `DeltaChannel` (02-libs.md:96-97).
- New persistence backend: extend `BaseCheckpointSaver` (`getTuple`, `list`, `put`, `putWrites`, `deleteThread`) following `MongoDBSaver` / `PostgresSaver` / `RedisSaver` / `SqliteSaver` (`libs/checkpoint-mongodb`, `-postgres`, `-redis`, `-sqlite`, 09-libs.md:6359-17465), and validate with `validate(initializer)` in `libs/checkpoint-validation` (`specTest` with `getTupleTests` / `listTests` / `putTests` / `putWritesTests` / `deltaChannelHistoryTests`, 09-libs.md:18805-18829) (02-libs.md:84-94).
- New long-term memory: implement `BaseStore.batch/get/put/delete/search` (cf. `InMemoryStore`, 09-libs.md:3082) or `BaseCache.get/set/clear` (09-libs.md:811-939); payloads must round-trip through `SerializerProtocol` (custom serde replacing `JsonPlusSerializer`, 09-libs.md:1415-1468) (02-libs.md:68-82).
- New agent pattern: wrap `createReactAgent` / `ToolNode` / `toolsCondition` from `libs/langgraph-core/src/prebuilt/index.ts` (09-libs.md:56045-56079), or add a multi-agent topology beside `createSupervisor` (`libs/langgraph-supervisor/src/supervisor.ts`, 09-libs.md:93389) and `createSwarm` (`libs/langgraph-swarm`, 09-libs.md:95492) with handoff tools from `src/handoff.ts` (09-libs.md:92896-93027) (02-libs.md:106-138).
- New serving behavior: extend `libs/langgraph-api/src/api/` (`assistants`, `threads`, `runs`, `store`, `meta`, `protocol`), `src/graph/load.mts` / `parser/`, `src/storage/ops.mts`, `src/stream.mts` (09-libs.md:23863-34611); add CLI commands beside `build/dev/deploy/up/docker/new` in `libs/langgraph-cli` backed by `docker/` helpers and `utils/config.mts` (09-libs.md:40815-45268) (02-libs.md:140-155).
- New client/framework surface: extend `Client` sub-clients (`assistants`, `threads`, `runs`, `crons`, `store`) and `src/client/stream/` transports in `libs/sdk` (09-libs.md:102068-115407), or mirror a new hook in `libs/sdk-react` / `sdk-angular` / `sdk-svelte` / `sdk-vue` `use-stream` implementations (09-libs.md:141744-190327) (02-libs.md:140-152).
- New docs/examples: add notebooks under `examples/how-tos/` (auto-copied by `docs/_scripts/copy_notebooks.py:78` with `_MANUAL` / `_HOW_TOS` / `_HIDE` routing) and register assistants in `examples/*/langgraph.json`; add redirect entries to `REDIRECT_MAP` in `docs/_scripts/notebook_hooks.py:519` when moving pages (03-docs.md:36-59).

## 10. Limitations and Gotchas

- **In-memory defaults lose data on restart.** `InMemoryStore` warns data is lost on process exit (09-libs.md:3082) and `MemorySaver` is process-local; durable runs require an explicit Postgres/MongoDB/Redis/SQLite saver plus `thread_id` config, otherwise resume, time-travel, and `interrupt` state vanish (02-libs.md:81-82, 03-docs.md:80-90).
- **Recursion/depth limits bite silently-evolving graphs.** Troubleshooting keeps dedicated `GRAPH_RECURSION_LIMIT.ipynb` (plus `INVALID_CONCURRENT_GRAPH_UPDATE`, `INVALID_GRAPH_NODE_RETURN_VALUE`, `MULTIPLE_SUBGRAPHS`, `UNREACHABLE_NODE`) notebooks (docs/docs/troubleshooting/errors/GRAPH_RECURSION_LIMIT.ipynb:8640); bench harnesses pass extreme `recursionLimit` values (`1000000000`, `20000000000`) precisely because default limits truncate long sequential or tool-loop runs (05-internal.md:36-66, 05-internal.md:80-94).
- **Many load-bearing bodies are truncated in the analysis corpus.** 199 sections in the `libs` chunk carry `(truncated, …)` markers, including `memory.ts`, `store/base.ts`, `channels/base.ts`, `graph/state.ts`, `pregel/index.ts`, `pregel/loop.ts`, `react_agent_executor.ts`, `tool_node.ts`, `supervisor.ts`, and all framework `use-stream` implementations (02-libs.md:157-158); claims about internals beyond the visible excerpts (e.g. full `notebook_hooks.py` past line 636) are not asserted (03-docs.md:50-59, 04-examples.md:203-204).
- **`dev` server is dev-only.** `langgraph-cli dev` runs without Docker with hot reload and in-memory plus local persistence and is marked dev-only; `up` (local Docker server) needs a LangSmith/license key and `dockerfile` must be regenerated after `langgraph.json` changes — skipping that step serves a stale graph set (03-docs.md:93-94).
- **Prototype-pollution guard rejects some storage keys.** `MemorySaver` storage uses null-prototype objects and `assertSafeStorageKey` rejects `__proto__` / `constructor` / `prototype` keys (CWE-1321) (09-libs.md:1026-1102); thread or key names colliding with those strings fail rather than store (02-libs.md:7).
- **Benchmark memory coverage has a known hole.** `memory.bench.test.ts` explicitly skips react-agent memory tests over a `bindTools` issue and measures heap deltas with `heapDelta` / `takeMemorySnapshot` only for sequential, slow-checkpointer (`SlowMemorySaver.delayMs` 1/5/10 ms), multi-turn same-thread, and scaling cases (internal/bench/src/memory.bench.test.ts:231-267) (05-internal.md:9).
- **Export compatibility is narrower than it looks.** The seven-Docker-service matrix (esbuild/esm/tsc/cjs/cf/vercel/vite) exercises only `StateGraph({ channels })` with a concat-messages channel plus `createReactAgent` with `FakeListChatModel`, and probes only the `@langchain/langgraph/web` and `@langchain/langgraph/prebuilt` subpaths (plus a tsc-only Zod case) — passing the matrix does not prove other entry points bundle (05-internal.md:123-164).

## 11. How It Compares to Alternatives

- **langchain-ai/langgraph (Python):** feature-parity sibling and the reference implementation the JS docs point to as the "equivalent Python library" (01-overview.md:29-32). Same graph/checkpointer/interrupt model; choice is ecosystem (PyData vs Node/browser/edge) rather than capability. JS additionally carries the `web` entry point and Vite/Next.js/Cloudflare export harnesses (05-internal.md:136-164).
- **LangChain (JS/TS):** complementary, not competing. Chunk quote: "While langchain provides integrations and composable components to streamline LLM application development, the LangGraph library enables agent orchestration" (01-overview.md:16). Use LangChain for model/tool integrations and LangGraph.js when execution needs cycles, persistence, and human gates.
- **Deep Agents (JS):** higher-level package built on LangGraph for agents that plan, use subagents, and leverage file systems (01-overview.md:29-32, 01-overview.md:50-54). Prefer it for quick-start autonomous agents; prefer raw LangGraph.js when the topology, channels, or checkpointing must be explicit.
- **General agent frameworks (e.g. CrewAI, Microsoft AutoGen) and durable-workflow engines (e.g. Temporal, Inngest, Trigger.dev):** role-based or queue-centric abstractions with their own runtimes, versus LangGraph.js channel-state Pregel execution with `Annotation`-typed state, `put`/`putWrites` checkpoint backends, and `langgraph.json`-deployed serving consumed over the SDK (02-libs.md:43-53, 02-libs.md:140-155). Frameworks optimize for fast multi-agent scaffolding; workflow engines optimize for durable background jobs; LangGraph.js optimizes for explicit, inspectable, interruptible agent graphs that run identically in-process and on the LangGraph Platform.

Positioning: LangGraph.js is the low-level durable-orchestration layer in the LangChain stack — chosen when control over state, edges, persistence, and deployment matters more than out-of-the-box agent roles, with Deep Agents above it and LangChain/LangSmith beside it (01-overview.md:13-16, 01-overview.md:50-54).

## Appendix: Selected Code Snippets

1. From-scratch agent state, tools, and graph cycle (`examples/agent_executor`, 07-examples.md:94-218, via 04-examples.md:16-47):

```ts
const AgentState = Annotation.Root({
  messages: Annotation<BaseMessage[]>({
    reducer: (x, y) => x.concat(y),
  }),
});
```

```ts
const tools = [new TavilySearch({ maxResults: 1 })];
const toolNode = new ToolNode<typeof AgentState.State>(tools);
const llm = new ChatAnthropic({
  model: "claude-3-5-sonnet-20240620",
  temperature: 0,
}).bindTools(tools);
const shouldContinue = (data: typeof AgentState.State): "executeTools" | typeof END => {
```

```ts
const workflow = new StateGraph(AgentState)
  .addNode("callModel", callModel)
  .addNode("executeTools", toolNode)
  .addEdge(START, "callModel")
  .addConditionalEdges("callModel", shouldContinue)
  .addEdge("executeTools", "callModel");
```

2. Checkpoint shape and saver contract (`libs/checkpoint/src/base.ts`, 09-libs.md:490-635, via 02-libs.md:16-53):

```ts
export interface Checkpoint<
  N extends string = string,
  C extends string = string,
> {
  /**
   * The version of the checkpoint format. Currently 4
   */
  v: number;
  /**
   * Checkpoint ID {uuid6}
   */
  id: string;
  /**
   * Timestamp {new Date().toISOString()}
   */
  ts: string;
  channel_values: Record<C, unknown>;
  channel_versions: Record<C, ChannelVersion>;
  versions_seen: Record<N, Record<C, ChannelVersion>>;
}
```

3. In-process streaming with v3 events (`examples/streaming`, 07-examples.md:30624, via 04-examples.md:103-114):

```ts
const run = await graph.streamEvents(
  { messages: [{ role: "user", content: "What is 42 * 17?" }] },
  { version: "v3" }
);
for await (const event of run) { /* event.method, event.params.namespace, event.params.data */ }
const finalState = await run.output;
```

4. Cross-framework minimal graph (`examples/ui-angular/ui-svelte/ui-vue`, 07-examples.md:32826, via 04-examples.md:186-201):

```ts
const llm = new ChatOpenAI({ model: "gpt-4o-mini" });
const schema = z.object({
  messages: z.custom<BaseMessage[]>().register(registry, MessagesZodMeta),
});
export const graph = new StateGraph(schema)
  .addNode("agent", async ({ messages }) => ({
    messages: await llm.invoke(messages),
  }))
  .addEdge(START, "agent")
  .compile();
```
