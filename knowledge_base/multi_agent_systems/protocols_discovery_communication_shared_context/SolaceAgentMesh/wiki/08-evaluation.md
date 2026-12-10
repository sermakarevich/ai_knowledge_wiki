> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluation
**In one sentence:** The `evaluation/` component runs scripted test suites against live or remote agent meshes, scores every run with tool-match, ROUGE response-match and LLM-judge evaluators, and renders an HTML benchmark report.
## Key points
- Orchestrates end-to-end suites via `sam eval <suite.json>` and `make test-eval-local`, which creates a Python 3.12 venv, installs the project, and runs local eval tests (evaluation/README.md:19-28, evaluation/README.md:46-50).
- Scores each run with three pluggable `EvaluationStrategy.evaluate(test_case, summary_data)` implementations: `ToolMatchEvaluator`, `ResponseMatchEvaluator`, and `LLMEvaluator` (evaluation/evaluator.py:295-303, evaluation/evaluator.py:306-330, evaluation/evaluator.py:333-363, evaluation/evaluator.py:366-415).
- Executes tests against a live mesh by starting `solace_ai_connector.main` as a subprocess with `agent_configs`, polling `/health`, submitting to `/api/v2/tasks`, and tracking `run_count` repeats (evaluation/run.py:3329-3342, evaluation/run.py:3354-3382, evaluation/run.py:3439-3467, evaluation/shared/test_suite_loader.py:4135-4136).
- Captures broker traffic with `Subscriber` on `{namespace}/a2a/v1/>`, filtering `llm_invocation` / `llm_response` / `agent_progress_update` parts and mapping topics to `agent_request` / `gateway_status` / `gateway_response` (evaluation/subscriber.py:4323-4331, evaluation/subscriber.py:4483-4503, evaluation/subscriber.py:4519-4528).
- Organizes raw `full_messages.json` into per-run directories via four-step `TaskIdExtractor` and builds `RunSummary` records with `tool_calls`, `input_artifacts`, `output_artifacts`, and `duration_seconds` (evaluation/message_organizer.py:536-565, evaluation/message_organizer.py:673-717, evaluation/summary_builder.py:4702-4762).
- Validates all inputs with Pydantic: `TestCase`, `TestSuiteConfiguration`, `BrokerConfig`, `EvaluationOptions`, plus `resolve_env_vars` / `get_local_base_url` helpers (evaluation/shared/test_case_loader.py:3876-3887, evaluation/shared/test_suite_loader.py:4127-4175, evaluation/shared/helpers.py:3773-3799).
- Aggregates `results.json` + `stats.json` into `EvaluationMetrics` / `ModelPerformance` / `ChartConfiguration` and inlines `report/` templates, CSS, and modal JS into `report.html` (evaluation/report_data_processor.py:2554-2581, evaluation/report_data_processor.py:2657-2686, evaluation/report_generator.py:2896-2905, evaluation/report_generator.py:3020-3043).
---
## Runner (`run.py`)
Runs the whole suite: config load, backend bootstrap, process management, task submission, and fan-out over test cases × runs (evaluation/run.py:3208-3246, evaluation/run.py:3541-3554).

Verbatim entry helpers:

```python
def _ensure_eval_backend_config_exists():
    """Checks for eval_backend.yaml and creates it from a template if missing."""
    project_root = Path.cwd()
    configs_dir = project_root / ".configs"
    eval_backend_config_path = configs_dir / "eval_backend.yaml"
```

```python
def _ensure_sam_rest_gateway_installed():
    """Checks if the sam-rest-gateway package is installed for local evaluation."""
```

```python
command = [sys.executable, "-m", "solace_ai_connector.main", *agent_files]
```

```python
self.namespace = f"eval-{uuid.uuid4()}"
os.environ["NAMESPACE"] = self.namespace
```
(evaluation/run.py:3256-3263, evaluation/run.py:3316-3326, evaluation/run.py:3357-3370)

`TestRun` parameters (evaluation/run.py:3329-3342):

```python
@dataclass
class TestRun:
    agent: str
    query: str
    artifacts: list[str]
    wait_time: int
    test_case_file: str
    run_num: int
```

