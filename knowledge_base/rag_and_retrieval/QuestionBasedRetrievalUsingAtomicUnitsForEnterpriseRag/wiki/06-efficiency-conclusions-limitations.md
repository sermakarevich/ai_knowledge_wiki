[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Storage Efficiency, Conclusions and Limitations
**In one sentence:** Synthetic atomic questions are highly redundant so most can be dropped with no recall loss, which justifies atomic question-based retrieval as a zero-shot storage-side fix for enterprise RAG despite its higher storage cost.
## Key points
- A significant number of synthetic questions are redundant across SQuAD and BiPaR chunks, per Figure 2.
- Removing more than half of the questions — hence halving the storage cost — maintains performance at the maximal value for each of the recall rates.
- In the extreme setting with only 20% of questions retained, there is only a marginal decrease in recall when using the optimal (diverse) set.
- Despite larger storage cost with atomic question retrieval compared to standard enterprise RAG, the performance boost is justified by an efficient choice of synthetic questions to retain.
- The retrieval step is refined in a zero-shot manner by (1) atomizing the chunks and (2) generating questions on the atoms, with no additional training.
- Partitioning a chunk into atomic pieces lets dense retrieval with the query be more effective, and operating in question space lets the query embedding align better with the synthetic questions of the target chunk.
- The work assumes closed queries where a single atom contains the answer, is evaluated only on small-scale SQuAD and BiPaR, and defers multi-hop questions and BEIR benchmarks to future work.
---
## Figure 2: question redundancy and storage efficiency
**Covers:** Figure 2 diversity-selection result (chunk 06)

- Verbatim claim: "Figure 2 shows that a significant number of questions are redundant across the SQuAD and BiPaR chunks."
- "By removing more than half of the questions (and hence halving the storage cost), performance can be maintained at the maximal value for each of the recall rates."
- "In the extreme setting, with only 20% of the questions retained, there is only a marginal decrease in recall when using the optimal set."
- "Thus, despite a larger storage cost with atomic question retrieval compared to standard enterprise RAG, the performance boost can be justified with an efficient choice of synthetic questions to retain."
- Pointer in chunk: "See Appendix Section B.2 for unanswerability analysis of the generated questions."

## Conclusions
**Covers:** Section 6 Conclusions

- "RAG systems are a popular framework for enterprises for automated querying over company documents."
- "However, poor recall of relevant chunks with dense retrieval causes errors to propagate to the synthesizer LLM."
- "Previous works have focused on extensions involving generation augmented retrieval where the query is re-written at inference time to improve recall."
- "Conversely, we explore adaptations to the storage of the chunks."
- "The retrieval step for RAG can be refined in a zero-shot manner by 1) atomizing the chunks and 2) generating questions on the atoms."
- "Significant improvements are observed on the BiPaR and SQuAD datasets with this approach as partitioning a chunk into atomic pieces of information allows dense retrieval with the query to be more effective."
- "Moreover, operating in the question space, the query embedding aligns better with the synthetic questions of the target chunk."
- "We further demonstrate that the storage cost of a large number of synthetic question embeddings can be dramatically reduced by only storing a diverse set of questions for each chunk."
- "Question-based retrieval using atomic units will enable the deployment of higher performing enterprise RAG systems without relying on any additional training."

## Limitations and ethics
**Covers:** Sections 7–8 Limitations and Ethics statement

- "In this work, we have made several assumptions which do not necessarily hold in real enterprises."
- "Our work focuses on only closed queries where a single atom contains the answer."
- "It would be interesting to extend the approach to handle multi-hop situations by generating synthetic questions on pairs or collections of atoms."
- "Additionally, we have focused the presentation of our results on SQuAD and BiPaR."
- "It will be useful to consider additional standard information retrieval benchmarks such as the BEIR datasets (Thakur et al., 2021)."
- "We specifically focus on small-scale datasets due to limitations in the available computational budget."
- "We do emphasise that small-scale datasets often mimic the size of datasets in enterprises, which emphasises our focus on enterprise RAG."
- "We further emphasise that for the use case of enterprise RAG, queries are over proprietary information."
- "Most mainstream information retrieval datasets are based on public factual information, which is not convincing for the enterprise set-up."
- "BiPaR (our choice of dataset) is based on information from stories (non-factual), which is more aligned with the concept of proprietary information."
- Ethics statement: "There are no ethical concerns with this work."
