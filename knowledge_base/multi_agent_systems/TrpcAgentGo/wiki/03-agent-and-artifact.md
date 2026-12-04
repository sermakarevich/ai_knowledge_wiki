> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Agent and Artifact
**In one sentence:** `agent/` defines the `Agent` runtime contract plus LLM, sequential, parallel, loop, graph, remote-service and CLI agents, and `artifact/` defines versioned binary-data storage behind a session-scoped `Service` interface.
## Key points
- `agent.Agent` requires `Run(ctx, invocation) (<-chan *event.Event, error)`, `Tools()`, `Info()`, `SubAgents()` and `FindSubAgent(name)` (`agent/agent.go:59`).
- `agent.Invocation` carries `Agent`, `AgentName`, `InvocationID`, `Session *session.Session`, `SessionService`, `Message model.Message` and `RunOptions` (`agent/invocation.go:41`).
- `LLMAgent` is the model-driven agent holding `model`, `models map[string]model.Model`, `modelSelector`, `instruction`/`systemPrompt prompt.Text` plus tools, sub-agents and planner/skill wiring (`agent/llmagent/llm_agent.go:52`).
- `ChainAgent` runs sub-agents sequentially passing events through, `ParallelAgent` runs them simultaneously and merges streams, `CycleAgent` loops until escalation or `maxIterations`, and `GraphAgent` executes a `*graph.Graph` via `*graph.Executor` (`agent/chainagent/chain_agent.go:34`, `agent/parallelagent/parallel_agent.go:34`, `agent/cycleagent/cycle_agent.go:33`, `agent/graphagent/graph_agent.go:47`).
- `A2AAgent` adapts a remote A2A endpoint discovered from an Agent Card, with `ConvertToA2AMessage` for requests and `ConvertToEvents`/`ConvertStreamingToEvents` for responses, plus a `v1/` variant for A2A Protocol v1.0 (`agent/a2aagent/a2a_agent.go:74`, `agent/a2aagent/a2a_converter.go:797`, `agent/a2aagent/v1/a2a_agent.go:27`).
- `DifyAgent` (chatflow/workflow `DifyMode`), `N8nAgent` (webhook) and `WeKnoraAgent` (knowledge-base service) wrap external services with request/response converters and streaming buffers (`agent/dify/dify_agent.go:40`, `agent/n8n/n8n_agent.go:40`, `agent/weknora/weknora_agent.go:32`).
- `artifact.Service` stores versioned files by `(SessionInfo, filename)` with `SaveArtifact` returning revision `0` first, `LoadArtifact(..., version *int)`, `ListArtifactKeys`, `DeleteArtifact` and `ListVersions`; backends are `inmemory`, `s3` and `cos` (`artifact/service.go:10`, `artifact/artifact.go:15`, `artifact/inmemory/service.go:26`, `artifact/s3/service.go:34`, `artifact/cos/service.go:51`).
- Cross-cutting helpers are `agent.Callbacks` before/after hooks, `StreamHub` ephemeral in-graph streams, `NewLazyAgent(info, factory)` deferred construction, `agent/taskrun` background-run control plane, and `agent/structure` static export snapshots (`agent/callbacks.go:34`, `agent/stream_hub.go:38`, `agent/lazy_agent.go:43`, `agent/taskrun/types.go:17`, `agent/structure/structure.go:16`).
---
## Core contract: `agent.Agent` and `agent.Info`
```go
type Agent interface {
	Run(ctx context.Context, invocation *Invocation) (<-chan *event.Event, error)
	Tools() []tool.Tool
	Info() Info
	SubAgents() []Agent
	FindSubAgent(name string) Agent
}
```
`agent/agent.go:59` defines this interface; `Info` carries `Name`, `Description`, `InputSchema`, `OutputSchema` (`agent/agent.go:22`). `StopError`/`NewStopError(message)` plus `ErrorTypeStopAgentError = "stop_agent_error"` signal stop (`agent/agent.go:33`). `SubAgentSetter.SetSubAgents` allows runtime sub-agent refresh, and `CodeExecutor()` exposes code execution (`agent/agent.go:80`, `agent/agent.go:90`).

## Invocation, callbacks, streams
`type Invocation struct` holds `Agent Agent`, `AgentName string`, `InvocationID string`, `Session *session.Session`, `SessionService session.Service`, `Message model.Message`, `RunOptions RunOptions` (`agent/invocation.go:41`). State keys include `__flush_session__`, `__graph_barrier__`, `__append_event__`, `__live_session__`, `__graph_stream_hub__` (`agent/invocation.go:60`). `InvocationContext`/`EnsureInvocation`/`InvocationFromContext` bind invocations to `context.Context` (`agent/invocationcontext.go:19`).

