# Reinforcement Learning Methods

Part of [[../training_and_self_evolution|training_and_self_evolution]] — How to run and supervise RL: autonomous RL loops, long-horizon training, new objectives, and critiques of RL itself.

## Papers

-AutoRLAutonomousReinforcementLearning/summary]] — Multi-agent system supervises a live RL run like a researcher: watches training, debates fixes, patches the run; repairs degrading runs and sustains 14.7-day coding-agent training.
-LongHorizonLLMTraining/summary]] — Identifies task horizon length as an independent RL training bottleneck; macro actions and subgoal decomposition with dense rewards robustly stabilize training and generalize to longer unseen horizons.
-PocketRL/summary]] — Trains a 7B model with RL on math on one RTX 5090 in under 8 hours for under $5 — matching far more expensive setups.
-DoWeStillNeedReinforcementLearningWhenWeCanReadTheWorldModel/summary]] — An agent that reads the task code and writes explicit instructions after a few tests matches RL-trained policies on the tested tasks.

- [[RightInTheRightWay/summary]] — Introduces gating of verifiable correctness with a feature-space adversary matching human demonstrations; matches RL accuracy while improving diversity and blocking reward hacking.
- [[JERPExperientialRulesPolicies/summary]] — Jointly trains a policy and a natural-language rule pool from the same trajectories via contrastive reflection; beats ReAct, Reflexion, and GRPO on long-horizon tasks.
