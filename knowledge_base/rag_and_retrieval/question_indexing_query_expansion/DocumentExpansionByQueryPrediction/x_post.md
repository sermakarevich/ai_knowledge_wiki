> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Document Expansion by Query Prediction — X post

## Post
Interesting read on search from Nogueira's team at NYU/Waterloo, suggesting: add 10 guessed questions per doc.

BM25, keyword search, goes 18.4 to 21.5 MRR on MS MARCO passages, +40ms.

Pay GPU once at index, keep queries cheap. Trial on one index?
https://arxiv.org/abs/1904.08375

## Long version
Interesting read on search from Nogueira's team at NYU/Waterloo, suggesting: add 10 guessed questions per doc.

BM25, keyword search, goes 18.4 to 21.5 MRR on MS MARCO passages, +40ms. Pay GPU once at index, keep queries cheap.

How it works: a plain transformer trained on prior queries to write guesses; 69% of added words repeat key terms, 31% add new ones. Recall rises 85.3 to 89.3, roughly 7x faster than a neural re-ranker but still points behind. Trial on one index, gate on recall?
https://arxiv.org/abs/1904.08375

## Reply
Nogueira, Yang, Lin and Cho, 2019

## Media
Table 2, input document with predicted query and target query (July/Washington-DC weather example)

## Why this angle
The source's core idea is pre-index document expansion by query prediction, carried by the post's opening line "add 10 guessed questions per doc". The take (pay GPU once at index time, keep queries cheap) was chosen over the SOTA-with-BERT framing because the critical thinking finds the speed-without-reranker trade the honest, durable claim. Evidence pairs the BM25 lift (18.4 to 21.5) with its cost (+40ms) plus the 69/31 copy/new split, chosen over the CAR numbers and decoding curves as the one comparison that makes the take concrete.
