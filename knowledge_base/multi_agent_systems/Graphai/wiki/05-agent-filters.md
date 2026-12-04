> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# agent_filters

**In one sentence:** `agent_filters/` is the set of `AgentFilterFunction(context, next)` middleware packages that wrap every agent call to add caching, server offload, input validation, streaming callbacks, and step-by-step debugging.

## Key points

- The whole component is middleware with signature `(context, next) => Promise<ResultData>`: each filter either returns early or calls `next(context)` to run the next filter/agent, as shown by the chain runner in `agent_filters/utils/src/runner.ts:1100` (`agentFilterRunnerBuilder` at `agent_filters/utils/src/runner.ts:2100`).
- `cache_agent_filter` transparently memoizes `pureAgent` (or unset `cacheType`) nodes via injected `getCache`/`setCache` plus an optional `getCacheKey`, and for `impureAgent` nodes it only injects a `filterParams.cache` helper and lets the agent do its own caching (`agent_filters/cache_agent_filter/src/cache.ts:254`).
- `http_client_agent_filter` bypasses local execution whenever `filterParams.server` is set, POSTing `{ params, debugInfo, filterParams, namedInputs, inputs }` to `[baseUrl, agentId]` (or a per-agent `serverAgentUrlDictionary[agentId]` override) and otherwise delegating to `next(context)` (`agent_filters/http_client_agent_filter/src/http_client.ts:791`).
- `namedinput_validator_agent_filter` validates `namedInputs` against the agent's `inputSchema` with Ajv before execution, throwing `` `${nodeId}(${agentId ?? "func"}) schema not matched` `` and skipping schemas whose `type === "array"` (`agent_filters/namedinput_validator_agent_filter/src/namedinput_validator.ts:1029`).
- `stream_agent_filter` does not execute anything itself: its `streamAgentFilterGenerator(callback)` installs `context.filterParams.streamTokenCallback` only on `isResult` nodes while `state === NodeState.Executing`, so streaming agents can push tokens to server/client/console sinks (`agent_filters/stream_agent_filter/src/stream.ts:1847`).
- `step_runner_agent_filter` runs the agent first and then pauses via a caller-supplied `StepRunnerAwaitFunction(context, result)`; the bundled `consoleStepRunner` logs `{ nodeId, agentId, params, namedInputs, result, state, retry }` and waits on `@inquirer/input` (`agent_filters/step_runner_agent_filter/src/step_runner_generator.ts:1415`, `agent_filters/step_runner_agent_filter/src/console_step_runner.ts:1389`).
- The streaming HTTP path uses a `___END___`-delimited SSE protocol: `streamingRequest` forwards each token to `filterParams.streamTokenCallback` until `___END___` appears, then `JSON.parse`s the payload after the marker (`agent_filters/http_client_agent_filter/src/http_client.ts:760`).

---

## cache_agent_filter

Wiring (`agent_filters/cache_agent_filter/README.md:30`):

```typescript
import { cacheAgentFilterGenerator } from "@graphai/cache_agent_filter";
const cacheAgentFilter = cacheAgentFilterGenerator({ getCache, setCache });
```

Core filter (`agent_filters/cache_agent_filter/src/cache.ts:254`):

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

| `cacheType` (`AgentFunctionContext`) | Behaviour (`agent_filters/cache_agent_filter/src/cache.ts:261`) |
|---|---|
| `"pureAgent"` or `undefined` | Filter computes key, returns `getCache(key)` hit, else runs `next(context)` and `setCache(key, result)`. |
| `"impureAgent"` | Filter does not cache itself; it sets `filterParams.cache = { getCache, setCache, getCacheKey }` and the agent caches with its own key (e.g. `fileKey = message` in `agent_filters/cache_agent_filter/tests/test_cache_impure.ts:303`). |

Default key (`agent_filters/cache_agent_filter/src/cache.ts:239`):

