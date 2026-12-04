> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Benchmarking Retrieval Strategies for Biomedical RAG — X post
## Post:
Interesting read on biomedical RAG from Bal and Puhan at UT Austin: 5 retrievers, 250 questions, rerank on top.
Dense trailed rerank by 0.005, led recall.
Extra steps hurt here; multi-query fell to 0.671 vs 0.852 precision.
When do you trust expansion?
https://arxiv.org/abs/2605.02520
## Long version:
Interesting read on biomedical RAG from Bal and Puhan at UT Austin: 5 retrievers, 250 questions, rerank on top. Extra steps hurt here.
They fixed everything but retrieval on BioASQ, medical Q&A. Rerank reads 30 dense hits jointly: precision 0.852.
Dense trailed by 0.005 and led recall 0.887; multi-query fell to 0.671 precision with 3x calls; MMR cost 11.2 recall for 1.5 precision.
Caveat: one judge, one corpus, untuned weights. Replicate, don't cite.
Do you still ship expansion with no rerank filter?
https://arxiv.org/abs/2605.02520
## Reply:
Bal and Puhan, UT Austin, 2026.
## Media:
Figure 2, composite scores by strategy.
## Why this angle:
The source's core idea is a head-to-head of five retrievers on biomedical QA where rerank wins precision and plain dense nearly ties, carried by the line "5 retrievers, 250 questions, rerank on top".
Chose the negative result (multi-query 0.671 vs 0.852 precision, 3x calls) over the 0.005 composite gap because critical_thinking.md marks only the expansion-at-bottom ordering robust, the rest overlapping noise.
Kept the 0.005 gap and the one-judge one-corpus caveat in view so the take stays "extra steps hurt here", not a universal verdict.
