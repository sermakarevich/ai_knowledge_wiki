[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Libs
**In one sentence:** `libs/` holds every publishable package of the repo — the LangGraph graph runtime, the checkpoint/store persistence layer and its database backends, prebuilt and multi-agent libraries, the client SDKs, and the deploy/server CLI tooling.
## Key points
- `libs/` contains the publishable npm packages: `@langchain/langgraph` (source dir `libs/langgraph-core`) (09-libs.md:47313), `@langchain/langgraph-checkpoint` (09-libs.md:405), the `checkpoint-mongodb`/`postgres`/`redis`/`sqlite` backends (09-libs.md:6222, 09-libs.md:9004, 09-libs.md:13488, 09-libs.md:17301), `checkpoint-validation` (09-libs.md:18582), `supervisor`/`swarm` (09-libs.md:92798, 09-libs.md:94990), `sdk` (09-libs.md:99392), `langgraph-api` (09-libs.md:23715) and `langgraph-cli` (09-libs.md:40730).
- `BaseCheckpointSaver` is the abstract persistence contract with `getTuple`, `list`, `put`, `putWrites`, `deleteThread` plus a default `getDeltaChannelHistory` ancestor walk for `DeltaChannel` reconstruction (09-libs.md:585, 09-libs.md:605-635, 09-libs.md:665).
- `MemorySaver` is the in-memory saver whose `storage`/`writes` use null-prototype objects and an `assertSafeStorageKey` guard rejecting `__proto__`/`constructor`/`prototype` keys (CWE-1321) (09-libs.md:1102, 09-libs.md:1026, 09-libs.md:1058).
- Long-term memory lives in `BaseStore` with `batch`/`get`/`put`/`delete`/`search` semantics, implemented in-memory by `InMemoryStore`, and all payloads go through the `SerializerProtocol` (`dumpsTyped`/`loadsTyped`), defaulting to `JsonPlusSerializer` (09-libs.md:2784, 09-libs.md:3082, 09-libs.md:1340).
- The runtime core in `libs/langgraph-core` is channels (`BaseChannel`, `DeltaChannel`), `StateGraph`, the Pregel executor (`Channel`, stream modes, `Durability`), and prebuilt agents (`createReactAgent`, `ToolNode`, `toolsCondition`) (09-libs.md:48727, 09-libs.md:49272, 09-libs.md:56045, 09-libs.md:58730, 09-libs.md:64541-64551).
- Multi-agent composition is `createSupervisor` (`agents`, `llm`, `prompt`, `responseFormat`, `outputMode`) and `createSwarm` over a `SwarmState` carrying `activeAgent`, wired with handoff tools (09-libs.md:93147, 09-libs.md:95492, 09-libs.md:95581).
- The `Client` SDK exposes `assistants`, `threads`, `runs`, `crons`, `store` sub-clients, while `langgraph-cli` (`dev`, `deploy`, `up`, `docker`) and `langgraph-api` provide local development, deployment and the serving protocol; `langgraph` itself is a re-export shim (09-libs.md:102068, 09-libs.md:41749, 09-libs.md:23254).
---
## Checkpoint base (`libs/checkpoint`)
Package `@langchain/langgraph-checkpoint`, v1.1.6, Node `>=18` (09-libs.md:405-411).

Verbatim `Checkpoint` shape (09-libs.md:490):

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

Helpers `emptyCheckpoint()` (v4, `uuid6(0)`, fresh timestamp) and `copyCheckpoint()` (shallow-copies values/versions, deep-copies `versions_seen`) are defined alongside (09-libs.md:546-568). Checkpoint IDs come from `uuid6(clockseq)` with a monotonic `(msecs, nsecs)` clock so lexicographic ordering stays stable (09-libs.md:957).

Abstract saver contract (09-libs.md:585-635):

| Method | Signature in chunk |
|---|---|
| `get` (concrete) | `async get(config: RunnableConfig): Promise<Checkpoint \| undefined>` via `getTuple` |
| `getTuple` | `abstract getTuple(config: RunnableConfig): Promise<CheckpointTuple \| undefined>` |
| `list` | `abstract list(config, options?: CheckpointListOptions): AsyncGenerator<CheckpointTuple>` with `CheckpointListOptions = { limit?, before?, filter? }` |
| `put` | `abstract put(config, checkpoint: Checkpoint, metadata: CheckpointMetadata, newVersions: ChannelVersions): Promise<RunnableConfig>` |
| `putWrites` | `abstract putWrites(config, writes: PendingWrite[], taskId: string): Promise<void>` |
| `deleteThread` | `abstract deleteThread(threadId: string): Promise<void>` |
| `getDeltaChannelHistory` (concrete, beta) | `async getDeltaChannelHistory({ config, channels }: { config: RunnableConfig; channels: string[] }): Promise<Record<string, DeltaChannelHistory>>` — walks `parentConfig` chain, returns per-channel `{ writes, seed? }` |

Framework internals in the same module (09-libs.md:776-808):

```ts
export const WRITES_IDX_MAP: Record<string, number> = {
  [ERROR]: -1,
  [SCHEDULED]: -2,
  [INTERRUPT]: -3,
  [RESUME]: -4,
};
```

`EXCLUDED_METADATA_KEYS` drops `thread_id`, `checkpoint_id`, `checkpoint_ns`, `checkpoint_map`, `langgraph_step`, `langgraph_node`, `langgraph_triggers`, `langgraph_path`, `langgraph_checkpoint_ns` from user-facing task metadata while keeping `lc_agent_name` (09-libs.md:792). `getCheckpointId(config)` reads `configurable.checkpoint_id || configurable.thread_ts || ""` (09-libs.md:804).

Serde verbatim (09-libs.md:1340):

```ts
export interface SerializerProtocol {
  dumpsTyped(data: any): Promise<[string, Uint8Array]>;
  loadsTyped(type: string, data: Uint8Array | string): Promise<any>;
}
```

`JsonPlusSerializer` reconstructs only a closed set of `lc:2` records (`Set`, `Map`, `RegExp`, `Error`, `DeltaSnapshot`, undefined); invalid records stay inert rather than executing (09-libs.md:1415-1468).

`CheckpointMetadata` carries `source: "input" | "loop" | "update" | "fork"`, `step: number`, `parents: Record<string, string>`, plus optional beta `counters_since_delta_snapshot?: Record<string, [updates, supersteps]>` backing `DeltaChannel` snapshots (09-libs.md:5687-5760).

## Store and cache (`libs/checkpoint/src/store`, `src/cache`)
`BaseStore` declares key-value storage with metadata, vector search, filtering and pagination, with `batch<Op extends Operation[]>(operations: Op): Promise<OperationResults<Op>>` as the efficient multi-op entry (09-libs.md:2784). `InMemoryStore extends BaseStore` keeps `data: Map<string, Map<string, Item>>` plus a separate `vectors` map and optional `index` config; it warns data is lost on process exit (09-libs.md:3082). `BaseCache` declares `get(keys: CacheFullKey[])`, `set(pairs with optional ttl)`, `clear(namespaces)` with `CacheFullKey = [namespace, key]`; `InMemoryCache` serializes via `serde.dumpsTyped` and expires on `ttl * 1000 + now` (09-libs.md:811-857, 09-libs.md:867-939).

## Checkpoint backends
Each backend subclasses the base contracts:

| Package | Saver class | Store class | Chunk refs |
|---|---|---|---|
| `checkpoint-mongodb` | `MongoDBSaver extends BaseCheckpointSaver` | `MongoDBStore extends BaseStore` | 09-libs.md:6359, 09-libs.md:6864 |
| `checkpoint-postgres` | `PostgresSaver extends BaseCheckpointSaver` | store under `src/store/` (`crud-operations`, `query-builder`, `search-operations`, `vector-operations`, `ttl-manager`) | 09-libs.md:9173, 09-libs.md:9683-11509 |
| `checkpoint-redis` | `RedisSaver extends BaseCheckpointSaver` (+ `TTLConfig`, `RedisClientType`, `ShallowRedisSaver`) | Redis store (`src/store.ts`) | 09-libs.md:13613-13681, 09-libs.md:14326 |
| `checkpoint-sqlite` | `SqliteSaver extends BaseCheckpointSaver` | n/a (saver only) | 09-libs.md:17465 |

`checkpoint-validation` is a conformance harness: `validate(initializer)` runs `specTest` with `getTupleTests`, `listTests`, `putTests`, `putWritesTests`, `deltaChannelHistoryTests` against any saver (09-libs.md:18805-18829).

## Graph runtime (`libs/langgraph-core`)
Published as `@langchain/langgraph` v1.4.21 (09-libs.md:47313). Channels in `src/channels/`: `BaseChannel<ValueType, UpdateType, CheckpointType>` with `isDeltaChannel`/`isBaseChannel` guards, `BinaryOperatorAggregate`, `DeltaChannel` reducer channel, `DynamicBarrierValue`, `EphemeralValue`, `LastValue`, `Topic`, `NamedBarrierValue`, `UntrackedValue` (09-libs.md:48694-50319). The Pregel executor in `src/pregel/` exposes `Channel`, `PregelInputType`/`PregelOutputType`, `algo.ts`, `loop.ts`, `runner.ts`, `retry.ts`, `timeout.ts`, streaming (`stream.ts`, `messages.ts`, `messages-v2.ts`) and remote execution (`remote.ts`) (09-libs.md:57171-64514). Stream/durability types (09-libs.md:64541-64551):

```ts
export type StreamMode = /* "values" | "messages" | "updates" | ... */;
export type Durability = "exit" | "async" | "sync";
```

`StateGraph` is built in `src/graph/state.ts` with `StateGraphArgs`, node specs/policies, Zod schema support (`src/graph/zod/`), and message helpers (`messages_annotation.ts`, `messages_reducer.ts`) (09-libs.md:53374-54781).

## Prebuilt and multi-agent (`prebuilt`, `supervisor`, `swarm`, `cua`)
`src/prebuilt/index.ts` re-exports `createAgentExecutor`, `createFunctionCallingExecutor`, `createReactAgent` + `createReactAgentAnnotation`, `ToolExecutor`, `ToolNode` + `toolsCondition`, human-interrupt types, and `withAgentName` (09-libs.md:56045-56079). Internal model binding helpers are `_shouldBindTools`, `_bindTools`, `_getModel` (09-libs.md:56346-56526).

Supervisor params verbatim (excerpt, 09-libs.md:93147):

```ts
export type CreateSupervisorParams<AnnotationRootT, StructuredResponseFormat> = {
  agents: (CompiledStateGraph<...> | CompiledStateGraph<any, any, string, any, any> | RemoteGraph)[];
  llm: LanguageModelLike;
  tools?: (StructuredToolInterface | RunnableToolLike | DynamicTool)[];
  prompt?: CreateReactAgentParams["prompt"];
  responseFormat?: InteropZodType<...> | { prompt: string; schema: ... } | Record<string, unknown>;
  stateSchema?: AnnotationRootT;
  contextSchema?: AnnotationRootT;
  outputMode?: OutputMode; // "full_history" | "last_message"
  addHandoffMessages?: boolean;      // default true
  addHandoffBackMessages?: boolean;  // defaults to addHandoffMessages
  supervisorName?: string;
  ...
};
```

Swarm state and factory (09-libs.md:95419, 09-libs.md:95492, 09-libs.md:95581):

```ts
const SwarmState = Annotation.Root({
  ...MessagesAnnotation.spec,
  activeAgent: Annotation<string>,
});
export { createSwarm, addActiveAgentRouter, SwarmState };
```

`CreateSwarmParams` takes `agents: CompiledStateGraph[]`, `defaultActiveAgent: string`, optional `stateSchema`; a `stateSchema` missing `activeAgent` throws, unnamed/duplicate agents throw (09-libs.md:95492-95584). Handoffs come from `createHandoffTool` / `createHandoffBackMessages` in `src/handoff.ts` (09-libs.md:92896-93027). `langgraph-cua` wires a computer-use agent graph (`callModel`, `createVMInstance`, `takeComputerAction` nodes routing on tool outputs) (09-libs.md:91199-91260).

## SDKs (`libs/sdk`, framework bindings)
`@langchain/langgraph-sdk` `Client<TStateType, TUpdateType, TCustomEventType>` fields verbatim (09-libs.md:102068):

```ts
public assistants: AssistantsClient;
public threads: ThreadsClient<TStateType, TUpdateType>;
public runs: RunsClient<TStateType, TUpdateType, TCustomEventType>;
public crons: CronsClient;
public store: StoreClient;
public "~ui": UiClient;
```

Streaming internals live in `src/client/stream/` (transports `http`/`websocket`, `queue`, subagent/subgraph handles, media/messages projections) and stateful UI streaming in `src/stream/` (`controller.ts`, `submit-coordinator.ts`, `root-message-projection.ts`) plus `src/ui/` (`manager.ts`, `orchestrator.ts`, `subagents.ts`) and React hooks (`src/react/stream.tsx`, `use-stream`) (09-libs.md:103222-115407). Framework bindings `@langchain/react` (`use-stream.ts`, `selectors.ts`), `@langchain/angular` (`use-stream.ts`), `@langchain/svelte` (`use-stream.svelte.ts`), `@langchain/vue` (`use-stream.ts`) mirror the same stream/selectors/subagents surface (09-libs.md:141744, 09-libs.md:150625, 09-libs.md:167033, 09-libs.md:180389).

## Server, CLI, scaffolding
`libs/langgraph-api` is the deploy/server protocol: `src/api/` (`assistants`, `threads`, `runs`, `store`, `meta`, `protocol`), `src/protocol/service.mts` + `session/`, graph loading/parsing (`src/graph/load.mts`, `parser/`), storage ops (`src/storage/ops.mts`), streaming (`src/stream.mts`), CLI spawn (`src/cli/`) (09-libs.md:23863-34611). `libs/langgraph-cli` commands are `build`, `dev` (+ `dev.python`), `deploy`, `up`, `docker`, `new`, backed by `docker/` helpers and `utils/config.mts` (`Config` type, `UV_VERSION = "0.9.11"`) (09-libs.md:40815-45268, 09-libs.md:41749). `libs/create-langgraph` scaffolds projects (`src/cli.ts`, `config.ts`, analytics) (09-libs.md:21532-22616); `libs/langgraph-ui` bundles UI artifacts (`api.mts`, `bundler.mts`) (09-libs.md:96040-96330). The `langgraph` package is a canonical-name shim: `export * from "@langchain/langgraph"` (09-libs.md:23252-23266).

## Truncated files in this chunk
199 sections carry a `(truncated, …)` marker, so claims above avoid their hidden bodies; load-bearing cuts include `libs/checkpoint/src/memory.ts` (09-libs.md:1334), `libs/checkpoint/src/store/base.ts` (09-libs.md:2833), `libs/langgraph-core/src/channels/base.ts` (09-libs.md:49051), `src/graph/state.ts` (09-libs.md:53767), `src/pregel/index.ts` (09-libs.md:58934), `src/pregel/loop.ts` (09-libs.md:59866), `src/prebuilt/react_agent_executor.ts` (09-libs.md:56565), `src/prebuilt/tool_node.ts` (09-libs.md:57042), `libs/langgraph-supervisor/src/supervisor.ts` (09-libs.md:93389), `libs/checkpoint-postgres/src/index.ts` (09-libs.md:9488), `libs/checkpoint-redis/src/index.ts` (09-libs.md:13931), `libs/sdk/src/stream/controller.ts` (09-libs.md:117596), `src/stream/submit-coordinator.ts` (09-libs.md:126255), `src/ui/manager.ts` (09-libs.md:130889), `src/ui/orchestrator.ts` (09-libs.md:133466), and the framework `use-stream` implementations (09-libs.md:150625, 09-libs.md:164539, 09-libs.md:176972, 09-libs.md:190327); remaining cuts are CHANGELOGs, specs, and `*.test.*`/`*.int.test.*` fixtures.

**Covers:** `libs/checkpoint`, `libs/checkpoint-mongodb`, `libs/checkpoint-postgres`, `libs/checkpoint-redis`, `libs/checkpoint-sqlite`, `libs/checkpoint-validation`, `libs/create-langgraph`, `libs/langgraph` (shim), `libs/langgraph-api`, `libs/langgraph-cli`, `libs/langgraph-core` (channels, graph, pregel, prebuilt, state, stream), `libs/langgraph-cua`, `libs/langgraph-supervisor`, `libs/langgraph-swarm`, `libs/langgraph-ui`, `libs/sdk`, `libs/sdk-angular`, `libs/sdk-react`, `libs/sdk-svelte`, `libs/sdk-vue`
