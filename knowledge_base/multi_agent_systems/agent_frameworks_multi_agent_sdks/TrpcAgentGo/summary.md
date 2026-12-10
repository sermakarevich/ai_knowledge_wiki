# Technical Analysis: trpc-group/trpc-agent-go

**Repository:** https://github.com/trpc-group/trpc-agent-go
**Version analyzed:** unknown
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: building production agent systems that run inside Go services — concurrent request handling, context cancellation, deployable binaries, and integration with agent/tool/frontend protocols — without splitting the stack between Python agent logic and Go serving code.

How the repo addresses it: single Go-native framework covering LLM agents, type-safe graph workflows, tool calling, session/memory/artifact/knowledge state, reusable `SKILL.md` skills, Hermes-style self-evolution, eval sets with metrics, and OpenTelemetry observability (README.md:34-37). Runtime provides streaming runners, multi-agent orchestration (chain, parallel, cycle), rich tool ecosystem (function, MCP, web search, code execution, custom services), protocol integration (AG-UI, A2A, MCP), and cost control via automatic prompt caching (README.md:44-60).

Primary user: Go backend engineer shipping a conversational or workflow agent as part of a Go service, including customer-support bots, data-analysis assistants, DevOps automation, business-process automation with human-in-the-loop, and RAG knowledge agents (README.md:64-72).

## 2. High-Level Architecture

```
User / Frontend (AG-UI, OpenAI-compatible, A2A client)
  │ HTTP / SSE / A2A
  ▼
server/ ──► a2a / agui / openai / trpcagent / evaluation / promptiter
  │ runner.Run(ctx, userID, sessionID, message)
  ▼
runner/ ──► plugin.Manager ──► agent.Agent ──► model.Model ──► tool.Tool
  │               │                  │                │              │
  │               ▼                  ▼                ▼              ▼
  │          guardrail/         chain/parallel/   openai/anthropic  function/MCP/
  │          toolsearch/        cycle/graph/      gemini/ollama/    file/webfetch/
  │          identity           team/swarm        hunyuan/bedrock   codeexec/skill
  ▼
state / persistence ──► session.Service ──► memory.Service ──► artifact.Service ──► knowledge.VectorStore
  │                         │                      │                      │
  ▼                         ▼                      ▼                      ▼
graph.Checkpoint       inmemory/sqlite/       inmemory/s3/cos        chroma/milvus/qdrant/
(saver backends)       redis/postgres/        (versioned files)      pgvector/elasticsearch/
                       mongodb/mysql/                                sqlitevec/inmemory
                       clickhouse
```

Data-flow narrative (one user turn):

1. Ingress: a `server/` frontend converts the external protocol into `runner.Run(ctx, userID, sessionID, message)` (`runner/runner.go:6745`) and subscribes to the returned `<-chan *event.Event`. OpenAI serves `POST {basePath}/chat/completions` (`server/openai/server.go:36920`); tRPC-Agent serves `GET …/structure` + `POST …/runs` (`server/trpcagent/server.go:40059`); A2A batches via `eventTunnel` (`server/a2a/tunnel.go:13865`).
2. Runner setup: runner resolves the agent (`runner/agent_lookup.go:28`), applies one-shot `await_user_reply` routing (`runner/await_user_reply.go:121`), wraps best-of-N (`runner/candidate_selector.go:2044`) and Ralph Loop (`runner/ralph_loop.go:5489`), and chains runner + per-run plugins (`runner/plugin.go:5272`).
3. Agent execution: `agent.Agent.Run(ctx, invocation)` (`agent/agent.go:59`) runs with `agent.Invocation` (`agent/invocation.go:41`). `LLMAgent` (`agent/llmagent/llm_agent.go:52`) loops through `internal/flow` request/response processors, `planner.Planner` instruction shaping (`planner/planner.go:112720`), model calls (`model/model.go:49120`), and tool calls via `tool.CallableTool` (`tool/tool.go:17-20`). Graph/team agents dispatch to `graph.Executor` or member tools/handoffs.
4. Event streaming: every step emits `event.Event` (`event/event.go:98-175`) with `invocationId`, branch, state deltas, and extensions; servers translate events to SSE/A2A/OpenAI chunks. Runner persists via `session.Service.AppendEvent` and emits a terminal runner-completion event.
5. Post-turn learning: completed sessions are ingested (`session/ingestor.go:21-37`) and optionally enqueued to `evolution.Service` via `EnqueueLearningJob` (`evolution/service.go:77`), which reviews, gates, and publishes `SKILL.md` revisions asynchronously.

