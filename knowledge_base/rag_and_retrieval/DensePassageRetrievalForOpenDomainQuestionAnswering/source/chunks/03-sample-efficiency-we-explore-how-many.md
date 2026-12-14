# **Sample efficiency** We explore how many

**Sample efficiency** We explore how many training examples are needed to achieve good passage
retrieval performance. Figure 1 illustrates the top- _k_
retrieval accuracy with respect to different numbers of training examples, measured on the development set of Natural Questions. As is shown, a
dense passage retriever trained using only 1,000 examples already outperforms BM25. This suggests
that with a general pretrained language model, it is
possible to train a high-quality dense retriever with
a small number of question–passage pairs. Adding
more training examples (from 1k to 59k) further
improves the retrieval accuracy consistently.

**In-batch** **negative** **training** We test different
training schemes on the development set of Natural
Questions and summarize the results in Table 3.
The top block is the standard 1-of- _N_ training setting, where each question in the batch is paired
with a positive passage and its own set of _n_ negative passages (Eq. (2)). We find that the choice
of negatives - random, BM25 or gold passages
(positive passages from other questions) — does
not impact the top- _k_ accuracy much in this setting
when _k_ _≥_ 20.

The middle bock is the in-batch negative training
(Section 3.2) setting. We find that using a similar
configuration (7 gold negative passages), in-batch
negative training improves the results substantially.
The key difference between the two is whether the
gold negative passages come from the same batch
or from the whole training set. Effectively, in-batch
negative training is an easy and memory-efficient
way to reuse the negative examples already in the
batch rather than creating new ones. It produces
more pairs and thus increases the number of training examples, which might contribute to the good
model performance. As a result, accuracy consistently improves as the batch size grows.

Finally, we explore in-batch negative training
with additional “hard” negative passages that have
high BM25 scores given the question, but do not
contain the answer string (the bottom block). These
additional passages are used as negative passages
for all questions in the same batch. We find that
adding a single BM25 negative passage improves
the result substantially while adding two does not
help further.

**Impact** **of** **gold** **passages** We use passages that
match the gold contexts in the original datasets
(when available) as positive examples (Section 4.2).

**Type** **#N** **IB** **Top-5** **Top-20** **Top-100**

Random 7 47.0 64.3 77.8
BM25 7 50.0 63.3 74.8
Gold 7 42.6 63.1 78.3

Gold 7 51.1 69.1 80.8
Gold 31 52.1 70.8 82.1
Gold 127 55.8 73.0 83.1

G.+BM25 [(1)] 31+32 65.0 77.3 84.4
G.+BM25 [(2)] 31+64 64.5 76.4 84.0
G.+BM25 [(1)] 127+128 **65.8** **78.0** **84.9**

Table 3: Comparison of different training schemes,
measured as top- _k_ retrieval accuracy on Natural Questions (development set). #N: number of negative
examples, IB: in-batch training. G.+BM25 [(1)] and
G.+BM25 [(2)] denote in-batch training with 1 or 2 additional BM25 negatives, which serve as negative passages for all questions in the batch.

Our experiments on Natural Questions show that
switching to distantly-supervised passages (using
the highest-ranked BM25 passage that contains the
answer), has only a small impact: 1 point lower
top- _k_ accuracy for retrieval. Appendix A contains
more details.

**Similarity and loss** Besides dot product, cosine
and Euclidean L2 distance are also commonly used
as decomposable similarity functions. We test these
alternatives and find that L2 performs comparable to dot product, and both of them are superior
to cosine. Similarly, in addition to negative loglikelihood, a popular option for ranking is triplet
loss, which compares a positive passage and a negative one directly with respect to a question (Burges
et al., 2005). Our experiments show that using
triplet loss does not affect the results much. More
details can be found in Appendix B.

**Cross-dataset** **generalization** One interesting
question regarding DPR’s discriminative training
is how much performance degradation it may suffer from a non-iid setting. In other words, can
it still generalize well when directly applied to
a different dataset without additional fine-tuning?
To test the cross-dataset generalization, we train
DPR on Natural Questions only and test it directly
on the smaller WebQuestions and CuratedTREC
datasets. We find that DPR generalizes well, with
3-5 points loss from the best performing fine-tuned
model in top-20 retrieval accuracy (69.9/86.3 vs.
75.0/89.1 for WebQuestions and TREC, respectively), while still greatly outperforming the BM25
baseline (55.0/70.9).

**5.3** **Qualitative Analysis**

Although DPR performs better than BM25 in general, passages retrieved by these two methods differ qualitatively. Term-matching methods like
BM25 are sensitive to highly selective keywords
and phrases, while DPR captures lexical variations
or semantic relationships better. See Appendix C
for examples and more discussion.

**5.4** **Run-time Efficiency**

The main reason that we require a retrieval component for open-domain QA is to reduce the number
of candidate passages that the reader needs to consider, which is crucial for answering user’s questions in real-time. We profiled the passage retrieval
speed on a server with Intel Xeon CPU E5-2698 v4
@ 2.20GHz and 512GB memory. With the help of

FAISS in-memory index for real-valued vectors [10],
DPR can be made incredibly efficient, processing
995.0 questions per second, returning top 100 passages per question. In contrast, BM25/Lucene (implemented in Java, using file index) processes 23.7
questions per second per CPU thread.

