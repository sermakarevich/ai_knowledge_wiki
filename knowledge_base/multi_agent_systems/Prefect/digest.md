> [[index|Wiki]] | [[summary|Summary]]

# PrefectHQ/prefect — Digest

## 1. [[wiki/01-overview|Overview]]
**In one sentence:** Prefect is a Python workflow-orchestration framework that turns scripts decorated with `flow` and `task` into observable, schedulable production workflows (README.md:62-66).
## Key points
- Prefect is a workflow orchestration framework for building data pipelines in Python and elevating a script into a production workflow (README.md:62-63).
- Prefect builds resilient, dynamic data pipelines that react to the world and recover from unexpected changes (README.md:64).
- Few lines of code add scheduling, caching, retries, and event-based automations to any data process (README.md:66).
- Workflow activity is tracked and monitored via self-hosted Prefect server or managed Prefect Cloud dashboard (README.md:68).
- Entry point is `flow` and `task` decorators plus `prefect server start` for local UI and `.serve()` for scheduled deployments (README.md:89-131).
- Repo is organized as macro components including `src/`, `client/`, `schemas/`, `tests/`, `ui/`, `ui-v2/`, docs, scripts, and tooling (README.md:189-210).

## 2. [[wiki/02-src|src — Core runtime]]
**In one sentence:** `src/` holds the entire Prefect runtime — the `src/prefect` flow/task/state/engine/client/server implementation plus the `src/integrations` family of external-service packages.
## Key points
- `src/` contains 1413 source files split across exactly two top-level trees, `src/prefect` and `src/integrations` (`15-src.md:5`, `src/prefect/__init__.py:87276`, `src/integrations/AGENTS.md:6`).
- The user-facing API (`flow`, `Flow`, `task`, `Task`, `State`, `serve`, `pause_flow_run`, `get_client`, `Transaction`, …) is assembled in `src/prefect/main.py` and re-exported through `src/prefect/__init__.py` (`src/prefect/main.py:144202`, `src/prefect/__init__.py:87290`).
- Workflows are defined by the generic `Flow[P, R]` class and the `@flow` decorator in `src/prefect/flows.py`, with `FlowStateHook.__call__(flow, flow_run, state)` as the state-hook protocol (`src/prefect/flows.py:138588`, `src/prefect/flows.py:138711` per chunk lines `138711-138720`).
- Units of work are defined by the `@task` decorator / `Task` class in `src/prefect/tasks.py`, with `TaskRunNameCallbackWithParameters.__call__(parameters)` and `StateHookCallable(Task, TaskRun, State)` as the hook types (`src/prefect/tasks.py:208876`, `src/prefect/tasks.py:208983`).
- State/result plumbing lives in `src/prefect/states.py`: `to_state_create(state)`, `get_state_result(state, raise_on_failure=True, retry_result_failure=True)`, and the `RESULT_READ_MAXIMUM_ATTEMPTS = 10` / `RESULT_READ_RETRY_DELAY = 0.25` retry constants (`src/prefect/states.py:207228`, `src/prefect/states.py:207260`, `src/prefect/states.py:207278`).
- Execution is driven by three engine layers — `src/prefect/flow_engine.py` (2411 lines), `src/prefect/task_engine.py` (1930 lines), and the legacy/generator shim `src/prefect/engine.py` with `_drive_run_flow_result(flow, run_result)` (`src/prefect/flow_engine.py:137844`, `src/prefect/task_engine.py:207558`, `src/prefect/engine.py:134005`).
- The self-hosted backend lives under `src/prefect/server/`, lazily re-exporting `models, orchestration, schemas, services`, with ~30 REST routers (`flows`, `flow_runs`, `task_runs`, `deployments`, `events`, `workers`, `concurrency_limits`, …) registered in `src/prefect/server/api/__init__.py` (`src/prefect/server/__init__.py:151138`, `src/prefect/server/api/__init__.py:151163`).
- Each integration is a separate pre-1.0 PyPI package released by a `prefect-<name>-<semver>` tag, laid out as `prefect_<name>/ + tests/ + pyproject.toml + justfile + README.md`, with GA infrastructure decorators in `decorators.py` and bundle steps in `bundles/` (`src/integrations/AGENTS.md:15`, `src/integrations/AGENTS.md:25`, `src/integrations/AGENTS.md:61`).

## 3. [[wiki/03-client|Client]]
**In one sentence:** The `client/` directory builds and publishes `prefect-client`, a minimal-installation subset of `prefect` for talking to a remote Prefect server or Prefect Cloud, by stripping server/CLI code from `src/prefect/` and repackaging it.
## Key points
- `prefect-client` contains no source of its own: it copies `src/prefect/` into a temp dir, deletes server-only and CLI code, then builds with `client/pyproject.toml` at the same version as `prefect` (client/AGENTS.md:11, client/AGENTS.md:21, client/INFO.md:14).
- `client/build_client.sh` removes `cli/`, `deployments/recipes/`, `deployments/templates`, `testing/`, `server/__init__.py`, and everything under `server/` except `server/api/` (client/build_client.sh:12, client/build_client.sh:16).
- Root-`pyproject.toml` dependency changes affecting client-side code must be mirrored in `client/pyproject.toml`, and new imports in `src/prefect/` reaching `server/database`, `server/models`, etc. break the build (client/AGENTS.md:15, client/AGENTS.md:16).
- The build runs on PR creation, on GitHub release publication (same version as `prefect`, published to PyPI), and manually via `bash client/build_client.sh` (client/AGENTS.md:32, client/INFO.md:14).
- By design `prefect-client` omits all CLI and server components, so server-object access fails and some importable classes/methods may not be "runnable" (client/README.md:267).
- A minimal `prefect-cli-stub` installed as `prefect` supports only `prefect version` and `prefect flow-run execute [ID]` (falling back to `PREFECT__FLOW_RUN_ID`), exiting otherwise (client/prefect-cli-stub:21, client/prefect-cli-stub:23).
- `client_flow.py` and `client_deploy.py` are smoke tests guarding the remote-execution path against extraneous dependencies (client/INFO.md:22, client/client_deploy.py:1).

