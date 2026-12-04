> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# When Retrieval Succeeds and Fails: Rethinking Retrieval-Augmented Generation for LLMs — X post
## Post
Interesting read on RAG from Wang et al., Alibaba-NTU team: search only if unsure.
More docs help answers but add noise.
Check-first should be the default.
It cut calls ~40% on Natural Questions, a fact test, with no accuracy loss.
Still retrieve always?
https://arxiv.org/abs/2510.09106
## Long version
Interesting read on RAG, search-then-answer, from Wang et al., Alibaba-NTU team: search only if unsure.
Fetching more helps coverage, but each extra passage adds noise.
Check-first should be the default.
It cut calls ~40% on Natural Questions, a fact test, with no accuracy loss.
The catch: that 40% comes from one fact test, so I read it as direction, not a guarantee.
Models also lean on retrieved text even when it is wrong, and even PubMed, a medical paper base, has fraud cases, so curation matters.
I would save full search for expert, private, or fast-changing questions where the model alone falls short.
Still retrieve always?
https://arxiv.org/abs/2510.09106
## Reply
Wang et al., Alibaba-NTU (Alibaba Group / NTU Singapore), 2025
## Media
none
## Why this angle
Core idea: RAG should complement strong LLMs by fetching with high recall and precision only when the model is uncertain, carried by the post's line "search only if unsure".
Chose uncertainty-gating with the ~40% Natural Questions saving over the KG and Agentic RAG tour because it is the paper's strongest number and a trial-ready cost rule; kept PubMed-fraud and snippet over-reliance as support in the long version.
