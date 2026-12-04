---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: PrefectHQ/prefect

### Q1. How do the `flow` and `task` decorators turn a plain Python script into a production workflow, and how is it observed?
> [!tip]- Answer
> Prefect turns plain functions into production workflows with `@flow` and `@task` decorators that add scheduling, caching, retries, and event-based automations in a few lines of code. Each run is tracked and monitored through a self-hosted Prefect server started with `prefect server start` or the managed Prefect Cloud dashboard, with `.serve()` creating scheduled deployments. See [[wiki/01-overview|Overview]].

### Q2. What are the three engine layers in `src/prefect`, and what state/result plumbing do they rely on?
> [!tip]- Answer
> Execution is driven by `flow_engine.py` (2411 lines) for flows, `task_engine.py` (1930 lines) for tasks, and the legacy/generator shim `engine.py` with `_drive_run_flow_result`. They rely on `states.py` plumbing such as `to_state_create`, `get_state_result` with failure-raising and retry flags, and the `RESULT_READ_MAXIMUM_ATTEMPTS = 10` / `RESULT_READ_RETRY_DELAY = 0.25` read-retry constants. See [[wiki/02-src|src — Core runtime]].

### Q3. How is the `prefect-client` package built, and what does it deliberately omit?
> [!tip]- Answer
> `prefect-client` has no source of its own: the build copies `src/prefect/` into a temp dir, deletes `cli/`, `testing/`, deployment recipes/templates, and everything under `server/` except `server/api/`, then builds with `client/pyproject.toml` at the same version as `prefect`. By design it omits all CLI and server components, so server-object access fails, and a minimal `prefect-cli-stub` supports only `version` and `flow-run execute`. See [[wiki/03-client|Client]].

### Q4. What do the two JSON-Schema files in `schemas/` validate?
> [!tip]- Answer
> `schemas/prefect.yaml.schema.json` validates deployment files, defining `DeploymentConfig` (name, version, tags, schedule/schedules, entrypoint, parameters, concurrency limit) plus schedule types such as `CronSchedule` requiring `cron` and a `ConcurrencyLimitSpec` object. `schemas/settings.schema.json` validates settings, including `APISettings` (url, key, timeout default 60.0), `CLISettings`, `ClientMetricsSettings`, and `ClientSettings` with retry and CSRF options. See [[wiki/04-schemas|Schemas]].

### Q5. How do the runnable examples demonstrate ETL, assets, and GPU concurrency control?
> [!tip]- Answer
> The canonical ETL example wraps `fetch_page` / `to_dataframe` / `save_csv` in `@task` and an `etl` flow with `retries=3` on the extract step, while the asset pipeline uses `@materialize` and `Asset(key=...)` so parameters declare the `raw → processed → analytics` lineage. Per-worker GPU control acquires a server-coordinated Global Concurrency Limit such as `concurrency(f"gpu:{worker_id}", occupy=1)` only inside the GPU-bound task while download/save steps run unconstrained. See [[wiki/05-examples|Examples]].

### Q6. How does the Mintlify docs site separate hand-authored from generated content, and how are code examples tested?
> [!tip]- Answer
> The site publishes `.mdx` pages to `docs.prefect.io` with config in `docs/docs.json`, where auto-generated paths like `v3/examples/`, `v3/api-ref/python/`, CLI and REST endpoint pages must not be edited, while events pages and REST index overviews are hand-authored. Runnable examples are tested in CI via `pytest-markdown-docs` with per-block `{/* pmd-metadata: notest */}` skips and per-file `SKIP_FILES` entries in `docs/conftest.py`, plus Vale prose linting. See [[wiki/06-docs|Docs]].

### Q7. What fixture, determinism, and database-isolation rules govern the `tests/` pytest suite?
> [!tip]- Answer
> The suite mirrors `src/prefect/` and prefers real flows, deployments, and flow runs, reserving `unittest.mock` for external services and time-sensitive operations. Server and client fixtures must not mix, tests must be deterministic with no timing or ordering dependence, and database isolation is opt-in via `@pytest.mark.clear_db`, with UUID-randomized names skipping it for a 25–100% speedup. See [[wiki/07-tests|tests]].

