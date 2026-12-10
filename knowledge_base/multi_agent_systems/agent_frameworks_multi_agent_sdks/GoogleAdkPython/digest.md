> [[index|Wiki]] | [[summary|Summary]]

# google/adk-python — Digest

## 1. [[wiki/01-overview|Overview]]
**In one sentence:** Agent Development Kit (ADK) 2.0 is an open-source, code-first Python framework for building, evaluating, and deploying sophisticated AI agents with flexibility and control.
## Key points
- ADK is a flexible and modular framework applying software development principles to agent creation, designed to simplify building, deploying, and orchestrating workflows from simple tasks to complex systems (README.md:38-42).
- ADK is optimized for Gemini but is model-agnostic, deployment-agnostic, and compatible with other frameworks (README.md:41-42).
- The two main building classes are `Agent` (instructions, tools, behavior) and `Workflow` (graph-based orchestration of agents and tasks) (README.md:125-127).
- The Workflow Runtime is a graph-based execution engine supporting routing, fan-out/fan-in, loops, retry, state management, dynamic nodes, human-in-the-loop, and nested workflows (README.md:48-51).
- The Task API provides structured agent-to-agent delegation with multi-turn task mode, single-turn controlled output, mixed delegation patterns, human-in-the-loop, and task agents as workflow nodes (README.md:53-55).
- Installation is `pip install google-adk` requiring Python 3.11+, with optional `pip install "google-adk[extensions]"` and per-version constraints files, on a roughly bi-weekly release cadence (README.md:79-107).
- Local execution uses `adk run`, `adk web`, and `adk eval`, while deployment uses `adk deploy docker` and `adk deploy cloud_run` with `--with_ui` and `--env` flags (README.md:168-225).

## 2. [[wiki/02-src|Src]]
**In one sentence:** `src/google/adk` is the whole ADK framework package — agents, the `Runner` runtime, sessions/state, tools, events, models, memory, workflow, A2A bridge, CLI, and integrations — re-exported through lazy package `__init__` files.
## Key points
- The top-level package lazily re-exports exactly five names (`Agent`, `Context`, `Event`, `Runner`, `Workflow`) via a `_LAZY_MEMBERS` map and `_lazy.accessors`, so heavy submodules import on first attribute access (src/google/adk/__init__.py:30-40).
- The `agents` subpackage lazily exposes `Agent`/`LlmAgent`, `BaseAgent`, `SequentialAgent`, `ParallelAgent`, `LoopAgent`, `ManagedAgent`, `InvocationContext`, `RunConfig`, and per-type `*Config` classes (src/google/adk/agents/__init__.py:43-83).
- The runtime lives in `runners.py`, which wires together `BaseAgent`, `InvocationContext`, `RunConfig`, `BaseSessionService`, `BaseArtifactService`, `BaseMemoryService`, `BaseCredentialService`, `PluginManager`, and `Event`/`EventActions` (src/google/adk/runners.py:40-64).
- `Session` is a Pydantic model with `id`, `app_name`, `user_id`, `state`, `events`, `last_update_time`, plus a private `_storage_update_marker` used for stale-session detection (src/google/adk/sessions/session.py:30-76).
- `State` scopes keys with the exact prefixes `app:`, `user:`, `temp:`, and any key containing `:` bypasses schema validation (src/google/adk/sessions/state.py:76-79).
- `ToolContext` is a plain alias of agents `Context` (`ToolContext = Context`), with `AuthCredential`/`AuthHandler`/`AuthConfig` available only through lazy `__getattr__` re-exports (src/google/adk/tools/tool_context.py:28-41).
- The A2A bridge isolates the a2a-sdk 0.3.x vs 1.x divergence in `a2a/_compat.py` behind an `IS_A2A_V1` import-time flag and version-agnostic `make_*`/`is_*` part helpers, and prefixes ADK metadata keys with `adk_` (src/google/adk/a2a/converters/utils.py:21).
- The workflow engine persists node status as integers (`INACTIVE = 0` … `CANCELLED = 6`) where existing numbers must never be reused, and triggers carry exactly `input`, `use_sub_branch`, `branch` (src/google/adk/workflow/_node_status.py:31-49; src/google/adk/workflow/_trigger.py:32-44).

