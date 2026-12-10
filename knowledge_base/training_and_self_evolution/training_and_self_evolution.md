# Training & Self-Evolution

Research on **LLM training methods, post-training, self-improvement loops, and closed-loop agentic evolution** where systems improve themselves across data, architecture, or algorithms.

## Papers

- [[GuardStabilizingRSI/summary]] — Grader-free continual harness evolution: Turn-0 checklists separate newly broken from never-solved behavior, gated parallel edits give 19/19 non-regressive promotions with 54.5% fewer tokens.
- [[QDAClosedLoopQuantizationDesign/summary]] — Agent searches post-training quantization recipes per model and precision using KL divergence on unseen reasoning traces; recovers 98.3% of FP8 accuracy on GLM-5.3-Flash.
- [[SelfImproveUntoldDoAgentsNeedTelling/summary]] — Frozen model with compute and simple tools invents its own learning procedure — calibrated difficulty, A/B tests, self-built validation — without being taught how to improve.
- [[AutoRLAutonomousReinforcementLearning/summary]] — Multi-agent system supervises a live RL run like a researcher: watches training, debates fixes, patches the run; repairs degrading runs and sustains 14.7-day coding-agent training.
- [[CompoundingKernelSelfImprovingZeroToFirst/summary]] — Over a thousand agents write GPU kernels from scratch by search with automatic verification: 235/235 verified kernels, first on SOL-ExecBench L1/L2/Quant boards, ~4.4x mean speedup.
- [[AgenticQwen/summary]] — Dual-flywheel RL framework trains small models (8B/30B) for industrial tool use by iteratively generating harder tasks from model failures; AgenticQwen-8B doubles vanilla Qwen3-8B's agentic benchmark score.
- [[AgentWorld/summary]] — Mines 1,978 stateful real-world environments (19,822 tools) for agent RL; a diagnostic arena targets weak environments, driving monotonic gains across 23 agentic benchmarks.
- [[AsiEvolveAiAcceleratesAi/summary]] — Closed-loop agentic framework autonomously improves neural architectures, data curation, and RL algorithms in all three domains.
- [[DoWeStillNeedReinforcementLearningWhenWeCanReadTheWorldModel/summary]] — An agent that reads the task code and writes explicit instructions after a few tests matches RL-trained policies on the tested tasks.
- [[LatentAgentsInternalizedDebate/summary]] — Two-stage SFT + GRPO internalizes multi-agent debate into a single LLM; 79–94% fewer tokens at equivalent accuracy, with distinct agent reasoning styles as separable activation subspaces.
- [[LongHorizonLLMTraining/summary]] — Identifies task horizon length as an independent RL training bottleneck; macro actions and subgoal decomposition with dense rewards robustly stabilize training and generalize to longer unseen horizons.
- [[MetaChainOfThought/summary]] — Frames CoT reasoning as inference over a latent search process; trains via MCTS/A*-linearized traces + RL post-training; includes Big MATH (1M+ verifiable math problems).
- [[ModelCarving/summary]] — Start bigger than needed and let training switch off unearned parts; saved compute buys more text, leaving a smaller faster model at the end.
- [[NativeEvolutionLLMAgents/summary]] — Trains agents to spontaneously explore environments and distill structured World Knowledge before tasks, reward-free; SFT+RFT yields ~19% accuracy gain on web navigation; K transfers across model families.
- [[PocketRL/summary]] — Trains a 7B model with RL on math on one RTX 5090 in under 8 hours for under $5 — matching far more expensive setups.
- [[SageMultiAgentSelfEvolutionForLlmReasoning/summary]] — 4-agent Challenger-Planner-Solver-Critic co-evolves reasoning in math/code from 500 seed examples.
- [[SelfEvolvingPostTraining/summary]] — LLMs self-improve math reasoning by fine-tuning on their own low-temperature samples; +11.3 avg on six math benchmarks.
- [[SelfImprovingPretraining/summary]] — Uses a post-trained model to rewrite raw pretraining corpora (prefix-conditioned suffix generation + curriculum mixing) before training new foundation models; improves reasoning, factuality, and safety at no extra pretraining compute.
- [[ThinkingWithoutWords/summary]] — Post-training recipe replacing verbal CoT with discrete abstract tokens; bottlenecked SFT + GRPO teaches LLMs a compact reasoning language, achieving 4x–12x fewer tokens at comparable accuracy.
- [[TrainingReasoningModelsInSimulationToNativelyUseRealRobots/summary]] — Reasoning model practices robot-arm tasks in photoreal simulation with verbal planning, then transfers to real robots with no real-world training.
- [[WhatImprovesWhoDrivesIt/summary]] — Roadmap of recursive self-improvement by what changes and what feedback guides it; improving at the current job does not automatically generalize.


## Tutorials

- [[tutorials/llm_training/index|llm_training]] — LLM training and fine-tuning from zero on one RTX 4090: build a ~110M Qwen3.5-architecture model from scratch (tokenizer, pre-train, SFT, DPO, GRPO, export to GGUF/Ollama) and fine-tune real Qwen models to a cybersecurity domain (LoRA/QLoRA, catastrophic-forgetting mitigations), every number pulled from a runnable `just` + `uv` project.

## Articles

- [[../../media/2026-10-31-llm-training/article|Your chat model is fluent, polite, sometimes wrong and sometimes stubborn: which training stage gave it each habit, and which stage you can still change]] — every training stage (pretraining, mid-training, SFT, preference tuning, RL with checkable answers, distillation, quantisation, the user's own fine-tune) with the quality it gives the user, the data it reads and where that data is thin; built on the llm_training tutorial's runs plus 74 public sources, ~8,900 words.
- [[../../media/2026-10-31-slm-finetuning/article|Can a fine-tuned small model replace your frontier API call: when it wins, what it costs, how many examples you need, and what breaks]] — fine-tuning 1B to 14B models for one narrow task: when they beat a prompted frontier model (LoRA Land, production cases, the Banking77 test), how many examples each task type needs, LoRA vs full fine-tuning settings from the tutorial's ablation and forgetting grid, what breaks (forgetting, format collapse, hallucination, safety, no-headroom evaluation, quantisation), training and serving cost with break-even, and small models in agents; 100 public sources, ~8,600 words.
- [[../../media/2026-12-04-dec-priority-papers/index|December 2026 priority papers (2026-12-04)]] — 21 papers on self-improving memory, agentic RAG, lighter harnesses and cheaper training, each with its distilled wiki summary.
