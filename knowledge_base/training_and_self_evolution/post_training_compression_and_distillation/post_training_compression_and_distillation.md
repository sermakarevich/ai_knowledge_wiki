# Post-Training Compression and Distillation

Part of [[../training_and_self_evolution|training_and_self_evolution]] — Compiling capability down: quantization, distilling agentic workflows into weights, and internalized reasoning.

## Papers

-QDAClosedLoopQuantizationDesign/summary]] — Agent searches post-training quantization recipes per model and precision using KL divergence on unseen reasoning traces; recovers 98.3% of FP8 accuracy on GLM-5.3-Flash.
-LatentAgentsInternalizedDebate/summary]] — Two-stage SFT + GRPO internalizes multi-agent debate into a single LLM; 79–94% fewer tokens at equivalent accuracy, with distinct agent reasoning styles as separable activation subspaces.
-ThinkingWithoutWords/summary]] — Post-training recipe replacing verbal CoT with discrete abstract tokens; bottlenecked SFT + GRPO teaches LLMs a compact reasoning language, achieving 4x–12x fewer tokens at comparable accuracy.
-ModelCarving/summary]] — Start bigger than needed and let training switch off unearned parts; saved compute buys more text, leaving a smaller faster model at the end.
-MetaChainOfThought/summary]] — Frames CoT reasoning as inference over a latent search process; trains via MCTS/A*-linearized traces + RL post-training; includes Big MATH (1M+ verifiable math problems).

- [[CompilingAgenticWorkflowsIntoLLMWeights/summary]] — Compiles flowchart procedures into small-model weights via synthetic conversations, removing runtime orchestration; retains most frontier quality at orders-of-magnitude lower cost.
