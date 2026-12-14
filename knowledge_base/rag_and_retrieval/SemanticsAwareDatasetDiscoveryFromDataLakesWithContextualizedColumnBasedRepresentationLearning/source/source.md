# Semantics-aware Dataset Discovery from Data Lakes with Contextualized Column-based Representation Learning
Source: https://arxiv.org/abs/2210.01922
Kind: pdf
Fetched: 2026-12-14T12:57:37.384326+00:00
Tool: pdfparse
Topic: rag_and_retrieval

## **Semantics-aware Dataset Discovery from Data Lakes with** **Contextualized Column-based Representation Learning**



Grace Fan
Northeastern University

United States
fan _._ gr@northeastern _._ edu



Jin Wang
Megagon Labs

United States
jin@megagon _._ ai



Yuliang Li
Megagon Labs

United States
yuliang@megagon _._ ai



Dan Zhang
Megagon Labs

United States
dan_z@megagon _._ ai


**ABSTRACT**


Dataset discovery from data lakes is essential in many real application scenarios. In this paper, we propose Starmie, an end-toend framework for dataset discovery from data lakes (with table
union search as the main use case). Our proposed framework features a contrastive learning method to train column encoders from
pre-trained language models in a fully unsupervised manner. The
column encoder of Starmie captures the rich contextual semantic
information within tables by leveraging a contrastive multi-column
pre-training strategy. We utilize the cosine similarity between column embedding vectors as the column unionability score and propose a filter-and-verification framework that allows exploring a
variety of design choices to compute the unionability score between
two tables accordingly. Empirical results on real table benchmarks
show that Starmie outperforms the best-known solutions in the effectiveness of table union search by 6.8 in MAP and recall. Moreover,
Starmie is the first to employ the HNSW (Hierarchical Navigable
Small World) index to accelerate query processing of table union
search which provides a 3,000X performance gain over the linear
scan baseline and a 400X performance gain over an LSH index (the
state-of-the-art solution for data lake indexing).