`TaskService.submit_task` signature (evaluation/run.py:3439-3441):

```python
def submit_task(
    self, agent_name: str, message: str, artifact_paths: list[str] | None = None
) -> str | None:
```

It posts `{"agent_name": agent_name, "prompt": message}` to `{base_url}/api/v2/tasks`, adds `Authorization: Bearer {EVAL_AUTH_TOKEN}` when `config.remote` is set, enforces `MAX_ARTIFACT_SIZE_MB`, and returns `response.json()["taskId"]` (evaluation/run.py:3443-3473, evaluation/shared/constants.py:3680).

`ProcessManager.start_services()` sets `SOLACE_BROKER_{HOST,VPN_NAME,USERNAME,PASSWORD}` from `config.broker`, polls `{base_url}/health` until `200` or `DEFAULT_STARTUP_WAIT_TIME` (60) expires, and `stop_services()` terminates subscriber then subprocess (evaluation/run.py:3360-3405, evaluation/run.py:3407-3425, evaluation/shared/constants.py:3664).

## Scoring strategies (`evaluator.py`)
Defines result containers plus three evaluators behind `EvaluationStrategy.evaluate(test_case, summary_data)` (evaluation/evaluator.py:295-303).

```python
@dataclass
class EvaluationResult:
    run_number: int
    test_case_id: str
    test_case_path: str
    tool_match_score: float | None = None
    response_match_score: float | None = None
    llm_eval_score: float | None = None
    llm_eval_reasoning: str | None = None
    duration_seconds: float | None = None
    errors: list[str] = field(default_factory=list)
```
(evaluation/evaluator.py:108-121)

`ScoreStatistics.from_scores(scores)` returns `average` plus `distribution{min,q1,q2,q3,max}` via `numpy.mean/min/percentile/median/max`, defaulting to all `0.0` when empty; `TestCaseResults` and `ModelResults` wrap runs with `to_dict()` for JSON output (evaluation/evaluator.py:150-174, evaluation/evaluator.py:178-208, evaluation/evaluator.py:212-225).

| Evaluator | Inputs read | Score rule |
|---|---|---|
| `ToolMatchEvaluator` | `test_case["evaluation"]["expected_tools"]`, `summary_data["tool_calls"][*]["tool_name"]` | `len(expected ∩ actual)/len(expected)`; `1.0` when `expected_set` empty; `None` on `KeyError/TypeError` (evaluation/evaluator.py:309-330) |
| `ResponseMatchEvaluator` | `test_case["evaluation"]["expected_response"]`, `summary_data["final_message"]` | `0.2*rouge-1.f + 0.3*rouge-2.f + 0.5*rouge-l.f`; `0.0` when either side empty or on error (evaluation/evaluator.py:339-363) |
| `LLMEvaluator` | `query`, `expected_response`, `actual_response`, `criterion`, `input_artifacts`, `output_artifacts` | `litellm.completion(model, messages=[{"role":"user","content":prompt}], api_key, base_url)` then `_extract_score` / `_extract_reasoning`; `None` on exception (evaluation/evaluator.py:379-415) |

`LLMEvaluator.__init__(llm_config)` requires exact keys (evaluation/evaluator.py:369-377):

```python
self.model = llm_config.get("LLM_SERVICE_PLANNING_MODEL_NAME")
self.api_key = llm_config.get("LLM_SERVICE_API_KEY")
self.api_base = llm_config.get("LLM_SERVICE_ENDPOINT")
```

Prompt format (evaluation/evaluator.py:427-439):

```
Original Query: {query}
Expected Response: {expected_response}
Actual Response: {actual_response}
Criterion: {criterion}
Input Artifacts: {input_artifacts}
Output Artifacts: {output_artifacts}
...
Score: [0.0-1.0]
Reasoning: [Your detailed explanation ...]
```

## Capture pipeline (`subscriber.py`, `message_organizer.py`, `summary_builder.py`)
`subscriber.py` subscribes, filters, tracks completion, and saves `full_messages.json` (evaluation/subscriber.py:4262-4293, evaluation/subscriber.py:4623-4640).

