> [[index|Wiki]] | [[summary|Summary]]

# VRSEN/agency-swarm — Digest

## 1. [[wiki/01-overview|Overview]]

**In one sentence:** Agency Swarm is a framework for building multi-agent applications that leverages and extends the OpenAI Agents SDK to create, orchestrate, and manage collaborative swarms of AI agents.

- Agency Swarm leverages and extends the OpenAI Agents SDK to create, orchestrate, and manage collaborative swarms of AI agents (`README.md:9`).
- The framework continues Arsenii Shatokhin (aka VRSEN)'s vision of simplifying AI-agency creation around real-world organizational structures (`README.md:11`).
- Agent roles carry tailored instructions, tools, and capabilities, with full control over prompts/instructions and Pydantic-based type-safe tools compatible with `FunctionTool` (`README.md:26-28`).
- Agents communicate via a dedicated `send_message` tool governed by explicit directional `communication_flows` defined on the `Agency` (`README.md:29`).
- Conversation persistence is managed by passing `load_threads_callback` and `save_threads_callback` to the `Agency` for DB/file storage across sessions (`README.md:30`).
- Installation is `pip install -U agency-swarm`, requires Python 3.12+, targets the OpenAI Agents SDK + Responses API in v1.x, and supports macOS, Linux, and Windows (`README.md:39`, `README.md:42`, `README.md:48`, `README.md:52`).
- The quickstart path is starter template → `OPENAI_API_KEY` setup → tools via `@function_tool`/`BaseTool`/`ToolFactory` → `Agent` roles → `Agency` with `communication_flows` → `copilot_demo()`/`tui()`/`get_response` (`README.md:60`, `README.md:62-63`, `README.md:69`, `README.md:132`, `README.md:169`, `README.md:184-208`).
- No files were noted as truncated in this chunk; grounding is the README excerpt plus the macro-component directory list (`01-overview.md:257-268`).

## 2. [[wiki/02-src|src]]

**In one sentence:** `src/agency_swarm/` is the whole framework runtime — `Agency` orchestration over `communication_flows`, `Agent` execution on the OpenAI Agents SDK, `SendMessage`/`Handoff` inter-agent tools, flat message storage, and FastAPI/MCP/realtime/UI integrations.

