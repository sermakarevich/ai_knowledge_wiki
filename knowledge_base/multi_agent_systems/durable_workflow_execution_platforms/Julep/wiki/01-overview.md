> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Julep builds agents as composable, durable dataflows that crash and resume, retry safely, and explain every step (01-overview.md:9).
## Key points
- Julep models agents as composable, durable dataflows instead of ad-hoc loops, with crash-and-resume, safe retries, per-step explanation via a derived projection, and denial of unallowed tool calls (01-overview.md:11).
- The primary authoring surface is define-by-construction `@flow`, where Python names graph steps and registered tools, pures, reasoners, branches, fan-out, retries, and timeouts compile to a frozen wire-format IR (01-overview.md:11).
- The pure core stays dependency-free while the Temporal layer is optional (01-overview.md:11).
- `@flow` runs once at definition time with data handles, appending graph steps via registered tools/pures, `think(...)`, `cond(...)`, `switch(...)`, `each(...)`, `reschedule(...)`, with `|` merging records and `h["key"]` plucking fields (01-overview.md:86).
- `deploy(..., tools=..., reasoners=...)` freezes the tool and reasoner surface and `dry_run(...)` executes locally with in-memory tools and deterministic fake reasoners (01-overview.md:86).
- The developer CLI `julep` manages a whole module of agents, discovering every `@flow`/`Agent(...)` as nodes in a cross-agent graph with one selection grammar across verbs (01-overview.md:116).
- Production MCP safety uses a write-only operator vault with encryption at rest, short-lived per-run `secret://name` header references, and worker-side preflight against the frozen transitively reachable tool surface defaulting to exact `pin` comparison (01-overview.md:97-104).
---
## Project definition
Julep is "durable, composable AI agents. Flows that crash and resume, retry safely, and explain every step." (01-overview.md:9).

Define-by-construction `@flow` is the primary authoring surface: "ordinary Python names graph steps while registered tools, pures, reasoners, branches, fan-out, retries, and timeouts compile to the same frozen wire-format IR" (01-overview.md:11).

## Install
Base install command (01-overview.md:19-23):

```bash
pip install --pre julep
```

Julep 3 ships as a release candidate, so `--pre` is required until `3.0.0` is final (01-overview.md:23). The base install is authoring + compile only (`PyYAML`) (01-overview.md:229).

## Quickstart
Runs as a normal Python script with no API key in 10 minutes (01-overview.md:31):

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
```

Key quickstart mechanics, verbatim (01-overview.md:86):

```python
deployment = deploy(triage, tools=[lookup_ticket], reasoners=[support_reply])
result = deployment.dry_run(
    "Customer was charged twice.",
    reasoners={"support_reply": fake_support_reply},
)
```

`@tool` uses exact parameters `effect="read"` and `idempotent=True` (01-overview.md:43); `@pure` uses `"ticket_prompt"` (01-overview.md:51); `Reasoner` uses `name`, `model`, `system`, `reply` (01-overview.md:57-62); tool call uses `retries=2, timeout_s=5` and `think(...)` uses `timeout_s=10` (01-overview.md:67-69); `|` merges records and `h["key"]` plucks fields (01-overview.md:86). Larger `@flow` examples live in `examples/episode_summary_flow.py` and `examples/cluster_labeling_flow.py` (01-overview.md:86). MCP references use `mcp_tool(server, tool)` inside `@flow`, with schemas and behavior from the frozen MCP snapshot and handle-valued keyword arguments building the input record directly (01-overview.md:88-91).

## Production secrets and MCP safety
The self-hosted control plane includes a write-only operator vault with values encrypted at rest (01-overview.md:97-98). Callers bind short-lived per-run credentials to whole-string `secret://name` MCP header references; values travel only in encrypted Temporal payloads and are excluded from stored run data and projections (01-overview.md:98-101). Worker-side MCP preflight checks the frozen, transitively reachable tool surface before user effects (01-overview.md:101-102). New releases default to exact `pin` comparison with explicit `names` and `off` escape hatches; mid-run tool removal or post-validation schema rejection fails terminally as typed surface drift (01-overview.md:102-104). Guide: `docs-site/content/docs/deploy/control-plane.md` (01-overview.md:106-108).

