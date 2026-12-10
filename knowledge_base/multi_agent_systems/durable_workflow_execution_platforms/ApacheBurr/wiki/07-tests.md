[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tests
**In one sentence:** The `tests/` tree is the executable specification for Burr, covering core actions/state/graph/persistence, serde and persister integrations, tracking/visibility, and Apache release and CI guardrails.
## Key points
- `tests/core/` pins core semantics — `Condition.when` operators (`__eq/__ne/__gt/__gte/__lt/__lte/__in/__notin/__contains/__is/__isnot`), `Condition.expr`/`safe_expr`, graph validation, `State` ops, and sync/async application stepping — with the three largest specs truncated in the chunk (`tests/core/test_action.py:163`, `tests/core/test_application.py:511`, `tests/core/test_parallelism.py:1321`).
- `tests/core/test_state.py` exhaustively checks immutable `State` helpers `get/get_all/merge/subset/append/extend/update/wipe/increment/keys/serialize` plus field-level serde registration (`tests/core/test_state.py:2158`).
- `tests/core/test_serde.py` and `tests/core/test_validation.py` cover only primitives/lists/dicts plus `StringDispatch.register/call` (`tests/core/test_serde.py:2077`) and `assert_set("foo", "foo", "bar")` (`tests/core/test_validation.py:2405`).
- Persister matrix covers SQLite/memory plus `AsyncSQLitePersister.from_values/from_config`, MongoDB, Redis (sync+async, namespaced), PostgreSQL, and `partition_key=None` handling (`tests/core/test_persistence.py:1729`, `tests/integrations/persisters/test_b_aiosqlite.py:2638`).
- Serde integration matrix covers LangChain (`lc_document`/`lc_message`/`lc_document_with_state`), pandas parquet via `pandas_kwargs={"path": ...}`, pickle via `register_type_to_pickle`, and pydantic with `SecurityWarning`/allowlist (`tests/integrations/serde/test_langchain.py:3487`, `tests/integrations/serde/test_pandas.py:3584`, `tests/integrations/serde/test_pickle.py:3659`, `tests/integrations/serde/test_pydantic.py:3710`).
- Tracking/visibility matrix covers `LocalTrackingClient` end-to-end runs, S3 buffering/event-driven backends, `ActionModel.from_action(...).code`, and `ActionSpan` tracer counts, with `test_local_tracking_client.py` and `test_tracing.py` truncated (`tests/tracking/test_bip0042_s3_buffering.py:7692`, `tests/tracking/test_common_models.py:7902`, `tests/visibility/test_tracing.py:8279`).
- Top-level tests guard the Apache release (`apache_release.py`, `verify_apache_artifacts.py`, ASF headers, sdist license scoping, milestone mapping, CI smoke server polling) and set `asyncio_mode=auto` (`tests/pytest.ini:5749`, `tests/test_apache_release.py:5773`, `tests/test_check_asf_headers.py:6251`, `tests/test_ci_smoke_server.py:6433`).
- Chunk truncation limits verification for 10 files (listed in Truncated files below); no claims are made about their cut contents beyond visible headers and leading function names (`09-tests.md:508`, `09-tests.md:964`, `09-tests.md:1726`, `09-tests.md:2074`, `09-tests.md:4193`, `09-tests.md:5538`, `09-tests.md:6985`, `09-tests.md:7689`, `09-tests.md:8276`, `09-tests.md:8638`).
---
## Layout and harness
`tests/__init__.py` and `tests/conftest.py` are license-header-only stubs (17 lines each) (`tests/__init__.py:6`, `tests/conftest.py:142`); the runner config is:
```
[pytest]
asyncio_mode=auto
```
(`tests/pytest.ini:5749`). `tests/test_testing.py` checks `burr.testing.load_test_cases` UTF-8 handling:
```
test_cases, test_ids = load_test_cases(str(test_case_file))
assert test_cases == [({"message": "café"}, {"response": "résumé"})]
assert test_ids == ["summarize-handles_utf8"]
```
(`tests/test_testing.py:7329`).

## tests/common
`tests/common/test_async_utils.py` (111 lines) covers `arealize` and `asyncify_generator` over sync/async and empty generators (`tests/common/test_async_utils.py:27`):
```
result = [item async for item in async_generator]
assert result == [0, 1, 2, 3, 4], "Should convert sync generator to async generator"
```
```
result = await arealize(generator)
assert result == [0, 1, 2, 3, 4], "Should convert sync generator to list"
```
(`tests/common/test_async_utils.py:52`, `tests/common/test_async_utils.py:77`).

## tests/core
| File | Visible coverage |
|---|---|
| `test_action.py` (1450 lines) | `is_async`, `BasicAction` reads/writes/tags, `with_name`, `Condition`/`when`/operators/`expr`/`safe_expr`; truncated (`tests/core/test_action.py:163`) |
| `test_application.py` (4358 lines) | `_run_function`, async variants, streaming, lifecycle hooks (`PassedInAction`, `CallCaptureTracker`, `ActionTrackerAsync`); truncated (`tests/core/test_application.py:511`) |
| `test_graph.py` (207 lines) | `_validate_transitions`, `_validate_actions`, `GraphBuilder.with_actions/with_transitions/with_graph`, `get_next_node`, `get_actions_by_tag` (`tests/core/test_graph.py:967`) |
| `test_graphviz_display.py` (102 lines) | `graph.visualize(output_file_path, write_dot)`, `include_state=True` multiline labels (`tests/core/test_graphviz_display.py:1178`) |
| `test_implementations.py` (33 lines) | `Placeholder(reads=["foo"], writes=["bar"]).with_name("test")` raises `NotImplementedError` on `run`/`update` (`tests/core/test_implementations.py:1284`) |
| `test_parallelism.py` (1230 lines) | `MapActions/MapStates/RunnableGraph/SubGraphTask`, `map_reduce_action`, `RayExecutor`-adjacent collatz maps; truncated (`tests/core/test_parallelism.py:1321`) |
| `test_persistence.py` (402 lines) | sync + async save/load/list, `initialize`/`is_initialized`/`cleanup`, `RuntimeError("Uninitialized persister")`, `partition_key=None`; tail truncated (`tests/core/test_persistence.py:1729`) |
| `test_serde.py` (77 lines) | `serialize`/`deserialize` primitives, `StringDispatch.register/call` (`tests/core/test_serde.py:2077`) |
| `test_state.py` (243 lines) | `State` accessors and `register_field_serde` (`tests/core/test_state.py:2158`) |
| `test_validation.py` (30 lines) | `assert_set("foo", "foo", "bar")` and `ValueError` on `None` (`tests/core/test_validation.py:2405`) |

Verbatim excerpts:
```
cond = Condition.when(foo="bar")
assert cond.name == "foo=bar"
```
(`tests/core/test_action.py:277`).
```
@pytest.mark.parametrize("kwargs,state_dict,expected", [({"age__eq": 18}, {"age": 18}, True), ...])
def test_condition_when_operators(kwargs, state_dict, expected):
    cond = Condition.when(**kwargs)
```
(`tests/core/test_action.py:298`).
```
_validate_transitions([("counter", "counter", Condition.expr("count < 10")), ("counter", "result", default)], {"counter", "result"})
```
(`tests/core/test_graph.py:1037`).
```
def persistence(request):
    which = request.param["which"]  # params=[{"which": "sqlite"}, {"which": "memory"}]
    if which == "sqlite":
        persister = SQLLitePersister(db_path=":memory:", table_name="test_table")
```
(`tests/core/test_persistence.py:1755`).
```
persistence.save("partition_key", "app_id", 1, "position", State({"key": "value"}), "status")
loaded_state = persistence.load("partition_key", "app_id")
assert loaded_state["state"] == State({"key": "value"})
```
(`tests/core/test_persistence.py:1784`).
```
register_field_serde("my_field", my_field_serializer, my_field_deserializer)
```
(`tests/core/test_state.py:2308`).

## tests/integration_tests
`tests/integration_tests/test_app.py` (195 lines) rebuilds one app per step across `basic_action → pydantic_action → langchain_action → terminal_action` with both `LocalTrackingClient` and `SQLLitePersister` backends (`tests/integration_tests/test_app.py:2439`):
```
@action(reads=[], writes=["dict"])
def basic_action(state: State, user_input: str) -> tuple[dict, State]:
```
```
def build_application(sqllite_persister, tracker, partition_key, app_id):
    persister = sqllite_persister or tracker
```
(`tests/integration_tests/test_app.py:2467`, `tests/integration_tests/test_app.py:2497`); asserts `state.serialize() == {"__PRIOR_STEP": "basic_action", "__SEQUENCE_ID": 0, ...}` and `sqllite_persister.list_app_ids(partition_key="") == ["integration-test"]` (`tests/integration_tests/test_app.py:2541`, `tests/integration_tests/test_app.py:2589`).

## tests/integrations/persisters
| File | Visible coverage |
|---|---|
| `test_b_aiosqlite.py` (306 lines) | `copy`, `from_values`/`from_config` context managers, double-consume `RuntimeError("already been consumed")`, end-to-end `abuild`/`arun` resume (`tests/integrations/persisters/test_b_aiosqlite.py:2638`) |
| `test_b_mongodb.py` (104 lines) | save/load/list, nonexistent key, backwards compat, pickle serialization, optional partition key (`tests/integrations/persisters/test_b_mongodb.py:2948`) |
| `test_b_pymongo_driver_info.py` (80 lines) | driver name/version, `from_values` driver-info passthrough, `append_metadata` gating (`tests/integrations/persisters/test_b_pymongo_driver_info.py:3056`) |
| `test_b_redis.py` (175 lines) | sync+async save/load/list with and without namespace (`_ns`), backwards-compat class, pickle (`tests/integrations/persisters/test_b_redis.py:3140`) |
| `test_postgresql.py` (164 lines) | sync+async save/load/list, `is_initialized`, pickle (`tests/integrations/persisters/test_postgresql.py:3319`) |

Verbatim:
```
async with AsyncSQLitePersister.from_values(db_path=db_path) as persister:
```
(`tests/integrations/persisters/test_b_aiosqlite.py:2748`).
```
config = {"db_path": db_path, "table_name": "burr_state"}
async with AsyncSQLitePersister.from_config(config) as persister:
```
(`tests/integrations/persisters/test_b_aiosqlite.py:2759`).

## tests/integrations/serde
- LangChain: `lc_document`, `lc_message` (py>=3.10), `lc_document_with_state` round-trips through `state.State.serialize/deserialize`, asserting `serde.KEY not in ng` (`tests/integrations/serde/test_langchain.py:3487`).
- pandas: `og.serialize(pandas_kwargs={"path": tmp_path})` yields `serde.KEY == "pandas.DataFrame"` and `df_<sha256>.parquet`; missing `pandas_kwargs`/`path` raises informative `ValueError` (`tests/integrations/serde/test_pandas.py:3584`).
- pickle: `pickle.register_type_to_pickle(User)` then `serde.KEY == "pickle"` round-trip preserving `name`/`email` (`tests/integrations/serde/test_pickle.py:3659`).
- pydantic: `serde.KEY == "pydantic"` with `__pydantic_class`; unlisted modules emit `SecurityWarning`, allowlisted modules pass via `set_allowlist`/`_is_module_allowed` (`tests/integrations/serde/test_pydantic.py:3710`).

## tests/integrations frameworks and observability
| File | Visible coverage |
|---|---|
| `test_bip0042_bedrock.py` (376 lines) | guardrail validation + action/streaming interfaces; truncated (`tests/integrations/test_bip0042_bedrock.py:3872`) |
| `test_burr_hamilton.py` (116 lines) | `set_driver`, `_extract_inputs` overrides, `reads`/`writes`, multi-input run steps (`tests/integrations/test_burr_hamilton.py:4196`) |
| `test_burr_haystack.py` (375 lines) | input/output socket mapping incl. sequences, component source, run with external/state/bound/mixed params (`tests/integrations/test_burr_haystack.py:4316`) |
| `test_burr_langfuse.py` (279 lines) | span structure/attributes, `capture_state=False`, session/user overrides, exception records, client-vs-kwargs and tracer-vs-provider rejection (`tests/integrations/test_burr_langfuse.py:4695`) |
| `test_burr_opentelemetry.py` (195 lines) | attribute conversion + span-processor on_start/on_end with None/valid tracker (`tests/integrations/test_burr_opentelemetry.py:4978`) |
| `test_burr_pydantic.py` (782 lines) | subset models, `model_to_dict`, `merge_to_state`/`model_from_state`, signature validation; truncated (`tests/integrations/test_burr_pydantic.py:5177`) |
| `test_burr_pydantic_future_annotations.py` (26 lines) | future-annotations import guard (`tests/integrations/test_burr_pydantic_future_annotations.py:5541`) |
| `test_burr_ray.py` (145 lines) | `RayExecutor.submit(lambda x: x * x, num)` squares plus `MapStates` Collatz end-to-end with `.with_parallel_executor(RayExecutor)` (`tests/integrations/test_burr_ray.py:5571`) |
| `test_opentelemetry.py` (25 lines) | `set(typing.get_args(burr_otel.INSTRUMENTS)) == set(burr_otel.INSTRUMENTS_SPECS.keys())` (`tests/integrations/test_opentelemetry.py:5720`) |

## tests/tracking and tests/visibility
- `test_bip0042_s3_buffering.py` (206 lines): `S3Settings`, SQLite-S3 init, `is_event_driven`, SQS message parsing, query/file buffering, event handling (`tests/tracking/test_bip0042_s3_buffering.py:7692`).
- `test_common_models.py` (47 lines): `ActionModel.from_action(ActionWithCustomSource().with_name("foo"))` returns `model.code == "custom source code"` via `get_source` (`tests/tracking/test_common_models.py:7902`).
- `test_local_tracking_client.py` (668 lines): `sample_application` counter app with `with_tracker(project=..., tracker="local", params={"storage_dir": log_dir})`, broken-run, fork/parent partition keys; tail truncated (`tests/tracking/test_local_tracking_client.py:7953`).
- `test_tracing.py` (665 lines): `ActionSpan` tracer span counts (sync/async/nested), spawn, pre-span lifecycle hooks; tail truncated (`tests/visibility/test_tracing.py:8279`).

## Release, license, and CI tests
- `test_apache_release.py` (289 lines) loads `scripts/apache_release.py` and checks sdist license swap (`LICENSE-sdist`), `SOURCE_DATE_EPOCH` handling, `_parse_rc_label`, promotion artifact sets (9 files), and `twine upload` sdist+wheel selection (`tests/test_apache_release.py:5773`).
- `test_apache_release_email.py` (181 lines) checks vote/result/announce email parsers and templates plus changelog summary (`tests/test_apache_release_email.py:6066`).
- `test_check_asf_headers.py` (178 lines) loads `scripts/check_asf_headers.py` and checks `_has_asf_header` (first-`HEADER_SEARCH_LINES` window), `.rat-excludes` loading, `_is_excluded` globs, and `main` exit 0/1 (`tests/test_check_asf_headers.py:6251`).
- `test_ci_smoke_server.py` (209 lines) checks `_should_cleanup(explicit=None/True/False)` vs `GITHUB_ACTIONS`, `--cleanup/--no-cleanup` parsing, and `_poll_projects` until the project appears (`tests/test_ci_smoke_server.py:6433`).
- `test_end_to_end.py` (503 lines): Collatz function-API and parallel unreliable-task runs; truncated (`tests/test_end_to_end.py:6646`).
- `test_milestone_management_preview.py` (89 lines): main vs `release/` vs `apache-burr-release` branch → milestone mapping (`tests/test_milestone_management_preview.py:6988`).
- `test_release_config.py` (244 lines): sdist license scoping and examples include/exclude coverage (`tests/test_release_config.py:7081`).
- `test_verify_apache_artifacts.py` (451 lines): tarball/wheel content, reproducible-build comparison, RAT XML, wheel hashes; tail truncated (`tests/test_verify_apache_artifacts.py:7377`).

## Truncated files
The chunk replaces bodies with `(truncated, N more characters)` notes; do not infer cut contents: `tests/core/test_action.py` (`09-tests.md:508`), `tests/core/test_application.py` (`09-tests.md:964`), `tests/core/test_parallelism.py` (`09-tests.md:1726`), `tests/core/test_persistence.py` (`09-tests.md:2074`), `tests/integrations/test_bip0042_bedrock.py` (`09-tests.md:4193`), `tests/integrations/test_burr_pydantic.py` (`09-tests.md:5538`), `tests/test_end_to_end.py` (`09-tests.md:6985`), `tests/test_verify_apache_artifacts.py` (`09-tests.md:7689`), `tests/tracking/test_local_tracking_client.py` (`09-tests.md:8276`), `tests/visibility/test_tracing.py` (`09-tests.md:8638`).

**Covers:** tests/__init__.py, tests/conftest.py, tests/pytest.ini, tests/common/test_async_utils.py, tests/core/test_action.py, tests/core/test_application.py, tests/core/test_graph.py, tests/core/test_graphviz_display.py, tests/core/test_implementations.py, tests/core/test_parallelism.py, tests/core/test_persistence.py, tests/core/test_serde.py, tests/core/test_state.py, tests/core/test_validation.py, tests/integration_tests/test_app.py, tests/integrations/persisters/test_b_aiosqlite.py, tests/integrations/persisters/test_b_mongodb.py, tests/integrations/persisters/test_b_pymongo_driver_info.py, tests/integrations/persisters/test_b_redis.py, tests/integrations/persisters/test_postgresql.py, tests/integrations/serde/test_langchain.py, tests/integrations/serde/test_pandas.py, tests/integrations/serde/test_pickle.py, tests/integrations/serde/test_pydantic.py, tests/integrations/test_bip0042_bedrock.py, tests/integrations/test_burr_hamilton.py, tests/integrations/test_burr_haystack.py, tests/integrations/test_burr_langfuse.py, tests/integrations/test_burr_opentelemetry.py, tests/integrations/test_burr_pydantic.py, tests/integrations/test_burr_pydantic_future_annotations.py, tests/integrations/test_burr_ray.py, tests/integrations/test_opentelemetry.py, tests/test_apache_release.py, tests/test_apache_release_email.py, tests/test_check_asf_headers.py, tests/test_ci_smoke_server.py, tests/test_end_to_end.py, tests/test_milestone_management_preview.py, tests/test_release_config.py, tests/test_testing.py, tests/test_verify_apache_artifacts.py, tests/tracking/test_bip0042_s3_buffering.py, tests/tracking/test_common_models.py, tests/tracking/test_local_tracking_client.py, tests/visibility/test_tracing.py
