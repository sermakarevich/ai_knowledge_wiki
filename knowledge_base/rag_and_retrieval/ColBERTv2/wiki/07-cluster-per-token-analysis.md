> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Distinct Clusters per Token
**In one sentence:** ColBERT token embeddings localize into a small number of sense-like clusters per token, allowing centroid-based residual compression to preserve retrieval and downstream QA quality with ~50–250 ms latency across collections of different sizes.
## Key points
- K-means clustering partitions nearly 600M MS MARCO token embeddings, corresponding to roughly 27,000 distinct tokens, into k = 2^18 clusters, with the top-1% of tokens ranked by number of clusters (under 300) designated as stopwords.
- Roughly 90% of clusters have ≤ 16 distinct non-stopword tokens with ColBERT embeddings, whereas less than 50% of clusters have ≤ 16 distinct tokens with random embeddings that keep the true token distribution.
- Cluster examples show semantic coherence: cluster #917 centers on photography terms ('photos', 'photo', 'pictures', 'photographs', 'images', 'photography', 'photograph') and cluster #216932 centers on tornado-related terms ('tornado', 'tornadoes', 'storm', 'hurricane', 'storms'), with overlapping sense clusters for the same tokens.
- On vanilla ColBERT on MS MARCO (36.2% MRR@10, 82.1% Recall@50), 2-bit residual compression gives 36.2% MRR@10 and 82.3% Recall@50, while 1-bit compression gives 35.5% MRR@10 and 81.6% Recall@50.
- On downstream tasks, ColBERT-QA on NQ dev moves from 75.3% (84.3%) to 74.3% (84.2%) success@5 (success@20) and 47.9% to 47.7% answer exact match with 2-bit compression, while Baleen on HoVer dev moves from 92.2% to 90.6% retrieval R@100 with sentence-level exact match going from 39.2% to 39.4%.
- Retrieval latency varies between approximately 50 ms and 250 ms per query (mostly under 150 ms) in a Python-based implementation, with best quality reached or closely approached at around 100 ms across MS MARCO (~9M passages), LoTTE Pooled dev (~2.4M answer posts), and LoTTE Lifestyle dev (~270k answer posts).
- The tested retrieval settings use 1-bit and 2-bit encoding, probe the nearest 1, 2, or 4 centroids per query vector, and score either probe × 2^12 or probe × 2^14 candidates per query; 2-bit indexing reliably outperforms 1-bit indexing but the loss from more aggressive compression is small.
---
## Analysis of ColBERT's semantic space
**Covers:** Appendix A, Figure 2 and Table 6

The chunk hypothesizes that ColBERT exhibits a "lightweight" semantic space:

> "we hypothesize that ColBERT exhibits a 'lightweight' semantic space: without any special re-training, vectors corresponding to each sense of a word would cluster very closely, with only minor variation due to context."

It states the prediction explicitly:

> "we would expect the embeddings corresponding to each token in the vocabulary to localize in only a small number of regions in the embedding space, corresponding to the contextual 'senses' of the token."

To validate this, the chunk clusters the nearly 600M MS MARCO passage embeddings (27,000 unique tokens) into k = 2^18 clusters with k-means, repeating the clustering with random embeddings but keeping the true token distribution as a baseline. Figure 2 presents empirical CDF plots of (a) the number of distinct non-stopword tokens appearing in each cluster and (b) the number of distinct clusters in which each token appears.

The reported finding is that most tokens appear in a very small fraction of the centroids: roughly 90% of clusters have ≤ 16 distinct tokens with ColBERT embeddings, versus less than 50% with random embeddings, which the chunk interprets as evidence that "the centroids effectively map the ColBERT semantic space."

Table 6 gives cluster examples from all MS MARCO passages, showing the most frequent tokens in selected clusters and additional clusters the top tokens appear in:

| Cluster ID | Most Common Tokens | Token | Clusters |
|---|---|---|---|
| 917 | 'photos', 'photo', 'pictures', 'photographs', 'images', 'photography', 'photograph' | 'photos' | Photos-Photo, Photos-Pictures-Photo |
|  |  | 'photo' | Photo-Image-Picture, Photo-Picture-Photograph, Photo-Picture-Photography |
|  |  | 'pictures' | Pictures-Picture-Images, Picture-Pictures-Artists, Pictures-Photo-Picture |
| 216932 | 'tornado', 'tornadoes', 'storm', 'hurricane', 'storms' | 'tornado' | Tornado-Hurricane-Storm, Tornadoes-Tornado-Blizzard |
|  |  | 'tornadoes' | Tornadoes-Tornado-Storms, Tornadoes-Tornado-Blizzard, Tornado-Hurricane-Storm |
|  |  | 'storm' | Storm-Storms, Storm-Storms-Weather, Storm-Storms-Tempest |

