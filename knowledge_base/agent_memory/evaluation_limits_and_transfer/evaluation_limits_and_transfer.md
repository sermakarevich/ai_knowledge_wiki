# Evaluation, Limits and Transfer

Part of [[../agent_memory|agent_memory]] — Where memory helps, where it hurts, and whether it transfers: benchmarks, ablations, and curses.

## Papers

- [[IsComplexAgenticMemoryAlwaysNeeded/summary]] — Plain search over past messages beats complex memory systems on most long-conversation tests — before buying a memory layer, try retrieval over raw history.
- [[MemoryMattersButRetrievalIsNotEnough/summary]] — Three memory tools raise step completion on multi-step shopping tasks, yet almost no run gets all six steps; more stored notes alone do not help.
- [[TheMemoryCurse/summary]] — Expanding LLM agent context/history length degrades cooperation in 18/28 model-game settings; caused by collapse of forward-looking reasoning, not paranoia, and fixable via memory sanitization or LoRA fine-tuning.
- [[WhereSelfEvolvingMemorySystemsLoseTheirGains/summary]] — Self-evolving memory plateaus because scores wobble with no changes and fixes for one question break others; per-question traces over rounds show the decay.
- [[MemoryTransferLearning/summary]] — Cross-domain memory transfer works at high abstraction (Insights) not raw traces; abstract meta-knowledge travels.

- [[AreWeReadyForAnAgentNativeMemorySystem/summary]] — Benchmarks 12 memory systems plus two baselines across 11 datasets in a four-module framework, finding no single architecture dominates every workload bottleneck.
