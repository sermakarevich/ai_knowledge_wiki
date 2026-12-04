---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: google/adk-python

### Q1. What is ADK 2.0 and what are its two main building classes?
> [!tip]- Answer
> ADK 2.0 is an open-source, code-first Python framework for building, evaluating, and deploying sophisticated AI agents with flexibility and control. The two main building classes are `Agent`, which defines instructions, tools, and behavior, and `Workflow`, which orchestrates agents and tasks in a graph-based flow. ADK is optimized for Gemini but is model-agnostic, deployment-agnostic, and compatible with other frameworks. See [[wiki/01-overview|Overview]].

### Q2. How do you install, run, evaluate, and deploy an ADK Python agent?
> [!tip]- Answer
> Install with `pip install google-adk` on Python 3.11+, with optional `pip install "google-adk[extensions]"` and per-version constraints files on a roughly bi-weekly release cadence. Run locally with `adk run` for interactive CLI, `adk web` for the development UI, and `adk eval` for evaluation against evalset and config JSON files. Deploy with `adk deploy docker` or `adk deploy cloud_run`, using `--with_ui` and `--env` flags for UI and environment variables. See [[wiki/01-overview|Overview]].

### Q3. What does the top-level `google.adk` package export and where does the runtime live?
> [!tip]- Answer
> The top-level package lazily re-exports exactly five names (`Agent`, `Context`, `Event`, `Runner`, `Workflow`) via a `_LAZY_MEMBERS` map so heavy submodules import on first attribute access. The `agents` subpackage lazily exposes `Agent`/`LlmAgent`, `BaseAgent`, `SequentialAgent`, `ParallelAgent`, `LoopAgent`, `ManagedAgent`, `InvocationContext`, `RunConfig`, and per-type config classes. The runtime lives in `runners.py`, which wires together the agent, invocation context, run config, session/artifact/memory/credential services, plugin manager, and events. See [[wiki/02-src|Src]].

### Q4. How do `Session`, `State`, `ToolContext`, and workflow primitives work in `src/`?
> [!tip]- Answer
> `Session` is a Pydantic model with `id`, `app_name`, `user_id`, `state`, `events`, and `last_update_time`, plus a private marker for stale-session detection. `State` scopes keys with the exact prefixes `app:`, `user:`, and `temp:`, where any key containing `:` bypasses schema validation. `ToolContext` is a plain alias of the agents `Context`, and the workflow engine persists node status as integers (`INACTIVE = 0` through `CANCELLED = 6`) with triggers carrying exactly `input`, `use_sub_branch`, and `branch`. See [[wiki/02-src|Src]].

### Q5. How do you build LLM agents and graph workflows with `adk-agent-builder`?
> [!tip]- Answer
> Build an `Agent` with model, instruction, tools, description, and `output_key`, then compose graph `Workflow`s of function and agent nodes with conditional routing, fan-out/join via `JoinNode`, and dynamic nodes via `ctx.run_node()`. Delegation uses `chat`, `task`, and `single_turn` modes, where task modes attach a `finish_task` tool and auto-wrap LLM agents as single-turn nodes in workflows. Human-in-the-loop pauses use `RequestInput` with `rerun_on_resume` semantics, and verification uses `pytest` with `InMemoryRunner`. See [[wiki/03-agents|.agents]].

### Q6. What are the ADK runtime internals and the debug, setup, and style conventions?
> [!tip]- Answer
> The runtime is a graph of nodes where `BaseNode` is the unit of execution, `Workflow` schedules nodes along edges, `NodeRunner` executes exactly one node, and `Runner` owns invocation and session lifecycle. Diagnose failures with `adk run --jsonl` plus `adk web` session, trace, and debug endpoints, and bootstrap the environment with `uv sync --all-extras`, pre-commit hooks, and `pytest tests/unittests -n auto`. Conventions require private-by-default `_`-prefixed modules, relative imports inside the framework, Pydantic v2 config models, 2-space 80-column formatting, and `google_adk`-prefixed loggers. See [[wiki/03-agents|.agents]].

### Q7. How does A2A serving and discovery work in the docs guides?
> [!tip]- Answer
> `A2aRemoteAgentConfig` controls the outbound call a `RemoteA2aAgent` makes through request and card-request interceptors plus message, task, status, artifact, and part converters. On the serving side, `A2aAgentExecutor` sits between the A2A server and an ADK `Runner` translating events into task updates, while `AgentCardBuilder` derives the servable agent card from an agent or `Workflow`. `to_a2a` returns a Starlette application speaking the A2A protocol over HTTP, with the card built once at startup from in-memory services. See [[wiki/04-docs|Docs]].

### Q8. What are `BaseAgent`, `Context`, `InvocationContext`, and session state scoping?
> [!tip]- Answer
> `BaseAgent` is the abstract base class defining the turn-based execution contract, where subclasses implement async-generator `_run_async_impl(ctx)` yielding `Event` instances and any agent functions as a workflow node. `Context` is the unified runtime facade exposing delta-aware state, `EventActions`, artifact/memory/credential routing, and `run_node`, `output`, and `route` primitives. `InvocationContext` is the per-turn service container created by `Runner.run_async`, holding services, session, user content, invocation id, branch, and the end-invocation flag. State scoping uses unprefixed session keys, `user:` cross-session keys, `app:` global keys, and `temp:` turn-only keys with optional Pydantic schema validation. See [[wiki/04-docs|Docs]].

