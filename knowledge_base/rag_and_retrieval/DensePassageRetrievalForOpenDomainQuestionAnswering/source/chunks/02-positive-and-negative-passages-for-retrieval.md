# **Positive** **and** **negative** **passages** For retrieval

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
