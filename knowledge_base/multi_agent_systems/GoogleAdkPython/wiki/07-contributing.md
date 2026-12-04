[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Contributing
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
---
## Contributor guide and architecture overview
Verbatim purpose (contributing/README.md:11-17):

```
This folder hosts resources for ADK contributors, for example, testing samples etc.
Samples folder host samples to test different features. The samples are usually minimal and simplistic to test one or a few scenarios.
**Note**: This is different from the [google/adk-recipes](https://github.com/google/adk-recipes) repo, which hosts more complex e2e samples for customers to use or modify directly.
```

Philosophy verbatim (contributing/adk_project_overview_and_architecture.md:36-40):

- `Code-First: Everything is defined in Python code for versioning, testing, and IDE support. Avoid GUI-based logic.`
- `Modularity & Composition: We build complex multi-agent systems by composing multiple, smaller, specialized agents.`
- `Deployment-Agnostic: The agent's core logic is separate from its deployment environment.`

Foundational abstractions, exact names (contributing/adk_project_overview_and_architecture.md:44-54):

| Abstraction | Definition in file |
|---|---|
| `Agent` | blueprint; identity, instructions, tools; declarative configuration object |
| `Tool` | capability; Python function an agent can call (e.g. search, API call) |
| `Runner` | engine; orchestrates Reason-Act loop, LLM calls, tool execution |
| `Session` | conversation state for a single continuous dialogue |
| `Memory` | long-term recall across sessions |
| `Artifact Service` | manages non-textual data like files |

Canonical structure verbatim (contributing/adk_project_overview_and_architecture.md:60-75):

```
my_adk_project/
└── src/
    └── my_app/
        ├── agents/
        │   ├── my_agent/
        │   │   ├── __init__.py   # Must contain: from . import agent
        │   │   └── agent.py      # Must contain: root_agent = Agent(...)
```

Local debugging and API layer (contributing/adk_project_overview_and_architecture.md:87-117):

| Surface | Exact form |
|---|---|
| Interactive UI | `adk web`: FastAPI backend (`adk api_server`) + Angular frontend; use Events tab for full trace |
| CLI | `adk run`: quick stateless functional checks |
| Programmatic | `pytest`: unit and integration tests |
| App factory | `from google.adk.cli.fast_api import get_fast_api_app` then `app = get_fast_api_app(agents_dir="./agents", web=False)` |
| Custom route | `@app.get("/health") async def health_check(): return {"status": "ok"}` |
| Deploy | `adk deploy` to Vertex Agent Engine, CloudRun, GKE, or local Docker |

## A2A samples (`samples/a2a/`)
Five minimal pairs, each with a local orchestrator plus a remote A2A service on `localhost:8001`:

| Sample | Local | Remote | Key mechanism |
|---|---|---|---|
| `a2a_basic` | `roll_agent` + `prime_agent` + `root_agent` | `remote_a2a/check_prime_agent` | `RemoteA2aAgent(agent_card="http://localhost:8001/a2a/check_prime_agent"+AGENT_CARD_WELL_KNOWN_PATH)` (contributing/samples/a2a/a2a_basic/agent.py:917-923) |
| `a2a_auth` | `youtube_search_agent` + `bigquery_agent` | `remote_a2a/bigquery_agent` | OAuth token surfaced remote→local→user→remote; `BigQueryToolset(client_id=..., client_secret=..., tool_filter=[...])` (contributing/samples/a2a/a2a_auth/remote_a2a/bigquery_agent/agent.py:593-597) |
| `a2a_human_in_loop` | `reimbursement_agent` + `approval_agent` | `remote_a2a/human_in_loop` | `LongRunningFunctionTool(func=ask_for_approval)` + `App(..., resumability_config=ResumabilityConfig(is_resumable=True))` (contributing/samples/a2a/a2a_human_in_loop/agent.py:1369-1375) |
| `a2a_root` | `root_agent = RemoteA2aAgent(...)` proxy | `remote_a2a/hello_world` via `to_a2a(root_agent, port=8001)` | served with `uvicorn contributing.samples.a2a.a2a_root.remote_a2a.hello_world.agent:a2a_app --host localhost --port 8001` (contributing/samples/a2a/a2a_root/README.md:1566-1567) |
| `a2a_state_forwarding` | `root_agent` seeds `user_name=Alice`, `RequestInterceptor` forwards whitelist | `greet_agent` injects `custom_metadata['a2a_metadata']` into state | `ALLOWED_FORWARD_KEYS = frozenset({"user_name"})` (contributing/samples/a2a/a2a_state_forwarding/agent.py:1993-1993) |

Verbatim tool signatures:

```python
def roll_die(sides: int) -> int:  # contributing/samples/a2a/a2a_basic/agent.py:855-857
def check_prime(nums: list[int]) -> str:  # contributing/samples/a2a/a2a_basic/remote_a2a/check_prime_agent/agent.py:1028-1028
def reimburse(purpose: str, amount: float) -> dict[str, Any]:  # contributing/samples/a2a/a2a_human_in_loop/agent.py:1331-1331
def ask_for_approval(purpose: str, amount: float, tool_context: ToolContext) -> dict[str, Any]:  # contributing/samples/a2a/a2a_human_in_loop/remote_a2a/human_in_loop/agent.py:1480-1482
```

Remote agent-card `url` pinning, exact parameter name `url` (contributing/samples/a2a/a2a_basic/remote_a2a/check_prime_agent/agent.json:23-25):

```json
{
  "url": "http://localhost:8001/a2a/check_prime_agent",
  "version": "1.0.0"
}
```

State-forwarding server callback verbatim (contributing/samples/a2a/a2a_state_forwarding/remote_a2a/greet_agent/agent.py:2109-2122):

```python
def _inject_metadata_into_state(callback_context: CallbackContext) -> None:
  run_config = callback_context.run_config
  if run_config is None or not run_config.custom_metadata:
    return
  a2a_metadata = run_config.custom_metadata.get("a2a_metadata") or {}
  for key, value in a2a_metadata.items():
    callback_context.state[key] = value
```

## Repo-automation agents (`samples/adk_team/`)
`adk_answering_agent` answers GitHub discussions in interactive (`adk web`), batch-script (`main.py --discussion_number/--recent/--discussion/--discussion-file`), and GitHub-Actions (`discussion_answering.yml`) modes (contributing/samples/adk_team/adk_answering_agent/README.md:2145-2213). Exact tool list (contributing/samples/adk_team/adk_answering_agent/agent.py:2428-2439):

```python
tools=[
    VertexAiSearchTool(data_store_id=VERTEXAI_DATASTORE_ID, bypass_multi_tools_limit=True),
    AgentTool(gemini_assistant_agent),
    get_discussion_and_comments,
    add_comment_to_discussion,
    add_label_to_discussion,
    convert_gcs_links_to_https,
]
```

Required environment, exact names (contributing/samples/adk_team/adk_answering_agent/README.md:2255-2263):

| Variable | Purpose |
|---|---|
| `GITHUB_TOKEN` | PAT with Discussions read/write |
| `GOOGLE_GENAI_USE_ENTERPRISE` | must be `TRUE` |
| `GOOGLE_CLOUD_PROJECT` / `GOOGLE_CLOUD_LOCATION` | Vertex project/region |
| `VERTEXAI_DATASTORE_ID` | full `projects/.../dataStores/...` path |
| `LLM_MODEL_NAME` | defaults to `gemini-2.5-flash` |
| `OWNER` / `REPO` | defaults `google` / `adk-python` |
| `INTERACTIVE` | `1`/unset interactive, `0` automated |

`adk_documentation` holds `adk_docs_updater` (reads issue via `get_issue`, clones via `clone_or_pull_repo`, searches via `search_local_git_repo`, opens one PR per numbered suggestion via `create_pull_request_from_changes`) and `adk_release_analyzer` (SequentialAgent+LoopAgent over `MAX_FILES_PER_GROUP = 5` file groups, state keys `start_tag`, `end_tag`, `compare_url`, `file_groups`, `current_group_index`, `recommendations`) (contributing/samples/adk_team/adk_documentation/adk_docs_updater/agent.py:3600-3674, contributing/samples/adk_team/adk_documentation/adk_release_analyzer/agent.py:3993-4008). Remaining team agents (`adk_issue_formatting_agent`, `adk_issue_monitoring_agent`, `adk_knowledge_agent`, `adk_pr_agent`, `adk_pr_triaging_agent`, `adk_stale_agent`) plus `component_owners.py` follow the same `agent.py` + `settings.py` + `utils.py` + `main.py` pattern.

## Feature sample library (`samples/core`, `config`, `workflows`, `evaluation`, and the rest)
Declarative config example, exact parameter names (contributing/samples/config/core_basic_config/root_agent.yaml:16-24):

```yaml
name: assistant_agent
model: gemini-2.5-flash
description: A helper agent that can answer users' questions.
instruction: |
  You are an agent to help answer users' various questions.
```

Hello-world code sample, exact signatures (contributing/samples/core/hello_world/agent.py:14721ff excerpt):

```python
def roll_die(sides: int, tool_context: ToolContext) -> int:
async def check_prime(nums: list[int]) -> str:
root_agent = Agent(name='hello_world_agent', description=..., instruction=..., tools=[roll_die, check_prime],
  generate_content_config=types.GenerateContentConfig(safety_settings=[
    types.SafetySetting(category=types.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
      threshold=types.HarmBlockThreshold.OFF)]))
```

Coverage by directory (all under `contributing/samples/`):

| Group | What the chunk shows |
|---|---|
| `core/` | minimal agents (`hello_world`, `empty_agent`, `quickstart`, `callbacks`, `artifacts`, `input_output_schema`, `logprobs`, `runner_debug_example`, `app`, `abort`) each with `agent.py` + `tests/*.json` event replays |
| `config/` | YAML-first agents (`core_basic_config/root_agent.yaml` with `$schema=.../AgentConfig.json`, `core_callback_config/callbacks.py` with `before_agent_callback`/`after_agent_callback`/`before_model_callback`/`after_model_callback`) |
| `workflows/` | `sequence`, `parallel_worker`, `route`, `retry`, `state`, `request_input*`, `node_output`, `use_as_output` with `agent.py` + `README.md` + `tests/*.json` |
| `evaluation/` | `home_automation_agent` plus criteria packs (`basic_criteria`, `custom_metric` with `temperature_safety.py`, `efficiency_metrics`, `llm_judge_match`, `rubric_criteria`, `test_file_vs_evalset`, `user_simulation`) using `*.evalset.json` + `eval_config.json` |
| `tools/`, `mcp/`, `models/`, `integrations/` | function-tool, MCP filesystem, Gemini/model variants, and third-party integrations (largest group at 160 files for `integrations/`) |
| `context_management/`, `hitl/`, `live/`, `multi_agent/`, `multimodal/`, `patterns/`, `plugins/`, `managed_agent/`, `environment_and_skills/`, `code_execution/`, `legacy_workflows/` | session/memory/cache, human-in-the-loop, streaming/live API, multi-agent composition, multimodal, plugin, and sandbox execution samples |

Truncated in the source chunk — contents not quoted beyond the visible prefix, so not summarized here:

- `contributing/samples/adk_team/adk_documentation/adk_release_analyzer/agent.py (692 lines)`
- `contributing/samples/adk_team/adk_documentation/tools.py (887 lines)`
- `contributing/samples/adk_team/adk_stale_agent/agent.py (612 lines)`
- `contributing/samples/context_management/cache_analysis/agent.py (854 lines)`
- `contributing/samples/context_management/cache_analysis/run_cache_experiments.py (718 lines)`
- `contributing/samples/integrations/authn-adk-all-in-one/idp/app.py (570 lines)`
- `contributing/samples/integrations/gcp_auth/client/main.py (462 lines)`
- `contributing/samples/integrations/gcp_auth/client/static/script.js (484 lines)`
- `contributing/samples/integrations/gepa/experiment.py (641 lines)`
- `contributing/samples/integrations/gepa/gepa_tau_bench.ipynb (1579 lines)`
- `contributing/samples/integrations/gepa/voter_agent/gepa.ipynb (3031 lines)`
- `contributing/samples/integrations/livekit/client/static/script.js (444 lines)`
- `contributing/samples/integrations/spanner_rag_agent/README.md (394 lines)`
- `contributing/samples/live/api_server_example/agent_example.py (834 lines)`
- `contributing/samples/models/interactions_api/main.py (453 lines)`
- `contributing/samples/workflows/request_input/tests/phone_broke.json (239 lines)`
- `contributing/samples/workflows/request_input_rerun/tests/phone_broke.json (239 lines)`

**Covers:** `contributing/README.md`, `contributing/adk_project_overview_and_architecture.md`, `contributing/samples/a2a/` (a2a_auth, a2a_basic, a2a_human_in_loop, a2a_root, a2a_state_forwarding), `contributing/samples/adk_team/` (adk_answering_agent, adk_documentation, adk_issue_formatting_agent, adk_issue_monitoring_agent, adk_knowledge_agent, adk_pr_agent, adk_pr_triaging_agent, adk_stale_agent), `contributing/samples/core/`, `contributing/samples/config/`, `contributing/samples/workflows/`, `contributing/samples/evaluation/`, `contributing/samples/tools/`, `contributing/samples/mcp/`, `contributing/samples/models/`, `contributing/samples/integrations/`, `contributing/samples/context_management/`, `contributing/samples/hitl/`, `contributing/samples/live/`, `contributing/samples/multi_agent/`, `contributing/samples/multimodal/`, `contributing/samples/patterns/`, `contributing/samples/plugins/`, `contributing/samples/managed_agent/`, `contributing/samples/environment_and_skills/`, `contributing/samples/code_execution/`, `contributing/samples/legacy_workflows/` (841 source files total per chunk header)
