# **Dense Passage Retrieval for Open-Domain Question Answering**

## **Dense Passage Retrieval for Open-Domain Question Answering**

**Vladimir Karpukhin** _[∗]_ **, Barlas O˘guz** _[∗]_ **, Sewon Min** _[†]_ **, Patrick Lewis,**

**Ledell Wu, Sergey Edunov, Danqi Chen** _[‡]_ **, Wen-tau Yih**
Facebook AI _†_ University of Washington _‡_ Princeton University
_{_ vladk, barlaso, plewis, ledell, edunov, scottyih _}_ @fb.com

sewon@cs.washington.edu

danqic@cs.princeton.edu

**Abstract**

Open-domain question answering relies on efficient passage retrieval to select candidate
contexts, where traditional sparse vector space
models, such as TF-IDF or BM25, are the de
facto method. In this work, we show that
retrieval can be practically implemented using _dense_ representations alone, where embeddings are learned from a small number
of questions and passages by a simple dualencoder framework. When evaluated on a
wide range of open-domain QA datasets, our
dense retriever outperforms a strong LuceneBM25 system greatly by 9%-19% absolute in
terms of top-20 passage retrieval accuracy, and
helps our end-to-end QA system establish new
state-of-the-art on multiple open-domain QA
benchmarks. [1]

**1** **Introduction**

Open-domain question answering (QA) (Voorhees,
1999) is a task that answers factoid questions using a large collection of documents. While early
QA systems are often complicated and consist of
multiple components (Ferrucci (2012); Moldovan
et al. (2003), _inter alia_ ), the advances of reading
comprehension models suggest a much simplified
two-stage framework: (1) a context _retriever_ first
selects a small subset of passages where some
of them contain the answer to the question, and
then (2) a machine _reader_ can thoroughly examine the retrieved contexts and identify the correct
answer (Chen et al., 2017). Although reducing
open-domain QA to machine reading is a very reasonable strategy, a huge performance degradation
is often observed in practice [2], indicating the needs
of improving retrieval.

