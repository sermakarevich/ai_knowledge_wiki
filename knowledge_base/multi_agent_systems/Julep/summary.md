# Technical Analysis: julep-ai/julep

**Repository:** https://github.com/julep-ai/julep
**Version analyzed:** 3.0.0rc4 (pre-release; rename target 3.0.0rc1, PyPI `julep` previously 2.21.0)
**Date:** 2026-10-08
**Wiki:** [[index]]

## 1. Overview

Problem space: ad-hoc LLM agent loops (Python scripts calling tools and models in a `while True` loop) lack crash recovery, retry safety, per-step auditability, and enforcement of which tools a controller may call. Failures lose intermediate state, retries double-apply writes, and prompts/tools drift without detection.

How the repo addresses it: Julep models agents as composable, durable dataflows that crash and resume, retry safely, and explain every step (01-overview.md:9). Authoring is define-by-construction `@flow` where Python names graph steps and registered tools, pures, reasoners, branches, fan-out, retries, and timeouts compile to a frozen wire-format IR (01-overview.md:11). The pure core stays dependency-free while the Temporal layer is optional (01-overview.md:11). `deploy(..., tools=..., reasoners=...)` freezes the tool and reasoner surface and `dry_run(...)` executes locally with in-memory tools and deterministic fake reasoners (01-overview.md:86). Production adds a write-only operator vault, frozen MCP surface preflight defaulting to exact `pin` comparison, and a FastAPI control plane (01-overview.md:97-104).

Primary user: Python agent builder shipping multi-step tool-using agents to durable infrastructure, plus the platform operator who runs Temporal workers, artifact stores, and Helm/KEDA lanes.

## 2. High-Level Architecture

```
authoring DSL (@flow / Agent / combinators)
  │  julep/dsl.py, julep/define.py, julep/typed.py
  ▼
freeze + validate + capability/race admission
  │  julep/freeze.py, julep/validate.py, julep/capabilities.py, julep/derived.py
  ▼
deploy artifact (flowJson + manifestJson + snapshot) ──► artifact store (S3 / LocalDir / CAS)
  │  julep/deploy.py, julep/bundle.py                              │
  ▼                                                                ▼
execution backends: Temporal workflows/activities ◄── bundle_worker resolves + verifies bundle
  │  julep/execution/harness.py, julep/execution/worker.py         │
  │  julep/execution/dbos_backend.py (DBOS)                        │
  │  julep/execution/interpreter.py + InMemoryEnv (local/dry_run)  │
  ▼
derived observability: projection (per-run) + trajectory (cross-run) ──► OTel / Langfuse / SSE / CLI trace
   julep/projection.py, julep/trajectory.py, julep/execution/otel.py, julep/server/*
```

Data-flow narrative:

1. Author: `@tool(effect=..., idempotent=...)` (julep/agent.py:992-999), `@pure(name)` (julep/purity.py), and `Reasoner(name, model, system, reply)` declare capabilities; `@flow` / `Agent(...)` / combinators (`seq`, `par`, `each`, `alt`, `iter_up_to`, `stage`, `app`, derived `race`/`hedge`/`quorum`/`map_reduce`) build a `Node` IR tree doing no IO (julep/dsl.py:12401-12407).
2. Compile: `freeze` assigns deterministic position ids (`$`, `$.L`, `$.R.B`) and content hashes tools/pures (julep/transforms.py:32604-32616); `validate` rejects unregistered pures and malformed graphs; capability deny-by-default and `check_race_admission` gate `deploy` (julep/derived.py:10410-10414).
3. Distribute: `Deployment.publish(store, signing_key=...)` writes a content-addressed signed bundle (manifest + `flowJson` + pure source + detached signature) to S3/LocalDir/CAS; worker resolves `JULEP_BUNDLES` against `JULEP_BUNDLE_ALLOWED_SIGNERS` fail-closed (tooling/k3d-cad-demo/publish.py:397-405, tooling/eks-cad-demo/publish.py:62-69).
4. Execute: Temporal `FlowWorkflow`/`AgentWorkflow`/child-`FlowWorkflow` walks frozen IR; `callTool`/`invokeReasoner`/`compilePlan`/`resolveSubflow` are activities; DBOS maps segments to fresh workflows; local uses the deterministic interpreter with injected `Env` (julep/execution/__init__.py:13050-13061). Continuation segments chain via `__continue__` / `run_chained(max_segments=1000)` (julep/continuation.py:8399-8407).
5. Observe: `PLANNED`/`DID`/`FAILED` projection events with `value_ref=val:sha256[:32]` feed `InMemoryProjection` (tests), `PostgresProjection` (production), and `to_otel_spans` export; Temporal history remains the source of truth, projection is derived (docs-site/content/docs/deploy/operations.md:2100).

