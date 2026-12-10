# Technical Analysis: openai/openai-agents-js

**Repository:** https://github.com/openai/openai-agents-js
**Version analyzed:** v0.19.0
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: building production multi-agent workflows in JavaScript/TypeScript without locking to a single model endpoint or runtime. Required capabilities recur across implementations: delegated sub-tasks, tool execution, input/output safety checks, human approval, conversation persistence across runs, and observable traces (README.md:19-27).

How the repo addresses it: a provider-agnostic core engine (`packages/agents-core`) plus thin bindings. `@openai/agents` (v0.19.0) is a facade that installs an `OpenAIProvider` default, enables the default OpenAI tracing exporter, then re-exports core, OpenAI, and realtime (`packages/agents/src/index.ts:1`, `packages/agents/src/index.ts:5`, `packages/agents/src/index.ts:10`, `packages/agents/src/index.ts:23`). OpenAI transport lives in `@openai/agents-openai` (`packages/agents-openai/src/index.ts:1`, `packages/agents-openai/src/openaiProvider.ts:20`), voice in `@openai/agents-realtime` (`packages/agents-realtime/src/index.ts:3`, `packages/agents-realtime/src/realtimeAgent.ts:10`), vendor transports and hosted sandboxes in `@openai/agents-extensions` (`packages/agents-extensions/src/index.ts:1`).

Primary user: a TypeScript application developer shipping text, sandbox-workspace, or realtime-voice agents on Node.js 22+, Deno, or Bun (Cloudflare Workers experimental with `nodejs_compat`), installing via `npm install @openai/agents zod` (`packages/agents/README.md:30`, `packages/agents/README.md:43`, `README.md:35-41`).

## 2. High-Level Architecture

```
  Developer code (Agent / SandboxAgent / RealtimeAgent)
          │
          ▼
  @openai/agents facade ─► setDefaultModelProvider(OpenAIProvider) + setDefaultOpenAITracingExporter
          │                  (packages/agents/src/index.ts:1)
          ▼
  @openai/agents-core engine: Agent │ Runner │ tools │ handoffs │ guardrails │ sessions │ tracing │ sandbox
          │                  (packages/agents-core/src/index.ts:1)
          ├─► @openai/agents-openai ─► Responses / Chat Completions / WebSocket models + hosted tools + OpenAI sessions
          │                  (packages/agents-openai/src/index.ts:1, packages/agents-openai/src/defaults.ts:5)
          ├─► @openai/agents-realtime ─► RealtimeAgent / RealtimeSession over WebRTC / WebSocket / SIP
          │                  (packages/agents-realtime/src/index.ts:3)
          └─► @openai/agents-extensions ─► Twilio/Cloudflare transports, AI-SDK adapters, hosted sandboxes
                             (packages/agents-extensions/src/index.ts:1)
          │
          ▼
  Model + tools + MCP servers + sandbox clients + trace processors
```

Data-flow narrative (text run):

