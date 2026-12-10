---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: When Retrieval Succeeds and Fails: Rethinking Retrieval-Augmented Generation for LLMs

### Q1. What is the paper's redefined mission for RAG and what recall–precision trade-off must the retriever satisfy?
> [!tip]- Answer
> > The paper redefines RAG's mission as complementing parametric knowledge by achieving both high recall and high precision in retrieval. High recall means returning all relevant documents beyond what the LLM already knows, while high precision means minimizing noise that causes hallucinations, spurious justifications, or lost-in-the-middle degradation. Fetching more documents raises recall but lowers precision, while aggressive filtering risks omitting critical information. See [[wiki/01-overview-mission|Overview and Mission]].

### Q2. Why does RAG look less necessary in the DeepSeek-R1 and Qwen-3 era, and what four weaknesses and three enduring needs does the paper preview?
> [!tip]- Answer
> > RAG looks less compelling because LLMs trained for medical diagnosis, agency, and broad tasks now perform strongly from static parametric knowledge alone. The paper previews four limitation areas: unawareness of what LLMs already learned for triggering retrieval, inadequate intent analysis of query keywords, unresolved conflicts in external databases, and limited understanding of ICL inside RAG. It retains three irreplaceable areas — knowledge-intensive, personalized/private, and real-time applications — to motivate next-generation RAG. See [[wiki/01-overview-mission|Overview and Mission]].

### Q3. What are the four RAG modules and what two inherent limits of chunking does knowledge-graph indexing address?
> [!tip]- Answer
> > The system decomposes into indexing, retrieval, generation, and orchestration, each with a distinct objective and coordinated by workflow planning. Chunking partitions documents into BM25- or embedding-encoded chunks but fails to maintain global coherence and cannot capture fine-grained relations like causal dependencies or taxonomies. Knowledge-graph-enhanced RAG transforms sources into entity-concept nodes and relationship edges with hierarchical clustering into multi-level communities for global coherence. See [[wiki/02-rag-architecture-modules|Architecture Modules]].

### Q4. What are the three sequential retrieval steps and how does the hybrid pipeline balance recall and precision?
> [!tip]- Answer
> > Retrieval runs query analysis, passage retrieval, then reranking and filtering. Query analysis infers intent via rewriting, decomposition into sub-questions, hypothetical-answer inference, and domain keyword extraction. The hybrid pipeline first does coarse BM25 retrieval for high recall with 100+ candidates, then semantic LLM-embedding retrieval to keep top-K chunks, followed by reranking, selection, and summarization to reduce distraction. See [[wiki/02-rag-architecture-modules|Architecture Modules]].

### Q5. When should retrieval be triggered and what evidence supports adaptive gating by model uncertainty?
> [!tip]- Answer
> > Retrieval should be triggered adaptively only when the LLM cannot answer confidently from internal knowledge, since blanket retrieval wastes calls without gains. On Natural Questions, triggering cut API calls by about 40% without accuracy loss. The prescription is to gate RAG with semantic uncertainty, self-uncertainty, prediction confidence, and related estimators, activating retrieval only on low-confidence predictions. See [[wiki/02-rag-architecture-modules|Architecture Modules]].

### Q6. Why do traditional RAG and knowledge-graph indexing fail on complex reasoning, and how does Agentic RAG respond?
> [!tip]- Answer
> > Traditional RAG treats the query as a single unit and Top-K lexical or dense match cannot capture extrinsic context or nuanced intent, so speculative queries retrieve literal facts that invite hallucination. Knowledge-graph traversal does not fix this because frequent entities expand and noise the search space, K-hop expansion adds irrelevant entities, LLM-guided path search is costly and inconsistent, and static graphs handle temporal step queries poorly. Agentic RAG decomposes complex tasks into sequential or parallel steps with active agents that adaptively retrieve, though deeper intent understanding and a unified paradigm remain open. See [[wiki/03-challenges-long-context|Challenges and Long-Context]].

### Q7. Why can external knowledge not be assumed trustworthy, and what poorly understood bound does the ICL–parametric-memory interaction impose?
> [!tip]- Answer
> > Most RAG methods assume external knowledge is reliable, yet even PubMed contains fraudulent data, motivating curated bases like PrimeKG and retrieval-efficient databases for tool agents. Benchmarking shows LLMs rely heavily on retrieved snippets regardless of veracity, so accurate retrieval is critical. Even with perfect sources LLMs can still answer incorrectly, imposing an inherent upper bound whose determinants — grounding heads, evidence-versus-prior competition, and positional biases — remain poorly understood. See [[wiki/03-challenges-long-context|Challenges and Long-Context]].

### Q8. (Evaluation) For a system handling sparse facts plus lengthy multi-document reasoning with private and fast-changing data, would you recommend pure RAG, pure long-context, or a unified framework?
> [!tip]- Answer
> > Recommend a unified framework that pairs precise RAG retrieval with holistic long-context reasoning, since neither alone covers all cases. Use RAG for sparse evidence and for up-to-date or private data without retraining, and use long-context ingestion when evidence is evenly distributed across books or compilations. Pure long-context suffers cutoffs, quadratic attention cost, added noise, and scarce training data, so the combined design is more reliable and robust. See [[wiki/03-challenges-long-context|Challenges and Long-Context]].

### Q9. What does the first references block contain and which foundational, method, and trust references does it list?
> [!tip]- Answer
> > The page contains only a contiguous bibliography block from Cuconasu et al. (2024) through Maynez et al. (2020), with no applications or conclusion prose. It lists the foundational Lewis et al. (2020) RAG paper plus retrieval methods like HyDE dense retrieval and Re2G retrieve-rerank-generate. It also lists adaptivity and rewriting work such as Adaptive-RAG and Ma et al. query rewriting, trust works like Huang et al. and Mallen et al., and long-context and tuning works like Lost in the Middle and RA-DIT. See [[wiki/04-applications-conclusion-references|First References Block]].

### Q10. What does the references-tail page contain and which RAG, retrieval, and agent entries does it catalogue?
> [!tip]- Answer
> > The tail page contains only bibliography entries from printed pages 10–11 running from Nato and Bilotta through Zhou et al., with no methods, results, or discussion. It catalogues RAG works such as Singh et al. on agentic RAG and Wang et al. on conflicting evidence, plus retrieval works like Sentence-BERT, Schütze et al., and Qwen3 Embedding. It also lists interpretability and agent works including conflict resolution, gradient attribution, generative agents, Voyager, and extended multi-doc QA, alongside a medical-citation assessment entry. See [[wiki/05-references-tail|References Tail]].
