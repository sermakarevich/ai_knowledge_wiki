---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: kyegomez/swarms

### Q1. What is the Agent primitive in Swarms, and when should `max_loops="auto"` be used instead of a fixed count?
> [!tip]- Answer
> An Agent is the fundamental building block of a swarm, an autonomous entity powered by an LLM plus tools plus memory. Setting `max_loops="auto"` lets the agent decide when the task is complete instead of halting after a fixed number of iterations. Use auto for open-ended research or write-review-revise loops, and fixed counts for latency- or cost-sensitive production pipelines. See [[wiki/01-overview|Overview]].

### Q2. How does MCP integration work in both directions in Swarms?
> [!tip]- Answer
> An agent becomes MCP-enabled by setting `mcp_url` or `mcp_urls`, which automatically gives it tools from an MCP server with no manual wiring. In reverse, `MCPDeployer` turns any agent or swarm into an MCP server where each target becomes one tool, guarded by static API keys, a custom auth callable, or a TokenVerifier. A server with no auth configured refuses to start unless `allow_anonymous=True` is passed. See [[wiki/01-overview|Overview]].

### Q3. How do ownership, contributions, and releases work in the `.github/` setup?
> [!tip]- Answer
> `CODEOWNERS` assigns `@kyegomez` as default owner for all paths including supply-chain, telemetry, and tool-execution surfaces, and funding enables only `github: [kyegomez]`. Contributors must fill the PR template, run `make format`, `make lint`, and `make test`, and add a test plus example notebook for new integrations. Releases happen only on a merged master PR touching `pyproject.toml` with the `release` label, then build, tag, and publish via Poetry. See [[wiki/02-github|.github]].

### Q4. What does the `examples/` tree demonstrate, and how are per-release features reproduced?
> [!tip]- Answer
> The tree holds 866 demo sources split into multi-agent patterns, single-agent starters and capabilities, tools, MCP, models, CLI, and decision models. The `changelogs/` folders give one file per feature, such as `marketplace_prompt_id`, `SwarmRouter(swarm_type="RoundRobin")`, `GraphWorkflow(backend="rustworkx")`, `AgentRearrange(flow=...)`, and `SpreadSheetSwarm(autosave=True)`. The MCP quickstart points an agent at `mcp_url="https://mcp.deepwiki.com/mcp"` with no API key needed. See [[wiki/03-examples|Examples]].

### Q5. What do the `scripts/` Docker packaging and environment setup automate?
> [!tip]- Answer
> The multi-stage `Dockerfile` builds on `python:3.11-slim-bullseye` with UV, copies `/opt/venv` into a slim image, runs as a non-root `swarms` user, and healthchecks with a `swarms` import. Compose defines `swarms`, `swarms-dev`, and `swarms-api` services, while Docker CI splits into build-on-master, PR test with `test_docker.py` plus image-size report, and multi-platform publish. `setup.sh` enforces Python 3.10+, installs Poetry, runs `poetry install --with dev,lint,test`, and creates a `.env` template. See [[wiki/04-scripts|Scripts]].

### Q6. What is the `Agent` loop in the `swarms/` package, and how do `SequentialWorkflow` and `ConcurrentWorkflow` differ?
> [!tip]- Answer
> `class Agent` in `swarms/structs/agent.py` connects LLMs with tools and long-term memory through `LLMManager`, `ToolManager`, `AutonomousAgentLoop`, `ContextCompressor`, and `SkillsManager`. `SequentialWorkflow` chains agents in order with an optional collab preamble, autosave workspace, and drift-judge reruns. `ConcurrentWorkflow` fans the same task out over a `ThreadPoolExecutor` capped at 32 agents with `on_error` of `store` or `raise`. See [[wiki/05-swarms|Swarms]].

### Q7. How does `SwarmRouter` select a topology, and what does its config carry?
> [!tip]- Answer
> `SwarmRouter` is a string-dispatched factory over a `SwarmType` literal covering `AgentRearrange`, `SequentialWorkflow`, `ConcurrentWorkflow`, `GroupChat`, `HierarchicalSwarm`, `MajorityVoting`, `RoundRobin`, and others. Its config carries `name`, `description`, `swarm_type`, `rearrange_flow`, `multi_agent_collab_prompt`, `fallback_swarms`, and `task`. Only `SequentialWorkflow` and `AgentRearrange` receive the collaboration preamble. See [[wiki/05-swarms|Swarms]].

### Q8. How does the `tests/` suite stay offline-first while pinning agent and orchestration behavior?
> [!tip]- Answer
> Most suites script the LLM seam by monkeypatching `Agent.call_llm`, stubbing `litellm.completion`, or serving HTTP via `httpx.MockTransport`, with only live-model tests requiring `OPENAI_API_KEY`. The autonomous-loop suite pins regressions for tool-error re-entry, batched calls after `subtask_done`, dependency skipping, and compression on the auto path. Struct suites validate `AgentRearrange` flows, `output_type` values, `TreeOfThoughts` search and voting, plus version, CLI, and boot behavior without network. See [[wiki/06-tests|Tests]].

### Q9. What do the repo-root files configure, and what golden rules does `SKILL.md` enforce?
> [!tip]- Answer
> `.env.example` declares the runtime surface of workspace, telemetry, model keys, tool keys, and Azure settings, while `requirements.txt` pins `litellm==1.76.1`, `pydantic==2.12.5`, and `mcp>=1.28.1,<3.0.0`. `example.py` runs a single `Agent` with `max_loops=1` via `agent.run(task=...)`, and `CITATION.cff` plus `SECURITY.md` give version `7.8.6` and the `kye@swarms.world` reporting path. `SKILL.md` requires top-level imports, unique `agent_name`, `max_loops=1` by default, `tools=None` instead of `[]`, and never combining `streaming_on` with `streaming_callback`. See [[wiki/07-top-level-files|Top-Level Files]].

### Q10. Evaluation: a team wants to adopt Swarms for a cost-sensitive production pipeline with strict dependency control. What would you recommend?
> [!tip]- Answer
> Recommend fixed `max_loops` instead of `"auto"`, pinned `requirements.txt` versions, and the gated Poetry release plus lint, type, and dependency-review CI as the trust baseline. Keep telemetry opt-out, secrets in `.env`, and offline-mocked tests in mind, and prototype first from `examples/` plus the minimal `example.py` entry before committing. This trades open-ended autonomy for bounded cost and auditable builds. See [[wiki/07-top-level-files|Top-Level Files]].
