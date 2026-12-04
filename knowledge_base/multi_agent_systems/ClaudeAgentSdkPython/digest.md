> [[index|Wiki]] | [[summary|Summary]]
# anthropics/claude-agent-sdk-python — Digest

## 1. [[wiki/01-overview|Overview]]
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

## 2. [[wiki/02-claude|.claude]]
**In one sentence:** The `.claude/` directory provides in-repo agent scaffolding — a test agent definition, slash-command prompts, permission/hook settings, and a verify skill — that configures how Claude assists with commits, changelogs, issue triage, and build-script verification.
## Key points
- `.claude/agents/test-agent.md:1-3` defines a `test-agent` with `description: A simple test agent for SDK testing` and `tools: Read`, whose body instructs it to provide brief, helpful answers.
- `.claude/commands/commit.md:1-3` defines a `Create a git commit` command restricted to `allowed-tools: Bash(git add:*), Bash(git status:*), Bash(git commit:*)` and requires staging plus committing in a single message with no other text.
- `.claude/commands/generate-changelog.md:1-3` defines a changelog command with `allowed-tools: Edit, Bash(git add:*), Bash(git commit:*)` that adds a new version section after the `# Changelog` heading and commits it as `docs: update changelog for v{new_version}`.
- `.claude/commands/label-issue.md:1-3` defines an issue-triage assistant restricted to `Bash(./scripts/gh.sh:*)` and `Bash(./scripts/edit-issue-labels.sh:*)` whose only action is applying labels via `./scripts/edit-issue-labels.sh`, never posting comments.
- `.claude/settings.json:1-10` allows four Bash commands (`ruff check`, `ruff format`, two `pytest` forms) and sets `"deny": []`, so no permission is explicitly denied.
- `.claude/settings.json:11-23` registers a `PostToolUse` hook with `matcher: Edit|Write|MultiEdit` that runs `python -m ruff check src/ tests/ scripts/ --fix && python -m ruff format src/ tests/ scripts/`.
- `.claude/skills/verify/SKILL.md:1-3` defines a `verify` skill for driving `scripts/download_cli.py`, `scripts/build_wheel.py`, `scripts/update_cli_version.py`, and `scripts/_cli_version_validation.py` end-to-end without touching the network.
- No files in this chunk were noted as truncated; all six source files are shown in full.

## 3. [[wiki/03-github|.github]]
**In one sentence:** `.github/` is the repo's CI/automation plane — OIDC auth for the Claude API, an egress-allowlist firewall, hardening/e2e helper scripts, and the test/build/publish/Claude-assistant workflows.
## Key points
- The composite action `setup-claude-auth` mints a GitHub OIDC token for audience `https://api.anthropic.com`, writes it to `$RUNNER_TEMP/claude-identity-token` with mode `0o600`, exports `ANTHROPIC_IDENTITY_TOKEN_FILE`, and spawns a detached refresher (`.github/actions/setup-claude-auth/action.yml:22-43`, chunk 03-github.md:19-44).
- `refresh-identity-token.js` re-fetches the OIDC token every `REFRESH_INTERVAL_MS = 4 * 60 * 1000` and rewrites it in place with `fs.writeFileSync(tokenFile, value, { mode: 0o600 })` so a Docker bind-mount keeps seeing updates (`.github/actions/setup-claude-auth/refresh-identity-token.js:56-79`, chunk 03-github.md:53-80).
- `egress-firewall.yaml` runs in `mode: enforce` with a full-hostname allow-list (no `*`) covering `api.anthropic.com`, `api.github.com`, `claude.ai`/`downloads.claude.ai`, npm/PyPI, Ubuntu/Debian archives, and Docker Hub hosts (`.github/egress-firewall.yaml:88-125`, chunk 03-github.md:82-125).
- `check_workflow_hardening.py` fails any Claude-calling job that does not use `runs-on: ubuntu-24.04-firewall`, bans `--dangerously-skip-permissions`, and requires `--permission-mode auto` on a model `>= claude-opus-4-6` (`.github/scripts/check_workflow_hardening.py:143-320`, chunk 03-github.md:130-320).
- Every Claude workflow authenticates via Workload Identity Federation (`anthropic_federation_rule_id`, `anthropic_organization_id`, `anthropic_service_account_id`, plus `anthropic_workspace_id`) and pins `claude_args` with `--model` + `--permission-mode auto` (`.github/workflows/claude.yml:1390-1411`, `.github/workflows/claude-code-review.yml:1260-1267`, `.github/workflows/claude-issue-triage.yml:1325-1332`, chunk 03-github.md:1260-1267,1337-1412).
- `test.yml` runs unit tests on a 3-OS matrix, then gated live-model jobs `test-e2e`, `test-e2e-docker`, and `test-examples` (with `ANTHROPIC_DEFAULT_MODEL: claude-opus-5`); macOS/Windows e2e run as a separate `claude-e2e` user behind OS firewalls (`.github/workflows/test.yml:1888-2140`, chunk 03-github.md:1877-2140).
- `build-and-publish.yml` (called by `auto-release.yml` on CLI-bump pushes and by manual `publish.yml`) builds 5 platform wheels, enforces a 250 MiB per-file / 50 GiB quota pre-flight, uploads sdist-first with `twine upload --skip-existing`, then generates the changelog in a credential-less job before tagging the GitHub release (`.github/workflows/build-and-publish.yml:812-1042`, `.github/workflows/auto-release.yml:744-791`, chunk 03-github.md:733-1042).

