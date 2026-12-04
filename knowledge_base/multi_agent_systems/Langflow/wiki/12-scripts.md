> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# scripts

**In one sentence:** `scripts/` is Langflow's dev/build/release/maintenance automation layer — accessibility scans, component-index builds, CI gates, bundle/release planners, lint and migration checkers, and deployment harnesses — not runtime product code.

## Key points

- `scripts/a11y/` provides a route-aware IBM ACE accessibility scanner (`scripts/a11y/a11y_scan.py:215`) driven by a canonical JSON route manifest (`scripts/a11y/a11y_routes.json:6`) with `static`/`dynamic`/`gated`/`excluded` groups (`scripts/a11y/a11y_routes.json:17`, `scripts/a11y/a11y_routes.json:125`, `scripts/a11y/a11y_routes.json:143`, `scripts/a11y/a11y_routes.json:160`).
- `scripts/build_component_index.py:654` prebuilds a deterministic, hash-verified component index at `src/lfx/src/lfx/_assets/component_index.json` (`scripts/build_component_index.py:821`) by stripping `timestamp`/`deprecated_at`, sorting keys, and SHA256-hashing before adding `sha256` (`scripts/build_component_index.py:720`, `scripts/build_component_index.py:803`, `scripts/build_component_index.py:815`).
- `scripts/ci/` encodes release/authorization contracts as checked-in JSON plus validators: `authz_endpoint_matrix.json` (`scripts/ci/authz_endpoint_matrix.json:1180`) with `check_authz_endpoint_matrix.py` (`scripts/ci/check_authz_endpoint_matrix.py:2366`), `execution_principal_matrix.json` (`scripts/ci/execution_principal_matrix.json:3115`) with `check_execution_principal_matrix.py` (`scripts/ci/check_execution_principal_matrix.py:2672`), and `release_inventory_contract.json` (`scripts/ci/release_inventory_contract.json:4299`) with `check_release_inventory.py` (`scripts/ci/check_release_inventory.py:2868`).
- Bundle and version automation keeps `lfx`, `langflow-base`, SDK, and `lfx-*` provider bundles in lockstep via `bundle_release_plan.py` (`scripts/ci/bundle_release_plan.py:2035`), `bundle_profiles.json`/`bundle_profile_locks/` (`scripts/ci/bundle_profiles.json:1884`, `scripts/ci/bundle_profile_locks/enterprise-hardened.lock.json:1697`), `manage_bundle_profiles.py` (`scripts/ci/manage_bundle_profiles.py:3881`), `sync_bundle_lfx_pin.py` (`scripts/ci/sync_bundle_lfx_pin.py:4776`), and `update_*` rewriters (`scripts/ci/update_bundle_prerelease_dependencies.py:7916`, `scripts/ci/update_lf_base_dependency.py:8037`, `scripts/ci/update_lfx_version.py:8188`).
- Lint/migration guards run stdlib-AST-only so they work before `lfx` is importable: no `os.environ` writes in components (`scripts/lint/check_component_env_writes.py:11461`), no caught-exception text in flow-path log messages (`scripts/lint/check_logged_exception_text.py:11697`), frozen top-level component dirs (`scripts/ci/check_components_frozen.py:2577`), and bare-name/append-only/router-trust/changelog migration checks (`scripts/migrate/check_bare_names.py:11960`, `scripts/migrate/check_migration_append_only.py:12480`, `scripts/migrate/check_router_trust.py:12748`, `scripts/migrate/check_bundle_api_changelog.py:12270`).
- DB/secret tooling implements Expand-Contract migrations (`scripts/generate_migration.py:9635`), validates them (`scripts/test_validator.py:14541`, `scripts/test_with_database.py:14769`), and rotates the secret key across `user.store_api_key`, `variable.value`, `folder.auth_settings`, and `sso_config.client_secret_encrypted` (`scripts/migrate_secret_key.py:13638`).
- Deployment/local-run harnesses cover GCP VMs (regular + spot) (`scripts/gcp/deploy_langflow_gcp.sh:9299`, `scripts/gcp/deploy_langflow_gcp_spot.sh:9378`), Windows builds (`scripts/windows/build_and_run.bat:14822`, `scripts/windows/build_and_run.ps1:14931`), HuggingFace Space factory restart (`scripts/factory_restart_space.py:9209`), and a local API-examples runner that boots `langflow run --backend-only` and bootstraps `PROJECT_ID`/`FLOW_ID`/`FOLDER_ID` (`scripts/test-api-examples-local.sh:14251`).

