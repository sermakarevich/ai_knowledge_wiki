# Technical Analysis: mastra-ai/mastra

**Repository:** https://github.com/mastra-ai/mastra
**Version analyzed:** unknown
**Date:** 2026-10-10
**Wiki:** [[index]]

## 1. Overview

Problem space: TypeScript teams need agent loops, deterministic multi-step orchestration, memory, retrieval, evaluation, observability, and deployment behind one server and client surface instead of wiring separate LLM SDKs, queue systems, vector stores, and UI streaming code.

How the repo addresses it: Mastra is a TypeScript monorepo framework centered on `Agent` (LLM plus tools iteration), `Workflow` (graph engine with `.then()`, `.branch()`, `.parallel()`), and `Mastra` instance composition with storage, memory, pubsub, server adapters, observability, and deploy targets (01-overview.md:17, 01-overview.md:19, 01-overview.md:31, 01-overview.md:33). Model routing covers 40+ providers through one interface including OpenAI, Anthropic, and Gemini (01-overview.md:29). Human-in-the-loop suspend/resume persists execution state in storage for indefinite pause and resume (01-overview.md:35). Frontend integration targets React 19+, Next.js, and Node, or standalone server deployment (01-overview.md:19). MCP servers expose agents and tools via the MCP interface (01-overview.md:41). Built-in evals and observability measure runs continuously (01-overview.md:43). Licensing is Apache-2.0 for core with Mastra Enterprise License for any `ee/` path (01-overview.md:110, 01-overview.md:111).

Primary user: TypeScript backend or full-stack developer building agent or workflow-backed applications from prototype to production.

## 2. High-Level Architecture

```
  Developer CLI / Templates ─► Mastra instance (agents/tools/workflows/memory/storage/pubsub/observability)
          │                              ▼
  Studio :4111 / React / AI-SDK ─► Server adapters (Hono/Express/Fastify/Elysia/Koa/Nest/Next) ─► Agent loop / Workflow engine
          │                              ▼
  Durable engines (Inngest/Temporal) ─► PubSub (EventEmitter/Redis-Streams/Valkey/GCP) ─► Stores (PG/LibSQL/Mongo/Redis/Upstash + vectors)
          │                              ▼
  Channels/Browser/Voice/LiveKit ─► Observability bus ─► exporters (Storage/Platform/OTel/PostHog/Sentry/Langfuse)
```

Data-flow narrative:

1. Developer scaffolds with `npm create mastra@latest` and runs `pnpm mastra dev`; Studio on `http://localhost:4111` manages agents, workflows, and tools (01-overview.md:51-53, 01-overview.md:76-78).
2. Client calls enter via `MastraServer` adapters (`new MastraServer({ app, mastra })` + `init()`), which merge `requestContext` from JSON body or GET query params and attach `mastra`, `registeredTools`, `taskStore`, and `abortSignal` to the framework context (07-server-adapters-and-signals.md:9, 07-server-adapters-and-signals.md:10).
3. Agent `generate()`/`stream()` or workflow `start()` executes; durable variants checkpoint through Inngest (`serve`/`connect` via `collectInngestFunctions`) or Temporal (`TemporalRun.start()` → `client.workflow.start()`), with suspend/resume state round-tripped through storage (04-workflows-and-workspaces.md:6, 04-workflows-and-workspaces.md:11, 01-overview.md:35).
4. Cross-process events fan out over `PubSub` (group competing-consumer vs ungrouped fan-out, `localOnly` by-reference bypass for live payloads); streams convert to AI-SDK v5/v6/v7 UI messages via `toAISdkStream` transformers (13-pubsub-and-scripts.md:8, 06-client-sdks-and-code-mode.md:5).
5. Results, threads, traces, scores, and workflow snapshots persist in `MastraCompositeStore` domains; observability spans fan out through `ObservabilityBus` to storage/platform/vendor exporters (05-stores-and-templates.md:7, 09-mastracode-and-observability.md:11).
6. Deployers bundle the `Mastra` entry to Cloud, Cloudflare Workers, Netlify, Vercel, or workspace sandboxes (12-deployers-and-docs.md:5).

