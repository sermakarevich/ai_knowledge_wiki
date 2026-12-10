> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Graph and Internal

**In one sentence:** The `graph/` package implements Pregel-style stateful workflow execution (nodes, edges, checkpoints, interrupts, resume) and `internal/` holds the shared private machinery (LLM flow processors, tool/schema helpers, state views, telemetry) it runs on.

## Key points

- `graph/` defines workflows as `Node` structs with `NodeFunc func(ctx context.Context, state State) (any, error)` routed by `ConditionalFunc`/`MultiConditionalFunc`/`UniversalCondFunc` between virtual `Start = "__start__"` and `End = "__end__"` markers (graph/graph.go:30, graph/graph.go:52).
- Shared execution state is `type State map[string]any` with typed helpers like `GetStateValue[T](s State, key string)` and one-shot keys (`user_input`, `one_shot_messages`, `messages`, `last_response`) consumed once per LLM round (graph/state.go:25, graph/state.go:73).
- Config and state use string-key conventions (`configurable`, `lineage_id`, `checkpoint_id`, `checkpoint_ns`, `__command__`, `__resume_map__`, `__subgraph_interrupt__`) plus channel prefixes (`input:`, `trigger:`, `branch:to:`, `join:to:`) (graph/keys.go:15, graph/keys.go:29, graph/keys.go:67).
- Durability comes from `Checkpoint` snapshots (`ChannelValues`, `ChannelVersions`, `VersionsSeen`, `PendingSends`, `InterruptState`, `NextNodes`) with special channels `__interrupt__`/`__resume__`/`__error__`/`__scheduled__` and backends under `graph/checkpoint/{inmemory,redis,sqlite}` (graph/checkpoint.go:26, graph/checkpoint.go:48).
- Human-in-the-loop uses `Interrupt(ctx, state, key, prompt)` returning `*InterruptError`, resumed via `ResumeChannel`/`StateKeyResumeMap` helpers (`ResumeValue[T]`, `ResumeValueOrDefault[T]`, `HasResumeValue`, `ClearResumeValue`) and `ResumeCommand{Resume, ResumeMap}` builders (graph/resume.go:18, graph/interrupt.go:19, graph/interrupt.go:35).
- Per-node reliability is configured with `RetryPolicy{MaxAttempts, InitialInterval, BackoffFactor, MaxInterval, Jitter, RetryOn, MaxElapsedTime, PerAttemptTimeout}` plus `Cache`/`CachePolicy{KeyFunc, TTL}` keyed by canonical-JSON sha256 over sanitized state (graph/retry.go:37, graph/cache.go:29, graph/cache.go:41).
- `internal/` implements the LLM request/response pipeline (`internal/flow`, `internal/flow/llmflow`, `internal/flow/processor/*`), tool JSON-schema generation (`internal/tool`), malformed-JSON repair (`internal/jsonrepair`), state-view/summary helpers (`internal/state/*`), and telemetry/tracing (`internal/telemetry/*`) consumed by graph nodes (internal/flow/flow.go:22, internal/tool/tool.go:27, internal/jsonrepair/jsonrepair.go:19).

---

## Graph definition and routing

Fluent builder entry point with schema, reducers, and conditional routing (graph/state_graph.go:75):

```go
type StateGraph struct {
	graph       *Graph
	buildErrors *stateGraphBuildErrors
}

func NewStateGraph(schema *StateSchema) *StateGraph {
	return &StateGraph{
		graph: New(schema),
	}
}
```

Node and routing signatures; exact parameter names (graph/graph.go:52):

```go
type NodeFunc func(ctx context.Context, state State) (any, error)
type NodeResult any
type ConditionalFunc = func(ctx context.Context, state State) (string, error)
type MultiConditionalFunc = func(ctx context.Context, state State) ([]string, error)
type UniversalCondFunc = func(ctx context.Context, state State) (ConditionResult, error)
type ConditionResult struct {
	NextNodes []string
}
```

```go
const (
	Start = "__start__"
	End   = "__end__"
)
```