---

## Accessibility scanning (`scripts/a11y/`)

Manifest `scripts/a11y/a11y_routes.json:6` declares `version: 1` (`scripts/a11y/a11y_routes.json:9`) and assumptions (`scripts/a11y/a11y_routes.json:11`):

```json
"BASENAME is empty, so route paths start at /.",
"ENABLE_CUSTOM_PARAM is false, so tenant/custom-prefix variants are not active.",
"ENABLE_FILE_MANAGEMENT is true, so /assets routes are active.",
"ENABLE_KNOWLEDGE_BASES is true, so knowledge-base routes are active."
```

Route groups (`scripts/a11y/a11y_scan_routes.md:558`):

| Group | Meaning | Chunk ref |
|---|---|---|
| `static` | default authenticated surfaces for routine scans and CI | `scripts/a11y/a11y_routes.json:17` |
| `dynamic` | distinct surfaces needing real IDs (`/flow/:id/`, `/playground/:id/`, `/assets/knowledge-bases/:sourceId/chunks`) | `scripts/a11y/a11y_routes.json:125` |
| `gated` | real routes needing logged-out/no-auto-login mode (`/login`, `/signup`, `/login/admin`) | `scripts/a11y/a11y_routes.json:143` |
| `excluded` | redirects/aliases/same-component surfaces (`/`, `/all`, `/assets`, `/settings`, `*` → `/flows`) | `scripts/a11y/a11y_routes.json:160` |

Readiness probes are explicit, e.g. `mainpage_title` plus `upload-file-btn` on `/assets/files` (`scripts/a11y/a11y_routes.json:37`).

Scanner `scripts/a11y/a11y_scan.py:215` is pinned to the same engine as the Playwright suite (`scripts/a11y/a11y_scan.py:240`):

```python
DEFAULT_ACE_URL = "https://unpkg.com/accessibility-checker-engine@4.0.26/ace.js"
DEFAULT_POLICIES = "IBM_Accessibility"
```

CLI flags (`scripts/a11y/a11y_scan.py:267`):

| Flag | Default | Purpose |
|---|---|---|
| `--url` | required | base or full page URL |
| `--routes` / `--route` | `""` / repeatable | explicit routes, override manifest |
| `--routes-file` | `""` | e.g. `scripts/a11y/a11y_routes.json` |
| `--route-group` | `static` | manifest group to scan |
| `--states-file` | `""` | modal/state actions after load |
| `--levels` | `violation` | `violation,potentialviolation,recommendation,manual` |
| `--policies` | `IBM_Accessibility` | empty string runs unfiltered (also reports no-policy rules) |
| `--timeout-ms` / `--quiet-ms` | `30000` / `1000` | settled-network wait |
| `--out` / `--markdown` / `--html` | `a11y-scan-report.json` / `""` / `""` | report outputs |
| `--ace-url` | `DEFAULT_ACE_URL` | engine override |
| `--browser-executable` | `$PLAYWRIGHT_CHROMIUM_EXECUTABLE` | Chrome/Chromium path |
| `--headed` | off | headed run |

State manifests live in `scripts/a11y/states/` (`scripts/a11y/a11y_scan_routes.md:585`); `settings-messages.json` (`scripts/a11y/states/settings-messages.json:623`) defines `grid-scrolled-to-bottom` / `grid-scrolled-back-to-top` states on `/settings/messages` (`scripts/a11y/states/settings-messages.json:628`) with `"requires": ".ag-body-viewport"` so missing grids report `skipped` instead of failing (`scripts/a11y/a11y_scan_routes.md:590`).

