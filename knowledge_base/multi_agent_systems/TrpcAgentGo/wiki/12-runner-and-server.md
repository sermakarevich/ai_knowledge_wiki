[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Runner and Server
**In one sentence:** The `runner/` package executes agents turn-by-turn as a streaming event loop with session, plugin, and selection wrappers, while `server/` exposes that execution over HTTP through A2A, AG-UI, OpenAI-compatible, tRPC-Agent, evaluation, and prompt-iteration frontends.
## Key points
- `runner.Runner` streams one user turn as `<-chan *event.Event` via `Run(ctx, userID, sessionID, message, runOpts ...agent.RunOption)`, with `ManagedRunner` adding `Cancel`/`RunStatus` and `SteerableRunner` adding `EnqueueUserMessage` (`runner/runner.go:6745`, `runner/runner.go:6760`, `runner/runner.go:6778`).
- Next-turn routing can resume the sub-agent recorded by `agent.MarkAwaitingUserReply`: `applyAwaitUserReplyRoute` consumes the pending route once and sets `ro.Agent`, and is disabled unless `WithAwaitUserReplyRouting(true)` (`runner/await_user_reply.go:121`, `runner/await_user_reply.go:128`, `runner/runner.go:6697`).
- Best-of-N wraps the agent with `candidateSelectorAgent`, runs `attempts` isolated attempts (sequential or `errgroup`-parallel), then forwards only the `CandidateSelector.Select` winner (`runner/candidate_selector.go:2044`, `runner/candidate_selector.go:2170`, `runner/candidate_selector.go:2241`).
- Ralph Loop (`WithRalphLoop`) wraps agents so a turn iterates up to `MaxIterations` until `CompletionPromise` (`<promise>…</promise>`), `VerifyCommand` exit 0, and all `Verifier.Verify` pass (`runner/ralph_loop.go:5489`, `runner/ralph_loop.go:5547`, `runner/ralph_loop.go:5476`).
- Runner-scoped plugins chain via `combineRunPlugins`/`pluginManagerChain` across agent, model, tool, `OnEvent`, `AfterRun`, and `AfterToolMessages` hooks, plus process-wide `RegisterGlobalAfterRunHook(name, hook)` observers that run after per-run hooks (`runner/plugin.go:5272`, `runner/plugin.go:5358`, `runner/global_after_run.go:4630`).
- `runner/trpcagent` is a remote `runner.Runner` client: `New(appName, WithTarget(...))` POSTs to `{target}/trpc-agent/v1/apps/{app}/runs` and validates that every response event carries the request ID and ends with runner completion (`runner/trpcagent/runner.go:10502`, `runner/trpcagent/runner.go:10636`, `runner/trpcagent/runner.go:10683`).
- Each server frontend owns its HTTP surface: OpenAI serves `POST {basePath}/chat/completions` with SSE streaming, tRPC-Agent serves `GET …/structure` + `POST …/runs`, evaluation serves sets/metrics/runs/results collections, and promptiter serves structure/sync-runs/async-runs (`server/openai/server.go:36920`, `server/trpcagent/server.go:40059`, `server/evaluation/server.go:33529`, `server/promptiter/handler.go:37967`).
- A2A serves an `AgentCard` (`NewAgentCard(name, description, host, streaming, ...)`) plus batched event tunneling (`defaultBatchSize = 5`, `defaultFlushInterval = 200ms`), and AG-UI (`server/agui`) wraps a `runner.Runner` behind chat/cancel/messages-snapshot SSE routes (`server/a2a/agent_card.go:11196`, `server/a2a/tunnel.go:13865`, `server/agui/agui.go:18593`).
---
## Runner core (`runner/runner.go`)
`runner/runner.go:6521` declares `// Package runner provides the core runner functionality.`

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
```
(`runner/runner.go:6745`)

```go
type ManagedRunner interface {
	Runner
	Cancel(requestID string) bool
	RunStatus(requestID string) (RunStatus, bool)
}
```
(`runner/runner.go:6760`)

```go
type SteerableRunner interface {
	ManagedRunner
	EnqueueUserMessage(requestID string, message model.Message) error
}
```
(`runner/runner.go:6778`)

The concrete `runner` struct holds the registries and services (`runner/runner.go:6841`):
```go
type runner struct {
	appName                            string
	defaultAgentName                   string
	agents                             map[string]agent.Agent
	agentFactories                     map[string]AgentFactory
	sessionService                     session.Service
	memoryService                      memory.Service
	ingestor                           session.Ingestor
	artifactService                    artifact.Service
	evolutionService                   evolution.Service
	pluginManager                      agent.PluginManager
	ralphLoop                          *RalphLoopConfig
	candidateSelector                  CandidateSelector
	candidateSelectOptions             candidateSelectOptions
	awaitUserReplyRouting              bool
	executionTraceEnabledDefault       bool
	persistInterruptedAssistantDefault bool
	// ...
}
```

Key `Option` constructors (`runner/runner.go:6599`–`runner/runner.go:6742`):

| Option | Parameter names | Effect |
|---|---|---|
| `WithSessionService(service session.Service)` | `service` | session backend for turns |
| `WithMemoryService(service memory.Service)` | `service` | memory reader/service |
| `WithSessionIngestor(ingestor session.Ingestor)` | `ingestor` | completed-transcript ingestion |
| `WithArtifactService(service artifact.Service)` | `service` | artifact backend |
| `WithEvolutionService(service evolution.Service)` | `service` | skill-extraction review of completed sessions |
| `WithAgent(name string, ag agent.Agent)` | `name, ag` | name-based agent registry (`opts.agents[name] = ag`) |
| `WithAgentFactory(name string, factory AgentFactory)` | `name, factory` | lazy per-run agent construction fallback |
| `WithPlugins(plugins ...plugin.Plugin)` | `plugins` | runner-scoped plugins |
| `WithAwaitUserReplyRouting(enabled bool)` | `enabled`, default `false` | one-shot next-turn routing |
| `WithExecutionTraceEnabled(enabled bool)` | `enabled`, default `false` | default execution tracing |
| `WithPersistInterruptedAssistant(enabled bool)` | `enabled`, default `false` | persist cancelled partial assistant text |
| `WithCandidateSelector(selector, opts ...)` | `selector, opts` | best-of-N selection (bypassed for trace/checkpoint resumes) |
| `WithRalphLoop(cfg RalphLoopConfig)` | `cfg` | outer-loop re-iteration until verifiable stop |

`AgentFactory` enables request-scoped construction (`runner/runner.go:6606`):
```go
type AgentFactory func(ctx context.Context, ro agent.RunOptions) (agent.Agent, error)
```

Run-control sentinels (`runner/runner.go:6581`):
```go
ErrRunNotFound = errors.New("runner: request id not running")
ErrQueuedUserMessageUnsupported = errors.New("runner: queued user messages unsupported")
ErrInvalidQueuedUserMessage = errors.New("runner: queued message must be a non-empty user message")
```

## Agent lookup and await-user-reply routing (`runner/agent_lookup.go`, `runner/await_user_reply.go`)
`loadRegisteredAgent` checks the instance map first, then the factory map (`runner/agent_lookup.go:28`):
```go
func (r *runner) loadRegisteredAgent(
	ctx context.Context,
	agentName string,
	ro agent.RunOptions,
) (agent.Agent, bool, error)
```
It returns `factory(ctx, ro)` output or errors `runner: agent factory: %w` / `runner: agent factory returned nil` (`runner/agent_lookup.go:36`).

`resolveAwaitUserReplyRoute` splits `route.LookupPath` on `agent.BranchDelimiter`, loads the root agent, then walks `FindSubAgent(segment)` for the rest (`runner/agent_lookup.go:51`):
```go
segments := splitAgentPath(route.LookupPath)
```
`splitAgentPath` trims whitespace and drops empty segments (`runner/agent_lookup.go:83`).

`applyAwaitUserReplyRoute` gates on three conditions before routing (`runner/await_user_reply.go:121`):
```go
if r == nil || !r.awaitUserReplyRouting { return ro, "", "", nil }
if message.Role != model.RoleUser { return ro, "", "", nil }
if ro.Agent != nil || ro.AgentByName != "" { /* clear overridden route */ }
```
On a stale/missing route it clears session state and falls back with a warning (`runner: ignore stale await_user_reply route for path %q`) (`runner/await_user_reply.go:166`). On success it consumes the route (`clearAwaitUserReplyRoute`) and sets `ro.Agent = selected` (`runner/await_user_reply.go:179`).

State cleanup writes `agent.ClearAwaitUserReplyRouteState()` through `sessionService.UpdateSessionState` (`runner/await_user_reply.go:218`).

## Candidate selection (`runner/candidate_selector*.go`, `runner/bestofn/`)
Core interface and request shape (`runner/candidate_selector.go:2044`):
```go
type CandidateSelector interface {
	Select(ctx context.Context, req *CandidateSelectRequest) (int, error)
}
type CandidateSelectRequest struct {
	AppName   string
	UserID    string
	SessionID string
	Message   model.Message
	Attempts  []*CandidateAttempt
}
type CandidateAttempt struct {
	Index int
	InvocationID string
	Events []*event.Event
	FinalResponse *model.Response
}
```

Low-level knobs (`runner/candidate_selector.go:2085`):
```go
WithCandidateAttempts(attempts int)             // <=1 disables selection
WithCandidateAttemptParallelEnabled(enabled bool)
WithCandidateAttemptParallelism(parallelism int) // <=0 uses runtime.GOMAXPROCS
```
`defaultCandidateAttempts = 2` (`runner/candidate_selector.go:2038`). Bypass reasons include disabled selector, `ExecutionTraceEnabled`, and graph-checkpoint resume (`runner/candidate_selector.go:2427`). Only the winner's private-state updates persist; spanning multiple sessions errors (`runner/candidate_selector.go:2365`).

`runner/bestofn` is the evaluation-backed selector (`runner/bestofn/options.go:1796`: `// Package bestofn provides evaluation-backed runner options for best-of-N candidate selection.`). Modes (`runner/bestofn/options.go:1813`):
```go
SelectionModePointwise SelectionMode = "pointwise" // score each candidate, pick best
SelectionModePairwise  SelectionMode = "pairwise"  // most pairwise wins; prefer score > 0.5
```
`NewRunnerOption(opts ...Option) (runner.Option, error)` builds the selector and returns `runner.WithCandidateSelector(...)` with attempts/parallelism (`runner/bestofn/options.go:1842`).

| `bestofn` Option | Sets |
|---|---|
| `WithAttempts(attempts int)` | `attempts` (`<1` invalid) |
| `WithAttemptParallelEnabled(enabled bool)` | `parallelAttempts` |
| `WithAttemptParallelism(parallelism int)` | `attemptParallelism` (`<=0` → `GOMAXPROCS`) |
| `WithEvalMetrics(metrics ...*metric.EvalMetric)` | `metrics` (required non-empty) |
| `WithSelectionMode(mode SelectionMode)` | `selectionMode` (pointwise default) |
| `WithContextMessages(messages ...*model.Message)` | `contextMessages` per eval case |
| `WithEvalSetManager(manager evalset.Manager)` | eval-set manager (nil → in-memory) |
| `WithJudgeRunner(r runner.Runner)` | LLM-judge runner |
| `WithJudgeRunnerNumSamples(n int)` | judge samples (`>0`, requires judge runner + LLM-judge metric) |
| `WithRegistry / WithMetricRegistry` | evaluator/metric registries |
| `WithRequirePassingCandidate(enabled bool)` | winner must pass (pointwise only) |

## Ralph Loop (`runner/ralph_loop.go`)
`RalphLoopConfig` is the outer-loop stop-condition bundle (`runner/ralph_loop.go:5489`):
```go
type RalphLoopConfig struct {
	MaxIterations int              // <=0 → safe default (defaultRalphMaxIterations = 10)
	CompletionPromise string       // stop only if output contains <promise>…</promise>
	PromiseTagOpen    string       // default "<promise>"
	PromiseTagClose   string       // default "</promise>"
	VerifyCommand string           // stop only if exits 0 (bash -lc)
	VerifyWorkDir string
	VerifyTimeout time.Duration
	VerifyEnv     map[string]string
	VerifyRunner  RalphLoopCommandRunner
	Verifiers []Verifier            // all must pass
}
```
Defaults: `defaultRalphMaxIterations = 10`, `defaultRalphEventBuffer = 256`, `ralphVerifyShell = "bash"`, `ralphVerifyFlag = "-lc"` (`runner/ralph_loop.go:5451`).

```go
type Verifier interface {
	Verify(ctx context.Context, invocation *agent.Invocation, lastEvent *event.Event) (VerifyResult, error)
}
type VerifyResult struct {
	Passed bool
	Feedback string // human-readable failure message for next iteration
}
```
(`runner/ralph_loop.go:5467`, `runner/ralph_loop.go:5476`)

`WithRalphLoop(cfg RalphLoopConfig) Option` stores a copy on `Options.ralphLoop` and wraps every registered agent with `ralphLoopAgent` (`runner/ralph_loop.go:5547`, `runner/ralph_loop.go:5561`). Missing all stop signals errors: `ralph loop: missing completion promise, verify command, and verifiers` (`runner/ralph_loop.go:5463`); exceeding budget emits `ralph loop: max iterations (%d) reached` (`runner/ralph_loop.go:5703`).

## Plugins, global hooks, diagnostics (`runner/plugin.go`, `runner/global_after_run.go`, `runner/diagnostics.go`)
`combineRunPlugins(runnerPlugins, runPlugins)` chains runner + per-run managers, filtering nils (`runner/plugin.go:5272`, `runner/plugin.go:5256`). `pluginManagerChain` fans out `AgentCallbacks`, `ModelCallbacks`, `ToolCallbacks`, sequential `OnEvent`, joined `AfterRun` errors, and last-wins `AfterToolMessages` (`runner/plugin.go:5279`–`runner/plugin.go:5407`).

Process-wide observers (`runner/global_after_run.go:4630`):
```go
func RegisterGlobalAfterRunHook(name string, hook plugin.AfterRunHook) error
```
Rules: non-empty unique `name`, non-nil `hook`; permanent for process lifetime; each hook gets its own completion-event snapshot; detached context carries the root `invoke_agent` span when captured; errors/panics are logged and do not change output (`runner/global_after_run.go:4609`).

Latency spans are named `runner.run`, `runner.session.get_or_create`, `runner.await_user_reply.route`, `runner.agent.select`, `runner.event_loop`, `runner.event.process`, `runner.flush`, `runner.completion.emit`, etc., gated by `RunOptions.LatencyDiagnosticsEnabled && !DisableTracing` (`runner/diagnostics.go:3976`, `runner/diagnostics.go:4006`).

## Remote runner client (`runner/trpcagent/`)
`New(appName string, opts ...Option)` requires non-empty app name and `target` (`runner/trpcagent/runner.go:10502`). Options (`runner/trpcagent/options.go:10390`): `WithTarget(target)`, `WithBasePath(basePath)` (default `/trpc-agent/v1/apps`), `WithHTTPClientOptions(...)`, `WithHeader(key, value)` (`runner/trpcagent/options.go:10401`, `runner/trpcagent/runner.go:10485`).

- `Run` POSTs to `url.JoinPath(target, basePath, appName, "runs")` (overridable per-run via `options.AppName`), then validates events and replays them on a buffered channel (`runner/trpcagent/runner.go:10636`, `runner/trpcagent/runner.go:10519`).
- `Describe` GETs `…/{app}/structure` into `*astructure.Snapshot` (`runner/trpcagent/runner.go:10548`, `runner/trpcagent/runner.go:10644`).
- Validation: non-empty events, every `RequestID` matches, last event `IsRunnerCompletion()` (`runner/trpcagent/runner.go:10683`).
- HTTP plumbing: `HTTPClient` interface with `Do`, `DefaultNewHTTPClient`, `WithHTTPClientName/Transport` (`runner/trpcagent/http_client.go:10226`).

## A2A server (`server/a2a/`, `server/a2a/v1/`)
`NewAgentCard(name, description, host, streaming, opts ...AgentCardOption)` requires `name` and `host`, normalizes the URL, sets `text` in/out modes, streaming capability, and the `trpc a2a version` extension (`server/a2a/agent_card.go:11196`). `WithCardTools(tools ...tool.Tool)` advertises each tool declaration as a `"tool"`-tagged skill after a `"default"` agent skill (`server/a2a/agent_card.go:11182`). `NewAgentCardHandler(getter)` serves GET snapshots as `application/json; charset=utf-8` with CORS (`server/a2a/agent_card.go:11284`).

`EncodeStateDeltaMetadata` / `DecodeStateDeltaMetadata` delegate to `internal/a2a` (`server/a2a/state_delta.go:13798`).

`eventTunnel` batches agent events (`defaultBatchSize = 5`, `defaultFlushInterval = 200ms`) from a `produce` goroutine into `consume` batches, flushing on size, ticker, cancel, and producer close (`server/a2a/tunnel.go:13865`, `server/a2a/tunnel.go:13909`).

Auth/identity helpers in `server_option.go` include `serverUserIDHeader = "X-User-ID"`, `UserIDFromContext` / `NewContextWithUserID`, `ProcessorBuilder`, `ProcessMessageHook`, `TaskManagerBuilder`, `ResponseRewriter` (`RewriteUnary`/`RewriteStreaming`), and `EventToA2APartMapper` (`server/a2a/server_option.go:12986`–`server/a2a/server_option.go:13075`).

## AG-UI server (`server/agui/`)
`New(runner runner.Runner, opt ...Option)` rejects nil runners, joins `basePath` + `path` via `url.JoinPath`, and exposes `Handler()`, `Path()`, `BasePath()` (`server/agui/agui.go:18593`, `server/agui/agui.go:18689`). Defaults: `basePath "/"`, `path "/"`, service factory `sse.New`, cancel path `/cancel` (disabled), snapshot path `/history` (disabled) (`server/agui/options.go:22658`).

Selected options (all `Option func(*options)`):

| Option | Default / effect |
|---|---|
| `WithBasePath / WithPath / WithCancelPath / WithMessagesSnapshotPath` | `/`, `/`, `/cancel`, `/history` |
| `WithCancelEnabled / WithMessagesSnapshotEnabled` | both default `false` |
| `WithCancelOnContextDoneEnabled / WithDistributedCancelEnabled / WithDistributedCancelPollInterval` | forwarded to `aguirunner.Option` |
| `WithServiceFactory / WithRunnerFactory / WithAGUIRunnerOptions / WithRunHook` | `sse.New` / `aguirunner.New` defaults; nil factory errors |
| `WithTimeout / WithFlushInterval / WithPostRunFinalizationTimeout / WithTrackPersistenceTimeout / WithHeartbeatInterval` | run/SSE timing |
| `WithAppName / WithAppNameResolver / WithSessionService` | snapshot/cancel prerequisites (snapshot requires app name + `TrackService`) |

## OpenAI-compatible server (`server/openai/`)
`New(opts ...Option)` requires `agent` or `runner`, defaults the session service to in-memory, joins `basePath` + `path`, and builds a `converter` (`server/openai/server.go:36828`). Defaults: `basePath "/v1"`, `path "/chat/completions"`, `modelName "gpt-3.5-turbo"`, `appName "openai-server"` (`server/openai/server.go:36786`).

- Routes: `mux.HandleFunc(s.path, …)` plus `s.path+"/"`; only POST serves completions, OPTIONS answers CORS (`server/openai/server.go:36907`, `server/openai/server.go:36921`).
- `openAIRequest` carries `model`, `messages`, `temperature`, `max_tokens`, `stream`, `tools`, `tool_choice`, `top_p`, `stop`, penalties, `user` (`server/openai/converter.go:34297`); `Content` is `any` (string or multimodal `[]contentPart`) (`server/openai/converter.go:34319`).
- Flow: `convertRequest` → `runInputFromMessages` → `buildRunOptions` → `runner.Run(ctx, userID, sessionID, inputMessage, …)`; session from `X-Session-ID` header or UUID, user from `req.User` or `"default"` (`server/openai/server.go:36964`, `server/openai/server.go:37091`).
- Non-streaming aggregates events via `aggregateStreamingEvents`; streaming writes `text/event-stream` SSE (`data: ` + `[DONE]`) with `convertToChunk`, skipping empty deltas (`server/openai/server.go:37042`, `server/openai/server.go:37127`, `server/openai/converter.go:34573`).

## Evaluation server (`server/evaluation/`)
`New(opts ...Option)` requires `appName` and `agentEvaluator`, joins collection paths under the base path, and registers only the collections whose managers exist (runs always) plus `RouteRegistrar` extras (`server/evaluation/server.go:33449`, `server/evaluation/server.go:33529`).

| Endpoint family | Handler | Notes |
|---|---|---|
| sets `…/sets`, `…/sets/{setId}` | `handleSets/handleSetByID` | registered only if `evalSetManager != nil` |
| metrics `…/metrics`, `…/metrics/{metricName}` | `handleMetrics/handleMetricByName` | only if `metricManager != nil` |
| runs `…/runs` | `handleRuns/handleCreateRun` | POST validates `setId` non-empty, optional `numRuns > 0`, returns `201` with `EvaluationResult` |
| results `…/results`, `…/results/{resultId}` | `handleResults/handleResultByID` | only if `evalResultManager != nil` |

`runEvaluation` maps `NumRuns` to `coreevaluation.WithNumRuns` (`server/evaluation/runs.go:33353`). `RouteRegistrar.RegisterRoutes(mux, server)` allows extra routes (`server/evaluation/routes.go:33295`).

## Prompt-iteration server (`server/promptiter/`)
Base defaults: `/promptiter/v1/apps`, `/structure`, `/runs`, `/async-runs` with `engine.Engine` + `manager` options (`server/promptiter/options.go:38338`). Handlers: `GET structure` → `engine.Describe`; `POST runs` → `engine.Run`; `POST async-runs` → `manager.Start` with `Location: asyncRunsPath/{id}` + `201`; `GET async-runs/{id}` and `POST async-runs/{id}/cancel` (`server/promptiter/handler.go:37967`, `server/promptiter/handler.go:37988`, `server/promptiter/handler.go:38013`, `server/promptiter/handler.go:38039`). Run validation requires non-empty train/validation sets, `MaxRounds > 0`, non-empty `TargetSurfaceIDs`, non-negative parallelisms (`server/promptiter/handler.go:38242`).

## Native tRPC-Agent server (`server/trpcagent/`)
`New(opts ...Option)` requires `appName`, routes `GET {base}/.../{app}/structure` only when an agent is set and `POST …/runs` only when a runner is set (`server/trpcagent/server.go:40024`, `server/trpcagent/server.go:40059`; default base `/trpc-agent/v1/apps` at `server/trpcagent/server.go:40003`).

- `handleRuns` validates `session.userId/sessionId`, `input.role == user` with payload, compiles `profilecompiler.CompileRunOptions`, forces `RequestID`/`RuntimeState`/`AppName`, and always returns `200` with either collected events or a terminal error+completion pair (`server/trpcagent/server.go:40104`, `server/trpcagent/server.go:40180`).
- `collectRunResponse` checks per-event `RequestID`, merges deltas via `messageCollector` (keyed by invocation/branch/response/trigger streams), copies `ExecutionTrace`, and errors if the stream closes without runner completion (`server/trpcagent/server.go:40202`; collector at `server/trpcagent/messages.go:39257`).

## Truncation notice
Many chunk entries were marked truncated, so per-page detail is limited to the excerpts actually present: `runner/await_user_reply_test.go`, `runner/bestofn/evaluation.go`, `runner/bestofn/evaluation_test.go`, `runner/candidate_selector.go` (tail), `runner/diagnostics.go` is complete but `runner/runner.go` (4510 lines), `runner/ralph_loop.go` (tail), `server/a2a/server.go`, `server/a2a/server_option.go`, `server/a2a/converter.go`, `server/a2a/v1/server.go`, `server/agui/runner/*`, `server/agui/translator/*`, `server/agui/internal/reduce/*`, `server/openai/server.go` (tail), and most `*_test.go` / `go.sum` bodies were cut instead of guessed.

**Covers:** `runner/agent_lookup.go`, `runner/await_user_reply.go`, `runner/bestofn/options.go`, `runner/candidate_selector.go`, `runner/candidate_selector_effect.go`, `runner/diagnostics.go`, `runner/global_after_run.go`, `runner/plugin.go`, `runner/ralph_loop.go`, `runner/runner.go`, `runner/trpcagent/http_client.go`, `runner/trpcagent/options.go`, `runner/trpcagent/runner.go`, `server/a2a/agent_card.go`, `server/a2a/state_delta.go`, `server/a2a/tunnel.go`, `server/a2a/server_option.go`, `server/agui/agui.go`, `server/agui/options.go`, `server/openai/converter.go`, `server/openai/options.go`, `server/openai/server.go`, `server/evaluation/routes.go`, `server/evaluation/runs.go`, `server/evaluation/server.go`, `server/promptiter/handler.go`, `server/promptiter/options.go`, `server/trpcagent/messages.go`, `server/trpcagent/server.go`
