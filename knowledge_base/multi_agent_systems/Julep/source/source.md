PDF: https://github.com/julep-ai/julep (repo source; no PDF snapshot copied)

# julep-ai/julep
Source: https://github.com/julep-ai/julep
Kind: repo
Fetched: 2026-10-08T10:34:07.509220+00:00
Tool: git-clone
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/agentic_factories_survey_202610
Topic: multi_agent_systems

# julep-ai/julep

Commit: fc74d079a18c8124b2627ca4717f5a9c269267db

## README

# Julep

Julep — durable, composable AI agents. Flows that crash and resume, retry safely, and explain every step.

Julep builds agents as **composable, durable dataflows** instead of ad-hoc loops: flows can crash and resume, retry safely, explain every step through a derived projection, and deny any tool the model was not explicitly allowed to call. The primary authoring surface is define-by-construction `@flow`: ordinary Python names graph steps while registered tools, pures, reasoners, branches, fan-out, retries, and timeouts compile to the same frozen wire-format IR. The pure core stays dependency-free, while the Temporal layer is optional.

---



## Install

```bash
pip install --pre julep
```

Julep 3 currently ships as a release candidate, so the `--pre` flag is required; it drops once `3.0.0` is final.

---



## Quickstart

10 minutes, no API key. Install the base package and run this as a normal Python script:

```python
from typing import TypedDict

from julep import Reasoner, deploy, flow, pure, think, tool


class SupportReply(TypedDict):
    reply: str


@tool(effect="read", idempotent=True)
def lookup_ticket(ticket: str) -> dict[str, str]:
    return {
        "ticket": ticket,
        "queue": "billing",
        "summary": "Use the duplicate-charge runbook.",
    }


@pure("ticket_prompt")
def ticket_prompt(hit: dict[str, str]) -> dict[str, str]:
    return {"queue": hit["queue"], "context": hit["summary"]}


support_reply = Reasoner(
    name="support_reply",
    model="anthropic:claude-haiku-4-5-20251001",
    system="Draft one concise support reply as JSON.",
    reply=SupportReply,
)


@flow
def triage(ticket: str) -> dict[str, str]:
    hit = lookup_ticket(ticket, retries=2, timeout_s=5)
    prompt = ticket_prompt(hit)
    answer = think(support_reply, prompt, timeout_s=10)
    return hit | answer


def fake_support_reply(value: dict[str, str]) -> SupportReply:
    return {"reply": f"{value['queue']}: {value['context']}"}


deployment = deploy(triage, tools=[lookup_ticket], reasoners=[support_reply])
result = deployment.dry_run(
    "Customer was charged twice.",
    reasoners={"support_reply": fake_support_reply},
)

print(result.value)
```

`@flow` runs once at definition time with data handles. Registered tools, registered pures, `think(...)`, `cond(...)`, `switch(...)`, `each(...)`, and `reschedule(...)` append graph steps instead of doing runtime work; `|` merges records and `h["key"]` plucks fields. `deploy(..., tools=..., reasoners=...)` freezes the tool and reasoner surface, and `dry_run(...)` executes locally with in-memory tools and deterministic fake reasoners. See the larger `@flow` examples in `examples/episode_summary_flow.py` and `examples/cluster_labeling_flow.py`.

Use `mcp_tool(server, tool)` inside `@flow` for an MCP reference. Its schemas
and behavior contract come from the frozen MCP snapshot; handle-valued keyword
arguments build its input record directly. `examples/episode_summary_flow.py`
shows snapshot-backed MCP reads and writes with a local `mcp_call` fake.



## Production secrets and MCP safety

The self-hosted control plane includes a write-only operator vault whose values
are encrypted at rest. Callers can also bind short-lived, per-run credentials to
whole-string `secret://name` MCP header references; those values travel only in
encrypted Temporal payloads and are excluded from stored run data and
projections. Before user effects, worker-side MCP preflight checks the frozen,
transitively reachable tool surface. New releases default to exact `pin`
comparison, with explicit `names` and `off` escape hatches; mid-run tool removal
or post-validation schema rejection fails terminally as typed surface drift.

See the **[control-plane guide](docs-site/content/docs/deploy/control-plane.md)**
for vault configuration, run-secret limits and binding rules, MCP policy
behavior, and the administration API.

