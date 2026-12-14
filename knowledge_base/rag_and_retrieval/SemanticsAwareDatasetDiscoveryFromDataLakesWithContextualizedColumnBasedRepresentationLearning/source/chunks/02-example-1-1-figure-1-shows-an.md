# _Example 1.1._ Figure 1 shows an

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