Persistent state lives in: Temporal history (durable source of truth), Postgres execution/projection store (`JULEP_EXECUTION_STORE_DSN`), S3/CAS artifact/release store (`JULEP_ARTIFACT_STORE_URL`), operator secret vault (Postgres `secrets` table), deploy ledger `.julep/deploys/<env>.json` (tracked), and local run cache `.julep/runs/` (gitignored).

## 3. The Flow Abstraction

Central concept is the Flow: a typed, freezable dataflow graph (`Node` IR) plus its capability manifest. Representation: structural `Op` tree (`prim, ident, arr, seq, par, each, alt, iter_up_to, eval_plan, app, loop`) annotated with cost `Shape`, `Effect`, `Idempotency`, `ContextScope`, and retry/batch annotations (julep/ir.py, julep/kinds.py:24329-24444, julep/dsl.py:12398-12735).

Named kinds/types with file:line:

- `Shape` cost lattice cheapest-first `Pipeline < Dataflow < Branching < Feedback < Staged < Agent` in `julep/kinds.py:24345-24357`; join is max, empty join is `Pipeline` (julep/shapes.py:30970-31081).
- `Effect: read, write, external, dangerous` and `Idempotency: required, native, best_effort, none` (`none` = unsafe to blindly retry) in `julep/kinds.py:24403-24418`; `RACE_SAFE_EFFECTS={READ}`, `RACE_SAFE_IDEMPOTENCY={NATIVE, REQUIRED}` (julep/kinds.py:24438-24443).
- `ContextScope: none, local, summary, whole_session`, always explicit (julep/kinds.py:24421-24427); `SummaryPolicy: result_only, compressed_trace, full_child_ref` across the `Sub` Joined firewall (julep/kinds.py:24430-24435).
- `ToolContract(effect, idempotency)` (julep/contracts.py:8472-8477); `EnforcementMode: strict, dev` with `"prod"` coerced to `STRICT` (julep/kinds.py:24360-24372).
- `Decision: finish, escalate, call, call_many, sub, controller_error` with `interpret_reasoner_reply(reply, *, strict=True, native_tools=False)` mapping the closed reply envelope (`tool+input | sub+input | output | done+output | escalate`, `AGENT_REPLY_SCHEMA`, julep/agent_loop.py:687-733, julep/agent_loop.py:11223-11331).
- `PipelineSpec(name, flow, reasoners, capabilities, lane, eval_packages, snapshot, snapshot_source, tools, execution_policy)`; `snapshot` vs `tools` exclusive, `lane` matching `^[a-z0-9](?:[-a-z0-9_.]{0,61}[a-z0-9])?$` (julep/deploy.py:1375-1386, julep/deploy.py:1354-1399).
- `Result` terminal dict with `output, status, ok (status=='done'), trace, cost, rounds, reason, prod_gap` (julep/result.py:27521-27565); QoS tiers `PRIORITY, STANDARD, FLEX | BATCH` (async boundary) in `julep/qos.py:26822-26838`.

Key queries (verbatim semantics from `julep/dsl.py:12503-12514`): "`call()`: A bare string is shorthand for `native`; pass `mcp` for MCP tools." Node ids are provisional per-process counters reassigned to deterministic paths by `freeze`, so reuse across two places is fine. Shapes are derived, never declared. Two shape reads exist: `surface_shape` (parent scheduler view, `Sub` opaque as one `Pipeline`) and `closed_shape` (budgeting/admission, `Sub` reveals `contract.shape`); floors `par>=Dataflow, alt>=Branching, iter_up_to>=Feedback, eval_plan==Staged, app==Agent, loop==Agent` (julep/shapes.py:30970-30981).

## 4. LLM / External Service Integration

