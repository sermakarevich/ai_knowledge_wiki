> [[index|Wiki]] | [[summary|Summary]]
# PrefectHQ/ControlFlow — Digest

## 1. [[wiki/01-overview|Overview]]
**In one sentence:** ControlFlow is a Python framework for building agentic AI workflows by defining observable tasks, assigning specialized agents, and combining tasks into flows (01-overview.md:16, 01-overview.md:20-22).
- ControlFlow is described as "a Python framework for building agentic AI workflows" (01-overview.md:16).
- The framework's workflow model is: create discrete observable tasks, assign one or more specialized agents per task, and combine tasks into a flow (01-overview.md:20-22).
- The repo is archived: the next-generation ControlFlow engine was merged into the Marvin agentic framework (01-overview.md:8).
- The simplest workflow is one task with a default agent and automatic thread management via `cf.run("...")` (01-overview.md:27, 01-overview.md:30-34).
- ControlFlow supports structured, type-safe results, e.g. `result_type=ResearchProposal` with a Pydantic `BaseModel` (01-overview.md:50, 01-overview.md:84-91, 01-overview.md:104-108).
- ControlFlow supports interactive tasks (`interactive=True`), task dependencies (`depends_on=[user_input]`), and flow-shared context via `@cf.flow` (01-overview.md:98-108, 01-overview.md:148).
- Installation is `pip install controlflow` with OpenAI as default provider requiring `OPENAI_API_KEY`, and other providers covered by LLM configuration docs (01-overview.md:62-74).
- Native observability is via full Prefect 3.0 support, alongside ecosystem integration with existing code, tools, and the broader AI ecosystem (01-overview.md:54-55).

## 2. [[wiki/02-github|.github]]
**In one sentence:** The `.github` component provides issue templates, label automation, release-notes configuration, and CI workflows for testing, analysis, security scanning, and PyPI publishing.
- Provides a `🐛 Bug Report` issue form that applies `labels: [bug, pending]` and requires `description` and `version` textareas, including a `controlflow version` diagnostic step (`.github/ISSUE_TEMPLATE/bug.yml:1`, `.github/ISSUE_TEMPLATE/bug.yml:3`, `.github/ISSUE_TEMPLATE/bug.yml:45`).
- Provides a `💡 Enhancement Request` issue form that applies `labels: [enhancement, pending]` with required `description` plus `use_case` and `example` / `Proposed Implementation` fields (`.github/ISSUE_TEMPLATE/enhancement.yml:1`, `.github/ISSUE_TEMPLATE/enhancement.yml:3`, `.github/ISSUE_TEMPLATE/enhancement.yml:87`).
- Defines the AI-labeler vocabulary (`bug`, `breaking change`, `documentation`, `feature`, `enhancement`, `question`, `example`, `good first issue`, `tests`) plus an `ignore in release notes` rule for administrative, non-behavioral changes (`.github/ai-labeler.yml:1`, `.github/ai-labeler.yml:10`).
- Maps changed paths to labels via `actions/labeler`: `docs/**` to `documentation`, `examples/**` and `docs/examples/**` to `example`, and `tests/**` to `tests` (`.github/labeler.yml:1`, `.github/labeler.yml:6`, `.github/labeler.yml:11`).
- Configures generated release notes that exclude `ignore in release notes` and group labels into `New Features 🎉`, `Fixes 🐞`, `Breaking Changes 🛫`, `Docs 📚`, and `Other Changes 🦾` (`.github/release.yml:1`, `.github/release.yml:6`, `.github/release.yml:13`).
- Runs `pytest -vv` on `push` to `main` and on `pull_request` across Python `["3.9", "3.12"]` on `ubuntu-latest`, installing with `uv pip install --system ".[tests]"` and skipping fork PRs via `github.event.pull_request.head.repo.fork` (`.github/workflows/run-tests.yml:9`, `.github/workflows/run-tests.yml:26`, `.github/workflows/run-tests.yml:45`).
- Runs pre-commit static analysis on `push` to `main` and on `pull_request` with Python `3.9` via `pre-commit/action@v3.0.1`, and scans Python with CodeQL (`build-mode: none`) on `push` to `main` and weekly via `cron: '0 0 * * 0'` (`.github/workflows/static-analysis.yml:1`, `.github/workflows/static-analysis.yml:29`, `.github/workflows/codeql.yml:13`).
- Publishes to PyPI on `release: types: [published]` (or `workflow_dispatch`) with Python `3.11`, `python -m build`, and `pypa/gh-action-pypi-publish@release/v1` under the `release` environment (`.github/workflows/publish-pypi.yml:1`, `.github/workflows/publish-pypi.yml:19`, `.github/workflows/publish-pypi.yml:29`).

