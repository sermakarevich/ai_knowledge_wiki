> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# llm_agents
**In one sentence:** `llm_agents/` provides one uniform GraphAI agent interface per LLM provider (OpenAI, Anthropic, Gemini, Groq, Replicate, fetch-based OpenAI, plus tool-loop, token-budget and legacy SlashGPT helpers) that resolves `config`/`params`/`inputs`, builds provider requests, normalizes every response to a shared `{ text, tool, tool_calls, message, messages }` shape, and streams tokens only via Agent Filters.
## Key points
- Every LLM agent resolves settings from three layers with precedence `inputs` > `params` > `config`, while transport/credential keys (`apiKey`, `baseURL`, `apiVersion`, `stream`, `dataStream`, `forWeb`) are read from `config`/`params` only and never from `inputs` (llm_agents/README.md:08-llm-agents.md:31-56).
- All agents accept OpenAI-format tool data on input and convert internally to the target provider's format, but always return tool results in the GraphAI canonical `{ id, name, arguments }[]` shape with parsed object `arguments`, never OpenAI's string-arguments shape (llm_agents/README.md:08-llm-agents.md:119-186).
- Streaming never happens inside the agent alone: agents emit `response.created` / `response.in_progress` / `response.completed` events through `filterParams.streamTokenCallback`, consumed by `streamAgentFilterGenerator` filters (llm_agents/README.md:08-llm-agents.md:28-29,93-116).
- Shared prompt/message plumbing (`flatString`, `getMergeValue`, `getMessages`) and timing metadata (`initLLMMetaData`, `llmMetaDataFirstTokenTime`, `llmMetaDataEndTime`, `convertMeta`) live in `@graphai/llm_utils` and are used by every provider agent (llm_agents/llm_utils/src/index.ts:08-llm-agents.md:4595-4653).
- `openAIAgent` (default model `gpt-4o`) also handles Azure endpoints (`*.openai.azure.com` → `AzureOpenAI`, default apiVersion `2025-04-01-preview`), local Ollama via `baseURL`, `images[]` vision input, and reasoning-model handling that sets `temperature` only for `gpt-4*` models (llm_agents/openai_agent/src/openai_agent.ts:08-llm-agents.md:5809-5840).
- `anthropicAgent` (default `claude-sonnet-4-5`, `temperature ?? 0.7`, `max_tokens ?? 8192`) maps OpenAI tool schemas to `input_schema`, converts replies back via `convOpenAIToolsToAnthropicToolMessage` / `anthoropicTool2OpenAITool`, and emulates `response_format` JSON by appending a schema instruction to the system prompt (llm_agents/anthropic_agent/src/anthropic_agent.ts:08-llm-agents.md:763-836).
- `geminiAgent` (default `gemini-2.5-flash`) rewrites `assistant`→`model` roles and `system` messages to `user` parts, maps `tool_choice` (`auto`/`any`/`none`/`validated`) to `FunctionCallingConfigMode`, and maps `response_format.type` `schema`/`json_schema` to `responseMimeType`/`responseSchema`/`responseJsonSchema` (llm_agents/gemini_agent/src/gemini_agent.ts:08-llm-agents.md:2788-2850).
- `toolsAgent` / `toolsSequentialAgent` are not LLM callers but `nestedAgentGenerator` loops that call a named `llmAgent`, dispatch each `tool_calls[]` entry to the `<agent>--<func>` agent, append `role: tool` messages, re-query the LLM, and merge results keyed by tool name (llm_agents/tools_agent/src/tools_agent.ts:08-llm-agents.md:11264-11416).
---
## Shared contract (llm_agents/README.md)
Every provider agent takes `system` prompts, `prompt`, and `messages` history and returns the model response in one shape:
```yaml
llm:
  agent: openAIAgent
  params:
    model: gpt-4o
  inputs:
    messages: :messages
    prompt: :userInput.text
```
```yaml
llm:
  agent: openAIAgent
  params:
    model: llama3
    baseURL: http://127.0.0.1:11434/v1
  inputs:
    messages: :messages
    prompt: :userInput.text
```
```ts
const graphai = new GraphAI(graphData, agents, {
  config: {
    openAIAgent: { apiKey: process.env.OPENAI_API_KEY },
  },
});
```
(08-llm-agents.md:66-64)

