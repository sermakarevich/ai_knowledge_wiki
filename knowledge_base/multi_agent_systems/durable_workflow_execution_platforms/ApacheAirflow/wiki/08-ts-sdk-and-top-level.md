[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# TypeScript SDK and Top-Level Files
**In one sentence:** The `ts-sdk/` package lets authors declare Airflow Dags and task handlers in TypeScript, serve them to Airflow through a Node coordinator over a versioned supervisor schema, and bundle them with `airflow-ts-pack`, while the repo top level holds ASF/GitHub, build-context, and contributor-entry configuration.
## Key points
- `ts-sdk/` ships the ESM-only `apache-airflow-ts-sdk@0.1.0-beta1` package requiring Node 22+, with `Dag`, `Bundle`, `TaskHandler`, `withArgNames`, `getClient`/`getContext`, and the `airflow-ts-pack` bin as its public surface (ts-sdk/package.json:1-13, ts-sdk/src/index.ts:20-57).
- Two authoring modes share one task API and one bundle: full-Dag declaration via `new Dag(...)` + `dag.task(...)`, and stub-task implementation via `new TaskHandler(dagId, taskId, handler)` for Python `@task.stub` tasks (ts-sdk/README.md:16-21, ts-sdk/src/sdk/task-handler.ts:37-55).
- `Bundle.register(...items)` accepts `Dag | TaskHandler` (`Registerable`) and `bundle.serve()` starts the runtime; registration holds no sockets so tests can call `bundle.getTaskHandler(dagId, taskId)` without a runtime (ts-sdk/src/sdk/bundle.ts:29-33, ts-sdk/src/sdk/bundle.ts:60-145).
- Task handlers are plain functions of one named-argument object; `getContext()`/`getClient()` come from an `AsyncLocalStorage` scope valid only during the handler call, `signal` carries cooperative cancellation, and non-`undefined` returns become the `return_value` XCom (ts-sdk/src/sdk/task.ts:96-157, ts-sdk/README.md:137-141).
- The coordinator speaks to the supervisor over TCP/msgpack frames and newline-delimited JSON logs, generates `src/generated/supervisor.ts` from `schema/supervisor-schema.json` (api_version `2026-10-30`), and checks Dag-schema/serialization conformance via prek hooks (ts-sdk/.pre-commit-config.yaml:49-86, ts-sdk/capabilities.yaml:5-8, ts-sdk/src/coordinator/index.ts:23-31).
- `airflow-ts-pack <entry> [--outdir <dir> | --outfile <path>]` esbuild-bundles the entry into `bundle.min.mjs` (name must end `.min.mjs`), embeds Airflow metadata from the bundle itself, and is invisible to `NodeCoordinator` otherwise (ts-sdk/src/cli/pack.ts:17-53, ts-sdk/README.md:46-52).
- `capabilities.yaml` is the conformance source of truth (min Airflow 3.4): supported states are `success`/`failed`/`up_for_retry`/`removed` and supported capabilities include `mixed-lang-stub-target`, `task-logging`, `xcom-read-write`, `connection-read`, `variable-read-write`, `self-contained-bundle`, `task-state-store`; native-Dag authoring is unsupported (ts-sdk/capabilities.yaml:9-46, ts-sdk/README.md:91-140).
- Top-level files define repo identity and build context: `.asf.yaml` (GitHub features, merge buttons, branch protection), `.dockerignore` (allowlist including `ts-sdk/`), and `AGENTS.md`/`CLAUDE.md` (naming rule, breeze-only commands, monorepo map) (.asf.yaml:24-71, .dockerignore:24-62, AGENTS.md:5-32).
---
## Authoring surface (`src/sdk/`, `src/index.ts`, `api-docs/`)
**Covers:** `ts-sdk/src/index.ts`, `ts-sdk/src/sdk/dag.ts`, `ts-sdk/src/sdk/bundle.ts`, `ts-sdk/src/sdk/task-handler.ts`, `ts-sdk/src/sdk/task.ts`, `ts-sdk/src/sdk/arg-names.ts`, `ts-sdk/src/sdk/brand.ts`, `ts-sdk/src/sdk/client.ts`, `ts-sdk/src/sdk/client-types.ts`, `ts-sdk/src/sdk/trigger-dag-run.ts`, `ts-sdk/src/sdk/module-source.ts`, `ts-sdk/api-docs/*.ts`

Public root re-exports (ts-sdk/src/index.ts:20-57):
```ts
export { Dag } from "./sdk/dag.js";
export { triggerDagRun } from "./sdk/trigger-dag-run.js";
export { Bundle } from "./sdk/bundle.js";
export { TaskHandler } from "./sdk/task-handler.js";
export { withArgNames } from "./sdk/arg-names.js";
export { getClient, getContext } from "./sdk/task.js";
export { ConnectionNotFoundError, VariableNotFoundError } from "./sdk/client.js";
export { NEVER_EXPIRE } from "./sdk/client-types.js";
export { SUPERVISOR_API_VERSION } from "./coordinator/index.js";
```
Docs category entry points mirror this split into `dag-authoring-api.ts`, `exceptions.ts`, `supporting-types.ts`, `internal-runtime-details.ts` (ts-sdk/api-docs/dag-authoring-api.ts:8-24, ts-sdk/api-docs/exceptions.ts:19-23, ts-sdk/api-docs/supporting-types.ts:12-18, ts-sdk/api-docs/internal-runtime-details.ts:19-23).

Native Dag (ADR-0002, proposed): `dag.task(handler)` returns a factory and defaults the id to the handler's function name; `dag.task(taskId, handler)` sets it explicitly; calling the factory places the task and names inputs (`load({ total: transform(...) })`); every task must be called exactly once; `before`/`after` draw variadic order-only edges; `new Dag(dagId, spec)` carries schedule plus `DagSpec`, per-task `TaskSpec` carries options like `retries` (ts-sdk/adr/0002-native-dag-interface.md:74-93).
Branching: `dag.if(handler, inputs, spec?)` returns a condition node with `before`/`after` and a guarded `.then(...).else(...)` chain; `dag.switch(decider, inputs).case(ref)` selects exactly one case by `TaskRef`, with no default case; conditions serialize with `_can_skip_downstream` plus `skipmixin_key` XCom like Python `@task.branch` (ts-sdk/adr/0002-native-dag-interface.md:184-257).

Mixed-lang handlers (ADR-0001, proposed): `new TaskHandler(dagId, taskId, handler)` binds the Python-owned `(dag_id, task_id)` pair explicitly — never inferred from the function name; `bundle.register(...)` takes Dags and handlers in one call; `await bundle.serve()` starts the runtime; names fold (lowercase, separators removed) so `region_code` reaches `regionCode` with nothing declared (ts-sdk/adr/0001-mixed-lang-dag-interface.md:83-101).
Explicit rename comes second, mapping first:
```ts
const report = withArgNames({ label: "run_label" }, async ({ summary, label }: ReportArgs) => { ... });
bundle.register(new TaskHandler("etl", "report", report));
```
Map keys are checked against the handler's parameter type (`{ labl: ... }` is a compile error); values are unchecked Python names; unmatched destructured names only log because defaults (`{ runId = "manual" }`) are legitimate misses (ts-sdk/src/sdk/arg-names.ts:53-94, ts-sdk/adr/0001-mixed-lang-dag-interface.md:61-76).

`TaskContext` fields are exactly `dagId`, `taskId`, `runId`, `tryNumber`, `mapIndex` (`-1` non-mapped), `signal: AbortSignal` (ts-sdk/src/sdk/task.ts:28-51). `TaskFunction<TArgs, TReturn> = (args: TArgs) => TReturn | Promise<TReturn>` (ts-sdk/src/sdk/task.ts:154-157). `TaskHandler` validates non-empty string ids and a function body, brands the instance, and hides the body behind `getTaskHandlerFunction` (ts-sdk/src/sdk/task-handler.ts:30-98). Cross-copy safety uses `Symbol.for("airflow.ts-sdk.<name>")` brands plus `instanceof` guards with a `DUPLICATE_COPY_HINT` error (ts-sdk/src/sdk/brand.ts:17-44, ts-sdk/src/sdk/bundle.ts:96-122).

## Task-time client (`TaskClient`)
**Covers:** `ts-sdk/src/sdk/client.ts`, `ts-sdk/src/sdk/client-types.ts`

`getClient()` returns the per-attempt `TaskClient` (ts-sdk/README.md:70-82):

| Method | Description |
|---|---|
| `getVariable(key)` / `getVariableOrThrow` | Airflow Variables (null vs raise on missing) |
| `setVariable(key, value, description?)` / `deleteVariable(key)` | Variable write / delete (delete is idempotent) |
| `getXCom(opts)` / `setXCom(opts)` | XCom read/write; locators default to current context |
| `getConnection(connId)` / `getConnectionOrThrow` | Airflow Connections (null vs raise) |
| `taskStateStore.get / set / delete / clear` | Per-task-instance key/value state store |

Signatures pin the JS-friendly null-vs-throw split and generic narrowing `getXCom<T = unknown>(opts: GetXComOpts): Promise<T | null>` (ts-sdk/src/sdk/client.ts:33-99). Cancellation: `getContext().signal` is passed to `fetch()`, timers, DB clients, or child processes (ts-sdk/README.md:83-87).

## Coordinator runtime (`src/coordinator/`, schemas, codegen)
**Covers:** `ts-sdk/src/coordinator/*.ts`, `ts-sdk/schema/*.json`, `ts-sdk/src/generated/*`, `ts-sdk/scripts/generate-*.mjs`, `ts-sdk/.pre-commit-config.yaml`

- `bundle.serve()` dynamically imports `serveBundle` from `../coordinator/serve.js` to avoid a static authoring↔coordinator cycle; one process serves one supervisor request and a second `serve()` is rejected (ts-sdk/src/sdk/bundle.ts:130-145).
- `src/coordinator/index.ts` is the coordinator-mode barrel and deliberately exports only `SUPERVISOR_API_VERSION`, noting "Dag authors reach the runtime through `bundle.serve()`, and never name the coordinator itself" (ts-sdk/src/coordinator/index.ts:17-31).
- Log channel sends newline-delimited JSON records (`event`, `level`, `logger`, `timestamp`) over TCP; the coordinator `_bridge` re-emits them via structlog; hierarchical loggers (`ts-sdk.runtime`, `ts-sdk.comm`, `ts-sdk.client`) distinguish SDK lines from task logs (ts-sdk/src/coordinator/log-channel.ts:17-39).
- `arg-binding.ts` implements the folding/`withArgNames` dispatch behind a `Proxy` (lookup folds on demand, map entries take precedence); `serde.ts` serializes Dags the way Airflow does and is covered by the serialization-conformance prek hook (ts-sdk/adr/0001-mixed-lang-dag-interface.md:130-141, ts-sdk/.pre-commit-config.yaml:73-86).
- Schemas: `schema/supervisor-schema.json` (`api_version: "2026-10-30"`) generates `src/generated/supervisor.ts` via `scripts/generate-supervisor.mjs`; `schema/dag-schema.json` generates `src/generated/dag-schema-fields.ts` via `scripts/generate-dag-schema.mjs`; `capabilities.yaml:supervisor_schema_version` must agree with `SUPERVISOR_API_VERSION` or the render hook fails (ts-sdk/capabilities.yaml:5-8, ts-sdk/package.json:70-71).
- Lint/schema gates in `ts-sdk/.pre-commit-config.yaml` (node `22.19.0`, `pnpm@10.28.1`): `ts-sdk-lint`, `check-ts-sdk-supervisor-schema`, `check-ts-sdk-dag-schema`, `check-ts-sdk-serialization-conformance`, docs version sync, plus manual `compile-ts-sdk` / `verify-ts-sdk-package` (ts-sdk/.pre-commit-config.yaml:26-127).
- Published-config table: `package.json` `exports` maps `.` → `dist/index.js` (+ `.d.ts`) and `./coordinator` → `dist/coordinator/index.js`; `bin` is `airflow-ts-pack` → `dist/cli/main.js`; `files` allowlists `dist`, `README.md`, `LICENSE`, `NOTICE`; `engines.node >= 22`; runtime dep is only `@msgpack/msgpack`, `esbuild` is an optional peer (ts-sdk/package.json:5-11, ts-sdk/package.json:42-61, ts-sdk/package.json:81-94).

## CLI: `airflow-ts-pack` (`src/cli/`)
**Covers:** `ts-sdk/src/cli/pack.ts`, `ts-sdk/src/cli/main.ts`, `ts-sdk/src/cli/validate.ts`, `ts-sdk/src/cli/bundle-encoder.ts`

Usage string (ts-sdk/src/cli/pack.ts:40-50):
```
Usage: airflow-ts-pack <entry> [--outdir <dir> | --outfile <path>]
```
| Flag | Meaning |
|---|---|
| `--outdir <dir>` | Output directory holding `bundle.min.mjs` (default `dist`) |
| `--outfile <path>` | Exact output path; basename must end in `.min.mjs` |

`--outdir` and `--outfile` are mutually exclusive; unknown options, missing entry, or a second positional are usage errors (ts-sdk/src/cli/pack.ts:54-89). The bundle filename constant is `bundle.min.mjs` with staging file `bundle.pack-staging.mjs`; the manifest is read by re-running the built bundle with `--airflow-metadata` (60s timeout, 64 MiB cap), so metadata comes from the bundle's own registry, never a sidecar (ts-sdk/src/cli/pack.ts:28-38). `validate.ts` warns on suspicious Dag/task ids; `bundle-encoder.ts` builds the byte-exact artifact (`.prettierignore` excludes `tests/cli/fixtures/*.min.mjs` because reformatting invalidates embedded digests) (ts-sdk/.prettierignore:21-24).

## Docs toolchain, example, tests, build config
**Covers:** `ts-sdk/docs/**`, `ts-sdk/example/**`, `ts-sdk/tests/**`, `ts-sdk/*.json`, `ts-sdk/*.js`, `ts-sdk/*.yaml`, `ts-sdk/DEVELOPMENT.md`, `ts-sdk/README.md`, `ts-sdk/capabilities.yaml`

- Dev loop is `pnpm install; pnpm test; pnpm run typecheck; pnpm run build; pnpm run verify:package`; lockfile plus `pnpm-workspace.yaml` enforce a 14-day minimum release age, `blockExoticSubdeps`, and `strictDepBuilds` with only `esbuild` buildable (ts-sdk/DEVELOPMENT.md:25-42, ts-sdk/pnpm-workspace.yaml:14-27). `verify:package` builds the tarball, rejects files outside the runtime allowlist, installs into a clean temp project, and smoke-tests every `exports` entry and the bin (ts-sdk/DEVELOPMENT.md:41-44).
- API docs are TypeDoc (`@clean-jsdoc-theme/typedoc`) published to `/docs/ts-sdk/<version>`; `typedoc.config.mjs` pins `basePath` to the versioned prefix (not `stable`) so archived releases stay self-contained; postbuild strips Google Fonts tags (ASF privacy) and fails on root-relative `/_assets` or `/_islands` URLs or remote font requests; `TS_SDK_DOCS_BASE_PATH=/` overrides local preview (ts-sdk/DEVELOPMENT.md:60-90, ts-sdk/docs/typedoc.config.mjs:56-62, ts-sdk/docs/scripts/deployment-checks.mjs:23-65).
- `docs/package.json` is a private `ts-sdk-docs-toolchain` with `test`/`prebuild`/`build`/`postbuild`/`prestart`/`start` scripts; `docs/tsconfig.json` roots the analysis at `../api-docs/*.ts` and redirects `@msgpack/msgpack` types (ts-sdk/docs/package.json:1-22, ts-sdk/docs/tsconfig.json:1-21).
- Example serves both modes from one bundle: `src/native.ts` declares `typescript_native_example` (schedule, task group, condition, multi-way branch, triggered run); `dags/typescript_example.py` + `dags/typescript_taskflow_example.py` declare stub Dags implemented by `src/main.ts` + `src/taskflow.ts`; same `build_message` id under two `dag_id`s proves handlers bind the pair (ts-sdk/example/README.md:1-14, ts-sdk/example/src/main.ts:43-57, ts-sdk/example/dags/typescript_taskflow_example.py:1-30). Coordinator wiring: `coordinators = {"ts": {"classpath": "airflow.sdk.coordinators.node.NodeCoordinator"}}`, `queue_to_coordinator = {"typescript": "ts"}`, `task_handler_bundle_name` for stub-only bundles (ts-sdk/README.md:53-63, ts-sdk/example/README.md:41-62).
- Tests: `vitest` over `tests/**/*.test.ts` and `scripts/**/*.test.mjs` (ts-sdk/vitest.config.ts:24-27); suites cover `sdk/` (dag, branching, conditional, task-handler, task-scope, bundle, arg-names, trigger-dag-run), `coordinator/` (arg-binding, client, frames, protocol, runtime manifest/signal, serde, comm/log channels, integration), `cli/` (pack, validate), conformance (`tests/conformance/serialize_typescript.ts`), and public-api/docs deployment checks (chunk headers at 11581-17168). `tsconfig.json` is strict (`es2023`, `NodeNext`, `noUncheckedIndexedAccess`, `verbatimModuleSyntax`); `tsconfig.build.json` emits to `dist` without source/declaration maps so the tarball has no dangling maps (ts-sdk/tsconfig.json:1-33, ts-sdk/tsconfig.build.json:1-13). ESLint ignores `dist/**`, `node_modules/**`, `coverage/**`, `src/generated/**` and errors on `no-explicit-any` / unused vars (ts-sdk/eslint.config.js:31-47).

## Top-level repo files
**Covers:** `.asf.yaml`, `.bash_completion`, `.cherry_picker.toml`, `.codespellignorelines`, `.dockerignore`, `.editorconfig`, `.git-blame-ignore-revs`, `.gitattributes`, `.gitignore`, `.gitpod.yml`, `.hadolint.yaml`, `.mailmap`, `.markdownlint.yml`, `.pre-commit-config.yaml`, `.rat-excludes`, `.readthedocs.yml`, `AGENTS.md`, `BREEZE.rst`, `CLAUDE.md`, `codecov.yml`, `COMMITTERS.rst`, `COMMUNITY_ESCALATION.md`, `CONTRIBUTING.rst`, `doap_airflow.rdf`, `Dockerfile.ci`, `GOVERNANCE.md`, `INSTALL`, `INSTALLING.md`, `INTHEWILD.md`, `ISSUE_TRIAGE_PROCESS.rst`, `NOTICE`, `prod_image_installed_providers.txt`, `PROVIDERS.rst`, `RELEASE_NOTES.rst`, `reproducible_build.yaml`, `yamllint-config.yml`

- `.asf.yaml` sets repo description/homepage, ≤20 topic labels, issues+projects on / wiki off / discussions on, squash-only merges, no auto-merge with branch deletion and a 5-open-PR cap for non-writers, `main` legacy protection (1 review, linear history, resolved conversations), and `v*-stable`-family rulesets plus up to 10 triage collaborators and `commits@airflow.apache.org` notifications (.asf.yaml:24-71, .asf.yaml:72-150).
- `.dockerignore` is an allowlist: excludes `**` then re-includes `airflow-core`, `common`, `dags`, `dev`, `chart`, `licenses`, `providers/`, `task-sdk/`, `airflow-ctl/`, `go-sdk/`, `java-sdk/`, `ts-sdk/`, test/distribution dirs, `scripts`, `docker-context-files`, `constraints`, docs, plus `pyproject.toml`/`uv.lock`/`manifests`/`generated`, while excluding caches, `__pycache__`, `_build`, and re-including built UI `dist` dirs (.dockerignore:24-62, .dockerignore:63-140).
- `AGENTS.md` (= `CLAUDE.md`, both 252 lines): prose spells **Dag** except literal tokens (`DAG`, `dag_id`, `airflow dags list`); setup is `uv tool install prek` + `prek install` + `scripts/tools/setup_breeze`; never run pytest/python/airflow on the host (use breeze); temp scripts go in `dev/`; test/clone commands use `uv run --project <PROJECT> pytest ...` vs `breeze testing <test_group>`; architecture boundary is SDK-author → processor-serialize → scheduler-reads-serialized → workers-via-Execution-API (AGENTS.md:5-32, AGENTS.md:33-90, AGENTS.md:94-130).
- Entry docs: `BREEZE.rst` (19 lines) points at breeze; `INSTALL`/`INSTALLING.md` cover install/local setup; `PROVIDERS.rst`/`RELEASE_NOTES.rst`/`INTHEWILD.md` track providers, releases, adopters; `NOTICE`/`doap_airflow.rdf`/`codecov.yml`/lint configs (`.markdownlint.yml`, `.hadolint.yaml`, `yamllint-config.yml`, `.codespellignorelines`) set project metadata and checks (chunk headers at 19251-21578).

## Truncation notice
The chunk marks these files as truncated, so claims above use only the visible portion and do not guess the cut remainder: `ts-sdk/adr/0002-native-dag-interface.md` (cut mid-Alternatives), `ts-sdk/docs/package-lock.json`, `ts-sdk/pnpm-lock.yaml`, `ts-sdk/schema/dag-schema.json`, `ts-sdk/schema/supervisor-schema.json`, `ts-sdk/scripts/generate-dag-schema.mjs`, `ts-sdk/src/cli/pack.ts` (tail), `ts-sdk/src/coordinator/client.ts` (tail), `ts-sdk/src/coordinator/runtime.ts`, `ts-sdk/src/coordinator/serde.ts`, `ts-sdk/src/generated/supervisor.ts`, `ts-sdk/src/sdk/dag.ts`, `ts-sdk/tests/cli/pack.test.ts`, `ts-sdk/tests/coordinator/*` (arg-binding, client, integration, serde tails), `ts-sdk/tests/public-api.test.ts`, `ts-sdk/tests/sdk/dag.test.ts`, and top-level `.pre-commit-config.yaml`, `AGENTS.md`/`CLAUDE.md` (coding-standards tail), `COMMITTERS.rst`, `Dockerfile.ci`, `INSTALL`, `INTHEWILD.md`, `ISSUE_TRIAGE_PROCESS.rst`, `RELEASE_NOTES.rst`.

**Covers:** `ts-sdk/` (115 source files: prek/prettier/eslint configs, `DEVELOPMENT.md`, `README.md`, `LICENSE`, `NOTICE`, `adr/0001-0002`, `api-docs/`, `capabilities.yaml`, `docs/` toolchain, `example/`, `package.json`, `pnpm-lock.yaml`, `pnpm-workspace.yaml`, `schema/`, `scripts/`, `src/cli|coordinator|generated|sdk`, `tests/`, `tsconfig*.json`, `vitest.config.ts`) and repo top level (36 files listed in the Top-level section above)