Providers go through `LlmCaller` via `any-llm` (`julep[providers]` extra) plus native HTTP (`julep[http]`), CMA transport (`julep[cma]`), and MCP (`julep[mcp]` with official MCP SDK, httpx, PyJWT, cryptography). Model addressing is `provider:model` strings, e.g. `anthropic:claude-haiku-4-5-20251001` (01-overview.md:57-62), `openai:gpt-4o-mini`, `groq:llama-3.3-70b-versatile`, `gemini:gemini-2.5-flash` (examples/multi_provider_agent.py:2975-2980), `anthropic:claude-sonnet-5` (examples/episode_summarizer/flow.py:1475-1476). dotctx packages pin `model: anthropic:claude-haiku-4-5-20251001` with `temperature`, `reasoning_effort`, `output_retries`, `max_rounds`, `prompt_cache`, `max_tokens` (examples/dotctx/ticket_triage/settings.yaml:642-658, examples/dotctx/issue_dedup/settings.yaml:571-586).

Required vs optional calls: no LLM call is required to author, freeze, validate, or `dry_run` — `dry_run(..., reasoners={"support_reply": fake_support_reply})` runs keyless with deterministic fakes (01-overview.md:72-78). Live `think(reasoner, ...)` / `Agent` controller steps require one reachable provider. MCP tools require a frozen snapshot (`snapshot_from_listings`, `mcp_tool(server, tool)`) and pass worker-side preflight; new releases default to exact `pin` comparison (`pin`/`names`/`off`, 01-overview.md:102-104). HTTP tools, WASM pures, Langfuse/OTel export, and Batch-API dispatch are optional.

Env vars: `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GROQ_API_KEY`, `GEMINI_API_KEY` (provider keys, ambient reads replaced by explicit Yglu env binding in mem-mcp plans); `EPISODE_SUMMARIZER_MODEL` / `EPISODE_ONE_LINER_MODEL` (example overrides); `LANGFUSE_HOST`, `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` (spikes/langfuse_otlp/spike.py:1); `JULEP_API_URL` / `JULEP_API_KEY`, `JULEP_ARTIFACT_STORE_URL` / `JULEP_BLOB_STORE_URL`, `JULEP_BUNDLE_SIGNING_KEY` / `JULEP_BUNDLE_ALLOWED_SIGNERS`, `TEMPORAL_ADDRESS` / `TEMPORAL_NAMESPACE` / `TEMPORAL_TASK_QUEUE`, `TEMPORAL_API_KEY`, `TEMPORAL_TLS`, `TEMPORAL_PAYLOAD_KEYS`, `JULEP_VAULT_KEYS`, `JULEP_WORKER_SECRET_ALLOWLIST`, `JULEP_WASM_ENABLED` / `JULEP_WASM_FUEL` / `JULEP_WASM_CACHE_DIR` / `JULEP_WASM_EPOCH_MS` (01-overview.md:175-217, 04-docs-site control-plane table).

## 5. The Deploy-to-Execute Pipeline

Primary workflow is author → freeze → deploy → run (durably) → observe. Step by step (every function with file:line):

