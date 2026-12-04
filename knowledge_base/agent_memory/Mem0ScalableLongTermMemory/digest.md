> [[index|Wiki]] | [[summary|Summary]]

# Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory — Digest

## 1. [[wiki/01-intro-and-motivation|Mem0: Intro and Motivation]]

**In one sentence:** LLMs forget everything outside their fixed context window, and even very long windows only delay this problem, so the authors propose Mem0 (and a graph variant) as a scalable persistent memory that beats existing memory systems on LOCOMO while cutting latency and token cost by about 90%.

### Key points
- Mem0 is a memory-centric architecture that dynamically extracts, consolidates and retrieves salient information from ongoing conversations; an enhanced variant adds graph-based memory to capture relational structure.
- Evaluation is on the LOCOMO benchmark across four question types: single-hop, temporal, multi-hop and open-domain; both methods "consistently outperform all existing memory systems".
- Mem0 reaches a 26% relative improvement in the LLM-as-a-Judge metric over OpenAI; the graph variant scores around 2% higher overall than base Mem0.
- Versus the full-context approach, Mem0 has a 91% lower p95 latency and saves more than 90% token cost.
- Six baseline categories are compared: memory-augmented systems, RAG with varying chunk sizes and k-values, full-context, an open-source memory solution, a proprietary model system, and a dedicated memory management platform.
- Fixed context windows break multi-session coherence: agents forget preferences, repeat questions and contradict established facts (Figure 1: a vegetarian, dairy-free user gets chicken suggested).
- Bigger windows only delay the issue (GPT-4 128K, o1 200K, Claude 3.7 Sonnet 200K, Gemini at least 10M tokens). History eventually exceeds any limit, and conversations are not thematically continuous, so key facts get buried in irrelevant tokens.
- Longer contexts also do not guarantee effective retrieval or use of past information (the chunk ends mid-sentence on attention mechanisms).

## 2. [[wiki/02-related-work-and-mem0-architecture|Mem0 Architecture: Extraction and Update Phases]]

**In one sentence:** Mem0 handles long conversations by using an LLM to extract salient facts from each new message pair and then deciding (ADD, UPDATE, DELETE or NOOP) how each fact changes a stored memory base, while Mem0g stores the same memories as an entity-relationship graph.

### Key points
- Models degrade over distant tokens (Guo et al., 2024; Nelson et al., 2024), which hurts high-stakes domains such as healthcare, education and enterprise support where continuity and trust matter.
- A robust AI memory should selectively store important information, consolidate related concepts, and retrieve relevant details when needed, mirroring human cognition (He et al., 2024).
- The paper introduces Mem0 and Mem0g (Mem0 plus graph-based memory); on the LOCOMO benchmark both outperform memory-augmented architectures, RAG methods, and open-source and proprietary solutions while using significantly less compute.
- Mem0 has 91% lower response times than full-context approaches.
- The extraction phase builds a prompt P = (S, {m_(t−m), ..., m_(t−2)}, m_(t−1), m_t) from a conversation summary S, recent messages, and the new message pair, and an LLM function ϕ(P) returns candidate memories Ω = {ω1, ..., ωn}.
- The update phase retrieves the top s similar memories by vector embedding for each candidate fact; the LLM then picks one of four operations via a tool call: ADD, UPDATE, DELETE, NOOP. No separate classifier is used.
- An asynchronous module refreshes the summary periodically, so extraction gets up-to-date context without adding processing delay.
- Experiments used m = 10 previous messages, s = 10 similar memories, GPT-4o-mini for all LLM operations, and dense embeddings in the vector database.
- Mem0g models memory as a directed labeled graph G = (V, E, L); nodes hold an entity type, an embedding vector e_v and a creation timestamp t_v, and relationships are triplets (v_s, r, v_d).

## 3. [[wiki/03-graph-memory-mem0g|Graph Memory (Mem0g) and Experimental Setup]]

