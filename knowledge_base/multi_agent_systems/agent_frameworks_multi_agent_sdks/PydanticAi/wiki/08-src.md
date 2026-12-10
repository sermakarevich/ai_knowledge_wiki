> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# src
**In one sentence:** `src/` holds the two shippable Python packages — `pydantic_ai_harness` (the official composable-capability library plus its agent docs, examples, gh-aw engine, and live integration tests) and `pydantic_clai2` (the capability-aware streaming terminal client) — totaling 525 source files.
## Key points
- `src/` contains 362 files under `src/pydantic_ai_harness/` and 163 under `src/pydantic_clai2/` (525 total), with no other top-level package in this chunk (`src/pydantic_ai_harness/AGENTS.md:1`, `src/pydantic_clai2/pydantic_clai2/__init__.py:1`).
- Harness is defined as optional compositions over core primitives: core owns the agent loop, normalized messages, model/provider/profile behavior, tool execution, durable execution, and capability hooks, while harness owns coding-agent tools, guardrails, memory, context management, repo tools, verification loops, skills, planning, and sub-agents (`src/pydantic_ai_harness/AGENTS.md:17-26`).
- The harness root package lazily re-exports every stable capability (`Coder`, `CodeMode`, `FileSystem`, `Shell`, `Memory`, `SubAgents`, compaction, guardrails, sandboxes, and more) via `__all__` + `TYPE_CHECKING` + `__getattr__` so optional dependencies stay out of the package import (`src/pydantic_ai_harness/pydantic_ai_harness/__init__.py:1-16`, `src/pydantic_ai_harness/agent_docs/capability-authoring.md:439-450`).
- Shared private helpers enforce composition and workspace policy: `_combine.py:one_per_id()` merges same-`id` capabilities field-by-field and raises `UserError` naming disagreeing fields without leaking secret values (`src/pydantic_ai_harness/pydantic_ai_harness/_combine.py:15-30`), and `_workspace.py` provides `workspace_path()`, `READ_ONLY_FAILURE`, and `raise_tool_failure()` mapping read-only/deadline/refusal failures to `ToolFailed` (`src/pydantic_ai_harness/pydantic_ai_harness/_workspace.py:27-45`).
- Packaged harnesses are regular combined capabilities: `Coder` registers `FILE_TOOL_NAMES = ('read_file', 'write_file', 'edit_file', 'list_files', 'grep')` plus a persistent `shell` tool, `RepoContext`, self-delegation via `SubAgents`, `ClearToolResults`/`WarnNearLimits`, and bounded `ToolOutputLimits` (`src/pydantic_ai_harness/pydantic_ai_harness/coder/_capability.py:23-40`, `src/pydantic_ai_harness/README.md:311-314`).
- Safety defaults are explicit constants: `Shell` denies `rm`, `rmdir`, `mkfs`, `dd`, `format`, `shutdown`, `reboot`, `halt`, `poweroff`, `init` (`src/pydantic_ai_harness/pydantic_ai_harness/shell/_capability.py:20-31`) with opt-in `LLM_API_KEY_ENV_PATTERNS` credential stripping (`src/pydantic_ai_harness/pydantic_ai_harness/shell/_capability.py:34-45`), and `FileSystem` defaults `read_only_patterns` to `**/.git/*`, `**/.env`, `**/.env.*`, `*.pem`, `*.key`, `**/secrets*`, `**/.pydantic-ai-harness/**` (`src/pydantic_ai_harness/pydantic_ai_harness/filesystem/_capability.py:24-33`).
- `pydantic-clai2` is a streaming terminal client whose import-light `__main__.py` silences telemetry loggers `('logfire', 'opentelemetry')` off stderr via `quiet_telemetry_logs()` before heavyweight imports (`src/pydantic_clai2/pydantic_clai2/__main__.py:1-16`), lazily exports `chat`, `create_agent`, `open_stock_agent`, `DEFAULT_PLUGINS`, `Session`, `StreamRenderer` (`src/pydantic_clai2/pydantic_clai2/__init__.py:1-27`), and runs the interactive shell in `_app.py` (`src/pydantic_clai2/pydantic_clai2/_app.py:1-10`).
- Both packages require Python `>=3.11`, use `hatchling` + `uv-dynamic-versioning` with `format-jinja = "0.{{ minor }}.{{ patch }}..."` tracking `pydantic-ai` minor/patch, and `pydantic-clai2` pins `pydantic-ai-harness[coder]==0.{{ minor }}.{{ patch }}` plus `pydantic-monty>=1.0.0,<2` for speculative execution (`src/pydantic_ai_harness/pyproject.toml:20-40`, `src/pydantic_clai2/pyproject.toml:1-30`).
---
## Package roots & governance (`src/pydantic_ai_harness/AGENTS.md`, `README.md`, `agent_docs/`)
> First-party capability library rules; core owns the primitive runtime, harness owns optional compositions (`src/pydantic_ai_harness/AGENTS.md:17-26`).