1. Definition: developer constructs `new Agent({ name, instructions })` and calls `run(agent, prompt)` returning `result.finalOutput` (README.md:62-70). Sandbox variant adds `new SandboxAgent({ name, model, instructions, defaultManifest })` with `run(agent, prompt, { sandbox: { client } })` (README.md:86-99).
2. Turn loop: the runner executes `call model → final output | handoff | tool calls`; run options include `stream`, `context`, `maxTurns` (default `10`), `session`, `sandbox`, `toolExecution`, `conversationId`, `previousResponseId` (`docs/src/content/docs/guides/running-agents.mdx:2838`).
3. Delegation and action: handoffs transfer control to specialist agents; agents-as-tools keep ownership with the manager; seven tool categories cover hosted OpenAI tools, `computerTool()`/`shellTool()`/`applyPatchTool()`, function tools, agents-as-tools, MCP servers, sandbox capabilities, Codex (`docs/src/content/docs/guides/tools.mdx:4139`, `docs/src/content/docs/guides/multi-agent.md:2428`).
4. Safety and approval: input guardrails run on the starting agent, output guardrails on selected final output; tool guardrails run per function-tool invocation; `needsApproval` produces `RunToolApprovalItem` interruptions resumed via `state.approve()`/`state.reject()` then `runner.run(agent, state)` (`docs/src/content/docs/guides/guardrails.mdx:1743`, `docs/src/content/docs/guides/human-in-the-loop.mdx:1991`, `.agents/references/runner-lifecycle.md:5-9`).
5. Persistence and observability: runner prepends session history and persists via `session.addItems()`; strategies are `result.history`, `Session`, `conversationId`, `previousResponseId` (`docs/src/content/docs/guides/running-agents.mdx:2929`, `docs/src/content/docs/guides/sessions.mdx:3541`). Tracing defaults to `Trace → TaskSpan → AgentSpan → TurnSpan` plus `GenerationSpan`/`FunctionSpan`/`GuardrailSpan`/`HandoffSpan`, exported via `OpenAITracingExporter` (`docs/src/content/docs/guides/tracing.mdx:4299`).
6. Voice path (separate loop): `new RealtimeAgent({ name, instructions })`, `new RealtimeSession(agent)`, `session.connect({ apiKey })` over WebRTC/WebSocket/SIP with its own sequencing, guardrails, and history (`README.md:113-119`, `docs/src/content/docs/guides/voice-agents/build.mdx:4516`).

Persistent state lives in four places: application-held `result.history` replay, SDK `Session` storage (`MemorySession`, `OpenAIConversationsSession`, file/Prisma backends in `examples/memory/`), OpenAI-side `conversationId`/`previousResponseId`, and serialized `RunState` for interrupted-run resume (`.agents/references/conversation-state-ownership.md:7-18`, `docs/src/content/docs/guides/sessions.mdx:3541`).

## 3. Agent — The Core Abstraction

Representation: an `Agent` is `instructions` + `model` + `tools` plus handoffs, guardrails, and context configuration (`docs/src/content/docs/guides/agents.mdx:1336`). Constructor table includes `name`, `instructions`, `prompt`, `handoffDescription`, `handoffs`, `model`, `modelSettings`, `tools`, `mcpServers`, `mcpConfig`, `inputGuardrails`, `outputGuardrails`, `outputType`, `toolUseBehavior`, `resetToolChoice`, `handoffOutputTypeWarningEnabled` (`docs/src/content/docs/guides/agents.mdx:1336`). Two runtime specializations share the pattern: `SandboxAgent` pairs the agent with a filesystem workspace/manifest/sandbox session (`docs/src/content/docs/guides/sandbox-agents/concepts.mdx:3129`), `RealtimeAgent` drops text-run fields and owns audio/transport state (`packages/agents-realtime/src/realtimeAgent.ts:10`).

Named kinds/types with locations:

- `Agent` / `AgentConfiguration` — text agent definition (`packages/agents-core/src/index.ts:1`).
- `SandboxAgent` — longer-running workspace agent (`README.md:20`, `packages/agents-core/src/sandbox/index.ts:1`).
- `RealtimeAgent` / `RealtimeSession` / `RealtimeAgentConfiguration` — spoken-interaction agent; configuration omits `model`, `handoffs`, `modelSettings`, `outputType`, `toolUseBehavior`, `resetToolChoice`, `outputGuardrails`, `inputGuardrails` (`packages/agents-realtime/src/index.ts:3`, `packages/agents-realtime/src/realtimeAgent.ts:10`).
- `FunctionTool` / `HostedTool` / `ComputerTool` / `ShellTool` / `ApplyPatchTool` via `tool()` factory (`packages/agents-core/src/tool.ts:1`).
- `HandoffInputData` with `inputHistory: string | AgentInputItem[]` (`packages/agents-core/src/handoff.ts:16`).
- `GuardrailDefinition = InputGuardrailDefinition | OutputGuardrailDefinition`; halt via `tripwireTriggered: boolean` (`packages/agents-core/src/guardrail.ts:10`).
- `RunContext<T>`, `RunState`, `RunResult` / `StreamedRunResult`, `Runner` (`packages/agents-core/src/index.ts:1`).
- `Session` / `MemorySession` with `SessionInputCallback` and history-rewrite mutations (`packages/agents-core/src/memory/session.ts:6`).

