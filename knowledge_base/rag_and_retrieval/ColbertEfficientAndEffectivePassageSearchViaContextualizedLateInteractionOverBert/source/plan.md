# Plan — ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT

Source: https://arxiv.org/abs/2004.12832
Kind: pdf (Paper)
Entry: `/Users/sergii/.ai/knowledge/research_topics/rag_and_retrieval/ColbertEfficientAndEffectivePassageSearchViaContextualizedLateInteractionOverBert`

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-colbert-efficient-and-effective-passage-search | 01-colbert-efficient-and-effective-passage-search.md | Paper header, abstract, late-interaction motivation and efficiency-effectiveness claims. |
| 02-0-15-0-20-0-25-0-30-0-35-0-40 | 02-0-15-0-20-0-25-0-30-0-35-0-40.md | Effectiveness (MRR) scale context for the Figure 1 effectiveness-vs-latency comparison. |
| 03-other-methods-including-colbert-full-retrieval | 03-other-methods-including-colbert-full-retrieval.md | Introduction tail: prior neural rankers, BERT cost tradeoff, and ColBERT contributions. |
| 04-offline-indexing-query-encoder-fq-document | 04-offline-indexing-query-encoder-fq-document.md | Related work plus ColBERT architecture overview and offline indexing procedure. |
| 05-3-2-query-document-encoders-prior | 05-3-2-query-document-encoders-prior.md | Query/document BERT encoders, MaxSim late-interaction scoring, and training loss. |
| 06-table-1-re-ranking-results-on-ms | 06-table-1-re-ranking-results-on-ms.md | Re-ranking and end-to-end retrieval procedure plus MS MARCO/TREC CAR experiment setup. |
| 07-million-flops-log-scale-109-bert-base | 07-million-flops-log-scale-109-bert-base.md | Re-ranking effectiveness results, latency/FLOPs efficiency analysis versus BERT baselines. |
| 08-4-4-ablation-studies-4-5-indexing-throughput | 08-4-4-ablation-studies-4-5-indexing-throughput.md | Ablation studies section header and indexing-throughput discussion. |
| 09-colbert-without-query-augmentation-5-layer-c | 09-colbert-without-query-augmentation-5-layer-c.md | Ablation details (query augmentation, encoder choices) and index footprint conclusions. |
