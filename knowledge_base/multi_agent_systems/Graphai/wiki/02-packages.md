> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Packages
**In one sentence:** `packages/` holds the GraphAI runtime itself — the `graphai` async dataflow engine plus its agent bundles, filter bundle, doc generator, CLI, lite client, samples, and test utilities.
## Key points
- `packages/graphai` (version `2.0.18`) is the asynchronous dataflow execution engine: the `GraphAI` class validates graph data, builds `StaticNode`/`ComputedNode` objects, and schedules work through a `TaskManager` (`packages/graphai/package.json:2-4`, `packages/graphai/src/graphai.ts:158-161`).
- The engine defaults to `defaultConcurrency = 8` and `graphDataLatestVersion = 0.5`, warns on a missing version number, and validates before constructing the `TaskManager` so users see a `ValidationError` instead of an internal guard message (`packages/graphai/src/graphai.ts:29-30`, `packages/graphai/src/graphai.ts:146-161`).
- `GraphAI.run(all)` seeds static-node results, rejects valueless static nodes, pushes ready nodes into the queue, and resolves with `results(all)` or rejects with the first node error (`packages/graphai/src/graphai.ts:269-304`).
- Node readiness, data references (`:nodeId.prop`), and result plumbing are resolved through `DataSource` parsing (`parseNodeName`), `inputs2dataSources`, `resultsOf`/`resultOf`, and the `propFunctions` chain for `length()`, `toJSON()`, `jsonParse()`, `add()`, and similar suffix calls (`packages/graphai/src/utils/utils.ts:10`, `packages/graphai/src/utils/nodeUtils.ts:5`, `packages/graphai/src/utils/result.ts:49-86`, `packages/graphai/src/utils/prop_function.ts:157`).
- `TaskManager` enforces a global concurrency limit plus optional per-label limits, dispatches queued tasks by descending priority with head-of-line skip, and grants nested graphs a per-parent bypass slot to avoid label deadlocks (`packages/graphai/src/task_manager.ts:46-161`).
- `validateGraphData` runs the node, graph-data, per-node, agent, and relation validators in sequence, and `relationValidator` additionally rejects unknown references, bad `update` targets, graphs with no initial runnable node, and cyclic graphs (`packages/graphai/src/validator.ts:12-32`, `packages/graphai/src/validators/relation_validator.ts:6`).
- The surrounding bundles are thin compositions: `@graphai/agents` re-exports six agent libraries, `@graphai/agent_filters` re-exports nine filter utilities, `@receptron/agentdoc` generates READMEs and per-agent docs, `@receptron/graphai_cli` runs graph files from the shell, `@receptron/graphai_lite` offers a minimal promise-based `Conductor`, and `@receptron/test_utils` provides YAML/JSON graph test runners (`packages/agents/src/index.ts:1-8`, `packages/agent_filters/src/index.ts:9-19`, `packages/agentdoc/src/agentdoc.ts:123`, `packages/cli/src/args.ts:4-6`, `packages/lite/src/index.ts:1-31`, `packages/test_utils/src/test_runner.ts:17-45`).
---
## `packages/graphai/` — execution engine
The package entry point (`packages/graphai/package.json:2-4`):

```json
{
  "name": "graphai",
  "version": "2.0.18",
  "description": "Asynchronous data flow execution engine for agentic AI apps.",
```

Public surface re-exported from `packages/graphai/src/index.ts:1-55`: `GraphAI`, `defaultConcurrency`, `graphDataLatestVersion`, all `AgentFunction*`/`GraphData`/`NodeData` types, `NodeState`, `TransactionLog`, `defaultAgentInfo`, `agentInfoWrapper`, `sleep`, `parseNodeName`, `debugResultKey`, `ValidationError`, `GraphAILogger`, and `TaskManager`.

### `GraphAI` class (`packages/graphai/src/graphai.ts`)
Constructed as `new GraphAI(graphData, agentFunctionInfoDictionary, options?)`, where `GraphOptions` is (`packages/graphai/src/type.ts`):