## Component index build

`scripts/build_component_index.py:654` walks `lfx.components` serially for reproducibility (`scripts/build_component_index.py:672`), sorts categories and component names (`scripts/build_component_index.py:769`), strips `{"timestamp", "deprecated_at"}` (`scripts/build_component_index.py:720`), normalizes dict-key order while preserving list order (`scripts/build_component_index.py:691`), and hashes with `orjson.OPT_SORT_KEYS` before adding `sha256` (`scripts/build_component_index.py:814`):

```python
payload = orjson.dumps(index, option=orjson.OPT_SORT_KEYS)
index["sha256"] = hashlib.sha256(payload).hexdigest()
```

Output path and pretty-print (`scripts/build_component_index.py:821`, `scripts/build_component_index.py:840`):

```python
COMPONENT_INDEX_PATH = Path(__file__).parent.parent / "src" / "lfx" / "src" / "lfx" / "_assets" / "component_index.json"
json_bytes = orjson.dumps(index, option=orjson.OPT_SORT_KEYS | orjson.OPT_INDENT_2)
```

Companion `scripts/ci/update_component_index_version.py:7999` restamps `index["version"]` and recomputes `sha256` without changing payload (`scripts/ci/update_component_index_version.py:8013`).

## Frontend coverage and deprecated-import guards

`scripts/check_changes_filter.py:855` verifies every changed `src/frontend/` file is covered by `.github/changes-filter.yaml` (`scripts/check_changes_filter.py:859`), reading changed paths from stdin (`scripts/check_changes_filter.py:933`), supporting one-level `{a,b}` brace expansion (`scripts/check_changes_filter.py:956`), exiting `0` covered / `1` uncovered (`scripts/check_changes_filter.py:873`).

`scripts/check_deprecated_imports.py:1060` AST-scans `lfx/components` for seven legacy mappings (`scripts/check_deprecated_imports.py:1093`):

| Deprecated | Replacement |
|---|---|
| `langchain.embeddings.base` | `langchain_core.embeddings` |
| `langchain.llms.base` | `langchain_core.language_models.llms` |
| `langchain.chat_models.base` | `langchain_core.language_models.chat_models` |
| `langchain.schema` | `langchain_core.messages` |
| `langchain.vectorstores` | `langchain_community.vectorstores` |
| `langchain.document_loaders` | `langchain_community.document_loaders` |
| `langchain.text_splitter` | `langchain_text_splitters` |

Exit codes are `0` clean / `1` deprecated found / `2` error (`scripts/check_deprecated_imports.py:1070`), skipping private `_*` modules (`scripts/check_deprecated_imports.py:1105`).

## CI authorization, execution, and test-measurement contracts

`scripts/ci/authz_endpoint_matrix.json:1180` is the "Canonical OSS route-to-authorization contract" (`scripts/ci/authz_endpoint_matrix.json:1185`) with `persona_presets` `canonical_v1` / `public_or_conditional` (`scripts/ci/authz_endpoint_matrix.json:1186`) and families such as `flow_crud` from `api/v1/flows.py` (`scripts/ci/authz_endpoint_matrix.json:1209`) and `flow_run_advanced_webhook` from `api/v1/endpoints.py` (`scripts/ci/authz_endpoint_matrix.json:1239`). Route entries use `METHOD|path|handler|action|access` (`scripts/ci/check_authz_endpoint_matrix.py:2455`), e.g. `POST|/|create_flow|create|authenticated` (`scripts/ci/authz_endpoint_matrix.json:1223`).

