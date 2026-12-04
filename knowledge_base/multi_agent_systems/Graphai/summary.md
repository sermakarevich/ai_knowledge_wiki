# Technical Analysis: receptron/graphai

**Repository:** https://github.com/receptron/graphai
**Version analyzed:** 2.0.18
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: LLM applications require orchestration of multiple dependent calls (LLM invocations, tool calls, data transforms, human input, network fetches) with concurrency, retries, loops, and conditional branching. Sequential `await` chains under-utilize parallelism and encode control flow imperatively (`docs/guide/Async.md:1-12`).

How the repo addresses it: GraphAI defines agent workflows as declarative dataflow graphs in YAML or JSON (`README.md:18`). The `GraphAI` class in `packages/graphai` (version `2.0.18`, `packages/graphai/package.json:2-4`) validates a `GraphData` document, instantiates `StaticNode`/`ComputedNode` objects, and schedules node execution through a `TaskManager` with global plus per-label concurrency limits (`packages/graphai/src/graphai.ts:158-161`, `packages/graphai/src/task_manager.ts:46-161`). Node functions ("agents") are plain `AgentFunction` implementations supplied via an agent dictionary; the monorepo ships vanilla, data, input, service, sleeper, LLM-provider, and Node-only file agents plus filter middleware (`packages/agents/src/index.ts:1-8`, `packages/agent_filters/src/index.ts:9-19`, `agents/vanilla_agents/src/index.ts:13925-13946`).

Primary user: a TypeScript/JavaScript developer embedding agentic workflows in an application or driving them from the `graphai` CLI. The documented end-to-end use case is Mulmocast, a CLI generating podcast/video content from MulmoScript via GraphAI agents, GraphData sources, three `tools/` scripts and four `actions/` scripts (`README.md:30-42`).

## 2. High-Level Architecture

```
YAML/JSON GraphData ─► GraphAI ─► validators ─► StaticNode / ComputedNode
                            │           ▼
                            │      TaskManager (global + labels, priority queue)
                            │           ▼
                            │      ComputedNode.execute() ► agentFilter chain ► AgentFunction
                            │           ▼                                    │
inputs :node.prop ─► DataSource / propFunctions ─► namedInputs ───────────────┘
                            │
                            ▼
                 results() / errors() / transactionLogs()
                            │
         ┌──────────────────┼──────────────────┐
         │                  │                  │
         ▼                  ▼                  ▼
  @graphai/agents   @graphai/llm_agents   agent_filters middleware
  (vanilla/data/    (openai/anthropic/    (cache/http/validate/
   input/service/    gemini/groq/          stream/step-runner)
   sleeper/file)     replicate/fetch)
```

Data-flow narrative:

1. Load: graph document is loaded from YAML/JSON (`readGraphaiData` in CLI, `packages/cli/src/graphai_cli.ts:31`) and passed as `new GraphAI(graphData, agentFunctionInfoDictionary, options?)` with `GraphOptions` (`agentFilters`, `taskManager`, `bypassAgentIds`, `config`, `graphLoader`, `forceLoop`, `mapIndex`) (`packages/graphai/src/type.ts`, `packages/graphai/src/graphai.ts:158-161`).
2. Validate and construct: `validateGraphData` runs node, graph-data, per-node, agent, and relation validators in sequence (`packages/graphai/src/validator.ts:12-32`); `relationValidator` rejects unknown references, bad `update` targets, graphs with no initial runnable node, and cycles (`packages/graphai/src/validators/relation_validator.ts:6`). An injected loop-counter static node `__loopIndex` is added (`packages/graphai/src/graphai.ts:177`).
3. Schedule: `GraphAI.run(all)` seeds static-node results, rejects valueless static nodes, pushes ready nodes into the queue, and resolves with `results(all)` or rejects with the first node error (`packages/graphai/src/graphai.ts:269-304`). `TaskManager` enforces global plus optional per-label limits, dispatches by descending priority with head-of-line skip, and grants nested graphs a per-parent bypass slot (`packages/graphai/src/task_manager.ts:46-161`).
4. Execute: each ready `ComputedNode` resolves `inputs` via `DataSource` parsing (`parseNodeName`), `inputs2dataSources`, `resultsOf`/`resultOf`, and the `propFunctions` chain (`length()`, `toJSON()`, `jsonParse()`, `add()`) (`packages/graphai/src/utils/utils.ts:10`, `packages/graphai/src/utils/nodeUtils.ts:5`, `packages/graphai/src/utils/result.ts:49-86`, `packages/graphai/src/utils/prop_function.ts:157`), then runs agent filters via `next()` recursion before the wrapped agent (`packages/graphai/src/node.ts:299-323`). Readiness is decided by `isReadyNode()` (`packages/graphai/src/node.ts:210`).
5. Observe and loop: `TransactionLog` records per-node lifecycle (`initForComputedNode`, `beforeExecute`, `beforeAddTask`, `onComplete`, `onError`, `onSkipped`, `onInjected`) (`packages/graphai/src/transaction_log.ts:7`); loops re-run `initializeGraphAI` (`createNodes`, `initializeStaticNodes`) then `updateStaticNodes` re-injecting from `node.update` with the prior result (`.memo/static_node.md:34-40`).

