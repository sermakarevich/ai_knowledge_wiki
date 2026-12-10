> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# texttron/hyde — X post

## Post

Interesting read on zero-shot search from texttron/hyde, a HyDE demo: search with a made-up answer.
8 drafts per query, averaged with it into one search vector.
Idea over code: trial with filter + rerank; HyDE run cut off.
Let fakes steer your search?
https://github.com/texttron/hyde

## Long version

Interesting read on zero-shot search from texttron/hyde, a HyDE paper demo: search with a made-up answer, not the question.
How it works: the LLM drafts 8 hypothetical passages per query; query plus passages are embedded with Contriever, an unsupervised retriever needing no labels, and averaged into one 768-dim vector used for dense search.
Take: the reframing is the prize, embed what the answer would look like. But hallucination is the mechanism, unfiltered: every draft counts equally, and 8 x 512 tokens per query costs several times a plain lookup. So trial the idea with modern models, a filter and a rerank, don't vendor this dated demo.
Caveat: the repo shows only the Contriever baseline (nDCG@10 0.4454, recall 0.7459 on DL19 passages); the HyDE run is cut off, so the gain is asserted, not shown.
Would you let invented passages steer your search?
https://github.com/texttron/hyde

## Reply

texttron/hyde repo, demo of the HyDE paper (arxiv.org/abs/2212.10496)

## Media

approach.png, the approach diagram referenced by the repo README

## Why this angle

The source's core idea is: retrieve with the embedding of a hypothetical answer instead of the short query, carried by the post's line "search with a made-up answer".
This take (idea over code, trial with filter + rerank) was chosen because critical_thinking.md marks the hypothetical-document reframing as the genuinely new part and the repo as a dated demo not to vendor.
The evidence (HyDE scores missing, only the Contriever baseline shown) was chosen over per-task claims and logprob details because the missing decisive comparison changes how the reader should weigh the headline gain.
