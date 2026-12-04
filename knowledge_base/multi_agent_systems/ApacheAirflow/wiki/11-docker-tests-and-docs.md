[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docker-tests-and-docs
**In one sentence:** This component verifies built Airflow Docker images (dependency conflicts, providers, entrypoints, compose quick-start, and example Dockerfiles) and documents how Airflow's versioned docs are published to S3/CloudFront via the `apache-airflow` and `airflow-site` repos.
## Key points
- `docker-tests` is packaged as `apache-airflow-docker-tests` (`docker-tests/pyproject.toml:80`) with `requires-python = ">=3.11,!=3.15"` (`docker-tests/pyproject.toml:85`) and a single runtime dependency on `apache-airflow-devel-common` (`docker-tests/pyproject.toml:94-96`).
- A shared pytest fixture `default_docker_image` resolves `DOCKER_IMAGE` env var or `DEFAULT_DOCKER_IMAGE` (`docker-tests/tests/docker_tests/conftest.py:231-233`), where the default is `ghcr.io/apache/airflow/main/prod/python3.11:latest` built from `DEFAULT_PYTHON_MAJOR_MINOR_VERSION = "3.11"` (`docker-tests/tests/docker_tests/constants.py:262-264`).
- `run_cmd_in_docker(cmd, image, entrypoint, envs, remove, **kwargs)` defaults `cmd`/`envs` to `[]`/`{}` and injects `COLUMNS=180` into every `docker.run` call (`docker-tests/tests/docker_tests/docker_utils.py:295-312`); thin wrappers force `/bin/bash -c`, `PYTHONDONTWRITEBYTECODE=true`, and `airflow` entrypoints (`docker-tests/tests/docker_tests/docker_utils.py:315-328`).
- Prod-image tests assert bare/`airflow` invocation exits with `return_code == 2`, while `airflow version` contains `3.`, `python --version` contains `Python 3.`, and `bash --version` contains `GNU bash,` (`docker-tests/tests/docker_tests/test_prod_image.py:813-839`).
- Provider coverage is computed from `airflow-core/pyproject.toml` (slim) and `prod_image_installed_providers.txt` (regular), minus per-`provider.yaml` `excluded-python-versions`, then compared exactly against `airflow providers list --output json` (`docker-tests/tests/docker_tests/test_prod_image.py:760-872`).
- The compose quick-start test copies `airflow-core/docs/howto/docker-compose/docker-compose.yaml` to a temp dir, creates `dags/logs/plugins/config`, writes `AIRFLOW_UID`, runs `compose.up(detach=True, wait=True)`, checks `monitor/health → metadatabase.status == "healthy"`, triggers `example_simplest_dag`, and asserts `success` (`docker-tests/tests/docker_tests/test_docker_compose_quick_start.py:492-545`).
- Docs live in split locations (`airflow-core/docs`, `providers/**/docs`, `chart/docs`, `task-sdk/docs`, `airflow-ctl/docs`, `docker-stack-docs`, `providers-summary-docs`) and publish via `publish-docs-to-s3.yml` to `s3://live-docs-airflow-apache-org/docs/` or `s3://staging-docs-airflow-apache-org/docs/` behind CloudFront `d7fnmbhf26p21` / `d3a2du7x0n8ydr`, with site rebuilds in `airflow-site` (`docs/README.md:1050-1095`).
---
## docker-tests packaging and lint config
Packaging (`docker-tests/pyproject.toml:68-131`):

```toml
[build-system]
requires = ["hatchling==1.32.4", "packaging==26.3", "pathspec==1.1.1", "pluggy==1.6.0", "tomlkit==0.15.1", "trove-classifiers==2026.9.21.13"]
build-backend = "hatchling.build"
[project]
name = "apache-airflow-docker-tests"
description = "Docker tests for Apache Airflow"
requires-python = ">=3.11,!=3.15"
version = "0.0.1"
dependencies = ["apache-airflow-devel-common"]
```

pytest/hatch config (`docker-tests/pyproject.toml:98-125`):

| Setting | Value |
|---|---|
| `addopts` | `-rasl --verbosity=2 -p no:flaky -p no:nose -p no:legacypath` |
| `log_level` | `INFO` |
| `filterwarnings` | `error::pytest.PytestCollectionWarning` |
| `python_files` | `*.py` |
| `tmp_path_retention_count` / `tmp_path_retention_policy` | `"2"` / `"failed"` (keep temp dirs for 2 recent failed runs only) |
| `[tool.hatch.build.targets.sdist] exclude` | `["*"]` |
| `[tool.hatch.build.targets.wheel] bypass-selection` | `true` |

Pre-commit (`docker-tests/.pre-commit-config.yaml:32-46`):

```yaml
default_stages: [pre-commit, pre-push]
repos:
  - repo: local
    hooks:
      - id: mypy-docker-tests
        entry: ../scripts/ci/prek/run_mypy_full_dist_local_venv_or_breeze_in_ci.py docker-tests
        pass_filenames: false
        files: ^.*\.py$
```

`.gitignore` contains only `*.iml` (`docker-tests/.gitignore:9`).

## Test helper modules
`constants.py` (`docker-tests/tests/docker_tests/constants.py:260-264`):

```python
AIRFLOW_ROOT_PATH = Path(__file__).resolve().parents[3]
DEFAULT_PYTHON_MAJOR_MINOR_VERSION = "3.11"
DEFAULT_DOCKER_IMAGE = f"ghcr.io/apache/airflow/main/prod/python{DEFAULT_PYTHON_MAJOR_MINOR_VERSION}:latest"
DOCKER_IMAGE = os.environ.get("DOCKER_IMAGE") or DEFAULT_DOCKER_IMAGE
```

`conftest.py` (`docker-tests/tests/docker_tests/conftest.py:231-233`):

```python
@pytest.fixture
def default_docker_image() -> str:
    return os.environ.get("DOCKER_IMAGE") or DEFAULT_DOCKER_IMAGE
```

`command_utils.py` (`docker-tests/tests/docker_tests/command_utils.py:179-199`):

```python
def run_command(
    cmd: list[str], *, print_output_on_error: bool = True, return_output: bool = False, check=True, **kwargs
) -> str | bool:
    print(f"Running command: {' '.join(shlex.quote(c) for c in cmd)}")
    try:
        if return_output:
            return subprocess.check_output(cmd, **kwargs).decode()
        try:
            result = subprocess.run(cmd, check=check, **kwargs)
            return result.returncode == 0
        except FileNotFoundError:
            if check:
                raise
            return False
    except subprocess.CalledProcessError as ex:
        if print_output_on_error:
            print("========================= OUTPUT start ============================")
            print(ex.stderr)
            print(ex.stdout)
            print("========================= OUTPUT end ============================")
        raise
```

`docker_utils.py` (`docker-tests/tests/docker_tests/docker_utils.py:295-328`):

```python
def run_cmd_in_docker(cmd=None, image=None, entrypoint=None, envs=None, remove=True, **kwargs):
    cmd = cmd or []
    envs = envs or {}
    return docker.run(
        image=image or os.environ.get("DOCKER_IMAGE") or DEFAULT_DOCKER_IMAGE,
        entrypoint=entrypoint, command=cmd, remove=remove,
        envs={"COLUMNS": "180", **envs}, **kwargs)

def run_bash_in_docker(bash_script: str, **kwargs):
    kwargs.pop("entrypoint", None)
    return run_cmd_in_docker(cmd=["-c", bash_script], entrypoint="/bin/bash", **kwargs)

def run_python_in_docker(python_script, **kwargs):
    kwargs.pop("entrypoint", None)
    envs = {"PYTHONDONTWRITEBYTECODE": "true", **kwargs.pop("envs", {})}
    return run_cmd_in_docker(cmd=["python", "-c", python_script], envs=envs, **kwargs)

def run_airflow_cmd_in_docker(cmd=None, **kwargs):
    kwargs.pop("entrypoint", None)
    return run_cmd_in_docker(cmd=["airflow", *(cmd or [])], **kwargs)
```

On `pip check` failure, `display_dependency_conflict_message()` prints remediation: rebuild CI then PROD images locally with `breeze ci-image build --upgrade-to-newer-dependencies --python 3.11` and `breeze ci-image build --production-image --upgrade-to-newer-dependencies --python 3.11` (`docker-tests/tests/docker_tests/docker_utils.py:331-365`).

## CI and prod image tests
`test_ci_image.py` (`docker-tests/tests/docker_tests/test_ci_image.py:394-407`):

```python
def test_pip_dependencies_conflict(default_docker_image):
    try:
        run_bash_in_docker("pip check", image=default_docker_image)
    except DockerException:
        display_dependency_conflict_message()
        raise

def test_providers_present():
    try:
        run_bash_in_docker("airflow providers list")
    except DockerException:
        display_dependency_conflict_message()
        raise
```

`test_prod_image.py` entrypoint checks (`docker-tests/tests/docker_tests/test_prod_image.py:813-839`): `TestCommands.test_without_command` and `test_airflow_command` expect `DockerException` with `return_code == 2`; `test_airflow_version` asserts `"3." in output`; `test_python_version` asserts `"Python 3."`; `test_bash_version` asserts `"GNU bash,"`.

Provider-set construction (`docker-tests/tests/docker_tests/test_prod_image.py:760-777`):

```python
PROD_IMAGE_PROVIDERS_FILE_PATH = AIRFLOW_ROOT_PATH / "prod_image_installed_providers.txt"
AIRFLOW_CORE_PYPROJECT_TOML = AIRFLOW_ROOT_PATH / "airflow-core" / "pyproject.toml"
# SLIM_IMAGE_PROVIDERS: deps in airflow-core pyproject starting with "apache-airflow-providers", split on ">="
# REGULAR_IMAGE_PROVIDERS: every non-# line of prod_image_installed_providers.txt, "." -> "-"
testing_slim_image = os.environ.get("TEST_SLIM_IMAGE", str(False)).lower() in ("true", "1", "yes")
```

Python-version exclusions (`docker-tests/tests/docker_tests/test_prod_image.py:780-810`): `_get_provider_python_exclusions()` reads each `providers/<id>/provider.yaml` key `excluded-python-versions`; `_get_python_minor_version(image)` parses `python --version` to `3.x`; `_get_excluded_provider_ids(minor)` returns matching IDs; import tests skip excluded providers and filter `airflow.providers.<id>` from the `providers` case (`docker-tests/tests/docker_tests/test_prod_image.py:953-965`).

| `TestPythonPackages` / `TestExecuteAsRoot` check | Exact assertion |
|---|---|
| `test_required_providers_are_installed` | `packages_to_install == packages_installed` from `airflow providers list --output json` with `AIRFLOW__LOGGING__LOGGING_LEVEL=ERROR` (`docker-tests/tests/docker_tests/test_prod_image.py:843-872`) |
| `test_check_dependencies_imports` | `run_python_in_docker(f"import {','.join(import_names)}")` over `REGULAR_PACKAGE_IMPORTS` (amazon/boto3, celery, cncf.kubernetes, google, mysql, postgres, etc.) or `SLIM_PACKAGE_IMPORTS` (`docker-tests/tests/docker_tests/test_prod_image.py:881-965`) |
| `test_there_is_no_opt_airflow_airflow_folder` | `find /opt/airflow/airflow/ 2>/dev/null \| wc -l` output `== "0"` (`docker-tests/tests/docker_tests/test_prod_image.py:967-971`) |
| `test_execute_airflow_as_root` | `run_cmd_in_docker(cmd=["airflow","info"], user=0, envs={"PYTHONDONTWRITEBYTECODE":"true"})` (`docker-tests/tests/docker_tests/test_prod_image.py:974-981`) |
| `test_run_custom_python_packages_as_root` | mount `tmp_path→/custom/mount` with `PYTHONPATH=/custom/mount`, `python -c "import awesome"` outputs `Awesome` (`docker-tests/tests/docker_tests/test_prod_image.py:983-994`) |

## Docker-compose quick-start and example-Dockerfile tests
Env/config (`docker-tests/tests/docker_tests/test_docker_compose_quick_start.py:450-454`): `DOCKER_COMPOSE_HOST_PORT = os.environ.get("HOST_PORT", "localhost:8080")`, `_AIRFLOW_WWW_USER_USERNAME/_PASSWORD` default `airflow/airflow`, `DAG_ID = "example_simplest_dag"`, `DAG_RUN_ID = "test_dag_run_id"`. API helper (`docker-tests/tests/docker_tests/test_docker_compose_quick_start.py:457-470`):

```python
def api_request(method: str, path: str, base_url: str = f"http://{DOCKER_COMPOSE_HOST_PORT}/api/v2", **kwargs) -> dict:
    access_token = generate_access_token(AIRFLOW_WWW_USER_USERNAME, AIRFLOW_WWW_USER_PASSWORD, DOCKER_COMPOSE_HOST_PORT)
    response = requests.request(method=method, url=f"{base_url}/{path}",
        headers={"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"}, **kwargs)
    response.raise_for_status()
    return response.json()
```

`wait_for_terminal_dag_state` polls `GET dags/{id}/dagRuns/{run}` up to 400×1s until `success`/`failed` (`docker-tests/tests/docker_tests/test_docker_compose_quick_start.py:473-483`). `test_trigger_dag_and_wait_for_result` (`docker-tests/tests/docker_tests/test_docker_compose_quick_start.py:486-559`): sets `AIRFLOW_IMAGE_NAME`, uses `DockerClient(compose_project_name="breeze-quick-start", compose_project_directory=tmp_dir).compose`, runs `compose.down(...)` → `compose.up(detach=True, wait=True, ...)` → `compose.execute(service="airflow-dag-processor", command=["airflow","dags","reserialize"])` → asserts health `healthy` → `PATCH dags/{DAG_ID} {"is_paused": False}` → `POST dagRuns {"dag_run_id": DAG_RUN_ID, "logical_date": "2020-06-11T18:00:00+00:00"}` → asserts final `success`; honors `SKIP_DOCKER_COMPOSE_DELETION` and `INCLUDE_SUCCESS_OUTPUTS`. `test_airflow_uid_default_in_chown` renders `compose.config(return_json=True)` and asserts `chown -R "50000:0" /opt/airflow/` and `chown -v -R "50000:0" /opt/airflow/{logs,dags,plugins,config}` are present and `:0`-only variants absent (`docker-tests/tests/docker_tests/test_docker_compose_quick_start.py:571-595`).

Example builds (`docker-tests/tests/docker_tests/test_examples_of_prod_image_building.py:659-718`): `DOCKER_EXAMPLES_DIR = AIRFLOW_ROOT_PATH / "docker-stack-docs" / "docker-examples"`; `QUARANTINED_DOCKER_EXAMPLES` is empty; `get_latest_airflow_image()` GETs `https://pypi.org/pypi/apache-airflow/json` for `info.version` → `apache/airflow:<ver>`; `test_shell_script_example` (skipped when `CI=true`) runs `bash <script>` for every `**/*.sh`; `test_dockerfile_example` rewrites `FROM apache/airflow:.*` to `FROM <TEST_IMAGE|latest>` via `re.sub`, `docker.build(context_path=..., tags=image_name, file=test_image_file, load=True)`, then `docker.image.remove(image_name, force=True)`.

## Docs publishing architecture (`docs/`)
Split locations (`docs/README.md:1050-1060`): `airflow-core/docs`, `providers/**/docs`, `chart/docs`, `task-sdk/docs`, `airflow-ctl/docs`, `dev/mypy/docs`, plus overview docs `docker-stack-docs` and `providers-summary-docs`. Repos (`docs/README.md:1068-1079`): `apache-airflow` (code + doc sources, publishes to S3), `airflow-site` (theme/navigation, publishes to ASF servers as `airflow.apache.org`), `airflow-site-archive` (generated html/css/js/images only, synced from S3 for bulk history fixes). Buckets/URLs (`docs/README.md:1081-1095`):

| Purpose | Bucket / URL |
|---|---|
| Live docs | `s3://live-docs-airflow-apache-org/docs/` → `https://airflow.apache.org/docs/` |
| Staging docs | `s3://staging-docs-airflow-apache-org/docs/` → `https://airflow.staged.apache.org/docs/` |
| Live CloudFront | `https://d7fnmbhf26p21.cloudfront.net` |
| Staging CloudFront | `https://d3a2du7x0n8ydr.cloudfront.net` |

Workflows (`docs/README.md:1127-1203`): release manager runs `Publish Docs to S3` with tag + package list (`apache-airflow docker-stack task-sdk apache-airflow-ctl apache-airflow-mypy`, `helm-chart`, or provider IDs/`all providers`); `auto` destination picks staging for pre-release tags and live for release tags; then runs `Build docs` in `airflow-site` (`main` for live → `publish` branch, `staging` for staging → `publish-staging` branch) to refresh dropdowns/stable links; staging output gets a watermark; Fastly TTL is 3600s. Truncated in chunk: `docs/README.md` cut at chunk line 1208 (`... (truncated, 7400 more characters)`), so manual-publish/fix-history sections beyond that line are not covered here.

## Docs diagram generator and small docs files
`docs/images/documentation_architecture.py` (`docs/images/documentation_architecture.py:1243-1357`) imports `Cluster, Diagram, Edge` from `diagrams`, `CloudFront`/`S3` from `diagrams.aws`, `Custom` from `diagrams.custom`, `User, Users` from `diagrams.onprem.client`; defines `MY_DIR/MY_FILENAME`, logo paths `logos/github.png|fastly.png|asf_logo_wide.png`, and `generate_documentation_architecture_diagram()` which renders `Diagram(direction="LR", filename=MY_FILENAME)` with clusters `Airflow GitHub repos` and `Live Docs` and labeled edges (`Publish package docs`, `Publish site (manual) Merge PR`, `Pull Theme (auto)`, `Proxy docs from S3`, `Archive docs (auto)`, `Fix docs (manual)`, `Exposed to Fastly`, `Served to users`).

Small files: `docs/apache-airflow/img/airflow_erd.sha256` holds `edc764948af2d410b280f87968f29f4f777420c1f7bb39ffcf3f4cd84d10724d` (`docs/apache-airflow/img/airflow_erd.sha256:1215`); `docs/images/documentation_architecture.md5sum` holds `0a558da8b9adba9e2b8a596b8bd76d4c` (`docs/images/documentation_architecture.md5sum:1221`); `docs/start_doc_server.sh` sets `AIRFLOW_DIR` to repo root, `DOC_BUILD_PATH=generated/_build`, and serves it with `python3 -m http.server 8000` (`docs/start_doc_server.sh:2742-2749`); `docs/spelling_wordlist.txt` is a 2012-line spelling allowlist starting at `aarch` (`docs/spelling_wordlist.txt:1362-1363`) — truncated in chunk at line 2719 (`... (truncated, 5927 more characters)`), so entries past that point are not covered here.

**Covers:** `docker-tests/.gitignore`, `docker-tests/.pre-commit-config.yaml`, `docker-tests/pyproject.toml`, `docker-tests/tests/docker_tests/__init__.py`, `docker-tests/tests/docker_tests/command_utils.py`, `docker-tests/tests/docker_tests/conftest.py`, `docker-tests/tests/docker_tests/constants.py`, `docker-tests/tests/docker_tests/docker_utils.py`, `docker-tests/tests/docker_tests/test_ci_image.py`, `docker-tests/tests/docker_tests/test_docker_compose_quick_start.py`, `docker-tests/tests/docker_tests/test_examples_of_prod_image_building.py`, `docker-tests/tests/docker_tests/test_prod_image.py`, `docs/README.md` (truncated), `docs/apache-airflow/img/airflow_erd.sha256`, `docs/images/documentation_architecture.md5sum`, `docs/images/documentation_architecture.py`, `docs/spelling_wordlist.txt` (truncated), `docs/start_doc_server.sh`
