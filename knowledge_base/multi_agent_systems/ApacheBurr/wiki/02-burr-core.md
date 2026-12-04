> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Burr core (`burr/`)

**In one sentence:** The `burr/` package implements the state-machine agent runtime — actions with declared reads/writes, immutable `State`, `Graph`/`GraphBuilder` transitions, `ApplicationBuilder`/`Application` execution, persistence, parallelism, lifecycle hooks, CLI, integrations, and tracking clients.

## Key points

- Actions split compute (`Function.run(state, **run_kwargs) -> dict`) from state update (`Reducer.update(result, state) -> State`) with declared `reads`/`writes`/`inputs`, and single-step actions return `State` or `(dict, State)` (burr/core/action.py:1049 / burr/core/action.py:1127 / burr/core/action.py:1171).
- `State` is immutable with `subset()`, `update()`, `merge()`, `wipe()`, plus `StateDelta`/`SetFields` operations and per-field serde via `register_field_serde(field_name, serializer, deserializer)` (burr/core/state.py:2735 / burr/core/state.py:2699).
- `Graph` holds `actions` + `transitions`, resolves the next node via `get_next_node(prior_step, state, entrypoint)` evaluating `condition.run(state)[Condition.KEY]`, and visualizes with graphviz (`visualize(output_file_path, include_conditions, include_state, view, engine, write_dot)`) (burr/core/graph.py:1697 / burr/core/graph.py:1733 / burr/core/graph.py:1763).
- `ApplicationBuilder` wires graph, entrypoint, state, identifiers (`app_id`, `partition_key`, `sequence_id`), tracker, persisters, and lifecycle adapters; `Application` runs `step`/`iterate`/`run` (+ async/streaming variants) and restricts each function to `state.subset(*function.reads)` (burr/core/application.py:1402 / burr/core/application.py:1326).
- Persistence is a loader/saver pair (`BaseStateLoader.load(partition_key, app_id, sequence_id)` / `BaseStateSaver.save(partition_key, app_id, sequence_id, position, state, status)`) bridged to execution by `PersisterHook`, with `SQLitePersister.from_values(db_path, table_name, serde_kwargs, connect_kwargs)` and `DevNullPersister` stubs (burr/core/persistence.py:2245 / burr/core/persistence.py:2317 / burr/core/persistence.py:2405 / burr/core/persistence.py:2503).
- Parallelism runs subgraphs as `SubGraphTask(graph, inputs, state, application_id, tracker, state_persister, state_initializer)` child applications via `TaskBasedParallelAction.tasks(state, context)` + `reduce(state, states)` using executors or `asyncio.gather` (burr/core/parallelism.py:2005 / burr/core/parallelism.py:2100).
- Lifecycle, tracking, serde, and CLI scaffold the runtime: `PreRunStepHook`/`PostRunStepHook` (+ async/execute-call/span/stream variants), `SyncTrackingClient` hook bundle, `serialize` singledispatch + `deserializer` string-dispatch on `__burr_serde__`, and `burr` click commands `build-ui`, `run_server`, `demo_server`, `build_and_publish`, `generate_demo_data` (burr/lifecycle/base.py:7863 / burr/tracking/base.py:8871 / burr/core/serde.py:2556 / burr/cli/__main__.py:174).

---

## CLI (`burr/cli`)

Click entrypoint `cli()` defines the `burr` command group (burr/cli/__main__.py:174):

```python
@click.group()
def cli():
    pass
```

Backend selection is a fixed map (burr/cli/__main__.py:203):

```python
BACKEND_MODULES = {
    "local": "burr.tracking.server.backend.LocalBackend",
    "s3": "burr.tracking.server.s3.backend.SQLiteS3Backend",
}
```

