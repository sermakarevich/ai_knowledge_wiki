> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# From RAG to Memory: Non-Parametric Continual Learning for Large Language Models — X post
## Post
Interesting read on RAG from Gutierrez et al, Ohio State: walk a fact graph, not vectors.
Query to facts, LLM filters, graph ranks passages.
No simple-QA cost: +9.5% F1 on 2Wiki multi-hop vs NV-Embed-v2, 7B embedder.
Simple lead thin — filter the win?
https://arxiv.org/abs/2502.14802
## Long version
Interesting read on RAG from Gutierrez et al, Ohio State: walk a fact graph, not vectors.
Query to facts, LLM filters, graph ranks passages.
No simple-QA cost: +9.5% F1 on 2Wiki multi-hop vs NV-Embed-v2, 7B embedder.
Passage nodes keep context beside concepts; query-to-triple keeps relations entities alone lose.
Also +5.0% Recall@5 on MuSiQue multi-hop QA; lead holds across retrievers and readers.
Caveats: simple-QA lead thin, filter leaves 18% with zero triples, static growth not streaming.
If the filter is the win, should we ship query-to-triple plus filter as a rerank first?
https://arxiv.org/abs/2502.14802
## Reply
Gutierrez et al, Ohio State, ICML 2025 (arXiv:2502.14802).
## Media
Figure 2 — HippoRAG 2 pipeline: offline OpenIE indexing plus online triple filtering and PPR ranking.
## Why this angle
Core idea: RAG as non-parametric memory that walks a fact+passage graph — carried by the line "walk a fact graph, not vectors".
Chose the no-tradeoff take (structure keeps simple QA, +9.5% F1 on 2Wiki multi-hop over NV-Embed-v2) over a multi-hop-only win because the factual-parity break is what is new per critical_thinking.md; kept the thin-simple-lead caveat and the filter question since filtering is the bottleneck.
