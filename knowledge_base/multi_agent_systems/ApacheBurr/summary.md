# Technical Analysis: apache/burr

**Repository:** https://github.com/apache/burr
**Version analyzed:** 0.43.0
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: decision-making applications (chatbots, agents, simulations, RAG, multi-agent collaboration) require explicit management of mutable state across steps, conditional branching, cycles, human input, persistence across restarts, and observation of execution. DAG-only orchestrators do not express cycles; ad-hoc agent scripts hide control flow and lose state on failure.

How the repo addresses it: Burr expresses the application as a state machine (graph/flowchart) built from plain Python functions (01-overview.md:95-96). The `burr/` package provides a dependency-free runtime for actions, immutable `State`, `Graph` transitions, and `Application` execution (burr/core/__init__.py:823). A tracking server plus React UI records projects, applications, steps, spans, and annotations in real time (telemetry/ui/src/App.tsx:667; telemetry/ui/src/components/routes/app/AppView.tsx:7155-7498). Pluggable persisters save and reload state by `partition_key`/`app_id`/`sequence_id` (burr/core/persistence.py:2245). Integrations delegate model calls, retrieval, observability, and serving to external libraries without dictating vendor choice (01-overview.md:154-159).

Primary user: Python developer building stateful LLM or non-LLM workflows who owns infrastructure and wants explicit control flow with local tracking and persistence.

## 2. High-Level Architecture

```
User code (actions + graph)
  │ defines reads/writes, transitions
  ▼
ApplicationBuilder / Application ──► Lifecycle hooks (Pre/PostRunStep, span, stream)
  │ step / iterate / run │ validates inputs, subsets state
  ▼                      ▼
State (immutable)   Graph.get_next_node ──► Condition evaluation
  │ persist after each step
  ▼
Persister (SQLite / Postgres / Redis / Mongo / S3) │ Tracker (local / S3) ──► REST API ──► React UI
                                                     │ OpenTelemetry / Langfuse bridges
```

1. Developer declares `@action(reads=[...], writes=[...])` functions and wires them with `ApplicationBuilder.with_actions / with_transitions / with_state / with_entrypoint` (01-overview.md:101-127). Each function is restricted to `state.subset(*function.reads)` at execution (burr/core/application.py:1326).
2. `Application.step / iterate / run` (plus async/streaming variants) runs one action, applies its reducer, evaluates `Graph.get_next_node` via `condition.run(state)[Condition.KEY]`, and advances (burr/core/graph.py:1733; burr/core/application.py:1402).
3. `PersisterHook.post_run_step` saves `(partition_key, app_id, sequence_id, position, state, status)` with status `completed` or `failed`; loaders restore via `initialize_from` with `resume_at_next_action` (burr/core/persistence.py:2405; burr/core/parallelism.py:2020).
4. Tracking clients (`SyncTrackingClient`, local and S3 variants) emit application-create, step, span, and stream events consumed by the FastAPI tracking server and polled by the UI every 500 ms (`REFRESH_INTERVAL = 500`) (burr/tracking/base.py:8871; burr/tracking/client.py:8894; telemetry/ui/src/components/routes/app/AppView.tsx:7155-7498).
5. Parallelism fans out through `TaskBasedParallelAction.tasks / reduce` into child applications (`SubGraphTask`) executed by an executor or `asyncio.gather` (burr/core/parallelism.py:2005; burr/core/parallelism.py:2100).
6. Serving layers (FastAPI, Streamlit, Lambda, Vercel) wrap the same `Application` object and halt/resume with `halt_before / halt_after` for human-in-the-loop (06-examples.md:25909-26157).

Persistent state lives in the persister backend: SQLite file (`~/.burr` by default, e.g. `demos.db`), PostgreSQL, Redis, MongoDB, or S3-backed stores, keyed by `(partition_key, app_id, sequence_id)` (burr/core/persistence.py:2245; 06-examples.md:8615-8697). Telemetry trace state lives separately in the tracking server backend (local filesystem under `$burr_path`/`~/.burr` or S3) and JSON/JSONL demo snapshots (burr/tracking/server/backend.py:9880; burr/tracking/server/s3/backend.py:12151).

