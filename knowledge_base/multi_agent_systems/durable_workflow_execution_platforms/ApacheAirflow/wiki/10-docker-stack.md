[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docker Context Files and Docker Stack Docs
**In one sentence:** This component provides the `docker-context-files/` staging folder consumed by the Production Dockerfile build plus the complete `docker-stack-docs/` Sphinx documentation, example Dockerfiles, build scripts, and image recipes for building, extending, and running Airflow reference container images.
## Key points
- `docker-context-files/` is part of the Docker build context while most other Airflow folders are excluded to keep the context small, and the Production Dockerfile copies it to `/docker-context-files` inside the build image for constraints and wheels (docker-context-files/.README.md:28-37).
- Constraints and wheel packages staged in `docker-context-files/` are consumed via `--airflow-constraints-location /docker-context-files/constraints.txt` and `--install-distributions-from-context`, and the folder contents are `.gitignored` for local-only builds (docker-context-files/.README.md:32-40).
- The reference images come in `regular` (common extras/providers, try-things-out) and `slim` (core Airflow only, ~half size, user adds extras/providers via Building the image) flavors with `latest`, versioned, and `-pythonX.Y` tags (docker-stack-docs/README.md:88-105).
- Image customization is controlled by `--build-arg` reference including `AIRFLOW_VERSION`, `AIRFLOW_PYTHON_VERSION="3.13.15"`, `AIRFLOW_EXTRAS`/`ADDITIONAL_AIRFLOW_EXTRAS`, `AIRFLOW_HOME="/opt/airflow"`, `AIRFLOW_UID="50000"`, and `AIRFLOW_CONSTRAINTS`/`AIRFLOW_CONSTRAINTS_REFERENCE` (docker-stack-docs/build-arg-ref.rst:173-220).
- Extending (`FROM apache/airflow:...`, basic knowledge, fast) versus customizing (full Dockerfile build, optimized size ~874MB vs 1.1GB, custom sources, air-gapped) is the central build-model choice, and the two can be combined (docker-stack-docs/build.rst:445-482).
- The image entrypoint waits on DB (`airflow db check` / `select 1 as is_alive;`) and Celery broker ports, supports arbitrary UID with GID `0` (OpenShift-compatible) via `umask 0002` and group-writable dirs, and dispatches `bash`/`python`/`airflow`/bare-args commands (docker-stack-docs/entrypoint.rst:2119-2258).
- `docker-stack-docs/conf.py` configures the `docker-stack` Sphinx package (`PACKAGE_NAME="docker-stack"`, `sphinx_airflow_theme`, `exampleinclude_sourceroot`, `redirects.txt`, spelling/graphviz options) and `pyproject.toml` defines the `apache-airflow-docker-stack` package depending on `apache-airflow-core` and `apache-airflow-devel-common` (docker-stack-docs/conf.py:797-963; docker-stack-docs/pyproject.toml:2581-2611).
---
## docker-context-files — build-context staging folder
A one-file module (`docker-context-files/.README.md`, 33 lines, chunk:6-41):

```text
This folder is part of the Docker context.

Most of other folders in Airflow are not part of the context in order to make the context smaller.

The Production [Dockerfile](../Dockerfile) image copies the [docker-context-files](.) folder to the
image context for the build segment, so content of the folder is available in the `/docker-context-files`
folder inside the build image. You can store constraint files and wheel
packages there that you want to install as PYPI packages and refer to those packages using
`--airflow-constraints-location /docker-context-files/constraints.txt` flag for
constraints or by using `--install-distributions-from-context` flag.

By default, the content of this folder is .gitignored so that any binaries and files you put here are only
used for local builds and not committed to the repository.
```

**Covers:** `docker-context-files/`

## docker-stack-docs — reference image identity and tags
`docker-stack-docs/README.md` (85 lines, chunk:52-139) and `docker-stack-docs/index.rst` (249 lines, chunk:2349-2546) define the published `apache/airflow` DockerHub reference images for every supported Python version:

```text
* `apache/airflow:latest` - the latest released Airflow image with default Python version (3.12 currently)
* `apache/airflow:latest-pythonX.Y` - the latest released Airflow image with specific Python version
* `apache/airflow:3.4.0` - the versioned Airflow image with default Python version (3.12 currently)
* `apache/airflow:3.4.0-pythonX.Y` - the versioned Airflow image with specific Python version
* `apache/airflow:slim-latest` / `apache/airflow:slim-3.4.0` (+ `-pythonX.Y` variants)
```

Key facts (chunk:78-138, chunk:2393-2447):

- Regular images contain the most common extras/providers; slim images contain only core Airflow (~half size).
- Default `AIRFLOW_HOME` is `/opt/airflow/` (DAGs in `/opt/airflow/dags`, logs in `/opt/airflow/logs`); working directory is `/opt/airflow`; with no `AIRFLOW__DATABASE__SQL_ALCHEMY_CONN`, SQLite is created at `${AIRFLOW_HOME}/airflow.db`.
- Default Python is the newest supported version covering all default providers (e.g. 3.12 even when 3.13 exists); images are multi-platform AMD/ARM.
- Versioned images are frozen at release and not rebuilt for later dependency/security fixes; the page prescribes 4 options for CVE findings (build own custom image, wait/upgrade Airflow, rebase on another base image, research exploitability) and forbids private security-team emails / GitHub issues for third-party scan results (chunk:2454-2546).
- `index.rst` toctree is `Home <self>, build, entrypoint, changelog, recipes` plus `build-arg-ref` under References (chunk:2378-2391).

| Image flavor | Tag pattern (v3.4.0 example) | Contents |
|---|---|---|
| regular latest | `apache/airflow:latest`, `apache/airflow:latest-pythonX.Y` | common extras + providers |
| regular versioned | `apache/airflow:3.4.0`, `apache/airflow:3.4.0-pythonX.Y` | frozen at release |
| slim latest | `apache/airflow:slim-latest`, `apache/airflow:slim-latest-pythonX.Y` | core only |
| slim versioned | `apache/airflow:slim-3.4.0`, `apache/airflow:slim-3.4.0-pythonX.Y` | core only, frozen |

## Build arguments reference
`docker-stack-docs/build-arg-ref.rst` (275 lines; body truncated after chunk:300, see note below). Verbatim basic-arguments table header (chunk:164-220):

| Build argument | Default value | Description |
|---|---|---|
| `AIRFLOW_VERSION` | `\|airflow-version\|` | Version of Airflow. |
| `AIRFLOW_PYTHON_VERSION` | `3.13.15` | Version of Python. |
| `AIRFLOW_EXTRAS` | (see extras list below) | Default extras with which Airflow is installed. |
| `ADDITIONAL_AIRFLOW_EXTRAS` | (empty) | Optional additional extras. |
| `AIRFLOW_HOME` | `/opt/airflow` | Airflow's HOME (logs + SQLite). |
| `AIRFLOW_USER_HOME_DIR` | `/home/airflow` | Home directory of the Airflow user. |
| `AIRFLOW_PIP_VERSION` / `AIRFLOW_UV_VERSION` | `<LATEST_AVAILABLE_IN_PYPI>` | PIP/UV version used. |
| `AIRFLOW_USE_UV` | `false` | Whether to use UV (experimental). |
| `ADDITIONAL_PIP_INSTALL_FLAGS` | (empty) | Extra `pip` flags (except reinstalling `pip` itself). |
| `PIP_PROGRESS_BAR` | `on` | Progress bar for PIP installation. |
| `AIRFLOW_UID` | `50000` | Airflow user UID. |
| `AIRFLOW_CONSTRAINTS` | `constraints` | `constraints` (regular) or `constraints-no-providers` (slim). |
| `AIRFLOW_CONSTRAINTS_REFERENCE` | (auto-detected) | GitHub branch/tag for constraints, e.g. `constraints-main`, `constraints-3-X`. |

Notes (chunk:222-275):

- Pre-2.2 `AIRFLOW_GID` was removed as confusion-only.
- Default extras list (pre-commit-updated): `aiobotocore, amazon, async, celery, cncf-kubernetes, common-io, common-messaging, docker, elasticsearch, fab, ftp, git, google, google-auth, graphviz, grpc, hashicorp, http, ldap, microsoft-azure, mysql, odbc, openlineage, opensearch, pandas, postgres, redis, sendgrid, sftp, slack, snowflake, ssh, statsd, uv`.

Image-optimization arguments (chunk:268-300):

| Build argument | Description |
|---|---|
| `UPGRADE_RANDOM_INDICATOR_STRING` | Non-empty random value forces dependency upgrades; CI sets it to build id to defeat cache reuse. |
| `ADDITIONAL_PYTHON_DEPS` | Extra Python packages to extend the image. |
| `DEV_APT_COMMAND` / `ADDITIONAL_DEV_APT_COMMAND` | (Additional) dev apt command before dev deps (additional must start with `&&`). |
| `DEV_APT_DEPS` / `ADDITIONAL_DEV_APT_DEPS` | Dev APT deps in the Build image (default from `install_os_dependencies.sh`). |

## Building the image — extend vs customize
`docker-stack-docs/build.rst` (1038 lines; truncated after chunk:526, see note). Quick-start extending recipes use `exampleinclude` on the `docker-examples/extending/` Dockerfiles (chunk:335-443):

- apt package: switch to `root` for `apt`, switch back to `airflow` (chunk:344-354).
- PyPI individually / via `requirements.txt`: install as `airflow` user (not `root`), pin `apache-airflow==<same-version>` to avoid surprise downgrade/upgrade (chunk:357-413).
- embedding DAGs: `COPY --chown=airflow:root test_dag.py /opt/airflow/dags` (chunk:415-429).
- Airflow config via `AIRFLOW__{SECTION}__{KEY}` env vars (double underscores) (chunk:431-442).

Comparison table (chunk:453-467):

| | Extending | Customizing |
|---|---|---|
| Uses familiar `FROM` pattern | Yes | No |
| Requires only basic image knowledge | Yes | No |
| Builds quickly | Yes | No |
| Produces heavily size-optimized image | No | Yes |
| Can build from custom sources (forks) | No | Yes |
| Can build on air-gapped system | No | Yes |

TL;DR quoted (chunk:469-473): extending is easier to start; customizing pays off with compilation-heavy deps or vetted packages (1.1GB extended vs 874MB customized, ~20%). Both can be combined: admins customize an optimized base, casual users extend it via `FROM` (chunk:477-481). Dynamically `pip install`-ing at container start is declared a bad idea for production (fragility + per-start cost); use own images except hobbyist/quick-start iteration (chunk:495-503).

## Extending examples (`docker-examples/extending/`)
All example Dockerfiles are `FROM apache/airflow:3.4.0`, marked "not intended for PRODUCTION use" (chunk:1410-1833):

```dockerfile
# add-apt-packages (chunk:1459-1469)
FROM apache/airflow:3.4.0
USER root
RUN apt-get update \
  && apt-get install -y --no-install-recommends \
         vim \
  && apt-get autoremove -yqq --purge \
  && apt-get clean \
  && rm -rf /var/lib/apt/lists/*
USER airflow
```

```dockerfile
# add-pypi-packages (chunk:1564-1567)
FROM apache/airflow:3.4.0
RUN pip install --no-cache-dir "apache-airflow==${AIRFLOW_VERSION}" lxml
# with constraints (chunk:1591-1594):
RUN pip install --no-cache-dir "apache-airflow==${AIRFLOW_VERSION}" lxml --constraint "${HOME}/constraints.txt"
# with uv, experimental (chunk:1624):
RUN uv pip install --no-cache "apache-airflow==${AIRFLOW_VERSION}" lxml
```

```dockerfile
# add-requirement-packages (chunk:1684-1688) + requirements.txt `lxml, beautifulsoup4` (chunk:1693-1696)
FROM apache/airflow:3.4.0
COPY requirements.txt /
RUN pip install --no-cache-dir "apache-airflow==${AIRFLOW_VERSION}" -r /requirements.txt
# venv variant (chunk:1650-1654): python -m venv /opt/airflow/venv && /opt/airflow/venv/bin/pip install -r /requirements.txt
# providers (chunk:1538-1539): openjdk-17-jre-headless + JAVA_HOME + apache-airflow-providers-apache-spark==5.1.1
# custom provider (chunk:1721): apache-airflow-providers-docker==2.5.1
# config (chunk:1432-1434): ENV AIRFLOW__CORE__LOAD_EXAMPLES=True; ENV AIRFLOW__DATABASE__SQL_ALCHEMY_CONN=my_conn_string
# embedding DAGs (chunk:1747-1749): COPY --chown=airflow:root test_dag.py /opt/airflow/dags
# writable dir (chunk:1830-1831): RUN umask 0002; mkdir -p ~/writeable-directory
```

The `embedding-dags/test_dag.py` sample (chunk:1778-1804) defines `DAG("test_dag_v1", schedule="*/10 * * * *", ...)` with three chained `EmptyOperator`s (`run_this_1 → run_this_2 → run_this_3`).

## Customizing / restricted-environment scripts (`docker-examples/customizing/`, `restricted/`)
Shell scripts (all `set -euo pipefail`, temp-dir + `cp Dockerfile`, `DOCKER_BUILDKIT=1`, `docker rmi` cleanup) demonstrate full-build invocations (chunk:977-1903):

| Script | Key `--build-arg`s / behavior |
|---|---|
| `add-build-essential-custom.sh` (chunk:1007-1020) | `AIRFLOW_VERSION=3.0.3`, `AIRFLOW_PYTHON_VERSION="3.13.15"`, `ADDITIONAL_PYTHON_DEPS="mpi4py==4.1.1"`, `ADDITIONAL_DEV_APT_DEPS="libopenmpi-dev"`, `ADDITIONAL_RUNTIME_APT_DEPS="openmpi-common"` |
| `custom-sources.sh` (chunk:1106-1130) | `ADDITIONAL_AIRFLOW_EXTRAS="slack,odbc"`, multi-line `ADDITIONAL_PYTHON_DEPS`, `ADDITIONAL_DEV/RUNTIME_APT_COMMAND` (Microsoft MSSQL repo + `ACCEPT_EULA=Y`), `ADDITIONAL_DEV_APT_DEPS="msodbcsql17 unixodbc-dev g++"`, `ADDITIONAL_RUNTIME_APT_DEPS="msodbcsql17 unixodbc git procps vim"` |
| `custom-pip.sh` (chunk:1055-1065) | writes `docker-context-files/pip.conf` (`verbose = 2`), passes `DOCKER_CONTEXT_FILES=./docker-context-files` |
| `own-requirements.sh` (chunk:1166-1178) | writes `docker-context-files/requirements.txt` (`beautifulsoup4==4.13.4`, `apache-airflow==3.0.2`), `DOCKER_CONTEXT_FILES`, smoke-tests `import bs4` |
| `pypi-dev-runtime-deps.sh` (chunk:1220-1229) | `ADDITIONAL_AIRFLOW_EXTRAS="jdbc"`, `ADDITIONAL_PYTHON_DEPS="pandas==2.1.2"`, `ADDITIONAL_DEV_APT_DEPS="gcc g++"`, `ADDITIONAL_RUNTIME_APT_DEPS="default-jre-headless"` |
| `pypi-extras-and-deps.sh` (chunk:1270-1277) | `ADDITIONAL_AIRFLOW_EXTRAS="mssql,hdfs"`, `ADDITIONAL_PYTHON_DEPS="oauth2client"` |
| `stable-airflow.sh` (chunk:1362-1363) | bare `docker build . --tag "my-stable-airflow:0.0.1"` |
| `use-uv.sh` (chunk:1401-1403) | `AIRFLOW_USE_UV="true"` |
| `restricted/restricted_environments.sh` (chunk:1864-1897) | air-gapped pattern: `pip download --dest docker-context-files --constraint ...constraints-3.11.txt`, then `AIRFLOW_INSTALLATION_METHOD="apache-airflow"`, `INSTALL_MYSQL/MSSQL_CLIENT="false"`, `INSTALL_POSTGRES_CLIENT="true"`, `DOCKER_CONTEXT_FILES`, `INSTALL_DISTRIBUTIONS_FROM_CONTEXT="true"`, `AIRFLOW_CONSTRAINTS_LOCATION="/docker-context-files/constraints-3.11.txt"` |

## Image recipes (`docker-images-recipes/`, `recipes.rst`)
`recipes.rst` (92 lines, chunk:2639-2733) invites community recipe PRs and shows three `BASE_AIRFLOW_IMAGE`-parameterized recipes, each ending `USER ${AIRFLOW_UID}`:

```dockerfile
# gcloud.Dockerfile (chunk:1925-1952): ARG BASE_AIRFLOW_IMAGE; ARG CLOUD_SDK_VERSION=322.0.0;
# ENV GCLOUD_HOME=/opt/google-cloud-sdk; curl gcloud SDK tarball, install.sh
#   --additional-components alpha beta kubectl --quiet; build: --build-arg BASE_AIRFLOW_IMAGE="apache/airflow:2.0.2"
# go-beam.Dockerfile (chunk:1975-1997): ARG GO_VERSION=1.16.4; arch-select amd64/arm64 via `uname -a`;
#   ENV GOROOT/GOPATH wiring; for BeamRunGoPipelineOperator (needs providers google>=6.5.0, beam>=3.2.0)
# hadoop.Dockerfile (chunk:2020-2093): adoptopenjdk-8-hotspot-jre (JAVA_HOME), HADOOP_VERSION=2.10.1
#   (HADOOP_HOME/CONF_DIR, GPG-verified tarball), HIVE_VERSION=2.3.7, GCS connector hadoop2-2.1.5 jar
#   into /opt/spark/jars + HADOOP_CLASSPATH
```

## Entrypoint behavior
`docker-stack-docs/entrypoint.rst` (430 lines; truncated after chunk:2345, see note). Execution variables start with `_AIRFLOW` (vs build-time `AIRFLOW`) (chunk:2119-2124):

- Arbitrary-user/OpenShift support: any UID allowed but GID must be `0`; mismatched group exits with error; unknown UID auto-created in `/etc/passwd` with home `/home/airflow`; all writable dirs have GID 0 + group-write; runtime `umask 0002` (build-time Dockerfile `RUN` needs explicit `umask 0002;` prefix) (chunk:2128-2189).
- DB wait: loops `airflow db check` (`select 1 as is_alive;`) `CONNECTION_CHECK_MAX_COUNT` times with `CONNECTION_CHECK_SLEEP_TIME` sleeps; `CONNECTION_CHECK_MAX_COUNT=0` disables (chunk:2192-2201).
- Celery-broker wait (for `scheduler`/`celery` commands): scheme-derived default ports `amqp(s) 5672`, `redis 6379`, `postgres 5432`, `mysql 3306` (chunk:2203-2221).
- Command dispatch (chunk:2225-2293): `bash [args]` → shell; `python [args]` → interpreter; `airflow ...` → Airflow command; anything else passed as `airflow` subcommand (e.g. bare `help` prints GROUP_OR_COMMAND listing: `scheduler, api-server, dag-processor, triggerer, standalone, ...`).
- Custom pre-entrypoint: `COPY my_entrypoint.sh /; ENTRYPOINT ["/usr/bin/dumb-init", "--", "/my_entrypoint.sh"]` ending with `exec /entrypoint "${@}"` (`dumb-init` required for signal propagation; secrets via image/args discouraged); pre-entrypoint lacks umask, passwd user, and DB/broker availability (chunk:2295-2335).

## Changelog, Sphinx config, and packaging
`docker-stack-docs/changelog.rst` (427 lines; truncated after chunk:731): Dockerfile is not SemVer — breaking build/entrypoint adaptations are logged per release (chunk:553-567). Sampled entries: 3.4.0 drops Python 3.10, adds `tdsodbc` (chunk:569-576); 3.1.0 rebases `debian:bookworm-slim` + compiles Python into `/usr/python/` (removes `PYTHON_BASE_IMAGE`, adds `AIRFLOW_PYTHON_VERSION`) (chunk:590-616); 3.0 renames `INSTALL_PACKAGES_FROM_CONTEXT→INSTALL_DISTRIBUTIONS_FROM_CONTEXT` and `UPGRADE_INVALIDATION_STRING→UPGRADE_RANDOM_INDICATOR_STRING`, drops `virtualenv/pipx/mssql-cli` (chunk:636-645); 2.9 switches `latest` to newest Python (3.12), replaces `PIP_USER` with `VIRTUAL_ENV=~/.local`, ships `uv` + `${HOME}/constraints.txt` (chunk:658-687); 2.8 removes `gosu`, defaults MariaDB client, adds `libxmlsec1` (chunk:689-723).

`docker-stack-docs/conf.py` (238 lines, chunk:735-975): `PACKAGE_NAME="docker-stack"`, `DOCKER_STACK_DOCS_PATH=<repo>/docker-stack-docs`, `PACKAGE_VERSION="stable"`, `BUILDING_AIRFLOW_DOCS=TRUE`, substitutions `{version, airflow-version, experimental}`, `html_theme="sphinx_airflow_theme"`, `extensions=BASIC_SPHINX_EXTENSIONS+["extra_files_with_substitutions"]`, `manual_substitutions_in_generated_html=["build.html","index.html"]`, `conf_py_path="/docker-stack-docs/"`, autoapi over chart path, `exampleinclude_sourceroot="."`, `redirects.txt`, spelling excludes `changelog.rst` (chunk:797-974).

`docker-stack-docs/pyproject.toml` (86 lines, chunk:2549-2637):

```toml
[project]
name = "apache-airflow-docker-stack"
requires-python = ">=3.11,!=3.15"
version = "0.0.1"
dependencies = ["apache-airflow-core", "apache-airflow-devel-common"]
```

`docker-stack-docs/.gitignore` contains only `*.iml` (chunk:46-50).

**Covers:** `docker-context-files/.README.md`, `docker-stack-docs/README.md`, `docker-stack-docs/index.rst`, `docker-stack-docs/build.rst`, `docker-stack-docs/build-arg-ref.rst`, `docker-stack-docs/entrypoint.rst`, `docker-stack-docs/changelog.rst`, `docker-stack-docs/conf.py`, `docker-stack-docs/pyproject.toml`, `docker-stack-docs/recipes.rst`, `docker-stack-docs/.gitignore`, `docker-stack-docs/docker-examples/extending/*`, `docker-stack-docs/docker-examples/customizing/*`, `docker-stack-docs/docker-examples/restricted/*`, `docker-stack-docs/docker-images-recipes/*`

> Note on truncation: the chunk marks five files truncated — `build-arg-ref.rst` after `Additional apt dev de` (chunk:300-301, +13005 chars), `build.rst` after `typically in t` (chunk:526-527, +44445 chars), `changelog.rst` after `buil` (chunk:730-732, +15907 chars), `entrypoint.rst` after `execute the u` (chunk:2344-2346, +11954 chars), `index.rst` after `you s` (chunk:2544-2546, +3238 chars). Claims above cover only the visible portions; nothing is inferred about the cut tails.
