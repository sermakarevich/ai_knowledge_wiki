> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Interventions, Downstream Generation, and Conclusion
**In one sentence:** Across existing benchmarks and SpreadRAG, Recall@K declines with evidence spread even at fixed evidence count — more steeply for dense single-vector retrievers than for sparse methods — while fine-tuning gives only modest gains, reranking has limited or mixed effects, query decomposition improves robustness, a growing corpus makes the bottleneck more pronounced, and missing source passages account for most omitted answer claims.

## Key points
- Across existing benchmarks and SpreadRAG, Recall@K declines with spread even when the evidence count is fixed, so spread is not explained away by how many passages a query needs.
- The decline is steeper for dense single-vector retrievers than for sparse methods.
- SpreadRAG enables controlled evaluation in the high-spread regime that existing benchmarks scarcely cover.
- Fine-tuning provides only modest gains, and reranking has limited or mixed effects on the spread problem.
- Query decomposition improves robustness because it distributes coverage across multiple searches, instead of relying on one search to cover far-apart evidence.
- Distractor scaling shows the bottleneck becomes more pronounced as the corpus grows.
- In downstream evaluation, missing source passages account for most omitted answer claims — omissions are mainly a retrieval failure to supply the source passage, in the chunk's wording.
- The authors conclude that evidence spread is an important but previously underexamined axis for evaluating retrieval systems beyond aggregate Recall@K, and they release SpreadRAG with per-query spread annotations to support further study.

---
## Conclusion: spread effect across existing benchmarks and SpreadRAG

This chunk opens mid-sentence — "and downstream generation. Across existing benchmarks and" — with the concluding paragraph of the main paper. In full, the paragraph states:

> Across existing benchmarks and SpreadRAG, Recall@K declines with spread even at fixed evidence count, with a steeper decline for dense single-vector retrievers than for sparse methods.
>
> SpreadRAG enables controlled evaluation in the high spread regime that existing benchmarks scarcely cover. Fine tuning provides modest gains and reranking has limited or mixed effects, whereas query decomposition improves robustness by distributing coverage across multiple searches.
>
> Distractor scaling shows that this bottleneck becomes more pronounced as the corpus grows, while downstream evaluation finds that missing source passages account for most omitted answer claims. Together, these results establish evidence spread as an important but previously underexamined axis for evaluating retrieval systems beyond aggregate Recall@K. We release SpreadRAG with per-query spread annotations to support further study.

No tables, figures, or numeric effect sizes for fine-tuning, reranking, query decomposition, distractor scaling, or downstream generation are given in this chunk; those interventions are characterised only in these qualitative terms in the conclusion. No figure is referenced in this chunk.

## Acknowledgments

> This work was supported by the research fund of Hanyang University (HY-2026-3862).

## References

The chunk contains the paper's bibliography (39 entries, author–year–title abbreviated below):

