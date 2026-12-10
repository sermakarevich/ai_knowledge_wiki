# Memory and Long-Context Evals

Part of [[../evaluation_and_benchmarks|evaluation_and_benchmarks]] — Does it remember: long-context, conversational and continual-learning benchmarks.

## Papers

- [[KnowMeBench/summary]] — Benchmark for evidence-grounded person understanding from long-horizon autobiographies; current memory systems (RAG, Mem0, MemOS) cap at ~22% on psychoanalytic insight tasks.
- [[LOCOMOLongTermConversationalMemory/summary]] — Large-scale benchmark for very long-term conversational memory (~300 turns, 35 sessions); persona-driven event graphs with multimodal turns; observation-based RAG beats raw dialogue, but all models trail humans.
- [[LongMemEval/summary]] — Benchmark for five long-term memory abilities of LLM chat assistants; commercial systems drop 30–64% accuracy; unified indexing-retrieval-reading framework with fact-expanded keys and time-aware queries substantially recovers performance.
- [[MemGallery/summary]] — First benchmark for multimodal long-term conversational memory; 3×3 framework across 13 systems; simple multimodal RAG beats complex architectures; all systems fail on knowledge conflict resolution.
- [[MemoryAgentBench/summary]] — Incremental multi-turn benchmark covering four memory competencies (accurate retrieval, test-time learning, long-range understanding, selective forgetting); no current system excels at all four, and selective forgetting remains nearly unsolved (≤7% multi-hop).
- [[LongHorizonTaskMirage/summary]] — HORIZON benchmark: LLM agents don't degrade linearly on long tasks — they hit a cliff via planning/memory failures.
- [[TauKnowledgeEvaluatingConversationalAgentsOverUnstructuredKnowledge/summary]] — 700-doc retrieval + tool discovery + policy-compliant action benchmark; best model achieves 25.5%.
- [[LLMsCorruptDocumentsDelegation/summary]] — DELEGATE-52 benchmark across 52 professions with Round-Trip Relay Simulation; all 19 tested LLMs degrade documents over time — frontier models corrupt ~25% after 20 interactions.

- [[ContinualLearningBench/summary]] — Introduces a multi-domain continual-learning benchmark with a gain metric isolating online learning, finding plain history beats dedicated memory systems.