### Q8. What do `integration-tests/` verify, what do they require, and how do they assert across processes?
> [!tip]- Answer
> They verify end-to-end behavior requiring a live server: server-worker communication, subprocess flow execution, cross-process cancellation, event delivery, and scheduling statefulness, without duplicating unit tests. They require a running server via `PREFECT_API_URL` plus `uv` in `PATH`, keep each file self-contained with no shared `conftest.py`, and poll with `_wait_for()` plus marker files in shared `tmp_path` instead of fixed sleeps. See [[wiki/08-integration-tests|integration-tests]].

### Q9. What stack, data-access, and routing design does the `ui-v2` rewrite use?
> [!tip]- Answer
> `ui-v2` is a React 19 + TypeScript + Vite rewrite of the legacy Vue UI with minimal visual change, booting from `main.tsx` into an `App` nesting `QueryClientProvider` → `AnalyticsProvider` → `AuthProvider` → `RouterProvider`. All data access goes through TanStack Query factories plus `openapi-fetch` with auto-generated types in `src/api/prefect.ts` that must not be hand-edited, while routing uses TanStack Router `createFileRoute` pages with an auth `beforeLoad` redirect to `/login`. See [[wiki/09-ui-v2|ui-v2]].

### Q10. How does the legacy Vue `ui/` app bootstrap, route, and talk to the Server API?
> [!tip]- Answer
> The app is Vue 3.5 + Vite 8 + vue-router 4.6 (`@prefecthq/ui` 2.8.0), bootstrapped in `main.ts` by calling `initColorMode()` and registering the router plus design libraries before mounting on `#app`. Routing builds ~36 workspace page components under `AppRouterView.vue` with login, settings, and catch-all 404 routes plus auth guards, while API access is assembled by `createPrefectApi` wrapping axios with CSRF/admin/automations APIs and a `Basic` header from the `prefect-password` localStorage key. See [[wiki/10-ui|ui]].

### Q11. What release, generation, and CI-guard jobs live in `scripts/`?
> [!tip]- Answer
> Three release-notes scripts cover all-history backfill, a single upcoming core release, and per-integration notes from `git log` plus `gh`, while six docs/schema generators run together via `run_precommit_generation_scripts.py` through a `ProcessPoolExecutor`. CI guards catch silent no-ops and gaps: `check_pyright_report.py` and `pyright_diff.py` police type-check output, and `verify_test_selection.py` requires every `tests/**/*.py` file to be covered by the `run-tests` matrix. See [[wiki/11-scripts|Scripts]].

### Q12. How are benchmarks launched, and what do the block-schema, flow-count, import, and CLI benches measure?
> [!tip]- Answer
> Benchmarks run on `pytest-benchmark` via `python benches` with subset and passthrough forms, shelling out to `pytest --no-cov --timeout=180` with fixed grouping and column flags, and they use the operator's current API/database rather than a temp database by default. Representative benches compare linear versus indexed block-schema checksum lookup, correlated-`EXISTS` versus JOIN `count_flow_runs` queries, flow/task decorator and subflow costs, cold imports from empty `sys.modules`, and subprocess CLI startup commands. See [[wiki/12-benches|Benches]].

### Q13. How does the manual `load_testing` harness run the server under telemetry and watch Postgres?
> [!tip]- Answer
> The harness investigates server performance by starting a Docker observability stack (Prometheus, Jaeger, OpenTelemetry collector) and running the server with `run-server.sh` in `sqlite` or Dockerized `postgres:<version>` mode, seeding it with a process work pool and `load_testing/prefect.yaml` deployments. `track_cnx.py` polls `pg_stat_activity` every second into a live Rich table flagging stuck `idle`/`ClientRead` sessions over 5s, long transactions over 10s, and `Lock*` wait events as blocked queries. See [[wiki/13-load-testing|Load Testing]].