## 3. [[wiki/03-agents|.agents]]
**In one sentence:** The `.agents` directory is a set of 11 agent-skills (builder, architecture, debug, git, review, sample-creator, setup, style, unit-design, unit-guide, verify-snippets) that document how to build, run, test, review, and contribute ADK Python agents and workflows.
## Key points
- The `.agents` component contains 62 source files, all under `.agents/skills/` (chunk header at `02-agents.md:5`).
- `adk-agent-builder` builds LLM agents with tools, graph `Workflow`s of function and agent nodes, conditional routing, fan-out/join, schema-validated delegation, human-in-the-loop pauses, and pytest coverage (`.agents/skills/adk-agent-builder/SKILL.md:10-22`).
- `adk-architecture` explains the runtime as a graph of nodes where `BaseNode` is the unit of execution and `Workflow` schedules nodes along edges (`.agents/skills/adk-architecture/SKILL.md:27-29`).
- `adk-debug` diagnoses misbehaving agents via `adk run --jsonl`, `adk web` session/trace/debug endpoints, sessions, events, tool calls, and the exact LLM request (`.agents/skills/adk-debug/SKILL.md:3-13`).
- `adk-git` writes Conventional Commits (`<type>(<scope>): <description>`) and PR descriptions with linked-issue and testing-plan sections (`.agents/skills/adk-git/SKILL.md:24-26`).
- `adk-review` reviews the working-tree diff against seven dimensions and emits a prioritized findings report, fixing only when asked (`.agents/skills/adk-review/SKILL.md:7-13`).
- `adk-setup` bootstraps a `uv` virtualenv with `uv sync --all-extras`, pre-commit hooks, and `pytest tests/unittests -n auto` as the success criterion (`.agents/skills/adk-setup/SKILL.md:8-12`).
- `adk-style`, `adk-unit-design`, `adk-unit-guide`, and `adk-verify-snippets` own conventions, as-built design docs at `docs/design/{topic}/{unit}/index.md`, usage guides at `docs/guides/{topic}/{unit}/index.md`, and Markdown snippet verification via `verify_md.py` + `run.py` (`.agents/skills/adk-style/SKILL.md:3-10`, `.agents/skills/adk-unit-design/SKILL.md:3-11`, `.agents/skills/adk-unit-guide/SKILL.md:3-12`, `.agents/skills/adk-verify-snippets/SKILL.md:3-11`).

## 4. [[wiki/04-docs|Docs]]
**In one sentence:** The `docs` component is the set of developer guides that document every major ADK Python surface — agents, A2A serving, runners, sessions, tools, workflows, evaluation, and integrations — with introductions, configuration tables, and code examples.
## Key points
- The guides index declares itself as "specific developer guides for the ADK Python implementation" pointing to official documentation at adk.dev, and catalogs guides for A2A, agents, apps, artifacts, auth, CLI, code executors, environment, errors, evaluation, events, features, flows, integrations, live, memory, models, optimization, planners, plugins, runners, sessions, skills, telemetry, tools, utils, and workflows (06-docs.md:9-11, 06-docs.md:13-152).
- A2A serving is covered by four guides: `A2aRemoteAgentConfig` controls the outbound call a `RemoteA2aAgent` makes (`config=` argument holding interceptors and converters) (06-docs.md:157-166), `A2aAgentExecutor` sits between the A2A server and an ADK `Runner` translating events into task updates (06-docs.md:434-438), `AgentCardBuilder` derives the servable agent card from an agent or `Workflow` (06-docs.md:685-688), and `to_a2a` returns a Starlette application speaking the A2A protocol over HTTP (06-docs.md:947-951).
- `BaseAgent` is documented as "the abstract base class for all agent implementations in ADK" defining the turn-based execution contract, with subclasses implementing async-generator `_run_async_impl(ctx)` yielding `Event` instances (06-docs.md:1209, 06-docs.md:1219).
- `Context` is documented as the unified runtime facade (aliased as both `CallbackContext` and `ToolContext`) exposing delta-aware `state`, `EventActions` accumulator, artifact/memory/credential routing, and workflow primitives `run_node`, `output`, and `route` (06-docs.md:1666, 06-docs.md:1674-1676, 06-docs.md:1841-1845).
- `InvocationContext` is documented as the per-turn service container created by `Runner.run_async`, holding `session_service`, `artifact_service`, `memory_service`, `credential_service`, `plugin_manager`, the active `Session`, `user_content`, `invocation_id`, `branch`, and the `end_invocation` flag (06-docs.md:1911, 06-docs.md:2024-2031, 06-docs.md:2056-2077).
- Session state scoping is documented through key prefixes — unprefixed (session), `user:` (cross-session per user), `app:` (global), `temp:` (discarded after the turn) — with `State` validating unprefixed writes against an optional Pydantic `state_schema` and raising `StateSchemaError` (06-docs.md:1780-1787, 06-docs.md:1851-1853).
- Unstable behavior is gated behind named feature flags toggled with `ADK_ENABLE_<NAME>` / `ADK_DISABLE_<NAME>` environment variables, where only `1` and `true` count as enabling (06-docs.md:7044-7050, 06-docs.md:7225).
- `google.adk.errors` is documented as holding "the seven exception types ADK raises on its own behalf" from four parts of the framework (06-docs.md:4974-4975, 06-docs.md:5006).