- The package entrypoint auto-loads `.env` and re-exports the public surface (`Agency`, `Agent`, `BaseTool`, `SendMessage`, `run_fastapi`/`run_mcp`/`run_realtime`, `Runner`, SDK utilities) with lazy optional imports for `LitellmModel`, `IPythonInterpreter`, and OpenClaw (`src/agency_swarm/__init__.py:15`, `src/agency_swarm/__init__.py:73-121`, `src/agency_swarm/__init__.py:242-293`).
- `Agency` orchestrates registered `Agent` instances from positional entry points plus `communication_flows`, applying shared instructions/tools/folders/MCP servers, thread management, and persistence hooks (`src/agency_swarm/agency/core.py:394-411`, `src/agency_swarm/agency/core.py:434-451`, `src/agency_swarm/agency/setup.py:1198-1200`, `src/agency_swarm/agency/setup.py:1301-1335`).
- Communication flows accept `(Agent, Agent)`, `(Agent, Agent, tool_class)`, `AgentFlow`, and `(AgentFlow, tool_class)` entries, normalized by `parse_agent_flows` and `normalize_parse_agent_flows_result`, with `AgentFlow` building chains via `>`/`<` operators (`src/agency_swarm/agency/flow_compat.py:560-566`, `src/agency_swarm/agency/setup.py:1198-1298`, `src/agency_swarm/agent/agent_flow.py:2004-2050`).
- `Agent` subclasses `agents.Agent` as `Agent(BaseAgent[MasterContext])`, is stateless per-run via `AgencyContext`/`MasterContext`, defaults `model` to `"gpt-6-luna"`, and runs through a framework `Runner` subclass that preserves system-reminder boundaries (`src/agency_swarm/agent/core.py:3416-3429`, `src/agency_swarm/agent/constants.py:2415`, `src/agency_swarm/agent/runner.py:6256-6257`, `src/agency_swarm/context.py:8484-8503`).
- Inter-agent messaging is synchronous `SendMessage(FunctionTool)` with `recipient_agent`/`message`/`additional_instructions` schema plus `Handoff`, backed by per-pair threads in a shared flat `MessageStore`/`ThreadManager` keyed by `agent`/`callerAgent` (`src/agency_swarm/tools/send_message.py:21452-21477`, `src/agency_swarm/tools/send_message.py:21506-21533`, `src/agency_swarm/utils/thread.py:29979-30003`, `src/agency_swarm/utils/thread.py:30118-30193`).
- Runtime services surround the core: `MasterContext` + `AgencyContext`/`AgentRuntimeState`, `AttachmentManager`/`AgentFileManager`, `AgencySession` SDK session adapter, `BaseTool` Pydantic tools, `CompositeRunHooks`/`PersistenceHooks`, `AfterEveryUserMessage`/`EveryNToolCalls` reminders, and usage/model utilities (`src/agency_swarm/context.py:8484-8503`, `src/agency_swarm/agent/context_types.py:2501-2568`, `src/agency_swarm/agent/agency_session.py:1815-1830`, `src/agency_swarm/tools/base_tool.py:19084-19018`, `src/agency_swarm/hooks.py:8543-8600`, `src/agency_swarm/reminders.py:18050-18104`).
- Serving and operating surfaces are `run_fastapi` (agencies/tools, token auth, CORS, AGUI/realtime/logging/OAuth options), `run_mcp`, `run_realtime`/realtime agency/XAI model, MCP OAuth stack, message/streaming helpers, `cli` (`import_tool`/`migrate_agent`), and `ui` demos/generators/templates (`src/agency_swarm/integrations/fastapi.py:8853-8871`, `src/agency_swarm/__init__.py:80-82`, `src/agency_swarm/agency/visualization.py:1459-1566`, `src/agency_swarm/cli/main.py:7817-7940`, `src/agency_swarm/ui/demos/agentswarm_cli.py:23514-23900`).

## 3. [[wiki/03-docs|docs]]

**In one sentence:** The `docs/` tree is the Mintlify user manual for Agency Swarm, documenting agencies, agents, tools, running/serving, and observability with copy-paste code.

- `docs/` holds 67 source files covering welcome/getting-started, core framework (agencies, agents, tools), additional features, platform, references, migration, FAQ, and docs infrastructure (`05-docs.md:5`).
- Agency Context is run-scoped data on `MasterContext` shared via `.get`/`.set` without putting data in messages, with session state kept outside `Agency` and passed per call with `context_override` (`docs/additional-features/agency-context.mdx:29`, `05-docs.md:29-33`).
- Guardrails split into input (before the agent, `tripwire_triggered` + `output_info`, non-strict vs strict via `raise_input_guardrail_error`) and output (after draft, retry up to `validation_attempts`, then raise) (`05-docs.md:1224-1258`, `05-docs.md:1517-1546`, `05-docs.md:1641-1656`).
- Serving is documented in two paths: `run_fastapi()` / `agency.run_fastapi(...)` for REST agencies and tools, and `run_mcp(tools=[...])` for streamable-HTTP MCP tool endpoints, both gated by an `APP_TOKEN` bearer env var (`05-docs.md:810-825`, `05-docs.md:1799-1819`, `05-docs.md:999`, `05-docs.md:1846`).
- Streaming has two documented directions: consuming `agency.get_response_stream(message)` events (`response.output_text.delta`) and tools injecting progress via `self.context.streaming_context.put_event(...)` with `self.tool_call_id` for correlation (`05-docs.md:2145`, `05-docs.md:2189-2203`).
- Custom communication flows are built by subclassing `SendMessage` (extra `Field()` params, unique `tool_name` starting with `send_message`) or `Handoff` (`add_reminder`, per-agent `handoff_reminder`), selected per edge in `communication_flows=[(ceo > worker, Handoff)]` (`05-docs.md:525-541`, `05-docs.md:581-584`, `05-docs.md:594-621`).
- Third-party models go through LiteLLM (`litellm/...` model strings or a LiteLLM proxy via `AsyncOpenAI(base_url=...)` + `OpenAIChatCompletionsModel`), with documented limits (no hosted tools, no handoffs between patched/unpatched models) and a `loop_scoped_http_client()` fix for event-loop binding (`05-docs.md:2362-2367`, `05-docs.md:2495-2516`, `05-docs.md:2570-2574`).
- Five chunk-embedded files are truncated in the source chunk, so claims about their tails are withheld: `fastapi-integration.mdx`, `mcp-oauth.mdx`, `migration/guide.mdx`, `openapi.json`, `references/api.mdx` (`05-docs.md:1133`, `05-docs.md:5937`, `05-docs.md:7060`, `05-docs.md:7279`, `05-docs.md:9163`).