Callbacks (`agent/callbacks.go:34`):
```go
type BeforeAgentCallback = func(ctx context.Context, invocation *Invocation) (*model.Response, error)
type AfterAgentCallback = func(ctx context.Context, invocation *Invocation, runErr error) (*model.Response, error)
```
Structured variants use `BeforeAgentArgs`/`BeforeAgentResult{Context, CustomResponse}` (`agent/callbacks.go:49`).

`StreamHub` is an invocation-scoped ephemeral registry for node-to-node streaming, not checkpointed (`agent/stream_hub.go:38`); `GetOrCreateStreamHub(inv)` is preserved across `Clone()` (`agent/stream_hub.go:55`). `NewLazyAgent(info Info, factory func(context.Context, RunOptions) (Agent, error))` exposes `Info` immediately and builds the agent on `Run` (`agent/lazy_agent.go:43`).

## LLMAgent
`type LLMAgent struct` (`agent/llmagent/llm_agent.go:52`):
```go
type LLMAgent struct {
	name string
	model model.Model
	models map[string]model.Model
	modelSelector agent.ModelSelector
	description string
	instruction prompt.Text
	systemPrompt prompt.Text
}
```
Construction is option-driven (`agent/llmagent/option.go`); `defaultCodeExecutor()` falls back to `localexec.New()` (`agent/llmagent/llm_agent.go:48`). It wires tools, `transfer`, `skill`, `planner`, knowledge recall, workspace exec, await-reply, callbacks and per-agent call limits (`agent/llmagent/llm_agent.go:17`).

## Workflow agents: chain, parallel, cycle, graph
```go
type ChainAgent struct { name string; subAgents []agent.Agent; channelBufferSize int; agentCallbacks *agent.Callbacks }
type ParallelAgent struct { name string; subAgents []agent.Agent; channelBufferSize int; agentCallbacks *agent.Callbacks }
type CycleAgent struct { name string; subAgents []agent.Agent; maxIterations *int; channelBufferSize int; agentCallbacks *agent.Callbacks; escalationFunc EscalationFunc }
type GraphAgent struct { name string; description string; graph *graph.Graph; executor *graph.Executor; subAgents []agent.Agent; agentCallbacks *agent.Callbacks; initialState graph.State; channelBufferSize int; options Options }
```
(`agent/chainagent/chain_agent.go:34`, `agent/parallelagent/parallel_agent.go:34`, `agent/cycleagent/cycle_agent.go:33`, `agent/graphagent/graph_agent.go:47`). Each has `New(name string, opts ...Option)` applying `defaultOptions` (`agent/chainagent/chain_agent.go:44`, `agent/parallelagent/parallel_agent.go:50`, `agent/cycleagent/cycle_agent.go:46`, `agent/graphagent/graph_agent.go:60`). Chain passes events sequentially with `createSubAgentInvocation`; parallel merges streams via `subAgentEventStream{author, ch}`; cycle stops on escalation or max iterations; graph executes `graph.Graph` with flow/processor and message projection (`agent/chainagent/chain_agent.go:58`, `agent/parallelagent/parallel_agent.go:40`, `agent/cycleagent/cycle_agent.go:62`, `agent/graphagent/graph_agent.go:17`).

