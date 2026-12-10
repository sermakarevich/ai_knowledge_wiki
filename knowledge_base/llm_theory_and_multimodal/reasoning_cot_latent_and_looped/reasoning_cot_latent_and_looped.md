# Reasoning: CoT, Latent and Looped

Part of [[../llm_theory_and_multimodal|llm_theory_and_multimodal]] — How models reason: chain-of-thought vs latent thought, looped/recurrent reasoning, and inference-time aggregation.

## Papers

- [[FormalComparisonCoTLatentThought/summary]] — Formal proof that CoT enables PSPACE reasoning via sequential token positions while latent thought is bounded by NC; yields principled criteria for choosing between the two paradigms.
- [[LLMReasoningIsLatent/summary]] — "Reasoning" conflates visible CoT, latent state dynamics, and generic compute; dominant factor depends on task.
- [[WhyWeThink/summary]] — Survey of test-time compute & chain-of-thought: why extended thinking helps and may not be transparent.
- [[LoopThinkGeneralize/summary]] — Recurrent-depth transformers overcome systematic generalization and depth-extrapolation failures via three-stage grokking; scaling inference-time iterations extends reasoning to chain lengths never seen during training.
- [[MechanisticAnalysisLoopedReasoning/summary]] — Looped transformers develop per-layer cyclic fixed points; each iteration recapitulates staged inference.
- [[PowerAndLimitationsOfAggregation/summary]] — Characterizes when aggregating identical LLM outputs expands achievable outputs; three necessary mechanisms.