## 5. [[wiki/05-tests|Tests]]
**In one sentence:** The `tests` component is the repo's verification harness — a contents microbenchmark, live-backend integration suites with fixture agents and eval datasets, Cloud Run trigger E2E, and per-module unit tests with shared helpers.
## Key points
- The microbenchmark times `contents._get_contents` over a 500-event history with sizeable function-call payloads and is run via `uv run python tests/benchmarks/benchmark_contents.py` (09-tests.md:41-54, 09-tests.md:105-113).
- The integration `conftest.py` loads `tests/integration/.env`, warns on missing `GOOGLE_API_KEY` / `GOOGLE_CLOUD_PROJECT` / `GOOGLE_CLOUD_LOCATION`, and provides `agent_runner` (from an `Agent` or fixture `agent_name`) plus an autouse `llm_backend` fixture toggling `GOOGLE_GENAI_USE_ENTERPRISE` (09-tests.md:188-248).
- Backend selection is driven by `TEST_BACKEND` (`GOOGLE_AI_ONLY` | `VERTEX_ONLY` | `BOTH`, default `BOTH`), auto-parametrizing `llm_backend` unless the test marks it explicitly (09-tests.md:250-276).
- `TestRunner` wraps `Runner` with `InMemoryArtifactService`/`InMemorySessionService` under `app_name = "test_app"` / `user_id = "test_user"`, with `run(prompt)`, `new_session`, `get_events`, and `from_agent_name` importing `tests.integration.fixture.{agent_name}` and using its `root_agent` (09-tests.md:9261-9324).
- Assert helpers check agent output text and delegation: `assert_agent_says`, `assert_agent_says_in_order`, `assert_current_agent_is`, and `assert_agent_transfer_path` which scans events for `transfer_to_agent` calls and their `args['agent_name']` (09-tests.md:9177-9227).
- Unit tests mirror source areas (`agents`, `flows/llm_flows`, `tools`, `sessions`, `telemetry`, `workflow`, `models`, `evaluation`, `integrations`, `cli`, `a2a`, `live`, `memory`, `artifacts`, `auth`, ...), run under a `conftest.py` that injects fake `GOOGLE_API_KEY`/`GOOGLE_CLOUD_PROJECT`/`GOOGLE_CLOUD_LOCATION` env plus `ADK_ALLOW_WIP_FEATURES=true` across `GOOGLE_AI`/`VERTEX` setups (09-tests.md:50977-51051).
- Shared unit-test helpers in `testing_utils.py` (`create_test_agent`, `UserContent`/`ModelContent`, `create_invocation_context`, `simplify_events`) and the `_invariants.py` event-stream invariant-checker plugin underpin the unit suites (09-tests.md:158613-158700).

