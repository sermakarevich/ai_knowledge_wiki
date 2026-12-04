> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# RAGSmith: A Framework for Finding the Optimal Composition of Retrieval-Augmented Generation Methods Across Datasets — X post
## Post
Interesting read on RAG from Kartal et al., TOBB/Roketsan team: tune pipelines per dataset.
They try 100 of 46k setups; vector search + self-check wins 6/6.
So score retrieval + answers together: +3.8% over plain RAG, 100 Wiki Qs each.
Sweep per dataset?
https://arxiv.org/abs/2511.01386
## Long version
Interesting read on RAG from Kartal et al., TOBB/Roketsan team: tune pipelines per dataset.
They search 9 RAG stages (46k combos), testing about 100 per area, and one backbone wins all 6: plain vector search plus an answer self-check pass. Rerankers and query rewrites help only sometimes; passage compression never gets picked.
So score retrieval + answers together: +3.8% over plain RAG on average (6.9% in computer science, 1.2% in defense), with factual questions gaining about 6% and interpretation-heavy ones about 2.8%.
Small caveat: 100 Wikipedia questions per area, tuned and tested on the same set, no cost or latency measured - so pilot it on your own data before trusting it.
Do you sweep configs per dataset, or still tune one module at a time?
https://arxiv.org/abs/2511.01386
## Reply
Kartal et al., TOBB Univ. of Economics and Technology / Roketsan, 2025 (arXiv:2511.01386)
## Media
none
## Why this angle
Core idea: RAG quality comes from the whole pipeline tuned per dataset, carried by the line "tune pipelines per dataset."
Chose the backbone finding (vector search + self-check winning 6/6, compression never picked) over the +12.5% retrieval max because it recurs in every optimum and transfers as a default; paired the +3.8% headline with the 100-question Wikipedia caveat since the effect is modest, small-sample, and possibly overfit.
