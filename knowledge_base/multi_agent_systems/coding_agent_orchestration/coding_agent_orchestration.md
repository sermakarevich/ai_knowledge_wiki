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

- [[AgentSwarm/summary]] — Open-source TypeScript framework orchestrating fleets of coding-agent CLIs in Docker workspaces with shared searchable compounding memory; 95% of recent changes self-authored.
- [[Bernstein/summary]] — Deterministic Python orchestrator running parallel coding agents in per-task worktrees with content-addressed claiming, replay journal, audit chain, and ordered merge queue.
- [[ClaudeOrchestrator/summary]] — Harness-agnostic orchestration discipline plus skills enforcing evidence contracts, sync batches, worktree isolation, and cross-model review to block false completion.
- [[FactoryMissionsMultiAgentSystem/summary]] — Three-role orchestrator-worker-validator system using serial workers, pre-written validation contracts, and fresh-context adversarial testing; sustains missions up to 16 days.
- [[GasTown/summary]] — Go orchestrator running 20-30 coder CLIs in isolated worktrees with ledger-backed beads, convoy feeder, tmux supervision, daemon patrols, and merge queue.
- [[GasTownFromClownShowToV10/summary]] — Chronicles a multi-agent orchestrator stabilizing to v1.0, replacing fragile sync with embedded ledger, circuit breakers, patrols, queue, and ephemeral workers.
- [[MultiAgentsWhatsActuallyWorking/summary]] — Argues reliable multi-agent coding keeps writes single-threaded while adding clean-context review catching ~2 bugs/PR and escalation to frontier models.
- [[OpenOrchestrator/summary]] — Supervise-don't-replace cockpit isolating agents in worktrees and tmux sessions, tracking status in SQLite with priority lanes, conflict guard, and two-phase ordered merge.
- [[Overstory/summary]] — Nine-role orchestrator isolating each agent in worktrees with typed mail, three-tier watchdog supervision, metrics store, and ordered merge queue with conflict escalation.
- [[RufloMultiAgentPlatform/summary]] — Audits a multi-agent platform showing functional vector memory and MCP tools but stubbed spawning, single-process hive-mind, and a synthesized benchmark claim.