1. Declare capabilities: `@tool(fn, *, effect="write", idempotent=False, name=None)` in `julep/agent.py:992-999` (`_ALLOWED_EFFECTS=read,write,external,dangerous`, `julep/agent.py:682,799-804`); `@pure(name)` in `julep/purity.py:26749-26761` lowering to `dsl.arr(name)`; `Reasoner(name, model, system, reply)` with optional `reasoning_effort/output_retries/prompt_cache/skills`.
2. Author graph: `@flow` in `julep/define.py` (define-by-construction `Handle`, `Graph`, `FlowDef`, `BoundFlow`); combinators `call(ref_or_name, *, ctx, ann)` / `think(reasoner, *, ctx, ann)` / `native(name)` / `mcp(server, tool)` in `julep/dsl.py:12401-12407`; derived `race/hedge/quorum/map_reduce/emit/recv` in `julep/derived.py:10398-10408`; `Flow(X >> Y)` via `dsl.seq` left-fold in `julep/typed.py:33013-33080`.
3. Freeze: `freeze(node)` in `julep/freeze.py` reassigns deterministic ids (`normalize_ids` in `julep/transforms.py:32604-32616`) and content-hashes tools/pures; `snapshot_from_listings(...)` / `snapshot_from_tools(...)` in `julep/deploy.py` freezes MCP/native surfaces.
4. Validate and admit: `validate(node, registry)` in `julep/validate.py` (rejects unregistered `pure`, ill-shaped graphs); capability deny-by-default in `julep/capabilities.py`; staged-plan firewall `admit_plan` (bounded `closed_shape<=Feedback`, granted tools only, fits budget) raising `PlanRejected` in `julep/staged.py:31400-31421` (called by `compilePlan` activity); `check_race_admission` in `julep/derived.py:10410-10414` as a blocking `deploy` gate.
5. Deploy/publish: `deploy(flow, tools=[...], reasoners=[...])` in `julep/deploy.py` (freezes, validates, enforces, admits); `Deployment.publish(store, signing_key=...)` in `julep/bundle.py` / `julep/app_deploy.py` writes the signed bundle; `Deployment.dry_run(input, reasoners={...})` executes locally via `interpret(node, env)` in `julep/execution/interpreter.py` with `InMemoryEnv`/`InMemoryProjection`; `prepare_local_pipeline(...)` / `LocalPipeline.arun/run` in `julep/local.py` for embedded use.
6. Run durably: `run_flow(client, flow_json, manifest_json, task_queue=)` / `AGENT.deploy(client, ...)` start Temporal `FlowWorkflow`/`AgentWorkflow` (child-`FlowWorkflow` for `Sub` behind Joined firewall, `julep/execution/harness.py`, `julep/execution/worker.py:106-113`); activities `verifyPures, callTool, invokeReasoner, compilePlan, resolveSubflow, resolveAgentSpec, resolveRuntimeCapabilities`; DBOS path `run_flow_dbos(flow_json, manifest_json, session_id, input, queue)` in `julep/execution/dbos_backend.py` (rejects race/hedge/quorum and `app` at dispatch via `assert_dbos_executable`); human gates wait on `submitHuman` with `openGates`/`projection` queries; batch reasoners rendezvous via `submit_debounced` into `DebounceCollector`/`BatchCollector`/`BatchPoll`.
7. Observe/reconcile: `trace_id_for(run_id)` / `span_id_for(cid)` + `to_otel_spans` in `julep/projection.py:26200-26508` and `export_run_to_langfuse` in `julep/execution/langfuse.py`; `julep plan/apply/status --env` publishes immutable S3 releases and reconciles one digest-pinned Helm release per lane (01-overview.md:200-205).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `julep/__init__.py` | ~369 | Public re-export surface (`kinds`, `dsl`, `derived`, `deploy`, `agent`, `execution`); `HAVE_TEMPORAL`/`HAVE_DBOS` flags |
| `julep/dsl.py` | ~337 | Core authoring combinators (`call`, `think`, `native`, `mcp`, `seq`, `par`, `each`, `alt`, `iter_up_to`, `stage`, `app`, `sub`); `Node` builders, no IO |
| `julep/define.py` | large | Define-by-construction frontend (`@flow`, `Handle`, `Graph`, `FlowDef`, `BoundFlow`, `cond`/`switch`/`reschedule`); `DefineError` teaching errors |
| `julep/ir.py` | large | Frozen wire-format IR (`Op`, `Node`, `ThinkStep`, `ToolRef`, `ChannelRef`, contract serialization) |
| `julep/kinds.py` | ~131 | `Shape`, `Effect`, `Idempotency`, `ContextScope`, `SummaryPolicy`, `EnforcementMode`, race-safe sets |
| `julep/freeze.py` + `julep/transforms.py` | medium | Deterministic id assignment, content hashing, `detect_cycles`, `normalize_ids` |
| `julep/validate.py` + `julep/capabilities.py` + `julep/contracts.py` | large | Well-formedness, deny-by-default grants, MCP annotation→contract mapping, content-hash manifest |
| `julep/deploy.py` + `julep/bundle.py` + `julep/app_deploy.py` | large | `deploy`, `Deployment` (dry_run/publish/run), `PipelineSpec`, bundle signing/verification |
| `julep/execution/interpreter.py` + `julep/execution/__init__.py` | large | Engine-agnostic `interpret` over injected `Env`; Temporal/DBOS name lazy resolution |
| `julep/execution/harness.py` + `julep/execution/worker.py` + `julep/execution/activities.py` | large | Temporal workflows, activities, `WorkerContext`, human-gate/batch rendezvous, `build_worker`/`run_worker` |
| `julep/execution/dbos_backend.py` | medium | DBOS-on-Postgres backend (`run_flow_dbos`, `run_agent_dbos`, chaining runner, dispatch rejections) |
| `julep/agent.py` + `julep/agent_loop.py` + `julep/turn.py` | large | `Agent` facade, `@tool`, bounded controller loop, `interpret_reasoner_reply`, budget/cost accounting |
| `julep/projection.py` + `julep/trajectory.py` | ~300 each | Derived observability: `PLANNED`/`DID`/`FAILED` pomset view, `InMemory`/`Postgres` sinks, cross-run stitching |
| `julep/server/*` + `julep/cli/*` | large | FastAPI control plane (`artifacts`, `deployments`, `runs`, `releases`, `secrets`, `health`, SSE) and ~30 CLI verbs |
| `julep/mcp_snapshot.py` + `julep/mcp_auth.py` + `julep/secrets.py` | medium | Frozen MCP snapshots, `secret://` resolution chain, worker preflight, `pin`/`names`/`off` drift checks |
| `julep/staged.py` + `julep/qos.py` + `julep/execution/policy.py` | medium | Bounded staged plans with leaf costs, QoS ladder (`PRIORITY/STANDARD/FLEX/BATCH`), `ExecutionPolicy` timeouts/retries |
| `examples/cluster_labeling_flow.py`, `examples/episode_summary_flow.py`, `examples/episode_summarizer/flow.py` | 200–900 each | Canonical batch MCP flows: snapshot-read → bounded `each(max_parallel=2..3)` → compare-and-swap write |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `PyYAML` | base install only | Authoring + compile (config/dotctx YAML) |
| `temporalio` | `>=1.7` (core); CI pins `==1.20.0` for minimum matrix | Durable execution (workflows, activities, worker, client helpers); optional via `julep[temporal]` |
| `dbos-transact` (`dbos`) | `>=2.18` | Durable execution on DBOS/Postgres; optional via `julep[dbos]` |
| `typer` | `>=0.12` | Developer CLI (`julep`/`ca` porcelain); `cli` extra |
| `wasmtime` | `>=45,<46` (host `45.0.0` proven) | Sandboxed WASM execution of bundle-sourced pures; `julep[wasm]` |
| `componentize-py` | `==0.23.0` (spike toolchain) | Build CPython-on-WASI component (`--stub-wasi`); spike build only |
| `any-llm-sdk` (+ `any-llm`) | pinned `1.17.0` on reviewed path | Multi-provider `LlmCaller` (`anthropic`, `openai`, `groq`, `gemini` provider extras); `julep[providers]` |
| `httpx` | (via `http`/`cma`/`mcp` extras) | Native HTTP tool calls (`callTool`), CMA transport, MCP calls |
| `mcp` (official SDK) + `PyJWT` + `cryptography` | (via `julep[mcp]` / `julep[server]`) | MCP refs, snapshots, calls, Ed25519/JWT auth, bundle signing, payload encryption |
| `fastapi` + `uvicorn` | (via `julep[server]`) | Self-hosted control plane, SSE, Postgres store, Temporal gateway |
| `jinja2` | (via `julep[dotctx]`) | Rich `.ctx` layout (Jinja2 templates compiled into registered renderers) |
| `opentelemetry-exporter-otlp-proto-http` / `opentelemetry-api` / `opentelemetry-sdk` | `>=1.20` | OTel span export of the projection; `julep[otel]` |
| `langfuse` (OTLP/HTTP) | (via `julep[langfuse]`) | Langfuse run/DAG/LLM export (`export_run_to_langfuse`) |
| `boto3` (store) | (via `julep[store]`) | S3 artifact/release CAS + bundle signing primitives |
| `fumadocs-core` / `fumadocs-mdx` / `fumadocs-ui` | `16.13.0` / `15.2.0` / `16.13.0` | Docs site collections/rendering (`docs-site/package.json:9243`) |
| `next` / `react` | `16.2.12` / `^19.2.4` | Docs-site static-export app (`output: 'export'`) |
| `yglu` | optional-extra only, lazy import | `settings.yaml` evaluation with explicit env binding (mem-mcp plans) |