## A2A agents
`type A2AAgent struct` (`agent/a2aagent/a2a_agent.go:74`):
```go
name string; description string; agentCard *server.AgentCard; agentURL string
eventConverter A2AEventConverter; dataPartMappers []A2ADataPartMapper
a2aMessageConverter InvocationA2AConverter; extraA2AOptions []client.Option
streamingBufSize int; streamingRespHandler StreamingRespHandler
transferStateKey []string; buildMessageHook BuildMessageHook
userIDHeader string; enableStreaming *bool
```
`New(opts ...Option)` normalizes the URL, builds the client, fetches the Agent Card when absent, and backfills `name`/`description` (`agent/a2aagent/a2a_agent.go:122`). Converters (`agent/a2aagent/a2a_converter.go:797`):
```go
ConvertToEvents(result protocol.MessageResult, agentName string, invocation *agent.Invocation) ([]*event.Event, error)
ConvertStreamingToEvents(result protocol.StreamingMessageEvent, agentName string, invocation *agent.Invocation) ([]*event.Event, error)
ConvertToA2AMessage(isStream bool, agentName string, invocation *agent.Invocation) (*protocol.Message, error)
```
Non-streaming maps `*protocol.Message` directly and `*protocol.Task` via history then artifacts, marking the last event `Done=true, IsPartial=false` (`agent/a2aagent/a2a_converter.go:817`). Streaming drops submitted/completed control signals and final artifact chunks without structured errors (`agent/a2aagent/a2a_converter.go:894`). Anonymous identity uses `trpc_agent_a2a_anon` cookie state, `WithRequireAnonymousIdentityCoordination`, and a gated `anonymousA2AClientInitMiddleware` (`agent/a2aagent/a2a_agent.go:59`, `agent/a2aagent/anonymous_client.go:24`, `agent/a2aagent/anonymous_coordination.go:1`). `agent/a2aagent/v1/` repeats this for A2A Protocol v1.0 with `supportedInterfaces`/`PrimaryURL` endpoint selection (`agent/a2aagent/v1/a2a_agent.go:27`, `agent/a2aagent/v1/a2a_agent.go:60`).

| A2A `Option` | Parameter | Effect |
|---|---|---|
| `WithName` | `name string` | sets agent name (`agent/a2aagent/a2a_agent_option.go:609`) |
| `WithDescription` | `description string` | sets description (`agent/a2aagent/a2a_agent_option.go:616`) |
| `WithAgentCardURL` | `url string` | sets discovery URL, trimmed (`agent/a2aagent/a2a_agent_option.go:623`) |
| `WithAgentCard` | `agentCard *server.AgentCard` | pins card (`agent/a2aagent/a2a_agent_option.go:630`) |
| `WithCustomEventConverter` | `converter A2AEventConverter` | overrides response mapping (`agent/a2aagent/a2a_agent_option.go:637`) |
| `WithA2ADataPartMapper` | `mapper A2ADataPartMapper` | appends lightweight `DataPart` mapper; ignored with custom converter (`agent/a2aagent/a2a_agent_option.go:648`) |
| `WithCustomA2AConverter` | `converter InvocationA2AConverter` | overrides request mapping (`agent/a2aagent/a2a_agent_option.go:659`) |
| `WithA2AClientExtraOptions` | `opts ...client.Option` | extra client options, applied once (`agent/a2aagent/a2a_agent_option.go:672`) |
| `WithStreamingChannelBufSize` | `size int` | buffer size; negative resets to 1024 (`agent/a2aagent/a2a_agent_option.go:679`) |
| `WithStreamingRespHandler` | `handler StreamingRespHandler` | streaming aggregation (`agent/a2aagent/a2a_agent_option.go:689`) |
| `WithTransferStateKey` | `key ...string` | `"*"`, `"prefix*"`, `"*suffix"`, exact-key transfer (`agent/a2aagent/a2a_agent_option.go:702`) |
| `WithBuildMessageHook` | `hook BuildMessageHook` | `func(next ConvertToA2AMessageFunc) ConvertToA2AMessageFunc` middleware (`agent/a2aagent/a2a_agent_option.go:728`) |
| `WithUserIDHeader` | `header string` | default `"X-User-ID"` (`agent/a2aagent/a2a_agent_option.go:737`) |
| `WithEnableStreaming` | `enable bool` | overrides card capability (`agent/a2aagent/a2a_agent_option.go:748`) |
| `WithRequireAnonymousIdentityCoordination` | `enabled bool` | fail-closed anonymous init, default false (`agent/a2aagent/a2a_agent_option.go:759`) |

## Remote-service agents: Dify, n8n, WeKnora
`type DifyMode string` with `ModeChatflow = "chatflow"` and `ModeWorkflow = "workflow"` (`agent/dify/dify_agent.go:40`). `DifyAgent` holds `baseUrl`, `apiSecret`, `mode`, `eventConverter`, `requestConverter`, `workflowConverter`, `streamingBufSize`, `enableStreaming`, `autoGenConversationName` (`agent/dify/dify_agent.go:49`). `N8nAgent` holds `webhookURL`, `authType`/`authConfig`, `requestConverter`, `responseConverter`, `streamingBufSize`, `enableStreaming`, `transferStateKey`, with `defaultHTTPTimeout = time.Hour` and `maxResponseBodySize = 1 << 20` (`agent/n8n/n8n_agent.go:40`). `WeKnoraAgent` holds `baseUrl`, `token`, `agentID`, `knowledgeBaseIDs`, `webSearchEnabled`, `timeout` and requires a non-empty name (`agent/weknora/weknora_agent.go:32`, `agent/weknora/weknora_agent.go:53`).

