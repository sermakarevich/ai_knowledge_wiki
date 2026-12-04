[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tests
**In one sentence:** The `tests` component is the repo's verification harness — a contents microbenchmark, live-backend integration suites with fixture agents and eval datasets, Cloud Run trigger E2E, and per-module unit tests with shared helpers.
## Key points
- The microbenchmark times `contents._get_contents` over a 500-event history with sizeable function-call payloads and is run via `uv run python tests/benchmarks/benchmark_contents.py` (09-tests.md:41-54, 09-tests.md:105-113).
- The integration `conftest.py` loads `tests/integration/.env`, warns on missing `GOOGLE_API_KEY` / `GOOGLE_CLOUD_PROJECT` / `GOOGLE_CLOUD_LOCATION`, and provides `agent_runner` (from an `Agent` or fixture `agent_name`) plus an autouse `llm_backend` fixture toggling `GOOGLE_GENAI_USE_ENTERPRISE` (09-tests.md:188-248).
- Backend selection is driven by `TEST_BACKEND` (`GOOGLE_AI_ONLY` | `VERTEX_ONLY` | `BOTH`, default `BOTH`), auto-parametrizing `llm_backend` unless the test marks it explicitly (09-tests.md:250-276).
- `TestRunner` wraps `Runner` with `InMemoryArtifactService`/`InMemorySessionService` under `app_name = "test_app"` / `user_id = "test_user"`, with `run(prompt)`, `new_session`, `get_events`, and `from_agent_name` importing `tests.integration.fixture.{agent_name}` and using its `root_agent` (09-tests.md:9261-9324).
- Assert helpers check agent output text and delegation: `assert_agent_says`, `assert_agent_says_in_order`, `assert_current_agent_is`, and `assert_agent_transfer_path` which scans events for `transfer_to_agent` calls and their `args['agent_name']` (09-tests.md:9177-9227).
- Unit tests mirror source areas (`agents`, `flows/llm_flows`, `tools`, `sessions`, `telemetry`, `workflow`, `models`, `evaluation`, `integrations`, `cli`, `a2a`, `live`, `memory`, `artifacts`, `auth`, ...), run under a `conftest.py` that injects fake `GOOGLE_API_KEY`/`GOOGLE_CLOUD_PROJECT`/`GOOGLE_CLOUD_LOCATION` env plus `ADK_ALLOW_WIP_FEATURES=true` across `GOOGLE_AI`/`VERTEX` setups (09-tests.md:50977-51051).
- Shared unit-test helpers in `testing_utils.py` (`create_test_agent`, `UserContent`/`ModelContent`, `create_invocation_context`, `simplify_events`) and the `_invariants.py` event-stream invariant-checker plugin underpin the unit suites (09-tests.md:158613-158700).
---
## Benchmarks
One microbenchmark, `tests/benchmarks/benchmark_contents.py` (09-tests.md:24-113):

```python
_NUM_EVENTS = 500
_PAYLOAD_SIZE = 200

@google_benchmark.register
def get_contents(state):
  events = _make_events(_NUM_EVENTS, _PAYLOAD_SIZE)
  while state:
    contents._get_contents(None, events, "agent")
```

`_make_events` builds a user `start` event plus per-step `function_call`/`function_response` pairs with `id=f"adk-call-{i}"`, `name="tool"`, and a 10-key payload of `range(payload_size)` lists (09-tests.md:58-102).

## Integration harness
`tests/integration/.env.example` defines the live-backend inputs (09-tests.md:116-129):

| Variable | Purpose |
|---|---|
| `TEST_BACKEND` | `BOTH` (default) \| `GOOGLE_AI_ONLY` \| `VERTEX_ONLY` |
| `GOOGLE_API_KEY` | ML Dev backend config |
| `GOOGLE_CLOUD_PROJECT` / `GOOGLE_CLOUD_LOCATION` | Vertex backend config |

`load_env_for_tests` warns when the `.env` file or any key is missing rather than failing at import (09-tests.md:188-212). `llm_backend` sets `GOOGLE_GENAI_USE_ENTERPRISE` to `'0'` for `GOOGLE_AI` and `'1'` otherwise, restoring the original value after the test (09-tests.md:231-248). `pytest_generate_tests` auto-parametrizes over `['GOOGLE_AI', 'VERTEX']` per `TEST_BACKEND` and raises `ValueError` on invalid values (09-tests.md:250-267).

`tests/integration/__init__.py` registers assert rewriting for `tests.integration.utils` (09-tests.md:148-152).

## Integration fixtures and eval datasets
`tests/integration/fixture/` holds one directory per scenario, each with `__init__.py` (`from . import agent`), an `agent.py` defining fixture agents, and usually `*.test.json` eval cases plus `test_config.json` (09-tests.md:296-314, 09-tests.md:868-877). Examples:

- `agent_with_config`: `google_agent_1/2/3` with `temperature` 0.1/0.2/0.5, safety settings, plus agents carrying `system_instruction`, `tools=[function]`, and `response_schema` inside `GenerateContentConfig` (09-tests.md:341-407).
- `callback_agent`: `before_agent_callback_agent`, `before_model_callback_agent`, `after_model_callback_agent` exercising `before_agent_callback` / `before_model_callback` / `after_model_callback`, e.g. `request.config.system_instruction = 'Just return 999 as response.'` (09-tests.md:926-1007).
- `context_update_test`: `update_fc(data_one, data_two, data_three, data_four, tool_context)` calling `tool_context.actions.update_state(...)` per field (09-tests.md:1054-1075).
- `bigquery_agent`: `LlmAgent` named `adk_eval_bigquery_agent` with `BigQueryToolConfig(write_mode=WriteMode.BLOCKED, ...)` and ADC credentials, run via `adk eval . simple.test.json --config_file_path=test_config.json` (09-tests.md:544-579, 09-tests.md:434-438).
- Eval thresholds, e.g. `simple.test.json` configs: `{"criteria": {"tool_trajectory_avg_score": 0.7, "response_match_score": 0.7}}` (09-tests.md:870-877).

## Integration test cases
`tests/integration/test_*.py` drive fixture agents through `TestRunner` (09-tests.md:7399-7472):

```python
@mark.parametrize("agent_runner",
    [{"agent": callback_agent.agent.before_agent_callback_agent}],
    indirect=True)
def test_before_agent_call(agent_runner: TestRunner):
  agent_runner.run("Hi.")
  assert_agent_says("End invocation event before agent call.",
      agent_name="before_agent_callback_agent", agent_runner=agent_runner)
```

Other modules cover `adk run` CLI JSONL output (`test_cli_run.py`, asserting `"Echo: hello world"` in the last JSONL line), context variables (module-level `pytest.skip`, 09-tests.md:7578-7579), single/multi/sub-agent runs, managed agents, tools, system instructions, file-driven tests, eval-case generation CLI, fixture-agent evaluation, and Vertex AI Search grounding streaming (09-tests.md:7500-7555, 09-tests.md:7629-7704, 09-tests.md:8680-9110). Model-level suites pin backends per model: gemma/Google LLM, LiteLLM with/without functions, OCI GenAI, and OpenAI (`test_openai_llm.py`, `test_openai_reasoning.py`) (09-tests.md:6980-7398, 09-tests.md:5986-6692).

## Remote trigger tests
`tests/remote/triggers/` runs E2E Pub/Sub push and Eventarc triggers against a real agent on Cloud Run in three phases — deploy agent, wire infra via Terraform (`cloud_run.tf`, `eventarc.tf`, `iam.tf`, `pubsub.tf`), run `test_trigger_pubsub.py` / `test_trigger_eventarc.py`, then clean up (09-tests.md:9335-9369, 09-tests.md:9590-10075). The test agent is a small echo deployment built with `uv build --wheel` and `gcloud run deploy` (09-tests.md:9349-9369, 09-tests.md:10076-10214).

## Unit tests by area
`tests/unittests/` mirrors the framework source tree (09-tests.md:10515-10533 for the package root). Coverage areas include:

| Area | What the tests cover |
|---|---|
| `a2a/` | event/part/request converters, round-trips, agent executor, client/server integration, agent-card builder |
| `agents/` | base/LLM/loop/parallel/sequential/managed agents, callbacks, invocation context, run config, interruptions, output keys |
| `apps/`, `artifacts/`, `auth/` | app/compaction runners, artifact service, credential services/exchangers/refreshers, auth handlers |
| `cli/` | web server, deployers, eval/agent-test runners, trigger routes/auth, CLI utils |
| `code_executors/`, `environment/` | sandbox/container/GKE/Vertex/unsafe-local executors, local environment |
| `evaluation/` | evaluators (trajectory, response-match, rubric-based, safety, efficiency), eval-set managers, user simulators, scenario generation |
| `events/`, `examples/`, `features/` | event model/actions/interrupts, example utils, feature decorator/registry |
| `flows/llm_flows/` | context/contents/compaction/caching, core model-call/resume/finalizer, prompt/instructions/schema, tool calling/parallelism/confirmation, callbacks, telemetry, streaming |
| `integrations/` | bigquery, firestore, gcs, redis, mongodb, spanner, pubsub, eventarc, openai/oci/litellm-side models, livekit, eleven_labs, vmaas, slack, skills/agent registries |
| `live/`, `memory/`, `models/` | live request queue/transcription/cascade, memory services, Gemini/Gemma/Anthropic/LiteLLM/Apigee/fallback models, `LlmRequest`/`LlmResponse` |
| `optimization/`, `planners/`, `platform/`, `plugins/` | prompt optimizers, `PlanReActPlanner`, random/time/uuid, plugin manager/tracing/logging/retry plugins |
| `runners/`, `scripts/`, `sessions/` | pause/resume/rewind/debug runners, doc/compliance/precommit checks, session service + migrations |
| `skills/`, `streaming/`, `telemetry/` | skill utils/models/prompt, streaming configs/audio/tool events, spans/metrics/semconv + golden JSONs + functional goldens |
| `tools/`, `utils/`, `workflow/` | function/agent/MCP/OpenAPI/retrieval/spanner/Bigtable tools, callable/schema/JSON/telemetry utils, graph/node runners, replay, HITL, concurrency |

Scale is large: e.g. `test_runners.py` (6258 lines), `test_anthropic_llm.py` (4418 lines), `test_base_llm_flow.py` (3778 lines), `test_artifact_service.py` (3991 lines) (09-tests.md:156279-157294, 09-tests.md:104998-105370, 09-tests.md:74215-74576, 09-tests.md:27966-28372).

## Shared unit-test utilities
`tests/unittests/conftest.py` injects fake credentials per backend setup (09-tests.md:50977-50994):

```python
_ENV_VARS = {
    'GOOGLE_API_KEY': 'fake_google_api_key',
    'GOOGLE_CLOUD_PROJECT': 'fake_google_cloud_project',
    'GOOGLE_CLOUD_LOCATION': 'fake_google_cloud_location',
    'ADK_ALLOW_WIP_FEATURES': 'true',
    'ADK_SUPPRESS_EXPERIMENTAL_FEATURE_WARNINGS': 'true',
}
ENV_SETUPS = {
    'GOOGLE_AI': {'GOOGLE_GENAI_USE_ENTERPRISE': '0', **_ENV_VARS},
    'VERTEX': {'GOOGLE_GENAI_USE_ENTERPRISE': '1', **_ENV_VARS},
}
```

It seeds the env at session start for module-level imports, restores it at session finish, auto-parametrizes the `env_variables` fixture, and disables GCP metadata defaults via an autouse `mock_gcp_metadata_off` fixture (except `test_gcp_metadata` modules) (09-tests.md:51020-51084). `testing_utils.py` provides `create_test_agent`, `UserContent`/`ModelContent`, `create_invocation_context` (in-memory artifact/session/memory services, `invocation_id='test_id'`), plus `simplify_events` used by integration tests (09-tests.md:158613-158700, 09-tests.md:7418-7471).

## Truncated files note
The chunk embeds 918 source files but truncates long ones inline with `(truncated, N more characters)` markers (367 occurrences); only the shown prefix was used here. Cut files include the large eval/session JSONs (`bigquery_agent/simple.test.json`, 09-tests.md:864-866; `context_update_test/successful_test.session.json`, 09-tests.md:1519-1521; `flow_complex_spark/sample.session.json`, 09-tests.md:2605; `hello_world_agent` and `home_automation_agent` test JSONs), the OCI/OpenAI integration suites (09-tests.md:6368, 09-tests.md:6690), and most long unit-test modules (converters, executors, agent config/context, compaction, artifact service, auth handlers, CLI deploy/tools-click, telemetry spans, runners, tools, workflow — e.g. 09-tests.md:11261, 09-tests.md:12252, 09-tests.md:13586, 09-tests.md:154250, 09-tests.md:157294). No claims are made about the hidden portions.

**Covers:** `tests/benchmarks/`, `tests/integration/` (conftest, utils, fixture agents, eval datasets, model/backend suites), `tests/remote/triggers/`, `tests/unittests/` (per-module suites, conftest, `testing_utils.py`, `_invariants.py`)