| Layer | Controlled by | Typical use |
|---|---|---|
| `config` | the application hosting GraphAI | API keys, endpoints — settings that do not belong in the graph |
| `params` | the graph author | the model and options chosen for that node |
| `inputs` | the data flow at run time | values computed by other nodes |

Precedence is `inputs` > `params` > `config`; `model` may come from any of the three, but `apiKey`, `baseURL`, `apiVersion`, `stream`, `dataStream`, `forWeb` are deliberately not reachable from `inputs` (08-llm-agents.md:31-56). Model-resolution tests verify this per agent, including that `apiKey` passed via `inputs` is rejected (`/Missing credentials/`) (08-llm-agents.md:1804-1865,3296-3351,7090-7168).

Canonical tool output (provider-independent):
```ts
type type GraphAIToolPayload = {
  id: string;
  name: string;
  arguments?: unknown
};
type GraphAITool = { tool: GraphAIToolPayload };
type GraphAIToolCalls = { tool_calls: Array<GraphAIToolPayload> };
```
(08-llm-agents.md:167-175)
## llm_utils (`llm_agents/llm_utils/src/index.ts`)
```ts
export type GraphAILLInputType = string | (string | undefined)[] | undefined;

export type GraphAILLMInputBase = {
  prompt?: GraphAILLInputType;
  system?: GraphAILLInputType;
  mergeablePrompts?: GraphAILLInputType;
  mergeableSystem?: GraphAILLInputType;
};
```
(08-llm-agents.md:4520-4528)
```ts
export const flatString = (input: GraphAILLInputType): string => {
  return Array.isArray(input) ? input.filter((a) => a).join("\n") : (input ?? "");
};

export const getMergeValue = (
  namedInputs: GraphAILLMInputBase,
  params: GraphAILLMInputBase,
  key: "mergeablePrompts" | "mergeableSystem",
  values: GraphAILLInputType,
): string => {
  const inputValue = namedInputs[key];
  const paramsValue = params[key];

  return inputValue || paramsValue ? [flatString(inputValue), flatString(paramsValue)].filter((a) => a).join("\n") : flatString(values);
};
```
(08-llm-agents.md:4595-4609)
```ts
export const getMessages = <MessageType>(systemPrompt?: string, messages?: MessageType[]): MessageType[] => {
  const messagesCopy = [...(systemPrompt ? [{ role: "system" as const, content: systemPrompt } as MessageType] : []), ...(messages ?? [])];
  return messagesCopy;
};
```
(08-llm-agents.md:4617-4620)

Stream envelope and timing types:
```ts
export type GraphAILLMStreamDataCreate = {
  type: "response.created";
  response: object;
};
export type GraphAILLMStreamDataProgress = {
  type: "response.in_progress";
  response: {
    output: {
      type: "text";
      text: string;
    }[];
  };
};
export type GraphAILLMStreamDataCompleted = {
  type: "response.completed";
  response: object;
};
```
(08-llm-agents.md:4530-4565)
```ts
export const initLLMMetaData = () => {
  const llmMetaData: LLMMetaData = { timing: { start: Date.now(), end: 0, totalElapsed: 0 } };
  return llmMetaData;
};

export const llmMetaDataEndTime = (llmMetaData: LLMMetaData) => {
  llmMetaData.timing.end = Date.now();
};
export const llmMetaDataFirstTokenTime = (llmMetaData: LLMMetaData) => {
  if (llmMetaData.timing.firstToken === undefined) {
    llmMetaData.timing.firstToken = Date.now();
  }
};
```
(08-llm-agents.md:4641-4653)
## openai_agent (`llm_agents/openai_agent/src/`)
Exports `openAIAgent` and `openAIImageAgent` (`@graphai/openai_agent`, env `OPENAI_API_KEY`) (08-llm-agents.md:4798-4823).
```ts
type OpenAIInputs = {
  model?: string;
  images?: string[];
  tools?: OpenAI.ChatCompletionTool[];
  tool_choice?: OpenAI.ChatCompletionToolChoiceOption;
  // Deprecated alias for compatibility with older graphs
  max_tokens?: number;
  max_completion_tokens?: number;
  verbose?: boolean;
  temperature?: number;
  messages?: Array<OpenAI.ChatCompletionMessageParam>;
  message?: OpenAI.ChatCompletionMessageParam;
  response_format?: OpenAI.ResponseFormatText | OpenAI.ResponseFormatJSONObject | OpenAI.ResponseFormatJSONSchema;
} & GraphAILLMInputBase;

type OpenAIConfig = {
  baseURL?: string;
  apiKey?: string;
  apiVersion?: string; // Azure API version
  stream?: boolean;
  forWeb?: boolean;
  model?: string;
  dataStream?: boolean;
};
```
(08-llm-agents.md:5649-5672)