## 3. The State Machine

Representation: an immutable `State` dict plus a `Graph` of named `Action` nodes and `Transition(from_, to, condition)` edges. Execution position is `(entrypoint, prior_step, sequence_id)` with `PRIOR_STEP = "__PRIOR_STEP"` and `SEQUENCE_ID = "__SEQUENCE_ID"` injected into state (burr/core/application.py:1326). Private `__`-prefixed keys are stripped on merge and excluded from graph input nodes (burr/core/application.py:1440; burr/core/graph.py:1763).

Named kinds/types with file:line:

- `Function` — `reads` property plus `run(state, **run_kwargs) -> dict` (burr/core/action.py:1049)
- `Reducer` — `writes` property plus `update(result, state) -> State` (burr/core/action.py:1127)
- `Action` — `with_name`, `single_step`, `streaming`, `schema`, `get_source`, `input_schema` (burr/core/action.py:1178)
- `Condition` — `when(...)`, `expr(...)`, `safe_expr(...)`, `default`; operators `__eq/__ne/__gt/__gte/__lt/__lte/__in/__notin/__contains/__is/__isnot` (burr/core/action.py:920; tests/core/test_action.py:298)
- `Transition` / `Graph` — `actions: List[Action]`, `transitions: List[Transition]`; `get_next_node`, `visualize`, `get_actions_by_tag` (burr/core/graph.py:1599; burr/core/graph.py:1733; burr/core/graph.py:1763)
- `State` — `subset`, `update`, `merge`, `wipe`, `append`, `extend`, `increment`, `serialize`; `register_field_serde` for per-field serde (burr/core/state.py:2699; burr/core/state.py:2735)
- `StateDelta` / `SetFields` — named delta operations with `apply_mutate` (burr/core/state.py:2735; burr/core/state.py:2787)
- `Placeholder` — unwritten-action stub raising `NotImplementedError` (burr/core/implementations.py:1880)
- `RunnableGraph` / `SubGraphTask` — subgraph plus inputs/state/ids for parallel fan-out (burr/core/parallelism.py:1978; burr/core/parallelism.py:2005)
- `PersistedStateData` — `TypedDict` of `partition_key, app_id, sequence_id, position, state, created_at, status` (burr/core/persistence.py:2245)
- `ParentPointer` — `app_id, partition_key, sequence_id` cascade for child apps (burr/common/types.py:788)

Key queries: next-node resolution evaluates the first transition whose condition is truthy, defaulting to the entrypoint on the first step; state access is subset-restricted and writes are validated against declared `writes`.

```python
def _run_function(function: Function, state: State, inputs: Dict[str, Any], name: str) -> dict:
    state_to_use = state.subset(*function.reads)
    function.validate_inputs(inputs)
```
(burr/core/application.py:1332-1335)

## 4. LLM / External Service Integration

Burr makes no LLM call itself; all model, retrieval, and observability calls are delegated to user code or optional integration modules. Core `apache-burr` declares zero runtime dependencies (05-docs.md:7392-7398).

