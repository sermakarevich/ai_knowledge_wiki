[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Robustness and Special Settings: Generalization and Conclusions
**In one sentence:** Readable world models let coding agents adapt policies to new environment configurations with a single interaction-free revision and synthesize competitive policies without task-specific RL, though adaptation degrades under large scale shifts and precise continuous control remains hard.
## Key points
- PS-RWM generalization test uses two settings: direct execution of the original policy versus a single source-guided revision using only the original policy, target task description, and environment source code, with no extra environment interaction or execution feedback.
- In SMAC, changed agent counts alter observation structure so the original 8m_vs_9m policy cannot execute directly (× failure) on 10m_vs_11m, 5m_vs_6m, or 27m_vs_30m, but one revision restores executability and reaches 94.33 ± 3.21% win rate on similarly scaled 10m_vs_11m.
- The same one-round SMAC revision achieves only 13.67 ± 3.79% on 5m_vs_6m and 0.00 ± 0.00% on 27m_vs_30m, showing limited transfer under larger force-ratio and battle-scale changes.
- In MiniGrid the observation interface stays compatible so the Dynamic Obstacles (8×8) policy executes directly: 83.67 ± 1.00% on 16×16, 15.33 ± 2.52% on 6×6 Random, 18.67 ± 2.31% on 5×5 Random, and one interaction-free revision restores 100.00 ± 0.00% success on all three targets.
- All Table 12 policies are evaluated over 100 episodes per seed across three seeds (mean ± standard deviation); source policy baselines are 85.33 ± 18.18% on 8m_vs_9m and 100.00 ± 0.00% on Dynamic Obstacles (8×8).
- Readable world models support decision-making under partial observability via explicit memory and state inference, and successful adaptation depends on compatibility between generated decision logic and information available during execution.
- The authors reframe world models as a direct source of knowledge for policy construction — coding agents interpret environmental mechanisms and translate them into explicit rules or statistical models — while keeping the same observation constraints as RL baselines during execution.
---
## 7.3 Generalization to Environment Variations
**Covers:** Section 7.3, Table 12 (SMAC and MiniGrid transfer)

Generalizing across environment variations is hard because task-configuration changes can invalidate learned strategies. The test transfers policies synthesized for 8m_vs_9m (SMAC) and Dynamic Obstacles (8×8) (MiniGrid) to related scenarios.

> "Two settings are considered: direct execution of the original policy and a single source-guided revision. The revision uses only the original policy, target task description, and environment source code, without additional environment interaction or execution feedback."

> "In SMAC, changes in agent counts alter the observation structure, preventing the original policy from executing directly on the target scenarios. A single revision restores executability across all three variants and achieves a high win rate on the similarly scaled 10m_vs_11m. However, performance remains limited under larger changes in force ratios and battle scale."

> "In contrast, the observation interface remains compatible across MiniGrid variants, allowing direct execution of the original policy. Although performance declines on randomized layouts, a single interaction-free revision restores 100% success across all three target configurations."

Table 12 — Generalization and one-round adaptation (SMAC win rate %; MiniGrid success rate %; × = execution failure from observation-format incompatibility):

| Benchmark | Scenario | PS-RWM Default Policy | PS-RWM One-Round Revision |
|---|---|---|---|
| SMAC | 8m_vs_9m | 85.33 ± 18.18 | — |
| SMAC | 10m_vs_11m | × | 94.33 ± 3.21 |
| SMAC | 5m_vs_6m | × | 13.67 ± 3.79 |
| SMAC | 27m_vs_30m | × | 0.00 ± 0.00 |
| MiniGrid | Dynamic Obstacles (8×8) | 100.00 ± 0.00 | — |
| MiniGrid | Dynamic Obstacles (16×16) | 83.67 ± 1.00 | 100.00 ± 0.00 |
| MiniGrid | Dynamic Obstacles (6×6, Random) | 15.33 ± 2.52 | 100.00 ± 0.00 |
| MiniGrid | Dynamic Obstacles (5×5, Random) | 18.67 ± 2.31 | 100.00 ± 0.00 |

Takeaway stated in chunk:

> "These results demonstrate that coding agents can adapt existing policies to new task configurations by revising their decision logic, although the effectiveness of such adaptation varies with task complexity."

> "While direct transfer can be limited by task-specific assumptions, the explicit structure of generated programs enables targeted modifications based on readable world models."

## 8 Discussion and Conclusion
**Covers:** Section 8 (Discussion and Conclusion, pp. 20–21)

Core claim:

> "This work investigates whether autonomous coding agents can synthesize effective control policies directly from readable world models without task-specific RL training. Across diverse online and offline benchmarks, PS-RWM achieves competitive performance against established RL methods."

Broader role for world models:

> "In conventional model-based RL, world models are primarily used to predict future transitions and support planning or policy optimization. However, when a world model is available as readable source code, it can also serve as a direct source of knowledge for policy construction."

> "The key distinction therefore lies not in whether a world model is used, but in how its knowledge is converted into effective actions."

Practical information setting (not privileged execution):

> "Although coding agents can inspect additional environmental mechanisms during policy development, the synthesized policies follow the same observation constraints as RL baselines during execution."

Relevant where environment code is accessible: programmable simulators, software-defined systems, and digital twins.

On whether RL is still needed:

> "When readable world models are available, effective policies can often be constructed directly without learning them through conventional RL algorithms. This suggests that RL training need not always be the default approach to sequential decision-making. However, this does not imply that RL is universally unnecessary."

Synthesized policies can serve as initial strategies later improved by RL when necessary.

Remaining challenges listed in chunk:
- Accessibility and accuracy of executable environment models vary; model-vs-reality discrepancies affect reliability.
- Precise continuous control remains challenging even with source access.
- Generated policies may rely on task-specific assumptions and need revision when configurations change.
- Computational cost of coding agents should be considered despite reduced environment interactions.
- Future work: incomplete/uncertain world models and using interaction feedback to improve reliability.

Closing line (verbatim):

> "Effective control policies do not always need to be acquired through task-specific reinforcement learning."

Note on chunk scope: the chunk's opening sentence attributes effective partial-observability decision-making to explicit memory and state inference and notes adaptation without additional RL training, but this chunk body contains no partial-observability numbers or tables — only the generalization results above plus Discussion/Conclusion.