## 4. [[wiki/04-schemas|Schemas]]
**In one sentence:** The `schemas` component defines JSON-Schema contracts that validate `prefect.yaml` deployment files and Prefect settings, including deployment, schedule, concurrency, API, CLI, and client options.
## Key points
- `schemas/prefect.yaml.schema.json` defines a `ConcurrencyLimitSpec` object with `limit`, `collision_strategy`, and `grace_period_seconds` fields (schemas/prefect.yaml.schema.json:11-52).
- `schemas/prefect.yaml.schema.json` defines a `CronSchedule` object requiring `cron` and accepting `timezone` and `day_or` (default `true`) (schemas/prefect.yaml.schema.json:53-91).
- `schemas/prefect.yaml.schema.json` defines `DeploymentConfig` with `name`, `version`, `version_type`, `tags`, `description`, `schedule`/`schedules`, `paused`, `flow_name`, and `entrypoint` (schemas/prefect.yaml.schema.json:92-281).
- `DeploymentConfig.schedule` (and each entry of `schedules`) accepts `RawScheduleConfig`, `DeploymentScheduleCreate`, `IntervalSchedule`, `CronSchedule`, `RRuleSchedule`, `NoSchedule`, or null (schemas/prefect.yaml.schema.json:158-230).
- `DeploymentConfig.concurrency_limit` accepts an integer, a `ConcurrencyLimitSpec`, or null, and the config also carries `parameters`, `enforce_parameter_schema`, `build`, and `push` (schemas/prefect.yaml.schema.json:243-329).
- `schemas/settings.schema.json` defines `APISettings` with `url`, `auth_string`, `key`, `tls_insecure_skip_verify` (default `false`), `ssl_cert_file`, `enable_http2` (default `false`), and `request_timeout` (default `60.0`) (schemas/settings.schema.json:338-438).
- `schemas/settings.schema.json` defines `CLISettings` (`colors` default `true`, `prompt`, `wrap_lines` default `true`), `ClientMetricsSettings` (`enabled` default `false`, `port` default `4201`), and `ClientSettings` (`max_retries` default `5`, `retry_jitter_factor` default `0.2`, `retry_extra_codes`, `csrf_support_enabled` default `true`, `custom_headers`) (schemas/settings.schema.json:440-595).

## 5. [[wiki/05-examples|Examples]]
**In one sentence:** The `examples/` component is a set of nine runnable scripts that demonstrate how to turn plain Python functions into production-grade Prefect flows with retries, observability, assets, concurrency limits, approvals, and AI-agent integration.
## Key points
- Provides a minimal `@flow`-only starter (`hello`) that registers a flow run and tracks inputs, outputs, logs, and tags with zero boilerplate (examples/hello_world.py:34, examples/hello_world.py:49).
- Demonstrates the canonical Extract-Transform-Load shape with `@task`-wrapped `fetch_page` / `to_dataframe` / `save_csv` orchestrated by an `etl` flow, including `retries=3` with backoff on the extract step (examples/run_api_sourced_etl.py:73, examples/run_api_sourced_etl.py:126).
- Shows web-scraping as plain `requests` + `BeautifulSoup` plus two decorators, separating retryable network I/O (`fetch_html(retries=3)`) from parsing (`parse_article`) and composing them in a `scrape` flow (examples/simple_web_scraper.py:44, examples/simple_web_scraper.py:94).
- Demonstrates dbt orchestration via `prefect-dbt` (`PrefectDbtRunner`, `PrefectDbtSettings`) with cached project download (`build_dbt_project`), DuckDB `profiles.yml` generation, and a `dbt_flow` running `deps → seed → run → test` (examples/run_dbt_with_prefect.py:100, examples/run_dbt_with_prefect.py:190, examples/run_dbt_with_prefect.py:230).
- Demonstrates asset-based pipelines with `@materialize` and `Asset(key=...)`, where function parameters declare dependencies (`process_data(raw_data)`, `create_analytics(processed_data)`) and a flow materializes `raw → processed → analytics` with markdown artifacts (examples/atproto_dashboard_with_prefect_assets.py:63, examples/atproto_dashboard_with_prefect_assets.py:74, examples/atproto_dashboard_with_prefect_assets.py:164).
- Demonstrates per-worker local-resource control with server-coordinated Global Concurrency Limits, acquiring `concurrency(f"gpu:{worker_id}", occupy=1)` only inside the GPU-bound `run_ml_model` task while `download_image` / `save_results` run unconstrained (examples/per_worker_task_concurrency.py:58, examples/per_worker_task_concurrency.py:82, examples/per_worker_task_concurrency.py:94).
- Demonstrates resumable operations two ways: a Cloud webhook + automation that returns a failed run to `Scheduled` on PR merge (Jinja `flow_run_id` extraction, `github.pull_request.closed` + `pr.merged == True`), and a database-cleanup flow with switchable `human` (`pause_flow_run` + `RunInput` form) vs `ai` (pydantic-ai + MCP investigation) approval (examples/resume_flow_run_on_pr_merge.py:92, examples/ai_database_cleanup_with_approval.py:65, examples/ai_database_cleanup_with_approval.py:97, examples/ai_database_cleanup_with_approval.py:196).
- Demonstrates durable AI workflows by wrapping `pydantic-ai` agents in `PrefectAgent` with per-operation `TaskConfig` retry/timeout policies, structured `BaseModel` outputs, and agent tools auto-wrapped as tasks (examples/ai_data_analyst_with_pydantic_ai.py:58, examples/ai_data_analyst_with_pydantic_ai.py:172, examples/ai_data_analyst_with_pydantic_ai.py:200).