---



## The CLI

`julep` is the developer CLI for a whole **module of agents** — "dbt for agents, terminal-native." Point it at a directory; it discovers every `@flow`/`Agent(...)`, treats each as a node in a cross-agent graph, and gives you one selection grammar across every verb:

```bash
julep ls                                  # list agents (name · kind · tags)
julep show triage                         # one agent's kind, source location, tags, calls
julep graph                               # the cross-agent DAG as Graphviz DOT
julep run triage --input '"TICKET-42"'    # execute locally, stream the trace tree
julep lint +triage                        # validate an agent and everything it depends on
julep test triage                         # run pytest for the selected agents
julep trace <run-id>                      # render a cached run's trace tree + Langfuse link
julep doctor                              # preflight: discovery, secret refs, git, Langfuse, Temporal
julep deploy triage --env staging         # freeze → publish → record in the deploy ledger
julep serve api --migrate                 # run the self-hosted FastAPI control plane
```

Selectors compose: `tag:support`, `state:modified` (Slim-CI), `+agent`/`agent+`/`@agent` graph traversal, `a,b` intersection, `--exclude`. Full reference: **[docs-site/content/docs/guides/using-the-cli.md](docs-site/content/docs/guides/using-the-cli.md)**.

For production applications, declare an explicit object instead of adding a
second discovery convention:

```python
from collections.abc import Mapping

from julep import Application, CapabilityManifest, McpSnapshot, PipelineSpec


def load_live_memory_tools_snapshot(
    environment: Mapping[str, str],
) -> McpSnapshot:
    # Use the selected deployment environment to call tools/list.
    ...

application = Application("memory", [
    PipelineSpec(
        name="episode_summary",
        flow=summary_flow,
        reasoners=(summary_reasoner,),
        capabilities=CapabilityManifest.from_file("summary-capabilities.yaml"),
        lane="summary",
        eval_packages=("prompts/episode_summary.ctx",),
        snapshot=memory_tools_snapshot,
        snapshot_source=load_live_memory_tools_snapshot,
    ),
])
```

For `julep plan`, `apply`, and application-level `status`, each
`snapshot_source` receives a read-only mapping made from the selected
environment's `[vars]` followed by `[worker_environment]` (worker values win on
duplicate names). Secret-backed worker variables are intentionally absent:
`worker_secret_environment` contains Kubernetes Secret references, not values,
and those values exist only in the worker at runtime. The callback must return
an `McpSnapshot`; pass any credential needed for schema discovery through a
non-secret control-plane mechanism rather than expecting a Secret value here.

Point `[tool.julep].application` at that object with a `module:attribute` value.
Each deployable environment also names the worker's explicit context factory;
ordinary and Secret-backed worker environment can be reconciled with the lane:

```toml
[tool.julep.env.staging]
temporal_address = "temporal-frontend.temporal.svc.cluster.local:7233"
release_store = "s3://julep-releases/julep"
worker_image = "registry.example/memory@sha256:<digest>"
worker_context_factory = "memory.worker:build_context"
worker_service_account = "julep-worker"
worker_priority_class = "julep-model-worker"
payload_encryption_secret = "temporal-payload-codec"

[tool.julep.env.staging.worker_environment]
MEMORY_TOOLS_MCP_URL = "http://memory-tools/mcp-internal"
JULEP_BUNDLE_ALLOWED_SIGNERS = "<64-hex-ed25519-public-key>"

[tool.julep.env.staging.worker_secret_environment.MEMORY_TOOLS_JWT_PRIVATE_KEY]
secret_name = "memory-tools-jwt"
key = "private-key"
```

`payload_encryption_secret` is required for application releases and names an
existing Kubernetes Secret in `kubernetes_namespace` with `keyring` and
`active-key-id` entries. The PriorityClass is optional: set
`worker_priority_class` only when shared cluster infrastructure provisions it
(the EKS demo does); omit it on ordinary clusters.