_∗_ Equal contribution
1The code and trained models have been released at
[https://github.com/facebookresearch/DPR.](https://github.com/facebookresearch/DPR)

2For instance, the exact match score on SQuAD v1.1 drops
from above 80% to less than 40% (Yang et al., 2019a).

Retrieval in open-domain QA is usually implemented using TF-IDF or BM25 (Robertson and
Zaragoza, 2009), which matches keywords efficiently with an inverted index and can be seen
as representing the question and context in highdimensional, sparse vectors (with weighting). Conversely, the _dense_, latent semantic encoding is _com-_
_plementary_ to sparse representations by design. For
example, synonyms or paraphrases that consist of
completely different tokens may still be mapped to
vectors close to each other. Consider the question
_“Who is the bad guy in lord of the rings?”_, which can

be answered from the context _“Sala Baker is best_
_known for portraying the villain Sauron in the Lord_
_of the Rings trilogy.”_ A term-based system would
have difficulty retrieving such a context, while
a dense retrieval system would be able to better
match _“bad guy”_ with _“villain”_ and fetch the correct context. Dense encodings are also _learnable_
by adjusting the embedding functions, which provides additional flexibility to have a task-specific
representation. With special in-memory data structures and indexing schemes, retrieval can be done
efficiently using maximum inner product search
(MIPS) algorithms (e.g., Shrivastava and Li (2014);
Guo et al. (2016)).

However, it is generally believed that learning a good dense vector representation needs a
large number of labeled pairs of question and contexts. Dense retrieval methods have thus never
be shown to outperform TF-IDF/BM25 for opendomain QA before ORQA (Lee et al., 2019), which
proposes a sophisticated inverse cloze task (ICT)
objective, predicting the blocks that contain the
masked sentence, for additional pretraining. The
question encoder and the reader model are then finetuned using pairs of questions and answers jointly.
Although ORQA successfully demonstrates that
dense retrieval can outperform BM25, setting new
state-of-the-art results on multiple open-domain

QA datasets, it also suffers from two weaknesses.
First, ICT pretraining is computationally intensive
and it is not completely clear that regular sentences
are good surrogates of questions in the objective
function. Second, because the context encoder is
not fine-tuned using pairs of questions and answers,
the corresponding representations could be suboptimal.

In this paper, we address the question: can we
train a better dense embedding model using only
pairs of questions and passages (or answers), _with-_
_out_ additional pretraining? By leveraging the now
standard BERT pretrained model (Devlin et al.,
2019) and a dual-encoder architecture (Bromley
et al., 1994), we focus on developing the right
training scheme using a relatively small number
of question and passage pairs. Through a series
of careful ablation studies, our final solution is
surprisingly simple: the embedding is optimized
for maximizing inner products of the question and
relevant passage vectors, with an objective comparing all pairs of questions and passages in a batch.
Our _Dense Passage Retriever_ (DPR) is exceptionally strong. It not only outperforms BM25 by a
large margin (65.2% vs. 42.9% in Top-5 accuracy),
but also results in a substantial improvement on
the end-to-end QA accuracy compared to ORQA
(41.5% vs. 33.3%) in the open Natural Questions
setting (Lee et al., 2019; Kwiatkowski et al., 2019).

Our contributions are twofold. First, we demonstrate that with the proper training setup, simply fine-tuning the question and passage encoders
on existing question-passage pairs is sufficient to
greatly outperform BM25. Our empirical results
also suggest that additional pretraining may not be
needed. Second, we verify that, in the context of
open-domain question answering, a higher retrieval
precision indeed translates to a higher end-to-end
QA accuracy. By applying a modern reader model
to the top retrieved passages, we achieve comparable or better results on multiple QA datasets in the
open-retrieval setting, compared to several, much
complicated systems.

**2** **Background**

The problem of open-domain QA studied in this
paper can be described as follows. Given a factoid
question, such as “ _Who first voiced Meg on Family_
_Guy?_ ” or “ _Where was the 8th Dalai Lama born?_ ”, a
system is required to answer it using a large corpus
of diversified topics. More specifically, we assume

the extractive QA setting, in which the answer is
restricted to a span appearing in one or more passages in the corpus. Assume that our collection
contains _D_ documents, _d_ 1 _, d_ 2 _, · · ·_ _, dD_ . We first
split each of the documents into text passages of
equal lengths as the basic retrieval units [3] and get _M_
total passages in our corpus _C_ = _{p_ 1 _, p_ 2 _, . . ., pM_ _}_,
where each passage _pi_ can be viewed as a sequence
of tokens _w_ 1 [(] _[i]_ [)] _[, w]_ 2 [(] _[i]_ [)] _[,][ · · ·]_ _[, w]_ _|_ [(] _p_ _[i]_ [)] _i|_ [.] [Given a question] _[ q]_ [,]

the task is to find a span _ws_ [(] _[i]_ [)]

_s_ [(] _[i]_ [)] _[, w]_ _s_ [(] _[i]_ [)]

_s_ [(] _[i]_ +1 [)] _[,][ · · ·]_ _[, w]_ _e_ [(] _[i]_ [)]

the task is to find a span _ws_ _[, w]_ _s_ +1 _[,][ · · ·]_ _[, w]_ _e_ from

one of the passages _pi_ that can answer the question.
Notice that to cover a wide variety of domains, the
corpus size can easily range from millions of documents (e.g., Wikipedia) to billions (e.g., the Web).
As a result, any open-domain QA system needs to
include an efficient _retriever_ component that can select a small set of relevant texts, before applying the
reader to extract the answer (Chen et al., 2017). [4]

Formally speaking, a retriever _R_ : ( _q, C_ ) _→CF_
is a function that takes as input a question _q_ and a
corpus _C_ and returns a much smaller _filter_ _set_ of
texts _CF_ _⊂C_, where _|CF_ _|_ = _k_ _≪|C|_ . For a fixed
_k_, a _retriever_ can be evaluated in isolation on _top-k_
_retrieval accuracy_, which is the fraction of questions for which _CF_ contains a span that answers the
question.

**3** **Dense Passage Retriever (DPR)**

We focus our research in this work on improv
ing the _retrieval_ component in open-domain QA.
Given a collection of _M_ text passages, the goal of
our dense passage retriever (DPR) is to index all
the passages in a low-dimensional and continuous
space, such that it can retrieve efficiently the top
_k_ passages relevant to the input question for the
reader at run-time. Note that _M_ can be very large
(e.g., 21 million passages in our experiments, described in Section 4.1) and _k_ is usually small, such
as 20–100.

**3.1** **Overview**

Our dense passage retriever (DPR) uses a dense
encoder _EP_ ( _·_ ) which maps any text passage to a _d_ dimensional real-valued vectors and builds an index
for all the _M_ passages that we will use for retrieval.

3The ideal size and boundary of a text passage are functions of both the retriever and reader. We also experimented
with natural paragraphs in our preliminary trials and found that
using fixed-length passages performs better in both retrieval
and final QA accuracy, as observed by Wang et al. (2019).

4Exceptions include (Seo et al., 2019) and (Roberts et al.,
2020), which _retrieves_ and _generates_ the answers, respectively.

At run-time, DPR applies a different encoder _EQ_ ( _·_ )
that maps the input question to a _d_ -dimensional
vector, and retrieves _k_ passages of which vectors
are the closest to the question vector. We define
the similarity between the question and the passage
using the dot product of their vectors:

sim( _q, p_ ) = _EQ_ ( _q_ ) [⊺] _EP_ ( _p_ ) _._ (1)

Although more expressive model forms for measuring the similarity between a question and a passage
do exist, such as networks consisting of multiple
layers of cross attentions, the similarity function
needs to be decomposable so that the representations of the collection of passages can be precomputed. Most decomposable similarity functions
are some transformations of Euclidean distance
(L2). For instance, cosine is equivalent to inner
product for unit vectors and the Mahalanobis distance is equivalent to L2 distance in a transformed
space. Inner product search has been widely used
and studied, as well as its connection to cosine
similarity and L2 distance (Mussmann and Ermon,
2016; Ram and Gray, 2012). As our ablation study
finds other similarity functions perform comparably (Section 5.2; Appendix B), we thus choose
the simpler inner product function and improve the
dense passage retriever by learning better encoders.

**Encoders** Although in principle the question and
passage encoders can be implemented by any neural networks, in this work we use two independent
BERT (Devlin et al., 2019) networks (base, uncased) and take the representation at the [CLS]
token as the output, so _d_ = 768.

**Inference** During inference time, we apply the
passage encoder _EP_ to all the passages and index
them using FAISS (Johnson et al., 2017) offline.
FAISS is an extremely efficient, open-source library for similarity search and clustering of dense
vectors, which can easily be applied to billions of
vectors. Given a question _q_ at run-time, we derive
its embedding _vq_ = _EQ_ ( _q_ ) and retrieve the top _k_
passages with embeddings closest to _vq_ .

**3.2** **Training**

Training the encoders so that the dot-product similarity (Eq. (1)) becomes a good ranking function
for retrieval is essentially a _metric learning_ problem (Kulis, 2013). The goal is to create a vector
space such that relevant pairs of questions and passages will have smaller distance (i.e., higher simi
