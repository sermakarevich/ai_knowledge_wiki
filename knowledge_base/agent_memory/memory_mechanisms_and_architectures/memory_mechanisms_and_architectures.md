# Memory Mechanisms and Architectures

Part of [[../agent_memory|agent_memory]] — How memory works: timing, collaboration, procedural stores, and architectures from stateless to zero-extraction.

## Papers

- [[MemCollab/summary]] — Contrastive trajectory distillation between heterogeneous agents; Qwen-7B 57.1%→71.6%.
- [[MemFactory/summary]] — Unified training + inference framework for memory-augmented agents with modular Extractors/Updaters/Retrievers; GRPO-based RL training yields 7–15% gains on long-context tasks, single-GPU.
- [[MementoTeachingLlmsToManageTheirOwnContext/summary]] — Trains LLMs to compress reasoning blocks into dense summaries; 2-3x KV cache reduction.
- [[MemSearchO1/summary]] — Replaces cumulative context with seed-anchored memory fragments + path retracing; +21.9% F1.
- [[OcrMemory/summary]] — Stores LLM agent interaction histories as compressed visual images (~10× token compression); Locate-and-Transcribe OCR retrieval achieves 100% faithfulness on Mind2Web and AppWorld long-horizon benchmarks.
- [[StatelessDecisionMemory/summary]] — DPM replaces incremental summarization with an append-only event log + single temperature-0 projection at decision time; 7–15× faster, deterministically replayable, outperforms stateful memory at tight budgets (+0.515 FRP).
- [[ZeroMem/summary]] — Eliminates all LLM calls from memory operations via non-generative entity-context graph + four-level temporal hierarchy over raw traces; beats GAM by ~5 F1 with zero memory-operation tokens.
- [[MemoryIntelligenceAgent/summary]] — Manager-Planner-Executor architecture with bidirectional memory (parametric + non-parametric); +5.5-7.5 points on 11 benchmarks.

- [[AutoMem/summary]] — Treats file-system memory operations as a trainable skill with scaffold optimization plus a memory-specialist adapter, lifting progression 2–4x on BALROG games.
- [[JustInTimeMemory/summary]] — Stores raw trajectories and curates task-conditioned briefings at read time with a trained curator, gaining 16.2, 16.3, and 3.9 points on ALFWorld, WebShop, and tau-bench.
- [[NapMem/summary]] — Navigates a four-level memory pyramid with five explicit memory tools under a trained 9B policy, beating Mem0, Zep, and MemoryOS variants on persona benchmarks.
- [[NeuralProceduralMemory/summary]] — Encodes procedural memory as training-free activation steering vectors distilled from contrastive trajectory pairs, matching textual baselines and combining best with them.