## 4. [[wiki/04-examples|Examples]]

**In one sentence:** `examples/` provides runnable Agency Swarm v1.x demos for multi-agent collaboration, shared context, streaming, guardrails, persistence, file/vision search, UIs, FastAPI serving, and MCP/OAuth integrations.

- `examples/` contains 42 source files of runnable v1.x demos run with `python examples/<name>.py` after setting `OPENAI_API_KEY` (`examples/README.md:11`, `examples/README.md:50`).
- Multi-agent orchestration is demonstrated by `multi_agent_workflow.py` with `PortfolioManager > RiskAnalyst` and `PortfolioManager > ReportGenerator` flows plus `RiskAssessment`/`InvestmentReport` `output_type` structs (`examples/multi_agent_workflow.py:3806`, `examples/multi_agent_workflow.py:3719`, `examples/multi_agent_workflow.py:3726`).
- Shared state is demonstrated by `agency_context.py` where `store_customer_data`/`get_customer_data` use `ctx.context.set("customer_data", ...)` / `ctx.context.get("customer_data")` on `MasterContext` (`examples/agency_context.py:106`, `examples/agency_context.py:117`).
- Custom agent-to-agent messaging is demonstrated by subclassing `SendMessage` (e.g. `SendMessageWithContext` with `tool_name = "send_message_with_context"` and `key_moments: str` / `decisions: str` fields) and `Handoff` (e.g. `NoReminderHandoff` with `add_reminder = False`) (`examples/custom_send_message.py:668`, `examples/custom_send_message.py:682`, `examples/handoffs.py:2099`).
- File and web retrieval are demonstrated by `agent_file_storage.py` (`files_folder`, `include_search_results=True`, `tool_choice="file_search"`), `message_attachments.py` (`file_ids=[...]`), and `web_search.py` (`WebSearchTool(filters=Filters(allowed_domains=[...]))`) (`examples/agent_file_storage.py:408`, `examples/message_attachments.py:3582`, `examples/web_search.py:4686`).
- Serving and voice/UIs are demonstrated by `fastapi_integration/server.py` (`run_fastapi(agencies={"my-agency": create_agency}, port=8080)`), `interactive/tui.py` (`agency.tui()` / `create_demo_agency().tui(show_reasoning=True)`), `interactive/copilot_demo.py` (`CopilotDemoLauncher().start(agency)`), and `interactive/realtime/demo.py` (`RealtimeDemoLauncher.start(...)`) (`examples/fastapi_integration/server.py:1883`, `examples/interactive/tui.py:2739`, `examples/interactive/copilot_demo.py:2236`, `examples/interactive/realtime/demo.py:2479`).
- MCP and observability are demonstrated by `mcp_servers.py` (`MCPServerStdio`, `HostedMCPTool`), `mcp_oauth/` (`MCPServerOAuth`, `FileTokenStorage`, `GitHubProvider`/`GoogleProvider`), `interactive/third_party_models.py` (`model="litellm/anthropic/claude-sonnet-4-20250514"`), and `observability.py` (`trace("OpenAI tracing")`, `@observe()`, `agentops.init(...)`) (`examples/mcp_servers.py:3415`, `examples/mcp_servers.py:3476`, `examples/mcp_oauth/github_client.py:2863`, `examples/mcp_oauth/github_server.py:3041`, `examples/interactive/third_party_models.py:2616`, `examples/observability.py:4019`, `examples/observability.py:4048`).

