> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** The `examples/` tree is a set of runnable per-package demo apps (CLI scripts, Next.js/Vite/Expo UIs, servers) that exercise every major SDK feature — agent patterns, tools, handoffs, guardrails, sessions/memory, MCP, sandbox, realtime/voice, and third-party model wiring.
## Key points
- `examples/agent-patterns/` holds small `Agent`/`run`/`withTrace` pattern scripts (agents-as-tools, routing, parallelization, deterministic, LLM-as-judge, guardrails, streaming, human-in-the-loop, tool-use forcing) each with a `pnpm` start script (examples/agent-patterns/README.md:15-82).
- `examples/basic/` holds minimal feature scripts (hello-world haiku, chat with handoff, `stream-text`/`stream-items`/`stream-ws`, lifecycle hooks, image/file tool output, `previousResponseId`, retry, JSON-schema output, `tool-use-behavior`) run via `pnpm -F basic start:<name>` on Node 22.18+/24.x/26+ (examples/basic/README.md:4020-4099).
- `examples/customer-service/` and `examples/handoffs/` are triage/handoff demos: airline FAQ/seat-booking agents under a triage agent with `AirlineAgentContext`, and a first/second/Spanish-assistant chain using `handoff(spanishAgent, { inputFilter })` (examples/customer-service/index.ts:6038-6145, examples/handoffs/index.ts:12331-12386).
- `examples/research-bot/` and `examples/financial-research-agent/` are planner→parallel-search→writer(+verifier) pipelines: planner emits 5–20 (research-bot) or 5–`MAX_SEARCHES=15` (financial) search items, search agents summarize with `webSearchTool()`, writer returns markdown plus follow-ups (examples/research-bot/agents.ts:29184-29252, examples/financial-research-agent/README.md:11639-11652, examples/financial-research-agent/agents.ts:11689-11745).
- `examples/tools/` demos hosted tools (`computer-use`, `fileSearchTool`, `tool_search`, programmatic tool calling, `codex`, `webSearchTool`, `codeInterpreterTool`, `imageGenerationTool`, `shellTool` local/container, `applyPatchTool`) each with an `examples:tools-*` command (examples/tools/README.md:33184-33270).
- `examples/mcp/` wires MCP servers (`MCPServerStdio`, `getAllMcpTools`, `MCPServers`, tool-filter, hosted MCP approval/HITL, SSE/streamable-HTTP) against `sample_files/books.txt` + `favorite_songs.txt` (examples/mcp/README.md:14252-14287, examples/mcp/filesystem-example.ts:14297-14317).
- `examples/sandbox/` shows `Manifest` + `SandboxAgent` over local/Docker clients with filesystem/shell/image/patch/compaction/lazy-skill capabilities, handoffs, snapshots, memory stores, and shared workdirs; Unix-local runs without OS isolation (examples/sandbox/README.md:29415-29447).
- Realtime/voice/UI demos span `realtime-demo` (Vite + ephemeral token), `realtime-next`/`nextjs`/`ai-sdk-ui` (Next.js routes with `createAiSdkUiMessageStreamResponse`/`createAiSdkTextStreamResponse` + cookie-bound `OpenAIConversationsSession`), `live` (GPT Live Responses-delegation to an order specialist), `realtime-server-controlled`, `realtime-twilio(-sip)`, and `realtime-react-native` (examples/realtime-demo/README.md:19699-19715, examples/ai-sdk-ui/README.md:2541-2562, examples/live/README.md:12691-12745).
---
## Agent patterns (`examples/agent-patterns/`)
Covers translator/orchestrator/synthesizer, conditional tools, structured input, streaming as-tool, deterministic gates, tool-use forcing, guardrails, routing, parallel fan-out, HITL (CLI/stream/server), hosted multi-agent beta (examples/agent-patterns/README.md:15-82).
| Script | Command | What it shows (examples/agent-patterns/README.md:19-78) |
|---|---|---|
| `agents-as-tools.ts` | `pnpm examples:agents-as-tools` | translator agents as tools + synthesizer |
| `agents-as-tools-structured.ts` | `pnpm examples:agents-as-tools-structured` | structured `Agent.asTool()` input |
| `agents-as-tools-conditional.ts` | `pnpm examples:agents-as-tools-conditional` | `isEnabled` per user preference |
| `deterministic.ts` | `pnpm examples:deterministic` | fixed flow with quality gates |
| `forcing-tool-use.ts` | `pnpm -F agent-patterns start:forcing-tool-use` | `toolUseBehavior` modes |
| `human-in-the-loop.ts` / `-stream.ts` / `-server.ts` | `pnpm examples:human-in-the-loop`, `pnpm examples:streamed:human-in-the-loop`, `pnpm -F agent-patterns start:human-in-the-loop-server` | manual approval; streaming approvals; server-owned snapshots |
| `input-guardrails.ts` / `output-guardrails.ts` | `pnpm examples:input-guardrails`, `pnpm examples:output-guardrails` | reject/block via guardrails |
| `llm-as-a-judge.ts` | `pnpm -F agent-patterns start:llm-as-a-judge` | evaluate-and-iterate outlines |
| `parallelization.ts` | `pnpm examples:parallelization` | `Promise.all` runs + picker |
| `routing.ts` | `pnpm examples:routing` | triage handoffs by language |
| `streamed.ts` | `pnpm examples:streamed` | text + event streams |
| `streaming-guardrails.ts` | `pnpm -F agent-patterns start:streaming-guardrails` | chunk-level readability checks |

