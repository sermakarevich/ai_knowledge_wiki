> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Evaluation and Event

**In one sentence:** `evaluation/` runs agents against stored eval sets, scores the runs with deterministic and LLM-judge metrics, and persists results, while `event/` defines the streaming event envelope that carries every agent response through the run.

## Key points

- Eval data is a three-level hierarchy — `EvalSet` holds `EvalCase`s which hold `Invocation`s — with per-case `evalId`, `evalMode`, context messages, `conversation` / `actualConversation`, session input, rubrics, and timestamps (`evaluation/evalset/evalset.go:19-31`, `evaluation/evalset/evalcase.go:19-51`, `evaluation/evalset/evalcase.go:97-120`).
- Eval outputs mirror the inputs: `EvalSetResult` aggregates `EvalCaseResult`s plus a multi-run `Summary`, each case records `score`, `finalEvalStatus`, overall and per-invocation metric results, session/user IDs, and `InferenceStats` with duration and token usage (`evaluation/evalresult/evalresult.go:25-48`, `evaluation/evalresult/evalresult.go:50-74`, `evaluation/evalresult/evalresult.go:76-119`).
- Scoring is criterion-driven: `EvalMetric` binds `metricName`, `evaluatorName`, `threshold`, and a `Criterion` of tool-trajectory / final-response / LLM-judge checks, and typed details ride in `score.Value` (`numeric` / `boolean` / `categorical`) with status `unknown` / `passed` / `failed` / `not_evaluated` (`evaluation/metric/metric.go:19-27`, `evaluation/metric/criterion/criterion.go:19-27`, `evaluation/score/score.go:12-37`, `evaluation/status/status.go:13-25`).
- The `Evaluator` interface (`Name` / `Description` / `Evaluate(actuals, expecteds, evalMetric)`) returns `EvaluateResult{overallScore, overallStatus, perInvocationResults}` with typed `ScoreResult` details (`evaluation/evaluator/evaluator.go:23-32`, `evaluation/evaluator/evaluator.go:34-80`).
- `AgentEvaluator.Evaluate(ctx, evalSetID, opt...)` is built by `New(appName, runner, opt...)` with in-memory set/result/metric managers and fresh registries by default, and fans work out to a two-phase `service.Service` (`Inference` then `Evaluate`) (`evaluation/evaluation.go:42-51`, `evaluation/options.go:62-78`, `evaluation/service/service.go:23-33`).
- `service.Service` splits work into `Inference(request{appName, evalSetId, evalCaseIds})` returning per-case inferences, expected inferences, session/user IDs, status, and stats, and `Evaluate(request{inferenceResults, evaluateConfig{evalMetrics}})` returning an `EvalSetRunResult` (`evaluation/service/service.go:35-102`).
- `event.Event` embeds `*model.Response` and adds `requestID`, `invocationId`, parent-invocation correlation (`parentInvocationId` + `ParentMetadata` with `triggerType` / `triggerId` / `triggerName`), `branch`, `tag`, `stateDelta`, namespaced `extensions`, non-serialized `structuredOutput` / `executionTrace`, and `run_outcome` (`cancelled` / `timed_out`); `Clone()` deep-copies with a fresh UUID and `WithTag` appends via `;` (`event/event.go:61-96`, `event/event.go:98-175`, `event/event.go:177-207`, `event/event.go:219-260`, `event/options.go:68-77`).

---

## Eval sets, cases, and invocations

`EvalSet` is the stored test suite (`evaluation/evalset/evalset.go:19-31`):

```go
type EvalSet struct {
	EvalSetID string `json:"evalSetId,omitempty"`
	Name string `json:"name,omitempty"`
	Description string `json:"description,omitempty"`
	EvalCases []*EvalCase `json:"evalCases,omitempty"`
	CreationTimestamp *epochtime.EpochTime `json:"creationTimestamp,omitempty"`
}
```

The manager contract is full CRUD plus case CRUD (`evaluation/evalset/evalset.go:33-53`): `Get`, `Create`, `List`, `Delete`, `GetCase`, `AddCase`, `UpdateCase`, `DeleteCase`, `Close`.

`EvalMode` selects interpretation (`evaluation/evalset/evalcase.go:19-27`):

```go
const (
	EvalModeDefault EvalMode = ""
	EvalModeTrace EvalMode = "trace"
)
```

`EvalModeTrace` means the case conversation already contains the actual trace output. Each `EvalCase` carries `evalId`, `evalMode`, `expectedRunnerEnabled`, per-case `contextMessages`, `conversation`, an optional `conversationScenario` (simulated multi-turn plan with `driver`, `startingPrompt`, `conversationPlan`, `stopSignal`, `maxAllowedInvocations`), `actualConversation` aligned by turn, `sessionInput`, case-level `rubrics`, and `creationTimestamp` (`evaluation/evalset/evalcase.go:29-51`, `evaluation/evalset/evalcase.go:73-85`).

