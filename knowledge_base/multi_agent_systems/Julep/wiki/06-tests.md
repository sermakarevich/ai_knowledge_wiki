> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tests
**In one sentence:** The `tests/` tree is the conformance and regression harness for the `@flow` DSL, CLI, server control plane, and durable runtimes, split into no-dependency unit/invariant suites plus gated Temporal/DBOS/provider-backed e2e matrices.
## Key points
- The suite holds 312 source files rooted at `tests/`, with top-level `test_*.py`, plus `tests/cli/`, `tests/invariants/`, `tests/server/`, `tests/replay/`, `tests/golden/`, `tests/execution/`, and `tests/fixtures/` subtrees (tests/conftest.py:1, tests/cli/conftest.py:96-101).
- A process-global `DEFAULT_REGISTRY` hygiene fixture makes the suite order-independent by snapshotting and restoring `reasoners`, `pures`, `renderers`, `renderer_declarations`, `skills`, `tool_expectations`, `scoped_tool_fallbacks`, `agent_specs` around every test (tests/conftest.py:6272-6294).
- CLI tests build hermetic repos from a `sample_module` fixture holding `triage`/`escalate` `@flow`s plus an `Agent("reply", tools=[lookup], name="support_bot")` and a `[tool.julep]` pyproject with `src = ["pkg"]` (tests/cli/conftest.py:101-133).
- Docs are executable: `tests/_docs_runner.py` extracts ````python` fenced blocks with `<!-- julep:doctest skip|expect-output|raises=Exc -->` pragmas, and `test_docs_executable.py` runs each block in a keyless subprocess against `docs-site/content/docs/start` and `cheatsheet.md` (tests/_docs_runner.py:15-18, tests/test_docs_executable.py:28017-28047).
- Wire-format compatibility is pinned by the `tests/golden/` corpus (`flowJson`, `manifestJson`, `validateDiagnostics`, `shapes`, `snapshot` hashes in `golden_hashes.json`) regenerated only via `python -m tests.golden.regenerate --update` (tests/golden/README.md:8021-8036, tests/golden/test_golden.py:9057-9063).
- Temporal determinism is pinned by a committed replay corpus (`flow_par_each_sub`, `session_multi_turn`, `session_store`, `agent_loop`, `debounce`, `batch_collector`, `batch_poll`) regenerated only with `uv run python tests/replay/record_histories.py`, where a replay failure is treated as evidence of a nondeterministic workflow change (tests/replay/record_histories.py:15640-15716).
- Runtime coverage is a matrix: most suites run with `asyncio.run` and fakes (`FakeTemporalGateway`, `FakeCMASession`, `InMemoryExecutionStore`, `LocalDirArtifactStore`), while `test_e2e_temporal.py` needs `temporalio`, `test_e2e_dbos.py` needs `HAVE_DBOS` plus `DBOS_TEST_DATABASE_URL`, `test_dev_up.py` skips without `HAVE_TEMPORAL`, and `test_local_no_temporal.py` proves local preflight works with `temporalio` blocked (tests/server/conftest.py:16077-16116, tests/test_e2e_temporal.py:30458-30460, tests/test_e2e_dbos.py:29892-29897, tests/cli/test_dev_up.py:1571-1574, tests/server/test_local_no_temporal.py:17458-17490).
---
## CLI suite (`tests/cli/`)
Covers ~50 files: `conftest.py`, `test_application_cmds.py`, `test_application_ctx_pipeline.py`, `test_chat_cmd.py`, `test_cli_smoke.py`, `test_config.py`, `test_config_pipeline.py`, `test_deploy.py`, `test_deploy_cmd.py`, `test_dev_up.py`, `test_eval_cli.py`, `test_queue_lanes.py`, `test_schedule.py`, `test_server_cmd.py`, `test_temporal_run.py`, and small per-command files (`test_ls.py`, `test_show.py`, `test_graph.py`, `test_trace.py`, `test_trigger_cmd.py`, and others) (tests/cli/conftest.py:93-135, tests/cli/test_cli_smoke.py:912-919).

Verbatim fixture (`tests/cli/conftest.py:101-133`):
```
SAMPLE = '''
from julep import flow, think, tool, Agent

@tool(effect="read", idempotent=True)
def lookup(ticket: str) -> dict:
    return {"hit": ticket}

@flow
def triage(ticket: str) -> dict:
    hit = lookup(ticket)
    answer = think("reply", hit)
    return hit | answer
...
support_bot = Agent("reply", tools=[lookup], name="support_bot")
'''
```
The companion pyproject written by the fixture is (tests/cli/conftest.py:130-133):
```
[tool.julep]
src = ["pkg"]
[tool.julep.tags]
triage = ["support"]
```

What is asserted (fully visible excerpts):
- `test_config.py` checks defaults (`cfg.src == [str(tmp_path)]`, `cfg.fail_severity == "error"`) and `julep.toml`-over-`pyproject.toml` overlay, legacy `ca.toml`/`[tool.ca]` rejection, nearest-match hints (`unknown key 'srcc'.*did you mean 'src'`), and MCP server overlay plus `cfg.mcp_allowlist` URL set (tests/cli/test_config.py:975-981, tests/cli/test_config.py:997-1011, tests/cli/test_config.py:1027-1031, tests/cli/test_config.py:1087-1117).
- `test_config_pipeline.py` checks `CtxPipelineConfig(name="foo", ctx="prompts/foo.ctx", lane="summary", env={"MODEL": "small"})`, per-name overlay, and `ExecutionPolicy(reasoner_max_attempts=1, reasoner_timeout_s=300)` parsing plus `unknown key ... did you mean` hints (tests/cli/test_config_pipeline.py:1164-1182, tests/cli/test_config_pipeline.py:1224-1234, tests/cli/test_config_pipeline.py:1244-1258).
- `test_application_cmds.py` builds a `memory_application.py` with `PipelineSpec(name="episode_summary", flow=ident(), lane="summary")` and asserts explicit config parsing (`cfg.application == "memory_application:application"`, `helm_chart == "infra/helm/julep-worker"`, `worker_context_factory`, `payload_encryption_secret`) and `--mcp-snapshot` threading through `plan`/`apply` (tests/cli/test_application_cmds.py:263-313, tests/cli/test_application_cmds.py:316-336, tests/cli/test_application_cmds.py:455-489).
- `test_deploy.py` documents the local-only freeze+publish path: `freeze_agent(cfg, "triage", "local")` returns `artifact_hash.startswith("sha256:")`, writes `.julep/artifacts/`, `deploy_agents` upserts `.julep/deploys/local.json` with `pinned_pures` round-trip, `publish=False` is read-only with identical hash, and unknown env raises `ValueError(match="unknown env")` (tests/cli/test_deploy.py:1314-1323, tests/cli/test_deploy.py:1344-1355, tests/cli/test_deploy.py:1389-1407, tests/cli/test_deploy.py:1419-1433).
- `test_cli_smoke.py` guards the verb surface `{"ls", "show", "graph", "run", "lint", "test", "trace", "doctor", "plan", "apply", "status", "worker", "artifact"}` and clean exit-2 on unknown commands (tests/cli/test_cli_smoke.py:912-919, tests/cli/test_cli_smoke.py:901-909).
- `test_chat_cmd.py` streams two stdin tickets and expects `"<- "` lines plus `"[closed]"`; `render_event(SessionEvent.emit("out", 1, {"answer": "ok"})) == '<- {"answer": "ok"}'` (tests/cli/test_chat_cmd.py:838-851, tests/cli/test_chat_cmd.py:874-880).
- `test_dev_up.py` wires `build_dev_stack_plan(cfg, env, api_url="http://127.0.0.1:8600", api_key=..., source_env=..., python="python")` and partitions child envs by role (`JULEP_API_KEYS` only in api, `JULEP_EXECUTION_STORE_DSN` in api+worker, `JULEP_BUNDLE_SIGNING_KEY` only in publisher, `TEMPORAL_PAYLOAD_KEYS` in api+worker) with key redaction in `render_dev_stack_plan` (tests/cli/test_dev_up.py:1600-1616, tests/cli/test_dev_up.py:1662-1737, tests/cli/test_dev_up.py:1657-1659).

| CLI gate / flag | Behavior in tests |
|---|---|
| `temporalio` absent | `tests/cli/test_dev_up.py` skips at module level (`pytest.skip("temporalio not installed", allow_module_level=True)`) (tests/cli/test_dev_up.py:1571-1574) |
| `jinja2` absent | `test_eval_cli.py` and `test_application_ctx_pipeline.py` use `pytest.importorskip("jinja2")` (tests/cli/test_eval_cli.py:2314, tests/cli/test_application_ctx_pipeline.py:523) |
| `--mcp-snapshot` | threaded through `plan`/`apply` and asserted as `("plan", True), ("apply", True)` (tests/cli/test_application_cmds.py:455-489) |
| `publish=False` vs `publish=True` | same `artifact_hash`, no `.julep/artifacts` dir on check path (tests/cli/test_deploy.py:1389-1407) |

## Invariants (`tests/invariants/`)
Per-invariant conformance tests with shared `helpers.py` fakes (`InMemoryEnv`, `AsyncInMemoryEnv`, `slow_ok(delay, value)`, `fast_fail(exc)`, `records_call(sink, key, result)`, `RecordedCall(key, value, cid)`) (tests/invariants/helpers.py:9133-9212). The `README.md` maps invariants 1–10 (freeze isolation, static effect authorization, staged binding, concurrency settlement, sub firewall, projection derivation, pure integrity, capability deny-default, agent budget vocabulary, workflow determinism) to planned `test_01_*`–`test_10_*` files (tests/invariants/README.md:9111-9128). Present files include `test_agent_as_flow.py` (`Agent(...).to_ir().op is Op.APP`), `test_agent_enforcement.py`, `test_agent_facade.py`, `test_approval_gating.py`, `test_concurrency.py`, `test_flow_as_tool.py`, `test_local_agent_loop.py`, `test_tool_decorator.py`, `test_turn.py`, `test_typed_edges.py`, and others (tests/invariants/test_agent_as_flow.py:9232-9249).

## Server (`tests/server/`)
`conftest.py` provides `FakeTemporalGateway` (records `starts`, `canceled`, `terminated`, `signals`, `queries`; flags `fail_start`, `ambiguous_start` raising `TemporalStartAmbiguous`, `is_ready`) and a `server_factory(tmp_path)` fixture building `ServerHarness(app, store, gateway, artifacts, settings)` via `create_app(settings, store, gateway, artifacts, reconciler, enable_reconciler, reconcile_interval_s=0.01, ...)` with keys `alice/bob/admin(worker)` tokens (tests/server/conftest.py:16077-16138, tests/server/conftest.py:16150-16196). Suites cover artifacts/releases/deployments, client, health auth, helm reconciler settings, local mode (1071 lines), runs (733 lines), secrets, SSE, store, and temporal gateway (tests/server/test_artifacts_releases_deployments.py:16236, tests/server/test_local_mode.py:17092, tests/server/test_runs.py:17645). `test_local_no_temporal.py` runs a subprocess that blocks `temporalio` imports via `find_spec`/`MetaPathFinder` and asserts `create_local_app(...).state.local_mode is True` without importing `julep.execution.harness` (tests/server/test_local_no_temporal.py:17458-17538).

## Replay + execution (`tests/replay/`, `tests/execution/`)
`CORPUS` is verbatim (tests/replay/record_histories.py:15708-15716):
```
CORPUS: list[str] = [
    "flow_par_each_sub",
    "session_multi_turn",
    "session_store",
    "agent_loop",
    "debounce",
    "batch_collector",
    "batch_poll",
]
```
`test_replay_corpus.py` replays each committed `histories/*.json` via `make_replayer().replay_workflow(WorkflowHistory.from_json(...))` and proves a scheduling mutation (reversed `gather_bounded`) fails replay with `(?i)(replay|nondetermin|workflow task|history)` (tests/replay/test_replay_corpus.py:16028-16048). `tests/execution/` holds attribute/telemetry unit tests (`test_batch_attrs.py`, `test_langfuse_*.py`, `test_otel_attrs.py`, `test_reasoner_attrs.py`, `test_resilience_meta.py`, `test_projection_store.py`, `test_llm_result.py`) (tests/execution/test_batch_attrs.py:6325, tests/execution/test_projection_store.py:6715).

## Golden (`tests/golden/`)
`fixtures.py` builds required §13 shapes with `@pure("golden.record.enabled")`, `@flow`-decorated `_record_straight_flow`, `_record_cond_flow`, `_record_each_flow(max_parallel=2)`, inline/rename arms (tests/golden/fixtures.py:8079-8120). `test_golden.py` checks determinism (`first.canonical_json == second.canonical_json`, `first.hashes == second.hashes`) and known-value hashes over `HASH_COMPONENTS = ("flowJson", "manifestJson", "validateDiagnostics", "shapes", "snapshot")` against `golden_hashes.json` (tests/golden/test_golden.py:9077-9104).

## Fixtures (`tests/fixtures/`)
Committed `.ctx` packages used by ctx-pipeline and eval tests: `memmcp/{anchor_choose,brief_draft,cluster_label,episode_summary,execute,execute_eval,record_execute}.ctx` (each with `prompt.j2`, `settings.yaml`, `schema.pyi`/`tools.pyi`, `eval.py`/`eval.yaml`), `researcher.ctx` (with `messages/00_system.yml`, `01_user.yml`), and `summarizer.ctx` (`prompt.j2`, `settings.yaml`) (tests/fixtures/memmcp/anchor_choose.ctx:7202, tests/fixtures/memmcp/execute.ctx/tools.pyi:7605, tests/fixtures/researcher.ctx/messages/00_system.yml:7908, tests/fixtures/summarizer.ctx/prompt.j2:8005). `_copy_summary_project` in `test_application_ctx_pipeline.py` copies `tests/fixtures/summarizer.ctx` to `prompts/summary.ctx` (tests/cli/test_application_ctx_pipeline.py:541-553).

## Top-level suites (`tests/test_*.py`, helpers)
Shared helpers: `tests/conftest.py` (`isolate_default_registry`, `run(coro)` via `asyncio.run`, `read_snapshot(*tools, server="srv", version="1")`), `tests/cma_fakes.py` (`FakeCMASession(events, raise_after, exc_factory)` with `results/errors/cancelled`, `FakeCMAClient.create_session(*, agent, environment, session_cid, input)`), `tests/_docs_runner.py` (`DocBlock(path, line, lang, code, directive, expected_output)`, `extract_blocks(path)`, `_next_text_block(lines, idx)`) (tests/conftest.py:6246-6302, tests/cma_fakes.py:6173-6243, tests/_docs_runner.py:6-90). Top-level coverage includes `test_cookbook_examples.py` (keyless `support_triage.run_demo()` → `{"priority": "high", "queue": "billing", ...}` plus denied-ungranted-tool cases), `test_docs_executable.py` (`_DOC_GLOBS = ["docs-site/content/docs/start", "docs-site/content/docs/reference/cheatsheet.md"]`, subprocess `[sys.executable, "-c", block.code]` with `raises=`/`expect-output` handling), e2e Temporal (`pytestmark = pytest.mark.skipif(not HAVE_TEMPORAL, ...)`), e2e DBOS (`pytestmark = pytest.mark.skipif(not HAVE_DBOS or not DB_URL, ...)`), plus LLM/provider, trajectory, session, MCP, bundle/wasm, projection, and skill suites (tests/test_cookbook_examples.py:24439-24476, tests/test_docs_executable.py:28017-28052, tests/test_e2e_temporal.py:30458-30460, tests/test_e2e_dbos.py:29892-29897).

## Truncation notice
The chunk (`chunks/10-tests.md`, 52741 lines, 312 files) embeds full text only for small files; the following files were noted as `(truncated, N more characters)` in the chunk, so their bodies beyond the shown prefix were not used as evidence here: `tests/cli/test_application_cmds.py`, `tests/cli/test_dev_up.py`, `tests/cli/test_eval_cli.py`, `tests/cli/test_queue_lanes.py`, `tests/cli/test_schedule.py`, `tests/golden/golden_hashes.json`, `tests/replay/histories/agent_loop.json`, `tests/replay/histories/batch_poll.json`, `tests/replay/histories/flow_par_each_sub.json`, `tests/replay/histories/session_multi_turn.json`, `tests/replay/histories/session_store.json`, `tests/replay/record_histories.py`, `tests/replay/test_replay_corpus.py` (tail), `tests/server/test_client.py`, `tests/server/test_local_mode.py`, `tests/server/test_runs.py`, `tests/test_agent_and_deploy.py`, `tests/test_agent_native_tools.py`, `tests/test_application.py`, `tests/test_blobstore.py`, `tests/test_bundle_dep_pure_e2e.py`, `tests/test_bundle_publish.py`, `tests/test_bundle_wasm_backends.py`, `tests/test_bundle_worker.py`, `tests/test_cma.py`, `tests/test_coalesce.py`, `tests/test_core.py`, `tests/test_dag_compiler.py`, `tests/test_declarations.py`, `tests/test_define_frontend.py`, `tests/test_dotctx_agent_rfc.py`, `tests/test_dotctx_rich.py`, `tests/test_e2e_dbos_agent.py`, `tests/test_e2e_temporal.py`, `tests/test_e2e_temporal_session.py`, `tests/test_effects_extraction.py`, `tests/test_interpreter.py`, `tests/test_llm_prompt_cache.py`, `tests/test_local_pipeline.py`, `tests/test_mcp_auth.py`, `tests/test_mcp_preflight.py`, `tests/test_mcp_snapshot.py`, `tests/test_openai_responses.py`, `tests/test_p2_spike_cluster.py`, `tests/test_phase3_acceptance.py`, `tests/test_reasoner_batch.py`, `tests/test_run_principal.py`, `tests/test_secret_failure_scrub.py`, `tests/test_serve.py`, `tests/test_session_facade.py`, `tests/test_trajectory_capture.py`, `tests/test_trajectory_stitch.py`, `tests/test_transcripts.py`, `tests/test_worker_store.py`, and other entries flagged `(truncated, …)` in the chunk grep.

**Covers:** `tests/_docs_runner.py`, `tests/conftest.py`, `tests/cma_fakes.py`, `tests/cli/` (conftest + ~50 `test_*.py`), `tests/execution/test_*.py`, `tests/fixtures/memmcp/**`, `tests/fixtures/researcher.ctx/**`, `tests/fixtures/summarizer.ctx/**`, `tests/golden/` (`README.md`, `fixtures.py`, `golden_hashes.json`, `regenerate.py`, `snapshot.py`, `test_golden.py`), `tests/invariants/` (`README.md`, `helpers.py`, ~30 `test_*.py`), `tests/replay/` (`record_histories.py`, `test_replay_corpus.py`, `histories/*.json`), `tests/server/` (`conftest.py` + `test_*.py`), top-level `tests/test_*.py`
