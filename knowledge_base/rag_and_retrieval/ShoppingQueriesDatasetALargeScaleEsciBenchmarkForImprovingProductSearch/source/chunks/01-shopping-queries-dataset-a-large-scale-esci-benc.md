# **Shopping Queries Dataset: A Large-Scale ESCI Benchmark for** **Improving Product Search**

## **Shopping Queries Dataset: A Large-Scale ESCI Benchmark for** **Improving Product Search**

Chandan K. Reddy, Lluís Màrquez, Fran Valero, Nikhil Rao, Hugo Zaragoza, Sambaran

Bandyopadhyay, Arnab Biswas, Anlu Xing, Karthik Subbian

Amazon, USA
{ckreddy,lluismv,fvalero,nikhilsr,hugzarag,sambarab,abisway,anluxing,ksubbian}@amazon.com

**ABSTRACT**

Improving the quality of search results can significantly enhance
users experience and engagement with search engines. In spite
of several recent advancements in the fields of machine learning
and data mining, correctly classifying items for a particular user
search query has been a long standing challenge, which still has
a large room for improvement. This paper introduces the “Shopping Queries Dataset”, a large dataset of difficult Amazon search
queries and results, publicly released with the aim of fostering
research in improving the quality of search results. The dataset
contains around 130 thousand unique queries and 2.6 million manually labeled (query,product) relevance judgements. The dataset is
multilingual with queries in English, Japanese, and Spanish. The
Shopping Queries Dataset is being used in one of the KDDCup’22
challenges. In this paper, we describe the dataset and present three
evaluation tasks along with baseline results: (i) ranking the results
list, (ii) classifying product results into relevance categories, and
(iii) identifying substitute products for a given query. We anticipate
that this data will become the gold standard for future research in
the topic of product search.

**CCS CONCEPTS**

- **Information systems** → **Retrieval models and ranking** ; _Query_
_representation_ ; • **Applied computing** → **Online shopping** .

**KEYWORDS**

search relevance, querying, e-commerce, semantic matching

**1** **INTRODUCTION**

Improving the relevance of search results can significantly improve
the customer experience and their engagement with search [4].
Despite the recent advancements in the field of machine learning,
correctly classifying items for a particular user search query for
shopping is a challenging problem [5]. The presence of noisy information in the results, the difficulty of understanding the query
intent, and the diversity of the items available are some of the
reasons that contribute to the complexity of this problem.

When developing machine learning models for online shopping
applications, extremely high accuracy in ranking is needed. This
is even more stringent requirement when deploying search in mobile and voice search applications, where even a small number of
irrelevant items can significantly hurt the user experience. Furthermore, the notion of binary relevance limits the customer experience.
Specifically, classifying each product shown in response to a user
query as being relevant or not typically yields results that have a
detrimental effect on user experience. For example, for the query

“iPhone”, would an iPhone charger be relevant, irrelevant, or some
where in between? In fact, many users issue the query “iPhone” to
find and purchase a charger for the iPhone. They simply expect the
search engine to understand their need. For this reason, we break
down relevance into the following four classes which are used to
measure the relevance of items in the search results:

- **Exact (E):** the item is relevant for the query, and satisfies all the
query specifications (e.g., a water bottle matching all attributes
of a query “plastic water bottle 24oz”, such as material and size)

- **Substitute (S):** the item is somewhat relevant, i.e., it fails to fulfill
some aspects of the query but the item can be used as a functional
substitute (e.g., fleece for a “sweater” query)

- **Complement (C):** the item does not fulfill the query, but could
be used in combination with an exact item (e.g., track pants for
“running shoes” query)

- **Irrelevant (I):** the item is irrelevant, or it fails to fulfill a central
aspect of the query (e.g., socks for a “telescope” query, or a wheat
flour bread for a “gluten–free bread” query)

In this paper, we introduce the “Shopping Queries Dataset”, a
large dataset of difficult search queries published with the aim of
fostering research in the area of semantic matching of queries and
products. For each query, the dataset provides a list of up to 40
results, together with their ESCI relevance judgements (Exact, Substitute, Complement, or Irrelevant) indicating the relevance of the
product to the query [11]. Each query-product pair is accompanied by additional information from the Amazon catalog, including:
product title, product description, and additional product related
bullet points. This information is public, as it is displayed at the
Amazon website when searching for those products. The Shopping
Queries Dataset is multilingual, as it contains queries in English,
Japanese, and Spanish [1]. With this data, we propose three different tasks, consisting of: 1) ranking the results list, 2) classifying the
query/product pairs into E, S, C, or I categories, and 3) identifying
substitute products for a given query.

This collection has some characteristics which we think make it
specially interesting for ML research in retrieval and classification.
First, it is derived from real customers searching for real products
online. Second, it provides both breadth (a large number of queries,
in three languages) and depth (≈20 results per query), unlike other
existing large document retrieval collections which tend to provide
either breadth or depth but not both (e.g. MSMarco [2], TRECDL

[6], NLQEC [13]). Third, all results have been manually labeled
with multi-valued relevance labels, describing difference relevance
status (in the context of e-shopping). Fourth, queries have not been
randomly sampled, but rather, subsets of the queries have been
sampled specifically to provide a variety of challenging problems

Product Search, Benchmark Paper,

Reddy et al.

**Table 1: Summary of the Shopping queries dataset for the task 1 (small version): the number of unique queries, the number**
**of judgements, and the average number of judgements per query (Avg. Depth).**