| Provider / service | Module | Required vs optional | Env vars / config |
|---|---|---|---|
| OpenAI (incl. `gpt-4o-mini`, `gpt-4o`) | user code + `openai-compatible-agent`, tool-calling example | Optional, per example | `OPENAI_API_KEY` (01-overview.md:75-77; 06-examples.md:11816-11909) |
| Google Gemini (`gemini-1.5-flash-latest` via `instructor`) | `examples/adaptive-crag` | Optional | Gemini API key via `instructor.from_gemini` (06-examples.md:421-454) |
| AWS Bedrock (`BedrockAction`, `BedrockStreamingAction`) | `burr/integrations/bedrock.py:3243` | Optional, `pip install "apache-burr[bedrock]"` | `region`, `model_id`, `guardrail_id` + `guardrail_version`, `inference_config`, `max_retries`; IAM `bedrock:InvokeModel` (+ `WithResponseStream` for streaming) (05-docs.md:8469-8518) |
| Exa web search | `examples/adaptive-crag` | Optional | Exa API key; LanceDB at `LANCE_URI = "lance/rag"` with `BAAI/bge-small-en-v1.5` embeddings (06-examples.md:152-207) |
| Tavily search | `examples/multi-agent-collaboration` | Optional | `TAVILY_API_KEY` (06-examples.md:11816-11909) |
| FalkorDB graph store | `examples/conversational-rag/graph_db_example` | Optional | `docker run -p 6379:6379 -p 3000:3000 falkordb/falkordb:edge` (06-examples.md:1296-1445) |
| LanceDB vector store | `examples/adaptive-crag`, `rag-lancedb-ingestion` | Optional | Local `lance/rag` tables + FTS index (06-examples.md:224-283) |
| Haystack retrieval | `burr/integrations/haystack.py:3856` | Optional, `[haystack]` extra | Component input/output socket mapping (tests/integrations/test_burr_haystack.py:4316) |
| LangChain / LCEL | `burr/integrations/serde/langchain.py:7084`, `examples/multi-agent-collaboration/lcel` | Optional | LangChain libs; serde keys `lc_document`, `lc_message` (tests/integrations/serde/test_langchain.py:3487) |
| Langfuse observability | `burr/integrations/langfuse.py:4135` via `.with_hooks(LangfuseBridge())` | Optional, `pip install "apache-burr[langfuse]"` | `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, `LANGFUSE_HOST` (05-docs.md:8746-8768) |
| OpenTelemetry tracing | `burr/integrations/opentelemetry.py:4594` via `with_tracker(..., use_otel_tracing=True)` | Optional, `[opentelemetry]` extra | `OpenAIInstrumentor().instrument()` (05-docs.md:746-994) |
| State backends (SQLite/Postgres/Redis/Mongo/S3) | `burr/integrations/persisters/`, `burr/tracking/server/s3/backend.py:12151` | Optional per deployment | `db_path`, `table_name`, connection kwargs; S3 bucket/settings (burr/core/persistence.py:2506) |

## 5. The Application Execution Pipeline

Step-by-step for `ApplicationBuilder().with_actions(...).with_transitions(...).with_state(...).with_entrypoint(...).build()` then `app.run(halt_after=[...], inputs={...})`:

1. `ApplicationBuilder.with_actions(*actions)` registers named actions; validation requires at least one action with unique names — `Graph._validate_actions` (burr/core/graph.py:1599).
2. `ApplicationBuilder.with_transitions(...)` records `(from, to, condition)` tuples; `Graph._validate_transitions` rejects unknown endpoints and redundant defaults after a `default` edge (burr/core/graph.py:1615).
3. `ApplicationBuilder.with_state / with_entrypoint / with_identifiers / with_tracker / with_state_persister / with_hooks` attaches initial state, start node, `app_id`/`partition_key`/`sequence_id`, tracker, persisters, and lifecycle adapters (burr/core/application.py:1402).
4. `ApplicationBuilder.build()` constructs `Application` plus `ApplicationGraph`; `PostApplicationCreateHook.post_application_create` fires with `app_id, partition_key, state, application_graph` (burr/lifecycle/base.py:7975).
5. `Application.run(halt_after, halt_before, inputs)` loops `step`: `PreRunStepHook.pre_run_step` fires (burr/lifecycle/base.py:7863); `_run_function` subsets state to `function.reads` and validates inputs (burr/core/application.py:1332).
6. Action `run` returns a result dict; `_run_reducer` applies `Reducer.update` and rejects writes to undeclared keys (burr/core/application.py:1484); single-step actions accept only `State` or `(dict, State)` via `_adjust_single_step_output` (burr/core/application.py:1352).
7. `PostRunStepHook.post_run_step` fires with `state, action, result, exception` (burr/lifecycle/base.py:7917); `PersisterHook.post_run_step` saves `completed` vs `failed` (burr/core/persistence.py:2405); tracking client logs step/span.
8. `Graph.get_next_node(prior_step, state, entrypoint)` selects the next action by evaluating `condition.run(state)[Condition.KEY]`; `None` prior step returns the entrypoint (burr/core/graph.py:1733). Loop terminates on `halt_before`/`halt_after` (halt_before wins) or terminal node with no outgoing edge.
9. Parallel branches use `TaskBasedParallelAction.tasks(state, context)` to yield `SubGraphTask` children and `reduce(state, states)` to join; sync path uses the injected executor, async path uses `asyncio.gather` (burr/core/parallelism.py:2100).
10. Streaming actions yield `(chunk_dict, None)` per chunk and a final `(result, state)` via `asyncify_generator / arealize`; spans and stream hooks (`PreStartStreamHook`, `PostStreamItemHook`) bracket emission (burr/common/async_utils.py:725; burr/common/async_utils.py:741; burr/lifecycle/base.py:8124).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `burr/core/action.py` | ~1200 | `Function`/`Reducer`/`Action`, `@action` decorator, `Condition`/`when`/`expr`/`default`, reads/writes validation |
| `burr/core/application.py` | ~700 | `ApplicationBuilder`, `Application` step/iterate/run (+async/streaming), state subsetting and reducer guards |
| `burr/core/graph.py` | ~400 | `Graph`/`GraphBuilder`/`Transition`, transition validation, `get_next_node`, graphviz `visualize` |
| `burr/core/state.py` | ~400 | Immutable `State`, `StateDelta`/`SetFields`, per-field serde registration |
| `burr/core/persistence.py` | ~500 | Loader/saver interfaces, `PersisterHook`, `SQLitePersister`, `DevNullPersister` |
| `burr/core/parallelism.py` | ~300 | `RunnableGraph`/`SubGraphTask`/`TaskBasedParallelAction`, executor and `asyncio.gather` fan-out |
| `burr/core/serde.py` | ~150 | `serialize` singledispatch + `StringDispatch`-keyed `deserialize` on `__burr_serde__` |
| `burr/lifecycle/base.py` | ~600 | Pre/post run-step, application-execute, span, and stream hook interfaces |
| `burr/tracking/client.py` | 681 | Local tracking client emitting runs/steps to the tracking server backend |
| `burr/tracking/server/backend.py` | 560 | Local backend for projects/apps/steps/annotations REST API |
| `burr/tracking/server/run.py` | 454 | FastAPI runner serving UI assets and API (`mount_burr_ui`) |
| `burr/integrations/persisters/` | 89–426 each | SQLite/Postgres/Redis/Mongo sync+async persisters (`b_aiosqlite`, `b_asyncpg`, `b_redis`, `b_pymongo`, `postgresql`) |
| `burr/integrations/opentelemetry.py` | 748 | OpenTelemetry tracing adapters and span processors |
| `telemetry/ui/src/App.tsx` | ~90 | React shell routing project/app/annotation/admin/demo paths |
| `telemetry/ui/src/api/services/DefaultService.ts` | ~430 | Generated REST client for projects/apps/logs/annotations/version |
| `examples/hello-world-counter/application.py` | ~90 | Canonical counter factory with persister, tracker, `expr`/`default` transitions |
| `burr/cli/__main__.py` | ~230 | `burr` click group: `run_server`, `demo_server`, `build-ui`, `build_and_publish`, test-case scaffolding |
| `scripts/apache_release.py` | ~360 | Builds/signs/uploads git-archive, sdist, wheel; vote/result/announce emails |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `apache-burr` (bare) | no dependencies | Core state-machine runtime only (05-docs.md:7392-7398) |
| `apache-burr[cli]` | extra (CLI requires Python `>=3.10`; core supports `>=3.9`) | `burr` CLI group (05-docs.md:7400-7404; 01-overview.md:62-64) |
| `apache-burr[start]` / `[learn]` | extra, equivalent | UI + tracking server + CLI + demos quickstart (05-docs.md:7443-7477) |
| `apache-burr[tracking]` / `[tracking-client]` / `[tracking-server]` (+`-s3` variants) | extra | Filesystem vs S3 tracking client/server split (05-docs.md:7491-7519) |
| `apache-burr[bedrock]` | extra, pulls `boto3` | `BedrockAction` / `BedrockStreamingAction` (05-docs.md:7521-7525) |
| `apache-burr[hamilton]` / `[haystack]` | extra | Hamilton DAG and Haystack retrieval integrations (05-docs.md:7431-7441) |
| `apache-burr[pydantic]` | extra | `PydanticTypingSystem` typed state and action schemas (burr/integrations/pydantic.py:6690) |
| `apache-burr[redis]` / `[postgresql]` | extra (`redis`, `redis.asyncio`; `psycopg2`/`asyncpg`) | Redis and PostgreSQL persisters (05-docs.md:7449-7471; 05-docs.md:9166-9179) |
| `apache-burr[opentelemetry]` | extra | Tracing adapters and span processors (burr/integrations/opentelemetry.py:4594) |
| `apache-burr[graphviz]` | extra | `Graph.visualize` rendering (05-docs.md:7425-7429) |
| `apache-burr[streamlit]` | extra | Streamlit UI integration and demo apps (burr/integrations/streamlit.py:7465) |
| `react` / `react-dom` | `^18.2.0` | Telemetry UI rendering (telemetry/ui/package.json:270-359) |
| `reactflow` | `^11.10.4` | Execution-graph rendering with dagre layout (telemetry/ui/package.json:270-359) |
| `react-router-dom` | `^7.18.1` | UI routing (telemetry/ui/package.json:270-359) |
| `react-query` | `^3.39.3` | Log/annotation polling in `AppView` (telemetry/ui/package.json:270-359) |
| `next` | `^15.5.24` | Marketing/download site static export (10-website.md:98-123) |
| `shiki` | `^3.2.0` | Python code highlighting on landing page (10-website.md:893-919) |

Exact Python extra version pins are not stated in the wiki pages; core is documented as dependency-free and extras are named install targets above.

## 8. CLI / Usage Surface

Entry points: `burr` (tracking UI server + scaffolding), `burr-admin-server` / `burr-admin-build-ui` / `burr-admin-generate-demo-data` (dev aliases), `%burr_ui` notebook magic, `mount_burr_ui(app, path="/burr")` FastAPI embedding (burr/cli/__main__.py:174; 05-docs.md:9585-9607; 05-docs.md:9797-9822).

| Command | Flags / params | Behavior |
|---|---|---|
| `pip install "apache-burr[start]"` | — | Installs UI/tracking/server bundle (01-overview.md:55-59) |
| `burr` / `burr run_server` | `--port` default `7241`, `--host` default `127.0.0.1`, `--dev-mode`, `--no-open`, `--no-copy-demo_data`, `--backend local\|s3` | Launches `uvicorn burr.tracking.server.run:app`, copies demo data, opens `http://localhost:{port}/` on `/ready` (burr/cli/__main__.py:209; burr/cli/__main__.py:257) |
| `burr demo_server` | `--port` default `7241` | `_run_server(port, True, False, False, "demos/chatbot")` (burr/cli/__main__.py:280) |
| `burr build-ui` | — | `npm install` + `npm run build` in `telemetry/ui`, copy to `burr/tracking/server/build/` (burr/cli/__main__.py:179) |
| `burr build_and_publish` | `--prod`, `--no-wipe-dist` | Builds UI, wipes `dist/`, `python3 -m build`, `twine upload` to PyPI/TestPyPI (burr/cli/__main__.py:286) |
| `burr generate_demo_data` | `--s3-bucket`, `--data-dir` default `burr/tracking/server/demo_data`, `--unique-app-names`, `--no-clear-current-data` | Generates chatbot/counter/RAG demo projects (burr/cli/demo_data.py:447; burr/cli/__main__.py:304) |
| `burr test_case create/run` | `import_from_file(file_path)`, `PYTEST_TEMPLATE` | Strips `__`-prefixed keys, emits `@pytest.mark.file_name` test file (burr/cli/__main__.py:334; burr/cli/__main__.py:365) |
| `python examples/<example>/application.py` | after `pip install -r examples/<example>/requirements.txt` | Runs a single example app (06-examples.md:40-45) |
| `streamlit run streamlit_app.py` | — | Runs Streamlit-wrapped examples (06-examples.md:8539-8594) |