Persistent state lives in storage adapters (`PostgresStore`, LibSQL, MongoDB, Redis, Upstash, and 25+ other backends composed as `MastraCompositeStore` with per-domain classes such as `MemoryPG`, `WorkflowsPG`, `ScoresPG`), file-backed vector stores, LibSQL workflow-definition tables for dynamic workflows, and Redis Streams / GCP Pub/Sub streams for durable event replay (05-stores-and-templates.md:7, 05-stores-and-templates.md:10, 13-pubsub-and-scripts.md:6).

## 3. The Agent

Representation: an `Agent` subclasses the core agent class with `id`, `description`, model binding, tool set, memory, processors, and `generate()`/`stream()`/`resumeGenerate()`/`resumeStream()` methods. Vendor SDK agents (`ClaudeSDKAgent`, `CursorSDKAgent`, `OpenAISDKAgent`) all `extend Agent`, return `supportsMemory() === false`, and run on a no-op v3 model plus `createSDKAgentTelemetry` spans (`AGENT_RUN` → `MODEL_GENERATION` → `TOOL_CALL`/`MCP_TOOL_CALL`) (03-agent-sdks-and-auth.md:8). `AcpAgent` implements the `SubAgent` contract (`generate`/`stream`, no memory, `resumeGenerate`/`resumeStream` throw) (03-agent-sdks-and-auth.md:7). `createACPTool({ id, description, command, args })` wraps one ACP subprocess as a Mastra tool with `{ task }` input and `{ output }` output (03-agent-sdks-and-auth.md:5).

Named kinds/types with file:line:

- `AcpAgent` — `agent-sdks/acp/src/agent.ts:52`
- `ACPConnection` (spawn/initialize/authenticate/newSession/prompt/promptStream/cancel/disconnect) — `agent-sdks/acp/src/connection.ts:110`, `agent-sdks/acp/src/connection.ts:249`
- `ACPToolSession.getConnection()` — `agent-sdks/acp/src/session.ts:5`
- `createACPTool(options: CreateACPToolOptions)` — `agent-sdks/acp/src/tool.ts:1`
- `CreateACPToolOptions` (`id/description/command/args/env/cwd/session/initialize/authMethodId/persistSession/onPermissionRequest/createClient/workspace/model`) — `agent-sdks/acp/src/types.ts:30`, `agent-sdks/acp/src/types.ts:11`
- `ClaudeSDKAgent` — `agent-sdks/claude/src/index.ts:80`
- `CursorSDKAgent` — `agent-sdks/cursor/src/index.ts:135`
- `OpenAISDKAgent` — `agent-sdks/openai/src/index.ts:100`
- `MastraAuthProvider` (`authenticateToken(token)` → user-or-null, `authorizeUser(user)` → boolean) — `auth/auth0/src/index.ts:60`
- `MastraAuthFirebase` / `MastraAuthSupabase` — `auth/firebase/src/index.ts:12`, `auth/supabase/src/index.ts:10`
- `MastraRBACGoogle` / `MastraRBACOkta` / `MastraRBACNeon` / `MastraRBACCloud` (`roleMapping` with `_default` fallback) — `auth/google/src/rbac-provider.ts:15`, `auth/workos/src/rbac-provider.ts:30`
- `GithubSignals extends SignalProvider` (`github-subscribe-pr` / `github-unsubscribe-pr`) — `signals/github/src/index.ts:30132-30141`

Key queries (verbatim snippet):

```ts
export function createACPTool(options: CreateACPToolOptions) {
  const session = new ACPToolSession(options);
  return createTool({
    id: options.id,
    description: options.description,
    inputSchema: compileSchema(z.object({ task: z.string().describe('The task to send to the ACP agent') })),
    outputSchema: compileSchema(z.object({ output: z.string().describe('The output of the ACP agent') })),
    execute: async ({ task }, context) => {
      const workspace = await context?.mastra?.getWorkspace();
      const connection = session.getConnection(workspace);
      const output = await connection.prompt(task, context?.abortSignal);
      return { output };
    },
  });
}
```
(`agent-sdks/acp/src/tool.ts:8`)

## 4. LLM / External Service Integration