`scripts/ci/check_authz_endpoint_matrix.py:2366` discovers `@router.<method>` routes by AST over `src/backend/base/langflow` (`scripts/ci/check_authz_endpoint_matrix.py:2423`), enforces `HTTP_METHODS = {"get", "post", "put", "patch", "delete", "websocket"}` (`scripts/ci/check_authz_endpoint_matrix.py:2383`), `ACCESS_MODES = {"authenticated", "conditional", "deprecated", "public"}` (`scripts/ci/check_authz_endpoint_matrix.py:2384`), and 8 valid actions plus 8 required personas (`scripts/ci/check_authz_endpoint_matrix.py:2385`, `scripts/ci/check_authz_endpoint_matrix.py:2386`), reporting `unclassified` vs `stale` routes (`scripts/ci/check_authz_endpoint_matrix.py:2554`).

`scripts/ci/execution_principal_matrix.json:3115` plus `scripts/ci/check_execution_principal_matrix.py:2672` requires 13 families (`scripts/ci/check_execution_principal_matrix.py:2705`) including `interactive_chat`, `v1_run`, `webhook`, `mcp_projects`, `a2a`, `voice`, `deployments`, `workflow_v2`/`workflow_hitl_v2`/`workflow_public_v2`, each with `actor`, `execution_principal`, `dependency_principal`, `tweaks`, `revoke`, `error_policy`, `exception`, `test_references` dimensions (`scripts/ci/check_execution_principal_matrix.py:2690`).

`scripts/ci/backend_test_metrics.py:1390` is a pytest plugin loaded with `-p scripts.ci.backend_test_metrics --ci-report-dir PATH` (`scripts/ci/backend_test_metrics.py:1393`), journaling `events.jsonl`/`collection.json`/`summary.json`/`durations.json` (`scripts/ci/backend_test_metrics.py:1515`, `scripts/ci/backend_test_metrics.py:1587`), enforcing `flaky` markers to use `reruns=1` plus a GitHub issue URL (`scripts/ci/backend_test_metrics.py:1495`), dumping stacks at `0.8 * timeout` before xdist kills workers (`scripts/ci/backend_test_metrics.py:1471`), and only publishing a reusable baseline on complete collection (`scripts/ci/backend_test_metrics.py:1588`).

`scripts/ci/check_release_inventory.py:2868` validates an installed tier against `--contract`/`--profile` (`scripts/ci/check_release_inventory.py:3067`), resolving `extends` plus `_add`/`_remove` inheritance (`scripts/ci/check_release_inventory.py:2898`), collecting `managed_distributions` for `lfx*`/`langflow*`/`torch` (`scripts/ci/check_release_inventory.py:2952`), entry points, `lfx_bundles` names (`scripts/ci/check_release_inventory.py:2958`), and isolated submodule import checks (`scripts/ci/check_release_inventory.py:2977`).

## Bundle, profile, and version automation

`scripts/ci/bundle_profiles.json:1884` defines the `enterprise-hardened` profile (PyPI-only, `>=3.10,<3.15`, app `langflow >=1.12.0,<1.13.0` from `pyproject.toml`, bundle API `lfx >=1.12.0.dev0,<1.13.0`) (`scripts/ci/bundle_profiles.json:1895`) with 14 `lfx-*` bundles; the resolved lock is `scripts/ci/bundle_profile_locks/enterprise-hardened.lock.json:1697` (`langflow==1.12.5`, `lfx==1.12.5`, digest `sha256:a64407eeef9db275`). `scripts/ci/base_extension.Dockerfile:1679` documents the downstream contract: extend the base image, install one bundle from `/tmp/bundles-dist`, return to `USER user` (`scripts/ci/base_extension.Dockerfile:1685`).

Version rewriters (all preserve extras/markers and fail when the literal is absent):

