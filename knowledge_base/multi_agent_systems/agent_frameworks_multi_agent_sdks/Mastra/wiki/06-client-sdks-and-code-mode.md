[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Client SDKs and Code Mode
**In one sentence:** This component is the entire client-facing surface of Mastra — the `@mastra/ai-sdk` server-route/stream adapters that expose agents, networks, and workflows as AI-SDK-compatible UI streams, the `@mastra/client-js` typed HTTP client, the `@mastra/react` hooks/UI/voice layer, and the two in-process Code Mode transports (`@mastra/isolated-vm`, `@mastra/quickjs`) that run model-authored TypeScript in a sandbox without a separate process.
## Key points
- `@mastra/ai-sdk` registers HTTP POST routes (`chatRoute`, `networkRoute`, `workflowRoute`) and pairs each with a framework-agnostic handler (`handleChatStream`, `handleNetworkStream`, `handleWorkflowStream`) usable outside Mastra's own `apiRoutes`, e.g. in a Next.js App Router `POST` handler (client-sdks/ai-sdk/src/index.ts:1, client-sdks/ai-sdk/src/chat-route.ts:200, client-sdks/ai-sdk/src/network-route.ts:60, client-sdks/ai-sdk/src/workflow-route.ts:60).
- Every stream API is versioned `v5 | v6 | v7` (default `v5`); v6/v7 share one chunk-conversion runtime while their public `UIMessage`/`UIMessageStream` types come from `@internal/ai-v6` / `@internal/ai-v7` (client-sdks/ai-sdk/src/public-types.ts:18, client-sdks/ai-sdk/src/convert-streams.ts:190).
- `handleChatStream` supports tool-call approval resumes: `extractV6NativeApprovals` collects `approval-responded` parts keyed by a composite `runId::toolCallId` id (split on `APPROVAL_ID_SEPARATOR = '::'`) and replays each target sequentially through `agent.resumeStream` (client-sdks/ai-sdk/src/chat-route.ts:35, client-sdks/ai-sdk/src/helpers.ts:20).
- `withMastra(model, options?)` wraps an AI SDK v2 or v3 language model with Mastra memory (storage + threadId + optional semantic recall / working memory) and input/output processors (client-sdks/ai-sdk/src/middleware.ts:225, client-sdks/ai-sdk/src/middleware.ts:298).
- SSE responses can be wrapped with `withSseHeartbeat(response, heartbeatMs)`, which inserts `: heartbeat` comments only between complete SSE frames and returns the response unchanged when `heartbeatMs` is omitted or `<= 0` (client-sdks/ai-sdk/src/sse-heartbeat.ts:30).
- `@mastra/client-js` (`MastraClient extends BaseResource`) is the typed client for a running Mastra server: `BaseResource.request()` retries with exponential backoff, never retries 4xx/501 or aborted requests, and serializes non-FormData bodies as JSON (client-sdks/client-js/src/resources/base.ts:20, client-sdks/client-js/src/client.ts:80, client-sdks/client-js/src/types.ts:25).
- `@mastra/react` requires React 19+ and centers on `MastraReactProvider` (defaults `credentials: 'include'`) plus `useMastraClient()`, agent hooks (`useChat`), workflow hooks (`useStreamWorkflow`), voice helpers, message accumulation utilities, and a `@mastra/react/ui` component entry point (client-sdks/react/src/mastra-client-context.tsx:20, client-sdks/react/src/index.ts:1, client-sdks/react/src/workflows/use-stream-workflow.ts:18).
- Code Mode ships two interchangeable in-process transports implementing `CodeModeTransport` with `requiresSandbox = false`: `IsolatedVmCodeModeTransport` (V8 isolate via `isolated-vm`, TypeScript stripped with esbuild, default 128 MiB heap, requires `--no-node-snapshot` on Node 20+) and `QuickJsCodeModeTransport` (QuickJS compiled to WebAssembly, types stripped with `ts-blank-space`, sync build with deferred promises so `Promise.all` tool batches work) (code-mode/isolated-vm/src/transport.ts:1, code-mode/quickjs/src/transport.ts:1).
---
## AI SDK server routes (chat, network, workflow)
`client-sdks/ai-sdk/src/index.ts:1` re-exports the three route/handler pairs:
```ts
export { chatRoute, handleChatStream } from './chat-route';
export { workflowRoute, handleWorkflowStream } from './workflow-route';
export { networkRoute, handleNetworkStream } from './network-route';
export { toAISdkStream, toAISdkV5Stream } from './convert-streams';
export { workflowSnapshotToStream } from './convert-snapshot';
export { smoothStream } from './smooth-stream';
export { withSseHeartbeat, assertValidHeartbeatMs } from './sse-heartbeat';
export { withMastra } from './middleware';
```
`chatRoute({ path: '/chat/:agentId' })` (client-sdks/ai-sdk/README.md:29) registers the endpoint under `mastra.server.apiRoutes`; the README's minimal example is:
```ts
import { chatRoute } from '@mastra/ai-sdk';
export const mastra = new Mastra({
  server: { apiRoutes: [chatRoute({ path: '/chat/:agentId' })] },
});
```
`handleChatStream` overloads (client-sdks/ai-sdk/src/chat-route.ts:270) accept version-tagged options and return the matching stream type:
```ts
export function handleChatStream<UI_MESSAGE extends V5UIMessage ...>(options: ChatStreamHandlerOptionsV5<...>): Promise<V5UIMessageStream<UI_MESSAGE>>;
export function handleChatStream<UI_MESSAGE extends V6UIMessage ...>(options: ChatStreamHandlerOptionsV6<...>): Promise<V6UIMessageStream<UI_MESSAGE>>;
export function handleChatStream<UI_MESSAGE extends V7UIMessage ...>(options: ChatStreamHandlerOptionsV7<...>): Promise<V7UIMessageStream<UI_MESSAGE>>;
```
Exact parameter names on `ChatStreamHandlerOptions` (client-sdks/ai-sdk/src/chat-route.ts:150): `mastra`, `agentId`, `agentVersion`, `params`, `defaultOptions`, `experimentalTransform`, `version`, `sendStart` (default `true`), `sendFinish` (default `true`), `sendReasoning` (default `false`), `sendSources` (default `false`), `includeSubAgentMetadata` (default `true`), `onError`, `messageMetadata` (also receives the run's `traceId` via `WithTraceId`, client-sdks/ai-sdk/src/public-types.ts:9). `params` adds `messages`, optional `resumeData`, and `trigger?: 'submit-message' | 'regenerate-message'` (client-sdks/ai-sdk/src/chat-route.ts:130). Requests carry the raw HTTP abort signal through to `agent.stream()` via `abortSignal` (client-sdks/ai-sdk/src/__tests__/abort-signal.test.ts:778). Continuation responses after client-side `addToolResult` reuse the first response's `messageId` in the `start` event so `useChat` appends instead of duplicating (client-sdks/ai-sdk/src/__tests__/add-tool-result-message-id.test.ts:1075).

| `networkRoute` option | Meaning (client-sdks/ai-sdk/src/network-route.ts:105) |
|---|---|
| `path` (default `'/network/:agentId'`) | Route path; must contain `:agentId` unless `agent` is set |
| `agent` | Fixed routing-agent id for non-dynamic paths |
| `defaultOptions` | `NetworkOptions` passed to network execution (`maxSteps`, etc.) |
| `version` (`'v5' \| 'v6' \| 'v7'`, default `'v5'`) | UI-message wire version |
| `agentVersion` | `{ versionId }` or `{ status: 'draft' \| 'published' }` |

| `workflowRoute` option | Meaning (client-sdks/ai-sdk/src/workflow-route.ts:190) |
|---|---|
| `path` (default `'/api/workflows/:workflowId/stream'`) | Route path; must contain `:workflowId` unless `workflow` is set |
| `workflow` | Fixed workflow id for non-dynamic paths |
| `includeTextStreamParts` (default `true`) | Whether text stream parts are included |
| `version` / `sendReasoning` / `sendSources` | Same wire-version and opt-in content flags as chat |

`WorkflowStreamHandlerParams` exact names (client-sdks/ai-sdk/src/workflow-route.ts:30): `runId`, `resourceId`, `inputData`, `initialState`, `resumeData`, `requestContext`, `tracingOptions`, `step`. Each route validates its dynamic segment and throws (e.g. `'Path must include :agentId ... or pass the agent explicitly'`, client-sdks/ai-sdk/src/network-route.ts:140; the `:workflowId` equivalent, client-sdks/ai-sdk/src/workflow-route.ts:215). Credential headers (`authorization`, `proxy-authorization`, `x-api-key`, `api-key`, `x-goog-api-key`, `cookie`) are forwarded, not dropped (client-sdks/ai-sdk/src/chat-route.ts:120).
## Stream conversion (`convert-streams`, `convert-messages`, `convert-snapshot`, `transformers`)
`toAISdkStream` dispatches on `{ from: 'agent' | 'workflow' | 'network' }` × `{ version: 'v5' | 'v6' | 'v7' }`: workflow streams pipe through `WorkflowStreamToAISDKTransformer` / `WorkflowStreamToAISDKV6Transformer`, network streams through `AgentNetworkToAISDKTransformer` / `...V6Transformer`, and agent streams run `applyMastraStreamTransforms` first and then `AgentStreamToAISDKTransformer` / `...V6Transformer` (client-sdks/ai-sdk/src/convert-streams.ts:120, client-sdks/ai-sdk/src/convert-streams.ts:190). Agent option names (client-sdks/ai-sdk/src/convert-streams.ts:60): `from`, `lastMessageId`, `sendStart`, `sendFinish`, `sendReasoning`, `sendSources`, `includeSubAgentMetadata`, `experimentalTransform`, `messageMetadata`, `onError`. The v7 UI stream is emitted through the v6 chunk-conversion path because "the v6 chunk shape is a subset of v7's" (client-sdks/ai-sdk/src/convert-streams.ts:200). `toAISdkV5Stream` is the v5-only alias (client-sdks/ai-sdk/src/index.ts:19).
`toAISdkMessages(messages, options?)` normalizes `string | string[] | MessageInput | MessageInput[]` (V4/V5/V6 UI or model messages, `MastraDBMessage`, legacy `MastraMessageV1`) to the UI-message type of the selected version, filtering out `<system-reminder>` messages (processors stamp `metadata.systemReminder` / `dynamicAgentsMdReminder`) (client-sdks/ai-sdk/src/convert-messages.ts:1, client-sdks/ai-sdk/src/convert-messages.ts:85).
`workflowSnapshotToStream(workflowRun)` replays a stored `WorkflowState` (from `getWorkflowRunById`) as the same `start` / `WorkflowDataPart` / `WorkflowStepDataPart` / `finish` chunks the live transformer emits, so history renders in the same `useChat`-powered components (client-sdks/ai-sdk/src/convert-snapshot.ts:15):
```ts
export function workflowSnapshotToStream(
  workflowRun: WorkflowState,
): ReadableStream<WorkflowDataPart | WorkflowStepDataPart | { type: 'start' } | { type: 'finish' }>
```
Transformer output part types (client-sdks/ai-sdk/src/transformers.ts:400): `WorkflowDataPart`, `WorkflowStepDataPart`, `NetworkDataPart`, `AgentDataPart`, `AgentStepDataPart`, plus ancestry-carrying `AgentDataPartWithAncestry` / `AgentStepDataPartWithAncestry`. The agent transformer holds the `start` chunk (and preceding `data-*`) until the first `step-start` so the announced id matches the persisted response id when processors rotate it, buffers steps, and suppresses duplicate `start`/`finish` across approval-resume legs (client-sdks/ai-sdk/src/transformers.ts:520). Background-task lifecycle chunks (`background-task-started|running|output|completed|failed|progress`) forward as `data-background-task-*` parts in agent, v6, and workflow-step-output streams (client-sdks/ai-sdk/src/__tests__/background-task-stream.test.ts:1123).
## Helpers, utils, smooth-stream
`APPROVAL_ID_SEPARATOR = '::'` (client-sdks/ai-sdk/src/helpers.ts:20): run and tool-call ids are "hex + hyphens" / "alphanumeric + underscores", so `::` never collides; the server splits the composite approval id to recover `runId` for `resumeStream`, skipping parts whose embedded id mismatches `part.toolCallId` (client-sdks/ai-sdk/src/chat-route.ts:35). `toAISDKFinishReason` maps Mastra-only `'tripwire'` / `'retry'` to `'other'` (client-sdks/ai-sdk/src/helpers.ts:28).
`safeParseErrorObject` strips `requestBodyValues`, `responseBody`, `responseHeaders`, `data`, `prompt` so a failed LLM call cannot leak the system prompt to the chat client; callers wanting richer diagnostics pass their own `onError` (client-sdks/ai-sdk/src/utils.ts:40). `isDataChunkType` matches `type.startsWith('data-')`; `isMastraTextStreamChunk` enumerates the text/reasoning/tool/start/finish/object/tripwire/raw family plus `background-task-*` (client-sdks/ai-sdk/src/utils.ts:3).
`smoothStream(options?)` returns a reusable `MastraStreamTransform` factory (a fresh `TransformStream` per request, since a `TransformStream` instance is single-use) that delays text/reasoning into consistent chunks; `applyMastraStreamTransforms` reduces one or many transforms over the stream (client-sdks/ai-sdk/src/smooth-stream.ts:15).
## Model middleware (`withMastra`)
Overloads accept a v2 or v3 language model and return the same version (client-sdks/ai-sdk/src/middleware.ts:298):
```ts
export function withMastra(model: LanguageModelV2, options?: WithMastraOptions): LanguageModelV2;
export function withMastra(model: LanguageModelV3, options?: WithMastraOptions): LanguageModelV3;
```
| Option | Meaning (client-sdks/ai-sdk/src/middleware.ts:203) |
|---|---|
| `memory.storage` (required with `memory`) | `MemoryStorage` adapter for persistence |
| `memory.threadId` (required with `memory`) | Conversation thread id |
| `memory.resourceId` | User/session identifier |
| `memory.lastMessages` (`number \| false`) | Recent-message window |
| `memory.semanticRecall` | RAG recall; requires `vector` + `embedder` plus `topK`, `messageRange` (client-sdks/ai-sdk/src/middleware.ts:60) |
| `memory.workingMemory` | Persistent user-data template, e.g. `'# User Profile\n- **Name**:...'` |
| `memory.readOnly` | Persist nothing |
| `inputProcessors` / `outputProcessors` | Extra processors; memory auto-prepends `MessageHistory`/`SemanticRecall`/`WorkingMemory` as configured |

## `@mastra/client-js`: typed server client
`@mastra/client-js` "is the typed JavaScript client for a running Mastra server ... without constructing HTTP requests directly" (client-sdks/client-js/README.md:3): `new MastraClient({ baseUrl: 'http://localhost:4111' })`, `client.getAgent('assistant')`, `agent.generate('...')` (client-sdks/client-js/README.md:12). Package exports (client-sdks/client-js/src/index.ts:1): `./client`, `./types`, `./tools`, `./agent-learning`, channels/A2A/agent-controller/observability types, and generated route types.
| `ClientOptions` field | Meaning (client-sdks/client-js/src/types.ts:120) |
|---|---|
| `baseUrl` (required) | Server origin, e.g. `http://localhost:4111` |
| `apiPrefix` (default `'/api'`) | Must match the server's `apiPrefix` |
| `retries` (default `3`) | Retry attempts; must be a non-negative safe integer |
| `backoffMs` (default `100`) / `maxBackoffMs` (default `1000`) | Exponential backoff bounds |
| `headers` | Extra headers on every request |
| `abortSignal` | Client-wide abort signal merged per request |
| `credentials` | `'omit' \| 'same-origin' \| 'include'` fetch credentials mode |
| `fetch` | Custom fetch (e.g. Tauri) |
`BaseResource.request(path, options?)` (client-sdks/client-js/src/resources/base.ts:20) builds `${baseUrl}${apiPrefix}${path}`, sets `content-type: application/json` for JSON bodies on POST/PUT/PATCH/DELETE, throws `MastraClientError(status, statusText, message, body)` on non-OK, returns the raw `Response` when `options.stream` is set, doubles the delay per attempt, and never retries aborted requests, `AbortError`s, 4xx, or 501. Resource barrel (client-sdks/client-js/src/resources/index.ts:1): `agent`, `memory-thread`, `vector`, `tool`, `processor`, `base`, `conversations`, `workflow`, `a2a`, `mcp-tool`, `agent-builder`, `observability`, `stored-agent`, `dynamic-workflow`, `stored-prompt-block`, `stored-mcp-client`, `stored-scorer`, `tool-provider`, `processor-provider`, `workspace`, `stored-skill`, `responses`, `channels`, `agent-controller`. `MastraClient` also surfaces memory-thread listing, agent controllers, and a `RequestContext` re-export (client-sdks/client-js/src/client.ts:80, client-sdks/client-js/src/index.ts:30). Adjacent modules: `agent-learning.ts` trace-signal catalog/progress types (`SignalCatalogEntry`, `EntityLearningProgressResponse`, `TraceSignalDefinition`, client-sdks/client-js/src/agent-learning.ts:1); `observability/collector.ts` power-user collector (client-sdks/client-js/src/observability/collector.ts:1); `utils/` stream processors `processMastraStream`, `processMastraNetworkStream`, `processA2AStream`, client-tool model-output helpers, A2A signature verification, and zod-to-JSON-schema (client-sdks/client-js/src/utils/process-mastra-stream.ts:1, client-sdks/client-js/src/utils/verify-agent-card-signature.ts:1).
## `@mastra/react`: provider, hooks, workflows, voice, UI
Install `npm install @mastra/react`; wrap once with `<MastraReactProvider baseUrl="http://localhost:4111">` (client-sdks/react/README.md:5). Provider props (client-sdks/react/src/mastra-client-context.tsx:20): `children`, `baseUrl?`, `headers?`, `apiPrefix?` (default `'/api'`), `credentials?` (default `'include'` so Studio→API cookies cross origin), `customFetch?`; the client is memoized so per-client caches survive renders, and `useMastraClient()` exposes it (client-sdks/react/src/mastra-client-context.tsx:35). Root barrel (client-sdks/react/src/index.ts:1) exports the provider, `agent/hooks`, `agent/types`, `lib/mastra-db`, shared query-option types, workflow and voice modules. Requires React ≥19 plus compatible `@mastra/core` and Zod (client-sdks/react/README.md:25).
Hook domains (one directory each under `src/hooks/`, client-sdks/react/src/hooks/): `agents` (messages, plan, skills, versions, working memory, workspace, background tasks, browser probe, channels, stored agents/skills, model providers), `auth` (actions, capabilities, credentials login/signup, current user, permission patterns, SSO, refresh-fetch), `capabilities`, `configuration`, `datasets`, `embedders`, `experiments`, `feedback`, `llm`, `logs`, `mcps`, `memory`, `metrics` (latency, token usage, cost, KPI, trace volume), `processors`, `prompt-blocks`, `query` (client provider + utils), `review`, `schedules`, `scores`, `tool-providers`, `tools`, `traces` (spans, usage, feedback, query, branches, environments, tags), `vectors`, `voice` (`use-read-aloud`), `workflows`, `workspace`. Agent conversation state (`useChat`-style hooks in `src/agent/hooks.ts:1`) handles optimistic messages, tool calls and approvals, task signals, aborts, history merge, and run-id extraction (`extractRunIdFromMessages.ts:1`, `merge-history.ts:1`, `signal-data.ts:1`, `extract-tasks.ts:1`). `useStreamWorkflow({ debugMode, tracingOptions, onError })` tracks `streamResult`/`isStreaming`, aborts via `AbortController`, and cancels/releases the reader on disposal (client-sdks/react/src/workflows/use-stream-workflow.ts:18). `lib/mastra-db/accumulator.ts:1` folds stream chunks into `MastraDBMessage`s; `ui/` (`Message`, `MessageFactory`, `Code` with shiki highlighting, `Entity`, `Icon(s)`, `IconButton`, `Tooltip`) ships behind the `./ui` subpath with `./styles.css` (client-sdks/react/src/ui/MessageFactory/MessageFactory.tsx:1, client-sdks/react/package.json:20).
## Code Mode transports (`code-mode/isolated-vm`, `code-mode/quickjs`)
Both export a `CodeModeTransport` with `requiresSandbox = false` used as `createCodeMode({ tools }, transport)` returning `{ tool, instructions }`, wired as the agent's `execute_typescript` tool (code-mode/isolated-vm/README.md:15, code-mode/quickjs/README.md:15). The guest sees only injected `external_*` functions (host dispatcher, allow-list enforced host-side); calls cross the boundary as JSON strings, never object references; TypeScript is stripped on the host before evaluation (code-mode/isolated-vm/src/transport.ts:1, code-mode/quickjs/src/transport.ts:1).
| Transport | Isolation | TS stripping | Constraint |
|---|---|---|---|
| `IsolatedVmCodeModeTransport` (`@mastra/isolated-vm`, code-mode/isolated-vm/src/transport.ts:60) | In-process V8 isolate via `isolated-vm` (native addon, prebuilt binaries or compiled) | esbuild `transformSync` on the host | Node 20+: host must start with `--no-node-snapshot` (`assertNoNodeSnapshot` fails fast otherwise); `memoryLimitMb` default 128 |
| `QuickJsCodeModeTransport` (`@mastra/quickjs`, code-mode/quickjs/src/transport.ts:60) | QuickJS interpreter compiled to WebAssembly (no native binary, no Node flags, runs in browsers/serverless) | `ts-blank-space` (pure JS, avoids reintroducing a native binary) | Sync (non-asyncify) build: each `external_*` call returns a deferred promise immediately and the host pumps the microtask queue, so concurrent `Promise.all` tool batches work; `memoryLimitMb` default 128, `maxStackSizeBytes` default 256 KiB (kept below the arm64 host stack so recursion is a catchable guest error), drain budget 50 ms / 10 passes |

**Covers:** `client-sdks/ai-sdk/` (routes, stream/message/snapshot conversion, transformers, helpers, middleware, SSE heartbeat, smooth-stream, package entry), `client-sdks/client-js/` (client, resources barrel, base retry transport, types/options, agent-learning, observability, utils), `client-sdks/react/` (provider/context, agent/workflow/voice modules, per-domain hooks, mastra-db accumulator, UI components), `code-mode/isolated-vm/`, `code-mode/quickjs/`
**Truncated in the source chunk (contents not fully visible; claims above use only the visible heads):** `client-sdks/ai-sdk` recordings fixture, `__fixtures__/network.stream.ts`, `__tests__/chat-route-heartbeat.test.ts`, `custom-data.test.ts`, `tool-call-approval.test.ts`, `transform-agent-cumulative-growth.test.ts`, `transformers.test.ts`, `chat-route.ts` (tail), `convert-streams.ts` (tail), `helpers.test.ts`, `helpers.ts` (tail), `middleware.test.ts`, `middleware.ts` (tail), `network-route.ts` (tail), `transformers.ts` (bulk); `client-sdks/client-js` `client.test.ts`, `client.ts` (bulk), `a2a.test.ts`, `a2a.ts` (tail), `agent-builder.ts` (tail), `agent-controller.test.ts`, `agent-controller.ts`, `agent.client-tools.test.ts`, `agent.test.ts`, `agent.ts` (bulk), `dynamic-workflow.test.ts` (tail), `memory-thread.test.ts` (tail), `observability.test.ts`, `observability.ts` (tail), `responses.test.ts` (tail), `run.ts` (tail), `stored-agent.test.ts` (tail), `workflow.test.ts` (tail), `workspace.test.ts` (tail), `workspace.ts` (tail), `types.ts` (bulk), `process-mastra-stream.test.ts` (tail), `type-tests/route-contracts.ts` (tail); `client-sdks/react` `agent/hooks.test.ts`, `agent/hooks.ts` (bulk), `use-token-usage-timeseries.test.tsx` (tail), `use-templates.ts` (tail), `use-trace-spans.msw.test.tsx` (tail), `use-traces.test.ts` (tail), `use-traces.tsx` (tail), `accumulator-network.test.ts` (tail), `accumulator.test.ts`, `accumulator.ts` (bulk), `MessageFactory.test.tsx` (tail), `use-speech-recognition.test.ts` (tail), `use-stream-workflow.test.tsx` (tail); `code-mode/isolated-vm/CHANGELOG.md` (tail), `isolated-vm/src/transport.ts` (tail), `code-mode/quickjs/CHANGELOG.md` (bulk), `quickjs/src/transport.test.ts` (tail), `quickjs/src/transport.ts` (tail).