## 6. [[wiki/06-docs|Docs]]
**In one sentence:** The `docs/` component is the Mintlify-based documentation site (`.mdx` pages, `docs.json` navigation, Vale linting, and a `pytest-markdown-docs` test harness) that publishes hand-authored v3 guides, concepts, API references, and integration docs to `docs.prefect.io`.
## Key points
- Publishes Mintlify `.mdx` docs to `docs.prefect.io` with site config in `docs/docs.json`, where every `.mdx` file uses YAML frontmatter and all pages must be registered under `navigation.tabs` (docs/AGENTS.md:7, docs/AGENTS.md:45, docs/AGENTS.md:63).
- Separates hand-authored content from generated content: `v3/examples/`, `v3/api-ref/python/`, `v3/api-ref/cli/`, per-endpoint `v3/api-ref/rest-api/` pages, and `integrations/<name>/api-ref/` are auto-generated and must not be edited, while `v3/api-ref/events/` and the `rest-api/.../index.mdx` overviews are hand-authored (docs/AGENTS.md:37, docs/AGENTS.md:103).
- Enforces authoring conventions including absolute extension-less links (`/v3/concepts/flows`), `.mdx` extensions, Mintlify components (`<Note>`, `<Tabs>`, `<Steps>`), body starting at `##`, `redirects` entries on moves, and Cloud-only markings via `<span class="badge cloud"></span>` or `<Note>` callouts (docs/AGENTS.md:67, docs/AGENTS.md:77, docs/AGENTS.md:103, docs/AGENTS.md:115).
- Tests runnable code examples in CI via `pytest-markdown-docs` with two skip mechanisms: per-block `{/* pmd-metadata: notest */}` and per-file entries in `SKIP_FILES` in `docs/conftest.py` (docs/AGENTS.md:107, docs/conftest.py:11).
- Configures the `pytest-markdown-docs` harness in `docs/conftest.py` with a `SKIP_FILES` map, collection-time skips for `api-ref/python/` and generated `integrations/*/api-ref/` pages, autouse mocks for `Runner.start` and `BaseWorker.submit`, markdown globals (`Mapped`, `Run`, `Union`, `mapped_column`, `sa`), and a `mock_post_200` fixture (docs/conftest.py:70, docs/conftest.py:95, docs/conftest.py:114, docs/conftest.py:125).
- Lints prose with Vale (`docs/.vale.ini`, `docs/styles/`): `StylesPath = styles`, `MinAlertLevel = warning`, `Packages = Google`, `BasedOnStyles = Vale, Google, CustomStyles`, plus a `CustomStyles/WordList.yml` enforcing terms such as "Prefect Cloud", "Prefect server", "infrastructure", "Kubernetes", and "open source" (docs/.vale.ini:1, docs/.vale.ini:3, docs/.vale.ini:9, docs/AGENTS.md:81).
- Organizes current content under `docs/v3/` (get-started, concepts, how-to-guides, advanced, examples, api-ref, release-notes), integration docs under `docs/integrations/`, contributor guides under `docs/contribute/`, reusable imports under `docs/snippets/`, and unlisted pages under `docs/resources/` with `hidden: true` (docs/AGENTS.md:11, docs/AGENTS.md:91).
- Provides local workflows `just docs` (dev server at `localhost:3000`), `just links` (broken-link check), `just lint` (Vale), and `just generate-examples` (regenerate `v3/examples/` from top-level `examples/` Python files) (docs/AGENTS.md:95, docs/contribute/docs-contribute.mdx:56).

## 7. [[wiki/07-tests|tests]]
**In one sentence:** The `tests/` suite is Prefect's pytest harness — mirroring `src/prefect/` — that verifies flows, tasks, CLI, client, and server behavior with real operations on ephemeral SQLite/PostgreSQL databases.
## Key points
- Directory structure mirrors `src/prefect/`, covering all components in one suite (tests/AGENTS.md:3).
- Server and client test fixtures must not mix: server tests use a stripped-down client, never the full `prefect_client` fixture (tests/AGENTS.md:7).
- Tests prefer real flows, deployments, and flow runs and reserve `unittest.mock` for external services and time-sensitive operations (tests/AGENTS.md:8).
- Tests must be deterministic with no reliance on timing, ordering, or external state, and database tests run against both SQLite and PostgreSQL in CI (tests/AGENTS.md:9-10).
- Database isolation is opt-in via `@pytest.mark.clear_db` (per-test, per-class, or per-module); tests using UUID-randomized names or self-owned IDs skip it for a 25–100% speedup (tests/AGENTS.md:35-47).
- `PREFECT_HOME` is one temp directory per test session (`pytest_sessionstart`), so tests writing files into it must delete them in teardown (tests/AGENTS.md:59).
- Flaky-prone assertions use `retry_asserts` from `prefect._internal.testing` and flow-timeout tests must use `@pytest.mark.timeout(method="thread")` because alarm-based `pytest-timeout` interferes with Prefect's SIGALRM mechanism (tests/AGENTS.md:78-84).

## 8. [[wiki/08-integration-tests|integration-tests]]
**In one sentence:** End-to-end tests that require a live Prefect server and verify the full orchestration pipeline across process boundaries.
## Key points
- End-to-end scope is live server ↔ worker communication, subprocess flow execution, cross-process cancellation, event delivery, and scheduling statefulness, and it does NOT duplicate unit tests in `tests/` (`integration-tests/AGENTS.md:5-9`).
- Tests are excluded from default `testpaths` in `pyproject.toml` and run via `uv run pytest integration-tests/` or a single file such as `integration-tests/test_nested_cancellation.py` (`integration-tests/AGENTS.md:13-17`).
- A running server pointed to by `PREFECT_API_URL` plus `uv` in `PATH` is required, with optional `SERVER_VERSION`, `PREFECT_SERVER_CONCURRENCY_LEASE_STORAGE`, `PREFECT_API_AUTH_STRING` (`integration-tests/AGENTS.md:19-23`).
- Each test file is self-contained with inline helpers/fixtures; there is no shared `conftest.py` and no fixtures shared across files (`integration-tests/AGENTS.md:27-28`).
- Cross-process assertions poll via `_wait_for()` rather than asserting synchronously or using fixed `asyncio.sleep()`, and subprocess flows signal state with marker files in shared `tmp_path` (`integration-tests/AGENTS.md:31-44`, `integration-tests/test_flow_suspension.py:52-76`, `integration-tests/test_nested_cancellation.py:82-113`).
- Subprocess CLI calls go through `uv.find_uv_bin()` with `run --isolated`, inherit `PREFECT_API_URL` from the parent env, use `uuid4()`-suffixed work-pool names, and clean up pools/deployments/processes manually in `finally` (`integration-tests/AGENTS.md:47-69`, `integration-tests/test_nested_cancellation.py:167-187`).
- Infrastructure setup/teardown uses `get_client(sync_client=True)` API calls, not subprocess CLI; subprocess is only for cross-process behavior such as `worker start` and `flow-run execute` (`integration-tests/AGENTS.md:76-77`).
- WebSocket event subscriptions only deliver after `async with get_events_subscriber(...)` connects, so tests signal readiness from inside the context with `threading.Event` and `assert ready.wait(timeout=30)` before emitting (`integration-tests/AGENTS.md:83-84`, `integration-tests/test_worker.py:108-118`).

