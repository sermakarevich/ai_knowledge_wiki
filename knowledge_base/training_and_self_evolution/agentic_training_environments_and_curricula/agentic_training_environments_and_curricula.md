# Agentic Training Environments and Curricula

Part of [[../training_and_self_evolution|training_and_self_evolution]] — Where agents learn: simulators, synthetic task suites, scientist-training pipelines, and self-designed curricula.

## Papers

-AgentWorld/summary]] — Mines 1,978 stateful real-world environments (19,822 tools) for agent RL; a diagnostic arena targets weak environments, driving monotonic gains across 23 agentic benchmarks.
-AgenticQwen/summary]] — Dual-flywheel RL framework trains small models (8B/30B) for industrial tool use by iteratively generating harder tasks from model failures; AgenticQwen-8B doubles vanilla Qwen3-8B's agentic benchmark score.
-TrainingReasoningModelsInSimulationToNativelyUseRealRobots/summary]] — Reasoning model practices robot-arm tasks in photoreal simulation with verbal planning, then transfers to real robots with no real-world training.

- [[QuestFrontierDeepResearchAgents/summary]] — Trains small open deep-research agents on thousands of synthetic rubric-tree tasks; the largest matches proprietary DeepResearch across benchmarks.
- [[TrainingAIScientistsToReplicateResearch/summary]] — Builds figure-replication tasks with a rubric judge to RL-train a research agent; beats frontier models on in-distribution and held-out sets.
- [[TraineeToTrainer/summary]] — Lets a policy model redesign its own generator parameters from failure breakdowns; a small model beats frontier ones on valid and optimal rates.
- [[AutoTTS/summary]] — Automates test-time controller discovery via offline replay with single-parameter tuning and trace feedback; outperforms handcrafted baselines cheaply and quickly.