## 3. [[wiki/03-docs|docs]]
**In one sentence:** The `docs/` component is the Mintlify documentation site that teaches ControlFlow's Tasks/Agents/Flows concepts, usage patterns, configuration guides, worked examples, and glossary (03-docs.md:5093-5259, 03-docs.md:7518-7546).
- The component comprises 67 source files under `docs/` (03-docs.md:5).
- Core concepts are taught as three pages: Tasks, Agents, and Flows, with an overview framing them as structured objectives, configurable AI workers, and shared orchestration context (03-docs.md:984-1002).
- Usage patterns cover running tasks, task results, tools, streaming/handlers, interactivity, dependencies, memory, instructions, planning, and history (03-docs.md:5129-5160).
- Configuration guides cover settings via `CONTROLFLOW_<name>` env vars or `controlflow.settings`, LLM selection per agent, default agent precedence, and default memory provider setup (03-docs.md:4366-4400, 03-docs.md:4044-4065, 03-docs.md:4264-4268, 03-docs.md:4299-4348).
- The site navigation in `docs/mint.json` defines groups for Get Started, Core Concepts, Using ControlFlow, Configuration, ControlFlow Features, Core LLM Operations, Agentic Flows, Overview, and three glossaries (03-docs.md:5129-5241).
- Worked examples demonstrate classification, summarization, NER, multi-LLM routing, private flows, memory, early termination, tools, and multi-agent debates (03-docs.md:5172-5205).
- The glossary separates general LLM terms (LLM, prompt-engineering, agents, agentic-workflows, flow-engineering, fine-tuning), ControlFlow terms (cf-task, cf-agent, cf-flow, tools, dependencies), and orchestration terms (task-orchestration, flow-orchestration, workflow) (03-docs.md:5212-5240).
- Setup is `pip install controlflow` with OpenAI GPT-4o as default requiring `OPENAI_API_KEY`, and other providers via LangChain packages (03-docs.md:4474-4503).

## 4. [[wiki/04-examples|Examples]]
**In one sentence:** The `examples/` directory is a collection of 28 runnable scripts demonstrating canonical `cf.run`, `Agent`, `Task`, `Memory`, and `Flow` usage patterns.
- Simple helpers wrap one `cf.run(...)` call with a Pydantic `result_type` and a `context` dict to do structured tasks like anonymization, code explanation, translation, and summarization (examples/anonymization.py:22-27, examples/translation.py:1504-1509, examples/summarization.py:1459-1464).
- Classification/extraction examples constrain `result_type` to a literal list, `float` with a validator, or `Dict[str, List[str]]`, e.g. headline categories, sentiment `between(0, 1)`, and categorized NER keys (examples/headline_categorization.py:316-322, examples/sentiment_classifier.py:899-906, examples/named_entity_recognition.py:481-496).
- Interactive multi-turn flows pass `interactive=True` and loop on `cf.run(..., result_type=bool)` to ask the user whether to continue, used by the language tutor and rock-paper-scissors games (examples/language_tutor.py:369-397, examples/rock_paper_scissors.py:773-792).
- Multi-agent dialogue examples assign per-agent `instructions` and `agents=[...]`, including an optimist/pessimist debate judged by a moderator and a five-agent Seinfeld discussion with `completion_agents=[jerry]` (examples/pineapple_pizza.py:579-594, examples/seinfeld.py:867-877).
- Memory examples attach `cf.Memory(key="user_preferences", ...)` (or Postgres-backed providers) to `cf.Agent(memories=[...])` and split remember/recall into two `@cf.flow` functions (examples/memory.py:423-447, examples/pg-memory.py:518-551, examples/asyncpg-memory.py:50-84).
- Orchestration-control examples show `run_until=AnyComplete(min_complete=2) | MaxLLMCalls(15)` with `cf.run_tasks`, private `with cf.Flow():` / `cf.Flow(args_as_context=False)` isolation, and the customer/trainee routing loop using `main_task.get_success_tool()` (examples/early_termination.py:244-253, examples/private_flows.py:607-628, examples/call_routing.py:140-169).
- A reasoning-loop example iterates single `ReasoningStep` objects (`explanation`, `reasoning`, `found_validated_solution`) with `model_kwargs=dict(tool_choice="required")` plus a boolean self-check before returning the final answer (examples/reasoning.py:655-724).
- The `slackbot/` sub-app wires FastAPI + Prefect + ControlFlow together with a Bouncer → Explorer → Auditor → liaison (`Marvin`) agent pipeline, `Memory(key=slack_user_id)`, and `marvin.cast` moderation emitting `slackbot.event.moderated` (examples/slackbot/agents.py:1042-1103, examples/slackbot/main.py:1186-1222, examples/slackbot/moderation.py:1280-1303).

