> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** `examples/` is the runnable showcase for the Swarms framework, with 866 demo sources covering single agents, multi-agent patterns, tools, MCP, models, and per-release changelog reproductions.
## Key points
- `examples/` contains 866 source files whose top index `examples/README.md` declares the directory holds comprehensive capability and use-case demos for multi-agent, single-agent, tools, and integrations (examples/README.md:9-12).
- `examples/multi_agent/` showcases advanced patterns including rearrangement, Auto Swarm Builder, batched/concurrent workflows, councils, debates, elections, forest/heavy/hierarchical swarms, graph workflows, group chats, majority voting, orchestration, sequential workflows, simulations, spreadsheet swarms, and routing (examples/README.md:19-53).
- `examples/single_agent/` separates first runs (`getting_started/simple_agent.py`, `getting_started/interactive.py`), capabilities (`tools/`, `skills/`, `rag/`, `vision/`, `streaming/`, `prompt_caching/`), reasoning, autonomy (`autonomous_agents/`, `handoffs/`), integrations, demos, and utils, with model/provider samples moved to `models/` (examples/README.md:60-76).
- `examples/tools/` demonstrates agent-as-tools, browser automation, Claude/Exa/Firecrawl integrations, base-tool schemas, multi-tool use, and Stagehand UI automation (examples/tools/:83-112).
- `examples/mcp/` is split into `agents/` (give an agent tools from a server), `servers/` (build a server), `client/` (call MCP directly), and `mcp_deployer/` (serve an agent/swarm as a server), starting from `mcp_url="https://mcp.deepwiki.com/mcp"` with no manual wiring (examples/mcp/README.md:30-35, examples/mcp/README.md:42-46).
- `examples/changelogs/` provides standalone per-release reproductions for `880_update_changelog_examples/`, `v11_update/`, `v12_update/`, `v13/`, `v14-zena/`, and `v9_examples/`, each mapping one file to one feature such as `marketplace_prompt_id`, `SwarmRouter(swarm_type="RoundRobin")`, `GraphWorkflow(backend="rustworkx")`, `AgentRearrange(flow=...)`, `SpreadSheetSwarm(autosave=True)`, `ModelRouter`, `SelfMoASeq`, voice agents, `DebateWithJudge`, and `CouncilAsAJudge` (examples/changelogs/880_update_changelog_examples/01_marketplace_prompt_fetching.py:165-170, examples/changelogs/880_update_changelog_examples/02_round_robin_swarm_routing.py:203-209, examples/changelogs/880_update_changelog_examples/03_graph_workflow_rustworkx.py:252-260).
- `examples/cli/`, `examples/decision_models/`, `examples/models/`, `examples/reasoning_agents/`, `examples/utils/`, and `examples/guides/` cover shell invocations (`swarms setup-check`, `swarms agent`, `swarms autoswarm`), `DecisionModel(model_name="jev-latest")` judging, provider-specific model samples, and long-form guides/demos, but many large files in these trees were truncated in the source chunk and are listed under Truncation notes rather than summarized (examples/cli/01_setup_check.sh:5229, examples/decision_models/calibrated_ensemble_judge.py:5816, examples/cli/README.md:5406-5480).
---
## Overview index (`examples/README.md`)
The root index defines four groups: Multi-Agent Systems, Single Agent Systems, Tools & Integrations, and API & Protocols (Swarms API + MCP) (examples/README.md:15-134).
Verbatim table rows:
```
| [multi_agent/](multi_agent/) | Advanced multi-agent patterns including agent rearrangement, auto swarm builder (ASB), batched workflows, caching, concurrent processing, councils, debates, elections, forest swarms, graph workflows, group chats, heavy swarms, hierarchical swarms, LLM council, majority voting, orchestration examples, paper implementations, sequential workflows, social algorithms, simulations, spreadsheet examples, swarm routing, and utilities |
| [single_agent/getting_started/simple_agent.py](single_agent/getting_started/simple_agent.py) | Basic single agent example |
| [tools/agent_as_tools.py](tools/agent_as_tools.py) | Using agents as tools |
| [swarms_api/client_example.py](swarms_api/client_example.py) | API client example |
| [mcp/agents/01_deepwiki_repo_qa.py](mcp/agents/01_deepwiki_repo_qa.py) | Quickstart: agent + DeepWiki, no API key needed |
```
(examples/README.md:19-21, examples/README.md:61-84, examples/README.md:122-136)
## Multi-agent showcases (`examples/multi_agent/`, `examples/changelogs/880_update_changelog_examples/`)
Covers `agent_rearrange_examples/`, `asb/`, `caching_examples/`, `concurrent_examples/`, `council/`, `debate_examples/`, `election_swarm_examples/`, `forest_swarm_examples/`, `graphworkflow_examples/`, `groupchat/`, `heavy_swarm_examples/`, `hiearchical_swarm/`, `majority_voting/`, `moa_examples/`, `orchestration_examples/`, `sequential_workflow/`, `simulations/`, `spreadsheet_examples/`, `swarm_router/`, `swarms_api_examples/` (examples/README.md:23-53).
Verbatim minimal patterns:
```python
agent = Agent(model_name="gpt-5.4", marketplace_prompt_id="6d165e47-1827-4abe-9a84-b25005d8e3b4", max_loops="auto", streaming_on=True, interactive=True,)
```
(examples/changelogs/880_update_changelog_examples/01_marketplace_prompt_fetching.py:165-171)
```python
swarm = SwarmRouter(name="Research-Analysis-Strategy-Swarm", agents=[researcher, analyst, strategist], swarm_type="RoundRobin", max_loops=1, verbose=True,)
```
(examples/changelogs/880_update_changelog_examples/02_round_robin_swarm_routing.py:203-209)
```python
workflow = GraphWorkflow(name="Research-Analysis-Pipeline", backend="rustworkx", verbose=True,)
workflow.add_nodes([research_agent, analysis_agent, synthesis_agent])
workflow.add_edge("ResearchAgent", "AnalysisAgent")
workflow.add_edge("AnalysisAgent", "SynthesisAgent")
```
(examples/changelogs/880_update_changelog_examples/03_graph_workflow_rustworkx.py:252-260)
```python
rearrange_system = AgentRearrange(agents=[researcher, writer, reviewer], flow="researcher -> writer, reviewer", max_loops=1, team_awareness=True,)
```
(examples/changelogs/880_update_changelog_examples/04_agent_rearrange.py:304-309)
```python
swarm_rearrange = SwarmRearrange(swarms=[swarm1, swarm2], flow="Swarm1 -> Swarm2", max_loops=1,)
```
(examples/changelogs/880_update_changelog_examples/05_swarm_rearrange.py:373-377)
```python
swarm = SpreadSheetSwarm(name="Market-Analysis-Swarm", description="A swarm of specialized financial analysis agents", agents=[market_researcher, financial_analyst, risk_assessor], max_loops=1, autosave=True,)
```
(examples/changelogs/880_update_changelog_examples/06_spreadsheet_swarm.py:419-425)
| Parameter | Example value | Source |
|---|---|---|
| `marketplace_prompt_id` | `"6d165e47-1827-4abe-9a84-b25005d8e3b4"` | examples/changelogs/880_update_changelog_examples/01_marketplace_prompt_fetching.py:167 |
| `swarm_type` | `"RoundRobin"` | examples/changelogs/880_update_changelog_examples/02_round_robin_swarm_routing.py:206 |
| `backend` | `"rustworkx"` | examples/changelogs/880_update_changelog_examples/03_graph_workflow_rustworkx.py:254 |
| `flow` | `"researcher -> writer, reviewer"` / `"Swarm1 -> Swarm2"` | examples/changelogs/880_update_changelog_examples/04_agent_rearrange.py:302, examples/changelogs/880_update_changelog_examples/05_swarm_rearrange.py:371 |
| `autosave` | `True` | examples/changelogs/880_update_changelog_examples/06_spreadsheet_swarm.py:424 |
## Agent management and evaluation (`ModelRouter`, `SelfMoASeq`, `DebateWithJudge`, `CouncilAsAJudge`)
```python
router = ModelRouter(max_tokens=4000, temperature=0.5, max_workers=10,)
```
(examples/changelogs/880_update_changelog_examples/07_model_router.py:446-450)
```python
self_moa = SelfMoASeq(model_name="gpt-5.4", temperature=0.7, window_size=6, reserved_slots=3, num_samples=10, max_loops=5, verbose=True,)
```
(examples/changelogs/880_update_changelog_examples/08_self_moa_seq.py:478-486)
```python
debate = DebateWithJudge(preset_agents=True, max_loops=3, verbose=True,)
```
(examples/changelogs/880_update_changelog_examples/12_debate_with_judge.py:683-687)
```python
council = CouncilAsAJudge(name="Evaluation-Council", description="Evaluates responses across multiple dimensions", model_name="gpt-5.4", max_loops=1,)
```
(examples/changelogs/880_update_changelog_examples/13_council_as_judge.py:708-713)
| Parameter | Meaning in example | Source |
|---|---|---|
| `max_tokens`, `temperature`, `max_workers` | Router budget/concurrency | examples/changelogs/880_update_changelog_examples/07_model_router.py:447-449 |
| `window_size`, `reserved_slots`, `num_samples` | Sequential MoA sampling/windowing | examples/changelogs/880_update_changelog_examples/08_self_moa_seq.py:481-483 |
| `preset_agents`, `max_loops` | Debate shortcut + refinement loops | examples/changelogs/880_update_changelog_examples/12_debate_with_judge.py:684-685 |
## Voice agents (`09-11` changelog series)
Single voice uses `StreamingTTSCallback(voice="onyx", model="openai/tts-1")` with `streaming_on=True, streaming_callback=tts_callback` (examples/changelogs/880_update_changelog_examples/09_single_voice_agent.py:508-520). Multi-agent debate assigns `voice="onyx"` to Socrates and `voice="nova"` to Simone and formats history via `history_output_formatter(conversation.get_history(), "str-all-except-first")` (examples/changelogs/880_update_changelog_examples/10_multi_agent_voice_debate.py:548-583). Hierarchical voice wires four callbacks (`onyx`, `nova`, `alloy`, `echo`) into `HierarchicalSwarm(name="Voice-Hierarchical-Swarm", director=director_agent, workers=[research_agent, analysis_agent, strategy_agent], max_loops=2)` (examples/changelogs/880_update_changelog_examples/11_hierarchical_voice_swarm.py:602-662).
## Versioned feature examples (`v11_update/`, `v12_update/`, `v13/`, `v14-zena/`)
- `v11_update/` shows `AdvisorSwarm(executor_model_name="claude-sonnet-4-6", advisor_model_name="claude-opus-4-6", max_advisor_uses=3, max_loops=5)`, `AgentRearrange.batch_run(tasks=[...], batch_size=10)`, `Conversation(cache_enabled=True)`, `load_swarms_env()`, `GraphWorkflow(checkpoint_dir="./checkpoints", checkpoint_interval=5)`, `HeavySwarm(model_name="xai/grok-4-0709", num_agents=16)`, `HierarchicalSwarm(parallel_execution=True, agent_as_judge=True, director_temperature=1.0, planning_enabled=False)`, `PlannerGeneratorEvaluator(score_threshold=0.8, max_retries=3, shared_file_path="./workspace/pge_shared.md")`, and `SequentialWorkflow(drift_detection=True, drift_threshold=0.75, drift_model="claude-sonnet-4-5")` (examples/changelogs/v11_update/advisor_swarm_basic.py:1317-1322, examples/changelogs/v11_update/agent_rearrange_batch_run.py:1376-1385, examples/changelogs/v11_update/conversation_cache_example.py:1414-1422, examples/changelogs/v11_update/env_loading_example.py:1429-1432, examples/changelogs/v11_update/graph_workflow_checkpoint.py:1440-1450, examples/changelogs/v11_update/heavy_swarm_16_agents.py:1483-1486, examples/changelogs/v11_update/hierarchical_swarm_example.py:1529-1537, examples/changelogs/v11_update/planner_generator_evaluator_basic.py:1551-1558, examples/changelogs/v11_update/sequential_workflow_drift_detection.py:1637-1642).
- `v12_update/` shows `Agent(persistent_memory=True/False, context_compression=True/False, context_length=8000)`, `Conversation(workspace_dir=workspace)` with `compact(summary=..., summary_role="System")`, `GraphWorkflow.run(task=..., on_node_complete=..., streaming_callback=...)`, `agent.arun_stream(task)`, and `agent.run(task=None)` for `interactive=True` REPL (examples/changelogs/v12_update/01_persistent_memory.py:2523-2551, examples/changelogs/v12_update/02_context_compression.py:2568-2596, examples/changelogs/v12_update/04_conversation_memory_compact.py:2653-2698, examples/changelogs/v12_update/05_graph_workflow_callbacks.py:2781-2789, examples/changelogs/v12_update/06_arun_stream.py:2818-2843, examples/changelogs/v12_update/07_interactive_mode.py:2875-2891).
- `v13/` shows `GroupChat(agents=[optimist, pessimist], max_loops=10, threshold=0.5, idle_timeout=8.0)`, `GraphWorkflow(max_parallel_nodes=4)` with `Node.from_subgraph(inner)` and `validate(raise_on_error=True)`, `SequentialWorkflow.run_stream(..., with_events=True)` yielding `agent_start`/`token`/`agent_end`, `AgentRearrange(flow="A, B, C")` with `explain()`, `RoundRobinSwarm(verbose=True)`, and `HeavySwarm(variant="heavy")` (examples/changelogs/v13/groupchat_self_selecting_example.py:4387-4395, examples/changelogs/v13/graph_workflow_composition_example.py:4340-4354, examples/changelogs/v13/sequential_workflow_streaming_example.py:4471-4484, examples/changelogs/v13/agent_rearrange_flow_example.py:4260-4272, examples/changelogs/v13/round_robin_rotation_example.py:4440-4443, examples/changelogs/v13/heavy_swarm_variant_example.py:4412-4414).
- `v14-zena/` shows `os.environ["SWARMS_TELEMETRY_ON"]="false"`, `Agent(mcp_url="http://localhost:8000/mcp")` vs `mcp_urls=[...]` with `mcp_authorization_token`, `mcp_headers`, `mcp_timeout`, `AutoAgentBuilder(max_agents=3, return_dict=True)` vs `num_agents=5`, `AuctionSwarm(top_k=1, scoring="confidence_per_cost")`, `GroupChat(threshold=0.6, recency_penalty=0.3, recency_window=1, auto_equip=True)`, `HierarchicalSwarm(max_agent_retries=2, max_reassignment_attempts=1, director_temperature=0.2)`, `ConcurrentWorkflow(on_error="store", max_workers=8)`, and `AgentLoader().load_agents_from_csv("agents.csv")` (examples/changelogs/v14-zena/01_opentelemetry_tracing.py:4542-4553, examples/changelogs/v14-zena/03_mcp_manager.py:4625-4644, examples/changelogs/v14-zena/04_auto_agent_builder.py:4688-4704, examples/changelogs/v14-zena/05_auction_swarm.py:4733-4745, examples/changelogs/v14-zena/06_groupchat_turn_based.py:4782-4790, examples/changelogs/v14-zena/07_hierarchical_swarm_recovery.py:4825-4842, examples/changelogs/v14-zena/10_concurrent_workflow_on_error.py:4915-4919, examples/changelogs/v14-zena/13_agent_loader_csv.py:5008-5011).
## Single-agent, tools, and MCP (`examples/single_agent/`, `examples/tools/`, `examples/mcp/`)
Single-agent index entries point to `getting_started/simple_agent.py`, `getting_started/interactive.py`, `capabilities/tools/`, `capabilities/skills/`, `capabilities/rag/`, `capabilities/vision/`, `capabilities/streaming/`, `capabilities/prompt_caching/`, `reasoning/`, `autonomy/autonomous_agents/`, `autonomy/handoffs/`, `integrations/marketplace/`, `demos/`, and `utils/` (examples/README.md:60-76). Tools index points to `agent_as_tools.py`, `browser_use_as_tool.py`, `exa_search_agent.py`, `firecrawl_agents_example.py`, `base_tool_examples/`, `multii_tool_use/`, and `stagehand/` with `1_stagehand_wrapper_agent.py` through `4_stagehand_multi_agent_workflow.py` (examples/README.md:84-112). MCP quickstart is:
```python
agent = Agent(agent_name="DeepWiki-Agent", model_name="gpt-4o-mini", mcp_url="https://mcp.deepwiki.com/mcp", max_loops=1,)
agent.run("What is the swarms framework? Use the deepwiki tools on kyegomez/swarms.")
```
(examples/mcp/README.md:42-49)
with folder routing `agents/` (give agent tools), `servers/` (build a server), `client/` (use `MCPManager` without an agent), `mcp_deployer/` (serve an agent/swarm as a server with auth) (examples/mcp/README.md:30-35).
## CLI, decision models, models, guides, utils
CLI scripts are one-command wrappers: `swarms setup-check`, `swarms onboarding`, `swarms get-api-key`, `swarms check-login`, `swarms agent --name ... --task ... --model-name "gpt-5.4"`, `swarms run-agents --yaml-file agents.yaml`, `swarms load-markdown --markdown-path ./agents/`, `swarms llm-council --task ...`, `swarms heavy-swarm --task ...`, `swarms autoswarm --task ...`, `swarms features`, `swarms help`, `swarms auto-upgrade`, `swarms book-call` (examples/cli/01_setup_check.sh:5229, examples/cli/02_onboarding.sh:5238, examples/cli/03_get_api_key.sh:5250, examples/cli/04_check_login.sh:5261, examples/cli/05_create_agent.sh:5273-5278, examples/cli/06_run_agents_yaml.sh:5289, examples/cli/07_load_markdown.sh:5300, examples/cli/08_llm_council.sh:5311, examples/cli/09_heavy_swarm.sh:5322, examples/cli/10_autoswarm.sh:5333, examples/cli/11_features.sh:5344, examples/cli/12_help.sh:5355, examples/cli/13_auto_upgrade.sh:5365, examples/cli/14_book_call.sh:5376). Decision-model comparison uses `DecisionModel(model_name="jev-latest")`, a four-model `ENSEMBLE` (`gpt-5.4-mini`, `claude-sonnet-5-5`, `gemini/gemini-3.5-flash`, `openrouter/deepseek/deepseek-chat`), `WEIGHTS={accuracy:0.45, clarity:0.25, example:0.2, within_limit:0.1}`, and `run_agents_concurrently(agents=agents, task=TASK, return_agent_output_dict=True)` (examples/decision_models/calibrated_ensemble_judge.py:5630-5810).
## Truncation notes
The chunk explicitly marks the following files as truncated, so their full contents are not grounded here and are not summarized beyond their headers: `examples/README.md`; `examples/changelogs/880_update_changelog_examples/README.md`; `examples/changelogs/v11_update/v11.md`; `examples/changelogs/v11_update/v11_blog.md`; `examples/changelogs/v11_update/v11_changelog.md`; `examples/changelogs/v12_update/byzantine_consensus.py`; `examples/changelogs/v13/CHANGELOG.md`; `examples/guides/agentsh_implementation/agentsh.py`; `examples/guides/demos/apps/hiring_swarm.py`; `examples/guides/demos/apps/smart_database_swarm.py`; `examples/guides/demos/crypto/swarms_coin_multimarket.py`; `examples/guides/demos/cuda_swarm.py`; `examples/guides/demos/legal/legal_swarm.py`; `examples/guides/demos/medical/medical_analysis_agent_rearrange.md`; `examples/guides/demos/medical/medical_coding_report.md`; `examples/guides/demos/medical/medical_diagnosis_report.md`; `examples/guides/demos/science/materials_science_agents.py`; `examples/guides/demos/science/open_scientist.py`; `examples/guides/demos/synthetic_data/profession_sim/profession_persona_generator.py` plus its `.csv`/`.json` progress files; `examples/guides/fairy_swarm/fairy_swarm.py`; `examples/guides/graphworkflow_guide/comprehensive_demo.py`; `examples/guides/graphworkflow_guide/graph_workflow_technical_guide.md`; `examples/guides/graphworkflow_guide/quick_start_guide.py`; `examples/multi_agent/alternate_debates/test_alternate_debates.py`; `examples/multi_agent/graphworkflow_examples/advanced_graph_workflow.py`; `examples/multi_agent/graphworkflow_examples/rustworkx_examples/test_graph_workflow_rustworkx.py`; `examples/multi_agent/hierarchical_swarm/hiearchical_examples/advanced_hierarchical_swarm_examples.py`; `examples/multi_agent/paper_implementations/long_agent.py`; `examples/multi_agent/simulations/agent_map/agent_map_simulation.py`; `examples/multi_agent/simulations/euroswarm_parliament/README.md`; `examples/multi_agent/skill_orchestra_examples/skill_orchestra.py`; `examples/multi_agent/social_algorithms_examples/adaptive_workflow_algorithm_example.py`; `examples/single_agent/capabilities/streaming/test_agent_streaming_and_loop.py`; and `examples/single_agent/capabilities/tools/multi_tool_usage_agent.py`.
**Covers:** `examples/README.md`, `examples/multi_agent/`, `examples/single_agent/`, `examples/tools/`, `examples/mcp/agents/` + `examples/mcp/client/` + `examples/mcp/servers/` + `examples/mcp/mcp_deployer/`, `examples/models/`, `examples/cli/`, `examples/decision_models/`, `examples/reasoning_agents/`, `examples/utils/`, `examples/guides/`, `examples/changelogs/880_update_changelog_examples/` + `examples/changelogs/v9_examples/` + `examples/changelogs/v11_update/` + `examples/changelogs/v12_update/` + `examples/changelogs/v13/` + `examples/changelogs/v14-zena/`