## 9. [[wiki/09-ui-v2|ui-v2]]
**In one sentence:** ui-v2 is the React + TypeScript rewrite of the Prefect web UI (migrating from the legacy Vue app) that renders flows, runs, deployments, and administration screens against the Prefect API.
## Key points
- ui-v2 is a React 19 + TypeScript + Vite app that migrates the legacy Vue UI with "minimal visual and functional changes" (`ui-v2/AGENTS.md:1`).
- The app boots from `src/main.tsx:1` (`ReactDOM.createRoot`) into `src/app.tsx:1` (`App`), which nests `QueryClientProvider` → `AnalyticsProvider` → `AuthProvider` → `RouterProvider` (`ui-v2/src/app.tsx:26`).
- All data access goes through TanStack Query factories plus `openapi-fetch` in `src/api/`, with auto-generated types in `src/api/prefect.ts` that must not be hand-edited (`ui-v2/src/api/AGENTS.md:9`).
- Routing is TanStack Router with `createFileRoute` definitions in `src/routes/` and a generated `src/routeTree.gen.ts`, guarded by an auth `beforeLoad` redirect to `/login` (`ui-v2/src/router.tsx:33`, `ui-v2/src/routes/__root.tsx:37`).
- Auth state lives in `src/auth/` (`AuthProvider`, `useAuth`, `useAuthSafe`), storing a base64 password in `localStorage` key `"prefect-password"` and validating via `/admin/version` (`ui-v2/src/auth/AGENTS.md:13`).
- Run-graph rendering is a self-contained Pixi.js WebGL engine in `src/graphs/` (ported from `@prefecthq/graphs`), driven by `start({ stage, config })` / `stop()` and an `emitter` event bus (`ui-v2/src/graphs/AGENTS.md:1`).
- Domain UI lives in `src/components/` organized by Prefect domain (flows, deployments, automations, blocks, events, dashboard, etc.) with colocated `*.test.tsx` and `*.stories.tsx` per directory (`ui-v2/AGENTS.md:205`).
- Quality gates are `npm run check` (Biome), `npm run lint` (ESLint), `npm run build` (`tsc -b && vite build`), `npm test` (Vitest), Playwright E2E in `e2e/`, and Storybook on port 6006 (`ui-v2/AGENTS.md:253`, `ui-v2/package.json:10`).

## 10. [[wiki/10-ui|ui]]
**In one sentence:** `ui/` is the Vue 3 + Vite single-page Prefect Server frontend that renders dashboards, runs, flows, deployments, blocks, automations, events, work pools, and settings pages on top of the Server API.
## Key points
- `ui/` is a Vue 3.5 + Vite 8 + vue-router 4.6 app named `@prefecthq/ui` version `2.8.0`, depending on `@prefecthq/prefect-design`, `@prefecthq/prefect-ui-library`, `@prefecthq/vue-charts`, and `@prefecthq/vue-compositions` (`ui/package.json:157`, `ui/package.json:160`, `ui/package.json:171`).
- Bootstrapping is `ui/src/main.ts:1646`: it calls `initColorMode()`, creates the Vue app from `App.vue`, and registers `router`, `PrefectDesign`, and `PrefectUILibrary` before mounting on `#app` (`ui/src/main.ts:1665`, `ui/src/main.ts:1667`).
- The shell is `ui/src/App.vue:255` (`<suspense><router-view /></suspense>` with `useColorTheme()`) plus `ui/src/pages/AppRouterView.vue:1885`, which provides `can`, `prefectApi`, workspace API/routes, runs an `authCheck()` → login redirect or health-check toast, and toggles the mobile menu (`ui/src/pages/AppRouterView.vue:1927`, `ui/src/pages/AppRouterView.vue:1939`).
- Navigation lives in `ContextSidebar.vue:989` (Dashboard, Runs, Flows, Deployments, Work Pools/Queues, Blocks, Variables, Automations, Event Feed, Concurrency, Settings, Switch to V2 UI) with promotional/community footer items gated on `PREFECT_SERVER_UI_SHOW_PROMOTIONAL_CONTENT` (`ui/src/components/ContextSidebar.vue:999`, `ui/src/components/ContextSidebar.vue:1050`).
- Routing in `ui/src/router/index.ts:5053` builds `createWorkspaceRouteRecords({...})` for ~36 page components, mounts them under `/` → `AppRouterView.vue`, adds `/login` (`Unauthenticated.vue`, `meta: { public: true }`) and `settings`, plus a catch-all `404`, with `RouteGuardExecutioner.before/after` guards and a `createWebHistory(BASE_URL())` history (`ui/src/router/index.ts:5061`, `ui/src/router/index.ts:5101`, `ui/src/router/index.ts:5141`).
- API access is assembled by `createPrefectApi(config)` in `ui/src/utilities/api.ts:5806`: it wraps `createApi(config, axiosInstanceSetupHook)` with `CsrfTokenApi`, `AdminApi` (`/admin`), and `AutomationsApi`, installing the API-status and CSRF interceptors and a `Basic` auth header from `localStorage prefect-password` (`ui/src/utilities/api.ts:5820`, `ui/src/utilities/api.ts:5823`).
- UI settings discovery is `UiSettings` in `ui/src/services/uiSettings.ts:5493`: `load()` GETs `/ui-settings` once, maps `SettingsResponse` → `Settings` (`api_url`, `csrf_enabled`, `auth`, `flags`, `default_ui`, `available_uis`, `v1_base_url`, `v2_base_url`), and exposes `uiSettings.getApiUrl/getFeatureFlags` (`ui/src/services/uiSettings.ts:5619`, `ui/src/services/uiSettings.ts:5672`).
- Permissions are `Permission = FeatureFlag | WorkspacePermission` with `canKey` injection; `useCreateCan()` merges `workspacePermissions` with server `flags` from `uiSettings.getFeatureFlags` and builds `createCan(permissions)` (`ui/src/utilities/permissions.ts:5910`, `ui/src/compositions/useCreateCan.ts:1528`).

