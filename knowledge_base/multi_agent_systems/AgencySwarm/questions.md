---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: VRSEN/agency-swarm

### Q1. What is Agency Swarm and how do you go from install to a running agency?
> [!tip]- Answer
> Agency Swarm is a framework for building multi-agent applications that leverages and extends the OpenAI Agents SDK to orchestrate collaborative swarms of agents. Install with `pip install -U agency-swarm` on Python 3.12+, set `OPENAI_API_KEY`, then define tools, `Agent` roles, and an `Agency` with directional `communication_flows`. Run via `copilot_demo()`, `tui()`, or `await agency.get_response(...)` starting from the starter template. See [[wiki/01-overview|Overview]].

### Q2. How does the `Agency` define entry points and directional `communication_flows`?
> [!tip]- Answer
> `Agency` takes positional entry-point `Agent` instances plus a `communication_flows` list, with shared instructions, tools, folders, MCP servers, and thread load/save callbacks applied to all agents. Flows accept `(Agent, Agent)`, `(Agent, Agent, tool_class)`, `AgentFlow`, and `(AgentFlow, tool_class)` entries normalized by `parse_agent_flows`. The `>` operator builds chains such as `ceo > dev`, meaning the left agent may initiate with the right one. See [[wiki/02-src|src]].

### Q3. How do `Agent` execution, `SendMessage`/`Handoff`, and flat thread storage work together?
> [!tip]- Answer
> `Agent` subclasses the SDK agent as `Agent(BaseAgent[MasterContext])`, stays stateless per run via `AgencyContext`/`MasterContext`, and runs through a framework `Runner` subclass. Inter-agent messaging uses synchronous `SendMessage` with `recipient_agent`/`message`/`additional_instructions` plus `Handoff` for control transfer. Conversations live in a shared flat `MessageStore`/`ThreadManager` keyed by `agent`/`callerAgent` per pair. See [[wiki/02-src|src]].

### Q4. How do agency context, guardrails, and streaming exchange data without polluting messages?
> [!tip]- Answer
> Agency Context is run-scoped data on `MasterContext` shared via `.get`/`.set`, with session state passed per call through `context_override` instead of messages. Input guardrails run before the agent and output guardrails retry up to `validation_attempts`, while streaming consumes `agency.get_response_stream(message)` deltas or injects tool progress via `streaming_context.put_event(...)`. Tool-side stream events stay client-visible and never enter agent history. See [[wiki/03-docs|docs]].

### Q5. How do serving, custom communication flows, and third-party models work in the docs?
> [!tip]- Answer
> Serving splits into `run_fastapi()` for REST agencies and tools and `run_mcp(tools=[...])` for streamable-HTTP MCP endpoints, both gated by an `APP_TOKEN` bearer variable. Custom flows subclass `SendMessage` with extra `Field()` params and a unique `send_message*` tool name, or `Handoff` with `add_reminder` control, selected per edge in `communication_flows`. Third-party models route through LiteLLM model strings or a LiteLLM proxy client, with limits on hosted tools and mixed patched/unpatched handoffs. See [[wiki/03-docs|docs]].

### Q6. What multi-agent and shared-state patterns do the examples demonstrate?
> [!tip]- Answer
> `multi_agent_workflow.py` wires `PortfolioManager > RiskAnalyst` and `PortfolioManager > ReportGenerator` with `RiskAssessment`/`InvestmentReport` output structs. `agency_context.py` shares state via `store_customer_data`/`get_customer_data` using `ctx.context.set`/`get` on `MasterContext` passed with `context_override`. Custom messaging subclasses `SendMessage` with extra fields and `Handoff` with `add_reminder = False` for per-edge control. See [[wiki/04-examples|Examples]].

### Q7. What do the examples show for files, serving, MCP, and observability?
> [!tip]- Answer
> File and web retrieval use `files_folder` with `include_search_results`, `file_ids` attachments, and `WebSearchTool` with allowed-domain filters. Serving and voice use `run_fastapi(agencies={...})`, `agency.tui()`, `CopilotDemoLauncher`, and `RealtimeDemoLauncher`. MCP and observability use `MCPServerStdio`, `HostedMCPTool`, `MCPServerOAuth` providers, LiteLLM model strings, and `trace`/`@observe()`/`agentops` tracers. See [[wiki/04-examples|Examples]].