```typescript
const getDefaultCacheKey = (context: AgentFunctionContext) => {
  const { namedInputs, params, debugInfo } = context;
  const { agentId } = debugInfo;
  const cacheKeySeed = sha256.array(JSON.stringify(sortObjectKeys({ namedInputs, params, agentId })));
  const cacheKey = btoa(String.fromCharCode(...cacheKeySeed));
  return cacheKey;
};
```

Key normalisation (`agent_filters/cache_agent_filter/src/cache.ts:224`) recursively sorts object keys via `sortObjectKeys` (arrays keep order, `isObject` branches are key-sorted), so `{ b, a }` and `{ a, b }` hash identically; dependency is `js-sha256@^1.0.0` (`agent_filters/cache_agent_filter/package.json:199`).

## http_client_agent_filter

Entry (`agent_filters/http_client_agent_filter/src/http_client.ts:791`):

```typescript
export const httpAgentFilter: AgentFilterFunction = async (context, next) => {
  const { params, debugInfo, filterParams, namedInputs, config } = context;

  if (filterParams?.server) {
    const { baseUrl, isDebug, serverAgentUrlDictionary } = filterParams.server;
    const headers = config?.headers ?? {};
    if (!isObject(headers)) {
      throw new Error("httpAgentFilter: headers is not object.");
    }
    const agentId = debugInfo.agentId;
    const isStreaming = filterParams.streamTokenCallback !== undefined;
    const url = serverAgentUrlDictionary && agentId && serverAgentUrlDictionary[agentId] ? serverAgentUrlDictionary[agentId] : [baseUrl, agentId].join("/");
    // ...
    const postData = {
      params,
      debugInfo,
      filterParams,
      namedInputs,
      inputs: namedInputs, // alias.
    };
    if (isStreaming) {
      return await streamingRequest(context, url, postData, headers, isDebug);
    }
    return await httpRequest(url, postData, headers);
  }
  return next(context);
};
```

| `filterParams.server` field | Meaning (`agent_filters/http_client_agent_filter/src/http_client.ts:795`) |
|---|---|
| `baseUrl` | Joined as `[baseUrl, agentId].join("/")` when no dictionary entry matches. |
| `serverAgentUrlDictionary` | Optional per-`agentId` URL override checked before the `baseUrl` join. |
| `isDebug` | Passed to `streamingRequest` to `console.log` each stream token. |

Transport details (`agent_filters/http_client_agent_filter/src/http_client.ts:729`): non-streaming uses `fetch(url, { method: "post", headers: { ...userHeaders, "Content-Type": "application/json" }, body: JSON.stringify(postData) })` and returns `response.json()`; streaming POSTs with `"Content-Type": "text/event-stream"`, reads `completion.body.getReader()`, throws `Error("Request failed")` unless status is 200, and splits the accumulated tokens on `___END___` before `JSON.parse` (`agent_filters/http_client_agent_filter/src/http_client.ts:760`).

## namedinput_validator_agent_filter

Validator plus filter (`agent_filters/namedinput_validator_agent_filter/src/namedinput_validator.ts:1029`):

```typescript
export const agentInputValidator = (inputSchema: any, namedInputs: any, nodeId: string, agentId: string | undefined) => {
  const ajv = new Ajv();
  const validateSchema = ajv.compile(inputSchema);
  if (!validateSchema(namedInputs)) {
    throw new Error(`${nodeId}(${agentId ?? "func"}) schema not matched`);
  }
  return true;
};

export const namedInputValidatorFilter: AgentFilterFunction = async (context, next) => {
  const { inputSchema, namedInputs } = context;
  const { agentId, nodeId } = context.debugInfo;

  if (inputSchema) {
    if (inputSchema.type !== "array") {
      agentInputValidator(inputSchema, namedInputs || {}, nodeId, agentId);
    }
  }

  return next(context);
};
```

Registration (`agent_filters/namedinput_validator_agent_filter/README.md:873`):

```typescript
const agentFilters = [
  {
    name: "namedInputValidatorFilter",
    agent: namedInputValidatorFilter,
  },
];
const graph = new GraphAI(graph_data, agents, { agentFilters });
```