Providers: model routing connects to 40+ providers including OpenAI, Anthropic, and Gemini through one interface (01-overview.md:29). VoyageAI embedders cover text (`voyage-4`/`voyage-3` plus code/finance/law), multimodal (`voyage-multimodal-3/3.5`), contextualized-chunk (`voyage-context-3/4`), and rerankers (`rerank-2.5`/`rerank-2` families) (11-embedders-and-examples.md:5). Voice providers each subclass `MastraVoice`: AWS Nova Sonic (bidirectional), Azure (split TTS/STT), Cloudflare Whisper (listen-only), Deepgram, ElevenLabs, Google Cloud, OpenAI TTS/whisper, plus realtime WebSocket variants for OpenAI (`wss://api.openai.com/v1/realtime`), xAI (`wss://api.x.ai/v1/realtime`), Inworld, and Gemini Live (14-test-fixtures-and-voice.md:6, 14-test-fixtures-and-voice.md:10). Search/fetch integrations wrap BrightData, Parallel, Perplexity, and Tavily; LiveKit bridges `agent.stream()` to TTS (08-explorations-and-integrations.md:11). Browser backends include deterministic `AgentBrowser`, AI-driven `StagehandBrowser`, hosted `FirecrawlBrowser`, and headless `BrowserViewer` (10-browser-and-channels.md:5).

Required vs optional calls: an LLM call is required for every `agent.generate()`/`stream()` and for agent-network completion judgments; vector `embed`/`rerank`, TTS/STT, search/fetch, and browser `act`/`extract` calls occur only when the agent selects the corresponding tool or memory recall path. `withMastra(model, options?)` wraps a v2 or v3 language model with memory and processors (06-client-sdks-and-code-mode.md:8).

Env vars:

| Variable | Purpose |
|---|---|
| `OPENAI_API_KEY` / `ANTHROPIC_API_KEY` / `GOOGLE_GENERATIVE_AI_API_KEY` | LLM providers for agents and tests (16-top-level-files.md:102) |
| `VOYAGE_API_KEY` | VoyageAI embeddings and rerankers (11-embedders-and-examples.md:10) |
| `BRIGHTDATA_API_TOKEN` / `PARALLEL_API_KEY` / `PERPLEXITY_API_KEY` or `PPLX_API_KEY` / `TAVILY_API_KEY` | Search/fetch tool clients (08-explorations-and-integrations.md:11) |
| `CURSOR_API_KEY` / `ANTHROPIC_API_KEY` / `OPENAI_API_KEY` | Cursor/Claude/OpenAI SDK agents (03-agent-sdks-and-auth.md:9) |
| `DEEPGRAM_API_KEY` / `ELEVENLABS_API_KEY` / `AZURE_API_KEY` + `AZURE_REGION` / `CLOUDFLARE_AI_API_KEY` | Voice providers (14-test-fixtures-and-voice.md:11) |
| `DATABASE_URL` | Postgres storage in starter template (05-stores-and-templates.md:10) |
| `GCP_PROJECT_ID` / `GOOGLE_APPLICATION_CREDENTIALS` | Google Cloud PubSub transport (13-pubsub-and-scripts.md:13) |
| `REDIS_URL` | Redis Streams PubSub default (13-pubsub-and-scripts.md:11) |
| `FIRECRAWL_API_KEY` | Hosted Firecrawl browser (10-browser-and-channels.md:76) |
| `DAYTONA_API_KEY` / `E2B_API_KEY` / `COMPUTER_USE_PROVIDER` | Computer-use example backend selection (11-embedders-and-examples.md:11) |
| `AUTH0_DOMAIN` / `AUTH0_AUDIENCE` / `SUPABASE_URL` / `SUPABASE_ANON_KEY` / `WORKOS_API_KEY` / `NEON_AUTH_BASE_URL` | Auth providers (03-agent-sdks-and-auth.md:9) |
| `POSTHOG_API_KEY` | PostHog observability exporter (09-mastracode-and-observability.md:12) |

## 5. The Agent Execution Pipeline

Primary workflow: agent generate/stream loop with tool calls, approvals, and durable resume.

