PDF: https://github.com/dagster-io/dagster (repo source; no PDF snapshot copied)
# dagster-io/dagster
Source: https://github.com/dagster-io/dagster
Kind: repo
Fetched: 2026-10-10T05:27:18.677832+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/2026-10-10
Topic: multi_agent_systems

# dagster-io/dagster

Commit: ea313f0665515c94baf4739c9629c5ef0f214f0c

## README

<div align="center">
  <!-- Note: Do not try adding the dark mode version here with the `picture` element, it will break formatting in PyPI -->
  <div>
    <a target="_blank" href="https://dagster.io" style="background:none">
      <img alt="dagster logo" src="https://raw.githubusercontent.com/dagster-io/dagster/master/.github/dagster-logo-light.svg" height="72">
    </a>
  </div>
  <a target="_blank" href="https://github.com/dagster-io/dagster" style="background:none">
    <img src="https://img.shields.io/github/stars/dagster-io/dagster?labelColor=4F43DD&color=163B36&logo=github">
  </a>
  <a target="_blank" href="https://github.com/dagster-io/dagster/blob/master/LICENSE" style="background:none">
    <img src="https://img.shields.io/badge/License-Apache_2.0-blue.svg?label=license&labelColor=4F43DD&color=163B36">
  </a>
  <a target="_blank" href="https://pypi.org/project/dagster/" style="background:none">
    <img src="https://img.shields.io/pypi/v/dagster?labelColor=4F43DD&color=163B36">
  </a>
  <a target="_blank" href="https://pypi.org/project/dagster/" style="background:none">
    <img src="https://img.shields.io/pypi/pyversions/dagster?labelColor=4F43DD&color=163B36">
  </a>
  <a target="_blank" href="https://twitter.com/dagster" style="background:none">
    <img src="https://img.shields.io/badge/twitter-dagster-blue.svg?labelColor=4F43DD&color=163B36&logo=twitter" />
  </a>
  <a target="_blank" href="https://dagster.io/slack" style="background:none">
    <img src="https://img.shields.io/badge/slack-dagster-blue.svg?labelColor=4F43DD&color=163B36&logo=slack" />
  </a>
  <a target="_blank" href="https://linkedin.com/showcase/dagster" style="background:none">
    <img src="https://img.shields.io/badge/linkedin-dagster-blue.svg?labelColor=4F43DD&color=163B36&logo=linkedin" />
  </a>
</div>

**Dagster is a cloud-native data pipeline orchestrator for the whole development lifecycle, with integrated lineage and observability, a declarative programming model, and best-in-class testability.**

It is designed for **developing and maintaining data assets**, such as tables, data sets, machine learning models, and reports.

With Dagster, you declare—as Python functions—the data assets that you want to build. Dagster then helps you run your functions at the right time and keep your assets up-to-date.

Here is an example of a graph of three assets defined in Python:

```python
import dagster as dg
import pandas as pd

from sklearn.linear_model import LinearRegression


@dg.asset
def country_populations() -> pd.DataFrame:
    df = pd.read_html("https://tinyurl.com/mry64ebh")[0]
    df.columns = ["country", "pop2022", "pop2023", "change", "continent", "region"]
    df["change"] = df["change"].str.rstrip("%").astype("float")
    return df


@dg.asset
def continent_change_model(country_populations: pd.DataFrame) -> LinearRegression:
    data = country_populations.dropna(subset=["change"])
    return LinearRegression().fit(pd.get_dummies(data[["continent"]]), data["change"])


@dg.asset
def continent_stats(
    country_populations: pd.DataFrame, continent_change_model: LinearRegression
) -> pd.DataFrame:
    result = country_populations.groupby("continent").sum()
    result["pop_change_factor"] = continent_change_model.coef_
    return result
```

The graph loaded into Dagster's web UI:

<p align="center">
  <img width="100%" alt="An example asset graph as rendered in the Dagster UI" src="https://raw.githubusercontent.com/dagster-io/dagster/master/.github/example-lineage.png">
</p>

Dagster is built to be used at every stage of the data development lifecycle - local development, unit tests, integration tests, staging environments, all the way up to production.



## Quick Start:

If you're new to Dagster, we recommend checking out the [docs](https://docs.dagster.io) or following the hands-on [tutorial](https://docs.dagster.io/etl-pipeline-tutorial/).

Dagster is available on PyPI and officially supports Python 3.9 through Python 3.14.

```bash
uv add dagster dagster-webserver dagster-dg-cli
```



## Documentation

