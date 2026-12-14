# Dense Passage Retrieval for Open-Domain Question Answering
Source: https://arxiv.org/abs/2004.04906
Kind: pdf
Fetched: 2026-12-14T11:57:13.960350+00:00
Tool: pdfparse
Topic: rag_and_retrieval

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


**Positive** **and** **negative** **passages** For retrieval
problems, it is often the case that positive examples
are available explicitly, while negative examples
need to be selected from an extremely large pool.
For instance, passages relevant to a question may
be given in a QA dataset, or can be found using the
answer. All other passages in the collection, while
not specified explicitly, can be viewed as irrelevant
by default. In practice, how to select negative examples is often overlooked but could be decisive
for learning a high-quality encoder. We consider
three different types of negatives: (1) Random: any
random passage from the corpus; (2) BM25: top
passages returned by BM25 which don’t contain
the answer but match most question tokens; (3)
Gold: positive passages paired with other questions
which appear in the training set. We will discuss the
impact of different types of negative passages and
training schemes in Section 5.2. Our best model
uses gold passages from the same mini-batch and
one BM25 negative passage. In particular, re-using
gold passages from the same batch as negatives
can make the computation efficient while achieving great performance. We discuss this approach
below.


**In-batch** **negatives** Assume that we have _B_
questions in a mini-batch and each one is associated with a relevant passage. Let **Q** and **P** be the
( _B_ _×d_ ) matrix of question and passage embeddings

in a batch of size _B_ . **S** = **QP** _[T]_ is a ( _B × B_ ) matrix of similarity scores, where each row of which
corresponds to a question, paired with _B_ passages.
In this way, we reuse computation and effectively
train on _B_ [2] ( _qi_, _pj_ ) question/passage pairs in each
batch. Any ( _qi_, _pj_ ) pair is a positive example when
_i_ = _j_, and negative otherwise. This creates _B_ training instances in each batch, where there are _B −_ 1



larity) than the irrelevant ones, by learning a better
embedding function.

Let _D_ = _{⟨qi, p_ [+] _i_ _[, p]_ _i,_ _[−]_ 1 _[,][ · · ·]_ _[, p][−]_ _i,n_ _[⟩}]_ _i_ _[m]_ =1 [be] [the]

training data that consists of _m_ instances. Each
instance contains one question _qi_ and one relevant
(positive) passage _p_ [+] _i_ [, along with] _[ n]_ [ irrelevant (neg-]

ative) passages _p_ _[−]_ _i,j_ [.] [We optimize the loss function]

as the negative log likelihood of the positive passage:




[+] _i_ _[, p]_ _i,_ _[−]_



Let _D_ = _{⟨qi, p_ [+]




_[−]_ _i,_ 1 _[,][ · · ·]_ _[, p][−]_




_[−]_ _i,n_ _[⟩}]_ _i_ _[m]_




[+] _i_ _[, p]_ _i,_ _[−]_ 1



_L_ ( _qi, p_ [+]




_[−]_ _i,_ 1 _[,][ · · ·]_ _[, p][−]_



_i,n_ [)] (2)



_e_ [sim(] _[q][i][,p]_ _i_ [+]
= _−_ log



_i_ [)]




_[−]_ _i,j_ [)] _[.]_



