> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings — X post

## Post
Interesting read on RAG search from Vake et al. at Primorska: index questions, not docs.
Write questions per chunk, match question to question, no LLM per query.
Pay once at index: 82.6 vs 55.8 precision at k=1 on RAG-12000 test set. One stack - worth it?
https://arxiv.org/abs/2607.29402

## Long version
Interesting read on RAG search from Vake et al. at Primorska: index questions, not docs.
Write questions per chunk, match question to question, no LLM per query.
Pay once at index for stable docs - trial, not default.
Top-1 on RAG-12000 test set: 82.6 vs 55.8 precision. Avg +20pp precision, +16pp recall over plain RAG across six sets. WikiQA top-10: 81.9 vs 33.4 precision. Uses bge-m3, a dense embedder, with no query-time LLM, unlike HyDE, which drafts an answer per query.
Caveat: one stack, six sets, LLM-judged scores, no index-cost numbers, worse when top hits are noisy.
Where would you pay build cost to fetch fewer chunks?
https://arxiv.org/abs/2607.29402

## Reply
Vake, Vicic & Tosic, Univ. of Primorska / InnoRenew CoE, 2026

## Media
Figure 1 — HyPE framework illustration (offline hypothetical-question indexing to question-question ANN search)

## Why this angle
Core idea: HyPE precomputes hypothetical questions per chunk at index time so retrieval becomes question-question search with no query-time LLM — carried by the post's line "index questions, not docs".
Chose the pay-once cost-shift take over a scoreboard because critical_thinking.md's verdict is conditional trial: strong where the style gap is large and corpora are stable, unproven on short-passage, churn, and noise robustness.
Chose RAG-12000 top-1 82.6 vs 55.8 precision as the single paired number because it is the largest like-for-like gap stated in the summary and it supports low-k viability without listing six datasets.
