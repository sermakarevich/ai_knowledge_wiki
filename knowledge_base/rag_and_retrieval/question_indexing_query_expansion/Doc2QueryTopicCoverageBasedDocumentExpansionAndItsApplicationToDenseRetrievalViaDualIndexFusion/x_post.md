> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion — X post

## Post: Interesting read on search from Kuo et al., Taiwan researchers, suggesting index each topic per doc, not just the main one.
Queries per theme, scored apart.
30 beat 100, FiQA-2018 finance nDCG 0.2972 vs 0.2902, coverage beats count, split synthetic text?
https://arxiv.org/abs/2510.09557

## Long version: Interesting read on search from Kuo et al., Taiwan researchers, suggesting index each topic per doc, not just the main one.
Old Doc2Query repeats the main theme; this one lists every theme, picks 10 keywords, and asks 3 at a time.
Coverage beats count: 30 planned beat 100 naive.
It finds sentence-level themes with topic modeling, mixes doc phrases with topic terms into 10 keywords, and generates queries in batches of 3 until 30 cover everything. Synthetic queries get their own index fused with text scores, so they stop polluting dense embeddings. Steps add up: FiQA-2018 nDCG@10 rose 0.2789 to 0.2854 to 0.2972 adding keywords then topics. Limits: one Contriever encoder, five small BEIR sets, fusion weight shifts per corpus. Trial per collection, not default. Split synthetic text in your index?
https://arxiv.org/abs/2510.09557

## Reply: Kuo, Chiu, Ma and Cheng (National Taiwan University / Academia Sinica), arXiv Oct 2025.

## Media: Figure 3: Retrieval Performance (nDCG@10 and Recall@100) — Query Quantity vs Topic Coverage (30 coverage-aware queries beating Doc2Query at its 100-query peak).

## Why this angle: The core idea is that expansion should cover every latent topic in a doc and score synthetic text separately — carried by the post's line "index each topic per doc, not just the main one".
Chose the 30-vs-100 FiQA numbers because they are the audited like-for-like proof that coverage beats count, over the keyword and dense-fusion deltas.
Left dense-fusion magnitudes and keyword averages out of the short post because Table 5 is garbled and the keyword deltas are marginal; the long version carries the caveats instead.