Node options use `type Option func(*Node)`, e.g. `WithName(name string) Option` (graph/state_graph.go:112).

## State, keys, and channels

`State` plus canonical keys (graph/state.go:25, graph/keys.go:15):

```go
type State map[string]any
func GetStateValue[T any](s State, key string) (T, bool)
```

| Key constant | Value | Purpose |
|---|---|---|
| `StateKeyUserInput` | `user_input` | one-shot LLM input, cleared after use |
| `StateKeyAgentInputMessage` | `agent_input_message` | typed `*model.Message` into child agent |
| `StateKeyOneShotMessages` | `one_shot_messages` | full-round input override |
| `StateKeyOneShotMessagesByNode` | `one_shot_messages_by_node` | `map[nodeID][]model.Message` per-branch inputs |
| `StateKeyMessages` | `messages` | conversation history, updated by LLM node |
| `StateKeyLastResponse` / `StateKeyLastToolResponse` | `last_response` / `last_tool_response` | last model/tool output |
| `CfgKeyLineageID` / `CfgKeyCheckpointID` / `CfgKeyCheckpointNS` | `lineage_id` / `checkpoint_id` / `checkpoint_ns` | checkpoint addressing under `configurable` |
| `StateKeyCommand` / `StateKeyResumeMap` / `StateKeySubgraphInterrupt` | `__command__` / `__resume_map__` / `__subgraph_interrupt__` | routing command, resume payloads, subgraph-interrupt metadata |

Channel naming conventions (graph/keys.go:67):

| Constant | Value |
|---|---|
| `ChannelInputPrefix` | `input:` |
| `ChannelTriggerPrefix` | `trigger:` |
| `ChannelBranchPrefix` | `branch:to:` |
| `ChannelJoinPrefix` | `join:to:` |

`graph/internal/channel` provides the Pregel primitive (graph/internal/channel/channel.go:23):

```go
const (
	BehaviorLastValue Behavior = iota
	BehaviorTopic
	BehaviorEphemeral
	BehaviorBarrier
)
const StepUnmarked = -1
func NewChannel(name string, channelBehavior Behavior) *Channel
```

## Checkpoints, executors, and time travel

Checkpoint envelope and special channels (graph/checkpoint.go:26, graph/checkpoint.go:48):

```go
const (
	CheckpointVersion = 1
	CheckpointSourceInput = "input"
	CheckpointSourceLoop = "loop"
	CheckpointSourceUpdate = "update"
	CheckpointSourceFork = "fork"
	CheckpointSourceInterrupt = "interrupt"
	DefaultCheckpointNamespace = ""
	DefaultMaxCheckpointsPerLineage = 100
)
const (
	InterruptChannel = "__interrupt__"
	ResumeChannel    = "__resume__"
	ErrorChannel     = "__error__"
	ScheduledChannel = "__scheduled__"
)
```

```go
type Checkpoint struct {
	Version int `json:"v"`
	ID string `json:"id"`
	Timestamp time.Time `json:"ts"`
	ChannelValues map[string]any `json:"channel_values"`
	ChannelVersions map[string]int64 `json:"channel_versions"`
	BarrierSets map[string][]string `json:"barrier_sets,omitempty"`
	VersionsSeen map[string]map[string]int64 `json:"versions_seen"`
	ParentCheckpointID string `json:"parent_checkpoint_id,omitempty"`
	UpdatedChannels []string `json:"updated_channels,omitempty"`
	PendingSends []PendingSend `json:"pending_sends,omitempty"`
	InterruptState *InterruptState `json:"interrupt_state,omitempty"`
	NextNodes []string `json:"next_nodes,omitempty"`
	NextChannels []string `json:"next_channels,omitempty"`
}
```

Backends: `graph/checkpoint/inmemory` (`Saver` with `storage lineageID -> namespace -> checkpointID -> tuple`, `WithMaxCheckpointsPerLineage(max int)`) (graph/checkpoint/inmemory/inmemory.go:13), plus `graph/checkpoint/redis` (`option.go`, `saver.go`) and `graph/checkpoint/sqlite` (`sqlite.go`) (chunk file list).