`julep plan --env staging` reports artifact, MCP-schema, Helm/KEDA, and runtime
drift; `julep apply --env staging` publishes an immutable S3-artifact store release and
reconciles one digest-pinned Helm release per lane and immutable release on a
release-specific task queue, without changing traffic;
`julep status --env staging` aggregates the release and live lane state. That
application-level status path is selected only when `[tool.julep].application` is
configured and no selector or `--exclude` is supplied; selected status queries
continue to inspect the legacy per-agent deploy ledger.

Application publishing requires a 64-hex Ed25519 seed (or a file containing
one) in `JULEP_BUNDLE_SIGNING_KEY`. In production, set the corresponding 64-hex
public key in the non-secret `JULEP_BUNDLE_ALLOWED_SIGNERS` worker environment;
`apply` rejects a configured allow-list that does not contain the publishing
key. Read-only `plan` and application-level `status` need that public allow-list
(or the private key as a local fallback). Install `julep[store,temporal]` for
S3 publication and Temporal workers, plus any pipeline-specific extras. The
control-plane host also needs authenticated `helm`, `kubectl`, and `temporal`
CLIs; `apply --publish-only` skips Helm reconciliation.

`julep worker` runs continuously from its environment contract. A positive
`--smoke-test-seconds N` verifies Temporal connectivity, polls the configured
queue for `N` seconds, drains, and exits; the default `0` keeps serving.

---



## Extras

The base install is authoring + compile only (PyYAML). Optional extras add runtime surfaces:

| Extra | `pip install --pre 'julep[...]'` | Adds |
|---|---|---|
| `temporal` | `julep[temporal]` | durable execution on Temporal (workflows, activities, worker, client helpers) |
| `dbos` | `julep[dbos]` | durable execution on DBOS / Postgres (steps, flow workflow, chaining runner) |
| `http` | `julep[http]` | native HTTP tool calls from the `callTool` activity |
| `cma` | `julep[cma]` | httpx transport for the CMA HTTP adapter |
| `mcp` | `julep[mcp]` | official MCP SDK, httpx, PyJWT, and cryptography for MCP references, snapshots, calls, and auth |
| `server` | `julep[server]` | FastAPI/Uvicorn control plane, SSE, Postgres store, Temporal gateway, cryptography, and httpx |
| `dotctx` | `julep[dotctx]` | rich `.ctx` layout (Jinja2 templates compiled into registered renderers); native `!? $env.get(...)` settings support needs no extra |
| `providers` | `julep[providers]` | multi-provider `LlmCaller` via any-llm (pair with provider extras) |
| `otel` | `julep[otel]` | OpenTelemetry span export of the projection |
| `langfuse` | `julep[langfuse]` | Langfuse OTLP/HTTP export of the projection |
| `store` | `julep[store]` | artifact distribution stores + bundle signing primitives |
| `wasm` | `julep[wasm]` | sandboxed wasm execution of bundle-sourced pures (wasmtime host) |

`julep.HAVE_TEMPORAL` reports whether the runtime is available; the package imports and compiles flows either way.

---



## Looking for Julep v1?