## 6. [[wiki/06-github|.github]]
**In one sentence:** The `.github` component defines all GitHub-side automation for google/adk-python — issue/PR templates, license-lint config, release-please versioning state, Node helper scripts, and scheduled/event-driven CI and release workflows.
## Key points
- Issue intake is standardized by two templates: `bug_report.md` requires Describe the Bug, Steps to Reproduce, Expected/Observed Behavior, Environment Details (`ADK Library Version`, Desktop OS, Python Version) and Model Information (`LiteLLM`, model name), while `feature_request.md` requires problem statement, desired solution, impact, and willingness to contribute (`.github/ISSUE_TEMPLATE/bug_report.md:11-41`, `.github/ISSUE_TEMPLATE/feature_request.md:21-38`).
- Pull requests must follow `pull_request_template.md`, which requires a linked issue (`Closes:`/`Related:`) or Problem/Solution description, a Testing Plan with unit-test and manual E2E checklists, and a self-review checklist including CONTRIBUTING.md, comments, tests, and downstream merges (`.github/pull_request_template.md:1-48`).
- Versioning state is split across two tracks: `release-please-config.json` + `.release-please-manifest.json` (`".": "2.11.0"`) for main/stable and `release-please-config-v1.json` + `.release-please-manifest-v1.json` (`".": "2.0.0-alpha.1"`) for v1 pre-releases, both with `release-type: python`, `package-name: google-adk`, `include-component-in-tag: false`, `skip-github-release: true` (`.github/release-please-config.json:3-9`, `.github/release-please-config-v1.json:3-12`, `.github/.release-please-manifest.json:1-3`, `.github/.release-please-manifest-v1.json:1-3`).
- License linting is configured by `header-checker-lint.yml`, which allows holders `Google LLC`, licenses `Apache-2.0`/`MIT`/`BSD-3`, checks extensions `ts, js, java, py, yaml, yml`, and ignores `src/google/adk/cli/browser/**` (`.github/header-checker-lint.yml:14-29`).
- `scripts/constant.js` centralizes automation constants (`GLOBALS.LABELS` with 16 labels such as `bug`, `core`, `tools`, `agent engine`; `GLOBALS.STATE.CLOSED`; `MODULE.CSAT` with `YES`/`NO`, Google Forms `BASE_URL`, `SATISFACTION_PARAM`, `ISSUEID_PARAM`, `MSG`), and `scripts/csat.js` posts the CSAT survey comment only on `completed` closures with a matching label, skipping `stale` and bot closures and skipping when the survey was already posted (`.github/scripts/constant.js:1-36`, `.github/scripts/csat.js:27-96`).
- `workflows/continuous-integration.yml` runs on `push`/`pull_request` to `main, v1, release/**` for `**.py`/`pyproject.toml`/tests changes with jobs `lint` (pre-commit), `type-check` (mypy baseline-vs-PR diff on Python 3.11–3.13), `unit-test` (pytest on 3.11–3.14) plus dual-version re-runs `unit-test-a2a-v0-3` and `unit-test-mcp-v2`; `workflows/block-merge.yml` fails every PR to `main` so maintainers land via Copybara, and `workflows/copybara-pr-handler.yml` closes imported PRs with a `merged` label on push to `main` (`.github/workflows/continuous-integration.yml:1-70`, `.github/workflows/block-merge.yml:1-21`, `.github/workflows/copybara-pr-handler.yml:1-20`).
- Community and release operations are agent-driven workflows gated on `github.repository == 'google/adk-python'`: `pr-triage.yml` (`pull_request_target: opened, reopened, ready_for_review`), `discussion_answering.yml` (Q&A discussions / `@adk-bot` mentions), `issue-maintenance.yml` (daily `0 6 * * *` spam sweep + stale audit), `csat.yml` (closed issues), `analyze-releases-for-adk-docs-updates.yml` (on release published), `upload-adk-docs-to-vertex-ai-search.yml` (daily `00 16 * * *`), and the five-stage release chain `release-cut.yml` → `release-artifact-check.yml` → `release-cherry-pick.yml` → `release-finalize.yml` → `release-publish.yml` plus `release-update-adk-web.yaml` (`.github/workflows/pr-triage.yml:1-14`, `.github/workflows/issue-maintenance.yml:12-28`, `.github/workflows/release-cut.yml:1-24`, `.github/workflows/release-publish.yml:1-18`).