Time-travel query/edit/resume bound to an `Executor` (graph/time_travel.go:37):

```go
type CheckpointRef struct {
	LineageID    string
	Namespace    string
	CheckpointID string
}
func (r CheckpointRef) ToSaverConfig() (map[string]any, error)
func (r CheckpointRef) ToRuntimeState() map[string]any
type TimeTravel struct {
	executor *Executor
	saver    CheckpointSaver
}
func (e *Executor) TimeTravel() (*TimeTravel, error)
```

Sentinel errors (graph/errors.go:16): `ErrLineageIDRequired`, `ErrLineageIDEmpty`, `ErrLineageIDAndCheckpointIDRequired`, `ErrCheckpointNotFound`, `ErrDagEngineCheckpointUnsupported`, `ErrDagEngineInterruptUnsupported`.

## Interrupts, resume, and subgraph-agent tools

Interrupt primitive; exact parameter names `ctx, state, key, prompt` (graph/resume.go:18):

```go
func Interrupt(ctx context.Context, state State, key string, prompt any) (any, error)
func ResumeValue[T any](ctx context.Context, state State, key string) (T, bool)
func ResumeValueOrDefault[T any](ctx context.Context, state State, key string, defaultValue T) T
func HasResumeValue(state State, key string) bool
func ClearResumeValue(state State, key string)
func ClearAllResumeValues(state State)
```

Interrupt error and resume-command builders (graph/interrupt.go:19, graph/interrupt.go:35):

```go
type InterruptError struct {
	Value any
	Key string
	NodeID string
	TaskID string
	Step int
	Timestamp time.Time
	Path []string
	SkipRerun bool
	NextNodes []string
}
func NewInterruptError(value any) *InterruptError
func IsInterruptError(err error) bool
func GetInterruptError(err error) (*InterruptError, bool)
```

```go
type ResumeCommand struct {
	Resume any
	ResumeMap map[string]any
}
func NewResumeCommand() *ResumeCommand
func (c *ResumeCommand) WithResume(value any) *ResumeCommand
func (c *ResumeCommand) WithResumeMap(resumeMap map[string]any) *ResumeCommand
func (c *ResumeCommand) AddResumeValue(taskID string, value any) *ResumeCommand
```

Agent-tool subgraph resume strips parent trace keys (`__command__`, `__resume__`, `__resume_map__`, `__used_interrupts__`, `__subgraph_interrupt__`, `__user_input__`, `__messages__`, …), defaults `checkpoint_ns` to the child agent name, and validates all nine interrupt fields (`parent_node_id`, `child_agent_name`, `child_checkpoint_id`, `child_checkpoint_ns`, `child_lineage_id`, `child_task_id`, `tool_call_id`, `tool_call_key`, `child_filter_key`) before applying checkpoint-resume fields (graph/agent_tool_interrupt.go:14, graph/agent_tool_interrupt.go:30, graph/agent_tool_interrupt.go:102).

## Call options, callbacks, retry, cache, streams

Per-invocation overrides propagated into nested `GraphAgent` subgraphs (graph/call_options.go:39):

```go
type NodePath []string
type CallOption func(*callOptions)
func WithCallOptions(opts ...CallOption) agent.RunOption
func WithCallGenerationConfigPatch(p model.GenerationConfigPatch) CallOption
func WithCallResumeStateOverrideKeys(keys ...string) CallOption
func DesignateNode(nodeID string, opts ...CallOption) CallOption
func DesignateNodeWithPath(path NodePath, opts ...CallOption) CallOption
```

Node lifecycle hooks (graph/callbacks.go:15):

```go
type BeforeNodeCallback func(ctx context.Context, callbackCtx *NodeCallbackContext, state State) (any, error)
type AfterNodeCallback func(ctx context.Context, callbackCtx *NodeCallbackContext, state State, result any, nodeErr error) (any, error)
type OnNodeErrorCallback func(ctx context.Context, callbackCtx *NodeCallbackContext, state State, err error)
type AgentEventCallback func(ctx context.Context, callbackCtx *NodeCallbackContext, state State, evt *event.Event)
```