| Script | Job | Key behavior |
|---|---|---|
| `update_bundle_prerelease_dependencies.py` | lower bundle floors to RC manifest | rewrites first `>=...` to `>={bundle_version}`, keeps upper bounds/extras (`scripts/ci/update_bundle_prerelease_dependencies.py:7936`) |
| `update_lf_base_dependency.py` | pin `langflow-base==<v>` + `lfx==<dev>` | `update_base_dep` / `update_lfx_dep_in_base`, strips `v` prefix (`scripts/ci/update_lf_base_dependency.py:8052`, `scripts/ci/update_lf_base_dependency.py:8079`) |
| `update_lfx_pre_release_dependency.py` | widen base LFX range to `>=RC,<next.dev0` | `'"lfx{extras}>={version},<{upper_bound}{marker}"'` (`scripts/ci/update_lfx_pre_release_dependency.py:8153`) |
| `update_lfx_version.py` | nightly canonical `lfx` + `langflow-sdk==<dev>` + index restamp | no `lfx-nightly` rename (`scripts/ci/update_lfx_version.py:8188`) |
| `update_pyproject_version.py` / `update_pyproject_name.py` / `update_pyproject_combined.py` / `update_sdk_version.py` / `update_uv_dependency.py` | single-field pyproject/uv edits | covered via `scripts/ci/*` suite (`scripts/ci/update_pyproject_version.py:8351`, `scripts/ci/update_sdk_version.py:8517`, `scripts/ci/update_uv_dependency.py:8609`) |
| `update_starter_projects.py` | refresh starter flows | `scripts/ci/update_starter_projects.py:8561` |
| `sync_bundle_lfx_pin.py` | sync bundle `lfx` floor | `scripts/ci/sync_bundle_lfx_pin.py:4776` |

Nightly/pre-release taggers: `lfx_nightly_tag.py` (`scripts/ci/lfx_nightly_tag.py:3801`), `pypi_nightly_tag.py` (`scripts/ci/pypi_nightly_tag.py:4167`), `sdk_nightly_tag.py` (`scripts/ci/sdk_nightly_tag.py:4702`), `langflow_pre_release_tag.py` (`scripts/ci/langflow_pre_release_tag.py:3694`); wheel installer `install_release_wheels.py` (`scripts/ci/install_release_wheels.py:3373`); constraint rewriter `rewrite_langflow_base_constraint.sh` (`scripts/ci/rewrite_langflow_base_constraint.sh:4683`); Docker Hub tag fetcher `fetch_docker_hub_tags.sh` (`scripts/ci/fetch_docker_hub_tags.sh:3330`); frozen-dir baseline `frozen_component_dirs.txt` (`scripts/ci/frozen_component_dirs.txt:3373`) enforced additions-only by `check_components_frozen.py` (`scripts/ci/check_components_frozen.py:2577`), which requires `__init__.py` presence and ignores `__pycache__`/dotfiles (`scripts/ci/check_components_frozen.py:2612`).

## Lint guards for components and logs

`scripts/lint/check_component_env_writes.py:11461` bans writes to process-global `os.environ` (reads are fine) across `src/lfx/src/lfx/components`, `src/backend/base/langflow/components`, `src/bundles` (`scripts/lint/check_component_env_writes.py:11505`), flagging `os.environ[k]=v`, rebind, `del`, `update`/`setdefault`/`pop`/`clear`/`popitem`, `os.putenv`/`os.unsetenv`, `load_dotenv(...)` alias-aware (`scripts/lint/check_component_env_writes.py:11478`), with a tiny `ALLOWLIST` for the Dotenv component and `mem0_chat_memory.py` (`scripts/lint/check_component_env_writes.py:11515`). CLI: scan roots by default, `FILE...` or `--root` overrides, exit `0`/`1` (`scripts/lint/check_component_env_writes.py:11487`, `scripts/lint/check_component_env_writes.py:11661`).

`scripts/lint/check_logged_exception_text.py:11697` requires `logger.error("failed", exc_info=e)` instead of `logger.error(f"failed: {e}")` on the flow execution path (`src/lfx/src/lfx/base/agents`, `src/lfx/src/lfx/graph`, `src/lfx/src/lfx/components/models_and_agents`) (`scripts/lint/check_logged_exception_text.py:11721`, `scripts/lint/check_logged_exception_text.py:11772`), keying on `except ... as NAME` and accepting `type(e).__name__`, covering sync+async structlog methods including `aerror`/`aexception` (`scripts/lint/check_logged_exception_text.py:11736`, `scripts/lint/check_logged_exception_text.py:11779`), with only `exc_info` as the traceback channel (`scripts/lint/check_logged_exception_text.py:11800`).

