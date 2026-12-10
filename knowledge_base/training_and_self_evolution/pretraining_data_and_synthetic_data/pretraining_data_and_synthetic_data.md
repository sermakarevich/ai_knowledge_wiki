# Pretraining Data and Synthetic Data

Part of [[../training_and_self_evolution|training_and_self_evolution]] — What models eat: pretraining corpora, data filtering lessons, synthetic-data factories, and the post-RLHF outlook.

## Papers

-SelfImprovingPretraining/summary]] — Uses a post-trained model to rewrite raw pretraining corpora (prefix-conditioned suffix generation + curriculum mixing) before training new foundation models; improves reasoning, factuality, and safety at no extra pretraining compute.

- [[ABitterLessonForDataFiltering/summary]] — Shows mid-size models trained on raw Common Crawl outperform all filtered variants and absorb injected junk; predicts the full crawl optimal at massive compute.
- [[AutodataAgenticDataScientist/summary]] — Loops challenger, weak/strong solver, and verifier agents keeping only weak-fail/strong-pass items with evolutionary prompt optimization; improves training data across domains.
- [[WhatsNextAfterRlhf/summary]] — Argues RLHF optimizes pleasing humans over autonomous automation, leaving even coding agents in the assistance era; proposes calibrated-decision post-training and smarter building blocks.
