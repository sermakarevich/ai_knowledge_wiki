> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Julep Core
**In one sentence:** The `julep/` package authors flows with a combinator DSL, freezes them to content-hashed IR, and runs them durably on Temporal/DBOS/local backends behind capability and race-admission gates (07-julep.md:9-26).
## Key points
- Flows are written with combinators `seq`, `par`, `each`, `alt`, `iter_up_to`, `stage`, `app` plus derived `race`/`hedge`/`quorum`/`map_reduce`, with shape inferred on the Pipeline < Dataflow < Branching < Feedback < Staged < Agent lattice (07-julep.md:9-16).
- `deploy` freezes every tool to a content hash, validates well-formedness, enforces capabilities, and admits races before a flow can run; `freeze` and `validate` are exposed for finer control (07-julep.md:16-18).
- Execution is durable on Temporal with the control plane walking frozen IR in a workflow, Reasoners and Tools as activities, Sub as a child workflow behind a Joined firewall, and Agent as a bounded controller loop with budget guard and continue-as-new (07-julep.md:20-23).
- The authoring/compile path works with no Temporal install and `HAVE_TEMPORAL` reports runtime availability, while `HAVE_DBOS` reports the DBOS backend (07-julep.md:23-25) (07-julep.md:13093-13094).
- Native tools are declared with `@tool(effect, idempotent, name)` and pure maps with `@pure(name)`, both lowering to IR `call(native(name))` / `dsl.arr(name)` rather than inline closures (07-julep.md:992-1007) (07-julep.md:26737-26738).
- The Agent loop accepts only a closed decision vocabulary (`finish`, `escalate`, call one granted tool, invoke one pre-registered sub-flow) mapped by `interpret_reasoner_reply`, with per-round cost charging and `over_budget` stop (07-julep.md:1027-1042) (07-julep.md:1164-1172).
- MCP tool hints are untrusted so annotation-to-contract mapping collapses to `write`/`none` unless explicitly hinted read-only/idempotent, and the manifest is keyed by content hash re-checked at replay (07-julep.md:8452-8459).
---
## Package surface
`julep/__init__.py` re-exports the whole framework (07-julep.md:6-368):

```python
from .kinds import (ContextScope, Effect, EnforcementMode, Idempotency, Shape, SummaryPolicy)
from .dsl import (alt, app, arr, call, par, seq, stage, sub, ...)
from .derived import (race, hedge, quorum, map_reduce, emit, recv, ...)
from .deploy import (Deployment, WorkflowStartOptions, deploy, snapshot_from_listings)
from .agent import (Agent, Tool, tool, snapshot_from_tools)
from .execution import (Env, ExecutionPolicy, HAVE_DBOS, HAVE_TEMPORAL, InMemoryEnv, interpret)
```

`julep.app(...)` stays callable while `julep.app` is a module via `_CallableApplicationModule.__call__` delegating to `_dsl_app` (07-julep.md:349-361).

## Authoring DSL
Thin sugar emitting core IR `Node` trees; every combinator returns a `Node` and nothing does IO (07-julep.md:12401-12407):

```python
def native(name: str) -> NativeTool: ...
def mcp(server: str, tool: str) -> McpTool: ...
def call(ref_or_name: str | ToolRef, *, ctx: CtxArg = None, ann: Optional[Ann] = None) -> Node: ...
def think(reasoner: str, *, ctx: CtxArg = None, ann: Optional[Ann] = None) -> Node: ...
```

Verbatim semantics (07-julep.md:12503-12514):

- `call()`: "A bare string is shorthand for `native`; pass `mcp` for MCP tools."
- Node ids are provisional per-process counters (`tag#N` via `_nid`) reassigned to deterministic paths by `freeze`, so reuse across two places is fine (07-julep.md:12404-12407) (07-julep.md:12442-12443).
- Shapes are derived, never declared: `par` is Dataflow because `Op.PAR` is, `iter_up_to` is Feedback because `Op.ITER_UP_TO` is (07-julep.md:12409-12411).

