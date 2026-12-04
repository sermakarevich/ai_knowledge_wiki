> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Flyte 2 is a durable open-source AI runtime for reliably orchestrating ML pipelines, models, and agents at scale in pure Python.
## Key points
- Flyte 2 is now generally available, with Flyte 1 maintained on the `master` branch (README.md:8, README.md:17).
- The component's stated job is to "Reliably orchestrate ML pipelines, models, and agents at scale — in pure Python" (README.md:26).
- Flyte is a Graduated project of the LF AI & Data Foundation (README.md:35).
- The base install is `uv pip install flyte`, while the full SDK and development tools live in the `flyte-sdk` repository (README.md:53-57).
- The canonical task pattern uses `flyte.TaskEnvironment(name="hello_world", ...)` with `@env.task` functions, `flyte.init()`, and `flyte.run(main, ...)` (README.md:67-86).
- Model serving is done with `FastAPIAppEnvironment(name="my-model", app=app, ...)` plus `flyte.init_from_config()` and `flyte.serve(env)` (README.md:122-136).
- Local development uses `uv pip install flyte[tui]` for a rich TUI experience (README.md:163-167).
- The open-source Kubernetes-native backend is "coming soon" with state tracked in `docs/BACKEND_README.md`; the production-grade backend today is on Union.ai (README.md:175-177).
---
## Positioning and project status
Flyte 2 GA announcement (README.md:8):
```text
Flyte 2 is now generally available!
```
Branch note (README.md:17):
```text
Looking for Flyte 1? Go to the [master](https://github.com/flyteorg/flyte/tree/master) branch, where Flyte 1 is now maintained.
```
Tagline (README.md:26):
```text
Reliably orchestrate ML pipelines, models, and agents at scale — in pure Python.
```
Foundation status (README.md:35):
```text
Flyte is a Graduated project of the [LF AI & Data Foundation](https://lfaidata.foundation/projects/flyte/).
```
Quick-start entry point (README.md:45-47):
```text
The quickest way to get a feel for Flyte 2 is in this notebook:
```
Install badge targets recorded in the chunk are PyPI `flyte`, Python versions, Apache 2.0 `LICENSE`, Docs, SDK Reference, and CLI Reference links (README.md:28-33). No version numbers or license text are given beyond the badges.
## Install
Verbatim install command (README.md:53-55):
```bash
uv pip install flyte
```
Full SDK note (README.md:57):
```text
For the full SDK and development tools, see the [flyte-sdk](https://github.com/flyteorg/flyte-sdk) repository.
```
TUI install (README.md:163-167):
```bash
uv pip install flyte[tui]
```
```text
Install the TUI for a rich local development experience:
```
## Task execution example
Verbatim example (README.md:63-87):
```python
import asyncio
import flyte

env = flyte.TaskEnvironment(
    name="hello_world",
    image=flyte.Image.from_debian_base(python_version=(3, 12)),
)

@env.task
def calculate(x: int) -> int:
    return x * 2 + 5

@env.task
async def main(numbers: list[int]) -> float:
    results = await asyncio.gather(*[
        calculate.aio(num) for num in numbers
    ])
    return sum(results) / len(results)

if __name__ == "__main__":
    flyte.init()
    run = flyte.run(main, numbers=list(range(10)))
    print(f"Result: {run.result}")
```
Exact parameter and API names appearing here are `TaskEnvironment(name=, image=)`, `Image.from_debian_base(python_version=(3, 12))`, `@env.task`, `calculate.aio(num)`, `asyncio.gather`, `flyte.init()`, `flyte.run(main, numbers=)`, and `run.result` (README.md:67-86).
Run modes (README.md:89-107):
| Interface | Command |
|---|---|
| Python | `python hello.py` |
| Flyte CLI | `flyte run hello.py main --numbers '[1,2,3]'` |
## Model serving example
Verbatim example (README.md:114-137):
```python
# serving.py
from fastapi import FastAPI
import flyte
from flyte.app.extras import FastAPIAppEnvironment

app = FastAPI()
env = FastAPIAppEnvironment(
    name="my-model",
    app=app,
    image=flyte.Image.from_debian_base(python_version=(3, 12)).with_pip_packages(
        "fastapi", "uvicorn"
    ),
)

@app.get("/predict")
async def predict(x: float) -> dict:
    return {"result": x * 2 + 5}

if __name__ == "__main__":
    flyte.init_from_config()
    flyte.serve(env)
```
Exact parameter and API names are `FastAPIAppEnvironment(name=, app=, image=)`, `.with_pip_packages("fastapi", "uvicorn")`, `@app.get("/predict")`, `predict(x: float)`, `flyte.init_from_config()`, and `flyte.serve(env)` (README.md:122-136).
Serve modes (README.md:139-157):
| Interface | Command |
|---|---|
| Python | `python serving.py` |
| Flyte CLI | `flyte serve serving.py env` |
## Backend availability
Verbatim backend statement (README.md:175-177):
```text
The open source backend for Flyte 2 is **coming soon**. This repository will contain the Kubernetes-native backend infrastructure for deploying Flyte 2 as a distributed, multi-node service. See the [Backend README](docs/BACKEND_README.md) for the current state of the backend, protocol buffer definitions, and contribution guide.
```
```text
If you need an enterprise-ready, production-grade backend for Flyte 2 today, it is available on [Union.ai](https://www.union.ai/try-flyte-2).
```
No backend config flags, ports, or deployment parameters are present in this chunk.
## Learn-more links
The chunk lists only these outbound entry points, with no additional content (README.md:181-188):
- Try DevBox — Get started
- Try Devbox in Github Codespaces — Get started in the browser
- SDK Reference — API reference docs
- CLI Reference — CLI docs
- `flyte-sdk` — The Flyte 2 Python SDK repository
- Slack | GitHub Discussions | Issues
## Repository layout
Macro-component directory list given verbatim in the chunk (README.md:190-213):
```text
.github/
actions/
app/
boilerplate/
cache_service/
charts/
dataproxy/
docker/
docs/
events/
executor/
flytecopilot/
flyteidl2/
flyteplugins/
flytestdlib/
gen/
manager/
monitoring/
runs/
scripts/
secret/
top-level-files/
```
No file contents for those directories are present in this chunk; this page does not describe them beyond listing their names. No truncated-file notice is present in the chunk itself.
**Covers:** README.md (repo root overview, install, task and serving examples, backend status, link list, macro-component directory list)