| Option | Type |
|---|---|
| `agentFilters` | `AgentFilterInfo[] \| undefined` |
| `taskManager` | `TaskManager \| undefined` |
| `bypassAgentIds` | `string[] \| undefined` |
| `config` | `ConfigDataDictionary` |
| `graphLoader` | `GraphDataLoader` |
| `forceLoop` | `boolean` |
| `mapIndex` | `number` |

Construction validates first, then wires scheduling (`packages/graphai/src/graphai.ts:158-161`):

```typescript
validateGraphData(graphData, [...Object.keys(agentFunctionInfoDictionary), ...this.bypassAgentIds]);
validateAgent(agentFunctionInfoDictionary);

this.taskManager = options.taskManager ?? new TaskManager(graphData.concurrency ?? defaultConcurrency);
```

Every graph gets an injected loop-counter static node (`packages/graphai/src/graphai.ts:177`):

```typescript
[loopCounterKey]: { value: 0, update: `:${loopCounterKey}.add(1)` },
```

Core public API (all in `packages/graphai/src/graphai.ts`):

| Method | Line | Behavior in chunk |
|---|---|---|
| `results(all)` | :211 | returns results of `isResult` nodes (or all, minus the loop counter) |
| `errors()` | :224 | collects `error` from computed nodes |
| `run(all = false)` | :269 | seeds static results, rejects valueless static nodes (`Static node(s) must have value...`), pushes ready nodes, resolves/rejects via `onComplete` |
| `abort(isChild)` | :304 | resets pendings, clears transaction ids, resets the task manager |
| `isRunning()` | :327 | delegates to `taskManager.isRunning(this.graphId)` |
| `pushQueue(node)` | :259 | calls `node.beforeAddTask()` then `taskManager.addTask(node, ...)` |
| `getAgentFunctionInfo(agentId, nodeId?)` | :183 | returns registered info, a null-agent stub for bypass ids, or throws `No agent: ...` |
| `asString()` | :204 | one `nodeId: state ...` line per node |

### `type.ts` — graph and node shapes (`packages/graphai/src/type.ts`)
`NodeState` starts at `packages/graphai/src/type.ts:5` with ten states: `Waiting`, `Queued`, `Executing`, `ExecutingServer`, `Failed`, `TimedOut`, `Abort`, `Completed`, `Injected`, `Skipped`.

`GraphData` fields: `version?`, `nodes`, `concurrency?` (number or `{ global, labels? }`), `loop?` (`{ count?, while? }`), `verbose?`, `retry?`, `metadata?`. Static nodes carry `value?`, `update?`, `isResult?`, `console?`; computed nodes carry `agent`, `inputs?`, `anyInput?`, `params?`, `filterParams?`, `retry?`, `repeatUntil?`, `timeout?`, `if?`/`unless?`, `defaultValue?`, `graph?`, `graphLoader?`, `isResult?`, `priority?` (default 0), `label?`, `passThrough?`, `console?`.

`AgentFilterInfo` is `{ name, agent, agentIds?, nodeIds?, filterParams? }`, and `AgentFunctionContext` exposes `params`, `namedInputs`, `debugInfo` (`verbose`, `nodeId`, `state`, `subGraphs`, `retry`, `agentId?`, `version?`, `isResult?`), `filterParams`, `config?`, plus an optional `forNestedGraph` block.

### `node.ts` — `Node` and `ComputedNode`
`export class Node` at `packages/graphai/src/node.ts:29` holds `nodeId`, `waitlist`, `state` (initial `NodeState.Waiting`), and `result`. `export class ComputedNode extends Node` at `packages/graphai/src/node.ts:79` adds `graphId`, `isResult`, `params`, `retryLimit`/`retryCount`, `timeout?`, `priority`, `label?`, `pendings`, `anyInput`, `dataSources`, and `if`/`unless` sources. Readiness is decided by `isReadyNode()` (`packages/graphai/src/node.ts:210`), and agent filters chain through `agentFilterHandler`'s `next()` recursion before the wrapped agent runs (`packages/graphai/src/node.ts:299-323`).