1. Bădoiu, M.; and Clarkson, K. L. 2003. Smaller core-sets for balls.
2. Formal, T.; Piwowarski, B.; and Clinchant, S. 2021. SPLADE: Sparse Lexical and Expansion Model for First Stage Ranking.
3. Geva, M.; Khashabi, D.; Segal, E.; Khot, T.; Roth, D.; and Berant, J. 2021. Did Aristotle Use a Laptop? A Question Answering Benchmark with Implicit Reasoning Strategies.
4. Ho, X.; Nguyen, A.-K. D.; Sugawara, S.; and Aizawa, A. 2020. Constructing A Multi-hop QA Dataset for Comprehensive Evaluation of Reasoning Steps.
5. Hu, E. J.; et al. 2022. LoRA: Low-Rank Adaptation of Large Language Models.
6. Izacard, G.; et al. 2022. Unsupervised Dense Information Retrieval with Contrastive Learning.
7. Jääsaari, E.; Hyvönen, V.; and Roos, T. 2026. LEMUR: Learned Multi-Vector Retrieval.
8. Jiang, Y.; et al. 2020. HoVer: A Dataset for Many-Hop Fact Extraction And Claim Verification.
9. Karpukhin, V.; et al. 2020. Dense Passage Retrieval for Open-Domain Question Answering.
10. Khattab, O.; Potts, C.; and Zaharia, M. 2021. Baleen: Robust Multi-Hop Reasoning at Scale via Condensed Retrieval.
11. Khattab, O.; and Zaharia, M. 2020. ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT.
12. Khosla, P.; et al. 2020. Supervised Contrastive Learning.
13. Khot, T.; et al. 2020. QASC: A Dataset for Question Answering via Sentence Composition.
14. Krishna, S.; et al. 2025. Fact, Fetch, and Reason: A Unified Evaluation of Retrieval-Augmented Generation.
15. Lee, H.; Yang, S.; Oh, H.; and Seo, M. 2022. Generative Multi-hop Retrieval.
16. Lee, J.; Kwon, D.; and Jin, K. 2025. GRADE: Generating multi-hop QA and fine-gRAined Difficulty matrix for RAG Evaluation.
17. Lewis, P.; et al. 2020. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks.
18. Min, S.; et al. 2019. Multi-hop Reading Comprehension through Question Decomposition and Rescoring.
19. Muennighoff, N.; et al. 2025. Generative Representational Instruction Tuning.
20. Muennighoff, N.; Tazi, N.; Magne, L.; and Reimers, N. 2023. MTEB: Massive Text Embedding Benchmark.
21. NVIDIA. 2026. Nemotron-3-Embed-1B Model Card.
22. Press, O.; et al. 2023. Measuring and Narrowing the Compositionality Gap in Language Models.
23. Robertson, S.; and Zaragoza, H. 2009. The Probabilistic Relevance Framework: BM25 and Beyond.
24. Tang, Y.; and Yang, Y. 2024. MultiHop-RAG: Benchmarking Retrieval-Augmented Generation for Multi-Hop Queries.
25. Thakur, N.; et al. 2021. BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models.
26. Trivedi, H.; et al. 2022. MuSiQue: Multihop Questions via Single-hop Question Composition.
27. Trivedi, H.; et al. 2023. Interleaving Retrieval with Chain-of-Thought Reasoning for Knowledge-Intensive Multi-Step Questions.
28. Wang, L.; et al. 2022. Text Embeddings by Weakly-Supervised Contrastive Pre-training.
29. Wang, L.; et al. 2024. Improving Text Embeddings with Large Language Models.
30. Welbl, J.; Stenetorp, P.; and Riedel, S. 2018. Constructing Datasets for Multi-hop Reading Comprehension Across Documents.
31. Weller, O.; et al. 2026. On the Theoretical Limitations of Embedding-Based Retrieval.
32. Welzl, E. 1991. Smallest enclosing disks (balls and ellipsoids).
33. Wolfe, P. 1976. Finding the nearest point in a polytope.
34. Xiong, W.; et al. 2021. Answering Complex Open-Domain Questions with Multi-Hop Dense Retrieval.
35. Yang, Z.; et al. 2018. HotpotQA: A Dataset for Diverse, Explainable Multi-hop Question Answering.
36. Zhang, J.; et al. 2024. End-to-End Beam Retrieval for Multi-Hop Question Answering.
37. Zhang, Y.; et al. 2025. Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models.
38. Zheng, L.; et al. 2023. Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena.
39. Zhu, A.; et al. 2024. FanOutQA: A Multi-Hop, Multi-Document Question Answering Benchmark for Large Language Models.

## Additional Retrieval Results (appendix start)

The chunk ends with the opening of the appendix section "Additional Retrieval Results":

> This appendix provides additional retrieval results and implementation details. We first test whether the spread effect in the main paper persists when the corpus and queries are encoded by different dense retrievers in their *native* representation spaces.

The dense retrievers evaluated there, as listed in the chunk, are:

| Encoder (as listed) | Size indicated in the chunk |
|---|---|
| Arctic-Embed-L | — (no size given) |
| E5-Mistral | 7B |
| EmbeddingGemma | 300M |
| LFM2.5 | 350M |
| Nemotron 3-Embed | 1B |
| Qwen3-Embedding | 0.6B, 4B, and 8B |

For every encoder, the appendix uses its native pooling rule and query/document formatting, and embeds the full corpus and queries — the sentence breaks off at "embed the full" at the end of this chunk, so the rest of that setup is in the next chunk.

**Covers:** Conclusion fragment beginning "and downstream generation. Across existing benchmarks and SpreadRAG, Recall@K declines with spread…", Acknowledgments, References, and the opening of "Additional Retrieval Results" (chunk 04-and-downstream-generation-across-existing-benchm; planned page 04-interventions-downstream-generation-and-conclusion.md).
