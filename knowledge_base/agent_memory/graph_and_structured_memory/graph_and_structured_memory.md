# Graph and Structured Memory

Part of [[../agent_memory|agent_memory]] — Memory with shape: graph-augmented, self-organizing, and schema-structured stores.

## Papers

- [[GaamaGraphAugmentedAssociativeMemoryForAgents/summary]] — Hierarchical KG with concept-mediated nodes + hybrid PageRank+semantic retrieval; 78.9% LoCoMo-10.
- [[GraphBasedAgentMemory/summary]] — First comprehensive survey of graph-based agent memory; unifies all memory types as graph special cases and organizes the field around a four-stage lifecycle (extraction, storage, retrieval, evolution).
- [[SomemSelfOrganizingMemory/summary]] — Agent organizes its own memory as linked Markdown documents with evidence links to immutable sources; beats fixed schemas on LoCoMo, BEAM-100K and LongMemEval.
- [[ArtifactsAsMemoryBeyondAgentBoundary/summary]] — Formalizes environmental artifacts as external agent memory in RL; proves the Artifact Reduction Theorem showing observable traces lower required internal capacity, validated with Q-learning and DQN in maze tasks.
- [[StructMem/summary]] — Hierarchical memory organizes events with dual-perspective (factual + relational) extraction and periodic cross-event consolidation; 76.82% on LoCoMo, ~18x fewer tokens than graph-based baselines.

- [[PydanticAgentMemorySchema/summary]] — Constrains graph-memory extraction with upfront entity and edge ontologies so agents store typed, traversable relationships supporting multi-hop queries.