### `task_manager.ts` — concurrency (`packages/graphai/src/task_manager.ts:46`)
`new TaskManager(config)` accepts a positive integer or a `{ global, labels? }` object and rejects malformed shapes (`concurrency must be a positive integer or a ConcurrencyConfig object`). `addTask` inserts by descending priority and dispatches the first runnable task (head-of-line skip); `onComplete` frees the global and label slots and drains newly eligible tasks; `prepareForNesting`/`restoreAfterNesting` add and remove one global slot plus a per-parent-graph label bypass so nested children cannot deadlock against a labeled parent.

### `transaction_log.ts` and `GraphAILogger`
`export class TransactionLog` (`packages/graphai/src/transaction_log.ts:7`) records `nodeId`, `state`, `startTime`/`endTime`, `retryCount`, `agentId`, `params`, `inputs`/`inputsData`/`namedInputs`, `errorMessage`, `result`/`resultKeys`, `mapIndex`, `isLoop`/`repeatCount`, with lifecycle hooks `initForComputedNode`, `beforeExecute`, `beforeAddTask`, `onComplete`, `onError`, `onSkipped`, and `onInjected`. `GraphAILogger` (`packages/graphai/src/utils/GraphAILogger.ts:46`) exposes `debug/info/log/warn/error` plus `setLogger` and `setLevelEnabled`, defaulting to the matching `console` method.

## Validators (`packages/graphai/src/validators/`)
`validateGraphData(data, agentIds)` (`packages/graphai/src/validator.ts:12`) runs `graphNodesValidator`, `graphDataValidator`, per-node `nodeValidator` plus `staticNodeValidator`/`computedNodeValidator`, then `agentValidator` and `relationValidator`; `validateAgent` (`packages/graphai/src/validator.ts:32`) throws `No Agent: <id> is not in AgentFunctionInfoDictionary.` for unknown ids (except `default`).

| Validator | Key rule (verbatim message) |
|---|---|
| `graph_data_validator.ts:47` (`graphNodesValidator`) | `Invalid Graph Data: no nodes`, `nodes must be object`, `nodes is empty`, `Graph Data does not allow <key>` |
| `graph_data_validator.ts:66` (`graphDataValidator`) | `Loop: Either count or while is required in loop`, `Loop: Both count and while cannot be set`, `Concurrency object must have a global field`, `Concurrency.labels.<k> must be a positive integer` (via shared integer check) |
| `nodeValidator.ts:4` | `Cannot set both agent and value` |
| `static_node_validator.ts:4` | `Static node does not allow <key>` (allow-list: `value`, `update`, `isResult`, `console`) |
| `computed_node_validator.ts:4` | `Computed node does not allow <key>`; non-string `label` rejected |
| `agent_validator.ts:3` | `Invalid Agent : <id> is not in AgentFunctionInfoDictionary.` (`:dynamic` ids skip the check) |
| `relation_validator.ts:6` | `<Inputs\|If\|Unless\|Graph\|Agent> not match: NodeId <id>, Inputs: <src>`, `Update not match: ...`, `No Initial Runnning Node`, `Some nodes are not executed: ...` |

