[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Client
**In one sentence:** The `client/` directory builds and publishes `prefect-client`, a minimal-installation subset of `prefect` for talking to a remote Prefect server or Prefect Cloud, by stripping server/CLI code from `src/prefect/` and repackaging it.
## Key points
- `prefect-client` contains no source of its own: it copies `src/prefect/` into a temp dir, deletes server-only and CLI code, then builds with `client/pyproject.toml` at the same version as `prefect` (client/AGENTS.md:11, client/AGENTS.md:21, client/INFO.md:14).
- `client/build_client.sh` removes `cli/`, `deployments/recipes/`, `deployments/templates`, `testing/`, `server/__init__.py`, and everything under `server/` except `server/api/` (client/build_client.sh:12, client/build_client.sh:16).
- Root-`pyproject.toml` dependency changes affecting client-side code must be mirrored in `client/pyproject.toml`, and new imports in `src/prefect/` reaching `server/database`, `server/models`, etc. break the build (client/AGENTS.md:15, client/AGENTS.md:16).
- The build runs on PR creation, on GitHub release publication (same version as `prefect`, published to PyPI), and manually via `bash client/build_client.sh` (client/AGENTS.md:32, client/INFO.md:14).
- By design `prefect-client` omits all CLI and server components, so server-object access fails and some importable classes/methods may not be "runnable" (client/README.md:267).
- A minimal `prefect-cli-stub` installed as `prefect` supports only `prefect version` and `prefect flow-run execute [ID]` (falling back to `PREFECT__FLOW_RUN_ID`), exiting otherwise (client/prefect-cli-stub:21, client/prefect-cli-stub:23).
- `client_flow.py` and `client_deploy.py` are smoke tests guarding the remote-execution path against extraneous dependencies (client/INFO.md:22, client/client_deploy.py:1).
---
## Build and packaging
Build configuration lives in `client/AGENTS.md`, `client/INFO.md`, `client/build_client.sh`, `client/pyproject.toml`, and `client/Dockerfile`.

What gets removed (client/AGENTS.md:23, client/build_client.sh:11):

| Removed path | Note |
|---|---|
| `cli/` | entire CLI (client/build_client.sh:12) |
| `server/` except `server/api/` | database, models, orchestration, schemas, services, utilities kept only as `server/api/` (client/AGENTS.md:26, client/build_client.sh:16) |
| `deployments/recipes/`, `deployments/templates` | deleted at build time (client/build_client.sh:13) |
| `testing/` | deleted at build time (client/build_client.sh:26) |
| `server/__init__.py`, `server/database`, `server/models`, `server/orchestration`, `server/schemas`, `server/services`, `server/utilities` | explicit `rm -rf` list (client/build_client.sh:15, client/build_client.sh:21) |

Verbatim build steps (client/build_client.sh:7, client/build_client.sh:30):

```bash
cp -rf ./ $TMPDIR
cd $TMPDIR/src/prefect
rm -rf cli/
rm -rf deployments/recipes/
rm -rf deployments/templates
rm -rf server/__init__.py
find ./server \
    -not -path "./server" \
    -not -path "./server/api" \
    -not -path "./server/api/*" \
    -delete
cp client/pyproject.toml .
cp client/README.md .
```

Reproduce/inspect locally with (client/AGENTS.md:36, client/INFO.md:22):

```bash
bash client/build_client.sh
```

Package identity and requirements (client/pyproject.toml:8, client/pyproject.toml:12):

```toml
[project]
name = "prefect-client"
requires-python = ">=3.11,<3.15"
```

`client/pyproject.toml` uses `hatchling` + `versioningit` and includes only `/src/prefect`, `/README.md`, `/LICENSE`, `/pyproject.toml` in the sdist (client/pyproject.toml:3, client/pyproject.toml:59). The Docker build runs `sh client/build_client.sh` then `uv build --sdist`, renames to `prefect_client.tar.gz`, installs it with `uv pip install "/dist/prefect_client.tar.gz"`, uninstalls `setuptools`, and smoke-tests with `python -c "import prefect; print(prefect.__version__)"` (client/Dockerfile:32, client/Dockerfile:35, client/Dockerfile:43).

## Usage surface and limitations
`prefect-client` is described as "a minimal-installation of `prefect` which is designed for interacting with Prefect Cloud or remote any `prefect` server", trading functionality/dependencies for smaller install size in lambdas or resource-constrained environments (client/README.md:1).

Setup (client/README.md:10, client/README.md:16):

```bash
pip install prefect-client
```

```bash
export PREFECT_API_KEY=...  # if using Prefect Cloud
export PREFECT_API_URL=...
```

Example API use (client/README.md:22, client/README.md:38, client/README.md:51):

```python
from prefect.deployments import run_deployment
run_deployment(name="my-flow/my-deployment", parameters={"foo": "bar"}, timeout=0)
```

```python
from prefect.events import emit_event
emit_event("my-event", resource={"prefect.resource.id": "foo.bar"})
```

```python
from prefect.client.orchestration import get_client
async with get_client() as client:
    limits = await client.read_concurrency_limits(limit=10, offset=0)
```

Known limitation verbatim (client/README.md:267):

> By design, `prefect-client` omits all CLI and server components. This means that the CLI is not available for use and attempts to access server objects will fail.

## Smoke-test harnesses
`client/client_flow.py` defines the minimal flow (client/client_flow.py:29, client/client_flow.py:34):

```python
@task
def smoke_test_task(*args: Any, **kwargs: Any):
    print(args, kwargs)

@flow
def smoke_test_flow():
    smoke_test_task("foo", "bar", baz="qux")
```

It skips remote runs when `CI` is set and `PREFECT_API_KEY` is empty (client/client_flow.py:14, client/client_flow.py:24):

```python
in_gha = os.environ.get("CI", False)
secret_not_set = os.environ.get("PREFECT_API_KEY", "") == ""
return in_gha and secret_not_set
```

`client/client_deploy.py` tests remote execution under the reduced dependency set (client/client_deploy.py:1): it reads/creates a `smoke-test` process work pool via `client.read_work_pool("smoke-test")` / `client.create_work_pool(WorkPoolCreate(name="smoke-test", type="process"))` (client/client_deploy.py:18), deploys `client_flow.py:smoke_test_flow` via `Flow.afrom_source(source=..., entrypoint="client_flow.py:smoke_test_flow")` plus `smoke_test_flow.deploy(name="prefect-client-smoke-test", work_pool_name="smoke-test", print_next_steps=False)` (client/client_deploy.py:22, client/client_deploy.py:29), creates a run with `client.create_flow_run_from_deployment(deployment_id=deployment_id)` (client/client_deploy.py:40), then executes it inside `FlowRunExecutorContext` with `ctx.create_executor(flow_run, EngineCommandStarter(), resolve_flow=lambda fr: load_flow_from_flow_run(ctx.client, fr))` and `await executor.submit()` (client/client_deploy.py:44, client/client_deploy.py:47).

## Minimal CLI stub
`client/prefect-cli-stub` is copied to `/usr/local/bin/prefect` in the client image (client/Dockerfile:52). Its dispatch (client/prefect-cli-stub:20, client/prefect-cli-stub:23):

| `argv` | Behavior |
|---|---|
| `prefect version` | prints `prefect.__version__` (client/prefect-cli-stub:21) |
| `prefect flow-run execute [ID]` | `UUID(sys.argv[3])`, else `UUID(os.environ.get("PREFECT__FLOW_RUN_ID") or "")`; on `ValueError` prints `Error: '<id>' is not a valid UUID.` and exits 1 (client/prefect-cli-stub:24) |
| anything else | prints minimal-CLI notice directing to `prefecthq/prefect:3-latest` and exits 1 (client/prefect-cli-stub:28, client/prefect-cli-stub:32) |

Execution path (client/prefect-cli-stub:9):

```python
async with FlowRunExecutorContext() as ctx:
    flow_run = await ctx.client.read_flow_run(flow_run_id)
    executor = ctx.create_executor(
        flow_run,
        EngineCommandStarter(),
        resolve_flow=lambda fr: load_flow_from_flow_run(ctx.client, fr),
    )
    await executor.submit()
```

**Covers:** `client/AGENTS.md`, `client/Dockerfile`, `client/INFO.md`, `client/README.md`, `client/build_client.sh`, `client/client_deploy.py`, `client/client_flow.py`, `client/prefect-cli-stub`, `client/pyproject.toml`