## 7. [[wiki/07-contributing|Contributing]]
**In one sentence:** The `contributing/` area is the contributor-facing resource and minimal test-sample library that documents ADK's philosophy/architecture and provides runnable per-feature agent samples distinct from end-user recipes.
## Key points
- `contributing/` hosts contributor resources and minimal simplistic samples that each test one or a few scenarios, explicitly distinct from the more complex e2e customer samples in `google/adk-recipes` (contributing/README.md:11-17).
- The architecture guide defines Code-First, Modularity & Composition, and Deployment-Agnostic design, with `Agent`, `Tool`, `Runner`, `Session`, `Memory`, and Artifact Service as the core vocabulary (contributing/adk_project_overview_and_architecture.md:36-54).
- Every sample agent must follow the canonical layout where `agent.py` assigns `root_agent = Agent(...)` and each agent directory's `__init__.py` contains `from . import agent` for discoverability (contributing/adk_project_overview_and_architecture.md:66-75).
- Local `adk web` supports recursive discovery and dot-namespaced nested agents (e.g. `agent_samples.empty_agent`), while production `adk api_server` supports only flat single-level agent directories (contributing/adk_project_overview_and_architecture.md:79-83).
- Production serving uses `get_fast_api_app` from `google.adk.cli.fast_api` with standard routes `/list-apps` and `/run_sse` in camelCase, plus custom routes, and default-app resolution via `ADK_DEFAULT_APP_NAME` or single-agent mode with ASGI path-rewriting (contributing/adk_project_overview_and_architecture.md:103-126).
- Testing is a three-layer pyramid — unit tests for Tool functions (`tests/test_tools.py`), integration tests with mocked LLMs (`tests/test_agent.py`), and evaluation tests with JSON cases scored by `tool_trajectory_avg_score` and `response_match_score` via `adk web`, `pytest`, or `adk eval` (contributing/adk_project_overview_and_architecture.md:136-158).
- A2A samples run a local `adk web contributing/samples/a2a` client plus a remote `adk api_server --a2a --port 8001 <remote_a2a/...>` server, with the deployed RPC endpoint pinned in each `agent.json` `url` field that must be updated on redeploy (contributing/samples/a2a/a2a_basic/README.md:693-705, contributing/samples/a2a/a2a_basic/remote_a2a/check_prime_agent/agent.json:23-25).
- The `adk_team` samples are self-hosted repo-automation agents (answering, docs-updater, release-analyzer, PR triage, stale, issue monitoring) driven by `VertexAiSearchTool`, GitHub GraphQL, and `INTERACTIVE=1/0` gating for approval behavior (contributing/samples/adk_team/adk_answering_agent/agent.py:31-39, contributing/samples/adk_team/adk_answering_agent/settings.py:36-48).

## 8. [[wiki/08-scripts|Scripts]]
**In one sentence:** The `scripts/` directory holds offline dev, CI, and release helpers that lint docs and source conventions, manage constraints and changelogs, migrate the sessions DB, and gate release wheels.
## Key points
- `scripts/check_docs.py` runs two offline checks over `docs/` and `contributing/`: relative link/fragment validity (ATX headings only, network links skipped) and guides-index coverage, exiting `0`/`1`/`2` (scripts/check_docs.py:24, scripts/check_docs.py:53).
- `scripts/check_new_py_files.py` enforces private-by-default (`_`-prefixed basename) and a `docs/guides/` unit guide for new files under `src/google/adk/`, with four file-discovery modes and exits `0`/`1`/`2`/`3` (scripts/check_new_py_files.py:16, scripts/check_new_py_files.py:34).
- `scripts/compliance_checks.py` runs as a pre-commit hook and in CI to enforce logger naming, `from __future__ import annotations`, cli-import isolation, internal-shortlink, mTLS endpoint, and FastAPI route-decorator-order rules (scripts/compliance_checks.py:15, scripts/compliance_checks.py:189).
- `scripts/curate_changelog.py` curates only the newest `CHANGELOG.md` section with deterministic cleanup, an optional Gemini-drafted `### Highlights` block, and a `<details>` fold for large releases, rewriting only on change (scripts/curate_changelog.py:15, scripts/curate_changelog.py:60).
- `scripts/db_migration.sh` upgrades a prior-version sessions DB via `alembic init`, `stamp head`, autogenerated revision, and `upgrade head` against a caller-supplied SQLAlchemy URL and model path (scripts/db_migration.sh:19, scripts/db_migration.sh:108).
- `scripts/verify_release_artifact.py` plus `scripts/release_import_allowlist.txt` gate the wheel by diffing baseline-vs-candidate import sweeps (only `regressed` blocks), while `scripts/update_constraints.sh` refreshes `constraints-*.txt` and `scripts/generate_agent_config_schema.py` emits `AgentConfig.json` (scripts/verify_release_artifact.py:15, scripts/update_constraints.sh:16, scripts/generate_agent_config_schema.py:1).

