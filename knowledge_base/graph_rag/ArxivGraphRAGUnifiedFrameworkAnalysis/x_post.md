> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# In-depth Analysis of Graph-based RAG in a Unified Framework — X post

## Post:
Interesting read on graph RAG from Zhou et al (CUHK Shenzhen, Huawei): 12 methods, one rig, no winner. Hard ones want summaries, not chunks.

Judge operators, not brands. Best: 300K tokens vs 1.7K plain — CheapRAG cuts 100x.

Ever paid 100x for a summary?
https://arxiv.org/abs/2503.04338

## Long version:
Interesting read on graph RAG from Zhou et al, researchers at CUHK Shenzhen and Huawei: 12 methods in one shared rig, no single winner. Hard questions want summaries and community reports, not raw chunks.

My take: judge retrieval operators, not method brands. Every method is just a mix of small retrieval steps, so say which steps you used. Quality has a price: the best abstract answers cost ~300K tokens and 9 minutes a query vs 1.7K plain, so prefilter first. Their CheapRAG does that and cuts cost 100x while scoring better.

Caveat: abstract answers were ranked by GPT-4o, which also wrote the questions — trust the direction, not exact scores.

Would you pay 100x for a better summary, or is plain RAG enough?
https://arxiv.org/abs/2503.04338

## Reply:
Zhou et al., CUHK Shenzhen + Huawei, 2025 (PVLDB 18(13))

## Media:
Figure 13, recommended-method roadmap per QA scenario

## Why this angle:
The paper's core idea is that 12 graph-RAG methods are just mixes of 19 shared retrieval operators, so methods should be compared as operator choices — carried by the post's line "judge operators, not brands". I chose the cost evidence (300K vs 1.7K tokens, CheapRAG 100x cut) over the accuracy deltas because the critical thinking verdict says rankings are directional but the 100–200x cost gap is the load-bearing fact that changes how readers weigh any GraphRAG claim.