| Env var | Used by | Meaning |
|---|---|---|
| `OPENAI_API_KEY` | Chatbot/demo examples | Enables live chat demo; UI still browsable without it (01-overview.md:75-77) |
| `TAVILY_API_KEY` | `multi-agent-collaboration` | Web-search tool backend (06-examples.md:11816-11909) |
| `LANGFUSE_PUBLIC_KEY` / `LANGFUSE_SECRET_KEY` / `LANGFUSE_HOST` | `LangfuseBridge` hook | Langfuse observability export (05-docs.md:8746-8768) |
| `BURR_BACKEND_IMPL` | CLI `_run_server` | Selects `LocalBackend` vs `SQLiteS3Backend` (burr/cli/__main__.py:209) |
| `PYTHONUNBUFFERED=1` | `ci_smoke_server.py` | Unbuffered server logs in smoke test (07-scripts.md:986-1097) |
| `GITHUB_ACTIONS` | `ci_smoke_server.py` `_should_cleanup` | Preserves workspace in CI instead of deleting (07-scripts.md:927-957) |

| Config | Location / default | Meaning |
|---|---|---|
| Tracker `project` | `with_tracker(project="demo_counter")` | UI project namespace (06-examples.md:8615-8697) |
| Persister `db_path`, `table_name` | `from_values(db_path, table_name="burr_state")` | SQLite file and table (burr/core/persistence.py:2506) |
| UI dev proxy | `telemetry/ui/vite.config.ts:10978-11017` | `server.port 3000`, proxy `/api` to `http://localhost:7241`, `outDir build` |
| Test runner | `tests/pytest.ini:5749` | `asyncio_mode=auto` |