`_run_server(port, dev_mode, no_open, no_copy_demo_data, initial_page="", host="127.0.0.1", backend="local")` launches `uvicorn burr.tracking.server.run:app`, optionally copies demo data from `files("burr").joinpath("tracking/server/demo_data")` to `$burr_path`/`~/.burr`, sets `BURR_BACKEND_IMPL`, and opens `http://localhost:{port}/{initial_page}` when polled `/ready` succeeds (burr/cli/__main__.py:209).

| Command | Flags / params | Behavior |
|---|---|---|
| `build-ui` | — | `npm install --prefix telemetry/ui`, `npm run build --prefix telemetry/ui`, copy to `burr/tracking/server/build/` (burr/cli/__main__.py:179) |
| `run_server` | `--port` (default `7241`), `--dev-mode`, `--no-open`, `--no-copy-demo_data`, `--host` (default `127.0.0.1`), `--backend local\|s3` | Forwards to `_run_server` (burr/cli/__main__.py:257) |
| `demo_server` | `--port` (default `7241`) | `_run_server(port, True, False, False, "demos/chatbot")` (burr/cli/__main__.py:280) |
| `build_and_publish` | `--prod`, `--no-wipe-dist` | Builds UI, wipes `dist/`, `python3 -m build`, `twine upload --repository pypi\|testpypi` (burr/cli/__main__.py:286) |
| `generate_demo_data` | `--s3-bucket`, `--data-dir` (default `burr/tracking/server/demo_data`), `--unique-app-names`, `--no-clear-current-data` | Calls `burr.cli.demo_data.generate_all` (burr/cli/__main__.py:304) |
| `test_case` group | `create`, `run` (via `import_from_file(file_path)`, `PYTEST_TEMPLATE`) | Strips `__`-prefixed keys via `_remove_private_keys`, emits pytest file with `@pytest.mark.file_name("{FILE_NAME}")` (burr/cli/__main__.py:334 / burr/cli/__main__.py:365 / burr/cli/__main__.py:386) |

`burr/cli/demo_data.py` generates the shipped demo projects (burr/cli/demo_data.py:447):

- `generate_chatbot_data(data_dir, s3_bucket, use_traces, unique_app_names)` — projects `demo_chatbot` / `demo_chatbot_with_traces`, apps `chat-1-giraffe` … `chat-6-demonstrate-errors`, entrypoint `"prompt"`, `halt_after=["response"]` (burr/cli/demo_data.py:453).
- `generate_counter_data(data_dir, s3_bucket, unique_app_names)` — project `demo_counter`, `counts = [1, 10, 100, 50, 42]`, `GraphBuilder().with_actions(counter=counter, result=Result("counter"))` with `expr("counter < count_to")` / `default`, entrypoint `"counter"` (burr/cli/demo_data.py:523).
- `generate_rag_data(...)` — project `demo_conversational-rag`, entrypoint `"human_converse"`, `halt_after=["ai_converse", "terminal"]` (burr/cli/demo_data.py:562).
- `generate_all(data_dir, s3_bucket, unique_app_names)` runs chatbot, chatbot-with-traces, counter, and RAG in order (burr/cli/demo_data.py:615).

## Common utilities (`burr/common`)

`burr/common/types.py` defines cross-cutting types (burr/common/types.py:788):

```python
@dataclasses.dataclass
class ParentPointer:
    app_id: str
    partition_key: Optional[str]
    sequence_id: Optional[int]
```

```python
class BaseCopyable(abc.ABC):
    @abc.abstractmethod
    def copy(self) -> "Self":
        pass
```

`burr/common/async_utils.py` unifies sync/async execution (burr/common/async_utils.py:680):

```python
SyncOrAsyncIterable = Union[AsyncIterable[T], List[T]]
SyncOrAsyncGenerator = Union[Generator[GenType, None, None], AsyncGenerator[GenType, None]]
SyncOrAsyncGeneratorOrItemOrList = Union[SyncOrAsyncGenerator[GenType], List[GenType], GenType]
```