**PVLDB Reference Format:**
Grace Fan, Jin Wang, Yuliang Li, Dan Zhang, and Renée Miller.
Semantics-aware Dataset Discovery from Data Lakes with Contextualized
Column-based Representation Learning. PVLDB, 14(1): 50 - 60, 2021.
[doi:10.14778/3421424.3421431](https://doi.org/10.14778/3421424.3421431)


**PVLDB Artifact Availability:**
The source code, data, and/or other artifacts have been made available at
https://github _._ [com/megagonlabs/starmie.](https://github.com/megagonlabs/starmie)


**1** **INTRODUCTION**


The growing number of open datasets from governments, academic
institutions, and companies have brought new opportunities for
innovation, economic growth, and societal benefits. To integrate


This work is licensed under the Creative Commons BY-NC-ND 4.0 International
License. Visit https://creativecommons _._ [org/licenses/by-nc-nd/4](https://creativecommons.org/licenses/by-nc-nd/4.0/) _._ 0/ to view a copy of
this license. For any use beyond those covered by this license, obtain permission by
[emailing info@vldb.org. Copyright is held by the owner/author(s). Publication rights](mailto:info@vldb.org)
licensed to the VLDB Endowment.
Proceedings of the VLDB Endowment, Vol. 14, No. 1 ISSN 2150-8097.
[doi:10.14778/3421424.3421431](https://doi.org/10.14778/3421424.3421431)



Renée Miller
Northeastern University

United States
miller@northeastern _._ edu


and analyze such datasets, researchers in both academia and industry have built a number of dataset search engines to support
the application of dataset discovery [3, 7, 16, 18, 31, 38, 43]. One
popular example is Google’s dataset search [3] which provides keyword search on the metadata. However, for open datasets, simple
keyword search might suffer from data quality issues of incomplete
and inconsistent metadata across different datasets and publishers [1, 15, 39, 40]. Thus it is essential to support _table search_ over
open datasets, and more generally data lake tables (including private
enterprise data lakes), to boost dataset discovery applications, such
as finding related tables, domain discovery, and column clustering.

Finding related tables from data lakes [37, 44, 55] has a wide
spectrum of real application scenarios. There are two sub-tasks
of finding related tables, namely table union search and joinable
table search. In this paper, we mainly focus on the problem of _table_
_union search_, which has been recognized as a crucial task in dataset
discovery from data lakes [2, 23, 37, 39, 40, 55, 59]. Given a query
table and a collection of data lake tables, table union search aims to
find all tables that are unionable with the query table. To determine
whether two tables are unionable, existing solutions first identify
all pairs of unionable columns from the two tables based on column
representations, such as bag of tokens or bag of word embeddings.
They then devise some mechanism to aggregate the column-level
results to compute the table unionability score.

**State-of-the-art:** Early work on finding unionable tables used
table clustering followed by simple syntactic measures such as the
difference in column mean string length and cosine similarities to
determine if two tables are unionable [4]. Table union search [40]
improved on this by applying a rich collection of column representations including syntactic, semantic (leveraging ontologies),
and natural language (based on word-embeddings) column representations. Two important innovations of this work were the
modeling of data lake context to create an _ensemble unionability_
_score_ which models the surprisingness of a score given the score
distributions within a data lake and the use of LSH indices to make
table union search fast over large data lakes [40]. More recently
_𝐷_ [3] _𝐿_ [2] added additional column representations based on regular expression matching and SANTOS [23] added to the column
representations, representations of binary relationships. In parallel to these search-based approaches, the mighty hammer of deep
learning has been applied to the problem of column matching (determining the semantic type of a column) [21, 54]. Since these

**Table A:**




|Name|Mode of Travel|Purpose|Destination|Day|Month|Year|Expense|
|---|---|---|---|---|---|---|---|
|Philip Duffy|Air|Regional Meeting|London|10|April|2019|189.06|
|Jeremy Oppenheim|Taxi|Exchange Visit|Ottawa|30|Jul|2019|8.08|
|Mark Sedwill|Air|Evening Meal|Bristol|02|September|2019|50|



**Table B:** **Table C:**







Finally, due to the large volume of data lake tables, it is also a great
challenge to develop a scalable and memory-efficient solution.

We propose Starmie, an end-to-end framework for dataset discovery from data lakes with table union search as the main use case.
Starmie uses pre-trained language models (LMs) such as BERT [12]
to obtain semantics-aware representations for columns of data lake
tables. While pre-trained LMs have been shown to achieve state-ofthe-art results in table understanding applications [11, 29, 45], their
good performance heavily relies on high-quality labeled training
data. For the problem setting of table union search [39, 40], we
must come up with a fully unsupervised approach in order to apply
pre-trained LMs to such applications, something not yet supported
by previous studies. Starmie addresses this issue by leveraging _con-_
_trastive representation learning_ [10] to learn column representations
in a **self-supervised manner** . An innovation of this approach is
to assume that two randomly selected columns in a data lake can be
used as negative training examples. For positive examples, we propose and use novel data augmentation methods. The framework defines a learning objective that connects the same or similar columns
in the representation space while separating distinct columns. As
such, Starmie can apply the pre-trained representation model in
downstream tasks such as table union search without requiring any
labels. We also propose to combine the learning algorithm with a
novel multi-column table transformer model to learn _contextualized_
column embeddings that model the column semantics depending
on not only the column values, but also their context within a table.
While a recent study SANTOS [23] can reach a similar goal by employing a knowledge base, our proposed methods can automatically
capture such contextual information from tables in an unsupervised
manner without relying on any external knowledge or labels.

Based on the proposed column encoders, we use cosine similarity between column embeddings as the column unionability
score and develop a bipartite matching based method to calculate
the table unionability score. We propose a filter-and-verification
framework that enables the use of different indexing and pruning
techniques to reduce the number of computations of the expensive
bipartite matching. While most previous studies employed LSH
index to improve the search performance, we also make use of
HNSW (Hierarchical Navigable Small World) index [34] to accelerate query processing. Experimental results show that HNSW can
significantly improve the query time while only slightly reducing
the MAP/recall scores. Besides table union search, we further conduct two case studies to show that Starmie can also support other
dataset discovery applications such as joinable table search and
column clustering. We believe these results show great promise
in the use of contextualized, self-supervised embeddings for many
table understanding tasks.

Our contributions can be summarized as the following.

  - We propose Starmie, an end-to-end framework to support
dataset discovery over data lakes with table union search as
the main use case.

  - We develop a contrastive learning framework to learn contextualized column representations for data lake tables without requiring labeled training instances. Starmie achieves
an improvement of 6.8% in both MAP and recall compared
with the best state-of-the-art method, with a MAP of 99%, a
significant margin compared with previous studies.


|Name|Date|Destination|Purpose|
|---|---|---|---|
|Clark|23/07|France|Discuss EU|
|Gyimah|03/09|Belgium|Build Relations|
|Harrington|05/08|China|Discuss Productivity|


|Bird Name|Scientific Name|Date|Location|
|---|---|---|---|
|Pine Siskin|Carduelis Pinus|2019|Ottawa|
|American Robin|Turdus migratorius|2019|Ottawa|
|Northern Flicker|Colaptes auratus|2019|London|



**Figure 1: An example of table union search on Open Data.**

approaches are supervised, they can only be applied to finding a
limited set of semantic types (78 in their experiments), and while
not a general solution for unionability in data lakes, they can be
used in an offline fashion to find unionable tables containing the
types on which they are trained.

However, there are still plenty of opportunities to further improve the performance of table union search. One important issue
is to learn sufficient contextual information between columns in tables so as to determine the unionability. This point can be illustrated
in the following motivation example.


_Example 1.1._ Figure 1 shows an example of finding unionable
tables. Given the query Table A, existing approaches first find unionable columns. In this example, the column Destination in Table A
will be deemed more unionable with Location from Table C than
with Destination from Table B. This is because the syntactic similarity score, e.g. overlap and containment Jaccard, between the two
Destination columns is 0; while the average word embedding of
cities (Table A) is also not as close to that of nations (Table B). Similarly, if an ontology is used, Table A and Table C shares the same
class while the values in B are in different (though related) classes.
Meanwhile, looking at the tables as a whole we observe that Table A
is actually irrelevant to Table C. But as existing solutions only look
at the pair of single columns when calculating column unionability
score, the columns Year/Date and Destination/Location of the
two tables might be wrongly aligned together. Even techniques that
look at relationships [23] can be fooled by the value overlap in this
relationship and determine the relationship Year-Destination in
Table A to be unionable with Date-Location in Table C. This kind
of mistake can be avoided by looking at a table’s context, i.e. information carried by other columns within a table. Looking at the
table as a whole, a method should be able to recognize that the
Year in Table A is part of a travel date while in Table C it is the
date of discovery of a bird; and Destination in Table A refers to
the cities to which the officers are traveling; whereas Location in
Table C is the city where a bird is found.


From the above example, we focus on the following challenges
in proposing a new solution. Firstly, it is essential to learn richer
semantics of columns based on natural language domain. To this
end, we require a more powerful approach to learn the column
representation so as to capture richer information instead of relying
on simple methods like the average over bag of word embeddings
utilized in previous studies [2, 13] or even the similarity of the
word embedding distributions [40]. Secondly, we argue that it is
crucial to utilize the contextual information within a table to learn
the representation of each column, which is ignored by previous
studies. Even proposals for capturing relationship semantics do not
use contextual information to learn column representations [23].

- We design and implement a filter-and-verification based
framework for computing the table-level unionability score
which can accommodate multiple design choices of indexing
and pruning to accelerate the overall query processing. By
leveraging the HNSW index, Starmie achieves up to three
orders of magnitude in performance gain for query time
relative to the linear scan baseline.

  - We conduct an extensive set of experiments over two real
world data lake corpora. Experimental results demonstrate
that the proposed Starmie framework significantly outperforms existing solutions in effectiveness. It also shows good
scalability and memory efficiency.

  - We further conduct case studies to show the flexibility and
generality of our proposed framework in other dataset discovery applications.


**2** **OVERVIEW**

**2.1** **Problem definition**


A data lake consists of a collection of tables T . Each table _𝑇_ ∈T
consists of several columns { _𝑡_ 1 _, . . .,𝑡𝑚_ } where each column _𝑡𝑖_ can
be from different domains. Here _𝑚_ is the number of columns in
table _𝑇_ (denoted as | _𝑇_ | = _𝑚_ ). We will use the notation _𝑇_ to denote
both the table and its set of columns if there is no ambiguity. To determine the unionability between two columns, following previous
studies, we employ _column encoders_ to generate the representations
of columns. Then the _column unionability score_ can be computed to
measure the relevance between those representations. A column
encoder M takes a column _𝑡_ as input and outputs M( _𝑡_ ) as the
representation. Given two columns _𝑡𝑖_ and _𝑡_ _𝑗_, the column unionability score is computed as F (M( _𝑡𝑖_ ) _,_ M( _𝑡_ _𝑗_ )), where F is a scoring
function between two column representations.

Based on the column unionability scores, we compute the table
unionability score between two tables, which is obtained by aggregating the column unionability scores introduced above. Given two
tables _𝑆_ and _𝑇_, we define a table unionability scoring mechanism
as _𝑈_ = {F _,_ M _,_ A}, where M and F are the column encoder and
scoring function for two column representations, respectively. Here
A is a mechanism to aggregate the column unionability scores
between all pairs of columns from the two tables. We will introduce
the details of A later in Section 4.

Following the above discussions, we can formally define the table
union search problem as a top-k search problem as Definition 2.1:


_Definition 2.1 (Table Union Search)._ Given a collection of data
lake tables T and a query table _𝑆_, top-k table union search aims at
finding a subset S ⊆T where |S| = _𝑘_ and ∀ _𝑇_ ∈S and _𝑇_ [′] ∈T −S,
we have _𝑈_ ( _𝑆,𝑇_ ) ≥ _𝑈_ ( _𝑆,𝑇_ [′] ).


**2.2** **System architecture**


Figure 2 shows the overall architecture of Starmie that solves table
union search in two stages: offline and online.

During the offline stage, Starmie pre-trains a column representation model that encodes columns of data lake tables into dense
high-dimensional vectors (i.e., column embeddings). Then, we apply the trained model to all data lake tables to obtain the column
embeddings via model inference. We store the embedding vectors in



![](../images/source-p3-1.png)

**Figure** **2:** **During** **the** **offline** **phase,** Starmie **pre-trains** **a** **multi-**
**column table encoder using contrastive learning and stores the em-**
**beddings of data lake columns in vector indices like HNSW. During**
**online** **processing,** Starmie **retrieves** **candidate** **tables** **with** **similar**
**contextualized** **column** **embeddings** **then** **verifies** **their** **table-level**
**unionability scores using column alignment algorithms.**


efficient vector indices for online retrieval. A key challenge for the
offline stage is to train high-quality column encoders that capture
the semantics of tabular data. In Starmie, we follow a recent trend

[11, 29, 45] of table representation learning that encodes tabular data
using pre-trained language models (LMs). Pre-trained LMs have
achieved state-of-the-art performance on table understanding tasks
such as column type and relation type annotation [45]. However,
the good performance of pre-trained LMs requires fine-tuning on
high-quality labeled datasets, which are always not available in table search applications such as table union search. Using pre-trained
LMs off-the-shelf is also problematic as the column embeddings
cannot capture (ir-)relevance between columns or the contextual
information within tables. To this end, in Section 3, we propose a
contrastive learning framework for learning high-dimensional column representations in fully unsupervised manner. We combine the
framework with a multi-column table model that captures column
semantics from the column values while taking the table context
into account. Then we apply the column encoder to all tables to
convert each table into a collection of embedding vectors.

During the online stage, given an input query table, we retrieve a
set of candidate tables from the vector indices by searching for data
lake column embeddings of high column-level similarity with the
input columns. Starmie then applies a verification step for checking
and ranking the candidates for the top- _𝑘_ tables with the highest
table-level unionability scores. The first challenge for the online
stage is how to efficiently search for unionable columns. This is not
a trivial task due to the massive size of data lakes. We address this
challenge by allowing different design choices of state-of-the-art
high-dimensional vector indices. Yet another challenge is designing
a table unionability function that can effectively aggregate the column unionability scores. As in other studies, we employ weighted
bipartite graph matching. To address its limitation of high computation complexity, we introduce a novel algorithm to reduce the
number of expensive calls to the exact matching algorithm by deducing lower and upper bounds of the matching score (Section 4).

![](../images/source-p4-1.png)




















|Y|Col2|
|---|---|
|_Y_||


|Col1|M( Y)|Col3|
|---|---|---|
||||
||||



**Figure 3: Contrastive learning with single-column input.**


**3** **LEARNING CONTEXTUALIZED COLUMN**
**EMBEDDINGS**


We now describe the offline stage for training high-quality column
encoders. The encoder pre-processes tables into sequenced inputs
and uses a pre-trained LM to encode each column into a highdimensional vector. We first introduce background knowledge in
Section 3.1. We describe a novel contrastive learning approach for
table encoders in Section 3.2 and generalize it to multi-column
encoders for contextualized embeddings in Section 3.3. Finally, we
describe the table pre-processing approaches to generate the input
for such learning processes in Section 3.4.


**3.1** **Background**


Contrastive learning is a self-supervision approach that learns data
representations where similar data items are close while distinct
data items are far apart. In Starmie, we adopt SimCLR [10] which
was recently shown to be effective in Vision and NLP applications.
Figure 3 illustrates the high-level idea of the algorithm. The goal is
to learn an encoder M (e.g., a column encoder) that takes a data
item (e.g., a column) as input and encodes it into a high-dimensional
vector. To train the encoder in a self-supervised manner without
labels, SimCLR relies on (1) a data augmentation operator generating semantic-preserving views (in our context this means _𝑋_ ori
and _𝑋_ aug that are unionable) of the same data item and (2) a sampling method (e.g., uniform sampling from a large collection) that
returns pairs of data items (i.e., _𝑋_ and _𝑌_ ) that are distinct (meaning non-unionable) with high probability. SimCLR then applies a
contrastive loss function that connects the representations of the
semantic-preserving (unionable) views meanwhile separating those
of the sampled distinct (non-unionable) items. Next, we illustrate
how we apply the algorithm for training a single-column encoder.


**3.2** **Contrastive Learning Framework**


The goal is to connect representations of the same or unionable
columns in their representation space while separating representations of distinct columns. To achieve the first goal, Algorithm 1
leverages a data augmentation operator op (Line 5). Given a batch
of columns _𝑋_ = { _𝑥_ 1 _, . . .,𝑥𝑁_ } where _𝑁_ is the batch size, op transforms _𝑋_ into a semantics-preserving view _𝑋_ aug. We design the
augmentation operator to be uniform sampling of the values from
the original column. By doing so, we can generate diverse views
of the same column while all views preserve the original semantic
types. Then M can encode the batches _𝑋_ (also _𝑋_ ori which is a copy



**Algorithm 1:** SimCLR pre-training


**Input:** A collection _𝐷_ of data lake columns
**Variables** **:** Number of training epochs n_epoch;

Data augmentation operator op; Learning rate _𝜂_
**Output:** An embedding model M

**1** Initialize M using a pre-trained LM;

**2** **for** ep = 1 _to_ n ___ epoch **do**

**3** Randomly split _𝐷_ into batches { _𝐵_ 1 _, . . . 𝐵𝑛_ };

**4** **for** _𝐵_ ∈{ _𝐵_ 1 _, . . . 𝐵𝑛_ } **do**

/* augment and encode every item */

**5** _𝐵_ ori _, 𝐵_ aug ← augment( _𝐵,_ op);

**6** _𝑍_ �ori _,_ _𝑍_ �aug ←M( _𝐵_ ori) _,_ M( _𝐵_ aug);
/* Equation (1) and (2) */

**7** L ←Lcontrast ( _𝑍_ [�] ori _,_ _𝑍_ [�] aug);
/* Back-prop to update M */


**8** M ← back-propagate(M _,𝜂, 𝜕_ L/ _𝜕_ M);


**9** **return** M;


of _𝑋_ in the figure) and _𝑋_ aug into column embedding vectors _𝑍_ [�] ori
and _𝑍_ [�] aug respectively. Note that _𝑍_ [�] ori and _𝑍_ [�] aug are both matrices
with size _𝑁_ times the dimension of embedding vector (e.g., 768 for
BERT). 5

Next, the algorithm leverages a _contrastive loss function_ to connect the semantics-preserving views of columns and separate representations of distinct columns (Line 6). More specifically, let

_𝑍_ - = {� _𝑧𝑖_ }1≤ _𝑖_ ≤2 _𝑁_ be the concatenation of the two encoded views
_𝑍_ �ori and _𝑍_ �aug of batch _𝑋_ introduced above. Here � _𝑧𝑖_ is the _𝑖_ -th element of _𝑍_ [�] ori for _𝑖_ ≤ _𝑁_ and the ( _𝑖_ - _𝑁_ )-th element of _𝑍_ [�] aug for _𝑖_ _>_ _𝑁_ .
We first define a single-pair loss _ℓ_ ( _𝑖, 𝑗_ ) for an element pair (� _𝑧𝑖,_ - _𝑧_ _𝑗_ )
to be Equation 1.



_ℓ_ ( _𝑖, 𝑗_ ) = − log exp [�] sim [�] _𝑧_ - _𝑖,_ - _𝑧_ _𝑗_




- / _𝜏_ 



- _𝑘_ 2 _𝑁_ =1 [1][[] _[𝑘]_ [≠] _[𝑖,𝑘]_ [≠] _[𝑗]_ []][ exp][ (][sim][ (�] _[𝑧][𝑖][,]_ [ �] _[𝑧][𝑘]_ [) /] _[𝜏]_ [)]



(1)



where sim is a similarity function such as cosine and _𝜏_ is a temperature hyper-parameter in the range (0 _,_ 1]. We fix _𝜏_ to be 0.07
empirically. Intuitively, by minimizing this loss for a pair (� _𝑧𝑖,_ - _𝑧_ _𝑗_ )
that are views of the same columns, we (i) maximize the similarity
score sim [�] _𝑧_ - _𝑖,_ - _𝑧_ _𝑗_ - in the numerator and (ii) minimize � _𝑧𝑖_ ’s similarities

with all the other elements in the denominator.



Next, we can obtain the contrastive loss by averaging all matching pairs shown in Equation 2 (Line 7):



1
Lcontrast =
2 _𝑁_



_𝑁_
∑︁


_𝑘_ =1




[ _ℓ_ ( _𝑘,𝑘_ + _𝑁_ ) + _ℓ_ ( _𝑘_ + _𝑁,𝑘_ )] (2)



where each term _ℓ_ ( _𝑘,𝑘_ + _𝑁_ ) and _ℓ_ ( _𝑘_ + _𝑁,𝑘_ ) refers to pairs of views
generated from the same column.


**3.3** **Multi-column Table Encoder**


While the method shown in Algorithm 1 learns column representations based on values within a column itself, it cannot take the
contextual information of a table into account. For example, the
single-column model can understand that a column consisting of
values “1997 1998 ...” is a column about years, but depending on
the context of other columns present in the same table, the same

|State|Capital|Since|Column<br>Sampling|Capital|Since|
|---|---|---|---|---|---|
|New York|Albany|1797|1797|Sacramento|1854|
|California|Sacramento|1854|1854|Tallahassee|1824|
|Florida|Tallahassee|1824|1824|Albany|1797|









_Aligned_ _Aligned_


**Figure 5: Table-level augmentation and column alignment.**


|E’<s>|Col2|Col3|Col4|Col5|E’<s>|Col7|E’M|Col9|
|---|---|---|---|---|---|---|---|---|
||||||||||
|Transformer Layer|Transformer Layer|Transformer Layer|Transformer Layer|Transformer Layer|Transformer Layer|Transformer Layer|Transformer Layer|Transformer Layer|
||||...<br>||||||
|Transformer Layer|Transformer Layer|Transformer Layer|Transformer Layer|Transformer Layer|Transformer Layer|Transformer Layer|Transformer Layer|Transformer Layer|
||||||||||
|E<s>|E<s>|E<s>|E<s>|E<s>|E<s>|E<s>|E<s>|E<s>|



|<s|s> New York Cal … <s|Col3|s> Albany Sac … <s>|Col5|> 179|
|---|---|---|---|---|---|
|||||||
|State|State|Capital|Capital|Since|Since|
|New York|New York|Albany|Albany|1797|1797|
|California|California|Sacramento|Sacramento|1854|1854|


**Figure 4: Multi-column table encoder.**


column can represent “years in which a species of bird was observed
in a specific area” or “years of car production”, etc. As illustrated
in the example in Figure 1, such understanding is important for
deciding whether two tables are unionable or not.

To address this problem, Starmie combines contrastive learning
with a _multi-column table encoder_ illustrated in Figure 4. The model
starts with serializing an input table into a string by concatenating
cell values from each column. Following the implementation of tokenizers in the HuggingFace library, it also adds a special separator
token “<s>” to indicate the start of each column. Next, we feed the
sequence as the input to a pre-trained LM such as RoBERTa [33].
Since the special token “<s>” at the start a sequence in RoBERTa is
pre-trained to capture the sequence representations, we also expect
it to capture representations of columns given the table context.

The pre-trained LM first converts the input sequence into a sequence of token embeddings independent of their context then applies 12 or more Transformer layers [46] on top. The self-attention
mechanism in the Transformer layers convert the word embeddings into a sequence of _contextualized embeddings_ . These vector
representations depend not only on the tokens themselves (e.g.,
“1797”) but also their context (e.g., “Albany”). As such, we can ex
tract the representations of the separator tokens (i.e., “<s>”) to be
the contextualized column embeddings.

To apply contrastive learning using the multi-column model, we
adapt the SimCLR algorithm (Algorithm 1) as follows. First, we
create the batches of columns (Line 3) by uniformly sampling a
batch of tables from all data lake tables and form each batch of
columns _𝐵_ using all columns from the sampled tables. To augment
the batch _𝐵_, instead of transforming each column independently, we
apply _table-level_ augmentation operators such as row sampling and
column sampling (Line 5). Note that in the multi-column setting,
the augmentation operators produce views of tables with pairs of
columns that align with each other. These pairs form the positive
pairs in the contrastive loss as we illustrate in Figure 5.

We summarize the supported augmentation operators in Table 1.
While there is a large design space of the operators, we summarize
them by the levels (e.g., cell, row, column) of the table to which the
operators apply. The cell-level operators are general transformations also used in related tasks such as Entity Matching [29]. The
row and column-level operators cover different ways for creating
samples of rows/columns. One can also perform more complex
transformations by applying multiple operators simultaneously. In



![](../images/source-p5-1.png)



**Figure 6: Contrastive learning positive and negative pairs.**


our ablation study (see Appendix B.1), we find that the simple column sampling operator (drop_col) provides the best performance.

We then apply the multi-column model on the original and augmented views of tables to obtain the contextualized column embeddings _𝑍_ [�] ori and _𝑍_ [�] aug (Line 6) and compute the contrastive loss
(Line 7). Note that in the multi-column setting, the positive pairs
(for which we maximize the similarity) consist of the aligned pairs
of columns generated by the augmentation operators. We minimize
the similarity of all other pairs which include (i) pairs of unaligned
columns from the same table and (ii) all pairs of columns from two
distinct tables. By doing so, the algorithm learns representations
that can distinguish columns with the same/different table contexts,
thus creating the positive and negative pairs shown in Figure 6.
More formally, let _𝑃_ be the set of indices of all aligned pairs of
columns in the batch _𝐵_, we minimize the multi-column contrastive
loss shown in Equation 3:



1
Lmulti-column = 2| _𝑃_ |



∑︁


( _𝑖,𝑗_ ) ∈ _𝑃_




[ _ℓ_ ( _𝑖, 𝑗_ ) + _ℓ_ ( _𝑗,𝑖_ )] _._ (3)



**3.4** **Table Preprocessing**


Typical pre-trained LMs like BERT support an input length of at
most 512 sub-word tokens, while a column in real-world tables such
as those in Open Data may contain thousands or even millions of
tokens. To apply the proposed techniques in Section 3.2 and 3.3
on data lake tables, we must preprocess the columns to reduce the
input length to fit the token limit of LMs, while preserving their
semantics. The procedure is outlined in Algorithm 2, while the full


**Table 1: Data augmentation operators at different levels.**


Level Operators Description



Cell drop_cell, drop_token,
swap_token, repl_token


Row sample_row,
shuffle_row


Col drop_col, drop_num_col,
shuffle_col



Dropping a random cell; Dropping/swapping tokens within cells


Sampling x% (e.g., 50) of rows; Shuffling the row order


Dropping _𝑋_ (numeric) columns;
Shuffling column order

**Algorithm 2:** Table Preprocessing


**Input:** A table _𝑇_ ; A token scoring function such as TF-IDF

TF-IDF(·); The max #tokens _𝑚_ .
**Variables** **:** Preprocessing mode ∈ {“row”, “cell”, “token”}
**Output:** The table _𝑇_ [′] with selected rows, cells, or tokens

**1** **foreach** _cell 𝑐_ ∈ _𝑇_ **do**
/* Sum over token scores */



![](../images/source-p6-1.png)















**2** cell_score(c) ← [�] token _𝑡_ ∈ _𝑐_ [TF][-][IDF][(][c][)][;]


**3** **foreach** _row 𝑟_ ∈ _𝑇_ **do**
/* Sum over cell scores */



**4** row_score(c) ← [�] cell _𝑐_ ∈ _𝑟_ [cell][_][score][(][c][)][;]


**5** **if** mode = _“row”_ **then**



**6** **return** Top- _𝑛_ rows with highest row_score up to length _𝑚_ ;


**7** **if** mode = _“cell”_ **then**

**8** **return** Top- _𝑛_ cells with highest cell_score for each column up

to length _𝑚_ /| _𝑇_ |; // | _𝑇_ |: number of columns


**9** **if** mode = _“token”_ **then**

**10** **return** Top- _𝑛_ tokens with highest TF-IDF for each column up

to length _𝑚_ /| _𝑇_ |; // | _𝑇_ |: number of columns


details with design choices (scoring functions, row/column orders,
and alignment rules) are in the appendix due to the space limitation.

Algorithm 2 illustrates the steps of table pre-processing. It first
assigns an importance score for each cell by first computing the
TF-IDF scores of every token in a cell and then averaging the TFIDF scores of all tokens. Then it ranks the average cell-level scores
of rows and then selects the rows to be included in the serialization
result. Here we finish this step in a deterministic way: by ranking
in the descending order of the importance score, until we reach the
token budget for each column.


**4** **ONLINE QUERY PROCESSING**


In this section, we introduce how to find unionable tables based
on contextualized column embeddings. We first introduce the table unionability scores and the overall workflow of online query
processing in Section 4.1. Then we discuss the design choices for reducing the number of candidates using vector indices and deducing
bounds for more efficient verification in Sections 4.2 and 4.3, respectively. Note that the online processing techniques explored here are
not limited to any specific column encoders, they are also applicable
to other dense-vector column representation methods [21, 54].


**4.1** **Table-level Matching Score**


After training a column encoder M using techniques from Section 3, we can then obtain the embedding vectors for all columns
in data lake tables via model inference. The column unionability
score between two columns _𝑠_ and _𝑡_ can be calculated by using
cosine similarity as F between those embedding vectors. Next,
we define the function A for aggregating the column unionability
scores to compute the table unionability. Motivated by the idea of
_𝑐_ -alignment [40] that aims to find a maximum set of one-to-one
alignment between columns in two tables, we propose modeling
table unionability as a _weighted bipartite graph matching_ problem.
More formally, given two tables _𝑆_ and _𝑇_ with _𝑚_ and _𝑛_ columns
respectively, we construct a bipartite graph _𝐺_ = ⟨ _𝑆,𝑇, 𝐸_ ⟩ where



**Figure 7: Example of table unionability score via maximum**
**bipartite matching. Solid (red) lines denote the edges belong-**
**ing to the maximum matching.**


the nodes _𝑆_ and _𝑇_ are the two sets of columns. The edges in _𝐸_ denote the column unionability score between each pair of columns.
Then table unionability score _𝑈_ ( _𝑆,𝑇_ ) can be calculated by finding
the maximum bipartite matching of graph _𝐺_ . In order to remove
the noise caused by dissimilar pairs of columns, we follow the
de-noising strategy from fuzzy string matching [49] by introducing a hyper-parameter _𝜏_ as the similarity lower bound: given two
columns _𝑠_ ∈ _𝑆_ and _𝑡_ ∈ _𝑇_, there is an edge ⟨ _𝑠,𝑡_ ⟩∈ _𝐸_ iff F ( _𝑠,𝑡_ ) ≥ _𝜏_ .


_Example 4.1._ We show an example of computing the table unionability score in Figure 7. Suppose there are two tables _𝑆_ and _𝑇_ with
4 and 3 columns respectively and the threshold _𝜏_ for column unionablity score is 0.5. Since the cosine similarity between _𝑠_ 3 and _𝑡_ 3
is 0.3 ( _<_ _𝜏_ ), the edge between them is discarded (denoted with a
dash line). For the ease of presentation, we omit the remaining dash
lines between other nodes in the figure. The maximum bipartite
matching of this graph consists of the edges in red (solid lines),
which are ⟨ _𝑠_ 1 _,𝑡_ 1⟩, ⟨ _𝑠_ 2 _,𝑡_ 2⟩ and ⟨ _𝑠_ 4 _,𝑡_ 3⟩ with a score of 2.15.


In order to find the tables with top-k highest table unionability
scores with the given query table _𝑆_, a straightforward method is to
conduct a linear scan: we use a min-heap with cardinality of _𝑘_ to
keep the results of top-k search, then for each table _𝑇_ in the data
lake, we directly compute _𝑈_ ( _𝑆,𝑇_ ); and if the score is higher than
the top element of the min-heap, we replace the top element with
it and adjust the min-heap accordingly. However, since the time
complexity of weighted bipartite matching is O( _𝑛_ [3] log _𝑛_ ), where _𝑛_
is the total number of columns in two tables, it is rather expensive
to traverse all tables in a data lake. A scalable solution requires
reducing (i) the number of accessed tables and (ii) the computational
overhead of verifying each pair of tables.

We propose a filter-and-verification framework to address this
issue as illustrated in Algorithm 3. Instead of doing a linear scan over
all data lake tables, it employs filter mechanisms to identify a set of
candidate tables C for further verification (line: 3). As a result, it can
reduce the number of expensive verification operations Verify( _𝑆,𝑇_ ).
This is realized by the function findCandidates (Section 4.2). Then
for all the candidate tables, we further come up with a pruning
mechanism to estimate the lower bound **LB** ( _𝑆,𝑇_ ) and upper bound
**UB** ( _𝑆,𝑇_ ) of _𝑈_ ( _𝑆,𝑇_ ). If the lower bound is larger than the current
lowest score, we can directly replace it with the top element without
further verification (line: 10). Similarly, if the upper bound is no
larger than the current lowest score, we can directly discard it
(line: 12). This pruning mechanism is effective since **LB** and **UB**
are much more efficient to estimate than the exact verification
Verify( _𝑆,𝑇_ ) (Section 4.3).

**Algorithm 3:** Online Query Processing


**Input:** _𝑆_ : the query table; T: the set of data lake tables;
**Variables** **:** _𝑘_ : the number of desired results;

_𝜏_ : threshold of column unionable score;
**Output:** H: The top-k unionable tables

**1** Initialize H and C as ∅;

**2** **for** _all columns 𝑠_ ∈ _𝑆_ **do**

**3** C = C ∪ findCandidates( _𝑠,𝜏,_ T);


**4** **for** _all tables 𝑇_ ∈C **do**

**5** **if** |H| _< 𝑘_ **then**

**6** Compute Verify( _𝑆,𝑇_ ) and add _𝑇_ into H;

**7** **else**

**8** _𝑋_ ← the score of top element of H;

**9** **if** _**LB**_ ( _𝑆,𝑇_ ) _> 𝑋_ **then**

**10** Replace the top element of H with _𝑇_ ;

**11** **else if** _**UB**_ ( _𝑆,𝑇_ ) ≤ _𝑋_ **then**

**12** Discard _𝑇_ ;


**13** **else if** Verify( _𝑆,𝑇_ ) _> 𝑋_ **then**

**14** Replace the top element of H with _𝑇_ ;


**15** **return** H;


**4.2** **Reducing the Number of Candidates**


Given a column with its embedding vector, we need to quickly
identify tables from the data lake that contain unionable columns,
which is realized by the findCandidates function in Algorithm 3.
This is a problem of similarity search over high-dimensional vectors.
Locality Sensitivity Hashing (LSH) [19] has been used in previous
studies of table search to find joinable [59], unionable [40], and related columns [2] in sub-linear time. The basic idea is to use a family
of hash functions to map high-dimensional vectors into a number
of buckets, where the probability that two vectors are hashed into
the same bucket is correlated to the value of a certain similarity
metric between them. Following this work, we build a simHash [8]
LSH index to estimate the cosine similarity between column embedding vectors. Then for each query column vector _𝑠_, we can quickly
find a set of similar column vectors via an index lookup. Then the
candidate set C can be obtained by the union of candidates returned
by utilizing each column vector _𝑠_ to query the index. In addition
to LSH, we also explore the more recent HNSW [34]. HNSW is a
proximity graph with multiple layers where two vertices are linked
based on their proximity. It supports fast nearest neighbor search
with high recall. We find that HNSW improves the query time by
orders of magnitude and thus allows Starmie to support querying
over the WDC corpus with 50M tables, which is much larger than
the previously supported datasets for table union search.

Since such index structures return approximate instead of exact
results, there might be some false negatives in the top-k results.
Nevertheless, we find in the experiments that the effectiveness
loss caused by the false negatives is within a reasonable range.
Meanwhile, the query time can be reduced by one to three orders
of magnitude (details in Section 5.3).


**4.3** **Pruning Mechanism for Verification**


Once a candidate table is found, we can reduce the expensive verification cost by quickly computing lower and upper bounds on



the unionability score. We first look at how to estimate the upper
bound **UB** ( _𝑆,𝑇_ ) between two tables _𝑆_ and _𝑇_ . Recall that in maximum weighted bipartite matching, each column/node in both _𝑆_ and
_𝑇_ can be covered by at most 1 edge in the edges of the maximum

matching. If we remove this constraint, since nodes can appear in
multiple edges, the new optimal matching is easy to compute. Moreover, as it allows edges with greater weights, the total score forms
an upper bound of the true table unionability score _𝑈_ ( _𝑆,𝑇_ ). For
the upper bound **UB** ( _𝑆,𝑇_ ), we first sort the edges by their weights
in descending order. Then we add edges with the largest weights
into the matching in a greedy manner. This process is repeated
until all columns in _𝑆_ or _𝑇_ are covered or all edges are used. The
time complexity of the above process for calculating **UB** ( _𝑆,𝑇_ ) is
O(| _𝐸_ | log | _𝐸_ | + _𝑛_ ), where | _𝐸_ | is the number of edges in _𝐺_ . It is much
cheaper to compute than the real table unionability score.

Next, we introduce how to quickly estimate a meaningful lower
bound **LB** ( _𝑆,𝑇_ ). For lower bounds, we would like to find a set of
edges that do not violate the constraint of bipartite matching, i.e.,
each column in the two tables is covered by one edge. We can also
achieve this goal via a greedy algorithm. Similar to computing the
upper bound, we sort the edges by weight in descending order and
pick edges with the largest weights. After that, we remove edges
that are associated with the columns in the selected edges so as to
avoid violations. The termination condition of this process is also
the same as that of calculating the upper bound. Since the resulting
matching does not necessarily cover all nodes in _𝑆_ or _𝑇_, the total
weight **LB** ( _𝑆,𝑇_ ) is a lower bound of the maximum matching. The
time complexity of calculating **LB** ( _𝑆,𝑇_ ) is also O(| _𝐸_ | log | _𝐸_ | + _𝑛_ ).


_Example 4.2._ We use the example in Figure 7 to illustrate the
upper bound computation. Note this example is designed to illustrate the algorithm, not to model the actual distribution of weights
in a data lake. We fetch edges in the descending order of weight:
⟨ _𝑠_ 1 _,𝑡_ 2⟩, ⟨ _𝑠_ 1 _,𝑡_ 1⟩, ⟨ _𝑠_ 2 _,𝑡_ 2⟩, and ⟨ _𝑠_ 4 _,𝑡_ 3⟩. At this point, since all nodes
{ _𝑡_ 1 _,𝑡_ 2 _,𝑡_ 3} in _𝑇_ are covered, we stop here. The upper bound is
0 _._ 85 + 0 _._ 8 + 0 _._ 7 + 0 _._ 65 = 3, larger than the exact value 2.15.
To compute the lower bound, we start from edge ⟨ _𝑠_ 1 _,𝑡_ 2⟩ and
then remove all edges associated with _𝑠_ 1 and _𝑡_ 2. The remaining
edge with maximum weight is ⟨ _𝑠_ 4 _,𝑡_ 3⟩. After involving this edge
into the matching, there is no remaining one and the algorithm
stops here. Hence, the lower bound is 0 _._ 85 + 0 _._ 65 = 1 _._ 5, which is
smaller than the exact value 2.15.


**5** **EXPERIMENTS**


We now present an evaluation of Starmie on real-world data lake
corpora. First, we show that Starmie achieves new state-of-theart results on table union search by outperforming the previous
best methods by 6.8% in MAP and Recall. Next, our scalability experiments show that Starmie (especially with the HNSW index)
achieves significant performance gain (up to 3,000x) while preserving reasonable effectiveness performance. Lastly, we conduct case
studies to show how Starmie can generalize to another two dataset
discovery applications: column clustering and table discovery for
downstream machine learning tasks. We include additional results
and discussions in the appendix that is available in the full technical
report [14].

**5.1** **Experiment Setup**


_5.1.1_ _Environment._ We implement Starmie in Python using Pytorch and the Hugging Face Transformers library [50]. For contrastive learning, we use RoBERTa [33] as the base language model.
We set the hyper-parameters batch size to 64, learning rate to 5e-5,
and max sequence length to 256 across all the experiments. All experiments are run on a server with configurations similar to those
of a p4d.24xlarge AWS EC2 machine with 8 A100 GPUs. The server
has 2 AMD EPYC 7702 64-Core processors and 1TB RAM.


_5.1.2_ _Datasets._ We use five benchmark datasets with statistics
detailed in Table 2. Firstly, we evaluate the effectiveness on the
first three benchmark datasets, which are subsets of real Open
Data. Since accuracy requires manually labeled ground truth, such
datasets are not very large. We only use them to conduct the experiments of effectiveness reported in Section 5.2. The SANTOS Small
benchmark [23] consists of 550 real data lake tables drawn from
296 Canada, UK, US, and Australian open datasets, and 50 query
tables. From Table Union Search [40], there are two available benchmarks: TUS Small and TUS Large. TUS Small benchmark consists
of 1,530 data lake tables that are derived from 10 base tables from
Canada open data. We also use the larger benchmark, TUS Large,
which consists of ∼5,000 data lake tables derived from 32 base tables
from Canada open data. For these two benchmarks, we randomly
select 150 and 100 query tables, respectively, following previous
studies [23, 40]. The SANTOS [1] and TUS [2] benchmarks, along with
their ground truth of unionable tables, are publicly available.

The last two benchmark datasets are utilized in the experiments
for efficiency and scalability. Compared with the previous three
datasets, these two datasets do not have ground truth labels but
have much larger cardinalities. The SANTOS Large benchmark
contains ∼11K raw data lake tables from Canada and UK open data,
and 80 query tables. We also run experiments on the WDC web
tables corpus [26] which contains 50.8 million relational web tables
extracted from the Common Crawl. We randomly select 30 tables
as the query.


**Table 2: Effectiveness (top) and scalability (bottom) benchmarks.**


Benchmark # Tables # Cols Avg # Rows Size (GB)


SANTOS Small 550 6,322 6,921 0.45
TUS Small 1,530 14,810 4,466 1
TUS Large 5,043 54,923 1,915 1.5


SANTOS Large 11,090 123,477 7,675 11
WDC 50M 250M 14 500


_5.1.3_ _Metrics._ For effectiveness, we perform evaluation based on
the ground truth from the first three benchmarks. For the TUS
benchmarks, the tables are synthetically-partitioned from tables
of distinct domains, so the ground truth is created in a generative
manner. As for the SANTOS Small benchmark, the tables have
been manually-annotated to create a ground truth listing expected
unionable tables to each query table. Then we follow previous
studies [2, 23, 35, 40] and use the Mean Average Precision at k
(MAP@k), Precision at k (P@k) and Recall at k (R@k) to evaluate


1https://github _._ [com/northeastern-datalab/santos](https://github.com/northeastern-datalab/santos)
2https://github _._ [com/RJMillerLab/table-union-search-benchmark](https://github.com/RJMillerLab/table-union-search-benchmark)



the effectiveness in returning the top-k results. We compute each
score by averaging 5 repeated runs. For efficiency, we measure the
average time per query.


_5.1.4_ _Baselines._ For effectiveness experiments, we compare our
approach, Starmie, with the following existing approaches.

- _𝐷_ [3] L [2] extends Table Union Search [40] for the problem of finding related tables by using table features such as column names,
value overlap, and formatting. To compare fairly with Starmie, we
omit the column name feature.

- SANTOS [23] proposes an approach that leverages both columns
and relationships between columns by using external and selfcurated knowledge bases.

- Sherlock [21] is a representation learning method that leverages
several column features such as table statistics and word embeddings to learn the embedding vector of a column.

- SATO [54] extends Sherlock by capturing the table context using
LDA, and thus performing a form of multi-column prediction.

- SingleCol is our column encoder proposed in Section 3.2 that only
uses a single column as the input of the encoder in the training
process. This is Starmie without the use of contextual information
from Section 3.3.

For efficiency experiments, we aim at exploring the benefits
brought by different design choices in the Starmie framework. Thus
we compare the performance of 4 methods: basic linear search
(Linear), pruning based on estimated bounds (Pruning), search with
an LSH index (LSH), and search with an HNSW index (HNSW).


_5.1.5_ _Column encoder settings._ We empirically choose the most
suitable sampling method (Section 3.4) and augmentation operator
(introduced in Section 3.3 and more details in Appendix A). For
sampling methods, we find that Starmie achieves the best performance when pre-trained with the cell-level TF-IDF scoring function on the SANTOS Small and TUS Large benchmarks, and with a
column-ordered sampling method, alphaHead, that sorts tokens in
alphabetical order performs the best, on TUS Small. For augmentation operators, we find that the drop_col operator performs the best
on SANTOS Small while drop_cell achieves the best performance
on the two TUS benchmarks.


**5.2** **Results for Effectiveness**


Table 3 reports the results of MAP@k and R@k on the three benchmarks for all methods. Note that the results for SANTOS are unavailable for TUS Large because SANTOS, which requires the labeled
query table intent columns [23], have not been evaluated on this
benchmark due to the absence of annotated intent columns. We run
the experiments up to k=10 on SANTOS Small following [23], and
up to k=60 on the TUS benchmarks, which is consistent with [40].
Note the recall cannot reach 100% when _𝑘_ is smaller than the number of correct unionable tables from the labeled ground truth as
reported in previous studies [23, 40]. For example, for SANTOS
Small where _𝑘_ is 10, the ground truth includes on average around
13 tables for different queries, so even the best technique can return (recall) at most 75% or k of 10 of these. Table 3 indicates the
maximum recall as IDEAL for each setting.

We can observe that Starmie outperforms the baselines across
all three benchmarks. On the SANTOS Small benchmark, Starmie

**Table 3: MAP@k and R@k results on all benchmarks with ground**
**truth, where k=10 for SANTOS Small benchmark and k=60 for the**
**TUS benchmarks. The IDEAL R@k for SANTOS Small is 0.75, IDEAL**
**R@k for TUS Small is 0.341, and IDEAL R@k for TUS Large is 0.277.**


SANTOS Small TUS Small TUS Large
Method MAP@k R@k MAP@k R@k MAP@k R@k


SingleCol 0.891 0.588 0.954 0.255 0.902 0.208
SATO 0.878 0.594 0.966 0.271 0.930 0.223
Sherlock 0.782 0.493 0.984 0.265 0.744 0.119
SANTOS 0.930 0.690 0.885 0.230 - _𝐷_ [3] _𝐿_ 0.523 0.422 0.794 0.215 0.484 0.124
Starmie **0.993** **0.737** **0.991** **0.277** **0.965** **0.238**


achieves the highest MAP@10 of 99.3% and highest R@10 of 73.7%
(which is close to the IDEAL), outperforming SATO, Sherlock,
SANTOS, _𝐷_ [3] L baselines by large margins of 13%, 27%, 6.8%, and 90%
respectively. Also, Starmie outperforms its SingleCol variation by
11%, showing that a multi-column approach is necessary. Similarly,
on the TUS Small benchmark, Starmie outperforms the highestachieving baseline, Sherlock, by 0.7% and SingleCol variation by
4% in MAP@k. On the TUS Large benchmark, Starmie outperforms
SATO by 4% and SingleCol by 7% in MAP@k. Thus, the Starmie
approach, by capturing column context and leveraging contrastive
learning in pre-training, is very effective in solving the table union
search problem.

Figure 8 shows the P@k and R@k of Starmie and the baselines as
k increases on all benchmarks. Throughout all values of k, Starmie
outperforms all baselines for both P@k and R@k. In Figures 8(b),
(d), and (f), Starmie is closest to IDEAL, with R@10 only 1.8% below
IDEAL on SANTOS Small, R@60 18.8% below IDEAL on TUS Small,
and R@60 14.1% below IDEAL on TUS Large.

To better understand the influence of datasets on the performance of Starmie, we conducted an in-depth analysis to look at
its performance for different settings of arity, cardinality, and percentage of numerical columns in query tables. We evenly split
the query tables into five groups for each setting. We compare
Starmie with alternative representation methods SATO, Sherlock,
and SingleCol that also use deep learning to encode columns into
high-dimensional vectors. As shown in Figure 9(a)/(c), Starmie consistently outperforms the baselines as the number of columns are
varied and as the percentage of numeric columns varies. As the
number of rows increases (Figure 9(b)), the results of Starmie remain consistently high while the performances of SATO, Sherlock,
and SingleCol generally decrease. We believe this is due to our efforts table preprocessing techniques (Section 3.4). Meanwhile, the
performance of SingleCol is much worse than Starmie under all
settings, which illustrates the importance of contextual information
in training the column encoders. The methods have similar trends
on the TUS Small and TUS Large (Appendix B).


_5.2.1_ _Micro Benchmarking Experiment._ To evaluate the effect of
self-supervision, specifically randomly drawing two tables to create
negative examples on the effectiveness of Starmie, we create a
microbenchmark consisting of eight data lakes drawn from TUS
Small benchmark. In each data lake, there are 470 tables, of which
25% of tables have the same class as the query table while the
remaining 75% of tables are evenly divided among 2-9 negative



1.00

0.90

0.80

0.70

0.60

0.50

|Col1|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||
||||||
||||||
||||||



k


**(a)** _𝑃_ @ _𝑘_ **on SANTOS Small**

1.00


0.95


0.90


0.85


0.80


k


**(c)** _𝑃_ @ _𝑘_ **on TUS Small**

1.00

0.90

0.80

0.70

0.60

0.50


k


**(e)** _𝑃_ @ _𝑘_ **on TUS Large**



0.70

0.60

0.50

0.40

0.30

0.20

0.10

|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||
|||||||
|||||||
|||||||



k


**(b)** _𝑅_ @ _𝑘_ **on SANTOS Small**

0.35

0.30

0.25

0.20

0.15

0.10

0.05


k


**(d)** _𝑅_ @ _𝑘_ **on TUS Small**


0.25

0.20

0.15

0.10

0.05


k


**(f)** _𝑅_ @ _𝑘_ **on TUS Large**



![](../images/source-p9-1.png)

![](../images/source-p9-2.png)

![](../images/source-p9-3.png)

![](../images/source-p9-4.png)

**Figure 8:** _𝑃_ @ _𝑘_ **and** _𝑅_ @ _𝑘_ **results on different benchmarks.**


classes of tables. As shown in Table 4, for data lakes with fewer
classes, it is less likely that two random tables are not unionable
(counterexamples), thus resulting in lower MAP scores compared to
those with more classes. Still, the MAP remains high, showing that
effect of assuming random tables are not unionable is negligible

- even in the extreme case of a data lake with only 3 classes of

tables. We report MAP for K of 60, which is consistent with other
experiments on TUS Small benchmark, and K of 120, which shows
a clearer trend of MAP increasing and stabilizing as the number of
classes increases. Note that this benchmark contains up to only 10
class labels, so the fluctuating trend is only among a limited set of
classes. Real lakes would contain many magnitudes more classes.


**Table 4: Effectiveness of** Starmie **on data lakes with different**
**numbers of classes of tables.**


# of Negative Classes
2 3 4 5 6 7 8 9


MAP@60 0.99 1.0 1.0 1.0 1.0 1.0 1.0 1.0
MAP@120 0.89 0.93 0.94 0.95 0.93 0.94 0.92 0.92

|Starmie SATO Sherlock SingleCol<br>1.0 1.0 1.0<br>0.9 0.9 0.9<br>0.8 0.8 0.8 MAP@k MAP@k MAP@k<br>0.7 0.7 0.7<br>0.6 0.6 0.6<br>0.5 3-7 8-9 9-11 11-19 19-41 0.5 15-300 500-1K 1K-6K 6K-30K 30K-157K 0.5 0-7 7-14 14-20 22-36 37-90<br>Number of Columns Number of Rows Percentage of Numeric Columns (%)<br>(a) 𝑀𝐴𝑃@𝑘of difef rent # Cols (b) 𝑀𝐴𝑃@𝑘of different # Rows (c) 𝑀𝐴𝑃@𝑘of different % Num. Cols<br>re 9: In-depth analysis of Starmie, SATO, Sherlock, and SingleCol as we vary the number of columns, number of row<br>entage of numerical columns on the SANTOS Small benchmark.|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|Col28|Col29|Col30|Col31|Col32|Col33|Col34|Col35|Col36|Col37|Col38|Col39|Col40|Col41|Col42|Col43|Col44|Col45|Col46|Col47|Col48|Col49|Col50|Col51|Col52|Col53|Col54|Col55|Col56|Col57|Col58|Col59|Col60|Col61|Col62|Col63|Col64|Col65|Col66|Col67|Col68|Col69|Col70|Col71|Col72|Col73|Col74|Col75|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Starmie<br>SATO<br>Sherlock<br>SingleCol<br>3-7<br>8-9<br>9-11<br>11-19<br>19-41<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>15-300<br>500-1K<br>1K-6K<br>6K-30K<br>30K-157K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-7<br>7-14<br>14-20<br>22-36<br>37-90<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 9: In-depth analysis of** Starmie**,** SATO**,** Sherlock**, and** SingleCol** as we vary the number of columns, number of row**<br>**entage of numerical columns on the SANTOS Small benchmark.**||||||||||||||||||||||||||0<br>0<br>0<br>0<br><br>MAP@k<br>|.5<br>.6<br>.7<br>.8<br><br>||||||||||||||||||||||||||||||||||||||||||||||||
|Starmie<br>SATO<br>Sherlock<br>SingleCol<br>3-7<br>8-9<br>9-11<br>11-19<br>19-41<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>15-300<br>500-1K<br>1K-6K<br>6K-30K<br>30K-157K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-7<br>7-14<br>14-20<br>22-36<br>37-90<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 9: In-depth analysis of** Starmie**,** SATO**,** Sherlock**, and** SingleCol** as we vary the number of columns, number of row**<br>**entage of numerical columns on the SANTOS Small benchmark.**||||||||||||||||||||||||||0<br>0<br>0<br>0<br><br>MAP@k<br>|.5<br>.6<br>.7<br>.8<br><br>||||||||||||||||||||||||||||||||||||||||||||||||
|Starmie<br>SATO<br>Sherlock<br>SingleCol<br>3-7<br>8-9<br>9-11<br>11-19<br>19-41<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>15-300<br>500-1K<br>1K-6K<br>6K-30K<br>30K-157K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-7<br>7-14<br>14-20<br>22-36<br>37-90<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 9: In-depth analysis of** Starmie**,** SATO**,** Sherlock**, and** SingleCol** as we vary the number of columns, number of row**<br>**entage of numerical columns on the SANTOS Small benchmark.**||**a**<br>**  -**<br>|3-7<br>**)** <br>**  d**<br>** f**|_ 𝑀_<br>**  e**<br>|_ 𝐴_<br>**  p**<br>|_ 𝑃_<br>**  t**<br>|<br>**  h**<br>|8-9<br> <br>@<br>**   a**<br>|Nu<br>_𝑘_ <br>**   n**<br>**  r**|m<br>**o**<br>**   a**<br>**  i**|b<br>**f**<br>**   l**<br>|9<br>er<br>** di**<br>**   ys**<br>**  l**|-1<br> o<br>** f**<br>**   i**<br>**   c**|1<br> f<br>** e**<br>**   s**<br>**   o**|Co<br>** r**<br>**    o**<br>**   l**|lu<br>** e**<br>**    f** <br>|1<br>  m<br>** nt**<br> S<br>|1-1<br>  ns<br>**  #**<br> t<br>|9<br> <br> <br> a<br>|**   C**<br>|**   o**<br>|19<br>**   ls**<br>|-41<br>|||||**(**<br>|15<br>**b)**<br>|-30<br>_ 𝑀_<br>|0<br>_ 𝐴_<br>|_ 𝑃_<br>|50<br> @<br>|0-<br>_𝑘_<br>|1K<br> <br> <br>|Nu<br>**of**<br>|m<br>** d**<br>|1<br>b<br>** i**<br>|K-6K<br>er o<br>** fe**<br>|f Ro<br>** ren**<br>|6K<br>  w<br>** t**<br>|-3<br>  s<br>**  #**<br>|0K<br>**   R**<br>|<br>|3<br>**   o**<br>|0K<br>**   w**<br>|-1<br>**   s**<br>|57K<br>|57K<br>|_ 𝑀_<br>|0-7<br>_ 𝐴_<br>|P<br>_ 𝑃_<br>**     r**|er<br>@<br>** o**|c<br>_𝑘_<br>** f**|7<br>en<br> <br>**  c**|-1<br>ta<br>**of**<br>**  o**|4<br>g<br> <br>**  lu**|e<br>** di**<br>|of<br>** f**<br>**  m**|1<br>  N<br>** e**<br>**  n**|4-2<br>  u<br>** re**<br>**  s**|0<br>  me<br>** n**<br>** ,**|ri<br>** t**<br>**   n**|c<br>**  %**<br>**   u**|2<br>   Co<br> <br>**   m**|2-3<br>   lu<br>**   N**<br>|6<br>   m<br>**   u**<br>**   be**|n<br>**   m**<br>**   r**|s (<br>**   .**<br>|3<br>    %<br>**    C**<br>**    of**|7-9<br>    )<br>**    o**<br>|0<br>**    ls**<br>**     ro**|<br>|**     w**|
|Starmie<br>SATO<br>Sherlock<br>SingleCol<br>3-7<br>8-9<br>9-11<br>11-19<br>19-41<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>15-300<br>500-1K<br>1K-6K<br>6K-30K<br>30K-157K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-7<br>7-14<br>14-20<br>22-36<br>37-90<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 9: In-depth analysis of** Starmie**,** SATO**,** Sherlock**, and** SingleCol** as we vary the number of columns, number of row**<br>**entage of numerical columns on the SANTOS Small benchmark.**||**a**<br>**  -**<br>|3-7<br>**)** <br>**  d**<br>** f**|_ 𝑀_<br>**  e**<br>|_ 𝐴_<br>**  p**<br>|_ 𝑃_<br>**  t**<br>|<br>**  h**<br>|8-9<br> <br>@<br>**   a**<br>|Nu<br>_𝑘_ <br>**   n**<br>**  r**|m<br>**o**<br>**   a**<br>**  i**|b<br>**f**<br>**   l**<br>|9<br>er<br>** di**<br>**   ys**<br>**  l**|-1<br> o<br>** f**<br>**   i**<br>**   c**|1<br> f<br>** e**<br>**   s**<br>**   o**|Co<br>** r**<br>**    o**<br>**   l**|lu<br>** e**<br>**    f** <br>|1<br>  m<br>** nt**<br> S<br>|1-1<br>  ns<br>**  #**<br> t<br>|9<br> <br> <br> a<br>|r<br>|m<br>|ie**,**<br>|S<br>**     h**|A<br>|TO**,** Sher<br>** SANTO**|TO**,** Sher<br>** SANTO**|TO**,** Sher<br>** SANTO**|TO**,** Sher<br>** SANTO**|lo<br>|c<br>|k**,**<br>|** a**<br>**  l**|** n**<br>|** d** <br>|S<br>|i<br>|n<br>|g<br>|eC<br>|ol <br>** rk**|** a**<br>|** s**|**  w**|**  e**||**   v**|**   a**|**   ry**|**    the num**|**     b**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|**     e**|