**In one sentence:** Mem0g turns conversations into a Neo4j knowledge graph by having an LLM generate relationship triplets, merging them by embedding similarity, marking outdated edges invalid instead of deleting them, and retrieving with both entity-centric and whole-query triplet matching, and the paper then evaluates it on LOCOMO with LLM-as-a-Judge, token and latency metrics, and several baseline families.

### Key points
- A relationship generator (LLM-based) takes extracted entities and their conversational context and outputs relationship triplets with labels such as `lives_in`, `prefers`, `owns`, `happened_on`; these triplets are the edges of the memory graph.
- When storing a triplet, Mem0 embeds the source and destination entities and searches existing nodes for semantic similarity above a threshold `t`; depending on matches it creates both nodes, one node, or reuses existing nodes before adding the relationship with metadata.
- A conflict detection mechanism finds existing relationships that may clash with new information; an LLM-based update resolver marks obsolete ones as invalid rather than physically removing them, which enables temporal reasoning.
- Retrieval is dual: the entity-centric method finds query entities, matches graph nodes by similarity, and explores incoming and outgoing relationships to build a subgraph; the semantic triplet method embeds the whole query and matches it against textual encodings of every triplet, returning those above a configurable relevance threshold in decreasing similarity order.
- Implementation uses Neo4j as the graph database and GPT-4o-mini with function calling for the extractors and update module.
- LOCOMO has 10 conversations, about 600 dialogues and 26000 tokens each on average, with about 200 questions per conversation (single-hop, multi-hop, temporal, open-domain); the adversarial category was excluded because ground truth answers were unavailable.
- Metrics: F1 and BLEU-1 are criticised for rewarding lexical overlap (for example "Alice was born in March" vs "Alice is born in July"), so LLM-as-a-Judge (J) is added, with 10 independent runs reporting mean ±1 standard deviation; deployment metrics are token consumption (`cl100k_base`), search latency and total latency.
- Baselines include established LOCOMO methods (LoCoMo, ReadAgent, MemoryBank, MemGPT, A-Mem), open-source memory such as LangMem, RAG with chunk sizes 128 to 8192 tokens and k in {1, 2}, and full-context processing.

## 4. [[wiki/04-baselines-and-results|Baselines and Results on LOCOMO]]

**In one sentence:** The paper feeds all of OpenAI's generated memories as full context and adds Zep as a commercial baseline, then shows that Mem0 and Mem0g beat all baselines on most LOCOMO question types (single-hop, multi-hop, temporal) while Zep narrowly wins open-domain and OpenAI collapses on temporal questions.

### Key points
- OpenAI's ChatGPT memory feature was evaluated with gpt-4o-mini: whole LOCOMO conversations were ingested into single chat sessions, with a prompt asking for memories with timestamps, participant names and conversation text.
- The OpenAI baseline was deliberately given "privileged access to all memories rather than only question-relevant ones", because OpenAI offers no external API for selective memory retrieval.
- Zep (Rasmussen et al., 2025) was run on its platform version, with timestamps preserved alongside conversational content so time-sensitive queries can be answered.
- Single-hop: Mem0 is best (F1=38.72, B1=27.13, J=67.13); Mem0g is slightly lower (J=65.71), so graph structure adds little when the answer sits in one turn. OpenAI is next-best on J (63.79); LangMem and Zep score about 8% relatively less than the paper's models on J.
- Multi-hop: Mem0 leads (F1=28.64, J=51.15); Mem0g adds no gain (J=47.19), which the paper links to possible inefficiency or redundancy of graph representations for integrative tasks.
- Open-domain: Zep wins (F1=49.56, J=76.60), 0.89 points above Mem0g (75.71) and 3.67 above Mem0 (72.93).
- Temporal: Mem0g is best (F1=51.55, J=58.13), Mem0 gets J=55.51; OpenAI scores below 15% (F1 14.04, J 21.71) because most of its generated memories lacked timestamps despite explicit prompting.
- Overall, the paper claims new state-of-the-art marks on all three metrics (F1, B1, J) for most question types.

