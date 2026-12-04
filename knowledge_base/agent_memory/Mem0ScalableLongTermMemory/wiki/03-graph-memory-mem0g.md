> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Graph Memory (Mem0g) and Experimental Setup

**In one sentence:** Mem0g turns conversations into a Neo4j knowledge graph by having an LLM generate relationship triplets, merging them by embedding similarity, marking outdated edges invalid instead of deleting them, and retrieving with both entity-centric and whole-query triplet matching, and the paper then evaluates it on LOCOMO with LLM-as-a-Judge, token and latency metrics, and several baseline families.

## Key points
- A relationship generator (LLM-based) takes extracted entities and their conversational context and outputs relationship triplets with labels such as `lives_in`, `prefers`, `owns`, `happened_on`; these triplets are the edges of the memory graph.
- When storing a triplet, Mem0 embeds the source and destination entities and searches existing nodes for semantic similarity above a threshold `t`; depending on matches it creates both nodes, one node, or reuses existing nodes before adding the relationship with metadata.
- A conflict detection mechanism finds existing relationships that may clash with new information; an LLM-based update resolver marks obsolete ones as invalid rather than physically removing them, which enables temporal reasoning.
- Retrieval is dual: the entity-centric method finds query entities, matches graph nodes by similarity, and explores incoming and outgoing relationships to build a subgraph; the semantic triplet method embeds the whole query and matches it against textual encodings of every triplet, returning those above a configurable relevance threshold in decreasing similarity order.
- Implementation uses Neo4j as the graph database and GPT-4o-mini with function calling for the extractors and update module.
- LOCOMO has 10 conversations, about 600 dialogues and 26000 tokens each on average, with about 200 questions per conversation (single-hop, multi-hop, temporal, open-domain); the adversarial category was excluded because ground truth answers were unavailable.
- Metrics: F1 and BLEU-1 are criticised for rewarding lexical overlap (for example "Alice was born in March" vs "Alice is born in July"), so LLM-as-a-Judge (J) is added, with 10 independent runs reporting mean ±1 standard deviation; deployment metrics are token consumption (`cl100k_base`), search latency and total latency.
- Baselines include established LOCOMO methods (LoCoMo, ReadAgent, MemoryBank, MemGPT, A-Mem), open-source memory such as LangMem, RAG with chunk sizes 128 to 8192 tokens and k in {1, 2}, and full-context processing.

---

## Relationship generator
- "Next, a relationship generator component derives meaningful connections between these entities, establishing a set of relationship triplets that capture the semantic structure of the information."
- The LLM-based module examines linguistic patterns, contextual cues and domain knowledge. For each potential entity pair it decides whether a meaningful relationship exists and, if so, labels it (e.g. `lives_in`, `prefers`, `owns`, `happened_on`).
- Prompt engineering guides the LLM to reason about both explicit statements and implicit information in the dialogue. The resulting triplets form the graph edges and "enable complex reasoning across interconnected information."

## Storage and update strategy
- For each new triple, embeddings are computed for source and destination entities, then existing nodes with similarity above threshold `t` are searched.
- Node outcomes: create both nodes, create only one, or use existing nodes, then establish the relationship with metadata.
- Conflict detection identifies potentially conflicting existing relationships when new information arrives. The LLM-based update resolver can mark relationships obsolete, "marking them as invalid rather than physically removing them to enable temporal reasoning."

## Memory retrieval (dual approach)
| Method | How it works |
|---|---|
| Entity-centric | Identify key entities in the query, locate matching nodes by semantic similarity, explore incoming and outgoing relationships from these anchor nodes, build a subgraph of relevant context |
| Semantic triplet | Encode the whole query as one dense vector, match against textual encodings of each triplet, compute fine-grained similarity to all triplets, return only those above a configurable relevance threshold, ranked by decreasing similarity |

The paper says this lets Mem0 handle "both targeted entity-focused questions and broader conceptual queries with equal effectiveness."

## Implementation
- Neo4j is the graph database.
- LLM-based extractors and the update module use GPT-4o-mini with function calling for structured extraction from unstructured text.
- Combining graph representations, semantic embeddings and LLM extraction gives "both the structural richness needed for complex reasoning and the semantic flexibility required for natural language understanding."

## 3. Experimental setup

### 3.1 Dataset
- LOCOMO (Maharana et al., 2024) evaluates long-term conversational memory: 10 extended multi-session conversations, each about 600 dialogues and 26000 tokens on average, between two individuals discussing daily experiences or past events.
- About 200 questions per conversation on average, with ground truth answers, in types single-hop, multi-hop, temporal and open-domain.
- The original adversarial category (testing recognition of unanswerable questions) was excluded: ground truth answers were unavailable, and the expected behaviour is that the agent recognises them as unanswerable.

### 3.2 Evaluation metrics
**Performance metrics**
- Prior work relied on lexical metrics F1 and BLEU-1, which give high scores to answers with critical factual errors when other tokens overlap.
- LLM-as-a-Judge (J) is used as a complement: a separate, more capable LLM assesses factual accuracy, relevance, completeness and contextual appropriateness from the question, ground truth and generated answer.
- Because J is stochastic, 10 independent runs per method over the entire dataset are reported as mean ±1 standard deviation (details in Appendix A).

**Deployment metrics**
| Metric | Definition |
|---|---|
| Token consumption | Tokens retrieved as context, counted with `cl100k_base` (tiktoken); for memory systems these are retrieved memories, for RAG the total tokens of retrieved chunks |
| Search latency | Total time to search memory (memory-based) or chunks (RAG) |
| Total latency | Retrieval time plus answer generation time with the LLM |

The paper notes the trade-off: more sophisticated memory architectures may give higher factual accuracy at the cost of more tokens and latency.

### 3.3 Baselines
Six categories are compared; temperature is set to 0 where applicable for reproducibility.
- **Established LOCOMO benchmarks:** LoCoMo (Maharana et al., 2024), ReadAgent (Lee et al., 2024), MemoryBank (Zhong et al., 2024), MemGPT (Packer et al., 2023), A-Mem (Xu et al., 2025); metrics where gpt-4o-mini was used for evaluation are selected (Appendix C).
- **Open-source memory solutions:** e.g. LangMem (Hot Path), not previously evaluated on LOCOMO; initialised with gpt-4o-mini and text-embedding-small-3.
- **RAG:** the conversation history is treated as a document collection, split into fixed chunks of 128, 256, 512, 1024, 2048, 4096 and 8192 tokens (8192 is the embedding model maximum), embedded with text-embedding-small-3. The top k chunks by similarity are concatenated, with k in {1, 2} (k=2 means up to 16384 tokens). k>2 is avoided because the average conversation (26000 tokens) would be nearly fully covered, negating selective retrieval.
- **Full-context processing:** the entire conversation goes into the LLM context window. Simple, but token cost and latency grow with conversation length; it serves as a reference point.

(The text names six categories but this chunk lists only four before it ends; the remaining ones appear later in the paper.)

**Covers:** end of Section 2 (relationship generator, storage and update, retrieval, implementation) through Section 3.3 (dataset, metrics, first baselines), pages 6-8