**5.3** **Scalability**


**Table** **5:** **Effectiveness** **of** **different** **design** **choices.** **The** **first**
**four methods are for** Starmie **.**


Method MAP@10 P@10 R@10 Query Time (s)


Linear 0.993 0.984 0.737 96
Pruning 0.993 0.984 0.737 61
LSH Index 0.932 0.780 0.580 12
HNSW Index 0.945 0.810 0.606 4


SATO 0.878 0.806 0.594 252
Sherlock 0.782 0.672 0.493 264
SingleCol 0.891 0.798 0.588 108


**Impacts on effectiveness.** Since some design choices might result in effectiveness loss, we report their results of three evaluation
metrics on the SANTOS Small benchmark. As shown in Table 5,
we compare Starmie with a basic linear scan with three other design choices (above the horizontal line), as well as baselines SATO,
Sherlock, and SingleCol (full experiment results are shown in Appendix C). The main takeaway is that HSNW preserves the effectiveness as much if not better than the LSH index that is widely used
in previous studies, while having tremendous speed improvement.
This suggests HSNW is a very promising direction for providing
real-time search over massive data lakes.
**Preprocessing time.** Since Starmie requires model pre-training
and model inference, in addition to possibly indexing, we provide
some insights of such overhead by comparing its preprocessing
time with existing systems _𝐷_ [3] L and SANTOS that are not based
on pre-trained LMs. The preprocessing time of Starmie consists of
the following parts: pre-training taking 3.1 hours, model inference
taking 4.4 min, and indexing taking 10-30 sec. Meanwhile, _𝐷_ [3] L
takes 7.6 hours to create four indexes for each column feature and
SANTOS takes 17 hours to create indexes using a knowledge base
and the data lake. Thus, pre-training a language model in Starmie
does not incur too much overhead compared to existing systems.
**Time** **efficiency.** We have observed that the employed design
choices can speed up the online query time while sufficiently preserving the effectiveness scores. Next we evaluate the scalability
of different design choices. In Figure 10(a), we first evaluate the
four variations of Starmie on the SANTOS Large benchmark, as we
increase the number of returned unionable tables k from 10 to 60.
We then evaluate their query times as the data lake size grows to