Verbatim purpose split (`src/pydantic_ai_harness/AGENTS.md:17-29`):
```
`pydantic-ai-harness` is the first-party capability library for Pydantic AI.
Pydantic AI core owns the primitive runtime: agent loop semantics, normalized
messages, model/provider/profile behavior, tool execution semantics, durable
execution primitives, and generic capability hooks.
Harness owns optional, batteries-included compositions built from those
primitives: coding-agent tools, guardrails, memory, context management, repo
tools, verification loops, skills, planning, sub-agents, and other reusable
agent behaviors.
When a change needs new core semantics, stop and propose the Pydantic AI core
change instead of reimplementing core behavior in harness.
```

| Vocabulary term | Meaning |
|---|---|
| `Capability` | `AbstractCapability` subclass bundling tools, hooks, instructions, model settings (`src/pydantic_ai_harness/AGENTS.md:33`) |
| `Hook` | Lifecycle method e.g. `before_model_request`, `wrap_run`, `after_tool_execute` (`src/pydantic_ai_harness/AGENTS.md:34`) |
| `Toolset` | Collection of tools a capability provides (`src/pydantic_ai_harness/AGENTS.md:35`) |
| `Guard` | Capability validating inputs/outputs or tool access, e.g. `InputGuard`, `OutputGuard` (`src/pydantic_ai_harness/AGENTS.md:36`) |

Coding standards enforced (`src/pydantic_ai_harness/AGENTS.md:102-113`): Python 3.11+, pyright strict (no `Any`), ruff `line-length=120`, single quotes, `max-complexity=15`, CI 100% branch coverage, single-backtick docstrings, no `cast()`, no restating comments.

Local verification (`src/pydantic_ai_harness/AGENTS.md:140-147`):
```bash
uv run --no-sync ruff format --check .
uv run --no-sync ruff check .
PYRIGHT_PYTHON_IGNORE_WARNINGS=1 uv run --no-sync pyright src/pydantic_ai_harness/pydantic_ai_harness/<capability>/ tests/harness/<capability>/
uv run --no-sync pytest -p no:cacheprovider tests/harness/<capability>
```

Capability placement rule: each released capability is self-contained under `src/pydantic_ai_harness/pydantic_ai_harness/<capability>/` with tests under `tests/harness/<capability>/`, shipping a hand-maintained `README.md` plus a `docs/harness/<capability>.md` page (`src/pydantic_ai_harness/AGENTS.md:167-172`); new capabilities start from the `CodeMode` package shape, never placeholder templates (`src/pydantic_ai_harness/AGENTS.md:174-176`).

`README.md` quick start installs `pydantic-ai-harness[coder,anthropic]` and builds `Agent('anthropic:claude-opus-5-5', capabilities=[LocalWorkspace('.'), Coder()])` (`src/pydantic_ai_harness/README.md:233-258`); workspaces section states harness never picks a workspace and a run without one fails at start telling what to attach (`src/pydantic_ai_harness/README.md:315-319`).

## Harness library internals (`pydantic_ai_harness/__init__.py`, `_combine.py`, `_workspace.py`, `_workspace_provider.py`, `_warn.py`, `_monty_exec.py`)
Lazy root export pattern (`src/pydantic_ai_harness/pydantic_ai_harness/__init__.py:1-16`):
```python
"""The batteries for your Pydantic AI agent -- the official capability library."""
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .coder import Coder
    from .code_mode import CodeMode
    from .filesystem import READ_ONLY_TOOL_NAMES, FileSystem
```

Combine policy (`src/pydantic_ai_harness/pydantic_ai_harness/_combine.py:15-30`):
```python
def one_per_id(capabilities: Sequence[CapabilityT]) -> CapabilityT:
    """Resolve capabilities that share an `id`: the same configuration stated twice is one, and two that disagree raise."""
```