## 5. [[wiki/05-latency-results|Latency Results: Mem0 and Mem0g vs RAG, Full-Context and Other Memory Systems]]

**In one sentence:** On LOCOMO, Mem0 has the lowest search latency (p50 0.148s, p95 0.200s) and total p95 of 1.440s, and Mem0g adds modest latency (total p95 2.590s) for the best J among memory systems (68.44%), both cutting p95 latency by 92% and 85% versus full-context, which scores highest (about 73% J) but needs about 17s.

### Key points
- Best RAG peaks at about 61% J (k=2, 256 tokens: 60.97%), while Mem0 reaches 66.88% (about 10% relative gain) and Mem0g 68.44% (about 12% relative gain), because they keep salient facts rather than large raw text chunks.
- Full-context (about 26,000 tokens) has the highest J (72.90%) but total latency of p50 9.870s and p95 17.117s, since the model reads the whole conversation on every query.
- Mem0 total p95 is 1.440s (a 92% reduction vs full-context); Mem0g total p95 is 2.590s (an 85% reduction).
- Mem0 has the lowest search latency of all methods (p50 0.148s, p95 0.200s) and lowest total median (0.708s) among methods that do search, thanks to selective retrieval and infra improvements.
- Mem0g search is slower (p50 0.476s, p95 0.657s) yet still faster than all other memory solutions and baselines; total latency p50 1.091s, p95 2.590s.
- LangMem is impractical for interactive use: search p50 17.99s, p95 59.82s, total p50 18.53s.
- A-Mem has search p50 0.668s and total p50 1.410s; Zep has total p50 1.292s; OpenAI skips search (total p50 0.466s, p95 0.889s) but relies on manually pre-extracted memories whose cost is not counted.
- Full-context and large-chunk RAG latency grows with input size (e.g. RAG k=2, 8192 tokens: total p95 9.942s), while memory-based approaches stay consistent regardless of conversation length.

## 6. [[wiki/06-token-cost-and-conclusion|Token Cost, Zep's Operational Delays, and Conclusion]]

**In one sentence:** Mem0 stores a conversation's memory in about 7k tokens (Mem0^g about 14k), far below Zep's 600k+ graph and even below the 26k raw conversation, and it becomes searchable in under a minute, so the paper concludes the two architectures give state-of-the-art accuracy with lower latency and cost.

### Key points
- Memory footprint per conversation (average): Mem0 about 7k tokens; Mem0^g about 14k tokens (roughly double, because graph nodes and relationships are added); Zep over 600k tokens.
- The raw full conversation context, with no memory layer, is about 26k tokens on average. The paper says this is "20 times less relative to Zep's graph".
- Zep's inflation comes from design: it caches a full abstractive summary at every node and also stores facts on the connecting edges, which causes extensive redundancy across the graph.
- Zep has an operational bottleneck: right after memories were added, retrieval often failed to answer queries correctly. Re-running the same searches several hours later gave considerably better results.
- The authors attribute this to Zep's graph construction using multiple asynchronous LLM calls and extensive background processing, which they call impractical for real-time applications.
- Mem0 graph construction finishes in under a minute even in worst-case scenarios, so new memories can be used for answers immediately.
- Conclusion on LOCOMO: relative improvements of 5% (single-hop), 11% (temporal) and 7% (multi-hop) over the best-performing method for each question type, and p95 latency reduced by over 91% versus full-context baselines.
- Future work: optimize graph operations to cut Mem0^g latency overhead, hierarchical memory mixing efficiency with relational structure, more sophisticated consolidation inspired by human cognition, and extension to procedural reasoning and multimodal settings.

## 7. [[wiki/07-appendix-prompts-a|Appendix A: The LLM-as-a-Judge prompt and the Mem0 answer-generation prompt]]

**In one sentence:** The appendix publishes the two prompts behind the evaluation: a lenient CORRECT/WRONG judge prompt adapted from Packer et al. (2023), and the Mem0 answer-generation prompt that gives the model both speakers' timestamped memories plus eight rules (prefer recent memories, convert relative dates, answer in 5–6 words).

