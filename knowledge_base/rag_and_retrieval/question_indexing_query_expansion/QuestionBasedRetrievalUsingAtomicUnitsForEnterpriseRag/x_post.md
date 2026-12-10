> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Question-Based Retrieval using Atomic Units for Enterprise RAG — X post
## Post
Interesting read on company search from Raina and Gales, Cambridge AI group, suggesting questions, not chunks.
Chop docs to facts, match to questions.
Take: atomize first.
76.3% vs 65.5% top-1 on SQuAD Wiki test, single-fact only.
Questions, not chunks?
https://arxiv.org/abs/2405.12363
## Long version
Interesting read on company search from Raina and Gales, Cambridge AI group, suggesting questions, not chunks.
Chop docs to facts, match to questions.
Take: atomize first.
76.3% vs 65.5% top-1 on SQuAD Wiki test, single-fact only.
Questions, not chunks? Details:
- Each fact gets up to 15 questions written with ChatGPT 3.5, a chat model, as one-off index work.
- On BiPaR, a fictional-stories test standing in for private docs, 33.7% to 53.8% top-1, where HyDE, a rewrite-the-query trick, fails.
- Halving stored questions keeps top recall, and keeping 20% costs little, so store fewer from day one.
Small test, one answer per question. For private docs I would index questions and skip rewriting.
https://arxiv.org/abs/2405.12363
## Reply
Raina and Gales, Cambridge, 2024.
## Media
Figure 2 — efficient unstructured atomic question retrieval vs number of synthetic questions per chunk (recall holds after halving).
## Why this angle
Core idea: match user queries against synthetic questions written per atomic fact instead of chunk text — carried by "suggesting questions, not chunks".
Chose the atomize-first take with the SQuAD 76.3 vs 65.5 top-1 lift because it is the strongest supported result in the summary.
Used BiPaR private-docs gain and halving-keeps-recall as enterprise evidence over HyDE-on-factual-text details and open-source generator ablations.