Workspace helpers (`src/pydantic_ai_harness/pydantic_ai_harness/_workspace.py:27-45`):
```python
READ_ONLY_FAILURE = 'The workspace is read-only; the change was refused.'
def workspace_path(path: Path) -> str:
    """Return the sandbox spelling of a configured path; `~` is not expanded."""
def raise_tool_failure(error: WorkspaceError) -> NoReturn:
    """Report a deliberate workspace failure to the model as a failed tool call."""
```
`_workspace_provider.py` adds `safe_credential_reason()` classifying rejections into fixed labels (`API key is malformed`, `Credential expired`, `Credential missing`, `Credentials rejected`) without copying secret text (`src/pydantic_ai_harness/pydantic_ai_harness/_workspace_provider.py:20-35`) and `running_on_asyncio()` via `sniffio` when present (`src/pydantic_ai_harness/pydantic_ai_harness/_workspace_provider.py:36-48`).

Deprecation machinery (`src/pydantic_ai_harness/pydantic_ai_harness/_warn.py:1-30`): renamed modules keep a shim emitting `HarnessDeprecationWarning` (a `UserWarning` so it is visible by default), with `warn_default_changed`, `warn_argument_ignored`, `warn_argument_renamed` helpers; `MCPReadOnlyNoToolsWarning` covers `read_only=True` removing every tool.

## Execution capabilities (`coder/`, `filesystem/`, `shell/`, sandboxes, `repo_context/`)
`Coder` is documented as `Coder()` supplying six filesystem/shell tools, repository context, and context management, with `LocalWorkspace(".")` making the checkout the run workspace (`src/pydantic_ai_harness/gh-aw/pydantic.md:176-177` excerpt shown in chunk).

Exact tool registration (`src/pydantic_ai_harness/pydantic_ai_harness/coder/_capability.py:23`):
```python
FILE_TOOL_NAMES: tuple[str, ...] = ('read_file', 'write_file', 'edit_file', 'list_files', 'grep')
```
`Coder` example factory (`src/pydantic_ai_harness/examples/coding_agent.py:7-17`):
```python
DEFAULT_MODEL = os.environ.get('PYDANTIC_AI_MODEL', 'anthropic:claude-opus-5-5')
def build_agent(model: Model | str = DEFAULT_MODEL, workspace: Path | None = None) -> Agent:
    return Agent(model, name='coder', capabilities=[LocalWorkspace(workspace or '.'), Coder()])
```

| Capability | File tools / behavior |
|---|---|
| `FileSystem` | `root_dir` bounds model file tools; check runs both as-written and post-symlink-resolution; `Shell` commands unbounded; workspace is the isolation boundary (`src/pydantic_ai_harness/pydantic_ai_harness/filesystem/_capability.py:30-45`) |
| `Shell` | Commands run in run workspace with allowlists/denylists, timeouts, credential stripping, opt-in persistent jobs (`src/pydantic_ai_harness/pydantic_ai_harness/shell/_capability.py:40-55`) |
| Sandboxes | `ModalSandbox`, `E2BSandbox`, `SpritesSandbox`, `SSHWorkspace`, `BubblewrapSandbox` each provide commands+files in isolated or remote backends (`src/pydantic_ai_harness/README.md:358-366`) |

Exact safety constants:
```python
_DEFAULT_DENIED_COMMANDS: tuple[str, ...] = ('rm', 'rmdir', 'mkfs', 'dd', 'format', 'shutdown', 'reboot', 'halt', 'poweroff', 'init')
```
(`src/pydantic_ai_harness/pydantic_ai_harness/shell/_capability.py:20-31`)
```python
LLM_API_KEY_ENV_PATTERNS: tuple[str, ...] = ('ANTHROPIC_*', 'GATEWAY_*', 'GEMINI_*', 'GOOGLE_*', 'OPENAI_*', 'OPENROUTER_*', 'PYDANTIC_AI_GATEWAY_API_KEY')
```
(`src/pydantic_ai_harness/pydantic_ai_harness/shell/_capability.py:34-45`)
```python
_DEFAULT_READ_ONLY: tuple[str, ...] = ('**/.git/*', '**/.env', '**/.env.*', '*.pem', '*.key', '**/secrets*', '**/.pydantic-ai-harness/**')
```
(`src/pydantic_ai_harness/pydantic_ai_harness/filesystem/_capability.py:24-33`)