Python floor is `>=3.10` (core) / `3.12` in CI lint/test images; docs-site Node is `20`.

## 8. CLI / Usage Surface

Entry points: `pip install --pre julep` (base = authoring + compile only); `pip install --pre 'julep[temporal,dbos,http,cma,mcp,server,dotctx,providers,otel,langfuse,store,wasm]'` for runtimes; single console script `julep → julep.cli.main:main`; `julep.HAVE_TEMPORAL` / `julep.HAVE_DBOS` report backend availability. Demos run as plain scripts (`uv run --no-sync python -m examples.episode_summarizer.flow` keyless; live needs `ANTHROPIC_API_KEY` + `temporal` CLI + Postgres).

Commands (`julep ls/show/graph/run/lint/test/trace/doctor/deploy/plan/apply/serve/worker/artifact/chat/...`):

| Command | Effect |
|---|---|
| `julep ls [SEL]` | List agents (name · kind · tags) via AST scan, no import |
| `julep show <agent>` | One agent: kind, source location, tags, cross-agent calls |
| `julep graph [SEL]` | Cross-agent DAG as Graphviz DOT |
| `julep run <agent\|path.ctx> [--input JSON] [--env]` | Freeze and execute locally/remotely, stream trace tree; `Deployment.dry_run` equivalent |
| `julep lint [SEL] [--fail-severity]` | Structural validation with named diagnostics |
| `julep test [SEL] [--dry-run]` | `pytest -k <agent names>` for selected agents |
| `julep trace <run-id>` | Render cached run trace tree + Langfuse link |
| `julep doctor` | Preflight: discovery, secret refs, git, Langfuse, Temporal |
| `julep deploy <SEL> --env <name>` | Freeze → publish bundle → record in `.julep/deploys/<env>.json` |
| `julep plan/apply/status --env <name>` | App-level immutable S3 release, per-lane Helm reconcile, drift/status (exit 3 on drift) |
| `julep serve api [--host --port --migrate --local --context-factory]` | Run FastAPI control plane (durable or service-free local; `--local` forbids `--migrate`) |
| `julep worker [--smoke-test-seconds N]` | Run Temporal worker continuously (`0` = serve); Helm smoke uses `3` |
| `julep chat <agent>` | Local session REPL; `julep dev up` brings supervised local stack |

