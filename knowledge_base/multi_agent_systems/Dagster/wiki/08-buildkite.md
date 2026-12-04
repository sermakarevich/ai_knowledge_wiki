> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .buildkite
**In one sentence:** `.buildkite/` generates the Buildkite CI pipeline as YAML from Python step builders, with change-aware skipping so feature branches only run affected packages and suites.
## Key points
- `BuildkiteContext` carries `repo_path`, `env`, `config`, `changed_files`, and discovered `packages` and exposes branch/commit/pipeline accessors plus per-package change queries (`.buildkite/buildkite-shared/buildkite_shared/context.py:48`).
- Package change detection only inspects `[".py", ".cfg", ".toml", ".yaml", ".ipynb", ".yml", ".ini", ".jinja"]` files and treats `_tests/` paths as test-only so downstream dependents skip on test-only changes (`.buildkite/buildkite-shared/buildkite_shared/context.py:33`).
- On feature branches, unaffected package steps are skipped with reason `"Package unaffected by these changes"` unless `no_skip`, `force_run_fn`, package test changes, or dependency changes apply (`.buildkite/buildkite-shared/buildkite_shared/packages.py:421`).
- `PackageSpec.build_steps()` expands one package into the cross-product of `pytest_tox_factors` and resolved Python versions and wraps 2+ steps in a `GroupStep` (`.buildkite/buildkite-shared/buildkite_shared/packages.py:613`).
- `BuildkiteContext.apply_transforms()` applies `filter_steps`/`repeat_steps` only on feature branches and always runs `simplify_steps()` to unwrap single-step groups (`.buildkite/buildkite-shared/buildkite_shared/context.py:318`).
- `dump_pipeline_yaml()` asserts step keys are present and unique, then drops every step with a truthy `skip` field and scrubs dangling `depends_on` entries before YAML upload (`.buildkite/buildkite-shared/buildkite_shared/utils.py:1984`).
- The OSS entry points `dagster()` and `prerelease_package()` print the final pipeline YAML with `CI_NAME`/`CI_BRANCH` env and Slack notify routing (`.buildkite/dagster-buildkite/dagster_buildkite/cli.py:2652`).
---
## buildkite-shared/context — BuildkiteContext and BuildConfig
Central CI context: environment access, branch taxonomy, and file/package change detectors (`.buildkite/buildkite-shared/buildkite_shared/context.py:47`).

Verbatim excerpt (`.buildkite/buildkite-shared/buildkite_shared/context.py:48`):

```python
def __init__(
    self,
    repo_path: Path,
    env: Mapping[str, str],
    config: T_Config,
    changed_files: frozenset[Path],
    packages: dict[str, "PythonPackage"],
) -> None:
```

Exact parameter names: `repo_path`, `env`, `config`, `changed_files`, `packages` (`.buildkite/buildkite-shared/buildkite_shared/context.py:48`).

| Member | Behavior (`.buildkite/buildkite-shared/buildkite_shared/context.py`) |
|---|---|
| `BuildkiteContext.create(env, changed_files, packages)` | `repo_path = Path.cwd()`; `config = cls.extract_build_config(env)`; calls `_setup_git_repo` when `BUILDKITE` is set; falls back to `_discover_changed_files` and `discover_python_packages` (`:66`) |
| `get_env(var, default)` / `getx_env(var)` | Optional vs required env lookup (`:110`, `:113`) |
| `branch` / `message` / `commit_hash` / `pipeline_slug` | Required `BUILDKITE_BRANCH`, `BUILDKITE_MESSAGE`, `BUILDKITE_COMMIT` (short refs resolved via `git rev-parse`), `BUILDKITE_PIPELINE_SLUG` (`:117`, `:121`, `:125`, `:147`) |
| `is_release_branch` / `is_master_branch` / `is_feature_branch` | Branch taxonomy predicates (`:135`, `:139`, `:143`) |
| `is_triggered_job()` | True when `BUILDKITE_SOURCE == "trigger_job"` (`:150`) |
| `has_package_changes(name)` / `has_package_test_changes(name)` / `has_package_dependency_changes(name)` | Cached non-test, any-change, and transitive-dependency checks (`:187`, `:196`, `:205`) |
| `has_python_changes` / `has_javascript_changes` / `has_yaml_changes` / `has_helm_changes` / `has_docs_changes` | Suffix/path detectors for `.py`, `js_modules`, `.yml/.yaml`, `helm`, `docs` (`:243`, `:246`, `:250`, `:253`, `:256`) |
| `apply_transforms(steps)` | Feature-branch-only `filter_steps` on `config.step_filter` and `repeat_steps` on `config.repeat`, then `simplify_steps` (`:318`) |