## 5. [[wiki/05-tests|Tests]]

**In one sentence:** `tests/` is the verification harness for Agency Swarm — shared pytest fixtures, a deterministic offline model, fixture data/tools, debug servers, live `integration/` suites, and `test_*_modules/` unit suites run with `make tests`.

- `tests/` holds 242 source files run via `make tests` (after `uv` install and `make sync`) (`tests/README.md:6`, `tests/README.md:11`, `tests/README.md:16`).
- `tests/conftest.py:41` provides `mock_thread_manager` with flat message storage plus `add_message`/`add_messages`/`get_conversation_history`/`get_all_messages`/`replace_messages` side effects, with `mock_agency_instance` (`tests/conftest.py:88`), `minimal_agent` (`tests/conftest.py:97`), `mock_agent` (`tests/conftest.py:123`), and `mock_agent2` (`tests/conftest.py:139`).
- `tests/deterministic_model.py:827` provides `DeterministicModel(Model)` with `model="test-deterministic"` and `default_response="OK"` (`tests/deterministic_model.py:828`), regex-driven helpers `_STORE_RE`/`_GET_RE`/`_MESSAGE_RE`/`_SECRET_RE`/`_HANDLE_RE`/`_TASK_RE`/`_ECHO_RE` (`tests/deterministic_model.py:499`, `tests/deterministic_model.py:500`, `tests/deterministic_model.py:501`, `tests/deterministic_model.py:502`, `tests/deterministic_model.py:503`, `tests/deterministic_model.py:504`, `tests/deterministic_model.py:505`), and `get_response`/`stream_text_events` builders (`tests/deterministic_model.py:832`, `tests/deterministic_model.py:638`).
- Fixture data under `tests/data/` covers CSV/TXT/MD/HTML/XML/JSON secrets, an OpenAPI `pastebin.json` schema, a `stdio_server.py` MCP server, and `ExampleTool1`/`sample_tool` tools (`tests/data/files/csv-test.csv:160`, `tests/data/files/test-md.md:310`, `tests/data/schemas/pastebin.json:346`, `tests/data/scripts/stdio_server.py:404`, `tests/data/tools/ExampleTool1.py:439`, `tests/data/tools/sample_tool.py:455`).
- `tests/integration/` requires `OPENAI_API_KEY` (`tests/integration/conftest.py:4702`) and covers agency context-sharing/handoffs/multi-agency/run-ID tracking, agent/communication/streaming, FastAPI (including `agency_factory` at `tests/integration/fastapi/conftest.py:4762`), files/persistence/realtime/tools/UI, plus a `fin_agency` demo agency (`tests/integration/agency/test_agency_context_sharing.py:1275`, `tests/integration/agency/test_agent_handoffs.py:1381`, `tests/integration/agency/test_multi_agency_support.py:1701`, `tests/integration/agency/test_parent_run_id_tracking.py:1984`, `tests/integration/fin_agency/agency_fin.py:10802`).
- `test_*_modules/` unit suites mirror the package: `test_agency_modules/` (initialization, responses, handoffs runtime, CLI/TUI, UI), `test_agent_modules/` (ThreadManager, streaming, reminders, MCP, guardrails, tools), `test_fastapi_utils_modules/` (endpoint handlers, file handler, OAuth, client config), plus `test_tools_modules/`, `test_utils_modules/`, `test_build_modules/`, `test_cli_modules/`, `test_messages_modules/`, `test_realtime_modules/`, and `test_integrations_modules/` (`tests/test_agency_modules/test_agency_initialization.py:19038`, `tests/test_agent_modules/test_thread_manager.py:32441`, `tests/test_fastapi_utils_modules/test_endpoint_handlers.py:35525`, `tests/test_tools_modules/test_tool_system.py:33707`, `tests/test_utils_modules/test_usage_tracking.py:33707`, `tests/test_build_modules/test_hatch_build.py:33759`).
- Many chunk entries are truncated so full bodies are not visible here, notably `tests/data/files/generated_data.json` (`tests/data/files/generated_data.json:263`), `tests/deterministic_model.py` (`tests/deterministic_model.py:848`), `tests/integration/agency/test_agent_handoffs.py` (`tests/integration/agency/test_agent_handoffs.py:1624`), and dozens of large integration/unit files listed under Truncated files below.