## Migration, secret, and release helpers

`scripts/generate_migration.py:9635` emits Expand-Contract Alembic templates with `TEMPLATES = {"expand", "migrate", "contract"}` (`scripts/generate_migration.py:9650`): EXPAND adds nullable/indexed columns idempotently and is safe to roll back (`scripts/generate_migration.py:9651`); MIGRATE backfills with migrated/not-migrated stats (`scripts/generate_migration.py:9742`); CONTRACT enforces 30-day `MIN_MIGRATION_DAYS`, usage checks, and final backup before dropping (`scripts/generate_migration.py:9825`, `scripts/generate_migration.py:9848`).

Extension-migration checks: `check_bare_names.py` (`scripts/migrate/check_bare_names.py:11960`) maps `class FooComponent` to bundle folders with `_AMBIGUITY_THRESHOLD = 2` (`scripts/migrate/check_bare_names.py:12018`) and retires `VllmComponent`/`VllmEmbeddingsComponent` (`scripts/migrate/check_bare_names.py:12023`); `check_migration_append_only.py` (`scripts/migrate/check_migration_append_only.py:12480`); `check_bundle_api_changelog.py` (`scripts/migrate/check_bundle_api_changelog.py:12270`); `port_bundle.py` (`scripts/migrate/port_bundle.py:13316`); `consolidate_bundles.py` (`scripts/migrate/consolidate_bundles.py:13089`).

`scripts/migrate_secret_key.py:13638` rotates keys for `user.store_api_key`, `variable.value`, `folder.auth_settings` (`oauth_client_secret`, `api_key` via `SENSITIVE_AUTH_FIELDS`), and `sso_config.client_secret_encrypted` (`scripts/migrate_secret_key.py:13650`, `scripts/migrate_secret_key.py:13683`), using `MINIMUM_KEY_LENGTH = 32` (`scripts/migrate_secret_key.py:13682`), `LANGFLOW_CONFIG_DIR` or `user_cache_dir("langflow", "langflow")` (`scripts/migrate_secret_key.py:13697`), `0600` file perms (`scripts/migrate_secret_key.py:13710`), `--dry-run` / `--database-url` modes (`scripts/migrate_secret_key.py:13656`), and post-migration sampling verification (`scripts/migrate_secret_key.py:13873`).

`scripts/test_validator.py:14541` exercises good/bad EXPAND/CONTRACT, phase detection (`EXPAND`/`MIGRATE`/`CONTRACT`/`UNKNOWN`), and `rename_column`/`alter_column`/non-nullable mistakes (`scripts/test_validator.py:14564`, `scripts/test_validator.py:14631`, `scripts/test_validator.py:14670`, `scripts/test_validator.py:14699`); `scripts/test_with_database.py:14769` runs `command.upgrade(alembic_cfg, "head")` against temp SQLite (`scripts/test_with_database.py:14804`). `scripts/release-lfx.sh:13963` cuts LFX-only patches with `--dry-run` support and requires `src/lfx/pyproject.toml` (`scripts/release-lfx.sh:13996`, `scripts/release-lfx.sh:14033`).

## Deployment, local harnesses, and utilities

GCP (`scripts/gcp/GCP_DEPLOYMENT.md:9265`): `deploy_langflow_gcp.sh` creates `langflow-dev` (`debian-11`, `100GB`, `us-central1-a`, `n1-standard-4`) with VPC/subnet, `allow-tcp-7860`, IAP rules, and a startup script running `pip3 install langflow` + `langflow run --host 0.0.0.0 --port 7860` (`scripts/gcp/deploy_langflow_gcp.sh:9299`); spot variant adds `--preemptible` (`scripts/gcp/deploy_langflow_gcp_spot.sh:9378`, `scripts/gcp/deploy_langflow_gcp_spot.sh:9450`); tutorials run `gcloud config set project` + `bash ./deploy_langflow_gcp.sh` and serve TCP `7860` (`scripts/gcp/walkthroughtutorial.md:9456`).