Selection grammar (one grammar across verbs): `triage` (name), `tag:support`, `path:agents/*.py`, `state:modified` (vs git HEAD), `result:fail`, space-union / comma-intersection, `--exclude EXPR`, `+triage`/`triage+`/`+triage+` (+depth `2+triage`), `@triage` (downstream closure + its upstream).

Env-var table (operator):

| Var | Meaning |
|---|---|
| `JULEP_API_KEYS` / `JULEP_EXECUTION_STORE_DSN` / `JULEP_ARTIFACT_STORE_URL` | Control-plane auth, Postgres store DSN, artifact CAS URL |
| `TEMPORAL_ADDRESS` / `TEMPORAL_NAMESPACE` / `TEMPORAL_TASK_QUEUE` / `TEMPORAL_API_KEY` / `TEMPORAL_TLS` | Worker/gateway dialing; Helm `values.yaml` defaults `temporal-frontend.temporal.svc.cluster.local:7233` / `default` / `julep` |
| `TEMPORAL_PAYLOAD_KEYS` / `TEMPORAL_PAYLOAD_KEY_ID` (`keyring`, `active-key-id` Secret keys) | AES-256-GCM payload codec keyring; required for application releases |
| `JULEP_BUNDLE_SIGNING_KEY` (64-hex Ed25519 seed) / `JULEP_BUNDLE_ALLOWED_SIGNERS` (64-hex pubkey) / `JULEP_BUNDLES` | Bundle publish/sign and worker fail-closed verify |
| `WORKER_CONTEXT_FACTORY` (required) / `WORKER_HEALTH_PORT` / `WORKER_GRACEFUL_SHUTDOWN_S` | Worker entrypoint wiring; probes `/healthz`, `/readyz` |
| `JULEP_VAULT_KEYS` / `JULEP_VAULT_KEY_ID` / `JULEP_WORKER_SECRET_ALLOWLIST` / `JULEP_SECRET_<NAME>` | Operator vault ring, worker read allowlist, env fallback in `SecretResolver` chain |
| `JULEP_WASM_ENABLED` (`1`/`0`) / `JULEP_WASM_FUEL` (`2000000000`) / `JULEP_WASM_EPOCH_MS` / `JULEP_WASM_CACHE_DIR` | WASM tier kill-switch, instruction budget, wall-clock backstop, compile cache |