### Q9. How do workflows, tools, and plugins compose deterministic behavior?
> [!tip]- Answer
> A workflow is a directed graph where every node is a `BaseNode`, mixing auto-wrapped functions, `LlmAgent`s, tools, and nested workflows connected by edges with `DEFAULT_ROUTE` fallback and schema-matched inputs. `FunctionTool` turns a Python callable into an agent tool, `to_mcp_server` exposes an agent as an MCP server, and node-as-tool exposes workflows as tools with isolated branching and resume support. Self-healing comes from plugins such as `ReflectAndRetryToolPlugin` and integrity checks from `ToolCallIntegrityPlugin`, while unstable behavior stays gated behind `ADK_ENABLE_<NAME>` flags. See [[wiki/04-docs|Docs]].

### Q10. How is the `tests/` verification harness organized?
> [!tip]- Answer
> A contents microbenchmark times `contents._get_contents` over a 500-event history via `uv run python tests/benchmarks/benchmark_contents.py`. Integration suites use fixture agents plus eval datasets under `tests/integration/fixture/`, driven by `TestRunner` with in-memory services and assert helpers for output text and `transfer_to_agent` delegation paths. Backend selection is driven by `TEST_BACKEND` (`GOOGLE_AI_ONLY` | `VERTEX_ONLY` | `BOTH`), while unit tests mirror source areas under `tests/unittests/` with fake credentials and shared helpers like `create_test_agent` and `create_invocation_context`. See [[wiki/05-tests|Tests]].

### Q11. What GitHub-side automation governs google/adk-python?
> [!tip]- Answer
> Issue intake uses `bug_report.md` and `feature_request.md` templates, and PRs require a linked issue, Testing Plan, and self-review checklist, with merges to `main` blocked so maintainers land via Copybara. Versioning uses release-please with separate main/stable (`2.11.0`) and v1 pre-release tracks, and CI runs lint, mypy baseline diff, and pytest across Python 3.11–3.14 plus dual-version A2A and MCP re-runs. Agent-driven workflows handle PR triage, discussion answering, issue maintenance, CSAT surveys, and a five-stage release chain from cut through artifact check to PyPI publish. See [[wiki/06-github|.github]].

### Q12. What does `contributing/` provide for contributors and sample agents?
> [!tip]- Answer
> It hosts contributor resources and minimal simplistic samples that each test one or a few scenarios, explicitly distinct from the complex end-user recipes in `google/adk-recipes`. The architecture guide defines Code-First, Modularity and Composition, and Deployment-Agnostic design around `Agent`, `Tool`, `Runner`, `Session`, `Memory`, and Artifact Service. Every sample follows the canonical layout with `root_agent = Agent(...)` in `agent.py` and `from . import agent` in `__init__.py`, serving locally via recursive `adk web` discovery and in production via `get_fast_api_app` with `/list-apps` and `/run_sse` routes. See [[wiki/07-contributing|Contributing]].

### Q13. What do the `scripts/` helpers check and automate?
> [!tip]- Answer
> `check_docs.py` validates relative links and fragments plus guides-index coverage, while `check_new_py_files.py` enforces private-by-default `_`-prefixed basenames and a `docs/guides/` unit guide for new files. `compliance_checks.py` enforces logger naming, future annotations, CLI-import isolation, shortlink, mTLS, and route-decorator rules as a pre-commit and CI gate. Release helpers curate only the newest changelog section, migrate the sessions DB via Alembic, refresh per-Python constraints pins, emit `AgentConfig.json`, and gate wheels by diffing baseline-versus-candidate import sweeps. See [[wiki/08-scripts|Scripts]].

### Q14. What do the repository root files define for building and pinning ADK?
> [!tip]- Answer
> `AGENTS.md` declares ADK a code-first Python toolkit with `Agent`, `Runner`, `Tool`, `Session`, `Memory`, `Workflow`, `BaseNode`, and `Context` as key components. `.pre-commit-config.yaml` wires ruff, isort, pyink, addlicense, custom scripts, and codespell hooks while excluding generated browser and v1 paths. Per-Python `constraints-3.11.txt` through `constraints-3.14.txt` pin the full extras resolution, `tox.ini` runs `pytest tests/unittests` across py311–py314, and `llms.txt` stubs point to the generated docs at `adk.dev`. See [[wiki/09-top-level-files|Top-level-files]].

### Q15. Should a team building a small single-model prototype invest in learning ADK 2.0's full graph `Workflow` machinery from the start?
> [!tip]- Answer
> No, the team should start with a single `Agent` plus local `adk run` and `adk web` iteration, since the overview path proves value before adding routing, fan-out, delegation, and human-in-the-loop complexity. Once the prototype needs deterministic multi-step orchestration, retries, or nested delegation, adopting `Workflow` nodes with pytest coverage becomes worth the investment. This staged approach avoids premature orchestration overhead while keeping the door open to the full runtime. See [[wiki/01-overview|Overview]].

### Q16. What does `.gemini/settings.json` configure?
> [!tip]- Answer
> The `.gemini` component consists of exactly one 4-line file, `.gemini/settings.json`. It contains a single JSON object with one key, `contextFileName`, set to the exact string value `"AGENTS.md"`. There are no other settings, modules, or files in the component. See [[wiki/10-gemini|.gemini]].
