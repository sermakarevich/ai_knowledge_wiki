---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: anthropics/claude-agent-sdk-python

### Q1. What is the Claude Agent SDK for Python, and how do you install and point it at a CLI?

> [!tip]- Answer
> The Claude Agent SDK for Python is a Python wrapper around the Claude Code CLI that exposes one-shot `query()` calls and interactive `ClaudeSDKClient` sessions with typed messages, tools, and hooks. Installation is `pip install claude-agent-sdk` on Python 3.10+, with the Claude Code CLI bundled by default and an optional separate install or `ClaudeAgentOptions(cli_path=...)` override. See [[wiki/01-overview|Overview]].

### Q2. How do `query()` and `ClaudeSDKClient` differ, and how do custom tools and hooks work?

> [!tip]- Answer
> `query()` is a one-shot async function returning an `AsyncIterator` of response messages, while `ClaudeSDKClient` supports stateful bidirectional conversations with `connect()`, `query()`, and `receive_messages()`. Custom tools are in-process SDK MCP servers built with `@tool` and `create_sdk_mcp_server` with no subprocess overhead, and hooks are Python functions invoked by the Claude Code application at agent-loop points for deterministic processing. Types live in `types.py` and errors in `_errors.py`. See [[wiki/01-overview|Overview]].

### Q3. What does the `.claude/` directory configure, and what do its commands, settings, and verify skill enforce?

> [!tip]- Answer
> The `.claude/` directory provides in-repo agent scaffolding: a `test-agent` limited to the `Read` tool, three slash commands for commit, changelog, and issue labeling, plus permission and hook settings. The commit, changelog, and label-issue commands restrict `allowed-tools` to narrow git, edit, or label-script invocations with single-purpose task bodies. `settings.json` allows four lint/test Bash commands and runs ruff check plus format on every `Edit|Write|MultiEdit`, while the `verify` skill drives the CLI download, wheel build, and version scripts without network access. See [[wiki/02-claude|.claude]].

### Q4. How does `.github/` authenticate Claude API calls and enforce network and workflow hardening?

> [!tip]- Answer
> The `setup-claude-auth` composite action mints a GitHub OIDC token for audience `https://api.anthropic.com`, writes it to `$RUNNER_TEMP/claude-identity-token` with mode `0o600`, and spawns a detached refresher that rewrites it every four minutes. `egress-firewall.yaml` runs in `mode: enforce` with full-hostname allow-listing for Anthropic, GitHub, npm/PyPI, Ubuntu/Debian, and Docker Hub hosts. `check_workflow_hardening.py` fails Claude-calling jobs missing the firewall runner, bans `--dangerously-skip-permissions`, and requires `--permission-mode auto` on a recent model. See [[wiki/03-github|.github]].

### Q5. What do the `test.yml` and `build-and-publish.yml` workflows run and publish?

> [!tip]- Answer
> `test.yml` runs unit tests on a 3-OS matrix, then gated live-model jobs for e2e, Docker e2e, and examples with `ANTHROPIC_DEFAULT_MODEL: claude-opus-5`, isolating macOS/Windows e2e behind OS firewalls. `build-and-publish.yml`, called by CLI-bump auto-release or manual publish, builds five platform wheels, pre-flights the 250 MiB per-file and 50 GiB project quotas, uploads sdist-first with `twine upload --skip-existing`, then generates the changelog credential-less before tagging the release. See [[wiki/03-github|.github]].

### Q6. What does the `e2e-tests/` harness require, and how does it control cost and scope?

> [!tip]- Answer
> The `e2e-tests/` suite runs live checks against the real Claude API/CLI and fails without a valid `ANTHROPIC_API_KEY` via a session-scoped fixture. It pins `ANTHROPIC_DEFAULT_MODEL=claude-opus-5` and the anyio backend to `asyncio` only to avoid doubling live cost and runtime. Every test carries `@pytest.mark.e2e` plus `@pytest.mark.anyio`, runs with `python -m pytest e2e-tests/ -v`, and costs roughly one to three API calls each. See [[wiki/04-e2e-tests|e2e-tests]].

### Q7. How do the `examples/` quick-start, agents, hooks, and MCP calculator patterns compose options?

> [!tip]- Answer
> `quick_start.py` shows bare `query(prompt=...)`, `ClaudeAgentOptions(system_prompt=..., max_turns=...)`, and `allowed_tools=["Read", "Write"]` baselines. `agents.py` defines inline `AgentDefinition` entries such as `code-reviewer` and `doc-writer` passed via `ClaudeAgentOptions(agents={...})`, while `hooks.py` wires `HookMatcher` callbacks returning `permissionDecision`, `additionalContext`, and `continue_`/`stopReason`. `mcp_calculator.py` builds an in-process server with `@tool("add", ...)` plus `create_sdk_mcp_server` wired as `mcp_servers={"calc": ...}` with `allowed_tools=["mcp__calc__add", ...]`. See [[wiki/05-examples|Examples]].

