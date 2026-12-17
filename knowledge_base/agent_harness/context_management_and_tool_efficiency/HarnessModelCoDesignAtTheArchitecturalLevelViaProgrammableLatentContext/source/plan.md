# Plan — Harness/Model Co-Design at the Architectural Level via Programmable Latent Context

Source: https://arxiv.org/pdf/2612.15697
Type: Paper
Research dir: /Users/sergii_makarevych/ai/knowledge/research/HarnessModelCoDesignAtTheArchitecturalLevelViaProgrammableLatentContext

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-harness-model-co-design-at-the-architectural-lev | 01-introduction-and-activation-context.md | Title, abstract, introduction: token-channel information loss in harnesses, proposed Activation Contexts, three write modes, contributions, and start of Section 2. |
| 02-harnesses-build-their-behaviors-on-top | 02-activation-context-interface-training-and-engine.md | Completions interface, Activation Context interface and write modes (Input Embeddings, Hidden Residuals, All-Layer KVs), AC encoder training, and engine/KV-cache implementation. |
| 03-datasets-and-benchmarks-we-evaluate-on | 03-retrieval-qa-and-corpus-compression.md | Evaluation setup, Retrieval Q/A on HotpotQA, and Latent Corpus Compression on LongHealth versus Cartridges and Attention Matching. |
| 04-overview-a-common-form-of-test-time | 04-trajectory-compaction-and-multi-agent-synthesis.md | Agent Trajectory Compaction on Long Code Arena and Multi-Agent Synthesis on DeepMath-103K, plus start of training ablations. |
| 05-prefill-but-pay-for-an-encoder | 05-training-ablations-and-related-work.md | Training/efficiency ablations (reconstruction-first, reader adaptation, encoder size, time-to-first-token), related work, and conclusion. |
| 06-d-zhai-x-unterthiner-t-dehghani | 06-references-a-to-d.md | Bibliography entries (first part, surnames around D) — reference material only, use for citations in other pages rather than a standalone narrative. |
| 07-sun-x-li-x-yang-y | 07-references-s-to-z.md | Bibliography continuation (surnames around S onward) — reference material only, use for citations in other pages rather than a standalone narrative. |
| 08-reader-encoder-qwen3-5-9b-frozen | 08-appendix-hyperparameters.md | Appendix hyperparameter/implementation tables, including reader/encoder Qwen3.5-9B frozen configurations per workload. |