1. `createACPTool(options)` builds the tool wrapper and `ACPToolSession` — `agent-sdks/acp/src/tool.ts:8`.
2. `ACPToolSession.getConnection(workspace)` returns cached connection or fresh one when `persistSession === false` — `agent-sdks/acp/src/session.ts:8`.
3. `ACPConnection.spawn(command, args)` lazily starts subprocess with `stdio: ['pipe','pipe','pipe']` — `agent-sdks/acp/src/connection.ts:110`.
4. `ACPConnection.initialize()` → optional `authenticate({ methodId })` → `newSession()` handshake with `clientCapabilities: { fs: { readTextFile: true, writeTextFile: true } }` — `agent-sdks/acp/src/connection.ts:195`, `agent-sdks/acp/src/connection.ts:218`.
5. `ACPConnection.prompt(task, abortSignal)` executes the model turn; `promptStream()` variant streams `agent_message_chunk` events — `agent-sdks/acp/src/connection.ts:249`.
6. `AcpAgent.generate()` / `AcpAgent.stream()` joins streamed text chunks and translates `tool_call`/`tool_call_update` updates into `tool-call`/`tool-call-delta`/`tool-result` chunks — `agent-sdks/acp/src/agent.ts:52`, `agent-sdks/acp/src/agent.ts:128`.
7. `handleChatStream({ mastra, agentId, params, version })` routes HTTP chat to `agent.stream()`, forwarding the raw HTTP abort signal and credential headers — `client-sdks/ai-sdk/src/chat-route.ts:270`, `client-sdks/ai-sdk/src/chat-route.ts:150`.
8. `extractV6NativeApprovals` collects `approval-responded` parts keyed `runId::toolCallId` (`APPROVAL_ID_SEPARATOR = '::'`) and replays each through `agent.resumeStream` — `client-sdks/ai-sdk/src/chat-route.ts:35`, `client-sdks/ai-sdk/src/helpers.ts:20`.
9. `toAISdkStream({ from, version })` dispatches agent/workflow/network streams through `AgentStreamToAISDKTransformer` / workflow / network transformers — `client-sdks/ai-sdk/src/convert-streams.ts:120`.
10. `ObservabilityBus.registerExporter()` fans tracing/log/metric/score/feedback events to exporters plus optional bridge — `observability/mastra/src/bus/observability-bus.ts:1-60`.
11. `GithubSignals` poll loop (when subscribed) resolves credentials via `gh auth token`, syncs PR state, and wakes the agent on commits, review comments, or merge/close events — `signals/github/src/index.ts:30276+`.

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `agent-sdks/acp/src/connection.ts` | :110, :195, :249 | ACP subprocess lifecycle, handshake, prompt execution |
| `agent-sdks/acp/src/tool.ts` | :8 | `createACPTool` Mastra tool wrapper |
| `agent-sdks/acp/src/agent.ts` | :52, :128, :247 | `AcpAgent` SubAgent generate/stream mapping |
| `client-sdks/ai-sdk/src/chat-route.ts` | :35, :150, :270 | Chat route, approval resume, stream handler options |
| `client-sdks/ai-sdk/src/convert-streams.ts` | :60, :120, :190 | Agent/workflow/network to AI-SDK v5/v6/v7 conversion |
| `client-sdks/ai-sdk/src/middleware.ts` | :203, :225, :298 | `withMastra` memory and processor middleware |
| `client-sdks/client-js/src/resources/base.ts` | :20 | Retry transport, JSON serialization, error mapping |
| `packages/_internal-core/src/error/index.ts` | :7, :145 | `ErrorDomain`/`ErrorCategory`/`MastraError` taxonomy |
| `packages/_internal-core/src/base/MastraBase.ts` | :12 | Shared base with logger and raw-config round-trip |
| `stores/pg/src/storage/index.ts` | :22, :52, :60 | `PostgresStore` composite with all domain classes |
| `stores/_test-utils/src/factory.ts` | :37, :60 | Cross-backend storage contract suite |
| `workflows/inngest/src/workflow.ts` | :31241-31360 | `InngestWorkflow` engine type and flow-control split |
| `workflows/temporal/src/run.ts` | :32890-33052 | `TemporalRun` start/startAsync, unsupported ops throw |
| `observability/mastra/src/config.ts` | :70-170 | `ObservabilityInstanceConfig` sampling/exporter schema |
| `observability/mastra/src/bus/observability-bus.ts` | :1-60 | Central fan-out to exporters and bridge |
| `deployers/cloud/src/index.ts` | :753, :761, :839 | Cloud bundler, server entry, storage/log wiring |
| `server-adapters/hono/src/index.ts` | :14839 | Hono mount, context, abort, browser-stream routes |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `node` (engines) | `>=22.13.0` | Runtime floor for all packages (02-packages-and-patches.md:15) |
| `zod` | `^4.6.4` | Schema validation catalog pin (16-top-level-files.md:148) |
| `typescript` | `^7.0.2` | Strict typecheck and builds (16-top-level-files.md:148) |
| `@mastra/core` (peer) | `>=1.0.0-0 <2.0.0-0` | Core peer for signals packages (07-server-adapters-and-signals.md:16) |
| `@mastra/core` (peer, pubsub) | `>=1.13.2-0 <2.0.0-0` | Core floor for GCP PubSub adapter (13-pubsub-and-scripts.md:50) |
| `voyageai` | `^0.3.1` | VoyageAI embedding/rerank runtime (11-embedders-and-examples.md:205) |
| `@google-cloud/pubsub` | `^5.3.1` | GCP PubSub transport (13-pubsub-and-scripts.md:50) |
| `react` / `react-dom` | `^19.2.5` | React SDK and UI peer (16-top-level-files.md:148) |
| `vitest` | `4.1.11` | Unit test runner catalog pin (16-top-level-files.md:148) |
| `tsx` | `^4.23.1` | TS execution for scripts and fixtures (16-top-level-files.md:148) |
| `oxfmt` | `0.59.0` | Formatter catalog pin (16-top-level-files.md:148) |
| `zod` (client-js e2e variants) | `^3.25.76` / `^4.6.4` | Zod v3 vs v4 compatibility suites (15-e2e-tests-and-ee.md:95) |
| `pgvector/pgvector` (docker) | `0.8.4-pg16` | Local Postgres vector image (19-dev-and-github.md:5) |