## 6. [[wiki/06-top-level-files|Top-Level Files]]

**In one sentence:** The repository root defines ignore rules, formatting/lint hooks, agent operating policy, a LiteLLM pricing-data build hook, and a TypeScript build config for one CLI utility.

- `.gitignore` (197 lines) excludes Python, Node, IDE, test/coverage, and local agent-state artifacts plus Agency Swarm outputs such as `agency_*.html` and `debug_agency_data.json` (`.gitignore:9-16`, `.gitignore:158-199`).
- `.pre-commit-config.yaml` (23 lines) runs `trailing-whitespace`, `end-of-file-fixer`, `check-yaml`, `check-toml`, `debug-statements`, plus `ruff` and `ruff-format` hooks (`.pre-commit-config.yaml:1-22`).
- `.prettierrc` (12 lines) sets `tabWidth: 4` with a 2-space override for `*.yml`, while `.prettierignore` excludes `*.mdx` and `*.md` (`.prettierrc:1-12`, `.prettierignore:1-3`).
- `AGENTS.md` and `CLAUDE.md` (71 lines each) contain the identical repository addendum stating Agency Swarm must remain a focused orchestration layer over the OpenAI Agents SDK (`AGENTS.md:1-3`, `CLAUDE.md:1-3`).
- `AGENTS.md` requires `CLAUDE.md` to remain a symlink to `AGENTS.md`, forbids AI attribution in commits/PRs, and requires maintainer approval of exact text before any public GitHub action (`AGENTS.md:7-14`).
- `hatch_build.py` provides `CustomBuildHook` that downloads LiteLLM pricing data, applies price overrides/insertions, and validates or refreshes `src/agency_swarm/data/model_prices_and_context_window.json` depending on build type and branch (`hatch_build.py:410-446`, `hatch_build.py:670-688`).
- `tsconfig.json` (26 lines) compiles only `src/agency_swarm/cli/utils/generate-agent-from-settings.ts` to `./dist` as CommonJS/ES2020 with strict mode and declarations (`tsconfig.json:695-719`).
- `hatch_build.py` was truncated in the source chunk (722 additional characters after the branch-check log line), so its tail beyond the `initialize` branch gate is not covered here (`hatch_build.py:688-689`).

## 7. [[wiki/07-github|.github]]

**In one sentence:** The `.github` component standardizes contributions and automates the repo with issue/PR templates, weekly `uv` dependency updates, CI lint/typecheck/test jobs, stale-issue closing, manual live OpenAI tests, and PyPI publishing on release.

