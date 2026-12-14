# **Semantics-aware Dataset Discovery from Data Lakes with** **Contextualized Column-based Representation Learning**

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