|Col1|Total|Train|Public Test|
|---|---|---|---|
|**Language**|**# Queries**<br>**# Judgements**<br>**Avg. Depth**|**# Queries**<br>**# Judgements**<br>**Avg. Depth**|**# Queries**<br>**# Judgements**<br>**Avg. Depth**|
|English (US)<br>Spanish (ES)<br>Japanese (JP)|29,844<br>601,462<br>20.2<br>8,049<br>218,826<br>27.2<br>10,407<br>297,882<br>28.6|20,888<br>419,730<br>20.1<br>5,632<br>152,917<br>27.2<br>7,284<br>209,091<br>28.7|4,477<br>91,062<br>20.3<br>1,208<br>32,905<br>27.2<br>1,561<br>43,832<br>28.1|
|Overall|48,300<br>1,118,170<br>23.2|33,804<br>781,738<br>23.1|7,246<br>167,799<br>23.2|

**Table** **2:** **Summary** **of** **the** **Shopping** **queries** **dataset** **for** **the** **tasks** **2** **and** **3** **(large** **version):** **the** **number** **of** **unique** **queries,** **the**
**number of judgements, and the average number of judgements per query (Avg. Depth).**

|Col1|Total|Train|Public Test|
|---|---|---|---|
|**Language**|**# Queries**<br>**# Judgements**<br>**Avg. Depth**|**# Queries**<br>**# Judgements**<br>**Avg. Depth**|**# Queries**<br>**# Judgements**<br>**Avg. Depth**|
|English (US)<br>Spanish (ES)<br>Japanese (JP)|97,345<br>1,819,105<br>18.7<br>15,180<br>356,578<br>23.5<br>18,127<br>446,055<br>24.6|68,139<br>1,272,626<br>18.7<br>10,624<br>249,721<br>23.5<br>12,687<br>312,397<br>24.6|14,602<br>274,261<br>18.8<br>2,277<br>53,494<br>23.5<br>2,719<br>66,612<br>24.5|
|Overall|130,652<br>2,621,738<br>20.1|91,450<br>1,834,744<br>20.1|19,598<br>394,367<br>20.1|

**Table 3: ESCI distribution (in %) of the Shopping queries dataset.**

|Col1|Total|Train|Public Test|
|---|---|---|---|
|**Dataset version**|**E**<br>**S**<br>**C**<br>**I**|**E**<br>**S**<br>**C**<br>**I**|**E**<br>**S**<br>**C**<br>**I**|
|**Small**<br>**Large**|43.72<br>34.33<br>5.13<br>16.82<br>65.20<br>21.91<br>2.89<br>10.00|43.64<br>34.28<br>5.19<br>16.89<br>65.21<br>21.89<br>2.91<br>10.00|44.06<br>34.59<br>4.87<br>16.48<br>65.16<br>22.02<br>2.84<br>9.99|

(such as negation, attribute parsing, etc.). Fifth, we also provide
descriptions of the retrieval objects which have categorical and
textual metadata, as well as multiple levels of representation (from
a short title to a long description of the product). Finally, products
are linked to the online Amazon catalog.

**2** **SHOPPING QUERIES DATASET**

The Shopping Queries Dataset is a multilingual large-scale manually
annotated dataset composed of challenging customer queries. The
training dataset contains a list of query-result pairs with annotated
E/S/C/I labels. The data is multilingual, and it includes queries from
English, Japanese, and Spanish languages.

This dataset can serve as a standard benchmark for building
algorithms to measure and improve search quality in the years to
come. The code for the baseline methods is made available at [1] . Note
that the complete dataset will be made available at this repository
after the KDDCup competition is completed.

**2.1** **Query Selection Process**

Most frequent shopping queries are easy to solve with standard
state-of-the-art search engine techniques and result in near-perfect
results. For this reason, a randomly sampled query set would not
be of great interest to the research community. Hence, we had to
develop a methodology to sample _interesting_ or _challenging_ queries,
a difficult and open problem in itself. To achieve this goal, we
explored various sampling strategies to select the ones returning
more mistakes in several of our production baseline models. While
this approach is clearly biased by the selection of baseline models,

[1https://github.com/amazon-research/esci-code](https://github.com/amazon-research/esci-code)

in our experience, it leads to results that are more interesting (i.e.,
harder for many models) than those obtained by using sampling
methods directly tied to the properties of a particular model (such
as those obtained by active learning or adversarial approaches used
to improve model training such as [3, 15]). In the rest of this section,
we provide a brief summary of the selected strategies.

**Behavioral** We use several statistics to sample queries leading to

results or purchases with non-representative click distributions.
**Negations** We use several regular expressions to sample queries

with negations. (for e.g., ‘energy bar without nuts’.)
**Parse Pattern** We use several regular expressions on the parsed

query to sample queries with some linguistic complexity,
such as queries containing quantities, a product type with
an adjective, etc. (for e.g., ’gluten free english biscuits’.)
**Price Pattern** We use several statistics to sample queries leading

to results or purchases with non-representative price distributions.
**Other** We sample queries from a number of random query sam
pling processes, removing those that result in perfect or near
perfect results.
**NLQEC** Queries from the NLQEC dataset [13] with 30 tokens or

less.

**2.2** **Annotation of Relevance Judgements**

Each query–result pair was manually annotated with E/S/C/I labels
by humans trained on the task. A minimum of three annotations
were collected for each pair, and an automatic aggregation mechanism selected the majority vote as the gold label. Each language

Shopping Queries Dataset