its full size of ∼11K tables / ∼120K columns. We also experiment on
the WDC benchmark, specifically when the data lake grows to 1M
tables / 5M columns (Figure 10(b)) to show the trend of each method
, and when the data lake grows to 50M tables / 250M columns (Figure 10(c)). For each method, if a data point’s query time does not
finish within 24 hours, then we consider it as timeout and omit the
result from the corresponding figures. To show the effectiveness of
the LB/UB pruning mechanisms proposed in Section 4.3, we compare the number of verification steps needed per query with and
without pruning. We found that on the SANTOS Small benchmark,
the average number of verifications for Linear (without LB/UB
pruning) is 550, while that of Pruning is 342 (38% reduction). This
result shows that the pruning heuristic indeed helps significantly
reduce the unnecessary verification and thus improves the overall
performance.

Throughout all these experiments, we see that the design choice
with the HNSW index leads to the best performance. On the SANTOS Large benchmark in Figure 10(a), the k-scalability experiment
shows that Pruning is 2X faster than Linear, while LSH index is
20X faster than Linear. Meanwhile, HNSW index, which leads to
an average query time of around 300 ms, is 220X faster than Linear
and 11X faster than the popular LSH index. As the data lake grows
to its full size, there is a steady increase in query time of Linear and
Pruning; while that of LSH index and HNSW index remain stable,
with the query time of HNSW index remaining around 400 ms. On
the WDC benchmark in Figure 10(b), there is a similar trend as
the data lake grows to 1M tables. On the full WDC benchmark in
Figure 10(c), Linear and Pruning time out after 1M tables, while
LSH index times out after having an average query time of 2,520 sec
on 10M tables. Meanwhile, the query time for HNSW index stays
consistent at around 60 ms as the data lake grows to its full size
of 50M tables / 250M columns. The reason is that the hierarchical
graph-based structure of HNSW allows it to locate to the nearest
neighbors much faster than hash-based indexes [34]. Overall, the
design choices explored in this paper, especially HNSW index, show
a great improvement in the average query time, even when the
data lake grows to an immense size of 50M tables. Meanwhile, to
the best of our knowledge, the largest dataset that are evaluated by
existing solutions of table union search is with only 5,000 tables /
1M columns [40], which has 250 times smaller number of columns.
**Memory overhead.** Lastly, we examine the relative memory overhead of Starmie with different design choices (No index denotes

Linear Pruning LSH Index HNSW Index


800


600


400


200


0

















|70 c)|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|70 c)|Col12|Col13|Col14|Col15|Col16|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|60<br>70<br> me (se|60<br>70<br> me (se|||||||||60<br>70<br> me (se||||||
|age Query Ti|10<br>20<br>30<br>40<br>~~50~~<br>|||||||||10<br>20<br>30<br>40<br>~~50~~<br>age Query Ti||||||
|Ave|10<br>20<br>~~0~~<br><br>|10<br>20<br>~~0~~<br><br>|10<br>20<br>~~0~~<br><br>|10<br>20<br>~~0~~<br><br>|30<br>40<br>5<br>K|30<br>40<br>5<br>K|30<br>40<br>5<br>K|0<br>60<br>.<br>~~0~~<br><br>Aver|0<br>60<br>.<br>~~0~~<br><br>Aver|0<br>60<br>.<br>~~0~~<br><br>Aver|K/24K<br>.4K/48K<br>|K/24K<br>.4K/48K<br>|K/72K<br>.8K/96K<br>|K/72K<br>.8K/96K<br>|K/1|
|||||||||2<br>D|2<br>D|2<br>D|4<br>6<br>ata Lake Size (|4<br>6<br>ata Lake Size (|8<br><br>  # tables/# col|8<br><br>  # tables/# col|umn|
||**Figure 1**|**Figure 1**|**Figure 1**|**Figure 1**|**(a) SAN**<br>** 0: Scalabili**|**(a) SAN**<br>** 0: Scalabili**|**(a) SAN**<br>** 0: Scalabili**|** TOS Large**<br>** ty on the S**|** TOS Large**<br>** ty on the S**|** TOS Large**<br>** ty on the S**|** benchmark**<br>** ANTOS Lar**|** benchmark**<br>** ANTOS Lar**|** ge bench**|** ge bench**|** ma**|
||<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|
|lin<br>po|ear scan an<br>rt the memo|ear scan an<br>rt the memo|ear scan an<br>rt the memo|ear scan an<br>rt the memo|pruning m<br> ry usage of|pruning m<br> ry usage of|pruning m<br> ry usage of|ethods from<br> Starmie re|ethods from<br> Starmie re|ethods from<br> Starmie re|Table 5). In<br> lative to the|Table 5). In<br> lative to the|Table 6, w<br>  total data|Table 6, w<br>  total data|e r<br>   lak|
|siz|e (11 GB) of|e (11 GB) of|e (11 GB) of|e (11 GB) of|SANTOS L|SANTOS L|SANTOS L|arge. The r|arge. The r|arge. The r|esults show|esults show|that Starm|that Starm|ie|


not only scalable but also memory efficient: its variations take up
around 3-7% space overhead. The memory saving is mainly due
to the condensed vector column representations of Starmie which
take up only 3% of the original data lake size.


**Table** **6:** **Relative** **Memory** **Overhead** **on** **the** **SANTOS** **Large**
**benchmark for** Starmie **with the data lake of 11 GB.**


Method Memory Usage Space Overhead


No Index 359 MB 3.26%
LSH Index 733 MB 6.66%
HNSW Index 749 MB 6.81%


**5.4** **Data discovery for ML tasks**


Next, we conduct a case study to show that Starmie can be applied
to another application scenario of dataset discovery, i.e., retrieving
relevant tables to improve the performance of downstream ML tasks.
For this case study, we consider a subset of 78k WDC tables used
in the evaluation of SATO [54], from which we collect all the 4,130
tables of at least 50 rows as the data lake tables. Among these tables,
we find that 25 tables of at least 200 rows contain a numeric column
called “Rating”. These 25 tables contain various types of ratings
including those for sportsmen, TV shows, US congress members,
etc. From these tables, we construct 25 regression tasks with the
goal of training an ML model that predicts “Rating” as the target
column. Since the ratings are from different domains, we normalize
their values to the range [0 _,_ 1]. More details about the setting can
be found in Appendix D.

For each task, we train a Gradient-Boosted Tree model [9] with
all non-target columns as features. We featurize the textual columns
using Sentence Transformers [42]. We split each dataset into training and test sets at a ratio of 4:1. Note that the original dataset may
not contain informative features. Figure 11 shows such a dataset of
US congress members.

To improve the model’s performance on these downstream tasks,
we leverage Starmie to retrieve relevant tables from the data lake to
join with the datasets (i.e., the query tables) to provide additional features. To showcase the effectiveness of Starmie, we use Starmie’s



|Col1|Col2|Col3|Col4|Col5|2500 ec)|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||2000<br><br> me (se|2000<br><br> me (se||||||||||
||||||~~1~~<br>1<br>rage Query Ti|500<br>~~000~~<br>500||||||||||
|||||||||||||||||
|/1M<br>|0K/2M<br>0K/3M<br>0|0K/2M<br>0K/3M<br>0|0K/2M<br>0K/3M<br>0|/4M<br>1M/5M<br>Ave|/4M<br>1M/5M<br>Ave|00K/1M<br>1M/5M<br>5M/25M<br>0M/<br><br>0|00K/1M<br>1M/5M<br>5M/25M<br>0M/<br><br>0|00K/1M<br>1M/5M<br>5M/25M<br>0M/<br><br>0|00K/1M<br>1M/5M<br>5M/25M<br>0M/<br><br>0|50M<br>M/100M<br>M/150M<br>M/200M<br>M/250M|50M<br>M/100M<br>M/150M<br>M/200M<br>M/250M|50M<br>M/100M<br>M/150M<br>M/200M<br>M/250M|50M<br>M/100M<br>M/150M<br>M/200M<br>M/250M|50M<br>M/100M<br>M/150M<br>M/200M<br>M/250M||
|a La|0<br>60<br>80<br> ke Size (# tables/|0<br>60<br>80<br> ke Size (# tables/|0<br>60<br>80<br> ke Size (# tables/|# columns)|# columns)|2<br><br><br>1<br><br>Data Lake Size (|2<br><br><br>1<br><br>Data Lake Size (|2<br><br><br>1<br><br>Data Lake Size (|2<br><br><br>1<br><br>Data Lake Size (|20<br>30<br>40<br>50<br>  # tables/# column|20<br>30<br>40<br>50<br>  # tables/# column|20<br>30<br>40<br>50<br>  # tables/# column|20<br>30<br>40<br>50<br>  # tables/# column|20<br>30<br>40<br>50<br>  # tables/# column|s)|
|** DC**<br>** of**|** (Sample) benc**<br>** 1M WDC tab**|** (Sample) benc**<br>** 1M WDC tab**|** (Sample) benc**<br>** 1M WDC tab**|**hmark**<br>**  les, and the f**|**hmark**<br>**  les, and the f**|**(c) WDC (Full)**<br>**    ull WDC ben**|**(c) WDC (Full)**<br>**    ull WDC ben**|**(c) WDC (Full)**<br>**    ull WDC ben**|**(c) WDC (Full)**<br>**    ull WDC ben**|**  benchmark**<br>**     chmark**|**  benchmark**<br>**     chmark**|**  benchmark**<br>**     chmark**|**  benchmark**<br>**     chmark**|**  benchmark**<br>**     chmark**||
|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>|<br>||
|ext<br> th|ualized column<br> at contains a c|ualized column<br> at contains a c|ualized column<br> at contains a c|embeddings t<br>  olumn having|embeddings t<br>  olumn having|o retrieve from<br>   the highest co|o retrieve from<br>   the highest co|o retrieve from<br>   the highest co|o retrieve from<br>   the highest co|the data lake<br>    sine similarity|the data lake<br>    sine similarity|the data lake<br>    sine similarity|the data lake<br>    sine similarity|the data lake<br>    sine similarity||
|a n|on-target colu|on-target colu|on-target colu|mn of the quer|mn of the quer|y table. Finall|y table. Finall|y table. Finall|y table. Finall|y, we augment|y, we augment|y, we augment|y, we augment|y, we augment||


the query table by performing a left-join with the retrieved table to
ensure that the size of the augmented table stays unchanged. We
also consider two popular similarity methods for this task, Jaccard
and Overlap [13, 58], as baselines by replacing the cosine similarity
scores with the corresponding similarity functions.

Table 7 summarizes the results of the 3 evaluated methods. While
all 3 methods result in performance improvement (i.e., reduction of
MSE), Starmie achieves significantly better overall improvements
with a 14.75% MSE reduction, on 15/25 tasks improved, and by an
average of 20.64%. By inspecting the retrieved tables, we find that
Starmie indeed retrieves qualitatively better candidate tables. As
Figure 11 shows, for the same US congress members table, Jaccard
similarity retrieves an irrelevant table of dog competitions that
also contains a similar “State” column, but the two tables are not
semantically relevant. On the other hand, Starmie retrieves a table
consisting of the amount of money raised from different interest
groups, which is a potentially relevant feature to “Rating”. Indeed,
by joining with the retrieved table by Starmie, the MSE of the model
drops from 0.1598 to 0.1198 (by _>_ 25%).


**Table 7: Performance gain of data discovery methods on 25 rating**
**prediction tasks from WDC.**


NoJoin Jaccard Overlap Starmie


Avg. MSE 0.0820 0.0753 0.0748 0.0699
Improvement   - 8.23% 8.82% **14.75%**
#improved    - 13 12 **15**
avg. Improve    - 14.74% 14.05% **20.64%**


**5.5** **Case study: Column clustering**


Finally we show another application scenario of Starmie in dataset
discovery: column clustering. Specifically, we apply Starmie as
a column encoder to provide embeddings for clustering all the
119,360 columns from the 78k WDC tables used in the experiments
of Sherlock, SATO, and others [21, 45, 54]. These columns are annotated with 78 ground truth semantic types such as population,
city, name, etc. The goal of column clustering is to discover clusters
of columns that are semantically relevant. The task of semantic

Query Table:




|State|Office|District|Name|Party|Rating|
|---|---|---|---|---|---|
|AZ|U.S. House|8|Trent Franks|Republican|95.0|
|TX|U.S. House|3|Sam Johnson|Republican|95.0|
|OH|U.S. House|4|Jim Jordan|Republican|95.0|



Retrieved by Jaccard:

|SHOW|State|CITY|DATE|BREED|ENTRY|DOG PTS|BITCH PTS|
|---|---|---|---|---|---|---|---|
|Tucson Kennel<br>Club|AZ|Tucson|03/28/99|Chinese<br>Cresteds|NaN|NaN|NaN|
|Fort Bend Kc|TX|Richmond|11/17/96|Chinese<br>Cresteds|NaN|NaN|NaN|
|Marion Oh Kc|OH|Marion|07/26/98|Chinese<br>Cresteds|12.0|1.0|2.0|



Ours:







|Name|Party|State|$ From Interest Groups<br>That Supported|$ From Interest<br>Groups That Opposed|Vote|
|---|---|---|---|---|---|
|Trent Franks|R|AZ-2|$12,000|$0|Yes|
|Sam Johnson|R|TX-3|$4,000|$0|Yes|
|Jim Jordan|R|OH-4|$22,000|$0|Yes|


**Figure 11: Example tables retrieved by Jaccard vs.** Starmie **. By join-**
**ing the query table with the DL table retrieved by** Starmie **, the MSE**
**for predicting the “Rating” attribute drops from 0.1598 to 0.1195 (vs.**
**0.1544 when joining with the table retrieved by Jaccard).**


type detection has traditionally been solved as a supervised multiclass classification problem which requires significant annotated
training data [45]. Starmie provides an _unsupervised_ solution. From
the contextualized column embeddings, we can construct a similarity graph over all data lake columns as nodes. We can then add
undirected edges between all pairs of columns having cosine similarities above a threshold _𝜃_ (e.g., 0.6). Next the column clusters can
be generated via any graph clustering algorithm. We choose the
connected component algorithm for efficiency and simplicity.

With Starmie, the clustering algorithm generates 2,297 clusters
with an average cluster size of 51.96. We measure the quality of the
clusters by the _purity_ score, which is the percentage of columns
assigned with the same semantic type as the majority ground truth
type of each cluster. The discovered clusters are generally of high
quality as they achieve a purity score of 51.19 while using baselines such as Sherlock and SATO only achieves 30.5 or 37.36 purity
scores when generating a similar number of clusters. A more detailed example of discovered clusters is shown in Appendix E.


**6** **RELATED WORK**

**6.1** **Dataset Discovery**


Dataset Discovery has been a hot topic in the data management
community. Earlier studies [1, 5, 47] relied on keyword search over
web tables to identify essential information. Octopus [4] and InfoGather [52] focused on the problem of schema complement, an
important topic in exploring web tables. Aurum [16], S3D [18]
and Tableminer+ [36, 56] utilized knowledge bases to identify relationship between datasets. SemProp [17] followed this route by
leveraging ontologies and word embeddings, and Leva [57] solved
a similar problem with graph neural networks. _𝐷_ [4] [41] addressed
the problem of column clustering in data lake tables. Valentine [24]
provided resources for evaluating column matching tasks. DomainNet [27] studied the problem of disambiguation in data lakes.

Finding related tables from data lakes is an essential task in
dataset discovery. There are two sub-tasks in this application, namely



finding joinable tables and table union search [44]. To support finding joinable tables, earlier studies utilized syntactic similarity metrics that are widely used in the applications of string similarity
search and join [20, 28, 51]. LSH Ensemble used containment (overlap) [59] as the similarity metric and provided a high-dimensional
similarity search based solution. Josie [58] employed overlap over tokens and developed an exact data-optimized solution. PEXESO [13]
relied on cosine similarity over word embeddings and proposed indexing techniques to improve performance. The table union search
problem has been well explored recently. Ling et al. [32] and Lehmberg et al. [25] illustrated the importance of finding unionable Web
tables. Nargesian et al. [40] proposed the first definition and comprehensive solution for the table union search problem in data lakes.
Bogatu et al. [2] proposed the _𝐷_ [3] L system by dividing columns into
different categories. The SANTOS [23] system uses a knowledge
base along with binary relationships in the data lake to identify
tables that share unionable columns and relationships, and it is the
state-of-the-art approach in this field. To the best of our knowledge, our work is the first solution to utilize contrastive learning
techniques in table union search.


**6.2** **Representation Learning for Tables**


Recently many efforts use representation learning techniques to address problems related to tabular data. Sherlock [21] and Sato [54]
used a supervised feature based approach to learn vector representations for tables and columns. TURL [11] proposed to use a
pre-trained language model for web table related tasks and to come
up with benchmark datasets for several tasks. And pre-trained language models have been widely applied to different table-related
applications, including entity matching [6, 29, 30], column type detection [45, 48], and question answering [22, 53]. Our work follows
this line of study and proposes the first solution that employs a
pre-trained language model in a fully unsupervised way for the
problem of table union search.


**7** **CONCLUSION AND FUTURE WORK**


In this paper, we mainly focused on the problem of table union
search, an essential application in dataset discovery from data
lakes. We argued that it is crucial to utilize contextual information
to determine whether two columns are unionable and proposed
Starmie, an end-to-end framework based on contrastive representation learning as the solution. We also developed a multi-column
table Transformer encoder that can capture the contextual information from a table so as to learn contextualized column embeddings.
Experimental results on popular benchmark datasets demonstrated
that Starmie significantly outperformed existing solutions for table
union search.

Our results show the promise of self-supervised contrastive learning in improving the accuracy of table union search, as well as
joinable table search, and column clustering – the latter areas we
are exploring further. We believe the improved accuracy justifies
the use of learning over previous heuristic approaches and the
self-supervision will be important to data lakes where labeled training data is expensive to collect and generalize. Our results using
the relatively new HNSW index are exciting and important in the
development of real-time data lake search solutions.

**REFERENCES**


[1] Marco D. Adelfio and Hanan Samet. 2013. Schema Extraction for Tabular Data

on the Web. _Proc. VLDB Endow._ 6, 6 (2013), 421–432.

[2] Alex Bogatu, Alvaro A. A. Fernandes, Norman W. Paton, and Nikolaos Konstanti
nou. 2020. Dataset Discovery in Data Lakes. In _ICDE_ . 709–720.

[3] Dan Brickley, Matthew Burgess, and Natasha F. Noy. 2019. Google Dataset

Search: Building a search engine for datasets in an open Web ecosystem. In
_WWW_ . 1365–1375.

[4] Michael J. Cafarella, Alon Y. Halevy, and Nodira Khoussainova. 2009. Data

Integration for the Relational Web. _Proc. VLDB Endow._ 2, 1 (2009), 1090–1101.

[5] Michael J. Cafarella, Alon Y. Halevy, Daisy Zhe Wang, Eugene Wu, and Yang

Zhang. 2008. WebTables: exploring the power of tables on the web. _PVLDB_ 1, 1
(2008), 538–549.

[6] Riccardo Cappuzzo, Paolo Papotti, and Saravanan Thirumuruganathan. 2020.

Creating Embeddings of Heterogeneous Relational Datasets for Data Integration
Tasks. In _SIGMOD_, David Maier, Rachel Pottinger, AnHai Doan, Wang-Chiew
Tan, Abdussalam Alawini, and Hung Q. Ngo (Eds.). 1335–1349.

[7] Sonia Castelo, Rémi Rampin, Aécio S. R. Santos, Aline Bessa, Fernando Chirigati,

and Juliana Freire. 2021. Auctus: A Dataset Search Engine for Data Discovery
and Augmentation. _Proc. VLDB Endow._ 14, 12 (2021), 2791–2794.

[8] Moses Charikar. 2002. Similarity estimation techniques from rounding algorithms.

In _STOC_ . 380–388.

[9] Tianqi Chen and Carlos Guestrin. 2016. XGBoost: A Scalable Tree Boosting

System. In _KDD_ . ACM, 785–794.

[10] Ting Chen, Simon Kornblith, Mohammad Norouzi, and Geoffrey E. Hinton. 2020.

A Simple Framework for Contrastive Learning of Visual Representations. In
_ICML_, Vol. 119. 1597–1607.

[11] Xiang Deng, Huan Sun, Alyssa Lees, You Wu, and Cong Yu. 2020. TURL: Table

Understanding through Representation Learning. _PVLDB_ 14, 3 (2020), 307–319.

[12] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2019. BERT:

Pre-training of Deep Bidirectional Transformers for Language Understanding. In
_NAACL-HLT_ . 4171–4186.

[13] Yuyang Dong, Kunihiro Takeoka, Chuan Xiao, and Masafumi Oyamada. 2021.

Efficient Joinable Table Discovery in Data Lakes: A High-Dimensional SimilarityBased Approach. In _ICDE_ . 456–467.

[14] Grace Fan, Jin Wang, Yuliang Li, Dan Zhang, and Renée J. Miller. 2022. Semantics
aware Dataset Discovery from Data Lakes with Contextualized Column-based
Representation Learning. _CoRR_ abs/2210.01922 (2022). https://doi _._ [org/10](https://doi.org/10.48550/arXiv.2210.01922) _._ 48550/
arXiv _._ [2210](https://doi.org/10.48550/arXiv.2210.01922) _._ 01922

[15] Mina H. Farid, Alexandra Roatis, Ihab F. Ilyas, Hella-Franziska Hoffmann, and

Xu Chu. 2016. CLAMS: Bringing Quality to Data Lakes. In _SIGMOD_ . 2089–2092.

[16] Raul Castro Fernandez, Ziawasch Abedjan, Famien Koko, Gina Yuan, Samuel

Madden, and Michael Stonebraker. 2018. Aurum: A Data Discovery System. In
_ICDE_ . 1001–1012.

[17] Raul Castro Fernandez, Essam Mansour, Abdulhakim Ali Qahtan, Ahmed K. Elma
garmid, Ihab F. Ilyas, Samuel Madden, Mourad Ouzzani, Michael Stonebraker, and
Nan Tang. 2018. Seeping Semantics: Linking Datasets Using Word Embeddings
for Data Discovery. In _ICDE_ . 989–1000.

[18] Sainyam Galhotra and Udayan Khurana. 2020. Semantic Search over Structured

Data. In _CIKM_ .

[19] Aristides Gionis, Piotr Indyk, and Rajeev Motwani. 1999. Similarity Search in

High Dimensions via Hashing. In _VLDB_ . Morgan Kaufmann, 518–529.

[20] Hazar Harmouch, Thorsten Papenbrock, and Felix Naumann. 2021. Relational

Header Discovery using Similarity Search in a Table Corpus. In _ICDE_ . 444–455.

[21] Madelon Hulsebos, Kevin Zeng Hu, Michiel A. Bakker, Emanuel Zgraggen, Arvind

Satyanarayan, Tim Kraska, Çagatay Demiralp, and César A. Hidalgo. 2019. Sherlock: A Deep Learning Approach to Semantic Data Type Detection. In _KDD_ .
1500–1508.

[22] Hiroshi Iida, Dung Thai, Varun Manjunatha, and Mohit Iyyer. 2021. TABBIE:

Pretrained Representations of Tabular Data. In _NAACL-HLT_ . 3446–3456.

[23] Aamod Khatiwada, Grace Fan, Roee Shraga, Zixuan Chen, Wolfgang Gatter
bauer, Renée J. Miller, and Mirek Riedewald. 2023. SANTOS: Relationship-based
Semantic Table Union Search. In _SIGMOD_ .

[24] Christos Koutras, George Siachamis, Andra Ionescu, Kyriakos Psarakis, Jerry

Brons, Marios Fragkoulis, Christoph Lofi, Angela Bonifati, and Asterios Katsifodimos. 2021. Valentine: Evaluating Matching Techniques for Dataset Discovery.
In _ICDE_ . 468–479.

[25] Oliver Lehmberg and Christian Bizer. 2017. Stitching Web Tables for Improving

Matching Quality. _Proc. VLDB Endow._ 10, 11 (2017), 1502–1513.

[26] Oliver Lehmberg, Dominique Ritze, Robert Meusel, and Christian Bizer. 2016. A

Large Public Corpus of Web Tables containing Time and Context Metadata. In
_WWW (Companion Volume)_ . ACM, 75–76.

[27] Aristotelis Leventidis, Laura Di Rocco, Wolfgang Gatterbauer, Renée J. Miller,

and Mirek Riedewald. 2021. DomainNet: Homograph Detection for Data Lake
Disambiguation. In _EDBT_ . 13–24.

[28] Chen Li, Jiaheng Lu, and Yiming Lu. 2008. Efficient Merging and Filtering

Algorithms for Approximate String Searches. In _ICDE_ . 257–266.




[29] Yuliang Li, Jinfeng Li, Yoshihiko Suhara, AnHai Doan, and Wang-Chiew Tan.

2020. Deep Entity Matching with Pre-Trained Language Models. _PVLDB_ 14, 1
(2020), 50–60.

[30] Yuliang Li, Jinfeng Li, Yoshihiko Suhara, Jin Wang, Wataru Hirota, and Wang
Chiew Tan. 2021. Deep Entity Matching: Challenges and Opportunities. _ACM J._
_Data Inf. Qual._ 13, 1 (2021), 1:1–1:17.

[31] Girija Limaye, Sunita Sarawagi, and Soumen Chakrabarti. 2010. Annotating and

Searching Web Tables Using Entities, Types and Relationships. _Proc. VLDB Endow._
3, 1 (2010), 1338–1347.

[32] Xiao Ling, Alon Y. Halevy, Fei Wu, and Cong Yu. 2013. Synthesizing Union Tables

from the Web. In _IJCAI_ . 2677–2683.

[33] Yinhan Liu, Myle Ott, Naman Goyal, Jingfei Du, Mandar Joshi, Danqi Chen, Omer

Levy, Mike Lewis, Luke Zettlemoyer, and Veselin Stoyanov. 2019. RoBERTa: A
Robustly Optimized BERT Pretraining Approach. _CoRR_ abs/1907.11692 (2019).

[34] Yury A. Malkov and Dmitry A. Yashunin. 2020. Efficient and Robust Approximate

Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs. _IEEE_
_Trans. Pattern Anal. Mach. Intell._ 42, 4 (2020), 824–836.

[35] Christopher D. Manning, Prabhakar Raghavan, and Hinrich Schütze. 2008. _Intro-_

_duction to information retrieval_ . Cambridge University Press.

[36] Suvodeep Mazumdar and Ziqi Zhang. 2016. Visualizing Semantic Table Annota
tions with TableMiner+. In _ISWC_, Vol. 1690.

[37] Renée J. Miller. 2018. Open Data Integration. _Proc. VLDB Endow._ 11, 12 (2018),

2130–2139.

[38] Renée J. Miller, Fatemeh Nargesian, Erkang Zhu, Christina Christodoulakis, Ken Q.

Pu, and Periklis Andritsos. 2018. Making Open Data Transparent: Data Discovery
on Open Data. _IEEE Data Eng. Bull._ 41, 2 (2018), 59–70.

[39] Fatemeh Nargesian, Erkang Zhu, Renée J. Miller, Ken Q. Pu, and Patricia C.

Arocena. 2019. Data Lake Management: Challenges and Opportunities. _Proc._
_VLDB Endow._ 12, 12 (2019), 1986–1989.

[40] Fatemeh Nargesian, Erkang Zhu, Ken Q. Pu, and Renée J. Miller. 2018. Table

Union Search on Open Data. _Proc. VLDB Endow._ 11, 7 (2018), 813–825.

[41] Masayo Ota, Heiko Mueller, Juliana Freire, and Divesh Srivastava. 2020. Data
Driven Domain Discovery for Structured Datasets. _Proc._ _VLDB_ _Endow._ 13, 7
(2020), 953–965.

[42] Nils Reimers and Iryna Gurevych. 2019. Sentence-BERT: Sentence Embeddings

using Siamese BERT-Networks. In _EMNLP_ . Association for Computational Linguistics, 3980–3990.

[43] Aécio S. R. Santos, Aline Bessa, Christopher Musco, and Juliana Freire. 2022. A

Sketch-based Index for Correlated Dataset Search. In _ICDE_ . 2928–2941.

[44] Anish Das Sarma, Lujun Fang, Nitin Gupta, Alon Y. Halevy, Hongrae Lee, Fei Wu,

Reynold Xin, and Cong Yu. 2012. Finding related tables. In _SIGMOD_ . 817–828.

[45] Yoshihiko Suhara, Jinfeng Li, Yuliang Li, Dan Zhang, Çagatay Demiralp, Chen

Chen, and Wang-Chiew Tan. 2022. Annotating Columns with Pre-trained Language Models. In _SIGMOD_ . 1493–1503.

[46] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones,

Aidan N. Gomez, Lukasz Kaiser, and Illia Polosukhin. 2017. Attention is All
you Need. In _NeurIPS_ . 5998–6008.

[47] Petros Venetis, Alon Y. Halevy, Jayant Madhavan, Marius Pasca, Warren Shen,

Fei Wu, Gengxin Miao, and Chung Wu. 2011. Recovering Semantics of Tables on
the Web. _Proc. VLDB Endow._ 4, 9 (2011), 528–538.

[48] Daheng Wang, Prashant Shiralkar, Colin Lockard, Binxuan Huang, Xin Luna

Dong, and Meng Jiang. 2021. TCN: Table Convolutional Network for Web Table
Interpretation. In _WWW_ . 4020–4032.

[49] Jin Wang, Chunbin Lin, and Carlo Zaniolo. 2019. MF-Join: Efficient Fuzzy String

Similarity Join with Multi-level Filtering. In _ICDE_ . 386–397.

[50] Thomas Wolf, Lysandre Debut, Victor Sanh, and et al. 2020. Transformers: State
of-the-Art Natural Language Processing. In _EMNLP_ . 38–45.

[51] Jiacheng Wu, Yong Zhang, Jin Wang, Chunbin Lin, Yingjia Fu, and Chunxiao Xing.

2019. Scalable Metric Similarity Join Using MapReduce. In _ICDE_ . 1662–1665.

[52] Mohamed Yakout, Kris Ganjam, Kaushik Chakrabarti, and Surajit Chaudhuri.

2012. InfoGather: entity augmentation and attribute discovery by holistic matching with web tables. In _SIGMOD_ . ACM, 97–108.

[53] Pengcheng Yin, Graham Neubig, Wen-tau Yih, and Sebastian Riedel. 2020.

TaBERT: Pretraining for Joint Understanding of Textual and Tabular Data. In
_ACL_ . 8413–8426.

[54] Dan Zhang, Yoshihiko Suhara, Jinfeng Li, Madelon Hulsebos, Çagatay Demiralp,

and Wang-Chiew Tan. 2020. Sato: Contextual Semantic Type Detection in Tables.
_PVLDB_ 13, 11 (2020), 1835–1848.

[55] Yi Zhang and Zachary G. Ives. 2020. Finding Related Tables in Data Lakes for

Interactive Data Science. In _SIGMOD_ . 1951–1966.

[56] Ziqi Zhang. 2017. Effective and efficient Semantic Table Interpretation using

TableMiner [+] . _Semantic Web_ 8, 6 (2017), 921–957.

[57] Zixuan Zhao and Raul Castro Fernandez. 2022. Leva: Boosting Machine Learning

Performance with Relational Embedding Data Augmentation. In _SIGMOD_ . 1504–
1517.

[58] Erkang Zhu, Dong Deng, Fatemeh Nargesian, and Renée J. Miller. 2019. JOSIE:

Overlap Set Similarity Search for Finding Joinable Tables in Data Lakes. In
_SIGMOD_ . 847–864.

[59] Erkang Zhu, Fatemeh Nargesian, Ken Q. Pu, and Renée J. Miller. 2016. LSH

Ensemble: Internet-Scale Domain Search. _Proc. VLDB Endow._ 9, 12 (2016), 1185–
1196.

1.00

0.98

0.96

0.94

0.92

0.90



**B** **COMPARING DIFFERENT OPERATORS**

**B.1** **Augmentation Operators**


To find the most effective augmentation operator used in pretraining (Section 3.3) on the SANTOS Small benchmark, we conduct
experiments comparing the MAP@k scores of different op’s, shown
in Figure 12. Specifically, we experiment with augmentation operators at different table levels, including some of the operators listed
in Table 1:

**Cell-Level:**


  - drop_cell: drops a random cell in a column


**Row-Level:**


  - sample_row: samples a random percentage of the rows

  - sample_row_ordered: samples random percentage of the
rows, while preserving the original order of the rows

  - shuffle_row: shuffles the row order


**Column-Level:**


  - shuffle_col: shuffles the column order

  - drop_col: drops a random subset of column

  - drop_nan_col: drops columns consisting mostly of NaN’s

  - drop_num_col: drops a random subset of numeric columns

From this ablation study, we find that the column-level operator
drop_col leads to the highest MAP@k of 98%, and thus conduct the
effectiveness experiments with the drop_col op.


**B.2** **Sampling Methods**


1.00


0.98


0.96


0.94


0.92


0.90


Sampling Methods


**Figure** **13:** **MAP@10** **results** **on** **SANTOS** **Small** **benchmark**
**using different sampling methods.**


We also conduct an empirical study comparing different sampling methods to find the method that best preserves the most
meaningful tokens in table preprocessing. Specifically, we experiment with the following sampling methods, categorized by the
level of the table. Note that all methods preserve the original order
of the tokens/cells/rows, while taking unique samples:

**Column-Based, Token-Level:**


  - head: sample first N tokens

  - random: randomly sample tokens

  - everyN: sample every Nth token

  - uniform: sample most frequently-occurring tokens

  - tfidf_token: sample tokens with highest TF-IDF

  - alphaHead: sample first N tokens sorted alphabetically scores


**Column-Based, Cell-Level:**


  - tfidf_entity: sample cells in a column with highest average
TF-IDF scores over its tokens



![](../images/source-p15-1.png)

**Row-Level:**


  - tfidf_row: samples rows with highest average TF-IDF scores
over tokens in a row

  - row_ordered: sample and serialize tokens in a row

For the design space listed in Section A, we reach the following
conclusions from the results shown in Figure 13:

**Row-ordered vs. column-ordered:** Out of all the sampling methods, the only row-ordered method is “row_ordered" (tfidf_row is
column-ordered but selects cells based on the highest average TFIDF score across the row). The column-ordered methods outperform
row_ordered, with the highest column-ordered method tfidf_entity
achieving a MAP@k of 99.3% while row_ordered has a MAP@k of
97.9%, thus confirming the original hypothesis.

**Token/cell scoring functions:** So far we have experimented with
simple scoring functions (e.g. head, random), with the most complex
scoring function being TF-IDF. However, we can see that the TFIDF-based methods, specifically tfidf_entity performs the best.

**Deterministic** **vs.** **non-deterministic:** All methods except for
“random" are deterministic. Since the best-performing deterministic

method, tfidf_entity, outperforms the non-deterministic method
“random" (which achieves a MAP@k of 97.3%) we conclude that

deterministic methods are more effective.

**Row alignment:** Methods tfidf_row and row-ordered preserve
the row alignment. We can see that column alignment is still more
effective, but this design space requires further experimentation.

All in all, this ablation study on the SANTOS Small benchmark
shows that the sampling method tfidf_entity performs the best, with
a MAP@k of 99.3%. Thus, we conduct our effectiveness experiments
on the SANTOS Small benchmark with tfidf_entity as the sampling
method.


**C** **IN-DEPTH ANALYSIS ON EFFECTIVENESS**


Similar to the in-depth analyses conducted for SANTOS Small
benchmark, shown in Figure 9, we conduct experiments on both
TUS benchmarks to analyze Starmie’s performance compared to
the baselines SATO and Sherlock. With the same three analyses per
benchmark, and the same division of tables into 5 buckets, we first
explore the MAP@k results on the TUS Small benchmark. In Figure
14, Starmie again outperforms the baselines and is robust to data
containing large numbers of columns, rows, and high percentage
of numeric columns. The baselines also show relatively consistent
results across all buckets in the three analyses, which can be attributed to the fact that the TUS Small benchmark is derived from only
10 seed tables, and thus may not exhibit much heterogeneity. This
hypothesis requires further analysis.

Conducting the same analyses on the TUS Large benchmark, we
see in Figure 15 that Starmie also outperforms the baselines and
is consistent across all buckets. On this larger benchmark, even
when the baselines’ MAP@k performance drops as the number of
rows increases or as the percentage of numeric columns increases,
Starmie MAP@k remains consistently high, proving again that
Starmie performs well across tables of various sizes and columns
of different types.



**D** **FULL RESULTS FOR EFFICIENCY**
**EXPERIMENTS**

**D.1** **Efficiency Techniques impact on**
**Performance**


**Table** **8:** **Efficiency** **Techniques’** **impact** **on** **query** **time** **and**
**performance on the SANTOS labeled benchmark**


Method Technique MAP@10 P@10 R@10 Q. Time (sec)


Starmie Linear 0.993 0.984 0.737 96
Pruning 0.993 0.984 0.737 61
LSH Index 0.932 0.780 0.580 12
HNSW Index 0.945 0.810 0.606 4


SATO Linear 0.878 0.806 0.594 252
Pruning 0.878 0.806 0.594 125
LSH Index 0.818 0.712 0.528 89
HNSW Index 0.730 0.520 0.378 69


Sherlock Linear 0.782 0.672 0.493 264
Pruning 0.782 0.672 0.493 145
LSH Index 0.737 0.612 0.449 100
HNSW Index 0.705 0.550 0.406 120


SingleCol Linear 0.891 0.798 0.588 108
Pruning 0.891 0.798 0.588 100
LSH Index 0.801 0.538 0.406 11
HNSW Index 0.803 0.550 0.418 2


As we experiment with different efficiency techniques in Section
5.3, we also explore their effects on not only the runtimes but also
the effectiveness scores. Table 5 explores the different efficiency
techniques for the Starmie method, showing that they lead to great
speedup while preserving the Starmie performance. In Table 8, we
expand on this experiment and apply the efficiency techniques to
other embeddings, specifically those of the baselines SATO, Sherlock, and SingleCol. We see that the Pruning technique speeds up
the query time by 1.1-2X, while consistently preserving the performance scores perfectly. For indexing techniques, LSH index and
HNSW index speed up the query times by 2.6-10X and 2-24X, respectively. Even with the fastest speedup from HNSW index, the
baselines SATO and Sherlock are still slower than Starmie while
having worse performance scores. As expected, SingleCol is faster
as it does not have the cost from the table context. However, even
with the fastest query times from the approximation technique
HNSW index, Starmie still outperforms all baselines.


**D.2** **k-Scalability on WDC Benchmark**


For the scalability experiments, in Section 5.3 we experiment with
the 4 efficiency techniques on Starmie on the SANTOS Large and
WDC benchmarks. In Figure 10(a), we show the experiment on
SANTOS Large as we increase k from 10 to 60. In Figure 16, we show
the same experiment on 1M of the WDC tables. The trends across
both figures are similar, with the HNSW index having the fastest
query time, followed by LSH index, Pruning, then Linear. However
here, HNSW index has a much more impressive performance with
the query time remaining around 250 ms as k increases to 60, which
is 3000X faster than Linear and 400X faster than LSH index. Thus,

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|0.<br>0. MAP@k<br>0.<br>0.<br>0.<br>ATO,|9<br>8<br>7<br>6<br>5<br>(<br>an|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|Col28|Col29|Col30|Col31|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||||||||||||||||||||||||||||||||
||**a)**<br>**  n**<br>**  e**|4-7<br>_ 𝑀_<br>**  -d**<br>**  i**|_ 𝐴𝑃_<br>**  ep**<br>**  al**|8<br> @<br>**  th**<br>**   c**|-1<br>N<br>_𝑘_<br>**   A**<br>**   l**|um<br>**of**<br>**   n**<br>|1<br>ber<br>** di**<br>**   al**<br>**   n**|1-1<br> of<br>** f**<br>**   ys**<br>**   s**|3<br>  Colu<br>** eren**<br>**   es o**<br>**    on**|14-1<br>  mns<br>** t # **<br>**    f** ~~S~~<br>**     he**|6<br> **Co**<br>~~tar~~|1<br>**ls**<br>~~m~~|6-2<br>~~ie~~|0<br>~~**, S**~~|0<br>~~**, S**~~|0<br>~~**, S**~~|3.<br>**b)** <br>|8K-<br>_ 𝑀_<br>|4K<br><br>_ 𝐴𝑃_<br>~~**   erl**~~|4K-4.<br> <br>@_𝑘_ <br>~~**   c**~~|6K<br>4<br>Numb<br>**of d**<br>~~**    as**~~|.6K-4<br>er o<br>** ife**<br>~~**     w**~~|.7K <br> f Ro<br>** re**<br>~~**      v**~~|4.7<br>  ws<br>** nt**<br>~~**      r**~~|K-4<br>**  #**<br>|.7K<br>**   Ro**<br>~~**       h**~~|**   w**<br>~~**       e**~~|.7K<br>**   s**<br>~~**        n**~~|-5K<br>~~**        m**~~|-5K<br>~~**        m**~~|
||**a)**<br>**  n**<br>**  e**|4-7<br>_ 𝑀_<br>**  -d**<br>**  i**|_ 𝐴𝑃_<br>**  ep**<br>**  al**|8<br> @<br>**  th**<br>**   c**|-1<br>N<br>_𝑘_<br>**   A**<br>**   l**|um<br>**of**<br>**   n**<br>|1<br>ber<br>** di**<br>**   al**<br>**   n**|1-1<br> of<br>** f**<br>**   ys**<br>**   s**|3<br>  Colu<br>** eren**<br>**   es o**<br>**    on**|14-1<br>  mns<br>** t # **<br>**    f** ~~S~~<br>**     he**|** T**||<br>|<br>**  m**|<br>**  m**|<br>**  m**|<br>|<br>|<br>** rk**|<br>|||||||||||


|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|0.5<br>0.6<br><br><br>**(c**<br>~~**         of**~~|||||||||||||||||||
|0.5<br>0.6<br><br><br>**(c**<br>~~**         of**~~|**)** <br>~~**          c**~~|_ 𝑀_<br>~~**          l**~~|<br>|0-1<br>P<br>_ 𝐴𝑃_<br>|erc<br> @<br> **n**|1<br>ent<br>_𝑘_**o**<br>**s,**|1-2<br>ag<br>**f**<br>** nu**|2<br>e o<br>** di**<br>** m**|2<br> f Nu<br>** fer**<br>** b**|5-3<br>  m<br>** e**<br>** er**|3<br>  eric<br>** nt**<br>**  of**|3<br>   Co<br>**  %**<br>**   r**|3-5<br>   lum<br>**   Nu**<br>**   ow**|0<br>   ns<br>**   m**<br>**   s,**|5<br>    (%<br>**   . C**<br>**    a**|3-7<br>    )<br>**    ol**<br>**    nd**|1<br>**    s**<br>**     p**|1<br>**    s**<br>**     p**|
|0.5<br>0.6<br><br><br>**(c**<br>~~**         of**~~|**)** <br>~~**          c**~~||||||||||||||||||


















|Starmie SATO Sherlock<br>1.0 1.0 1.0<br>0.9 0.9 0.9<br>0.8 0.8 0.8 MAP@k MAP@k MAP@k<br>0.7 0.7 0.7<br>0.6 0.6 0.6<br>0.5 4-7 8-11 11-13 14-16 16-20 0.5 3.8K-4K 4K-4.6K 4.6K-4.7K 4.7K-4.7K 4.7K-5K 0.5 0-1 11-22 25-33 33-50 53-71<br>Number of Columns Number of Rows Percentage of Numeric Columns (%)<br>(a) 𝑀𝐴𝑃@𝑘of difef rent # Cols (b) 𝑀𝐴𝑃@𝑘of different # Rows (c) 𝑀𝐴𝑃@𝑘of different % Num. Cols<br>re 14: In-depth Analyses of Starmie, SATO, and Sherlock as we vary the number of columns, number of rows, and pe<br>of numerical columns on the TUS Small benchmark.<br>Starmie SATO Sherlock<br>1.0 1.0 1.0<br>0.9 0.9 0.9<br>0.8 0.8 0.8 MAP@k MAP@k MAP@k<br>0.7 0.7 0.7<br>0.6 0.6 0.6<br>0.5 5-11 11-16 17-19 19-22 22-44 0.5 30-500 500-900 1K-3K 3K-4K 4K-5K 0.5 0-0.5 5-10 10-15 17-32 33-78<br>Number of Columns Number of Rows Percentage of Numeric Columns (%)<br>(a) 𝑀𝐴𝑃@𝑘of difef rent # Cols (b) 𝑀𝐴𝑃@𝑘of different # Rows (c) 𝑀𝐴𝑃@𝑘of different % Num. Cols<br>re 15: In-depth Analyses of Starmie, SATO, and Sherlock as we vary the number of columns, number of rows, and pe<br>of numerical columns on the TUS Large benchmark.|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|Col23|Col24|Col25|Col26|Col27|Col28|Col29|Col30|Col31|Col32|Col33|Col34|Col35|Col36|Col37|Col38|Col39|Col40|Col41|Col42|Col43|Col44|Col45|Col46|Col47|Col48|Col49|Col50|Col51|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Starmie<br>SATO<br>Sherlock<br>4-7<br>8-11<br>11-13<br>14-16<br>16-20<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>3.8K-4K<br>4K-4.6K<br>4.6K-4.7K 4.7K-4.7K<br>4.7K-5K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-1<br>11-22<br>25-33<br>33-50<br>53-71<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 14: In-depth Analyses of** ~~Starmie~~~~**, SATO, and Sherlock as we vary the number of colum**~~**ns, number of rows, and pe**<br>** of numerical columns on the TUS Small benchmark.**<br>Starmie<br>SATO<br>Sherlock<br>5-11<br>11-16<br>17-19<br>19-22<br>22-44<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>30-500<br>500-900<br>1K-3K<br>3K-4K<br>4K-5K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-0.5<br>5-10<br>10-15<br>17-32<br>33-78<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 15: In-depth Analyses of** ~~Starmie~~~~**, SATO, and Sherlock as we vary the number of colum**~~**ns, number of rows, and pe**<br>** of numerical columns on the TUS Large benchmark.**||||||||||||||||0.<br>0.<br>0.<br>0.<br><br>MAP@k<br>~~** ATO,**~~|5<br>6<br>7<br>8<br><br>**(**<br>~~**  an**~~|||||||||||||||0.5<br>0.6<br>0.7<br>0.8<br><br>MAP@k<br>**(c**<br>~~**         of**~~|||||||||||||||||||
|Starmie<br>SATO<br>Sherlock<br>4-7<br>8-11<br>11-13<br>14-16<br>16-20<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>3.8K-4K<br>4K-4.6K<br>4.6K-4.7K 4.7K-4.7K<br>4.7K-5K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-1<br>11-22<br>25-33<br>33-50<br>53-71<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 14: In-depth Analyses of** ~~Starmie~~~~**, SATO, and Sherlock as we vary the number of colum**~~**ns, number of rows, and pe**<br>** of numerical columns on the TUS Small benchmark.**<br>Starmie<br>SATO<br>Sherlock<br>5-11<br>11-16<br>17-19<br>19-22<br>22-44<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>30-500<br>500-900<br>1K-3K<br>3K-4K<br>4K-5K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-0.5<br>5-10<br>10-15<br>17-32<br>33-78<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 15: In-depth Analyses of** ~~Starmie~~~~**, SATO, and Sherlock as we vary the number of colum**~~**ns, number of rows, and pe**<br>** of numerical columns on the TUS Large benchmark.**||||||||||||||||0.<br>0.<br>0.<br>0.<br><br>MAP@k<br>~~** ATO,**~~|5<br>6<br>7<br>8<br><br>**(**<br>~~**  an**~~||||||||||||||||||||||||||||||||||
|Starmie<br>SATO<br>Sherlock<br>4-7<br>8-11<br>11-13<br>14-16<br>16-20<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>3.8K-4K<br>4K-4.6K<br>4.6K-4.7K 4.7K-4.7K<br>4.7K-5K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-1<br>11-22<br>25-33<br>33-50<br>53-71<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 14: In-depth Analyses of** ~~Starmie~~~~**, SATO, and Sherlock as we vary the number of colum**~~**ns, number of rows, and pe**<br>** of numerical columns on the TUS Small benchmark.**<br>Starmie<br>SATO<br>Sherlock<br>5-11<br>11-16<br>17-19<br>19-22<br>22-44<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>30-500<br>500-900<br>1K-3K<br>3K-4K<br>4K-5K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-0.5<br>5-10<br>10-15<br>17-32<br>33-78<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 15: In-depth Analyses of** ~~Starmie~~~~**, SATO, and Sherlock as we vary the number of colum**~~**ns, number of rows, and pe**<br>** of numerical columns on the TUS Large benchmark.**||||||||||||||||0.<br>0.<br>0.<br>0.<br><br>MAP@k<br>~~** ATO,**~~|5<br>6<br>7<br>8<br><br>**(**<br>~~**  an**~~||||||||||||||||||||||||||||||||||
|Starmie<br>SATO<br>Sherlock<br>4-7<br>8-11<br>11-13<br>14-16<br>16-20<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>3.8K-4K<br>4K-4.6K<br>4.6K-4.7K 4.7K-4.7K<br>4.7K-5K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-1<br>11-22<br>25-33<br>33-50<br>53-71<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 14: In-depth Analyses of** ~~Starmie~~~~**, SATO, and Sherlock as we vary the number of colum**~~**ns, number of rows, and pe**<br>** of numerical columns on the TUS Small benchmark.**<br>Starmie<br>SATO<br>Sherlock<br>5-11<br>11-16<br>17-19<br>19-22<br>22-44<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>30-500<br>500-900<br>1K-3K<br>3K-4K<br>4K-5K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-0.5<br>5-10<br>10-15<br>17-32<br>33-78<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 15: In-depth Analyses of** ~~Starmie~~~~**, SATO, and Sherlock as we vary the number of colum**~~**ns, number of rows, and pe**<br>** of numerical columns on the TUS Large benchmark.**||**a)**<br>**  n**<br>**  e**|-1<br>_ 𝑀_<br>**  -d**<br>**  i**|_ 𝐴𝑃_<br>**  ep**<br>**  al**|1<br> @<br>**  th**<br>**   c**|-1<br>N<br>_𝑘_<br>**   A**<br>**   l**|6<br>um<br>**of**<br>**   n**<br>|1<br>ber<br>** di**<br>**   al**<br>**   n**|7-1<br> of<br>** f**<br>**   ys**<br>**   s**|9<br>  Colu<br>** eren**<br>**   es o**<br>**    on**|19-2<br>  mns<br>** t # **<br>**    f** ~~S~~<br>**     he**|2<br> **Co**<br>~~tar~~|2<br>**ls**<br>~~m~~|2-4<br>~~ie~~|4<br>~~**, S**~~|4<br>~~**, S**~~|4<br>~~**, S**~~|30<br>**b)** <br>|-5<br>_ 𝑀_<br>|0<br>5<br>_ 𝐴𝑃_<br>~~**   erl**~~|00-9<br> <br>@_𝑘_ <br>~~**   c**~~|00<br>Numb<br>**of d**<br>~~**    as**~~|1K-3<br>er o<br>** ife**<br>~~**     w**~~|K<br> f Ro<br>** re**<br>~~**      v**~~|3<br>  ws<br>** nt**<br>~~**      r**~~|K-4<br>**  #**<br>|K<br>**   Ro**<br>~~**       h**~~|**   w**<br>~~**       e**~~|4K-<br>**   s**<br>~~**        n**~~|5K<br>~~**        m**~~|5K<br>~~**        m**~~|5K<br>~~**        m**~~|**)** <br>~~**          c**~~|_ 𝑀_<br>~~**          l**~~|0<br> <br>|-0.<br>P<br>_ 𝐴𝑃_<br>|5<br>erc<br> @<br> **n**|ent<br>_𝑘_**o**<br>**s,**|-1<br>ag<br>**f**<br>** nu**|e o<br>** di**<br>** m**|1<br> f Nu<br>** fer**<br>** b**|0-1<br>  m<br>** e**<br>** er**|5<br>  eric<br>** nt**<br>**  of**|1<br>   Co<br>**  %**<br>**   r**|7-3<br>   lum<br>**   Nu**<br>**   ow**|2<br>   ns<br>**   m**<br>**   s,**|3<br>    (%<br>**   . C**<br>**    a**|3-7<br>    )<br>**    ol**<br>**    nd**|8<br>**    s**<br>**     p**|**     e**|
|Starmie<br>SATO<br>Sherlock<br>4-7<br>8-11<br>11-13<br>14-16<br>16-20<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>3.8K-4K<br>4K-4.6K<br>4.6K-4.7K 4.7K-4.7K<br>4.7K-5K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-1<br>11-22<br>25-33<br>33-50<br>53-71<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 14: In-depth Analyses of** ~~Starmie~~~~**, SATO, and Sherlock as we vary the number of colum**~~**ns, number of rows, and pe**<br>** of numerical columns on the TUS Small benchmark.**<br>Starmie<br>SATO<br>Sherlock<br>5-11<br>11-16<br>17-19<br>19-22<br>22-44<br>Number of Columns<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>1.0<br>MAP@k<br>**(a)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Cols**<br>30-500<br>500-900<br>1K-3K<br>3K-4K<br>4K-5K<br>Number of Rows<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(b)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent # Rows**<br>0-0.5<br>5-10<br>10-15<br>17-32<br>33-78<br>Percentage of Numeric Columns (%)<br>0.5<br>0.6<br>0.7<br>0.8<br>0.9<br>~~1.0~~<br>MAP@k<br>**(c)**_ 𝑀𝐴𝑃_@_𝑘_**of diferent % Num. Cols**<br>**re 15: In-depth Analyses of** ~~Starmie~~~~**, SATO, and Sherlock as we vary the number of colum**~~**ns, number of rows, and pe**<br>** of numerical columns on the TUS Large benchmark.**||**a)**<br>**  n**<br>**  e**|-1<br>_ 𝑀_<br>**  -d**<br>**  i**|_ 𝐴𝑃_<br>**  ep**<br>**  al**|1<br> @<br>**  th**<br>**   c**|-1<br>N<br>_𝑘_<br>**   A**<br>**   l**|6<br>um<br>**of**<br>**   n**<br>|1<br>ber<br>** di**<br>**   al**<br>**   n**|7-1<br> of<br>** f**<br>**   ys**<br>**   s**|9<br>  Colu<br>** eren**<br>**   es o**<br>**    on**|19-2<br>  mns<br>** t # **<br>**    f** ~~S~~<br>**     he**|** T**||<br>|<br>**  a**|<br>**  ge benc**|<br>**  ge benc**|<br>|<br>|<br>** rk**|<br>||||||||||||||||||||||||||||||





|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||
|||||||


K


|Col1|colu|mns wit|h simila|ri|
|---|---|---|---|---|
||~~the c~~<br>for f<br>|~~ lumns~~<br>air com<br>|~~  by com~~<br> parison<br>|~~   p~~<br>,<br>|
||~~50 so~~<br>We m<br>|~~  that di~~<br> easure<br>|~~erent~~<br>  the qu<br>|~~ m~~<br>   al<br>|
||meas<br>majo|ure how<br>rity sem|likely<br> antic ty|a<br>  p|
||<br>|<br>|<br>|<br>|



**Figure 16: Scalability on 1M WDC tables with varying k’s**


Starmie is generally robust in query time as the number of results
to return increases, and is sped up the most with HNSW index.


**E** **DISCOVERED COLUMN CLUSTERS**


We further inspect the column values within each cluster and find
that Starmie discovers clusters of finer-grained semantic types not
present in the original 78 types. Table 9 shows 3 such example
clusters. The majority types (from the 78 original types) of columns
in the 3 clusters are “type”, “name”, and “artist” respectively. After
inspecting the column values, we can interpret the types of the 3
clusters as names of schools, names of food/grocery stores, and
names of songs. It is difficult to discover such fine-grained types by
existing methods based on supervised classification.

Table 10 shows the full results of column clustering. We use
Sherlock, Sato, Starmie, and its single-column version to generate
the column embeddings. After obtaining the column embeddings,



**F** **FULL RESULTS FOR DATA DISCOVERY FOR**
**ML**


Table 11 shows the full results of the 25 rating prediction tasks
created from 4,130 WDC web tables of ≥50 rows. Each dataset is
split into a training and a testing set at a 4:1 ratio. The baseline
methods are:

**NoJoin:** Train a XGBoost model with numeric and textual features
from the original table _𝑆_ only. We featurize text attributes using
the Sentence Transformers library [42].

**Jaccard:** Perform an equal left-join with a table that contains a
column with the highest Jaccard similarity with any column in
the query table. Namely, given a query table _𝑆_ = { _𝑠_ 1 _, . . .,𝑠𝑛_ } of _𝑛_
non-target columns and a data lake T, we join _𝑆_ with the data lake
table







argmax

_𝑇_ ∈T




max
_𝑠𝑖_ ∈ _𝑆,𝑡_ _𝑗_ ∈ _𝑇_ [(][Jaccard][(] _[𝑠][𝑖][,𝑡]_ _[𝑗]_ [))]



where Jaccard( _𝑠𝑖,𝑡_ _𝑗_ ) is the token-level Jaccard similarity over tokens in query column _𝑠𝑖_ and data lake column _𝑡_ _𝑗_ . Note that we

**Table 9:** **Column clusters discovered by** Starmie **. We show the first 3 values from 3 columns of each cluster. The clusters have finer-grained**
**types (e.g., names of schools, grocery stores, song names) than the original ground truth types (e.g., type, name, artist).**


|1st Column|2nd Column|
|---|---|
|Emerson Elementary School<br>Banneker Elementary School<br>Silver City Elementary School|Choctawhatchee Senior High School<br>Fort Walton Beach High School<br>Ami Kids Emerald Coast|
|People’s Grocery Co-op Exchange<br>Prairieland Market<br>The Merc (Community Mercantile)|Amazing Grains<br>BisMan Community Food Cooperative<br>Bowdon Locker & Grocery|
|I Don’t Give A ...<br>I’m The Kinda<br>I U She|Spoken Intro<br>The Court<br>Maze|



**Table 10: Purity scores of clusters by** Starmie **vs. Sherlock and**
**Sato.**


n_clusters avg. cluster size Purity (%)


Sherlock 2,395 49.84 30.50
Sato 2,456 48.60 37.36
Starmie 2,297 51.96 51.19
Starmie (SingleCol) 9,252 12.90 20.38


exclude “rating” columns from _𝑇_ to avoid any potential label leakage.

**Overlap:** In this baseline, we simply replace Jaccard similarity from
above with the overlap score, i.e., Overlap( _𝑠𝑖,𝑡_ _𝑗_ ) := |tokens( _𝑠𝑖_ ) ∩
tokens( _𝑡_ _𝑗_ )|.

**Starmie:** For Starmie, we use the learned contextualized embeddings for measuring similarities of columns. Since the embeddings
capture the table context of each column, we expect the resulting



data tables to be semantically relevant to the query table. More
formally, let M be the learned column encoder, Starmie joins _𝑆_
with the table



argmax

_𝑇_ ∈T



( max
_𝑠𝑖_ ∈ _𝑆,𝑡_ _𝑗_ ∈ _𝑇_ [(][cos][(M(] _[𝑠][𝑖]_ [)] _[,]_ [ M(] _[𝑡]_ _[𝑗]_ [)))+]



max

_𝑡_ _𝑗_ ∈ _𝑇_ [(][cos][(M(] _[𝑠]_ [target][)] _[,]_ [ M(] _[𝑡]_ _[𝑗]_ [))))] _[.]_


Note that we use the second term with the source target column
_𝑠_ target (i.e., “Rating”) to take into account the similarity between
the target column with columns from the data lake table _𝑇_ .

Lastly, an important implementation detail is to make sure that
the join result has the exact same number of rows with the query
table _𝑆_ . This is done by properly left-joining with the data lake table
_𝑇_ . This is done via the pandas DataFrame command:


# de-duplicate table T on column t_j
T = T.drop_duplicates(subset=[t_j]).set_index(t_j)
# left-join on the column pair (s_i, t_j)
S.join(T, on=s_i)

**Table 11: Detailed MSE scores of 25 regressions tasks with different data discovery methods. The Reduction columns measure**
**the improvement of each method against NoJoin.**


#row (train+test) NoJoin Jaccard Reduction Overlap Reduction Starmie Reduction


200 0.0820 0.0885 -0.0790 0.0862 -0.0508 0.0862 -0.0508
200 0.2360 0.2359 0.0003 0.2368 -0.0033 0.2359 0.0003
200 0.0778 0.0653 0.1604 0.0803 -0.0316 0.0653 0.1604
250 0.0008 0.0008 0.0000 0.0008 0.0000 0.0008 0.0000
644 0.0865 0.0880 -0.0174 0.0880 -0.0174 0.0880 -0.0174
533 0.1065 0.1235 -0.1599 0.1235 -0.1599 0.1235 -0.1599
200 0.1269 0.1313 -0.0349 0.1223 0.0365 0.1223 0.0365
200 0.0236 0.0262 -0.1080 0.0232 0.0179 0.0262 -0.1080
535 0.0487 0.0409 0.1586 0.0409 0.1586 0.0409 0.1586
200 0.1598 0.1544 0.0337 0.1195 0.2520 0.1195 0.2520
200 0.0206 0.0214 -0.0389 0.0214 -0.0389 0.0214 -0.0389
529 0.0566 0.0441 0.2208 0.0441 0.2208 0.0441 0.2208
472 0.1731 0.1355 0.2176 0.1355 0.2176 0.1355 0.2176
200 0.0176 0.0197 -0.1178 0.0197 -0.1178 0.0192 -0.0865
200 0.0381 0.0350 0.0824 0.0381 -0.0001 0.0350 0.0824
200 0.0118 0.0097 0.1779 0.0101 0.1420 0.0092 0.2239
200 0.0515 0.0515 0.0000 0.0515 0.0000 0.0515 0.0000
387 0.0662 0.0655 0.0104 0.0685 -0.0344 0.0655 0.0104
434 0.0988 0.0765 0.2250 0.0765 0.2250 0.0765 0.2250
200 0.0177 0.0177 0.0018 0.0177 0.0018 0.0177 0.0018
200 0.1066 0.1066 0.0000 0.0904 0.1522 0.0129 0.8790
200 0.1064 0.0829 0.2210 0.1026 0.0352 0.0829 0.2210
200 0.1875 0.1929 -0.0285 0.1894 -0.0101 0.1894 -0.0101
300 0.0001 0.0001 0.1302 0.0001 -0.0222 0.0001 0.1302
250 0.1488 0.1077 0.2764 0.1152 0.2261 0.1077 0.2764


AVG 0.0820 0.0753 0.0533 0.0748 0.0480 0.0699 0.1050