Key behaviors (08-llm-agents.md:5781-5844):
- pushes a single `message` input verbatim, else appends `prompt` as a `user` message; `images[0]` becomes an `image_url` (`detail: "high"`) user part.
- Azure detection: `baseURL` hostname ending `.openai.azure.com` → `new AzureOpenAI({ apiKey, endpoint: baseURL, apiVersion: apiVersion ?? "2025-04-01-preview" })`; otherwise `new OpenAI({ apiKey, baseURL, dangerouslyAllowBrowser: !!forWeb })`.
- `modelName = model || "gpt-4o"`; `max_completion_tokens: max_completion_tokens ?? max_tokens`; `temperature` is set only `if (modelName.startsWith("gpt-4"))` since reasoning models do not support it.
- `responseFormat` is parsed with `JSON.parse(text)` when `response_format` was requested (08-llm-agents.md:5739-5747); tool arguments are `JSON.parse`d into objects in `convToolCall` (08-llm-agents.md:5683-5698).
- Streaming uses `openai.chat.completions.stream({ ...chatParams, stream: true, stream_options: { include_usage: true } })`, forwarding text deltas and `tool_calls` deltas as `response.in_progress` payloads, ending with `finalChatCompletion()` (08-llm-agents.md:5846-5900).
- `openAIMockAgent` replays `"this is response result"` char-by-char via `streamTokenCallback` (08-llm-agents.md:5922-5938).