### Q8. How do the shared pytest fixtures and deterministic offline model work?
> [!tip]- Answer
> `tests/conftest.py` provides `mock_thread_manager` with flat storage and `add_message`/`get_conversation_history` side effects, plus `mock_agency_instance`, `minimal_agent`, and `mock_agent` fixtures. `DeterministicModel` offers regex-driven store/get/message/secret/task helpers with `get_response` and streaming builders for offline runs. Fixture data covers CSV/TXT/MD/HTML/XML secrets, a Pastebin OpenAPI schema, and stdio-server plus echo tools. See [[wiki/05-tests|Tests]].

### Q9. How are live integration suites and package-mirroring unit suites organized?
> [!tip]- Answer
> `tests/integration/` requires `OPENAI_API_KEY` and covers context-sharing, handoffs, multi-agency support, run-ID tracking, communication, FastAPI with an `agency_factory`, files, persistence, realtime, tools, and UI. `test_*_modules/` unit suites mirror the package across agency, agent, FastAPI utils, tools, utils, build, CLI, messages, realtime, and integrations areas. Everything runs via `make tests` after `uv` install and `make sync`, with secrets-gated CI splitting full coverage from offline unit runs. See [[wiki/05-tests|Tests]].

### Q10. What do the repository-root files enforce for ignores, lint, policy, and builds?
> [!tip]- Answer
> `.gitignore` excludes Python, Node, IDE, test, and local agent-state artifacts plus `agency_*.html` and `debug_agency_data.json` outputs. Pre-commit runs whitespace, YAML/TOML, debug-statement, and ruff hooks, while `AGENTS.md`/`CLAUDE.md` keep Agency Swarm a focused orchestration layer over the OpenAI Agents SDK. `hatch_build.py` refreshes LiteLLM pricing data with overrides and insertions, and `tsconfig.json` compiles one CLI TypeScript utility to `./dist`. See [[wiki/06-top-level-files|Top-Level Files]].

### Q11. How do issue/PR templates, CI, stale-closing, and PyPI publishing automate the repo?
> [!tip]- Answer
> Three issue templates pre-label reports as `bug`, `enhancement`, or `question`, and the PR template requires summary, test plan, issue number, tests, docs, and lint/format checks. CI runs lint, typecheck, and tests on Python 3.13 plus a main-only 3.12 coverage job, using full `make coverage` with secrets or offline unit tests for forks. Two stale schedules close inactive issues while publishing to PyPI happens on release via trusted publishing with `uv build`. See [[wiki/07-github|.github]].

### Q12. What is the phased `.claude/` sub-agent workflow and who owns what?
> [!tip]- Answer
> Six sub-agents run Research, Design, Confirm, API Keys, Phase 1, Phase 2, Test, and Iterate: `api-researcher` documents MCP-first APIs, `prd-creator` enforces 4–16 tools per agent with minimal agent counts, and `agent-creator` plus `instructions-writer` run in parallel. `tools-creator` integrates MCP servers into agent files and tests every tool with real data, then `qa-tester` wires `agency.py` and runs 5 diverse queries into `qa_test_results.md`. Strict file ownership and `self._shared_state` exchange govern iteration until tests pass. See [[wiki/08-claude|.claude]].

### Q13. What single rule does `.cursor/rules/writing-docs.mdc` enforce for documentation?
> [!tip]- Answer
> The file is always applied via `alwaysApply: true` with clarity for the task reader as the primary goal. It requires concise conversational language readable by an 8th grader, action-first layout with code at the top and detail at the end, and ~150 visible lines per page. It also standardizes Mintlify components, release-note grounding, and separate workflows for updating pages versus registering new pages in `docs/docs.json`. See [[wiki/09-cursor|.cursor]].

### Q14. Evaluation: a team must bootstrap a clean checkout for building and testing agency-swarm. What setup would you recommend and why?
> [!tip]- Answer
> Recommend running `run/setup.sh` from a `/workspace/agency-swarm` checkout because it pins Python 3.13 and Node 20, installs `uv` only when missing, syncs with frozen deps, installs the package editable, and creates a default `.env` only when absent. This gives a reproducible strict-mode baseline before running `make test` to verify. It avoids ad-hoc installs while preserving any existing `.env` secrets. See [[wiki/10-run|Run]].
