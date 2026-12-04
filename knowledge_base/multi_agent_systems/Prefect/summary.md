# Technical Analysis: PrefectHQ/prefect

**Repository:** https://github.com/PrefectHQ/prefect
**Version analyzed:** unknown
**Date:** 2026-10-10
**Wiki:** [[index]]

## 1. Overview

Prefect is a Python workflow-orchestration framework for building data pipelines: plain functions decorated with `@flow` and `@task` become scheduled, retried, cached, event-driven production workflows (README.md:62-66). The problem space is script-to-production elevation — scheduling, retries, caching, dependencies, branching, event-based automations, and observable execution without rewriting the script as DAG YAML or managing bespoke retry/state infrastructure (README.md:64-71). The repo addresses it with three surfaces: an SDK (`@flow`/`@task`, `serve()`, `pause_flow_run`, `get_client`), a self-hosted FastAPI server (or managed Prefect Cloud) as source of truth for state transitions, and a CLI plus REST API for deployments, workers, and operations (AGENTS.md:102). Workflow activity is tracked and monitored via the server UI at `http://localhost:4200` or Cloud dashboard (README.md:68, README.md:116). The primary user is the data engineer / data team automating ETL, ML, dbt, and operational pipelines in Python 3.11+ (README.md:66, README.md:79).

## 2. High-Level Architecture

```
Python SDK (@flow/@task) ──► Flow/Task engines ──► PrefectClient ──► FastAPI server (/api)
        │                          │                       │                │
        │                          ▼                       ▼                ▼
        │                   State + Result store      Events/automations   SQLAlchemy ORM (SQLite/PostgreSQL)
        │                                                                          │
        └────────────────── UI (Vue ui/ + React ui-v2/) ◄── REST + /ui-settings ────┘
                                   ▲
        Workers/Runners/Deployments (process, Docker, ECS, K8s) ──► execute flow runs
```

Data-flow narrative:

1. Authoring: user writes `@flow` (`src/prefect/flows.py:138588`) and `@task` (`src/prefect/tasks.py:208876`) functions; `src/prefect/main.py:144199` assembles the public API re-exported by `src/prefect/__init__.py:87276`.
2. Local execution: `src/prefect/flow_engine.py:137844` (2411 lines) and `src/prefect/task_engine.py:207558` (1930 lines) orchestrate flow/task runs, with `src/prefect/engine.py:133967` as legacy/generator shim (`_drive_run_flow_result` at `src/prefect/engine.py:134005`); states and results go through `src/prefect/states.py:207180` (`to_state_create` at `src/prefect/states.py:207228`, `get_state_result` at `src/prefect/states.py:207260`).
3. Deployment/scheduling: flows become deployments via `serve()` / `deploy` (e.g. `github_stars.serve(name="first-deployment", cron="* * * * *")` per README.md:125-131), validated by `schemas/prefect.yaml.schema.json:92-281` (`DeploymentConfig`) and executed by Runners, workers, and work pools.
4. Server orchestration: ~30 REST routers registered in `src/prefect/server/api/__init__.py:151163` (`flows`, `flow_runs`, `task_runs`, `deployments`, `events`, `workers`, `concurrency_limits`, …) mutate ORM models (`src/prefect/server/models/flows.py`, `flow_runs.py`, `task_runs.py`, `deployments.py`); lazy re-export via `src/prefect/server/__init__.py:151138` (`__all__ = ["models", "orchestration", "schemas", "services"]`).
5. Observation/reaction: UI (`ui/src/main.ts:1646`, `ui-v2/src/main.tsx:1` → `ui-v2/src/app.tsx:26`), events/automations (e.g. `github.pull_request.closed` → `Scheduled` in `examples/resume_flow_run_on_pr_merge.py:92`), artifacts, and concurrency-lease services surface state.

Persistent state lives server-side in PostgreSQL or SQLite via SQLAlchemy 2.0 async + Alembic (AGENTS.md:90), accessed through `src/prefect/server/models/` and `server/database/`; ephemeral client tests use a per-session `TEST_PREFECT_HOME` and opt-in `@pytest.mark.clear_db` isolation (tests/AGENTS.md:35-47, tests/conftest.py:314-319). Client-side result persistence uses `ResultRecord` metadata shipped by `to_state_create` (`src/prefect/states.py:207228`).