## 5. [[wiki/05-src|src]]
**In one sentence:** The `src` package implements the ControlFlow runtime — `Agent`, `Task`, `Flow`, orchestration, events/history, tools, memory, LLM adapters, and entry-point helpers.
- The top-level package re-exports the public API `Agent`, `Task`, `Flow`, `Memory`, `instructions`, `flow`/`task`/`tool` decorators, `run`/`run_async`/`run_tasks` helpers and `plan` (`src/controlflow/__init__.py:10`, `src/controlflow/__init__.py:11`, `src/controlflow/__init__.py:12`, `src/controlflow/__init__.py:20`).
- `Agent` is a `ControlFlowModel` with `name`, `description`, `instructions`, `prompt`, `tools`, `interactive`, `memories`, `model` and `llm_rules`, plus `run()`, `plan()`, `_run_model()` and context-manager entry (`src/controlflow/agents/agent.py:56`, `src/controlflow/agents/agent.py:64`, `src/controlflow/agents/agent.py:172`, `src/controlflow/agents/agent.py:223`).
- `Flow` owns a `thread_id`, `history`, `tools`, `default_agent`, `context` and parent linkage, persists only `event.persist == True` events and merges parent history when `load_parent_events` is true (`src/controlflow/flows/flow.py:24`, `src/controlflow/flows/flow.py:27`, `src/controlflow/flows/flow.py:50`, `src/controlflow/flows/flow.py:114`).
- `Task` carries `objective`, `instructions`, `agents`, `context`, `parent`/`depends_on`, `result_type`, `tools`/`completion_tools`, `interactive`, `memories` and `TaskStatus PENDING/RUNNING/SUCCESSFUL/FAILED/SKIPPED` (`src/controlflow/tasks/task.py:96`, `src/controlflow/tasks/task.py:81`, `src/controlflow/tasks/task.py:125`).
- `Orchestrator` defaults `turn_strategy` to `Popcorn()` and `handlers` to a `PrintHandler` when enabled, tracks `llm_calls`/`agent_turns` in `RunContext`, and ends runs via `RunEndCondition` combinators (`src/controlflow/orchestration/orchestrator.py:71`, `src/controlflow/orchestration/orchestrator.py:77`, `src/controlflow/orchestration/conditions.py:8`).
- Events are persisted through `History` backends `InMemoryHistory` and `FileHistory`, filtered by `filter_events(types, before_id, after_id, limit)`, and compiled to LLM messages by `MessageCompiler.compile_to_messages(agent)` with token trimming and `LLMRules` fixes (`src/controlflow/events/base.py:18`, `src/controlflow/events/history.py:107`, `src/controlflow/events/message_compiler.py:189`).
- Tools are `Tool(name, description, parameters, fn)` built via `Tool.from_function()` or `@tool`, normalized by `as_tools()`, executed by `handle_tool_call()`/`handle_tool_call_async()`, with vector memory exposed as `store_memory_{key}`/`delete_memory_{key}`/`search_memories_{key}` tools (`src/controlflow/tools/tools.py:108`, `src/controlflow/tools/tools.py:221`, `src/controlflow/tools/tools.py:246`, `src/controlflow/memory/memory.py:113`).