Derived combinators lower to core ops with no new runtime primitive; `race`/`hedge`/`quorum` emit an ordinary `par` tree where every `par` node carries a `Merge` marker (first-success-wins, first-after-delay, m-of-n) (07-julep.md:10398-10408). `check_race_admission` enforces the §5 loser-cancellation guarantee and is wired into `deploy` as a blocking gate (07-julep.md:10410-10414).

Typed wrappers in `julep/typed.py`: `Flow` is authoring-only, carries Python types while building, elaborates to `Node`, and disappears before freeze; composition `X >> Y` lowers via `dsl.seq` left-fold (07-julep.md:33013-33023) (07-julep.md:33078-33080). `FlowLike.as_sub(queue)` promotes a named flow to a split deployment unit; `.named(ref)` mints a durable ref (07-julep.md:33082-33092).

`@tool` exact signature (07-julep.md:992-999):

```python
def tool(fn=None, /, *, effect: str = "write", idempotent: bool = False, name: Optional[str] = None)
```

Allowed effects are `read, write, external, dangerous` via `_ALLOWED_EFFECTS`, mapped through `_effect_from_string` to `Effect` (07-julep.md:682) (07-julep.md:799-804). `@pure` usage (07-julep.md:26749-26761):

```python
@pure
def normalize(x): return x
@pure("route.is_long")
def is_long(x): return len(x["text"]) > 1000
```

`arr`/`alt` carry a name never a closure; the validator rejects any `pure` field not in the registry (07-julep.md:26688-26694).

Standard pures registered at import in `julep/std.py` (07-julep.md:31712-31716): `std_merge(value, *, fields)`, `std_pluck(value, *, key)`, `std_init(value, *, key)`, `std_assign(value, *, key)`, `std_collect(value, *, fields)`, `std_pack(value, *, fields)` (07-julep.md:31725-31794).

## IR, shapes, and types
`Op` structural operators (07-julep.md:24329-24342): `prim, ident, arr, seq, par, each, alt, iter_up_to, eval_plan, app, loop`.

`Shape` cost classes cheapest-first (07-julep.md:24345-24357): `Pipeline, Dataflow, Branching, Feedback, Staged, Agent`. Join is max in that order; empty join is `Pipeline` (07-julep.md:24375-24400).

`Effect`: `read, write, external, dangerous`; `Idempotency`: `required, native, best_effort, none` with `none` the conservative default unsafe to blindly retry (07-julep.md:24403-24418). Race-safe sets (07-julep.md:24438-24443):

```python
RACE_SAFE_EFFECTS = frozenset({Effect.READ})
RACE_SAFE_IDEMPOTENCY = frozenset({Idempotency.NATIVE, Idempotency.REQUIRED})
```

`ContextScope`: `none, local, summary, whole_session` and always explicit, never ambient (07-julep.md:24421-24427). `SummaryPolicy` across the Joined firewall: `result_only, compressed_trace, full_child_ref` (07-julep.md:24430-24435).

Shape analysis has two reads (07-julep.md:30970-30975): `surface_shape` (parent scheduler view; `Sub` opaque as one `Pipeline` unit) and `closed_shape` (budgeting/admission view; `Sub` reveals `contract.shape`). Floors (07-julep.md:30977-30981): `par >= Dataflow`, `alt >= Branching`, `iter_up_to >= Feedback`, `eval_plan == Staged`, `app == Agent`, `loop == Agent`.

Structural transforms in `julep/transforms.py` (07-julep.md:32604-32616): `detect_cycles` catches host-language knots by object identity; `normalize_ids` reassigns deterministic position ids (`$`, `$.L`, `$.R.B`, `$.C[key]`, `$.D`) post JSON round-trip.

## Compile: freeze, validate, deploy
`PipelineSpec` fields (07-julep.md:1375-1386): `name, flow, reasoners, capabilities, lane, eval_packages, snapshot, snapshot_source, tools, execution_policy`. Constraints: `snapshot` and `tools` are exclusive alternatives; `snapshot_source` cannot combine with native `tools` and must be callable (07-julep.md:1423-1434). `lane` must match `^[a-z0-9](?:[-a-z0-9_.]{0,61}[a-z0-9])?$` (07-julep.md:1354-1399).

