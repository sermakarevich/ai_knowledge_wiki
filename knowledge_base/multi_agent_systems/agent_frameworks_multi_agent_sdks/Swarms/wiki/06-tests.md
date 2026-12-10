[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tests
**In one sentence:** The `tests/` tree is the offline-first verification harness for Swarms, covering agents, swarm structs, tools, utils, prompts, telemetry, and the CLI with pytest suites that mock or script every LLM and network seam.
## Key points
- The suite is organized into `agent/`, `structs/`, `tools/`, `utils/`, `communication/`, and `telemetry/` categories plus top-level files `test_comprehensive_test.py`, `test___init__.py`, and `requirements.txt` (tests/README.md:16, tests/README.md:22, tests/README.md:40, tests/README.md:69, tests/README.md:77, tests/README.md:92, tests/README.md:97).
- Tests run with `pip install -r requirements.txt` followed by `pytest`, per-category `pytest agent/`, `pytest structs/`, `pytest utils/`, `pytest tools/`, single-file `pytest structs/test_agent.py`, coverage `pytest --cov=swarms --cov-report=html`, verbose `pytest -v`, and debug `pytest --pdb` (tests/README.md:105, tests/README.md:110, tests/README.md:117, tests/README.md:121, tests/README.md:124, tests/README.md:127, tests/README.md:136, tests/README.md:141, tests/README.md:174, tests/README.md:179).
- Live-model tests require `OPENAI_API_KEY`, while most agent/loop/manager suites run fully offline by monkeypatching `Agent.call_llm`, stubbing `litellm.completion`, or serving HTTP via `httpx.MockTransport` with per-test `SWARMS_API_KEY` (tests/README.md:161, tests/agents/test_autonomous_loop.py:32, tests/agents/test_context_compressor.py:5, tests/agents/test_agent_marketplace_handler.py:9).
- Agent-behavior tests pin conversation semantics: `AgentJudge` reads its own prior verdict back as one `assistant` turn with strictly prefix-extending context (tests/agents/test_agent_judge.py:34, tests/agents/test_agent_judge.py:52), and `ReasoningDuo` gives the two agents distinct names and delivers the reasoner's output as a labelled turn (tests/agents/test_reasoning_duo.py:29, tests/agents/test_reasoning_duo.py:37).
- The `max_loops="auto"` autonomous-loop suite scripts `agent.call_llm` against a real `Agent` plus `AutonomousAgentLoop` to pin regressions #1962/#1963/#1964/#1966/#1752: tool errors re-enter the conversation, calls batched after `subtask_done` still execute, failed dependencies skip dependents, and `ContextCompressor.maybe_compress` runs on the auto path (tests/agents/test_autonomous_loop.py:12, tests/agents/test_autonomous_loop.py:41, tests/agents/test_autonomous_loop.py:49, tests/agents/test_autonomous_loop.py:59).
- Struct coverage pins orchestration plumbing: `AgentRearrange` validates flows such as `ResearchAgent -> WriterAgent -> ReviewerAgent`, fan-out `a, b, c`, and `output_type` values `all`/`final`/`list`/`dict` (tests/structs/test_agent_rearrange.py:24, tests/structs/test_agent_rearrange.py:64, tests/structs/test_agent_rearrange.py:212), and `TreeOfThoughts` asserts BFS/DFS search, beam pruning, voting, and `parse_tool_call` over every output shape (tests/agents/test_tree_of_thoughts.py:139, tests/agents/test_tree_of_thoughts.py:214, tests/agents/test_tree_of_thoughts.py:257).
- Boot, packaging, and CLI behavior are pinned without network: `test___init__.py` checks `swarms.__version__` exists, matches the installed distribution, is PEP 440-shaped, and falls back to `"unknown"` (tests/test___init__.py:11, tests/test___init__.py:16, tests/test___init__.py:22, tests/test___init__.py:59), `test_cli.py` checks `setup_argument_parser`/`route_command` with mocked handlers (tests/test_cli.py:66, tests/test_cli.py:186), and `test_bootup.py` imports `swarms` in a fresh interpreter to check `WORKSPACE_DIR` handling (tests/telemetry/test_bootup.py:51, tests/telemetry/test_bootup.py:57).
---
## Layout and runner
The README defines the suite's scope and layout (tests/README.md:9):

```text
This directory contains comprehensive tests for the Swarms framework, covering all major components including agents, workflows, tools, utilities, and more. (tests/README.md:11)
```

Core files and categories (tests/README.md:16, tests/README.md:22, tests/README.md:40, tests/README.md:69, tests/README.md:77, tests/README.md:92, tests/README.md:97):

| Path | Role |
|---|---|
| `test_comprehensive_test.py` | Main suite running all major components |
| `test___init__.py` | Package initialization tests |
| `requirements.txt` | Test dependencies (`swarms`, `pytest`, `matplotlib`, `loguru`) |
| `agent/` (`agents/` in tree) | Agent logging, YAML creation, LiteLLM/LLM args, tool agents, benchmarks |
| `structs/` | Agent, rearrange, workflows (sequential/concurrent/recursive/graph), groupchat, MoA, voting, spreadsheet, YAML models |
| `tools/` | `BaseTool`, output-string fixes, tool parsing, MCP support |
| `utils/` | Async completions, downloads, markdown display, docstring parsing, formatting, LiteLLM wrapper, math eval, metrics, PDF-to-text, try/except wrappers |
| `communication/` | `test_conversation.py` persistence |
| `telemetry/` | `test_user_utils.py` monitoring |

Run commands verbatim (tests/README.md:104, tests/README.md:110, tests/README.md:115, tests/README.md:130, tests/README.md:134, tests/README.md:140):

```bash
pip install -r requirements.txt (tests/README.md:106)
pytest (tests/README.md:112)
pytest agent/ (tests/README.md:118)
pytest structs/ (tests/README.md:121)
pytest utils/ (tests/README.md:124)
pytest tools/ (tests/README.md:127)
pytest test_comprehensive_test.py (tests/README.md:133)
pytest structs/test_agent.py (tests/README.md:136)
pytest --cov=swarms --cov-report=html (tests/README.md:141)
pytest -v (tests/README.md:174)
pytest --pdb (tests/README.md:179)
```

Test configuration (tests/README.md:160, tests/README.md:164, tests/README.md:170, tests/README.md:183):

| Setting | Value |
|---|---|
| `OPENAI_API_KEY` | Required API key for live tests |
| Requests per test | `20` |
| Concurrent requests | `5` |
| Logging | Loguru, console output |

## Agents (`tests/agents/`)
Offline strategy per file: no network, no real API key; the LLM seam is scripted.

`test_agent_judge.py` — context delivery for `AgentJudge` with `AgentJudge(agent_name="Judge", model_name="gpt-5.4", max_loops=max_loops)` and `monkeypatch.setattr(Agent, "call_llm", fake_call_llm)` (tests/agents/test_agent_judge.py:12, tests/agents/test_agent_judge.py:21):

```python
judge, calls = _judge(monkeypatch, max_loops=2)
judge.run(task="rate this answer") (tests/agents/test_agent_judge.py:38)
```

Asserts one prior verdict with `role == "assistant"`, strictly prefix-extending loop context, no `"Judge:"` flattened prose in `task`, and a single-loop single-message instruction (tests/agents/test_agent_judge.py:41, tests/agents/test_agent_judge.py:62, tests/agents/test_agent_judge.py:71, tests/agents/test_agent_judge.py:82).

`test_agent_marketplace_handler.py` — `AgentMarketplaceHandler` plus the `swarms.schemas.agent_errors` hierarchy, served entirely by `httpx.MockTransport` through the two seams `_client(timeout)` (GET/`fetch`) and `httpx.Client` (POST/`add_prompt`), with `SWARMS_API_KEY` set/unset per test and real `Agent(agent_name=..., model_name="gpt-4o-mini", persistent_memory=False, print_on=False)` construction but never `.run()` (tests/agents/test_agent_marketplace_handler.py:1, tests/agents/test_agent_marketplace_handler.py:9, tests/agents/test_agent_marketplace_handler.py:24, tests/agents/test_agent_marketplace_handler.py:32). Pins `check_api_key()`, `_headers()` (`Authorization: Bearer ...`, `Content-Type: application/json`), `fetch(prompt_id=...)` vs `fetch(name=...)` URL encoding, `prompt_id`-over-`name` precedence, `return_params_on=True/False` tuple-vs-dict returns, 404-returns-`None`, 500-raises-`HTTPStatusError`, and `timeout` forwarding (tests/agents/test_agent_marketplace_handler.py:141, tests/agents/test_agent_marketplace_handler.py:172, tests/agents/test_agent_marketplace_handler.py:190, tests/agents/test_agent_marketplace_handler.py:559, tests/agents/test_agent_marketplace_handler.py:580, tests/agents/test_agent_marketplace_handler.py:601, tests/agents/test_agent_marketplace_handler.py:647).

`test_autonomous_loop.py` — `max_loops="auto"` regression suite building a real `Agent(agent_name="AutoLoopTestAgent", model_name="gpt-4o-mini", max_loops="auto", persistent_memory=False, ...)` plus `AutonomousAgentLoop`, scripting `agent.call_llm` with canned tool-call sequences (tests/agents/test_autonomous_loop.py:28, tests/agents/test_autonomous_loop.py:60, tests/agents/test_autonomous_loop.py:104). Covers defects #1963 (tool errors re-reported, not discarded), #1964 (`subtask_done` no longer drops batched calls), #1966 (only `completed` satisfies dependents; unknown `step_id` dropped at plan time), #1962 (`maybe_compress` on the auto path), #1752 (budgets `MAX_PLANNING_ATTEMPTS`/`MAX_SUBTASK_ITERATIONS`/`MAX_SUBTASK_LOOPS` configurable, plus `TOOL_OUTPUT_CONTEXT_SHARE` capping and `_check_bash_command`/`_BASH_MAX_LENGTH` guards) (tests/agents/test_autonomous_loop.py:12, tests/agents/test_autonomous_loop.py:41, tests/agents/test_autonomous_loop.py:49, tests/agents/test_autonomous_loop.py:59, tests/agents/test_autonomous_loop.py:243).

`test_autoswarm_writer.py` — executes generated code and checks real `Agent`/`SwarmRouter` objects: helpers `_slugify`, `_format_value`, `_agent_var_name`, `write_autoswarm_file(config=config, task=task, output_path=path)`, sample agents Researcher/Analyst/Writer and `swarm_type="SequentialWorkflow"` (tests/agents/test_autoswarm_writer.py:1, tests/agents/test_autoswarm_writer.py:17, tests/agents/test_autoswarm_writer.py:29, tests/agents/test_autoswarm_writer.py:54).

`test_context_compressor.py` — `ContextCompressor(threshold=0.9, summarizer_temperature=None, summarizer_max_tokens=4000, summarizer_model=None)` with `usage_ratio`, `should_compress`, `_summarize`, `compress`, `maybe_compress`; `litellm.completion` mocked, filesystem only via `tmp_path` (tests/agents/test_context_compressor.py:1, tests/agents/test_context_compressor.py:56, tests/agents/test_context_compressor.py:87, tests/agents/test_context_compressor.py:127).

`test_llm_manager.py` — real `Agent(agent_name="TestAgent", model_name="gpt-4o-mini", persistent_memory=False, print_on=False, max_loops=1)` with hand-written `FakeLLM` (`run(task=None, img=None, **kwargs)`, `.stream`/`.temperature`, `.calls` log) and litellm-shaped `FakeChunk`/`FakeChoice`/`FakeDelta` streams; `build()` constructs a real offline `LiteLLM` (tests/agents/test_llm_manager.py:1, tests/agents/test_llm_manager.py:64, tests/agents/test_llm_manager.py:101, tests/agents/test_llm_manager.py:152). Pins `get_available_models()`, `get_current_model()`, `switch_to_next_model()`, `reset_model_index()`, `is_fallback_available()`, `build()` kwarg merging (`init_kwargs`, `additional_args`, `llm_args`), and `handle_fallback_execution` via monkeypatched `agent.run` (tests/agents/test_llm_manager.py:206, tests/agents/test_llm_manager.py:246, tests/agents/test_llm_manager.py:267, tests/agents/test_llm_manager.py:300, tests/agents/test_llm_manager.py:333, tests/agents/test_llm_manager.py:350).

`test_reasoning_duo.py` — `ReasoningDuo(model_names=["gpt-5.4", "gpt-5.4"], max_loops=max_loops)` with `Agent.call_llm` stubbed; asserts distinct `reasoning_agent.agent_name != main_agent.agent_name`, the main agent seeing `-reasoning-out`, own output as `assistant`, the task appearing exactly once, no `"Previous conversation context:"` flattening, and `batched_run` starting from an empty conversation (tests/agents/test_reasoning_duo.py:1, tests/agents/test_reasoning_duo.py:12, tests/agents/test_reasoning_duo.py:29, tests/agents/test_reasoning_duo.py:37, tests/agents/test_reasoning_duo.py:53, tests/agents/test_reasoning_duo.py:70, tests/agents/test_reasoning_duo.py:80, tests/agents/test_reasoning_duo.py:97).

`test_skills_manager.py` — real-filesystem skills (`tmp_path` + `SKILL.md` with YAML frontmatter via `_write_skill`), real `DynamicSkillsLoader` cosine matching, stubbed `litellm.completion`; pins `load_metadata()`, `build_prompt()`, `prompt_for_task(None)` static vs `prompt_for_task("...")` dynamic paths, `SKILLS_PROMPT_HEADER` appearing exactly once, and `skills_dir`/`skills_metadata`/`handle_skills` wiring on a real `Agent` (tests/agents/test_skills_manager.py:1, tests/agents/test_skills_manager.py:43, tests/agents/test_skills_manager.py:123, tests/agents/test_skills_manager.py:184, tests/agents/test_skills_manager.py:240).

`test_tree_of_thoughts.py` — `TreeOfThoughts(max_depth=3, max_workers=4)` against a `ScriptedModel` over `TREE`/`SCORES`; pins `parse_tool_call` across every output shape, `_TOOL_SCHEMAS` carrying no `$ref`/`$defs`, BFS beam (`search_algorithm="bfs", breadth=2`) vs DFS backtracking (`search_algorithm="dfs"`), `evaluation_strategy="vote"` relative scoring, `generation_strategy="sample"` dedupe, `max_expansions` caps, and `run()` returning the answer while recording the path (tests/agents/test_tree_of_thoughts.py:1, tests/agents/test_tree_of_thoughts.py:133, tests/agents/test_tree_of_thoughts.py:185, tests/agents/test_tree_of_thoughts.py:204, tests/agents/test_tree_of_thoughts.py:215, tests/agents/test_tree_of_thoughts.py:239, tests/agents/test_tree_of_thoughts.py:275).

## Structs (`tests/structs/`)
`test_agent.py` — constructor/run plumbing plus live-model behavior; offline fixtures use a `MockedLLM` whose `run(task)/arun(task)` echo the task, `_patched_agent`/`_flow` helpers, `stop_when_repeats`, `bulk_run`, `__call__`-to-`run()` delegation, and a `save()`/`load()` round trip restoring scalar config (`max_loops`, `agent_name`) while deliberately not round-tripping the live `Conversation` (tests/structs/test_agent.py:26, tests/structs/test_agent.py:44, tests/structs/test_agent.py:89, tests/structs/test_agent.py:127). Live sections pin `output_type` values `str`/`string`/`list`/`json`/`dict`/`yaml`, state/autosave files, `bulk_run`/`run_concurrent_tasks`, `update_system_prompt`/`update_max_loops`/`update_loop_interval`, stopping conditions, `arun`, sentiment/evaluator hooks, and `dynamic_temperature_enabled` (tests/structs/test_agent.py:64, tests/structs/test_agent.py:77, tests/structs/test_agent.py:99, tests/structs/test_agent.py:139, tests/structs/test_agent.py:176, tests/structs/test_agent.py:195, tests/structs/test_agent.py:211).

`test_agent_loader.py` — `AgentLoader(concurrent=True/False)` loading from markdown (frontmatter `name`/`description`/`model_name`/`temperature`/`max_loops`/`streaming_on`), multi-agent YAML, and CSV columns `agent_name,system_prompt,model_name,max_loops,autosave,dashboard,verbose,dynamic_temperature,saved_state_path,user_name,retry_attempts,context_length,return_step_meta,output_type,streaming` (tests/structs/test_agent_loader.py:104, tests/structs/test_agent_loader.py:42, tests/structs/test_agent_loader.py:65, tests/structs/test_agent_loader.py:92).

`test_agent_rearrange.py` — `AgentRearrange(agents=agents, flow="ResearchAgent -> WriterAgent -> ReviewerAgent", max_loops=1, ...)` with `add_agent`/`remove_agent`/`add_agents`, `validate_flow()` (`"not registered"` on unknown names), pure fan-out `"a, b, c"` and fan-out-then-aggregate `"a, b, c -> f"` shapes, `output_type` in `all`/`final`/`list`/`dict`, `set_custom_flow` restoring the prior flow on failure, and `explain(return_str=True)` plans (tests/structs/test_agent_rearrange.py:28, tests/structs/test_agent_rearrange.py:56, tests/structs/test_agent_rearrange.py:101, tests/structs/test_agent_rearrange.py:145, tests/structs/test_agent_rearrange.py:185, tests/structs/test_agent_rearrange.py:213, tests/structs/test_agent_rearrange.py:234).

Further struct suites follow the same offline-or-live pattern per file: `test_agent_registry.py`, `test_agent_router.py`, `test_async_subagent.py`, `test_auto_swarms_builder.py`, `test_batch_agent_execution.py`, `test_batched_grid_workflow.py`, `test_broadcast.py`, `test_check_models.py`, `test_component_ids.py`, `test_concurrent_workflow.py`, `test_conversation.py`, `test_cron_job.py`, `test_decision_model.py`, `test_execution_utils.py`, `test_forest_swarm.py`, `test_graph_workflow.py`, `test_groupchat.py`, `test_heavy_swarm.py`, `test_hierarchical_order_parser.py`, `test_hierarchical_swarm.py`, `test_i_agent.py`, `test_llm_council.py`, `test_majority_voting.py`, `test_mcp_deployer.py`, `test_moa.py`, `test_model_router.py`, `test_multi_agent_debate.py`, `test_multi_agent_router.py`, `test_one_on_one_debate.py`, `test_one_to_one.py`, `test_one_to_three.py`, `test_reasoning_agent_router.py`, `test_round_robin_swarm.py`, `test_safe_loading.py`, `test_self_moa_seq.py`, `test_sequential_workflow.py`, `test_social_algorithms.py`, `test_spreadsheet.py`, `test_swarm_architectures.py`, `test_swarm_router.py`, `test_swarming_architectures.py`, `test_transcript.py` (tests/README.md:43).

## Tools (`tests/tools/`)
`test_base_tool.py` pins `BaseTool` conversions and dispatch with a `sample_function(x: int, y: int)` plus a `TestModel(name: str, age: int, email: Optional[str])` (tests/tools/test_base_tool.py:9, tests/tools/test_base_tool.py:15):

```python
tool = BaseTool(function_map={"sample_function": sample_function}, verbose=True) (tests/tools/test_base_tool.py:29)
result = tool.execute_tool_by_name("sample_function", response) (tests/tools/test_base_tool.py:38)
```

Covering `func_to_dict`, `base_model_to_dict`, `detect_tool_input_type` (`"Pydantic"`/`"Dictionary"`/`"Function"`), `execute_tool_by_name`, `check_str_for_functions_valid`, `convert_funcs_into_tools`, and `multiple_functions_to_dict` (tests/tools/test_base_tool.py:20, tests/tools/test_base_tool.py:36, tests/tools/test_base_tool.py:48, tests/tools/test_base_tool.py:62, tests/tools/test_base_tool.py:78, tests/tools/test_base_tool.py:93, tests/tools/test_base_tool.py:103).

`test_dynamic_tool_loader.py` — `DynamicToolLoader(tools=[get_weather, send_email, read_csv])` with pure token-overlap matching; only `SEARCH_TOOL_NAME` is exposed until `run_search("weather")` loads `get_weather`, stopwords never match everything, and name matches outrank description matches (tests/tools/test_dynamic_tool_loader.py:1, tests/tools/test_dynamic_tool_loader.py:52, tests/tools/test_dynamic_tool_loader.py:61, tests/tools/test_dynamic_tool_loader.py:84). `test_mcp_manager.py` and `test_output_str_fix.py`/`test_parse_tools.py` cover MCP wiring, output-string fixes, and tool parsing; `mcp_test_server.py` is the local MCP fixture (tests/README.md:72).

## Utils (`tests/utils/`)
One file per helper family: `test_any_to_str.py`, `test_docstring_parser.py`, `test_formatter.py`, `test_litellm_output_tokens.py`, `test_litellm_temperature.py`, `test_litellm_usage.py`, `test_litellm_wrapper.py`, `test_loguru_logger.py`, `test_ssrf_url_guard.py`, `test_workspace_manager.py` (tests/README.md:79). They pin dependency-light behavior such as docstring parsing, text formatting, LiteLLM token/temperature/usage accounting, logger setup, URL-guard rejections, and workspace resolution (tests/README.md:80).

## Prompts (`tests/prompts/`)
`test_agent_system_prompts.py` pins that `AGENT_SYSTEM_PROMPT_3` carries no timestamp while `build_agent_system_prompt()` appends the clock at call time (tests/prompts/test_agent_system_prompts.py:16, tests/prompts/test_agent_system_prompts.py:20):

```python
monkeypatch.setattr(prompt_module, "get_time", lambda: f"Current date and time: {value}\n") (tests/prompts/test_agent_system_prompts.py:8)
```

`test_autonomous_agent_prompt.py` pins `get_autonomous_agent_prompt()` and `get_autonomous_agent_prompt_with_context(agent_name="Scout")` rendering `"Time: Current date and time: ..."` and `"You are Scout, an elite autonomous agent"` from the same clock (tests/prompts/test_autonomous_agent_prompt.py:12, tests/prompts/test_autonomous_agent_prompt.py:22).

## Telemetry (`tests/telemetry/`)
`test_bootup.py` imports `swarms` in a fresh interpreter (`subprocess.run([sys.executable, "-c", PROBE], cwd=..., env=...)`) and asserts an exported `WORKSPACE_DIR` survives import with `log_dir == <workspace>/logs`, an unset value defaults to an absolute `agent_workspace` under the cwd, a relative value is left alone, and an unusable (file/unwritable) value degrades to a usable fallback instead of breaking the import (tests/telemetry/test_bootup.py:21, tests/telemetry/test_bootup.py:51, tests/telemetry/test_bootup.py:62, tests/telemetry/test_bootup.py:73, tests/telemetry/test_bootup.py:81). `test_telemetry.py` covers OpenTelemetry end to end (`capture_run`, `capture_error`, `trace_run`, `capture_init`, payload schema, disabled path) (tests/telemetry/test_telemetry.py:1).

## Top-level suites and requirements
`test___init__.py` pins packaging metadata (tests/test___init__.py:11):

```python
assert swarms.__version__ == version("swarms") (tests/test___init__.py:16)
assert swarms.__getattr__("__version__") == "unknown" (tests/test___init__.py:59)
```

covering existence, installed-distribution match, PEP 440 shape, `dir()` advertisement, `AttributeError` for unknown attributes, caching in `vars(swarms)`, and the absent-distribution fallback (tests/test___init__.py:11, tests/test___init__.py:16, tests/test___init__.py:22, tests/test___init__.py:28, tests/test___init__.py:36, tests/test___init__.py:43, tests/test___init__.py:59).

`test_cli.py` builds `argparse.Namespace` defaults (`command="agent"`, `yaml_file="agents.yaml"`, `model_name="gpt-4o"`, `temperature=0.5`, `context_length=4096`, `retry_attempts=3`) and pins `setup_argument_parser` commands (`init`, `onboarding`, `get-api-key`, `check-login`, `run-agents`, `load-markdown`, `agent`, `chat`, `upgrade`, `autoswarm`, `setup-check`, `llm-council`, `heavy-swarm`) plus `route_command` dispatch with mocked handlers (tests/test_cli.py:19, tests/test_cli.py:66, tests/test_cli.py:79, tests/test_cli.py:186). `test_main_features.py`, `test_prompt_caching.py`, and `test_streaming_timing.py` cover headline features, caching, and streaming latency (tests/test___init__.py:1).

`requirements.txt` verbatim (tests/requirements.txt:1):

```text
swarms
pytest
matplotlib
loguru
psutil
pyyaml
python-dotenv
rich
pydantic
numpy
pandas
openpyxl
seaborn
requests
swarms-memory (tests/requirements.txt:1)
```

Truncated in chunk: most suites over ~100 lines are cut mid-body with `(truncated, N more characters)` markers — including `test_agent_marketplace_handler.py`, `test_autonomous_loop.py`, `test_autoswarm_writer.py`, `test_context_compressor.py`, `test_llm_manager.py`, `test_skills_manager.py`, `test_tree_of_thoughts.py`, `test_agent.py`, `test_agent_loader.py`, `test_agent_rearrange.py`, `test_telemetry.py`, `test_cli.py`, `test_dynamic_tool_loader.py`, and the remaining `structs/`/`tools/`/`utils/` suites — so only the shown excerpts are claimed above.

**Covers:** `tests/README.md`, `tests/requirements.txt`, `tests/test___init__.py`, `tests/test_cli.py`, `tests/test_main_features.py`, `tests/test_prompt_caching.py`, `tests/test_streaming_timing.py`, `tests/agents/test_agent_judge.py`, `tests/agents/test_agent_marketplace_handler.py`, `tests/agents/test_autonomous_loop.py`, `tests/agents/test_autoswarm_writer.py`, `tests/agents/test_context_compressor.py`, `tests/agents/test_llm_manager.py`, `tests/agents/test_reasoning_duo.py`, `tests/agents/test_skills_manager.py`, `tests/agents/test_tree_of_thoughts.py`, `tests/prompts/test_agent_system_prompts.py`, `tests/prompts/test_autonomous_agent_prompt.py`, `tests/structs/test_agent.py`, `tests/structs/test_agent_loader.py`, `tests/structs/test_agent_rearrange.py`, `tests/structs/test_agent_registry.py`, `tests/structs/test_agent_router.py`, `tests/structs/test_async_subagent.py`, `tests/structs/test_auto_swarms_builder.py`, `tests/structs/test_batch_agent_execution.py`, `tests/structs/test_batched_grid_workflow.py`, `tests/structs/test_broadcast.py`, `tests/structs/test_check_models.py`, `tests/structs/test_component_ids.py`, `tests/structs/test_concurrent_workflow.py`, `tests/structs/test_conversation.py`, `tests/structs/test_cron_job.py`, `tests/structs/test_decision_model.py`, `tests/structs/test_execution_utils.py`, `tests/structs/test_forest_swarm.py`, `tests/structs/test_graph_workflow.py`, `tests/structs/test_groupchat.py`, `tests/structs/test_heavy_swarm.py`, `tests/structs/test_hierarchical_order_parser.py`, `tests/structs/test_hierarchical_swarm.py`, `tests/structs/test_i_agent.py`, `tests/structs/test_llm_council.py`, `tests/structs/test_majority_voting.py`, `tests/structs/test_mcp_deployer.py`, `tests/structs/test_moa.py`, `tests/structs/test_model_router.py`, `tests/structs/test_multi_agent_debate.py`, `tests/structs/test_multi_agent_router.py`, `tests/structs/test_one_on_one_debate.py`, `tests/structs/test_one_to_one.py`, `tests/structs/test_one_to_three.py`, `tests/structs/test_reasoning_agent_router.py`, `tests/structs/test_round_robin_swarm.py`, `tests/structs/test_safe_loading.py`, `tests/structs/test_self_moa_seq.py`, `tests/structs/test_sequential_workflow.py`, `tests/structs/test_social_algorithms.py`, `tests/structs/test_spreadsheet.py`, `tests/structs/test_swarm_architectures.py`, `tests/structs/test_swarm_router.py`, `tests/structs/test_swarming_architectures.py`, `tests/structs/test_transcript.py`, `tests/telemetry/test_bootup.py`, `tests/telemetry/test_telemetry.py`, `tests/tools/mcp_test_server.py`, `tests/tools/test_base_tool.py`, `tests/tools/test_dynamic_tool_loader.py`, `tests/tools/test_mcp_manager.py`, `tests/tools/test_output_str_fix.py`, `tests/tools/test_parse_tools.py`, `tests/utils/test_any_to_str.py`, `tests/utils/test_docstring_parser.py`, `tests/utils/test_formatter.py`, `tests/utils/test_litellm_output_tokens.py`, `tests/utils/test_litellm_temperature.py`, `tests/utils/test_litellm_usage.py`, `tests/utils/test_litellm_wrapper.py`, `tests/utils/test_loguru_logger.py`, `tests/utils/test_ssrf_url_guard.py`, `tests/utils/test_workspace_manager.py`
