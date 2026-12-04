> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Construction Cost, Retrieval Efficiency, and Generation Quality
**In one sentence:** Graph-R1 combines cheaper knowledge construction ($2.81 per 1K tokens, 120K nodes / 98K edges) and zero-cost 7.0s generation with concise multi-turn retrieval (1200–1500 tokens, 2.3–2.5 turns) and RL-driven generation quality (Overall 82.4) that matches GPT-4o-mini-based methods.
## Key points
- Knowledge construction costs $2.81 per 1K tokens for Graph-R1, lower than GraphRAG ($3.35) and HyperGraphRAG ($4.14).
- Graph-R1 generates over 120K nodes and 98K edges while maintaining a semantically rich structure.
- Generation costs $0 per query with 7.0s response time via end-to-end RL and localized retrieval, versus HyperGraphRAG at 9.6s and $8.76.
- Retrieval efficiency (RQ4, Figure 7) is analyzed along response length, number of interaction turns, and performance versus average retrieval content length.
- Graph-R1 averages around 1200–1500 tokens per response with 2.3–2.5 interaction turns, yielding more stable and accurate retrieval.
- Graph-R1 achieves the highest F1 with a moderate amount of average retrieved content, balancing input length and performance through multi-turn interaction.
- Generation quality (RQ5, Figure 6b, Table 4) scores Correctness 86.9, Relevance 95.2, Logical Coherence 88.5, and Overall 82.4 versus Search-R1 at 70.3.
- HyperGraphRAG performs similarly to StandardRAG, while Graph-R1's Overall 82.4 versus Search-R1's 70.3 shows graph-based reasoning becomes effective when combined with RL.
---
## Construction and generation cost
**Covers:** cost comparison paragraph through Generation Cost paragraph

| Method | Construction time | Construction cost | Generation time | Generation cost |
|---|---|---|---|---|
| Graph-R1 | — | $2.81 per 1K tokens | 7.0s per query | $0 |
| GraphRAG | 8.04s | $3.35 | — | — |
| HyperGraphRAG | 6.76s | $4.14 | 9.6s | $8.76 |

- Graph-R1 generates "over 120K nodes and 98K edges" and "maintains a semantically rich structure."
- Verbatim claim: "By leveraging end-to-end RL and localized knowledge retrieval, Graph-R1 achieves not only the best F1 but also a response time of 7.0s per query and a generation cost of $0."

## Retrieval efficiency (RQ4)
**Covers:** Section 5.5, Figure 7a–7c

- Evaluation axes: "(a) response length, (b) number of interaction turns, and (c) performance with average retrieval content lengths."
- Verbatim finding: "Graph-R1 generates shorter responses and conducts more interaction turns, averaging around 1200-1500 tokens and 2.3-2.5 turns, leading to more stable and accurate retrieval."
- Verbatim finding: "Graph-R1 achieves the highest F1 scores with a moderate amount of average retrieved content compared to other methods, balancing input length and performance through its multi-turn interaction strategy."

## Generation quality (RQ5)
**Covers:** Section 5.6, Figure 6b and Table 4

| Dimension | Graph-R1 score |
|---|---|
| Correctness | 86.9 |
| Relevance | 95.2 |
| Logical Coherence | 88.5 |
| Overall | 82.4 |
| Search-R1 Overall (baseline) | 70.3 |

- High-quality performance: "Graph-R1 outperforms all RL-based baselines and achieves generation quality comparable to GPT-4o-mini-based methods like HyperGraphRAG."
- RL bridge claim: "HyperGraphRAG performs similarly to StandardRAG, indicating limited gains from graph structure alone."
- Verbatim claim: "Graph-R1 achieves a much higher Overall score (82.4 vs. 70.3) than Search-R1, showing that graph-based reasoning becomes truly effective when combined with RL."

## Conclusion
**Covers:** Section 6 Conclusion

- Verbatim: "we introduce Graph-R1, the agentic GraphRAG framework powered by end-to-end RL."
- Mechanisms cited: "lightweight knowledge hypergraph construction" and "modeling retrieval as a multi-turn interaction process."
- Verbatim: "Graph-R1 bridges graph-structured knowledge with natural language generation."
- Verbatim: "A unified reward mechanism enables outcome-directed reasoning."
- Claim: "Experiments across six benchmarks demonstrate Graph-R1's superiority in accuracy, retrieval efficiency, and generation quality."