- Provides three issue templates that pre-label reports as `bug`, `enhancement`, or `question` and require reading docs and searching existing issues first (`.github/ISSUE_TEMPLATE/bug_report.md:1-13`, `.github/ISSUE_TEMPLATE/feature_request.md:2-6`, `.github/ISSUE_TEMPLATE/question.md:2-6`).
- Requires bug reports to include Agency Swarm version, Python version, minimal reproduction script, and expected behavior (`.github/ISSUE_TEMPLATE/bug_report.md:18-24`).
- Requires pull requests to supply Summary, Test plan, Issue number, and checks for new tests, docs updates, `make lint` plus `make format`, and passing tests (`.github/PULL_REQUEST_TEMPLATE/pull_request_template.md:1-18`).
- Configures Dependabot for weekly updates of the `uv` ecosystem at the repo root (`.github/dependabot.yml:1-6`).
- Runs `CI` on `push` to `main` and filtered `pull_request` paths with parallel `lint` (`make lint`), `typecheck` (`make mypy`), and `tests` jobs on Python 3.13 plus a main-only Python 3.12 coverage job (`.github/workflows/tests.yml:1-21`, `.github/workflows/tests.yml:51-82`).
- Splits test execution by secrets availability: full `make coverage` with `OPENAI_API_KEY`/`ANTHROPIC_API_KEY` versus secrets-free `uv run pytest tests/test_*_modules` for Dependabot/fork PRs (`.github/workflows/tests.yml:70-78`).
- Maintains two stale-closing schedules (`30 1 * * *`): a broad 30-day-stale/14-day-close policy ignoring PRs and a stricter 7-day-stale/3-day-close policy for `question,needs-more-info` issues plus 30-day PR staleness (`.github/workflows/close-issues.yml:1-21`, `.github/workflows/issues.yml:1-24`).
- Publishes to PyPI on `release: published` via trusted publishing (`id-token: write`) with `uv build` and `pypa/gh-action-pypi-publish@release/v1`, and provides a manual `workflow_dispatch` live-OpenAI test job using `make coverage` with `CI: "false"` (`.github/workflows/publish.yml:3-17`, `.github/workflows/live-openai-tests.yml:3-29`).

## 8. [[wiki/08-claude|.claude]]

**In one sentence:** The `.claude/` directory is a phased, test-driven Claude Code sub-agent system that researches APIs, writes a PRD, builds agent scaffolding and instructions in parallel, implements tools (MCP-first), and QA-tests the agency with 5 queries until production-ready.

- Defines 6 named sub-agents (`api-researcher`, `prd-creator`, `agent-creator`, `instructions-writer`, `tools-creator`, `qa-tester`) executed in a fixed Research → Design → Confirm → API Keys → Phase 1 → Phase 2 → Test → Iterate order (`.claude/README.md:6-24`).
- `api-researcher` prioritizes MCP servers over custom APIs, checks the official registry/`@modelcontextprotocol/*`/community servers, and writes `agency_name/api_docs.md` with install commands, tool lists, and API-key steps (`.claude/agents/api-researcher.md:9-60`).
- `prd-creator` enforces a strict 4–16 tools/agent rule, a minimize-agent-count strategy (1–2 agents default, 4–5 max), one entry-point agent, and saves a parallel-ready PRD to `agency_name/prd.txt` (`.claude/agents/prd-creator.md:20-32`, `.claude/agents/prd-creator.md:167-191`).
- `agent-creator` owns folder structure, `agent_name.py`, `__init__.py`, `agency.py` skeleton, `agency_manifesto.md`, `requirements.txt`, and `.env`, and must NOT touch `instructions.md` or `tools/` (`.claude/agents/agent-creator.md:115-132`).
- `instructions-writer` owns ALL `instructions.md` files, runs in parallel with `agent-creator` and before `tools-creator`, and follows a Role/Task/Context/Examples/Instructions template with tool-integrated numbered steps (`.claude/agents/instructions-writer.md:183-196`).
- `tools-creator` runs AFTER scaffolding exists, integrates MCP servers by editing agent `.py` files with `mcp_servers=[...]` (never a separate `mcp_config.py`), creates `BaseTool` custom tools only when no MCP exists, and must test every tool with real data before returning (`.claude/agents/tools-creator.md:21-56`, `.claude/agents/tools-creator.md:315-324`).
- `qa-tester` wires `agency.py` from the PRD communication flows, runs 5 diverse queries (basic, multi-step, edge, error, complex), and writes `agency_name/qa_test_results.md` with scores and targeted fixes for `instructions-writer`/`tools-creator` (`.claude/agents/qa-tester.md:22-56`).
- Strict file ownership plus shared-state (`self._shared_state`) and MCP-first best practices are enforced across all agents, with iteration delegated by the Claude orchestrator until all tests pass (`.claude/README.md:26-31`).