### Q14. What future refactors and features do the `plans/` design documents specify?
> [!tip]- Answer
> The documents specify per-node dbt orchestration replacing reactive `PrefectDbtRunner` with a proactive orchestrator that parses the manifest into waved per-node tasks, typed deployment SDKs generated solely from server metadata, and OSS deployment CRUD events matching Cloud auditor shape. They also cover incremental reversible Typer-to-Cyclopts CLI migration behind `PREFECT_CLI_FAST=1`, Runner decomposition into poller plus executor behind a compatible facade, and opt-in Docker BuildKit via `build_backend="buildx"`. See [[wiki/14-plans|Plans]].

### Q15. What does the TLA+ model in `formal/` check, and what do the seven counterexamples prove?
> [!tip]- Answer
> The bounded model checks a proposed durable-SQL claim authority for deployment-concurrency leases (`claim`, `leaseOwner`, `leaseState`, `epoch`) against stale-reap and foreign-decrement hazards gated by recheck, fallback, and claim-required flags. The target configuration passes with 55,915 states at depth 19, while seven intentionally unsafe split-path `Counterexample*.cfg` configs each exit 12 on `NoForeignRelease` or `RenewWinsAgainstStaleScan` at depths 10–26. See [[wiki/15-formal|Formal]].

### Q16. How do `.github/` governance, issue/PR automation, and release workflows fit together?
> [!tip]- Answer
> Code ownership defaults to three maintainers with extra UI ownership, blank issues are disabled, and structured bug/enhancement templates plus path-based auto-labeling route triage and release-note categories. The 817-line `python-tests.yaml` shards unit tests across Python 3.11–3.14 and SQLite/Postgres, while publishing is release-driven with Docker images across Python and flavor variants and PyPI pushes for core, client, and integration packages. See [[wiki/16-github|.github]].

### Q17. How does `.claude/` configure agent behavior through commands, hooks, and skills?
> [!tip]- Answer
> It provides a `/repro` slash command that builds an issue-numbered minimal reproduction in gitignored `repros/` and a `SessionStart` hook that symlinks every `AGENTS.md` to a sibling `CLAUDE.md`. Four skills cover `agents-md-sync` branch-diff audits, batch read-only-first backlog triage, `document-changes` report-versus-edit doc mapping, and `write-docs` as the prerequisite authority for all doc edits. See [[wiki/17-claude|.claude]].

### Q18. What build metadata does `tools/write_build_info.py` generate, and from what inputs?
> [!tip]- Answer
> The single-module component exposes `write_build_info(project_dir, template_fields, params)`, resolving its output path from `params` with default `src/prefect/_version.py`. It reads version and build date from versioningit template fields, records the git commit via `git rev-parse HEAD` with an `"unknown"` fallback, derives `__dirty__` from the version string, and writes `__version__`, `__build_date__`, `__git_commit__`, and `__dirty__` plus an analytics config keyed by `AMPLITUDE_API_KEY`. See [[wiki/18-tools|Tools]].

### Q19. What do the `assets/block-logos/` mapping and validator enforce?
> [!tip]- Answer
> `mapping.json` maps Sanity CDN image URLs to local PNG filenames for block and worker logos, with two distinct URLs resolving to the same `filesystem.png`. `validate.py` rejects duplicate JSON keys, requires a non-empty mapping, checks every file exists and opens as 256×256 PNG RGBA passing `verify()`, and asserts value-uniqueness before printing the validated asset count. See [[wiki/19-assets|Assets]].

### Q20. Evaluation: your team forks Prefect and wants reproducible builds plus safe disclosures — would you keep its root packaging, lint, and security contracts?
> [!tip]- Answer
> Yes, keep the bundle enforcement in `hatch_build.py`, the `pre-commit` ruff/codespell/mypy/uv-lock hooks with the block on direct `main` commits, and the `SECURITY.md` policy of private GitHub-advisory reports scoped to in-repo SDK/server/UI code for supported 3.x and 2.x lines. These gates trade a small amount of contributor friction for fewer broken distributions and fewer public zero-days, which suits a fork that still ships both UI bundles. See [[wiki/20-top-level-files|top-level-files]].