## 4. [[wiki/04-e2e-tests|e2e-tests]]
**In one sentence:** The `e2e-tests/` directory runs live end-to-end checks against the real Claude API/CLI to verify agents, hooks, permissions, MCP tools, streaming, and session behavior.
## Key points
- E2E tests require a valid `ANTHROPIC_API_KEY` and fail (do not skip) when it is missing, via the session-scoped `api_key` fixture (`e2e-tests/conftest.py:20-28`).
- The suite pins `ANTHROPIC_DEFAULT_MODEL=claude-opus-5` and pins the anyio backend to `asyncio` only to avoid doubling live API cost/runtime (`e2e-tests/conftest.py:16`, `e2e-tests/conftest.py:32-39`).
- Every test is marked `@pytest.mark.e2e` plus `@pytest.mark.anyio`, runs `python -m pytest e2e-tests/ -v`, and costs ~1–3 API calls each (<$0.10 total) (`e2e-tests/README.md:33-50`, `e2e-tests/README.md:55-59`).
- Coverage spans custom `AgentDefinition` registration, large (~260KB) agent payloads via streaming-mode `initialize`, filesystem agents under `.claude/agents/`, and `setting_sources` isolation (`e2e-tests/test_agents_and_settings.py:42-62`, `e2e-tests/test_agents_and_settings.py:108-138`, `e2e-tests/test_agents_and_settings.py:142-209`).
- Hook, `can_use_tool`, and SDK MCP-server paths are exercised live, including `PreToolUse`/`PostToolUse` `permissionDecision`, `additionalContext`, `tool_use_id`, and `allowed_tools`/`disallowed_tools` enforcement (`e2e-tests/test_hook_events.py:19-62`, `e2e-tests/test_sdk_mcp_tools.py:54-94`).
- Streaming/session edge cases are covered live: `include_partial_messages` `StreamEvent`s, `forward_subagent_text` attribution via `parent_tool_use_id`, `/clear` → `ConversationResetMessage`, `origin` round-trip, truncating resume, store resume, and `query()` stdin-lifetime (`e2e-tests/test_include_partial_messages.py:24-89`, `e2e-tests/test_forward_subagent_text.py:68-99`, `e2e-tests/test_conversation_reset.py:22-53`).
- Failure and output surfaces are asserted live: API-error `ResultError` payload (never `"error result: success"`), `output_format={"type": "json_schema", ...}` → `ResultMessage.structured_output`, and `verbatim_prompts` blocking `@/path` expansion (`e2e-tests/test_error_results.py:22-60`, `e2e-tests/test_structured_output.py:20-65`, `e2e-tests/test_verbatim_prompts.py:53-116`).

## 5. [[wiki/05-examples|Examples]]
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