Persistent state lives outside the runner process: session events/state/summaries in `session.Service` backends (inmemory, sqlite, redis, postgres, mysql, mongodb, clickhouse, pgvector), memories in `memory.Service` backends (inmemory, chroma, mem0, SQL/vector stores), artifacts in `artifact.Service` (inmemory, s3, cos), knowledge embeddings in `knowledge/vectorstore` backends (chroma, milvus, qdrant, elasticsearch, sqlitevec, tcvector, clickhouse, pgvector), and graph checkpoints in `graph/checkpoint/{inmemory,redis,sqlite}` (`graph/checkpoint.go:26`).

## 3. The Agent — Core Abstraction

Representation: everything executable is an `agent.Agent`. Composition is by nesting agents (chain/parallel/cycle/graph/team) or wrapping an agent as a tool. Runtime context is `agent.Invocation`; inter-step communication is `event.Event`; durable conversational context is `session.Session` plus `memory.Service` and `knowledge.Knowledge`.

Named kinds/types with file:line:

- `agent.Agent` — `Run(ctx, invocation) (<-chan *event.Event, error)`, `Tools()`, `Info()`, `SubAgents()`, `FindSubAgent(name)` (`agent/agent.go:59`); `Info` carries `Name`, `Description`, `InputSchema`, `OutputSchema` (`agent/agent.go:22`).
- `agent.Invocation` — `Agent`, `AgentName`, `InvocationID`, `Session`, `SessionService`, `Message`, `RunOptions` (`agent/invocation.go:41`); state keys `__flush_session__`, `__graph_barrier__`, `__append_event__`, `__live_session__`, `__graph_stream_hub__` (`agent/invocation.go:60`).
- `LLMAgent struct` — `model`, `models`, `modelSelector`, `instruction`/`systemPrompt prompt.Text`, tools, sub-agents, planner/skill wiring (`agent/llmagent/llm_agent.go:52`).
- `ChainAgent` / `ParallelAgent` / `CycleAgent` / `GraphAgent` — sequential / merged-stream / loop-until-escalation / `*graph.Graph` via `*graph.Executor` (`agent/chainagent/chain_agent.go:34`, `agent/parallelagent/parallel_agent.go:34`, `agent/cycleagent/cycle_agent.go:33`, `agent/graphagent/graph_agent.go:47`).
- `A2AAgent` (+ `v1/` variant) — remote A2A endpoint with `ConvertToA2AMessage`, `ConvertToEvents`/`ConvertStreamingToEvents` (`agent/a2aagent/a2a_agent.go:74`, `agent/a2aagent/a2a_converter.go:797`, `agent/a2aagent/v1/a2a_agent.go:27`).
- `DifyAgent` (`ModeChatflow`/`ModeWorkflow`), `N8nAgent` (webhook), `WeKnoraAgent` (knowledge-base) (`agent/dify/dify_agent.go:40`, `agent/n8n/n8n_agent.go:40`, `agent/weknora/weknora_agent.go:32`).
- `team.Team` — itself an `agent.Agent` in `ModeCoordinator` or `ModeSwarm` (`team/team.go:13111-13300`).
- `tool.Tool` — `Declaration() *Declaration`; `CallableTool` adds `Call(ctx, jsonArgs)`; `StreamableTool` adds `StreamableCall` (`tool/tool.go:17-20`); `ToolSet` — `Tools(ctx)`, `Close()`, `Name()` (`tool/toolset.go:14-26`).
- `Knowledge` — `Search(ctx, req) (*SearchResult, error)` with `SearchRequest{Query, History, UserID, SessionID, MaxResults, MinScore, SearchFilter, SearchMode}` (`knowledge/knowledge.go:25`, `knowledge/knowledge.go:33`).
- `memory.Service` — `AddMemory`/`UpdateMemory`/`DeleteMemory`/`ClearMemories`/`ReadMemories`/`SearchMemories`/`Tools`/`EnqueueAutoMemoryJob`/`Close` over `Entry`/`Memory` with `KindFact`/`KindEpisode` (`memory/memory.go:16960`).
- `artifact.Service` — `SaveArtifact` (first revision `0`), `LoadArtifact(..., version *int)`, `ListArtifactKeys`, `DeleteArtifact`, `ListVersions`; backends `inmemory`, `s3`, `cos` (`artifact/service.go:10`, `artifact/artifact.go:15`, `artifact/inmemory/service.go:26`, `artifact/s3/service.go:34`, `artifact/cos/service.go:51`).
- `event.Event` — embeds `*model.Response`, adds `requestID`, `invocationId`, `parentInvocationId` + `ParentMetadata`, `branch`, `tag`, `stateDelta`, `extensions`, `run_outcome` (`event/event.go:61-96`, `event/event.go:98-175`).
- `graph.State` — `type State map[string]any` with `GetStateValue[T]` (`graph/state.go:25`); nodes `NodeFunc func(ctx, state State) (any, error)` routed by `ConditionalFunc`/`MultiConditionalFunc` between `Start = "__start__"` and `End = "__end__"` (`graph/graph.go:30`, `graph/graph.go:52`).
- `skill.Repository` — `Summaries()`, `Get(name)`, `Path(name)`; `NewFSRepository(roots ...string)` + `Refresh()` (`skill/repository.go:40-110`).

