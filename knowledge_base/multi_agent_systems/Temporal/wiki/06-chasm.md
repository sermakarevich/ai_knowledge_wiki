[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Chasm
**In one sentence:** CHASM is Temporal's durable state-component framework that persists component trees, runs lifecycle transitions through an engine, and emits validatable pure and side-effect tasks for domain libraries.
## Key points
- CHASM models every execution as a tree of registered components with `LifecycleStateRunning/Paused/Completed/Failed` lifecycles, where a closed root closes the whole execution (chasm/component.go:65).
- All state changes go through the `Engine` interface (`StartExecution`, `UpdateWithStartExecution`, `UpdateComponent`, `ReadComponent`, `PollComponent`, `DeleteExecution`, `NotifyExecution`) with `BusinessIDReusePolicy`/`BusinessIDConflictPolicy` and `RequestID` idempotency (chasm/engine.go:16, chasm/engine.go:68).
- Component addressing uses `ExecutionKey{NamespaceID, BusinessID, RunID}` plus `ComponentRef` consistency tokens, with a `RefConsistencyLevel` ladder (`ExecutionLastUpdate` default, `ComponentCreation`, `CurrentRun`) honored by `UpdateComponent` (chasm/ref.go:20, chasm/engine.go:85).
- Component code reads state via `Context` and mutates plus schedules work via `MutableContext.AddTask(Component, TaskAttributes, any)` (chasm/context.go:18, chasm/context.go:108).
- Work is split into `PureTaskHandler` (runs under the state write lock, no I/O: `Execute(MutableContext, C, TaskAttributes, T)`) and `SideEffectTaskHandler` (runs outside the lock with I/O: `Execute(context.Context, ComponentRef, TaskAttributes, T)` plus `Discard`), both gated by `Validate(Context, C, TaskInvocation, T)` (chasm/task.go:28).
- Libraries register `RegistrableComponent`/`RegistrableTask` entries into a `Registry` keyed by FQN (`libName.name`) and 32-bit `GenerateTypeID` fingerprints, with `WithEphemeral/WithSingleCluster/WithDetached/WithExecutionType/WithSearchAttributes/WithContextValues` options (chasm/registry.go:25, chasm/registrable_component.go:35, chasm/library.go:15).
- Offline readers decode persisted `WorkflowMutableState` with `NewDetachedExecution` (read-only, panics on writes) after routing with registry-free `ExecutionArchetypeID`; records with no CHASM nodes return `ErrNoChasmNodes` and report `WorkflowArchetypeID` (chasm/detached_tree.go:24, chasm/detached_tree.go:74).
---
## Framework core: component, archetype, engine
`Archetype` is the FQN of an execution's root component and `ArchetypeID` its internal `uint32` id (chasm/archetype.go:4):

```go
// Archetype is the fully qualified name of the root component of a CHASM execution.
type Archetype = string

// ArchetypeID is CHASM framework's internal ID for an Archetype.
type ArchetypeID = uint32
```

```go
UnspecifiedArchetypeID ArchetypeID = 0
```

Components implement `LifecycleState(Context) LifecycleState` and must embed `UnimplementedComponent`; roots additionally implement `TerminableComponent.Terminate` and `RootComponent.ContextMetadata` (chasm/component.go:10, chasm/component.go:33):

```go
type Component interface {
	LifecycleState(Context) LifecycleState

	// we may not need this in the beginning
	mustEmbedUnimplementedComponent()
}
```

```go
type RootComponent interface {
	TerminableComponent

	// ContextMetadata returns execution metadata to propagate to the request context.
	ContextMetadata(Context) map[string]string
}
```

Lifecycle and intent constants, verbatim (chasm/component.go:65, chasm/component.go:102):

```go
const (
	LifecycleStateRunning LifecycleState = 2 << iota
	LifecycleStatePaused

	LifecycleStateCompleted
	LifecycleStateFailed
)
```

```go
const (
	OperationIntentProgress OperationIntent = 1 << iota
	OperationIntentObserve
	OperationIntentUnspecified = OperationIntent(0)
)
```

Well-known archetype constants (chasm/workflow.go:3, chasm/scheduler.go:5, chasm/callback.go:3):

```go
const (
	WorkflowLibraryName   = "workflow"
	WorkflowComponentName = "workflow"
)
```

```go
const (
	SchedulerLibraryName   = "scheduler"
	SchedulerComponentName = "scheduler"
)
```

```go
const (
	CallbackLibraryName   = "callback"
	CallbackComponentName = "callback"
)
```

The engine surface, verbatim (chasm/engine.go:16):

```go
type Engine interface {
	StartExecution(
		context.Context,
		ComponentRef,
		func(MutableContext) (RootComponent, error),
		...TransitionOption,
	) (StartExecutionResult, error)
	UpdateWithStartExecution(
		context.Context,
		ComponentRef,
		func(MutableContext) (RootComponent, error),
		func(MutableContext, Component) error,
		...TransitionOption,
	) (EngineUpdateWithStartExecutionResult, error)

	UpdateComponent(
		context.Context,
		ComponentRef,
		func(MutableContext, Component) error,
		...TransitionOption,
	) ([]byte, error)
	ReadComponent(
		context.Context,
		ComponentRef,
		func(Context, Component) error,
		...TransitionOption,
	) error

	PollComponent(
		context.Context,
		ComponentRef,
		func(Context, Component) (bool, error),
		...TransitionOption,
	) ([]byte, error)

	DeleteExecution(
		context.Context,
		ComponentRef,
		DeleteExecutionRequest,
	) error

	// NotifyExecution notifies any PollComponent callers waiting on the execution.
	NotifyExecution(ExecutionKey)
}
```

Transition configuration, verbatim field and parameter names (chasm/engine.go:68, chasm/engine.go:110):

| Type / option | Exact names |
|---|---|
| `TransitionOptions` fields | `ReusePolicy BusinessIDReusePolicy`, `ConflictPolicy BusinessIDConflictPolicy`, `ConsistencyLevel RefConsistencyLevel`, `RequestID string`, `Speculative bool` |
| `BusinessIDReusePolicy` values | `BusinessIDReusePolicyAllowDuplicate`, `BusinessIDReusePolicyAllowDuplicateFailedOnly`, `BusinessIDReusePolicyRejectDuplicate` |
| `BusinessIDConflictPolicy` values | `BusinessIDConflictPolicyFail`, `BusinessIDConflictPolicyTerminateExisting`, `BusinessIDConflictPolicyUseExisting` |
| `RefConsistencyLevel` values | `RefConsistencyLevelExecutionLastUpdate` (default), `RefConsistencyLevelComponentCreation`, `RefConsistencyLevelCurrentRun` |
| `TransitionOption` constructors | `WithSpeculative()`, `WithBusinessIDPolicy(reusePolicy, conflictPolicy)`, `WithRequestID(requestID)`, `WithRefConsistencyLevel(level)` |

```go
func WithRequestID(
	requestID string,
) TransitionOption {
```

Generic helpers wrap the engine with panic capture; exact parameter names are `ctx, key, startFn, input, opts` and `updateFn` (chasm/engine.go:225):

```go
func StartExecution[C RootComponent, I any](
	ctx context.Context,
	key ExecutionKey,
	startFn func(MutableContext, I) (C, error),
	input I,
	opts ...TransitionOption,
) (StartExecutionResult, error) {
```

## Context and mutable context
`Context` methods all take the component as a parameter and are unbound to any single component (chasm/context.go:18):

```go
type Context interface {
	Ref(Component) ([]byte, error)
	Now(Component) time.Time
	ExecutionKey() ExecutionKey
	ExecutionInfo() ExecutionInfo
}
```

`MutableContext` extends `Context` with task emission, link/metadata writes, and time-skipping configuration (chasm/context.go:108):

```go
type MutableContext interface {
	Context
	TimeSkippingConfigurator

	AddTask(Component, TaskAttributes, any)
	SetRequestLinks(Component, string, []*commonpb.Link) error
	SetUserMetadata(Component, *sdkpb.UserMetadata) error
}
```

`ExecutionInfo` fields, verbatim (chasm/context.go:85):

```go
type ExecutionInfo struct {
	ExecutionType enumspb.ExecutionType
	StateTransitionCount int64
	ApproximateStateSize int
	CloseTime time.Time
}
```

## State tree: fields, refs, nodes, detached reads
Fields distinguish stored components from plain proto data and support ancestor/data pointers resolved at close (chasm/field.go:14, chasm/field.go:26):

```go
func NewDataField[D proto.Message](
	ctx MutableContext,
	d D,
) Field[D] {
```

```go
func NewComponentField[C Component](
	ctx MutableContext,
	c C,
	options ...ComponentFieldOption,
) Field[C] {
```

```go
func ComponentPointerTo[C Component](
	ctx MutableContext,
	c C,
) Field[C] {
```

```go
func DataPointerTo[D proto.Message](
	ctx MutableContext,
	d D,
) Field[D] {
```

Addressing primitives, verbatim (chasm/ref.go:20, chasm/ref.go:42):

```go
// ExecutionKey uniquely identifies a CHASM execution in the system.
type ExecutionKey struct {
	NamespaceID string
	BusinessID  string
	RunID       string
}
```

```go
func NewComponentRef[C Component](
	executionKey ExecutionKey,
) ComponentRef {
```

The persisted tree lives in `chasm/tree.go` (`Node`, backends, path encoding, links, user metadata, time-skipping propagation); the chunk truncates that 4192-line file after its imports and error sentinels, so node internals beyond the context/ref/task surface above are not covered here (chasm/tree.go:1). Truncated-file note at the end of this page lists all cut files instead of guessing their contents.

Offline/debugging reads (chasm/detached_tree.go:24, chasm/detached_tree.go:74, chasm/describe.go:8):

```go
func NewDetachedExecution[C Component](
	goCtx context.Context,
	mutableState *persistencespb.WorkflowMutableState,
	registry *Registry,
) (C, Context, error) {
```

```go
var ErrNoChasmNodes = serviceerror.NewInternal("detached CHASM execution: mutable state has no CHASM nodes")
```

```go
func ExecutionArchetypeID(mutableState *persistencespb.WorkflowMutableState) (ArchetypeID, error) {
```

```go
type DescribableComponent interface {
	Component

	// DescribeComponent returns this component's state as a proto message.
	DescribeComponent(Context) (proto.Message, error)
}
```

`AGENTS.md` rules for these readers: describe paths must not read library config or schedule tasks; write paths may read config (chasm/AGENTS.md:9).

## Tasks: attributes, validators, handlers
`TaskAttributes` scheduling metadata, verbatim (chasm/task.go:10):

```go
	TaskAttributes struct {
		ScheduledTime time.Time
		Destination string
	}
```

| Member / helper | Semantics in chunk |
|---|---|
| `ScheduledTime` | Fire time; `TaskScheduledTimeImmediate` (zero value) means ASAP (chasm/task.go:10) |
| `Destination` | Optional outbound routing key (e.g. URL host); non-empty categorizes as outbound, empty as transfer; only valid on immediate tasks via `IsValid()` (chasm/task.go:10) |
| `TaskInvocation{TaskAttributes, Attempt int}` | `Attempt` starts at 1 from the executable, resets on shard reload/failover, is 0 outside task processing (chasm/task.go:14) |
| `Validate(Context, C, TaskInvocation, T) (bool, error)` | `(true,nil)` execute, `(false,nil)` drop, `(anything,error)` fail; covers standby dedup and obsolescence (chasm/task.go:48) |

Handler shapes, verbatim (chasm/task.go:25, chasm/task_handler_base.go:6):

```go
	SideEffectTaskHandler[C any, T any] interface {
		TaskValidator[C, T]
		Execute(context.Context, ComponentRef, TaskAttributes, T) error
		Discard(context.Context, ComponentRef, TaskAttributes, T) error
		sideEffectTaskHandler()
	}
```

```go
	PureTaskHandler[C any, T any] interface {
		TaskValidator[C, T]
		Execute(MutableContext, C, TaskAttributes, T) error
		pureTaskHandler()
	}
```

Registrable tasks bind a `taskType` string plus typed handler to framework callbacks, with singleton and metric options (chasm/registrable_task.go:20, chasm/registrable_task.go:55):

```go
func NewRegistrableSideEffectTask[C any, T any](
	taskType string,
	handler SideEffectTaskHandler[C, T],
	opts ...RegistrableTaskOption,
) *RegistrableTask {
```

```go
func NewRegistrablePureTask[C any, T any](
	taskType string,
	handler PureTaskHandler[C, T],
	opts ...RegistrableTaskOption,
) *RegistrableTask {
```

```go
const (
	SingletonTaskModeReplace SingletonTaskMode = iota + 1
	SingletonTaskModeIgnore
)
```

Generic state-machine helper, verbatim (chasm/statemachine.go:22):

```go
type StateMachine[S comparable] interface {
	StateMachineState() S
	SetStateMachineState(S)
}
```

```go
func NewTransition[S comparable, SM StateMachine[S], E any](src []S, dst S, apply func(SM, MutableContext, E) error) Transition[S, SM, E] {
```

Errors for idempotency and poison tasks, verbatim (chasm/errors.go:9, chasm/errors.go:22):

```go
var ErrRequestIDAlreadyUsed = serviceerror.NewFailedPrecondition("request ID has already been used for this execution")
```

```go
func (e *TaskNotInvalidatedError) IsTerminalTaskError() bool {
	return true
}
```

## Registry, libraries, components registration
`Library` surface and FQN scheme, verbatim (chasm/library.go:15, chasm/library.go:53):

```go
	Library interface {
		Name() string
		Components() []*RegistrableComponent
		Tasks() []*RegistrableTask
		RegisterServices(server *grpc.Server)
		NexusServices() []*nexus.Service
		NexusServiceProcessors() []*NexusServiceProcessor

		mustEmbedUnimplementedLibrary()
	}
```

```go
func FullyQualifiedName(libName, name string) string {
	return libName + "." + name
}
```

```go
func GenerateTypeID(fqn string) uint32 {
	return farm.Fingerprint32([]byte(fqn))
}
```

`CoreLibrary` (`"core"`) registers the detached `Visibility` component (`"vis"`) and its `visTask` side-effect task (chasm/library_core.go:5):

```go
func (b *CoreLibrary) Name() string {
	return "core"
}
```

`Registry` indexes components/tasks by FQN, numeric ID, and Go type, and rejects duplicate library names and conflicting context-value keys (chasm/registry.go:25, chasm/registry.go:30):

```go
func NewRegistry(logger log.Logger) *Registry {
```

```go
func (r *Registry) Register(lib Library) error {
```

Component registration options, verbatim names (chasm/registrable_component.go:35):

```go
func NewRegistrableComponent[C Component](
	componentType string,
	opts ...RegistrableComponentOption,
) *RegistrableComponent {
```

| Option | Effect |
|---|---|
| `WithEphemeral()` | Ephemeral component (chasm/registrable_component.go:49) |
| `WithSingleCluster()` | Do-not-replicate marker (chasm/registrable_component.go:55) |
| `WithDetached()` / `ComponentFieldDetached()` | Ignore parent lifecycle validation (chasm/registrable_component.go:62, chasm/component_field_option.go:1) |
| `WithExecutionType(executionType)` | External execution naming; root-only (chasm/registrable_component.go:72) |
| `WithBusinessIDAlias(alias)` | Maps alias to `WorkflowId` system field; required when archetype uses Visibility (chasm/registrable_component.go:80) |
| `WithSearchAttributes(searchAttributes ...SearchAttribute)` | Alias-to-field visibility mapping with system/reserved validation (chasm/registrable_component.go:103) |
| `WithContextValues(keyVals map[any]any)` | Values available via `Context.Value()`; `ContextWithValue()` overrides (chasm/registrable_component.go:165) |

Offline bundle, verbatim (chasm/lib/all/all.go:1, chasm/lib/all/all.go:22):

```go
func NewNilRegistry(logger log.Logger) (*chasm.Registry, error) {
	libs := []chasm.Library{
		&chasm.CoreLibrary{},
		activity.NewNilLibrary(),
		callback.NewNilLibrary(),
		nexusoperation.NewNilLibrary(),
		scheduler.NewNilLibrary(),
		workflow.NewNilLibrary(),
	}
```

Adding a library requires exporting `NewNilLibrary()` and adding one `<pkg>.NewNilLibrary()` line to that `libs` slice; `TestAllNilLibrariesRegistered` fails on drift and `TestNewNilRegistry_TasksDecodable` covers task decodability from nil constructors (chasm/AGENTS.md:3).

## Visibility and search attributes
`Visibility` is the `core.vis` component with `core.visTask`; roots opt in via `VisibilitySearchAttributesProvider` / `VisibilityMemoProvider` (chasm/visibility.go:1, chasm/library_core.go:12):

```go
type VisibilitySearchAttributesProvider interface {
	SearchAttributes(Context) []SearchAttributeKeyValue
}
```

```go
type VisibilityMemoProvider interface {
	Memo(Context) proto.Message
}
```

Predefined field variables include `SearchAttributeFieldBool01/02`, `DateTime01/02`, `Int01/02`, `Double01/02`, `Keyword01-04`, `LowCardinalityKeyword01`, `KeywordList01/02`, plus identity-mapped system columns such as `SearchAttributeTaskQueue` and `SearchAttributeExecutionTime` (chasm/search_attribute.go:18).

## Test engine (chasmtest)
In-memory `Engine` implementation supports conflict/reuse policies and blocking `PollComponent` woken by `NotifyExecution`, without persistence or shard logic (chasm/chasmtest/test_engine.go:11):

```go
	Engine struct {
		t          *testing.T
		registry   *chasm.Registry
		logger     log.Logger
		metrics    metrics.Handler
		timeSource clock.TimeSource
		currentExecutions map[businessKey]*execution
		allExecutions   map[runKey]*execution
		notifier        *executionNotifier
		invariantChecks []InvariantCheck
	}
```

Options, verbatim (chasm/chasmtest/test_engine.go:29):

```go
func WithTimeSource(ts clock.TimeSource) EngineOption {
```

```go
func WithMetricsHandler(handler metrics.Handler) EngineOption {
```

```go
func WithInvariantCheck(check InvariantCheck) EngineOption {
```

Task test helpers validate-then-execute atomically and enforce post-execution invalidation for scheduled pure tasks (chasm/chasmtest/task_helpers.go:12, chasm/chasmtest/task_helpers.go:83):

```go
func ExecutePureTask[C chasm.Component, T any](
	ctx context.Context,
	e *Engine,
	component C,
	handler chasm.PureTaskHandler[C, T],
	attrs chasm.TaskAttributes,
	task T,
) (taskDropped bool, err error) {
```

```go
func (e *Engine) FirePureTasks(ref chasm.ComponentRef, referenceTime time.Time) (executed int, err error) {
```

```go
func ExecuteSideEffectTask[C chasm.Component, T any](
	ctx context.Context,
	e *Engine,
	component C,
	handler chasm.SideEffectTaskHandler[C, T],
	attrs chasm.TaskAttributes,
	task T,
) (taskDropped bool, err error) {
```

## Domain libraries (chasm/lib)
Each library exposes an archetype FQN/ID pair and a nil-handler constructor for offline decoding; handlers/configs live behind `WithContextValues`/fx injection and must not be touched on read-only paths (chasm/AGENTS.md:9, chasm/lib/all/all.go:22).

| Library (dir) | Archetype / name facts in chunk |
|---|---|
| `lib/activity` | `libraryName = "activity"`, `componentName = "activity"`, `Archetype = FullyQualifiedName(...)`, `EXECUTION_TYPE_ACTIVITY` on its component (chasm/lib/activity/library.go:20) |
| `lib/callback` | `InvocationTaskGroup = chasm.CallbackLibraryName + ".invoke"`, `Library{InvocationTaskHandler, BackoffTaskHandler}`, `NewNilLibrary() *Library`, optional `DestinationBlocked` fx dep (chasm/lib/callback/library.go:8) |
| `lib/nexusoperation` | `libraryName = "nexusoperation"`, `componentName = "operation"`, `OperationContext{DestinationBlocked, MetricTagConfig}`, component-only library for frontend ref serialization (chasm/lib/nexusoperation/library.go:12) |
| `lib/scheduler` | Name `chasm.SchedulerLibraryName`; `Library` holds `config`, `handler`, and seven task handlers (`SchedulerIdle`, `SchedulerCallbacks`, `Generator`, `InvokerExecute`, `InvokerProcessBuffer`, `Backfiller`, `MigrateToWorkflow`); `NewNilLibrary()` and `NewLibrary(config, handler, ...)` (chasm/lib/scheduler/library.go:9) |
| `lib/workflow` | Name `chasm.WorkflowLibraryName`; `NewLibrary(registry)`, `NewNilLibrary()`, internal `newLibrary(registry, namespaceRegistry, config, saMapperProvider, saValidator)` with a Nexus handler (chasm/lib/workflow/library.go:21) |
| `lib/tests` | Test-support library (`handler.go`, `payload.go`, `tasks.go`, `library.go`) used by `chasmtest` helpers (chasm/lib/tests/library.go:1) |

Proto/state/task files per library (`proto/v1/*.proto`, `gen/*/pb.go`, `statemachine.go`, `tasks.go`, `handler.go`, `validator.go`, `config.go`, `metrics.go`, `fx.go`) carry each domain's persisted schema and transitions; the chunk truncates most of those large files (see note below), so this page does not enumerate their message fields.

## Truncated-file note
The chunk renders small framework files in full but replaces the bodies of most large files with `... (truncated, N more characters)` markers. The following load-bearing files were cut in the chunk and are therefore not fully grounded here — only their headers/signatures visible above are claimed: `chasm/tree.go` (4192 lines), `chasm/engine.go` (517-line tail), `chasm/context.go` (tail), `chasm/chasmtest/test_engine.go` (796 lines), `chasm/registry.go`/`search_attribute.go`/`visibility.go` (tails), and across `chasm/lib`: `activity/activity.go`, `activity/statemachine.go`, `activity/validator.go`, `activity/handler.go`, `activity/frontend.go`, generated `activitypb`/`schedulerpb`/`nexusoperationpb`/`callbackpb` pb files, `scheduler/scheduler.go` (1065 lines), `scheduler/invoker.go`, `scheduler/invoker_tasks.go`, `scheduler/migration/migration.go`, `nexusoperation/operation.go` (1005 lines), `nexusoperation/operation_tasks.go`, `nexusoperation/validator.go`, `callback/invocable_nexushandler.go`, `workflow/workflow.go` (320 lines), `workflow/nexus_events.go`, plus most `*_test.go` files.

**Covers:** `chasm/` framework core (`AGENTS.md`, `archetype.go`, `callback.go`, `scheduler.go`, `workflow.go`, `component.go`, `engine.go`, `context.go`, `field.go`, `ref.go`, `task.go`, `statemachine.go`, `registry.go`, `registrable_component.go`, `registrable_task.go`, `library.go`, `library_core.go`, `detached_tree.go`, `describe.go`, `visibility.go`, `search_attribute.go`, `tree.go`), `chasm/chasmtest/`, `chasm/lib/all/`, `chasm/lib/activity/`, `chasm/lib/callback/`, `chasm/lib/nexusoperation/`, `chasm/lib/scheduler/`, `chasm/lib/tests/`, `chasm/lib/workflow/`