## 6. [[wiki/06-scripts|scripts]]
**In one sentence:** The `scripts/` directory automates version pinning, CLI download/bundling, wheel building, and repo maintenance for the Python SDK release pipeline.
## Key points
- Shared version grammar lives in `scripts/_cli_version_validation.py:38-43` as `VERSION_PATTERN` plus `DIST_TAGS = ("latest", "stable")`, with `validate_version(version, *, source, allow_dist_tag)` stripping whitespace and raising `ValueError` on mismatch (`scripts/_cli_version_validation.py:100-127`).
- Wheel builds refuse moving tags: `get_bundled_cli_version()` in `scripts/build_wheel.py:236-257` reads `__cli_version__` from `src/claude_agent_sdk/_cli_version.py` and calls validation with `allow_dist_tag=False`, exiting via `_fail_unpinned()` rather than falling back to `latest`.
- CLI downloads accept moving tags: `get_cli_version()` in `scripts/download_cli.py:680-693` reads `CLAUDE_CLI_VERSION` (default `"latest"`) and validates with `allow_dist_tag=True`, passing `latest` to the installer by passing no argument at all (`scripts/download_cli.py:906-916`).
- Both install paths download the installer to a temp file, check its body (`check_install_script`, `check_powershell_install_script`), then execute it, with `retry_install()` retrying up to `MAX_INSTALL_ATTEMPTS = 3` with backoff `2**attempt_num` plus jitter (`scripts/download_cli.py:798-830`, `scripts/download_cli.py:906-931`).
- Version writers are split: `update_cli_version(new_version, version_path=None)` pins `__cli_version__` via `json.dumps` plus a callable `re.sub` replacement (`scripts/update_cli_version.py:1423-1460`), while `update_version(new_version)` rewrites `pyproject.toml` and `src/claude_agent_sdk/_version.py` (`scripts/update_version.py:1486-1518`).
- Storage guard `scripts/check_pypi_quota.py:518-564` checks `claude-agent-sdk` against `50 GiB` project and `250 MiB` per-file limits with `--warn-threshold 0.80`, writing `alert/project_pct/file_pct/summary` to `GITHUB_OUTPUT` for Slack alerts (`scripts/check_pypi_quota.py:591-610`).
- Shell helpers are intentionally narrow: `scripts/gh.sh:1096-1103` allows only `issue view`, `issue list`, `search issues`, `label list` with flags `--comments/--state/--limit/--label`, while `scripts/edit-issue-labels.sh:991-1016` reads the issue number from `GITHUB_EVENT_PATH` and accepts only `--add-label/--remove-label`.
- Dev/test setup is scripted: `scripts/initial-setup.sh:1180-1183` installs `scripts/pre-push` into `.git/hooks/`, `scripts/pre-push:1208-1224` runs `ruff check` and `ruff format --check` over `src/ tests/ scripts/`, `scripts/test-docker.sh:1281-1300` builds `Dockerfile.test` and runs `unit|e2e|all`, and `scripts/trust_workspace.py:1376-1392` records `hasTrustDialogAccepted: true` in `$CLAUDE_CONFIG_DIR/.claude.json` or `~/.claude.json`.

## 7. [[wiki/07-src|src]]
**In one sentence:** `src/` is the SDK runtime that spawns and drives the Claude Code CLI subprocess, routes its bidirectional control protocol, and exposes one-shot `query()`, interactive `ClaudeSDKClient`, in-process SDK MCP tools, and session-store-backed resume/mirroring behind typed messages.
## Key points
- The package entry `src/claude_agent_sdk/__init__.py` defines `ToolAnnotations`, `SdkMcpTool`, and the `@tool` decorator that create in-process SDK MCP tools advertised to Claude (07-src.md:221-369).
- One-shot `query()` in `src/claude_agent_sdk/query.py` takes keyword-only `prompt`, `options`, `transport` and delegates to `InternalClient.process_query()` (07-src.md:4611-4732).
- `ClaudeSDKClient` in `src/claude_agent_sdk/client.py` manages stateful bidirectional sessions via `connect()`, `query()`, `receive_messages()`, and disconnect with materialized-resume cleanup (07-src.md:4332-4594).
- `InternalClient` in `src/claude_agent_sdk/_internal/client.py` validates session-store options, materializes store-backed resumes, and always drives `Query` in streaming mode with an `initialize` handshake (07-src.md:919-1102).
- `Query` in `src/claude_agent_sdk/_internal/query.py` owns control request/response routing, hook and permission callbacks, SDK MCP bridges, stdin streaming, and run-end ceiling tracking (07-src.md:1544-1670).
- `SubprocessCLITransport` in `src/claude_agent_sdk/_internal/transport/subprocess_cli.py` spawns the CLI subprocess, frames NDJSON stdout lines, validates skill names, and tracks live children for parent-exit cleanup (07-src.md:4002-4070).
- Session persistence spans `sessions.py` (on-disk listing), `session_store.py` (`InMemorySessionStore`), `session_summary.py` (incremental summary fold), `session_resume.py` (store-to-temp-dir materialization), `session_import.py` (disk-to-store replay), `session_mutations.py` (rename/tag/delete/fork), and `transcript_mirror_batcher.py` (live mirror batching) (07-src.md:1952-3905).
- Error taxonomy in `src/claude_agent_sdk/_errors.py` layers `ClaudeSDKError` into `CLIConnectionError`/`CLINotFoundError`, `ProcessError`/`ResultError` (with `subtype`, `terminal_reason`, `api_error_status`, `session_id`, `data`), `CLIJSONDecodeError`, and `MessageParseError` (07-src.md:395-529).