### Key points
- The LLM-as-a-Judge prompt adapts elements from the prompt released by Packer et al. (2023).
- The judge labels a generated answer "CORRECT" or "WRONG" given a question, a gold (ground-truth) answer and the generated answer.
- The judge is told to be generous: a longer generated answer counts as CORRECT if it touches on the same topic as the gold answer.
- For time questions, relative references ("last Tuesday", "next month") and different formats ("May 7th" vs "7 May") count as CORRECT if they point to the same date or period.
- The judge gives a one-sentence explanation, then returns only the label as JSON with the key "label"; including both labels would break the evaluation script.
- The Mem0 results-generation prompt supplies memories for two users (`{speaker_1_memories}`, `{speaker_2_memories}`) and the `{question}`.
- Its 8 instructions include: use timestamps, prefer the most recent memory when memories contradict, convert relative time to absolute dates, and keep the answer under 5–6 words.
- The same results-generation prompt is reused for the second variant (the page ends with "(same as previous)").

## 8. [[wiki/08-appendix-prompts-b|Appendix B: Answer Prompt Approach, ChatGPT Prompt, Update Algorithm, Baselines]]

**In one sentence:** The appendix ends the answer prompt with an 8-step "think step by step" procedure over two users' memories and graph relations, then gives the ChatGPT memory-extraction prompt, Algorithm 1 (ADD/UPDATE/DELETE/NOOP memory updates), and short descriptions of the LoCoMo, ReadAgent, MemoryBank, MemGPT and A-Mem baselines.

### Key points
- The answer prompt tells the model to reason in 8 steps, from examining related memories to checking that the final answer is specific and avoids vague time references.
- The prompt is filled per question with four slots: memories and graph relations for speaker 1, memories and graph relations for speaker 2, then the question.
- Step 6 limits the answer to "solely the evidence in the memories", and step 4 asks the model to show its work for relative-time calculations.
- The OpenAI ChatGPT prompt asks it to "extract relevant information from this conversation and create memory entries for each user mentioned", stored with the timestamp. The example is a Caroline/Melanie dialogue dated 8 May 2023.
- Algorithm 1 handles each extracted fact with one of four operations: ADD, UPDATE, DELETE or NOOP.
- Classification order: not semantically similar gives ADD; contradicts gives DELETE; augments gives UPDATE; otherwise NOOP.
- UPDATE replaces an existing memory only if the new fact has more information content than the old one.
- Five baselines are described: LoCoMo (short-term summaries plus long-term observations and a temporal event graph), ReadAgent (pagination, gisting, lookup; documents up to 20 times longer than the context window), MemoryBank (storage, dual-tower retrieval, forgetting), MemGPT (main vs. external context) and A-Mem (linked, evolving notes).

## The argument in five moves

1. LLMs forget everything outside a fixed context window, and bigger windows only delay the problem, so agents need persistent memory that selects what matters.
2. Mem0 meets this with an LLM-driven pipeline that extracts facts from each message pair and decides ADD, UPDATE, DELETE or NOOP against stored memories.
3. Mem0g extends the same idea into a Neo4j entity-relationship graph with invalidated (not deleted) edges and dual retrieval, aimed at relational and temporal questions.
4. On LOCOMO, tested against six baseline families, Mem0 wins single-hop and multi-hop, Mem0g wins temporal, and Zep narrowly wins open-domain.
5. Against RAG and full-context, memory beats every RAG setting on J and cuts p95 latency by 85–92%, while full-context stays most accurate but needs about 17s.
6. Memory stores are small (about 7k and 14k tokens versus Zep's 600k+) and searchable within a minute, so the authors conclude structured, persistent memory gives state-of-the-art accuracy at lower latency and cost.
7. The appendices publish the judge prompt, answer prompts, update algorithm and baseline descriptions that make the results reproducible.