Staged-plan firewall `julep/staged.py` (07-julep.md:31400-31421): plans must be bounded (`closed_shape(plan) <= Feedback`), use granted tools only, fit the parent budget (no raise), and pass `validate`; `admit_plan` raises `PlanRejected`, called by the `compilePlan` activity. Default leaf costs (07-julep.md:31436-31440): call `1.0`, think `2.0`, sub `5.0`; `seq`/`par` sum, `alt` takes max, `iter_up_to` multiplies by bound (07-julep.md:31443-31449).

`ToolContract` holds `effect: Effect` plus `idempotency: Idempotency` (07-julep.md:8472-8477). Agent reply envelope `AGENT_REPLY_SCHEMA` accepts `oneOf` keys `tool+input`, `sub+input`, `output`, `done: true + output`, `escalate` (07-julep.md:687-733).

`EnforcementMode`: `strict, dev` with `coerce` mapping `"prod"` to `STRICT` (07-julep.md:24360-24372).

## Agent loop and reasoners
`Decision` values (07-julep.md:11223-11331): `finish, escalate, call, call_many, sub, controller_error`. `interpret_reasoner_reply(reply, *, strict=True, native_tools=False)` maps replies; strict malformed output is `controller_error`, `strict=False` finishes with the raw reply (07-julep.md:1164-1172). Default cost constants (07-julep.md:11337-11339): `DEFAULT_TOOL_COST = 1.0`, `DEFAULT_SUB_COST = 5.0`, `DEFAULT_THINK_COST = 2.0`.

QoS ladder in `julep/qos.py` (07-julep.md:26822-26838):

| Tier | Meaning |
|---|---|
| `PRIORITY` | sync API, priority tier |
| `STANDARD` | sync API, default (`ReasonerDispatch` default, 07-julep.md:26856-26859) |
| `FLEX` | sync API, degraded tier; clamp floor for non-batchable nodes (`if not batchable: floor = FLEX`) |
| `BATCH` | Batch API; only rung crossing the async boundary |

`Result` is the terminal dict plus typed accessors `output, status, ok (status == 'done'), trace, cost, rounds, reason, prod_gap ('prodGap')` (07-julep.md:27521-27565).

Error taxonomy in `julep/errors.py` (07-julep.md:12827-13044): base `JulepError`; terminal statuses `controller_error, max_rounds, over_budget, denied, output_validation_failed` (07-julep.md:12831-12839); `ValidationError` at deploy on blocking diagnostics; `FreezeError` on unresolvable `ToolRef`; `ToolSurfaceDrift(server, tool, reason)`; `ToolInputValidation(server, tool)` pre-network; `AdmissionError` for illegal race branches; `RaceAllFailed`; `BudgetExceeded`; `PlanRejected(reasons)`; `CapabilityDenied`; `PrincipalRequired`; `ResilienceExhausted(attempts)`. `POLICY_ERRORS` never retried (07-julep.md:13019-13030).

## Execution backends
`julep/execution/__init__.py` is import-safe without `temporalio`: the deterministic interpreter takes an injected `Env` of effect handlers; `run` workflow, `callTool`/`invokeReasoner`/`compilePlan` activities, worker, and OTel exporter live in guarded sibling modules (07-julep.md:13050-13061). Lazy `__getattr__` resolves Temporal names from `.harness`/`.activities`/`.worker`/`.codec`/`.trace_headers` only when `HAVE_TEMPORAL`, DBOS names from `.dbos_backend` only when `HAVE_DBOS` (07-julep.md:13196-13215).

`ExecutionPolicy` defaults (07-julep.md:20684-20702):