## Context, memory, planning, delegation (`compaction/`, `code_mode/`, `memory/`, `planning/`, `subagents/`, `tool_output_limits/`, `step_persistence/`)
- `code_mode` is the exemplar capability shape (`__init__.py` re-export, `_capability.py` public class, `_toolset.py` implementation, adjacent `README.md`, mirrored `tests/harness/code_mode/`) per `src/pydantic_ai_harness/agent_docs/index.md:1028-1040`.
- `research_agent.py` shows the `Researcher` decomposition: `SubAgent(Agent(name='researcher', capabilities=[WebSearch(local=True), WebFetch(local=True), ToolOutputLimits()]))` plus `LocalWorkspace('.')`, `SubAgents(agents=[sub_researcher])`, and citation-enforcing `INSTRUCTIONS` (`src/pydantic_ai_harness/examples/research_agent.py:8-38`).
- `SubAgents` delegates self-contained tasks to named child agents with `DEFAULT_MAX_DEPTH` and `SELF_AGENT_NAME` guards (`src/pydantic_clai2/pydantic_clai2/_app.py:1-10` context; capability source `src/pydantic_ai_harness/pydantic_ai_harness/subagents/_capability.py:1-40`).
- `spend/`, `guardrails/`, `tool_call_judge/`, `trajectory_judge/`, `prompt_injection_defender/`, `warn_on_cache_busts/`, `system_reminders/`, `repair_tool_arguments/`, `conversation_search/`, `dynamic_workflow/`, `capability_creation/`, `background_tools/`, `ask_user/`, `advisor/`, `absurd/`, `macroscope/`, `media/`, `skills/`, `playwright/`, `browser_use/` are each one-module-per-capability/family/vendor packages under `pydantic_ai_harness/` with `README.md` + `_capability.py` + `_toolset.py` splits (tree listing at chunk head: 525 files).
- Durable/persistent backends (`step_persistence/`, `memory/_store.py`, `planning/_store.py`, `media/_store.py`, `spend/_store.py`, `localstack/`, `modal_sandbox/`, `e2b_sandbox/`, `sprites_sandbox/`, `ssh_workspace/`, `bubblewrap_sandbox/`, `aws_lambda/`) carry per-backend `_store.py`/`_backend.py`/`_container.py` plus Postgres/Mongo/Redis/SQLite/S3 variants (e.g. `memory/_postgres.py`, `planning/_postgres.py`, `planning/_redis.py`, `step_persistence/_postgres.py`, `step_persistence/_mongo.py`).

## Research, integrations, runtime extension (`exa/`, `youdotcom/`, `github/`, `linear/`, `notion/`, `slack/`, `google_workspace/`, `stackone/`, `ordinal/`, `grain/`, `pylon/`, `posthog/`, `logfire*/`, `day_ai/`, `pydantic_ai_docs/`, `experimental/acp/`)
- `README.md` capability tables group 50+ capabilities by Harnesses, Execution environments, Tools & native abilities, Web & research, Reasoning/planning/delegation, Context management, Knowledge & memory, Control & safety, Self-extension, and Execution runtime (`src/pydantic_ai_harness/README.md:341-352`).
- Hosted/vendor integrations each carry the vendor name (`ExaSearch`, `ModalSandbox`, `LocalStack`) except Pydantic-family products (`Logfire`) per naming rules (`src/pydantic_ai_harness/agent_docs/capability-authoring.md:481-482`).
- Sole remaining experimental capability is ACP under `experimental/acp/`; the `experimental` tier is otherwise retired and no new capabilities go there (`src/pydantic_ai_harness/agent_docs/capability-authoring.md:435-437`).
- Agent skill index mirrors every capability: `SKILL.md` routing tables plus `references/` files (`CODE-MODE.md`, `CODING-AND-WORKSPACES.md`, `CONTEXT-MANAGEMENT.md`, `CONTROL-AND-SAFETY.md`, `DELEGATION-AND-PLANNING.md`, `HOSTED-INTEGRATIONS.md`, `KNOWLEDGE-AND-MEMORY.md`, `RESEARCH-AND-BROWSING.md`, `RUNTIME-AND-EXTENSION.md`, `TESTING-AND-DEBUGGING.md`).