Key queries (verbatim snippets):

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
(`packages/agents-realtime/src/realtimeAgent.ts:10`)

```js
const agent = new Agent({
  name: 'Assistant',
  instructions: 'You are a helpful assistant.',
});
const result = await run(
  agent,
  'Write a haiku about recursion in programming.',
);
console.log(result.finalOutput);
```
(README.md:59-71)

Dynamic-resolution rule: resolve callable `instructions` and per-turn tool/handoff enablement against the current `RunContext`; do not cache one run's resolved set on a reusable `Agent`; `Agent.clone()` is shallow, not deep isolation (`.agents/references/agent-definition-and-run-context.md:7-9`).

## 4. LLM / External Service Integration

Providers: default is OpenAI via `OpenAIProvider` with `useResponses` / `useResponsesWebSocket` options (`packages/agents-openai/src/openaiProvider.ts:20`). Model classes are `OpenAIResponsesModel` / `OpenAIResponsesWSModel` / `OpenAIChatCompletionsModel` (`packages/agents-openai/src/index.ts:1`). Provider-neutral consumers import `@openai/agents-core` directly and supply their own `Model`/`ModelProvider`; AI-SDK models attach via `aisdk()` from `@openai/agents-extensions/ai-sdk` (`.agents/references/public-api-package-and-runtime-boundaries.md:13`, `examples/ai-sdk/README.md:2118-2141`).

Required vs optional calls: text and sandbox agents require an OpenAI-compatible model call per turn (default model `gpt-5.6-luna`, transport default `responses` over `http` per `packages/agents-openai/src/defaults.ts:5`); tracing export to OpenAI is on by default but can be disabled; hosted tools (`web_search`, `file_search`, `code_interpreter`, `image_generation`, `tool_search`, `programmatic_tool_calling`), MCP servers (stdio/SSE/streamable-HTTP, hosted MCP), sandbox backends (Blaxel, Cloudflare, Daytona, E2B, Modal, Runloop, Vercel), and Twilio/Cloudflare realtime transports are optional per agent (`docs/src/content/docs/guides/tools.mdx:4139`, `docs/src/content/docs/guides/mcp.mdx:2102`, `docs/src/content/docs/guides/sandbox-agents/clients.mdx:2962`). Requests carry `HEADERS = { 'User-Agent': 'Agents/JavaScript <version>' }` (`packages/agents-openai/src/defaults.ts:59`).

Env vars and setters:

| Variable / setter | Meaning |
|---|---|
| `OPENAI_API_KEY` | Server-side key for text/sandbox agents; baked into `.dev.vars`/`.env` fixtures in managed integration runs (README.md:122) |
| Ephemeral client token passed to `session.connect({ apiKey })` | Short-lived browser realtime credential minted server-side (README.md:122) |
| `setDefaultOpenAIKey()` / `setDefaultOpenAIClient()` / `setOpenAIAPI('responses' \| 'chat_completions')` / `setOpenAIResponsesTransport('websocket' \| 'http')` / `setTracingExportApiKey()` / `setTracingDisabled()` | Process defaults (`docs/src/content/docs/guides/config.mdx:1543`) |
| `OPENAI_DEFAULT_MODEL` | Overrides default model `gpt-5.6-luna` (`docs/src/content/docs/guides/models.mdx:2268`) |
| `OPENAI_AGENTS_INTEGRATION_MODEL` (default `gpt-5.6`), `OPENAI_AGENTS_INTEGRATION_HOSTED_MODEL` (default `gpt-5.6-sol`), `OPENAI_AGENTS_INTEGRATION_MCP_SERVER_URL` (default DeepWiki endpoint) | Real-model integration fixtures (09-integration-tests.md:24-25) |
| `DEBUG=openai-agents*`, `OPENAI_AGENTS__DEBUG_SAVE_SESSION=1`, `OPENAI_AGENTS_DONT_LOG_MODEL_DATA`, `OPENAI_AGENTS_DONT_LOG_TOOL_DATA` | Logging/sensitive-data gates (`docs/src/content/docs/guides/config.mdx:1543`) |

