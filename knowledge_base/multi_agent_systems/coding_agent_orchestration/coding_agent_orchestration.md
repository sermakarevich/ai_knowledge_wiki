# Coding-Agent Orchestration

Part of [[../multi_agent_systems|multi_agent_systems]] — Agents that ship software: coding-agent farms, async SWE orchestration, and what actually works in production.

## Papers

- [[ClaudeAgentSdkPython/summary]] — Python SDK wrapping the Claude Code CLI with one-shot query(), stateful ClaudeSDKClient, in-process MCP tools, hooks, and session stores.
- [[ClaudeCodeAgentFarm/summary]] — Orchestrates N parallel Claude Code sessions in tmux panes to drain mypy/ruff backlogs autonomously; monitors agent health, clears context, and auto-restarts stalled workers.
- [[ClaudeSwarm/summary]] — CLI tool that decomposes coding tasks into a dependency DAG, executes subtasks via parallel Haiku agents, and quality-gates results with Opus; strategic model-split minimizes cost.
- [[EffectiveStrategiesForAsynchronousSoftwareEngineeringAgents/summary]] — CAID: git worktree isolation + branch-merge integration for async multi-agent coding; +26.7% on PaperBench.
- [[Hephaestus/summary]] — Self-branching coding backend where agents spawn tasks in any phase, coordinated via Kanban tickets with Guardian/Conductor monitoring.
- [[MultiAgentSelfEvolvedABC/summary]] — Multi-agent LLM system autonomously improves ABC EDA's 1.2M-line C codebase by ~8.3% QoR.
- [[Ruflo/summary]] — Multi-agent coordination layer for Claude Code: 15-agent hierarchical mesh swarm with HNSW-backed vector memory, capability-matched routing, and native MCP/plugin integration.

<!-- no overview entry yet -->
- [[AgentSwarm/summary]]
- [[Bernstein/summary]]
- [[ClaudeOrchestrator/summary]]
- [[FactoryMissionsMultiAgentSystem/summary]]
- [[GasTown/summary]]
- [[GasTownFromClownShowToV10/summary]]
- [[MultiAgentsWhatsActuallyWorking/summary]]
- [[OpenOrchestrator/summary]]
- [[Overstory/summary]]
- [[RufloMultiAgentPlatform/summary]]
