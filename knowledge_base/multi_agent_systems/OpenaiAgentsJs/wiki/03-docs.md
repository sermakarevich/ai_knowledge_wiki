[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs
**In one sentence:** The `docs/` component is the Astro Starlight documentation site that builds the guides, extension pages, generated TypeDoc API reference, and translated (ja/zh/ko) content for the SDK.
## Key points
- The site is an Astro Starlight app run with `pnpm docs:dev` and built with `pnpm docs:build`, with Japanese translation via `pnpm docs:translate` (`docs/README.md:8`, `docs/README.md:16`, `docs/README.md:22`).
- `docs/astro.config.mjs:78` creates six `createStarlightTypeDocPlugin()` instances (main, main-realtime, core, openai, realtime, extensions) whose `entryPoints` point at each package's `src/index.ts` and whose `output` paths are `openai/agents`, `openai/agents-core`, and peers (`docs/astro.config.mjs:104`, `docs/astro.config.mjs:122`, `docs/astro.config.mjs:140`).
- The shared `typeDocConfig` sets `useCodeBlocks: true`, `parametersFormat: 'htmlTable'`, `propertyMembersFormat: 'htmlTable'`, `disableSources: true` and plugins `typedoc-plugin-zod`, `typedoc-plugin-frontmatter`, `./src/plugins/typedoc-frontmatter.js` (`docs/astro.config.mjs:91`).
- The sidebar defines `Overview`, `Quickstart`, `Configuration`, a `Guides` group (Agents, Sandbox agents, Voice agents, Models, Tools, Guardrails, Running Agents, Streaming, Orchestration, Handoffs, Results, Schemas, HITL, Sessions, Context, MCP, Tracing, Testing, Extensions), plus `Troubleshooting`, `Maintainers: release process`, and a collapsed `API Reference` per package (`docs/astro.config.mjs:164`, `docs/astro.config.mjs:200`, `docs/astro.config.mjs:504`).
- English guides cover the full agent lifecycle: `Agent` definition/composition (`docs/src/content/docs/guides/agents.mdx:1`), model/provider selection (`docs/src/content/docs/guides/models.mdx:1`), seven tool categories (`docs/src/content/docs/guides/tools.mdx:1`), handoff delegation (`docs/src/content/docs/guides/handoffs.mdx:1`), `Runner.run()` loop and memory strategies (`docs/src/content/docs/guides/running-agents.mdx:1`), `Session` persistence (`docs/src/content/docs/guides/sessions.mdx:1`), and tracing (`docs/src/content/docs/guides/tracing.mdx:1`).
- Sandbox and voice content is split into dedicated pages: sandbox `concepts`, `clients`, `memory`, and quickstart (`docs/src/content/docs/guides/sandbox-agents/concepts.mdx:1`, `docs/src/content/docs/guides/sandbox-agents/clients.mdx:1`), and voice `overview`, `quickstart`, `build`, `transport` (`docs/src/content/docs/guides/voice-agents.mdx:1`, `docs/src/content/docs/guides/voice-agents/build.mdx:1`, `docs/src/content/docs/guides/voice-agents/transport.mdx:1`).
- Every English guide is mirrored under `ja/`, `ko/`, and `zh/` locales, with canonical heading IDs preserved by `rehypeCanonicalHeadingIds` and `headingAnchors.ts` so translated anchors stay stable (`docs/src/plugins/rehypeCanonicalHeadingIds.ts:1`, `docs/src/scripts/headingAnchors.ts:1`, `docs/src/content.config.ts:8`).
- UI chrome is customized with `Hero.astro`, `Logo.astro`, `PageTitle.astro`, `Sidebar.astro`, `SocialIcons.astro`, `MobileFooter.astro`, plus `global.css` and `tailwind.config.mjs` (`docs/src/components/Hero.astro:1`, `docs/src/components/Sidebar.astro:1`, `docs/src/styles/global.css:1`).

---
## Site config and build
`docs/package.json:1` declares a private `docs` module with scripts:

| Script | Command |
| --- | --- |
| `dev` / `start` | `astro dev` |
| `build` | `astro build` |
| `preview` | `astro preview` |
| `astro` | `astro` |
| `translate` | `node src/scripts/translate.ts` |

Dependencies include `astro`, `@astrojs/starlight`, `@astrojs/mdx`, `starlight-typedoc`, `typedoc`, `starlight-llms-txt`, `tailwindcss`, `sharp`, `cookie` (`docs/package.json:14`).

`docs/astro.config.mjs:91`:
```js
const typeDocConfig = {
  useCodeBlocks: true,
  parametersFormat: 'htmlTable',
  propertyMembersFormat: 'htmlTable',
  disableSources: true,
  plugin: [
    'typedoc-plugin-zod',
    'typedoc-plugin-frontmatter',
    './src/plugins/typedoc-frontmatter.js',
  ],
};
```

Each package gets one plugin instance, e.g. (`docs/astro.config.mjs:104`):
```js
mainStarlightTypeDoc({
  sidebar: { label: 'Main API' },
  entryPoints: ['../packages/agents/src/index.ts'],
  output: 'openai/agents',
  tsconfig: '../packages/agents/tsconfig.json',
  typeDoc: typeDocConfig,
}),
```

Site publish settings (`docs/astro.config.mjs:541`):
```js
site: 'https://openai.github.io',
base: 'openai-agents-js',
compressHTML: true,
```

`docs/src/content.config.ts:8` extends the Starlight schema with optional `canonicalHeadingIds` (`depth` 2–6, `id`, `aliases`).

## Components and styles
- `docs/src/components/Hero.astro:1` imports `Code, TabItem, Tabs` and three raw examples (`toppage/textAgent.ts`, `toppage/sandboxAgent.ts`, `toppage/voiceAgent.ts`), renders `Text Agent | Sandbox Agent | Realtime Agent` tabs, and rewrites the CTA href per selected tab via `linkForLabel()` / `updateCta()`.
- `docs/src/components/Logo.astro:1` is an inline SVG wordmark (`height = 24`, `alt = 'OpenAI Agents SDK'`).
- `docs/src/components/Title.astro:1` renders `<a class="site-title sl-flex"><Logo height="24" /></a>` from `Astro.locals.starlightRoute`.
- `docs/src/components/PageTitle.astro:1` hides the homepage `h1` (`id="_top" class="sr-only"`) and highlights the `TypeScript` keyword with `<span class="keyword">`.
- `docs/src/components/Sidebar.astro:1` renders Starlight `Default` plus `View on GitHub` (`https://github.com/openai/openai-agents-js`) and `View on npm` (`https://www.npmjs.com/package/@openai/agents`) links.
- `docs/src/components/SocialIcons.astro:1` renders `config.social` links; `docs/src/components/MobileFooter.astro:1` composes `SocialIcons`, `ThemeSelect`, `LanguageSelect` plus the same GitHub/npm links.
- `docs/src/styles/global.css:1` (~912 lines) and `docs/tailwind.config.mjs:1` provide Tailwind styling; `docs/.gitignore:1` ignores `dist/`, `.astro/`, `node_modules/`, env files, `.DS_Store`.

## Guides (English)
Agent definition (`docs/src/content/docs/guides/agents.mdx:1336`): an `Agent` is `instructions` + `model` + `tools`; constructor table includes `name`, `instructions`, `prompt`, `handoffDescription`, `handoffs`, `model`, `modelSettings`, `tools`, `mcpServers`, `mcpConfig`, `inputGuardrails`, `outputGuardrails`, `outputType`, `toolUseBehavior`, `resetToolChoice`, `handoffOutputTypeWarningEnabled`. Composition patterns are `Manager (agents as tools)` vs `Handoffs`; lifecycle events are `agent_start`, `agent_end`, `agent_handoff`, `agent_tool_start`, `agent_tool_end`.

Execution and state:
- `docs/src/content/docs/guides/quickstart.mdx:2507` installs `npm install @openai/agents zod`, sets `OPENAI_API_KEY`, then defines agents, adds tools, defines `handoffs`, runs orchestration, and views traces at `platform.openai.com/traces`.
- `docs/src/content/docs/guides/running-agents.mdx:2838`: loop is `call model → final output | handoff | tool calls`; run options table includes `stream` (default `false`), `context`, `maxTurns` (default `10`), `signal`, `session`, `sessionInputCallback`, `callModelInputFilter`, `toolErrorFormatter`, `reasoningItemIdPolicy`, `tracing`, `sandbox`, `toolExecution`, `toolNotFoundBehavior` (`'raise_error'`), `toolNameCollisionPolicy` (`'warn'`), `errorHandlers`, `conversationId`, `previousResponseId`.
- `docs/src/content/docs/guides/running-agents.mdx:2929` memory strategies: `result.history` (app memory), `session` (SDK storage), `conversationId` (Conversations API), `previousResponseId` (Responses API only).
- `docs/src/content/docs/guides/results.mdx:2649` returns `RunResult` (non-stream) or `StreamedRunResult` (`stream: true`); surface table maps `finalOutput`, `history`, `output`, `newItems`, `lastAgent`/`activeAgent`, `lastResponseId`, `interruptions`/`state`, `runContext`, `agentToolInvocation`, `rawResponses`.
- `docs/src/content/docs/guides/sessions.mdx:3541`: runner fetches session history, prepends it, persists via `session.addItems()`; ships `OpenAIConversationsSession` and `MemorySession`; custom sessions implement five async methods; optional `SessionHistoryTransactionAwareSession.applyHistoryTransaction(...)` with `append_items` / `replace_suffix` shapes; `OpenAIResponsesCompactionSession` wraps any session and calls `responses.compact`.
- `docs/src/content/docs/guides/streaming.mdx:3744`: `Runner.run(..., { stream: true })`, `stream.toTextStream()`, `stream.completed`, `for await` events; event types `raw_model_stream_event`, `run_item_stream_event` (`message_output_created`, `handoff_requested`, `handoff_occurred`, `tool_search_called`, `tool_search_output_created`, `tool_called`, `tool_output`, `reasoning_item_created`, `tool_approval_requested`).

Capabilities:
- `docs/src/content/docs/guides/tools.mdx:4139` lists seven categories: hosted OpenAI tools, built-in execution tools (`computerTool()`, `shellTool()`, `applyPatchTool()`), function tools, agents-as-tools, MCP servers, sandbox capabilities, experimental Codex tool. Hosted table: `web_search`, `file_search`, `code_interpreter`, `image_generation`, `tool_search`, `programmatic_tool_calling`.
- `docs/src/content/docs/guides/handoffs.mdx:1872` accepts `Agent` instances or `handoff()` objects with `agent`, `toolNameOverride`, `toolDescriptionOverride`, `onHandoff`, `inputType`, `inputFilter`, `isEnabled`; `HandoffInputData` is `inputHistory`, `preHandoffItems`, `newItems`, `runContext`.
- `docs/src/content/docs/guides/guardrails.mdx:1743` families: input (first agent), output (last agent), tool (every function-tool invocation); tripwires `InputGuardrailTripwireTriggered` / `OutputGuardrailTripwireTriggered`; tool-guardrail `behavior` is `allow` / `rejectContent` / `throwException`.
- `docs/src/content/docs/guides/mcp.mdx:2102` server types: hosted MCP tools, Streamable HTTP (`MCPServerStreamableHttp`), stdio (`MCPServerStdio`), legacy SSE (`MCPServerSSE`); `hostedMcpTool(...)` options `serverLabel`, `serverUrl`, `connectorId`, `authorization`, `headers`, `allowedTools`, `allowedCallers`, `deferLoading`, `requireApproval`, `onApproval`; agent `mcpConfig` tunes `convertSchemasToStrict`, `errorFunction`, `includeServerInToolNames`.
- `docs/src/content/docs/guides/models.mdx:2268` interfaces `Model` / `ModelProvider`; default model `gpt-5.6-luna` with `reasoning.effort: "none"`, `text.verbosity: "low"`; override via `OPENAI_DEFAULT_MODEL` or Runner default; `setOpenAIAPI('responses' | 'chat_completions')`, `setOpenAIResponsesTransport('websocket' | 'http')`.
- `docs/src/content/docs/guides/config.mdx:1543` process defaults: `setDefaultOpenAIKey()`, `setDefaultOpenAIClient()`, `setOpenAIAPI()`, `setOpenAIResponsesTransport()`, `setTracingExportApiKey()`, `setTracingDisabled()`, `getLogger(namespace)`, `setSensitiveDataLoggingEnabled()`; env `DEBUG=openai-agents*`, `OPENAI_AGENTS__DEBUG_SAVE_SESSION=1`, `OPENAI_AGENTS_DONT_LOG_MODEL_DATA`, `OPENAI_AGENTS_DONT_LOG_TOOL_DATA`.
- `docs/src/content/docs/guides/context.mdx:1652` two contexts: local `RunContext<T>` (`runContext.context`, `runContext.usage`, `runContext.toolInput`, `approveTool`/`rejectTool`) vs LLM-visible (instructions, `input`, function tools, retrieval).
- `docs/src/content/docs/guides/human-in-the-loop.mdx:1991` approval flow: `needsApproval: true | fn`, `RunToolApprovalItem`, `interruptions`, `state.approve()` / `state.reject()` (`alwaysApprove`/`alwaysReject`, `message`), resume via `runner.run(agent, state)`; `RunState.addInput()`, `pendingInput`, `clearPendingInput()`.
- `docs/src/content/docs/guides/tracing.mdx:4299` traces (`workflow_name`, `trace_id` as `trace_<32_alphanumeric>`, `group_id`, `disabled`, `metadata`) and spans (`started_at`, `ended_at`, `trace_id`, `parent_id`, `span_data`); default `Trace → TaskSpan → AgentSpan → TurnSpan` plus `GenerationSpan`/`FunctionSpan`/`GuardrailSpan`/`HandoffSpan`; APIs `withTrace()`, `create*Span()`, `createCustomSpan()`, `getGlobalTraceProvider().forceFlush()`, `addTraceProcessor()` / `setTraceProcessors()`, `OpenAITracingExporter` (`apiKey`, `endpoint`, `organization`, `project`, `maxRetries`, `baseDelay`, `maxDelay`).
- `docs/src/content/docs/guides/multi-agent.md:2428` orchestration table: `Agents as tools` (manager owns answer) vs `Handoffs` (specialist owns conversation); code orchestration via structured outputs, chaining, `while` evaluator loops, `Promise.all`.
- Reference pages: `schemas.mdx`, `testing.mdx`, `troubleshooting.mdx` (Node 22+, Deno 2.35+, Bun 1.2.5+; `DEBUG=openai-agents:*` scopes `core`/`openai`/`realtime`), `release.mdx` (`0.Y.Z`, minor = breaking, patch = features/fixes).

## Sandbox and realtime guides
- `docs/src/content/docs/guides/sandbox-agents/concepts.mdx:3129`: sandbox workspace from repos/local dirs/task files/S3/Azure; manifest, capabilities, permissions, snapshots, lifecycle, run config.
- `docs/src/content/docs/guides/sandbox-agents/clients.mdx:2962` decision table: `UnixLocalSandboxClient` (trusted local dev, no OS isolation), `DockerSandboxClient` (container isolation), hosted clients (`Blaxel`, `Cloudflare`, `Daytona`, `E2B`, `Modal`, `Runloop`, `Vercel` from `@openai/agents-extensions/sandbox/*`); ownership `sandbox: { client }` (SDK-owned) vs `sandbox: { session }` (developer-owned); snapshots vs `sessionState`.
- Sandbox quickstart (`docs/src/content/docs/guides/sandbox-agents.mdx:1`) and `memory.mdx` cover session state and memory tools.
- Voice: `docs/src/content/docs/guides/voice-agents/quickstart.mdx:4597` uses `@openai/agents` (`@openai/agents/realtime`) with `OpenAIRealtimeWebRTC` (browser auto-audio) vs `OpenAIRealtimeWebSocket` (manual audio); `docs/src/content/docs/guides/voice-agents/build.mdx:4516` `RealtimeSession` options `context`, `historyStoreAudio`, `outputGuardrails`, `outputGuardrailSettings` (default `100`, `-1` = full-text only), `tracingDisabled`, `groupId`, `traceMetadata`, `workflowName`, `automaticallyTriggerResponseForMcpToolCalls` (default `true`); `connect(...)` takes `apiKey`, `model`, `url`, `callId`; turn detection `semantic_vad` / `server_vad` (`threshold`, `prefixPaddingMs`, `silenceDurationMs`, `idleTimeoutMs`).
- Extensions: `docs/src/content/docs/extensions/ai-sdk.mdx:1009` (`@openai/agents-extensions/ai-sdk` model adapter + `ai-sdk-ui` stream helpers `createAiSdkTextStreamResponse`, `createAiSdkUiMessageStream`, `createAiSdkUiMessageStreamResponse` with `headers`/`status`/`statusText`); `twilio.mdx` (`TwilioRealtimeTransportLayer`, `transport_event`/`twilio_message`); `cloudflare.mdx` (`fetch()` `Upgrade: websocket` transport, `nodejs_compat`).

## Localization and heading-anchor tooling
- `docs/src/scripts/translate.ts:1` (~1067 lines) powers `pnpm docs:translate` for ja/zh/ko.
- `docs/src/scripts/headingAnchors.ts:1` (~515 lines) exports `canonicalHeadingIds()`, `preserveCanonicalHeadingIds()`, `refreshLocalizedHeadingIds()`, `writeCanonicalHeadingCopy()`; `docs/src/scripts/headingAnchors.test.ts:1` (~859 lines) pins id-derivation, alias retention, and mismatch errors.
- `docs/src/plugins/rehypeCanonicalHeadingIds.ts:40`: for `ja|ko|zh` pages it reads the English source, derives `sourceHeadings`, validates `canonicalHeadingIds` frontmatter, rewrites `h2–h6` ids to canonical ids, and injects hidden `<span id="alias">` nodes.
- `docs/src/plugins/typedoc-frontmatter.js:4`: on `MarkdownPageEvent.BEGIN` ensures `page.frontmatter.title` falls back to `page.title` or the URL basename.
- Homepage `docs/src/content/docs/index.mdx:1` and per-locale `ja|ko|zh/index.mdx` mirror the hero; chunk bodies for translated guides (ja/ko/zh) duplicate the English structure and are not re-enumerated here.

**Covers:** `docs/README.md`, `docs/astro.config.mjs`, `docs/package.json`, `docs/src/components/`, `docs/src/content/docs/guides/`, `docs/src/content/docs/extensions/`, `docs/src/content/docs/index.mdx`, `docs/src/content/docs/ja/`, `docs/src/content/docs/ko/`, `docs/src/content/docs/zh/`, `docs/src/content.config.ts`, `docs/src/plugins/`, `docs/src/scripts/`, `docs/src/styles/global.css`

*Note: the chunk embeds full bodies for English guides but truncates long file displays (e.g. `astro.config.mjs` tail, `agents.mdx`, `models.mdx`, `tools.mdx`, `running-agents.mdx`, voice `build.mdx`); claims above use only the visible portions and do not guess the cut content.*