## 9. [[wiki/09-cursor|.cursor]]

**In one sentence:** The `.cursor` component is a single always-applied IDE rule file that tells coding agents how to write and update Agency Swarm documentation.

- The component consists of exactly one source file, `.cursor/rules/writing-docs.mdc` with 161 lines (`.cursor/rules/writing-docs.mdc:1`).
- The rule is always applied via frontmatter `alwaysApply: true` (`.cursor/rules/writing-docs.mdc:2`).
- Its primary goal is clarity for the target reader: show needed information with enough context to avoid confusion (`.cursor/rules/writing-docs.mdc:5`).
- It enforces concise conversational language readable by an 8th grader with full sentences and transitions where needed (`.cursor/rules/writing-docs.mdc:9-12`).
- It enforces action-first layout with code snippets at the top, essential context above code, and complex detail moved to the end (`.cursor/rules/writing-docs.mdc:13`).
- It provides separate workflows for updating existing pages versus writing new pages, including `docs/docs.json` registration and folder-structure matching (`.cursor/rules/writing-docs.mdc:121-142`).
- It standardizes Mintlify components and release-note style, plus a platform API reference note about staging versus production examples (`.cursor/rules/writing-docs.mdc:31-34,107-108,157-160`).

## 10. [[wiki/10-run|Run]]

**In one sentence:** The `run` component is a single environment-setup script that prepares a workspace checkout for building and testing agency-swarm.

- The component consists of a single file, `run/setup.sh` (39 lines) (run/setup.sh:1).
- The script runs in strict mode with `set -euo pipefail` so any error, unset variable, or pipeline failure aborts setup (run/setup.sh:10).
- It pins the toolchain via `CODEX_ENV_PYTHON_VERSION=3.13` and `CODEX_ENV_NODE_VERSION=20` (run/setup.sh:13).
- It requires the checkout at `WORKSPACE_DIR="/workspace/agency-swarm"`, exits 1 when the directory is missing, and `cd`s into it (run/setup.sh:17).
- It installs `uv` via the astral install script only when `command -v uv` is not found, prepending `$HOME/.local/bin` to `PATH` (run/setup.sh:25).
- It installs dependencies with `UV_FROZEN=1` plus `make sync`, then installs the package editable with `pip install -e .` (run/setup.sh:31).
- It creates a `.env` file only when missing, with `OPENAI_API_KEY`, `DEBUG=false`, and `LOG_LEVEL=info` defaults (run/setup.sh:38).

## The system in five moves

1. Agency Swarm positions itself as a focused orchestration layer over the OpenAI Agents SDK, defining agent roles with tailored instructions and type-safe tools and governing collaboration through directional communication_flows on the Agency.
2. The src runtime implements that model with Agency orchestration, Agent execution, synchronous SendMessage plus Handoff tools, flat per-pair thread storage, and shared MasterContext state with persistence callbacks and guardrails/reminders.
3. Runnable examples and the Mintlify docs turn the runtime into copy-paste patterns for multi-agent workflows, agency context sharing, streaming, guardrails, persistence, file/web retrieval, custom SendMessage/Handoff flows, and FastAPI/MCP/voice serving with observability.
4. Verification backs the patterns with a pytest harness of shared fixtures and a deterministic offline model, plus live integration suites and package-mirroring unit suites, run via make tests/coverage with secrets-gated CI.
5. Repo automation and contributor tooling enclose the whole loop: root ignore/lint/build/policy files, GitHub issue/PR templates with CI/stale/publish workflows, a setup.sh bootstrap, a single always-applied Cursor docs rule, and a phased Claude sub-agent system that researches APIs, writes a PRD, scaffolds agents and tools MCP-first, and QA-tests until production-ready.
