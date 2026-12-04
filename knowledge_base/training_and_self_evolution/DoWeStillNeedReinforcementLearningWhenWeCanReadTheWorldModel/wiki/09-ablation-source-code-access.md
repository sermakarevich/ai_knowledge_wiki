[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Ablation: Source-Code Access
**In one sentence:** Access to readable world models improves offline Kitchen scores and completion rates (especially kitchen-partial), makes FourRooms navigation more efficient (28.4 vs 34.4 actions) by inferring unseen walls from doorway rules, helps label Kitchen offline data by object using completion rules, and lets PS-RWM keep strong performance under sparse rewards where RL baselines collapse.
## Key points
- On offline Kitchen tasks, readable-world-model access substantially improves both normalized scores and full completion rates, with the gain particularly pronounced on kitchen-partial where successful demonstrations are scarce (dataset sizes in Appendix A.2.1).
- Benefits vary across scenarios but are clearest in challenging control tasks and offline settings with limited successful demonstrations, pointing to value of environment knowledge beyond task descriptions and interaction data.
- In MiniGrid FourRooms, knowing each internal wall contains a single opening lets PS-RWM infer unobserved walls (Figure 10), averaging 28.4 actions per episode vs 34.4 without source access, with both settings at 100% success.
- Without readable-world-model access, policies build maps only from observations and explore unknown regions (nearest reachable frontier), keeping unobserved wall cells unknown instead of inferring them.
- In Kitchen offline data, PS-RWM uses task completion rules to distinguish action sequences with identical step-60 rewards: in two segments the next objects reaching reference configurations are the bottom burner and the kettle respectively, so burner-associated actions are kept out of the kettle's reference set.
- Under sparse rewards (source code given to the coding agent contains only the sparse-reward implementation), PS-RWM keeps nearly unchanged SMAC/MiniGrid success/win rates and near-perfect Box2D landing success, while QMIX and DQN fail to achieve successful episodes and PPO landing performance declines sharply.
- Offline with sparse rewards, PS-RWM outperforms reported baselines on all three Maze2D layouts (rewards only in goal region; <1% positive transitions in a representative maze2d-large construction), and in AntMaze reward-free trajectories still yield locomotion/gait rules but less consistently.
---
## Offline Kitchen ablation (Table 8)
**Covers:** Section 6.1 tail / Table 8 discussion

> "As shown in Table 8, access to readable world models substantially improves both normalized scores and full completion rates on offline Kitchen tasks. The improvement is particularly pronounced on kitchen-partial, where successful demonstrations are relatively scarce."

> "These results suggest that readable world models can provide valuable guidance for policy synthesis when offline data offer limited examples of successful task completion. Dataset sizes are provided in Appendix A.2.1."

> "Overall, the results from both online and offline tasks demonstrate the value of readable world models for policy synthesis, although their benefits vary across scenarios."

(Table 8 itself is not contained in this chunk; only the above summary claims are.)

## How world model access changes policy synthesis
**Covers:** Section 6.2

> "Beyond performance comparisons, we further investigate how access to readable world models influences the policy synthesis process. Two representative examples illustrate how explicit environmental knowledge can guide decision-making and improve the utilization of offline experience."

### Online: FourRooms doorway inference (Figure 10)
**Covers:** Section 6.2, Online

> "In MiniGrid FourRooms, PS-RWM incorporates the environment geometry and doorway rules into its decision logic."

Figure 10 contrast (from chunk text):
- (a) With RWM / with source access during development: "One opening per wall segment. Infer unseen walls above the observed opening." Code fragment: `1 if point == gaps[segment] else 2`; "Cell codes: 1 = free, 2 = wall".
- (b) Without RWM / without source access during development: "Keep the orange cells unknown. Explore the nearest reachable frontier." Code fragment: `return min(frontiers, key=len)[0]`.
- Caption: "PS-RWM infers unobserved walls from environment rules, while policies without source access retain them as unknown."

> "Although both settings achieve 100% success, PS-RWM requires only 28.4 actions per episode on average, compared with 34.4 without source access."

> "This suggests that readable world models can improve decision efficiency by providing structural knowledge beyond immediate observations. Further details are provided in Appendix D.4."

### Offline: Kitchen object-level data labeling
**Covers:** Section 6.2, Offline

> "Although recorded rewards indicate task progress, they do not directly identify which objects have reached their target states. By examining the task completion rules, PS-RWM can distinguish the outcomes of different action sequences and organize the data accordingly."

> "In two recorded segments with the same reward at step 60, the next objects to reach their reference configurations are the bottom burner and the kettle, respectively."

> "PS-RWM uses these events to label action sequences by object, keeping actions associated with the unscored burner out of the kettle's reference set. Additional details are provided in Appendix D.5."

> "Such knowledge supports inference about unobserved environmental structure and enables more informative use of offline data."

## Policy synthesis under challenging conditions
**Covers:** Section 7 intro + Section 7.1 Sparse-Reward Environments

> "Readable world models provide explicit knowledge of environmental mechanisms, which may offer advantages under challenging decision-making conditions."

Three challenges named: "Sparse rewards provide limited feedback for discovering effective behaviors. Partial observability restricts the information available during policy execution. Task generalization further requires synthesized policies to remain effective under changing task configurations."

> "Sparse rewards pose a major challenge to RL, as infrequent feedback makes effective behaviors difficult to discover through trial and error [74, 75]."

Method note: "For a fair comparison, the source code provided to the coding agent contains only the sparse-reward implementation, with all dense-reward shaping terms removed." Online comparison covers "PS-RWM with conventional RL methods under dense and sparse reward settings across SMAC, MiniGrid, and Box2D, as reported in Table 9." "For each reward setting, RL baselines are trained separately, while PS-RWM independently constructs policies from the corresponding readable world models." "A dense-reward variant is additionally introduced for DoorKey, which originally provides only terminal rewards."

Findings: "conventional RL methods suffer substantial performance degradation under sparse rewards. In particular, QMIX and DQN fail to achieve successful episodes, while PPO exhibits a significant decline in landing performance." In contrast, "PS-RWM maintains strong performance across these benchmarks, with nearly unchanged success or win rates on SMAC and MiniGrid" and "nearly perfect landing success" in Box2D "despite the removal of intermediate rewards." "Notably, the lower numerical returns under sparse rewards primarily reflect the removal of reward shaping rather than degraded control performance."

Table 9 (mean ± std over three seeds; RL baselines QMIX for SMAC, DQN for MiniGrid, PPO for Box2D; bold in source = higher score between RL and PS-RWM within each reward setting):

| Benchmark | Scenario | RL Dense | RL Sparse | PS-RWM Dense | PS-RWM Sparse |
|---|---|---|---|---|---|
| SMAC | 3s5z_vs_3s6z | 6.25 ± 5.41 | 0.00 ± 0.00 | 100.00 ± 0.00 | 100.00 ± 0.00 |
| SMAC | 3s_vs_5z | 69.79 ± 28.36 | 0.00 ± 0.00 | 100.00 ± 0.00 | 100.00 ± 0.00 |
| SMAC | 8m_vs_9m | 94.79 ± 6.51 | 0.00 ± 0.00 | 85.33 ± 18.18 | 55.67 ± 1.53 |
| SMAC | corridor | 0.00 ± 0.00 | 0.00 ± 0.00 | 99.33 ± 1.15 | 100.00 ± 0.00 |
| MiniGrid | DoorKey (8 × 8) | 11.67 ± 5.77 | 0.00 ± 0.00 | 100.00 ± 0.00 | 100.00 ± 0.00 |
| Box2D | LunarLander (no wind) | 228.44 ± 15.70 | −11.33 ± 16.29 | 289.60 ± 1.29 | 100.00 ± 0.00 |
| Box2D | LunarLander (wind) | 148.37 ± 29.76 | −18.67 ± 11.02 | 277.57 ± 3.74 | 97.33 ± 1.15 |

Note: Box2D sparse columns are success-rate-scale numbers (100.00, 97.33) vs dense return-scale numbers, per the chunk text; the chunk states lower numerical returns under sparse rewards reflect removed shaping rather than degraded control.

Offline sparse rewards: "As shown in Table 2, PS-RWM outperforms the reported baselines across all three Maze2D layouts, where rewards are obtained only within the goal region." "In maze2d-large, positive rewards account for less than 1% of recorded transitions in a representative construction." "Nevertheless, the agent can exploit the recorded movements and environment dynamics to construct navigation and velocity-control strategies." "A similar phenomenon appears in AntMaze, where trajectories without positive returns can still provide useful information about locomotion." "Such experience allows the coding agent to derive gait-related control rules, although performance remains less consistent across different AntMaze datasets."

> "These results demonstrate that readable world models can substantially reduce the dependence of policy synthesis on dense reward feedback."

(Table 10 on observation settings begins at the end of this chunk but is cut off after its caption line, so its numbers are not covered here.)
**Covers:** Sections 6.1 (tail), 6.2 (online FourRooms / offline Kitchen), 7 intro, 7.1 sparse-reward online and offline (Tables 9 and 2 as cited in chunk)