Local/API harness `scripts/test-api-examples-local.sh:14251` defaults `HOST=127.0.0.1`, `PORT=7860`, `SUITES=curl,python,javascript`, `EXECUTE_MODE=true` (`scripts/test-api-examples-local.sh:14260`), forces `LANGFLOW_AUTO_LOGIN=true` + `LANGFLOW_DEVELOPER_API_ENABLED=true` (`scripts/test-api-examples-local.sh:14265`), waits on `/health_check` (`scripts/test-api-examples-local.sh:14335`), mints `local-docs-examples` API keys via `/api/v1/auto_login` → `/api/v1/api_key/` (`scripts/test-api-examples-local.sh:14350`), and bootstraps `PROJECT_ID`/`FOLDER_ID`/`FLOW_ID`/`JOB_ID` (`scripts/test-api-examples-local.sh:14418`).

Other utilities: `factory_restart_space.py` calls `hf_api.restart_space(space, factory_reboot=True)` with `--space`/`--token` (`scripts/factory_restart_space.py:9209`, `scripts/factory_restart_space.py:9231`, `scripts/factory_restart_space.py:9259`); `setup/check_env.sh` resolves `VIRTUAL_ENV`/`CONDA_DEFAULT_ENV`/`Pipfile`/`.pyenv` interpreters and range-checks `REQUIRED_VERSION` (`scripts/setup/check_env.sh:14199`); `setup/setup_env.sh` creates `.env` only when absent (`scripts/setup/setup_env.sh:14236`); Windows batch+PS pairs build/run or frontend-only (`scripts/windows/build_and_run.bat:14822`, `scripts/windows/build_and_run.ps1:14931`, `scripts/windows/build_frontend_only.bat:15040`, `scripts/windows/build_frontend_only.ps1:15121`); `gp/` holds GlobalProtect i18n/string tooling (`bake_note_keys.py` computes `template_notes.{flow_key}.{sha256[:8]}` in `scripts/gp/bake_note_keys.py:9925`, `extract_backend_strings.py` in `scripts/gp/extract_backend_strings.py:10266`, `gp_client.py`/`download.py`/`upload.py` plus `requirements.txt` and `tests/`) with `GP_USER_ID`/`GP_PASSWORD`/`GP_INSTANCE`/`GP_BUNDLE` config (`scripts/gp/.env.example:9907`).

**Truncated in chunk:** full bodies are not covered for `scripts/a11y/a11y_scan.py:540`, `scripts/ci/authz_endpoint_matrix.json:1387`, `scripts/ci/bundle_release_plan.py:2363`, `scripts/ci/manage_bundle_profiles.py:4164`, `scripts/ci/test_bundle_release_plan.py:5819`, `scripts/e2e_deployment_tests/watsonx_orchestrate/adapter.py:8907`, `scripts/e2e_deployment_tests/watsonx_orchestrate/api.py:9206`, `scripts/migrate/check_router_trust.py:13086`, `scripts/migrate/consolidate_bundles.py:13313`, `scripts/migrate/port_bundle.py:13635`, and `scripts/migrate_secret_key.py:13960` — claims above use only their visible portions.

**Covers:** `scripts/a11y/`, `scripts/build_component_index.py`, `scripts/check_changes_filter.py`, `scripts/check_deprecated_imports.py`, `scripts/ci/`, `scripts/e2e_deployment_tests/watsonx_orchestrate/` (truncated), `scripts/factory_restart_space.py`, `scripts/gcp/`, `scripts/generate_migration.py`, `scripts/gp/`, `scripts/lint/`, `scripts/migrate/` (partly truncated), `scripts/migrate_secret_key.py` (partly truncated), `scripts/release-lfx.sh`, `scripts/setup/`, `scripts/test-api-examples-local.sh`, `scripts/test_validator.py`, `scripts/test_with_database.py`, `scripts/windows/`
