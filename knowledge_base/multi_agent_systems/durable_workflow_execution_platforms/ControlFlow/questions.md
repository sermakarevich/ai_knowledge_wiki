---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: PrefectHQ/ControlFlow

### Q1. What is ControlFlow and what are its three core primitives?

> [!tip]- Answer
> ControlFlow is a Python framework for building agentic AI workflows by creating discrete observable tasks, assigning specialized agents to each task, and combining tasks into flows. The simplest workflow is one `cf.run("...")` call with a default agent and automatic thread management. Note the repo is archived: the next-generation engine was merged into the Marvin agentic framework. See [[wiki/01-overview|Overview]].

### Q2. How do structured results, interactivity, dependencies, and flows work in a ControlFlow workflow?

> [!tip]- Answer
> Tasks produce type-safe structured results via `result_type`, e.g. a Pydantic `ResearchProposal` model, and can request user input with `interactive=True` or wait on other tasks with `depends_on=[user_input]`. The `@cf.flow` decorator provides shared context so standard Python functions and agentic tasks can be mixed in one workflow. Setup is `pip install controlflow` with OpenAI as the default provider requiring `OPENAI_API_KEY`, plus native Prefect 3.0 observability. See [[wiki/01-overview|Overview]].

### Q3. What issue templates, label automation, release-notes config, and CI workflows does `.github` provide?

> [!tip]- Answer
> Bug reports apply `labels: [bug, pending]` with required description and version fields including a `controlflow version` diagnostic, while enhancement requests apply `[enhancement, pending]` with description, use case, and proposed implementation fields. Path-based labeling maps `docs/**`, `examples/**`, and `tests/**` to labels, an AI labeler assigns a fixed vocabulary on open/reopen, and release notes group labels into New Features, Fixes, Breaking Changes, Docs, and Other Changes. CI runs `pytest -vv` on Python 3.9–3.12, pre-commit static analysis, weekly CodeQL Python scans, and PyPI publishing on releases. See [[wiki/02-github|.github]].

### Q4. What are ControlFlow's Tasks, Agents, and Flows, and how are agents assigned to tasks?

> [!tip]- Answer
> Tasks are discrete, well-defined objectives created via the `Task` class, `@task` decorator, or `cf.run`, with `objective` the only required property alongside `result_type` (default `str`), validators, instructions, tools, and completion agents. Agents are configurable portable LLM configurations with name, description, instructions, tools, model, and memory, while Flows are high-level thread containers created with the preferred `@flow` decorator or a `Flow` context manager. Agent precedence is task agents, then parent task agents, then flow default, then the global `controlflow.defaults.agent` (named Marvin). See [[wiki/03-docs|docs]].

### Q5. What usage patterns and configuration guides do the docs teach?

> [!tip]- Answer
> Usage patterns cover running tasks with `cf.run`/`run_tasks` and turn strategies (`Popcorn` default, `Moderated`, `RoundRobin`, `MostBusy`, `Random`, `SingleAgent`), structured `result_type` results with validators, tools attached to tasks or agents, streaming via `stream=True` or `Handler` subclasses with `Stream` filters, key-partitioned vector `Memory`, `depends_on` and parent/subtask dependencies, thread history with `thread_id` resumption and private nested flows, `cf.instructions` steering, `interactive` user chat, and `cf.plan` task generation. Configuration guides set settings via `CONTROLFLOW_<name>` env vars or `cf.settings`, LLM selection per agent from `"{provider}/{model}"` strings, global and flow default agents, and the default `chroma-db` memory provider. See [[wiki/03-docs|docs]].

### Q6. What patterns do the `examples/` scripts demonstrate?