## Utils (`packages/graphai/src/utils/`)
- `parseNodeName` (`packages/graphai/src/utils/utils.ts:10`): `:node.prop.sub` → `{ nodeId, propIds }`, `.prop` self-references, `@now`/`@now_ms`/`@now_s`/`@loop` utilities, everything else → `{ value }`.
- `agentInfoWrapper(agent)` (`packages/graphai/src/utils/utils.ts:86`) wraps a bare function with `mock: agent` plus `defaultAgentInfo`; `isComputedNodeData` (`packages/graphai/src/utils/utils.ts:158`) tests `"agent" in node`; `loopCounterKey` is `"__loopIndex"`.
- `inputs2dataSources`/`dataSourceNodeIds` (`packages/graphai/src/utils/nodeUtils.ts:5-25`) flatten inputs (including `${:...}` templates) into `DataSource` lists and their node ids.
- `getDataFromSource` (`packages/graphai/src/utils/data_source.ts:52`) walks `propIds`, supporting `$<index>`/`$last` array access and `name()`-shaped prop-function calls.
- `resultsOf`/`resultOf`/`cleanResult` (`packages/graphai/src/utils/result.ts:49-86`) resolve named inputs, `${:node...}`/`${@util}` templates, single sources, and strip nullish entries for `anyInput` merges.

## `packages/agents/` — agent bundle
`@graphai/agents` version `2.1.0`, `Agents for GraphAI.` (`packages/agents/package.json:2-4`). Its entire source is re-exports (`packages/agents/src/index.ts:1-8`):

```typescript
export * from "@graphai/input_agents";
export * from "@graphai/data_agents";
export * from "@graphai/llm_agents";
export * from "@graphai/service_agents";
export * from "@graphai/sleeper_agents";

export * from "@graphai/vanilla";
```

Usage is `yarn add @graphai/agents` then `new GraphAI(graph_data, agents)` with `graph.run()` (`packages/agents/README.md:7`, `packages/agents/README.md:14-20`). Tests under `packages/agents/tests/graphai/` cover literals, inputs, `anyInput`, loops, nesting, dispatch, params, HTTP bypass/client, and error/retry/timeout flows.

## `packages/agent_filters/` — filter bundle
`@graphai/agent_filters` version `2.0.1`, `Agent filters for GraphAI.` (`packages/agent_filters/package.json:2-4`). Its source re-exports nine utilities (`packages/agent_filters/src/index.ts:9-19`): `stepRunnerGenerator`, `consoleStepRunner`, `streamAgentFilterGenerator`, `namedInputValidatorFilter`, `agentInputValidator`, `httpAgentFilter`, `cacheAgentFilterGenerator`, `sortObjectKeys`, `agentFilterRunnerBuilder`. Documented uses: `namedInputValidatorFilter` validates named inputs against agent schemas (`packages/agent_filters/README.md:14`); `streamAgentFilterGenerator(callback)` forwards stream tokens to server/client callbacks (`packages/agent_filters/README.md:38`); `httpAgentFilter` offloads matching `agentIds` to an HTTP server (`packages/agent_filters/README.md:108`); `consoleStepRunner` steps through nodes interactively (`packages/agent_filters/README.md:175`).

## `packages/agentdoc/` — doc generator
`@receptron/agentdoc` exposes the `agentdoc` binary (`lib/run.js` calls `main(process.cwd())`). `main(npmRootPath)` (`packages/agentdoc/src/agentdoc.ts:123`) reads `package.json`, imports `<root>/lib/index`, keeps exports having `agent` and `name`, and rewrites `README.md` from the `templates/` placeholders `{packageName, description, agents, relatedAgents, environmentVariables, sample, agentsDescription, examples}` plus `{GraphDataJSON, READMEBefore, READMEAfter}` from `docs/`. `generateMonoDoc(base_path, agents)` (`packages/agentdoc/src/mono_doc.ts:128`) writes one markdown file per agent per category plus a category index; `writeGraphExample(dataSet, dir)` (`packages/agentdoc/src/index.ts:8`) emits `GraphDataJSON.md`/`GraphDataYAML.md`.

## `packages/cli/` — command line
`@receptron/graphai_cli` version `2.0.12`, `GraphAI command line tools.` (`packages/cli/package.json:2-4`). Flags are declared with yargs in `packages/cli/src/args.ts:6`, with presence detection in `packages/cli/src/args.ts:4`:

```typescript
export const hasOption = ["-l", "--list", "-d", "--detail", "-s", "--sample"].some((o) => process.argv.includes(o));
```