```python
@dataclass
class SubscriptionConfig:
    namespace: str
    allowed_topic_infixes: list[str] = field(default_factory=lambda: ALLOWED_TOPIC_INFIXES)
    blocked_topic_infixes: list[str] = field(default_factory=lambda: BLOCKED_TOPIC_INFIXES)
    message_timeout: int = MESSAGE_TIMEOUT
    filter_non_final_status: bool = True
    remove_config_keys: bool = False
```
(evaluation/subscriber.py:4297-4309)

```python
@property
def topic_pattern(self) -> str:
    return f"{self.namespace}/a2a/v1/>"
```
(evaluation/subscriber.py:4323-4325)

Topic filtering keeps everything except `BLOCKED_TOPIC_INFIXES` (`/discovery/`), and `MessageProcessor` drops parts of type `llm_invocation`, `llm_response`, `agent_progress_update` when `filter_non_final_status` is true (evaluation/subscriber.py:4327-4330, evaluation/subscriber.py:4483-4503, evaluation/shared/constants.py:3688-3694).

`TaskTracker.handle_task_completion(topic)` extracts `topic.split("/")[-1]` when `"response" in topic`, removes it from `active_tasks`, and sets `wave_complete_event` when empty (evaluation/subscriber.py:4549-4585, evaluation/subscriber.py:4587-4592).

`message_organizer.py` categorizes `task_mappings.json` + `full_messages.json` into run directories (evaluation/message_organizer.py:450-465, evaluation/message_organizer.py:673-717).

```python
@dataclass
class TaskMessage:
    topic: str
    payload: dict[str, any]
    task_id: str | None = None
    parent_task_id: str | None = None
```
(evaluation/message_organizer.py:469-475)

Extraction order in `TaskIdExtractor.extract_task_id` (evaluation/message_organizer.py:536-565):

1. `_extract_from_subtask_delegation` — `payload.params.message.metadata.parentTaskId` + `payload.id` (evaluation/message_organizer.py:567-581)
2. `_extract_from_toplevel_id` — `payload.id` (evaluation/message_organizer.py:583-590)
3. `_extract_from_result_object` — `payload.result.taskId` (evaluation/message_organizer.py:592-601)
4. `_extract_from_topic` — last topic segment starting with `gdk-task-` (evaluation/message_organizer.py:603-616)

`summary_builder.py` turns per-run messages into `RunSummary` with `tool_calls: list[ToolCall]`, `input_artifacts`, `output_artifacts: list[ArtifactInfo]`, `time_metrics: TimeMetrics`, `final_status`, `final_message`, `errors` (evaluation/summary_builder.py:4668-4675, evaluation/summary_builder.py:4679-4689, evaluation/summary_builder.py:4693-4698, evaluation/summary_builder.py:4702-4762). Namespace/agent come from `^([^/]+)/a2a/v1/agent/request/([^/]+)$` on the first topic; start time from `"Request received by gateway at: "` text and end time from `payload.result.status.timestamp` (evaluation/summary_builder.py:4947-4960, evaluation/summary_builder.py:4881-4940).

## Shared config and validation (`shared/`)
Pydantic loaders plus constants, exceptions, and env helpers (evaluation/shared/__init__.py:3561-3652).

| Symbol | Value / rule |
|---|---|
| `DEFAULT_STARTUP_WAIT_TIME` | `60` (evaluation/shared/constants.py:3664) |
| `DEFAULT_TEST_TIMEOUT` / `DEFAULT_WAIT_TIME` | `60` (evaluation/shared/constants.py:3665-3669) |
| `DEFAULT_RUN_COUNT` / `DEFAULT_WORKERS` / `MAX_WORKERS` | `1` / `4` / `8` (evaluation/shared/constants.py:3672-3674) |
| `DEFAULT_CATEGORY` / `DEFAULT_DESCRIPTION` | `"Other"` / `"No description provided."` (evaluation/shared/constants.py:3677-3678) |
| `MAX_WAIT_TIME` / `MAX_ARTIFACT_SIZE_MB` | `300` / `10` (evaluation/shared/constants.py:3679-3680) |
| `BROKER_REQUIRED_FIELDS` | `["host","vpn_name","username","password"]` (evaluation/shared/constants.py:3683) |
| `REMOTE_REQUIRED_FIELDS` | `["EVAL_REMOTE_URL","EVAL_NAMESPACE"]` (evaluation/shared/constants.py:3684) |
| `ALLOWED_TOPIC_INFIXES` | `["/agent/request/","/gateway/status/","/gateway/response/"]` (evaluation/shared/constants.py:3688-3692) |
| `BLOCKED_TOPIC_INFIXES` / `MESSAGE_TIMEOUT` | `["/discovery/"]` / `1000` (evaluation/shared/constants.py:3693-3694) |