The chunk notes substantial semantic overlap between the new clusters (e.g., Photos-Photo, Photo-Image-Picture) and cluster #917, and a similar effect for tornado-related terms in cluster #216932. It concludes that "cluster centroids can summarize the ColBERT representations with high precision" and points to §3.3 for a residual compression mechanism using these centroids with minor dimension-level refinements.

## Impact of compression
**Covers:** Appendix B

Applied to a vanilla ColBERT model on MS MARCO with 36.2% MRR@10 and 82.1% Recall@50, the chunk reports 36.2% MRR@10 and 82.3% Recall@50 with 2-bit compression, and 35.5% MRR@10 and 81.6% Recall@50 with 1-bit compression.

It contrasts this with an early compression implementation using binary representations as in BPR without residual centroids, which achieves 34.8% (35.7%) MRR@10 and 80.5% (81.8%) Recall@50 with 1-bit (2-bit) binarization.

On the NQ dev set, ColBERT-QA success@5 (success@20) drops from 75.3% (84.3%) to 74.3% (84.2%) and downstream Open-QA answer exact match drops from 47.9% to 47.7% when using 2-bit compression for retrieval with the same ColBERT-QA checkpoints otherwise.

On the HoVer dev set, Baleen retrieval R@100 drops from 92.2% to 90.6%, while sentence-level exact match remains roughly the same, going from 39.2% to 39.4%. The chunk hypothesizes that the supervision methods in ColBERTv2 (§3.2) could also lift quality in downstream tasks by improving retrieval recall, leaving that exploration for future work.

## Retrieval latency
**Covers:** Appendix C, Figure 3

Figure 3 evaluates latency versus retrieval quality with varying numbers of centroids probed per vector, bits for residual compression, and numbers of candidates, for MS MARCO, LoTTE Pooled (dev), and LoTTE Lifestyle (dev). Quality is MRR@10 for MS MARCO and Success@5 for LoTTE; results toward the bottom-right (higher quality, lower latency) are best.

![](images/source-p16-1.png)

![](images/source-p16-2.png)

![](images/source-p16-3.png)

![](images/source-p16-4.png)

The chunk reports collection sizes of approximately 9M passages for MS MARCO, 2.4M answer posts for LoTTE Pooled (dev), and 270k answer posts for LoTTE Lifestyle (dev). Latency is averaged across three runs of the MS MARCO dev set and LoTTE "search" queries, using a Titan V GPU on a server with two Intel Xeon Gold 6132 CPUs, each with 28 hardware execution contexts.

The evaluated settings index with 1-bit and 2-bit encoding (§3.4) and search by probing the nearest 1, 2, or 4 centroids to each query vector (§3.5). When probing `probe` centroids per vector, the chunk scores either probe × 2^12 or probe × 2^14 candidates per query.

The chunk emphasizes the narrow quality range: the MS MARCO x-axis runs from 38.50 through 39.75, with all but two of the cheapest settings scoring above 39.00, while latency runs from approximately 50 ms per query up to 250 ms (mostly under 150 ms). It states that the best quality can be achieved or closely approached with around 100 ms of latency across all three datasets, and that 2-bit indexing reliably outperforms 1-bit indexing with only a small loss from more aggressive compression.

## LoTTE
**Covers:** Appendix D, Table 7, Table 9, Figures 4–6

Domain coverage is given by Table 9, the per-community distribution of LoTTE dev passages and questions. Topics cover writing, recreation, science, technology, lifestyle, and pooled material from StackExchange communities; all posts are in English and submitted by anonymous users without demographic information.

Passages are selected from the StackExchange archive with positive scores, with HTML tags removed and empty passages filtered out; each passage records its corresponding query and the query-to-passage mapping is saved. Search queries are drawn from GooAQ queries appearing in the StackExchange archive, shuffled so that multiple queries for the same answer passage select randomly rather than always taking the first, with every query verified to have at least one answer passage. Forum queries per topic are built from each community's fraction of total queries, selecting the highest-ranked queries by score and view count, using only queries with an accepted answer, at least 50 queries per community whenever possible, toward 2,000 queries total (exceedable through rounding or minimum counts), with quotation marks and HTML tags removed.

![](images/source-p17-1.png)

![](images/source-p17-2.png)

![](images/source-p18-1.png)

Figure 4 plots words per passage in each LoTTE dev corpus; Figures 5 and 6 plot words per query and answer passages per query, split across search and forum queries. Table 7 presents zero-shot Success@5 on LoTTE dev sets, where the chunk states that ColBERTv2 consistently outperforms all other tested models:

| Corpus | Search Dev | Forum Dev |
|---|---|---|
| Writing | 76.3 / 47.3 / 75.7 / 79.5 / 78.9 / **81.7** | 75.5 / 66.2 / 74.4 / 75.5 / 78.1 / **80.8** |
| Recreation | 71.8 / 56.3 / 66.1 / 73.0 / 70.7 / **76.0** | 69.1 / 56.6 / 65.9 / 69.0 / 68.9 / **71.8** |
| Science | 71.7 / 52.2 / 66.9 / 67.7 / 73.4 / **74.2** | 58.2 / 51.3 / 56.3 / 56.7 / 59.9 / **62.6** |
| Technology | 52.8 / 35.8 / 55.7 / 54.3 / 56.3 / **59.3** | 39.6 / 30.7 / 38.8 / 39.9 / 42.1 / **45.0** |
| Lifestyle | 73.1 / 54.4 / 69.8 / 72.4 / 71.2 / **75.8** | 61.1 / 48.2 / 61.8 / 62.0 / 61.8 / **65.8** |
| Pooled | 65.4 / 45.6 / 63.7 / 66.4 / 67.0 / **69.3** | 59.1 / 47.8 / 57.4 / 58.9 / 60.6 / **63.7** |

The StackExchange archive is licensed CC BY-SA 4.0 with personal data removed before upload; LoTTE is to be released under CC BY-SA 4.0 with URLs for attribution, while GooAQ is Apache 2.0 and its search queries are for non-commercial research only.

## Datasets in BEIR
**Covers:** Appendix E, Table 8

Table 8 lists the BEIR datasets used, with license, passage counts, and test query counts:

| Dataset | License | # Passages | # Test Queries |
|---|---|---|---|
| ArguAna | CC BY 4.0 | 8674 | 1406 |
| Climate-FEVER | Not reported | 5416593 | 1535 |
| DBPedia | CC BY-SA 3.0 | 4635922 | 400 |
| FEVER | CC BY-SA 3.0 | — | — |
| FiQA-2018 | Not reported | 57638 | 648 |
| HotpotQA | CC BY-SA 4.0 | 5233329 | 7405 |
| NFCorpus | Not reported | 3633 | 323 |
| NQ | CC BY-SA 3.0 | 2681468 | 3452 |
| SCIDOCS | GNU GPL v3.0 | 25657 | 1000 |
| SciFact | CC BY-NC 2.0 | 5183 | 300 |
| Quora | Not reported | 522931 | 10000 |
| Touché-2020 | CC BY 4.0 | 382545 | 49 |
| TREC-COVID | Agreement | 171332 | 50 |

The Touché evaluation uses an updated version of the BEIR data for ColBERTv2, RocketQAv2, and SPLADEv2. Open-QA benchmarks NQ, TQ, and SQuAD each have approximately 9k dev questions, while multi-hop HoVer has 4k dev claims; the §B compression evaluation uses in-domain NQ and HoVer models whose training sets contain 79k and 18k queries, respectively.

## Implementation and hyperparameters
**Covers:** Appendix F

ColBERTv2 is implemented in Python 3.7, PyTorch 1.9, and HuggingFace Transformers 4.10, extending ColBERT, with FAISS 1.7 used for k-means clustering but not for nearest-neighbor search; candidate generation (§3.5) uses PyTorch primitives in Python. Experiments typically use up to four 12GB Titan V GPUs for inference tasks and four 80GB A100 GPUs for training, with distillation scores taking under a day, 64-way MS MARCO training for 400,000 steps taking around five days, indexing taking approximately two hours, and an estimated upper bound of 20 GPU-months total.

The encoder is shared bert-base-uncased with 110M parameters and vector dimension d = 128. Training uses the MS MARCO training set with learning rate 10^-5, batch size 32, and 20,000 warm-up steps with linear decay. Retrieval defaults to probe = 2, except probe = 4 on the largest datasets (MS MARCO and Wikipedia); candidates default to probe × 2^12, except probe × 2^13 for Wikipedia and probe × 2^14 for MS MARCO.

MS MARCO training uses 64-way distillation tuples sampled from the top-500 passages per query over approximately 800k queries (about 500k with labels), using all 800k queries with one "positive" per example defined as a labeled positive or the teacher cross-encoder's top-ranked passage. Training runs 400k steps from a 32-way, 150k-step fine-tuned checkpoint, with two retrieval rounds starting from hard triples, then distillation, then retrieval with the distilled model for round two. Reported results are single runs except latency averages over three runs; Open-QA retrieval checks whether the short answer appears in the titled Wikipedia passage using the Wikipedia December 2018 dump, with maximum document length 300 tokens on BEIR and LoTTE, default query length 32 tokens except 300 for ArguAna and 64 for Climate-FEVER.
