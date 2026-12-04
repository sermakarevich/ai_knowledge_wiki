> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]] | [[expert|Expert]]

# Machine Learning-Driven RAG System Design — X post

## Post

Interesting read on RAG tuning from ITMO chemistry-AI team, suggesting predict setups, not run them all.

Models learn which chunking and depths score best.
Take: depths first, reranker, LLM matter less.
0.03s vs 30min per run.
Still hand-tune RAG?
https://arxiv.org/abs/2611.36150

## Long version

Interesting read on RAG tuning from ITMO chemistry-AI team, suggesting predict setups, not run them all.

Models learn which chunking and depths score best.
Take: depths first here, reranker, LLM matter less.
0.03s per check vs 30min per real run, winners gain up to +0.09 ROUGE-L.

They ran 648 configs per chemistry domain and fit LightGBM/CatBoost models to 6 retrieval and generation scores, R2 0.84-0.99.
Proof-of-concept on 50 QAs per domain, so trial it on one pipeline first.
How are you tuning RAG today?
https://arxiv.org/abs/2611.36150

## Reply

Orlova et al., ITMO Center for AI in Chemistry / D ONE AG, NeurIPS 2026.

## Media

none

## Why this angle

The source's core idea is that RAG tuning can be reframed as supervised prediction over configs, carried by the post's line "predict setups, not run them all".
Chose the depths-and-chunking-first take with the 0.03s-vs-30min evidence over the cross-domain transfer story because the in-domain result is the strongest claim (R2 0.84-0.99) while transfer holds only for selected pairs and metrics.
Left out the reranker-hurts and hybrid-weak details as second-hand surrogate structure, not direct ablations.
