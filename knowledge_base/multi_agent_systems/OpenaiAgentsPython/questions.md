---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: openai/openai-agents-python

### Q1. What is the OpenAI Agents SDK in one sentence, and what are its four run modes plus setup requirements?

> [!tip]- Answer
> The OpenAI Agents SDK is a lightweight, provider-agnostic Python framework for building multi-agent workflows over text, sandbox, realtime, and voice run modes. The four run modes are text `Agent` run with `Runner.run_sync`, `SandboxAgent` with a manifest and sandbox client, `RealtimeAgent` over WebSocket via `RealtimeRunner`, and `VoicePipeline` with `SingleAgentVoiceWorkflow` and `AudioInput`. Setup requires Python 3.10 or newer, `pip install openai-agents` (or `uv add openai-agents`), optional `voice`/`redis`/`docker` extras, and `OPENAI_API_KEY`. See [[wiki/01-overview|Overview]].

### Q2. What is the `.agents/` tree, and what rule governs the `references/` contracts during issue and PR review?

> [!tip]- Answer
> The `.agents/` tree is the repo's maintainer-assistant scaffolding: long-lived SDK implementation contracts under `.agents/references/` plus explicitly-invoked workflow skills under `.agents/skills/`. The `references/README.md` declares `docs/` the user-facing behavioral contract and the references the implementation constraints behind it. During review the references are read-only background for spotting invariants and regression risks, with every claim verified against the issue/PR, current code, tests, docs, and runtime evidence. See [[wiki/02-agents|.agents]].

### Q3. What do the runner-lifecycle, conversation-ownership, and `RunState` contracts pin down?

> [!tip]- Answer
> The runner-lifecycle contract defines one turn as one logical model invocation with a four-state `SingleStepResult.next_step` machine, guardrail ordering, and streaming/non-streaming parity with explicit cleanup and cancellation rules. Conversation ownership forces exactly one state owner per turn with delta-only server payloads and rejects mixing a session with server-side continuation settings. `RunState` is the durable pause/resume boundary with versioned JSON, stable agent/tool/call-ID identity, and conservative context serialization that never persists secrets by default. See [[wiki/02-agents|.agents]].

### Q4. How does `.github/` govern ownership, issue/PR intake, releases, and dependencies?

> [!tip]- Answer
> Default code ownership is `* @seratch @rm-openai @openai/sdks-team`, and four issue templates (bug report, feature request, custom model provider, question) route intake with docs pre-read requirements. The PR template requires Summary, Test plan, Issue number, new tests, the code-change-verification script, and `/review` when using Codex. Release Please owns the release PR, version, changelog, tag, and GitHub Release, gated by an exact-SHA local-Codex approval before OIDC PyPI publish, while Dependabot pins weekly `uv`/`pip` and monthly `github-actions` updates with a 7-day cooldown. See [[wiki/03-github|.github]].

### Q5. What are the SDK's three documented primitives, the three `Runner` entry points, and the five tool categories?

> [!tip]- Answer
> The docs frame the SDK around Agents, Agents-as-tools/Handoffs, and Guardrails, plus built-in tracing. The three `Runner` entry points are `run`, `run_sync`, and `run_streamed`, with the agent loop ending in final output, handoff, tool calls, or `MaxTurnsExceeded`. The five tool categories are hosted OpenAI tools, local/runtime execution tools, `FunctionTool`, agents-as-tools, and the experimental Codex tool. See [[wiki/04-docs|docs]].

### Q6. How do guardrails, human-in-the-loop approvals, and sessions behave per the docs?

> [!tip]- Answer
> Input guardrails scope to the first agent, output guardrails to the final agent, and tool guardrails to every guarded function-tool call, with parallel versus blocking execution modes. Approvals are declared with `@tool(needs_approval=True)` or a per-call predicate, pausing with a `ToolApprovalItem` in `RunResult.interruptions` and resuming via `to_state()` plus `approve`/`reject` and `Runner.run(agent, state)`. `SQLiteSession("conversation_123")` is the default memory path, and a session cannot be combined with `conversation_id`, `previous_response_id`, or `auto_previous_response_id` in one run. See [[wiki/04-docs|docs]].

### Q7. How are the 297 `examples/` files executed, and what keeps them deterministic in auto mode?

> [!tip]- Answer
> Execution is owned by the repository runner and Make targets: `make examples-run` runs the full auto-mode workflow with `EXAMPLES_ARGS` passthrough, background/status/stop/logs/tail targets, per-example plus main logs under `.tmp/examples-start-logs/`, and `--filter` for focused re-runs. Defaults preserve auto input and approvals, include interactive examples, and exclude server, audio, and external examples unless selected via `EXAMPLES_INCLUDE_*` overrides. Determinism comes from `examples/auto_mode.py` helpers (`is_auto_mode`, `input_with_fallback`, `confirm_with_fallback`) so examples run without prompts. See [[wiki/05-examples|Examples]].