The test suite asserts `pop(popAgent) schema not matched` for missing, scalar, and object-shaped `popAgent` inputs, and passes a valid `{ array: ":inputs" }` case through (`agent_filters/namedinput_validator_agent_filter/tests/test_agent_namedinput_validator.ts:1070`); dependency is `ajv@^8.20.0` (`agent_filters/namedinput_validator_agent_filter/package.json:1002`).

## step_runner_agent_filter

Generator (`agent_filters/step_runner_agent_filter/src/step_runner_generator.ts:1415`):

```typescript
export type StepRunnerAwaitFunction = (context: AgentFunctionContext, result: unknown) => Promise<void>;

export const stepRunnerGenerator = (awaitStep: StepRunnerAwaitFunction) => {
  const stepRunnerFilter: AgentFilterFunction = async (context, next) => {
    const result = await next(context);
    await awaitStep(context, result);
    return result;
  };
  return stepRunnerFilter;
};
```

Console implementation (`agent_filters/step_runner_agent_filter/src/console_step_runner.ts:1389`):

```typescript
const awaitStep: StepRunnerAwaitFunction = async (context, result) => {
  const { params, namedInputs, debugInfo } = context;
  const { nodeId, agentId, retry, state } = debugInfo;
  console.log({ nodeId, agentId, params, namedInputs, result, state, retry });

  const message = "Puress enter to next";
  await input({ message: message ?? "Next" });
};

export const consoleStepRunner = stepRunnerGenerator(awaitStep);
```

Depends on `@inquirer/input@^5.1.6` (`agent_filters/step_runner_agent_filter/package.json:1369`).

## stream_agent_filter

Generator (`agent_filters/stream_agent_filter/src/stream.ts:1847`):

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

| Gate | Effect |
|---|---|
| `context.debugInfo.isResult` truthy | `filterParams.streamTokenCallback` is installed; otherwise the filter is a pass-through (`agent_filters/stream_agent_filter/src/stream.ts:1849`). |
| `context.debugInfo.state === NodeState.Executing` | Callback fires only while executing (`agent_filters/stream_agent_filter/src/stream.ts:1851`). |

Bundled sinks: `src/console.ts:1804` logs raw tokens (`console.log(data)`) and LLM `response.in_progress` text via `console.log`; `src/node.ts:1828` writes the same with `process.stdout.write`, adding `"\n"` on `response.completed` (`agent_filters/stream_agent_filter/src/node.ts:1821`). Server usage writes each token to an SSE response then terminates with `res.write("___END___"); res.write(json_data)` (`agent_filters/stream_agent_filter/README.md:1537`); client usage appends per-`nodeId` tokens into `streamingData.value[nodeId]` (`agent_filters/stream_agent_filter/README.md:1570`).

## utils

Chain builder for tests and servers (`agent_filters/utils/src/runner.ts:2100`):

```typescript
export const agentFilterRunnerBuilder = (__agentFilters: AgentFilterInfo[]) => {
  const agentFilters = __agentFilters;
  const agentFilterRunner = (context: AgentFunctionContext, agent: AgentFunction) => {
    let index = 0;

    const next = (context: AgentFunctionContext): Promise<ResultData> => {
      const agentFilter = agentFilters[index++];
      if (agentFilter) {
        return agentFilter.agent(context, next);
      }
      return agent(context);
    };

    return next(context);
  };
  return agentFilterRunner;
};
```

Each `{ name, agent }` entry's `agent(context, next)` runs in order with a shared incrementing `index`, falling through to `agent(context)` when the list is exhausted (`agent_filters/utils/src/runner.ts:2105`).

**Covers:** `agent_filters/cache_agent_filter/`, `agent_filters/http_client_agent_filter/`, `agent_filters/namedinput_validator_agent_filter/`, `agent_filters/step_runner_agent_filter/`, `agent_filters/stream_agent_filter/`, `agent_filters/utils/`