- `_AsyncPersisterContextManager(coro)` makes an async persister factory usable via both `await` and `async with`; each instance is single-use (`RuntimeError` on second consume) (burr/common/async_utils.py:685).
- `asyncify_generator(generator)` yields sync or async generators as an async generator (burr/common/async_utils.py:725).
- `arealize(maybe_async_generator)` collects either kind into `List[GenType]` (burr/common/async_utils.py:741).

## Core state machine (`burr/core`)

Public surface re-exported by `burr/core/__init__.py` (burr/core/__init__.py:823):

```python
from burr.core.action import (Action, Condition, Result, action, default, expr, safe_expr, type_eraser, when)
from burr.core.application import (Application, ApplicationBuilder, ApplicationContext, ApplicationGraph)
from burr.core.graph import Graph, GraphBuilder
from burr.core.state import State
```

### Actions (`burr/core/action.py`)

Base interfaces (burr/core/action.py:1049 / burr/core/action.py:1127):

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

`Action.with_name(name)` copies the action and sets `_name` once; `name`, `single_step`, `streaming`, `schema`, `get_source()`, `input_schema()` describe it (burr/core/action.py:1178). `type_eraser(func)` wraps `run`/`stream_run`/`run_and_update` overrides with explicit params to avoid mypy override errors (burr/core/action.py:973). `_validate_declared_reads(fn, declared_reads)` AST-checks `state["key"]` subscripts against declared reads (burr/core/action.py:920). Inputs validation splits `inputs` into `(required, optional)` via `optional_and_required_inputs` and raises on missing/additional keys (burr/core/action.py:1085).

### Application (`burr/core/application.py`)

Module constants and guards (burr/core/application.py:1326 / burr/core/application.py:1333):

```python
PRIOR_STEP = "__PRIOR_STEP"
SEQUENCE_ID = "__SEQUENCE_ID"
```

```python
def _run_function(function: Function, state: State, inputs: Dict[str, Any], name: str) -> dict:
    state_to_use = state.subset(*function.reads)
    function.validate_inputs(inputs)
```

`_state_update(state_to_modify, modified_state)` merges while dropping `__`-prefixed private fields and honoring deletes (burr/core/application.py:1440). `_run_reducer` rejects writes to undeclared keys and missing `writes` (burr/core/application.py:1484). `_adjust_single_step_output` accepts only `State` or `(dict, State)` tuples (burr/core/application.py:1352). `_remap_dunder_parameters(run_method, inputs, vars_to_remap)` remaps `__context`/`__tracer` for name-mangled signatures (burr/core/application.py:1371).

### Graph (`burr/core/graph.py`)

```python
@dataclasses.dataclass
class Transition:
    from_: Action
    to: Action
    condition: Condition
```

```python
@dataclasses.dataclass
class Graph:
    actions: List[Action]
    transitions: List[Transition]
```

Validation: `_validate_actions` requires ≥1 action with unique names; `_validate_transitions` requires both endpoints in `actions` and rejects redundant defaults after a `default` transition (burr/core/graph.py:1599 / burr/core/graph.py:1615). `get_next_node(prior_step, state, entrypoint)` returns the entrypoint when `prior_step is None`, else the first transition whose `condition.run(state)[Condition.KEY]` is truthy (burr/core/graph.py:1733). `visualize(output_file_path, include_conditions, include_state, view, engine="graphviz", write_dot, **engine_kwargs)` draws actions as rounded boxes, `input: <name>` dashed nodes (skipping `__` internals), default edges solid and conditional edges dashed (burr/core/graph.py:1763). `Placeholder(reads, writes)` models unwritten actions and raises `NotImplementedError` on `run`/`update` (burr/core/implementations.py:1880).

### Parallelism (`burr/core/parallelism.py`)

```python
@dataclasses.dataclass
class RunnableGraph:
    graph: Graph
    entrypoint: str
    halt_after: List[str]
```