## 11. [[wiki/11-scripts|Scripts]]
**In one sentence:** The `scripts/` directory holds standalone dev, release, docs-generation, CI-guard, and test-harness helper scripts run from the repo root.
## Key points
- `all_links_should_be_ok.py` fails the build when any HTTP link is unreachable, probing with `HEAD` then `GET` on `405/403` and exiting `1` on broken links (scripts/all_links_should_be_ok.py:42-49, scripts/all_links_should_be_ok.py:143-145).
- Three release-notes scripts cover all-history backfill (`backfill_release_notes.py`), single upcoming core release (`prepare_release_notes.py`), and per-integration-package notes from `git log` + `gh` (`prepare_integration_release_notes.py`) (scripts/backfill_release_notes.py:1-20, scripts/prepare_release_notes.py:1-20, scripts/prepare_integration_release_notes.py:1-20).
- Six docs/schema generators are run together by `run_precommit_generation_scripts.py` via `ProcessPoolExecutor`: `generate_mintlify_openapi_docs.py`, `generate_settings_schema.py`, `generate_settings_ref.py`, `generate_settings_types.py`, `generate_api_ref.py`, `generate_prefect_yaml_schema.py` (scripts/run_precommit_generation_scripts.py:40-52).
- `generate_cli_docs.py` introspects the Cyclopts `_app` into `BuildDocsContext` trees and renders one MDX file per command through `templates/docs_template.jinja` with MDX escaping (scripts/generate_cli_docs.py:1097-1164, scripts/generate_cli_docs.py:1167-1230, scripts/templates/docs_template.jinja:1-30).
- CI guards catch silent no-ops and gaps: `check_pyright_report.py` fails on `filesAnalyzed==0` or `errorCount>0` or status `>1`, `pyright_diff.py` diffs base/new JSON to a markdown table of new errors, and `verify_test_selection.py` requires every `tests/**/*.py` file to be covered by the `run-tests` matrix in `python-tests.yaml` (scripts/check_pyright_report.py:51-56, scripts/check_pyright_report.py:64-80, scripts/pyright_diff.py:30-33, scripts/verify_test_selection.py:1-10).
- Dev/build/test helpers pin and run environments: `generate-lower-bounds.py` rewrites `requirements.txt` to `==` lower bounds, `build-all-dev-images` builds `3.11-3.14` × `''/conda` dev images, `entrypoint.sh` installs `$EXTRA_PIP_PACKAGES`, and `wait-for-server.py` polls `client.api_healthcheck()` until healthy or timeout (scripts/generate-lower-bounds.py:1-30, scripts/build-all-dev-images:6-12, scripts/entrypoint.sh:11-20, scripts/wait-for-server.py:8-21).
- `collections-manager` (typer app with `test`, `list_collections`, `run_function`) plus `validate_collection_view_content.py` (fastjsonschema `flow/worker/block` schemas) manage `src/integrations` packages, while `proxy-test/` (FastAPI echo server + squid `docker-compose.yml` + `client.py`) verifies websockets through a proxy (scripts/collections-manager:37-38, scripts/collections-manager:75-95, scripts/validate_collection_view_content.py:11-25, scripts/proxy-test/server.py:5-11, scripts/proxy-test/client.py:9-16).

## 12. [[wiki/12-benches|Benches]]
**In one sentence:** The `benches/` directory holds pytest-benchmark and standalone timing harnesses that measure flow/task orchestration, cold imports, CLI startup, and server query paths.
## Key points
- Benchmarks run on `pytest-benchmark` and are launched via `python benches`, with subset (`python benches <file>`) and passthrough (`python benches --<option>=<value>`) forms (benches/README.md:11-17).
- Benchmarks do _not_ use a temporary database by default; the operator must provide a target API or database or current settings are used (benches/README.md:19).
- The `benches/__main__.py` runner shells out to `pytest --no-cov --timeout=180` with fixed `--benchmark-group-by=func --benchmark-columns=mean,stddev,min,max,rounds --benchmark-sort=mean --benchmark-min-rounds=1` flags (benches/__main__.py:42-51).
- `bench_block_schemas.py` compares pre-PR linear `next()` checksum lookup (`O(M*K*N)`) against a one-time `checksum_index` dict build plus `dict.get()` (`O(N+M*K)`) on synthetic in-memory `BlockSchema` rows with no database (benches/bench_block_schemas.py:78-92).
- `bench_count_flow_runs.py` compares the verbatim pre-PR `count_flow_runs` body (correlated `EXISTS` per filter via `_apply_flow_run_filters`) against the JOIN-based fast path when `task_run_filter` is absent, timing full query construction, compilation, and execution (benches/bench_count_flow_runs.py:313-323).
- `bench_flows.py` / `bench_tasks.py` benchmark `flow`/`task` decorator cost, flow calls (including `timeout_seconds: 10`), submitted/called/async tasks, and subflows/concurrent subflows at parametrized scales (benches/bench_flows.py:667-765; benches/bench_tasks.py:895-919).
- `bench_import.py` measures cold imports from an empty `sys.modules` via `benchmark.pedantic(setup=_reset_to_cold_state, rounds=1, warmup_rounds=0, iterations=1)` over 7 leaf modules plus `from prefect import flow` (benches/bench_import.py:771-799, 811-877).
- `bench_cli.py` and `cli-bench.toml` cover CLI startup: four `subprocess.check_call(["prefect", ...])` benches (`--help`, `version`, `--version`, `profile ls`) plus a 28-command `python-cli-bench` config with `import_path = "prefect.cli"` (benches/bench_cli.py:285-298; benches/cli-bench.toml:929-932).