## 3. The Flow Abstraction

The central concept is the Flow: `class Flow(Generic[P, R]):` — "A Prefect workflow definition" (`src/prefect/flows.py:138735-138737`), created with the `@flow` decorator ("using the `@flow` decorator is preferred", `src/prefect/flows.py:138592`). Tasks are the unit of work: `@task` / `Task` (`src/prefect/tasks.py:208876`, docstring `src/prefect/tasks.py:208880`). State/result plumbing is `State` (`src/prefect/main.py:144202`), `to_state_create(state) -> StateCreate` (`src/prefect/states.py:207228`), and `get_state_result(state, raise_on_failure=True, retry_result_failure=True)` (`src/prefect/states.py:207260`), with `RESULT_READ_MAXIMUM_ATTEMPTS = 10` and `RESULT_READ_RETRY_DELAY = 0.25` (`src/prefect/states.py:207278-207279`). Named kinds/types:

- `FlowStateHook.__call__(flow, flow_run, state) -> Awaitable[None] | None` (`src/prefect/flows.py:138711`)
- `TaskRunNameCallbackWithParameters.__call__(parameters) -> str` and `StateHookCallable = Callable[[Task, TaskRun, State], ...]` (`src/prefect/tasks.py:208983-208995`)
- `FlowRunContext` / `TaskRunContext` (`src/prefect/context.py:130672`), `PrefectFlowRunFuture` / `PrefectFuture` (`src/prefect/futures.py:138876`)
- `Flow[P, R]`, `FlowDecorator`, `serve`, `aserve`, `Transaction`, `tags` assembled in `src/prefect/main.py:144202-144210`
- Schema contracts: `ConcurrencyLimitSpec {limit, collision_strategy, grace_period_seconds}` (`schemas/prefect.yaml.schema.json:11-52`), `CronSchedule {cron required, timezone, day_or default true}` (`schemas/prefect.yaml.schema.json:53-91`), `DeploymentConfig {name, version, schedule/schedules, paused, concurrency_limit, flow_name, entrypoint, parameters, build, push}` (`schemas/prefect.yaml.schema.json:92-329`)

Key query pattern (verbatim, `src/prefect/flows.py:138711-138720`):

```python
class FlowStateHook(Protocol, Generic[P, R]):
    __name__: str
    def __call__(
        self, flow: Flow[P, R], flow_run: FlowRun, state: State
    ) -> Awaitable[None] | None: ...
```

## 4. LLM / External Service Integration

Core Prefect calls no LLM. LLM use is optional and confined to examples/integrations; the runtime's external calls are Prefect server REST, databases, and integration-service APIs (AWS, GitHub, dbt, storage).

| Provider / service | Required vs optional | Evidence |
|---|---|---|
| Prefect server / Cloud REST | Required at run/observe time (`PREFECT_API_URL`, `PREFECT_API_KEY` for Cloud) | `client/README.md:10`, `client/README.md:16`; `schemas/settings.schema.json:338-438` (`APISettings`) |
| GitHub API (`httpx.get`) | Optional, example-level | `examples/hello_world.py` ETL example `httpx.get(url).json()["stargazers_count"]` (README.md:91-114) |
| AWS (boto3 S3/ECS/Batch/Secrets Manager), ECS workers, CDK | Optional per-integration (`prefect-aws`) | `AwsCredentials.get_boto3_session()`, `_get_client_cached` with `@lru_cache(maxsize=8)` (`src/integrations/prefect-aws/:3542-3579`); `ecs()` in `prefect_aws/decorators.py:3925-3931` |
| dbt Core + DuckDB via `prefect-dbt` (`PrefectDbtRunner`, `PrefectDbtSettings`) | Optional example | `examples/run_dbt_with_prefect.py:100`, `examples/run_dbt_with_prefect.py:190` |
| pydantic-ai + Anthropic `claude-sonnet-4-5-20250929` / OpenAI `gpt-4o`, MCP (`prefect-mcp-server` via `MCPServerStdio`) | Optional AI-example only | `examples/ai_database_cleanup_with_approval.py:312-325`, `examples/ai_data_analyst_with_pydantic_ai.py:368-392` |
| Telemetry (Amplitude, OTLP/Jaeger/Prometheus) | Optional/CI | `tools/write_build_info.py:19` (`AMPLITUDE_API_KEY`); `load_testing/run-server.sh:76-101` (`OTEL_*`) |