## 8. CLI / Usage Surface

Entry points:

| Entry | Command | Purpose |
|---|---|---|
| `npm create mastra@latest` | `npm create mastra@latest <project-name> -- --llm <provider>` | Scaffold project; provider `openai`/`anthropic`/`google`/`xai` (01-overview.md:63-80) |
| `mastra dev` / `pnpm mastra dev` | `pnpm mastra dev` in project or `examples/agent` | Start dev server and Studio at `http://localhost:4111` (01-overview.md:75, 16-top-level-files.md:100) |
| `mastracode` | `mastracode` in project dir | Start MastraCode TUI; `/setup` repeats onboarding (09-mastracode-and-observability.md:8) |
| `create-factory` | `npx create-factory@latest [-- --no-platform]` | Scaffold Factory host (09-mastracode-and-observability.md:85) |
| `mastra worker` | `mastra worker` | Start orchestration workers filtered by `MASTRA_WORKERS` (08-explorations-and-integrations.md:10) |
| `pnpm changeset` | `pnpm changeset -s -m "msg" (--major\|--minor\|--patch) pkg-name` | Non-interactive version bump file (20-husky-and-mastracode.md:10) |
| LongMemEval CLI | `prepare -d -c` / `run -d -m -c` / `stats` / `evaluate` / `report` / `investigate` | Memory benchmark harness (08-explorations-and-integrations.md:9) |

Env-var and config tables:

| Variable | Default | Effect |
|---|---|---|
| `MASTRA_TELEMETRY_DISABLED` (`1`/`true`/`yes`) | enabled | Disables Factory `factory_web_activity` PostHog event (09-mastracode-and-observability.md:10) |
| `MASTRA_SESSION_MAX_AGE` | 14 days | Studio session cookie lifetime (17-agents-and-changeset.md:142) |
| `MASTRA_WORKERS` | all | Worker filter for `Mastra.startWorkers(name?)` (08-explorations-and-integrations.md:10) |
| `MASTRA_STORAGE_URL` + `MASTRA_STORAGE_AUTH_TOKEN` | unset | Select LibSQL Cloud storage in Cloud deployer (12-deployers-and-docs.md:39) |
| `CI=true` | unset | Skips HTTP log shipping and reporter POST (12-deployers-and-docs.md:39) |
| `REBUILD_DOCS_ON_START` | `true` in Cursor config | Rebuild docs on MCP docs-server start (18-claude-and-cursor.md:12) |