_e_ [sim(] _[q][i][,p]_ _i_ [+]




_[n]_

_j_ =1 _[e]_ [sim(] _[q][i][,p][−]_




[+] _i_ [)] + [�] _j_ _[n]_

negative passages for each question.

The trick of in-batch negatives has been used in
the full batch setting (Yih et al., 2011) and more
recently for mini-batch (Henderson et al., 2017;
Gillick et al., 2019). It has been shown to be an
effective strategy for learning a dual-encoder model
that boosts the number of training examples.


**4** **Experimental Setup**


In this section, we describe the data we used for
experiments and the basic setup.


**4.1** **Wikipedia Data Pre-processing**


Following (Lee et al., 2019), we use the English
Wikipedia dump from Dec. 20, 2018 as the source

documents for answering questions. We first apply
the pre-processing code released in DrQA (Chen
et al., 2017) to extract the clean, text-portion of
articles from the Wikipedia dump. This step removes semi-structured data, such as tables, infoboxes, lists, as well as the disambiguation pages.
We then split each article into multiple, disjoint text

blocks of 100 words as _passages_, serving as our
basic retrieval units, following (Wang et al., 2019),
which results in 21,015,324 passages in the end. [5]

Each passage is also prepended with the title of the
Wikipedia article where the passage is from, along
with an [SEP] token.


**4.2** **Question Answering Datasets**


We use the same five QA datasets and train
ing/dev/testing splitting method as in previous
work (Lee et al., 2019). Below we briefly describe
each dataset and refer readers to their paper for the
details of data preparation.
**Natural** **Questions** **(NQ)** (Kwiatkowski et al.,
2019) was designed for end-to-end question answering. The questions were mined from real
Google search queries and the answers were spans
in Wikipedia articles identified by annotators.
**TriviaQA** (Joshi et al., 2017) contains a set of trivia
questions with answers that were originally scraped
from the Web.
**WebQuestions (WQ)** (Berant et al., 2013) consists

of questions selected using Google Suggest API,
where the answers are entities in Freebase.
**CuratedTREC** **(TREC)** (Baudisˇ and Sediv [ˇ] y`,
2015) sources questions from TREC QA tracks


5However, Wang et al. (2019) also propose splitting documents into overlapping passages, which we do not find advantageous compared to the non-overlapping version.



**Dataset** **Train** **Dev** **Test**


Natural Questions 79,168 58,880 8,757 3,610
TriviaQA 78,785 60,413 8,837 11,313
WebQuestions 3,417 2,474 361 2,032
CuratedTREC 1,353 1,125 133 694
SQuAD 78,713 70,096 8,886 10,570


Table 1: Number of questions in each QA dataset. The
two columns of **Train** denote the original training examples in the dataset and the actual questions used for
training DPR after filtering. See text for more details.


as well as various Web sources and is intended for
open-domain QA from unstructured corpora.
**SQuAD** **v1.1** (Rajpurkar et al., 2016) is a popular benchmark dataset for reading comprehension.
Annotators were presented with a Wikipedia paragraph, and asked to write questions that could be
answered from the given text. Although SQuAD
has been used previously for open-domain QA research, it is not ideal because many questions lack
context in absence of the provided paragraph. We
still include it in our experiments for providing
a fair comparison to previous work and we will
discuss more in Section 5.1.


**Selection** **of** **positive** **passages** Because only
pairs of questions and answers are provided in
TREC, WebQuestions and TriviaQA [6], we use the
highest-ranked passage from BM25 that contains
the answer as the positive passage. If none of the
top 100 retrieved passages has the answer, the question will be discarded. For SQuAD and Natural
Questions, since the original passages have been
split and processed differently than our pool of
candidate passages, we match and replace each
gold passage with the corresponding passage in the
candidate pool. [7] We discard the questions when
the matching is failed due to different Wikipedia
versions or pre-processing. Table 1 shows the number of questions in training/dev/test sets for all the
datasets and the actual questions used for training
the retriever.


**5** **Experiments:** **Passage Retrieval**


In this section, we evaluate the retrieval performance of our Dense Passage Retriever (DPR),
along with analysis on how its output differs from


6We use the unfiltered TriviaQA version and discard the
noisy evidence documents mined from Bing.

7The improvement of using gold contexts over passages
that contain answers is small. See Section 5.2 and Appendix A.

**Training** **Retriever** **Top-20** **Top-100**
NQ TriviaQA WQ TREC SQuAD NQ TriviaQA WQ TREC SQuAD


None BM25 59.1 66.9 55.0 70.9 68.8 73.7 76.7 71.1 84.1 80.0


DPR 78.4 79.4 73.2 79.8 63.2 85.4 **85.0** 81.4 89.1 77.2
Single
BM25 + DPR 76.6 79.8 71.0 85.2 **71.5** 83.8 84.5 80.5 92.7 **81.3**


DPR **79.4** 78.8 **75.0** **89.1** 51.6 **86.0** 84.7 **82.9** 93.9 67.6
Multi
BM25 + DPR 78.0 **79.9** 74.7 88.5 66.2 83.9 84.4 82.3 **94.1** 78.6


Table 2: Top-20 & Top-100 retrieval accuracy on test sets, measured as the percentage of top 20/100 retrieved
passages that contain the answer. _Single_ and _Multi_ denote that our Dense Passage Retriever (DPR) was trained
using individial or combined training datasets (all the datasets excluding SQuAD). See text for more details.



![](../images/source-p5-1.png)

k: # of retrieved passages



traditional retrieval methods, the effects of different
training schemes and the run-time efficiency.

The DPR model used in our main experiments
is trained using the in-batch negative setting (Section 3.2) with a batch size of 128 and one additional
BM25 negative passage per question. We trained
the question and passage encoders for up to 40
epochs for large datasets (NQ, TriviaQA, SQuAD)
and 100 epochs for small datasets (TREC, WQ),
with a learning rate of 10 _[−]_ [5] using Adam, linear
scheduling with warm-up and dropout rate 0 _._ 1.

While it is good to have the flexibility to adapt
the retriever to each dataset, it would also be desirable to obtain a single retriever that works well
across the board. To this end, we train a _multi_ dataset encoder by combining training data from
all datasets excluding SQuAD. [8] In addition to DPR,
we also present the results of BM25, the traditional
retrieval method [9] and BM25+DPR, using a linear
combination of their scores as the new ranking
function. Specifically, we obtain two initial sets
of top-2000 passages based on BM25 and DPR,
respectively, and rerank the union of them using
BM25( _q_, _p_ ) + _λ ·_ sim( _q, p_ ) as the ranking function.
We used _λ_ = 1 _._ 1 based on the retrieval accuracy in

the development set.


**5.1** **Main Results**


Table 2 compares different passage retrieval systems on five QA datasets, using the top- _k_ accuracy
( _k_ _∈{_ 20 _,_ 100 _}_ ). With the exception of SQuAD,
DPR performs consistently better than BM25 on
all datasets. The gap is especially large when _k_ is
small (e.g., 78.4% vs. 59.1% for top-20 accuracy
on Natural Questions). When training with mul

8SQuAD is limited to a small set of Wikipedia documents
and thus introduces unwanted bias. We will discuss this issue
more in Section 5.1.

[9Lucene implementation.](https://lucene.apache.org/) BM25 parameters _b_ = 0 _._ 4 (document length normalization) and _k_ 1 = 0 _._ 9 (term frequency
scaling) are tuned using development sets.



Figure 1: Retriever top- _k_ accuracy with different numbers of training examples used in our dense passage retriever vs BM25. The results are measured on the development set of Natural Questions. Our DPR trained
using 1,000 examples already outperforms BM25.


tiple datasets, TREC, the smallest dataset of the
five, benefits greatly from more training examples.
In contrast, Natural Questions and WebQuestions
improve modestly and TriviaQA degrades slightly.
Results can be improved further in some cases by
combining DPR with BM25 in both single- and
multi-dataset settings.


We conjecture that the lower performance on
SQuAD is due to two reasons. First, the annotators wrote questions after seeing the passage. As
a result, there is a high lexical overlap between
passages and questions, which gives BM25 a clear
advantage. Second, the data was collected from
only 500+ Wikipedia articles and thus the distribution of training examples is extremely biased, as
argued previously by Lee et al. (2019).


**5.2** **Ablation Study on Model Training**


To understand further how different model training
options affect the results, we conduct several additional experiments and discuss our findings below.



90


80


70


60


50


40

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



see that higher retriever accuracy typically leads to
better final QA results: in all cases except SQuAD,
answers extracted from the passages retrieved by
DPR are more likely to be correct, compared to
those from BM25. For large datasets like NQ and
TriviaQA, models trained using multiple datasets
(Multi) perform comparably to those trained using
the individual training set (Single). Conversely,
on smaller datasets like WQ and TREC, the multidataset setting has a clear advantage. Overall, our
DPR-based models outperform the previous stateof-the-art results on four out of the five datasets,
with 1% to 12% absolute differences in exact match
accuracy. It is interesting to contrast our results to
those of ORQA (Lee et al., 2019) and also the
concurrently developed approach, REALM (Guu
et al., 2020). While both methods include additional pretraining tasks and employ an expensive
end-to-end training regime, DPR manages to outperform them on both NQ and TriviaQA, simply
by focusing on learning a strong passage retrieval
model using pairs of questions and answers. The
additional pretraining tasks are likely more useful
only when the target training sets are small. Although the results of DPR on WQ and TREC in the
single-dataset setting are less competitive, adding
more question–answer pairs helps boost the performance, achieving the new state of the art.


To compare our pipeline training approach with
joint learning, we run an ablation on Natural Questions where the retriever and reader are jointly



trained, following Lee et al. (2019). This approach
obtains a score of 39.8 EM, which suggests that our
strategy of training a strong retriever and reader in
isolation can leverage effectively available supervision, while outperforming a comparable joint training approach with a simpler design (Appendix D).

One thing worth noticing is that our reader does
consider more passages compared to ORQA, although it is not completely clear how much more
time it takes for inference. While DPR processes
up to 100 passages for each question, the reader
is able to fit all of them into one batch on a single 32GB GPU, thus the latency remains almost
identical to the single passage case (around 20ms).
The exact impact on throughput is harder to measure: ORQA uses 2-3x longer passages compared
to DPR (288 word pieces compared to our 100
tokens) and the computational complexity is superlinear in passage length. We also note that we
found _k_ = 50 to be optimal for NQ, and _k_ = 10
leads to only marginal loss in exact match accuracy (40.8 vs. 41.5 EM on NQ), which should be
roughly comparable to ORQA’s 5-passage setup.


**7** **Related Work**


Passage retrieval has been an important component for open-domain QA (Voorhees, 1999). It
not only effectively reduces the search space for
answer extraction, but also identifies the support
context for users to verify the answer. Strong sparse
vector space models like TF-IDF or BM25 have

been used as the standard method applied broadly
to various QA tasks (e.g., Chen et al., 2017; Yang
et al., 2019a,b; Nie et al., 2019; Min et al., 2019a;
Wolfson et al., 2020). Augmenting text-based re
trieval with external structured information, such
as knowledge graph and Wikipedia hyperlinks, has
also been explored recently (Min et al., 2019b; Asai
et al., 2020).


The use of dense vector representations for retrieval has a long history since Latent Semantic
Analysis (Deerwester et al., 1990). Using labeled
pairs of queries and documents, discriminatively
trained dense encoders have become popular recently (Yih et al., 2011; Huang et al., 2013; Gillick
et al., 2019), with applications to cross-lingual
document retrieval, ad relevance prediction, Web
search and entity retrieval. Such approaches complement the sparse vector methods as they can potentially give high similarity scores to semantically
relevant text pairs, even without exact token matching. The dense representation alone, however, is
typically inferior to the sparse one. While not the
focus of this work, dense representations from pretrained models, along with cross-attention mechanisms, have also been shown effective in passage
or dialogue re-ranking tasks (Nogueira and Cho,
2019; Humeau et al., 2020). Finally, a concurrent
work (Khattab and Zaharia, 2020) demonstrates
the feasibility of full dense retrieval in IR tasks.
Instead of employing the dual-encoder framework,
they introduced a late-interaction operator on top
of the BERT encoders.


Dense retrieval for open-domain QA has been
explored by Das et al. (2019), who propose to retrieve relevant passages iteratively using reformulated question vectors. As an alternative approach
that skips passage retrieval, Seo et al. (2019) propose to encode candidate answer phrases as vectors
and directly retrieve the answers to the input questions efficiently. Using additional pretraining with
the objective that matches surrogates of questions
and relevant passages, Lee et al. (2019) jointly train
the question encoder and reader. Their approach
outperforms the BM25 plus reader paradigm on
multiple open-domain QA datasets in QA accuracy,
and is further extended by REALM (Guu et al.,
2020), which includes tuning the passage encoder
asynchronously by re-indexing the passages during training. The pretraining objective has also
recently been improved by Xiong et al. (2020b).
In contrast, our model provides a simple and yet



effective solution that shows stronger empirical performance, without relying on additional pretraining
or complex joint training schemes.

DPR has also been used as an important module in very recent work. For instance, extending
the idea of leveraging hard negatives, Xiong et al.
(2020a) use the retrieval model trained in the previous iteration to discover new negatives and construct a different set of examples in each training
iteration. Starting from our trained DPR model,
they show that the retrieval performance can be
further improved. Recent work (Izacard and Grave,
2020; Lewis et al., 2020b) have also shown that
DPR can be combined with generation models
such as BART (Lewis et al., 2020a) and T5 (Raffel et al., 2019), achieving good performance on
open-domain QA and other knowledge-intensive
tasks.


**8** **Conclusion**


In this work, we demonstrated that dense retrieval
can outperform and potentially replace the traditional sparse retrieval component in open-domain
question answering. While a simple dual-encoder
approach can be made to work surprisingly well,
we showed that there are some critical ingredients
to training a dense retriever successfully. Moreover,
our empirical analysis and ablation studies indicate
that more complex model frameworks or similarity
functions do not necessarily provide additional values. As a result of improved retrieval performance,
we obtained new state-of-the-art results on multiple
open-domain question answering benchmarks.


**Acknowledgments**


We thank the anonymous reviewers for their helpful

comments and suggestions.


**References**


Akari Asai, Kazuma Hashimoto, Hannaneh Hajishirzi,

Richard Socher, and Caiming Xiong. 2020. Learning to retrieve reasoning paths over Wikipedia graph
for question answering. In _International Conference_
_on Learning Representations (ICLR)_ .


Petr Baudiˇs and Jan Sediv`y. [ˇ] 2015. Modeling of the
question answering task in the yodaqa system. In _In-_
_ternational Conference of the Cross-Language Eval-_
_uation_ _Forum_ _for_ _European_ _Languages_, pages 222–
228. Springer.


Jonathan Berant, Andrew Chou, Roy Frostig, and Percy

Liang. 2013. Semantic parsing on Freebase from

question-answer pairs. In _Empirical Methods in Nat-_
_ural Language Processing (EMNLP)_ .


Jane Bromley, Isabelle Guyon, Yann LeCun, Eduard

S¨ackinger, and Roopak Shah. 1994. Signature verification using a “Siamese” time delay neural network.
In _NIPS_, pages 737–744.


Chris Burges, Tal Shaked, Erin Renshaw, Ari Lazier,

Matt Deeds, Nicole Hamilton, and Greg Hullender.
2005. Learning to rank using gradient descent. In
_Proceedings of the 22nd international conference on_
_Machine learning_, pages 89–96.


Danqi Chen, Adam Fisch, Jason Weston, and Antoine

Bordes. 2017. Reading Wikipedia to answer opendomain questions. In _Association_ _for_ _Computa-_
_tional Linguistics (ACL)_, pages 1870–1879.


Rajarshi Das, Shehzaad Dhuliawala, Manzil Zaheer,

and Andrew McCallum. 2019. Multi-step retrieverreader interaction for scalable open-domain question
answering. In _International_ _Conference_ _on_ _Learn-_
_ing Representations (ICLR)_ .


Scott Deerwester, Susan T Dumais, George W Fur
nas, Thomas K Landauer, and Richard Harshman.
1990. Indexing by latent semantic analysis. _Jour-_
_nal of the American society for information science_,
41(6):391–407.


Jacob Devlin, Ming-Wei Chang, Kenton Lee, and

Kristina Toutanova. 2019. BERT: Pre-training of
deep bidirectional transformers for language understanding. In _North_ _American_ _Association_ _for_ _Com-_
_putational Linguistics (NAACL)_ .


David A Ferrucci. 2012. Introduction to “This is Wat
son”. _IBM_ _Journal_ _of_ _Research_ _and_ _Development_,
56(3.4):1–1.


Daniel Gillick, Sayali Kulkarni, Larry Lansing,
Alessandro Presta, Jason Baldridge, Eugene Ie, and
Diego Garcia-Olano. 2019. Learning dense representations for entity retrieval. In _Computational Nat-_
_ural Language Learning (CoNLL)_ .


Ruiqi Guo, Sanjiv Kumar, Krzysztof Choromanski, and

David Simcha. 2016. Quantization based fast inner
product search. In _Artificial Intelligence and Statis-_
_tics_, pages 482–490.


Kelvin Guu, Kenton Lee, Zora Tung, Panupong Pa
supat, and Ming-Wei Chang. 2020. REALM:
Retrieval-augmented language model pre-training.
_ArXiv_, abs/2002.08909.


Matthew Henderson, Rami Al-Rfou, Brian Strope, Yun
hsuan Sung, L´aszl´o Luk´acs, Ruiqi Guo, Sanjiv Kumar, Balint Miklos, and Ray Kurzweil. 2017. Efficient natural language response suggestion for smart
reply. _ArXiv_, abs/1705.00652.


Po-Sen Huang, Xiaodong He, Jianfeng Gao, Li Deng,

Alex Acero, and Larry Heck. 2013. Learning deep
structured semantic models for Web search using



clickthrough data. In _ACM_ _International_ _Confer-_
_ence_ _on_ _Information_ _and_ _Knowledge_ _Management_
_(CIKM)_, pages 2333–2338.


Samuel Humeau, Kurt Shuster, Marie-Anne Lachaux,

and Jason Weston. 2020. Poly-encoders: Architectures and pre-training strategies for fast and accurate
multi-sentence scoring. In _International Conference_
_on Learning Representations (ICLR)_ .


Gautier Izacard and Edouard Grave. 2020. Leveraging

passage retrieval with generative models for open domain question answering. _ArXiv_, abs/2007.01282.


Jeff Johnson, Matthijs Douze, and Herv´e J´egou. 2017.

Billion-scale similarity search with GPUs. _ArXiv_,
abs/1702.08734.


Mandar Joshi, Eunsol Choi, Daniel Weld, and Luke

Zettlemoyer. 2017. TriviaQA: A large scale distantly supervised challenge dataset for reading comprehension. In _Association_ _for_ _Computational_ _Lin-_
_guistics (ACL)_, pages 1601–1611.


Omar Khattab and Matei Zaharia. 2020. ColBERT:
Efficient and effective passage search via contextualized late interaction over BERT. In _ACM_ _SIGIR_
_Conference_ _on_ _Research_ _and_ _Development_ _in_ _Infor-_
_mation Retrieval (SIGIR)_, pages 39–48.


Brian Kulis. 2013. Metric learning: A survey. _Foun-_

_dations and Trends in Machine Learning_, 5(4):287–
364.


Tom Kwiatkowski, Jennimaria Palomaki, Olivia Red
field, Michael Collins, Ankur Parikh, Chris Alberti,
Danielle Epstein, Illia Polosukhin, Matthew Kelcey,
Jacob Devlin, Kenton Lee, Kristina N. Toutanova,
Llion Jones, Ming-Wei Chang, Andrew Dai, Jakob
Uszkoreit, Quoc Le, and Slav Petrov. 2019. Natural questions: a benchmark for question answering
research. _Transactions of the Association of Compu-_
_tational Linguistics (TACL)_ .


Kenton Lee, Ming-Wei Chang, and Kristina Toutanova.

2019. Latent retrieval for weakly supervised open
domain question answering. In _Association for Com-_
_putational Linguistics (ACL)_, pages 6086–6096.


Mike Lewis, Yinhan Liu, Naman Goyal, Marjan Ghazvininejad, Abdelrahman Mohamed, Omer
Levy, Veselin Stoyanov, and Luke Zettlemoyer.
2020a. BART: Denoising sequence-to-sequence pretraining for natural language generation, translation,
and comprehension. In _Association_ _for_ _Computa-_
_tional Linguistics (ACL)_, pages 7871–7880.


Patrick Lewis, Ethan Perez, Aleksandara Piktus,
Fabio Petroni, Vladimir Karpukhin, Naman Goyal,
Heinrich K¨uttler, Mike Lewis, Wen-tau Yih,
Tim Rockt¨aschel, Sebastian Riedel, and Douwe
Kiela. 2020b. Retrieval-augmented generation for
knowledge-intensive NLP tasks. In _Advances_ _in_
_Neural Information Processing Systems (NeurIPS)_ .

Yankai Lin, Haozhe Ji, Zhiyuan Liu, and Maosong Sun.

2018. Denoising distantly supervised open-domain
question answering. In _Association_ _for_ _Computa-_
_tional Linguistics (ACL)_, pages 1736–1745.


Sewon Min, Danqi Chen, Hannaneh Hajishirzi, and

Luke Zettlemoyer. 2019a. A discrete hard EM approach for weakly supervised question answering.
In _Empirical Methods in Natural Language Process-_
_ing (EMNLP)_ .


Sewon Min, Danqi Chen, Luke Zettlemoyer, and Han
naneh Hajishirzi. 2019b. Knowledge guided text retrieval and reading for open domain question answering. _ArXiv_, abs/1911.03868.


Dan Moldovan, Marius Pas¸ca, Sanda Harabagiu, and

Mihai Surdeanu. 2003. Performance issues and error analysis in an open-domain question answering
system. _ACM Transactions on Information Systems_
_(TOIS)_, 21(2):133–154.


Stephen Mussmann and Stefano Ermon. 2016. Learn
ing and inference via maximum inner product search.
In _International_ _Conference_ _on_ _Machine_ _Learning_
_(ICML)_, pages 2587–2596.


Yixin Nie, Songhe Wang, and Mohit Bansal. 2019. Re
vealing the importance of semantic retrieval for machine reading at scale. In _Empirical Methods in Nat-_
_ural Language Processing (EMNLP)_ .


Rodrigo Nogueira and Kyunghyun Cho. 2019. Passage

re-ranking with BERT. _ArXiv_, abs/1901.04085.


Colin Raffel, Noam Shazeer, Adam Roberts, Katherine

Lee, Sharan Narang, Michael Matena, Yanqi Zhou,
Wei Li, and Peter J Liu. 2019. Exploring the limits
of transfer learning with a unified text-to-text transformer. _ArXiv_, abs/1910.10683.


Pranav Rajpurkar, Jian Zhang, Konstantin Lopyrev, and

Percy Liang. 2016. SQuAD: 100,000+ questions
for machine comprehension of text. In _Empirical_
_Methods in Natural Language Processing (EMNLP)_,
pages 2383–2392.


Parikshit Ram and Alexander G Gray. 2012. Maximum

inner-product search using cone trees. In _Proceed-_
_ings_ _of_ _the_ _18th_ _ACM_ _SIGKDD_ _international_ _con-_
_ference_ _on_ _Knowledge_ _discovery_ _and_ _data_ _mining_,
pages 931–939.


Adam Roberts, Colin Raffel, and Noam Shazeer. 2020.

How much knowledge can you pack into the parameters of a language model? _ArXiv_, abs/2002.08910.


Stephen Robertson and Hugo Zaragoza. 2009. The
probabilistic relevance framework: BM25 and beyond. _Foundations_ _and_ _Trends_ _in_ _Information_ _Re-_
_trieval_, 3(4):333–389.


Minjoon Seo, Jinhyuk Lee, Tom Kwiatkowski, Ankur

Parikh, Ali Farhadi, and Hannaneh Hajishirzi. 2019.
Real-time open-domain question answering with
dense-sparse phrase index. In _Association for Com-_
_putational Linguistics (ACL)_ .



Anshumali Shrivastava and Ping Li. 2014. Asymmet
ric LSH (ALSH) for sublinear time maximum inner
product search (MIPS). In _Advances_ _in_ _Neural_ _In-_
_formation_ _Processing_ _Systems_ _(NIPS)_, pages 2321–
2329.


Ellen M Voorhees. 1999. The TREC-8 question answering track report. In _TREC_, volume 99, pages
77–82.


Shuohang Wang, Mo Yu, Xiaoxiao Guo, Zhiguo Wang,

Tim Klinger, Wei Zhang, Shiyu Chang, Gerry
Tesauro, Bowen Zhou, and Jing Jiang. 2018. Rˆ3:
Reinforced ranker-reader for open-domain question
answering. In _Conference_ _on_ _Artificial_ _Intelligence_
_(AAAI)_ .


Zhiguo Wang, Patrick Ng, Xiaofei Ma, Ramesh Nalla
pati, and Bing Xiang. 2019. Multi-passage BERT:
A globally normalized bert model for open-domain
question answering. In _Empirical Methods in Natu-_
_ral Language Processing (EMNLP)_ .


Tomer Wolfson, Mor Geva, Ankit Gupta, Matt Gard
ner, Yoav Goldberg, Daniel Deutch, and Jonathan
Berant. 2020. Break it down: A question understanding benchmark. _Transactions_ _of_ _the_ _Associa-_
_tion of Computational Linguistics (TACL)_ .


Lee Xiong, Chenyan Xiong, Ye Li, Kwok-Fung Tang,

Jialin Liu, Paul Bennett, Junaid Ahmed, and Arnold
Overwijk. 2020a. Approximate nearest neighbor
negative contrastive learning for dense text retrieval.
_ArXiv_, abs/2007.00808.


Wenhan Xiong, Hankang Wang, and William Yang

Wang. 2020b. Progressively pretrained dense corpus
index for open-domain question answering. _ArXiv_,
abs/2005.00038.


Wei Yang, Yuqing Xie, Aileen Lin, Xingyu Li, Luchen

Tan, Kun Xiong, Ming Li, and Jimmy Lin. 2019a.
End-to-end open-domain question answering with
bertserini. In _North American Association for Com-_
_putational Linguistics (NAACL)_, pages 72–77.


Wei Yang, Yuqing Xie, Luchen Tan, Kun Xiong, Ming

Li, and Jimmy Lin. 2019b. Data augmentation for
bert fine-tuning in open-domain question answering.
_ArXiv_, abs/1904.06652.


Wen-tau Yih, Kristina Toutanova, John C Platt, and

Christopher Meek. 2011. Learning discriminative
projections for text similarity measures. In _Com-_
_putational_ _Natural_ _Language_ _Learning_ _(CoNLL)_,
pages 247–256.

**A** **Distant Supervision**


When training our final DPR model using Natural

Questions, we use the passages in our collection
that best match the gold context as the positive
passages. As some QA datasets contain only the
question and answer pairs, it is thus interesting
to see when using the passages that contain the
answers as positives (i.e., the distant supervision
setting), whether there is a significant performance
degradation. Using the question and answer together as the query, we run Lucene-BM25 and pick
the top passage that contains the answer as the positive passage. Table 5 shows the performance of
DPR when trained using the original setting and
the distant supervision setting.


**B** **Alternative Similarity Functions &**
**Triplet Loss**


In addition to dot product (DP) and negative loglikelihood based on softmax (NLL), we also experiment with Euclidean distance (L2) and the triplet
loss. We negate L2 similarity scores before applying softmax and change signs of question-topositive and question-to-negative similarities when
applying the triplet loss on dot product scores. The
margin value of the triplet loss is set to 1. Table 6 summarizes the results. All these additional
experiments are conducted using the same hyperparameters tuned for the baseline (DP, NLL).

Note that the retrieval accuracy for our “baseline”
settings reported in Table 5 (Gold) and Table 6
(DP, NLL) is slightly better than those reported in
Table 3. This is due to a better hyper-parameter
setting used in these analysis experiments, which
is documented in our code release.


**C** **Qualitative Analysis**


Although DPR performs better than BM25 in general, the retrieved passages of these two retrievers
actually differ qualitatively. Methods like BM25
are sensitive to highly selective keywords and
phrases, but cannot capture lexical variations or semantic relationships well. In contrast, DPR excels
at semantic representation, but might lack sufficient
capacity to represent salient phrases which appear
rarely. Table 7 illustrates this phenomenon with
two examples. In the first example, the top scoring passage from BM25 is irrelevant, even though
keywords such as _England_ and _Ireland_ appear multiple times. In comparison, DPR is able to return



**Top-1** **Top-5** **Top-20** **Top-100**


Gold 44.9 66.8 78.1 85.0
Dist. Sup. 43.9 65.3 77.1 84.4


Table 5: Retrieval accuracy on the development set of
Natural Questions, trained on passages that match the
gold context (Gold) or the top BM25 passage that contains the answer (Dist. Sup.).


**Sim** **Loss** **Retrieval Accuracy**
Top-1 Top-5 Top-20 Top-100


NLL **44.9** **66.8** **78.1** **85.0**
DP
Triplet 41.6 65.0 77.2 84.5


NLL 43.5 64.7 76.1 83.1
L2
Triplet 42.2 66.0 **78.1** 84.9


Table 6: Retrieval Top- _k_ accuracy on the development
set of Natural Questions using different similarity and
loss functions.


the correct answer, presumably by matching _“body_
_of water”_ with semantic neighbors such as _sea_ and
_channel_, even though no lexical overlap exists. The
second example is one where BM25 does better.
The salient phrase _“Thoros of Myr”_ is critical, and
DPR is unable to capture it.


**D** **Joint Training of Retriever and**
**Reader**


We fix the passage encoder in our joint-training

scheme while allowing only the question encoder
to receive backpropagation signal from the combined (retriever + reader) loss function. This allows
us to leverage the HNSW-based FAISS index for
efficient low-latency retrieving, without reindexing
the passages during model updates. Our loss function largely follows ORQA’s approach, which uses
log probabilities of positive passages selected from
the retriever model, and correct spans and passages
selected from the reader model. Since the passage
encoder is fixed, we could use larger amount of
retrieved passages when calculating the retriever
loss. Specifically, we get top 100 passages for each
question in a mini-batch and use the method similar
to in-batch negative training: all retrieved passages’
vectors participate in the loss calculation for _all_
questions in a batch. Our training batch size is set
to 16, which effectively gives 1,600 passages per
question to calculate retriever loss. The reader still
uses 24 passages per question, which are selected

**Question** **Passage received by BM25** **Passage retrieved by DPR**



What is the body of water
between England and Ireland?


Who plays Thoros of Myr in
Game of Thrones?



Title:British Cycling Title: Irish Sea
... **England** is not recognised as a region by the UCI, and . . . Annual traffic between Great Britain and **Ireland** amounts
there is no English cycling team outside the Commonwealth to over 12 million passengers and of traded goods. **The Irish**
Games. For those occasions, British Cycling selects and sup- **Sea** is connected to the North Atlantic at both its northern
ports the **England** team. Cycling is represented on the Isle and southern ends. To the north, the connection is through
of Man by the Isle of Man Cycling Association. Cycling in the North Channel between Scotland and Northern **Ireland**
Northern **Ireland** is organised under Cycling Ulster, part of and the Malin Sea. The southern end is linked to the Atlantic
the all-Ireland governing **body** Cycling **Ireland** . Until 2006, through the St George’s Channel between Ireland and Pema rival governing **body** existed, . . . brokeshire, and the Celtic Sea. . . .



Title: No One (Game of Thrones) Title: P˚al Sverre Hagen
...He may be ”no one,” but there’s still enough of a person P˚al Sverre Valheim Hagen (born 6 November 1980) is a Norleft in him to respect, and admire who this girl is and what wegian stage and screen actor. He appeared in the Norweshe’s become. Arya finally tells us something that we’ve kind gian film ”Max Manus” and played Thor Heyerdahl in the
of known all along, that she’s not no one, she’s Arya Stark Oscar-nominated 2012 film ”Kon-Tiki”. Pl Hagen was born
of Winterfell.” ”No One” saw the reintroduction of Richard in Stavanger, Norway, the son of Roar Hagen, a Norwegian
Dormer and **Paul Kaye**, who portrayed Beric Dondarrion and cartoonist who has long been associated with Norway´s largest
**Thoros** of **Myr**, respectively, in the third season, . . . daily, ”VG”. He lived in Jtten, a neighborhood in the city of

Stavanger in south-western Norway. . . .



Table 7: Examples of passages returned from BM25 and DPR. Correct answers are written in **blue** and the content
words in the question are written in bold.


from the top 5 positive and top 30 negative passages
(from the set of top 100 passages retrieved from
the same question). The question encoder’s initial
state is taken from a DPR model previously trained
on the NQ dataset. The reader’s initial state is a
BERT-base model. In terms of the end-to-end QA
results, our joint-training scheme does not provide
better results compared to the usual retriever/reader
training pipeline, resulting in the same 39.8 exact
match score on NQ dev as in our regular reader
model training.