You can find the full Dagster documentation [here](https://docs.dagster.io), including the [Quickstart guide](https://docs.dagster.io/getting-started/quickstart).

<hr/>



### Dagster as a productivity platform

Identify the key assets you need to create using a declarative approach, or you can focus on running basic tasks. Embrace CI/CD best practices from the get-go: build reusable components, spot data quality issues, and flag bugs early.



### Dagster as a robust orchestration engine

Put your pipelines into production with a robust multi-tenant, multi-tool engine that scales technically and organizationally.



### Dagster as a unified control plane

Maintain control over your data as the complexity scales. Centralize your metadata in one tool with built-in observability, diagnostics, cataloging, and lineage. Spot any issues and identify performance improvement opportunities.

<hr />



## Master the Modern Data Stack with integrations

Dagster provides a growing library of integrations for today’s most popular data tools. Integrate with the tools you already use, and deploy to your infrastructure.

<br/>
<p align="center">
    <a target="_blank" href="https://dagster.io/integrations" style="background:none">
        <img width="100%" alt="image" src="https://raw.githubusercontent.com/dagster-io/dagster/master/.github/integrations-bar-for-readme.png">
    </a>
</p>



## Community

Connect with thousands of other data practitioners building with Dagster. Share knowledge, get help,
and contribute to the open-source project. To see featured material and upcoming events, check out
our [Dagster Community](https://dagster.io/community) page.

Join our community here:

- 🌟 [Star us on GitHub](https://github.com/dagster-io/dagster)
- 📥 [Subscribe to our Newsletter](https://dagster.io/newsletter-signup)
- 🐦 [Follow us on Twitter](https://twitter.com/dagster)
- 🕴️ [Follow us on LinkedIn](https://www.linkedin.com/company/dagsterlabs/)
- 📺 [Subscribe to our YouTube channel](https://www.youtube.com/@dagsterio)
- 📚 [Read our blog posts](https://dagster.io/blog)
- 👋 [Join us on Slack](https://dagster.io/slack)
- 🗃 [Browse Slack archives](https://discuss.dagster.io)
- ✏️ [Start a GitHub Discussion](https://github.com/dagster-io/dagster/discussions)

## pyproject.toml

```
# ########################
# ##### PYTEST
# ########################

[tool.pytest.ini_options]

# Append these options to all pytest invocations.
addopts = [
    # Treat unregistered markers as errors to avoid silent typos and ensure all markers are declared in the config. 
    "--strict-markers",  

    # Show short summary of all non-passing tests (failed, errored, skipped,
    # etc.) at the end of output.
    "-ra"
]

# Don't print any of these warnings during test runs.
filterwarnings = [
  "ignore::DeprecationWarning",
  "ignore::UserWarning",
  "ignore::pytest.PytestCollectionWarning",
]

# Custom markers for categorizing tests. These should be used in test code as
# `@pytest.mark.<marker_name>`. They can be used to select or deselect tests
# when running pytest, e.g. `pytest -m "not slow"` to run all tests except
# those marked as slow.
markers = [
  "integration: Tests requiring real git operations or other I/O",
  "slow: Tests that take more than 1 second",

  # dagster: misc suite selection
  "typesignature: Type-signature tests for pythonic resources/config",
  "nettest: Requires network access",

  # dagster-graphql: graphql_context_test_suite builds a context out of one
  # marker from each of these groups, and tox selects on the combination.
  "graphql_context_test_suite: Part of the GraphQL context test suite",
  "graphql_context_variants: Tests over the GraphQL context variants themselves",
  "python_client_test_suite: Python GraphQL client test suite",
  "sqlite_instance: Context backed by a SQLite instance",
  "postgres_instance: Context backed by a Postgres instance",
  "asset_aware_instance: Context backed by an asset-aware instance",
  "managed_grpc_env: Code location served by a managed gRPC server",
  "deployed_grpc_env: Code location served by a deployed gRPC server",
  "code_server_cli_grpc_env: Code location served via the code-server CLI",
  "multi_location: Context with multiple code locations",
  "lazy_repository: Context with a lazily-loaded repository",
  "default_run_launcher: Context using the default run launcher",
  "sync_run_launcher: Context using the synchronous run launcher",
  "queued_run_coordinator: Context using the queued run coordinator",
  "non_launchable: Context whose runs cannot be launched",
  "read_only: Context with read-only permissions",
  "backfill_daemon: Requires the backfill daemon",

  # dagster-dbt
  "core: dbt-core tests (applied in conftest)",
  "cloud: dbt Cloud tests (applied in conftest)",
  "fusion: dbt Fusion support tests",
  "snowflake: Requires Snowflake",
  "bigquery: Requires BigQuery",
  "derived_metadata: dbt derived column metadata tests",

  # dagster-snowflake
  "skip_if_no_snowflake_credentials: Skipped without Snowflake credentials",

  # dagster-airflow
  "requires_no_db: Runs without a database",
  "requires_local_db: Requires a local database",
  "requires_persistent_db: Requires a persistent database",
  "structures: Airflow structure tests",

  # dagster-k8s / helm integration test infra
  "default: Default Helm subchart configuration",
  "subchart: Helm subchart tests",
  "mark_redis: Requires Redis",
  "mark_rabbitmq: Requires RabbitMQ",

  # dagstermill
  "notebook_test: Executes a notebook",

  # dagster-dg-cli
  "serial: Must not run in parallel",

  # dagster-dbt cloud_v2 reconstruction tests (pytest-order)
  "order: Explicit test ordering",

  # backcompat-test-suite: applied dynamically from MARK_TO_VERSIONS_MAP
  "user-code-earliest-release: User code at the earliest tested release",
  "user-code-latest-release: User code at the most recent release",
]

### pytest-asyncio configuration

# Auto mode: async def test_* functions are automatically treated as async tests without
# needing @pytest.mark.asyncio on each one. Same for async fixtures.
asyncio_mode = "auto"

# Use a single event loop for the entire test session, shared across all async fixtures
# (unless a fixture explicitly declares a different scope).
asyncio_default_fixture_loop_scope = "session"

### pytest-timeout configuration

# Timeout for individual tests, in seconds. This value is intentionally large
# as it should not be the default way we catch tests that timeout. The tests
# themselves should be written such that they fail if something is taking too
# long. This is just a fallback to ensure our test suite does not hang forever.
timeout = "240"

# ########################
# ##### RUFF
# ########################
#
# The canonical ruff configuration is in ./config/ruff.toml. This file extends it with
# OSS-specific settings (excludes, per-file-ignores).

[tool.ruff]
extend = "./config/ruff.toml"

# *.py, *.ipy are included by default
extend-include = ["*.ipynb"]

extend-exclude = [
  "*/__generated__/*",
  "*/dagster_airflow/vendor/*",
  "*/_vendored/*",
  "*/snapshots/*",
  "python_modules/libraries/dagstermill/dagstermill_tests/notebooks/cli_test_scaffold.ipynb",
]

[tool.ruff.lint]

# we only want to format notebooks, not lint them
exclude = ["*.ipynb"]

[tool.ruff.lint.per-file-ignores]

# Don't format docstrings in alembic migrations.
"**/alembic/versions/*.py" = ["D"]

# Modules where it is expected for there to be no __init.py__
"**/*test*/**/" = ["INP001"]
"**/setup.py" = ["INP001"]
"**/conftest.py" = ["INP001"]
"examples/**" = ["INP001"]
"docs/**" = ["INP001"]
"**/scripts/**" = ["INP001", "T201"]  # scripts are CLI tools — print is the output channel
"python_modules/dagster/dagster/_core/storage/alembic/env.py" = ["INP001"]
"python_modules/dagster/dagster/_core/storage/alembic/versions/__init__.py" = ["INP001"]
"python_modules/libraries/dagster-airlift/kitchen-sink/**" = ["INP001"]
# There is an __init__.py.tmpl
"python_modules/dagster/dagster/_generate/templates/REPO_NAME_PLACEHOLDER/REPO_NAME_PLACEHOLDER/assets.py" = ["INP001"]
# Project-scaffold templates; the PROJECT_NAME_PLACEHOLDER is substituted at generation time.
"**/templates/PROJECT_NAME_PLACEHOLDER/**/__init__.py" = ["INP001"]

# User-facing connectivity reproduction script shown verbatim in the docs; print is the
# intended output channel and the dagster-cloud API config is read off the instance.
"examples/docs_snippets/docs_snippets/deployment/dagster_plus/hybrid/test_connection.py" = ["T201", "SLF001"]

# yaml_utils implements the wrapped loader; test_yaml asserts the bare yaml.safe_load behavior for comparison.
"python_modules/libraries/dagster-shared/dagster_shared/yaml_utils/__init__.py" = ["TID251"]
"python_modules/libraries/dagster-shared/dagster_shared_tests/test_yaml.py" = ["TID251"]

[tool.dagster]
module_name = "dagster_test.toys.repo"

```

## Top-level layout

- .buildkite/ (dir, 57 files, ~7411 lines)
- .claude/ (dir, 19 files, ~2434 lines)
- .dockerignore (~8 lines)
- .gitattributes (~3 lines)
- .github/ (dir, 22 files, ~907 lines)
- .gitignore (~195 lines)
- .gitpod.yml (~17 lines)
- .mcp.json (~3 lines)
- .pre-commit-config.yaml (~28 lines)
- .prettierignore (~4 lines)
- .tmp/ (dir, 3 files, ~9 lines)
- .vscode/ (dir, 6 files, ~205 lines)
- azure-pipelines.yml (~59 lines)
- CHANGES.md (~7093 lines)
- CLAUDE.md (~120 lines)
- config/ (dir, 1 files, ~217 lines)
- conftest.py (~58 lines)
- copy.bara.sky (~83 lines)
- docs/ (dir, 1394 files, ~110034 lines)
- examples/ (dir, 2666 files, ~920344 lines)
- helm/ (dir, 110 files, ~21399 lines)
- integration_tests/ (dir, 85 files, ~35012 lines)
- js_modules/ (dir, 2898 files, ~476442 lines)
- justfile (~118 lines)
- LICENSE (~201 lines)
- MIGRATION.md (~2009 lines)
- pyproject.toml (~166 lines)
- python_modules/ (dir, 5001 files, ~1053404 lines)
- README.md (~149 lines)
- RUN_API_IMPLEMENTATION_PLAN.md (~741 lines)
- RUN_API_SPECIFICATION.md (~410 lines)
- scripts/ (dir, 21 files, ~4362 lines)
- TODO.md (~2 lines)
- ty/ (dir, 4 files, ~21202 lines)

