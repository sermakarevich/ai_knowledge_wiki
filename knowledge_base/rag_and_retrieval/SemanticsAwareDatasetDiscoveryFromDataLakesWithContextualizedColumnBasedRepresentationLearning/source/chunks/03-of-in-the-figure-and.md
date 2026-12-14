# of _𝑋_ in the figure) and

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