`openAIImageAgent` joins `[systemPrompt, userPrompt]` and calls `openai.images.generate({ model: model || "dall-e-3", prompt, n: 1, response_format: "url" })` (08-llm-agents.md:6092-6127).
## openai_fetch_agent (`llm_agents/openai_fetch_agent/src/openai_fetch_agent.ts`)
Browser-oriented variant ("OpenAI fetch agents for GraphAI and browser", 08-llm-agents.md:7196-7198) that calls `POST {baseURL ?? "https://api.openai.com/v1"}/chat/completions` with raw `fetch` and parses `data:` SSE lines manually until `[DONE]` (08-llm-agents.md:8058-8132). Requires `apiKey` in `params`/`config` (`throw new Error("OPENAI_API_KEY key is not set in params...")`, 08-llm-agents.md:8014-8016). Returns `{ text, tool, message, messages }` with only the first tool call exposed as `tool` (08-llm-agents.md:7959-7990). Has its own `openAIMockAgent` returning a canned `gpt-3.5-turbo-0125` completion (08-llm-agents.md:8135-8173).
## anthropic_agent (`llm_agents/anthropic_agent/src/`)
`@graphai/anthropic_agent`, env `ANTHROPIC_API_KEY` (08-llm-agents.md:199-258).
```ts
type AnthropicInputs = {
  verbose?: boolean;
  model?: string;
  temperature?: number;
  max_tokens?: number;
  tools?: any[];
  tool_choice?: any;
  messages?: Array<Anthropic.MessageParam>;
  response_format?: any;
} & GraphAILLMInputBase;

type AnthropicConfig = {
  apiKey?: string;
  model?: string;
  stream?: boolean;
  dataStream?: boolean;
  forWeb?: boolean;
};
```
(08-llm-agents.md:676-693)
- Merges `config`/`params`/`namedInputs` for content keys, but reads `apiKey`/`stream`/`dataStream`/`forWeb` from `config`/`params` only (08-llm-agents.md:780-795); default `model || "claude-sonnet-4-5"`, `temperature ?? 0.7`, `max_tokens ?? 8192` (08-llm-agents.md:828-836).
- Strips `system`-role messages from the API `messages` array and sends them as `system: systemPrompt || messageSystemPrompt` (08-llm-agents.md:802-836); maps OpenAI tool defs to `{ name, description, input_schema: parameters }` (08-llm-agents.md:814-825).
- `system_with_response_format` prepends `"Please return the following json object for the specified content."` plus `<description>system</description>` when `response_format` is set (08-llm-agents.md:763-778); streamed `responseFormat` extraction tolerates ```json fences (08-llm-agents.md:722-737).
- Result maps Anthropic usage to OpenAI names (`prompt_tokens`/`completion_tokens`/`total_tokens`) alongside raw usage (08-llm-agents.md:739-760); `src/utils.ts` holds the bidirectional converters `anthoropicToolCall2OpenAIToolCall`, `openAIToolCall2AnthropicToolCall`, `anthoropicTool2OpenAITool`, `convOpenAIToolsToAnthropicToolMessage` (08-llm-agents.md:967-1070), which merge consecutive `role: tool` messages into one `user` message with multiple `tool_result` blocks (08-llm-agents.md:1028-1069).
## gemini_agent (`llm_agents/gemini_agent/src/gemini_agent.ts`)
`@graphai/gemini_agent`, env `GOOGLE_GENAI_API_KEY`, asserted at runtime (`assert(!!key, "GOOGLE_GENAI_API_KEY is missing in the environment.")`, 08-llm-agents.md:2764-2766). Default model `gemini-2.5-flash` (08-llm-agents.md:2839-2841).
```ts
type GeminiInputs = {
  model?: string;
  temperature?: number;
  max_tokens?: number;
  tools?: Array<Record<string, any>>;
  tool_choice?: string;
  response_format?: GeminiResponseFormat;
  messages?: Array<GraphAILlmMessage>;
} & GraphAILLMInputBase;
```
(08-llm-agents.md:2661-2669)
- Splits history: pops `lastMessage`, sends the rest as `chats.create({ history })` with `assistant`→`model` role mapping and `system` messages rewritten as `"System Message: " + content` user parts, then sends `lastMessage.content` via `sendMessage`/`sendMessageStream` (08-llm-agents.md:2758-2762,2839-2851,2907-2912).
- `tools[].function` entries become `functionDeclarations`; empty result `[]` is returned when there is no last message or no streamed final response (08-llm-agents.md:2781-2786,2760-2762,2893-2895).
- `tool_calls` carry placeholder `id: "dummy"` with parsed `arguments: call.args ?? {}` (08-llm-agents.md:2698-2707).
- Fixed `HARM_CATEGORY_DANGEROUS_CONTENT` / `BLOCK_ONLY_HIGH` safety settings (08-llm-agents.md:2767-2772); unknown `tool_choice` warns and unknown `response_format.type` warns (expects `schema` or `json_schema`); `strict` is ignored with a warning (08-llm-agents.md:2807-2837).
## groq_agent (`llm_agents/groq_agent/src/groq_agent.ts`)
`@graphai/groq_agent` (`groq-sdk`), env `GROQ_API_KEY`; asserts both key and `model` (`assert(model !== undefined, "The model is missing. Set it in config, params or inputs.")`, 08-llm-agents.md:3929-3931). Documented models: `llama-3.1-8b-instant`, `llama-3.3-70b-versatile`, `meta-llama/llama-guard-4-12b` (08-llm-agents.md:3864-3880). Default `temperature ?? 0.7`; `tool_choice ?? "auto"` when `tools` present (08-llm-agents.md:3952-3971). Non-stream results map tool arguments via `JSON.parse` into `{ id, name, arguments }` (08-llm-agents.md:3882-3916); the streaming path notes `// maybe not suppor tool when streaming` and returns joined text only (08-llm-agents.md:4019-4034).
## replicate_agent (`llm_agents/replicate_agent/src/replicate_agent.ts`)
Minimal non-streaming agent (`stream: false`, env `REPLICATE_API_TOKEN`, npm `replicate`) (08-llm-agents.md:9713-9732):
```ts
export const replicateAgent: AgentFunction<ReplicateInputs, ReplicateResult, ReplicateInputs> = async ({ params, namedInputs }) => {
  const { prompt } = {
    ...params,
    ...namedInputs,
  };

  const userPrompt = getMergeValue(namedInputs, params, "mergeablePrompts", prompt);

  const replicate = new Replicate();

  const output = await replicate.run(params.model as any, { input: { prompt: userPrompt as any } });

  const content = (output as string[]).join("");
  const message: GraphAIMessagePayload = { role: "assistant", content };
  return {
    choices: [{ message }],
    text: content,
    message,
    usage: {},
  };
};
```
(08-llm-agents.md:9691-9711)
Example model: `meta/meta-llama-3-70b-instruct` (08-llm-agents.md:9436-9457).
## slashgpt_agent (`llm_agents/slashgpt_agent/src/slashgpt_agent.ts`)
Legacy wrapper around the `slashgpt` npm package (`ChatSession`/`ChatConfig` with `manifest` + `query` params), explicitly in maintenance mode ("will no longer be updated. Please use other agents like OpenAI Agent", 08-llm-agents.md:9851-9852,9887-9892):
```ts
const session = new ChatSession(config, params.manifest ?? {});

const query = params?.query ? [params.query] : [];
const contents = query.concat(namedInputs.array ?? []);

session.append_user_question(contents.join("\n"));
await session.call_loop(
  () => {},
  (token: string) => {
    if (filterParams && filterParams.streamTokenCallback && token) {
      filterParams.streamTokenCallback(token);
    }
  },
);
return session.history.messages();
```
(08-llm-agents.md:10087-10102)
## token_bound_string_agent (`llm_agents/token_bound_string_agent/src/token_bound_string_agent.ts`)
Non-LLM helper that packs a relevance-sorted `chunks: Array<string>` input into one string under a token budget using `tiktoken` `cl100k_base` encoding; default `limit` 5000 (08-llm-agents.md:10462-10475):
```ts
const defaultMaxToken = 5000;
const encoder = get_encoding("cl100k_base");
```
(08-llm-agents.md:10465-10466)
Returns `{ content, tokenCount, endIndex }`; sample with `limit: 80` yields `tokenCount: 79, endIndex: 6` (08-llm-agents.md:10537-10566).
## tools_agent (`llm_agents/tools_agent/src/`)
Exports `toolsAgent` (parallel `mapAgent` fan-out) and `toolsSequentialAgent` (loop with `shiftAgent` over `tool_calls`) from `@graphai/tools_agent` (08-llm-agents.md:10631-10639,11048-11056). Tool names use the `agentName--funcName` convention, split in-graph as `:llmToolCall.name.split(--).$0` / `.$1` to route `arg`/`func`/`tool_call` into the target agent (08-llm-agents.md:11326-11335,11136-11143). Parallel flow: `llmCallWithTools` → `mapAgent` over `tool_calls` (`rowKey: "llmToolCall"`, `compositeResult: true`) → `role: tool` response messages with `extra: { agent, arg, func }` → second LLM call → `mergedData` keyed by tool name (08-llm-agents.md:11299-11408). Text-only path (`unless: ":llmCallWithTools.tool.id"`) just appends the reply; final `result` picks the first existing of the two branches via `arrayFindFirstExistsAgent` (08-llm-agents.md:11287-11298,11409-11414). Sample wiring uses `llmAgent: "openAIAgent"` with `lightAgent--toggleLight` tools (08-llm-agents.md:10654-10692).
## playground (`llm_agents/playground/`)
Dev-only Electron/CLI harnesses (`run_tools.ts`, `run_tools_electron.ts`, `mulmo_vision_agent.ts`, loggers) for exercising the tool loop, not shipped agents (08-llm-agents.md:8709-9373).
## Truncation note
One line in the chunk's rendering of `llm_agents/openai_agent/src/openai_agent.ts` agent-info `params.messages` schema is cut (`... (truncated, 736 more characters)`, 08-llm-agents.md:6067-6068); no other file in the chunk notes truncation.
**Covers:** `llm_agents/README.md`, `llm_agents/llm_utils/`, `llm_agents/openai_agent/`, `llm_agents/openai_fetch_agent/`, `llm_agents/anthropic_agent/`, `llm_agents/gemini_agent/`, `llm_agents/groq_agent/`, `llm_agents/replicate_agent/`, `llm_agents/slashgpt_agent/`, `llm_agents/token_bound_string_agent/`, `llm_agents/tools_agent/`, `llm_agents/playground/`