## 5. Runner Turn Loop — The Main Pipeline

Primary workflow is `Runner.run()` (exposed as `run(agent, input, options)`), a turn-bounded model→action loop with guardrails, handoffs, approvals, persistence, and tracing.

1. Initialize run and tracing — `Runner.run()` creates `RunContext`, opens a trace (`workflow_name`, `trace_id` as `trace_<32_alphanumeric>`, `group_id`) and default `Trace → TaskSpan → AgentSpan → TurnSpan` span chain (`docs/src/content/docs/guides/tracing.mdx:4299`, `packages/agents-core/src/tracing/index.ts:1`). Count a turn when a model call starts; approval resumes do not consume another turn (`.agents/references/runner-lifecycle.md:5-9`).
2. Load and prepend history — runner fetches session history and prepends it to new input, then persists new items via `session.addItems()`; custom sessions implement five async methods (`docs/src/content/docs/guides/sessions.mdx:3541`, `packages/agents-core/src/memory/session.ts:6`). Alternatives are explicit `result.history` replay, `conversationId`, or `previousResponseId` (`docs/src/content/docs/guides/running-agents.mdx:2929`).
3. Run input guardrails — input guardrails execute only for the starting agent plus initial input; tripwire `InputGuardrailTripwireTriggered` halts (`.agents/references/runner-lifecycle.md:5-9`, `docs/src/content/docs/guides/guardrails.mdx:1743`, `packages/agents-core/src/guardrail.ts:10`).
4. Call model — `Model.getResponse()` / `getStreamedResponse()` via the resolved `ModelProvider`; explicit agent model wins over runner/default placeholder; `ModelRetrySettings`/`retryPolicies` are opt-in with abort/replay-safety vetoes (`.agents/references/model-provider-and-conversion-boundaries.md:5-7`, `.agents/references/model-provider-and-conversion-boundaries.md:31-33`, `packages/agents-openai/src/openaiProvider.ts:20`).
5. Normalize output into a plan — separate call items from output items, keep `rawItem` distinct from `RunItem` attribution, match tool-search updates by provider call ID then item ID (`.agents/references/run-item-and-stream-lifecycle.md:5-11`, `.agents/references/tool-execution-and-approval-lifecycle.md:6-9`).
6. Resolve handoff vs tool vs final output — loop branch is `call model → final output | handoff | tool calls` (`docs/src/content/docs/guides/running-agents.mdx:2838`). Handoffs carry `inputHistory`, `preHandoffItems`, `newItems`, `runContext` (`docs/src/content/docs/guides/handoffs.mdx:1872`, `packages/agents-core/src/handoff.ts:16`); output guardrails run only on selected final output (`.agents/references/runner-lifecycle.md:5-9`).
7. Execute tools with approval and guardrails — parse/validate args before approval; approval scope is tool identity + call ID; undecided approvals become public interruptions resumed via `state.approve()`/`state.reject()` and `runner.run(agent, state)`; default is to start all function calls or honor the concurrency cap while preserving output order (`docs/src/content/docs/guides/human-in-the-loop.mdx:1991`, `.agents/references/tool-execution-and-approval-lifecycle.md:6-9`, `.agents/references/tool-execution-and-approval-lifecycle.md:11-13`).
8. Stream and persist — `Runner.run(..., { stream: true })` yields `raw_model_stream_event` / `run_item_stream_event` without changing eventual state; delay end-of-run/trace completion until tools, guardrails, persistence, and the background stream loop settle (`docs/src/content/docs/guides/streaming.mdx:3744`, `.agents/references/runner-lifecycle.md:12-17`). Return `RunResult` or `StreamedRunResult` with `finalOutput`, `history`, `newItems`, `lastAgent`, `interruptions`/`state` (`docs/src/content/docs/guides/results.mdx:2649`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `packages/agents/src/index.ts` | 1–40 | Facade: installs default OpenAI provider/tracing exporter, re-exports core+OpenAI+realtime |
| `packages/agents-core/src/index.ts` | 1+ | Core barrel: Agent, Runner, tools, handoffs, guardrails, sessions, tracing, sandbox |
| `packages/agents-core/src/config.ts` | 1+ | Runtime config: `loadEnv()`, tracing/logging toggles, sensitive-data flags |
| `packages/agents-core/src/tool.ts` | 1+ | `tool()` factory over Function/Hosted/Computer/Shell/ApplyPatch tools |
| `packages/agents-core/src/handoff.ts` | 16+ | Handoff types and name-resolution helpers |
| `packages/agents-core/src/guardrail.ts` | 10+ | Input/output guardrail definitions and tripwire output |
| `packages/agents-core/src/memory/session.ts` | 6+ | Session interface, history mutations, MemorySession |
| `packages/agents-core/src/tracing/index.ts` | 1+ | Trace processors, dispatch, export loop, Span/Trace types |
| `packages/agents-openai/src/openaiProvider.ts` | 20+ | OpenAI provider options and model resolution |
| `packages/agents-openai/src/defaults.ts` | 5+ | Default API (`responses`), model (`gpt-5.6-luna`), transport (`http`), User-Agent |
| `packages/agents-realtime/src/realtimeAgent.ts` | 10+ | Realtime agent configuration minus text-run fields |
| `packages/agents-realtime/src/index.ts` | 3+ | Realtime entry: agents, sessions, transports, guardrails, utils |
| `packages/agents-extensions/src/index.ts` | 1+ | Vendor realtime transports; AI-SDK/sandbox/Codex under subpaths |
| `packages/agents-core/src/sandbox/index.ts` | 1+ | Sandbox runtime barrel: agent, manifest, session, capabilities |
| `docs/astro.config.mjs` | 78–200 | Starlight site + six TypeDoc plugin instances per package |
| `vitest.config.ts` | 1162–1330 | Per-package test projects, stdio guard setup, coverage scope |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `openai` | `^7.2.0` | Required by facade for Responses/Chat Completions transport (`packages/agents/package.json:54`) |
| `zod` | `^4.0.0` | Required peer for tool schemas and structured output (`packages/agents/package.json:57`) |
| `@openai/agents-core` | workspace `v0.19.0` | Required engine re-exported by facade |
| `@openai/agents-openai` | workspace `v0.19.0` | Required OpenAI binding re-exported by facade |
| `@openai/agents-realtime` | workspace `v0.19.0` | Required voice stack (namespaced as `realtime`) |
| `@modelcontextprotocol/client` | `^2.0.0` | Optional MCP transport (`packages/agents-core/package.json:49`) |
| `@openai/codex-sdk` | single-format exception path | Optional Codex tool peer (`scripts/released-api-contract-execution.mjs:608`) |
| `astro` / `@astrojs/starlight` / `typedoc` / `starlight-typedoc` | docs app range | Docs-only site build and API reference (`docs/package.json:14`) |
| `@prisma/adapter-better-sqlite3` | `7.10.0` (patched) | Example/test SQLite session store; vendored rollback/`BEGIN IMMEDIATE` fix (`patches/@prisma__adapter-better-sqlite3@7.10.0.patch:9-46`) |

## 8. CLI / Usage Surface

Entry points: library imports (`@openai/agents`, `@openai/agents/realtime`, `@openai/agents/sandbox`, `@openai/agents/testing`, `@openai/agents/utils`) with seven facade subpaths (`.`, `./testing`, `./sandbox`, `./sandbox/local`, `./realtime`, `./realtime/testing`, `./utils`) (`packages/agents/package.json:10`). No standalone CLI binary; runnable surfaces are example scripts, docs dev/build, and integration harnesses.

| Command | Purpose |
|---|---|
| `npm install @openai/agents zod` | Install SDK + schema peer (README.md:49-51) |
| `pnpm docs:dev` / `pnpm docs:build` / `pnpm docs:translate` | Run/build/translate Starlight docs (`docs/README.md:8`) |
| `pnpm test` / `pnpm test:examples` / `pnpm test:integration` | Unit, example-start, and published-package integration suites (`.github/PULL_REQUEST_TEMPLATE/pull_request_template.md:12`) |
| `pnpm test:integration:managed` | Owned-Verdaccio full pipeline with logs under `.tmp/integration-tests-managed/` (09-integration-tests.md:29-37) |
| `pnpm test:integration:sdk-core` / `pnpm test:integration:sdk-capabilities` | Focused semantic profiles (09-integration-tests.md:63-68) |
| `pnpm -F basic start:<name>` / `pnpm examples:<pattern>` | Minimal feature scripts and agent-pattern demos (`examples/basic/README.md:4020-4099`, `examples/agent-patterns/README.md:15-82`) |
| `pnpm changeset` / `pnpm changeset:validate-lite` | Add a changeset; fork-safe diff check (`scripts/changeset-validation-lite.mjs:21`) |

| Env var | Default / effect |
|---|---|
| `OPENAI_API_KEY` (+ `OPENAI_API_KEY_SOURCE=service-account` in CI) | Model + tracing auth; fixtures derive `.dev.vars`/`.env` from it (09-integration-tests.md:17-22) |
| `OPENAI_AGENTS_INTEGRATION_MODEL` | `gpt-5.6` real-model fixture |
| `OPENAI_AGENTS_INTEGRATION_HOSTED_MODEL` | `gpt-5.6-sol`; requires beta access |
| `OPENAI_AGENTS_INTEGRATION_MCP_SERVER_URL` | `https://mcp.deepwiki.com/mcp` hosted-MCP fixture |
| `OPENAI_AGENTS_RUN_STORAGE_MOUNT_INTEGRATION` | `1` enables Docker+FUSE Azurite/MinIO mount coverage, else skip |
| `OPENAI_AGENTS_RUN_REACT_NATIVE_LIVE` | `1` enables emulator+`adb` realtime run, else bundle-only |
| `NODE_ENV` | `development` in fixture subprocesses to keep tracing; parent Vitest uses `test` (09-integration-tests.md:23) |
| `TEST_STDIO_MODE` | `error` (default throw), `warn` (print), `off` (disable guard) (`helpers/tests/stdioGuard.ts:534`) |
| `OPENAI_AGENTS_TEST_PROFILE` | `review` selects 5-file slow subset; `full`/unset runs all (`helpers/vitest/reviewTestProfile.ts:1045`) |

Config tables: `setOpenAIAPI('chat_completions' | 'responses')`, `setOpenAIResponsesTransport('http' | 'websocket')`, `setDefaultOpenAIClient/Key`, `setTracingExportApiKey`, `setTracingDisabled`, `getLogger`, `setSensitiveDataLoggingEnabled` (`docs/src/content/docs/guides/config.mdx:1543`); run options `stream` (`false`), `maxTurns` (`10`), `toolNotFoundBehavior` (`'raise_error'`), `toolNameCollisionPolicy` (`'warn'`) (`docs/src/content/docs/guides/running-agents.mdx:2838`).

## 9. Extensibility Points

- New model/provider: implement `Model` (`getResponse()`/`getStreamedResponse()`) and `ModelProvider` name resolution; see AI-SDK adapter under `src/ai-sdk/` as the reference translation layer (`.agents/references/model-provider-and-conversion-boundaries.md:5-7`, `docs/src/content/docs/extensions/ai-sdk.mdx:1009`).
- New tool: use `tool()` factory in `packages/agents-core/src/tool.ts:1`; for execution tools extend `ComputerTool`/`ShellTool`/`ApplyPatchTool` and set approval inputs, timeouts, and input/output validators.
- New handoff: return `handoff(agent, { toolNameOverride, toolDescriptionOverride, onHandoff, inputType, inputFilter, isEnabled })`; input shape is `HandoffInputData` in `packages/agents-core/src/handoff.ts:16` (`docs/src/content/docs/guides/handoffs.mdx:1872`).
- New guardrail: add `defineInputGuardrail`/`defineOutputGuardrail` from `packages/agents-core/src/index.ts:1`; tool-level guardrails use `behavior: allow | rejectContent | throwException` (`docs/src/content/docs/guides/guardrails.mdx:1743`).
- New session store: implement the five async session methods plus optional `applyHistoryTransaction(...)` (`append_items`/`replace_suffix`) per `packages/agents-core/src/memory/session.ts:6` and `docs/src/content/docs/guides/sessions.mdx:3541`; file/Prisma examples live in `examples/memory/`.
- New trace destination: call `addTraceProcessor()`/`setTraceProcessors()` from `packages/agents-core/src/tracing/index.ts:1`; configure `OpenAITracingExporter` (`apiKey`, `endpoint`, `organization`, `project`, retries) (`docs/src/content/docs/guides/tracing.mdx:4299`).
- New sandbox backend: implement the sandbox client/session/manifest/mount contract under `packages/agents-core/src/sandbox/index.ts:1`; hosted variants live per-provider in `src/sandbox/{blaxel,cloudflare,daytona,e2b,modal,runloop,vercel}/` (`docs/src/content/docs/guides/sandbox-agents/clients.mdx:2962`).
- New realtime transport: implement `RealtimeTransportLayer` state machine (connecting/connected/transient/terminal/closing/closed) following `CloudflareRealtimeTransport`/`TwilioRealtimeTransport` in `packages/agents-extensions/src/index.ts:1` (`.agents/references/realtime-transport-audio-and-events.md:5-13`).
- Test doubles: extend `ScriptedModel`/`scriptedSandboxSession` via `@openai/agents-core/testing` and `ScriptedRealtimeTransport` for voice (`packages/agents-core/src/testing/index.ts:1`).

## 10. Limitations and Gotchas

- **Unix-local sandbox has no OS isolation:** `UnixLocalSandboxClient` runs on macOS/Linux without container boundaries; on Windows use `DockerSandboxClient` or a hosted client instead (README.md:79, `examples/sandbox/README.md:29415-29447`).
- **Runtime floor is high and Workers support is experimental:** Node.js 22+, Deno, Bun only; Cloudflare Workers requires `nodejs_compat` and remains experimental (README.md:35-41, `docs/src/content/docs/guides/troubleshooting.mdx`).
- **Importing the facade has side effects:** importing `@openai/agents` installs the default OpenAI provider and tracing exporter; provider-neutral libraries must import `@openai/agents-core` to stay neutral (`.agents/references/public-api-package-and-runtime-boundaries.md:13`).
- **Agent reuse requires per-turn resolution:** dynamic instructions and `isEnabled` tool/handoff gates resolve against the current `RunContext` each turn; caching one run's set on a reusable `Agent` is incorrect, and `Agent.clone()` is only shallow (`.agents/references/agent-definition-and-run-context.md:7-9`).
- **Serialized identity is fragile:** `RunState` rehydrates agents from the graph reachable from the starting agent; same-name distinct agents are ambiguous without serialized identity, and pending hosted calls lacking outputs are dropped on replay (`.agents/references/runstate-schema-and-resume.md:13-15`, `.agents/references/run-item-and-stream-lifecycle.md:13-17`).
- **Tests forbid stray output:** the stdio guard patches all console methods and raw `stdout`/`stderr` writes to throw `Unexpected stdout/stderr during <scope>`; even caught writes fail unless mocked, with `TEST_STDIO_MODE=off` as the only local escape (`helpers/tests/stdioGuard.ts:518`, `helpers/tests/stdioGuard.ts:534`).

## 11. How It Compares to Alternatives

- LangGraph.js (LangChain): graph-typed state machines with checkpointers and explicit edge routing; richer long-lived workflow persistence but heavier protocol and storage setup than `Runner.run()` plus `Session` (`docs/src/content/docs/guides/sessions.mdx:3541`, `docs/src/content/docs/guides/running-agents.mdx:2838`).
- Vercel AI SDK (`ai` + `ai-sdk-ui` streams): best-in-class React streaming helpers (`createAiSdkTextStreamResponse`, `createAiSdkUiMessageStreamResponse`) consumed here as an adapter (`docs/src/content/docs/extensions/ai-sdk.mdx:1009`); it lacks first-class handoffs, guardrails, sandbox agents, and tracing spans.
- CrewAI / AutoGen (Python-first, JS ports vary): role-based crews and conversational multi-agent runtimes with opinionated orchestration; less provider-agnostic model plumbing and no JS-native WebRTC/SIP realtime session or local/Docker sandbox client matrix (`packages/agents-realtime/src/index.ts:3`, `docs/src/content/docs/guides/sandbox-agents/clients.mdx:2962`).
- OpenAI Agents Python (`openai-agents-python`, explicitly never published with this repo per `.gitignore:16-175`): same concepts (agents, handoffs, guardrails, sessions, tracing) in Python; the JS repo is the choice for Node/Deno/Bun/Workers runtimes, ESM/CJS dual output (`tsc-multi.json:964-978`), and browser realtime audio.

Positioning: this repo is the TypeScript-native, OpenAI-default-but-provider-swappable agent runtime — smallest abstraction that still covers delegation, tools/MCP, guardrails/HITL, sessions, sandbox execution, and realtime voice in one versioned package family.

## Appendix: Selected Code Snippets

1. Facade default wiring (`packages/agents/src/index.ts:1`):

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

2. OpenAI defaults (`packages/agents-openai/src/defaults.ts:5`):

```ts
export const DEFAULT_OPENAI_API = 'responses';
export const DEFAULT_OPENAI_MODEL = 'gpt-5.6-luna';
export const DEFAULT_OPENAI_RESPONSES_TRANSPORT = 'http';
```

3. Conditional agents-as-tools (`examples/agent-patterns/agents-as-tools-conditional.ts:101-161`):

```ts
function frenchSpanishEnabled({ runContext }: { runContext: RunContext<AppContext>; }) {
  return (
    runContext.context.languagePreference === 'french_spanish' ||
    runContext.context.languagePreference === 'european'
  );
}
spanishAgent.asTool({ toolName: 'respond_spanish', toolDescription: "Respond to the user's question in Spanish.", isEnabled: true })
frenchAgent.asTool({ toolName: 'respond_french', toolDescription: "Respond to the user's question in French.", isEnabled: frenchSpanishEnabled })
```

4. Integration subprocess env preserving tracing (`integration-tests/_helpers/env.ts`, 09-integration-tests.md:112-132):

```ts
export function createIntegrationSubprocessEnv(
  overrides: Record<string, string | undefined> = {},
): Record<string, string | undefined> {
  const env = { ...process.env };
  delete env.CODEX_CI;
  delete env.CODEX_THREAD_ID;
  return {
    ...env,
    // The Vitest parent runs with NODE_ENV=test, where SDK tracing is disabled by default.
    NODE_ENV: 'development',
    NODE_OPTIONS: '',
    TS_NODE_PROJECT: '',
    TS_NODE_COMPILER_OPTIONS: '',
    ...overrides,
  };
}
```