Persistent state: none outside the process. Runtime state lives in-memory in `GraphAI` instance fields (node map, `result`/`value` per node, `TaskManager` running/queued sets) and in `TransactionLog` entries. Loop-carried state lives in static-node `value`/`result` refreshed via `update` (`.memo/static_node.md:11-12`, `.memo/static_node.md:47-48`). Optional persistence is delegated to agents/filters (e.g., `fileReadAgent`/`fileWriteAgent` with `baseDir`, `agents/vanilla_node_agents/src/node_file_agents/file_read_agent.ts:18277-18312`; cache filter with injected `getCache`/`setCache`, `agent_filters/cache_agent_filter/src/cache.ts:254`). CLI `--log <file>` writes `graph.transactionLogs()` JSON (`packages/cli/src/args.ts:4-6`).

## 3. The Agent Graph (GraphData, Nodes, DataSources)

Representation: a `GraphData` object with `version?`, `nodes`, `concurrency?`, `loop?`, `verbose?`, `retry?`, `metadata?` (`packages/graphai/src/type.ts`). Concurrency is a number or `{ global, labels? }` (`packages/graphai/src/type.ts`, `plans/feat-concurrency-per-label.md:95-113`). Loop is `{ count?, while? }` with validation `Loop: Either count or while is required in loop` / `Loop: Both count and while cannot be set` (`packages/graphai/src/validators/graph_data_validator.ts:66`). Static nodes carry `value?`, `update?`, `isResult?`, `console?`; computed nodes carry `agent`, `inputs?`, `anyInput?`, `params?`, `filterParams?`, `retry?`, `repeatUntil?`, `timeout?`, `if?`/`unless?`, `defaultValue?`, `graph?`, `graphLoader?`, `isResult?`, `priority?` (default 0), `label?`, `passThrough?`, `console?` (`packages/graphai/src/type.ts`).

Named kinds/types with file:line:

- `NodeState` — ten states `Waiting`, `Queued`, `Executing`, `ExecutingServer`, `Failed`, `TimedOut`, `Abort`, `Completed`, `Injected`, `Skipped` (`packages/graphai/src/type.ts:5`).
- `export class Node` — `nodeId`, `waitlist`, `state` (initial `NodeState.Waiting`), `result` (`packages/graphai/src/node.ts:29`).
- `export class ComputedNode extends Node` — `graphId`, `isResult`, `params`, `retryLimit`/`retryCount`, `timeout?`, `priority`, `label?`, `pendings`, `anyInput`, `dataSources`, `if`/`unless` sources (`packages/graphai/src/node.ts:79`).
- `AgentFilterInfo` — `{ name, agent, agentIds?, nodeIds?, filterParams? }` (`packages/graphai/src/type.ts`).
- `AgentFunctionContext` — `params`, `namedInputs`, `debugInfo` (`verbose`, `nodeId`, `state`, `subGraphs`, `retry`, `agentId?`, `version?`, `isResult?`), `filterParams`, `config?`, optional `forNestedGraph` (`packages/graphai/src/type.ts`).
- Shared I/O fragments `GraphAIArray`, `GraphAIText`, `GraphAIMessagePayload`, `GraphAIOnError`, `GraphAIFlatResponse` (`agents/agent_utils/src/type.ts:437-523`).
- `loopCounterKey = "__loopIndex"` (`packages/graphai/src/utils/utils.ts:158`).