`NodeCallbacks{BeforeNode, AfterNode, OnNodeError, AgentEvent}` with `RegisterBeforeNode` / `RegisterAfterNode` / `RegisterOnNodeError` / `RegisterAgentEvent` runners; before-hooks short-circuit on non-nil custom result, after-hooks replace/clear `nodeErr` on recovery (graph/callbacks.go:77).

Retry policy fields and constructors (graph/retry.go:37):

```go
type RetryPolicy struct {
	MaxAttempts     int
	InitialInterval time.Duration
	BackoffFactor   float64
	MaxInterval     time.Duration
	Jitter          bool
	RetryOn         []RetryCondition
	MaxElapsedTime time.Duration
	PerAttemptTimeout time.Duration
}
func (p RetryPolicy) NextDelay(attempt int) time.Duration
func (p RetryPolicy) ShouldRetry(err error) bool
func RetryOnErrors(targets ...error) RetryCondition
func RetryOnPredicate(match func(error) bool) RetryCondition
func DefaultTransientCondition() RetryCondition
func WithSimpleRetry(attempts int) RetryPolicy
```

Cache interface and policy (graph/cache.go:29, graph/cache.go:41):

```go
const CacheNamespacePrefix = "__writes__"
type Cache interface {
	Get(ns, key string) (val any, ok bool)
	Set(ns, key string, val any, ttl time.Duration)
	Clear(ns string)
}
type CachePolicy struct {
	KeyFunc func(input any) ([]byte, error)
	TTL time.Duration
}
func DefaultCachePolicy() *CachePolicy
func NewInMemoryCache() *InMemoryCache
```

Ephemeral node-to-node streams and completion-event capture (graph/stream.go:23, graph/completion_control.go:23):

```go
func OpenStreamWriter(ctx context.Context, streamName string) (io.WriteCloser, error)
func OpenStreamReader(ctx context.Context, streamName string) (io.ReadCloser, error)
func WithGraphCompletionCapture(ctx context.Context) context.Context
func WithoutGraphCompletionCapture(ctx context.Context) context.Context
func IsGraphCompletionEvent(evt *event.Event) bool
func VisibleGraphCompletionEvent(evt *event.Event) (*event.Event, bool)
```

`StreamModeFilter` maps `agent.StreamMode{Messages, Updates, Checkpoints, Tasks, Custom, Debug}` to an internal bitmask; errors always forward (graph/stream_mode_filter.go:22).

## Internal flow, tools, and repair helpers

Flow interfaces (internal/flow/flow.go:22):

```go
type Flow interface {
	Run(ctx context.Context, invocation *agent.Invocation) (<-chan *event.Event, error)
}
type RequestProcessor interface {
	ProcessRequest(ctx context.Context, invocation *agent.Invocation, req *model.Request, ch chan<- *event.Event)
}
type ResponseProcessor interface {
	ProcessResponse(ctx context.Context, invocation *agent.Invocation, req *model.Request, rsp *model.Response, ch chan<- *event.Event)
}
```

Concrete stages live in `internal/flow/llmflow` (main loop, `model_retry.go`, `tool_call_text_repair.go`, `diagnostics.go`), `internal/flow/calllimit` (call budgets), `internal/flow/processor/*` (`basic`, `conditional`, `content`, `context_compact`, `functioncall`, `identity`, `instruction`, `output`, `planning`, `posttool`, `skills`, `time`, `transfer`, `workspaceexec`, `ondemand_session`, `preload_memory_prompt`, `latency_diagnostics`, `execution_trace`), and `internal/flow/toolsnapshot` (chunk file list).