## 8. [[wiki/08-tests|Tests]]
**In one sentence:** The `tests/` suite is the SDK's contract checker, covering the query/client lifecycle, subprocess transport, message parsing, permissions/MCP/hooks, session stores, example adapters, and packaging scripts with mocked, live-gated, and backend-parametrized tests.
## Key points
- Runs every `@pytest.mark.anyio` test under both `asyncio` and `trio` via the `anyio_backend` fixture to catch backend-specific regressions (tests/conftest.py:9).
- Verifies `query()`/`ClaudeSDKClient` stdin lifecycle, `initialize_timeout` from `CLAUDE_CODE_STREAM_CLOSE_TIMEOUT`, and `system_prompt_snapshot` plumbing with mocked `SubprocessCLITransport`/`Query` (tests/test_client.py:581, tests/test_query.py:3909).
- Guards subprocess cleanup so `close()` under cancellation still reaps the CLI child and keeps unreaped children in `_ACTIVE_CHILDREN` for the `atexit` reaper (tests/test_close_cancellation.py:801, tests/test_close_cancellation.py:844).
- Parses CLI JSON into typed messages (`UserMessage`, `AssistantMessage`, `ToolUseBlock`, `ToolResultBlock`, `ResultMessage`, `RateLimitEvent`) and preserves `<persisted-output>` spill content for caller detection (tests/test_message_parser.py:3290, tests/test_mcp_large_output.py:3236).
- Checks `can_use_tool` shadowing (`_whole_tool_allowed`, `_get_can_use_tool_shadowed_warning`, `_warn_if_can_use_tool_shadowed`) and tool/hook/MCP callback dispatch through `Query` (tests/test_option_warnings.py:3611, tests/test_tool_callbacks.py:1).
- Exercises session persistence via `InMemorySessionStore`, the 13-contract `run_session_store_conformance` harness, `TranscriptMirrorBatcher`, and `materialize_resume_session` round-trips (tests/test_session_store_conformance.py:1, tests/test_transcript_mirror.py:1).
- Tests example adapters with `fakeredis`/`moto` doubles plus live-gated Postgres/Redis/S3 suites, and validates `scripts/build_wheel.py`, `scripts/download_cli.py`, `scripts/update_cli_version.py` and `CHANGELOG.md` format (tests/test_example_redis_session_store.py:1, tests/test_download_cli.py:951, tests/test_build_wheel.py:46).

## 9. [[wiki/09-top-level-files|Top-level files]]
**In one sentence:** The root-level files define the repo's contributor workflow, packaging hygiene, containerized test setup, and release process.
## Key points
- `.dockerignore` excludes Git metadata, Python build artifacts, virtual environments, IDE files, and test/coverage caches from the Docker build context (`.dockerignore:1`, `.dockerignore:6`, `.dockerignore:28`, `.dockerignore:35`, `.dockerignore:42`).
- `.gitignore` mirrors the Docker exclusions for version control and additionally ignores `MANIFEST`, `uv.lock`, local `.env.*` credential files, and type-checker caches (`.gitignore:22`, `.gitignore:29`, `.gitignore:31`, `.gitignore:52`).
- `CLAUDE.md` prescribes the lint/style, typecheck, and test commands contributors must run (`CLAUDE.md:4`, `CLAUDE.md:10`, `CLAUDE.md:12`).
- `CLAUDE.md` documents the codebase layout, mapping `src/claude_agent_sdk/` to `client.py`, `query.py`, `types.py`, and `_internal/` transport/parsing modules (`CLAUDE.md:19`, `CLAUDE.md:23`).
- `CLAUDE.md` mandates three GitHub Actions protections for jobs that call Claude: the egress-firewall runner, the network allow list with `mode: enforce`, and auto permission mode (`CLAUDE.md:29`, `CLAUDE.md:33`, `CLAUDE.md:39`).
- `Dockerfile.test` builds a `python:3.12-slim` container that installs the Claude Code CLI, installs the SDK with dev extras, verifies the CLI, and trusts the workspace before running tests (`Dockerfile.test:4`, `Dockerfile.test:30`, `Dockerfile.test:40`, `Dockerfile.test:52`).
- `RELEASING.md` defines automatic (CLI-bump) and manual (Actions UI) releases that both call reusable `build-and-publish.yml` to build 5 platform wheels, publish to PyPI, bump versions, generate a changelog, and tag (`RELEASING.md:3`, `RELEASING.md:5`).

## The system in five moves
1. A thin Python wrapper fronts the bundled Claude Code CLI, exposing one-shot `query()` and stateful `ClaudeSDKClient` with typed messages, options, and errors.
2. In-repo `.claude/` scaffolding plus `examples/` patterns show how callers compose agents, hooks, permissions, MCP tools, plugins, and session options.
3. The `src/` runtime spawns the CLI subprocess, routes the streaming control protocol, bridges in-process SDK MCP servers, and persists sessions via stores, materialized resume, and transcript mirroring.
4. Live `e2e-tests/` prove the runtime against the real API/CLI while mocked, backend-parametrized `tests/` pin the lifecycle, parsing, transport cleanup, stores, adapters, and scripts.
5. `scripts/` pinning, CLI download/bundling, and wheel building feed a hardened `.github/` CI plane — OIDC auth, egress firewall, hardening checks, and test/build/publish workflows — governed by root-level contributor, packaging, container, and release files.
