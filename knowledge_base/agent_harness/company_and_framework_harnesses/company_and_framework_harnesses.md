# Company and Framework Harnesses

Part of [[../agent_harness|agent_harness]] — Harnesses in the wild: vendor platforms, company systems, domain-specific harnesses, and auto-generated multi-agent scaffolds.

## Papers

- [[ClaudeManagedAgents/summary]] — Anthropic's production platform abstracts agent infrastructure; 10x faster deployment with self-evaluation loops.
- [[ClaudeTagOrgAgentHarness/summary]] — Shared org-level assistant in team chat with shared context; grows from hand-held to proactive long-task runner.
- [[SemaClaw/summary]] — Multi-agent harness framework with DAG orchestration, PermissionBridge runtime safety checkpoints, and three-tier context + wiki-based long-term memory; harness improvements alone yielded +13.7pp task completion with model fixed.
- [[HermesAgent/summary]] — Nous Research's self-hosted, provider-agnostic personal agent: ~54 tools, SQLite+FTS5 session store, plugin/skill extensibility, 200+ models via OpenRouter, MIT-licensed.
- [[AgenticHarnessForCompilers/summary]] — First agentic harness (llvm-autofix) for LLVM compiler bug repair; best model only 20% correctness, exposing reasoning gaps.
- [[MtaAgentOpenRecipeForMultimodalDeepSearchAgents/summary]] — Open 32B agent trained on 21K multimodal multi-hop trajectories; beats GPT-5 and Gemini-2.5-Pro.
- [[OmniAgenticAnalyticsHarness/summary]] — Coordinator agent over semantic-layer tools for governed multi-step analytics; 99% Claude Code-written.
- [[Harness1SearchAgents/summary]] — State-externalizing harness tracks search bookkeeping so the model focuses on what to investigate next.
- [[Harness/summary]] — Rust control plane with Postgres-backed scheduling, policy enforcement, and challenger review over external agent CLIs.
- [[Superharness/summary]] — SQLite-backed coordination layer letting multiple coding-agent CLIs share one project without collisions.
- [[SynthesizingMultiAgentHarnesses/summary]] — AgentFlow auto-synthesizes multi-agent harnesses via a typed graph DSL (roles, topology, tools, prompts, protocols) guided by runtime diagnostics; discovers 10 Chrome zero-days including 2 Critical CVEs.
- [[TowardsEndToEndAutomationOfAIResearch/summary]] — End-to-end AI research pipeline from ideation to manuscript; produced a paper that passed ICLR workshop review.
- [[NvidiaHkustAutoResearchHarness/summary]] — Pointer only: HKUST + NVIDIA on harness design for auto-research agents — the harness, not the model, decides whether research agents work. Placeholder until the full paper is distilled.

- [[ApacheBurr/summary]] — Builds agents as action-based state machines with declared state reads/writes, immutable replayable state, built-in tracing UI, checkpoint resume, and human-in-the-loop pauses.
- [[HermesAgentCompanyBrain/summary]] — Connects the Hermes agent to shared team drives via a scoped service account and headless CLI so agent and team share one versioned project workspace.
- [[HermesAgentDocs/summary]] — Documents a terminal-native personal agent with dual-file memory, self-authored skills, 60+ toolsets, gateway integrations, cron delegation, and checkpoint rollback.
- [[KernelForge/summary]] — Generates CUDA kernels from live PyTorch operator cards with an LLM-driven MCTS loop and guarded fallback, reaching 2.83x per-operator speedups but rarely beating vendor kernels.
- [[AutoRecSys/summary]] — Runs industry-scale recommender research with per-idea state machines, distributed async execution, and shared playbooks, cutting operational fixes from 4.0 to 0.5 per iteration.
- [[ClaudeSquad/summary]] — Manages parallel coding agents from a terminal TUI with one git worktree plus tmux session per instance, supporting create, pause, resume, push, and kill for up to 10 workers.
- [[RuahOrch/summary]] — Enforces explicit file-claim contracts per task with pre-start conflict rejection, per-task worktrees, post-run diff validation, and dependency-ordered merges.
- [[FleetLandscapeSynthesis/summary]] — Synthesizes 14 orchestrator frameworks against a fleet supervisor and lays out a roadmap for turning the fleet runtime into a commercial agent platform.
- [[PreAct/summary]] — Compiles successful computer-use traces into verified state-machine programs with per-step UI predicates and fallback, yielding 8.5–13x wall-clock speedup at near-zero replay cost.
