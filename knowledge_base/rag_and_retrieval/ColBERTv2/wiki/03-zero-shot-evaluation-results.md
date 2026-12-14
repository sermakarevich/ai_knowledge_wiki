> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Zero-Shot Evaluation Results (Table 5: BEIR, Wikipedia Open-QA, LoTTE)
**In one sentence:** MS MARCO-trained ColBERTv2 generalizes out-of-domain, leading term-decomposed/distilled models on BEIR search queries, Wikipedia Open-QA, and all LoTTE topics while matching single-vector storage via residual compression.
## Key points
- Table 5a reports BEIR with nDCG@10 and Table 5b reports Wikipedia Open-QA and LoTTE test sets, with BEIR baselines partly copied from Thakur et al. (2021), Xin et al. (2021), and Formal et al. (2021a) and RocketQAv2 tested from its official MS MARCO checkpoint.
- Without distillation, vanilla ColBERT beats single-vector DPR-MARCO, ANCE, and MoDIR on all but three BEIR tasks, often by large margins, and beats distilled TAS-B on most datasets.
- With distillation, term-level-interaction models ColBERTv2 and SPLADEv2 are almost always strongest; ColBERTv2 leads on six BEIR benchmarks and ties on two, with largest gains on NQ, TREC-COVID, and FiQA-2018.
- SPLADEv2 leads on five BEIR benchmarks with largest gains on Climate-FEVER and HotPotQA, attributed to sentence-style climate claims and crowdworker lexical overlap from access to target passages.
- On Wikipedia Open-QA Success@5, ColBERTv2 beats BM25, vanilla ColBERT, and SPLADEv2 across NQ, TriviaQA, and SQuAD dev open-domain questions by up to 4.6 points over SPLADEv2.
- On LoTTE test Success@5, ColBERTv2 beats all baselines on every topic for both search and forum queries, improving over SPLADEv2 by up to 3.7 points and over RocketQAv2 by up to 8.1 points.
- ColBERTv2 compresses the MS MARCO index from 154 GiB (vanilla ColBERT) to 16 GiB (1 bit/dim) or 25 GiB (2 bits/dim), i.e. 6–10× compression including 4.5 GiB for the inverted list, with query latency of 50–250 ms.
---
## Table 5 setup
**Covers:** Table 5 caption; §5.2 intro; §5.3; §6; Acknowledgements; Broader Impact; Research Limitations

> "Table 5: Zero-shot evaluation results. Sub-table (a) reports results on BEIR and sub-table (b) reports results on the Wikipedia Open QA and the test sets of the LoTTE benchmark."

- Evaluates ColBERTv2 outside the training domain using BEIR, Wikipedia Open QA retrieval, and LoTTE, against recent state-of-the-art systems.
- On BEIR, tests ColBERTv2 and RocketQAv2 directly; copies ANCE, TAS-B, and ColBERT from Thakur et al. (2021), MoDIR and DPR-MARCO from Xin et al. (2021), and SPLADEv2 from Formal et al. (2021a).
- Divides BEIR into "search" (natural queries and questions) and "semantic relatedness" (e.g., citation-relatedness and claim verification) tasks.
- Uses publicly-available BEIR datasets following Formal et al. (2021a); details in §E.

## BEIR (nDCG@10)
**Covers:** §5.2 BEIR

- Compares non-distilled models (ColBERT, DPR-MARCO, ANCE, MoDIR) and distilled models (TAS-B, SPLADEv2, RocketQAv2 with official MS MARCO checkpoint).
- Table 5a uses official nDCG@10 metric.
- Vanilla ColBERT outperforms DPR, ANCE, and MoDIR across all but three tasks, often by large margins, and outperforms distilled TAS-B on most datasets.
- Distilled models are generally stronger than vanilla counterparts, but term-level-interaction models ColBERTv2 and SPLADEv2 are "almost always the strongest."
- ColBERTv2 vs SPLADEv2: ColBERTv2 ahead on six benchmarks and tied on two, largest improvements on NQ, TREC-COVID, and FiQA-2018, "all of which feature natural search queries."
- SPLADEv2 ahead on five benchmarks, largest gains on Climate-FEVER (C-FEVER) and HotPotQA; C-FEVER queries are sentences making climate-related claims, not typical search queries.
- HotPotQA queries are written by crowdworkers with access to target passages, producing "artificial lexical bias (Lee et al., 2019), where crowdworkers copy terms from the passages into their questions as in the Open-SQuAD benchmark."

## Wikipedia Open-QA (Success@5)
**Covers:** §5.2 Wikipedia Open QA

- Tests MS MARCO-trained ColBERTv2, SPLADEv2, and vanilla ColBERT on open-domain QA retrieval, as in Khattab et al. (2021b).
- Metric is Success@5 (sometimes Recall@5): percentage of questions whose short answer string overlaps one or more of the top-5 passages.
- Queries are dev-set questions from open-domain versions (Lee et al., 2019; Karpukhin et al., 2020) of NQ, TriviaQA, and SQuAD.
- BM25 baseline uses Anserini toolkit (Yang et al., 2018a).
- ColBERTv2 outperforms BM25, vanilla ColBERT, and SPLADEv2 across all three query sets, "with improvements of up to 4.6 points over SPLADEv2."

## LoTTE test (Success@5)
**Covers:** §5.2 LoTTE

- LoTTE test focuses on natural queries over long-tail topics with different annotation: automatic Google rankings for "search" queries and organic StackExchange Q-A pairs for "forum" queries.
- Complements pooling-based annotation (e.g., TREC-COVID in BEIR) and answer-overlap Open-QA metrics; reports Success@5 per corpus for search and forum queries.
- ANCE and vanilla ColBERT outperform BM25 on all topics; three distillation-using methods are generally strongest.
- ColBERTv2 outperforms baselines across all topics for both query types, "improving upon SPLADEv2 and RocketQAv2 by up to 3.7 and 8.1 points, respectively."
- RocketQAv2 has slight edge over SPLADEv2 on "search" queries, while SPLADEv2 is "considerably more effective" on "forum" tests.
- Hypothesis: search queries from Google via GooAQ are more similar to MS MARCO than forum queries, so forum queries stress generalization more and reward term-decomposed models like SPLADEv2 and ColBERTv2.

## Efficiency, conclusion, and caveats in this chunk
**Covers:** §5.3 Efficiency; §6 Conclusion; Acknowledgements; Broader Impact; Research Limitations

- Residual compression: 154 GiB (ColBERT on MS MARCO) to 16 GiB (1 bit/dim) or 25 GiB (2 bits/dim), "resulting in compression ratios of 6–10×," including 4.5 GiB for the inverted list.
- Compares to typical single-vector storage: one 768-dim 4-byte vector for each of 9M passages is "a little over 25 GiBs"; HNSW indexing can make single-vector storage larger, while aggressive single-vector compression often worsens quality loss vs. ColBERTv2.
- Compression impact on quality in Appendix B; query latency "on the order of 50–250 milliseconds per query" in Appendix C.
- Conclusion claims ColBERTv2 advances multi-vector quality and space efficiency via centroid-aware residual representation plus cross-encoder distillation, evaluated extensively "across 28 datasets."
- Limitations and risks noted: all benchmarks in English with MS MARCO training; IR datasets contain false negatives; exact apples-to-apples tuning across model families is difficult; large-scale distillation with hard negatives raises training cost/complexity; retrieval can surface relevant-but-inaccurate content from a corpus.