```python
def get_local_base_url() -> str:
    host = os.getenv("REST_API_HOST", "0.0.0.0")
    port = os.getenv("REST_API_PORT", "8080")
    return f"http://{host}:{port}"
```
(evaluation/shared/helpers.py:3773-3780)

`resolve_env_vars(data)` rewrites keys ending in `_VAR` by looking up `os.getenv(value)` (evaluation/shared/helpers.py:3783-3799).

`TestCase` fields (evaluation/shared/test_case_loader.py:3876-3887):

```python
test_case_id: str = Field(..., min_length=1)
query: str = Field(..., min_length=1)
target_agent: str = Field(..., min_length=1)
category: str = DEFAULT_CATEGORY
description: str = DEFAULT_DESCRIPTION
wait_time: int = Field(DEFAULT_WAIT_TIME, gt=0, le=MAX_WAIT_TIME)
artifacts: list[Artifact] = Field(default_factory=list)
evaluation: Evaluation = Field(default_factory=Evaluation)
```

`Artifact` is `artifact_type: Literal["file","url","text"]` (alias `type`) plus non-empty `path`, rejecting absolute or `..` paths for `file` type; `Evaluation` holds `expected_tools: list[str]`, `expected_response: str`, `criterion: str` (evaluation/shared/test_case_loader.py:3834-3865).

`TestSuiteConfiguration` aliases (evaluation/shared/test_suite_loader.py:4127-4137):

| Field | Alias | Default |
|---|---|---|
| `agent_configs` | `agents` | `None`, `min_length=1` |
| `model_configurations` | `llm_models` | `None`, `min_length=1` |
| `remote` | — | `None` |
| `test_case_files` | `test_cases` | required, `min_length=1` |
| `results_directory` | `results_dir_name` | required |
| `run_count` | `runs` | `DEFAULT_RUN_COUNT` (`ge=1`) |
| `workers` | — | `DEFAULT_WORKERS` (`ge=1, le=MAX_WORKERS`) |
| `evaluation_options` | `evaluation_settings` | `EvaluationOptions()` |

It auto-appends `<cwd>/.configs/eval_backend.yaml` when missing, forbids mixing `remote` with `agents`/`llm_models`, and requires `REMOTE_REQUIRED_FIELDS` for remote mode (evaluation/shared/test_suite_loader.py:4149-4175). `EvaluationOptions` is `tool_matching_enabled: bool=True`, `response_matching_enabled: bool=True`, `llm_evaluation_enabled: bool=False`, requiring `llm_evaluator_environment` with `LLM_SERVICE_PLANNING_MODEL_NAME`, `LLM_SERVICE_ENDPOINT`, `LLM_SERVICE_API_KEY` when enabled (evaluation/shared/test_suite_loader.py:4103-4124).

## Report backend (`report_data_processor.py`, `report_generator.py`)
`report_data_processor.py` reads `<results_dir>/<model>/results.json` and `stats.json`, prefers `run.llm_eval.score` over `run.response_match`, counts success as `score >= 0.7`, and estimates `test_count * 0.02` cost (evaluation/report_data_processor.py:2657-2686, evaluation/report_data_processor.py:2692-2729).

```python
@dataclass
class EvaluationMetrics:
    models: list[str] = field(default_factory=list)
    total_execution_time: float | None = None
    total_execution_time_formatted: str = "Not available"
    runs: str = "Not available"
    total_tests: int = 0
    duration: str = "Not available"
```
(evaluation/report_data_processor.py:2554-2569)

