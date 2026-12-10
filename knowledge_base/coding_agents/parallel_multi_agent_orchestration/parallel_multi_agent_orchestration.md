# Parallel and Multi-Agent Orchestration

Part of [[../coding_agents|coding_agents]] — Many agents, one codebase: fleet control planes, parallel development, worktrees, and long-running autonomous coding.

## Papers

- [[ParallelAgenticDevelopment/summary]] — Five-or-more parallel Claude Code agents via git worktrees, per-agent DB isolation, CLAUDE.md scoping, and three coordination patterns; practical cap is 5-8 agents.
- [[ContextEngineeringForMultiAgentLLMCodeAssistantsUsingElicitNotebookLMChatGPTAndClaudeCode/summary]] — Multi-agent pipeline (intent clarification, Elicit + NotebookLM retrieval, role-specialized Claude Code team) doubles single-shot success on multi-file tasks at 3–5× token cost.
- [[RalphWiggumAsASoftwareEngineer/summary]] — Single-process loop does one priority task per iteration, fanning work to subagents and enforcing correctness via fast test and build loops.

- [[Agentflow/summary]] — Runs coding-agent teams as a Python graph DSL with fanout, merge, and failure-loop retries, scheduling nodes topologically with bounded concurrency across local and cloud runners.
- [[AgentOrchestrator/summary]] — Provides a local-first daemon with SQLite state that isolates each agent session in its own worktree and PR, claiming 2–3 PRs/day rising to 5+ with automated CI recovery.
- [[VibeKanban/summary]] — Offers a local-first kanban board where each issue executes in an isolated git worktree with normalized multi-CLI logs, diff review, and PR creation.
- [[AutonomousLongRunningCodingAgents/summary]] — Frames long-running autonomy as a goal contract plus external evaluator, trust-boundary verifiers, and an outer loop that re-runs agents until evidence proves success.
- [[CompoundEngineeringV3/summary]] — Ships a unified namespace, ID-threaded brainstorm-to-work provenance, cross-harness model support, and per-finding interactive code review.
- [[Prewalk/summary]] — Swaps from frontier to cheap model right after the first landed edit to inherit exploration history, recovering 92–97% pass rate at 39–53% lower cost.
