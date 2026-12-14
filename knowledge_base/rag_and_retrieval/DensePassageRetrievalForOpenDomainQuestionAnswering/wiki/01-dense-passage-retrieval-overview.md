> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Dense Passage Retrieval for Open-Domain Question Answering — Overview
**In one sentence:** DPR shows that dense representations learned from a small number of question-passage pairs with a simple BERT dual-encoder can be practically indexed and retrieved alone, outperforming a strong Lucene-BM25 system and improving end-to-end open-domain QA.
## Key points
- Open-domain QA is framed as a two-stage pipeline: a retriever first selects a small subset of passages, then a reader examines them to extract the answer span.
- Traditional retrieval uses sparse TF-IDF/BM25 with an inverted index, representing question and context as high-dimensional sparse vectors with weighting.
- Dense encodings are complementary to sparse ones: paraphrases with different tokens (e.g., "bad guy" vs "villain") can map to nearby vectors, and the embedding functions are learnable for task-specific representations.
- DPR uses two independent BERT (base, uncased) encoders for questions and passages, taking the [CLS] representation (d = 768), with similarity defined as the dot product `sim(q,p) = E_Q(q)^T E_P(p)`.
- At inference, all passage embeddings are indexed offline with FAISS for maximum inner product search; at run-time only the question is encoded and the top-k (typically 20–100) closest passages are retrieved.
- Reported gains in the chunk: +9%–19% absolute in top-20 retrieval accuracy over Lucene-BM25 across open-domain QA datasets; 65.2% vs. 42.9% in Top-5 accuracy; 41.5% vs. 33.3% end-to-end QA accuracy vs. ORQA in the open Natural Questions setting.
- The paper's stated contributions are (1) proper training on existing question-passage pairs alone suffices to greatly outperform BM25 without extra pretraining, and (2) higher retrieval precision translates to higher end-to-end QA accuracy with a modern reader.
---
## Abstract and claim
**Covers:** Title, authors, Abstract

Dense Passage Retrieval for Open-Domain Question Answering by Vladimir Karpukhin, Barlas Oguz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey Edunov, Danqi Chen, and Wen-tau Yih (Facebook AI, University of Washington, Princeton University).

Verbatim central claim:

> "In this work, we show that retrieval can be practically implemented using _dense_ representations alone, where embeddings are learned from a small number of questions and passages by a simple dual-encoder framework."

Reported results in the Abstract:

| Setting | Result stated |
|---|---|
| Top-20 passage retrieval accuracy vs. strong Lucene-BM25 | Outperforms by 9%–19% absolute across a wide range of open-domain QA datasets |
| End-to-end QA | Helps establish new state-of-the-art on multiple open-domain QA benchmarks |

Code and trained models released at `https://github.com/facebookresearch/DPR`.

## Introduction: why retrieval matters
**Covers:** Section 1, Introduction

Open-domain QA answers factoid questions from a large document collection. Advances in reading comprehension motivate a simplified two-stage framework:

1. A context retriever selects a small subset of passages, some containing the answer.
2. A machine reader examines the retrieved contexts and identifies the correct answer.

The chunk stresses that reducing open-domain QA to machine reading suffers large degradation in practice, indicating retrieval needs improvement. As evidence it cites that exact-match on SQuAD v1.1 drops "from above 80% to less than 40%" when moving to the open setting (Yang et al., 2019a).

Sparse vs. dense:

- Retrieval is usually TF-IDF or BM25, matching keywords efficiently with an inverted index — i.e., high-dimensional sparse vectors with weighting.
- Dense latent-semantic encoding is described as complementary by design: synonyms/paraphrases with completely different tokens may still map close together, and dense encodings are learnable by adjusting embedding functions.
- Defining example given in the chunk: the question _"Who is the bad guy in lord of the rings?"_ answered by _"Sala Baker is best known for portraying the villain Sauron in the Lord of the Rings trilogy."_ A term-based system has difficulty; dense retrieval better matches _"bad guy"_ with _"villain"_.
- Efficient dense retrieval uses in-memory structures and maximum inner product search (MIPS), e.g., Shrivastava and Li (2014) and Guo et al. (2016).

Prior dense-retrieval belief and ORQA:

- It was generally believed that learning good dense vectors needs many labeled question-context pairs, so dense methods had never outperformed TF-IDF/BM25 for open-domain QA before ORQA (Lee et al., 2019).
- ORQA uses a sophisticated inverse cloze task (ICT) objective predicting blocks containing a masked sentence for additional pretraining, then fine-tunes the question encoder and reader jointly on question-answer pairs.
- The chunk lists two weaknesses of ORQA: (1) ICT pretraining is computationally intensive and it is unclear regular sentences are good question surrogates; (2) the context encoder is not fine-tuned on question-answer pairs, so representations could be suboptimal.

DPR approach previewed:

> "can we train a better dense embedding model using only pairs of questions and passages (or answers), _without_ additional pretraining?"

Method sketch: leverage BERT pretraining and a dual-encoder architecture, with a simple training scheme on relatively few question-passage pairs — optimizing embeddings to maximize inner products of question and relevant passage vectors, comparing all question-passage pairs in a batch.

Headline numbers in the Introduction:

| Comparison | Numbers stated |
|---|---|
| DPR vs. BM25 Top-5 accuracy | 65.2% vs. 42.9% |
| DPR end-to-end QA vs. ORQA, open Natural Questions setting | 41.5% vs. 33.3% |

Stated contributions (twofold):

1. Proper training setup with fine-tuning question and passage encoders on existing question-passage pairs suffices to greatly outperform BM25; additional pretraining may not be needed.
2. In open-domain QA, higher retrieval precision translates to higher end-to-end QA accuracy; applying a modern reader to top retrieved passages achieves comparable or better results than several much more complicated systems.

## Background: problem formulation
**Covers:** Section 2, Background

Task: given a factoid question such as _"Who first voiced Meg on Family Guy?"_ or _"Where was the 8th Dalai Lama born?"_, answer it using a large corpus of diversified topics.

Extractive setting: the answer is restricted to a span in one or more corpus passages. Collection has `D` documents `d_1, d_2, ..., d_D`, split into equal-length text passages as basic retrieval units, yielding `M` total passages `C = {p_1, p_2, ..., p_M}`, each passage a token sequence. Given question `q`, find span `w_s, ..., w_e` from one passage `p_i` answering it.

Scale note: corpus ranges from millions of documents (e.g., Wikipedia) to billions (e.g., the Web), so an efficient retriever must select a small relevant set before the reader extracts the answer.

Formal retriever definition:

> A retriever `R: (q, C) -> C_F` takes question `q` and corpus `C` and returns a much smaller filtered set `C_F subset C`, where `|C_F| = k << |C|`.

Evaluation: for fixed `k`, top-k retrieval accuracy is the fraction of questions for which `C_F` contains a span answering the question.

Passage-granularity footnote preserved from the chunk: ideal passage size/boundary depends on retriever and reader; the authors found fixed-length passages perform better than natural paragraphs in both retrieval and final QA accuracy, as observed by Wang et al. (2019).

## Dense Passage Retriever: overview
**Covers:** Section 3–3.1, Overview; start of 3.2 Training

Goal: index all `M` passages in a low-dimensional continuous space to efficiently retrieve top-k relevant passages for the reader at run-time. The chunk cites `M = 21 million` passages in its experiments and `k` usually small, such as 20–100.

Architecture:

- Dense passage encoder `E_P(.)` maps any passage to a `d`-dimensional vector; index is built over all `M` passages.
- Question encoder `E_Q(.)` maps the input question to a `d`-dimensional vector at run-time; retrieve the `k` passages whose vectors are closest to the question vector.
- Similarity (Eq. 1):

```text
sim(q, p) = E_Q(q)^T E_P(p)
```

Decomposability requirement: although more expressive cross-attention similarity forms exist, the similarity must be decomposable so passage representations can be precomputed. Most decomposable similarities are transformations of Euclidean (L2) distance; cosine equals inner product for unit vectors and Mahalanobis equals L2 in transformed space. The authors choose inner product because ablations find other similarity functions perform comparably (Section 5.2; Appendix B), and focus on learning better encoders.

Encoders: two independent BERT networks (base, uncased), taking the [CLS] token representation, so `d = 768`.

Inference: apply `E_P` to all passages and index offline with FAISS (Johnson et al., 2017), described as an efficient open-source library for similarity search and clustering applicable to billions of vectors. At run-time, compute `v_q = E_Q(q)` and retrieve top-k passages with embeddings closest to `v_q`.

Training setup (as far as this chunk reaches): training encoders so dot-product similarity becomes a good ranking function is framed as a metric-learning problem, whose goal is a vector space where relevant question-passage pairs have smaller distance (higher similarity). The chunk ends mid-sentence at this framing; loss, negatives, and batching details are covered in later pages.
