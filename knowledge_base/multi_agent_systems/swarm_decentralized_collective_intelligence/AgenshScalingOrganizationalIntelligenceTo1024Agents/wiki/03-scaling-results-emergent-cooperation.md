> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Scaling Results and Emergent Cooperation: Specialized Roles at Organization Scale
**In one sentence:** Agensh's self-organized workers broaden cooperation with scale — from peer coordination to organization-scale role specialization — yielding ~49% relative test-pass gains (19.31% to 28.78%, 1 to 128 agents) and 33.89% to 55.06% in `pandoc` at 1,024 agents, distinct from orchestrator-led harnesses.
## Key points
- Scaling 1 to 128 agents on the five hardest ProgramBench tasks raises mean final test-pass rate from 19.31% to 28.78% (~49% relative improvement) with the same agent model GPT-5.6-sol (high) and 6h budget.
- In `pandoc`, scaling to 1,024 agents raises the final test-pass rate from 33.89% with 1 agent to 55.06%.
- Larger organizations reach comparable test-pass rates earlier, reducing latency to a given level of performance.
- Cooperation broadens with scale from peer coordination and multi-worker integration to standardized workflows and organization-scale role specialization.
- All cooperation is entirely self-organized: workers choose collaborators, divide responsibilities, and establish and revise workflows through peer interactions, with no central orchestrator allocating tasks and managing workers.
- Agensh couples a multi-agent cooperation loop with lightweight organization infrastructure (shared workspace, message interface, shared context) so workers discover and claim sub-tasks, exchange findings, and integrate contributions concurrently and asynchronously.
- Existing harnesses contrasted: Claude Code uses a fixed lead session spawning/managing agents; Codex routes delegated parallel-worker results back to the parent; Kimi Agent Swarm trains an orchestrator to decompose/schedule sub-agents — all orchestrator-worker schemes versus Agensh's shared worker responsibility for discovering tasks, coordinating dependencies, and integrating results over persistent work cycles.
- Prior decentralized/shared-context work cited: DeLM (async workers + task queue + shared context without central routing), ChatCollab and SlackAgents (Slack-based peer coordination), Carlini's 16-Claude-agent compiler build via Git repository and task-lock files without an orchestration agent, and STORM (shared workspace enforcing local consistency and detecting stale/conflicting edits at write time).
---
## Self-organized cooperation broadening with scale
**Covers:** chunk opening (continuation of §3 tail, p. 8)

The chunk opens mid-sentence on role specialization:

> "and developing specialized roles at organization scale."

It then states:

> "Surprisingly, these forms of cooperation are entirely self-organized: workers themselves choose collaborators, divide responsibilities, and establish and revise their workflows through peer interactions."

Claim: this "further illustrates the scaling potential of self-organized multi-agent systems."

## Related Work
**Covers:** §4 Related Work (p. 8)

### Multi-agent organization and cooperation harnesses
- Claude Code "supports persistent sub-agents and asynchronous agent teams, but the collaboration is still organized around a fixed lead session that spawns other agents, manages shared tasks, and coordinates with inter-agent messages [6, 7]."
- Codex "supports sub-agent workflows with delegated parallel workers whose results are routed back to the parent for consolidation [5]."
- Kimi Agent Swarm "trains an orchestrator to decompose tasks and schedule sub-agents concurrently for lower latency, but the harness remains an orchestrator-worker parallelization scheme [9]."
- Positioning claim: "We study a multi-agent organization structure in which self-organized workers share responsibility for discovering tasks, coordinating dependencies, and integrating results over persistent work cycles."

### Shared context and decentralized coordination
- DeLM "combines asynchronous workers, a task queue, and shared context so that agents can build on accumulated progress without routing every update through a central controller [14]."
- ChatCollab "places human and AI participants in Slack as peers that coordinate roles, requests, and progress [21]."
- SlackAgents "embeds AI agents into Slack workspaces for communication and task orchestration [22]."
- Carlini's compiler-building experiment "coordinates 16 Claude agents through a Git repository and task-lock files, with workers selecting tasks and merging changes without an orchestration agent [23]."
- STORM "reframes multi-agent coding as a state-management problem, replacing isolated multi-agent worktrees with a shared workspace that enforces local state consistency and detects stale or conflicting edits at write time [24]."

## Conclusion
**Covers:** §5 Conclusion (pp. 8–9)

Verbatim core design claim:

> "We introduced Agensh, a scalable multi-agent organization harness that couples a multi-agent cooperation loop with lightweight agentic organization infrastructure."

Mechanism restated verbatim:

> "Through a shared workspace, a message interface, and shared context, self-organized workers discover and claim sub-tasks, exchange findings, and integrate contributions while proceeding concurrently and asynchronously."

> "This design enables individual progress to accumulate into shared work and knowledge without relying on a central orchestrator to allocate tasks and manage workers."

| Experiment | Scale | Metric (final test-pass rate) | Latency note |
|---|---|---|---|
| Five hardest ProgramBench tasks, GPT-5.6-sol (high), 6h budget | 1 → 128 agents | mean 19.31% → 28.78%, approximately 49% relative improvement | Larger organizations can reach comparable test-pass rates earlier, reducing the latency to a given level of performance |
| `pandoc` | 1 → 1,024 agents | 33.89% → 55.06% | — |

Further verbatim findings:

> "Worker trajectories further reveal the forms of self-organized cooperation broadening with scale, from peer coordination and multi-worker integration to standardized workflows and organization-scale role specialization."

> "These results demonstrate the number of agents as a new scaling dimension for multi-agent organizations."

> "Through Agensh, scaling cooperation not only offers a practical approach to complex tasks under hard latency constraints or time budgets, but also opens a path to expand the frontier of general intelligence."

## References excerpt (as listed in chunk)
**Covers:** References pp. 8–9 (refs [1]–[22] visible in chunk)

| Ref | Citation as in chunk |
|---|---|
| [5] | OpenAI. Subagents. 2026. Accessed: 2026-09-22. |
| [6] | Anthropic. Create custom subagents. 2026. Accessed: 2026-09-22. |
| [7] | Anthropic. Orchestrate teams of Claude Code sessions. 2026. Accessed: 2026-09-22. |
| [9] | Kimi Team. Kimi K2.5: Visual agentic intelligence. arXiv:2602.02276, 2026. |
| [13] | Yang et al. ProgramBench: Can language models rebuild programs from scratch? arXiv:2605.03546, 2026. |
| [14] | Mao and Mirhoseini. Decentralized multi-agent systems with shared context. arXiv:2606.10662, 2026. |
| [21] | Klieger et al. ChatCollab. arXiv:2412.01992, 2024. |
| [22] | Liu et al. SlackAgents. EMNLP System Demonstrations, 2025, pp. 969–982. |