### Q8. How do `integration_tests` isolate the packaged artifact, split profiles, and gate live runs?

> [!tip]- Answer
> Integration tests run only against the exact wheel/sdist from `uv build` installed into clean virtual environments, verifying it resolves from `site-packages` and never from the working tree. Profiles split into local-only (`packaging`, `security`, `containers`, `mcp-v1`, `extras`) which strip an inherited key, and live (`core`, `providers`, `realtime`, `voice`, `hosted`, `full`) requiring `OPENAI_API_KEY_SOURCE=service-account`. Execution goes only through `make integration-tests-*` targets, with a `conftest.py` harness gating live markers, external-provider parametrization, and strict skip-or-fail behavior plus 75-second timeouts and per-profile JUnit reports. See [[wiki/06-integration-tests|integration_tests]].

### Q9. What lives in `src/agents/`, and how do `Runner`, tools, and models fit together?

> [!tip]- Answer
> `src` holds the entire `agents` SDK runtime: agent definition, the `Runner` turn loop, tools, models, sessions, guardrails, handoffs, MCP, realtime, voice, tracing, and sandbox execution. `Runner` in `run.py` drives runs with options in `run_config.py`, state in `run_state.py`, results in `result.py`, and turn orchestration under `run_internal/`. Tools are defined in `tool.py` with schemas from `function_schema.py` and identity keys in `_tool_identity.py`, while model access goes through the `Model`/`ModelProvider` ABC implemented by `OpenAIResponsesModel`, `OpenAIChatCompletionsModel`, and provider classes with retry policy in `retry.py`. See [[wiki/07-src|src]].

### Q10. How does `src/` handle conversation persistence, safety, and the realtime/voice/sandbox subsystems?

> [!tip]- Answer
> Conversation persistence is the `Session`/`SessionABC` hierarchy with `SQLiteSession`, `OpenAIConversationsSession`, compaction sessions, and `SessionSettings` limits, plus hosted Redis/MongoDB/SQLAlchemy/Dapr backends under `extensions/memory/`. Safety and control flow use input/output and tool guardrails, typed `Handoff` objects, and `AgentHooks`/`RunHooks` lifecycle callbacks. Beyond text runs, `src` ships realtime voice agents, the STT-to-workflow-to-TTS voice pipeline, and code-execution sandboxes, all observed via the tracing API. See [[wiki/07-src|src]].

### Q11. How do `tests/` prove SDK behavior while staying hermetic?

> [!tip]- Answer
> The `tests/` tree is the unit and scenario suite covering runner, session, model-adapter, realtime, voice, sandbox, MCP, and tracing behavior with scripted doubles and hermetic fixtures. `make tests` runs a shard-safe xdist suite with up to nine workers followed by `serial`-marked tests, while `conftest.py` monkeypatches real model clients to fail, installs a testing trace provider, pins `OPENAI_API_KEY=test_key`, and strips host-proxy variables. Provider-neutral workflow tests must prefer `ScriptedModel`, `ScriptedRealtimeModel`, voice testing utilities, and `scripted_sandbox_session()`, keeping custom doubles only for wire, malformed-stream, suspension, or cancellation boundaries. See [[wiki/08-tests|tests]].

### Q12. Which root-level files pin line endings, ignores, formatting, docs, types, and release state?

> [!tip]- Answer
> `.gitattributes` forces LF checkouts via `* text=auto eol=lf`, and `.gitignore` (166 lines) excludes build output, virtualenvs, caches, and example runtime state. `.prettierrc` sets `tabWidth: 4` with a `*.yml` override of 2, while `.release-please-manifest.json` pins the current release to `0.23.1`. `AGENTS.md`/`CLAUDE.md` hold the contributor guide, `mkdocs.yml` defines the Material docs site with `en`/`ja`/`ko` nav trees, and `pyrightconfig.json`, `release-please-config.json`, `PLANS.md`, and `SECURITY.md` cover type checking, release automation, ExecPlan rules, and private vulnerability reporting. See [[wiki/09-top-level-files|Top-level-files]].

### Q13. Evaluation: A team building multi-agent Python workflows asks whether to adopt openai-agents-python — what should you recommend and what must they verify first?

> [!tip]- Answer
> Recommend a scoped pilot rather than a blind rollout: adopt it when they need the documented primitives (agents, handoffs, guardrails, sessions, tracing) across text, sandbox, realtime, and voice modes with the SDK owning turns, tool dispatch, and state. First verify their Python floor (3.10+), provider mix (Responses/Chat Completions versus non-OpenAI adapters), session-versus-server continuation ownership, approval and guardrail coverage, and that their release and test expectations match the repo's contract-frozen, scripted-double plus packaged-artifact verification story. See [[wiki/01-overview|Overview]].
