> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Network-Disabled Runs, Related Work and Conclusion
**In one sentence:** Removing network access makes agents produce much more output that the waste judge rates as locally reasonable, and the paper places its removable-waste framework against prior work on cost, redundancy, reasoning and harnesses before concluding that about 18% of output tokens are removable waste.
## Key points
- When network access is removed on SWE-bench Verified, agents keep retrying installations or probing alternative ways to reach unavailable resources, producing substantially more output with lower measured waste ratios.
- The lower waste ratio happens because the waste judge sees many retries as locally reasonable rather than removable, even though continuing once a required capability is unavailable is unlikely to improve the outcome.
- The paper draws a harness-design principle from this: detect environmental constraints, communicate them clearly to the model, and terminate execution when further progress is unlikely or impossible.
- Prior work on agent cost measures aggregate consumption (token consumption, monetary cost, latency, interaction steps, resource budgets), while this framework asks how much computation is unnecessary and removable — a long trajectory can contain little waste and a shorter one substantial redundancy.
- Prior redundancy work acts at the level of complete steps, inter-agent communication or tool sequences, while this work identifies removable spans within reasoning, visible responses and tool interactions and splits directly avoidable waste from exploratory detours.
- Prior reasoning-efficiency work shows longer reasoning is not always better (diminishing returns, overthinking, length as a poor proxy for meaningful reasoning); this work separates reasoning length from reasoning waste, since reasoning can stop improving outcomes without becoming entirely removable.
- Across collected trajectories roughly 18% of output tokens are waste, for more than 45% of tasks one agent's wasted output alone exceeds another successful agent's entire output on the same task, and online pruning removing 41-46% of reasoning still largely preserves performance on SWE-bench Verified and MCP-Atlas.
---
## Network access removed (Figure 21 context)
**Covers:** Figure 21 and network-disabled discussion (pp. 18-19 in chunk)

Figure caption in chunk:

> Figure 21: Task success rate (left) and token-waste ratio (right) across agent harnesses on SWE-bench Verified, with and without network access.

Mechanism stated in chunk:

- Without network, agents "often continue retrying installations or probing alternative ways to reach unavailable resources."
- "These actions may be locally reasonable from the model's perspective, but once the required capability is unavailable, continuing the trajectory is unlikely to improve the outcome."
- "These network-disabled runs produce substantially more output while exhibiting lower measured waste ratios."
- Reason: "the waste judge sees many retries as locally reasonable rather than removable."
- Broader point: "An agent can spend many additional tokens pursuing a task that has effectively become infeasible, even when those individual actions are not classified as token waste."
- Design principle: "A harness can detect environmental constraints, communicate them clearly to the model, and terminate execution when further progress is unlikely or impossible. In such cases, the task may still fail, but the harness can avoid spending large amounts of computation on a trajectory whose outcome is unlikely to change."

The chart tick labels extracted in the chunk ("85% 84% 84% 33% 80% 78%", etc.) are figure rendering artifacts, not claims; no exact per-harness success/waste values are readable from the chunk text.

## Related Work: From Token Consumption to Token Waste
**Covers:** Section 8 (p. 18-19 in chunk)

### Agent cost and efficiency
- Prior work characterizes execution via "token consumption, monetary cost, latency, interaction steps, and resource budgets (Bai et al., 2026; Lin et al., 2026b; Wang et al., 2025b; Chen et al., 2026a; Su et al., 2026)."
- Examples named: Bai et al. (2026) on end-to-end token consumption across models/tasks/repeats; BAGEN (Lin et al., 2026b) treating budget as control signal; DEPO (Chen et al., 2026a) distinguishing interaction-step and trajectory levels; Su et al. (2026) hardware-aware metric for tool-integrated reasoning.
- Contrast quote: "total consumption measures how much computation an agent uses, whereas token waste asks how much of that computation is unnecessary and removable."
- Also: "a trajectory can be long but contain little removable waste, whereas a shorter trajectory may still contain substantial redundancy."

### Redundancy and waste within agent trajectories
- Named: RedundancyBench (Hu et al., 2026) on redundant-step detection; duplicated information in multi-agent communication (Wang et al., 2025c); redundant messages (Zhang et al., 2025); redundant agents and links (Wang et al., 2025e; Zhang et al., 2026); repeated tool-execution patterns (Abuzakuk et al., 2026).
- Contrast: prior work acts at "complete steps, inter-agent communication, or tool sequences" while "we identify removable spans within reasoning, visible responses, and tool interactions."
- Also: "distinguish directly avoidable waste from exploratory detours and analyze how these waste patterns vary across models, tasks, reasoning settings, and agent harnesses."

### Reasoning efficiency and test-time compute
- Prior themes: allocating test-time compute under fixed budget (Wu et al., 2025); "excessive test-time computation can exhibit diminishing returns or even reduce accuracy through overthinking (Zhou et al., 2026)"; raw reasoning length as "a poor proxy for the amount of meaningful reasoning performed (Chen et al., 2026b)."
- Contrast: "separating reasoning length from reasoning waste" — "reasoning can stop improving the final task outcome without becoming entirely removable."
- Also: "waste can evolve differently in internal reasoning and visible execution."

### Agent harness and workflow design
- Named: Harness-Bench (Yao et al., 2026) on model-harness combinations; LifeHarness (Xu et al., 2026) adapting runtime interface; Agentic Harness Engineering (Lin et al., 2026a) evolving tools/middleware/memory.
- Contrast: "Our work instead focuses on waste attribution. When two harnesses produce different token-waste patterns under the same model and reasoning setting, which differences can actually be attributed to the harness?"
- Method: "analyze how harnesses alter action distributions, workflow stability, and reasoning frequency, and distinguish waste introduced by harness implementation and interaction design from patterns that persist across harnesses."

## Conclusion
**Covers:** Section 9 (pp. 19-20 in chunk)

- Framework claim: "traces heterogeneous agent executions and normalizes them into a common representation" and "follows a minimalism principle: content is considered waste if it can be removed without eliminating useful work from the trajectory."
- Identifies "removable content in reasoning, visible responses, and tool interactions" and "quantifies the corresponding token and monetary waste."
- Validation: "systematic intervention experiments" show "the identified waste can generally be removed with limited impact on subsequent agent behavior and final task performance."
- Numbers:
  - "roughly 18% of output tokens are identified as waste" (stated twice).
  - "for more than 45% of tasks, the wasted output of one agent alone exceeds the entire output of another agent that successfully solves the same task."
  - "removing 41-46% of the model's reasoning still largely preserves task performance across SWE-bench Verified and MCP-Atlas."
- Scope: "six frontier LLMs and multiple agentic benchmarks", "controlled reasoning study varies the reasoning effort of Kimi-K3", "compare multiple agent harnesses using the same model and tasks."
- Closing: "aggregate token usage alone is not enough to understand agent efficiency. By making unnecessary computation measurable and attributable, our framework provides diagnostic signals for improving models, reasoning strategies, and agent harnesses."
- The chunk ends with a "Limitations" heading with no body included.

**Covers:** Figure 21 network-disabled discussion + Section 8 Related Work + Section 9 Conclusion (chunk pp. 18-20); chart bar values are rendering artifacts and not used as factual claims.