Config: `[tool.julep]` / `julep.toml` keys `src`, `exclude`, `tags`, `gates.fail_severity`, `application` (`module:attribute`), `llm_caller`, `mcp.servers.<id>`, `pipeline.<name>` (+`policy.reasonerMaxAttempts`), `env.<name>.{temporal_address, temporal_namespace, task_queue, artifacts, release_store, worker_image, kubernetes_namespace, worker_context_factory, payload_encryption_secret, queues, worker_environment, worker_secret_environment}`; env overrides `[server]` overrides `[tool.julep.server]`; `[tool.julep.redaction] key_patterns/path_patterns/disable_default` or `JULEP_REDACTION` JSON (env wins).

## 9. Extensibility Points

- New tool capability: `@tool(effect="read|write|external|dangerous", idempotent=...)` in `julep/agent.py:992-999`; wire `WorkerContext(tool_urls={name: url}, ...)` and grant it in `CapabilityManifest` / `PipelineSpec.capabilities`; MCP tools via `mcp(server, tool)` + `snapshot_from_listings` in `julep/deploy.py`.
- New pure transform: `@pure("dotted.name")` / `register_pure_with_source` in `julep/purity.py`; baked `std.*` in `julep/std.py:31712-31794` (`std_merge`, `std_pluck`, `std_init`, `std_assign`, `std_collect`, `std_pack`); bundle pures default to WASM, opt into native venv via `JULEP_PURE_NATIVE_DEPS`.
- New reasoner/model: `Reasoner(name, model="provider:model", system=..., reply=Type|schema, reasoning_effort=..., prompt_cache=..., skills=[...])`; custom prompt via registered renderer (`system_render`, `Registry.register_renderer`, `rendered_reasoner_for` at `invokeReasoner`); skills as `skill/<name>@v<hash12>` sidecars in `julep/skills.py` resolved from `<pkg>.ctx/skills/<name>/SKILL.md`.
- New control combinator: sugar over core `Op` in `julep/derived.py` (e.g. `switch_on` over `switch`); core op changes require `julep/ir.py` + `julep/freeze.py` + `julep/shapes.py` + `julep/execution/interpreter.py` + both envs + golden regeneration (`python -m tests.golden.regenerate --update`).
- New backend/effect: implement `Env` protocol in `julep/execution/effects.py` / `julep/execution/env_builder.py` and thread through `interpret`; DBOS/Temporal dispatch gates in `julep/execution/dbos_backend.py` / `julep/execution/harness.py`.
- New deploy target/CLI verb: `julep/cli/*.py` porcelain over `julep/app_deploy.py` + ledger in `.julep/deploys/`; new server route in `julep/server/routes/{artifacts,deployments,runs,releases,secrets}.py` with `require_admin`/`require_worker` roles in `julep/server/auth.py`.
- New observability sink: `ProjectionSink`/`TeeStore` in `julep/projection.py`, `SpanData` + `to_otel_spans`, exporter in `julep/execution/otel.py` / `julep/execution/langfuse.py` (always outside the workflow).

## 10. Limitations and Gotchas

- **Pures must be deterministic — clocks/IO/globals desync Temporal replay.** Registered functions run inside the workflow; nondeterminism is a replay hazard (julep/purity.py contract). Keep pures total and JSON-in/JSON-out; push time/network to tools.
- **DBOS v1 rejects races and agent loops at dispatch.** `race`/`hedge`/`quorum` and `app` (Agent) nodes fail `assert_dbos_executable`; use Temporal or local for those shapes, or restructure to `par`/`iter_up_to`.
- **MCP `pin` drift fails terminally — mid-run tool removal or post-validation schema rejection is typed surface drift, not a retry.** Snapshot at freeze, expect `ToolSurfaceDrift`/`ToolInputValidation`; use `names`/`off` escape hatches only deliberately.
- **`secret://name` must be a whole-string header ref; values never land in stored run data, projections, or logs.** Literal secrets in headers/inputs are the gap the vault closes; caller per-run secrets are capped (32 entries / 16 KiB each / 64 KiB total) and stripped at ingest.
- **WASM alpha is dependency-free, JSON-only, and capped (4 MiB request/response, 256 KiB source).** Third-party imports and the native fallback are off by default (`JULEP_WASM_DEPENDENCIES_ENABLED=0`); failures (`WasmFuelExhausted`, `WasmSandboxTrap`, `WasmDeadlineExceeded`) do not auto-retry natively — rollback is `JULEP_WASM_ENABLED=0` + drain/restart.
- **Scale-to-zero needs a Temporal frontend exposing backlog stats.** KEDA `temporal` scaler (`queueTypes: workflow,activity`, `targetQueueSize: "1"`) works against EKS/1.24+; local `1.22.x` dev servers cannot drive scale-from-zero, and the generic worker starts at `replicas: 0` expecting KEDA.
- **Golden and replay corpora are intentional tripwires.** `tests/golden/` hashes (`flowJson`, `manifestJson`, `validateDiagnostics`, `shapes`, `snapshot`) and `tests/replay/histories/*.json` (`flow_par_each_sub`, `session_multi_turn`, `agent_loop`, `debounce`, `batch_collector`, `batch_poll`) fail on wire/determinism changes — regenerate explicitly (`tests/golden/regenerate`, `tests/replay/record_histories.py`) rather than editing expectations.

