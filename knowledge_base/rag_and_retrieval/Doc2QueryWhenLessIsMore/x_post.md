> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Doc2Query--: When Less is More — X post
## Post
Interesting read on search from Gospodinov's Glasgow retrieval group, saying keep best queries.
Doc2Query adds questions for BM25 search; ELECTRA keeps 30%.
My take: prune, don't add.
RR@10 0.279->0.323 on MS MARCO Dev, index 1.41->0.95GB.
Do you prune?
https://arxiv.org/abs/2301.03266
## Long version
Interesting read on search from Gospodinov's Glasgow retrieval group, saying keep best queries.

Doc2Query uses T5 to write questions each passage might answer, and adds them so BM25 keyword search finds it. ELECTRA, a relevance checker, keeps the best 30%. Most of them miss.

My take: pruning beats adding more text. Filtered runs beat unfiltered at equal GPU budgets, and unfiltered needs about 2.9x GPU hours to match.

RR@10 0.279->0.323 (+16%) on MS MARCO Dev passages, index 1.41GB->0.95GB (-33%), 30ms->23ms per query. Caveat: significant on thin Dev sets; DL sets with dense judgments are not.

Would you trade index size for quality like this?
https://arxiv.org/abs/2301.03266
## Reply
Gospodinov, MacAvaney and Macdonald (University of Glasgow), 2023
## Media
Figure 1 barley passage example showing hallucinated T5 queries scored 0-3 on TREC relevance criteria
## Why this angle
The source's core idea is that over-generating queries per document and keeping only the top relevance-scored 30% beats adding more unfiltered text; the post carries it in "My take: prune, don't add."
This evidence was chosen because the RR@10 pair plus the GB pair makes the effectiveness and efficiency win concrete in one line, and the equal-GPU 2.9x point from the digest backs the take without a scoreboard.
The Dev-only significance caveat was kept short because it changes how much weight a reader should give the 16% claim.