Change-detection filetypes, verbatim (`.buildkite/buildkite-shared/buildkite_shared/context.py:33`):

```python
_PACKAGE_CHANGE_DETECTION_FILETYPES = [
    ".py",
    ".cfg",
    ".toml",
    ".yaml",
    ".ipynb",
    ".yml",
    ".ini",
    ".jinja",
]
```

`BuildConfig` commit-message directives are documented by its tests: `[STEP_FILTER=<substring>]`, `[REPEAT=<positive int>]`, `[NO_SKIP]`, `[REFRESH_DURATIONS]`, where message directives layer over `STEP_FILTER`/`REPEAT` env vars and unknown brackets like `[FW-1234]` or `[skip ci]` are ignored (`.buildkite/buildkite-shared/buildkite_shared_tests/test_context.py:2221`).

## buildkite-shared/packages — PackageSpec and skip logic
Maps directories to CI steps with OSS vs internal conventions (`.buildkite/buildkite-shared/buildkite_shared/packages.py:398`).

Verbatim excerpt (`.buildkite/buildkite-shared/buildkite_shared/packages.py:421`):

```python
def get_python_package_step_skip_reason(
    directory: str | Path,
    name: str | None = None,
    force_run_fn: Callable[[BuildkiteContext], bool] | None = None,
    skip_run_fn: Callable[[BuildkiteContext], str | None] | None = None,
    *,
    ctx: BuildkiteContext,
) -> str | None:
```

Exact parameter names: `directory`, `name`, `force_run_fn`, `skip_run_fn`, `ctx` (`.buildkite/buildkite-shared/buildkite_shared/packages.py:421`).

| Config | Value (`.buildkite/buildkite-shared/buildkite_shared/packages.py`) |
|---|---|
| `infer_package_type(directory)` | `"core"`, `"example"`, `"extension"`, `"infrastructure"`, or `"unknown"` (`:398`) |
| `_CORE_PACKAGES` | `python_modules/dagster`, `python_modules/dagit`, `python_modules/dagster-graphql`, `js_modules` (`:384`) |
| Package-type emojis | `core :dagster:`, `example :large_blue_diamond:`, `extension :electric_plug:`, `infrastructure :gear:`, `unknown :grey_question:` (`:376`) |
| `PackageSpec.image` | `"test"` → `.on_test_image(python_version)`; `"integration"` → `.on_integration_image()`; `"integration_slim"` → `.on_integration_slim_image()` (`:484`) |
| `PackageSpec.is_group` | `None` wraps in a group only when 2+ steps result; `True`/`False` forces it (`:488`) |
| Skip precedence | `no_skip` → run; `force_run_fn` → run; `skip_run_fn` → skip; non-feature branch → run; own test changes → run; dependency non-test changes → run; else `"Package unaffected by these changes"` (`:435`) |

Key `PackageSpec` fields with exact names: `directory`, `name`, `package_type`, `label_emojis`, `pytest_tox_factors`, `splits`, `tox_file`, `unsupported_python_versions`, `python_versions`, `timeout_in_minutes`, `resources`, `concurrency`, `concurrency_group`, `pytest_extra_cmds`, `pytest_step_dependencies`, `extra_install_commands`, `post_cd_extra_cmds`, `force_run_fn`, `skip_run_fn`, `skippable`, `run_pytest`, `image`, `with_docker`, `is_group`, `mutator`, `command_wrapper` (`.buildkite/buildkite-shared/buildkite_shared/packages.py:502`).

## buildkite-shared/python_version — AvailablePythonVersion
Pinned interpreter set used for the pytest matrix (`.buildkite/buildkite-shared/buildkite_shared/python_version.py:656`).

```python
class AvailablePythonVersion(Enum):
    V3_10 = "3.10"
    V3_11 = "3.11"
    V3_12 = "3.12"
    V3_13 = "3.13"
    V3_14 = "3.14"
```

