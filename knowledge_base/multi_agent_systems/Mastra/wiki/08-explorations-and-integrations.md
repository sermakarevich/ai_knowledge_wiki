[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Explorations and Integrations
**In one sentence:** This component holds Mastra's non-shipped design spikes (`explorations/`: agent-network/Ralph-Wiggum autonomy, PubSub batching, durable agents, LongMemEval memory benchmark, orchestrator analysis) plus the shipped third-party tool integrations (`integrations/`: BrightData/Parallel/Perplexity/Tavily web search-fetch, LiveKit voice, OpenCode observational-memory plugin).
## Key points
- `explorations/agent-network-vs-ralph-wiggum.md:7` contrasts Agent Network (multi-agent orchestration with LLM routing and LLM self-assessed completion) against Ralph Wiggum (single agent in a loop with external programmatic validation such as `npm test` / `npm run build`), and proposes merging them via a `validation: { checks, strategy, mode }` option on the network loop (`explorations/agent-network-vs-ralph-wiggum.md:189`).
- `explorations/network-validation-bridge.ts:29` implements that merge as `ValidationCheck`/`ValidationResult`, `NetworkValidationConfig` (`strategy: 'all' | 'any'`, `mode: 'verify' | 'override' | 'llm-fallback'`), check factories `testsPass`/`buildSucceeds`/`lintPasses`/`typeChecks`/`customCheck`/`fileExists`/`fileContains` (`explorations/network-validation-bridge.ts:110`), and `createValidationTools()` (`run-tests`, `run-build`, `run-lint`) for the routing agent to call (`explorations/network-validation-bridge.ts:340`).
- `explorations/batching-spec.md:31` ships opt-in per-subscription PubSub batching (`subscribe(topic, cb, { group, batch: { maxSize, maxWaitMs, minIntervalMs, isImmediate, coalesce } })`) with a `PubSub.supportsNativeBatching` capability flag (`explorations/batching-spec.md:110`), natively honored only by `EventEmitterPubSub` via `BatchPolicy` + `AckHandleBuffer`, with `CachingPubSub` as transparent passthrough (`explorations/batching-spec.md:125`).
- `explorations/durable-agent.md:15` defines three durable patterns — `createDurableAgent` (resumable streams only), `createEventedAgent` (streams + fire-and-forget workflow-engine execution), `createInngestAgent` (streams + Inngest checkpointed execution) — on `DurableAgent` (`stream`/`prepare`/`resume`/`observe`) with PubSub event streaming, a stream adapter, and `POST /agents/:agentId/observe` + `POST /agents/:agentId/resume-stream` server endpoints (`explorations/durable-agent.md:83`).
- `explorations/longmemeval/README.md:5` implements the LongMemEval long-term-memory benchmark (500 questions over six `QuestionType`s in `explorations/longmemeval/src/data/types.ts:3`) as `@mastra/longmemeval` with `DatasetLoader` (`explorations/longmemeval/src/data/loader.ts:10`), per-type judge prompts in `longmemeval-metric.ts` (`explorations/longmemeval/src/evaluation/longmemeval-metric.ts:20`), `prepare`/`run`/`investigate` CLI commands, and memory configs `full-history`/`last-k`/`semantic-recall`/`working-memory`/`combined` (`explorations/longmemeval/README.md:125`).
- `explorations/orchestrator-report.md:5` proposes splitting workflow orchestration (next-step decisions) from step execution (running step code over `POST /api/workflows/:workflowId/runs/:runId/steps/execute`), recording that `MastraWorker` subclasses + `MASTRA_WORKERS` filter + push-capable PubSub shipped while `WorkerSubsystem`, hook-mode transports, and durable timers did not (`explorations/orchestrator-report.md:20`).
- `integrations/brightdata/src/client.ts:130`, `integrations/parallel/src/search.ts:40`, `integrations/perplexity/src/client.ts:50`, and `integrations/tavily/src/client.ts:8` follow one shape per vendor: env-keyed client factory (`BRIGHTDATA_API_TOKEN`, `PARALLEL_API_KEY` via lazy client, `PERPLEXITY_API_KEY`/`PPLX_API_KEY`, `TAVILY_API_KEY`) plus `create*Tool` wrappers (`brightdata-search`/`brightdata-fetch`, `parallel-search`/`parallel-extract`, `perplexity-search`, `tavily-search`/`tavily-extract`/`tavily-crawl`/`tavily-map`), while `integrations/livekit/src/bridge.ts:1` bridges `agent.stream()` to LiveKit TTS per turn and `integrations/opencode/src/index.ts:50` embeds `ObservationalMemory` in OpenCode via `.opencode/mastra.json` + LibSQL storage.
---
## Agent network vs Ralph Wiggum autonomy
Verbatim comparison (`explorations/agent-network-vs-ralph-wiggum.md:7`):

| Aspect | Agent Network | Ralph Wiggum |
|---|---|---|
| **Purpose** | Multi-agent orchestration with dynamic routing | Single agent autonomous iteration |
| **Completion Check** | LLM-based ("evaluate if task is complete") | Programmatic (tests pass, build succeeds) |
| **Primitive Selection** | LLM decides (agent, workflow, or tool) | Same agent handles everything |
| **Context Strategy** | Full conversation history in memory | Sliding window of iteration results |
| **Routing** | Dynamic per-iteration | Fixed (single agent) |
| **Validation** | Self-assessment | External verification |
| **Best For** | Reasoning tasks, coordination | Mechanical tasks, verifiable outcomes |

Agent Network loop (`explorations/agent-network-vs-ralph-wiggum.md:90`):
```typescript
mainWorkflow
  .dountil(networkWorkflow, async ({ inputData }) => {
    return inputData.isComplete || (maxIterations && inputData.iteration >= maxIterations);
  })
  .then(finalStep)
  .commit();
```
Completion schema is LLM-judged (`explorations/agent-network-vs-ralph-wiggum.md:65`): `z.object({ isComplete: z.boolean(), finalResult: z.string(), completionReason: z.string() })`. Ralph Wiggum loop is `while :; do cat PROMPT.md | claude ; done` with `npm test` / `npm run build` / `npm run lint` as the gate (`explorations/agent-network-vs-ralph-wiggum.md:118`).

Proposed merge, option 1 (`explorations/agent-network-vs-ralph-wiggum.md:189`):
```typescript
const result = await agent.network(messages, {
  maxIterations: 50,
  validation: {
    checks: [testsPassing('npm test'), buildSucceeds('npm run build'), lintClean('npm run lint')],
    strategy: 'all',
    mode: 'verify',
  },
});
```
with `mode: 'verify' | 'override' | 'llm-only'` (`explorations/agent-network-vs-ralph-wiggum.md:200`).

### Validation bridge (`network-validation-bridge.ts`)
Config (`explorations/network-validation-bridge.ts:41`):
```typescript
export interface NetworkValidationConfig {
  checks: ValidationCheck[];
  strategy: 'all' | 'any';
  mode: 'verify' | 'override' | 'llm-fallback';
  timeout?: number;
  parallel?: boolean;
}
```
`runValidation` short-circuits sequential runs (`explorations/network-validation-bridge.ts:300`): break on first failure for `'all'`, first pass for `'any'`; parallel runs `Promise.all(config.checks.map(check => check.check()))`. Factories default to `testsPass('npm test', { timeout: 300000 })`, `buildSucceeds('npm run build', { timeout: 600000 })`, `lintPasses('npm run lint', { timeout: 120000 })`, `typeChecks('npx tsc --noEmit', { timeout: 300000 })` (`explorations/network-validation-bridge.ts:110`).

### Scorer-based completion (`ralph-wiggum-loop-integration.md`)
Status line is `> **Status: IMPLEMENTED** - The Agent Network with completion scorers IS the autonomous loop` (`explorations/ralph-wiggum-loop-integration.md:3`). Completion checks are `MastraScorer`s returning `0`/`1` via `createScorer` (`explorations/ralph-wiggum-loop-integration.md:25`); `run.input` is `CompletionContext` (`iteration`, `originalTask`, `selectedPrimitive`, `primitiveResult`, `messages`), and config is `{ scorers?: MastraScorer[], strategy?: 'all' | 'any', timeout?: number, parallel?: boolean, onComplete? }` (`explorations/ralph-wiggum-loop-integration.md:190`). Stream events are `network-validation-start` (`checksCount`) and `network-validation-end` (`passed`, per-scorer `score`) (`explorations/ralph-wiggum-loop-integration.md:280`).

### Prototype (`ralph-wiggum-loop-prototype.ts`)
`AutonomousLoopConfig` (`explorations/ralph-wiggum-loop-prototype.ts:27`): `prompt`, `completion: CompletionChecker`, `maxIterations`, `maxTokens?`, `iterationDelay?`, `contextWindow?`, `onIteration?`, `onIterationStart?`. Helpers `testsPassing('npm test')`, `buildSucceeds('npm run build')`, `lintClean('npm run lint')`, `outputContains(pattern)`, `allCheckersPassing(...checkers)` (`explorations/ralph-wiggum-loop-prototype.ts:75`); the workflow builds each turn's prompt from the last 5 iteration results (`explorations/ralph-wiggum-loop-prototype.ts:195`).

## PubSub batching spec
Shipped call shape (`explorations/batching-spec.md:31`):
```typescript
await pubsub.subscribe(topic, cb, {
  group: 'active-run',
  batch: { maxSize: 8, maxWaitMs: 1500, minIntervalMs: 500, isImmediate, coalesce },
});
```
`SubscribeBatchOptions` (`explorations/batching-spec.md:75`):
```typescript
export interface SubscribeBatchOptions {
  maxSize?: number;
  maxWaitMs?: number;
  minIntervalMs?: number;
  isImmediate?: (event: Event) => boolean;
  coalesce?: (events: Event[]) => Event[];
  maxBufferSize?: number;
  overflow?: 'drop-oldest' | 'drop-newest' | 'coalesce-or-drop-oldest';
}
```

| Parameter | Meaning (`explorations/batching-spec.md:87`) |
|---|---|
| `maxSize` | Flush when buffer holds this many events |
| `maxWaitMs` | Flush when oldest event waited this long; timer starts on empty→non-empty |
| `minIntervalMs` | Min wall time between deliveries; holds even if `maxSize`/`maxWaitMs` fire |
| `isImmediate(event)` | Per-event escape hatch; flush on publish subject to `minIntervalMs` |
| `coalesce(events)` | Applied pre-delivery; must return a subset **by reference** or the batch is dropped+acked as a contract violation |
| `maxBufferSize` | Overflow trigger, default `256`; immediate events never dropped |
| `overflow` | `'coalesce-or-drop-oldest'` (default), `'drop-oldest'`, `'drop-newest'` |

Delivery is N consecutive `cb(event, ack, nack)` invocations in publish order on one tick — no `Event[]` batch API, no `BatchingPubSub` wrapper (`explorations/batching-spec.md:99`). `EventEmitterPubSub.supportsNativeBatching` returns `true` with per-`cb` `AckHandleBuffer` + `BatchPolicy`; `CachingPubSub` forwards `options.batch` and mirrors the inner flag, so wrapping a non-native inner silently delivers unbatched (`explorations/batching-spec.md:125`).

## Durable agents
Three patterns (`explorations/durable-agent.md:15`): `createDurableAgent({ agent })` (resumable streams), `createEventedAgent({ agent, pubsub })` (streams + workflow-engine fire-and-forget), `createInngestAgent({ agent, inngest })` (streams + Inngest checkpointing). `DurableAgent` methods are `stream()` (prepare+execute), `prepare()` (serializable workflow input + run registry), `resume()` (suspended execution), `observe(runId, { offset })` (replay via `CachingPubSub`) (`explorations/durable-agent.md:25`); `EventedAgent` returns after `prepare()` while the loop runs in a background workflow (`explorations/durable-agent.md:32`). Steps are `createDurableLLMExecutionStep` / `createDurableToolCallStep` / `createDurableLLMMappingStep` / `createDurableScorerExecutionStep` (`explorations/durable-agent.md:36`); registries are per-agent `RunRegistry`, `ExtendedRunRegistry`, and module-level `globalRunRegistry` (TTLCache, 10 min TTL, 1000 cap, `dispose` → `entry.cleanup()`) (`explorations/durable-agent.md:43`). Server routes are `POST /agents/:agentId/observe` (SSE + `offset` replay) and `POST /agents/:agentId/resume-stream` (`explorations/durable-agent.md:83`).

## LongMemEval benchmark (`explorations/longmemeval`)
Package `@mastra/longmemeval` (`explorations/longmemeval/package.json:2`), engines `node >= 22.13.0`, deps include `@mastra/core`, `@mastra/memory`, `@mastra/rag`, `commander`, `fastq` (`explorations/longmemeval/package.json:29`). Question types (`explorations/longmemeval/src/data/types.ts:3`):
```typescript
export type QuestionType =
  | 'single-session-user' | 'single-session-assistant' | 'single-session-preference'
  | 'temporal-reasoning' | 'knowledge-update' | 'multi-session';
```
Datasets: `longmemeval_s` (~115k tokens/question, 30–40 sessions), `longmemeval_m` (~1.5M tokens/question, 500 sessions), `longmemeval_oracle` (evidence sessions only) (`explorations/longmemeval/README.md:142`). Memory configs (`explorations/longmemeval/README.md:125`): `full-history`, `last-k` (last 20 messages), `semantic-recall`, `working-memory`, `combined`. Run variants (`explorations/longmemeval/src/config.ts:25`): `quick` (10 questions), `full`, `full-fast`, `full-slow`, `rip` (20/20 concurrency), `sample` (10/type stratified), `sample-comb` (comb stride/offset). CLI (`explorations/longmemeval/USAGE.md:40`): `prepare -d -c [--subset] [--output]`, `run -d -m -c [--subset] [--concurrency] [--prepared-data] [--output]`, plus `stats`/`evaluate`/`report`/`investigate`/`tokens`/`sessions`. The judge (`explorations/longmemeval/src/evaluation/longmemeval-metric.ts:20`) copies the official per-type prompts verbatim (abstention yes/no, temporal off-by-one leniency, knowledge-update accepts stale+updated, preference rubric leniency) behind `createScorer`. Investigation workflow stages are `pending → investigated → fix-implemented → synced` with `pnpm investigate --list/--next/--done/--fixed/--sync/--trace/--search-original` (`explorations/longmemeval/docs/INVESTIGATION_WORKFLOW.md:12`). `DatasetLoader` reads `data/<dataset>.json` with `loadDataset`/`loadByType`/`loadSubset`/`getDatasetStats` (`explorations/longmemeval/src/data/loader.ts:10`).

## Orchestrator report
Proposed split (`explorations/orchestrator-report.md:60`): the Orchestrator keeps WEP decision logic (`processWorkflowStart/StepEnd/Suspend/Resume/Fail/Cancel`, parent-child maps, execution-path arithmetic, forEach/parallel joins, abort controllers) and replaces `processWorkflowStepRun` with `POST /api/workflows/:workflowId/runs/:runId/steps/execute`. Status section (`explorations/orchestrator-report.md:5`) records shipped (`OrchestrationWorker`/`SchedulerWorker`/`BackgroundTaskWorker`, `MASTRA_WORKERS` filter + `Mastra.startWorkers(name?)`, `InProcessStrategy`/`HttpRemoteStrategy` via `MASTRA_STEP_EXECUTION_URL`, push-capable `PubSub.supportedModes`, `Mastra.handleWorkflowEvent`, `POST /api/workflows/events`, Redis-Streams PubSub, `mastra worker` CLI) vs diverged (no `WorkerSubsystem`, no hook/push-transport/`StateManager`/`JoinTracker`, no `@mastra/orchestrator` package, worker auth via existing `experimental_auth`) vs future (durable timers, more broker adapters, `mastra worker temporal`) (`explorations/orchestrator-report.md:20`).

## Search/fetch integrations
Common shape: `getXClient(config?)` resolving the key from env, `createXSearchTool`/`createXExtractTool`/etc. via `createTool({ id, description, inputSchema, outputSchema, execute })`, and `createXTools(config?)` bundling them.

| Package | Client entry | Env key | Tools |
|---|---|---|---|
| `@mastra/brightdata` | `getBrightDataClient` (`integrations/brightdata/src/client.ts:130`): `https://api.brightdata.com/request`, zones `sdk_serp`/`sdk_unlocker`, timeout `120_000` (`integrations/brightdata/src/client.ts:1`) | `BRIGHTDATA_API_TOKEN` (+ `BRIGHTDATA_SERP_ZONE`, `BRIGHTDATA_WEB_UNLOCKER_ZONE`) | `webSearch` (`brightdata-search`: Google SERP → `{ link, title, description }`, `currentPage`; `integrations/brightdata/src/search.ts:10`), `webFetch` (`brightdata-fetch`: URL → Markdown via Web Unlocker; `integrations/brightdata/src/fetch.ts:10`) |
| `@mastra/parallel` | `createLazyParallelClient` (`integrations/parallel/src/client.ts:1`) over `parallel-web` | `PARALLEL_API_KEY` (lazy client) | `parallel-search` (`searchQueries`, `objective`, `mode: turbo/fast/basic/advanced`, ISO-3166 `location`, `includeDomains`/`excludeDomains` ≤200 combined, `afterDate` YYYY-MM-DD; `integrations/parallel/src/search.ts:40`), `parallel-extract` (`urls` 1–20, `fullContent`, `fetchPolicy{maxAgeSeconds≥600, timeoutSeconds, disableCacheFallback}`; `integrations/parallel/src/extract.ts:10`) |
| `@mastra/perplexity` | `perplexitySearchRequest(body, options?)` (`integrations/perplexity/src/client.ts:50`), `DEFAULT_BASE_URL = 'https://api.perplexity.ai'` (`integrations/perplexity/src/client.ts:1`) | `PERPLEXITY_API_KEY` then `PPLX_API_KEY` | `perplexity-search` (`query`, `maxResults` 1–20, `searchDomainFilter` allow-or-deny-not-both, `searchRecencyFilter: hour/day/week/month/year`, date filters m/d/yyyy; `integrations/perplexity/src/search.ts:10`) |
| `@mastra/tavily` | `getTavilyClient` (`integrations/tavily/src/client.ts:8`): `tavily({ ...config, apiKey, clientName: 'mastra' })` | `TAVILY_API_KEY` | `tavilySearch` (depth `basic/advanced/fast/ultra-fast`, `maxResults` 1–20, `includeAnswer`, `includeRawContent: false/'markdown'/'text'`, `timeRange: day/week/month/year`; `integrations/tavily/src/search.ts:10`), `tavilyExtract` (1–20 URLs; `integrations/tavily/src/extract.ts:10`), `tavilyCrawl`/`tavilyMap` (`maxDepth`, `maxBreadth`, path/domain select/exclude regexes; `integrations/tavily/src/crawl.ts:10`, `integrations/tavily/src/map.ts:10`) |

## LiveKit voice + OpenCode memory plugin
LiveKit (`@mastra/livekit`, `integrations/livekit/docs/workflow-entrypoint-design.md:10`): today every voice reply comes from `agent.stream()` in `MastraVoiceAgent.llmNode` (`src/bridge.ts`); the draft adds a per-turn workflow reply generator behind a `VoiceTurnContext { messages, chatCtx, memory, requestContext, tracingContext, abortSignal }` seam (`integrations/livekit/docs/workflow-entrypoint-design.md:90`), run-to-completion per turn with no suspend/resume. `src/bridge.ts` (`integrations/livekit/src/bridge.ts:20`) also owns `DisclosureReminder` (periodic AI re-disclosure with injectable clock) and `prependText` (leading-chunk TTS pause, barge-in-cancellable).
OpenCode (`@mastra/opencode`, `integrations/opencode/src/index.ts:50`): plugin reads `.opencode/mastra.json` (`model`, `observation.messageTokens`, `reflection.observationTokens`, `storagePath` default `.opencode/memory/observations.db`), stores via `LibSQLStore` → `ObservationalMemory`, converts all OpenCode part types (text, tool-invocation, file, image, reasoning; skips `data-om-*`), bootstraps on `session.created`, and reshapes context pre-model (`integrations/opencode/src/index.ts:100`).

## Truncation note
The chunk cuts content instead of showing full files; do not infer beyond what is quoted above. Cut files include: `explorations/agent-network-vs-ralph-wiggum.md`, `explorations/batching-spec.md`, `explorations/durable-agent.md`, `explorations/longmemeval/src/cli.ts`, `explorations/longmemeval/src/commands/investigate.ts`, `explorations/longmemeval/src/commands/prepare.ts`, `explorations/longmemeval/src/commands/reconcile.ts`, `explorations/longmemeval/src/commands/run.ts`, `explorations/longmemeval/src/commands/tokens.ts`, `explorations/longmemeval/src/config.ts`, `explorations/longmemeval/src/processors/observation-semantic-filter.ts`, `explorations/longmemeval/src/storage/benchmark-store.ts`, `explorations/network-validation-bridge.ts`, `explorations/orchestrator-report.md`, plus the integrations CHANGELOG/docs/worker/test bodies (notably `integrations/brightdata/CHANGELOG.md`, `integrations/livekit/CHANGELOG.md`, `integrations/livekit/docs/workflow-entrypoint-design.md`, `integrations/livekit/src/worker.ts`, `integrations/opencode/src/index.ts`, `integrations/parallel/src/search.ts`).

**Covers:** `explorations/agent-network-vs-ralph-wiggum.md`, `explorations/batching-spec.md`, `explorations/durable-agent.md`, `explorations/longmemeval/`, `explorations/network-validation-bridge.ts`, `explorations/orchestrator-report.md`, `explorations/ralph-wiggum-loop-integration.md`, `explorations/ralph-wiggum-loop-prototype.ts`, `integrations/brightdata/`, `integrations/livekit/`, `integrations/opencode/`, `integrations/parallel/`, `integrations/perplexity/`, `integrations/tavily/`
