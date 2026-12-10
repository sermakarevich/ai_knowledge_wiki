[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** The `examples/` directory is a runnable usage-pattern catalog showing how to call `query`/`ClaudeSDKClient` with agents, hooks, MCP tools, plugins, setting sources, streaming, budgets, and reference `SessionStore` backends.
## Key points
- `examples/` holds 22 source files covering queries, agents, hooks, MCP, plugins, streaming, and session-store adapters (`05-examples.md:5`).
- `quick_start.py` shows the three baseline patterns: bare `query(prompt=...)`, `ClaudeAgentOptions(system_prompt=..., max_turns=...)`, and `allowed_tools=["Read", "Write"]` (`examples/quick_start.py:18`, `examples/quick_start.py:31`, `examples/quick_start.py:50`).
- `agents.py` defines inline `AgentDefinition(description=..., prompt=..., tools=..., model=...)` entries (`code-reviewer`, `doc-writer`, `analyzer`/`tester`) passed via `ClaudeAgentOptions(agents={...})` (`examples/agents.py:27`, `examples/agents.py:59`, `examples/agents.py:88`).
- `hooks.py` configures `ClaudeAgentOptions(hooks={"PreToolUse": [HookMatcher(matcher="Bash", hooks=[...])], ...})` with callbacks returning `permissionDecision: allow/deny`, `additionalContext`, `continue_`/`stopReason`, and `systemMessage` (`examples/hooks.py:162`, `examples/hooks.py:106`, `examples/hooks.py:145`).
- `mcp_calculator.py` builds an in-process server with `@tool("add", ...)` handlers plus `create_sdk_mcp_server(name="calculator", version="2.0.0", tools=[...])` wired as `mcp_servers={"calc": calculator}` and `allowed_tools=["mcp__calc__add", ...]` (`examples/mcp_calculator.py:22`, `examples/mcp_calculator.py:141`, `examples/mcp_calculator.py:156`).
- `session_stores/` provides three reference `SessionStore` adapters (S3 JSONL parts, Redis lists/zsets, Postgres `jsonb` rows) validated by `run_session_store_conformance`, plus install/test/env-var docs (`examples/session_stores/README.md:1`, `examples/session_stores/README.md:15`, `examples/session_stores/README.md:37`).
- `streaming_mode.py` / `streaming_mode_ipython.py` / `streaming_mode_trio.py` demonstrate `ClaudeSDKClient` streaming via `query()`, `receive_response()` / `receive_messages()`, `interrupt()`, multi-turn follow-ups, and `trio.run()` (`examples/streaming_mode.py:60`, `examples/streaming_mode.py:134`, `examples/streaming_mode_trio.py:79`).
- `setting_sources.py`, `tools_option.py`, `system_prompt.py`, `max_budget_usd.py`, `tool_permission_callback.py`, and `stderr_callback_example.py` isolate single options: `setting_sources`, `tools`, `system_prompt`, `max_budget_usd`, `can_use_tool`, and `stderr` (`examples/setting_sources.py:27`, `examples/tools_option.py:21`, `examples/system_prompt.py:30`, `examples/max_budget_usd.py:35`, `examples/tool_permission_callback.py:110`, `examples/stderr_callback_example.py:23`).
---
## Quick start and one-shot `query`
Verbatim entry points from `examples/quick_start.py`:

```python
async for message in query(prompt="What is 2 + 2?"):
# ...
options = ClaudeAgentOptions(
    system_prompt="You are a helpful assistant that explains things simply.",
    max_turns=1,
)
options = ClaudeAgentOptions(
    allowed_tools=["Read", "Write"],
    system_prompt="You are a helpful file assistant.",
)
```

Covers `basic_example()` (bare prompt), `with_options_example()` (`system_prompt`, `max_turns`), and `with_tools_example()` (`allowed_tools`) (`examples/quick_start.py:14`, `examples/quick_start.py:26`, `examples/quick_start.py:45`).

## Custom agents (`agents.py`, `filesystem_agents.py`)
Inline agents:

```python
options = ClaudeAgentOptions(
    agents={
        "code-reviewer": AgentDefinition(
            description="Reviews code for best practices and potential issues",
            prompt="You are a code reviewer. ...",
            tools=["Read", "Grep"],
            model="sonnet",
        ),
    },
)
async for message in query(
    prompt="Use the code-reviewer agent to review the code in src/claude_agent_sdk/types.py",
    options=options,
):
```

Variants: `doc-writer` (`tools=["Read", "Write", "Edit"]`), and multi-agent `analyzer` (`tools=["Read", "Grep", "Glob"]`) plus `tester` (`tools=["Read", "Write", "Bash"]`, `model="sonnet"`) with `setting_sources=["user", "project"]` (`examples/agents.py:35`, `examples/agents.py:65`, `examples/agents.py:94`).

Filesystem agents (`examples/filesystem_agents.py`):

```python
options = ClaudeAgentOptions(
    setting_sources=["project"],
    cwd=sdk_dir,
)
async with ClaudeSDKClient(options=options) as client:
    await client.query("Say hello in exactly 3 words")
```

It extracts loaded agents from the `init` `SystemMessage` (`msg.data.get("agents", [])`, string-or-`{"name": ...}` entries) and checks for `"test-agent"` from `.claude/agents/test-agent.md` (`examples/filesystem_agents.py:28`, `examples/filesystem_agents.py:52`, `examples/filesystem_agents.py:89`).

## Hooks (`hooks.py`)
Hook callbacks share the signature:

```python
async def check_bash_command(
    input_data: HookInput, tool_use_id: str | None, context: HookContext
) -> HookJSONOutput:
```

| Example function | Event / matcher | Mechanism shown |
|---|---|---|
| `example_pretooluse` | `PreToolUse` / `matcher="Bash"` | `check_bash_command` denies commands containing `foo.sh` via `permissionDecision: deny` (`examples/hooks.py:156`, `examples/hooks.py:46`) |
| `example_userpromptsubmit` | `UserPromptSubmit` / `matcher=None` | `add_custom_instructions` injects `additionalContext: "My favorite color is hot pink"` (`examples/hooks.py:205`, `examples/hooks.py:71`) |
| `example_posttooluse` | `PostToolUse` / `matcher="Bash"` | `review_tool_output` returns `systemMessage`, `reason`, and `additionalContext` on error output (`examples/hooks.py:221`, `examples/hooks.py:86`) |
| `example_decision_fields` | `PreToolUse` / `matcher="Write"` | `strict_approval_hook` denies `Write` paths containing `important`, allows the rest with `permissionDecision: allow` (`examples/hooks.py:245`, `examples/hooks.py:107`) |
| `example_continue_control` | `PostToolUse` / `matcher="Bash"` | `stop_on_error_hook` returns `continue_: False` plus `stopReason`/`systemMessage` on `critical` output (`examples/hooks.py:281`, `examples/hooks.py:140`) |

CLI dispatch is `hooks.py all | PreToolUse | UserPromptSubmit | PostToolUse | DecisionFields | ContinueControl` (`examples/hooks.py:303`).

## MCP calculator (`mcp_calculator.py`)
In-process tools:

```python
@tool("add", "Add two numbers", {"a": float, "b": float})
async def add_numbers(args: dict[str, Any]) -> dict[str, Any]:
    result = args["a"] + args["b"]
    return {"content": [{"type": "text", "text": f"{args['a']} + {args['b']} = {result}"}]}
calculator = create_sdk_mcp_server(
    name="calculator",
    version="2.0.0",
    tools=[add_numbers, subtract_numbers, multiply_numbers, divide_numbers, square_root, power],
)
options = ClaudeAgentOptions(
    mcp_servers={"calc": calculator},
    allowed_tools=["mcp__calc__add", "mcp__calc__subtract", "mcp__calc__multiply",
                   "mcp__calc__divide", "mcp__calc__sqrt", "mcp__calc__power"],
)
```

Error cases return `{"is_error": True, ...}` (divide-by-zero, negative `sqrt`) (`examples/mcp_calculator.py:22`, `examples/mcp_calculator.py:49`, `examples/mcp_calculator.py:141`, `examples/mcp_calculator.py:156`).

## Plugins (`plugin_example.py`, `plugins/demo-plugin/`)
Local plugin load:

```python
plugin_path = Path(__file__).parent / "plugins" / "demo-plugin"
options = ClaudeAgentOptions(
    plugins=[{"type": "local", "path": str(plugin_path)}],
    max_turns=1,
)
```

Verification reads `SystemMessage(subtype="init").data.get("plugins", [])` and prints `name`/`path` (`examples/plugin_example.py:29`, `examples/plugin_example.py:42`). Demo plugin manifest (`examples/plugins/demo-plugin/.claude-plugin/plugin.json:1`):

```json
{"name": "demo-plugin", "description": "A demo plugin showing how to extend Claude Code with custom commands", "version": "1.0.0", "author": {"name": "Claude Code Team"}}
```

plus `commands/greet.md` custom `/greet` command (`examples/plugins/demo-plugin/commands/greet.md:1`).

## Setting sources, tools option, system prompt
`setting_sources` values: `"user"` (`~/.claude/`), `"project"` (`.claude/`), `"local"` (`.claude-local/`); `None` loads CLI defaults, `[]` disables all filesystem sources (`examples/setting_sources.py:7`, `examples/setting_sources.py:27`). Four probes (`default`, `disable_all`, `user_only`, `project_and_user`) assert `/commit` visibility from the `init` message's `slash_commands` (`examples/setting_sources.py:47`, `examples/setting_sources.py:147`).

`tools_option.py` contrasts `tools=["Read", "Glob", "Grep"]`, `tools=[]` (disables built-ins), and `tools={"type": "preset", "preset": "claude_code"}`; each prints `message.data.get("tools", [])` from the `init` message (`examples/tools_option.py:21`, `examples/tools_option.py:44`, `examples/tools_option.py:73`).

`system_prompt.py` contrasts no prompt, string prompt (`"You are a pirate assistant. ..."`), preset (`{"type": "preset", "preset": "claude_code"}`), and preset-with-`append` (`"Always end your response with a fun fact."`) (`examples/system_prompt.py:14`, `examples/system_prompt.py:26`, `examples/system_prompt.py:46`, `examples/system_prompt.py:58`).

## Budgets, permissions, stderr, partial messages
Budget (`examples/max_budget_usd.py`):

```python
options = ClaudeAgentOptions(max_budget_usd=0.10)
# tight budget -> ResultMessage(subtype="error_max_budget_usd")
```

Notes: checking happens after each API call so cost may overshoot by one call (`examples/max_budget_usd.py:35`, `examples/max_budget_usd.py:55`, `examples/max_budget_usd.py:72`).

Permission callback (`examples/tool_permission_callback.py`): `ClaudeAgentOptions(can_use_tool=my_permission_callback, permission_mode="default", cwd=".")` where `my_permission_callback(tool_name, input_data, context)` returns `PermissionResultAllow(updated_input=...)` or `PermissionResultDeny(message=...)`; auto-allows `Read/Glob/Grep`, redirects non-`./`-or-`/tmp/` writes to `./safe_output/`, denies `rm -rf`/`sudo`/`chmod 777`/`dd if=`/`mkfs` (`examples/tool_permission_callback.py:26`, `examples/tool_permission_callback.py:46`, `examples/tool_permission_callback.py:110`).

Stderr capture (`examples/stderr_callback_example.py`): `ClaudeAgentOptions(stderr=stderr_callback)` with `def stderr_callback(message: str)`; verbose logs need `extra_args={"debug-file": ...}` instead (`examples/stderr_callback_example.py:13`, `examples/stderr_callback_example.py:23`).

Partial streaming (`examples/include_partial_messages.py`): `ClaudeAgentOptions(include_partial_messages=True, model="claude-sonnet-4-5", max_turns=2, env={"MAX_THINKING_TOKENS": "8000"})` with explicit `connect()`/`disconnect()` and interleaved `StreamEvent` messages (`examples/include_partial_messages.py:14`, `examples/include_partial_messages.py:26`).

## Streaming client (`streaming_mode*.py`)
Core loop shared by all variants:

```python
async with ClaudeSDKClient() as client:
    await client.query("What is 2+2?")
    async for msg in client.receive_response():
        display_message(msg)
```

Covered patterns: basic streaming, multi-turn follow-ups, background `receive_messages()` for concurrent send/receive, `interrupt()` (requires active consumption), manual `AssistantMessage`/`ToolUseBlock`/`ToolResultBlock` inspection, `ClaudeAgentOptions(allowed_tools=["Read", "Write"], system_prompt=..., env={"ANTHROPIC_MODEL": "claude-sonnet-4-5"})`, async-iterable prompts (`{"type": "user", "message": {...}, "parent_tool_use_id": None, "session_id": ...}`), and bash-command tool-use display (`examples/streaming_mode.py:60`, `examples/streaming_mode.py:75`, `examples/streaming_mode.py:98`, `examples/streaming_mode.py:134`, `examples/streaming_mode.py:177`, `examples/streaming_mode.py:214`, `examples/streaming_mode.py:249`, `examples/streaming_mode.py:302`). `streaming_mode_ipython.py` adds copy-paste snippets: persistent `connect()`/`disconnect()`, `asyncio.timeout(20.0)` error handling, message-generator, and list-collect (`messages = [msg async for msg in client.receive_response()]`) (`examples/streaming_mode_ipython.py:46`, `examples/streaming_mode_ipython.py:60`, `examples/streaming_mode_ipython.py:105`). `streaming_mode_trio.py` runs the same 3-turn math conversation under `trio.run()` with `ClaudeAgentOptions(model="claude-sonnet-4-5")` (`examples/streaming_mode_trio.py:45`, `examples/streaming_mode_trio.py:79`).

## Session-store adapters (`session_stores/`)
Reference-only adapters (not packaged; copy into your project, validate with `run_session_store_conformance`, install via `pip install -e '.[dev,examples]'`) (`examples/session_stores/README.md:1`, `examples/session_stores/README.md:15`, `examples/session_stores/README.md:32`).

| Adapter | Storage shape | Key calls |
|---|---|---|
| `s3_session_store.py` | `s3://{bucket}/{prefix}{project_key}/{session_id}/part-{epochMs13}-{rand6}.jsonl`; `append`=one `PutObject`, `load`=`ListObjectsV2`+sort+bounded-parallel `GetObject` (`_LOAD_CONCURRENCY = 16`) (`examples/session_stores/s3_session_store.py:7`, `examples/session_stores/s3_session_store.py:67`) | boto3 via `anyio.to_thread.run_sync`; `Delimiter="/"` exact-key loads; `list_sessions` parses mtime from part names (`examples/session_stores/s3_session_store.py:98`, `examples/session_stores/s3_session_store.py:179`) |
| `redis_session_store.py` | `{prefix}:{project_key}:{session_id}` lists, `:__subkeys` sets, `:{project_key}:__sessions` zsets (`score=mtime`) (`examples/session_stores/redis_session_store.py:31`, `examples/session_stores/redis_session_store.py:47`) | `append`=`RPUSH`+index in one `MULTI`; `load`=`LRANGE 0 -1`; client must use `decode_responses=True` (`examples/session_stores/redis_session_store.py:38`, `examples/session_stores/redis_session_store.py:80`) |
| `postgres_session_store.py` | `claude_session_store(project_key, session_id, subpath DEFAULT '', seq bigserial, entry jsonb, mtime bigint)`; `''` is the main-transcript sentinel (`examples/session_stores/postgres_session_store.py:28`, `examples/session_stores/postgres_session_store.py:43`) | `append`=multi-row `INSERT ... unnest($4::jsonb[])`; `load`=`SELECT ... ORDER BY seq`; `create_schema()` idempotent; table name must match `[A-Za-z_][A-Za-z0-9_]*` (`examples/session_stores/postgres_session_store.py:86`, `examples/session_stores/postgres_session_store.py:118`) |

Common notes: adapters never auto-expire (use S3 lifecycle / Redis `EXPIRE` / `DELETE WHERE mtime < ...`); `delete()` only runs via `delete_session_via_store()`; local `CLAUDE_CONFIG_DIR` transcripts are swept by the CLI's `cleanupPeriodDays` (`examples/session_stores/README.md:52`, `examples/session_stores/README.md:74`).

Truncated in source chunk: `examples/hooks.py` (cut at `if` after `ContinueControl` dispatch), `examples/session_stores/README.md` (cut inside Postgres resume section), `examples/session_stores/s3_session_store.py` (cut inside `delete()` pagination), and `examples/streaming_mode.py` (cut inside `example_control_protocol`) — contents beyond the cut are not described here.

**Covers:** `examples/agents.py`, `examples/filesystem_agents.py`, `examples/hooks.py`, `examples/include_partial_messages.py`, `examples/max_budget_usd.py`, `examples/mcp_calculator.py`, `examples/plugin_example.py`, `examples/plugins/demo-plugin/.claude-plugin/plugin.json`, `examples/plugins/demo-plugin/commands/greet.md`, `examples/quick_start.py`, `examples/session_stores/README.md`, `examples/session_stores/postgres_session_store.py`, `examples/session_stores/redis_session_store.py`, `examples/session_stores/s3_session_store.py`, `examples/setting_sources.py`, `examples/stderr_callback_example.py`, `examples/streaming_mode.py`, `examples/streaming_mode_ipython.py`, `examples/streaming_mode_trio.py`, `examples/system_prompt.py`, `examples/tool_permission_callback.py`, `examples/tools_option.py`
