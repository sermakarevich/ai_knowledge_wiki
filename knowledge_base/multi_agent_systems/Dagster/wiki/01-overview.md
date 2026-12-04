> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Dagster is a cloud-native data pipeline orchestrator for the whole development lifecycle where users declare data assets as Python functions and Dagster runs them at the right time to keep assets up-to-date.
## Key points
- Dagster is defined as a cloud-native data pipeline orchestrator for the whole development lifecycle, with integrated lineage and observability, a declarative programming model, and best-in-class testability (README.md:37).
- The system is designed for developing and maintaining data assets such as tables, data sets, machine learning models, and reports (README.md:39).
- Users declare data assets as Python functions and Dagster runs those functions at the right time to keep assets up-to-date (README.md:41).
- Dagster is built to be used at every stage of the data development lifecycle — local development, unit tests, integration tests, staging environments, up to production (README.md:81).
- The repo is installed from PyPI via `uv add dagster dagster-webserver dagster-dg-cli` and officially supports Python 3.9 through Python 3.14 (README.md:89, README.md:91).
- The top-level repo layout consists of 14 macro components: `.buildkite/`, `.claude/`, `.github/`, `.tmp/`, `config/`, `docs/`, `examples/`, `helm/`, `integration_tests/`, `js_modules/`, `python_modules/`, `scripts/`, `ty/`, `top-level-files/` (README.md:158, README.md:159, README.md:160, README.md:161, README.md:162, README.md:163, README.md:164, README.md:165, README.md:166, README.md:167, README.md:168, README.md:169, README.md:170, README.md:171).
- Dagster positions itself in three roles: productivity platform with declarative assets and CI/CD best practices, robust multi-tenant multi-tool orchestration engine, and unified control plane with observability, diagnostics, cataloging, and lineage (README.md:105, README.md:111, README.md:117).
---
## Asset-centric programming model
The core model is declaring data assets as Python functions with dependencies expressed as function arguments (README.md:41, README.md:43).

Verbatim example from the chunk (README.md:45):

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

Exact parameter names in the example:
- `continent_change_model(country_populations: pd.DataFrame)` (README.md:61).
- `continent_stats(country_populations: pd.DataFrame, continent_change_model: LinearRegression)` (README.md:67).
- The graph of these three assets is loaded into Dagster's web UI with lineage rendering (README.md:75).

## Install and Python support
Install entry point (README.md:91):

```bash
uv add dagster dagster-webserver dagster-dg-cli
```

| Config | Value (README.md:89) |
|---|---|
| Distribution | PyPI (`dagster`, `dagster-webserver`, `dagster-dg-cli`) |
| Officially supported Python | 3.9 through 3.14 |
| Entry docs | `https://docs.dagster.io` and hands-on ETL pipeline tutorial (README.md:87) |
| Full documentation | `https://docs.dagster.io`, including Quickstart guide (README.md:99) |

## Three positioning statements
- Dagster as a productivity platform: identify key assets with a declarative approach or focus on running basic tasks, with CI/CD best practices, reusable components, data quality checks, and early bug detection (README.md:105, README.md:107).
- Dagster as a robust orchestration engine: put pipelines into production with a robust multi-tenant, multi-tool engine that scales technically and organizationally (README.md:111, README.md:113).
- Dagster as a unified control plane: centralize metadata in one tool with built-in observability, diagnostics, cataloging, and lineage to spot issues and performance opportunities (README.md:117, README.md:119).

## Integrations and community
- Dagster provides a growing library of integrations for popular data tools to integrate with existing tools and deploy to existing infrastructure (README.md:127).
- Community channels listed are GitHub star, newsletter signup, Twitter, LinkedIn, YouTube channel, blog posts, Slack join, Slack archives, and GitHub Discussions (README.md:144, README.md:146, README.md:147, README.md:148, README.md:149, README.md:150, README.md:151, README.md:152, README.md:153, README.md:154).

## Top-level layout
| Path | Chunk listing (README.md:158) |
|---|---|
| `.buildkite/` | CI pipelines component |
| `.claude/` | Agent configuration component |
| `.github/` | GitHub automation component |
| `.tmp/` | Scratch component |
| `config/` | Shared config component |
| `docs/` | Documentation component |
| `examples/` | Examples component |
| `helm/` | Kubernetes deploy component |
| `integration_tests/` | Integration test component |
| `js_modules/` | Web UI component |
| `python_modules/` | Python runtime component |
| `scripts/` | Maintenance scripts component |
| `ty/` | Type-checking component |
| `top-level-files/` | Root manifests component |

No truncated files are noted in this chunk, so no cut files to report.

**Covers:** README.md (repo purpose, asset-centric model, lifecycle, install, docs, positioning, integrations, community), top-level directory layout (`.buildkite/`, `.claude/`, `.github/`, `.tmp/`, `config/`, `docs/`, `examples/`, `helm/`, `integration_tests/`, `js_modules/`, `python_modules/`, `scripts/`, `ty/`, `top-level-files/`)