## 13. [[wiki/13-load-testing|Load Testing]]
**In one sentence:** The `load_testing` component is a manual server-performance harness that runs the Prefect server under OpenTelemetry tracing with SQLite or Dockerized PostgreSQL, populates it with deployments, and monitors Postgres connections live.
## Key points
- `load_testing/README.md:3-13` defines the harness goal as "investigating server performance" with requirements on `docker` and OpenTelemetry libraries installed via `uv pip install opentelemetry-api opentelemetry-sdk opentelemetry-exporter-otlp opentelemetry-instrumentation-sqlalchemy opentelemetry-instrumentation-fastapi`.
- `load_testing/local-telemetry/start:1-5` creates a `telemetry` Docker network if missing and runs `docker compose --project-directory $(dirname $0) up -d` to start the observability stack in the background.
- `load_testing/local-telemetry/docker-compose.yml:1-32` defines three services — `prometheus` (`prom/prometheus:v3.14.0`, port `9090:9090`), `jaeger` (`jaegertracing/all-in-one:1.76.0`, ports `5775/udp`, `6831/udp`, `6832/udp`, `5778`, `16686`, `14250`, `14268`, `14269`, `9411`), and `collector` (`otel/opentelemetry-collector-contrib:0.160.0`, ports `4317`, `8888`, `8889`).
- `load_testing/run-server.sh:1-3` takes three positional parameters defaulting to `DB_TYPE=sqlite`, `NO_SERVICES=False`, `SERVER_LOGGING_LEVEL=warning`, and only accepts `sqlite` or `postgres:<version>` (`load_testing/run-server.sh:65-74`).
- `load_testing/run-server.sh:8-62` manages a `prefect-postgres` container with volume `prefectdb`, reuses it when the major version matches `postgres --version`, recreates it on version mismatch or failed `docker start`, publishes `5432:5432`, and waits up to 30s with `pg_isready -U postgres` before setting `PREFECT_API_DATABASE_CONNECTION_URL="postgresql+asyncpg://postgres:yourTopSecretPassword@localhost:5432/prefect"`.
- `load_testing/populate-server.sh:3-5` seeds the server with `prefect --no-prompt work-pool create local --type process --overwrite` followed by `prefect --no-prompt deploy --all --prefect-file load_testing/prefect.yaml`, after which the workflow starts a worker with `prefect worker start --pool local` (`load_testing/README.md:65-75`).
- `load_testing/track_cnx.py:54-126` polls `pg_stat_activity` for database `prefect` every second and renders a live Rich table (`PID`, `State`, `Duration`, `Wait Event`, `Query`) flagging `idle` + `Client.ClientRead` duration `> 5s` as stuck reads, `transaction` state duration `> 10s` as long transactions, and `Lock*` wait events as blocked queries.

## 14. [[wiki/14-plans|Plans]]
**In one sentence:** The `plans/` directory holds design documents that specify future or in-progress refactors and features — per-node dbt orchestration, typed deployment SDK generation, deployment CRUD events, Typer-to-Cyclopts CLI migration, Runner decomposition, and Docker BuildKit support — without shipping runtime code itself.
## Key points
- Per-node dbt orchestration replaces reactive `PrefectDbtRunner` (dbt controls DAG traversal, concurrency, retries) with proactive `PrefectDbtOrchestrator` that parses the manifest upfront, computes waves, and creates per-node tasks with retries, caching, concurrency limits, and asset lineage (plans/2025-01-31-per-node-dbt-orchestration.md:5-20).
- Custom deployment SDKs are generated solely from server-side metadata via `prefect sdk generate --output ./my_sdk.py [--flow NAME] [--deployment NAME]`, emitting a `DeploymentName` Literal, per-work-pool TypedDicts, per-deployment classes with `with_options()`/`with_infra()`/`run()`/`run_async()`, and a `from_name()` namespace with `@overload` dispatch (plans/2026-01-06-custom-deployment-sdks.md:1-63).
- Deployment CRUD events add OSS `prefect.deployment.created`, `prefect.deployment.updated`, and `prefect.deployment.deleted` to match Cloud `Auditor` shape (minus actor resources), enabling automations on deployment lifecycle changes (plans/2026-01-12-deployment-crud-events.md:4-37).
- CLI Cyclopts migration is incremental and reversible: commands are either `migrated` (native handler in `src/prefect/cli/_cyclopts/<command>.py`) or `delegated` (stub forwarding via `_delegate()` to Typer), gated by internal `PREFECT_CLI_FAST=1`, with Typer as default until parity (plans/2026-02-05-cli-cyclopts-migration.md:6-62).
- Runner refactor decomposes the 1757-line `Runner` (`src/prefect/runner/runner.py`) into two mode classes (`_ScheduledRunPoller` for `start()`, `_FlowRunExecutor` for `execute_flow_run()`/`execute_bundle()`) plus shared services, keeping `Runner` as a thin backward-compatible facade with no public API change (plans/completed/2026-02-18-runner-refactor.md:4-24).
- Docker BuildKit support is opt-in via `build_backend="buildx"` (default stays `"docker-py"`), adding `src/prefect/docker/buildx.py` on `python-on-whales>=0.81` (optional `buildx` extra) to enable secrets, SSH, multi-platform builds, and `--mount` syntax (plans/completed/2026-03-25-buildkit-support.md:4-27).

## 15. [[wiki/15-formal|Formal]]
**In one sentence:** The `formal` component is a bounded TLA+ safety model of Prefect's deployment-concurrency lease protocol that checks a proposed durable-SQL claim authority plus seven intentionally unsafe split-path configurations with TLC.
## Key points
- `formal/tla/AGENTS.md:9-12` restricts adding a model to bounded concurrency questions that can change a design or preserve a regression cheaper tests cannot establish.
- `formal/tla/deployment-concurrency/DeploymentConcurrency.tla:282-292` models deployment-concurrency leases where `ClaimAuthoritySpec` uses `claim`, `leaseOwner`, `leaseState`, and `epoch` as proposed durable SQL claim authority, while split-path counterexamples treat `claim`/`leaseOwner` as ghost attribution and `leaseState` as the external record.
- `formal/tla/deployment-concurrency/DeploymentConcurrency.cfg:254-265` defines the target `ClaimAuthoritySpec` with `RecheckExpiryAtRevoke = TRUE`, `FallbackDecrementsAggregate = FALSE`, `RequireClaimForDecrement = TRUE` over `Runs = {r1, r2}`, `LeaseIds = {l1, l2}`, `Limit = 1`, `MaxEpoch = 2`.
- `formal/tla/deployment-concurrency/README.md:687-693` records seven unsafe `Counterexample*.cfg` configurations, each expected to exit 12 on a named invariant (`NoForeignRelease` or `RenewWinsAgainstStaleScan`) at depths 10–26, while the target passes with 55,915 states at depth 19.
- `formal/tla/deployment-concurrency/DeploymentConcurrency.tla:586-643` encodes the stale-reap and foreign-decrement hazards via `ReapObservationIsCurrent`, `ReapRevoke`/`CancelStaleReap`, and `CommitReap` with `badStaleReap`/`badForeignDecrement` flags gated by `RecheckExpiryAtRevoke`, `FallbackDecrementsAggregate`, and `RequireClaimForDecrement`.
- `formal/tla/deployment-concurrency/README.md:765-775` states `ClaimAcquire`, `ClaimReacquire`, `ClaimExpiryRelease`, `DiscardStaleExpiry`, `ClaimTerminalRelease`, and `ClaimTerminalNoop` are an unimplemented claim-module contract, not aliases for today's split paths, with `CancelStaleReap` and `SkipFallbackRelease` as proposed safe branches.
- `formal/tla/deployment-concurrency/README.md:810-819` reports only the stale expiry-scan regression passes today while the remaining six boundary regressions are strict `xfail` tests until claim authority is implemented, and index synchronization does not combine external lease storage with SQL accounting.

