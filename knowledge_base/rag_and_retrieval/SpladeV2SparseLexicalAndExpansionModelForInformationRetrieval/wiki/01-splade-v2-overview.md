[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# SPLADE v2: Sparse Lexical and Expansion Model for Information Retrieval
**In one sentence:** Building on SPLADE, SPLADE v2 modifies the pooling mechanism to max pooling, adds a document-only encoder without query expansion, and uses distillation with harder negatives to gain more than 9% NDCG@10 on TREC DL 2019 and reach state-of-the-art results on the BEIR zero-shot benchmark.
## Key points
- SPLADE predicts term importance in the BERT WordPiece vocabulary (|V| = 30522) from MLM logits as `w_ij = transform(h_i) E_j + b_j`, aggregated as `w_j = sum_{i in t} log[1 + ReLU(w_ij)]` and scored by dot product `s(q,d)`.
- Training optimizes `L = L_rank-IBN + lambda_q L^q_reg + lambda_d L^d_reg`, where `L_rank-IBN` is a contrastive loss over a positive, a hard negative (e.g. BM25 sampling) and in-batch negatives, plus separate FLOPS sparsity regularizers for queries and documents.
- Changing sum pooling to max pooling (`w_j = max_{i in t} log[1 + ReLU(w_ij)]`, called SPLADE-max) brings almost 2 points in MRR@10 and NDCG@10 over the SPLADE baseline on MS MARCO and TREC DL 2019.
- SPLADE-doc removes query expansion and query term weighting entirely, scoring with `s(q,d) = sum_{j in q} w^d_j`, so everything can be pre-computed offline; it matches prior SPLADE (0.322 MRR@10, 0.667 NDCG@10) and outperforms doc2query-T5 on MS MARCO.
- A relatively sparse SPLADE-doc model reaches MRR@10 = 29.6 with an average of only 19 non-zero weights per document, versus multiple beam-search inferences for doc2query-T5.
- DistilSPLADE-max, trained in two steps with a cross-encoder reranker and Margin-MSE loss on SPLADE-mined harder negatives, reaches 0.368 MRR@10 / 0.979 R@1000 on MS MARCO dev and 0.729 NDCG@10 / 0.865 R@1000 on TREC DL 2019.
- MS MARCO passage ranking uses ~8.8M passages, ~1.1 relevant passages per training query on average, 6980 dev queries, and 43 TREC DL 2019 queries with fine-grained human annotations; models start from DistilBERT-base, max length 256, batch size 124, ADAM lr 2e-5 with 6000-step warmup.
---
**Covers:** Abstract, Sections 1–4.3 (Introduction through Impact of max pooling / Document expansion / Distillation, Tables 1 and Figures 1–2 references)

## Abstract
The paper targets improving the first retriever in ranking pipelines with learned *sparse* representations that inherit bag-of-words properties — exact matching of terms and efficiency of inverted indexes — while reducing vocabulary mismatch via expansion.

Verbatim claim:

> "In this paper, we build on SPLADE and propose several significant improvements in terms of effectiveness and/or efficiency. More specifically, we modify the pooling mechanism, benchmark a model solely based on document expansion, and introduce models trained with distillation."

Reported outcome: *"Overall, SPLADE is considerably improved with more than 9% gains on NDCG@10 on TREC DL 2019, leading to state-of-the-art results on the BEIR benchmark."*

Keywords: neural networks, indexing, sparse representations, regularization.

## 1. Introduction
- Large pre-trained models like BERT adapted by fine-tuning achieved state-of-the-art by a large margin on MS MARCO passage re-ranking at the beginning of 2019 (Nogueira and Cho), initially used as re-rankers in a two-stage pipeline where first-stage retrieval uses BOW models (e.g. BM25) with inverted indexes.
- BOW models remain strong baselines but suffer vocabulary mismatch where relevant documents may not contain query terms; learned neural first-stage rankers must do most computation offline with fast online inference.
- Dense retrieval with approximate nearest neighbors shows impressive results but can still benefit from BOW signals due to absence of explicit term matching; hence growing interest in learning *sparse representations* for queries and documents, with implicit/explicit latent contextualized *expansion* to reduce mismatch.
- Contributions claimed: (1) modifying SPLADE pooling increases effectiveness by a large margin; (2) a model without query expansion that is inherently more efficient because everything can be pre-computed and indexed offline, while still competitive; (3) distillation techniques to boost SPLADE, leading to close to state-of-the-art on MS MARCO passage ranking and BEIR zero-shot evaluation.

## 2. Related Works
- Dense retrieval based on BERT Siamese models became standard for candidate generation in QA and IR; training strategy (improved negative sampling, distillation) is critical; ColBERT uses postponed token-level interactions for first-stage retrieval at the cost of storing embeddings per (sub)term, raising scalability concerns.
- Very few studies discuss impact of *approximate* nearest neighbors search on IR metrics; MS MARCO results usually use *exact* brute-force search, giving no indication of effective computing cost.
- SNRM embedded documents/queries in sparse high-dimensional latent space via l1 regularization, but effectiveness is limited and efficiency questioned; FLOPS regularizer work notes minimizing l1 does not give the most efficient index because posting lists are not evenly distributed, especially under Zipfian term frequencies.
- DeepCT learns contextualized term weights in full vocabulary space but does not change document vocabulary, so it does not solve mismatch (uses query expansion); doc2query and doc2query-T5 expand documents generatively, adding new terms and repeating existing terms (implicit re-weighting); DeepImpact combines doc2query-T5 expansion with DeepCT re-weighting to learn term *impacts*, but training by predicting queries is indirect.
- Second solution (SparTerm, SPLADE, EPIC, SPARTA): estimate importance of each vocabulary term *implied by* each document/query token (interaction matrix), then aggregate — roughly sum for SparTerm and SPLADE, max for EPIC and SPARTA.
- EPIC and SPARTA document representations are not sparse enough by construction unless using top-k pooling; SparTerm lacks explicit sparsity regularization like SNRM; SPLADE uses such regularization plus key changes to learn expansion and compression end-to-end; COIL revisits exact-match with learned dense representations *per term* at increased index size.

## 3. Sparse Lexical Representations for First-Stage Ranking
### 3.1 SPLADE
- Input sequence after WordPiece tokenization `t = (t_1, t_2, ..., t_N)` with BERT embeddings `(h_1, h_2, ..., h_N)`; importance `w_ij` of vocabulary token `j` for input token `i`:
  - `w_ij = transform(h_i) E_j + b_j, j in {1, ..., |V|}` (1)
  - `E_j` is BERT input embedding for token `j`, `b_j` token-level bias, `transform(.)` linear layer with GeLU and LayerNorm; equivalent to MLM prediction, initializable from pre-trained MLM.
- Final representation sums importance predictors with log-saturation:
  - `w_j = sum_{i in t} log[1 + ReLU(w_ij)]` (2)
- Ranking score `s(q,d)` is dot product between `q` and `d` representations from Eq. (2).
- Ranking loss `L_rank-IBN` is contrastive: for query `q_i`, positive `d_i^+`, hard negative `d_i^-` (e.g. BM25 sampling), and in-batch negatives `{d_{i,j}^-}` (positives from other queries), maximize probability of `d_i^+` among `d_i^+, d_i^-, {d_{i,j}^-}`:
  - `L_rank-IBN = -log e^{s(q_i,d_i^+)} / [e^{s(q_i,d_i^+)} + e^{s(q_i,d_i^-)} + sum_j e^{s(q_i,d_{i,j}^-)}]` (3)
- *In-batch negatives (IBN) sampling* is widely used for image retrieval and effective for first-stage rankers.
- Sparsity via FLOPS regularizer, a smooth relaxation of average floating-point operations to score query-document, directly related to retrieval time; defined with `a_j` as continuous relaxation of activation probability `p_j` for token `j`, estimated on documents `d` in batch size `N` by `a-bar_j = (1/N) sum_{i=1}^N w_j^{(d_i)}`:
  - `l_FLOPS = sum_{j in V} a-bar_j^2` (4)
- Overall loss jointly optimizes Eq. (2) with ranking and regularization:
  - `L = L_rank-IBN + lambda_q L^q_reg + lambda_d L^d_reg` (5)
  - `L_reg` is sparse FLOPS regularization from Eq. 4, with distinct `lambda_d` and `lambda_q` for documents and queries, allowing more sparsity pressure on queries critical for fast retrieval.
- FLOPS metric for evaluation is expectation `E_{q,d} sum_{j in V} p_j^{(q)} p_j^{(d)}`, empirically estimated from ~100k development queries on MS MARCO collection.

### 3.2 Pooling strategy
- Replace sum in Eq. (2) by max pooling:
  - `w_j = max_{i in t} log[1 + ReLU(w_ij)]` (6)
- Model then resembles SPARTA and EPIC, and to some extent ColBERT; reported to considerably improve SPLADE performance; max pooling is default, called SPLADE-max.

### 3.3 SPLADE document encoder
- Document-only version: no query expansion nor query term weighting; ranking score:
  - `s(q,d) = sum_{j in q} w^d_j` (7)
- Efficiency claim: score depends solely on document term weights, so everything can be pre-computed offline, reducing inference cost, while still competitive; called SPLADE-doc.

### 3.4 Distillation and hard negatives
- Two-step distillation following prior improvements: (1) train both a SPLADE first-stage retriever and a cross-encoder reranker (using `cross-encoder/ms-marco-MiniLM-L-12-v2` as pre-trained checkpoint) on triplets from prior work; (2) generate triplets using SPLADE trained with distillation (harder negatives than BM25) and use the reranker to generate scores for Margin-MSE loss, then train SPLADE from scratch on these triplets/scores; second-step result is DistilSPLADE-max.
- Code made public at `https://github.com/naver/splade`.

## 4. Experimental Setting and Results
### Training, indexing and retrieval
- MS MARCO passage ranking, full ranking setting: ~8.8M passages, hundreds of thousands training queries with shallow annotation (~1.1 relevant passages per query average); dev 6980 queries; TREC DL 2019: 43 queries with fine-grained human assessor annotations.
- Initialized from DistilBERT-base; ADAM, lr 2e-5 with linear scheduling and 6000-step warmup, batch size 124; best checkpoint by MRR@10 on 500-query validation set after 150k iterations, using approximate retrieval validation set; SPLADE-doc trains 50k steps, last checkpoint selected; max input length 256.
- Scheduler for `lambda`: quadratically increasing each iteration until 50k steps, then constant, to mitigate regularizer early in training; typical `lambda` between 1e-1 and 1e-4.
- Index uses custom Python-arrays implementation with Numba for parallel retrieval; PyTorch and HuggingFace transformers on 4 Tesla V100 32GB GPUs.

### Evaluation
- Reports Recall@1000 for both datasets, plus MRR@10 (MS MARCO dev) and NDCG@10 (TREC DL 2019); focuses on first retrieval step, no BERT re-rankers, compares only to first-stage rankers (MS MARCO leaderboard results not comparable).
- Baselines: sparse — BM25, DeepCT, doc2query-T5, SparTerm, COIL-tok, DeepImpact; dense — ANCE, TCT-ColBERT, TAS-B, plus Siamese (ours) and RocketQA, reporting results from corresponding papers.
- Table 1 selects best-performing SPLADE per regularization strength `lambda` grid with reasonable efficiency (FLOPS); Figure 1 shows MRR@10 vs FLOPS trade-off for different `lambda`.

Table 1: Evaluation on MS MARCO passage retrieval (dev set) and TREC DL 2019.

| model | MS MARCO dev MRR@10 | MS MARCO dev R@1000 | TREC DL 2019 NDCG@10 | TREC DL 2019 R@1000 |
|---|---|---|---|---|
| Dense retrieval — Siamese (ours) | 0.312 | 0.941 | 0.637 | 0.711 |
| ANCE | 0.330 | 0.959 | 0.648 | — |
| TCT-ColBERT | 0.359 | 0.970 | 0.719 | 0.760 |
| TAS-B | 0.347 | 0.978 | 0.717 | 0.843 |
| RocketQA | 0.370 | 0.979 | — | — |
| Sparse retrieval — BM25 | 0.184 | 0.853 | 0.506 | 0.745 |
| DeepCT | 0.243 | 0.913 | 0.551 | 0.756 |
| doc2query-T5 | 0.277 | 0.947 | 0.642 | 0.827 |
| SparTerm | 0.279 | 0.925 | — | — |
| COIL-tok | 0.341 | 0.949 | 0.660 | — |
| DeepImpact | 0.326 | 0.948 | 0.695 | — |
| SPLADE | 0.322 | 0.955 | 0.665 | 0.813 |
| Our methods — SPLADE-max | 0.340 | 0.965 | 0.684 | 0.851 |
| SPLADE-doc | 0.322 | 0.946 | 0.667 | 0.747 |
| DistilSPLADE-max | 0.368 | 0.979 | 0.729 | 0.865 |

Verbatim summary of Table 1 in chunk:

> "(1) *our improved models outperform the other sparse retrieval methods by a large margin on the MS MARCO dev set as well as TREC DL 2019 queries*; (2) *the results are competitive with state-of-the-art dense retrieval methods.*"

### BEIR
- Zero-shot check on a subset of BEIR datasets encompassing various IR datasets; subset only because CQADupstack, BioASQ, Signal-1M, TREC-NEWS, Robust04 are not readily available; metric NDCG@10.
- Compares against best from original benchmark paper (ColBERT) and two best from rolling benchmark (tuned BM25 and TAS-B).

### 4.1 Impact of max pooling
- Max pooling brings almost 2 points in MRR@10 and NDCG@10 vs SPLADE baseline on MS MARCO and TREC; becomes competitive with COIL and DeepImpact; Figure 1 shows SPLADE-max consistently better than SPLADE on effectiveness-efficiency trade-off; improved BEIR performance.

### 4.2 Document expansion
- Document encoder with max pooling reaches same performance as previous SPLADE model, outperforming doc2query-T5 on MS MARCO; no query encoder, so more efficient (e.g. latency).
- Figure 2 balances efficiency (average size of document representations) with effectiveness: for relatively sparse representations, performance on par with doc2query-T5 (e.g. MRR@10 = 29.6 for average 19 non-zero weights per document); straightforward to train/apply to new collection — single forward vs multiple beam-search inferences for doc2query-T5.

### 4.3 Distillation
- Distillation considerably improves SPLADE (Table 1); from Figure 1, distilled models bring large improvements for higher [regularization/efficiency region — chunk text truncated].
- Figure 1 caption in chunk: "Performance vs FLOPS for SPLADE models trained with different regularization strength `lambda` on MS MARCO."