## The CLI
`julep` is the developer CLI for a whole module of agents — "dbt for agents, terminal-native" (01-overview.md:116). Commands (01-overview.md:118-129):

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

Selectors compose: `tag:support`, `state:modified` (Slim-CI), `+agent`/`agent+`/`@agent` graph traversal, `a,b` intersection, `--exclude` (01-overview.md:131). Full reference: `docs-site/content/docs/guides/using-the-cli.md` (01-overview.md:131).

For production applications, declare an explicit `Application` object with `CapabilityManifest`, `McpSnapshot`, and `PipelineSpec` entries naming `name`, `flow`, `reasoners`, `capabilities`, `lane`, `eval_packages`, `snapshot`, `snapshot_source` (01-overview.md:136-160). Each `snapshot_source` receives a read-only mapping from the selected environment's `[vars]` followed by `[worker_environment]` (worker wins on duplicates); secret-backed worker variables are absent because `worker_secret_environment` holds Kubernetes Secret references, not values (01-overview.md:162-169). Point `[tool.julep].application` at a `module:attribute` value; each deployable environment names the worker's explicit context factory via `worker_context_factory` (01-overview.md:171-173). Example staging config keys: `temporal_address`, `release_store`, `worker_image`, `worker_context_factory`, `worker_service_account`, `worker_priority_class`, `payload_encryption_secret`, `[worker_environment]` entries `MEMORY_TOOLS_MCP_URL` and `JULEP_BUNDLE_ALLOWED_SIGNERS` (01-overview.md:175-192). `payload_encryption_secret` names an existing Kubernetes Secret with `keyring` and `active-key-id` entries and is required for application releases (01-overview.md:194-196).

`julep plan --env staging` reports artifact, MCP-schema, Helm/KEDA, and runtime drift; `julep apply --env staging` publishes an immutable S3-artifact store release and reconciles one digest-pinned Helm release per lane without changing traffic; `julep status --env staging` aggregates release and live lane state (01-overview.md:200-205). Application-level status applies only when `[tool.julep].application` is configured and no selector or `--exclude` is supplied (01-overview.md:205-207). Publishing requires a 64-hex Ed25519 seed in `JULEP_BUNDLE_SIGNING_KEY` with the matching 64-hex public key in non-secret `JULEP_BUNDLE_ALLOWED_SIGNERS` (01-overview.md:209-214). Install `julep[store,temporal]` for S3 publication and Temporal workers; the control-plane host needs authenticated `helm`, `kubectl`, and `temporal` CLIs, and `apply --publish-only` skips Helm reconciliation (01-overview.md:214-217). `julep worker` runs continuously; `--smoke-test-seconds N` verifies Temporal connectivity and polls for `N` seconds, with default `0` meaning keep serving (01-overview.md:219-221).

## Extras
Optional extras add runtime surfaces to the base install (01-overview.md:229):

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

`julep.HAVE_TEMPORAL` reports runtime availability; the package imports and compiles flows either way (01-overview.md:246).

## Version note and macro components
Julep v1 is preserved on the `v1` branch with docs at v1.docs.julep.ai; Julep 3 is a ground-up rewrite with no migration path (01-overview.md:254). Macro components listed for the repo: `.github/`, `docs/`, `docs-site/`, `examples/`, `infra/`, `julep/`, `scripts/`, `spikes/`, `tests/`, `tooling/`, `top-level-files/` (01-overview.md:260-270). No truncated files were noted in this chunk.

**Covers:** README install/quickstart/CLI/extras (01-overview.md:17-254); `examples/episode_summary_flow.py`, `examples/cluster_labeling_flow.py` (01-overview.md:86-91); `docs-site/content/docs/deploy/control-plane.md`, `docs-site/content/docs/guides/using-the-cli.md` (01-overview.md:106-131); macro-component directories `.github/`, `docs/`, `docs-site/`, `examples/`, `infra/`, `julep/`, `scripts/`, `spikes/`, `tests/`, `tooling/`, `top-level-files/` (01-overview.md:260-270)
