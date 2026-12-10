[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Recommendations, Limitations, and Conclusion
**In one sentence:** Across 56 controlled runs, RAG systems are configuration-sensitive where better retrieval coverage does not necessarily improve generation quality, with small chunks causing preprocessing answer loss, broad retrieval causing context overload and variance, and corruption degrading retrieval, packing, and generation progressively — so RAG must be evaluated as a multi-stage pipeline, with results read as behavioral observations under the tested configuration rather than universal properties.
## Key points
- The study reports a controlled empirical analysis across 56 runs showing RAG systems are configuration-sensitive and improved retrieval coverage does not necessarily translate into improved generation quality.
- Smaller chunks increase preprocessing-induced answer loss, while broader retrieval regimes improve coverage but can introduce context overload and higher variance.
- Under retrieval corruption, degradation is progressive and propagates through retrieval, packing, and generation.
- Retrieval uses an embedding-based signal closely related to retrieval, so a cross-encoder reranker or hybrid retriever may produce different behavior; chunking uses non-overlapping token windows only, while overlapping or semantic chunking may reduce answer fragmentation.
- Retrieval noise is random corruption (random chunk replacement) rather than adversarial or semantically similar distractor injection, and the stability study uses three seeds per group, sufficient for exploratory variance analysis but not for broad statistical claims.
- Internal validity is threatened by answer-string matching for gold-in-packed-context and EM/F1 (can understate semantically correct answers or overstate evidence when strings are ambiguous), mitigated for retrieval by using context id for Hit@k rather than answer text alone.
- External validity is limited to the fixed 500-question QA subset, the single corpus, and the tested range of retrieval depths, so results are behavioral observations under the tested pipeline configuration.
## Configuration scope and limitations
**Covers:** limitations paragraph preceding Section 9

- Retriever scope: embedding-based and "uses a signal closely related to retrieval"; "a cross-encoder reranker or hybrid retriever may produce different behavior."
- Chunking scope: "Chunking uses non-overlapping token windows only, while overlapping or semantic chunking may reduce answer fragmentation."
- Noise scope: "Retrieval noise is random corruption rather than adversarial or semantically similar distractor injection."
- Stability sample size: "the stability study uses three seeds per group, which is sufficient for exploratory variance analysis but not for broad statistical claims."
- Noise mechanism (Appendix D pseudocode): for each retrieved chunk, `if random() < noise_percent / 100: chunk = random_chunk_from_corpus()`.

## Threats to validity and interpretation scope
**Covers:** internal/external validity paragraph preceding Section 9

- Verbatim internal threat: "Internal validity threats include the use of answer-string matching for gold-in-packed-context and EM/F1, which can understate semantically correct answers or overstate evidence presence when answer strings are ambiguous."
- Mitigation stated verbatim: "We mitigate retrieval ambiguity by using context id for Hit@k rather than answer text alone."
- Verbatim external threat: "External validity threats include the fixed 500-question QA subset, the single corpus, and the tested range of retrieval depths."
- Verbatim interpretation scope: "Results should therefore be interpreted as behavioral observations under the tested pipeline configuration rather than universal properties of all RAG systems."

## Conclusion (Section 9)
**Covers:** Section 9 Conclusion

- Verbatim framing: "This paper presented a controlled empirical analysis of RAG sensitivity, robustness, and stability across 56 runs."
- Verbatim findings: "The results show that RAG systems are configuration-sensitive and that improved retrieval coverage does not necessarily translate into improved generation quality."
- Verbatim chunk/coverage tradeoff: "Smaller chunks increase preprocessing-induced answer loss, while broader retrieval regimes improve coverage but can introduce context overload and higher variance."
- Verbatim corruption finding: "Under retrieval corruption, degradation is progressive and propagates through retrieval, packing, and generation."
- Verbatim evaluation implication: "These findings support evaluating RAG systems as multi-stage pipelines rather than only through final answer accuracy."
- Verbatim forward-looking claim: "As RAG systems move into production and high-reliability applications, understanding where and why failures emerge may become as important as improving final benchmark accuracy itself."

## Acknowledgements, references, and appendix pointers in this chunk
**Covers:** Acknowledgements; References; Appendices A–E (as present in chunk)

- Acknowledgements verbatim: "The author used generative AI tools, including OpenAI ChatGPT/Codex and Anthropic Claude, for limited assistance with editorial refinement, LaTeX formatting, proofreading, and targeted coding support during development. All experimental design, implementation decisions, analysis, interpretation, and final scientific conclusions were performed and verified by the author."
- Appendix A (Compact Run Summary): "Table 8 reports representative configurations from the sensitivity and robustness experiments. The selected rows cover the strongest generation region, retrieval-heavy configurations, a retrieval-generation mismatch case, and the 20% noise anchors. The complete 44-run sensitivity and robustness table is provided in the supplementary material."
- Appendix B (Stability Group Summary): "Table 9 provides the group-level stability summary used in Section 5.4. The table is kept in the appendix because the main text reports the key mean and variance patterns directly."
- Appendix C (Prompt) verbatim template:
  - "Context: <packed context>"
  - "Question: <question>"
  - "Answer briefly using only the context."
  - "If the answer is not present, say NOT_FOUND."
- Appendix E (Graph Catalog) verbatim scope: "Main paper figures include the pipeline architecture diagram, preprocessing answer loss, baseline Hit@k vs. top k, baseline F1 vs. top k, baseline F1 vs. input tokens, noise F1, noise retrieval failure, and stability F1 standard deviation." Additional supplementary plots listed: "EM vs. top k, gold-in-packed-context vs. top k, latency vs. top k, noise Hit@k, noise EM, noise gold-in-packed-context, noise packing failure, noise EM-zero failure, average noisy chunks, stability EM standard deviation, stability Hit@k standard deviation, and stability F1 mean."
- Note: no explicit recommendations section is present in this chunk body beyond the evaluative implication in the Conclusion to evaluate RAG as a multi-stage pipeline.
