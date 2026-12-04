[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# tests
**In one sentence:** The `tests/` suite is Prefect's pytest harness — mirroring `src/prefect/` — that verifies flows, tasks, CLI, client, and server behavior with real operations on ephemeral SQLite/PostgreSQL databases.
## Key points
- Directory structure mirrors `src/prefect/`, covering all components in one suite (tests/AGENTS.md:3).
- Server and client test fixtures must not mix: server tests use a stripped-down client, never the full `prefect_client` fixture (tests/AGENTS.md:7).
- Tests prefer real flows, deployments, and flow runs and reserve `unittest.mock` for external services and time-sensitive operations (tests/AGENTS.md:8).
- Tests must be deterministic with no reliance on timing, ordering, or external state, and database tests run against both SQLite and PostgreSQL in CI (tests/AGENTS.md:9-10).
- Database isolation is opt-in via `@pytest.mark.clear_db` (per-test, per-class, or per-module); tests using UUID-randomized names or self-owned IDs skip it for a 25–100% speedup (tests/AGENTS.md:35-47).
- `PREFECT_HOME` is one temp directory per test session (`pytest_sessionstart`), so tests writing files into it must delete them in teardown (tests/AGENTS.md:59).
- Flaky-prone assertions use `retry_asserts` from `prefect._internal.testing` and flow-timeout tests must use `@pytest.mark.timeout(method="thread")` because alarm-based `pytest-timeout` interferes with Prefect's SIGALRM mechanism (tests/AGENTS.md:78-84).
---
## Suite contracts and commands
Grounded in `tests/AGENTS.md` and `tests/README.md`.

Essential commands (tests/AGENTS.md:15-19):

```bash
uv run pytest tests/                          # Run all tests
uv run pytest tests/path.py -k test_name      # Run specific test
uv run pytest tests/module/ -n4               # Run in parallel
uv run pytest tests/path.py -x                # Stop on first failure
uv run pytest tests/path.py -x --tb=short     # Compact tracebacks
```

Database-isolation contract (tests/AGENTS.md:35-43):

```python
@pytest.mark.clear_db                # per-test
async def test_count_flows(): ...

class TestFlowAPI:                   # per-class
    pytestmark = pytest.mark.clear_db

pytestmark = pytest.mark.clear_db    # whole module
```

Audit a marker with (tests/AGENTS.md:51):

```bash
uv run pytest tests/path/to/file.py --no-clear-db -x
```

`tests/README.md:6` states database fixtures live at `./fixtures/database.py` and manipulate DB state so tests don't create every object manually. The recommended fixture-writing pattern (tests/README.md:9-11) is: use the global `session` fixture, use internal `models` functions, then commit. Verbatim example (tests/README.md:18-21):

```python
@pytest.fixture
async def flow(session):
    model = await models.flows.create_flow(
        session=session,
        flow=schemas.actions.FlowCreate(name="my-flow"),
    )
    await session.commit()
    return model
```

Other contracts: creating a domain object emits a lifecycle event, so server tests asserting on `AssertingEventsClient` totals must call `AssertingEventsClient.reset()` after fixture setup (tests/AGENTS.md:63); type hints are required on all test functions and fixtures in Python >=3.12 style (`dict[str, str]`), with return hints on fixtures but omitted `-> None` on tests (tests/AGENTS.md:66-67); HTTP mocking uses `respx` (tests/AGENTS.md:71).

## Pytest harness (`tests/conftest.py`)
Covers `tests/conftest.py:1-666`.

The module docstring (tests/conftest.py:1-9) defines the harness job: add service flags to the CLI, skip tests per service marks/flags, override the event loop for async session/module-scoped fixtures, check for open Prefect client lifespans after every test, and create a temporary-settings profile for the whole run. It warns that Prefect settings cannot be modified in async fixtures (tests/conftest.py:13-17).

CLI flags registered in `pytest_addoption` (tests/conftest.py:112-152):

| Flag | Action | Meaning |
|---|---|---|
| `--exclude-services` | `store_true` | Exclude all service integration tests |
| `--only-service SERVICE` | `append`, `metavar="SERVICE"` | Exclude everything except `SERVICE` integration tests |
| `--exclude-service SERVICE` | `append`, `metavar="SERVICE"` | Exclude integration tests for `SERVICE` |
| `--only-services` | `store_true` | Exclude all non-service tests |
| `--disable-docker-image-builds` | `store_true` | Don't build the prefect Docker image; image-dependent tests fail if absent/stale |
| `--no-clear-db` | `store_true` | Skip the `clear_db` fixture even when marked; used to audit whether the marker can be removed |

Collection hook `pytest_collection_modifyitems` (tests/conftest.py:164) forces all async tests onto `pytest.mark.asyncio(loop_scope="session")` (tests/conftest.py:170-174), skips `@pytest.mark.windows` on non-Windows and `@pytest.mark.unix` on Windows (tests/conftest.py:176-187), and implements the `--exclude-services` / `--exclude-service` / `--only-services` / `--only-service` skip logic via the `service` marker (tests/conftest.py:188-248).

Per-test safety: `pytest_runtest_call` (tests/conftest.py:287) calls `assert_lifespan_is_not_left_open()`, which copies and clears `prefect.client.APP_LIFESPANS` and raises `RuntimeError("Lifespans should be cleared at the end of each test, ...")` if any lifespan was left open (tests/conftest.py:297-311). Session fixtures `setup_loop_debugging` (tests/conftest.py:251, sets `loop.slow_callback_duration = 0.25`) and `restore_loop_after_each_test` (tests/conftest.py:266, restores the session loop after `asyncio.run`/`anyio.run`) keep the session-scoped event loop intact. `pytest_sessionstart` (tests/conftest.py:322) builds the isolated test profile; `TEST_PREFECT_HOME` / `TEST_PROFILE_CTX` globals (tests/conftest.py:314-319) hold the temp dir and profile context.

## Shared fixtures (`tests/fixtures/`)
Covers `tests/fixtures/AGENTS.md`, `tests/fixtures/api.py:1-111`, `tests/fixtures/client.py:1-79`, `tests/fixtures/database.py:1-1333`.

Fixture roles must not be mixed (tests/fixtures/AGENTS.md:7-11):

| Fixture | Kind | For |
|---|---|---|
| `prefect_client` / `sync_prefect_client` | Full SDK clients | Client-side tests |
| `client` / `test_client` | Raw HTTP clients vs ephemeral server | Server API tests |
| `session` | Async SQLAlchemy session | Server model/orchestration tests |

File map (tests/fixtures/AGENTS.md:15-25): `api.py` (ephemeral FastAPI app + HTTP clients), `client.py` (SDK clients), `database.py` (session, pre-built ORM objects `flow`, `flow_run`, `task_run`, `deployment`, `work_pool`, blocks, plus `initialize_orchestration`), `events.py`, `time.py` (`frozen_time`, `advance_time`), `logging.py` (autouse log reset), `telemetry.py`, `storage.py`, `docker.py`, `collections_registry.py` (K8s job templates), `deprecation.py`. Typical server chain (tests/fixtures/AGENTS.md:29-33): `session` → `flow` → `flow_run` → `task_run`, with `deployment` depending on `flow`, `work_queue_1`, and `storage_document_id`; `initialize_orchestration` builds a `FlowOrchestrationContext`/`TaskOrchestrationContext` with configurable initial/proposed states.

API fixtures verbatim (tests/fixtures/api.py:21-42):

```python
@pytest.fixture()
def app() -> FastAPI:
    unique_name = f"test-docket-{uuid4().hex[:8]}"
    with temporary_settings({PREFECT_SERVER_DOCKET_NAME: unique_name}):
        return create_app(ephemeral=True)

@pytest.fixture
def test_client(app: FastAPI) -> TestClient:
    return TestClient(app)

@pytest.fixture
async def client(app: FastAPI) -> AsyncGenerator[AsyncClient, Any]:
    async with httpx.AsyncClient(
        transport=ASGITransport(app=app), base_url="https://test/api"
    ) as async_client:
        yield async_client
```

Specialized variants (tests/fixtures/api.py:51-111): `hosted_api_client` (30s timeout, `retries=3` transport for xdist pressure), `ephemeral_client_with_lifespan` (wraps `app_lifespan_context(app)` for Docket/`AssertingEventsClient` tests), `client_with_unprotected_block_api` (sends `X-PREFECT-API-VERSION: 0.8.0`), `client_without_exceptions` (`raise_app_exceptions=False` for 500-response tests).

Client fixtures (tests/fixtures/client.py:14-51): `prefect_client(test_database_connection_url)` yields `get_client()`; `in_memory_prefect_client(app)` yields `PrefectClient(api=app)`; `sync_prefect_client` yields `get_client(sync_client=True)`; session-scoped `flow_function` defines `@flow(version="test", description="A test function") def client_test_flow(param: int = 1)`.

Database fixtures (tests/fixtures/database.py:43-130): session-scoped autouse `db` (`provide_database_interface()`), `database_engine` (sets `TRACKER.active = True`, disposes all `ENGINES` + `gc.collect()` at teardown), `setup_db` (`await db.create_db()`), function-scoped autouse `clear_db(db, request)` which deletes all tables only when `"clear_db" in request.keywords` and `--no-clear-db` is unset (with 3 retries on `InterfaceError`/`DBAPIError`), always clears the `ConcurrencyLeaseStorage` memory singleton, then `session(db)` / `get_server_session(db)` yield `AsyncSession`.

## Experimental bundle tests (`tests/_experimental/bundles/`)
Covers `test_bundles.py:1-621`, `test_dependency_validation.py:1-120`, `test_execute.py:1-236`, `test_file_collector.py:1-1530`, `test_ignore_filter.py:1-878`, plus `test_include_files_integration.py`, `test_path_resolver.py`, `test_zip_builder.py`, `test_zip_extractor.py` (chunk-truncated, see note).

`test_bundles.py` verifies the `SerializedBundle` TypedDict `files_key` field (tests/_experimental/bundles/test_bundles.py:1): accepts `files_key=None` (tests/_experimental/bundles/test_bundles.py:17), accepts `"files/a1b2c3d4e5f6.zip"` storage paths (tests/_experimental/bundles/test_bundles.py:32), stays valid without the key for backward compat (tests/_experimental/bundles/test_bundles.py:46), and `create_bundle_for_flow_run` returns `{"bundle", "zip_path"}` defaulting to `files_key=None, zip_path=None` (tests/_experimental/bundles/test_bundles.py:86-117). Launcher behavior (tests/_experimental/bundles/test_bundles.py:144-249): skip `uv pip freeze` when `flow.launcher` has an execution override, but still freeze for upload-only launchers (`my_flow.launcher = {"upload": ["python"]}`) and launcher-less flows. `include_files` populates `files_key` (`startswith("files/")`, `endswith(".zip")`) and returns an existing `zip_path` (tests/_experimental/bundles/test_bundles.py:277-323).

`test_dependency_validation.py` verifies PEP 508 validation in `execute_bundle_in_subprocess` (tests/_experimental/bundles/test_dependency_validation.py:1-9): rejects `-r /etc/passwd` and `--index-url ...` with `"command-line flags are not allowed"` (tests/_experimental/bundles/test_dependency_validation.py:15-24), rejects `"not a valid requirement!!!"` with `"Invalid PEP 508 dependency specifier"` (tests/_experimental/bundles/test_dependency_validation.py:27-31), passes `requests>=2.28.0`/`flask==3.0.0` and extras/markers through to `subprocess.check_call`, filters blank lines, and skips install when dependencies are empty (tests/_experimental/bundles/test_dependency_validation.py:33-109).

`test_execute.py` verifies bundle execution (tests/_experimental/bundles/test_execute.py:25-40): `execute_bundle` creates the executor with `propose_submitting=False` (tests/_experimental/bundles/test_execute.py:35), preserves failed outcomes without running `on_crashed` hooks (`state.is_failed()`, no `"bundle crash hook ran"`) versus crash fallback via `os._exit(7)` (`state.is_crashed()`, hook + `"Process exited with status code: 7"` in caplog) (tests/_experimental/bundles/test_execute.py:38-116). `TestExecuteBundleFromFile` (tests/_experimental/bundles/test_execute.py:118) extracts the `files/<hash>.zip` sidecar before `execute_bundle`, preserves contents, raises `RuntimeError("files/missing.zip")` without awaiting execute when absent, and executes directly when `files_key=None` (tests/_experimental/bundles/test_execute.py:158-207).

`test_file_collector.py` verifies `FileCollector`/`CollectionResult` (tests/_experimental/bundles/test_file_collector.py:1-24): `CollectionResult(files, warnings, total_size, patterns_matched)` (tests/_experimental/bundles/test_file_collector.py:28-103), `FileCollector(tmp_path).collect(["config.yaml"])` resolves paths and tracks `total_size` (tests/_experimental/bundles/test_file_collector.py:113-139), missing files warn (`"matched no files"`) instead of raising (tests/_experimental/bundles/test_file_collector.py:141-153), `../escape.txt` → `error_type == "traversal"`, `/etc/passwd` → `"absolute"`, `""` → `"empty"` (tests/_experimental/bundles/test_file_collector.py:199-238), plus symlink-escape rejection and recursive `data/` directory collection.

`test_ignore_filter.py` verifies `IgnoreFilter`/`FilterResult`/`find_project_root`/`load_ignore_patterns` (tests/_experimental/bundles/test_ignore_filter.py:1-29): `FilterResult(included_files, excluded_by_ignore, explicitly_excluded)` (tests/_experimental/bundles/test_ignore_filter.py:31-61), root detection via `pyproject.toml` traversal (tests/_experimental/bundles/test_ignore_filter.py:63-107), comment/blank stripping, cascading project-root + flow-dir union, missing `.prefectignore` emitting debug (never warning) logs (tests/_experimental/bundles/test_ignore_filter.py:108-194).

## Top-level, CLI, server, and utility tests
Covers `tests/test_*.py` (artifacts, assets, flows, tasks, logging, settings, states, futures, transactions, …), `tests/cli/`, `tests/server/`, `tests/utilities/`, `tests/workers/`, `tests/blocks/`, `tests/deployment/`, `tests/fixtures/`, `tests/test-projects/`, `tests/telemetry/`.

Top-level SDK tests exercise real flows/tasks against fixtures — e.g. `tests/test_artifacts.py:1-60` creates link/markdown/table/progress artifacts inside `@flow`/`@task` bodies via `acreate_link_artifact`/`create_link_artifact` and reads them back with `await client.get(f"/artifacts/{artifact_id}")`, asserting `response.status_code == 200` and `flow_run_id`/`task_run_id` attribution. Other top-level files in this chunk include `test_assets.py`, `test_flows_compat.py`, `test_futures.py`, `test_logging.py`, `test_settings.py`, `test_states.py`, `test_task_engine.py`, `test_tasks.py`, `test_transactions.py`, and `test_variables.py`.

`tests/cli/` tests cover `test_flow.py`, `test_flow_run.py`, `test_task.py`, `test_deployment_cli.py`, `test_work_pool.py`, `test_worker.py`, `test_config.py`, `test_profile.py`, `test_variable.py`, `test_transfer.py`, plus `transfer/` and `deploy/` sub-suites and `test-projects/` sample projects (`flat-project`, `nested-project`, `tree-project`, `import-project`, `wrapped_flow_project`) used by CLI/deploy tests (tests/AGENTS.md:29).

`tests/server/` mirrors the server: `api/` (CRUD + event-lifecycle tests per resource, e.g. `test_deployments.py`, `test_flow_runs.py`, `test_workers.py`), `models/` (e.g. `test_flows.py`, `test_flow_runs.py`, `test_deployments.py`, `test_block_documents.py`), `orchestration/` (`test_rules.py`, `test_global_policy.py`, flow-run instrumentation policies), `schemas/` (`test_actions.py`, `test_schedules.py`, `test_states.py`), `services/` (scheduler, foreman, late-runs, repossessor, telemetry), and `utilities/` (database, messaging, text-search parser, worker channels).

`tests/utilities/`, `tests/workers/`, `tests/blocks/`, `tests/_internal/`, `tests/_sdk/`, `tests/telemetry/` cover helpers (`test_templating.py`, `test_collections.py`, `test_callables.py`, schema-tools hydration/validation), worker lifecycle (`test_process_worker.py`, `test_cleanup.py`), block standards/core, concurrency primitives/services, analytics opt-in/service, and run telemetry.

Note on chunk truncation: the source chunk excerpts truncate file bodies with `... (truncated, N more characters)` markers (e.g. `test_bundles.py`, `test_file_collector.py`, `test_ignore_filter.py`, `test_include_files_integration.py`, `test_path_resolver.py`, `test_zip_builder.py`, `test_zip_extractor.py`, `conftest.py`, analytics/concurrency suites, and most long `cli`/`server` files). Claims above use only the visible excerpt lines; truncated remainder contents are not described.

**Covers:** `tests/AGENTS.md`, `tests/README.md`, `tests/conftest.py`, `tests/fixtures/AGENTS.md`, `tests/fixtures/api.py`, `tests/fixtures/client.py`, `tests/fixtures/collections_registry.py`, `tests/fixtures/database.py`, `tests/fixtures/deprecation.py`, `tests/fixtures/docker.py`, `tests/fixtures/events.py`, `tests/fixtures/logging.py`, `tests/fixtures/storage.py`, `tests/fixtures/telemetry.py`, `tests/fixtures/time.py`, `tests/_experimental/bundles/`, `tests/_internal/`, `tests/_sdk/`, `tests/test_*.py` (top-level SDK behavior), `tests/blocks/`, `tests/cli/`, `tests/server/`, `tests/utilities/`, `tests/workers/`, `tests/deployment/`, `tests/telemetry/`, `tests/testing/`, `tests/test-projects/`, `tests/custom_types/`, `tests/typesafety/`