```python
@dataclasses.dataclass
class SubGraphTask:
    graph: RunnableGraph
    inputs: Dict[str, Any]
    state: State
    application_id: str
    tracker: Optional[TrackingClient] = None
    state_persister: Optional[BaseStateSaver] = None
    state_initializer: Optional[BaseStateLoader] = None
```

`RunnableGraph.create(from_)` wraps an `Action`/callable in a single-node graph (burr/core/parallelism.py:1978). `SubGraphTask._create_app_builder(parent_context)` cascades `partition_key`, sets spawning parent, and chooses `initialize_from(...)` vs `with_entrypoint(...).with_state(...)` (burr/core/parallelism.py:2020). `TaskBasedParallelAction` requires `tasks(state, context)` generator + `reduce(state, states)`; sync uses the supplied executor, async uses `asyncio.gather` (burr/core/parallelism.py:2100). Type aliases control cascading: `TrackerBehavior`, `StatePersisterBehavior`, `StateInitializerBehavior` with `"cascade"` literals (burr/core/parallelism.py:1997).

### Persistence (`burr/core/persistence.py`)

```python
class PersistedStateData(TypedDict):
    partition_key: str
    app_id: str
    sequence_id: int
    position: str
    state: State
    created_at: str
    status: str
```

| Class | Key methods |
|---|---|
| `BaseStateLoader` / `AsyncBaseStateLoader` | `load(partition_key, app_id, sequence_id=None, **kwargs) -> Optional[PersistedStateData]`, `list_app_ids(partition_key, **kwargs)` (burr/core/persistence.py:2245) |
| `BaseStateSaver` / `AsyncBaseStateSaver` | `initialize()`, `is_initialized()`, `save(partition_key, app_id, sequence_id, position, state, status: "completed"\|"failed")` (burr/core/persistence.py:2303) |
| `BaseStatePersister` / `AsyncBaseStatePersister` | Combined loader+saver utility interfaces (burr/core/persistence.py:2393) |
| `PersisterHook` / `PersisterHookAsync` | `post_run_step(...)` saving `"completed"` vs `"failed"` (burr/core/persistence.py:2405) |
| `DevNullPersister` / `AsyncDevNullPersister` | Testing no-ops returning `None`/`[]` (burr/core/persistence.py:2455) |
| `SQLitePersister` | `from_config(config)`, `from_values(db_path, table_name="burr_state", serde_kwargs=None, connect_kwargs=None)` (burr/core/persistence.py:2506) |

### State, serde, typing, validation

- `register_field_serde(field_name, serializer, deserializer)` requires both callables to accept `**kwargs` (burr/core/state.py:2699). `StateDelta` requires `name()`, `reads()`, `writes()`, `apply_mutate(inputs)` with dataclass `serialize()`/`deserialize()`; `SetFields(values)` implements `"set"` (burr/core/state.py:2735 / burr/core/state.py:2787).
- `burr/core/serde.py`: `KEY = "__burr_serde__"`; `StringDispatch.register(key)`/`call(key, *args, **kwargs)` with missing-key error hinting at `burr.integrations.serde.pandas`; `deserialize(value, **kwargs)` recurses dicts/lists; `serialize` is `singledispatch` defaulting non-`None` to `str(value)` with `str/int/float/bool`, `dict`, `list` registrations (burr/core/serde.py:2556 / burr/core/serde.py:2610 / burr/core/serde.py:2627).
- `burr/core/typing.py`: `TypingSystem.state_type()`, `state_pre_action_run_type(action, graph)`, `state_post_action_run_type(action, graph)`, `construct_data(state)`, `construct_state(data)`; `ActionSchema.state_input_type()`, `state_output_type()`, `intermediate_result_type()`; `DictBasedTypingSystem` is the dict no-op (burr/core/typing.py:3030).
- `burr/core/validation.py`: `BASE_ERROR_MESSAGE` Discord banner and `assert_set(value, field, method)` requiring `with_actions`-style builder calls (burr/core/validation.py:3176 / burr/core/validation.py:3184).