Tool and repair utilities: `GenerateJSONSchema(t reflect.Type) *tool.Schema` with recursion-safe `$defs` handling (`defsRefPrefix = "#/$defs/"`) (internal/tool/tool.go:27); `jsonrepair.Repair(input []byte) ([]byte, error)` non-streaming parser that strips markdown fences and trailing commas (internal/jsonrepair/jsonrepair.go:19); `internal/toolcall` limiters/sanitizers, `internal/toolretry` runner, `internal/toolsurface` definitions, `internal/toolcache` skill-run outputs (chunk file list).

## Internal state, session, telemetry, and misc

- `internal/state/*`: `appender`, `barrier`, `flush`, `livesession`, `messageorigin`, `messageoriginkey`, `messageprojection`, `sessionroute`, `statecopy`, `steer`, `summaryfork`, `summaryinject`, `summaryview`, `toolresultround` — message copying, session routing, summary fork/inject/view used by graph/LLM nodes (chunk file list).
- `internal/session/*`: `externalization/service.go`, `hook`, `privatestate`, `sqldb` (builder/schema/validator), `summaryrestore`, `tool/recall` (load/search/types) (chunk file list).
- `internal/telemetry/*`: `trace.go`, `metric*.go`, `otel_messages.go`, `span_attribute*.go`, `identity`, `errs.go`; plus `internal/trace`, `internal/tracecapture` (`capture.go`, `invocation_step.go`, `tool_record.go`), `internal/modeltelemetry`, `internal/responseusage`, `internal/teamtrace` (chunk file list).
- `internal/a2a/*`: A2A protocol helpers (`a2a.go`, `graph_resume.go`, `state_delta.go`, `streaming_text_buffer.go`, `url.go`) (chunk file list).
- `internal/*` utilities: `agent/stream.go`, `agenttoolgraph/bridge.go`, `artifact/path.go`, `coderuntime/{localpython,sandboxpython}`, `envscrub`, `errorcontent`, `fileref`, `gitworktree/manager.go`, `jsonmap`, `jsonschema`, `jsonutils`, `knowledge/vectorstore.go`, `modelcontext`, `modelrequest` (token tailoring, tool control), `profilecompiler`, `programsession`, `prompt/{adapter/state,core}`, `redact`, `runoutcome`, `shellsafe`, `skillprofile`, `skillstage`, `storage/elasticsearch`, `structure`, `structuredoutput`, `summarydiag`, `summarytoken`, `summarytrigger`, `surfacepatch`, `transfer`, `util/*`, `workspacefacade`, `workspaceinput`, `workspaceprep/*`, `workspacesession` (chunk file list).

Note on evidence: the chunk renders full text for small files but truncates large ones (e.g. `graph/executor.go`, `graph/state_graph.go`, `graph/events.go`, `graph/checkpoint.go`, `graph/utils.go`, `internal/flow/llmflow/llmflow.go`, `internal/flow/processor/content.go`, `internal/flow/processor/functioncall.go` show `... (truncated, N more characters)`); claims above use only the visible excerpts and file headers, not the cut portions.

**Covers:** `graph/` (incl. `graph/checkpoint/{inmemory,redis,sqlite}`, `graph/internal/channel`) and `internal/` (`a2a`, `agent`, `agenttoolgraph`, `artifact`, `coderuntime`, `envscrub`, `errorcontent`, `fileref`, `flow`, `gitworktree`, `jsonmap`, `jsonrepair`, `jsonschema`, `jsonutils`, `knowledge`, `modelcontext`, `modelrequest`, `modeltelemetry`, `profilecompiler`, `programsession`, `prompt`, `redact`, `responseusage`, `runoutcome`, `session`, `shellsafe`, `skillprofile`, `skillstage`, `state`, `storage`, `structure`, `structuredoutput`, `summarydiag`, `summarytoken`, `summarytrigger`, `surfacepatch`, `teamtrace`, `telemetry`, `tool`, `toolcache`, `toolcall`, `toolorder`, `toolretry`, `toolsurface`, `trace`, `tracecapture`, `transfer`, `util`, `workspacefacade`, `workspaceinput`, `workspaceprep`, `workspacesession`)