## CLI agents: Claude Code, Codex
```go
type claudeCodeAgent struct { name, description, bin string; args, env []string; workDir string; commandRunner commandRunner; rawOutputHook RawOutputHook; messageBuilder MessageBuilder; resumeEnabled bool }
type codexAgent struct { name, description, bin string; globalArgs, args, env []string; workDir string; commandRunner commandRunner; rawOutputHook RawOutputHook; messageBuilder MessageBuilder; resumeEnabled bool }
```
(`agent/claudecode/claude_agent.go:30`, `agent/codex/codex_agent.go:30`). Both expose `New(opt ...Option) (agent.Agent, error)` via `newOptions`, invoke the local CLI, and map transcripts/JSONL into events (`agent/claudecode/claude_agent.go:45`, `agent/codex/codex_agent.go:45`).

## Extensions, task runs, structure
`extension.Extension` requires `Name() string` and `Register(r *Registry)` called exactly once; `Collect` rejects nils and duplicate names and converts panics to errors (`agent/extension/extension.go:20`, `agent/extension/extension.go:61`). Bundles include `goal`, `todoenforcer` and `toolpipe` (`agent/extension/goal/goal.go`, `agent/extension/todoenforcer/enforcer.go`, `agent/extension/toolpipe/toolpipe.go`).

`taskrun` control plane (`agent/taskrun/types.go:17`): keys `taskrun.run`, `taskrun.run_id`, `taskrun.parent_session_id`; `Status` values `queued`, `running`, `finalizing`, `canceling`, `completed`, `failed`, `canceled`; `Run` view with `ID`, `OwnerUserID`, `ParentSessionID`, `ChildSessionID`, `AgentName`, `Status`, `Progress`; in-process service under `agent/taskrun/inprocess/service.go`.

`structure` export (`agent/structure/structure.go:16`): `Exporter.Export(ctx, exportChild ChildExporter)`, `NodeKind` values `agent`, `llm`, `function`, `tool`, `SurfaceType` values `instruction`, `global_instruction`, `few_shot`, `model`, `tool`, `skill`, and `Snapshot{StructureID, EntryNodeID, Nodes, Edges, Surfaces}`.

## Artifact service and backends
```go
type Artifact struct { Data []byte; MimeType string; URL string; Name string }
type SessionInfo struct { AppName string; UserID string; SessionID string }
```
(`artifact/artifact.go:15`). `Service` interface (`artifact/service.go:10`): `SaveArtifact(ctx, sessionInfo, filename, artifact) (int, error)`, `LoadArtifact(ctx, sessionInfo, filename, version *int)`, `ListArtifactKeys`, `DeleteArtifact`, `ListVersions`. First revision is `0`, incremented per save; `version == nil` loads latest.
- `inmemory.Service{mutex, artifacts map[string][]*artifact.Artifact}` with `NewService()`; suitable for testing/development (`artifact/inmemory/service.go:26`).
- `s3.Service{client, ownsClient, logger}` with `NewService(ctx, bucket, opts ...Option)`; object names `{app}/{user}/{session}/{filename}/{version}` or `{app}/{user}/user/{filename}/{version}` for `user:` files (`artifact/s3/service.go:34`).
- `cos.Service{cosClient}` under `artifact/` prefix with the same session/user namespacing, `defaultTimeout = 60s`, env credentials `COS_SECRETID`/`COS_SECRETKEY` or `WithSecretID/WithSecretKey` (`artifact/cos/service.go:51`).

Note on evidence: the chunk embeds 190 files but truncates large bodies (68 `...(truncated, ... more characters)` markers), including `agent/a2aagent/a2a_agent.go`, `agent/a2aagent/a2a_converter.go`, `agent/a2aagent/a2a_converter_test.go`, `agent/a2aagent/v1/a2a_agent.go`, `agent/a2aagent/v1/a2a_converter.go`, `agent/graphagent/graph_agent_test.go`, `agent/invocation.go`, `agent/llmagent/llm_agent.go`, `agent/dify/dify_agent_test.go` and most `*_test.go` files; claims above use only the visible portions and file headers.

**Covers:** `agent/` LLM/multi-agent runtimes and `artifact/` outputs