`format_execution_time(total_time)` returns `(f"{minutes}m {seconds}s", f"{minutes} minutes {seconds} seconds")`; run counts use `Counter(all_run_counts).most_common(1)` as `"{n} run(s) per test case"` (evaluation/report_data_processor.py:2731-2771).

`report_generator.py` writes `results_dir/report.html` from `report/templates/header.html|footer.html` plus `report/benchmark_info.html`, `chart_section.html`, `detailed_breakdown.html`, `modal.html`, `performance_metrics_styles.css`, `modal_styles.css`, `modal_script.js`, `modal_chart_functions.js`, replacing `{{TIMESTAMP}}`, `{{RUNS}}`, `{{TOTAL_TESTS}}`, `{{DURATION}}`, `{{MODEL_TAGS}}`, `{{TEST_CASES_LIST}}`, `{categories_data}`, `{chart_datasets_data}` (evaluation/report_generator.py:2896-2905, evaluation/report_generator.py:3020-3043, evaluation/report/benchmark_info.html:795-830, evaluation/report/chart_section.html:855-858).

## Report frontend (`report/`)
Static Chart.js UI: grouped bar chart of `LLM Evaluation Scores by Category` (y `0.0-1.0`, x `Task Categories`), per-test modal with `Response Scores by Model` / `Tool Scores by Model` bar↔boxplot flip (`Show Quartiles` / `Show Bar Chart`), `Filter by Model` select, and `Individual Run Details` showing `Response/Tool/LLM Eval` plus `Execution Time` (evaluation/report/chart_section.html:860-975, evaluation/report/modal.html:1015-1072, evaluation/report/modal_script.js:1466-1504, evaluation/report/modal_script.js:1578-1690). Score colors are `>=0.7` green (`#27ae60`), `0.4-0.69` orange (`#f39c12`), `<0.4` red (`#e74c3c`) (evaluation/report/templates/header.html:2407-2417).

## How to run
```bash
make test-eval-local
pip install .
pip install sam-rest-gateway
sam eval tests/evaluation/local_example.json
```
(evaluation/README.md:19-28, evaluation/README.md:34-50)

| Env var | Purpose |
|---|---|
| `SOLACE_BROKER_URL` / `SOLACE_BROKER_USERNAME` / `SOLACE_BROKER_PASSWORD` / `SOLACE_BROKER_VPN` | Broker connection for tests (evaluation/README.md:60-65) |
| `LLM_SERVICE_ENDPOINT` / `LLM_SERVICE_API_KEY` | LLM-judge endpoint when `llm_evaluator.enabled` (evaluation/README.md:69-74, evaluation/shared/test_suite_loader.py:4117-4123) |

Truncated in chunk `08-evaluation.md`, contents not fully visible here: `evaluation/evaluator.py`, `evaluation/message_organizer.py`, `evaluation/report/modal_chart_functions.js`, `evaluation/report_data_processor.py`, `evaluation/report_generator.py`, `evaluation/run.py`, `evaluation/subscriber.py`, `evaluation/summary_builder.py` — claims above use only the visible excerpts.

**Covers:** `evaluation/` — `evaluation/README.md`, `evaluation/evaluator.py`, `evaluation/run.py`, `evaluation/subscriber.py`, `evaluation/message_organizer.py`, `evaluation/summary_builder.py`, `evaluation/report_data_processor.py`, `evaluation/report_generator.py`, `evaluation/shared/__init__.py`, `evaluation/shared/constants.py`, `evaluation/shared/exceptions.py`, `evaluation/shared/helpers.py`, `evaluation/shared/test_case_loader.py`, `evaluation/shared/test_suite_loader.py`, `evaluation/report/benchmark_info.html`, `evaluation/report/chart_section.html`, `evaluation/report/detailed_breakdown.html`, `evaluation/report/modal.html`, `evaluation/report/modal_chart_functions.js`, `evaluation/report/modal_script.js`, `evaluation/report/modal_styles.css`, `evaluation/report/performance_metrics_styles.css`, `evaluation/report/templates/header.html`, `evaluation/report/templates/footer.html`