## 9. [[wiki/09-top-level-files|Top-level-files]]
**In one sentence:** The repository root's packaging, lint, test, and documentation-pointer files define how ADK is built, pinned, checked, and documented.
## Key points
- `AGENTS.md` declares ADK is "an open-source, code-first Python toolkit for building, evaluating, and deploying sophisticated AI agents" with Agent, Runner, Tool, Session, Memory, Workflow, BaseNode, and Context as key components (AGENTS.md:3-15).
- `.pre-commit-config.yaml` excludes generated paths via `exclude: ^(src/google/adk/cli/browser/|src/google/adk/v1/|v1_tests/)` and wires ruff, isort, pyink, addlicense, custom scripts, and codespell hooks (`.pre-commit-config.yaml`:15-102).
- `.gitignore` ignores Python artifacts (`__pycache__/`, `*.py[cod]`), virtualenvs (`venv/`, `.venv`, `env/`), IDE files, test caches, packaging output, `uv.lock`, and AI-tool configs (`.adk/`, `.claude/`, `.cursor/`) (`.gitignore`:1-124).
- `constraints-3.11.txt`, `constraints-3.12.txt`, `constraints-3.13.txt`, and `constraints-3.14.txt` are per-Python-version pins autogenerated by `uv pip compile pyproject.toml --all-extras --python-version <ver> --no-emit-package google-adk --exclude-newer 2026-10-02` (constraints-3.11.txt:1-3).
- `llms.txt` and `llms-full.txt` are identical 12-line stubs stating machine-readable docs are no longer hosted statically and pointing at `https://adk.dev/llms.txt` and `https://adk.dev/llms-full.txt` (llms.txt:1-12).
- `pylintrc` enforces the Google Python style guide with `jobs=4`, `persistent=no`, `max-line-length=80`, `indent-string='  '`, and a long `disable=R,...` list (pylintrc:1-401).
- `tox.ini` defines `envlist = py311, py312, py313, py314` with `skipsdist = True`, `runner = uv-venv-lock-runner`, `extras = test`, and `commands = pytest tests/unittests` (tox.ini:1-10).

## 10. [[wiki/10-gemini|.gemini]]
**In one sentence:** The `.gemini` component configures the Gemini assistant integration to use `AGENTS.md` as its context file.
## Key points
- The `.gemini` component consists of exactly 1 source file (`.gemini/settings.json:1`).
- The sole file in the component is `.gemini/settings.json`, recorded as 4 lines long (`.gemini/settings.json:1`).
- The file contains a single JSON object with one key, `contextFileName` (`.gemini/settings.json:2`).
- The `contextFileName` key is set to the exact string value `"AGENTS.md"` (`.gemini/settings.json:2`).
- The component contains no other settings, modules, or files beyond this single key-value pair (`.gemini/settings.json:1-4`).
- No truncated files were noted for this component, so no contents were omitted or guessed (`.gemini/settings.json:1-4`).

## The system in five moves
1. Start from the code-first Agent plus graph Workflow promise that runs locally via adk run/web/eval and deploys via adk deploy (overview) and is packaged as a lazily re-exported framework with Runner, sessions/state, tools, events, and workflow primitives (src).
2. Build with the skill-documented construction rules for LLM agents, function/agent nodes, routing, fan-out/join, delegation modes, human-in-the-loop, and testing, grounded in the BaseNode/Workflow/Runner/Event architecture (agents).
3. Consult the per-surface developer guides for agents, context/invocation, A2A serving, sessions/state scoping, tools, evaluation, and integrations to configure behavior correctly (docs).
4. Prove changes with the three-layer harness of unit tests, live-backend integration suites with fixture agents and eval datasets, and minimal runnable samples per feature (tests, contributing).
5. Ship through offline convention gates, versioned constraints, and GitHub automation spanning CI type-checks/unit tests, release-please versioning, artifact checks, and agent-assisted triage and releases (scripts, top-level-files, github, gemini).
