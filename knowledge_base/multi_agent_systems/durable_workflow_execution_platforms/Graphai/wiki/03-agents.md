[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Agents
**In one sentence:** The `agents/` tree is GraphAI's built-in agent library — dependency-free vanilla agents plus data, input, service, sleeper, LLM-bundling, and Node-only packages that implement the actual node functions graphs execute.
## Key points
- `agents/` holds the core agent library, split into `vanilla_agents` (no outside npm deps) and an `llm_agent` meta-package whose implementation lives elsewhere (agents/README.md:9-23).
- `@graphai/agent_utils` standardises shared `namedInputs`/result shapes (`GraphAIArray`, `GraphAIText`, `GraphAIMessage`, `GraphAIOnError`, `GraphAIFlatResponse`) and validators (`isNamedInputs`, `arrayValidate`, `isNull`) (agents/agent_utils/src/type.ts:437-523, agents/agent_utils/src/index.ts:382-434).
- `data_agents` merges objects with `deepmerge` over `namedInputs.array`, returning the raw object when `params.flatResponse` is true and `{ data }` otherwise (agents/data_agents/src/data_object_merge_template_agent.ts:1070-1091).
- `input_agents` prompts a human via `@inquirer/input` with `params.message`/`required`/`role` and returns `{ text, message: { role, content } }` (agents/input_agents/src/text_input_agent.ts:1478-1504).
- `llm_agents` is a re-export bundle over per-provider packages (`anthropic`, `gemini`, `groq`, `openai`, `openai_fetch`, `replicate`) with a Stream/Tools/Web/History capability matrix in its README (agents/llm_agents/src/index.ts:1841-1853, agents/llm_agents/README.md:1586-1607).
- `service_agents` covers the network edge: `fetchAgent` (`url`, `method`, `queryParams`, `headers`, `body` + `supressError`/`debug`/`type`) and `wikipediaAgent` (`query` + `lang`/`summary`) (agents/service_agents/src/fetch_agent.ts:2584-2676, agents/service_agents/src/wikipedia_agent.ts:2791-2818).
- `vanilla_agents` (pure JS, no external npm modules) plus `sleeper_agents` and `vanilla_node_agents` supply data/string/array/graph/matrix utilities, timing/debug merge agents (`duration`, `value`, `fail`), and Node-only file agents (`baseDir`, `outputType`) (agents/vanilla_agents/src/index.ts:13925-13946, agents/sleeper_agents/src/sleep_and_merge_agent.ts:3302-3314, agents/vanilla_node_agents/src/node_file_agents/file_read_agent.ts:18266-18312).
---
## 1. Layout and contribution rule
`agents/README.md` defines the three documented pieces: `vanilla_agents`, the `llm_agent` meta-package, and the bundling meta-package under `packages/agents`, and states general-purpose agents belong in personal repos or `graphai-agents`, not PRs to this monorepo (agents/README.md:6-35).
## 2. agent_utils — shared types and validators
Standard input/output fragments all agents reuse (agents/agent_utils/src/type.ts:437-523):
```ts
export type GraphAIArray<Item = unknown> = { array: Array<Item> };
export type GraphAIText = { text: string };
export type GraphAIMessagePayload<Content = string> = { role: GraphAIMessageRole; content: Content | null };
export type GraphAIOnError<ErrorData = Error> = { onError: { message: string; status?: number; error: ErrorData } };
export type GraphAIFlatResponse = { flatResponse: boolean };
```
Runtime helpers (agents/agent_utils/src/index.ts:382-434):
```ts
export const isNamedInputs = <NamedInput = DefaultInputData>(namedInputs: NamedInput) => {
  return Object.keys(namedInputs || {}).length > 0;
};
```
`arrayValidate(agentName, namedInputs, extra_message)` asserts namedInputs exists, `.array` exists, and `.array` is an Array; `sample2GraphData(sample, agentName)` builds a runnable `GraphData` (`version: 0.5`) from an agent's `samples` entry for tests/docs; `isNull` checks `null`/`undefined` (agents/agent_utils/src/index.ts:388-434).
## 3. data_agents — deep-merge objects
Verbatim core (agents/data_agents/src/data_object_merge_template_agent.ts:1082-1091):
```ts
> = async ({ namedInputs, params }) => {
  const { flatResponse } = params;
  const data = namedInputs.array.reduce((tmp: MergeDataType, input: MergeDataType) => {
    return deepmerge(tmp, input);
  }, {});
  if (flatResponse) {
    return data;
  }
  return { data };
```
| Flag | Effect |
|---|---|
| `params.flatResponse: true` | return merged object directly |
| `params.flatResponse` absent/false | return `{ data: merged }` |
## 4. input_agents — human text input
Verbatim core (agents/input_agents/src/text_input_agent.ts:1488-1503):
```ts
> = async ({ params }) => {
  const { message, required, role } = params;
  while (true) {
    const text = await input({ message: message ?? "Enter" });
    if (!required || (text ?? "") !== "") {
      return { text, message: { role: role ?? "user", content: text } };
```
| Param | Meaning |
|---|---|
| `message` | prompt shown to the user (default `"Enter"`) |
| `required` | re-prompt until non-empty when true |
| `role` | message role, default `"user"` |
## 5. llm_agents — provider bundle
Verbatim re-export list (agents/llm_agents/src/index.ts:1844-1852):
```ts
import { anthropicAgent } from "@graphai/anthropic_agent";
import { geminiAgent } from "@graphai/gemini_agent";
import { groqAgent } from "@graphai/groq_agent";
import { openAIAgent, openAIImageAgent } from "@graphai/openai_agent";
import { replicateAgent } from "@graphai/replicate_agent";
import { openAIFetchAgent } from "@graphai/openai_fetch_agent";
```
Capability matrix from the README (agents/llm_agents/README.md:1599-1607):
| Agent | API key | Stream | Tools | Web | History |
|---|---|---|---|---|---|
| anthropicAgent | ANTHROPIC_API_KEY | Y | Y | Y (*1) | Y |
| geminiAgent | GOOGLE_GENAI_API_KEY | Y | Y | Y | Y |
| groqAgent | GROQ_API_KEY | Y | Y | Y (*1) | Y |
| openAIAgent | OPENAI_API_KEY | Y | Y | Y (*1) | Y |
| replicateAgent | REPLICATE_API_TOKEN | N | N | N | N |
(*1) `dangerouslyAllowBrowser`.
## 6. service_agents — fetch and wikipedia
`fetchAgent` inputs and behaviour (agents/service_agents/src/fetch_agent.ts:2602-2676):
```ts
  const { url, method, queryParams, headers, body } = namedInputs;
  const supressError = params.supressError ?? false;
```
```ts
    method: method ? method.toUpperCase() : body ? "POST" : "GET",
```
| Input/param | Meaning |
|---|---|
| `url` (required input) | base URL |
| `method` | HTTP method; body present implies POST |
| `queryParams` | appended via `URLSearchParams` |
| `body` | JSON-stringified; sets `Content-Type: application/json` |
| `params.type` | `json` (default), `xml` (via `xml2js`), or `text` |
| `params.debug` | return `{ url, method, headers, body }` without fetching |
| `params.supressError` | return `{ onError: { message, status, error } }` instead of throwing |
`wikipediaAgent` (agents/service_agents/src/wikipedia_agent.ts:2797-2818): `params { lang?, summary? }`, inputs `{ query }`; sets language, takes first search hit, returns `{ content, ...search.results[0] }`.
## 7. sleeper_agents — timing and retry debugging
`sleepAndMergeAgent` (agents/sleeper_agents/src/sleep_and_merge_agent.ts:3309-3314):
```ts
  await sleep(params?.duration ?? 10);
  return (namedInputs.array ?? []).reduce((result: Record<string, any>, input: Record<string, any>) => {
    return deepmerge(result, input);
  }, params.value ?? {});
```
`sleeperAgentDebug` sleeps `params.duration / (retry + 1)` and throws `strIntentionalError` while `params.fail && retry < 2`, exercising the retry path (agents/sleeper_agents/src/sleeper_agent_debug.ts:3353-3366). Params: `duration`, `value`, `fail`.
## 8. vanilla_agents — dependency-free workhorses
Header rule (agents/vanilla_agents/src/index.ts:13928-13946): pure-JavaScript agents only; anything needing npm goes elsewhere. Re-exports `string_agents`, `array_agents`, `matrix_agents`, `test_agents`, `graph_agents`, `data_agents`, `service_agents`, `sleeper_agents`, `compare_agents`, `images_agents`, plus `stringEmbeddingsAgent`.
- Data: `copyAgent` returns `namedInputs` (or `namedInputs[namedKey]` when `params.namedKey` is set); `dataSumTemplateAgent` sums `namedInputs.array` and honours `flatResponse` (`sum` vs `{ result: sum }`); `propertyFilterAgent` takes `params { include?, exclude?, alter?, inject?, inspect?, swap? }` over `array`/`item` inputs (agents/vanilla_agents/src/data_agents/copy_agent.ts:11935-11944, agents/vanilla_agents/src/data_agents/data_sum_template_agent.ts:12007-12023, agents/vanilla_agents/src/data_agents/property_filter_agent.ts:12319-12345).
- String: `stringTemplateAgent` substitutes `"${" + key + "}"` from `namedInputs` into `params.template` (string/array/nested object); `consoleAgent` echoes `{ text }` via `console.info` (agents/vanilla_agents/src/string_agents/string_template_agent.ts:15042-15058, agents/vanilla_agents/src/string_agents/console_agent.ts:14602-14608).
- Graph: `mapAgent` fans `namedInputs.rows` over a nested `graphData`, with `params { limit, resultAll, compositeResult, compositeResultKey, supressError, rowKey, expandKeys }` and per-row injection of `row`/`__mapIndex` (agents/vanilla_agents/src/graph_agents/map_agent.ts:12866-12899); `nestedAgent`/`workerAgent` cover sub-graph execution (agents/vanilla_agents/src/graph_agents/nested_agent.ts:13344-, agents/vanilla_agents/src/graph_agents/worker_agent.ts:13524-).
- Service: `vanillaFetchAgent` merges `params` and `namedInputs` (`{ ...params, ...namedInputs }`), validates against `allowedMethods`, supports `debug`/`supressError`/`flatResponse`/`type: json|text`, and reads `config.authorization` into headers — the maintained replacement for `service_agents/fetchAgent`, which is kept for XML parsing via `xml2js` (agents/vanilla_agents/src/service_agents/vanilla_fetch_agent.ts:14196-14298).
- Matrix/array: `dotProductAgent` takes `{ matrix, vector }` and returns per-row dot products; `sortByValuesAgent` sorts `array` by `values` with `params.assendant` (default descending); array agents cover push/pop/shift/flat/join/to-object (agents/vanilla_agents/src/matrix_agents/dot_product_agent.ts:13960-13975, agents/vanilla_agents/src/matrix_agents/sort_by_values_agent.ts:14081-14109, agents/vanilla_agents/src/array_agents/push_agent.ts:11160-, agents/vanilla_agents/src/array_agents/pop_agent.ts:11077-).
## 9. vanilla_node_agents — Node-only file agents
`fileReadAgent` requires `params.baseDir` and reads `inputs.file` (single → `{ data }`) or `inputs.array` (many → `{ array }`); `params.outputType` selects raw `Buffer` (default), `"text"`, `"base64"`, or `"stream"` (agents/vanilla_node_agents/src/node_file_agents/file_read_agent.ts:18277-18312). `fileWriteAgent` takes `inputs { file, text?, buffer? }` plus optional `params.baseDir` and returns `{ result: true, path, dir, file }` (agents/vanilla_node_agents/src/node_file_agents/file_write_agent.ts:18434-18455). Path helpers live in `path_utils_agent` (agents/vanilla_node_agents/src/node_file_agents/path_utils_agent.ts:18511-).
**Covers:** `agents/README.md`, `agents/agent_utils/src/index.ts`, `agents/agent_utils/src/type.ts`, `agents/data_agents/src/data_object_merge_template_agent.ts`, `agents/input_agents/src/text_input_agent.ts`, `agents/llm_agents/README.md`, `agents/llm_agents/src/index.ts`, `agents/service_agents/src/fetch_agent.ts`, `agents/service_agents/src/wikipedia_agent.ts`, `agents/sleeper_agents/src/sleep_and_merge_agent.ts`, `agents/sleeper_agents/src/sleeper_agent_debug.ts`, `agents/vanilla_agents/src/index.ts`, `agents/vanilla_agents/src/data_agents/copy_agent.ts`, `agents/vanilla_agents/src/data_agents/data_sum_template_agent.ts`, `agents/vanilla_agents/src/data_agents/property_filter_agent.ts`, `agents/vanilla_agents/src/string_agents/string_template_agent.ts`, `agents/vanilla_agents/src/string_agents/console_agent.ts`, `agents/vanilla_agents/src/graph_agents/map_agent.ts`, `agents/vanilla_agents/src/service_agents/vanilla_fetch_agent.ts`, `agents/vanilla_agents/src/matrix_agents/dot_product_agent.ts`, `agents/vanilla_agents/src/matrix_agents/sort_by_values_agent.ts`, `agents/vanilla_agents/src/sleeper_agents/sleeper_agent.ts`, `agents/vanilla_node_agents/src/node_file_agents/file_read_agent.ts`, `agents/vanilla_node_agents/src/node_file_agents/file_write_agent.ts`, `agents/vanilla_node_agents/src/node_file_agents/path_utils_agent.ts`. No truncated files were noted in the chunk; per-file `lib/` builds and `tests/` runners were consulted only as corroboration.
