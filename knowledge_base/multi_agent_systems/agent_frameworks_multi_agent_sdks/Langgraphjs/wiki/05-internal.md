[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# internal
**In one sentence:** `internal/` holds non-shipped developer tooling — a vitest graph benchmark suite (`internal/bench`) and a Docker-driven export-compatibility matrix (`internal/environment_tests`) that verify `StateGraph`/`createReactAgent` work across module systems and runtimes.
## Key points
- `internal/bench` is a private (`"private": true`) vitest benchmark package `@langchain/langgraph-benchmark` with `bench`, `bench:memory`, and `bench:throughput` scripts (internal/bench/package.json:1-12).
- `createSequential(numberNodes: number)` builds a linear chain of `node_0…node_N` no-op nodes from `__start__` to `__end__` on `MessagesAnnotation` for throughput/scale tests (internal/bench/src/sequential.ts:494-518).
- `reactAgent(nTools: number, checkpointer?: MemorySaver)` builds a `createReactAgent({ llm: model, tools: [testTool], checkpointSaver: checkpointer })` agent backed by `FakeToolCallingChatModel` with `nTools` canned tool-call `AIMessage`s plus a final answer (internal/bench/src/react_agent.ts:400-443).
- `internal/bench/src/utils.ts` provides `runGraph(graph, input)`, `runFirstEventLatency(graph, input)`, `gatherIterator(i)`, `takeMemorySnapshot()`, `measureMemory(fn)`, `formatBytes(bytes)`, and `runMultiTurnMemoryProfile(graphFactory, turnInputs, options?)` plus `FakeToolCallingChatModel` with `sleep`, `responses`, `thrownErrorString`, `toolStyle`, `structuredResponse` fields (internal/bench/src/utils.ts:574-585,598-631,770-816,823-855).
- `memory.bench.test.ts` measures heap deltas via `heapDelta(fn)` and `takeMemorySnapshot()` across sequential steps (50/200/500), slow-checkpointer delays (1/5/10 ms via `SlowMemorySaver.delayMs`), multi-turn same-thread growth (10/30 turns), and scaling (10–500 steps), explicitly skipping react-agent memory tests over a `bindTools` issue (internal/bench/src/memory.bench.test.ts:231-245,261-267,343-345).
- `internal/environment_tests` defines seven Docker services (`test-exports-esbuild`, `-esm`, `-tsc`, `-cjs`, `-cf`, `-vercel`, `-vite`) plus a `success` gate depending on all seven completing successfully, each mounting `libs/langgraph`, `langgraph-core`, `checkpoint`, `sdk`, `sdk-react`, `sdk-vue`, `sdk-svelte`, `sdk-angular` (internal/environment_tests/docker-compose.yml:909-1040).
- Every export-test app exercises the same surface — `StateGraph({ channels: graphState })` with `messages: { value: (x, y) => x.concat(y), default: () => [] }` plus `START → test → END` and `createReactAgent({ llm: model, tools })` with `FakeListChatModel` and `SanFranciscoWeatherTool (name = "current_weather")` — via ESM `import`, CJS `require`, dynamic `import()`, `tsc`, `esbuild`, Vite, Next.js, and Cloudflare Worker harnesses (internal/environment_tests/test-exports-cjs/src/index.mjs:1530-1549,internal/environment_tests/test-exports-cjs/src/require.js:1655-1674,internal/environment_tests/test-exports-cf/src/index.ts:1310-1336).
---
## Bench harness (`internal/bench/`)
Benchmark package metadata and entry docs (internal/bench/README.md:9-17, internal/bench/package.json:22-45):

```json
{
  "name": "@langchain/langgraph-benchmark",
  "version": "0.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "bench": "vitest bench",
    "bench:memory": "NODE_OPTIONS=--expose-gc vitest run src/memory.bench.test.ts",
    "bench:throughput": "vitest bench src/index.bench.test.ts"
  }
}
```

| Script | Command (internal/bench/package.json:28-32) |
|---|---|
| `bench` | `vitest bench` |
| `bench:memory` | `NODE_OPTIONS=--expose-gc vitest run src/memory.bench.test.ts` |
| `bench:throughput` | `vitest bench src/index.bench.test.ts` |

Throughput suite `src/index.bench.test.ts` (internal/bench/src/index.bench.test.ts:58-136) benchmarks `sequential_10`, `sequential_1000`, `react_agent_10x`, `react_agent_100x` each with and without `new MemorySaver()` checkpointer, plus `sequential_1000_first_event_latency` and compilation (`createSequential(1000).compile()`, `reactAgent(100)`), and large-state payloads built by `createLargeDataset(outerCount, innerCount)`:

```ts
export function createSequential(numberNodes: number) {
  const builder = new StateGraph(MessagesAnnotation) as StateGraph<...>;
  const noop = () => { return {}; };
  let prevNode = "__start__";
  for (let i = 0; i < numberNodes; i += 1) {
    const name = `node_${i}`;
    builder.addNode(name, noop);
    builder.addEdge(prevNode, name);
    prevNode = name;
  }
  builder.addEdge(prevNode, "__end__");
  return builder;
}
```

```ts
export function reactAgent(nTools: number, checkpointer?: MemorySaver) {
  const testTool = tool(
    ({ query }) => `result for query: ${query}`.repeat(10),
    { name: `tool_${uuid()}`, description: "A test tool",
      schema: z.object({ query: z.string().describe("The query parameter") }) }
  );
  const model = new FakeToolCallingChatModel({ responses: [...] });
  return createReactAgent({ llm: model, tools: [testTool], checkpointSaver: checkpointer });
}
```

Standalone `main()` debug harnesses compile a 3000-node sequential graph (`recursionLimit: 20000000000`) and a 100-tool react agent on `thread_id: "1"`, time `graph.stream(input, config)` with `console.time("stream")`, and hold the process open 1h when `inspector.url()` is set (internal/bench/src/sequential.ts:523-547, internal/bench/src/react_agent.ts:448-477).

Vitest config forces serial execution with a 5-minute timeout (internal/bench/vitest.config.ts:890-904):

```ts
export default defineConfig({
  test: {
    globals: true, fileParallelism: false, maxConcurrency: 1,
    include: ["**/*.test.ts"], testTimeout: 300_000,
    benchmark: { include: ["**/*.test.ts"] },
  },
});
```

## Bench utilities and memory profiling (`internal/bench/src/utils.ts`, `memory.bench.test.ts`)
Core run helpers (internal/bench/src/utils.ts:574-596):

```ts
export const runGraph = async (graph: AnyStateGraph, input: Record<string, unknown>) => {
  const results = await gatherIterator(
    graph.stream(input, { configurable: { thread_id: randomUUID() }, recursionLimit: 1000000000 })
  );
  return results.length;
};
export const runFirstEventLatency = async (graph: AnyStateGraph, input: Record<string, unknown>) => {
  const iterator = await graph.stream(input, { configurable: { thread_id: randomUUID() }, recursionLimit: 1000000000 });
  await iterator.next();
};
```

`FakeToolCallingChatModel extends BaseChatModel` (internal/bench/src/utils.ts:598-631) takes exact fields:

| Parameter | Type / default (internal/bench/src/utils.ts:614-630) |
|---|---|
| `sleep` | `number`, default `50` |
| `responses` | `BaseMessage[] \| undefined` |
| `thrownErrorString` | `string \| undefined` |
| `toolStyle` | `"openai" \| "anthropic" \| "bedrock" \| "google"`, default `"openai"` |
| `structuredResponse` | `Record<string, unknown> \| undefined` |

It cycles `responses[this.idx % responses.length]`, optionally throws `thrownErrorString`, sleeps `this.sleep`, emits string content via `runManager?.handleLLMNewToken`, and implements `bindTools(tools: BindToolsInput[])` (simplified openai/anthropic+google/bedrock specs) and `withStructuredOutput<RunOutput>()` via `RunnableLambda.from` (internal/bench/src/utils.ts:637-724).

Memory helpers (internal/bench/src/utils.ts:740-816):

```ts
export function takeMemorySnapshot(): MemorySnapshot {
  if (typeof globalThis.gc === "function") { globalThis.gc(); }
  const m = process.memoryUsage();
  return { heapUsed: m.heapUsed, heapTotal: m.heapTotal, rss: m.rss, external: m.external, arrayBuffers: m.arrayBuffers };
}
export function formatBytes(bytes: number): string { /* B / KB / MB with sign */ }
export async function measureMemory(fn: () => Promise<void>): Promise<MemoryDelta> { /* before/after takeMemorySnapshot */ }
export async function runMultiTurnMemoryProfile(graphFactory, turnInputs, options?: { checkpointer?: MemorySaverType }) { /* same thread_id, snapshots per turn, heapUsed deltas */ }
```

`SlowMemorySaver extends MemorySaver` adds `delayMs: number` and sleeps before `put(...args: Parameters<MemorySaver["put"]>)` and `putWrites(...args: Parameters<MemorySaver["putWrites"]>)` (internal/bench/src/memory.bench.test.ts:231-245).

## Export-compatibility matrix (`internal/environment_tests/`)
`docker-compose.yml` (internal/environment_tests/docker-compose.yml:909-1040) runs each `test-exports-*` package in `node:22` (Vercel pair add `PUPPETEER_SKIP_DOWNLOAD`/`PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD`) via `bash /scripts/docker-ci-entrypoint.sh`, gated by a `success: alpine:3.14 / echo "Success"` service with `service_completed_successfully` on all seven.

| Test package | `build` / `test` scripts |
|---|---|
| `test-exports-esbuild` (internal/environment_tests/test-exports-esbuild/package.json:1778-1782) | `build: tsc`; `test:esm: esbuild --bundle src/* --outdir=dist-esm --platform=node --format=esm ... --supported:top-level-await=true && bash ./entrypoint.sh dist-esm`; `test:cjs: esbuild --bundle src/*.cjs --outdir=dist-cjs --platform=node --format=cjs ...` |
| `test-exports-esm` (internal/environment_tests/test-exports-esm/package.json:2045-2053) | `test:esm: tsx src/index.ts`; `test:cjs: node src/require.cjs`; `test:cjs:import: node src/import.cjs`; `test:entrypoints: node src/entrypoints.js`; `test:ts: node dist/index.js` |
| `test-exports-cjs` (internal/environment_tests/test-exports-cjs/package.json:1426-1434) | `test:esm: node src/index.mjs`; `test:cjs: node src/require.js`; `test:cjs:import: node src/import.js`; `test:entrypoints: node src/entrypoints.js`; `test:ts: node dist/index.js` |
| `test-exports-tsc` (internal/environment_tests/test-exports-tsc/package.json:2315-2320) | `build: tsc -p tsconfig.json`; `test:tsc: node dist/main.js`; `test:zod: node dist/zod.js` |
| `test-exports-cf` (internal/environment_tests/test-exports-cf/package.json:1220-1226) | `build: wrangler deploy --dry-run --outdir=dist`; `test: vitest run **/*.unit.test.ts`; `test:integration: vitest run **/*.int.test.ts` |
| `test-exports-vercel` (internal/environment_tests/test-exports-vercel/package.json:2618-2623) | `dev: next dev`; `build: next build`; `start: next start`; `test: eslint src/` |
| `test-exports-vite` (internal/environment_tests/test-exports-vite/package.json:3409-3414) | `dev: vite`; `build: vite build`; `preview: vite preview`; `test: tsc` |

Canonical smoke pattern repeated in every harness (internal/environment_tests/test-exports-esm/src/index.ts:2157-2203):

```ts
import { END, START, StateGraph, StateGraphArgs } from "@langchain/langgraph/web";
import { createReactAgent } from "@langchain/langgraph/prebuilt";
const graphState: StateGraphArgs<any>["channels"] = {
  messages: { value: (x: HumanMessage[], y: HumanMessage[]) => x.concat(y), default: () => [] },
};
const graph = new StateGraph({ channels: graphState })
  .addNode("test", async () => {})
  .addEdge(START, "test")
  .addEdge("test", END);
const compiledGraph = graph.compile();
```

All entrypoint probes assert the same two subpath exports (internal/environment_tests/test-exports-esbuild/src/entrypoints.js:1807-1810):

```js
import * as graph from "@langchain/langgraph/web";
import * as prebuilt from "@langchain/langgraph/prebuilt";
```

```js
const graph = require("@langchain/langgraph/web");
const prebuilt = require("@langchain/langgraph/prebuilt");
```

Zod entrypoint is covered only by `test-exports-tsc/src/zod.ts` via `withLangGraph(WeatherSchema, { default: () => ({...}), reducer: { fn: (_, b) => b } })` on `new StateGraph(WeatherGraphState)` (internal/environment_tests/test-exports-tsc/src/zod.ts:2410-2470). Vercel covers three surfaces — browser page button `runGraph`, `hello-serverless.ts` (`res.status(200).json`), and `hello-edge.ts` (`runtime: "edge"`, `new NextResponse(stream, {...text/event-stream...})`) (internal/environment_tests/test-exports-vercel/src/pages/index.tsx:2857-2906,internal/environment_tests/test-exports-vercel/src/pages/api/hello-serverless.ts:2782-2837,internal/environment_tests/test-exports-vercel/src/pages/api/hello-edge.ts:2702-2761). Cloudflare worker asserts `resp.ok` and `text.startsWith("Hello")` (internal/environment_tests/test-exports-cf/src/index.int.test.ts:1264-1271). Vite wires the same graph behind `setupChain(element: HTMLButtonElement)` on `#chain` click (internal/environment_tests/test-exports-vite/src/chain.ts:3448-3501).

## Docker CI entrypoint (`internal/environment_tests/scripts/docker-ci-entrypoint.sh`)
Runs with `set -euxo pipefail`, `CI=true`, `NODE_OPTIONS="--max-old-space-size=6144"` and pins `pnpm@10.27.0` via corepack (internal/environment_tests/scripts/docker-ci-entrypoint.sh:1047-1057); copies the test package minus `node_modules|dist|dist-cjs|dist-esm|build|.next|.turbo` into `/app`, stages `libs/langgraph`, `langgraph-core`, `checkpoint`, `sdk`, `sdk-react`, `sdk-vue`, `sdk-svelte`, `sdk-angular`, strips `DROP_DEPS = {"@langchain/langgraph-checkpoint-postgres", "@langchain/langgraph-checkpoint-sqlite", "@langchain/langgraph-api", "@langchain/build", "deepagents", "langchain"}` from workspace `package.json`s, pins the test app's `@langchain/core` to the local `langgraph-core` peer/dev version, then runs `pnpm install --prod --link-workspace-packages`, `pnpm build`, `pnpm test` (internal/environment_tests/scripts/docker-ci-entrypoint.sh:1061-1182). No truncated files were noted in this chunk.

**Covers:** `internal/bench/README.md`, `internal/bench/package.json`, `internal/bench/tsconfig.json`, `internal/bench/vitest.config.ts`, `internal/bench/src/index.bench.test.ts`, `internal/bench/src/memory.bench.test.ts`, `internal/bench/src/react_agent.ts`, `internal/bench/src/sequential.ts`, `internal/bench/src/utils.ts`, `internal/environment_tests/docker-compose.yml`, `internal/environment_tests/scripts/docker-ci-entrypoint.sh`, `internal/environment_tests/test-exports-cf/`, `internal/environment_tests/test-exports-cjs/`, `internal/environment_tests/test-exports-esbuild/`, `internal/environment_tests/test-exports-esm/`, `internal/environment_tests/test-exports-tsc/`, `internal/environment_tests/test-exports-vercel/`, `internal/environment_tests/test-exports-vite/` (75 source files in chunk 08-internal).
