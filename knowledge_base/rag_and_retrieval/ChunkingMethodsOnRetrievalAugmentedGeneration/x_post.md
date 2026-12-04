> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Chunking Methods on Retrieval-Augmented Generation - Effectiveness Evaluation Against Computational Cost and Limitations — X post
## Post
Interesting read on RAG chunking, splitting docs, from Wroclaw Tech AI team: 7 chunkers, one pipeline, simple beats fancy LLM ones.
Start simple, measure cost and breakage
<1s, 87.7 vs 89.4 best, costly ones take hours. One stack only. What survives yours?
https://arxiv.org/abs/2606.00881
## Long version
Interesting read on RAG chunking, splitting docs for search, from the Wroclaw Tech AI team: 7 chunkers on one shared pipeline, simple splits beat fancy LLM ones.
Start simple, measure cost and breakage.
Fixed-size chunking: under a second per dataset at 87.7 accuracy vs best 89.4.
They fixed retrieval, reranking and generation and scored accuracy plus time and failures: only Recursive Semantic, Fixed-size, Max-min, TextTiling and Sequential HAC finished every dataset, while the LLM and graph ones kept breaching the 48h limit or crashing on long docs.
My take stands: pick what survives your corpus at ok cost, and make the costly ones prove it on your data and stack. Lumberchunker averaged 8.4h and DenseX 15h a dataset. One retriever, one judge, survivor-biased averages. What survives your corpus?
https://arxiv.org/abs/2606.00881
## Reply
Smigielski et al., Wroclaw University of Science and Technology, 2026
## Media
Table 1, evidence-retrieval Accuracy@5 with T/S failure markers (shows which chunkers finished and which timed out)
## Why this angle
Core idea: expensive chunking brings no meaningful gain for much higher overhead; carried by the post's line "simple beats fancy LLM ones".
Chose cost-plus-breakage over the recall scoreboard because the verdict in critical_thinking.md ("start simple, measure cost and breakage") survives scrutiny while the headline averages are survivor-biased toward methods that did not finish.
Kept the <1s vs hours and 87.7 vs 89.4 contrast because it carries the take in one line; kept "One stack only" because the single-retriever, self-judged setup changes how much weight the claim gets.
