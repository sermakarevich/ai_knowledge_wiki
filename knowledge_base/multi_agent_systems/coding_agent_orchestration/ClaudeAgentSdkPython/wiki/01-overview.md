[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** The Claude Agent SDK for Python is a Python wrapper around the Claude Code CLI that exposes one-shot `query()` calls and interactive `ClaudeSDKClient` sessions with tools, hooks, and typed messages.
## Key points
- The repo is the Python SDK for Claude Agent, documented externally at the Claude Agent SDK docs (01-overview.md:9).
- Installation is `pip install claude-agent-sdk` with prerequisite Python 3.10+, and the Claude Code CLI is bundled by default with optional separate install or `cli_path` override (01-overview.md:15-26).
- `query()` is an async function returning an `AsyncIterator` of response messages, defined in `src/claude_agent_sdk/query.py` (01-overview.md:47).
- `ClaudeSDKClient` in `src/claude_agent_sdk/client.py` supports bidirectional interactive conversations and additionally enables Python-function custom tools and hooks, unlike `query()` (01-overview.md:121-126).
- Custom tools are in-process SDK MCP servers (`@tool`, `create_sdk_mcp_server`) that run in the same Python process with no subprocess/IPC overhead (01-overview.md:130-135).
- Hooks are Python functions invoked by the Claude Code application (not Claude) at agent-loop points for deterministic processing and feedback (01-overview.md:238).
- Types live in `src/claude_agent_sdk/types.py` (`ClaudeAgentOptions`, message and block types) and errors in `src/claude_agent_sdk/_errors.py` (01-overview.md:292-328).
- The top-level layout spans `.claude/`, `.github/`, `e2e-tests/`, `examples/`, `scripts/`, `src/`, `tests/`, and `top-level-files/` (01-overview.md:424-433).
---
## Installation and prerequisites
Bundled-CLI model with override options (01-overview.md:15-26):

```bash
pip install claude-agent-sdk
```

| Item | Value |
|---|---|
| Prerequisite | Python 3.10+ (01-overview.md:21) |
| Default CLI | Claude Code CLI automatically bundled, used by default (01-overview.md:23) |
| Separate install | `curl -fsSL https://claude.ai/install.sh \| bash` (01-overview.md:25) |
| Custom path | `ClaudeAgentOptions(cli_path="/path/to/claude")` (01-overview.md:26) |

## Quick start and `query()`
Minimal loop (01-overview.md:32-41):

```python
import anyio
from claude_agent_sdk import query

async def main():
    async for message in query(prompt="What is 2 + 2?"):
        print(message)

anyio.run(main)
```

`query()` details (01-overview.md:47-71):

```python
from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, TextBlock


# Simple query
async for message in query(prompt="Hello Claude"):
    if isinstance(message, AssistantMessage):
        for block in message.content:
            if isinstance(block, TextBlock):
                print(block.text)


# With options
options = ClaudeAgentOptions(
    system_prompt="You are a helpful assistant",
    max_turns=1
)

async for message in query(prompt="Tell me a joke", options=options):
    print(message)
```

Exact parameter names seen: `prompt`, `options`, `system_prompt`, `max_turns` (01-overview.md:55-66).

## Tool permissions and working directory
`allowed_tools` is a permission allowlist for auto-approval, not tool removal; unlisted tools fall through to `permission_mode` and `can_use_tool`, while `disallowed_tools` blocks tools (01-overview.md:77):

```python
options = ClaudeAgentOptions(
    allowed_tools=["Read", "Write", "Bash"],  # auto-approve these tools
    permission_mode='acceptEdits'  # auto-accept file edits
)

async for message in query(
    prompt="Create a hello.py file",
    options=options
):
    # Process tool use and results
    pass
```

Working directory (01-overview.md:97-103):

```python
from pathlib import Path

options = ClaudeAgentOptions(
    cwd="/path/to/project"  # or Path("/path/to/project")
)
```

## System prompt behavior
By default Claude Code builds the system prompt on a session's first request, records it, and reuses it on later requests including resumes; changed custom prompts or changed `append` text on the `claude_code` preset have no effect until compaction or a new session unless `snapshot` is `False` (01-overview.md:109):

```python
options = ClaudeAgentOptions(
    system_prompt={"type": "custom", "prompt": "You are a release bot.", "snapshot": False}
)
```

Requires Claude Code CLI 2.1.257 or later; before 2.1.265 a session with `append` or custom prompt recorded it only when `snapshot` was True (01-overview.md:117).

## `ClaudeSDKClient`, custom tools, and MCP servers
`ClaudeSDKClient` enables custom tools and hooks defined as Python functions (01-overview.md:123-126). Simple tool example (01-overview.md:140-177):

```python
from claude_agent_sdk import tool, create_sdk_mcp_server, ClaudeAgentOptions, ClaudeSDKClient


# Define a tool using the @tool decorator
@tool("greet", "Greet a user", {"name": str})
async def greet_user(args):
    return {
        "content": [
            {"type": "text", "text": f"Hello, {args['name']}!"}
        ]
    }


# Create an SDK MCP server
server = create_sdk_mcp_server(
    name="my-tools",
    version="1.0.0",
    tools=[greet_user]
)


# without a permission prompt; it does not control tool availability.
options = ClaudeAgentOptions(
    mcp_servers={"tools": server},
    allowed_tools=["mcp__tools__greet"]
)

async with ClaudeSDKClient(options=options) as client:
    await client.query("Greet Alice")

    # Extract and print response
    async for msg in client.receive_response():
        print(msg)
```

End-to-end reference: `examples/mcp_calculator.py` (01-overview.md:136).

| Claim | Evidence |
|---|---|
| In-process MCP servers eliminate separate processes | (01-overview.md:134) |
| No subprocess management | (01-overview.md:181) |
| Better performance, no IPC overhead | (01-overview.md:182) |
| Simpler deployment, single process | (01-overview.md:183) |
| Easier debugging, same process | (01-overview.md:184) |
| Type safety via direct Python calls | (01-overview.md:185) |

Migration and mixed-mode excerpts (01-overview.md:189-232):

```python
# BEFORE: External MCP server (separate process)
options = ClaudeAgentOptions(
    mcp_servers={
        "calculator": {
            "type": "stdio",
            "command": "python",
            "args": ["-m", "calculator_server"]
        }
    }
)


# AFTER: SDK MCP server (in-process)
from my_tools import add, subtract  # Your tool functions

calculator = create_sdk_mcp_server(
    name="calculator",
    tools=[add, subtract]
)

options = ClaudeAgentOptions(
    mcp_servers={"calculator": calculator}
)
```

```python
options = ClaudeAgentOptions(
    mcp_servers={
        "internal": sdk_server,      # In-process SDK server
        "external": {                # External subprocess server
            "type": "stdio",
            "command": "external-server"
        }
    }
)
```

## Hooks
Hook example with `HookMatcher` on `PreToolUse` (01-overview.md:244-286):

```python
from claude_agent_sdk import ClaudeAgentOptions, ClaudeSDKClient, HookMatcher

async def check_bash_command(input_data, tool_use_id, context):
    tool_name = input_data["tool_name"]
    tool_input = input_data["tool_input"]
    if tool_name != "Bash":
        return {}
    command = tool_input.get("command", "")
    block_patterns = ["foo.sh"]
    for pattern in block_patterns:
        if pattern in command:
            return {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": f"Command contains invalid pattern: {pattern}",
                }
            }
    return {}

options = ClaudeAgentOptions(
    allowed_tools=["Bash"],
    hooks={
        "PreToolUse": [
            HookMatcher(matcher="Bash", hooks=[check_bash_command]),
        ],
    }
)

async with ClaudeSDKClient(options=options) as client:
    # Test 1: Command with forbidden pattern (will be blocked)
    await client.query("Run the bash command: ./foo.sh --help")
    async for msg in client.receive_response():
        print(msg)

    print("\n" + "=" * 50 + "\n")

    # Test 2: Safe command that should work
    await client.query("Run the bash command: echo 'Hello from hooks example!'")
    async for msg in client.receive_response():
        print(msg)
```

Further examples: `examples/hooks.py` (01-overview.md:240).

## Types and error handling
Type inventory (01-overview.md:292-297):

| Type | Role |
|---|---|
| `ClaudeAgentOptions` | Configuration options (01-overview.md:294) |
| `AssistantMessage`, `UserMessage`, `SystemMessage`, `ResultMessage` | Message types (01-overview.md:295) |
| `TextBlock`, `ToolUseBlock`, `ToolResultBlock` | Content blocks (01-overview.md:296) |

Error-handling excerpt (01-overview.md:302-326):

```python
from claude_agent_sdk import (
    ClaudeSDKError,      # Base error
    CLINotFoundError,    # Claude Code not installed
    CLIConnectionError,  # Connection issues
    ProcessError,        # Process failed
    ResultError,         # Run ended with an error result (subclass of ProcessError)
    CLIJSONDecodeError,  # JSON parsing issues
)

try:
    async for message in query(prompt="Hello"):
        pass
except CLINotFoundError:
    print("Please install Claude Code")
except ResultError as e:
    # The CLI reported a terminal error result (also yielded as the final
    # ResultMessage) and exited. Structured fields are on the exception.
    print(f"Run failed: {e.subtype=} {e.terminal_reason=} {e.api_error_status=}")
    print(e.result or e.errors)
except ProcessError as e:
    print(f"Process failed with exit code: {e.exit_code}")
except CLIJSONDecodeError as e:
    print(f"Failed to parse response: {e}")
```

## Examples, migration, and development
Examples pointed to in chunk (01-overview.md:340-342):

| Example | Path |
|---|---|
| Complete working example | `examples/quick_start.py` (01-overview.md:340) |
| `ClaudeSDKClient` comprehensive examples | `examples/streaming_mode.py` (01-overview.md:342) |
| Interactive IPython run | `examples/streaming_mode_ipython.py` (01-overview.md:342) |

Migration from Claude Code SDK (<0.1.0) notes `ClaudeCodeOptions` → `ClaudeAgentOptions` rename, merged system prompt config, settings isolation, and new subagent/session-fork features; see `CHANGELOG.md#010` (01-overview.md:348-353).

Development setup (01-overview.md:359-365):

```bash
./scripts/initial-setup.sh
```

Build wheels with bundled CLI (01-overview.md:376-412):

```bash
# Install build dependencies
pip install build twine


# Build wheel with bundled CLI
python scripts/build_wheel.py


# Build with specific version
python scripts/build_wheel.py --version 0.1.4


# Build with specific CLI version
python scripts/build_wheel.py --cli-version 2.0.0


# Clean bundled CLI after building
python scripts/build_wheel.py --clean


# Skip CLI download (use existing)
python scripts/build_wheel.py --skip-download
```

Build steps: download CLI, bundle in wheel, build wheel plus sdist, check with twine (01-overview.md:405-410). Release via `.github/workflows/publish.yml` with manual inputs `version` and `claude_code_version` (01-overview.md:418-422).

**Covers:** Repo purpose/positioning, install, quickstart, `query()`/`ClaudeSDKClient` usage, tools/hooks/types/errors, examples, migration, build/release workflow; top-level layout `.claude/`, `.github/`, `e2e-tests/`, `examples/`, `scripts/`, `src/`, `tests/`, `top-level-files/`
