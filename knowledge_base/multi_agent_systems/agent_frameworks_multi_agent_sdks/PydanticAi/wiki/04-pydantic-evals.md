[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# pydantic_evals
**In one sentence:** pydantic_evals is a toolkit for evaluating stochastic (e.g. LLM/agent) functions via `Case`/`Dataset` offline runs plus an `@evaluate` online path, scored by pluggable `Evaluator`s and summarized in `EvaluationReport`s with OTel/Logfire tracing.
## Key points
- pydantic_evals evaluates arbitrary "stochastic functions" such as LLM calls and agents, is usable with non-Pydantic-AI libraries, and prioritizes type safety over domain-specific syntax (pydantic_evals/README.md (chunk:43-51)).
- The package surface is `Case`, `Dataset`, `CaseLifecycle`, `increment_eval_metric`, `set_eval_attribute` (pydantic_evals/pydantic_evals/__init__.py (chunk:142-163)).
- A `Case` carries `name`, `inputs`, `metadata`, `expected_output`, and case-level `evaluators` run in addition to dataset-level ones (pydantic_evals/pydantic_evals/dataset.py (chunk:1146-1210)).
- A `Dataset` carries `name`, `cases`, `evaluators`, and `report_evaluators`, rejects duplicate case names, and runs `evaluate(task, *, name, max_concurrency, progress, retry_task, retry_evaluators, task_name, metadata, repeat, lifecycle)` (pydantic_evals/pydantic_evals/dataset.py (chunk:1265-1334)).
- Every evaluator subclasses `Evaluator` and implements `evaluate(ctx) -> EvaluatorOutput | Awaitable[EvaluatorOutput]` (sync or async), with `evaluate_sync`/`evaluate_async` adapters (pydantic_evals/pydantic_evals/evaluators/evaluator.py (chunk:2571-2628)).
- Evaluator output is `EvaluationScalar | EvaluationReason | Mapping[str, ...]` where `EvaluationScalar = bool | int | float | str` (bools are assertions, ints/floats scores, strs labels) (pydantic_evals/pydantic_evals/evaluators/evaluator.py (chunk:2403-2426)).
- Online evaluation reuses the same `Evaluator` instances via the `@evaluate` decorator / `OnlineEvaluation` agent capability, sampling per call, dispatching in the background, emitting `gen_ai.evaluation.result` OTel events by default with optional additive `EvaluationSink`s (pydantic_evals/pydantic_evals/_online.py (chunk:240-254), pydantic_evals/pydantic_evals/online.py (chunk:3590-3613), pydantic_evals/pydantic_evals/online_capability.py (chunk:3969-4006)).
---
## Dataset and Case (`dataset.py`)
Quoted constructor signatures from `pydantic_evals/dataset.py (chunk:1183-1210, 1274-1303)`:

```python
def __init__(
    self,  # Case
    *,
    name: str | None = None,
    inputs: InputsT,
    metadata: MetadataT | None = None,
    expected_output: OutputT | None = None,
    evaluators: tuple[Evaluator[InputsT, OutputT, MetadataT], ...]
    | list[Evaluator[InputsT, OutputT, MetadataT]] = (),
): ...

def __init__(  # Dataset
    self,
    *,
    name: str,
    cases: Sequence[Case[InputsT, OutputT, MetadataT]],
    evaluators: Sequence[Evaluator[InputsT, OutputT, MetadataT]] = (),
    report_evaluators: Sequence[ReportEvaluator[InputsT, OutputT, MetadataT]] = (),
): ...
```

Evaluation entry point (chunk:1317-1334):

```python
async def evaluate(
    self,
    task: Callable[[InputsT], Awaitable[OutputT]] | Callable[[InputsT], OutputT],
    *,
    name: str | None = None,
    max_concurrency: int | None = None,
    progress: bool = True,
    retry_task: RetryConfig | None = None,
    retry_evaluators: RetryConfig | None = None,
    task_name: str | None = None,
    metadata: dict[str, Any] | None = None,
    repeat: int = 1,
    lifecycle: (
        type[CaseLifecycle[InputsT, OutputT, MetadataT]]
        | Callable[[Case[InputsT, OutputT, MetadataT]], CaseLifecycle[InputsT, OutputT, MetadataT]]
        | None
    ) = None,
) -> EvaluationReport[InputsT, OutputT, MetadataT]: ...
```

Supporting detail in-chunk: `DEFAULT_DATASET_PATH = './test_cases.yaml'`, `DEFAULT_SCHEMA_PATH_TEMPLATE = './{stem}_schema.json'` (chunk:1112-1115); `repeat > 1` builds `(case, f'{case_name} [{run_idx}/{repeat}]', case_name)` tuples (chunk:1305-1315); README quick-start uses `Case`, `Dataset`, `IsInstance`, `dataset.evaluate_sync(task)`, `report.print(include_input=True, include_output=True)` (chunk:60-103).

## Evaluator core (`evaluators/evaluator.py`, `context.py`, `spec.py`, `_base.py`, `_run_evaluator.py`)
Core types from `evaluators/evaluator.py (chunk:2403-2426, 2435-2494)`:

```python
EvaluationScalar = bool | int | Annotated[float, Field(allow_inf_nan=False)] | str
"""`int` and finite `float` are treated as scores, `str` as labels, and `bool` as assertions."""

@dataclass
class EvaluationReason:
    value: EvaluationScalar
    reason: str | None = None

EvaluatorOutput = EvaluationScalar | EvaluationReason | Mapping[str, EvaluationScalar | EvaluationReason]
```

`EvaluationResult` fields are `name`, `value`, `reason`, `source: EvaluatorSpec`, `evaluator_version: str | None` with a `downcast(*value_types)` helper that treats `bool` distinctly from `int` (chunk:2435-2476); `EvaluatorFailure` fields are `name`, `error_message`, `error_stacktrace`, `source`, `evaluator_version`, `error_type` (chunk:2479-2494). `get_evaluator_version()` defaults to `None` and is propagated to sinks so dashboards can filter retired versions (chunk:2561-2569).

`EvaluatorContext` (chunk:2298-2352) fields:

| Field | Meaning |
|---|---|
| `name: str \| None` | case name |
| `inputs` | task inputs for the case |
| `metadata` | case metadata, may be `None` |
| `expected_output` | expected output, may be `None` |
| `output` | actual task output |
| `duration: float` | task run duration |
| `_span_tree` | `SpanTree \| SpanTreeRecordingError`; `.span_tree` property raises the recording error when spans were not captured |
| `attributes: dict[str, Any]` | set via `set_eval_attribute` during the task |
| `metrics: dict[str, int \| float]` | set via `increment_eval_metric` during the task |

`EvaluatorSpec = NamedSpec`: `'MyEvaluator'` (no-arg), `{'MyEvaluator': first_arg}` (single positional), `{'MyEvaluator': {k1: v1, ...}}` (kwargs) short forms for YAML/JSON datasets (chunk:3354-3374). `BaseEvaluator` serializes via `as_spec()`/`build_serialization_arguments()`, excluding dataclass defaults, with a compact single-positional-arg tuple form (chunk:1499-1539). `run_evaluator(evaluator, ctx, retry)` wraps execution in a `logfire_span('Calling evaluator: {evaluator_name}', _span_name='evaluator: {evaluator_name}')`, validates output with `TypeAdapter[EvaluatorOutput](..., revalidate_instances='always')`, wraps scalars as `{evaluator_name: result}` plus `EvaluationReason`, and converts exceptions to `EvaluatorFailure(name, error_message, error_stacktrace, source, error_type, evaluator_version)` (chunk:1581-1660).

## Built-in case evaluators (`evaluators/common.py`, `agentic.py`, `llm_as_a_judge.py`)
Re-exported names in `evaluators/__init__.py (chunk:1380-1416)`: `Equals`, `EqualsExpected`, `Contains`, `IsInstance`, `MaxDuration`, `LLMJudge`, `GEval`, `HasMatchingSpan`, `OutputConfig`, `ToolCorrectness`, `TrajectoryMatch`, `TrajectoryOrder`, `ArgumentCorrectness`, `ArgumentMatchMode`, `ArgumentOccurrence`, `MaxToolCalls`, `MaxModelRequests`, plus `EvaluatorContext`, `Evaluator`, `EvaluationReason`, `EvaluatorFailure`, `EvaluatorOutput`, `EvaluatorSpec`, `EvaluationResult`, and report evaluators `ReportEvaluator`, `ReportEvaluatorContext`, `ConfusionMatrixEvaluator`, `KolmogorovSmirnovEvaluator`, `PrecisionRecallEvaluator`, `ROCAUCEvaluator`. (`Python` was removed; `__getattr__` raises an `ImportError` pointing at PR #2808 (chunk:1419-1424).)

| Evaluator | Behavior in chunk |
|---|---|
| `Equals(value)` | `ctx.output == self.value` (chunk:2008-2019) |
| `EqualsExpected` | `ctx.output == ctx.expected_output`, `{}` when expected is `None` (chunk:2022-2034) |
| `Contains(value, case_sensitive=True, as_strings=False)` | substring / membership / dict-subset / model-dump-subset check returning `EvaluationReason` (chunk:2048-2128) |
| `IsInstance(type_name)` | matches `type(output).__mro__` by `__name__` or `__qualname__` (chunk:2131-2150) |
| `MaxDuration(seconds: float \| timedelta)` | `timedelta(seconds=ctx.duration) <= seconds` (chunk:2153-2164) |
| `LLMJudge(rubric, model=None, include_input=False, include_expected_output=False, model_settings=None, score=False, assertion=OutputConfig(include_reason=True))` | routes to `_judge_output` / `_judge_input_output` / `_judge_output_expected` / `_judge_input_output_expected` with `allow_reasonless=True`; default judge model `'openai:gpt-5.2'` (chunk:2200-2262, 2664) |
| `HasMatchingSpan` | span-tree query evaluator (re-exported; body in truncated region, see note) |
| `GEval` | LLM-judge variant (re-exported; body in truncated region, see note) |

Agentic (span-based, deterministic, no LLM calls) evaluators read `ctx.span_tree` and return `EvaluationReason(value=False)` when spans were not captured (chunk:1683-1717):

```python
_NO_SPAN_TREE_REASON = 'No span tree available — ensure logfire/instrumentation is configured.'
```

`ToolCorrectness(expected_tools, allow_extra=False, include_failed=False, evaluation_name=None)` compares multisets via `Counter` and reports `missing tools: ...` / `unexpected tools: ...` (chunk:1872-1926). `TrajectoryOrder = Literal['exact', 'in_order', 'any_order']`: exact is 0.0/1.0, in-order is LCS F1, any-order is multiset-intersection F1 (chunk:1933-1965). Locally-executed tools only; error attempts excluded by default (`include_failed` flips it; `MaxToolCalls` counts failed by default); deferred calls (`ApprovalRequired`/`CallDeferred`) are never counted; nested sub-agent calls are counted (chunk:1698-1717). Span-name constants pinned in-chunk: `gen_ai.tool.name`, `running tool`, `running output function`, `execute_tool ` prefix, `tool_arguments`, `gen_ai.tool.call.arguments`, `pydantic_ai.tool.deferral.name`, `gen_ai.request.model` + `gen_ai.operation.name == 'chat'` (chunk:1747-1771).

LLM-judge helpers in `llm_as_a_judge.py (chunk:2652-2661)`: `judge_output`, `judge_input_output`, `judge_output_expected`, `judge_input_output_expected`, `judge_g_eval`, `set_default_judge_model`, `GradingOutput(reason, pass_, score)`, `GEvalOutput`. `GradingOutput` has `reason: str`, `pass_: bool` (alias `pass`), `score: float` (chunk:2669-2674); text-incapable judge models fall back to a reasonless `{pass: boolean}` verdict (visible in chunk:2704-2729).

## Report evaluators and reporting (`evaluators/report_evaluator.py`, `report_common.py`, `reporting/*`)
`ReportEvaluator.evaluate(ctx: ReportEvaluatorContext) -> ReportAnalysis | list[ReportAnalysis] | Awaitable[...]` with `ReportEvaluatorContext(name, report: EvaluationReport, experiment_metadata)`; case-level `Evaluator`s see one output, report evaluators see all cases and produce confusion matrices / PR curves / scalars (chunk:3315-3351). `ConfusionMatrixEvaluator(predicted_from='output', predicted_key=None, expected_from='expected_output', expected_key=None, title='Confusion Matrix')` builds `matrix[expected_idx][predicted_idx]` over sorted union labels (chunk:3092-3152). `PrecisionRecallEvaluator(score_key, positive_from, positive_key=None, score_from='scores', title='Precision-Recall Curve', n_thresholds=100)` returns `[PrecisionRecall, ScalarResult(AUC)]` with exact full-resolution AUC plus downsampled display points (chunk:3155-3214). `ROCAUCEvaluator` returns a `LinePlot` (FPR vs TPR, `x_range=(0,1)`, `y_range=(0,1)`) with ROC curve plus dashed `Random` diagonal and a `ScalarResult(AUC)` (chunk:3217-3282). Analysis types in `reporting/analyses.py (chunk:5080-5190)`: `ConfusionMatrix`, `PrecisionRecall(Point|Curve)`, `ScalarResult(title, value, unit)`, `TableResult(columns, rows)`, `LinePlot(x_label, y_label, x_range, y_range, curves, style='solid'|'dashed', step)`, as discriminated union `ReportAnalysis` on `type`.

`ReportCase` fields: `name, inputs, metadata, expected_output, output, metrics, attributes, scores: dict[str, EvaluationResult[int|float]], labels: dict[str, EvaluationResult[str]], assertions: dict[str, EvaluationResult[bool]], task_duration, total_duration, source_case_name, trace_id, span_id, evaluator_failures` (chunk:4833-4868); `ReportCaseFailure` carries `error_message` + `error_stacktrace` instead of output/scores (chunk:4870-4896); `ReportCaseGroup` (`name, inputs, metadata, expected_output, runs, failures, summary`) is a computed view via `EvaluationReport.case_groups()` and `ReportCaseAggregate.average(cases)` produces the `Averages` summary (chunk:4902-5002). Number rendering in `reporting/render_numbers.py (chunk:5219-5321)`: `default_render_number` (ints with thousands separators; floats ≥1 to ≥3 sig figs with ≥1 decimal; <1 by exponent; non-finite as `inf`/`-inf`/`nan`), `default_render_percentage`, `default_render_number_diff` (`None` when equal/non-finite; ints as `+N`; floats as `abs / relative%|multiplier`), `default_render_duration` (`µs`/`ms`/`s`), `default_render_duration_diff`.

## Online evaluation (`online.py`, `_online.py`, `online_capability.py`, `_otel_emit.py`)
`@evaluate(...)` attaches evaluators to live functions for background evaluation on production/staging traffic; same `Evaluator` classes as `Dataset.evaluate()` (chunk:3590-3613). `OnlineEvaluator` per-evaluator config (chunk:3782-3855):

| Field | Default | Meaning |
|---|---|---|
| `evaluator` | required | evaluator to run; version via `get_evaluator_version()` |
| `sample_rate: float \| Callable[[SamplingContext], float \| bool] \| None` | `None` (= config `default_sample_rate`) | run probability; callable sees inputs/metadata/`call_seed` but not output/duration |
| `max_concurrency: int` | `10` | semaphore-guarded concurrency; `< 1` raises `ValueError`; `on_max_concurrency(ctx)` fires on drops |
| `sink` | `None` (= config `default_sink`) | additive extra destination(s); bare callables auto-wrapped in `CallbackSink` |
| `on_max_concurrency` | `None` (drops silently ignored) | sync or async callback |
| `on_sampling_error` | `None` (propagate) | sync-only; skipped evaluator when set |
| `on_error: (exc, ctx, evaluator, location)` | `None` (suppressed) | covers `sink` + OTel-emit failures and `on_max_concurrency` raises |
| `run_on_errors: bool` | `False` | when `True`, the raised exception becomes `EvaluatorContext.output` |

`SamplingMode = Literal['independent', 'correlated']`: independent flips per-evaluator coins (`1-(1-r)^N` any-overhead); correlated shares one `call_seed` per call (`call_seed < rate`, any-overhead `= max(rate_i)`) (chunk:3682-3690). `SamplingContext(evaluator, inputs, metadata, call_seed: float in [0,1))` (chunk:3693-3714). `disable_evaluation()` context manager runs functions without dispatching (chunk:3746-3756). `SpanReference(trace_id, span_id)` links results to the originating span (chunk:3759-3770); `EvaluatorContextSource.fetch(span)` / `fetch_many(spans)` reconstructs contexts from stored traces (chunk:3858-3886); `run_evaluators(evaluators, context)` re-runs evaluators from stored data (chunk:3889-3912).

Private dispatch in `_online.py (chunk:212-510)`: `SinkPayload(results, failures, context, span_reference, target)` (do-not-instantiate; new fields may be added); `EvaluationSink.submit(payload)` protocol (OTel emission is the default, sinks are additive; `emit_otel_events=False` disables default emission); `CallbackSink(callback)` passes only `(results, failures, context)`; sampling via `_resolve_sample_rate[_field]` + `_should_evaluate` (bool passthrough, `>=1` always, `<=0` never, correlated `call_seed < rate` else `random.random() < rate`); `_SinkGroup` batches same-sink evaluators into one `submit()`; non-blocking semaphore acquire with `on_max_concurrency` + `_call_on_error` handling. Dispatch targets: `dispatch_async` (asyncio task, or Trio system task), `dispatch_in_background_thread`, plus `EVALUATION_DISABLED: ContextVar[bool]` and background task/thread registries (chunk:293-352).

`_otel_emit.py (chunk:520-762)` emits one `gen_ai.evaluation.result` event per `EvaluationResult`/`EvaluatorFailure` with attributes `gen_ai.evaluation.name`, `gen_ai.evaluation.score.value` / `score.label`, `gen_ai.evaluation.explanation`, `error.type`, `gen_ai.evaluation.target`, `gen_ai.evaluation.evaluator.source` (JSON-serialized `EvaluatorSpec`), `gen_ai.evaluation.evaluator.version`, plus current OTel baggage (standard attrs win); bodies are `evaluation: {name}={score}` / `evaluation: {name} failed[: msg]`; failures use `SeverityNumber.WARN`; no configured SDK means no-op drop. Score mapping: bool → `1.0/0.0` + `pass`/`fail`; int/float → value only; str → label only (chunk:737-752). `OnlineEvaluation(evaluators, config=None)` capability wraps `agent.run()` / `run_stream()` / `iter()`, samples before the run, merges config+run metadata, parses W3C `traceparent` into `SpanReference`, captures via `_task_run.run_task()`, dispatches async after completion, and on exception dispatches only `run_on_errors` evaluators with the exception as output before re-raising (chunk:3969-4098).

## Task-run, OTel span tree, lifecycle, generation, utils, packaging
`_task_run.TaskRun` accumulates `attributes: dict[str, Any]` + `metrics: dict[str, int|float]` with `record_metric` / `increment_metric` / `record_attribute`; `run_task()` context manager yields `get_eval_context_kwargs()` (`attributes`, `metrics`, `duration`, `_span_tree`), captures via `context_subtree()`, and extracts `requests` / `cost` / `gen_ai.usage.*` metrics from chat spans (`gen_ai.request.model` present; `gen_ai.operation.name == 'chat'` → `requests += 1`; `operation.cost` → `cost`; `gen_ai.usage.details.*` / `gen_ai.usage.*` numeric attrs) (chunk:782-846). `CURRENT_TASK_RUN: ContextVar[TaskRun | None]` (chunk:846).

`otel/span_tree.py (chunk:4442-4725)`: `SpanNode(name, trace_id, span_id, parent_span_id, start/end_timestamp, attributes, status='unset'|'ok'|'error')` with `duration`, `children`, `descendants` (DFS), `ancestors`, `node_key`, `from_readable_span`, `add_child`, `find/first/any_child|descendant|ancestor`, `matches(query)`; `SpanQuery` is a serializable AND-combined `TypedDict` (`name_equals/contains/matches_regex`, `has_attributes` (JSON-string and tuple-tolerant), `has_attribute_keys`, `has_status`, `min/max_duration`, `not_/and_/or_`, child/descendant/ancestor count and quantifier clauses, `stop_recursing_when`) (chunk:4473-4533). Capture via `context_subtree()` backed by a per-provider cached `_ContextInMemorySpanExporter` (SimpleSpanProcessor, `ContextVar` context id, weakref-keyed by provider id with eviction callback) or `SpanTreeRecordingError` when no provider / no `add_span_processor` / OTel missing (chunk:4155-4297, 4356-4394). `SpanTreeRecordingError(message)` serializes as `{'message', 'kind': 'span-tree-recording-error'}` dropping `__context__`/traceback (chunk:4405-4439).

`CaseLifecycle(case)` per-case hooks (chunk:3496-3584): `setup()` → task → `prepare_context(ctx)` (may enrich metrics/attributes) → evaluators → `teardown(result: ReportCase | ReportCaseFailure | None)`; `setup`/`prepare_context` exceptions become `ReportCaseFailure` (teardown still runs); `teardown` exceptions propagate. `generate_dataset(*, dataset_type, path=None, custom_evaluator_types=(), model='openai:gpt-5.2', n_examples=3, extra_instructions=None)` builds a schema via `dataset_type.model_json_schema_with_evaluators(...)`, runs an `Agent(output_type=str)` demanding pure-JSON output, parses with `dataset_type.from_text(output, fmt='json', ...)`, optionally saves with `to_file` (chunk:3412-3466). `_utils.py (chunk:849-1037)`: `Unset`/`UNSET` sentinel + `is_set`, `get_unwrapped_function_name` (unwraps partials/decorators, `Type.__call__` fallback), `get_event_loop`, `running_on_asyncio` (sniffio-aware, Trio-guest-safe), `run_until_complete` (cancels own task on interrupt without touching caller loop), `task_group_gather` (order-preserving anyio gather), warning-suppressed `logfire_span`, `otel_scope='pydantic-evals'`. `pyproject.toml (chunk:5396-5471)`: `name = "pydantic-evals"`, `requires-python = ">=3.11"`, deps `rich`, `logfire-api`, `pydantic`, `pydantic-ai-slim=={{ version }}`, `anyio`, `pyyaml`; `logfire` extra; wheel packages `["pydantic_evals"]`; `pydantic-ai-slim` workspace-sourced; MIT license (chunk:6-30).

Truncated in this chunk — contents beyond the listed chunk lines were not reviewed, do not infer: `pydantic_evals/_online.py` (cut chunk:514), `pydantic_evals/dataset.py` (cut chunk:1343), `pydantic_evals/evaluators/agentic.py` (cut chunk:1971), `pydantic_evals/evaluators/common.py` (cut chunk:2263), `pydantic_evals/evaluators/llm_as_a_judge.py` (cut chunk:2958), `pydantic_evals/evaluators/report_common.py` (cut chunk:3283), `pydantic_evals/online.py` (cut chunk:3913), `pydantic_evals/otel/_context_in_memory_span_exporter.py` (cut chunk:4353), `pydantic_evals/otel/span_tree.py` (cut chunk:4725), `pydantic_evals/reporting/__init__.py` (cut chunk:5054).

**Covers:** `pydantic_evals/README.md`, `pydantic_evals/__init__.py`, `pydantic_evals/_online.py`, `pydantic_evals/_otel_emit.py`, `pydantic_evals/_task_run.py`, `pydantic_evals/_utils.py`, `pydantic_evals/dataset.py`, `pydantic_evals/evaluators/__init__.py`, `pydantic_evals/evaluators/_base.py`, `pydantic_evals/evaluators/_run_evaluator.py`, `pydantic_evals/evaluators/agentic.py`, `pydantic_evals/evaluators/common.py`, `pydantic_evals/evaluators/context.py`, `pydantic_evals/evaluators/evaluator.py`, `pydantic_evals/evaluators/llm_as_a_judge.py`, `pydantic_evals/evaluators/report_common.py`, `pydantic_evals/evaluators/report_evaluator.py`, `pydantic_evals/evaluators/spec.py`, `pydantic_evals/generation.py`, `pydantic_evals/lifecycle.py`, `pydantic_evals/online.py`, `pydantic_evals/online_capability.py`, `pydantic_evals/otel/__init__.py`, `pydantic_evals/otel/_context_in_memory_span_exporter.py`, `pydantic_evals/otel/_context_subtree.py`, `pydantic_evals/otel/_errors.py`, `pydantic_evals/otel/span_tree.py`, `pydantic_evals/reporting/__init__.py`, `pydantic_evals/reporting/analyses.py`, `pydantic_evals/reporting/render_numbers.py`, `pydantic_evals/pyproject.toml`, `pydantic_evals/LICENSE`
