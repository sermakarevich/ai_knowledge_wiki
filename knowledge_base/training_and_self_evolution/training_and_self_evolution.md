# Training & Self-Evolution

Research on **LLM training methods, post-training, self-improvement loops, and closed-loop agentic evolution** where systems improve themselves across data, architecture, or algorithms.

## Subtopics
- [[agentic_training_environments_and_curricula/agentic_training_environments_and_curricula]] — Where agents learn: simulators, synthetic task suites, scientist-training pipelines, and self-designed curricula. (7 papers)
- [[post_training_compression_and_distillation/post_training_compression_and_distillation]] — Compiling capability down: quantization, distilling agentic workflows into weights, and internalized reasoning. (6 papers)
- [[pretraining_data_and_synthetic_data/pretraining_data_and_synthetic_data]] — What models eat: pretraining corpora, data filtering lessons, synthetic-data factories, and the post-RLHF outlook. (4 papers)
- [[recursive_self_improvement_and_harness_evolution/recursive_self_improvement_and_harness_evolution]] — Systems that improve themselves: RSI theory, harness self-editing loops, stabilization, and formal discovery regimes. (7 papers)
- [[reinforcement_learning_methods/reinforcement_learning_methods]] — How to run and supervise RL: autonomous RL loops, long-horizon training, new objectives, and critiques of RL itself. (6 papers)
- [[self_evolving_multi_agent_systems/self_evolving_multi_agent_systems]] — Populations that co-evolve: multi-agent self-evolution on reasoning, code, kernels, and production ML tasks. (6 papers)

## Tutorials

- [[tutorials/llm_training/index|llm_training]] — LLM training and fine-tuning from zero on one RTX 4090: build a ~110M Qwen3.5-architecture model from scratch (tokenizer, pre-train, SFT, DPO, GRPO, export to GGUF/Ollama) and fine-tune real Qwen models to a cybersecurity domain (LoRA/QLoRA, catastrophic-forgetting mitigations), every number pulled from a runnable `just` + `uv` project.

## Articles

- [[../../media/2026-10-31-llm-training/article|Your chat model is fluent, polite, sometimes wrong and sometimes stubborn: which training stage gave it each habit, and which stage you can still change]] — every training stage (pretraining, mid-training, SFT, preference tuning, RL with checkable answers, distillation, quantisation, the user's own fine-tune) with the quality it gives the user, the data it reads and where that data is thin; built on the llm_training tutorial's runs plus 74 public sources, ~8,900 words.
- [[../../media/2026-10-31-slm-finetuning/article|Can a fine-tuned small model replace your frontier API call: when it wins, what it costs, how many examples you need, and what breaks]] — fine-tuning 1B to 14B models for one narrow task: when they beat a prompted frontier model (LoRA Land, production cases, the Banking77 test), how many examples each task type needs, LoRA vs full fine-tuning settings from the tutorial's ablation and forgetting grid, what breaks (forgetting, format collapse, hallucination, safety, no-headroom evaluation, quantisation), training and serving cost with break-even, and small models in agents; 100 public sources, ~8,600 words.
- [[../../media/2026-12-04-dec-priority-papers/index|December 2026 priority papers (2026-12-04)]] — 21 papers on self-improving memory, agentic RAG, lighter harnesses and cheaper training, each with its distilled wiki summary.
- [[../../media/2026-12-10-dec-priority-papers/index|December 2026 priority papers (2026-12-10)]] — 24 papers on harness cost, recursive self-improvement, multi-agent honesty, science evals, agentic RAG and training, each with its distilled wiki summary.
- [[../../media/2026-12-17-dec-priority-papers/index|December 2026 priority papers (2026-12-17)]] — 22 papers on fixed-quality search, agents building systems, memory control, multi-agent worlds, latent-context harnesses, evaluation under scrutiny and new models, each with its distilled wiki summary and a diagram where applicable.