## 9. Extensibility Points

- New action logic: subclass `Action` or use `@action(reads, writes)` / `@streaming_action` in `burr/core/action.py:1049`; bind runtime params with `.bind(...)`; declare inputs via `inputs`/`optional_and_required_inputs` (burr/core/action.py:1085).
- New conditions: subclass `Condition` or use `when(...)`, `expr(...)`, `safe_expr(...)`, `default` in `burr/core/action.py:920`; wire as third tuple element in `with_transitions` (burr/core/graph.py:1615).
- New lifecycle behavior: subclass `PreRunStepHook` / `PostRunStepHook` (+async), `Pre/PostApplicationExecuteCallHook`, `PostApplicationCreateHook`, span/stream hooks in `burr/lifecycle/base.py:7863`; pass via `ApplicationBuilder.with_hooks(...)` (05-docs.md:1036-1081).
- New persistence backend: implement `BaseStateLoader.load` + `BaseStateSaver.save` (or async variants) in `burr/core/persistence.py:2245`; see `burr/integrations/persisters/b_aiosqlite.py:5008`, `b_asyncpg`, `b_redis`, `b_pymongo` for reference; bridge with `PersisterHook` (burr/core/persistence.py:2405).
- New serialization: register `serialize` singledispatch overloads and `StringDispatch` `__burr_serde__` keys in `burr/core/serde.py:2556`; see `burr/integrations/serde/` for langchain/pandas/pickle/pydantic (burr/integrations/serde/langchain.py:7084).
- New typed state: implement `TypingSystem.state_type / construct_data / construct_state` in `burr/core/typing.py:3030`; reuse `burr/integrations/pydantic.py:6690` (`PydanticTypingSystem`).
- New parallel execution: implement `TaskBasedParallelAction.tasks / reduce` in `burr/core/parallelism.py:2100`; plug executors via `.with_parallel_executor(...)` (e.g. `burr/integrations/ray.py:7003`).
- New observability export: implement `SyncTrackingClient` hook bundle in `burr/tracking/base.py:8871` or tracer factories in `burr/visibility/tracing.py:14058`; see `burr/integrations/langfuse.py:4135` and `burr/integrations/opentelemetry.py:4594`.
- New framework action: wrap Hamilton drivers (`burr/integrations/hamilton.py:3602`), Haystack components (`burr/integrations/haystack.py:3856`), or Bedrock models (`burr/integrations/bedrock.py:3243`) inside standard actions.
- New UI view: add React route under `telemetry/ui/src/App.tsx:670-682` and fetch via generated `DefaultService` in `telemetry/ui/src/api/services/DefaultService.ts:2828`; shared primitives live in `telemetry/ui/src/components/common/`.
- New example: copy the `README.md` + `application.py(application factory)` + `requirements.txt` + `notebook.ipynb` + `statemachine.png` + `__init__.py` contract enforced by `examples/validate_examples.py` (06-examples.md:25812-25909).

