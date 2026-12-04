> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# HiChunk: Evaluating and Enhancing Retrieval-Augmented Generation with Hierarchical Chunking — X post
## Post
Interesting read on cutting docs from Tencent Youtu Lab, AI lab: keep sections
HiChunk, their chunker, builds section tree, merges per query
Only for whole-section answers. 81 vs 74 recall on dense HiCBench, flat on facts. LLM-made QA.
Need whole sections?
https://arxiv.org/abs/2509.11552
## Long version
Interesting read on cutting docs from Tencent Youtu Lab, AI lab: keep sections
HiChunk, their chunker, builds section tree, merges per query
Only for whole-section answers. 81 vs 74 recall on dense HiCBench, flat on facts. LLM-made QA.
Need whole sections?

Three levels suffice. It cuts along section lines with a tuned model, then merges small pieces up when the question needs more context, inside one token budget. One level alone is too coarse.
Numbers: on HiCBench T1 with Qwen3-32B, a response model, recall 74.06 to 81.03 and answer coverage 63.20 to 68.12 vs fixed 200-token chunks. On single-fact sets it is flat, and LumberChunker, a flat chunker, still leads some averages, so I would trial it only where answers need whole sections.
https://arxiv.org/abs/2509.11552
## Reply
Wensheng Lu et al., Tencent Youtu Lab, 2025.
## Media
Figure 1: bad chunk vs good chunk both answering "July 16, 1966".
## Why this angle
The source's core idea is that RAG chunking should keep document section hierarchy and merge at retrieval time, carried by the post's line "keep sections".
I chose the dense-only take because the verdict calls hierarchy a dense-evidence optimization, not a general RAG upgrade, and the 81 vs 74 recall gap carries it while the flat fact-QA result plus LLM-made QA caveat keep the claim honest.