| Member | Value (`.buildkite/buildkite-shared/buildkite_shared/python_version.py`) |
|---|---|
| `get_all()` | `[V3_10, V3_12, V3_14]` (`:665`) |
| `get_default()` / `get_cloud()` | `V3_12` (`:670`, `:674`) |
| `get_pytest_defaults(ctx)` | Release branch → all; else `test-py<ver>` markers or `test-all` in branch/message/`TEST_PYTHON_VERSIONS`, else default (`:684`) |
| `to_tox_factor(version)` | `"3.12"` → `"py312"` (`:714`) |
| `from_major_minor(major, minor)` | `V{major}_{minor}` key lookup (`:709`) |

## buildkite-shared/step_builders — command, group, block, input, trigger, wait, slug
Typed dicts plus fluent builders that emit Buildkite step YAML (`.buildkite/buildkite-shared/buildkite_shared/step_builders/step_builder.py:1338`).

`StepConfiguration` union, verbatim (`.buildkite/buildkite-shared/buildkite_shared/step_builders/step_builder.py:1338`):

```python
StepConfiguration: TypeAlias = (
    CommandStepConfiguration
    | GroupStepConfiguration
    | TriggerStepConfiguration
    | WaitStepConfiguration
    | BlockStepConfiguration
    | InputStepConfiguration
)
```

`TopLevelStepConfiguration = CommandStepConfiguration | GroupStepConfiguration` (`.buildkite/buildkite-shared/buildkite_shared/step_builders/step_builder.py:1347`); guards `is_command_step` (`"commands" in step`), `is_group_step` (`"group" and "steps"`), `is_wait_step`, `is_block_step`, `is_trigger_step` check their marker keys (`.buildkite/buildkite-shared/buildkite_shared/step_builders/step_builder.py:1350`).

| Builder | Key API (file:line) |
|---|---|
| `CommandStepBuilder(key, label_emojis, timeout_in_minutes=35, retry_automatically=True, plugins=None)` | `.run(*argc)`, `.resources(resources)`, `.with_docker()`, `.on_python_image(image)`, `.on_test_image(ver, image_version)`, `.on_integration_image()`, `.on_integration_slim_image()`, `.with_env`, `.with_secret`, `.with_timeout`, `.concurrency`, `.concurrency_group`, `.depends_on`, `.skip`, `.soft_fail`, `.allow_dependency_failure`, `.with_condition`, `.with_artifact_paths` (`.buildkite/buildkite-shared/buildkite_shared/step_builders/command_step_builder.py:907`) |
| `GroupStepBuilder(key, label_emojis, steps, skip)` | Emits `{key, group, label, steps}` (`.buildkite/buildkite-shared/buildkite_shared/step_builders/group_step_builder.py:1169`) |
| `BlockStepBuilder(key, label_emojis)` | `.with_prompt(prompt, fields)`, `.skip_if(reason)`, `.with_condition(condition)`, `.depends_on(deps)` (`.buildkite/buildkite-shared/buildkite_shared/step_builders/block_step_builder.py:769`) |
| `InputStepBuilder(key, fields, label_emojis)` | `.with_condition(condition)`, `.depends_on(deps)` (`.buildkite/buildkite-shared/buildkite_shared/step_builders/input_step_builder.py:1224`) |
| `TriggerStepBuilder(key, pipeline, label_emojis)` | `.with_build_params(build_params)`, `.with_condition`, `.depends_on`, `.with_async(async_step)`, `.soft_fail`, `.with_branches(branches)` (`.buildkite/buildkite-shared/buildkite_shared/step_builders/trigger_step_builder.py:1398`) |
| `WaitStepBuilder(key)` | `.depends_on(deps)`, `.continue_on_failure()` (`.buildkite/buildkite-shared/buildkite_shared/step_builders/wait_step_builder.py:1456`) |
| `slugify_label(label)` / `make_label(key, label_emojis)` | Strip `:emoji:` shortcodes, lowercase, collapse non-alphanumerics to `-`, raise on empty; join emojis in front of key (`.buildkite/buildkite-shared/buildkite_shared/step_builders/slug.py:1307`) |
| `KIND_TEST_RESOURCES` | `cpu 1500m`, `memory 2Gi`, `docker_memory 4Gi`, `docker_memory_limit 10Gi`, `docker_storage_size 20Gi`, `ephemeral_storage 30Gi` (`.buildkite/buildkite-shared/buildkite_shared/step_builders/resource_presets.py:1261`) |

