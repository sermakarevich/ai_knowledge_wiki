[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmarks and Baselines
**In one sentence:** Memory-augmented conversation is evaluated on four benchmarks (LoCoMo, LongMemEval, MEME, MemoryAgentBench) against twelve memory systems plus Full-context under aligned evaluation settings detailed in the appendices.
## Key points
- Four benchmarks are used: LoCoMo (10 conversations; 1,540 non-adversarial questions on single-hop, multi-hop, temporal, and open-domain reasoning), LongMemEval (500 examples on recall, temporal reasoning, preferences, and updates), MEME (100 episodes; 1,188 phase-specific questions on dynamic memory updates and complex memory dependency understanding), and MemoryAgentBench (2,071 questions from 14 sources on accurate retrieval, test-time learning, long-range understanding, and conflict resolution).
- Twelve memory-system baselines are compared: EverMemOS, MemOS, EMem, SimpleMem, MemU, MemMachine, Mem0, Memora, Nemori, MemoryOS, A-MEM, and RecMem, alongside Full-context.
- On LoCoMo and LongMemEval, RAW-RAG is evaluated under settings fully aligned with the corresponding comparison settings, as detailed in Appendix A.
- On MEME and MemoryAgentBench, all systems follow the same evaluation procedure.
- Comparisons under aligned evaluation settings and their scope are presented in Appendix A, with benchmark tasks and baseline settings detailed in Appendices D.1 and D.3.
- Appendix A.4 reports evidence lengths and 5,000-token controls, where RAW-RAG remains competitive.
---
## 4.1 Benchmarks and baselines
**Covers:** Evaluation setup: benchmarks and baselines used

> "We evaluate memory-augmented conversation on four benchmarks, namely LoCoMo (10 conversations; 1,540 non-adversarial questions on single-hop, multi-hop, temporal, and open-domain reasoning) [27], LongMemEval (500 examples on recall, temporal reasoning, preferences, and updates) [50], MEME (100 episodes; 1,188 phase-specific questions on dynamic memory updates and complex memory dependency understanding) [15], and MemoryAgentBench (2,071 questions from 14 sources on accurate retrieval, test-time learning, long-range understanding, and conflict resolution) [11]."

> "Baselines include EverMemOS [10], MemOS [21], EMem [59], SimpleMem [23], MemU [31], MemMachine [49], Mem0 [4], Memora [53], Nemori [30], MemoryOS [16], A-MEM [54], and RecMem [5], alongside Full-context."

Evaluation alignment:

| Benchmark | Alignment claim |
|---|---|
| LoCoMo and LongMemEval | RAW-RAG evaluated "under settings fully aligned with the corresponding comparison settings, as detailed in Appendix A" |
| MEME and MemoryAgentBench | "all systems follow the same evaluation procedure" |

Supporting detail locations stated in the chunk:

| Detail | Location given |
|---|---|
| Aligned evaluation settings and their scope | Appendix A |
| Benchmark tasks and baseline settings | Appendices D.1 and D.3 |
| Evidence lengths and 5,000-token controls (RAW-RAG remains competitive) | Appendix A.4 |