## 16. [[wiki/16-github|.github]]
**In one sentence:** The `.github` directory defines Prefect's contribution governance, issue/PR automation, and CI/CD workflows for testing, benchmarking, releasing, and publishing.
## Key points
- Global code ownership defaults to `@desertaxle @zzstoatzz @chrisguidry`, with `/ui` additionally owned by `@znicholasbrown` (`.github/CODEOWNERS:9-13`).
- New issues must use structured templates: the bug report requires `Bug summary` plus `prefect version` output and defaults to the `bug` label, while the enhancement requires current/proposed behavior and defaults to `needs:triage, enhancement` (`.github/ISSUE_TEMPLATE/1_bug_report.yaml:29-31`, `.github/ISSUE_TEMPLATE/1_bug_report.yaml:55-57`, `.github/ISSUE_TEMPLATE/2_feature_enhancement.yaml:119-121`).
- Blank issues are disabled (`blank_issues_enabled: false`) and reporters are redirected to docs and Slack before filing (`.github/ISSUE_TEMPLATE/config.yml:178-186`).
- Pull requests use a checklist template requiring a linked issue, maintainer-confirmed approach for complex changes, tests, docs updates, `mint.json` redirects for removed docs, and docstrings (`.github/pull_request_template.md:368-377`).
- Auto-labeling derives `plan`, `docs`, `migration`, `upstream dependency`, `2.x`, and `ui` labels from changed paths/base branch, while a companion workflow copies labels from linked issues but explicitly excludes `migration`, `docs`, `plan`, `upstream dependency`, `ui`, and `2.x` (`.github/labeler.yml:322-353`, `.github/workflows/copy-linked-issue-labels.yml:1224-1244`).
- Release notes are generated from labeled PRs via `release.yml` categories (Breaking Changes, New Features, Enhancements, Bug Fixes, Experimental, Integrations & Dependencies, Development & Tidiness, Documentation, Uncategorized), excluding `plan`, `ui-dependency`, and `agents-md` labels (`.github/release.yml:385-421`).
- The largest workflow, `python-tests.yaml` (817 lines), shards unit tests into 8 `test-type` groups across Python 3.11–3.14 and `postgres:14`/`sqlite`, plus an 18-group duration-balanced canonical lane; its tail is truncated in this source (`.github/workflows/python-tests.yaml:3942-3944`, `.github/workflows/python-tests.yaml:4036-4115`, `.github/workflows/python-tests.yaml:4294-4295`).
- Publishing is release-driven: `docker-images.yaml` builds `prefecthq/prefect` and `prefecthq/prefect-client` across Python 3.11–3.14 and `""`/`-conda`/`-kubernetes` flavors on `release: [published]`, while `python-package.yaml`, `prefect-client-publish.yaml`, and `integration-package-release.yaml` build and push PyPI distributions (`.github/workflows/docker-images.yaml:1440-1483`, `.github/workflows/python-package.yaml:3843-3847`, `.github/workflows/prefect-client-publish.yaml:3399-3403`, `.github/workflows/integration-package-release.yaml:1941-1944`).

## 17. [[wiki/17-claude|.claude]]
**In one sentence:** The `.claude` directory configures Claude Code agent behavior for the Prefect repo via a slash command, a session-start hook, settings, and four skills plus two doc templates.
## Key points
- Provides a `/repro` slash command (`.claude/commands/repro.md:1-29`) that builds a minimal reproduction script named by issue number in a gitignored `repros/` directory (`.claude/commands/repro.md:23`).
- Registers a `SessionStart` hook in `.claude/settings.json:4-9` that runs `$CLAUDE_PROJECT_DIR/.claude/hooks/symlink-agents-to-claude.sh` on every session start (`.claude/settings.json:6-10`).
- The hook script symlinks every `AGENTS.md` to a sibling `CLAUDE.md` (`.claude/hooks/symlink-agents-to-claude.sh:7-9`), skipping regular files and preserving existing correct symlinks (`.claude/hooks/symlink-agents-to-claude.sh:12-21`).
- The `agents-md-sync` skill audits branch diffs against the `AGENTS.md` hierarchy for accuracy, signal-density, missing-invariant, structural, command, convention, description, and hierarchy drift (`.claude/skills/agents-md-sync/SKILL.md:191-244`).
- The `backlog-management` skill drives batch (25–100 issues) read-only-first GitHub backlog triage restricted to open-source repos with one primary action per issue (`.claude/skills/backlog-management/SKILL.md:23-33`, `.claude/skills/backlog-management/SKILL.md:385-394`).
- The `document-changes` skill maps source diffs to stale/missing/broken-example doc findings with report (local) versus edit (CI) modes, excluding auto-generated paths (`.claude/skills/document-changes/SKILL.md:479-481`, `.claude/skills/document-changes/SKILL.md:544-548`).
- The `write-docs` skill is the prerequisite authority for all doc edits, covering Mintlify components, frontmatter keywords, `docs/docs.json` registration, snippets, and `pmd-metadata` test directives (`.claude/skills/write-docs/SKILL.md:484-486`, `.claude/skills/write-docs/SKILL.md:739-768`).