Key queries: reference resolution and readiness. `parseNodeName` maps `:node.prop.sub` to `{ nodeId, propIds }` (`packages/graphai/src/utils/utils.ts:10`); `inputs2dataSources`/`dataSourceNodeIds` flatten inputs including `${:...}` templates (`packages/graphai/src/utils/nodeUtils.ts:5-25`); `getDataFromSource` walks `propIds` with `$<index>`/`$last` and `name()` prop-function calls (`packages/graphai/src/utils/data_source.ts:52`); `resultsOf`/`resultOf`/`cleanResult` resolve named inputs and `${:node...}`/`${@util}` templates (`packages/graphai/src/utils/result.ts:49-86`).

Verbatim snippet (reference parsing contract):

```typescript
export const isNamedInputs = <NamedInput = DefaultInputData>(namedInputs: NamedInput) => {
  return Object.keys(namedInputs || {}).length > 0;
};
```

(`agents/agent_utils/src/index.ts:382-434`). Migration from positional to named inputs is documented as `inputs: { name: :name.value }` with `stringTemplateAgent` placeholders changing from `${0}` to `${name}` (`docs/NamedInputs.md:26-38`, `docs/NamedInputs.md:44-58`).

## 4. LLM / External Service Integration

Providers (one agent per provider, uniform `{ text, tool, tool_calls, message, messages }` shape): `openAIAgent`/`openAIImageAgent` (`@graphai/openai_agent`, default `gpt-4o`), `anthropicAgent` (default `claude-sonnet-4-5`), `geminiAgent` (default `gemini-2.5-flash`), `groqAgent`, `replicateAgent`, `openAIFetchAgent` (raw-fetch browser variant), plus non-caller helpers `toolsAgent`/`toolsSequentialAgent`, `tokenBoundStringsAgent`, legacy `slashgptAgent` (`agents/llm_agents/src/index.ts:1841-1853`, `llm_agents/openai_agent/src/openai_agent.ts:5809-5840`, `llm_agents/anthropic_agent/src/anthropic_agent.ts:763-836`, `llm_agents/gemini_agent/src/gemini_agent.ts:2788-2850`, `llm_agents/tools_agent/src/tools_agent.ts:11264-11416`).

Required vs optional calls: the core engine calls no LLM/API. LLM calls occur only when a graph node specifies an LLM agent. `replicateAgent` is minimal non-streaming (`stream: false`) calling `replicate.run(params.model, { input: { prompt } })` (`llm_agents/replicate_agent/src/replicate_agent.ts:9691-9711`). `openAIImageAgent` calls `openai.images.generate({ model: model || "dall-e-3", prompt, n: 1, response_format: "url" })` (`llm_agents/openai_agent/src/openai_agent.ts:6092-6127`). `openAIFetchAgent` POSTs `{baseURL ?? "https://api.openai.com/v1"}/chat/completions` with raw `fetch`, parsing SSE until `[DONE]` (`llm_agents/openai_fetch_agent/src/openai_fetch_agent.ts:8058-8132`). `wikipediaAgent` and `fetchAgent`/`vanillaFetchAgent` are the non-LLM external-service agents (`agents/service_agents/src/fetch_agent.ts:2584-2676`, `agents/service_agents/src/wikipedia_agent.ts:2791-2818`).

Configuration precedence for LLM agents is `inputs` > `params` > `config`; `model` may come from any layer, but transport/credential keys (`apiKey`, `baseURL`, `apiVersion`, `stream`, `dataStream`, `forWeb`) are read from `config`/`params` only, never `inputs` (`llm_agents/README.md:31-56`, `plans/fix-llm-agent-inputs-schema.md:285-294`).

Env vars:

| Variable | Consumer |
|---|---|
| `OPENAI_API_KEY` | `openAIAgent`, `openAIFetchAgent`, tutorial Hello World (`docs/Tutorial.template.md:20-32`) |
| `ANTHROPIC_API_KEY` | `anthropicAgent` (`agents/llm_agents/README.md:1599-1607`) |
| `GOOGLE_GENAI_API_KEY` | `geminiAgent`, asserted at runtime (`llm_agents/gemini_agent/src/gemini_agent.ts:2764-2766`) |
| `GROQ_API_KEY` | `groqAgent` (`llm_agents/groq_agent/src/groq_agent.ts:3929-3931`) |
| `REPLICATE_API_TOKEN` | `replicateAgent` (`llm_agents/replicate_agent/src/replicate_agent.ts:9713-9732`) |

Streaming never happens inside the agent alone: agents emit `response.created` / `response.in_progress` / `response.completed` through `filterParams.streamTokenCallback`, consumed by `streamAgentFilterGenerator` (`llm_agents/README.md:28-29,93-116`, `agent_filters/stream_agent_filter/src/stream.ts:1847`). Azure detection routes `*.openai.azure.com` baseURLs to `AzureOpenAI` with default `apiVersion 2025-04-01-preview` (`llm_agents/openai_agent/src/openai_agent.ts:5809-5840`).

## 5. The Graph Execution Pipeline

1. `new GraphAI(graphData, agentFunctionInfoDictionary, options?)` — validates via `validateGraphData(graphData, [...Object.keys(agentFunctionInfoDictionary), ...this.bypassAgentIds])` (`packages/graphai/src/graphai.ts:158-161`), then `validateAgent(agentFunctionInfoDictionary)` (`packages/graphai/src/graphai.ts:158-161`); constructs `TaskManager` from `graphData.concurrency ?? defaultConcurrency` where `defaultConcurrency = 8` and `graphDataLatestVersion = 0.5` (`packages/graphai/src/graphai.ts:29-30`, `packages/graphai/src/graphai.ts:146-161`); injects `[loopCounterKey]: { value: 0, update: ":__loopIndex.add(1)" }` (`packages/graphai/src/graphai.ts:177`).
2. `getAgentFunctionInfo(agentId, nodeId?)` — returns registered info, null-agent stub for bypass ids, or throws `No agent: ...` (`packages/graphai/src/graphai.ts:183`).
3. `pushQueue(node)` — calls `node.beforeAddTask()` then `taskManager.addTask(node, ...)` (`packages/graphai/src/graphai.ts:259`).
4. `GraphAI.run(all = false)` — seeds static results, rejects valueless static nodes (`Static node(s) must have value...`), pushes ready nodes, resolves/rejects via `onComplete` (`packages/graphai/src/graphai.ts:269-304`).
5. `ComputedNode.isReadyNode()` + `agentFilterHandler next()` — readiness gate (`packages/graphai/src/node.ts:210`); filter chain recursion before wrapped agent (`packages/graphai/src/node.ts:299-323`).
6. `TaskManager.addTask / onComplete / prepareForNesting / restoreAfterNesting` — priority-descending insert with head-of-line skip, slot release and drain, nested-graph bypass slot (`packages/graphai/src/task_manager.ts:46-161`).
7. `results(all)` / `errors()` / `asString()` / `abort(isChild)` / `isRunning()` — `results` returns `isResult` nodes (or all minus loop counter) (`packages/graphai/src/graphai.ts:211`); `errors` collects computed-node errors (`packages/graphai/src/graphai.ts:224`); `asString` emits one `nodeId: state ...` line per node (`packages/graphai/src/graphai.ts:204`); `abort` resets pendings, clears transaction ids, resets task manager (`packages/graphai/src/graphai.ts:304`); `isRunning` delegates to `taskManager.isRunning(graphId)` (`packages/graphai/src/graphai.ts:327`).
8. `injectValue(nodeId, result)` / `transactionLogs()` — manual static-node result injection (`APIDocument.md:29-32`); log retrieval (`APIDocument.md:24-27`).