## Docs, examples, delivery (`examples/`, `gh-aw/`, `integration_tests/`, `scripts/`, `pyproject.toml`)
`examples/README.md` lists `coding_agent.py` (Coder in local workspace passing `PATH`, `HOME`, `LANG`, `LC_ALL`, `LC_CTYPE`; default `anthropic:claude-opus-5-5`) and `research_agent.py` (web-research agent citing every claim; default `openai:gpt-5.6-sol`), each exposing `build_agent()` + `main()` (`src/pydantic_ai_harness/examples/README.md:1349-1356`).

`gh-aw/pydantic.md` engine pins `pydantic-ai-harness==${GH_AW_ENGINE_VERSION}` / `pydantic-clai2==${GH_AW_ENGINE_VERSION}` with `pydantic-ai-slim[anthropic,openai,mcp,spec]>=2.54.0`, version `"0.54.0"`, id `pydantic-ai`, and preinstalls via `python3 -P -m pip install` (`src/pydantic_ai_harness/gh-aw/pydantic.md:1692-1711`); `gh-aw/README.md` describes the CLAI 2 headless runner with `Coder` + `LocalWorkspace` + gateway MCP tools (`src/pydantic_ai_harness/gh-aw/README.md:1465-1470`).

`integration_tests/` holds live Docker/service tests: `localstack/test_live_localstack.py` (270 lines), `mongodb/test_live_mongodb.py` (320 lines), `postgres/test_live_postgres.py` (1246 lines), `redis/test_live_redis.py` (274 lines) with fixtures such as `anyio_backend() -> 'asyncio'` (`src/pydantic_ai_harness/integration_tests/localstack/test_live_localstack.py:1981-1983`).

| Packaging fact | Value |
|---|---|
| `pydantic-ai-harness` version scheme | `0.{{ minor }}.{{ patch }}` tracking pydantic-ai minor/patch; `pydantic-ai 2.51.0` ships `pydantic-ai-harness 0.51.0` (`src/pydantic_ai_harness/pyproject.toml:8-16`) |
| `requires-python` | `>=3.11` both packages (`src/pydantic_ai_harness/pyproject.toml:20-25`, `src/pydantic_clai2/pyproject.toml:15-20`) |
| `pydantic-clai2` harness pin | `pydantic-ai-harness[coder]==0.{{ minor }}.{{ patch }}` (`src/pydantic_clai2/pyproject.toml:20-25`) |
| Speculative execution | `pydantic-monty>=1.0.0,<2`, pinned directly not via `pydantic-ai-harness[code-mode]` to avoid a web-search client (`src/pydantic_clai2/pyproject.toml:25-30`) |
| License | MIT, copyright 2026 Pydantic Services Inc. (`src/pydantic_ai_harness/LICENSE:1-8`) |

## Terminal client (`src/pydantic_clai2/`: `_app.py`, `__main__.py`, `cli/`, `runtime/`, `ui/`, `plugins/`, `models/`, `mcp/`, `builtin_plugins/`)
> `A capability-aware streaming terminal client for Pydantic AI` (`src/pydantic_clai2/pyproject.toml:15-17`).

Entry and exports:
```python
TELEMETRY_LOGGERS = ('logfire', 'opentelemetry')
```
(`src/pydantic_clai2/pydantic_clai2/__main__.py:15`)
```python
__all__ = ['DEFAULT_PLUGINS', 'Session', 'StreamRenderer', 'chat', 'create_agent', 'open_stock_agent']
```
(`src/pydantic_clai2/pydantic_clai2/__init__.py:8`)

