> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Limitations and Future Work
**In one sentence:** The chunk proposes improving QuOTE over time by monitoring user queries and feedback to selectively ingest new or corrected query–context pairs, by optimizing question-generation prompts via automated search or reinforcement learning, and by developing a hybrid as-is plus question-augmented embedding approach guided by future scaling laws.
## Key points
- Over time, user queries and their corresponding feedback (e.g., whether the user found the retrieved context helpful) could be monitored to drive index improvement.
- New or corrected query–context pairs derived from that monitoring would be selectively ingested into the index rather than ingesting everything.
- A second future direction is developing prompt optimization frameworks for question generation, for example through automated prompt search.
- The same prompt optimization could alternatively be pursued via reinforcement learning to improve question-generation quality.
- Systematically tuning prompts is expected to generate more precise and context-rich questions for each chunk.
- A hybrid RAG approach is proposed in which some documents are embedded as-is while others are embedded with augmented questions.
- To support the design of such hybrid systems, the authors intend to explore scaling laws with respect to all the parameters studied in the paper.
---
## Continuous improvement from user feedback
**Covers:** Future work — feedback-driven index updates (chunk 08-time-specifically-we-could-monitor-user)

Verbatim: "time. Specifically, we could monitor user queries and their corresponding feedback (e.g., whether the user found the retrieved context helpful) and selectively ingest new or corrected query–context pairs into the index."

## Prompt optimization for question generation
**Covers:** Future work — prompt search and reinforcement learning (chunk 08-time-specifically-we-could-monitor-user)

Verbatim: "A second direction of future research involves developing prompt optimization frameworks (e.g., through automated prompt search or via reinforcement learning) to improve question-generation quality."

Verbatim: "By systematically tuning prompts, we may generate more precise and context-rich questions for each chunk."

## Hybrid embedding and scaling laws
**Covers:** Future work — hybrid RAG and scaling laws (chunk 08-time-specifically-we-could-monitor-user)

Verbatim: "Finally, we can imagine embedding some documents as-is and others with our augmented questions, developing a hybrid approach to RAG."

Verbatim: "To support the design of such systems, we intend to explore the development of scaling laws w.r.t. all the parameters studied here."

## References listed in this chunk
**Covers:** REFERENCES [1]–[41] (chunk 08-time-specifically-we-could-monitor-user)

The chunk body consists otherwise of the reference list [1]–[41], including Anthropic Contextual Retrieval, HyDE-adjacent and dense-retrieval works (e.g., ColBERT, DPR-related entries), multi-hop QA datasets (HotpotQA, MultiHop-RAG, SQuAD, Natural Questions, TriviaQA), and RAG surveys and benchmarks; no limitation statements, cost figures, or conclusions beyond the three future-work directions above appear in this chunk.