## 10. Limitations and Gotchas

- **CLI requires Python 3.10+ while core supports 3.9.** The `[start]`/`[learn]`/`[cli]` extras fail on 3.9; only bare-library use remains compatible (01-overview.md:62-64; 05-docs.md:7373-7376).
- **`__`-prefixed state keys are private and stripped on merge.** `_state_update` drops `__`-prefixed fields and `Graph.visualize` skips `__` internals, so user data stored under `__` names does not survive steps (burr/core/application.py:1440; burr/core/graph.py:1763).
- **Declared reads/writes are enforced, not advisory.** `_run_function` subsets state to `reads`, `_run_reducer` rejects writes to undeclared keys, and AST validation checks `state["key"]` against declared reads; omitting a key raises instead of returning empty (burr/core/action.py:920; burr/core/application.py:1332; burr/core/application.py:1484).
- **MongoDB persister has no async variant.** The persister matrix provides sync+async for SQLite/PostgreSQL/Redis but MongoDB is sync-only via `pymongo` (05-docs.md:9166-9179).
- **UI polls on a fixed 500 ms interval.** `AppView` uses `react-query` polling with `REFRESH_INTERVAL = 500`, which is chatty for large traces and stale for sub-500 ms steps (telemetry/ui/src/components/routes/app/AppView.tsx:7155-7498).
- **Example contract is strict but unevenly applied.** `validate_examples.py` requires `notebook.ipynb`, `application.py`, `README.md`, `statemachine.png`, `__init__.py` plus dash-only names, yet `FILTERLIST` exempts 13 trees (`conversational-rag`, `ml-training`, `integrations`, `deployment`, etc.), so many shipped examples do not satisfy the documented standard (06-examples.md:25812-25909).
- **No asynchronous event-based orchestration.** The documented comparison marks async event orchestration as absent, unlike Temporal; parallelism is task-fan-out plus `asyncio.gather`, not an event bus (01-overview.md:174-181).

