[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# integration_tests
**In one sentence:** The `integration_tests` component exercises the exact wheel/sdist produced by `uv build` after installing it into clean virtual environments across live-model, service-backed, packaging, and security profiles.
## Key points
- Tests run only against the packaged artifact installed in isolated environments and verify it resolves from `site-packages` inside `sys.prefix`, never from the working tree (`integration_tests/conftest.py:203`, `integration_tests/README.md:3`).
- Execution is available only through `make integration-tests-*` targets and `.github/scripts/run_integration_tests.py`; there is no integration execution skill and tests never run under ordinary `make tests` (`integration_tests/README.md:15`).
- Profiles are split into local-only (`packaging`, `prospective-contract`, `prospective-platform`, `containers`, `security`, `mcp-v1`, `extras`, which strip an inherited `OPENAI_API_KEY`) and live (`core`, `providers`, `realtime`, `voice`, `hosted`, `full`, `release`, `nightly`, `manual`, which require `OPENAI_API_KEY_SOURCE=service-account`) (`integration_tests/README.md:17`).
- The `conftest.py` harness gates live markers (`core`, `providers`, `realtime`, `voice`, `hosted`), external-provider parametrization via `OPENAI_AGENTS_INTEGRATION_EXTERNAL_PROVIDERS`/`OPENAI_AGENTS_INTEGRATION_DIRECT_PROVIDERS`, and strict skip-or-fail behavior (`integration_tests/conftest.py:12`, `integration_tests/conftest.py:27`, `integration_tests/conftest.py:136`).
- The packaging profile validates the rolling public-API manifest in `tests/fixtures/released_api_contract.json` and the historical `RunState` corpus in `tests/fixtures/run_state/` for schema rewrite, semantic preservation, idempotence, and approval resume (`integration_tests/packaging/test_released_api_contract.py:15`, `integration_tests/packaging/test_run_state_compatibility.py:19`).
- The security profile checks packaged credential redaction via `_redaction_observables` and runs a model-controlled environment/filesystem/process inspection inside a local Docker sandbox through the public `Runner` lifecycle (`integration_tests/security/test_local_sandbox_isolation.py:35`, `integration_tests/_contract_state.py:17`).
- Every live test has a 75-second timeout, writes a per-profile JUnit report to `.tmp/integration-tests/results/<profile>/`, and defaults to `gpt-5.6` (LiteLLM function-tool cases use `openai/gpt-4.1-mini`) (`integration_tests/pytest.ini:5`, `integration_tests/README.md:25`, `integration_tests/conftest.py:218`).
---
## Execution profiles and environment config
Release-oriented entry points (verbatim, `integration_tests/README.md:5`):

```
export UV_DEFAULT_INDEX=https://pypi.org/simple
test "${OPENAI_API_KEY_SOURCE:-}" = service-account
make integration-tests
```

Focused targets include `make integration-tests-packaging`, `make integration-tests-prospective-contract`, `make integration-tests-prospective-platform`, `make integration-tests-security`, `make integration-tests-containers`, `make integration-tests-mcp-v1`, `make integration-tests-core`, `make integration-tests-providers`, `make integration-tests-providers-external`, `make integration-tests-providers-all`, `make integration-tests-realtime`, `make integration-tests-voice`, `make integration-tests-hosted`, and `make integration-tests-extras` (`integration_tests/README.md:9`).

| Env var | Purpose |
|---|---|
| `OPENAI_API_KEY` + `OPENAI_API_KEY_SOURCE=service-account` | Required for all live OpenAI calls (`integration_tests/README.md:19`) |
| `OPENAI_AGENTS_INTEGRATION_MODEL` | General model override, default `gpt-5.6` (`integration_tests/conftest.py:218`) |
| `OPENAI_AGENTS_INTEGRATION_REALTIME_MODEL` | Realtime override, default `gpt-realtime-2.1` (`integration_tests/conftest.py:222`) |
| `OPENAI_AGENTS_INTEGRATION_ANY_LLM_MODELS`, `OPENAI_AGENTS_INTEGRATION_LITELLM_MODELS` | Comma-separated adapter model lists; non-OpenAI entries require explicit external-provider execution (`integration_tests/README.md:21`, `integration_tests/conftest.py:227`) |
| `OPENAI_AGENTS_INTEGRATION_MCP_SERVER_URL` | Trusted DeepWiki-compatible hosted MCP server exposing `ask_wiki_question` (`integration_tests/README.md:19`) |
| `OPENROUTER_API_KEY` + `--external-providers` | `make integration-tests-providers-external` gateway for OpenAI/Anthropic/Google models (`integration_tests/README.md:23`) |
| `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`/`GOOGLE_API_KEY` | Direct-provider credentials for `--all` / `providers-all` (`integration_tests/README.md:23`) |
| `OPENAI_AGENTS_INTEGRATION_STRICT=1` | Fail instead of skip when a live feature is unconfigured; always on for `containers`, `release`, `security` (`integration_tests/README.md:29`, `integration_tests/conftest.py:128`) |
| `OPENAI_AGENTS_INTEGRATION_SECURITY_IMAGE` | Pre-approved replacement for default `busybox:1.36.1` (`integration_tests/README.md:31`) |
| `OPENAI_AGENTS_INTEGRATION_PYTHON` | Interpreter for isolated envs, e.g. `3.10` for minimum-version boundary (`integration_tests/README.md:39`) |
| `OPENAI_AGENTS_INTEGRATION_DISABLE_PROXY=1` | Connect without inherited proxy settings (`integration_tests/README.md:27`) |

## Harness: conftest and pytest.ini
`LIVE_MARKERS` gates credential checks (verbatim, `integration_tests/conftest.py:12`):

```
LIVE_MARKERS = frozenset({"core", "providers", "realtime", "voice", "hosted"})
```

External-provider opt-in (verbatim, `integration_tests/conftest.py:27`):

```
def _external_providers_enabled() -> bool:
    return os.environ.get("OPENAI_AGENTS_INTEGRATION_EXTERNAL_PROVIDERS", "").lower() in {
        "1",
        "true",
        "yes",
    }
```

Strict helper (verbatim, `integration_tests/conftest.py:136`):

```
def skip_or_fail(reason: str) -> None:
    if _strict():
        pytest.fail(reason)
    pytest.skip(reason)
```

Session fixtures expose `integration_model` (default `"gpt-5.6"`), `integration_realtime_model` (default `"gpt-realtime-2.1"`), `any_llm_models` (default `[f"openai/{integration_model}"]`), `litellm_models` (default `["openai/gpt-4.1-mini"]`), and `integration_pcm_audio` synthesized via `client.audio.speech.with_streaming_response.create(model="gpt-4o-mini-tts", voice="alloy", ...)` (`integration_tests/conftest.py:218`).

`pytest.ini` contract (verbatim, `integration_tests/pytest.ini:1`):

```
[pytest]
asyncio_mode = auto
asyncio_default_fixture_loop_scope = session
asyncio_default_test_loop_scope = session
timeout = 75
junit_logging = no
junit_log_passing_tests = false
testpaths = .
```

Markers table (`integration_tests/pytest.ini:9`):

| Marker | Meaning |
|---|---|
| `packaging`, `packaging_dependency`, `distribution_smoke` | Distribution contents, optional-dependency contracts, sdist smoke |
| `security`, `containers`, `mcp_compat`, `extras` | Redaction/sandbox, Docker-backed, MCP compat, extras matrix |
| `core` | Live Responses and Chat Completions |
| `external_provider`, `providers` | Non-`OPENAI_API_KEY` gateway and AnyLLM/LiteLLM adapters |
| `realtime`, `voice`, `hosted` | Realtime WebSocket, STT/TTS, hosted MCP/multi-agent/programmatic tools |
| `nightly`, `manual` | Extended and expensive/externally-provisioned coverage |

## API contract and RunState compatibility
- `integration_tests/_contract_surface.py:1` parses the release policy and describes public surfaces (`SubmoduleExportPolicy`, `OptionalDependencyInstallation`, `load_api_contract`, `load_submodule_export_policy`).
- `integration_tests/_contract_support.py:1` promotes the next rolling release contract (`build_released_api_contract(contract, *, baseline, baseline_commit, agents_module=None, release_policy=None)`), merging canonical imports, public properties, class contracts, type aliases, and TypedDicts.
- `integration_tests/_contract_validation.py:277` compares the released contract to the live surface via `validate_released_api_contract(contract, *, agents_module=None)`, with parameter, Pydantic-field, property, class, TypedDict, and type-alias validators.
- `integration_tests/_contract_state.py:17` collects redaction observables and validates historical fixtures: `validate_historical_run_state_fixture(path)`, `validate_historical_resume_behavior(path, *, feature, decision=None)`, plus sandbox-state and mount-credential normalizers.
- `integration_tests/packaging/test_released_api_contract.py:15` loads `tests/fixtures/released_api_contract.json` and prospective-contract env `OPENAI_AGENTS_PROSPECTIVE_RELEASE_CONTRACT`, checking optional-dependency extras/installations.
- `integration_tests/packaging/test_run_state_compatibility.py:19` reads `tests/fixtures/run_state/sources.json` and asserts rewrite, semantic preservation, idempotence, and `pending_tool_approval` approve/reject plus `canonical_invocation_identity` resume.
- `integration_tests/packaging/test_distribution_contents.py:1`, `test_optional_extras.py:11`, `test_provider_selection.py:1`, and `test_mcp_compat.py:1` check sdist/wheel contents, independent extra installs, provider routing, and MCP client version compat.

## openai/: live core coverage
All files carry `pytestmark = pytest.mark.core` (e.g. `integration_tests/openai/test_sessions.py:22`):

- `test_responses.py`, `test_chat_completions.py` — Responses vs Chat Completions paths, structured outputs, streaming.
- `test_handoffs.py`, `test_guardrails.py`, `test_execution_controls.py` — handoffs, input/output and tool guardrails, max-turns/retries/controls.
- `test_approval_resume.py`, `test_sessions.py` — tool-approval pause/resume, `SQLiteSession` persistence across reopened instances, explicit input replay, conversation/compaction sessions.
- `test_retry.py`, `test_tracing.py`, `test_websocket.py`, `test_model_settings.py` — retry on `APIConnectionError`, trace collection, Responses WebSocket sessions, reasoning/effort and model settings.

## providers/: adapter coverage
- `integration_tests/providers/test_any_llm.py:12` (`pytestmark = pytest.mark.providers`) runs the AnyLLM adapter matrix from `any_llm_models` (`OPENAI_AGENTS_INTEGRATION_ANY_LLM_MODELS`).
- `integration_tests/providers/test_litellm.py:12` (`pytestmark = pytest.mark.providers`) runs the LiteLLM adapter matrix from `litellm_models` (default `openai/gpt-4.1-mini`, Chat Completions-native to avoid the Responses bridge).
- `conftest.py` maps `openrouter/` → `OPENROUTER_API_KEY`, `anthropic/` → `ANTHROPIC_API_KEY`, `gemini/`/`google/` → `GEMINI_API_KEY`/`GOOGLE_API_KEY`, else `OPENAI_API_KEY` (`integration_tests/conftest.py:142`).

## hosted/: hosted tools and multi-agent
All files carry `pytestmark = pytest.mark.hosted` (e.g. `integration_tests/hosted/test_code_interpreter.py:9`):

- `test_code_interpreter.py` — `CodeInterpreterTool(tool_config={"type": "code_interpreter", "container": {"type": "auto"}})` with `RunConfig(tracing_disabled=True, reasoning_item_id_policy="omit")` and reasoning-item replay.
- `test_local_tool_families.py` — `CustomTool` raw-string inputs/outputs and `ShellTool(executor=execute_shell)` with `ShellCommandRequest`, including approval-gated serialized `RunState` resume.
- `test_mcp.py` — `HostedMCPTool(tool_config={"type": "mcp", "server_label": ..., "server_url": server_url, "require_approval": "never"|"always"})` against `OPENAI_AGENTS_INTEGRATION_MCP_SERVER_URL` (default `https://mcp.deepwiki.com/mcp`), plus approve/reject resume via `RunState.from_json`.
- `test_multi_agent.py` — `OpenAIHostedMultiAgentModel(model=model_name, config=HostedMultiAgentConfig(max_concurrent_subagents=2))` with `get_hosted_agent_metadata(ctx)` caller tracking.
- `test_programmatic_tool_calling.py` — `ProgrammaticToolCallingTool()` with `@tool(allowed_callers=["programmatic"])`, `tool_choice="programmatic_tool_calling"`, program-owned `ResponseFunctionToolCall.caller.type == "program"` assertions and filtered-handoff history.
- `test_tool_search.py`, `test_web_search.py` — namespaced tool search and `WebSearchTool` provider-owned call items.

## realtime/ and voice/
- `integration_tests/realtime/test_realtime.py:25` (`pytestmark = pytest.mark.realtime`) drives `RealtimeRunner`/`RealtimeAgent` text sessions (`model_config={"initial_model_settings": {"model_name": integration_realtime_model, "output_modalities": ["text"]}}`), function tools, guardrails, handoffs, and usage events.
- `integration_tests/voice/test_voice_pipeline.py:11` (`pytestmark = pytest.mark.voice`) runs `VoicePipeline(workflow=SingleAgentVoiceWorkflow(agent), config={"tracing_disabled": True, "stt_settings": {"language": "en"}, "tts_settings": {"voice": "alloy"}})` over `AudioInput(buffer=audio)` parametrized by `audio_dtype` `int16`/`float32`.

## containers/ and security/
- `integration_tests/containers/test_dapr_redis.py:47` pins `DAPR_IMAGE = "daprio/daprd:1.16.2@sha256:3ae30..."`, starts `redis:7-alpine` plus a `daprd` sidecar on a shared Testcontainers `Network`, and tests `DaprSession.from_address(session_id, state_store_name="statestore", dapr_address=...)` ping/add/get/pop/clear plus `Runner.run(..., session=session)` history.
- `integration_tests/security/test_local_sandbox_isolation.py:35` (`pytestmark = pytest.mark.security`, plus `pytest.mark.containers`) runs the `_INSPECTION_SCRIPT` (environment/filesystem/process dump) through the `Runner`-owned local sandbox and asserts credentials never leak into `_redaction_observables` output.
- `integration_tests/security/test_packaged_mount_redaction.py:25` checks mount-stderr redaction with `_FailingMountSession`, `Manifest`, `FuseMountPattern`/`MountpointMountPattern`, and `MountConfigError`/`MountCommandError`.

**Covers:** `integration_tests/README.md`, `integration_tests/__init__.py`, `integration_tests/_contract_state.py`, `integration_tests/_contract_support.py`, `integration_tests/_contract_surface.py`, `integration_tests/_contract_validation.py`, `integration_tests/conftest.py`, `integration_tests/containers/test_dapr_redis.py`, `integration_tests/hosted/`, `integration_tests/openai/`, `integration_tests/packaging/`, `integration_tests/providers/`, `integration_tests/pytest.ini`, `integration_tests/realtime/test_realtime.py`, `integration_tests/security/`, `integration_tests/voice/test_voice_pipeline.py`

Note on chunk truncation: the source chunk truncates the `README.md` packaging/security/containers sentence at 2000 chars and abbreviates long bodies for `_contract_support.py`, `_contract_surface.py`, `_contract_validation.py`, `containers/test_dapr_redis.py`, `hosted/test_programmatic_tool_calling.py`, and `openai/test_execution_controls.py`; claims above use only the visible excerpt lines, not the cut portions.
