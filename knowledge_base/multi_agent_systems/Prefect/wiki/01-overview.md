> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Prefect is a Python workflow-orchestration framework that turns scripts decorated with `flow` and `task` into observable, schedulable production workflows (README.md:62-66).
## Key points
- Prefect is a workflow orchestration framework for building data pipelines in Python and elevating a script into a production workflow (README.md:62-63).
- Prefect builds resilient, dynamic data pipelines that react to the world and recover from unexpected changes (README.md:64).
- Few lines of code add scheduling, caching, retries, and event-based automations to any data process (README.md:66).
- Workflow activity is tracked and monitored via self-hosted Prefect server or managed Prefect Cloud dashboard (README.md:68).
- Entry point is `flow` and `task` decorators plus `prefect server start` for local UI and `.serve()` for scheduled deployments (README.md:89-131).
- Repo is organized as macro components including `src/`, `client/`, `schemas/`, `tests/`, `ui/`, `ui-v2/`, docs, scripts, and tooling (README.md:189-210).
---
## What Prefect is
Prefect is a workflow orchestration framework for building data pipelines in Python (README.md:62). It is described as the simplest way to elevate a script into a production workflow (README.md:63), building resilient, dynamic data pipelines that react to the world around them and recover from unexpected changes (README.md:64).

With just a few lines of code, data teams automate data processes with (README.md:66):

| Feature | Stated in chunk |
|---|---|
| scheduling | README.md:66 |
| caching | README.md:66 |
| retries | README.md:66 |
| event-based automations | README.md:66 |

Workflow activity is tracked and can be monitored with a self-hosted Prefect server instance or managed Prefect Cloud dashboard (README.md:68). A tip block states Prefect flows can handle retries, dependencies, and even complex branching logic (README.md:70-71).

## Getting started
Prefect requires Python 3.11+ (README.md:79). Install commands given verbatim (README.md:81-87):

```bash
pip install -U prefect
```

```bash
uv add prefect
```

| Method | Command |
|---|---|
| pip | `pip install -U prefect` |
| uv | `uv add prefect` |

Minimal orchestration example uses `flow` and `task` decorators to orchestrate and observe a workflow that fetches GitHub stars (README.md:89). Verbatim excerpt (README.md:91-114):

```python
from prefect import flow, task
import httpx


@task(log_prints=True)
def get_stars(repo: str):
    url = f"https://api.github.com/repos/{repo}"
    count = httpx.get(url).json()["stargazers_count"]
    print(f"{repo} has {count} stars!")


@flow(name="GitHub Stars")
def github_stars(repos: list[str]):
    for repo in repos:
        get_stars(repo)



# run the flow!
if __name__ == "__main__":
    github_stars(["PrefectHQ/prefect"])
```

Exact parameter names in the example (README.md:96-104):

| Decorator / signature | Exact parameters |
|---|---|
| `@task(log_prints=True)` | `log_prints` |
| `def get_stars(repo: str)` | `repo: str` |
| `@flow(name="GitHub Stars")` | `name` |
| `def github_stars(repos: list[str])` | `repos: list[str]` |

## Running, scheduling, and events
Start a Prefect server and open the UI at http://localhost:4200 (README.md:116). Verbatim (README.md:118-120):

```bash
prefect server start
```

To run on a schedule, turn the flow into a deployment scheduled every minute by replacing the last line with (README.md:122). Verbatim (README.md:125-131):

```python
if __name__ == "__main__":
    github_stars.serve(
        name="first-deployment",
        cron="* * * * *",
        parameters={"repos": ["PrefectHQ/prefect"]}
    )
```

| `serve()` argument | Value in example |
|---|---|
| `name` | `"first-deployment"` |
| `cron` | `"* * * * *"` |
| `parameters` | `{"repos": ["PrefectHQ/prefect"]}` |

The resulting local process looks for scheduled deployments (README.md:133). Workflows can also be run manually from the UI or CLI, and deployments can run in response to events (README.md:134).

## Distribution flavors and agent setup
Prefect Cloud provides workflow orchestration for the modern data enterprise, automating over 200 million data tasks monthly (README.md:154). Agent setup uses agent setup guides to connect an agent to Prefect through plugins or MCP and get started with the CLI, with an agent-readable setup index providing the guides as plain text (README.md:148).

`prefect-client` is a lighter-weight option for communicating with Prefect Cloud or a remote Prefect server, for accessing client-side functionality in the Prefect SDK, ideal for ephemeral execution environments (README.md:160-163).

## Community, docs, and repo layout
Community resources listed verbatim include Explore the Documentation, Join the Slack Community, Contribute to Prefect, Support or create a new Prefect integration, and Tail the Dev Log (README.md:172-177). Stay-informed channels include Newsletter, X and Bluesky, YouTube, and LinkedIn (README.md:181-185).

Macro-component layout listed in the chunk (README.md:189-210):

| Path | Group |
|---|---|
| `.claude/` | agent config |
| `.github/` | automation |
| `assets/` | static assets |
| `benches/` | benchmarks |
| `client/` | client SDK |
| `docs/` | documentation |
| `examples/` | examples |
| `formal/` | specs |
| `integration-tests/` | e2e tests |
| `load_testing/` | load harnesses |
| `plans/` | planning notes |
| `schemas/` | data contracts |
| `scripts/` | helper scripts |
| `src/` | core runtime |
| `tests/` | test suite |
| `tools/` | dev tooling |
| `ui/` | web UI |
| `ui-v2/` | next-gen web UI |
| `top-level-files/` | root config |

No truncated-file notice was present in the chunk, so no cut files are reported.

**Covers:** README.md (repo overview, install/run/deploy examples, Cloud/client/agent notes); top-level macro-component listing in `01-overview.md:189-210`