## Integrations (`burr/integrations`)

`burr/integrations/base.py` (burr/integrations/base.py:3234):

```python
def require_plugin(import_error: ImportError, plugin_name: str):
    raise ImportError(f"Missing plugin {plugin_name}! ... burr[{plugin_name}] ...")
```

| Module | Role visible in chunk |
|---|---|
| `bedrock.py` (368 lines) | AWS Bedrock LLM integration (burr/integrations/bedrock.py:3243) |
| `hamilton.py` (250 lines) | Hamilton DAG integration (burr/integrations/hamilton.py:3602) |
| `haystack.py` (391 lines) | Haystack retrieval integration (burr/integrations/haystack.py:3856) |
| `langfuse.py` (415 lines) | Langfuse observability hooks (burr/integrations/langfuse.py:4135) |
| `notebook.py` (177 lines) | Notebook display helpers (burr/integrations/notebook.py:4413) |
| `opentelemetry.py` (748 lines) | OpenTelemetry tracing adapters (burr/integrations/opentelemetry.py:4594) |
| `persisters/` | `b_aiosqlite` (324 lines), `b_asyncpg` (426 lines), `b_mongodb` (89 lines), `b_psycopg2` (308 lines), `b_pymongo` (236 lines), `b_redis` (424 lines), `postgresql` (81 lines) async/sync DB persisters (burr/integrations/persisters/b_aiosqlite.py:5008) |
| `pydantic.py` (424 lines) | Pydantic state/action schemas (burr/integrations/pydantic.py:6690) |
| `ray.py` (56 lines) | Ray execution integration (burr/integrations/ray.py:7003) |
| `serde/` | `langchain` (96 lines), `pandas` (83 lines), `pickle` (75 lines), `pydantic` (111 lines) serializers for `__burr_serde__` (burr/integrations/serde/langchain.py:7084) |
| `streamlit.py` (306 lines) | Streamlit UI integration (burr/integrations/streamlit.py:7465) |

## Lifecycle hooks (`burr/lifecycle`)

Re-exports in `burr/lifecycle/__init__.py`: `LifecycleAdapter`, `PreRunStepHook`, `PostRunStepHook` (+ async), `Pre/PostApplicationExecuteCallHook` (+ async), `PostApplicationCreateHook`, `PreStartSpanHook`, `PostEndSpanHook`, `StateAndResultsFullLogger` (burr/lifecycle/__init__.py:7795).

Hook signatures all use keyword-only `app_id`, `partition_key`, `sequence_id`/`state` plus hook-specific fields (burr/lifecycle/base.py:7863):

- `PreRunStepHook.pre_run_step(*, app_id, partition_key, sequence_id, state, action, inputs, **future_kwargs)` (burr/lifecycle/base.py:7863).
- `PostRunStepHook.post_run_step(*, app_id, partition_key, sequence_id, state, action, result, exception, **future_kwargs)` (burr/lifecycle/base.py:7917).
- `PostApplicationCreateHook.post_application_create(*, app_id, partition_key, state, application_graph, parent_pointer, spawning_parent_pointer, **future_kwargs)` (burr/lifecycle/base.py:7975).
- Span/stream/execute hooks: `PreStartSpanHook`, `PostEndSpanHook`, `DoLogAttributeHook`, `PreApplicationExecuteCallHook(method: ExecuteMethod)`, `PostApplicationExecuteCallHook`, `PreStartStreamHook`, `PostStreamItemHook` with `ExecuteMethod = step|astep|iterate|aiterate|run|arun|stream_result|astream_result|stream_iterate|astream_iterate` (burr/lifecycle/base.py:8006 / burr/lifecycle/base.py:8124).
- `StateAndResultsFullLogger(jsonl_path, mode="append"|"w", json_dump=safe_json)` requires `.jsonl` suffix and logs `state/action/result/exception/start_time/end_time` per step; `SlowDownHook(pre_sleep_time=0.5, post_sleep_time=0.5)` (burr/lifecycle/default.py:8301 / burr/lifecycle/default.py:8354).