Each `Invocation` records one turn (`evaluation/evalset/evalcase.go:97-120`):

```go
type Invocation struct {
	InvocationID string `json:"invocationId,omitempty"`
	MetricNames []string `json:"metricNames,omitempty"`
	ContextMessages []*model.Message `json:"contextMessages,omitempty"`
	UserContent *model.Message `json:"userContent,omitempty"`
	FinalResponse *model.Message `json:"finalResponse,omitempty"`
	Tools []*Tool `json:"tools,omitempty"`
	ToolMock *toolmock.ToolMock `json:"toolMock,omitempty"`
	IntermediateResponses []*model.Message `json:"intermediateResponses,omitempty"`
	CreationTimestamp *epochtime.EpochTime `json:"creationTimestamp,omitempty"`
	ExecutionTrace *trace.Trace `json:"executionTrace,omitempty"`
}
```

`MetricNames` selects metrics for the invocation; when empty, metrics that do not require explicit selection apply (`evaluation/evalset/evalcase.go:101-103`). `Tool` is `{id, name, arguments, result}` and `SessionInput` is `{appName, userId, state}` (`evaluation/evalset/evalcase.go:122-138`).

Timestamps use `epochtime.EpochTime`, a `time.Time` wrapper marshalled as Unix seconds (float), with zero time encoded as literal `0` (`evaluation/epochtime/epochtime.go:25-35`):

```go
type EpochTime struct{ time.Time }
```

## Eval results and result managers

`EvalSetResult` is the persisted outcome of evaluating a whole set (`evaluation/evalresult/evalresult.go:25-39`): `evalSetResultId`, `evalSetResultName`, `evalSetId`, `evalCaseResults`, multi-run `summary`, and `creationTimestamp`. `InferenceStats` measures the actual agent run: `duration` plus `tokenUsage` (`evaluation/evalresult/evalresult.go:41-48`).

Per case, `EvalCaseResult` stores `evalSetId`, `evalId`, `runId`, aggregate `score`, `finalEvalStatus`, `errorMessage`, `overallEvalMetricResults`, per-invocation `evalMetricResultPerInvocation` (each pairing `actualInvocation` with `expectedInvocation`), `sessionId`, `userId`, and `inferenceStats` (`evaluation/evalresult/evalresult.go:50-74`). Each `EvalMetricResult` carries `metricName`, `score`, `evalStatus`, `threshold`, `criterion`, and `details` (`reason`, `score`, typed `value`, `rubricScores`); judge-model rubric items are `{id, reason, score}` (`evaluation/evalresult/evalresult.go:76-119`).

The `evalresult.Manager` contract is `Save` / `Get` / `List` / `Close` (`evaluation/evalresult/evalresult.go:121-131`).

## Metrics, criteria, scores, and status

`EvalMetric` binds a name to an evaluator and its pass bar (`evaluation/metric/metric.go:19-27`):

```go
type EvalMetric struct {
	MetricName string `json:"metricName,omitempty"`
	EvaluatorName string `json:"evaluatorName,omitempty"`
	Threshold float64 `json:"threshold,omitempty"`
	Criterion *criterion.Criterion `json:"criterion,omitempty"`
	Extension any `json:"extension,omitempty"`
	RequireExplicitSelection bool `json:"requireExplicitSelection,omitempty"`
}
```

`RequireExplicitSelection=true` means the metric is opt-in per invocation rather than on by default. Metric managers (`List` / `Get` / `Add` / `Delete` / `Update` / `Close`) are defined on the same contract (`evaluation/metric/metric.go:29-43`).

`Criterion` bundles the three check families (`evaluation/metric/criterion/criterion.go:19-27`):

```go
type Criterion struct {
	ToolTrajectory *tooltrajectory.ToolTrajectoryCriterion `json:"toolTrajectory,omitempty"`
	FinalResponse *finalresponse.FinalResponseCriterion `json:"finalResponse,omitempty"`
	LLMJudge *llm.LLMCriterion `json:"llmJudge,omitempty"`
}
```

Typed score detail is `score.Value` (`evaluation/score/score.go:24-37`): `kind` selects one of `numeric (*float64)`, `boolean (*bool)`, `categorical (string)`, so zero/false remain representable. Case-level statuses are `unknown`, `passed`, `failed`, `not_evaluated` (`evaluation/status/status.go:16-25`).

## Evaluators

The evaluator contract compares actual vs expected invocation lists under one metric (`evaluation/evaluator/evaluator.go:23-32`):

```go
type Evaluator interface {
	Name() string
	Description() string
	Evaluate(ctx context.Context, actuals, expecteds []*evalset.Invocation,
		evalMetric *metric.EvalMetric) (*EvaluateResult, error)
}
```