Validators run inside step 1 via `validateGraphData(data, agentIds)` (`packages/graphai/src/validator.ts:12`) chaining `graphNodesValidator` (`packages/graphai/src/validators/graph_data_validator.ts:47`), `graphDataValidator` (`packages/graphai/src/validators/graph_data_validator.ts:66`), `nodeValidator` (`packages/graphai/src/validators/nodeValidator.ts:4`), `staticNodeValidator` (`packages/graphai/src/validators/static_node_validator.ts:4`), `computedNodeValidator` (`packages/graphai/src/validators/computed_node_validator.ts:4`), `agentValidator` (`packages/graphai/src/validators/agent_validator.ts:3`), `relationValidator` (`packages/graphai/src/validators/relation_validator.ts:6`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `packages/graphai/src/graphai.ts` | `158-161,177,183,204,211,224,259,269-327` | `GraphAI` class: validate, construct nodes/TaskManager, queue, run, results/errors/abort |
| `packages/graphai/src/node.ts` | `29,79,210,299-323` | `Node`/`ComputedNode`, readiness, filter-chain execution |
| `packages/graphai/src/task_manager.ts` | `46-161` | Global + per-label concurrency, priority HoL-skip dispatch, nesting bypass |
| `packages/graphai/src/type.ts` | `5` + GraphData/NodeData/AgentFilterInfo/Context | All graph, node, filter, context type shapes |
| `packages/graphai/src/validator.ts` | `12-32` | `validateGraphData` / `validateAgent` sequencing |
| `packages/graphai/src/validators/relation_validator.ts` | `6` | Unknown refs, bad updates, no-entry-node, cycle rejection |
| `packages/graphai/src/utils/utils.ts` | `10,86,158` | `parseNodeName`, `agentInfoWrapper`, `isComputedNodeData`, `loopCounterKey` |
| `packages/graphai/src/utils/result.ts` | `49-86` | `resultsOf`/`resultOf`/`cleanResult` template resolution |
| `packages/graphai/src/transaction_log.ts` | `7` | Per-node lifecycle log records |
| `packages/agents/src/index.ts` | `1-8` | `@graphai/agents` bundle re-exporting six libraries |
| `agents/vanilla_agents/src/graph_agents/map_agent.ts` | `12866-12899` | `mapAgent` nested-graph fan-out over `rows` |
| `llm_agents/openai_agent/src/openai_agent.ts` | `5809-5900,6092-6127` | OpenAI/Azure/Ollama handling, streaming, image generation |
| `llm_agents/tools_agent/src/tools_agent.ts` | `11264-11416` | Parallel/sequential LLM tool-call loops via nested agents |
| `agent_filters/cache_agent_filter/src/cache.ts` | `224,239,254-261` | Pure/impure memoization with sorted-key sha256 |
| `agent_filters/http_client_agent_filter/src/http_client.ts` | `729,760,791-795` | Server offload POST + `___END___` SSE protocol |
| `packages/cli/src/graphai_cli.ts` | `23-31` | CLI wiring: agents, graph load, stream filter, run, JSON print |
| `src/markdown.ts` | `1,3-37` | `${...}` template expansion for tutorial/README docs |
| `docs/.vitepress/config.mts` | `4,10-17,38-53,56-100` | Website title, sitemap, sidebars, search, `srcExclude` |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `js-sha256` | `^1.0.0` | Cache-filter default key hashing (`agent_filters/cache_agent_filter/package.json:199`) |
| `ajv` | `^8.20.0` | Named-input schema validation (`agent_filters/namedinput_validator_agent_filter/package.json:1002`) |
| `@inquirer/input` | `^5.1.6` | Interactive prompt in `textInputAgent` and `consoleStepRunner` (`agents/input_agents/src/text_input_agent.ts:1488-1503`, `agent_filters/step_runner_agent_filter/package.json:1369`) |
| `vitepress` | `^1.6.4` | Documentation website build (`docs/package.json:15-19`) |
| `deepmerge` | not versioned in wiki | Object merging in `dataObjectMergeTemplateAgent` / `sleepAndMergeAgent` (`agents/data_agents/src/data_object_merge_template_agent.ts:1082-1091`) |
| `xml2js` | not versioned in wiki | `type: xml` parsing in legacy `fetchAgent` (`agents/service_agents/src/fetch_agent.ts:2602-2676`) |
| `openai` SDK (`OpenAI`, `AzureOpenAI`) | not versioned in wiki | `openAIAgent` completions + streaming + images |
| `groq-sdk` | not versioned in wiki | `groqAgent` completions (`llm_agents/groq_agent/src/groq_agent.ts`) |
| `replicate` | not versioned in wiki | `replicateAgent.run(model, { input })` |
| `slashgpt` (`ChatSession`/`ChatConfig`) | not versioned in wiki | Legacy `slashgptAgent`, maintenance mode |
| `tiktoken` (`cl100k_base`) | not versioned in wiki | Token-budget packing in `tokenBoundStringsAgent` (default limit 5000) |

## 8. CLI / Usage Surface

Entry points:

| Entry | Form |
|---|---|
| Library | `yarn add @graphai/agents` then `new GraphAI(graph_data, agents)` + `graph.run()` (`packages/agents/README.md:7,14-20`) |
| CLI binary | `@receptron/graphai_cli`, `main()` in `packages/cli/src/graphai_cli.ts:31`, installed via `npm i -g @receptron/graphai_cli`, run as `graphai hello.yaml` with `OPENAI_API_KEY=sk-...` (`docs/Tutorial.template.md:20-32`) |
| Lite client | `@receptron/graphai_lite` `Conductor.computed(nodes, func, options)` (`packages/lite/src/index.ts:31`) |
| Doc generator | `@receptron/agentdoc` binary (`lib/run.js` → `main(process.cwd())`, `packages/agentdoc/src/agentdoc.ts:123`) |
| Samples | `cd packages/samples/` + `yarn run sample ./src/tools/home.ts` (`Collaboration.md:31-36`) |

Commands (CLI flags, `packages/cli/src/args.ts:4-6`):

| Flag | Meaning |
|---|---|
| `-l/--list`, `-d/--detail`, `-s/--sample` | List agents / agent detail / sample (option mode) |
| `-v/--verbose` | Verbose log via `callbackLog` |
| `-a/--all` | Return all results, not just `isResult` nodes |
| `-m/--mermaid` | Print mermaid diagram instead of running |
| `--yaml` / `--json` | Dump loaded graph data |
| `--log <file>` | Write `graph.transactionLogs()` JSON to file |
| `-i/--injectValue` | `key=value` pairs injected into static nodes |

Env-var table: see Section 4 (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GOOGLE_GENAI_API_KEY`, `GROQ_API_KEY`, `REPLICATE_API_TOKEN`); setup writes them into repo-root `.env` which is git-ignored (`.gitignore:7`, `Collaboration.md:12-20`).

Config tables:

| `GraphOptions` field | Type |
|---|---|
| `agentFilters` | `AgentFilterInfo[] \| undefined` |
| `taskManager` | `TaskManager \| undefined` |
| `bypassAgentIds` | `string[] \| undefined` |
| `config` | `ConfigDataDictionary` |
| `graphLoader` | `GraphDataLoader` |
| `forceLoop` | `boolean` |
| `mapIndex` | `number` |

(`packages/graphai/src/type.ts`, `packages/graphai/src/graphai.ts:158-161`). LLM `config` holds credentials/endpoints; `params` holds per-node model/options; `inputs` holds runtime dataflow values with precedence `inputs` > `params` > `config` (`llm_agents/README.md:31-56`).

## 9. Extensibility Points

| Extension | Where to extend |
|---|---|
| New node function | Export an `AgentFunction` with `agent` + `name` (+ `samples`, `inputSchema`) and add it to the agent dictionary passed to `new GraphAI`; general-purpose agents belong in personal repos or `graphai-agents`, not monorepo PRs (`agents/README.md:6-35`) |
| New provider LLM agent | Add a package under `llm_agents/<provider>_agent/`, reuse `@graphai/llm_utils` (`flatString`, `getMergeValue`, `getMessages`, metadata helpers) (`llm_agents/llm_utils/src/index.ts:4595-4653`), normalize output to `{ text, tool, tool_calls, message, messages }` |
| Cross-cutting behavior (cache, offload, validation, streaming, stepping) | Implement `AgentFilterFunction(context, next)` and register `{ name, agent, agentIds?, nodeIds? }` in `GraphOptions.agentFilters`; compose with `agentFilterRunnerBuilder` (`agent_filters/utils/src/runner.ts:2100`) |
| Result caching | Use `cacheAgentFilterGenerator({ getCache, setCache, getCacheKey? })` (`agent_filters/cache_agent_filter/src/cache.ts:254`); mark agent `pureAgent` vs `impureAgent` for filter-managed vs agent-managed caching |
| Remote execution | Set `filterParams.server = { baseUrl, serverAgentUrlDictionary?, isDebug? }` consumed by `httpAgentFilter` (`agent_filters/http_client_agent_filter/src/http_client.ts:791`) |
| Streaming sink | Wrap with `streamAgentFilterGenerator(callback)` (`agent_filters/stream_agent_filter/src/stream.ts:1847`); bundled console/Node/SSE-client sinks in `src/console.ts:1804`, `src/node.ts:1828` |
| Step debugging | Wrap with `stepRunnerGenerator(awaitStep)` or bundled `consoleStepRunner` (`agent_filters/step_runner_agent_filter/src/step_runner_generator.ts:1415`, `agent_filters/step_runner_agent_filter/src/console_step_runner.ts:1389`) |
| Nested/sub-graph patterns | Use `mapAgent` (fan-out over `rows` with `limit`, `resultAll`, `compositeResult`, `rowKey`, `expandKeys`) (`agents/vanilla_agents/src/graph_agents/map_agent.ts:12866-12899`), `nestedAgent` (`agents/vanilla_agents/src/graph_agents/nested_agent.ts:13344-`), `workerAgent` (`agents/vanilla_agents/src/graph_agents/worker_agent.ts:13524-`), or `toolsAgent`/`toolsSequentialAgent` for tool loops (`llm_agents/tools_agent/src/tools_agent.ts:11264-11416`) |
| Docs for a new agent | Ensure the export has `agent` + `name`, then run `yarn run doc` / `yarn run monoRepoAgentDoc` / `npx agentdoc` pipeline (`packages/agentdoc/src/agentdoc.ts:123`, `src/monoRepoAgentDocs.ts:1-7`, `docs/document_generation.md:1-40`) |

## 10. Limitations and Gotchas

- **`inputs`-declared credentials are silently ignored.** `apiKey`/`baseURL`/`apiVersion`/`stream` are read from `config`/`params` only; passing `apiKey` via `inputs` fails with `Missing credentials`, and pre-fix `model` via `inputs` fell back to defaults (e.g., `gpt-4o`) (`llm_agents/README.md:31-56`, `plans/fix-llm-agent-inputs-schema.md:247-294`, `08-llm-agents.md:1804-1865`).
- **Static-node `undefined` passes validation and fails at `run`.** `graphData` `value: undefined` is not a validation error; `initializeStaticNodes` copies `value` → `result` via `injectValue`, and `run` errors when `result`/`update` is `undefined` (checked only on first run, not on loop iterations) (`.memo/static_node.md:44-45`, `.memo/static_node.md:50`).
- **`injectValue` conflates state mutation with queue management.** It updates `node.value`/`node.result`, status, logs, and queue processing in one call, so extra pre-`run` calls and external use on non-static nodes are hazardous; the memo questions whether value-update and result-set APIs should be split (`.memo/static_node.md:24-27`, `.memo/static_node.md:52-57`).
- **Streaming and tool support are uneven across providers.** Streaming requires an `isResult`-gated `streamTokenCallback` installed by `streamAgentFilterGenerator` during `NodeState.Executing` (`agent_filters/stream_agent_filter/src/stream.ts:1847-1851`); `groqAgent` streaming returns joined text only (`// maybe not suppor tool when streaming`), and `replicateAgent` never streams (`stream: false`) (`llm_agents/groq_agent/src/groq_agent.ts:4019-4034`, `llm_agents/replicate_agent/src/replicate_agent.ts:9713-9732`).
- **Provider quirks leak into graphs.** Gemini rewrites `assistant`→`model` and `system`→`user` parts, uses placeholder tool-call `id: "dummy"`, and ignores `strict` with a warning; Anthropic emulates `response_format` JSON by prepending a schema instruction to the system prompt; OpenAI sets `temperature` only for `gpt-4*` models (`llm_agents/gemini_agent/src/gemini_agent.ts:2788-2850`, `llm_agents/anthropic_agent/src/anthropic_agent.ts:763-836`, `llm_agents/openai_agent/src/openai_agent.ts:5781-5844`).
- **VitePress build silently dropped generated index pages until narrowed.** `srcExclude: ["**/README.md"]` excluded every `README.md`, producing 404s for `apiDocMd/README.html` and `agentDocs/README.html`; fix narrows exclusion to `./README.md` and `./examples/tutorial/README.md` (`plans/fix-docs-readme-404.md:199-224`, `docs/.vitepress/config.mts:38-53`).

## 11. How It Compares to Alternatives

- **LangGraph (LangChain):** stateful agent graphs with checkpointer persistence and explicit edge/conditional-edge programming model; GraphAI instead uses declarative YAML/JSON `GraphData` with `DataSource` references and in-memory static-node loop state, no built-in checkpointer.
- **Temporal / workflow engines:** durable execution with event histories, retries, and worker fleets; GraphAI provides in-process `TaskManager` concurrency, per-node `retry`/`timeout`/`repeatUntil`, and transaction logs, but durability ends at process exit unless a cache/file agent externalizes state.
- **Prefect / Airflow-style DAG runners:** schedule-oriented DAG execution with deployment/infra management; GraphAI targets sub-second agentic fan-out (`mapAgent`), LLM tool loops, and streaming token callbacks rather than cron/scheduled data pipelines.
- **Node-RED / visual flow programmers (incl. Grapys GUI):** message-passing visual wiring; GraphAI is the code-first counterpart (TypeScript agents + `AgentFunctionContext`) with the Grapys GUI as the optional visual layer (`README.md:66-67`).

Positioning: GraphAI occupies the declarative in-process dataflow niche — smaller than a durable workflow platform, more structured than ad-hoc `Promise.all` chains, with its differentiators being the `GraphData` reference/prop-function expression language, the `AgentFilterFunction(context, next)` middleware chain, and per-label concurrency for LLM rate-limit control.

## Appendix: Selected Code Snippets

1. Engine construction — validate, then wire scheduling (`packages/graphai/src/graphai.ts:158-161`):

```typescript
validateGraphData(graphData, [...Object.keys(agentFunctionInfoDictionary), ...this.bypassAgentIds]);
validateAgent(agentFunctionInfoDictionary);

this.taskManager = options.taskManager ?? new TaskManager(graphData.concurrency ?? defaultConcurrency);
```

2. Loop-counter injection (`packages/graphai/src/graphai.ts:177`):

```typescript
[loopCounterKey]: { value: 0, update: `:${loopCounterKey}.add(1)` },
```

3. Cache filter — pure vs impure paths (`agent_filters/cache_agent_filter/src/cache.ts:254`):

```typescript
export const cacheAgentFilterGenerator = (cacheRepository: {
  setCache: CacheAgentFilterSetCache;
  getCache: CacheAgentFilterGetCache;
  getCacheKey?: CacheAgentFilterGetCacheKey;
}) => {
  const { getCache, setCache, getCacheKey } = cacheRepository;
  const cacheAgentFilter: AgentFilterFunction = async (context, next) => {
    if (context.cacheType === "pureAgent" || context.cacheType === undefined) {
      const cacheKey = getCacheKey ? getCacheKey(context) : getDefaultCacheKey(context);
      const cache = await getCache(cacheKey);
      if (cache) {
        return cache;
      }
      const result = await next(context);
      await setCache(cacheKey, result);
      return result;
    }

    if (context.cacheType === "impureAgent") {
      context.filterParams.cache = {
        getCache,
        setCache,
        getCacheKey: getDefaultCacheKey,
      };
    }
    return next(context);
  };
  return cacheAgentFilter;
};
```

4. Stream filter — `isResult`- and `Executing`-gated callback install (`agent_filters/stream_agent_filter/src/stream.ts:1847`):

```typescript
export const streamAgentFilterGenerator = <T>(callback: (context: AgentFunctionContext, data: T) => void) => {
  const streamAgentFilter: AgentFilterFunction = async (context, next) => {
    if (context.debugInfo.isResult) {
      context.filterParams.streamTokenCallback = (data: T) => {
        if (context.debugInfo.state === NodeState.Executing) {
          callback(context, data);
        }
      };
    }
    return next(context);
  };
  return streamAgentFilter;
};
```