## 11. How It Compares to Alternatives

- **Temporal (temporalio):** raw durable-workflow engine Julep builds on. Temporal gives primitives (workflows, activities, `continue_as_new`, versioning); Julep adds the agent DSL, frozen IR, capability/MCP-surface gates, `Agent` controller vocabulary, and projection/Langfuse export. Choose Temporal alone for non-LLM workflows; choose Julep for governed agent dataflows on Temporal.
- **DBOS (dbos-transact):** Postgres-backed durable alternative Julep also supports (`run_flow_dbos`, continuation-as-fresh-workflow). DBOS is simpler to operate than Temporal but Julep restricts it (no races, no `app` loops, no staged plans in embedded mode). Choose DBOS backend for Postgres-centric shops with simple pipelines; choose Temporal backend for full shape coverage.
- **LangGraph / LangChain:** graph agent frameworks with checkpointer persistence. LangGraph is more provider-ecosystem-rich and less strict; Julep is stricter (content-hashed freeze, deny-by-default capabilities, `pin` MCP drift checks, golden/replay CI, WASM bundle sandbox). Choose LangGraph for ecosystem breadth; choose Julep for crash-and-resume auditability plus deployment hardening (signed bundles, vault, KEDA lanes).
- **Claude Agent (CMA) SDK / managed sessions:** conversation/session runtime Julep interoperates with (`run_on_cma`, `FakeCMASession`, `examples/cma_managed_agent.py:436-449` requiring `ANTHROPIC_API_KEY` + `julep[cma]`). CMA owns the model session; Julep owns the surrounding durable flow, batching (`think(batchable=True)`), and multi-provider (`make_local_reasoner`) orchestration. Choose CMA alone for single-model sessions; choose Julep to embed sessions in larger governed dataflows.

Positioning: Julep is the durable-governance layer between raw workflow engines and model SDKs — define-by-construction flows compiling to signed, content-addressed, capability-gated bundles executed on Temporal/DBOS with derived observability, rather than another prompt-chaining library.

## Appendix: Selected Code Snippets

1. Quickstart flow — `01-overview.md:30-68` (canonical `@tool`/`@pure`/`Reasoner`/`@flow`):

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

2. Deploy + keyless dry-run — `01-overview.md:72-78`:

```python
deployment = deploy(triage, tools=[lookup_ticket], reasoners=[support_reply])
result = deployment.dry_run(
    "Customer was charged twice.",
    reasoners={"support_reply": fake_support_reply},
)
```

3. Approval-gated sequence (reversibility rule) — `examples/email_approval.py:1282-1285`:

```python
def build() -> Deployment:
    # Reversibility rule: every path to send_email is dominated by human_gate().
    flow = seq(call(TOOL_DRAFT_EMAIL), human_gate(prompt="Approve outbound email?"), call(TOOL_SEND_EMAIL))
    return deploy(flow, snapshot(), capabilities=capabilities())
```

4. Continuation convention shared by every backend — `julep/continuation.py:8399-8407`:

```python
CONTINUATION_KEY = "__continue__"
def continue_with(value): return {CONTINUATION_KEY: value}
def is_continuation(value): return isinstance(value, dict) and CONTINUATION_KEY in value
async def run_chained(run_segment, input, *, max_segments: int = 1000): ...
```