Conditional enabling, verbatim (examples/agent-patterns/agents-as-tools-conditional.ts:101-161):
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
Exact parameter names: `Agent.asTool({ toolName, toolDescription, isEnabled, parameters, includeInputSchema, inputBuilder, runConfig, runOptions, onStream, needsApproval })` (examples/agent-patterns/agents-as-tools-conditional.ts:146-161, examples/agent-patterns/agents-as-tools-structured.ts:353-374, examples/agent-patterns/agents-as-tools.ts:425-439, examples/agent-patterns/agents-as-tools-streaming.ts:290-302, examples/agent-patterns/human-in-the-loop-stream.ts:1280-1287).
Structured input, verbatim (examples/agent-patterns/agents-as-tools-structured.ts:359-363):
```ts
parameters: z.object({
  text: z.string().describe('Text to translate.'),
  source: z.string().describe('Source language code or name.'),
  target: z.string().describe('Target language code or name.'),
}),
```
Tool-use forcing modes, verbatim (examples/agent-patterns/forcing-tool-use.ts:678-695):
```ts
toolUseBehavior = 'run_llm_again'; modelSettings = {};
toolUseBehavior = 'stop_on_first_tool'; modelSettings = { toolChoice: 'required' };
toolUseBehavior = customToolUseBehavior; modelSettings = { toolChoice: 'required' };
const agent = new Agent({ name: 'Weather agent', instructions: 'You are a helpful agent.', tools: [getWeather], toolUseBehavior, modelSettings });
```
CLI flag: `-t | --tool-use-behavior` with values `default | first_tool | custom` (examples/agent-patterns/forcing-tool-use.ts:702-725). Deterministic gate, verbatim (examples/agent-patterns/deterministic.ts:589-597):
```ts
if (!checkerOutput.good_quality) { console.log('Outline is not good quality, so we stop here.'); return; }
if (!checkerOutput.is_scifi) { console.log('Outline is not a scifi story, so we stop here.'); return; }
```
Parallel fan-out, verbatim (examples/agent-patterns/parallelization.ts:1803-1812):
```ts
const [res1, res2, res3] = await Promise.all([run(spanishAgent, msg), run(spanishAgent, msg), run(spanishAgent, msg)]);
const outputs = [extractAllTextOutput(res1.newItems), extractAllTextOutput(res2.newItems), extractAllTextOutput(res3.newItems)];
```
Routing triage, verbatim (examples/agent-patterns/routing.ts:1881-1886): `handoffs: [frenchAgent, spanishAgent, englishAgent]` with `run(agent, inputs, { stream: true })` and `agent = result.currentAgent ?? agent` (examples/agent-patterns/routing.ts:1907-1931). HITL server is a CLI simulation, not an HTTP/auth service: snapshots and `RunResult` stay server-side; `ApprovalServer.start(owner, prompt)` → `{ kind: 'approval', prompts, requestId }` loop with `server.decide(owner, requestId, decisions)` (examples/agent-patterns/human-in-the-loop-server.ts:1147-1198). Streaming HITL resumes via `state.approve(interruption)` / `state.reject(interruption)` then `run(mainAgent, state, { stream: true })` (examples/agent-patterns/human-in-the-loop-stream.ts:1299-1324).
## Basic SDK features (`examples/basic/`)
18 scripts listed in `examples/basic/README.md:4024-4095` (hello-world, chat, stream-text/items/ws, dynamic-system-prompt, lifecycle-example, agent-lifecycle-example, local/remote-image, image/file-tool-output, previous-response-id, retry, json-schema-output-type, tool-use-behavior, tools, index handoff). Engine scripts execute TypeScript directly with Node.js (examples/basic/README.md:4099). Lifecycle hooks, verbatim (examples/basic/agent-lifecycle-example.ts:4142-4145): `agent.on('agent_start', (_ctx, agent) => ...)` and `agent.on('agent_end', (_ctx, output) => ...)`.
## Docs snippets (`examples/docs/`)
Type-check with `pnpm -F docs-code build-check`; grouped by doc section (`agents/`, `guardrails/`, `models/`, `running-agents/`, `sandbox-agents/`, `sessions/`, `streaming/`, `tools/`, `voice-agents/`, plus `human-in-the-loop/`, `mcp/`, `extensions/`, `quickstart/`, `results/`, `schemas/`, `tracing/`, `toppage/`, `config/`, `context/`) (examples/docs/README.md:6271-6279).
## Customer service and handoffs
Airline context, verbatim (examples/customer-service/index.ts:6038-6043): `interface AirlineAgentContext { passengerName?: string; confirmationNumber?: string; seatNumber?: string; flightNumber?: string; }`. Tools `faq_lookup_tool({ question })` with bag/wifi/seats branches and `update_seat({ confirmationNumber, seatNumber })` mutating `RunContext<AirlineAgentContext>` (examples/customer-service/index.ts:6049-6095). Agents: `FAQ Agent` + `Seat Booking Agent` under `Triage Agent` with `handoffs: [faqAgent, seatBookingAgent]` and back-links `faqAgent.handoffs = [triageAgent]` (examples/customer-service/index.ts:6101-6145); CLI loop `run(currentAgent, inputItems, { context })` under `withTrace('Customer service', ...)` (examples/customer-service/index.ts:6172-6226). Handoffs example uses `handoff(spanishAgent, { inputFilter: spanishHandoffMessageFilter })` where the filter calls `removeAllTools(handoffMessageData)` except on GPT-5 defaults (examples/handoffs/index.ts:12356-12386).
## Research pipelines (`examples/research-bot/`, `examples/financial-research-agent/`)
Files: `main.ts` (CLI) + `manager.ts` (plan→search→write) + `agents.ts` (planner/search/writer) (examples/research-bot/README.md:29155-29161); run with `pnpm examples:research-bot` (examples/research-bot/README.md:29165-29169). Planner outputs 5–20 terms (examples/research-bot/agents.ts:29184-29186); `FinancialSearchPlan`/`FinancialSearchItem` with `reason` + `query`, `MAX_SEARCHES = 15`, planner emits 5–15 terms (examples/financial-research-agent/agents.ts:11689-11721). Search agent uses `tools: [webSearchTool()]` with summaries ≤300 words from primary sources (examples/research-bot/agents.ts:29214-29226, examples/financial-research-agent/agents.ts:11735-11745). Writer returns `{ shortSummary, markdownReport, followUpQuestions }` (research-bot, model `o3-mini`, 5–10 pages / ≥1000 words) (examples/research-bot/agents.ts:29229-29252); financial writer optionally calls fundamentals/risk analyst tools and the verifier gates on `VerificationResult { verified, issues }`, exiting non-zero when ungrounded/unverified (examples/financial-research-agent/README.md:11643-11652, examples/financial-research-agent/agents.ts:11747-11770).
## Hosted/function tools (`examples/tools/`)
Commands in `examples/tools/README.md:33190-33266`: `examples:tools-computer-use`, `examples:tools-file-search`, `examples:tools-tool-search`, `examples:tools-programmatic-tool-calling`, `examples:tools-codex`, `examples:tools-codex-same-thread` (via `useRunContextThreadId`), `examples:tools-web-search`, `start:code-interpreter`, `start:image-generation`, `examples:tools-shell`, `examples:tools-container-shell(-inline)`, `examples:tools-apply-patch`. Codex requires `CODEX_API_KEY` or `OPENAI_API_KEY` fallback plus optional `CODEX_PATH` (examples/tools/README.md:33214-33224). Container skills mount the `csv-workbench` skill via `container_auto` then reuse via `container_reference`, inline or by ref (examples/tools/README.md:33250-33260).
## MCP (`examples/mcp/`)
Stdio filesystem server, verbatim (examples/mcp/filesystem-example.ts:14300-14318): `new MCPServerStdio({ name, command: process.execPath, args: [require.resolve('@modelcontextprotocol/server-filesystem/dist/index.js'), samplesDir] })`, `await mcpServer.connect()`, `new Agent({ ..., mcpServers: [mcpServer] })`. Also `getAllMcpTools` across servers, `MCPServers` multi-server management, `tool-filter`, hosted MCP (`hosted-mcp-simple`, `hosted-mcp-on-approval`, `hosted-mcp-human-in-the-loop`), SSE and streamable-HTTP (examples/mcp/README.md:14267-14287).
## Sessions and memory (`examples/memory/`)
`memory.ts` / `file.ts` / `prisma.ts` / `oai*.ts` session backends plus `memory-hitl.ts`, `file-hitl.ts`, `auto-mode.ts`, and `hitl-session-scenario.ts`; tests under `sessions/file.test.ts`, `sessions/prisma*.test.ts` with `start-prisma.ts`, `prisma/schema.prisma`, `vitest.prisma.config.ts`. (Directory listing in chunk; `examples/memory/hitl-session-scenario.ts` body is truncated — see note below.)
## Providers, connectors, schemas
`examples/model-providers/` custom provider/agent/global wiring; `examples/connectors/index.ts` connector demo; `examples/standard-schema/index.ts` + `schemas.ts` + `smoke.ts` standard-schema output wiring (examples/standard-schema/README.md:33021-33041). `examples/ai-sdk/` wraps AI-SDK models via `aisdk()` from `@openai/agents-extensions/ai-sdk` (OpenRouter `OPENROUTER_API_KEY`, OpenAI `OPENAI_API_KEY`), scripts `start`, `start:gpt-5` (`gpt-5.4` + `providerOptions.openai: { reasoningEffort, textVerbosity }`), `start:retry` (opt-in `ModelRetrySettings`/`retryPolicies`), `start:stream`, `start:image-tool-output` (`ToolOutputImage` → `gpt-5.6-luna` description) (examples/ai-sdk/README.md:2118-2141, examples/ai-sdk/gpt-5.ts:2159-2174, examples/ai-sdk/retry.ts:2396-2452, examples/ai-sdk/image-tool-output.ts:2197-2233).
## Sandbox (`examples/sandbox/`)
`basic.ts` builds a `Manifest` with `entries: { 'README.md': { type: 'file', content }, 'src/app.py': {...}, 'docs/notes.md': {...} }` then runs a `SandboxAgent` with `shell` via `DockerSandboxClient`/`UnixLocalSandboxClient` selected by `--docker` / `--model` flags (examples/sandbox/basic.ts:29477-29520). Table in `examples/sandbox/README.md:29425-29439` maps each script (`basic`, `handoffs`, `sandbox-agent-capabilities`, `sandbox-agent-with-tools`, `sandbox-agents-as-tools`, `resume`, `memory`, `memory-generation`, `memory-multi-agent-multiturn`, `shared-session-workdirs`, `unix-local-pty/runner`, `docker-runner`, `coding-task`) to its `pnpm -F sandbox start:*` command. Remote snapshot/memory interfaces are generic; S3/GCS/R2/Azure stores are left to extensions/app code (examples/sandbox/README.md:29443).
## Web UIs (`examples/nextjs/`, `examples/ai-sdk-ui/`)
Next.js chat with `/api/basic` route, `Approvals`/`History`/message components, `db.ts`; run per `examples/nextjs/README.md:18312-18341`. AI-SDK-UI: `pnpm -F ai-sdk-ui dev` (UI message stream at `/`, text stream at `/text`), scripts `start:script-ai-sdk` (`streamText` → `createAiSdkTextStreamResponse`) and `start:script-simple` (`run(..., { stream: true })` → `createAiSdkTextStreamResponse`) (examples/ai-sdk-ui/README.md:2545-2562, examples/ai-sdk-ui/scripts/ai-sdk.ts:2673-2680, examples/ai-sdk-ui/scripts/simple.ts:2712-2719). Routes convert `UIMessage` → agent input via `toAgentInput` and return `createAiSdkUiMessageStreamResponse(stream)` / `createAiSdkTextStreamResponse(stream)`, persisting `activeAgentName` per cookie-bound `OpenAIConversationsSession` (`examples/ai-sdk-ui/src/app/api/chat/route.ts:2806-2852`, `examples/ai-sdk-ui/src/app/api/chat/text/route.ts:2884-2916`, `examples/ai-sdk-ui/src/app/lib/session.ts:3508-3534`).
## Realtime, voice, live
- `realtime-demo`: Vite app; `pnpm -F realtime-demo generate-token` then `pnpm examples:realtime-demo`, paste ephemeral key at localhost URL (examples/realtime-demo/README.md:19699-19715).
- `live`: localhost (`127.0.0.1:8000`) GPT-Live→managed-Responses→`ask_order_agent`→specialist `run()`; fictional orders A0042 (shipped, Sep 15) / A0043 (processing); checks `pnpm exec vitest run examples/live`, `pnpm -F live build-check` (examples/live/README.md:12721-12775). Specialist schema, verbatim (examples/live/agent.ts:12790-12803): `z.strictObject({ request: z.string().min(1).describe('A self-contained request including the order ID and latest corrections.') })`, `createOrderAgent(model = 'gpt-5.6-luna')`.
- `realtime-server-controlled`, `realtime-twilio(-sip)`, `realtime-next`, `realtime-react-native`: server-controlled WebRTC/SIP/Twilio bridges, Next.js voice pages, and Expo native transport with token server (`scripts/token-server.mjs`).
## Truncated sources (not guessed)
The chunk states 532 source files and truncates long bodies; claims above use only visible lines. Cut bodies (paths only): `examples/live/live.test.ts`, `examples/memory/hitl-session-scenario.ts`, `examples/realtime-react-native/src/ReactNativeWebRTCTransport.ts`, `examples/realtime-react-native/test/ReactNativeWebRTCTransport.test.ts`, `examples/realtime-server-controlled/test/apiServer.test.ts`, `examples/realtime-server-controlled/test/audioOnlyWebRtc.test.ts`, `examples/realtime-server-controlled/test/voiceSessionCoordinator.test.ts`, `examples/realtime-twilio/server.ts`, `examples/realtime-twilio-sip/server.test.ts`, `examples/tools/computer-use-hitl.ts`.
**Covers:** `examples/agent-patterns/`, `examples/basic/`, `examples/docs/`, `examples/customer-service/`, `examples/handoffs/`, `examples/research-bot/`, `examples/financial-research-agent/`, `examples/tools/`, `examples/mcp/`, `examples/memory/`, `examples/model-providers/`, `examples/connectors/`, `examples/standard-schema/`, `examples/sandbox/`, `examples/ai-sdk/`, `examples/ai-sdk-ui/`, `examples/nextjs/`, `examples/realtime-demo/`, `examples/realtime-next/`, `examples/realtime-react-native/`, `examples/realtime-server-controlled/`, `examples/realtime-twilio/`, `examples/realtime-twilio-sip/`, `examples/live/`