| Flag | Meaning |
|---|---|
| `-l/--list`, `-d/--detail`, `-s/--sample` | list agents / show agent detail / show sample (option mode) |
| `-v/--verbose` | verbose log via `callbackLog` |
| `-a/--all` | return all results, not just `isResult` nodes |
| `-m/--mermaid` | print mermaid diagram instead of running |
| `--yaml` / `--json` | dump the loaded graph data |
| `--log <file>` | write `graph.transactionLogs()` JSON to file |
| `-i/--injectValue` | `key=value` pairs injected into static nodes |

`main()` (`packages/cli/src/graphai_cli.ts:31`) wires `@graphai/agents` plus `tokenBoundStringsAgent`, `fileReadAgent`, `fileWriteAgent`, `pathUtilsAgent` (`packages/cli/src/graphai_cli.ts:23-29`), loads the file with `readGraphaiData`, attaches a `consoleStreamAgentFilter`, runs the graph, and prints results as JSON.

## `packages/lite/` — minimal client
`@receptron/graphai_lite` version `0.0.15` (`packages/lite/package.json:2-4`). It exports a standalone `computed(nodes, func)` awaiting `Promise.all(nodes)` (`packages/lite/src/index.ts:1`), a two-state `NodeState` (`Executing`, `Completed`) (`packages/lite/src/index.ts:6`), and a `Conductor` class (`packages/lite/src/index.ts:31`) whose `computed(nodes, func, options)` awaits inputs, logs executing/completed timings with optional input/output recording, and returns the output.

## `packages/samples/` and `packages/test_utils/`
`@graphai/samples` version `0.0.3` (`packages/samples/package.json:2-4`) holds runnable demos: per-provider `graph_data/*` YAML (openai, anthropic, google, groq, ollama, test), `src/llm/`, `src/interaction/`, `src/tools/`, `src/streaming/`, `src/net/`, and `htmlSample/` pages. `@receptron/test_utils` version `2.0.3` (`packages/test_utils/package.json:2-4`) provides `fileTestRunner`, `graphDataTestRunner` (merges `@graphai/vanilla` agents with the caller's agents, attaches `namedInputValidatorFilter`, writes per-test transaction logs), and `rejectFileTest`/`rejectTest` asserting rejections with `ValidationError` messages (`packages/test_utils/src/test_runner.ts:17-80`).

## Truncated in chunk
The chunk cuts eight sections, so claims above avoid their contents: `packages/graphai/README.md` (cut at Flow Control, 9025 chars), `packages/graphai/README.template.md` (cut at Flow Control, 6408 chars), `packages/graphai/lib/graphai.js` (3296 chars), `packages/graphai/lib/node.js` (9004 chars), `packages/graphai/src/graphai.ts` tail after `onExecutionComplete` (3222 chars: loop handling, `injectValue`, `transactionLogs` bodies), `packages/graphai/src/node.ts` after `ComputedNode.execute()` setup (8613 chars: `StaticNode` class body and the rest of `execute()`), `packages/graphai/tests/test_agents/map_agent.ts` (706 chars), and `packages/graphai/tests/units/test_task_manager.ts` (8325 chars).

**Covers:** `packages/graphai/src/graphai.ts`, `packages/graphai/src/index.ts`, `packages/graphai/src/node.ts`, `packages/graphai/src/task_manager.ts`, `packages/graphai/src/transaction_log.ts`, `packages/graphai/src/type.ts`, `packages/graphai/src/validator.ts`, `packages/graphai/src/validators/`, `packages/graphai/src/utils/`, `packages/graphai/package.json`, `packages/agents/src/index.ts`, `packages/agents/package.json`, `packages/agent_filters/src/index.ts`, `packages/agent_filters/package.json`, `packages/agentdoc/src/`, `packages/cli/src/`, `packages/lite/src/index.ts`, `packages/samples/package.json`, `packages/test_utils/src/test_runner.ts`
