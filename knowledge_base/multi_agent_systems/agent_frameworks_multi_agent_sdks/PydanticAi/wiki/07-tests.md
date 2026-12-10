[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# tests
**In one sentence:** `tests/` is the repo's VCR-first verification suite that runs agent behavior through the public API against recorded provider responses, with shared fixtures, cassette scrubbing, cache-prefix guards, and cost guards (`tests/AGENTS.md:21`, `tests/conftest.py:83949`).
## Key points
- Every `async def` test runs via the anyio pytest plugin automatically (`anyio_mode = "auto"` in `pyproject.toml`), with Trio runs kept manual/periodic rather than added to every CI matrix (`tests/AGENTS.md:13`).
- VCR + public-API tests are the default (`Agent(...)`, `agent.run(...)` against recorded cassettes); unit tests are reserved for internal behavior unreachable through the public API or invisible to cassette matchers (`tests/AGENTS.md:21`).
- Outbound-request claims use a four-mechanism ladder with `request_capture` as the first reach: boundary tap, cassette-body snapshot (`single_request_body`), per-test matcher (`additional_matchers=['body']`), or render capture (`tests/AGENTS.md:163`).
- `tests/conftest.py` sets `pydantic_ai.models.ALLOW_MODEL_REQUESTS = False`, registers the `cost_guards` plugin, and declares the `moves_cache_prefix(reason)` and `realtime_ws_hold_open` markers (`tests/conftest.py:84051`, `tests/conftest.py:84056`).
- `tests/cassette_hooks.py` scrubs credentials/noise before recording (`filter_headers`, `scrub_body`, `before_record_request`/`before_record_response`) and `normalize_uri` erases region/project/account at match time (`tests/cassette_hooks.py:1083`, `tests/cassette_hooks.py:1209`).
- `tests/cassette_utils.py` enforces the prompt-cache prefix regression net: consecutive requests must extend the same serialized provider-cache prefix unless the test carries `@pytest.mark.moves_cache_prefix(reason=...)` (`tests/cassette_utils.py:1392`, `tests/AGENTS.md:27`).
- Benchmarks run under CodSpeed walltime on dedicated ARM64 runners, with large workloads marked `codspeed_only` and deselected from ordinary runs by `tests/benchmarks/conftest.py` (`tests/benchmarks/README.md:343`, `tests/benchmarks/conftest.py:421`).
- The chunk excerpts 2336 source files, the bulk of which are recorded `tests/cassettes/**/*.yaml` interactions; long test modules are truncated mid-fence in the chunk (see Truncation note) (`tests:5`).
---
## Testing philosophy and file structure (`tests/AGENTS.md`)
`tests/AGENTS.md:13` states the async and API defaults verbatim:

```
Every `async def` test runs via the anyio pytest plugin automatically (`anyio_mode = "auto"` in
`pyproject.toml`); don't add `@pytest.mark.anyio`. The async backend defaults to asyncio. Use
`uv run pytest <test-path> --anyio-backend=trio --record-mode=none` to run selected portable tests on Trio without duplicating the default suite.
```

`tests/harness` and `tests/clai2` pin `anyio_backend` to asyncio in their `conftest.py`; per-file re-overrides are forbidden (`tests/AGENTS.md:13`). The harness pins it because capabilities lean on `asyncio.create_task`, Temporal, and Monty (`tests/harness/conftest.py:119657`).

Standard VCR test skeleton (`tests/AGENTS.md:31`):

```python
pytestmark = pytest.mark.vcr


@pytest.mark.parametrize('model', ['openai', 'anthropic', 'google'], indirect=True)
@pytest.mark.parametrize('stream', [False, True])
async def test_feature(model: Model, stream: bool):
    ...
```

Parametrization uses an `EXPECTATIONS: dict[tuple[str, bool], str]` cartesian lookup for `(model, stream)` output, or a frozen `@dataclass Case` (fields `id`, `model`, `prompt = 'hello'`, `instructions`, `expected_messages`, `marks`) with one snapshot per case for heterogeneous files (`tests/AGENTS.md:60`, `tests/AGENTS.md:100`). Cassettes are recorded with `--record-mode=rewrite`, verified by playback without the flag, with diffs reviewed; realtime WebSocket cassettes live in `tests/realtime/cassettes/<module>/<test>.yaml` and are recorded with `uv run --env-file .env pytest --record-mode=rewrite <test>` (`tests/AGENTS.md:149`, `tests/AGENTS.md:152`).

Asserting on the wire (`tests/AGENTS.md:163`):

| Mechanism | When to use |
|---|---|
| `request_capture` httpx hook (`request_capture.body(path_suffix)`), e.g. `anthropic_model('claude-sonnet-4-5', capture=True)`; projections `content_blocks`, `message_shape`, `cache_breakpoints` in `tests/models/conftest.py` | Default for a test asserting an outbound field |
| `assert single_request_body(vcr) == snapshot({...})` from `tests/cassette_utils.py` | Review surface; does not catch live-code drift |
| `@pytest.mark.vcr(additional_matchers=['body'])` (adds to default `method` + `uri`; matchers are `method`, `uri`, `headers`, `body`, `json_body`) | When no hook can attach (shared/indirect fixture, non-httpx provider) |
| Capture the render (`rendered_requests`) | SDK client mocked outright, or byte-identity claim across two renderings |

## Shared root fixtures (`tests/conftest.py`, `tests/_inline_snapshot.py`, helpers)
`tests/conftest.py:84051` hard-disables live traffic by default:

```python
pydantic_ai.models.ALLOW_MODEL_REQUESTS = False
```

bypassed per-test with the `allow_model_requests` fixture (`tests/AGENTS.md:177`). `pytest_configure` registers the cost-guards plugin and two markers (`tests/conftest.py:84056`):

```python
def pytest_configure(config: pytest.Config) -> None:
    config.pluginmanager.register(cost_guards, cost_guards.PLUGIN_NAME)
    config.addinivalue_line(
        'markers',
        'moves_cache_prefix(reason): recorded conversation deliberately moves the cache prefix; reason required',
    )
    config.addinivalue_line(
        'markers',
        'realtime_ws_hold_open: keep a replay WebSocket open after its last recorded frame',
    )
```

`collect_ignore` drops `harness`/`clai2` suites when their workspace member (`pydantic_ai_harness`, `pydantic_clai2`) is not installed (`tests/conftest.py:84024`). The visible Key Fixtures section names `allow_model_requests` and the autouse `blockbuster` blocking-call detector; the rest of that section is truncated in the chunk (see Truncation note) (`tests/AGENTS.md:173`).

`tests/_inline_snapshot.py:188` avoids the heavy `inline_snapshot` import unless snapshot flags are passed:

```python
elif (
    any(arg.startswith('--inline-snapshot') or arg.startswith('--snap') for arg in sys.argv)
    or 'INLINE_SNAPSHOT_DEFAULT_FLAGS' in os.environ
):
```

otherwise `snapshot(value)` returns a warning-on-mismatch `_SnapshotProxy`, bare `snapshot()` raises directing to `--inline-snapshot=create`, `Is(value)` is transparent, and `customize` is a no-op (`tests/_inline_snapshot.py:188`).

Small shared helpers visible in the chunk: `tests/capability_models.py:790` holds capability-test stubs (`make_text_response`, `simple_model_function`, `tool_calling_model`, `LoggingCapability`, `registered_capability_context`) outside `test_capabilities.py` so modules are not imported from each other; `tests/continuation_utils.py`, `tests/model_lifecycle_utils.py`, `tests/parts_from_messages.py`, `tests/kw_only_walker.py`, `tests/workspace_fakes.py`, `tests/mcp_server.py`, `tests/temporal_utils.py`, and `tests/example_modules/` (bank/fake/weather DBs, MCP server) back specific suites.

## Cassette recording and verification (`tests/cassette_hooks.py`, `tests/cassette_utils.py`)
`tests/cassette_hooks.py:1083` docstring: hooks "drop noisy headers, scrub credentials the built-in filters don't know about, and normalize the smart quotes LLM APIs return so cassettes and the snapshots built from them stay ASCII". Key exact names (`tests/cassette_hooks.py:1145`, `tests/cassette_hooks.py:1178`, `tests/cassette_hooks.py:1191`):

```python
FILTERED_HEADER_PREFIXES = ['anthropic-', 'cf-', 'x-']
SCRUBBED_JSON_FIELDS = ('access_token', 'id_token', 'refresh_token', 'safety_identifier')
SKIPPED_ENDPOINTS = {
    ('oauth2.googleapis.com', '/token'),
    ('auth.openai.com', '/oauth/token'),
}
```

with `SMART_CHAR_MAP` (`\u2018`/`\u2019` → `'`, `\u201c`/`\u201d` → `"`, `\u2013` → `-`, `\u2014` → `--`, `\u2026` → `...`) plus NFKC normalization, and `scrub_json_body` / `scrub_form_credentials` / `scrub_xml_credentials` selected by content type in `scrub_body` (`tests/cassette_hooks.py:1114`, `tests/cassette_hooks.py:1260`, `tests/cassette_hooks.py:1301`). `normalize_uri` rewrites Bedrock hosts to `bedrock-runtime.REGION.amazonaws.com`, Vertex hosts to `aiplatform.googleapis.com`, and locations/projects to `REGION`/`PROJECT` so one recording replays for other accounts (`tests/cassette_hooks.py:1209`).

`tests/cassette_utils.py:1337` provides cassette verification for VCR and XAI proto cassettes. `check_cache_prefix_stability(node, cassette)` fails on a moved provider-cache wire prefix unless the test is exempted, and rejects an empty `reason=` (`tests/cassette_utils.py:1392`). `canonical_prefix_blocks` flattens requests into cache-ordered `(level, json)` blocks for shapes `anthropic`, `openai-chat`, `openai-responses`, `google`, `bedrock`, using `_CACHE_ORDER = {'tools': 0, 'system': 1, 'messages': 2}` and insertion-order `json.dumps` because wire order is the invariant (`tests/cassette_utils.py:1371`, `tests/cassette_utils.py:1418`). Pair classification (`tests/cassette_utils.py:1524`) returns `identical`, `extension`, `shrunk`, `new-conversation`, `different-conversation`, or `{level}-divergent`; `is_new_user_turn` distinguishes fresh user prompts from tool/function-result turns carried on user-role messages (`tests/cassette_utils.py:1492`). The invariant's own tests build a synthetic two-request cassette and assert `extension`/`shrunk` classification and the `moves_cache_prefix` failure message directly (`tests/test_cache_prefix_invariant.py:410203`).

## Cost guards (`tests/cost_guards.py`)
`tests/cost_guards.py:84448` docstring: the plugin "fails a test that launches a Python interpreter unless it is marked `@pytest.mark.subprocess(reason=...)`", fails the session when a `subprocess` marker covers nothing, fails over-budget tests when `PYTEST_TEST_BUDGET_SECONDS` is set unless marked `@pytest.mark.slow(reason=...)`, and fails the session when a module exceeds `PYTEST_COLLECT_BUDGET_SECONDS` to collect. Constants are `PLUGIN_NAME = 'pydantic_ai_cost_guards'`, `BUDGET_ENV_VAR = 'PYTEST_TEST_BUDGET_SECONDS'`, `COLLECT_BUDGET_ENV_VAR = 'PYTEST_COLLECT_BUDGET_SECONDS'` (`tests/cost_guards.py:84480`).

## Benchmarks (`tests/benchmarks/`)
`tests/benchmarks/AGENTS.md:324` rule: "A benchmark should be implemented before the performance improvement you want to implement" and kept succinct and stress-tested. Runs (`tests/benchmarks/README.md:338`):

```sh
uv sync --frozen
uv run pytest tests/benchmarks --codspeed --codspeed-mode=walltime
```

CodSpeed measures wall time on dedicated ARM64 Graviton runners (Python 3.14) on PRs and pushes to `main`; results across runner/mode changes need a fresh `main` baseline, and the job has a ten-minute timeout (`tests/benchmarks/README.md:343`). `tests/benchmarks/conftest.py:421` deselects `codspeed_only`-marked large workloads from ordinary runs so they check correctness on the smallest workload only. Agent-run benchmarks use `TestModel` with a warmed-up reused agent and disable BlockBuster; workloads include 1,000/5,000 synthetic history fragments, 1,000/5,000-chunk `FunctionModel` replay streams (15 s measurement budget), eval-curve workloads (256 cases/32 buckets, 4,096 cases/2,048 buckets), and keyword tool-search catalogs (256/8,192 deferred tools, 1-or-5 and 5-or-20 parallel searches) (`tests/benchmarks/README.md:349`, `tests/benchmarks/test_agent.py:437`, `tests/benchmarks/test_eval_curves.py:525`, `tests/benchmarks/test_tool_search.py:617`).

## Model, provider, and profile tests (`tests/models/`, `tests/providers/`, `tests/profiles/`)
`tests/models/conftest.py:308890` provides the `anthropic_model` fixture factory with exact signature:

```python
def anthropic_model(anthropic_api_key: str, request_capture: RequestCapture) -> AnthropicModelFactory:
```

where `capture=True` routes the provider through `request_capture.client` so the test asserts on the request as sent rather than as recorded (`tests/models/conftest.py:308890`). The same file defines wire projections `content_blocks(body, block_type)`, `message_shape(body)`, and `cache_breakpoints(body)` for pinning rendered fields without churning on conversation-shape changes (`tests/models/conftest.py:308913`, `tests/models/conftest.py:308945`, `tests/models/conftest.py:308973`). Per-model suites cover Anthropic (cache diagnostics, thinking-block binding, web tools, stream parity), Bedrock (cache, strict tool calls, native output), Google (code execution, image generation, media, structured output, transport), OpenRouter, xAI (search tools, thinking, stream parity), plus OpenAI chat/responses stream parity, fallback (4,537 lines), instrumentation, MCP sampling, and tool-choice matrices; `tests/providers/` holds one auth/client module per provider (Azure, Bedrock, Google, OpenAI-compatible HTTP clients, Gateway, VLLM, VoyageAI, xAI, zAI, etc.) and `tests/profiles/` holds resolution-matrix and per-provider profile tests.

## Realtime tests (`tests/realtime/`)
`tests/realtime/conftest.py:399693` is the realtime configuration: per-provider `try_import` gates (Google, gateway, OpenAI, xAI, Azure), `CASSETTES_DIR = Path(__file__).parent / 'cassettes'`, a hardcoded Azure realtime dev endpoint so recorded hosts stay stable, and a checked-in real SDP offer (`REAL_SDP_OFFER`) for recordable WebRTC signaling round-trips (`tests/realtime/conftest.py:399712`, `tests/realtime/conftest.py:399737`, `tests/realtime/conftest.py:399743`). Suites cover OpenAI/Azure/Google/xAI WebSocket lifecycles, session core, instrumentation, capabilities, inference, WebRTC, parity, and `ws_cassettes.py` replay plus a `simulation/` model-based harness (`_cassette_replay`, `_conformance`, `_invariants`, `_live`, `_openai_server`, `_truth`, `_wire`).

## Harness, evals, graph, and CLI suites
`tests/harness/conftest.py:119653` sets `pydantic_ai.models.ALLOW_MODEL_REQUESTS = False` and pins a session-scoped asyncio-only `anyio_backend`; it re-exports `dirty_equals` matchers (`IsDatetime`, `IsInstance`, `IsNow`, `IsPartialDict`, `IsStr`) with `TYPE_CHECKING` stubs so pyright-strict tests import from the conftest instead of `dirty_equals` directly (`tests/harness/conftest.py:119624`, `tests/harness/conftest.py:119657`). Harness sub-suites (each with its own `conftest.py` where needed) cover absurd/SQL fixtures, advisor, ask-user, AWS Lambda, background tools, browser use, sandbox backends (bubblewrap, E2B with `fake_e2b.py`, Modal with `fake_modal.py`, Sprites, SSH), capability creation, code mode (eager/speculation/DBOS/Temporal/websocket), coder, compaction (4,337-line `test_compaction.py` plus context-budget, fallback, provenance), conversation search, Day AI, dynamic workflow, Exa, experimental ACP, filesystem, gh_aw, GitHub/Google-workspace/Linear/Logfire-MCP/MCP auth/Memory/Modal/Notion/Ordinal/Planning/Playwright/PostHog/Pylon/Repair/Repro/Researcher/Shell/Skills/Slack/Spend/Subagents/System-reminders/Step-persistence/Trajectory-judge/Tool-output-limits/Warn-on-cache-busts/YouDotCom, media (with a module `vcr_config` setting `match_on` per `tests/AGENTS.md:167`), and docs/example/readme parity tests including `test_cassettes.py` and `test_docs_parity.py` (`tests/harness/conftest.py:119603`, `tests/harness/test_cassettes.py:146254`).
`tests/evals/` (with its own 20-line `conftest.py`) tests datasets (2,523 lines), evaluators, LLM-as-judge, multi-run, online, OTel, reporting, and typesafe judges (`tests/evals/conftest.py:99772`). `tests/graph/` covers the graph builder (execution, iteration, joins/reducers, decisions, broadcast/spread, mermaid rendering, OTel spans); `tests/ext/test_langchain.py` covers the LangChain extension; `tests/clai2/` (asyncio-pinned, ~130 modules) covers the CLI agent surface (auth, plugins, sessions, prompt surface, streaming, telemetry, worktrees); `tests/durable_exec/` covers Temporal/DBOS/Prefect workspaces and durable operations.

## Top-level agent-behavior tests (`tests/test_*.py`)
The `tests/test_*.py` layer holds the core behavior suites visible in the chunk: capabilities (4,780-line `test_capabilities.py` plus combine, deferred loading, events, image generation, native-or-local, node streaming, output lifecycle, pending messages, event-stream processing, spec at 3,809 lines, stream teardown, visit-and-replace), tools/toolsets (5,586-line `test_tools.py`, 3,241-line `test_toolsets.py`), messages (3,598 lines), history processor (2,222), thinking and thinking wire contracts, instruction IDs, instrumentation (cache health, content redaction), MCP (2,742), run cancellation (2,326), usage limits/attribution/extraction, cost and cost guards, concurrency, conversation,httpx/timeout defaults, SSRF (1,967), streaming errors, tenacity, UI/UI-web, workspace and workspace conformance, embeddings (2,654), code-execution files VCR, choices, CLI, docs parity, examples (1,943), format-as-XML, function schema/signature, JSON schema, and the cassette-hook/utils/conftest self-tests (`tests/test_cassette_hooks.py:414909`, `tests/test_cassette_utils.py:415121`, `tests/test_conftest.py:416489`).

## Recorded cassettes (`tests/cassettes/`, `tests/realtime/cassettes/`)
The majority of the 2336 chunk files are `version: 1` `interactions:` YAML recordings with `request: {method, uri, headers, body: {type: json|text, content}}`, `response: {status, headers, body}`, and `recorded_at` stamps, e.g. the Anthropic thinking round-trip cassette posting to `https://api.anthropic.com/v1/messages?beta=true` with `thinking: {type: enabled, budget_tokens: 1024}` (`tests/cassettes/test_ag_ui/test_thinking_roundtrip_anthropic.yaml:1590`). The corpus spans embeddings (Bedrock Cohere/Nova/Titan, Cohere, Google/Vertex, OpenAI, VoyageAI, task-prefix matrices), cache-prefix stability fixtures, code-execution files, model-name suggestions, images, choices, and ag_ui round-trips.

## Truncation note
The chunk truncates long files mid-fence with `... (truncated, N more characters)`; only the visible excerpts are summarized above. Cut in the sampled regions: the `tests/AGENTS.md` Key Fixtures list after the `blockbuster` entry (`tests/AGENTS.md:181`), `tests/cassette_utils.py` after `recorded_request_body` (`tests/cassette_utils.py:1582`), `tests/conftest.py` after its imports/`pytest_configure` header (`tests/conftest.py:84068`), `tests/models/conftest.py` after `cache_breakpoints` (`tests/models/conftest.py:308973`), `tests/realtime/conftest.py` after `REAL_SDP_OFFER` (`tests/realtime/conftest.py:399743`), `tests/harness/conftest.py` after the `anyio_backend` docstring (`tests/harness/conftest.py:119657`), and `tests/cost_guards.py` after `_leading_words` (`tests/cost_guards.py:84519`). Nearly all multi-hundred-line `tests/test_*.py`, `tests/models/test_*.py`, `tests/harness/**/test_*.py`, `tests/clai2/test_*.py`, `tests/durable_exec/**/test_*.py`, `tests/evals/test_*.py`, and `tests/realtime/test_*.py` modules are likewise cut mid-body; their full assertions and fixtures beyond the visible heads were not summarized.

**Covers:** `tests/AGENTS.md`, `tests/conftest.py`, `tests/_inline_snapshot.py`, `tests/cassette_hooks.py`, `tests/cassette_utils.py`, `tests/cost_guards.py`, `tests/capability_models.py`, `tests/benchmarks/`, `tests/models/`, `tests/providers/`, `tests/profiles/`, `tests/realtime/`, `tests/harness/`, `tests/evals/`, `tests/graph/`, `tests/ext/`, `tests/clai2/`, `tests/durable_exec/`, `tests/test_*.py`, `tests/cassettes/`, `tests/assets/`, `tests/example_modules/`
