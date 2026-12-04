[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# e2e-tests
**In one sentence:** The `e2e-tests/` directory runs live end-to-end checks against the real Claude API/CLI to verify agents, hooks, permissions, MCP tools, streaming, and session behavior.
## Key points
- E2E tests require a valid `ANTHROPIC_API_KEY` and fail (do not skip) when it is missing, via the session-scoped `api_key` fixture (`e2e-tests/conftest.py:20-28`).
- The suite pins `ANTHROPIC_DEFAULT_MODEL=claude-opus-5` and pins the anyio backend to `asyncio` only to avoid doubling live API cost/runtime (`e2e-tests/conftest.py:16`, `e2e-tests/conftest.py:32-39`).
- Every test is marked `@pytest.mark.e2e` plus `@pytest.mark.anyio`, runs `python -m pytest e2e-tests/ -v`, and costs ~1–3 API calls each (<$0.10 total) (`e2e-tests/README.md:33-50`, `e2e-tests/README.md:55-59`).
- Coverage spans custom `AgentDefinition` registration, large (~260KB) agent payloads via streaming-mode `initialize`, filesystem agents under `.claude/agents/`, and `setting_sources` isolation (`e2e-tests/test_agents_and_settings.py:42-62`, `e2e-tests/test_agents_and_settings.py:108-138`, `e2e-tests/test_agents_and_settings.py:142-209`).
- Hook, `can_use_tool`, and SDK MCP-server paths are exercised live, including `PreToolUse`/`PostToolUse` `permissionDecision`, `additionalContext`, `tool_use_id`, and `allowed_tools`/`disallowed_tools` enforcement (`e2e-tests/test_hook_events.py:19-62`, `e2e-tests/test_sdk_mcp_tools.py:54-94`).
- Streaming/session edge cases are covered live: `include_partial_messages` `StreamEvent`s, `forward_subagent_text` attribution via `parent_tool_use_id`, `/clear` → `ConversationResetMessage`, `origin` round-trip, truncating resume, store resume, and `query()` stdin-lifetime (`e2e-tests/test_include_partial_messages.py:24-89`, `e2e-tests/test_forward_subagent_text.py:68-99`, `e2e-tests/test_conversation_reset.py:22-53`).
- Failure and output surfaces are asserted live: API-error `ResultError` payload (never `"error result: success"`), `output_format={"type": "json_schema", ...}` → `ResultMessage.structured_output`, and `verbatim_prompts` blocking `@/path` expansion (`e2e-tests/test_error_results.py:22-60`, `e2e-tests/test_structured_output.py:20-65`, `e2e-tests/test_verbatim_prompts.py:53-116`).
---
## Harness: requirements, markers, and fixtures
Conventions for adding tests (`e2e-tests/README.md:102-110`):

1. Mark with `@pytest.mark.e2e`
2. Use the `api_key` fixture
3. Keep prompts simple to minimize cost
4. Verify actual tool execution, not mocked responses

```python
os.environ.setdefault("ANTHROPIC_DEFAULT_MODEL", "claude-opus-5")  # e2e-tests/conftest.py:16
```

```python
@pytest.fixture(scope="session")
def api_key():  # e2e-tests/conftest.py:19-28
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        pytest.fail("ANTHROPIC_API_KEY environment variable is required ...")
    return key

@pytest.fixture
def anyio_backend() -> str:  # e2e-tests/conftest.py:32-39
    return "asyncio"

def pytest_configure(config):  # e2e-tests/conftest.py:42-46
    config.addinivalue_line("markers", "e2e: marks tests as e2e tests requiring API key")
```

| Command / flag | Meaning |
|---|---|
| `python -m pytest e2e-tests/ -v` | Run all e2e tests |
| `python -m pytest e2e-tests/ -v -m e2e` | Run with e2e marker only |
| `python -m pytest e2e-tests/test_mcp_calculator.py::test_basic_addition -v` | Run one test (example from README; that file is not in this chunk) |
| `export ANTHROPIC_API_KEY="..."` | Required; suite fails without it |
| `pip install -e ".[dev]"` | Install dev dependencies |

CI runs on pushes to `main` and manual dispatch using `ANTHROPIC_API_KEY` from GitHub Secrets (`e2e-tests/README.md:80-86`).

## Agents and setting sources (`test_agents_and_settings.py`)
Verifies `ClaudeAgentOptions(agents={...})` surfaces names on the init `SystemMessage`, for both `ClaudeSDKClient` and `query()`:

```python
options = ClaudeAgentOptions(  # e2e-tests/test_agents_and_settings.py:43-54
    agents={"test-agent": AgentDefinition(
        description="A test agent for verification",
        prompt="You are a test agent. Always respond with 'Test agent activated'",
        tools=["Read"],
        model="sonnet")},
    max_turns=1)
# then: message.data.get("agents") contains "test-agent"
```

Stress case builds 20 agents × 13KB prompts (~260KB) and asserts all register via streaming-mode `initialize` over stdin with no size limits (`e2e-tests/test_agents_and_settings.py:108-138`).

Filesystem/settings cases use temp projects:

```python
options = ClaudeAgentOptions(setting_sources=["project"], cwd=project_dir, max_turns=1)  # e2e-tests/test_agents_and_settings.py:178-182
# .claude/agents/fs-test-agent.md must load AND AssistantMessage + ResultMessage must follow (issue #406)
options = ClaudeAgentOptions(cwd=project_dir, max_turns=1)  # default loads all sources; output_style == "local-test-style"
options = ClaudeAgentOptions(setting_sources=["user"], cwd=project_dir, max_turns=1)  # project slash command "testcmd" must NOT appear
options = ClaudeAgentOptions(setting_sources=["user", "project", "local"], cwd=project_dir, max_turns=1)  # local outputStyle IS applied
```

> Note: this chunk truncates `test_agents_and_settings.py` (2332 further characters not shown), so remaining assertions in that file are not covered here.

## Dynamic session control (`test_dynamic_control.py`, `test_conversation_reset.py`, `test_message_origin.py`)
`ClaudeSDKClient` mid-session operations:

```python
await client.set_permission_mode("acceptEdits")  # e2e-tests/test_dynamic_control.py:12-29
await client.set_model("haiku")                  # alias; retired IDs fail, None restores default
await client.set_model(None)                     # e2e-tests/test_dynamic_control.py:42-74
await client.interrupt()                         # e2e-tests/test_dynamic_control.py:77-97
await client.query("/clear")                     # yields ConversationResetMessage
```

`/clear` contract (`e2e-tests/test_conversation_reset.py:22-53`):

```python
assert reset.session_id == first_result.session_id
assert reset.new_conversation_id
assert reset.uuid
assert clear_result.session_id != first_result.session_id
```

`origin` round-trip (`e2e-tests/test_message_origin.py:15-59`): a streamed user message stamped `origin={"kind": "human"}` is echoed on that turn's `ResultMessage.origin`; an unstamped prompt yields `origin is None` (requires CLI >= 2.1.210).

## Hooks and permissions (`test_hooks.py`, `test_hook_events.py`, `test_tool_permissions.py`)
Hook callback shape:

```python
async def pre_tool_hook(input_data: HookInput, tool_use_id: str | None, context: HookContext) -> HookJSONOutput: ...
options = ClaudeAgentOptions(allowed_tools=["Bash"],
    hooks={"PreToolUse": [HookMatcher(matcher="Bash", hooks=[pre_tool_hook])]})
```

Covered behaviors:

- `PreToolUse` allow/deny with `permissionDecision`, `permissionDecisionReason`, `additionalContext`, `reason`, `systemMessage` (`e2e-tests/test_hooks.py:15-69`, `e2e-tests/test_hook_events.py:19-62`).
- `PostToolUse` receives `tool_use_id`, supports `additionalContext`, `continue_=False` + `stopReason`, `suppressOutput` (`e2e-tests/test_hook_events.py:66-110`, `e2e-tests/test_hooks.py:72-155`).
- `Notification` registration is smoke-tested; when it fires `hook_event_name == "Notification"` with non-null `notification_type` (`e2e-tests/test_hook_events.py:113-157`).
- Multi-hook registration asserts both `PreToolUse` and `PostToolUse` fire for one Bash call (`e2e-tests/test_hook_events.py:160-197`).
- `can_use_tool(tool_name, input_data, context)` must be invoked for non-auto-allowed tools (`touch`, `Write`); one-shot `query()` with only `can_use_tool` keeps stdin open for the verdict (`e2e-tests/test_tool_permissions.py:11-60`, `e2e-tests/test_tool_permissions.py:106-144`).

## SDK MCP tools (`test_sdk_mcp_tools.py`)
Inline server pattern:

```python
@tool("echo", "Echo back the input text", {"text": str})  # e2e-tests/test_sdk_mcp_tools.py:22-29
async def echo_tool(args): return {"content": [{"type": "text", "text": f"Echo: {args['text']}"}]}
server = create_sdk_mcp_server(name="test", version="1.0.0", tools=[echo_tool])
options = ClaudeAgentOptions(mcp_servers={"test": server}, allowed_tools=["mcp__test__echo"])
```

Matrix: single-tool execution, `disallowed_tools=["mcp__test__echo"]` blocks echo but allows greet, multi-tool sequence, and no-`allowed_tools` means the tool does not execute (`e2e-tests/test_sdk_mcp_tools.py:22-169`).

## Streaming, subagents, and transcripts (`test_include_partial_messages.py`, `test_forward_subagent_text.py`, `test_subagent_session_reads.py`)
`include_partial_messages=True` yields `StreamEvent`s (`message_start`, `content_block_start`, `content_block_delta`, `content_block_stop`, `message_stop`) interleaved with `AssistantMessage` (`ThinkingBlock` + `TextBlock`) and a final `ResultMessage(subtype="success")`; default omits all `StreamEvent`s (`e2e-tests/test_include_partial_messages.py:24-89`, `e2e-tests/test_include_partial_messages.py:133-160`). Thinking deltas combine into coherent text (`delta.type == "thinking_delta"`, `thinking={"type": "enabled", "budget_tokens": 8000, "display": "summarized"}`) (`e2e-tests/test_include_partial_messages.py:94-131`).

Subagent text forwarding:

```python
options = ClaudeAgentOptions(forward_subagent_text=True,  # e2e-tests/test_forward_subagent_text.py:21-37
    agents={"greeter": AgentDefinition(description=..., prompt=..., model="haiku", background=False)},
    allowed_tools=["Agent", "Task"], max_turns=4)
# True: subagent text arrives as AssistantMessage with parent_tool_use_id in Agent tool_use ids
# False (default): only tool_use/tool_result surface; TextBlock must not leak
```

Transcript reads (`e2e-tests/test_subagent_session_reads.py:30-108`): after an `Agent`-tool run, `get_subagent_messages()`/`list_subagents()` (transcript + `.meta.json`) and `get_subagent_messages_from_store()`/`list_subagents_from_store()` (mirrored `agent_metadata`) both attribute messages via `parent_tool_use_id`, with `parent_agent_id is None` for main-session spawns.

## Run lifetime, resume, stderr (`test_run_end.py`, `test_truncating_resume.py`, `test_session_store_resume_settings.py`, `test_stderr_callback.py`)
One-shot `query()` with hooks/`can_use_tool`/SDK MCP holds stdin open; it closes at session idle signaled via `CLAUDE_CODE_SDK_READS_SESSION_STATE`, else at first result; `sdk_host_only` `session_state_changed` frames stay out of the caller stream unless the caller sets `CLAUDE_CODE_EMIT_SESSION_STATE_EVENTS=1` (`e2e-tests/test_run_end.py:1-30`, `e2e-tests/test_run_end.py:60-80`, `e2e-tests/test_run_end.py:101-190`).

Truncating resume builds two turns (`"Reply with exactly: one"` / `"two"`), then forks with `resume=session_id, fork_session=True, resume_session_at=<turn-1 assistant uuid>, resume_drops_turn=<turn-2 prompt uuid>`; matching UUIDs yield `[TURN_1, TURN_3]` in the fork and leave the source `[TURN_1, TURN_2]`; a wrong UUID raises `ProcessError("Resume rejected by --resume-drops-turn: ...")` (`e2e-tests/test_truncating_resume.py:1-22`, `e2e-tests/test_truncating_resume.py:60-110`).

Store resume seeds `InMemorySessionStore`, writes `settings.json: {"outputStyle": "Explanatory"}` into the caller `CLAUDE_CONFIG_DIR`, deletes on-disk transcripts, and asserts the resumed `init.output_style == "Explanatory"` with the same `session_id` (`e2e-tests/test_session_store_resume_settings.py:1-22`, `e2e-tests/test_session_store_resume_settings.py:60-99`).

Stderr: `ClaudeAgentOptions(stderr=capture_stderr, cwd=str(tmp_path))` on a clean scratch dir captures no lines without debug mode (`e2e-tests/test_stderr_callback.py:12-36`).

## Errors and structured output (`test_error_results.py`, `test_structured_output.py`, `test_verbatim_prompts.py`)
Bad-model shape (`_BAD_MODEL = "claude-nonexistent-model-for-sdk-e2e"`): `query()` yields the error `ResultMessage` first (`is_error=True`, `subtype="success"`, `terminal_reason="api_error"`), then raises `ResultError` (a `ProcessError`) whose text contains `result` prose, never `"error result: success"`, with `exc.subtype/result/session_id/terminal_reason/api_error_status` matching the message (`e2e-tests/test_error_results.py:13-60`).

Structured output:

```python
options = ClaudeAgentOptions(  # e2e-tests/test_structured_output.py:33-38
    output_format={"type": "json_schema", "schema": schema},
    permission_mode="acceptEdits", cwd=".")
# asserts ResultMessage.structured_output validates: file_count/has_tests,
# nested analysis.words, enum test_framework in [pytest|unittest|nose|unknown]
```

Verbatim prompts (`tools=[]`, `setting_sources=[]`, `model="haiku"`): default expands `@/absolute/path` so the model sees the planted `MARKER-*`; `verbatim_prompts=True` delivers it literally for both `query()` string prompts and `ClaudeSDKClient.query()` (`e2e-tests/test_verbatim_prompts.py:1-20`, `e2e-tests/test_verbatim_prompts.py:40-116`).

**Covers:** `e2e-tests/README.md`, `e2e-tests/conftest.py`, `e2e-tests/test_agents_and_settings.py` (truncated in source chunk), `e2e-tests/test_conversation_reset.py`, `e2e-tests/test_dynamic_control.py`, `e2e-tests/test_error_results.py`, `e2e-tests/test_forward_subagent_text.py`, `e2e-tests/test_hook_events.py`, `e2e-tests/test_hooks.py`, `e2e-tests/test_include_partial_messages.py`, `e2e-tests/test_message_origin.py`, `e2e-tests/test_run_end.py`, `e2e-tests/test_sdk_mcp_tools.py`, `e2e-tests/test_session_store_resume_settings.py`, `e2e-tests/test_stderr_callback.py`, `e2e-tests/test_structured_output.py`, `e2e-tests/test_subagent_session_reads.py`, `e2e-tests/test_tool_permissions.py`, `e2e-tests/test_truncating_resume.py`, `e2e-tests/test_verbatim_prompts.py`