### Q8. What do the `session_stores/`, streaming, and single-option examples demonstrate?

> [!tip]- Answer
> `session_stores/` provides three reference `SessionStore` adapters over S3 JSONL parts, Redis lists/zsets, and Postgres `jsonb` rows, validated by `run_session_store_conformance`. The `streaming_mode*.py` variants demonstrate `ClaudeSDKClient` streaming via `query()`, `receive_response()`/`receive_messages()`, `interrupt()`, multi-turn follow-ups, and `trio.run()`. Single-option examples isolate `setting_sources`, `tools`, `system_prompt`, `max_budget_usd`, `can_use_tool`, and `stderr` callbacks. See [[wiki/05-examples|Examples]].

### Q9. How do `scripts/` pin versions, download the CLI, build wheels, and guard releases?

> [!tip]- Answer
> Shared grammar in `_cli_version_validation.py` validates versions and only accepts `latest`/`stable` dist tags when the caller allows them. Wheel builds read `__cli_version__` and refuse moving tags, while CLI downloads read `CLAUDE_CLI_VERSION` defaulting to `latest` and pass it through to the installer with three-attempt retry and backoff. `check_pypi_quota.py` guards the 50 GiB project and 250 MiB per-file limits with Slack-alert outputs, and narrow `gh.sh`/`edit-issue-labels.sh` helpers plus `pre-push` and Docker scripts fence maintenance actions. See [[wiki/06-scripts|scripts]].

### Q10. How does `src/` expose `query()`, `ClaudeSDKClient`, and in-process MCP tools?

> [!tip]- Answer
> The package entry defines `ToolAnnotations`, `SdkMcpTool`, and the `@tool` decorator for in-process SDK MCP tools advertised to Claude. One-shot `query()` takes keyword-only `prompt`, `options`, and `transport` and delegates to `InternalClient.process_query()`, while `ClaudeSDKClient` manages stateful sessions via `connect()`, `query()`, `receive_messages()`, and disconnect cleanup. `InternalClient` validates session-store options and always drives `Query` in streaming mode with an `initialize` handshake. See [[wiki/07-src|src]].

### Q11. How does `src/` run the CLI subprocess, persist sessions, and classify errors?

> [!tip]- Answer
> `SubprocessCLITransport` spawns the CLI subprocess, frames NDJSON stdout lines, validates skill names, and tracks live children for parent-exit cleanup. Session persistence spans on-disk listing, `InMemorySessionStore`, incremental summary folding, store-to-temp-dir resume materialization, disk-to-store replay, rename/tag/delete/fork mutations, and live transcript-mirror batching. The error taxonomy layers `ClaudeSDKError` into connection, not-found, process, result, JSON-decode, and message-parse errors with `subtype`, `terminal_reason`, and session payloads. See [[wiki/07-src|src]].

### Q12. How do `tests/` verify the SDK without live calls, and what do they pin down?

> [!tip]- Answer
> The `tests/` suite runs every `@pytest.mark.anyio` test under both `asyncio` and `trio` to catch backend-specific regressions. It verifies `query()`/`ClaudeSDKClient` stdin lifecycle, `initialize_timeout`, and `system_prompt_snapshot` plumbing with mocked transports, and guards subprocess cleanup so cancelled `close()` still reaps the CLI child. Coverage extends to message parsing with `<persisted-output>` preservation, `can_use_tool` shadowing, hook/MCP dispatch, session-store conformance with 13 contracts, example adapters with `fakeredis`/`moto` doubles, and packaging-script plus changelog checks. See [[wiki/08-tests|Tests]].

### Q13. Evaluation: A team adopting this SDK asks whether its contributor, container, and release files justify trusting its publish pipeline — what do you recommend?

> [!tip]- Answer
> Recommend trusting it only after reproducing the documented gates: require the `CLAUDE.md` lint, typecheck, and test commands, the `Dockerfile.test` build that installs and verifies the CLI before trusting the workspace, and the `RELEASING.md` flow where both auto and manual releases funnel through `build-and-publish.yml` for five wheels, quota checks, and changelog-plus-tag steps. Also verify that `.dockerignore`/`.gitignore` hygiene and the three GitHub Actions protections for Claude-calling jobs match the team's own supply-chain bar before depending on PyPI artifacts. See [[wiki/09-top-level-files|Top-level files]].
