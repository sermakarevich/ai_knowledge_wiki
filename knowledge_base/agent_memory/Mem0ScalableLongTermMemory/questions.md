---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory

### Q1. Why do bigger context windows (128K, 200K, even 10M tokens) not solve the agent memory problem?
> [!tip]- Answer
> History eventually exceeds any window, and conversations jump between topics, so key facts get buried in irrelevant tokens. Long contexts also do not guarantee that the model retrieves or uses past information well. See [[wiki/01-intro-and-motivation|Intro and Motivation]].

### Q2. What are the two phases of the Mem0 pipeline, and what goes into the extraction prompt?
> [!tip]- Answer
> Extraction asks an LLM to pull candidate facts from the new message pair. The prompt contains a conversation summary, the recent m messages (m = 10), and the new pair. The update phase then compares each fact with the top s = 10 similar stored memories. See [[wiki/02-related-work-and-mem0-architecture|Architecture]].

### Q3. Which four operations can the LLM choose in the update phase, and how are they decided?
> [!tip]- Answer
> ADD, UPDATE, DELETE or NOOP, chosen by the LLM through a tool call, with no separate classifier. A fact that is not similar to anything is ADDed, a contradiction leads to DELETE, a fact with more information leads to UPDATE, and otherwise NOOP. See [[wiki/02-related-work-and-mem0-architecture|Architecture]] and [[wiki/08-appendix-prompts-b|Appendix B]].

### Q4. How does Mem0g handle outdated facts, and why does that matter?
> [!tip]- Answer
> A conflict detector finds clashing relationships and an LLM update resolver marks the old ones invalid instead of deleting them. Keeping them allows temporal reasoning about what was true when. See [[wiki/03-graph-memory-mem0g|Graph Memory]].

### Q5. How does Mem0g retrieve from its graph?
> [!tip]- Answer
> It uses two methods. The entity-centric method matches query entities to nodes and explores their relationships to build a subgraph. The semantic triplet method embeds the whole query and matches it against encoded triplets above a threshold. See [[wiki/03-graph-memory-mem0g|Graph Memory]].

### Q6. Why did the authors add LLM-as-a-Judge on top of F1 and BLEU-1?
> [!tip]- Answer
> F1 and BLEU-1 reward word overlap, so "Alice was born in March" and "Alice is born in July" look similar. The judge checks meaning, and results are averaged over 10 runs. See [[wiki/03-graph-memory-mem0g|Graph Memory and Setup]].

### Q7. Which method wins each LOCOMO question type, and what happened to OpenAI on temporal questions?
> [!tip]- Answer
> Mem0 wins single-hop and multi-hop, Mem0g wins temporal, and Zep narrowly wins open-domain. OpenAI scored below 15% on temporal (J 21.71) because most of its memories lacked timestamps. See [[wiki/04-baselines-and-results|Baselines and Results]].

### Q8. How do accuracy and latency compare between Mem0, Mem0g and full-context?
> [!tip]- Answer
> Full-context is most accurate (J about 72.9%) but needs about 17s total p95. Mem0 scores 66.88% at 1.44s p95 (92% lower) and Mem0g 68.44% at 2.59s (85% lower). Both beat the best RAG setting of about 61%. See [[wiki/05-latency-results|Latency Results]].

### Q9. How large is each system's memory per conversation, and why was Zep's operationally problematic?
> [!tip]- Answer
> Mem0 uses about 7k tokens, Mem0g about 14k, Zep over 600k, against 26k for the raw conversation. Zep stores summaries at every node plus facts on edges, and its asynchronous graph building meant retrieval failed until hours later. Mem0 finishes in under a minute. See [[wiki/06-token-cost-and-conclusion|Token Cost and Conclusion]].

### Q10. What instructions does the Mem0 answer prompt give, and why is the judge prompt lenient?
> [!tip]- Answer
> The answer prompt tells the model to use timestamps, prefer the most recent memory, convert relative dates to absolute ones, and answer in under 5–6 words. The judge accepts longer answers on the right topic and different date formats for the same date. See [[wiki/07-appendix-prompts-a|Appendix A]] and [[wiki/08-appendix-prompts-b|Appendix B]].

### Q11. Evaluation: you build a customer-support agent with real-time chat and many questions about relationships between facts. Would you choose Mem0, Mem0g, or full-context?
> [!tip]- Answer
> Mem0g is a reasonable pick for relational or temporal questions, at about 2.6s p95, if that latency is acceptable. Plain Mem0 is better when speed matters, since it won single-hop and multi-hop at 1.4s p95. Full-context is too slow (about 17s) and grows with history. Caveat: these are LOCOMO results from one benchmark and GPT-4o-mini. See [[wiki/05-latency-results|Latency Results]] and [[wiki/04-baselines-and-results|Baselines and Results]].