Key queries (verbatim snippet):

```go
type Agent interface {
	Run(ctx context.Context, invocation *Invocation) (<-chan *event.Event, error)
	Tools() []tool.Tool
	Info() Info
	SubAgents() []Agent
	FindSubAgent(name string) Agent
}
```

(`agent/agent.go:59`). Companion read paths: `FindSubAgent` for workflow routing, `SummariesForContext`/`GetForContext` for skills (`skill/context_repository.go:14-40`), `SearchMemories` for memory, `Knowledge.Search` for RAG, `GetEventWindow` for session slices (`session/clickhouse/window.go:4943-4954`).

## 4. LLM / External Service Integration

Providers: unified `model.Model` with adapters `model/openai`, `model/anthropic`, `model/gemini`, `model/ollama`, `model/hunyuan` (+ internal client), `model/bedrock`, `model/huggingface`; registration via `model/provider` names `openai|anthropic|gemini|ollama|hunyuan` built by `Model(providerName, modelName, opt...)` (`model/provider/provider.go:53810`). Contract is `GenerateContent(ctx, request) (<-chan *Response, error)` with dual-layer errors plus optional `GenerateContentIter` (`model/model.go:49120`).

Required vs optional calls: one LLM provider key is required to run any model-driven agent; everything else is optional per feature — vector-store/embedder endpoints for knowledge/memory-chromadb, MCP servers for `mcptool.New(serverConn)` (README.md:130-136), Dify/n8n/WeKnora endpoints for those agents, E2B/Jupyter/Docker for remote code execution, S3/COS credentials for artifact backends, Langfuse/OTLP endpoints for observability, web-search provider keys (duckduckgo/google/youcom/openviking/wikipedia/arxivsearch modules).

Env vars (tables grounded in wiki):

| Var | Purpose |
|---|---|
| `OPENAI_API_KEY` | LLM credential (README.md:291) |
| `OPENAI_BASE_URL` | Optional base-URL override (README.md:292) |
| `SKILLS_CACHE_DIR` | Override skills-archive cache location (README.md:181-183) |
| `SKILLS_ROOT` | Skills root resolution (`skill/repository.go`) |
| `COS_SECRETID` / `COS_SECRETKEY` | COS artifact credentials (`artifact/cos/service.go:51`) |
| `LANGFUSE_PUBLIC_KEY` / `LANGFUSE_SECRET_KEY` / `LANGFUSE_BASE_URL` (or `LANGFUSE_HOST`) | Langfuse connection (`telemetry/langfuse/config/config.go:579`) |
| `LANGFUSE_HOST` / `LANGFUSE_INSECURE` / `LANGFUSE_OBSERVATION_LEAF_VALUE_MAX_BYTES` | Exporter host/TLS/truncation (`telemetry/langfuse/config.go:764`) |
| `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` / `OTEL_EXPORTER_OTLP_ENDPOINT` / `OTEL_SERVICE_NAME` / `OTEL_RESOURCE_ATTRIBUTES` | OTel traces endpoint and resource (`telemetry/trace/trace.go:4247`) |
| `TELEGRAM_BOT_TOKEN` (as `${TELEGRAM_BOT_TOKEN}`) | Telegram channel token (openclaw/README.md:1582) |
| `OPENCLAW_CONFIG` | Config-file fallback for openclaw binary (openclaw/README.md:1352) |

Model resilience: `failover.New(opts...)` requires ≥1 candidate and falls back before the first non-error chunk; `hedge` races candidates (`model/failover/failover.go:38340`). Token budgeting via `RegisterModelContextWindow`/`LookupModelContextWindow` and input tailoring (`model/registry.go:54505`).

## 5. The Runner Turn — Main Pipeline

One user turn through `runner.Run`, step by step (every function with file:line):