> [!tip]- Answer
> Single-call helpers wrap one `cf.run(...)` with a Pydantic `result_type` and `context` dict for anonymization, translation, summarization, and similar tasks, while classification examples constrain `result_type` to label lists, validated floats like sentiment `between(0, 1)`, or categorized NER dicts. Interactive flows loop on `interactive=True` with boolean continue checks, multi-agent examples stage optimist/pessimist debates judged by a moderator or five-agent discussions with `completion_agents`, and memory examples attach `cf.Memory(key="user_preferences")` across remember/recall flows. Orchestration controls use `run_until=AnyComplete(min_complete=2) | MaxLLMCalls(15)`, private `with cf.Flow():` isolation, and customer/trainee routing loops, plus a stepwise `ReasoningStep` loop and a FastAPI slackbot agent pipeline. See [[wiki/04-examples|Examples]].

### Q7. How are `Agent`, `Task`, and `Flow` implemented in `src/`?

> [!tip]- Answer
> `Agent` is a `ControlFlowModel` with `name`, `description`, `instructions`, `prompt`, `tools`, `interactive`, `memories`, `model`, and `llm_rules`, exposing `run()`, `plan()`, and tool-binding model loading with a global `Marvin` default agent. `Task` carries `objective`, `agents`, `context`, `parent`/`depends_on`, `result_type` (defaulting to `str`, lists wrapped in `Labels`), `result_validator`, tools, completion tools/agents, and `PENDING/RUNNING/SUCCESSFUL/FAILED/SKIPPED` statuses. `Flow` owns `thread_id`, `history`, `tools`, `default_agent`, `context`, and parent linkage, persisting only `persist == True` events and merging parent history when `load_parent_events` is true. See [[wiki/05-src|src]].

### Q8. How do orchestration, events, tools, memory, and entry points work in `src/`?

> [!tip]- Answer
> The `Orchestrator` defaults to the `Popcorn` turn strategy with a print handler, tracks `llm_calls`/`agent_turns`, and ends runs via combinable conditions (`AllComplete`, `AnyComplete`, `AnyFailed`, `MaxAgentTurns`, `MaxLLMCalls`, `FnCondition`, `OR_`/`AND_`). Events persist through `InMemoryHistory`/`FileHistory` backends and compile to LLM messages via `MessageCompiler` with token trimming and provider `LLMRules`, while tools are built with `Tool.from_function()` or `@tool`, executed by `handle_tool_call`, and memory surfaces as `store/search/delete_memory_{key}` tools over chroma, lancedb, and postgres providers. Entry points are `run`/`run_async`/`run_tasks` for execution, `plan` for generating task graphs, `Stream` flags for event filtering, and `get_model("provider/model")` for provider-prefixed LLM loading. See [[wiki/05-src|src]].

### Q9. What do the `tests/` verify and what fixtures support them?

> [!tip]- Answer
> Tests verify Agent construction, model-string loading, default Marvin agent, prompts, serialization, and handler-driven runs; Flow context/history/default-agent behavior plus `Graph` bookkeeping and `topological_sort`; Task status, agent inheritance, result types, and standalone validators like `between`/`has_len`/`is_email`; and Orchestrator call/turn limits, `run_until` end conditions, and each turn strategy's tool and next-agent choice. Run entrypoints, provider-prefixed model loading, memory add/search/delete, `@tool` schema semantics, settings, decorators, CLI version output, and file-history backends are also covered, alongside live-LLM checks under `unit_test_instructions`. Session fixtures provide a Prefect test harness, `temporary_settings` caps, isolated `InMemoryHistory`/Chroma defaults, and `fake_llm`/`default_fake_llm` doubles. See [[wiki/06-tests|tests]].

### Q10. Should a team start a new project on this ControlFlow repo today?

> [!tip]- Answer
> No, a new project should not start on this archived repo but on its successor Marvin, since ControlFlow receives no updates and its root config pins a dated stack (Python 3.12.2, ruff v0.6.2, narrowly scoped mypy) that will drift from current tooling. The repo remains valuable as a reference for Task/Agent/Flow patterns, orchestration controls, and fixture-driven test design before migrating to the supported framework. Teams already on ControlFlow should plan migration for maintenance, compatibility, and new features. See [[wiki/07-top-level-files|top-level-files]].