## 6. [[wiki/06-tests|tests]]
**In one sentence:** The `tests/` tree verifies agents, tasks, flows, orchestration, tools, memory, LLM wiring, and run entrypoints with unit, fixture-driven, and live-LLM tests.
- `tests/agents/test_agents.py` checks `Agent` init, `model` string loading (`"openai/gpt-4o-mini"`), default `"Marvin"` agent, prompts, serialization, `LLMRules`, context, and handler-driven `run`/`run_async` (tests/agents/test_agents.py:23-226).
- `tests/flows/test_flows.py` and `tests/flows/test_graph.py` check `Flow` init/context/history/default-agent behavior and `Graph` task/edge bookkeeping, upstream/downstream queries, and `topological_sort` ordering (tests/flows/test_flows.py:1-216, tests/flows/test_graph.py:1-178).
- `tests/tasks/test_tasks.py` plus `tests/tasks/test_validators.py` check `Task` status/inheritance/result-type/result-validator behavior and standalone `between`/`has_len`/`is_email`/`is_url`/`has_keys`/`chain` validators (tests/tasks/test_tasks.py:1-640, tests/tasks/test_validators.py:13-83).
- `tests/orchestration/test_orchestrator.py` and `tests/orchestration/test_turn_strategies.py` check `Orchestrator` call/turn limits, agent selection, `AllComplete`/`AnyComplete`/`FnCondition`/lambda/compound `run_until`, and each `TurnStrategy`'s tool and next-agent choice (tests/orchestration/test_orchestrator.py:1-252, tests/orchestration/test_turn_strategies.py:36-124).
- `tests/test_run.py` checks `run`/`run_async`/`run_tasks`/`run_tasks_async` results, `AnyComplete`/`AnyFailed`/`MaxLLMCalls` end conditions, handler event capture, and `Stream` filtering (`CONTENT`, `TOOLS`, `COMPLETION_TOOLS`, `TASK_EVENTS`) (tests/test_run.py:1-289).
- `tests/fixtures/controlflow.py`, `tests/conftest.py`, and `tests/fixtures/instructions.py` provide session `prefect_test_harness`, `temporary_settings`, `InMemoryHistory`/`ChromaMemory` defaults isolation, `fake_llm`/`default_fake_llm`, and `unit_test_instructions` (tests/fixtures/controlflow.py:1-68, tests/conftest.py:1-14, tests/fixtures/instructions.py:1-12).
- `tests/llm/test_models.py`, `tests/memory/test_memory.py`, `tests/tools/test_tools.py`, and `tests/test_settings.py` check provider-prefixed `get_model("provider/model")` loading, `Memory.add`/`search`/`delete`, `@tool`/`Tool.from_function` schema/description/run semantics, and default plus `temporary_settings` behavior (tests/llm/test_models.py:11-73, tests/memory/test_memory.py:8-47, tests/tools/test_tools.py:13-422, tests/test_settings.py:11-127).
- Truncated in the chunk: `tests/tasks/test_tasks.py` cuts off inside `TestResultValidator` and `tests/tools/test_tools.py` cuts off inside `TestToolAvailability`; claims below cover only the visible portion (tests/tasks/test_tasks.py:407-408, tests/tools/test_tools.py:388-389).

## 7. [[wiki/07-top-level-files|top-level-files]]
**In one sentence:** Root-level configuration files define ignored paths, pinned interpreter version, packaging includes, and lint/type-check hooks for the ControlFlow repo.
- `.gitignore` excludes Python build/packaging outputs (`__pycache__/`, `*.py[cod]`, `build/`, `dist/`, `*.egg-info/`) (`.gitignore:1-28`).
- `.gitignore` excludes environments, caches, and tooling dirs including `.venv`, `venv/`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/**/*`, and `.vscode/` (`.gitignore:124-169`).
- `.gitignore` has a ControlFlow-specific block ignoring generated `src/controlflow/_version.py` plus `all_code.md`, `all_docs.md`, and `llm_guides.md` (`.gitignore:172-176`).
- `.gitignore` keeps `/sandbox/*` ignored except `!/sandbox/pyproject.toml` (`.gitignore:45-46`).
- `.pre-commit-config.yaml` pins `astral-sh/ruff-pre-commit` at `rev: v0.6.2` with hooks `ruff` (`args: [--fix]`) and `ruff-format` (`.pre-commit-config.yaml:2-10`).
- `.pre-commit-config.yaml` pins `pre-commit/mirrors-mypy` at `rev: v1.11.2`, scoped by `files: ^(src/controlflow/utilities/types.py)$` with six `additional_dependencies` (`pydantic`, `prefect`, four `langchain_*` packages) (`.pre-commit-config.yaml:12-23`).
- `.python-version` pins the interpreter to `3.12.2` (`.python-version:1`); `MANIFEST.in` adds `recursive-include controlflow/orchestration/prompt_templates *` to the sdist (`MANIFEST.in:1`); `mypy.ini` sets `follow_imports=skip` and `files=src/controlflow/utilities/types.py` (`mypy.ini:1-3`).

## The system in five moves
1. Define observable tasks with typed results, validators, dependencies, and interactivity as the unit of agentic work.
2. Assign specialized agents with models, tools, memories, and instructions, falling back through task, flow, and global defaults.
3. Combine tasks into flows that share thread history, context, tools, and parent-child isolation for orchestration.
4. Run the orchestrator with turn strategies, run-until conditions, streaming handlers, and Prefect observability to complete tasks.
5. Exercise the same primitives through runnable examples and verify them with fixture-driven unit, live-LLM, and tool/memory/LLM tests under pinned CI, packaging, and lint configuration.
