[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Packages
**In one sentence:** The `packages/` tree ships the SDK as five versioned npm packages — a `@openai/agents` facade over provider-agnostic `@openai/agents-core`, OpenAI transport `@openai/agents-openai`, voice `@openai/agents-realtime`, and vendor `@openai/agents-extensions` — plus each package's tests and configs.
## Key points
- `@openai/agents` (v0.19.0) is a thin facade: it installs an `OpenAIProvider` default with `cacheResponsesWebSocketModels: false`, enables the default OpenAI tracing exporter, then re-exports core, OpenAI, and realtime (`packages/agents/src/index.ts:1`, `packages/agents/src/index.ts:5`, `packages/agents/src/index.ts:10`, `packages/agents/src/index.ts:23`).
- The facade exposes seven subpaths (`.`, `./testing`, `./sandbox`, `./sandbox/local`, `./realtime`, `./realtime/testing`, `./utils`), each a 2-line re-export of the underlying package, and sandbox symbols are deliberately absent from the root export (`packages/agents/package.json:10`, `packages/agents/src/sandbox/index.ts:1`, `packages/agents/test/index.test.ts:87`).
- `@openai/agents-core` (v0.19.0) is the provider-agnostic engine — agents, tools, handoffs, guardrails, sessions, tracing, sandbox, runner — with subpaths for `model`, `testing`, `utils`, `extensions`, `sandbox/*`, `types`, and per-platform `_shims` / `_shims/config` (`packages/agents-core/package.json:2`, `packages/agents-core/package.json:16`, `packages/agents-core/src/index.ts:1`).
- `@openai/agents-openai` binds core to the OpenAI API via `OpenAIProvider` with `useResponses` / `useResponsesWebSocket` options, Responses and Chat Completions models, hosted tools, and OpenAI-backed sessions (`packages/agents-openai/src/index.ts:1`, `packages/agents-openai/src/openaiProvider.ts:20`, `packages/agents-openai/src/defaults.ts:5`).
- `@openai/agents-realtime` provides `RealtimeAgent` / `RealtimeSession` over WebRTC, WebSocket, and SIP transports, and its `RealtimeAgentConfiguration` omits text-run fields such as `model`, `handoffs`, `modelSettings`, and `outputType` (`packages/agents-realtime/src/index.ts:3`, `packages/agents-realtime/src/realtimeAgent.ts:10`).
- `@openai/agents-extensions` (`v0.19.0`) adds vendor transports (`CloudflareRealtimeTransport`, `TwilioRealtimeTransport`), AI-SDK adapters, Codex support, and hosted sandbox backends (Blaxel, Cloudflare, Daytona, E2B, Modal, Runloop, Vercel) (`packages/agents-extensions/src/index.ts:1`, `packages/agents-extensions/src/metadata.ts:3`).
- Test doubles live behind `testing` subpaths: core's `ScriptedModel` / `scriptedSandboxSession` helpers and realtime's `ScriptedRealtimeTransport`, each re-exported by the facade without cross-mixing (`packages/agents-core/src/testing/index.ts:1`, `packages/agents/test/testing.test.ts:11`).
- Supported runtimes are Node.js 22+, Deno, and Bun (Cloudflare Workers with `nodejs_compat` experimental), installed via `npm install @openai/agents zod` with `zod ^4.0.0` as peer (`packages/agents/README.md:30`, `packages/agents/README.md:43`, `packages/agents/package.json:57`).
---
## Facade package (`packages/agents`)
Default-provider wiring (`packages/agents/src/index.ts:1`):
```ts
import { setDefaultModelProvider } from '@openai/agents-core';
import { OpenAIProvider } from '@openai/agents-openai';
import { setDefaultOpenAITracingExporter } from '@openai/agents-openai';

setDefaultModelProvider(
  new OpenAIProvider({ cacheResponsesWebSocketModels: false }),
);
setDefaultOpenAITracingExporter();

export * from '@openai/agents-core';
export * from '@openai/agents-openai';
export { applyPatchTool, shellTool } from '@openai/agents-core';
export type {
  Shell,
  ShellAction,
  ShellResult,
  ShellOutputResult,
  ApplyPatchOperation,
  ApplyPatchResult,
  Editor,
  ShellTool,
  ApplyPatchTool,
} from '@openai/agents-core';
export * as realtime from '@openai/agents-realtime';
```
Subpath shims, one per file (`packages/agents/src/sandbox/index.ts:1`, `packages/agents/src/sandbox/local.ts:1`, `packages/agents/src/testing/index.ts:1`, `packages/agents/src/utils/index.ts:1`, `packages/agents/src/realtime/index.ts:1`):
```ts
export * from '@openai/agents-core/sandbox';
export * from '@openai/agents-core/sandbox/local';
export * from '@openai/agents-core/testing';
export * from '@openai/agents-core/utils';
export * from '@openai/agents-realtime';
```
Export map (`packages/agents/package.json:10`): `.`, `./testing`, `./sandbox`, `./sandbox/local`, `./realtime`, `./realtime/testing` (with `react-native`/`browser` conditions), `./utils`. Dependencies are the three workspace packages plus `openai ^7.2.0` (`packages/agents/package.json:54`).

Quickstarts (`packages/agents/README.md:48`): text agent via `new Agent(...)` + `run(...)`; sandbox agent via `SandboxAgent` + `UnixLocalSandboxClient` (macOS/Linux; Windows uses `DockerSandboxClient` or hosted); realtime via `RealtimeAgent` + `RealtimeSession.connect({ apiKey })`.

## Core engine (`packages/agents-core`)
Barrel exports (`packages/agents-core/src/index.ts:1`) cover: `Agent`/`AgentConfiguration`, tools (`tool`, `FunctionTool`, `Tool`), handoffs, guardrails (`defineInputGuardrail`, `defineOutputGuardrail`), lifecycle (`AgentHooks`), `RunContext`, `RunState`, `RunResult`/`StreamedRunResult`, `Runner`, `setDefaultModelProvider`, `retryPolicies`, sessions (`Session`, `MemorySession`, `applySessionHistoryMutations`), tracing (`addTraceProcessor`, `setTraceProcessors`, `startTraceExportLoop`, `TraceProvider`), `protocol` namespace, and `Usage`.
| Subpath | Maps to |
|---|---|
| `.` / `./model` / `./types` | Agent, model, protocol types |
| `./testing` | `ScriptedModel`, `scriptedSandboxSession` + step builders |
| `./utils` (+ `./utils/internal`) | applyDiff, messages, strictToolSchema, zod compat, tool helpers |
| `./extensions` | `handoffFilters`, `handoffPrompt` |
| `./sandbox`, `./sandbox/local`, `./sandbox/internal`, `./sandbox/internal/process` | Sandbox agent runtime |
| `./_shims`, `./_shims/config` | Per-platform `node`/`browser`/`workerd`/`react-native` shims |
Runtime config (`packages/agents-core/src/config.ts:1`): `loadEnv()`, `setSensitiveDataLoggingEnabled(enabled)`, plus `tracing` and `logging` config objects. MCP client deps are optional: `@modelcontextprotocol/client ^2.0.0` is an `optionalDependency`, `zod ^4.0.0` an optional peer (`packages/agents-core/package.json:49`).

## Tools, handoffs, guardrails
- Tools (`packages/agents-core/src/tool.ts:1`): `tool()` factory over `FunctionTool` / `HostedTool` / `ComputerTool` / `ShellTool` / `ApplyPatchTool`, with approval inputs, timeout errors (`ToolTimeoutError`), and invalid input/output failure helpers (`toolInputError.ts`, `toolOutputError.ts`).
- Handoffs (`packages/agents-core/src/handoff.ts:16`): `HandoffInputData` carries `inputHistory: string | AgentInputItem[]`; helpers resolve names via `toFunctionToolName`.
- Guardrails (`packages/agents-core/src/guardrail.ts:10`): `GuardrailDefinition = InputGuardrailDefinition | OutputGuardrailDefinition`; `GuardrailFunctionOutput` uses `tripwireTriggered: boolean` to halt execution.
- Sessions (`packages/agents-core/src/memory/session.ts:6`): `Session` interface with `SessionInputCallback(historyItems, newItems)`, history-rewrite mutations, and `MemorySession` plus idempotent transaction support.
- Tracing (`packages/agents-core/src/tracing/index.ts:1`): `addTraceProcessor`, `setTraceProcessors`, `setTracingDisabled`, `dispatchTrace`/`dispatchSpan*`, `startTraceExportLoop`, `Span`/`Trace` types.

## OpenAI binding (`packages/agents-openai`)
Public surface (`packages/agents-openai/src/index.ts:1`): `OpenAIProvider`, `OpenAIResponsesModel` / `OpenAIResponsesWSModel` / `OpenAIChatCompletionsModel`, `withResponsesWebSocketSession`, raw stream-event guards, client/key setters, `OpenAITracingExporter`, hosted tools (`webSearchTool`, `fileSearchTool`, `codeInterpreterTool`, `programmaticToolCallingTool`, `toolSearchTool`, `imageGenerationTool`), and sessions (`OpenAIConversationsSession`, `OpenAIResponsesCompactionSession`).
Defaults (`packages/agents-openai/src/defaults.ts:5`):
```ts
export const DEFAULT_OPENAI_API = 'responses';
export const DEFAULT_OPENAI_MODEL = 'gpt-5.6-luna';
export const DEFAULT_OPENAI_RESPONSES_TRANSPORT = 'http';
```
| Setter | Values |
|---|---|
| `setOpenAIAPI(value)` | `'chat_completions'` \| `'responses'` |
| `setOpenAIResponsesTransport(value)` | `'http'` \| `'websocket'` |
| `setDefaultOpenAIClient(client)` / `setDefaultOpenAIKey(key)` / `setTracingExportApiKey(key)` | client / key overrides (env fallback `OPENAI_API_KEY`) |
`OpenAIProviderOptions` (`packages/agents-openai/src/openaiProvider.ts:20`): `apiKey`, `baseURL`, `websocketBaseURL`, `cacheResponsesWebSocketModels`, `organization`, `project`, `useResponses`, `useResponsesWebSocket`, `strictFeatureValidation`, `responsesWebSocketOptions`, `openAIClient`. Requests carry `HEADERS = { 'User-Agent': 'Agents/JavaScript <version>' }` (`packages/agents-openai/src/defaults.ts:59`). Hosted-tool statuses are zod enums, e.g. `WebSearchStatus = z.enum([...]).default('failed')` (`packages/agents-openai/src/tools.ts:15`).

## Realtime (`packages/agents-realtime`)
Entry (`packages/agents-realtime/src/index.ts:3`) exports `RealtimeAgent`, `RealtimeSession` (+ `RealtimeSessionOptions`, `RealtimeSessionConnectOptions`, `RealtimeContextData`, `RealtimeToolExecutionConfig`), transports (`OpenAIRealtimeWebRTC`/`WebRTCState`, `OpenAIRealtimeWebSocket`/`WebSocketState`, `OpenAIRealtimeSIP`), base (`OpenAIRealtimeBase`, `DEFAULT_OPENAI_REALTIME_MODEL`, `DEFAULT_OPENAI_REALTIME_SESSION_CONFIG`), `RealtimeOutputGuardrail`, items, transport-layer events, base64 `utils`, and `backgroundResult`/`isBackgroundResult`. Realtime agent config drops text-run fields (`packages/agents-realtime/src/realtimeAgent.ts:10`):
```ts
export type RealtimeAgentConfiguration<TContext = UnknownContext> = Partial<
  Omit<
    AgentConfiguration<RealtimeContextData<TContext>, TextOutput>,
    | 'model'
    | 'handoffs'
    | 'modelSettings'
    | 'outputType'
    | 'toolUseBehavior'
    | 'resetToolChoice'
    | 'outputGuardrails'
    | 'inputGuardrails'
    | 'model'
  >
> & { name: string; /* ... */ };
```

## Sandbox (core)
Index (`packages/agents-core/src/sandbox/index.ts:1`) re-exports `agent`, `capabilities`, `client`, `entries`, `errors`, `events`, `manifest` (`Manifest`, `cloneManifest`, env-value references), `pathGrants`, `permissions`, `session`, `snapshot`, `users`, `workspacePaths`, `runtime`. Capabilities cover `base`, `compaction`, `filesystem`, `memory`, `shell`, `skills`, `transport`; sandboxes cover `docker`, `unixLocal`, and shared helpers (`localWorkspace`, `localSnapshots`, `pty`, `runProcess`, `shellCommand`).

## Extensions (`packages/agents-extensions`)
Root only re-exports the two realtime transports (`packages/agents-extensions/src/index.ts:1`):
```ts
export * from './CloudflareRealtimeTransport';
export * from './TwilioRealtimeTransport';
```
Remaining trees (per file headings in the chunk): `src/ai-sdk/` (model adapter, message conversion, usage, `ai-sdk-ui` streams), `src/experimental/codex/`, and `src/sandbox/{blaxel,cloudflare,daytona,e2b,modal,runloop,vercel}/` each with `sandbox.ts` + `mounts.ts`, plus `src/sandbox/shared/` helpers.

## Tests and build configs
Each package ships `tsconfig.json` (`outDir: ./dist`, `rootDir: ./src`), `tsconfig.test.json` (adds `test/**/*.ts`), and `tsconfig.dist-check.json` (noEmit against `dist/**/*.d.ts` with workspace `paths`), plus `prebuild: node ../../scripts/embedMeta.mts` generating `src/metadata.ts` (`METADATA` with name/version/versions). Test entry points assert the public surface: facade exports and sandbox-subpath isolation (`packages/agents/test/index.test.ts:18`), metadata stability, and testing-subpath re-export identity without realtime mixing (`packages/agents/test/testing.test.ts:11`).

> Note on chunk truncation: the chunk excerpts large files and marks the rest truncated, so internals beyond the shown heads are not covered here. Cut files include `packages/agents/CHANGELOG.md`, `packages/agents-core/CHANGELOG.md`, `agent.ts`, `run.ts`, `tool.ts`, `mcp.ts`, `mcpServers.ts`, `model.ts`, `result.ts`, `runContext.ts`, `types/protocol.ts`, all of `runner/` internals (`toolExecution`, `turnResolution`, `sessionPersistence`, `modelRetry`, `modelOutputs`, `conversation`, `guardrails`, `runLoop`, `blockedOutputPersistence`, `modelPreparation`, `toolSearch`, `items`), sandbox internals (`manifest`, `mountSecurity`, `docker`, `unixLocal`, `localWorkspace`, `localSnapshots`, `capabilities/filesystem|memory|skills`, `memory/*`, `runtime/manager|sessionState|providedSessionManifest`, `errors`), `shims/mcp-server/node.ts`, `testing/scriptedModel.ts`, `testing/scriptedSandboxSession.ts`, `utils/strictToolSchema.ts|tools.ts|zodJsonSchemaCompat.ts`, `tracing/{context,createSpans,processor,provider}.ts`, and most `test/**` files (210 truncated sections total).

**Covers:** `packages/agents/{package.json,README.md,src/index.ts,src/metadata.ts,src/realtime/index.ts,src/realtime/testing/index.ts,src/sandbox/index.ts,src/sandbox/local.ts,src/testing/index.ts,src/utils/index.ts,test/index.test.ts,test/metadata.test.ts,test/testing.test.ts,tsconfig*.json}`; `packages/agents-core/{package.json,src/index.ts,src/config.ts,src/guardrail.ts,src/handoff.ts,src/memory/session.ts,src/model.ts,src/tool.ts,src/mcp.ts,src/run.ts,src/sandbox/index.ts,src/testing/index.ts,src/tracing/index.ts,src/metadata.ts}`; `packages/agents-openai/{src/index.ts,src/defaults.ts,src/openaiProvider.ts,src/tools.ts,src/realtimeAgent-adjacent realtime package src/index.ts,src/realtimeAgent.ts}`; `packages/agents-realtime/{package.json,src/index.ts,src/realtimeAgent.ts}`; `packages/agents-extensions/{package.json,src/index.ts,src/metadata.ts}`