## 11. How It Compares to Alternatives

- **LangGraph:** Also explicitly models a state machine and is framework-agnostic, but per the repo comparison lacks an open-source monitoring/tracing UI and non-LLM positioning; Burr pairs the graph with a built-in telemetry UI and SQLite/S3 tracking backends (01-overview.md:174-181; burr/tracking/client.py:8894).
- **Temporal:** Built for asynchronous event-based orchestration and durable execution, which Burr explicitly does not provide; Burr targets in-process decision logic with explicit graphs and human-in-the-loop halts rather than distributed workflow durability (01-overview.md:174-181).
- **LangChain (incl. LCEL):** Agent/tool framework without an explicit state-machine model in the comparison; Burr is used alongside it (LCEL actions in `multi-agent-collaboration/lcel`) as the outer control plane that owns state, transitions, and persistence (01-overview.md:174-181; 06-examples.md:11816-11909).
- **Apache Hamilton:** DAG-based function framework from the same ecosystem without cycles; Burr originated as a harness for state between Hamilton DAG executions and now hosts Hamilton drivers inside cyclic actions via `from_state`/`update_state`/`append_state` (01-overview.md:187-189; 05-docs.md:8582-8592).

Positioning: Burr is the explicit state-machine control plane with local-first persistence and tracking UI, delegating model/retrieval/compute calls to Hamilton, LangChain, Haystack, Bedrock, or plain code rather than competing as a model provider or durable event orchestrator.

## Appendix: Selected Code Snippets

1. Hello-world chatbot wiring (`01-overview.md:101-127`):