Results are `EvaluateResult{overallScore, overallStatus, perInvocationResults}` with per-invocation `{actualInvocation, expectedInvocation, score, status, details{reason, score, value, rubricScores}}`, plus a `ScoreResult{reason, score, value, rubricScores}` scorer shape (`evaluation/evaluator/evaluator.go:34-80`).

Evaluator implementations register in `evaluator/registry.Registry`; the default evaluation options wire an in-memory eval-set manager, in-memory eval-result manager, in-memory metric manager, and fresh evaluator plus metric registries (`evaluation/options.go:62-78`).

## Orchestration: evaluator, service, and options

`AgentEvaluator` is the top-level entry point (`evaluation/evaluation.go:42-51`):

```go
func New(appName string, runner runner.Runner, opt ...Option) (AgentEvaluator, error)
type AgentEvaluator interface {
	Evaluate(ctx context.Context, evalSetID string, opt ...Option) (*EvaluationResult, error)
	Close() error
}
```

`New` rejects a nil runner, applies options, and when no explicit eval service is supplied composes a local eval service from the configured set/result managers, registries, expected/tool-mock runners, parallelism flags, user simulator, aggregator, and callbacks (`evaluation/evaluation.go:50-120`).

Key `evaluation.Option` defaults (`evaluation/options.go:62-78`):

| Option | Effect |
|---|---|
| `WithEvalSetManager` / `WithEvalResultManager` / `WithMetricManager` | Inject managers (defaults are in-memory) |
| `WithRegistry` / `WithMetricRegistry` | Inject evaluator / metric-function registries (defaults are fresh registries) |

The service splits work in two phases (`evaluation/service/service.go:23-33`): `Inference(ctx, *InferenceRequest{appName, evalSetId, evalCaseIds})` returns per-case `InferenceResult`s (inferences, expected inferences, session/user IDs, status, error, stats, traces), and `Evaluate(ctx, *EvaluateRequest{inferenceResults, evaluateConfig{evalMetrics}})` returns an `EvalSetRunResult` (`evaluation/service/service.go:35-102`).

## Events

`Event` is the unit of agent communication (`event/event.go:98-175`): it embeds `*model.Response` and adds `run_outcome`, `requestID`, `invocationId`, `parentInvocationId`, `parentMetadata`, `author`, `id`, `timestamp`, `branch`, `tag`, `requiresCompletion`, `longRunningToolIDs`, `stateDelta`, `extensions`, non-serialized `structuredOutput` / `executionTrace`, `actions` (currently `skipSummarization`), `filterKey`, and `version`. `RunOutcome` is `cancelled` or `timed_out` on runner-completion events (`event/event.go:177-192`).

Parent correlation handles fan-out to sub-agents (`event/event.go:61-96`): `ParentInvocationMetadata{triggerType, triggerId, triggerName}` with `triggerType` of `tool_call`, `transfer`, or `dynamic_workflow`, so parallel calls to the same sub-agent stay distinguishable. Tag constants include `code_execution_code`, `code_execution_result`, and `transfer`; `ContainsTag` splits on `;` (`event/event.go:46-59`, `event/event.go:194-207`).

Construction and copying: `New` takes an invocation ID and author (seen in `event/event_bench_test.go:385`), with functional options (`event/options.go:19-77`), and `Clone()` deep-copies (`event/event.go:219-260`):

```go
func (e *Event) Clone() *Event
```

`Clone()` deep-copies response, trace, state deltas, extensions, and actions, assigns a fresh UUID, stamps `CurrentVersion`, and backfills legacy `filterKey` from `branch`. Options:

| Option | Effect |
|---|---|
| `WithBranch` / `WithResponse` / `WithObject` / `WithStateDelta` | Direct field setters |
| `WithStructuredOutputPayload` | In-memory typed payload (never serialized) |
| `WithSkipSummarization` | Sets `actions.skipSummarization` |
| `WithTag` | Appends with `TagDelimiter` (`;`) |
| `WithExtension` / `SetExtension` / `GetExtension[T]` | Namespaced JSON metadata round-trip |

**Covers:** `evaluation/epochtime`, `evaluation/evalset`, `evaluation/evalresult`, `evaluation/evaluation.go`, `evaluation/options.go`, `evaluation/evaluator`, `evaluation/metric` (incl. `criterion`), `evaluation/score`, `evaluation/service`, `evaluation/status`, `event/`

*Coverage note: the chunk renders very long files (e.g. `evaluation/evaluation_test.go`, `evaluation/service/local/local_test.go`, parts of `evaluation/evaluation.go` beyond the constructor and `event/event.go` beyond `Clone`) with truncated bodies; no claims above rely on the cut portions.*