| Field | Default |
|---|---|
| `tool_timeout_s` | `30` |
| `reasoner_timeout_s` | `120` |
| `plan_timeout_s` | `120` |
| `sub_task_timeout_s` | `3600` |
| `agent_task_timeout_s` | `3600` |
| `idempotent_max_attempts` | `5` |
| `write_max_attempts` | `3` |
| `reasoner_max_attempts` | `4` |
| `initial_retry_s` | `1.0` |
| `retry_backoff` | `2.0` |
| `max_retry_interval_s` | `60` |
| `trace_content_refs` | `False` |
| `max_parallel` | `None` |

JSON codec uses `toolTimeoutS, reasonerTimeoutS, planTimeoutS, subTaskTimeoutS, agentTaskTimeoutS, idempotentMaxAttempts, writeMaxAttempts, reasonerMaxAttempts, initialRetryS, retryBackoff, maxRetryIntervalS, traceContentRefs, maxParallel` (07-julep.md:20704-20721).

Continuation convention shared by every backend (07-julep.md:8399-8407):

```python
CONTINUATION_KEY = "__continue__"
def continue_with(value): return {CONTINUATION_KEY: value}
def is_continuation(value): return isinstance(value, dict) and CONTINUATION_KEY in value
async def run_chained(run_segment, input, *, max_segments: int = 1000): ...
```

Temporal maps segments to `continue_as_new`; DBOS to a fresh workflow per segment (07-julep.md:8401-8403).

Projection in `julep/projection.py` is a derived append-only pomset view, not durability (07-julep.md:26203-26208): events `PLANNED` (with `causes`), `DID` (with content-addressed `value_ref` via `val:sha256[:32]`), `FAILED` (with `error`) (07-julep.md:26210-26216) (07-julep.md:26302-26305). `EventType`: `Planned, Did, Failed` (07-julep.md:26239-26242). `InMemoryProjection` backs golden tests; `PostgresProjection` is the production sink; `to_otel_spans` feeds the exporter (07-julep.md:26219-26225).

## Control plane and CLIs
Server routes present as chunk sections (07-julep.md:28802-29830): `server/app.py`, `server/auth.py`, `server/local.py`, `server/routes/{artifacts, deployments, health, releases, runs, secrets}.py`, `server/settings.py`, `server/sse.py`, `server/store.py`, `server/temporal.py`. CLI modules present (07-julep.md:2753-8033): `cli/{application, artifact, chat, config, ctxrun, deploy, dev, discover, doctor, evalrun, gitstate, keygen, langfuse_link, ledger, lint, listen, main, model, queues, resolve, runcache, runner, schedule, select, session_local, status, temporal_run, tracetree, trigger}.py` plus `_echo.py` and `_resolve_child.py`.

## Support systems
Canonical env names in `julep/_env.py`, stdlib-only with no fallback to legacy names (07-julep.md:375-380):

| Constant | Value |
|---|---|
| `JULEP_BUNDLE_SIGNING_KEY` | `"JULEP_BUNDLE_SIGNING_KEY"` (07-julep.md:389) |
| `JULEP_BUNDLE_ALLOWED_SIGNERS` | `"JULEP_BUNDLE_ALLOWED_SIGNERS"` (07-julep.md:390) |
| `JULEP_API_URL` / `JULEP_API_KEY` | API endpoint/key (07-julep.md:405-406) |
| `JULEP_ARTIFACT_STORE_URL` / `JULEP_BLOB_STORE_URL` | artifact/blob stores (07-julep.md:407-408) |
| `JULEP_WASM_ENABLED` / `JULEP_WASM_FUEL` / `JULEP_WASM_CACHE_DIR` / `JULEP_WASM_EPOCH_MS` | wasm sandbox (07-julep.md:400-403) |
| `JULEP_SOURCE_CAPTURE` | source spans (07-julep.md:398) |

Helpers `get(name, default, *, environ)`, `set_default(name, value, *, environ)`, `snapshot(*, environ)` (07-julep.md:456-484).