```python
from burr.core import action, State, ApplicationBuilder

@action(reads=[], writes=["prompt", "chat_history"])
def human_input(state: State, prompt: str) -> State:
    # your code -- write what you want here, for example
    chat_item = {"role" : "user", "content" : prompt}
    return state.update(prompt=prompt).append(chat_history=chat_item)

@action(reads=["chat_history"], writes=["response", "chat_history"])
def ai_response(state: State) -> State:
    # query the LLM however you want (or don't use an LLM, up to you...)
    response = _query_llm(state["chat_history"]) # Burr doesn't care how you use LLMs!
    chat_item = {"role" : "system", "content" : response}
    return state.update(response=response).append(chat_history=chat_item)

app = (
    ApplicationBuilder()
    .with_actions(human_input, ai_response)
    .with_transitions(
        ("human_input", "ai_response"),
        ("ai_response", "human_input")
    ).with_state(chat_history=[])
    .with_entrypoint("human_input")
    .build()
)
*_, state = app.run(halt_after=["ai_response"], inputs={"prompt": "Who was Aaron Burr, sir?"})
print("answer:", app.state["response"])
```

2. Counter factory with persister and tracker (`06-examples.md:8615-8697`, `examples/hello-world-counter/application.py`):

```python
@action(reads=["counter"], writes=["counter"])
def counter(state: State) -> State:
    result = {"counter": state["counter"] + 1}
    print(f"counted to {result['counter']}")
    return state.update(**result)


def application(
    count_up_to: int = 10,
    partition_key: str = "demo-user",
    app_id: Optional[str] = None,
    storage_dir: Optional[str] = "~/.burr",
    hooks: Optional[List[LifecycleAdapter]] = None,
) -> Application:
    persister = SQLLitePersister("demos.db", "counter", connect_kwargs={"check_same_thread": False})
    persister.initialize()
    return (
        burr.core.ApplicationBuilder()
        .with_actions(counter=counter, result=Result("counter"))
        .with_transitions(
            ("counter", "counter", expr(f"counter < {count_up_to}")),
            ("counter", "result", default),
        )
        .with_identifiers(partition_key=partition_key, app_id=app_id)
        .initialize_from(
            persister,
            resume_at_next_action=True,
            default_state={"counter": 0},
            default_entrypoint="counter",
        )
        .with_state_persister(persister)
        .with_tracker(project="demo_counter", params={"storage_dir": storage_dir})
        .with_hooks(*hooks if hooks else [])
        .build()
    )
```

3. UI route hierarchy (`telemetry/ui/src/App.tsx:608-691`):

```tsx
<Router basename={window.__BURR_BASE_PATH__ || ''}>
  <AppContainer>
    <Routes>
      <Route path="/" element={<Navigate to="/projects" />} />
      <Route path="/projects" element={<ProjectList />} />
      <Route path="/project/:projectId" element={<AppList />} />
      <Route path="/project/:projectId/:partitionKey" element={<AppList />} />
      <Route path="/project/:projectId/:partitionKey/:appId" element={<AppViewContainer />} />
      <Route path="/annotations/:projectId/" element={<AnnotationsViewContainer />} />
      <Route path="/demos/counter" element={<Counter />} />
      <Route path="/demos/chatbot" element={<ChatbotWithTelemetry />} />
      <Route path="/demos/streaming-chatbot" element={<StreamingChatbotWithTelemetry />} />
      <Route path="/demos/email-assistant" element={<EmailAssistantWithTelemetry />} />
      <Route path="/demos/deep-researcher" element={<DeepResearcherWithTelemetry />} />
      <Route path="/admin" element={<AdminView />} />
      <Route path="*" element={<Navigate to="/projects" />} />
    </Routes>
  </AppContainer>
</Router>
```

4. Action base interfaces (`burr/core/action.py:1049`, `burr/core/action.py:1127`):

```python
class Function(abc.ABC):
    @property
    @abc.abstractmethod
    def reads(self) -> list[str]: ...
    @abc.abstractmethod
    def run(self, state: State, **run_kwargs) -> dict: ...
```

```python
class Reducer(abc.ABC):
    @property
    @abc.abstractmethod
    def writes(self) -> list[str]: ...
    @abc.abstractmethod
    def update(self, result: dict, state: State) -> State: ...
```
