[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Sample Efficiency
**In one sentence:** DPR needs very little supervised data — 1,000 question–passage pairs already beat BM25 — and its accuracy grows steadily with more examples, larger in-batch negatives plus one BM25 hard negative, while retaining cross-dataset generalization, fast FAISS search, and end-to-end QA gains.
## Key points
- A DPR model trained on only 1,000 Natural Questions examples already outperforms BM25 on top-k retrieval accuracy, and growing training data from 1k to 59k improves accuracy consistently.
- In standard 1-of-N training, the choice of negatives — random, BM25, or gold passages from other questions — does not impact top-k accuracy much when k ≥ 20.
- In-batch negative training with the same 7 gold negatives substantially beats standard training, and accuracy rises with batch size / negatives: 51.1/69.1/80.8 at 7, 52.1/70.8/82.1 at 31, and 55.8/73.0/83.1 at 127 (top-5/top-20/top-100 on NQ dev).
- Adding one BM25 hard negative to in-batch training gives a large jump — 65.0/77.3/84.4 at 31+32 and 65.8/78.0/84.9 at 127+128 — while adding a second BM25 negative does not help further (64.5/76.4/84.0 at 31+64).
- Switching gold-context positives to distantly-supervised positives (highest-ranked BM25 passage containing the answer) costs only about 1 point of top-k retrieval accuracy; for similarity/loss, L2 performs comparable to dot product and both are superior to cosine, while triplet loss does not affect results much.
- DPR trained only on Natural Questions generalizes to WebQuestions and CuratedTREC with only 3–5 points loss versus the best fine-tuned model in top-20 accuracy (69.9/86.3 vs. 75.0/89.1), while still greatly outperforming BM25 (55.0/70.9).
- DPR with FAISS in-memory index processes 995.0 questions per second returning top 100 passages versus 23.7 questions per second per CPU thread for BM25/Lucene, but dense index building is costly: ~8.8 hours on 8 GPUs for 21M embeddings plus 8.5 hours for FAISS versus ~30 minutes for Lucene; end-to-end Single-setting QA favors DPR, e.g. NQ 41.5 vs. 32.6 BM25.
---
## Sample efficiency
**Covers:** Section 5.2 portion — training-example scaling on Natural Questions dev (Figure 1 referenced)

The chunk states:

> "a dense passage retriever trained using only 1,000 examples already outperforms BM25."

> "with a general pretrained language model, it is possible to train a high-quality dense retriever with a small number of question–passage pairs."

> "Adding more training examples (from 1k to 59k) further improves the retrieval accuracy consistently."

Figure 1 (referenced but not reproduced here — no image file is named in the chunk) plots top-k retrieval accuracy against number of training examples on the Natural Questions development set.

## In-batch negative training
Different training schemes are tested on the Natural Questions development set and summarized in Table 3.

The top block is the standard 1-of-N setting, where each question is paired with a positive passage and its own set of n negatives (Eq. (2)). Finding:

> "the choice of negatives — random, BM25 or gold passages (positive passages from other questions) — does not impact the top-k accuracy much in this setting when k ≥ 20."

The middle block is in-batch negative training (Section 3.2):

> "using a similar configuration (7 gold negative passages), in-batch negative training improves the results substantially."

> "in-batch negative training is an easy and memory-efficient way to reuse the negative examples already in the batch rather than creating new ones."

Interpretation given: it produces more pairs and thus increases the number of training examples, which might contribute to good performance. Accuracy consistently improves as batch size grows.

The bottom block adds "hard" negatives with high BM25 scores that do not contain the answer string, used as negatives for all questions in the same batch:

> "adding a single BM25 negative passage improves the result substantially while adding two does not help further."

Table 3 — Comparison of different training schemes, top-k retrieval accuracy on Natural Questions (dev). #N: number of negative examples, IB: in-batch training. G.+BM25 (1) and G.+BM25 (2) denote in-batch training with 1 or 2 additional BM25 negatives:

| Type | #N | IB | Top-5 | Top-20 | Top-100 |
|---|---|---|---|---|---|
| Random | 7 | no | 47.0 | 64.3 | 77.8 |
| BM25 | 7 | no | 50.0 | 63.3 | 74.8 |
| Gold | 7 | no | 42.6 | 63.1 | 78.3 |
| Gold | 7 | yes | 51.1 | 69.1 | 80.8 |
| Gold | 31 | yes | 52.1 | 70.8 | 82.1 |
| Gold | 127 | yes | 55.8 | 73.0 | 83.1 |
| G.+BM25 (1) | 31+32 | yes | 65.0 | 77.3 | 84.4 |
| G.+BM25 (2) | 31+64 | yes | 64.5 | 76.4 | 84.0 |
| G.+BM25 (1) | 127+128 | yes | 65.8 | 78.0 | 84.9 |

## Impact of gold passages
Positive examples use passages matching the gold contexts in the original datasets when available (Section 4.2). On Natural Questions:

> "switching to distantly-supervised passages (using the highest-ranked BM25 passage that contains the answer), has only a small impact: 1 point lower top-k accuracy for retrieval."

Details are deferred to Appendix A.

## Similarity and loss
Alternatives tested:

- Similarity: "Besides dot product, cosine and Euclidean L2 distance are also commonly used as decomposable similarity functions."
- Finding: "L2 performs comparable to dot product, and both of them are superior to cosine."
- Loss: triplet loss "compares a positive passage and a negative one directly with respect to a question."
- Finding: "using triplet loss does not affect the results much."

Details in Appendix B.

## Cross-dataset generalization
Question: how much degradation does discriminative DPR suffer in a non-iid setting without additional fine-tuning? Test: train DPR on Natural Questions only, test directly on smaller WebQuestions and CuratedTREC:

> "DPR generalizes well, with 3-5 points loss from the best performing fine-tuned model in top-20 retrieval accuracy (69.9/86.3 vs. 75.0/89.1 for WebQuestions and TREC, respectively), while still greatly outperforming the BM25 baseline (55.0/70.9)."

## Qualitative analysis
Section 5.3:

> "Although DPR performs better than BM25 in general, passages retrieved by these two methods differ qualitatively."

> "Term-matching methods like BM25 are sensitive to highly selective keywords and phrases, while DPR captures lexical variations or semantic relationships better."

Examples and discussion are in Appendix C.

## Run-time efficiency
Motivation: the retriever must reduce candidate passages so the reader can answer in real time. Profiling server: Intel Xeon CPU E5-2698 v4 @ 2.20GHz, 512GB memory.

Query speed:

- "With the help of FAISS in-memory index for real-valued vectors, DPR can be made incredibly efficient, processing 995.0 questions per second, returning top 100 passages per question."
- "In contrast, BM25/Lucene (implemented in Java, using file index) processes 23.7 questions per second per CPU thread."

Index-build cost:

- "Computing dense embeddings on 21-million passages is resource intensive, but can be easily parallelized, taking roughly 8.8 hours on 8 GPUs."
- "building the FAISS index on 21-million vectors on a single server takes 8.5 hours."
- "building an inverted index using Lucene is much cheaper and takes only about 30 minutes in total."

FAISS configuration note: HNSW index type on CPU, neighbors to store per node = 512, construction time search depth = 200, search depth = 128.

## Experiments: Question Answering
Section 6 — how different retrievers affect final QA accuracy.

### End-to-end QA system
A system in which different retrievers plug in directly, plus a neural reader that outputs the answer. Given top-k retrieved passages (up to 100), the reader assigns a passage selection score to each passage, extracts an answer span from each passage with a span score, and the best span from the highest-scoring passage is chosen as the answer.

The passage selection model serves as a reranker through cross-attention between question and passage:

> "Although cross-attention is not feasible for retrieving relevant passages in a large corpus due to its non-decomposable nature, it has more capacity than the dual-encoder model sim(q,p)."

Training: for each question sample one positive and m̃ − 1 negatives from the top 100 passages returned by the retrieval system (BM25 or DPR); m̃ = 24 in all experiments. Objective maximizes marginal log-likelihood of all correct answer spans in the positive passage plus log-likelihood of the positive passage being selected. Batch size 16 for large (NQ, TriviaQA, SQuAD) and 4 for small (TREC, WQ) datasets; k tuned on dev. For small datasets under the Multi setting, fine-tune the reader trained on Natural Questions. All experiments on eight 32GB GPUs.

### Results
Table 4 — End-to-end QA Exact Match accuracy (minor normalization as in Chen et al., 2017; Lee et al., 2019). Single and Multi denote DPR trained on individual or combined datasets (all except SQuAD); for WQ and TREC in Multi, fine-tune the NQ-trained reader:

| Training | Model | NQ | TriviaQA | WQ | TREC | SQuAD |
|---|---|---|---|---|---|---|
| Single | BM25+BERT (Lee et al., 2019) | 26.5 | 47.1 | 17.7 | 21.3 | 33.2 |
| Single | ORQA (Lee et al., 2019) | 33.3 | 45.0 | 36.4 | 30.1 | 20.2 |
| Single | HardEM (Min et al., 2019a) | 28.1 | 50.9 | — | — | — |
| Single | GraphRetriever (Min et al., 2019b) | 34.5 | 56.0 | 36.4 | — | — |
| Single | PathRetriever (Asai et al., 2020) | 32.6 | — | — | — | 56.5 |
| Single | REALMWiki (Guu et al., 2020) | 39.2 | — | 40.2 | 46.8 | — |
| Single | REALMNews (Guu et al., 2020) | 40.4 | — | 40.7 | 42.9 | — |
| Single | BM25 (own system) | 32.6 | 52.4 | 29.9 | 24.9 | 38.1 |
| Single | DPR | 41.5 | 56.8 | 34.6 | 25.9 | 29.8 |
| Single | BM25+DPR | 39.0 | 57.0 | 35.2 | 28.0 | 36.7 |
| Multi | DPR | 41.5 | 56.8 | 42.4 | 49.4 | 24.1 |
| Multi | BM25+DPR | 38.8 | 57.9 | 41.1 | 50.6 | 35.8 |

**Covers:** chunk 03-sample-efficiency-we-explore-how-many — sample efficiency (1k vs BM25; 1k→59k), in-batch negatives and Table 3, gold vs distant positives, similarity/loss, cross-dataset generalization, qualitative analysis (5.3), run-time efficiency (5.4), and QA experiments through Section 6.2 / Tables 3–4.