| Config | Key fields |
|---|---|
| `new Mastra({ agents, tools, workflows, storage, observability, server })` | Registers agents, Inngest serve route at `/inngest/api`, storage, editor, logger (04-workflows-and-workspaces.md:44) |
| `new Observability({ configs: { <name>: { serviceName, exporters, sampling } } })` | Named tracing instances with sampling and span filters (09-mastracode-and-observability.md:10) |
| `chatRoute({ path: '/chat/:agentId' })` in `server.apiRoutes` | Exposes agent chat as AI-SDK stream (06-client-sdks-and-code-mode.md:15) |
| `DockerProviderConfig` | `image: 'node:22-slim'`, `timeout: 300_000`, volumes/network/resources (04-workflows-and-workspaces.md:93) |
| `RedisStreamsPubSubConfig` | `keyPrefix: 'mastra:topic'`, `maxStreamLength: 10_000`, reclaim/timeout tunables (13-pubsub-and-scripts.md:69) |

## 9. Extensibility Points

- New agent backend: add `agent-sdks/<vendor>/src/index.ts` class extending `Agent` with `generate`/`stream`/`resumeGenerate`/`resumeStream`, following `agent-sdks/claude/src/index.ts:80`.
- New ACP-compatible tool: call `createACPTool` in `agent-sdks/acp/src/tool.ts:8`; customize permission handling via `onPermissionRequest` in `agent-sdks/acp/src/types.ts:11`.
- New auth provider: subclass `MastraAuthProvider` (`authenticateToken`/`authorizeUser`) per `auth/firebase/src/index.ts:12`; add RBAC via `IRBACProvider` in `auth/google/src/rbac-provider.ts:15`.
- New storage backend: subclass `MastraCompositeStore` and fill `stores: StorageDomains`, following `stores/pg/src/storage/index.ts:60` and `stores/upstash/src/storage/index.ts:100`; add contract coverage via `stores/_test-utils/src/factory.ts:60`.
- New vector adapter: implement `src/vector/index.ts` plus `filter.ts` and `prompt.ts`, following `stores/pg/src/index.ts:1`; test with `stores/_test-utils/src/vector-factory.ts:6`.
- New workflow engine: subclass `Workflow`/`Run`/`DefaultExecutionEngine` as in `workflows/inngest/src/workflow.ts` and `workflows/temporal/src/workflow.ts`; share cases via `workflows/_test-utils/src/factory.ts`.
- New server framework: add `server-adapters/<fw>/src/index.ts` with `MastraServer extends MastraServerBase` plus `createContextMiddleware()` and `createAuthMiddleware()`, following `server-adapters/elysia/src/index.ts`.
- New observability exporter: implement `ObservabilityExporter` and register on `ObservabilityBus` per `observability/mastra/src/bus/observability-bus.ts:1-60`; vendor shape is `serviceName` + `exporters: [...]` per `observability/otel-exporter/README.md:14-28`.
- New voice provider: subclass `MastraVoice` from `@internal/voice` with `speak()`/`listen()`/`getSpeakers()`, following `voice/azure/src/index.ts:2744`; never import `@mastra/core` directly per `voice/aws-nova-sonic/eslint.config.js:464`.
- New deployer: subclass `Deployer` (`deployers/cloud/src/index.ts:753`) and implement `bundle`/`prepare`/`lint`/`installDependencies`.
- New channel: implement `ChannelProvider` with routes and gateway loop, following `channels/discord/src/discord-provider.ts:1` and `channels/slack/src/provider.ts:1`.
- New browser backend: extend `MastraBrowser` with `ThreadManager` and `create*Tools`, following `browser/agent-browser/src/agent-browser.ts:1`.

## 10. Limitations and Gotchas

- **Node floor is hard: `>=22.13.0` (TUI needs 22.19.0+).** Older runtimes fail builds and isolated-vm additionally requires `--no-node-snapshot` on Node 20+ (02-packages-and-patches.md:15, 06-client-sdks-and-code-mode.md:12).
- **LibSQL native bindings are rejected on serverless linters.** Both Netlify and Vercel `lint()` exit 1 on `@mastra/libsql`; use another store or a non-serverless target (12-deployers-and-docs.md:10, 12-deployers-and-docs.md:11).
- **Temporal runs support only `start()`/`startAsync()`.** `stream`/`resume`/`restart`/`timeTravel` throw, unlike Inngest durable runs (04-workflows-and-workspaces.md:11).
- **Cursor SDK agent has no schema-constrained output.** `structuredOutput` is explicitly rejected because the Cursor TypeScript SDK exposes no such API, unlike Claude (`outputFormat`) and OpenAI (`outputType`) (03-agent-sdks-and-auth.md:8).
- **Cloudflare Workers allow at most one `new PostgresStore()`.** The `postgresStoreInstanceChecker` Babel plugin throws on multiples, and the instance wrapper rewrites `export const mastra` into a factory (12-deployers-and-docs.md:9).
- **PubSub batching is opt-in and rarely native.** Only `EventEmitterPubSub` honors `supportsNativeBatching`; wrapping a non-native inner in `CachingPubSub` silently delivers unbatched (08-explorations-and-integrations.md:7).
- **Remote-browser PID cleanup is skipped over `cdpUrl`.** Agent-browser, Stagehand, and Firecrawl never capture the remote PID; local `process.kill(-pid)` semantics do not apply (10-browser-and-channels.md:10).
- **Examples are standalone installs, not workspace members.** Most require `pnpm install --ignore-workspace`; OracleDB explicitly forbids it because overrides would be dropped (11-embedders-and-examples.md:11).

