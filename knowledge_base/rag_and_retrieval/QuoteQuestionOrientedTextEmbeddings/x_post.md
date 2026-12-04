> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# QuOTE: Question-Oriented Text Embeddings — X post

## Post

Interesting read on RAG from QuOTE, a retrieval paper: index questions a passage answers.

Chunks store ~10 LLM questions; query matches one.

My take: shift LLM work offline. SQuAD, a QA test, 67% to 78% right passage first try.

Where would you try it?

https://arxiv.org/abs/2502.10976

## Long version

Interesting read on RAG, the search step feeding AI answers, from QuOTE, a retrieval paper: index the questions each passage answers.

My take: shift LLM work offline, not per query. SQuAD, a Wikipedia QA test: 67% to 78% right passage first try, still fast at 141ms a query.

How it works: an LLM writes ~10 questions per chunk offline, each stored with its chunk; a query matches a question and maps back. HyDE, a per-query rewrite method, takes 1274ms a query by comparison.

Caveat: it costs 10-15x index size, and multi-hop answers still miss most queries. Trial on dense, stable docs first.

Where would you try it first — runbooks, SOPs, product docs?

https://arxiv.org/abs/2502.10976

## Reply

QuOTE: Question-Oriented Text Embeddings, arXiv 2025 (2502.10976).

## Media

Table 5: Top-1 context accuracy vs number of questions per chunk on SQuAD, NQ and MultiHop-RAG.

## Why this angle

The source's core idea is that a passage is better indexed by the questions it answers than by its own text, carried by the post's line "index questions a passage answers." I chose the shift-work-offline take over the raw scoreboard because the latency comparison (141ms vs 1274ms for HyDE) plus the SQuAD 67% to 78% gain is the one comparison that tells a reader when to act, and kept the 10-15x index caveat in the long version where it fits.
