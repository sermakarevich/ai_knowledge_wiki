[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Positive and Negative Passages for Retrieval
**In one sentence:** DPR training treats positive passages as given but requires careful negative selection, and the best setup re-uses gold passages from the same mini-batch as in-batch negatives plus one BM25 hard negative per question.
## Key points
- Positive examples are explicitly available while negatives must be selected from an extremely large pool, and the choice of negatives is described as often overlooked but potentially decisive for encoder quality.
- Three negative types are considered: (1) Random passages from the corpus, (2) BM25 top passages that match most question tokens but do not contain the answer, and (3) Gold positives paired with other questions in the training set.
- The best model uses gold passages from the same mini-batch plus one additional BM25 negative passage per question.
- In-batch negatives turn a batch of _B_ questions into _B²_ (_qᵢ_, _pⱼ_) pairs with _B_ training instances and _B_ − 1 negatives per question, re-using computation.
- Training optimizes the negative log-likelihood of the positive passage over one positive plus _n_ negatives (Eq. 2).
- Wikipedia is split into 21,015,324 disjoint 100-word passages, each prepended with its article title and an [SEP] token.
- The main DPR configuration uses batch size 128, one BM25 negative, learning rate 1e-5 with Adam plus linear warm-up scheduling and dropout 0.1, trained up to 40 epochs on large datasets and 100 epochs on small datasets.
- Except on SQuAD, DPR consistently beats BM25, e.g. 78.4% vs. 59.1% top-20 accuracy on Natural Questions, with the gap largest at small _k_.
---
## Positive and negative passages
**Covers:** Section 3.2 context; negative types and best training configuration

> "problems, it is often the case that positive examples are available explicitly, while negative examples need to be selected from an extremely large pool."

Passages relevant to a question may be given in a QA dataset or found using the answer; all other passages are by default viewed as irrelevant.

Three types of negatives are considered:

1. **Random:** any random passage from the corpus.
2. **BM25:** top passages returned by BM25 which don't contain the answer but match most question tokens.
3. **Gold:** positive passages paired with other questions which appear in the training set.

The impact of different negative types and training schemes is discussed in Section 5.2. The best model:

> "Our best model uses gold passages from the same mini-batch and one BM25 negative passage."

Re-using gold passages from the same batch as negatives makes computation efficient while achieving great performance.

## In-batch negatives
**Covers:** In-batch negatives; similarity matrix and loss (Eq. 2)

Assume _B_ questions in a mini-batch, each associated with a relevant passage. Let **Q** and **P** be the (_B_ × _d_) matrices of question and passage embeddings.

**S** = **QP**ᵀ is a (_B_ × _B_) similarity-score matrix, with each row corresponding to one question paired with _B_ passages. This re-uses computation and effectively trains on _B²_ (_qᵢ_, _pⱼ_) question/passage pairs per batch.

Any (_qᵢ_, _pⱼ_) pair is positive when _i_ = _j_ and negative otherwise. This creates _B_ training instances per batch, with _B_ − 1 negative passages for each question.

The trick was used in the full-batch setting (Yih et al., 2011) and more recently for mini-batch (Henderson et al., 2017; Gillick et al., 2019), and is described as an effective dual-encoder strategy that boosts the number of training examples.

Training data:

> "Let _D_ = {⟨_qᵢ_, _p⁺ᵢ_, _p⁻ᵢ_,₁, ..., _p⁻ᵢ_,ₙ_⟩}ᵐᵢ₌₁ be the training data that consists of _m_ instances."

Each instance contains one question _qᵢ_, one relevant (positive) passage _p⁺ᵢ_, and _n_ irrelevant (negative) passages _p⁻ᵢ_,ⱼ. The loss is the negative log-likelihood of the positive passage:

_L_(_qᵢ_, _p⁺ᵢ_, _p⁻ᵢ_,₁, ..., _p⁻ᵢ_,ₙ_) = −log [ exp(sim(_qᵢ_,_p⁺ᵢ_)) / ( exp(sim(_qᵢ_,_p⁺ᵢ_)) + Σⱼ₌₁ⁿ exp(sim(_qᵢ_,_p⁻ᵢ_,ⱼ_)) ) ] (2)

## Experimental setup
**Covers:** Section 4; Wikipedia pre-processing and QA datasets

### Wikipedia data pre-processing
**Covers:** Section 4.1

Following Lee et al. (2019), the source documents are the English Wikipedia dump from Dec. 20, 2018. Pre-processing uses the DrQA code (Chen et al., 2017) to extract clean text, removing semi-structured data such as tables, infoboxes, lists, and disambiguation pages.

Each article is split into multiple disjoint 100-word text blocks as passages, following Wang et al. (2019), resulting in 21,015,324 passages. Each passage is prepended with its Wikipedia article title plus an [SEP] token.

> "However, Wang et al. (2019) also propose splitting documents into overlapping passages, which we do not find advantageous compared to the non-overlapping version."

### Question answering datasets
**Covers:** Section 4.2

The same five QA datasets and train/dev/test splitting method as Lee et al. (2019) are used:

- **Natural Questions (NQ):** end-to-end QA; questions mined from real Google search queries, answers are spans in Wikipedia articles identified by annotators.
- **TriviaQA:** trivia questions with answers originally scraped from the Web.
- **WebQuestions (WQ):** questions selected using Google Suggest API; answers are entities in Freebase.
- **CuratedTREC (TREC):** questions from TREC QA tracks and various Web sources; intended for open-domain QA from unstructured corpora.
- **SQuAD v1.1:** reading-comprehension benchmark where annotators wrote questions from a given Wikipedia paragraph; included for comparison although many questions lack context without the paragraph.

| Dataset | Train (original) | Train (used for DPR) | Dev | Test |
|---|---|---|---|---|
| Natural Questions | 79,168 | 58,880 | 8,757 | 3,610 |
| TriviaQA | 78,785 | 60,413 | 8,837 | 11,313 |
| WebQuestions | 3,417 | 2,474 | 361 | 2,032 |
| CuratedTREC | 1,353 | 1,125 | 133 | 694 |
| SQuAD | 78,713 | 70,096 | 8,886 | 10,570 |

Table 1: Number of questions in each QA dataset. The two Train columns denote the original training examples and the actual questions used for training DPR after filtering.

### Selection of positive passages
**Covers:** Section 4.2, positive-passage selection

Because only question-answer pairs are provided in TREC, WebQuestions, and TriviaQA, the highest-ranked BM25 passage containing the answer is used as the positive passage. If none of the top 100 retrieved passages has the answer, the question is discarded.

For SQuAD and Natural Questions, since the original passages were split and processed differently from the candidate pool, each gold passage is matched and replaced with the corresponding passage in the candidate pool. Questions are discarded when matching fails because of different Wikipedia versions or pre-processing.

Additional notes from the chunk:

> "We use the unfiltered TriviaQA version and discard the noisy evidence documents mined from Bing."

> "The improvement of using gold contexts over passages that contain answers is small."

## Experiments: passage retrieval
**Covers:** Section 5; retriever training, main results, and SQuAD discussion

The section evaluates DPR retrieval performance, how its output differs from traditional methods, the effects of training schemes, and run-time efficiency.

The DPR model in the main experiments is trained with the in-batch negative setting with batch size 128 and one additional BM25 negative passage per question. Question and passage encoders are trained for up to 40 epochs for large datasets (NQ, TriviaQA, SQuAD) and 100 epochs for small datasets (TREC, WQ), with learning rate 1e-5 using Adam, linear scheduling with warm-up, and dropout rate 0.1.

A single multi-dataset encoder is also trained by combining training data from all datasets excluding SQuAD. Results are reported for BM25, DPR, and BM25+DPR, where the latter uses a linear combination:

> "we obtain two initial sets of top-2000 passages based on BM25 and DPR, respectively, and rerank the union of them using BM25(_q_, _p_) + _λ_ · sim(_q_, _p_) as the ranking function."

_λ_ = 1.1, selected from development-set retrieval accuracy. BM25 uses the Lucene implementation with _b_ = 0.4 and _k₁_ = 0.9, tuned on development sets.

### Main results
**Covers:** Section 5.1; Table 2 and Figure 1

| Training | Retriever | Top-20 | | | | | Top-100 | | | | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | NQ | TriviaQA | WQ | TREC | SQuAD | NQ | TriviaQA | WQ | TREC | SQuAD |
| None | BM25 | 59.1 | 66.9 | 55.0 | 70.9 | 68.8 | 73.7 | 76.7 | 71.1 | 84.1 | 80.0 |
| Single | DPR | 78.4 | 79.4 | 73.2 | 79.8 | 63.2 | 85.4 | 85.0 | 81.4 | 89.1 | 77.2 |
| Single | BM25 + DPR | 76.6 | 79.8 | 71.0 | 85.2 | 71.5 | 83.8 | 84.5 | 80.5 | 92.7 | 81.3 |
| Multi | DPR | 79.4 | 78.8 | 75.0 | 89.1 | 51.6 | 86.0 | 84.7 | 82.9 | 93.9 | 67.6 |
| Multi | BM25 + DPR | 78.0 | 79.9 | 74.7 | 88.5 | 66.2 | 83.9 | 84.4 | 82.3 | 94.1 | 78.6 |

Table 2: Top-20 and Top-100 retrieval accuracy on test sets, measured as the percentage of top 20/100 retrieved passages that contain the answer. _Single_ and _Multi_ denote DPR trained using individual or combined training datasets (all datasets excluding SQuAD).

With the exception of SQuAD, DPR performs consistently better than BM25 on all datasets. The gap is especially large when _k_ is small, e.g. 78.4% vs. 59.1% top-20 accuracy on Natural Questions.

When training with multiple datasets, TREC — the smallest dataset — benefits greatly from more training examples. Natural Questions and WebQuestions improve modestly and TriviaQA degrades slightly. Results can be improved further in some cases by combining DPR with BM25 in both single- and multi-dataset settings.

Two reasons are conjectured for lower SQuAD performance:

1. Annotators wrote questions after seeing the passage, producing high lexical overlap and giving BM25 a clear advantage.
2. The data were collected from only 500+ Wikipedia articles, so the training-example distribution is extremely biased.

Figure 1 is referenced with the caption:

> "Figure 1: Retriever top-_k_ accuracy with different numbers of training examples used in our dense passage retriever vs BM25. The results are measured on the development set of Natural Questions. Our DPR trained using 1,000 examples already outperforms BM25."

![Retriever top-k accuracy on Natural Questions development set versus number of training examples, DPR vs BM25](images/source-p5-1.png)

The chunk ends mid-ablation (Section 5.2 heading followed by garbled axis labels "90 ... 40"), so detailed ablation numbers are not included here.
