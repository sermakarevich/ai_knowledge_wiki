> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# ColBERT without query augmentation (5-layer) [C]
**In one sentence:** Five-layer ablation models show that removing ColBERT's query augmentation [C] noticeably lowers MRR@10, confirming it as one of several essential effectiveness sources alongside fine-grained late interaction and MaxSim, while space-footprint and conclusion results show effectiveness is retained with far smaller indexes and far lower query cost.
## Key points
- Ablation models including [C] are trained with only the first 5 BERT layers out of 12 for 200k iterations to control training cost, against a main 12-layer re-ranking model [E] with MRR@10 of 34.9% on MS MARCO validation/dev.
- Model [A] replaces late interaction with single query and document vectors taken from BERT's [CLS] embedding and expanded through a linear layer to dimension 4096 (= Nq × 128 = 32 × 128), scored by inner product, and is considerably less effective than ColBERT.
- Model [B] replaces ColBERT's maximum similarity (MaxSim) with average similarity, supporting the claim that individual query terms must pay special attention to particular document terms.
- Without query augmentation [C], ColBERT has a noticeably lower MRR@10, which the chunk presents as emphasizing the importance of the query augmentation mechanism.
- End-to-end retrieval [F] improves not only recall but also MRR@10 by retrieving directly from the full collection documents missed entirely from BM25's top-1000 into the top-10.
- The most space-efficient Table 4 setting — re-ranking with cosine similarity, 24-dimensional vectors stored as 2-byte floats — needs only 27 GiBs for MS MARCO and is only 1% worse in MRR@10 (33.9%) than the most space-consuming setting (34.9%).
- ColBERT can index MS MARCO in about three hours with batched indexing, encoding each document with BERT exactly once, versus existing BERT-based rankers repeating similar computations on possibly hundreds of documents per query.
---
## Ablation setup
The chunk states that results from §4.2 indicate ColBERT is highly effective despite the low cost and simplicity of its late interaction mechanism, and then examines interaction and encoder details with MRR@10 on the MS MARCO validation set in Figure 5.

> "To better understand the source of this effectiveness, we examine a number of important details in ColBERT's interaction and encoder architecture."

> "For this ablation, we report MRR@10 on the validation set of MS MARCO in Figure 5, which shows our main re-ranking ColBERT model [E], with MRR@10 of 34.9%."

> "Due to the cost of training all models, we train a copy of our main model that retains only the first 5 layers of BERT out of 12 (i.e., model [D]) and similarly train all our ablation models for 200k iterations with five BERT layers."

Figure 5 is described as:

> "Figure 5: Ablation results on MS MARCO (Dev). Between brackets is the number of BERT layers used in each model."

Figure 5 models and MRR@10 axis 0.22–0.36:

| Model in figure | Layers noted in chunk |
|---|---|
| ColBERT without query augmentation (5-layer) [C] | 5-layer |
| ColBERT (5-layer) [D] | 5-layer |
| ColBERT (12-layer) [E] | 12-layer, MRR@10 34.9% |
| ColBERT + e2e retrieval (12-layer) [F] | 12-layer |

## Single-vector ablation [A] vs late interaction
> "To begin with, we ask if the fine-granular interaction in late interaction is necessary."

> "Model [A] tackles this question: it uses BERT to produce a single embedding vector for the query and another for the document, extracted from BERT's [CLS] contextualized embedding and expanded through a linear layer to dimension 4096 (which equals Nq × 128 = 32 × 128)."

> "Relevance is estimated as the inner product of the query's and the document's embeddings, which we found to perform better than cosine similarity for single-vector re-ranking."

> "As the results show, this model is considerably less effective than ColBERT, reinforcing the importance of late interaction."

## MaxSim vs average similarity [B]
> "Subsequently, we ask if our MaxSim-based late interaction is better than other simple alternatives."

> "We test a model [B] that replaces ColBERT's maximum similarity with average similarity."

> "The results suggest the importance of individual terms in the query paying special attention to particular terms in the document."

## Without query augmentation [C]
> "Similarly, the figure emphasizes the importance of our query augmentation mechanism: without query augmentation [C], ColBERT has a noticeably lower MRR@10."

No separate numeric MRR@10 for [C] is given as text in the chunk beyond its position on the Figure 5 MRR@10 axis from 0.22 to 0.36.

## End-to-end retrieval [F]
> "Lastly, we see the impact of end-to-end retrieval not only on recall but also on MRR@10."

> "By retrieving directly from the full collection, ColBERT is able to retrieve to the top-10 documents missed entirely from BM25's top-1000."

## Space footprint vs MRR@10
> "Table 4 reports the space footprint of ColBERT under various settings as we reduce the embeddings dimension and/or the bytes per dimension."

> "Table 4: Space Footprint vs MRR@10 (Dev) on MS MARCO."

| Setting | Dimension (m) | Bytes/Dim | Space (GiBs) | MRR@10 |
|---|---|---|---|---|
| Re-rank Cosine | 128 | 4 | 286 | 34.9 |
| End-to-end L2 | 128 | 2 | 154 | 36.0 |
| Re-rank L2 | 128 | 2 | 143 | 34.8 |
| Re-rank Cosine | 48 | 4 | 54 | 34.4 |
| Re-rank Cosine | 24 | 2 | 27 | 33.9 |

> "Interestingly, the most space-efficient setting, that is, re-ranking with cosine similarity with 24-dimensional vectors stored as 2-byte floats, is only 1% worse in MRR@10 than the most space-consuming one, while the former requires only 27 GiBs to represent the MS MARCO collection."

## Indexing throughput
> "Based on these throughputs, ColBERT can index MS MARCO in about three hours."

Context given for batched indexing:

> "Note that any BERT-based model must incur the computational cost of processing each document at least once."

> "While ColBERT encodes each document with BERT exactly once, existing BERT-based rankers would repeat similar computations on possibly hundreds of documents for each query."

## Conclusions
Section 5 CONCLUSIONS states:

> "In this paper, we introduced ColBERT, a novel ranking model that employs contextualized late interaction over deep LMs (in particular, BERT) for efficient retrieval."

> "By independently encoding queries and documents into fine-grained representations that interact via cheap and pruning-friendly computations, ColBERT can leverage the expressiveness of deep LMs while greatly speeding up query processing."

> "In addition, doing so allows using ColBERT for end-to-end neural retrieval directly from a large document collection."

> "Our results show that ColBERT is more than 170× faster and requires 14,000× fewer FLOPs/query than existing BERT-based models, all while only minimally impacting quality and while outperforming every non-BERT baseline."

**Covers:** Ablation details including without query augmentation [C], single-vector [A], average-similarity [B], 5-layer vs 12-layer [D]/[E], end-to-end [F]; Table 4 space footprint vs MRR@10; indexing-throughput note; §5 Conclusions.