Payload encryption in `julep/_payload_encryption.py`: `parse_aes_gcm_keyring` parses `key-id=64hex,...` from a secret-backed env value; `decode_aes_gcm_key` validates one AES-256-GCM key as exactly 32 bytes / 64 hex chars with key-id charset `[A-Za-z0-9._-]` (07-julep.md:532-580). `resolve_spec(spec, *, what="spec")` resolves `module:attr` (dotted attr allowed) to a callable (07-julep.md:601-619).

Purity determinism contract: registered functions depend only on input (no clocks/IO/globals) and run inside the Temporal workflow, so nondeterminism desyncs replay (07-julep.md:26696-26698).

## Truncation note
The chunk marks 59 of 155 files truncated, so claims above use only the visible prefixes; do not infer the cut tails: `julep/__init__.py`, `julep/agent.py`, `julep/agent_loop.py`, `julep/app.py`, `julep/app_deploy.py`, `julep/bundle.py`, `julep/capabilities.py`, `julep/cli/application.py`, `julep/cli/artifact.py`, `julep/cli/config.py`, `julep/cli/dev.py`, `julep/cli/evalrun.py`, `julep/cli/main.py`, `julep/client.py`, `julep/contracts.py`, `julep/dag.py`, `julep/declarations.py`, `julep/define.py`, `julep/deploy.py`, `julep/derived.py`, `julep/dispatch.py`, `julep/dotctx.py`, `julep/dotctx_evals.py`, `julep/dotctx_rich.py`, `julep/dsl.py`, `julep/execution/_wasm/wasi_wheels/regex/regex/_regex_core.py`, `julep/execution/_wasm/wasi_wheels/regex/regex/regex.py`, `julep/execution/blobstore.py`, `julep/execution/cma.py`, `julep/execution/cma_anthropic.py`, `julep/execution/cma_session.py`, `julep/execution/dbos_backend.py`, `julep/execution/effects.py`, `julep/execution/env_builder.py`, `julep/execution/harness.py`, `julep/execution/interpreter.py`, `julep/execution/llm.py`, `julep/execution/projection_store.py`, `julep/execution/reasoner_batch.py`, `julep/execution/serve.py`, `julep/execution/wasm_executor.py`, `julep/freeze.py`, `julep/ir.py`, `julep/llm.py`, `julep/local.py`, `julep/mcp_auth.py`, `julep/mcp_snapshot.py`, `julep/projection.py`, `julep/registry.py`, `julep/secrets.py`, `julep/server/local.py`, `julep/server/routes/runs.py`, `julep/server/settings.py`, `julep/session.py`, `julep/skills.py`, `julep/trajectory.py`, `julep/turn.py`, `julep/validate.py`, `julep/worker_store.py` (truncation markers e.g. 07-julep.md:369, 07-julep.md:1021, 07-julep.md:1316, 07-julep.md:1625, 07-julep.md:1942, 07-julep.md:33611, 07-julep.md:33916).

**Covers:** `julep/__init__.py` (07-julep.md:6-369); `julep/_env.py` (07-julep.md:372-514); `julep/_payload_encryption.py` (07-julep.md:516-588); `julep/_specload.py` (07-julep.md:590-623); `julep/kinds.py` (07-julep.md:24313-24444); `julep/dsl.py` (07-julep.md:12398-12735); `julep/derived.py` (07-julep.md:10395-10697); `julep/typed.py` (07-julep.md:33010-33298); `julep/continuation.py` (07-julep.md:8396-8447); `julep/contracts.py` (07-julep.md:8449-8771); `julep/errors.py` (07-julep.md:12809-13045); `julep/execution/__init__.py` (07-julep.md:13047-13246); `julep/execution/policy.py` (07-julep.md:20669-20742); `julep/projection.py` (07-julep.md:26200-26508); `julep/purity.py` (07-julep.md:26685-26817); `julep/qos.py` (07-julep.md:26819-26902); `julep/result.py` (07-julep.md:27511-27566); `julep/shapes.py` (07-julep.md:30963-31075); `julep/staged.py` (07-julep.md:31397-31709); `julep/std.py` (07-julep.md:31709-31978); `julep/transforms.py` (07-julep.md:32601-32690); plus truncated-file prefixes listed above