## Support, tracking, and visibility

- `burr/log_setup.py`: `LOG_LEVELS` map and `setup_logging(log_level=logging.INFO)` adding a `[%(levelname)s] %(asctime)s %(name)s(%(lineno)s)` stdout handler once (burr/log_setup.py:8623 / burr/log_setup.py:8635).
- `burr/system.py`: `IS_WINDOWS = os.name == "nt"`, `utc` compat shim, `now()` (burr/system.py:8673 / burr/system.py:8681).
- `burr/telemetry.py`: removed-per-ASF stub; `disable_telemetry()` and `is_telemetry_enabled() -> False` both warn `DeprecationWarning` (burr/telemetry.py:8716 / burr/telemetry.py:8726).
- `burr/version.py` (29 lines), `burr/tracking/utils.py` (25 lines), `burr/testing/__init__.py` (68 lines) provide version, tracking helpers, and test utilities (burr/version.py:14000 / burr/tracking/utils.py:13971 / burr/testing/__init__.py:8737).
- `burr/tracking/base.py`: `SyncTrackingClient` bundles `PostApplicationCreateHook`, `PreRunStepHook`, `PostRunStepHook`, `PreStartSpanHook`, `PostEndSpanHook`, `DoLogAttributeHook`, `PreStartStreamHook`, `PostStreamItemHook`, `PostEndStreamHook`; alias `TrackingClient = SyncTrackingClient` (burr/tracking/base.py:8871 / burr/tracking/base.py:8891).
- `burr/tracking/client.py` (681 lines) and `burr/tracking/s3client.py` (514 lines) implement local and S3 tracking clients used by demo-data generation (burr/tracking/client.py:8894 / burr/tracking/s3client.py:9535).
- `burr/visibility/tracing.py` (491 lines) implements `ActionSpan`/tracer factories consumed by lifecycle span hooks (burr/visibility/tracing.py:14058).
- `burr/tracking/server/` ships the local backend (`backend.py`, 560 lines), S3 backend (`s3/backend.py`, 894 lines), FastAPI runner (`run.py`, 454 lines), schemas, settings/models/utils, and `demo_data/` JSON/JSONL snapshots for chatbot, chatbot-with-traces, conversational-rag, and counter projects (burr/tracking/server/backend.py:9880 / burr/tracking/server/s3/backend.py:12151 / burr/tracking/server/run.py:11564).

**Truncation note:** the chunk truncates full source for `burr/cli/__main__.py`, `burr/core/action.py`, `burr/core/application.py`, `burr/core/graph.py`, `burr/core/parallelism.py`, `burr/core/persistence.py`, `burr/core/state.py`, `burr/integrations/bedrock.py`, `burr/integrations/haystack.py`, `burr/integrations/langfuse.py`, `burr/integrations/opentelemetry.py`, `burr/integrations/persisters/b_aiosqlite.py`, `burr/integrations/persisters/b_asyncpg.py`, `burr/integrations/persisters/b_redis.py`, `burr/integrations/pydantic.py`, `burr/lifecycle/base.py`, `burr/tracking/client.py`, `burr/tracking/s3client.py`, `burr/tracking/server/backend.py`, `burr/tracking/server/run.py`, `burr/tracking/server/s3/backend.py`, `burr/visibility/tracing.py`, and the large `demo_data/*/log.jsonl` snapshots — claims above use only the visible prefixes, not the cut remainders.

**Covers:** `burr/cli/`, `burr/common/`, `burr/core/`, `burr/integrations/`, `burr/lifecycle/`, `burr/tracking/`, `burr/visibility/`, `burr/log_setup.py`, `burr/system.py`, `burr/telemetry.py`, `burr/testing/`, `burr/version.py`