On the other hand, the time required for building
an index for dense vectors is much longer. Computing dense embeddings on 21-million passages
is resource intensive, but can be easily parallelized,
taking roughly 8.8 hours on 8 GPUs. However,
building the FAISS index on 21-million vectors
on a single server takes 8.5 hours. In comparison,
building an inverted index using Lucene is much
cheaper and takes only about 30 minutes in total.

**6** **Experiments:** **Question Answering**

In this section, we experiment with how different
passage retrievers affect the final QA accuracy.

**6.1** **End-to-end QA System**

We implement an end-to-end question answering

system in which we can plug different retriever
systems directly. Besides the retriever, our QA system consists of a neural _reader_ that outputs the
answer to the question. Given the top _k_ retrieved
passages (up to 100 in our experiments), the reader
assigns a passage selection score to each passage.
In addition, it extracts an answer span from each
passage and assigns a span score. The best span
from the passage with the highest passage selection

10FAISS configuration: we used HNSW index type on CPU,
neighbors to store per node = 512, construction time search
depth = 200, search depth = 128.

from the _i_ -th passage as _P_ start _,i_ ( _s_ ) _× P_ end _,i_ ( _t_ ), and
a passage selection score of the _i_ -th passage as
_P_ selected( _i_ ).

During training, we sample one positive and
_m_ ˜ _−_ 1 negative passages from the top 100 passages
returned by the retrieval system (BM25 or DPR)
for each question. _m_ ˜ is a hyper-parameter and we
use _m_ ˜ = 24 in all the experiments. The training objective is to maximize the marginal log-likelihood
of all the correct answer spans in the positive passage (the answer string may appear multiple times
in one passage), combined with the log-likelihood
of the positive passage being selected. We use the
batch size of 16 for large (NQ, TriviaQA, SQuAD)
and 4 for small (TREC, WQ) datasets, and tune _k_
on the development set. For experiments on small
datasets under the _Multi_ setting, in which using
other datasets is allowed, we fine-tune the reader
trained on Natural Questions to the target dataset.
All experiments were done on eight 32GB GPUs.

**6.2** **Results**

Table 4 summarizes our final end-to-end QA results, measured by _exact match_ with the reference
answer after minor normalization as in (Chen et al.,
2017; Lee et al., 2019). From the table, we can

score is chosen as the final answer. The passage
selection model serves as a reranker through crossattention between the question and the passage. Although cross-attention is not feasible for retrieving
relevant passages in a large corpus due to its nondecomposable nature, it has more capacity than the
dual-encoder model sim( _q, p_ ) as in Eq. (1). Applying it to selecting the passage from a small number
of retrieved candidates has been shown to work
well (Wang et al., 2019, 2018; Lin et al., 2018).

Specifically, let **P** _i_ _∈_ R _[L][×][h]_ (1 _≤_ _i_ _≤_ _k_ ) be
a BERT (base, uncased in our experiments) representation for the _i_ -th passage, where _L_ is the
maximum length of the passage and _h_ the hidden
dimension. The probabilities of a token being the
starting/ending positions of an answer span and a
passage being selected are defined as:

_P_ start _,i_ ( _s_ ) = softmax� **P** _i_ **w** start

(3)
_s_ _[,]_

(4)
_t_ _[,]_

_P_ end _,i_ ( _t_ ) = softmax

_P_ selected( _i_ ) = softmax

- **P** _i_ **w** end

- **ˆP** ⊺ **w** selected�

[(5)]
_i_ _[,]_

where **P** **[ˆ]** = [ **P** [[CLS]] 1 _, . . .,_ **P** [[CLS]] _k_ ] _∈_ R _[h][×][k]_ and

**w** start _,_ **w** end _,_ **w** selected _∈_ R _[h]_ are learnable vectors.
We compute a span score of the _s_ -th to _t_ -th words

where **P** **[ˆ]** = [ **P** [[CLS]]

[[CLS]] 1 _, . . .,_ **P** [[CLS]] _k_

**Training** **Model** **NQ** **TriviaQA** **WQ** **TREC** **SQuAD**

Single BM25+BERT (Lee et al., 2019) 26.5 47.1 17.7 21.3 33.2
Single ORQA (Lee et al., 2019) 33.3 45.0 36.4 30.1 20.2
Single HardEM (Min et al., 2019a) 28.1 50.9 - - Single GraphRetriever (Min et al., 2019b) 34.5 56.0 36.4 - Single PathRetriever (Asai et al., 2020) 32.6 - - - **56.5**
Single REALMWiki (Guu et al., 2020) 39.2 - 40.2 46.8 Single REALMNews (Guu et al., 2020) 40.4 - 40.7 42.9 

Single

BM25 32.6 52.4 29.9 24.9 38.1
DPR **41.5** 56.8 34.6 25.9 29.8
BM25+DPR 39.0 57.0 35.2 28.0 36.7

DPR **41.5** 56.8 **42.4** 49.4 24.1
Multi
BM25+DPR 38.8 **57.9** 41.1 **50.6** 35.8

Table 4: End-to-end QA (Exact Match) Accuracy. The first block of results are copied from their cited papers.
REALMWiki and REALMNews are the same model but pretrained on Wikipedia and CC-News, respectively. _Single_
and _Multi_ denote that our Dense Passage Retriever (DPR) is trained using individual or combined training datasets
(all except SQuAD). For WQ and TREC in the _Multi_ setting, we fine-tune the reader trained on NQ.