Command-step defaults: `DEFAULT_TIMEOUT_IN_MIN = 35`, agents queue `kubernetes-eks`, automatic retries on agent-loss/checkout/docker/k8s/spot exit codes plus `RETRYABLE_INFRA_FAILURE_EXIT_CODE` (`.buildkite/buildkite-shared/buildkite_shared/step_builders/command_step_builder.py:818`); Docker dind sidecar is opt-in via `.with_docker()` with default requests `500m` CPU (`1000m` with docker) and `5Gi` ephemeral storage (`10Gi` with docker) (`.buildkite/buildkite-shared/buildkite_shared/step_builders/command_step_builder.py:973`).

## buildkite-shared/tox, transform, steps, utils
Factories and pipeline post-processing (`.buildkite/buildkite-shared/buildkite_shared/tox.py:1628`).

`ToxFactor` exact fields: `factor`, `splits=1`, `concurrency`, `concurrency_group`, `pytest_args`, `label_suffix`, `resources`, `soft_fail=False`, `image`, `use_durations=True` (`.buildkite/buildkite-shared/buildkite_shared/tox.py:1628`).

`build_tox_step` exact parameters: `directory`, `tox_env`, `key`, `label_emojis`, `timeout_in_minutes`, `tox_file`, `extra_commands_pre`, `extra_commands_post_cd`, `extra_commands_post`, `image`, `python_version`, `depends_on`, `skip_reason`, `pytest_args`, `concurrency`, `concurrency_group`, `resources`, `soft_fail`, `with_docker`, `section_header`, `command_wrapper`, `mutator` (`.buildkite/buildkite-shared/buildkite_shared/tox.py:1661`); it renders `tox -c <file> -vv -e <env> -- <pytest_args>` and runs `[pre..., cd <dir>, post_cd..., echo section_header, tox, post...]` (`.buildkite/buildkite-shared/buildkite_shared/tox.py:1702`).

| Helper | Behavior (file:line) |
|---|---|
| `filter_steps(steps, predicate)` | Keeps matching steps plus recursive `depends_on` closure; group passes if any substep passes and matched steps get `skip=None` (`.buildkite/buildkite-shared/buildkite_shared/transform.py:1791`) |
| `repeat_steps(steps, n)` | `n` deep copies labeled `<label> [i+1]` re-keyed `<key>-repeat-<i+1>`; dependency targets emitted once (`.buildkite/buildkite-shared/buildkite_shared/transform.py:1878`) |
| `simplify_steps(steps)` | Unwraps single-step groups to save Buildkite job slots under the 1000-job upload limit (`.buildkite/buildkite-shared/buildkite_shared/transform.py:1949`) |
| `transform_steps` / `prefix_commands` / `set_step_env_var` | Recursive in-place step mutation including grouped substeps (`.buildkite/buildkite-shared/buildkite_shared/steps.py:1481`) |
| `dump_pipeline_yaml` | Validates keys then YAML-dumps with all strings double-quoted via `QuotedStrDumper` (`.buildkite/buildkite-shared/buildkite_shared/utils.py:1984`) |
| `_drop_skipped_steps` | Drops truthy-`skip` steps/groups, logs each drop, scrubs `depends_on` refs to dropped keys (`.buildkite/buildkite-shared/buildkite_shared/utils.py:1990`) |
| `with_infra_retry(command, backoff_seconds=(5, 15))` | Shell retry loop exiting `200` so the builder auto-retries as a fresh job (`.buildkite/buildkite-shared/buildkite_shared/utils.py:2144`) |
| `oss_path(path)` | Prefixes `dagster-oss/` when the internal monorepo checkout is detected (`.buildkite/buildkite-shared/buildkite_shared/utils.py:2196`) |
| `get_step_skip(steps, name)` / `assert_valid_pipeline_yaml` | Key-exact then group/label suffix/word match for skip lookup; asserts `steps` list plus `env.CI_NAME`/`CI_BRANCH` (`.buildkite/buildkite-shared/buildkite_shared/test_utils.py:1584`) |

## dagster-buildkite — CLI, pipelines, steps
OSS pipeline assembly and entry points (`.buildkite/dagster-buildkite/dagster_buildkite/cli.py:2652`).

Verbatim excerpt (`.buildkite/dagster-buildkite/dagster_buildkite/cli.py:2652`):