## 11. How It Compares to Alternatives

- **LangGraph (LangChain):** graph-based agent and workflow orchestration with checkpointing in Python/JS. Mastra differs by centering TypeScript-first `Agent`/`Workflow` composition with built-in Studio, server adapters, and storage/observability in one monorepo rather than a separate checkpoint-store plus UI stack.
- **CrewAI:** role-based multi-agent crews with task delegation in Python. Mastra differs by exposing both autonomous agent networks and explicit `.then()`/`.branch()`/`.parallel()` workflow control plus suspend/resume and eval harnesses instead of crew/task abstractions.
- **AutoGen (Microsoft):** conversational multi-agent runtime with code execution. Mastra differs by shipping framework server adapters (Hono/Express/Fastify/Next), typed `client-js`/`react` SDKs, and deployers for Cloud/Cloudflare/Netlify/Vercel rather than a conversation-centric runtime.
- **Vercel AI SDK:** model routing and UI streaming primitives (`useChat`, UI messages). Mastra builds on compatible streaming versions (v5/v6/v7) but adds durable workflows, memory/storage domains, channels, browser/voice integrations, and production observability around the same stream shapes.

Positioning sentence: Mastra occupies the TypeScript full-stack agent-framework slot — combining agent loops, explicit workflows, storage/memory, streaming UI adapters, and deployment targets where LangGraph leans orchestration-library, CrewAI/AutoGen lean Python multi-agent runtime, and Vercel AI SDK leans client streaming primitives.

## Appendix: Selected Code Snippets

1. ACP tool wrapper (`agent-sdks/acp/src/tool.ts:8`, lines 8–40):

```ts
export function createACPTool(options: CreateACPToolOptions) {
  const session = new ACPToolSession(options);
  return createTool({
    id: options.id,
    description: options.description,
    inputSchema: compileSchema(z.object({ task: z.string().describe('The task to send to the ACP agent') })),
    outputSchema: compileSchema(z.object({ output: z.string().describe('The output of the ACP agent') })),
    execute: async ({ task }, context) => {
      const workspace = await context?.mastra?.getWorkspace();
      const connection = session.getConnection(workspace);
      const output = await connection.prompt(task, context?.abortSignal);
      return { output };
    },
  });
}
```

2. AI-SDK route barrel (`client-sdks/ai-sdk/src/index.ts:1`, lines 1–9):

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

3. Redis Streams PubSub contract (`pubsub/redis-streams/src/index.ts:140`, lines 140–166):

```ts
/**
 * Mastra PubSub backed by Redis Streams.
 * - Each topic maps to a Redis stream key `<prefix>:<topic>`.
 * - Subscriptions with `options.group` use a real Redis consumer group, so
 *   competing subscribers in the same group share the work (round-robin).
 * - Subscriptions without a group get fan-out semantics (every subscriber sees
 *   every event). All fan-out subscribers to one topic in this instance share
 *   one private consumer group and one reader connection; each extra callback
 *   is dispatched locally, so it costs no Redis connection.
 * - Nack triggers redelivery by re-publishing the event with an incremented
 *   `deliveryAttempt` field, then XACK-ing the original.
 */
```

4. Elysia server mount (`server-adapters/elysia/README.md`, chunk 80–100):

```typescript
import { Elysia } from 'elysia';
import { MastraServer } from '@mastra/elysia';
import { mastra } from './mastra';

const app = new Elysia();
const server = new MastraServer({ app, mastra });
await server.init();
```