1. `runner.Run(ctx, userID, sessionID, message, runOpts...) (<-chan *event.Event, error)` (`runner/runner.go:6745`) — entry; validates input, allocates `requestID`, opens the event channel.
2. `loadRegisteredAgent(ctx, agentName, ro)` (`runner/agent_lookup.go:28`) — instance map first, then `AgentFactory(ctx, ro)` fallback; errors `runner: agent factory: %w` on failure.
3. `applyAwaitUserReplyRoute(...)` (`runner/await_user_reply.go:121`) — gated on `awaitUserReplyRouting` enabled, `message.Role == user`, no explicit `ro.Agent` override; consumes the pending route and sets `ro.Agent`, else clears stale route with warning.
4. `combineRunPlugins(runnerPlugins, runPlugins)` (`runner/plugin.go:5272`) + `pluginManagerChain` (`runner/plugin.go:5279`) — chains `AgentCallbacks`/`ModelCallbacks`/`ToolCallbacks`, sequential `OnEvent`, joined `AfterRun`, last-wins `AfterToolMessages`; process-wide `RegisterGlobalAfterRunHook(name, hook)` (`runner/global_after_run.go:4630`) observes completion.
5. Candidate/Ralph wrapping: `CandidateSelector.Select(ctx, *CandidateSelectRequest) (int, error)` (`runner/candidate_selector.go:2044`) runs `attempts` isolated attempts then forwards only the winner (`runner/candidate_selector.go:2170`); `WithRalphLoop(cfg)` (`runner/ralph_loop.go:5547`) wraps agents in `ralphLoopAgent` iterating to `MaxIterations` until promise/command/verifiers pass (`runner/ralph_loop.go:5489`).
6. `agent.Agent.Run(ctx, invocation)` (`agent/agent.go:59`) — dispatches to LLMAgent flow (`internal/flow/flow.go:22` request/response processors), chain/parallel/cycle/graph sub-agents, team coordinator/swarm, or remote A2A/Dify/n8n agents.
7. `planner.Planner.BuildPlanningInstruction(ctx, invocation, llmRequest) string` (`planner/planner.go:112720`) — mutates `*model.Request` (react tags, builtin reasoning fields, a2ui JSONL discipline); after the model responds, `ProcessPlanningResponse(...) *model.Response` filters or nils.
8. `model.Model.GenerateContent(ctx, request) (<-chan *Response, error)` (`model/model.go:49120`) — streams `model.Response` choices (delta/content/tool-calls/usage); `ResponseError{Type, Message}` types `stream_error|api_error|flow_error|run_error|cancelled` (`model/response.go:55590`).
9. `tool.CallableTool.Call(ctx, jsonArgs) (any, error)` (`tool/tool.go:17-20`) — function/MCP/file/search/codeexec/skill tools execute; `CodeExecutor.ExecuteCode(ctx, CodeExecutionInput)` (`codeexecutor/codeexecutor.go:27`) handles model-generated code; gateway `Call(ctx, name, args)` (`codeexecutor/codeact/gateway.go:113`) enforces the allowlist.
10. Session persist + emit: `AppendEvent` on `session.Service`, `UpdateSessionState` for route cleanup (`runner/await_user_reply.go:218`), `EnqueueSummaryJob` for async summarization (`session/clickhouse/summary.go:3918-3954`); `Event.Clone() *Event` (`event/event.go:219-260`) and `WithTag` (`event/options.go:68-77`) shape fan-out; stream closes with a runner-completion event carrying `run_outcome` (`event/event.go:177-192`).
11. Async learn (off critical path): `EnqueueLearningJob(ctx, LearningJob{Session, Outcome, Scope})` (`evolution/service.go:77`) → reviewer → `SpecGate.Validate` (`evolution/gates.go:60`) → `SafetyGate.Scan` (`evolution/gates.go:69`) → `EffectivenessGate.Evaluate` (`evolution/gates.go:91`) → `HumanGate.ShouldHold` (`evolution/gates.go:104`) → `ApprovalService.Decide` (`evolution/approval_service.go:107`) → `Publisher.UpsertSkill` (`evolution/publisher.go:22-27`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `agent/agent.go` | ~90 | `Agent`/`Info`/`StopError` core contract |
| `agent/llmagent/llm_agent.go` | large | Model-driven agent struct and tool/planner/skill wiring |
| `runner/runner.go` | 4510 | `Runner`/`ManagedRunner`/`SteerableRunner`, options, turn loop |
| `event/event.go` | ~260 | Streaming event envelope, parent correlation, `Clone` |
| `model/model.go` | large | `Model` interface, `GenerateContent` streaming contract |
| `tool/tool.go` | ~84 | `Tool`/`CallableTool`/`Declaration`/`Schema` contracts |
| `graph/graph.go` + `graph/state_graph.go` | medium | Node/edge/conditional workflow definition |
| `graph/checkpoint.go` | medium | Checkpoint envelope, special channels, saver interface |
| `session/session.go` | medium | `Session`, state maps, hash, clone |
| `session/inmemory/service.go` | large | Reference session backend, TTL, summary worker |
| `memory/memory.go` | large | `memory.Service` contract, `Entry`/`Memory`, search options |
| `knowledge/knowledge.go` + `knowledge/default.go` | medium | `Knowledge.Search` facade and `BuiltinKnowledge` pipeline |
| `skill/repository.go` | ~260 | `SKILL.md` scan, dedupe, `FSRepository`, summaries |
| `evolution/service.go` + `evolution/gates.go` | large | Async review pipeline and Spec/Safety/Effectiveness/Human gates |
| `server/agui/agui.go` + `server/a2a/agent_card.go` | large | AG-UI SSE routes; A2A card + tunneling |
| `codeexecutor/codeexecutor.go` + `codeexecutor/sandbox/` | medium/large | `CodeExecutor` API; OS-isolation profiles and policies |
| `telemetry/trace/trace.go` + `telemetry/langfuse/exporter.go` | large | OTel startup; span-to-Langfuse transform and OTLP export |
| `evaluation/evaluation.go` + `evaluation/service/service.go` | large | `AgentEvaluator` entry; Inference/Evaluate two-phase service |
| `team/team.go` + `team/swarm.go` | large | Coordinator/swarm team-as-agent, handoff limits |
| `plugin/manager.go` + `plugin/toolsearch/plugin.go` | large | Runner plugin chain; deferred `tool_search` catalog |

Line counts marked "large" are truncated in the wiki chunk source; citations use the visible file:line anchors listed in sections 3–5.

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `go` (root module `trpc.group/trpc-go/trpc-agent-go`) | `1.21` (AGENTS.md; `ROOT_GO_VERSION: "1.21"`) | Minimum toolchain for root module and PR CI |
| `go` (`.resource` placeholder module) | `1.24.4` (`.resource/go.mod:1-6`) | Excludes binary assets from `go.sum` hashing; `DO NOT USE` |
| `go` (examples matrix) | `1.24.6` (`EXAMPLES_GO_VERSION` in `prc.yml:1-20`) | Toolchain used for sharded examples checks |
| LLM providers (OpenAI, DeepSeek, etc.) | API key required, no pinned version in wiki | Model calls; `OPENAI_API_KEY`, optional `OPENAI_BASE_URL` |
| Vector/document/object stores (chroma, milvus, qdrant, elasticsearch v7/v8/v9, clickhouse, postgres/pgvector, mysql, mongodb, redis, s3, tcvector, sqlite) | DSN/URL + credentials; ES `Version` selects v7/v8/v9 SDK | `knowledge`/`memory`/`session`/`storage` backends |
| MCP servers | Server connection string/transport | `mcptool.New(serverConn)` tool injection |
| E2B / Jupyter / Docker | Endpoint/token/image (`python:3.9-slim` default for container backend, `codeexecutor/container/container.go:73`) | Remote/container code execution |
| Langfuse / OTLP collector | `LANGFUSE_*` / `OTEL_*` endpoint + keys | Tracing export and eval observability |
| Telegram Bot API | Bot token via `${TELEGRAM_BOT_TOKEN}` | OpenClaw Telegram channel |
| `benchmark` git submodule | `trpc-group/trpc-agent-go-benchmark` (`.gitmodules`) | Agent-loop benchmark corpus (not a Go require) |

The wiki chunk does not expose the root `go.mod` require list with pinned versions; exact third-party Go module constraints were not visible, so no fabricated `vX.Y.Z` entries are included.

## 8. CLI / Usage Surface

Entry points:

- `examples/runner` — interactive streaming chat with calculator + time tools and multi-turn memory (README.md:301-305).
- `examples/evolution` — self-learning demo: `go run main.go -model gpt-4o-mini -rounds 5`, `go run main.go -clean` (`examples/evolution/README.md:1-30`).
- `openclaw/cmd/openclaw` — long-running gateway binary shipping `stdin` + `telegram` channels (`openclaw/cmd/openclaw/main.go:40721`).
- `server/*` constructors — embeddable HTTP surfaces: `server/agui.New(runner, opts...)` (`server/agui/agui.go:18593`), `server/openai.New(opts...)` (`server/openai/server.go:36828`), `server/trpcagent.New(opts...)` (`server/trpcagent/server.go:40024`), `server/evaluation.New(opts...)` (`server/evaluation/server.go:33449`).
- Benchmark/CI scripts — `.github/scripts/run-go-benchmarks.sh --suite … --mode …` and `go run ./.github/scripts/benchguard -input … -budgets …` (`.github/benchmarks/agentloop/README.md:27-55`).

Commands:

```bash
export OPENAI_API_KEY="your-api-key-here"
export OPENAI_BASE_URL="your-base-url-here"  # Optional
cd examples/runner
go run . -model="gpt-4o-mini" -streaming=true
```

Flags: `-model` selects the model; `-streaming=true` enables streaming (README.md:297). Suggested probe: `What's the current time? Then calculate 15 * 23 + 100` (README.md:307). Programmatic minimal run aggregates `runner.Run(ctx, "user-1", "session-1", model.NewUserMessage("Hello"))` with optional `agent.WithSpanAttributes` (README.md:147-158); eval runs `evaluation.New("app", runner, evaluation.WithNumRuns(3))` then `Evaluate(ctx, "math-basic")` (README.md:227-230).

Env-var and config tables:

| Env var | Default | Effect |
|---|---|---|
| `OPENAI_API_KEY` | — (required) | LLM credential |
| `OPENAI_BASE_URL` | provider default | Base-URL override |
| `SKILLS_CACHE_DIR` | OS temp/cache | Skills-archive cache location |
| `SKILLS_ROOT` | — | Skills root resolution |
| `LANGFUSE_PUBLIC_KEY`/`LANGFUSE_SECRET_KEY`/`LANGFUSE_HOST`/`LANGFUSE_BASE_URL` | — | Langfuse export identity |
| `OTEL_EXPORTER_OTLP_*` | `localhost:4317` gRPC / `4318` HTTP | OTel traces endpoint |
| `OPENCLAW_CONFIG` | — | OpenClaw YAML path fallback |
| `CHECK_FILE_SIZE_LIMIT_BYTES` | `1048576` | CI per-file size guard |

| Config surface | Keys | Notes |
|---|---|---|
| OpenClaw YAML (`-config` file, `${NAME}` placeholders fail fast, CLI flags override) | `channels[].type/config`, `tools.providers/toolsets`, `tools.enable_parallel_tools`, `tools.code_executor.type`, `session.backend`/`memory.backend`, `agent.type` (`llm` vs `claude-code`), `a2a.enabled/host` | Durations use Go syntax (`60s`); `host` needs non-root path (`/a2a`) |
| Runner options | `WithSessionService`, `WithMemoryService`, `WithArtifactService`, `WithEvolutionService`, `WithAgent/WithAgentFactory`, `WithPlugins`, `WithAwaitUserReplyRouting`, `WithCandidateSelector`, `WithRalphLoop` | `awaitUserReplyRouting` default false; Ralph default max 10 |
| Model options (per provider) | `WithAPIKey`, `WithBaseURL/WithHost`, `WithHeaders`, `WithChannelBufferSize`, `WithMaxInputTokens`, `WithContextWindow`, callbacks | Token tailoring per provider |

## 9. Extensibility Points

- New agent type: implement `agent.Agent` (`agent/agent.go:59`) — `Run`/`Tools`/`Info`/`SubAgents`/`FindSubAgent`; register via `runner.WithAgent(name, ag)` or `WithAgentFactory` (`runner/runner.go:6599`); lazy form via `NewLazyAgent(info, factory)` (`agent/lazy_agent.go:43`).
- New tool: wrap any function with `function.NewFunctionTool(fn, function.WithName(...), function.WithDescription(...))` (README.md:130-136) with options `WithLongRunning`, `WithSkipSummarization`, `WithConcurrencySafe`, `WithInputSchema/OutputSchema`, `WithResultFormatter` (`tool/function/function_tool.go:32-46`); MCP tools via `mcptool.New(serverConn)`; agent-as-tool via `tool/agent` `NewTool`/`NewDynamicTool`.
- Runner behavior: implement `plugin.Plugin` (`Name()`, `Register(*Registry)`) (`plugin/manager.go:30`) and attach with `plugin.WithPlugins(...)` (`plugin/options.go:15`); hooks available: `BeforeAgent/AfterAgent/BeforeModel/AfterModel/BeforeTool/AfterTool/AfterToolMessages/OnEvent/AfterRun` (`plugin/manager.go:60`).
- Planning strategy: implement `planner.Planner` (`BuildPlanningInstruction`, `ProcessPlanningResponse`) (`planner/planner.go:112720`); see `planner/react`, `planner/builtin`, `planner/a2ui` for tag-structured, native-thinking, and JSONL-protocol examples.
- Memory backend: implement `memory.Service` (`memory/memory.go:16960`); state keys `memory:last_extract_at`, `memory:mode` (`memory/memory.go:16828`); extraction via `extractor.MemoryExtractor` and `UpdatePolicy` (`memory/extractor/extractor.go:6787`).
- Session backend: implement `session.Service` (`CreateSession`/`GetSession`/`ListSessions`/`DeleteSession`/state/event/summary/window methods); hooks via `AppendEventHook`/`GetSessionHook` (`session/hook.go:26-38`); reference impl `session/inmemory/service.go`.
- Knowledge pipeline: swap `WithVectorStore`/`WithEmbedder`/`WithQueryEnhancer`/`WithReranker`/`WithRetriever` (`knowledge/default_options.go:1`); chunking via `Strategy{Chunk(doc)}` (`knowledge/chunking/chunking.go:34`); vector backends under `knowledge/vectorstore` + `storage/*`.
- Code execution: implement `CodeExecutor` (`ExecuteCode`, `CodeBlockDelimiter`) (`codeexecutor/codeexecutor.go:27`); workspace backends under `codeexecutor/{local,container,e2b,jupyter,sandbox}`; sandbox policy via `PermissionProfile` (`codeexecutor/sandbox/profile.go:76`).
- Skills: add `SKILL.md` folders under any `NewFSRepository` root or remote zip/tar URL root (`skill/url_root.go`); scope with `SkillScopeMode` (`skill/scope.go:24-60`); filter per-context with `NewFilteredRepository` (`skill/context_repository.go:14-40`).
- Teams: compose with `team.New(coordinator, members)` or `team.NewSwarm(name, entry, members)` (`team/team.go:13170-13240`); tune `SwarmConfig`/`WithCrossRequestTransfer`/`WithSwarmIndependentAgents` (`team/swarm.go:12815-12900`).
- Servers/channels: new `server/*` frontend wraps `runner.Runner`; new OpenClaw channel implements `Channel` (`ID()`, `Run(ctx)`) (`openclaw/channel/channel.go:40644`) and registers in `init()` via `openclaw/registry` (openclaw/EXTENDING.md:39).
- Evals/metrics: implement `Evaluator` (`Name`/`Description`/`Evaluate(actuals, expecteds, metric)`) (`evaluation/evaluator/evaluator.go:23-32`); metrics via `EvalMetric{metricName, evaluatorName, threshold, Criterion}` (`evaluation/metric/metric.go:19-27`).

## 10. Limitations and Gotchas

- **Chroma memory is cosine-only with strict auth/endpoint rules.** Records enforce cosine index and per-scope limits (`memory/chromadb/record.go:2585`); `baseURL` must be `http|https` without userinfo/query/fragment, remote credentials require HTTPS unless loopback, and `apiKey` vs `bearer` are mutually exclusive (`memory/chromadb/options.go:1930`).
- **`LocalRunner` is not a security boundary.** CodeAct docs state Python is not made safe by the package; the Go-side `Gateway` allowlist owns the capability boundary (`codeexecutor/codeact/doc.go:8`); untrusted guest code requires `SandboxRunner` with `PermissionProfile` (`codeexecutor/sandbox/profile.go:76`), not local execution.
- **Guardrail reviewers fail closed and cost extra runs.** Approval/prompt-injection/unsafe-intent plugins require a reviewer; nil reviewer, reviewer error, or nil decision blocks the tool/model call (`plugin/guardrail/approval/approval.go:35`, `plugin/guardrail/promptinjection/promptinjection.go:30`); the approval reviewer itself runs a sub-runner with structured output (`plugin/guardrail/approval/review/review.go:120`).
- **Session defaults silently bound history.** In-memory default `sessionEventLimit = 1000` and cleanup every 5 minutes (`session/inmemory/options.go:68-76`); ClickHouse uses five `ReplacingMergeTree` tables with native-TTL-first expiry and soft-delete-via-`deleted_at` merges (`session/clickhouse/init.go:388-464`) — long histories need explicit TTL/summary configuration.
- **Skill updates can be silently skipped on collision.** `FSRepository` dedupes after `EvalSymlinks`, skips unparseable summaries, falls back to folder name, keeps first occurrence on name collision, and requires `Refresh()` after install/delete/rename (README.md:185-188; `skill/repository.go:150-260`); URL roots additionally enforce extract-size caps and traversal checks (`skill/url_root.go`).
- **Best-of-N and tracing do not compose freely.** Candidate selection is bypassed for trace/checkpoint resumes and when `ExecutionTraceEnabled` (`runner/candidate_selector.go:2427`); only the winner's private-state updates persist and multi-session attempts error (`runner/candidate_selector.go:2365`).
- **Streaming allocation budgets are zero-tolerance.** `budgets.json` pins `0 B/op` / `0 allocs/op` for streaming-metrics paths and `benchguard` fails on missing benchmarks or over-budget samples (`.github/benchmarks/agentloop/budgets.json:1-28`, `.github/scripts/benchguard/main.go:227-248`) — unrelated allocations in hot paths break PR CI.
- **OpenClaw binary ships only two channels.** Default build imports only `stdin` and `telegram` plugins (`openclaw/cmd/openclaw/main.go:40721`); any other channel requires a custom binary importing the plugin; `claude-code` agent mode does not support `tools:` config (openclaw/INTEGRATIONS.md:876).

## 11. How It Compares to Alternatives

- **LangGraph (Python/JS):** the declared reference — README positions `GraphAgent` as functionally equivalent to LangGraph for Go (README.md:46-47). tRPC-Agent-Go trades LangGraph's Python ecosystem for Go concurrency, static binaries, and OTel-native serving; it lacks LangGraph's larger integration gallery.
- **CrewAI / AutoGen (Python multi-agent):** comparable chain/parallel/cycle and coordinator/swarm abstractions (`team/team.go:13111-13300`), but tRPC-Agent-Go adds graph checkpoints with time travel (`graph/time_travel.go:37`), versioned artifacts, and Hermes-style skill self-evolution (`evolution/service.go:25`) instead of focusing on role-play delegation.
- **MCP hosts / Claude Code runtimes:** tRPC-Agent-Go consumes MCP as a tool source (`mcptool.New`) and drives Claude/Codex CLIs as agents (`agent/claudecode/claude_agent.go:30`, `agent/codex/codex_agent.go:30`), whereas pure MCP/CLI harnesses stop at tool invocation without runner/session/eval/observability scaffolding.
- **LlamaIndex / Haystack (RAG-first):** overlapping RAG surface (sources → chunking → embeddings → vector/graph stores → retriever → tools in `knowledge/`), but tRPC-Agent-Go embeds RAG inside a full agent runtime (planner, tools, memory, skills, guardrails, A2A/AG-UI servers) rather than treating retrieval as the product.

Positioning sentence: tRPC-Agent-Go is the Go-services choice when agents must ship as observable, protocol-integrated binaries with durable state and self-improving skills, not as Python notebooks or single-protocol demos.

## Appendix: Selected Code Snippets

1. Agent contract (`agent/agent.go:59`):

```go
type Agent interface {
	Run(ctx context.Context, invocation *Invocation) (<-chan *event.Event, error)
	Tools() []tool.Tool
	Info() Info
	SubAgents() []Agent
	FindSubAgent(name string) Agent
}
```

2. Runner interfaces (`runner/runner.go:6745-6778`):

```go
type Runner interface {
	Run(
		ctx context.Context,
		userID string,
		sessionID string,
		message model.Message,
		runOpts ...agent.RunOption,
	) (<-chan *event.Event, error)
	Close() error
}
type ManagedRunner interface {
	Runner
	Cancel(requestID string) bool
	RunStatus(requestID string) (RunStatus, bool)
}
type SteerableRunner interface {
	ManagedRunner
	EnqueueUserMessage(requestID string, message model.Message) error
}
```

3. Planner contract (`planner/planner.go:112720`):

```go
type Planner interface {
	BuildPlanningInstruction(
		ctx context.Context,
		invocation *agent.Invocation,
		llmRequest *model.Request,
	) string
	ProcessPlanningResponse(
		ctx context.Context,
		invocation *agent.Invocation,
		response *model.Response,
	) *model.Response
}
```

4. Quality-gate order (`evolution/gates.go:60-104`):

```go
type SpecGate interface {
	Validate(ctx context.Context, c *Revision, existing []ExistingSkill) (*SpecReport, error)
}
type SafetyGate interface {
	Scan(ctx context.Context, c *Revision) (*SafetyReport, error)
}
type EffectivenessGate interface {
	Evaluate(ctx context.Context, rev *Revision, outcome *Outcome) (*EffectivenessReport, error)
}
type HumanGate interface {
	ShouldHold(ctx context.Context, rev *Revision, outcome *Outcome) (bool, error)
}
```
