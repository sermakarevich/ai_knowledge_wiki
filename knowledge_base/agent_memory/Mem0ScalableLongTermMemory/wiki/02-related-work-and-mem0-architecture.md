> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Mem0 Architecture: Extraction and Update Phases

**In one sentence:** Mem0 handles long conversations by using an LLM to extract salient facts from each new message pair and then deciding (ADD, UPDATE, DELETE or NOOP) how each fact changes a stored memory base, while Mem0g stores the same memories as an entity-relationship graph.

## Key points

- Models degrade over distant tokens (Guo et al., 2024; Nelson et al., 2024), which hurts high-stakes domains such as healthcare, education and enterprise support where continuity and trust matter.
- A robust AI memory should selectively store important information, consolidate related concepts, and retrieve relevant details when needed, mirroring human cognition (He et al., 2024).
- The paper introduces Mem0 and Mem0g (Mem0 plus graph-based memory); on the LOCOMO benchmark both outperform memory-augmented architectures, RAG methods, and open-source and proprietary solutions while using significantly less compute.
- Mem0 has 91% lower response times than full-context approaches.
- The extraction phase builds a prompt P = (S, {m_(t−m), ..., m_(t−2)}, m_(t−1), m_t) from a conversation summary S, recent messages, and the new message pair, and an LLM function ϕ(P) returns candidate memories Ω = {ω1, ..., ωn}.
- The update phase retrieves the top s similar memories by vector embedding for each candidate fact; the LLM then picks one of four operations via a tool call: ADD, UPDATE, DELETE, NOOP. No separate classifier is used.
- An asynchronous module refreshes the summary periodically, so extraction gets up-to-date context without adding processing delay.
- Experiments used m = 10 previous messages, s = 10 similar memories, GPT-4o-mini for all LLM operations, and dense embeddings in the vector database.
- Mem0g models memory as a directed labeled graph G = (V, E, L); nodes hold an entity type, an embedding vector e_v and a creation timestamp t_v, and relationships are triplets (v_s, r, v_d).

---

## Motivation (end of the introduction)

Models degrade over distant tokens (Guo et al., 2024, Nelson et al., 2024). The chunk calls this "particularly problematic in high-stakes domains such as healthcare, education, and enterprise support, where maintaining continuity and trust is crucial" (Hatalis et al., 2023).

Memory systems must "go beyond static context extension." Such a memory should:

- selectively store important information
- consolidate related concepts
- retrieve relevant details when needed

The payoff named is AI agents that keep consistent personas, track evolving user preferences, and build on prior exchanges, moving AI "from transient, forgetful responders into reliable, long-term collaborators."

## Contributions

The paper targets the inability to keep coherent reasoning across extended conversations spanning different sessions.

| Item | Claim |
|---|---|
| Mem0 (pronounced mem-zero) | Dynamically captures, organizes and retrieves salient information from ongoing conversations |
| Mem0g | Adds graph-based memory representations to model complex relationships |
| Accuracy | Outperforms existing memory systems on LOCOMO across diverse question types |
| Compute | Significantly lower computational resources |
| Latency | 91% lower response times than full-context approaches |

Target applications: personal tutoring, healthcare, personalized assistance.

## 2. Proposed Methods

Two architectures are introduced:

1. **Mem0**: extracts, evaluates and manages salient information through dedicated modules for memory extraction and updation. It processes a pair of messages between two users or a user and an assistant.
2. **Mem0g**: stores memories as directed labeled graphs, with entities as nodes and relationships as edges. This supports reasoning across interconnected facts, especially queries that navigate relational paths across multiple memories.

## 2.1 Mem0

The pipeline is incremental and has two phases: extraction and update (Figure 2).

### Extraction phase

It starts when a new message pair (m_(t−1), m_t) arrives. The pair is typically a user message and an assistant response. Two context sources are used:

1. A conversation summary S from the database, capturing the semantic content of the whole history.
2. A sequence of recent messages {m_(t−m), ..., m_(t−2)}, where m is a hyperparameter for the recency window.

The summary gives "global thematic understanding"; the recent messages give "granular temporal context that may contain relevant details not consolidated in the summary." An asynchronous summary generation module refreshes S periodically, independent of the main pipeline.

The prompt is P = (S, {m_(t−m), ..., m_(t−2)}, m_(t−1), m_t). The LLM-implemented function ϕ(P) extracts Ω = {ω1, ω2, ..., ωn}, candidate facts about the new exchange.

### Update phase

Each candidate fact ωi ∈ Ω is checked against existing memories for consistency and to avoid redundancy (Algorithm 1, Appendix B). The top s semantically similar memories are retrieved via vector embeddings and shown to the LLM with the candidate through a function-calling interface called a "tool call."

| Operation | When used |
|---|---|
| ADD | New memory, when no semantically equivalent memory exists |
| UPDATE | Augment an existing memory with complementary information |
| DELETE | Remove a memory contradicted by new information |
| NOOP | Candidate needs no change to the knowledge base |

"Rather than using a separate classifier, we leverage the LLM's reasoning capabilities to directly select the appropriate operation." This keeps the knowledge base coherent and temporally consistent.

### Experimental configuration

| Setting | Value |
|---|---|
| m (previous messages) | 10 |
| s (similar memories) | 10 |
| Inference model | GPT-4o-mini |
| Vector database | Dense embeddings for similarity search |

## 2.2 Mem0g

The graph pipeline (Figure 3) captures, stores and retrieves context from natural language (Zhang et al., 2022). Memory is a directed labeled graph G = (V, E, L):

- Nodes V are entities (e.g. Alice, San_Francisco)
- Edges E are relationships (e.g. lives_in)
- Labels L give semantic types to nodes (e.g. Alice - Person, San_Francisco - City)

Each entity node holds three things: an entity type (e.g. Person, Location, Event), an embedding vector e_v for semantic meaning, and metadata including a creation timestamp t_v. Relationships are triplets (v_s, r, v_d) of source node, labeled edge and destination node.

Extraction is a two-stage LLM pipeline. The first stage is an entity extractor that identifies entities and their types: people, locations, objects, concepts, events and attributes. It judges "semantic importance, uniqueness, and persistence." For a travel conversation, entities might include destinations, transportation modes, dates, activities and participant preferences. The chunk ends before the second stage (relationship generation).

**Covers:** end of Section 1 (introduction) through the start of Section 2.2 (Mem0g entity extraction), pages 3–5.