## 18. [[wiki/18-tools|Tools]]
**In one sentence:** The `tools` component generates build-time metadata files (`_version.py` and analytics config) from versioningit template fields, git state, and environment variables.
## Key points
- The component consists of a single module `tools/write_build_info.py` that exposes `write_build_info(project_dir, template_fields, params)` as its entry point (tools/write_build_info.py:34).
- `write_build_info` resolves its output path from `params.get("path", ...)` with default `src/prefect/_version.py` under `project_dir` (tools/write_build_info.py:40).
- It records the current git commit via `git rev-parse HEAD`, falling back to `"unknown"` on `CalledProcessError` (tools/write_build_info.py:42).
- It reads `build_date` and `version` from `template_fields`, defaulting to the current UTC ISO timestamp and `"unknown"` respectively (tools/write_build_info.py:47).
- It derives the `__dirty__` flag by checking whether `"dirty"` appears in the version string (tools/write_build_info.py:51).
- It writes a `versioningit`-generated module defining `__version__`, `__build_date__`, `__git_commit__`, and `__dirty__` (tools/write_build_info.py:53).
- Helper `_write_analytics_config` writes `src/prefect/_internal/analytics/_config.py` with `AMPLITUDE_API_KEY` taken from the `AMPLITUDE_API_KEY` environment variable or `"YOUR_AMPLITUDE_API_KEY_HERE"` (tools/write_build_info.py:19).

## 19. [[wiki/19-assets|Assets]]
**In one sentence:** The `assets` component stores repository-hosted block and worker logo images and validates them against a Sanity-URL-to-file mapping.
## Key points
- The component covers repository-hosted block and worker logo assets under `assets/block-logos/`, as stated by the validator docstring in `assets/block-logos/validate.py:1`.
- `assets/block-logos/mapping.json:1-29` maps Sanity CDN image URLs (`https://cdn.sanity.io/images/3ugk85nk/production/...`) to local PNG filenames such as `terminal.png`, `docker.png`, and `slack.png`.
- Two distinct Sanity URLs in the mapping resolve to the same local file `filesystem.png` in `assets/block-logos/mapping.json:20` and `assets/block-logos/mapping.json:28`.
- `assets/block-logos/validate.py:8-9` anchors validation with `ROOT = Path(__file__).parent` and `MAPPING = ROOT / "mapping.json"`.
- `assets/block-logos/validate.py:12-17` defines `reject_duplicate_keys(pairs: list[tuple[str, str]])` which asserts each JSON key is unique before building the mapping dict.
- `assets/block-logos/validate.py:21-24` loads the mapping with `json.loads(MAPPING.read_text(), object_pairs_hook=reject_duplicate_keys)` and asserts the mapping is non-empty.
- `assets/block-logos/validate.py:25-33` checks every mapped file exists, opens it with `PIL.Image`, and asserts `image.size == (256, 256)`, `image.format == "PNG"`, `image.mode == "RGBA"`, then calls `image.verify()`.
- `assets/block-logos/validate.py:34-37` asserts value-uniqueness via `len(mapping) == len(set(mapping))` and prints `validated {len(set(mapping.values()))} assets for {len(mapping)} Sanity URLs`.

## 20. [[wiki/20-top-level-files|top-level-files]]
**In one sentence:** The repo-root files define how Prefect is built, packaged, ignored, linted, type-checked, reviewed, and secured.
## Key points
- `.dockerignore` (57 lines) and `.gitignore` (103 lines) exclude Python, test, type-check, environment, UI-build, database, and editor artifacts from Docker builds and git (`.dockerignore:1`, `.gitignore:1`).
- `.gitignore` additionally excludes generated build metadata (`src/prefect/_build_info.py`, `src/prefect/_version.py`) and local `prefect.toml` / `prefect.yaml` files (`.gitignore:15`, `.gitignore:82`).
- `.gitmodules` registers a single `compat-tests` submodule pointing at `https://github.com/PrefectHQ/compat-tests.git` (`.gitmodules:1`).
- `.pre-commit-config.yaml` (112 lines) wires ruff, codespell, mypy (scoped), uv-lock, and local UI/settings hooks, and blocks commits directly to `main` (`.pre-commit-config.yaml:5`, `.pre-commit-config.yaml:195`).
- `AGENTS.md` (172 lines) is the agent/developer contract: directory map, essential `uv`/`just`/`prefect` commands, tech stack, three user-facing surfaces, and anti-patterns (`.gitignore:170`, `AGENTS.md:1`).
- `hatch_build.py` (62 lines) enforces that `sdist`/`wheel` builds contain both UI bundles via `PACKAGED_UI_INDEX_FILES` and `PREFECT_REQUIRE_PACKAGED_UI_BUNDLES` (`hatch_build.py:15`, `hatch_build.py:19`).
- `Dockerfile.sqlite-builder` pins and compiles SQLite from source (`SQLITE_VERSION=3.50.4`) for reuse by the main Docker build (`Dockerfile.sqlite-builder:9`).
- `SECURITY.md` (34 lines) supports 3.x and 2.x, requires private GitHub-advisory reporting, and scopes fixes to in-repo SDK/server/UI code (`SECURITY.md:7`, `SECURITY.md:11`).

## The system in five moves
1. Plain Python functions become production workflows via `flow`/`task` decorators with scheduling, retries, caching, and event automations, observed through server or Cloud.
2. The `src/prefect` runtime (flows, tasks, states, engines) backed by the self-hosted server API is slimmed into `prefect-client` for remote execution and validated by JSON-Schema contracts for deployments and settings.
3. Runnable examples, Mintlify docs, and the Vue/React UIs show and operate the lifecycle from ETL/dbt/assets/concurrency/AI-agent patterns to dashboards, runs, automations, and run graphs.
4. Correctness and speed are guarded by layered pytest suites, live-server integration tests, benchmark harnesses, manual load-testing telemetry, and a TLA+ lease-safety model.
5. Evolution is planned in `plans/` design docs and enforced by repo tooling: helper scripts, build metadata, logo validators, root packaging/lint contracts, and `.github` CI/CD plus `.claude` agent workflows.