```python
def dagster() -> None:
    ctx = BuildkiteContext.create()
    steps = ctx.apply_transforms(build_dagster_oss_main_steps(ctx))
    pipeline = _build_pipeline(steps)
    print(dump_pipeline_yaml(pipeline))  # noqa: T201
```

`_build_pipeline(steps, custom_slack_channel=None)` sets `env` to `CI_NAME=buildkite`, `CI_BUILD_NUMBER=$BUILDKITE_BUILD_NUMBER`, `CI_BUILD_URL`, `CI_BRANCH`, `CI_PULL_REQUEST` and notifies per-author Slack channels plus optional nightly channel (`.buildkite/dagster-buildkite/dagster_buildkite/cli.py:2677`); console scripts are `dagster-buildkite = dagster_buildkite.cli:dagster` and `dagster-buildkite-prerelease-package = dagster_buildkite.cli:prerelease_package` (`.buildkite/dagster-buildkite/pyproject.toml:4628`).

| Pipeline / step module | Steps built (file:line) |
|---|---|
| `build_dagster_oss_main_steps(ctx)` | `build_repo_wide_steps` + `build_docs_steps` + `build_dagster_ui_components_steps` + `build_dagster_ui_core_steps` + `build_dagster_steps` (`.buildkite/dagster-buildkite/dagster_buildkite/pipelines/dagster_oss_main.py:2768`) |
| `build_prerelease_package_steps(ctx)` | `BlockStepBuilder("choose-package")` with `package-to-release-path` select and `version-to-release` text, then `CommandStepBuilder("build-and-publish-package")` running `uv pip install --system build` and `sh ./scripts/build_and_publish.sh` (`.buildkite/dagster-buildkite/dagster_buildkite/pipelines/prerelease_package.py:2795`) |
| `build_repo_wide_steps` | `ruff` (`just check_ruff`), `prettier` (`just check_prettier`), `ty` (`just ty`, 2000m/8Gi/15Gi) (`.buildkite/dagster-buildkite/dagster_buildkite/steps/dagster.py:2886`) |
| `build_dagster_steps` | Library + example packages, helm, `mysql-schema` (`scripts/check_schemas.py`), `graphql-python-client-backcompat` (`dagster-graphql-client query check`), test-project image group, k8s-test-infra, azure live suite (`.buildkite/dagster-buildkite/dagster_buildkite/steps/dagster.py:2896`) |
| `build_test_project_and_dependents_group` | Flattens image-build plus backcompat/celery-k8s/k8s/daemon leaves into one `:docker:` group (`.buildkite/dagster-buildkite/dagster_buildkite/steps/dagster.py:2923`) |
| `steps/docs.py` | `docs` group: `build-docs` (`yarn install/test/lint-check/build-api-docs/build`), `yarn-format-check`, `docstring-validation-<py>` (`automation.dagster_docs.main check docstrings --all`) (`.buildkite/dagster-buildkite/dagster_buildkite/steps/docs.py:3222`) |
| `steps/helm.py` | `helm` group: `dagster-json-schema` (`dagster-helm schema apply` + `git diff --exit-code`), `dagster-helm-chart` (`helm lint --with-subcharts --strict`), `dagster-dependency-build`, plus schema tox tests (`.buildkite/dagster-buildkite/dagster_buildkite/steps/helm.py:3280`) |
| `steps/integration.py` | `backcompat` (`user-code-latest/earliest-release`), `celery-k8s` (`-default`, `-markredis`), `daemon`, `k8s` (`-default`/`-subchart` splits, monitoring factors), azure live suite gated on `dagster-azure` paths (`.buildkite/dagster-buildkite/dagster_buildkite/steps/integration.py:3416`) |
| `steps/test_project.py` | `test-project-image` group builds `test-project-<py>` images per `AvailablePythonVersion.get_all()`; `test_project_depends_fn` registers needed versions; gate/prepull helpers forward `CI_DISABLE_INTEGRATION_TESTS` (`.buildkite/dagster-buildkite/dagster_buildkite/steps/test_project.py:4014`) |
| `steps/tox.py` `build_tox_step(root_dir, tox_env, ...)` | Derives key via `slugify_label`, tox Python version from `py<NN>` factor, section header via `make_buildkite_section_header`, delegates to shared builder with `with_docker=True` (`.buildkite/dagster-buildkite/dagster_buildkite/steps/tox.py:4145`) |
| `steps/dagster_ui.py` | `dagster-ui-components` (`js_modules/ui-components` tox) and `dagster-ui-core` (`js_modules` tox) with JS/graphql change gates (`.buildkite/dagster-buildkite/dagster_buildkite/steps/dagster_ui.py:3100`) |
| `dagster_buildkite/utils.py` | `wait_for_mysql_container`, `pull_image_with_retries`, `make_buildkite_section_header`, `library_version_from_core_version`, `get_commit` (`.buildkite/dagster-buildkite/dagster_buildkite/utils.py:4228`) |