| Subpackage | Job in chunk |
|---|---|
| `cli/` | `_cli.py`, `agent_import.py`, `command_context.py`, `effort.py`, `headless.py`, `self_update.py` (with `Relaunch`/`Updates`), `shell_passthrough.py` |
| `runtime/` | `_session.py` (677 lines), `forks.py`, `tasks.py`, `speculative_mode.py`, `sessions.py`, `reloading.py`, `worktrees.py`, `sandbox_calls.py`, capability guards, imported-history/session handling |
| `ui/prompt/` | `live_prompt.py` (667 lines), `prompt_buffer.py`, `prompt_surface.py`, `prompt_transcript.py`, completion, cursor, keys, selection, interrupts, image/clipboard input |
| `ui/rendering/` | `_rendering.py` (516 lines), `status.py`, `tool_output.py`, `spinners.py`, `theme.py`, `history.py`, splash/branding |
| `ui/menus/` | `accounts_menu.py`, `model_menu.py`, `session_browser.py`, `field_menu.py`, task/chain/key/plugin/theme/rewind menus |
| `plugins/` | `loader.py` (909 lines), `__init__.py` (592 lines), `_factories.py`, `compatibility.py`, `describe.py`, `keys.py`, declarative-plugin docs |
| `models/` | `model_settings.py` (300 lines), `model_catalog.py`, `model_options.py`, `profiles.py`, `key_profiles.py`, `accounts.py`, `usage.py`, `openrouter.py`, `vllm.py`, `github_copilot.py` |
| `mcp/` | `_runtime.py`, `_command.py`, `_form.py`, `_settings.py`, `_store.py`, `_tokens.py` |
| `builtin_plugins/` | `coder.py`, `compaction.py`, `github.py`, `google_workspace.py`, `slack.py`, `notion.py`, `linear.py`, `ordinal.py`, `grain.py`, `pylon.py`, `posthog.py`, `logfire*.py`, `day_ai.py`, `herdr.py`, `ask_user_menu.py`, `notifications.py`, `repo_context.py` |
| `config/` | `settings_store.py` (377 lines), `credential_store.py`, `api_keys.py`, `project_settings.py`, `plugin_requirements.py`, `features.py`, `theme_names.py` |

App docstring line (`src/pydantic_clai2/pydantic_clai2/_app.py:1`): `"""Interactive terminal shell around a capability-independent session."""`