Julep v1 (the agents API platform) is preserved on the [`v1` branch](https://github.com/julep-ai/julep/tree/v1) and its docs at v1.docs.julep.ai. Julep 3 is a ground-up rewrite; there is no migration path — v1 and v3 are different products.

---

## pyproject.toml

```
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "julep"
version = "3.0.0rc6"
description = "Julep — durable, composable AI agents on Temporal."
readme = "README.md"
requires-python = ">=3.12"
license = { text = "Apache-2.0" }
authors = [{ name = "Julep AI" }]
keywords = ["agents", "llm", "temporal", "durable-execution", "mcp", "workflow", "julep"]
classifiers = [
    "Programming Language :: Python :: 3",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: Apache Software License",
    "Topic :: Software Development :: Libraries :: Application Frameworks",
]

# The authoring + compile path (DSL, freeze, validate, capabilities, deploy, the
# pure interpreter) depends only on PyYAML. The durable runtime, plan compilation
# inside workflows, and span export are optional extras.
dependencies = [
    "PyYAML>=6.0",
    # The Julep developer CLI console script is always installed (see
    # [project.scripts]) and imports typer at module load, so typer is a hard
    # dependency rather than an optional extra. cli/main.py also imports `click`
    # directly; recent typer resolves to the `typer-slim` distribution which does
    # NOT pull in click, so it is declared explicitly here.
    "typer>=0.12",
    "click>=8.1",
    # Reply contracts are enforced at run time, not merely used as provider hints.
    "jsonschema>=4.21",
]

[project.optional-dependencies]
# Durable execution on Temporal (workflows, activities, worker, client helpers).
temporal = ["temporalio>=1.20", "cryptography>=42"]
# Durable execution on DBOS (steps, flow workflow, chaining runner).
# dbos requires Python >=3.11; the marker keeps the extra resolvable on 3.10,
# where importing the backend raises a clear ImportError instead.
dbos = ["dbos>=2.18; python_version >= '3.11'"]
# Native tool (HTTP tool) calls from the callTool activity.
http = ["httpx>=0.24"]
# Experimental Claude Managed Agents (CMA) backend (HTTP, beta-pinned).
cma = ["httpx>=0.24"]
# Authenticated MCP streamable-HTTP clients, server verifier adapters, and
# live MCP tools/list snapshots at freeze time.
# FIXME: Upgrade to MCP 2.x ASAP; its package layout and streamable HTTP client
# API require coordinated import and compatibility updates.
mcp = ["mcp>=1.9,<2", "httpx>=0.24", "PyJWT>=2.8", "cryptography>=42"]
# FastAPI control plane for release publication, deployment routing, and runs.
server = [
    "fastapi>=0.115",
    "uvicorn>=0.30",
    "sse-starlette>=2",
    "psycopg[binary,pool]>=3.2",
    "temporalio>=1.20",
    "cryptography>=42",
    "httpx>=0.24",
]
# Rich dotctx layout (Jinja2 templates compiled into registered renderers).
dotctx = ["jinja2>=3.1"]
# Multi-provider LlmCaller via any-llm (execution/llm.py). Also install your
# provider extras alongside it, e.g. pip install 'any-llm-sdk[anthropic,openai]'.
# any-llm-sdk requires Python >=3.11; on 3.10 the LlmCaller raises a clear
# ImportError at call time instead (the marker keeps the extra resolvable).
providers = ["any-llm-sdk>=1.17; python_version >= '3.11'"]
# Multi-provider LlmCaller for projects already standardized on LiteLLM.
# The adapter imports LiteLLM lazily; core authoring remains dependency-light.
litellm = ["litellm>=1.61,<2"]
# OpenTelemetry span export of the projection.
otel = ["opentelemetry-api>=1.20", "opentelemetry-sdk>=1.20"]
# Langfuse OTLP/HTTP export of the projection.
langfuse = [
    "opentelemetry-api>=1.20",
    "opentelemetry-sdk>=1.20",
    "opentelemetry-exporter-otlp-proto-http>=1.20",
]
# Artifact distribution stores and bundle signing primitives (ed25519 lands in P2.3).
store = ["boto3>=1.34", "cryptography>=42"]
# Sandboxed wasm execution of bundle-sourced pures (wasmtime host; componentize-py is build-only/dev).
wasm = ["wasmtime>=45,<46"]
# Full test suite minus Temporal: the `temporal=off` CI matrix variant installs
# this to verify the package's no-Temporal degradation path. Mirrors `dev`
# without temporalio (cryptography is pinned explicitly so the bundle-signing
# tests run deterministically rather than relying on a transitive dependency).
test-no-temporal = [
    "mypy>=1.10",
    "pytest>=7",
    "ruff>=0.5",
    "dbos>=2.18; python_version >= '3.11'",
    "httpx>=0.24",
    "jinja2>=3.1",
    "opentelemetry-api>=1.20",
    "opentelemetry-sdk>=1.20",
    "opentelemetry-exporter-otlp-proto-http>=1.20",
    "pydantic>=2",
    "types-PyYAML>=6.0",
    "wasmtime>=45,<46",
    # TODO: Remove the MCP 1.x ceiling with the MCP 2.x compatibility upgrade.
    "mcp>=1.9,<2",
    "cryptography>=42",
    "PyJWT>=2.8",
    "fastapi>=0.115",
    "uvicorn>=0.30",
    "sse-starlette>=2",
    "psycopg[binary,pool]>=3.2",
    "typer>=0.12",
    "any-llm-sdk[anthropic,openai,gemini,groq,mistral]>=1.17; python_version >= '3.11'",
]
# Everything needed to run the full test suite (including the Temporal E2E test)
# and to drive real providers from the examples. The unit tests inject a fake
# acompletion and never import any-llm, so the SDK + its provider plugins live
# here (dev) rather than in core; end users pull the slim ``providers`` extra.
dev = [
    "julep[test-no-temporal]",
    "temporalio>=1.20",
]
# Opt-in live provider matrix. Keep OpenRouter/xAI's additional adapters out of
# the ordinary unit-test environment; these tests make billable network calls.
provider-smoke = [
    "julep[dev]",
    "any-llm-sdk[openrouter,xai]>=1.17; python_version >= '3.11'",
]

[project.urls]
Repository = "https://github.com/julep-ai/julep"
Issues = "https://github.com/julep-ai/julep/issues"

[project.scripts]
julep = "julep.cli.main:main"

[tool.setuptools.packages.find]
include = ["julep*"]

[tool.setuptools.package-data]
# The vendored wasm executor component ships in the wheel so a pip-installed
# generic worker can run bundle-sourced pures in the wasm tier without the
# build-time componentize-py toolchain. The .cwasm cache and componentize-py
# generated bindings are NOT shipped (regenerated at build / first run).
julep = ["py.typed", "execution/_wasm/*.wasm"]

[tool.pytest.ini_options]
testpaths = ["tests"]
# Tests import repo-root packages (`examples`, `scripts`, `tests.golden`), which
# only land on sys.path implicitly under `python -m pytest`. Setting pythonpath
# makes a bare `pytest` invocation collect identically.
pythonpath = ["."]
# The Temporal E2E test wraps its own asyncio loop, so no asyncio plugin mode is
# required; pure tests are synchronous.
addopts = "-q -m 'not live'"
markers = [
    "live: exercises a real provider over the network; excluded from the default run/CI",
    "provider_smoke: exercises a real model provider through a Julep Agent",
]

[tool.ruff]
target-version = "py310"
line-length = 100
# Vendored third-party WASI wheel sources (regex, pydantic-core) ship under
# _wasm/wasi_wheels/ so the env-component build can link them. They are upstream
# code, not ours to lint — exclude them exactly as mypy excludes _wasm/.
extend-exclude = ["julep/execution/_wasm/wasi_wheels"]

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]
# Existing docs and explanatory strings are intentionally prose-heavy; enforcing
# E501 now would create broad, non-behavioral churn unrelated to Phase 0.
#
# I001 and the listed UP rules are noisy on the current package: they would
# mostly reshuffle public re-export blocks or modernize annotations/imports
# across runtime modules. Keep those for a later formatting-only pass.
# UP045 = Optional[X] -> X | None; ruff 0.15 split it out of UP007, so it must be
# listed explicitly to defer annotation modernization with the rest.
ignore = ["E501", "I001", "UP007", "UP015", "UP035", "UP037", "UP045"]

[tool.ruff.lint.per-file-ignores]
# Public API re-exports are intentionally imported for package consumers.
"julep/__init__.py" = ["F401"]

[tool.mypy]
python_version = "3.10"
packages = ["julep"]
strict = true
show_error_codes = true
warn_unused_ignores = true
warn_return_any = true
# julep/execution/_wasm holds the w

... (truncated, 967 more characters)
```

## Top-level layout

- .github/ (dir, 3 files, ~325 lines)
- .gitignore (~64 lines)
- CHANGELOG.md (~151 lines)
- CONTRIBUTING.md (~107 lines)
- docs/ (dir, 31 files, ~16614 lines)
- docs-site/ (dir, 74 files, ~20585 lines)
- examples/ (dir, 34 files, ~5286 lines)
- FEEDBACK.md (~325 lines)
- infra/ (dir, 16 files, ~2030 lines)
- julep/ (dir, 158 files, ~66128 lines)
- LICENSE (~201 lines)
- pyproject.toml (~220 lines)
- README.md (~242 lines)
- scripts/ (dir, 7 files, ~679 lines)
- spikes/ (dir, 25 files, ~2850 lines)
- tests/ (dir, 315 files, ~73122 lines)
- TODOS.md (~169 lines)
- tooling/ (dir, 28 files, ~1463 lines)