Pipeline tests pin `BUILDKITE_BRANCH=test-feature-branch`, `BUILDKITE_SOURCE=webhook`, and assert valid YAML plus skip/run transitions for empty, per-package, docs, helm, ty, prettier, UI, schema, and docstring steps (`.buildkite/dagster-buildkite/dagster_buildkite_tests/helpers.py:4300`).

## hooks and packaging
Agent lifecycle hooks and Python packaging (`.buildkite/hooks/pre-command:4690`).

```sh
export AWS_ACCOUNT_ID=968703565975
export UV_EXCLUDE_NEWER=48h
export TOX_OVERRIDE='testenv.passenv+=UV_*'
```

| File | Claim |
|---|---|
| `.buildkite/hooks/pre-command:4693` | Exports `COMMAND_START_TIME`, `STEP_SPAN_ID` (from `BUILDKITE_LABEL`), `AWS_ACCOUNT_ID=968703565975`, `UV_EXCLUDE_NEWER=48h`, `TOX_OVERRIDE='testenv.passenv+=UV_*'` |
| `.buildkite/hooks/post-command:4682` | If `buildevents` exists, emits `buildevents step $BUILDKITE_BUILD_ID $STEP_SPAN_ID $COMMAND_START_TIME $BUILDKITE_LABEL` |
| `.buildkite/buildkite-shared/pyproject.toml:2568` | Package `buildkite-shared 0.0.1`, `requires-python >=3.10,<3.15`, deps `dagster-shared`, `packaging`, `typing_extensions>=4.10` |
| `.buildkite/dagster-buildkite/pyproject.toml:4613` | Package `dagster-buildkite 0.0.1`, deps `buildkite-shared`, `dagster-shared`, `PyYAML`, `tomli`, `packaging>=20.9`, `requests`, `typing_extensions>=4.2`, `pathspec`, `pytest` |
| `.buildkite/buildkite-shared/tox.ini:2599` / `.buildkite/dagster-buildkite/tox.ini:4650` | `tox-uv>=1.16`, `envlist = py312`, `skipsdist = True`, `pytest -vv --durations 10` over `./buildkite_shared_tests` / `./dagster_buildkite_tests` |

Truncated in the source chunk (contents above those cut points only; do not infer the remainder): `.buildkite/buildkite-shared/buildkite_shared/context.py`, `.buildkite/buildkite-shared/buildkite_shared/packages.py`, `.buildkite/buildkite-shared/buildkite_shared/step_builders/command_step_builder.py`, `.buildkite/dagster-buildkite/dagster_buildkite/steps/packages.py`.

**Covers:** `.buildkite/buildkite-shared/buildkite_shared/context.py`, `packages.py`, `python_version.py`, `step_builders/block_step_builder.py`, `step_builders/command_step_builder.py`, `step_builders/group_step_builder.py`, `step_builders/input_step_builder.py`, `step_builders/resource_presets.py`, `step_builders/slug.py`, `step_builders/step_builder.py`, `step_builders/trigger_step_builder.py`, `step_builders/wait_step_builder.py`, `steps.py`, `test_utils.py`, `tox.py`, `transform.py`, `utils.py`, `buildkite_shared_tests/`, `pyproject.toml`, `tox.ini`, `.buildkite/dagster-buildkite/dagster_buildkite/cli.py`, `defines.py`, `pipelines/dagster_oss_main.py`, `pipelines/prerelease_package.py`, `steps/dagster.py`, `steps/dagster_ui.py`, `steps/docs.py`, `steps/helm.py`, `steps/integration.py`, `steps/packages.py`, `steps/test_project.py`, `steps/tox.py`, `utils.py`, `dagster_buildkite_tests/helpers.py`, `dagster_buildkite_tests/test_pipelines/`, `pyproject.toml`, `tox.ini`, `.buildkite/hooks/post-command`, `.buildkite/hooks/pre-command`