Selected env vars: `PREFECT_API_URL`, `PREFECT_API_KEY`, `PREFECT_API_AUTH_STRING`, `PREFECT_API_REQUEST_TIMEOUT` (default `60.0`, `schemas/settings.schema.json:427-435`), `PREFECT_CLIENT_MAX_RETRIES` (default `5`), `PREFECT_CLI_FAST=1` (Cyclopts toggle, `plans/2026-02-05-cli-cyclopts-migration.md:51-68`), `PREFECT_INTEGRATIONS_AWS_ECS_*` (queue `prefect-ecs-tasks-events`, `src/integrations/prefect-aws/:6073-6128`), `AMPLITUDE_API_KEY`, `PREFECT_API_DATABASE_CONNECTION_URL`, `WORKER_ID` (per-worker GCL key `gpu:<worker_id>`, `examples/per_worker_task_concurrency.py:82`).

## 5. The Flow-Run Lifecycle

1. Define flow/task — `@flow(log_prints=True) def hello(name="Marvin")` (`examples/hello_world.py:34`); `@task(retries=3, retry_delay_seconds=[2,5,15]) def fetch_page(...)` (`examples/run_api_sourced_etl.py:73`); `@materialize(asset) def fetch_raw_data/process_data/create_analytics` (`examples/atproto_dashboard_with_prefect_assets.py:63-164`).
2. Call locally — `hello()` inside `with tags("test")` registers a flow run tracking inputs/outputs/logs/state/tags (`examples/hello_world.py:49-65`); `etl(api_base, pages, per_page, output_file)` chains `fetch_page → to_dataframe → save_csv` (`examples/run_api_sourced_etl.py:126-149`); `create_bundle_for_flow_run` returns `{"bundle","zip_path"}` (`tests/_experimental/bundles/test_bundles.py:86-117`).
3. Persist state/result — `to_state_create(state: State) -> StateCreate` (`src/prefect/states.py:207228`); `get_state_result(state, raise_on_failure=True, retry_result_failure=True)` (`src/prefect/states.py:207260`); `@flow(persist_result=True)` round-trips via `client.read_flow_run()` (`integration-tests/test_flow_results.py:8-26`); `@task(persist_result=True)` via `client.read_task_run()` (`integration-tests/test_task_results.py:12-39`).
4. Deploy/schedule — `github_stars.serve(name="first-deployment", cron="* * * * *", parameters={...})` (README.md:125-131); `smoke_test_flow.deploy(name="prefect-client-smoke-test", work_pool_name="smoke-test")` after `Flow.afrom_source(source, entrypoint="client_flow.py:smoke_test_flow")` (`client/client_deploy.py:22-29`); `prefect deploy --all` (`load_testing/populate-server.sh:3-5`); schedule-statefulness preserves slugged `Cron("0 9 * * *", slug="every-day-at-9am")` (`integration-tests/test_schedule_statefulness.py:96-131`).
5. Execute on infra — `prefect flow-run execute [ID]` or `FlowRunExecutorContext.create_executor(flow_run, EngineCommandStarter(), resolve_flow=...)` + `await executor.submit()` (`client/prefect-cli-stub:9`, `client/client_deploy.py:44-47`); `Runner.start()` polling vs `execute_flow_run()`/`execute_bundle()` split into `_ScheduledRunPoller`/`_FlowRunExecutor` (`plans/completed/2026-02-18-runner-refactor.md:46-51`); worker `prefect worker start --pool ml-pool --limit 10` with `WORKER_ID=gpu-1` (`examples/per_worker_task_concurrency.py:151`); `prefect.serve` interval loop `may_i_take_your_hat_sir` every 3s (`integration-tests/test_serve_a_flow.py:26-65`).
6. Coordinate/cancel/suspend — `with concurrency(f"gpu:{worker_id}", occupy=1)` (`examples/per_worker_task_concurrency.py:94`); `set_flow_run_state(parent_id, Cancelling())` then poll `is_cancelled()` (`integration-tests/test_nested_cancellation.py:145-330`); `suspend_flow_run(flow_run_id)` → `is_paused()` named `Suspended` (`integration-tests/test_flow_suspension.py:90-150`); `pause_flow_run(wait_for_input=CleanupApproval...)` with 3600s timeout (`examples/ai_database_cleanup_with_approval.py:90`).
7. React/observe — `emit_event("my-event", resource={"prefect.resource.id": "foo.bar"})` (`client/README.md:38`); automation on `github.pull_request.closed` with `pr.merged == True` forcing Failed → Scheduled (`examples/resume_flow_run_on_pr_merge.py:92`); list/detail/timeline pages in `ui/` and `ui-v2/` (`ui-v2/e2e/artifacts/artifacts.spec.ts:1`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `src/prefect/flows.py` | 3699 | `Flow[P,R]`, `@flow`, `serve`/`aserve`, state-hook protocol |
| `src/prefect/tasks.py` | 2276 | `Task`, `@task`, retry/cache/name-callback and hook types |
| `src/prefect/flow_engine.py` | 2411 | Flow-run orchestration, suspension, concurrency leases |
| `src/prefect/task_engine.py` | 1930 | Task-run orchestration, retries, `RunInput`, leases |
| `src/prefect/states.py` | 955 | `State` → `StateCreate`, `get_state_result`, result-read retry |
| `src/prefect/main.py` | — | Assembles public API (`flow`, `task`, `State`, `serve`, `get_client`, …) |
| `src/prefect/__init__.py` | — | Import-time constants, plugin bootstrap `_initialize_plugins` |
| `src/prefect/server/api/__init__.py` | — | Registers ~30 REST routers (flows, runs, deployments, events, workers) |
| `src/prefect/context.py` | 1130 | `FlowRunContext` / `TaskRunContext` |
| `src/prefect/futures.py` | 895 | `PrefectFuture`, `PrefectFlowRunFuture` |
| `client/build_client.sh` | — | Strips `cli/`, `server/` (except `api/`), templates to build `prefect-client` |
| `client/pyproject.toml` | — | `prefect-client` identity, `requires-python`, hatchling/versioningit |
| `schemas/prefect.yaml.schema.json` | ~1292 | Validates `prefect.yaml` (`DeploymentConfig`, schedules, concurrency) |
| `schemas/settings.schema.json` | ~3844 | Validates settings (`APISettings`, `CLISettings`, `ClientSettings`) |
| `src/prefect/runner/runner.py` | 1757 | `Runner.start()` / `execute_flow_run()` / `execute_bundle()` (refactor target) |
| `formal/tla/deployment-concurrency/DeploymentConcurrency.tla` | — | Bounded TLA+ safety model of deployment-concurrency leases |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `python` | `>=3.11,<3.15` | Runtime interpreter (root + `client/pyproject.toml:12`) |
| `fastapi` | (root `pyproject.toml`; exact string not in wiki excerpts) | Server REST framework |
| `pydantic` | `v2` (root); `pydantic>=2.9.0` (settings-types hook, `.pre-commit-config.yaml:43`) | Schemas, settings, validation |
| `sqlalchemy` | `2.0 async` | ORM for server persistence |
| `alembic` | (root; exact string not in excerpts) | DB migrations (`prefect server database revision/upgrade`) |
| `python-on-whales` | `>=0.81` (optional `buildx` extra) | BuildKit backend `src/prefect/docker/buildx.py` |
| `mdxify` | `>=0.2.45` | Python API-ref generation (`scripts/generate_api_ref.py:11-30`) |
| `react` | `19.2.8` | ui-v2 shell (`ui-v2/package.json:29`) |
| `@tanstack/react-query` | `^5.101.4` | ui-v2 data fetching |
| `@tanstack/react-router` | `^1.170.18` | ui-v2 routing |
| `pixi.js` | `8.20.1` | ui-v2 run-graph WebGL renderer |
| `vue` | `3.5` (legacy `ui/`, `@prefecthq/ui` `2.8.0`) | Legacy UI |
| `fastapi` (proxy-test pin) | `==0.141.1` | Proxy-test echo server only (`scripts/proxy-test/requirements.txt:1-5`) |
| `uvicorn` | `==0.52.4` | Proxy-test / local serving (pinned in proxy-test) |
| `websockets` | `==16.1.1` | Proxy websocket check (pinned in proxy-test) |
| `httpx` | `==0.28.1` (proxy-test pin); unpinned client use in examples | HTTP client (examples, tests via `respx`) |
| `prefect-dbt` (`PrefectDbtRunner`) | (integration package, pre-1.0) | dbt orchestration example |
| `pydantic-ai` + `AnthropicModel("claude-sonnet-4-5-20250929")` / `"openai:gpt-4o"` | (example deps) | AI-agent examples (`PrefectAgent`, `TaskConfig`) |

## 8. CLI / Usage Surface

Entry points: `prefect` (full CLI; absent in `prefect-client` — `client/README.md:267`), `prefect-client` stub `prefect` supporting only `version` and `flow-run execute [ID]` (`client/prefect-cli-stub:21-24`), `prefect server start` (local server + UI at `http://localhost:4200`, README.md:118-120), `prefect dev start/api/ui/build-ui`, `prefect sdk generate --output` (planned, `plans/2026-01-06-custom-deployment-sdks.md:41-52`).

| Command | Job |
|---|---|
| `pip install -U prefect` / `uv add prefect` | Install (README.md:81-87) |
| `prefect server start` | Self-hosted server + UI |
| `prefect deploy --all` / `prefect deploy` | Build/push/deploy from `prefect.yaml` |
| `prefect deployment run <name>/<dep> --param k=v --timeout 0` | Trigger deployment run |
| `prefect flow-run execute [ID]` (or `PREFECT__FLOW_RUN_ID`) | Execute a run in current process |
| `prefect worker start --pool <name> [--limit N] [--run-once]` | Start worker |
| `prefect work-pool create <name> --type process` | Create pool |
| `prefect gcl create <key> --limit N` | Create global concurrency limit |
| `prefect config view` / `prefect profile ls` | Inspect settings/profiles |
| `prefect version` / `prefect --version` | Version |
| `bash client/build_client.sh` | Build `prefect-client` locally |
| `python benches [file] [--<opt>=<v>]` | Run perf harnesses |

| Env var | Default / meaning |
|---|---|
| `PREFECT_API_URL` | Server URL (e.g. `http://localhost:4200/api`); required for remote/integration tests |
| `PREFECT_API_KEY` | Cloud auth; skip remote smoke test in CI when empty (`client/client_flow.py:14`) |
| `PREFECT_API_AUTH_STRING` | Basic-auth for server (authed task-worker test, `integration-tests/test_task_worker.py:1-3`) |
| `PREFECT_API_REQUEST_TIMEOUT` | `60.0` (`schemas/settings.schema.json:427-435`) |
| `PREFECT_CLIENT_MAX_RETRIES` | `5` (`schemas/settings.schema.json:507-595`) |
| `PREFECT_CLI_COLORS` / `PREFECT_CLI_PROMPT` / `PREFECT_CLI_WRAP_LINES` | `true` / `null` / `true` (`schemas/settings.schema.json:440-480`) |
| `PREFECT_CLIENT_METRICS_ENABLED` / `PREFECT_CLIENT_METRICS_PORT` | `false` / `4201` (`schemas/settings.schema.json:481-506`) |
| `PREFECT_CLI_FAST` | `1`/`true` enables Cyclopts CLI (internal) |
| `PREFECT_SERVER_DATABASE_CONNECTION_URL` | e.g. `postgresql+asyncpg://prefect:prefect@localhost:15432/prefect` for postgres tests |
| `PREFECT__FLOW_RUN_ID` | Fallback run ID for `flow-run execute` stub |
| `WORKER_ID` | Per-machine ID interpolated into GCL key `gpu:<id>` |
| `OTEL_SERVICE_NAME` / `OTEL_EXPORTER_OTLP_ENDPOINT` | `prefect-server` / `http://localhost:4317` (load testing) |

| Config surface | Schema / file |
|---|---|
| `prefect.yaml` deployments | `schemas/prefect.yaml.schema.json` (`DeploymentConfig`, `CronSchedule`, `ConcurrencyLimitSpec`) |
| Settings (API/CLI/client/server) | `schemas/settings.schema.json` + `docs/v3/api-ref/settings-ref.mdx` (3464 lines) |
| `prefect.toml` / profiles | Local `prefect.toml` ignored by git (`.gitignore:82`); `prefect config view` |

## 9. Extensibility Points

- New flow/task behavior (retries, caching, hooks): extend `@flow`/`@task` options and `FlowStateHook` / `StateHookCallable` in `src/prefect/flows.py:138711` / `src/prefect/tasks.py:208983`; result policy via `src/prefect/states.py:207278`.
- New execution backend / worker type: subclass worker config (`BaseJobConfiguration`, `prepare_for_flow_run`, `BaseVariables`, job-template interpolation) per `docs/contribute/develop-a-new-worker-type.mdx:22-116`; no-deployment infra via `decorators.py` + `bundles/` per `src/integrations/AGENTS.md:61`.
- New external-service integration: add `src/integrations/prefect-<name>/` package (`prefect_<name>/ + tests/ + pyproject.toml + justfile + README.md`), blocks for credentials, `settings.py` via `build_settings_config(("integrations","<name>",...))`, release tag `prefect-<name>-<semver>` (`src/integrations/AGENTS.md:8-72`).
- New server resource/endpoint: add router under `src/prefect/server/api/` (registered in `src/prefect/server/api/__init__.py:151163`), model in `src/prefect/server/models/`, schema in `src/prefect/server/schemas/`; regenerate OpenAPI + ui-v2 types via `npm run service-sync` (`ui-v2/package.json:10`).
- New CLI command: add native handler in `src/prefect/cli/_cyclopts/<command>.py` (migrated) or Typer stub via `_delegate()` during migration (`plans/2026-02-05-cli-cyclopts-migration.md:19-62`); docs regenerate via `scripts/generate_cli_docs.py:1097-1164`.
- New settings: extend `Settings` model then run `generate_settings_schema.py` / `generate_settings_ref.py` / `generate_settings_types.py` (all in `scripts/run_precommit_generation_scripts.py:40-52`).
- New docs page: `.mdx` under `docs/v3/` with frontmatter + `docs/docs.json` `navigation.tabs` registration; never edit `v3/examples/`, `v3/api-ref/python|cli|rest-api` (generated) (`docs/AGENTS.md:37-103`).
- New UI view: `ui-v2/src/routes/` (`createFileRoute` + Zod `validateSearch`), query factory in `ui-v2/src/api/<domain>/`, component in `ui-v2/src/components/<domain>/` (`ui-v2/src/routes/AGENTS.md:11`, `ui-v2/src/api/AGENTS.md:22`).

## 10. Limitations and Gotchas

- **`prefect-client` cannot serve or run a server.** By design it omits all CLI and server components; "attempts to access server objects will fail" and some importable classes "may not be runnable" (`client/README.md:267`). Only `prefect version` and `prefect flow-run execute [ID]` work via the stub (`client/prefect-cli-stub:21-28`).
- **Server is the source of truth — never bypass it for state transitions** (`AGENTS.md:110`). Tests enforce the split: server tests use raw HTTP `client`/`test_client`/`session`, never the full `prefect_client` fixture (`tests/AGENTS.md:7`, `tests/fixtures/AGENTS.md:7-11`); creating domain objects emits lifecycle events, so `AssertingEventsClient.reset()` is required after fixture setup (`tests/AGENTS.md:63`).
- **Concurrency-lease accounting has known split-path hazards.** The TLA+ model documents seven unsafe configurations (stale reap, fallback release, duplicate reaper, acquire abort, deletion-leaves-lease, read-present release, reacquire nullification) each violating `NoForeignRelease` or `RenewWinsAgainstStaleScan` at depths 10–26; only the stale-scan regression passes today, six remain `xfail` until durable-SQL claim authority ships (`formal/tla/deployment-concurrency/README.md:684-693`, `formal/tla/deployment-concurrency/README.md:810-819`).
- **Benchmarks mutate your current environment.** They do not use a temporary database by default — "you must provide a target API or database or your current settings will be used" (`benches/README.md:19`); the runner pins `pytest --no-cov --timeout=180` with fixed benchmark columns (`benches/__main__.py:42-51`).
- **Docs and UI generated files must not be hand-edited.** `docs/v3/examples/`, `v3/api-ref/python|cli|rest-api`, `integrations/*/api-ref/`, and `ui-v2/src/api/prefect.ts` are regenerated (`docs/AGENTS.md:37`, `ui-v2/src/api/AGENTS.md:6`); `.mdx` pages need `docs.json` registration, absolute extension-less links, and `redirects` on moves (`docs/AGENTS.md:63-77`).
- **Builds require both UI bundles.** `hatch_build.py:15-52` raises `RuntimeError` for `sdist`/`wheel` when `src/prefect/server/ui/index.html` or `ui-v2/index.html` is missing (unless an editable install); Node is pinned to `24.20.0` (`.nvmrc:1`).

## 11. How It Compares to Alternatives

- **Apache Airflow:** static DAG files on a scheduler with operator ecosystem; Prefect uses native Python `@flow`/`@task` with dynamic branching, per-task retries/caching, and server-observed runs (docs provide an explicit Airflow migration guide at `v3/how-to-guides/migrate/airflow`). Choose Airflow for mature DAG-centric batch estates; Prefect for Python-first dynamic pipelines.
- **Dagster:** asset-centric orchestration with strong software-defined-asset lineage; Prefect covers assets via `@materialize(Asset(key=...))` with parameter-declared dependencies (`examples/atproto_dashboard_with_prefect_assets.py:63-164`) but centers on flow/task runs, events, and automations. Choose Dagster for asset-graph-first modeling; Prefect for run-lifecycle orchestration with deployments/work pools.
- **dbt Core:** SQL-model transformation with DAG traversal owned by dbt; Prefect orchestrates dbt (reactive `PrefectDbtRunner` today, proactive per-node `PrefectDbtOrchestrator` planned in `plans/2025-01-31-per-node-dbt-orchestration.md:9-20`). They compose rather than compete: dbt transforms, Prefect schedules, retries, and observes.
- **Temporal / Celery-style task queues:** durable function execution / distributed task dispatch without a data-pipeline server, UI run graphs, deployments, or dbt/infra worker ecosystem. Prefect adds the orchestration control plane (state machine, schedules, events, concurrency limits, Cloud option automating 200M+ tasks/month per README.md:154).

Positioning: Prefect is the Python-native run-orchestration plane — decorate functions, get scheduling/retries/caching/events/deployments/workers with a self-hosted or Cloud control plane — rather than a DAG scheduler, an asset graph, a SQL transformer, or a bare task queue.

## Appendix: Selected Code Snippets

1. Minimal flow + deployment (`README.md:91-131`):

```python
@task(log_prints=True)
def get_stars(repo: str):
    url = f"https://api.github.com/repos/{repo}"
    count = httpx.get(url).json()["stargazers_count"]
    print(f"{repo} has {count} stars!")


@flow(name="GitHub Stars")
def github_stars(repos: list[str]):
    for repo in repos:
        get_stars(repo)



if __name__ == "__main__":
    github_stars.serve(
        name="first-deployment",
        cron="* * * * *",
        parameters={"repos": ["PrefectHQ/prefect"]}
    )
```

2. State-hook protocol (`src/prefect/flows.py:138711-138720`):

```python
class FlowStateHook(Protocol, Generic[P, R]):
    __name__: str
    def __call__(
        self, flow: Flow[P, R], flow_run: FlowRun, state: State
    ) -> Awaitable[None] | None: ...
```

3. Per-worker GPU concurrency (`examples/per_worker_task_concurrency.py:82-94`):

```python
@task
def run_ml_model(data: dict) -> dict:
    worker_id = get_worker_id()
    image_id = data["image_id"]
    # Limit key includes worker ID: each worker has its own limit
    with concurrency(f"gpu:{worker_id}", occupy=1):
        logger.info(f"Image {image_id}: running ML inference (GPU)...")
        time.sleep(3)  # simulate model inference
    return {**data, "predictions": [0.9, 0.1]}
```

4. `prefect-client` build strip (`client/build_client.sh:7-30`):

```bash
cp -rf ./ $TMPDIR
cd $TMPDIR/src/prefect
rm -rf cli/
rm -rf deployments/recipes/
rm -rf deployments/templates
rm -rf server/__init__.py
find ./server \
    -not -path "./server" \
    -not -path "./server/api" \
    -not -path "./server/api/*" \
    -delete
cp client/pyproject.toml .
cp client/README.md .
```
