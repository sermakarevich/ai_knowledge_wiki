> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Table 1: "Re-ranking" results on MS
**In one sentence:** Table 1 reports MS MARCO re-ranking of BM25 top-1000 with MRR@10, latency, and recall, alongside the §4.2 re-ranking methodology and a cost-effectiveness discussion where ColBERT matches BERTbase-level quality at over 170× lower latency and 13,900× fewer FLOPs.
## Key points
- Each neural model in Table 1 re-ranks the official BM25 top-1000 on MS MARCO, and reported latency is re-ranking only, with end-to-end latency in Figure 1 obtained by adding BM25 latency from Table 2.
- ColBERTL2 (re-rank) scores 34.8 MRR@10 on Dev and 36.4 on Local Eval, versus docTTTTTquery at 27.7 / 28.4, DeepCT at 24.3 / —, doc2query at 21.5 / 22.8, BM25 (Anserini) at 18.7 / 19.5, and BM25 (official) at 16.7 / —.
- ColBERTL2 (end-to-end) scores 36.0 MRR@10 on Dev and 36.7 on Local Eval with 458 ms latency and Recall@50 / @200 / @1000 of 82.9 / 92.3 / 96.8 from the full 8.8M-document collection.
- Re-ranking recall leaders differ by cutoff: docTTTTTquery reaches 75.6 / 86.9 / 94.7 at Recall@50 / @200 / @1000, while ColBERTL2 (re-rank) reaches 75.3 / 80.5 / 81.4 and is therefore bounded by the official BM25 Recall@1000 of 81.4.
- §4.2 evaluates top-k re-ranking of bag-of-words output against KNRM, Duet, fastText+ConvKNRM, Nogueira and Cho BERTbase / BERTlarge, and "BERTbase (our training)" trained with ColBERT's §3.3 loss for 200k iterations.
- ColBERT latency covers gathering document representations, moving them to GPU, tokenizing and encoding the query, and late-interaction scoring on a single Tesla V100 GPU, while baseline latency covers GPU scoring only and excludes CPU text preprocessing.
- The chunk describes progress from KNRM in 2017 to BERT models in 2019 as over 16% MRR@10 gain with monotonically rising cost, whereas ColBERT is no worse than Nogueira and Cho BERTbase, only marginally below BERTlarge / retrained BERTbase, and over 170× lower latency and 13,900× fewer FLOPs than BERTbase.
---
## Table 1 caption and setup
> "Table 1: "Re-ranking" results on MS MARCO. Each neural model re-ranks the official top-1000 results produced by BM25."
> "Latency is reported for re-ranking only. To obtain the end-to-end latency in Figure 1, we add the BM25 latency from Table 2."

## Table 1 values
| Method | MRR@10 (Dev) | MRR@10 (Local Eval) | Latency (ms) | Recall@50 | Recall@200 | Recall@1000 |
|---|---|---|---|---|---|---|
| BM25 (official) | 16.7 | - | - | - | - | 81.4 |
| BM25 (Anserini) | 18.7 | 19.5 | 62 | 59.2 | 73.8 | 85.7 |
| doc2query | 21.5 | 22.8 | 85 | 64.4 | 77.9 | 89.1 |
| DeepCT | 24.3 | - | 62 (est.) | 69 [2] | 82 [2] | 91 [2] |
| docTTTTTquery | 27.7 | 28.4 | 87 | 75.6 | 86.9 | 94.7 |
| ColBERTL2 (re-rank) | 34.8 | 36.4 | - | 75.3 | 80.5 | 81.4 |
| ColBERTL2 (end-to-end) | 36.0 | 36.7 | 458 | 82.9 | 92.3 | 96.8 |

## Table 2 caption fragment
> "Table 2: End-to-end retrieval results on MS MARCO. Each model retrieves the top-1000 documents per query directly from the entire 8.8M document collection."

## §4.2 Quality–Cost Tradeoff: Top-k Re-ranking methodology
> "In this section, we examine ColBERT's efficiency and effectiveness at re-ranking the top-k results extracted by a bag-of-words retrieval model, which is the most typical setting for testing and deploying neural ranking models."
> "We compare against KNRM, Duet, and fastText+ConvKNRM, a representative set of neural matching models that have been previously tested on MS MARCO."
> "In addition, we compare against the natural adaptation of BERT for ranking by Nogueira and Cho [25], in particular, BERTbase and its deeper counterpart BERTlarge."
> "We also report results for "BERTbase (our training)", which is based on Nogueira and Cho's base model (including hyperparameters) but is trained with the same loss function as ColBERT (§3.3) for 200k iterations, allowing for a more direct comparison of the results."
> "We report the competition's official metric, namely MRR@10, on the validation set (Dev) and the evaluation set (Eval)."
> "We also report the re-ranking latency, which we measure using a single Tesla V100 GPU, and the FLOPs per query for each neural ranking model."
> "For ColBERT, our reported latency subsumes the entire computation from gathering the document representations, moving them to the GPU, tokenizing then encoding the query, and applying late interaction to compute document scores."
> "For the baselines, we measure the scoring computations on the GPU and exclude the CPU-based text preprocessing (similar to [9])."
> "In principle, the baselines can pre-compute the majority of this preprocessing (e.g., document tokenization) offline and parallelize the rest across documents online, leaving only a negligible cost."
> "We estimate the FLOPs per query of each model using the torchprofile library."

Footnote in chunk:
> "6 https://github.com/mit-han-lab/torchprofile"

Indexing note in chunk:
> "but we use up to all four GPUs during indexing."

## Effectiveness-cost discussion in chunk
> "we notice the fast progress from KNRM in 2017 to the BERT-based models in 2019, manifesting itself in over 16% increase in MRR@10."
> "the simultaneous increase in computational cost is difficult to miss."
> "Judging by their rather monotonic pattern of increasingly larger cost and higher effectiveness, these results appear to paint a picture where expensive models are necessary for high-quality ranking."
> "In contrast with this trend, ColBERT (which employs late interaction over BERTbase) performs no worse than the original adaptation of BERTbase for ranking by Nogueira and Cho [25, 27] and is only marginally less effective than BERTlarge and our training of BERTbase (described above)."
> "While highly competitive in effectiveness, ColBERT is orders of magnitude cheaper than BERTbase, in particular, by over 170× in latency and 13,900× in FLOPs."
> "This highlights the expressiveness of our proposed late interaction mechanism, particularly when coupled with a powerful pre-trained LM like BERT."
> "While ColBERT's re-ranking latency is slightly higher than the non-BERT re-ranking models shown (i.e., by 10s of milliseconds), this difference is explained by the time it takes to gather, stack, and transfer the document embeddings to the GPU."
> "In particular, the query encoding and interaction in ColBERT consume only 13 milliseconds of its total execution time."
> "We note that ColBERT's latency and FLOPs can be considerably reduced by padding queries to a shorter length, using smaller vector dimensions (the MRR@10 of which is tested in §4.5), employing quantization of the document vectors, and storing the embeddings on GPU if sufficient memory exists."
> "We leave these directions for future work."

**Covers:** Table 1 with §4.2 re-ranking setup and Table 2 caption fragment on MS MARCO