## Truncated in chunk — coverage limit
The chunk marks 151 of 525 files with an explicit `... (truncated, N more characters)` marker; only the shown prefix of each is covered above, and no claim is made about the cut tails. Truncated files (path + declared length):
`src/pydantic_ai_harness/README.md` (372), `agent_docs/capability-authoring.md` (392), `agent_docs/concurrency.md` (196), `gh-aw/README.md` (367), `gh-aw/pydantic.md` (759), `integration_tests/mongodb/test_live_mongodb.py` (320), `integration_tests/postgres/test_live_postgres.py` (1246), `integration_tests/redis/test_live_redis.py` (274), `pydantic_ai_harness/.agents/skills/pydantic-ai-harness/SKILL.md` (303), `references/CODE-MODE.md` (248), `references/CODING-AND-WORKSPACES.md` (439), `references/CONTEXT-MANAGEMENT.md` (340), `references/CONTROL-AND-SAFETY.md` (512), `references/DELEGATION-AND-PLANNING.md` (335), `references/HOSTED-INTEGRATIONS.md` (285), `references/KNOWLEDGE-AND-MEMORY.md` (286), `references/RESEARCH-AND-BROWSING.md` (326), `references/RUNTIME-AND-EXTENSION.md` (474), `references/TESTING-AND-DEBUGGING.md` (362), `pydantic_ai_harness/_monty_exec.py` (473), `aws_lambda/README.md` (260), `aws_lambda/_bridge.py` (605), `background_tools/_capability.py` (345), `browser_use/README.md` (420), `browser_use/_capability.py` (375), `browser_use/_toolset.py` (678), `bubblewrap_sandbox/_workspace.py` (409), `code_mode/README.md` (736), `code_mode/_capability.py` (411), `code_mode/_eager.py` (365), `code_mode/_speculation.py` (884), `code_mode/_toolset.py` (1463), `coder/README.md` (294), `compaction/README.md` (647), `compaction/_shared.py` (838), `compaction/_summarizing_compaction.py` (761), `conversation_search/_toolset.py` (460), `dynamic_workflow/README.md` (546), `dynamic_workflow/_toolset.py` (855), `e2b_sandbox/README.md` (304), `e2b_sandbox/_backend.py` (696), `exa/README.md` (437), `exa/_agent.py` (451), `exa/_toolset.py` (350), `experimental/acp/README.md` (268), `experimental/acp/_adapter.py` (1070), `experimental/acp/_client_toolsets.py` (275), `filesystem/README.md` (391), `filesystem/_toolset.py` (2028), `guardrails/README.md` (527), `guardrails/_capability.py` (419), `guardrails/_shared.py` (328), `guardrails/_tool_guardrail.py` (509), `guardrails/detectors.py` (615), `localstack/README.md` (290), `localstack/_toolset.py` (387), `media/_store.py` (446), `media/_walker.py` (348), `memory/README.md` (271), `memory/_capability.py` (417), `memory/_postgres.py` (298), `memory/_store.py` (1085), `memory/_toolset.py` (756), `modal_sandbox/README.md` (329), `modal_sandbox/_backend.py` (920), `modal_sandbox/_capability.py` (298), `planning/_capability.py` (331), `planning/_store.py` (452), `planning/_toolset.py` (878), `playwright/README.md` (503), `playwright/_capability.py` (366), `playwright/_toolset.py` (2631), `repo_context/_capability.py` (289), `shell/README.md` (307), `shell/_jobs.py` (336), `shell/_toolset.py` (554), `spend/README.md` (352), `spend/_budget.py` (284), `spend/_capability.py` (958), `spend/_redis.py` (464), `spend/_store.py` (422), `sprites_sandbox/README.md` (270), `sprites_sandbox/_backend.py` (905), `ssh_workspace/_backend.py` (254), `step_persistence/README.md` (923), `step_persistence/_capability.py` (727), `step_persistence/_mongo.py` (345), `step_persistence/_postgres.py` (496), `step_persistence/_store.py` (1546), `step_persistence/conversations.py` (326), `subagents/README.md` (439), `subagents/_capability.py` (643), `subagents/_tasks.py` (508), `subagents/_toolset.py` (730), `system_reminders/_capability.py` (500), `tool_call_judge/README.md` (259), `tool_call_judge/_capability.py` (463), `tool_output_limits/README.md` (347), `tool_output_limits/_capability.py` (749), `tool_output_limits/_store.py` (291), `trajectory_judge/_capability.py` (490), `warn_on_cache_busts/README.md` (234), `warn_on_cache_busts/_capability.py` (392), `youdotcom/README.md` (347), `youdotcom/_research.py` (410), `youdotcom/_toolset.py` (424), `scripts/playwright_smoke.py` (632), `src/pydantic_clai2/AGENTS.md` (471), `src/pydantic_clai2/PLUGINS.md` (2936), `src/pydantic_clai2/README.md` (2432), `pydantic_clai2/_app.py` (1543), `pydantic_clai2/auth.py` (316), `builtin_plugins/ask_user_menu.py` (282), `builtin_plugins/github.py` (435), `builtin_plugins/google_workspace.py` (295), `builtin_plugins/grain.py` (347), `builtin_plugins/linear.py` (300), `builtin_plugins/logfire.py` (467), `builtin_plugins/logfire_mcp.py` (481), `builtin_plugins/ordinal.py` (405), `builtin_plugins/posthog.py` (576), `builtin_plugins/pylon.py` (323), `builtin_plugins/slack.py` (378), `cli/self_update.py` (355), `pydantic_clai2/commands.py` (330), `config/settings_store.py` (377), `pydantic_clai2/customization.md` (763), `pydantic_clai2/logfire_oauth.py` (486), `mcp/_command.py` (276), `mcp/_form.py` (448), `mcp/_runtime.py` (295), `models/model_settings.py` (300), `pydantic_clai2/pkce.py` (375), `plugins/__init__.py` (592), `plugins/loader.py` (909), `runtime/_session.py` (677), `runtime/forks.py` (391), `runtime/speculative_mode.py` (430), `runtime/tasks.py` (293), `ui/menus/accounts_menu.py` (421), `ui/menus/field_menu.py` (379), `ui/menus/model_menu.py` (436), `ui/menus/session_browser.py` (430), `ui/prompt/live_prompt.py` (667), `ui/prompt/prompt_buffer.py` (296), `ui/prompt/prompt_surface.py` (320), `ui/prompt/prompt_transcript.py` (536), `ui/rendering/_rendering.py` (516), `ui/rendering/spinners.py` (293), `ui/rendering/status.py` (270), `ui/rendering/tool_output.py` (315).

**Covers:** `src/pydantic_ai_harness/` (AGENTS.md, LICENSE, README.md, agent_docs/, examples/, gh-aw/, integration_tests/, pydantic_ai_harness/ capability tree, pyproject.toml, scripts/) and `src/pydantic_clai2/` (AGENTS.md, LICENSE, MODEL_SETTINGS_AUDIT.md, PLUGINS.md, README.md, THIRD_PARTY_NOTICES.md, docs/, pydantic_clai2/ app/cli/runtime/ui/plugins/models/mcp/builtin_plugins/config/, pyproject.toml, scripts/)
