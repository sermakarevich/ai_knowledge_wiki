> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Precise Zero-Shot Dense Retrieval without Relevance Labels — X post
## Post
Interesting read on search from Gao team, CMU: LLM drafts answer, find docs like it.
HyDE embeds draft via Contriever encoder, no labels.
Take: doc-to-doc is cold start.
DL19 search: 61.3 vs 44.5, near tuned 62.1, needs big model.
Trust a draft to search?
https://arxiv.org/abs/2212.10496
## Long version
Interesting read on search from Gao team, CMU: LLM drafts answer, find docs like it.
HyDE embeds draft via Contriever encoder, no labels.
Take: doc-to-doc is cold start.
The draft needs only relevance patterns, not facts; the encoder filters errors, grounding them to real docs.

It starts near fine-tuned quality on day one, before any logs exist, then stays for tail queries.

DL19 web search: nDCG@10 61.3 vs 44.5 for Contriever, near fine-tuned ContrieverFT 62.1; DL20 trails tuned by about 10 percent. Smaller drafts (FLAN 11B, Cohere 52B) help less, so headlines need 175B-class InstructGPT, and per-query generation cost is unmeasured.

Would you keep it for tail queries once supervised training kicks in?
## Reply
Gao, Ma, Lin and Callan (CMU/Waterloo), 2022.
## Media
Figure 1, HyDE system illustration (generate-then-ground flow).
## Why this angle
The source's core idea is generate-then-ground retrieval: a hypothetical LLM draft stands in for the query, carried by the post's opening line "LLM drafts answer, find docs like it". The cold-start take was chosen because DL19 parity with a fine-tuned retriever (61.3 vs tuned 62.1) is the strongest evidence, while the big-model caveat and DL20 gap keep the claim at the source's strength.
