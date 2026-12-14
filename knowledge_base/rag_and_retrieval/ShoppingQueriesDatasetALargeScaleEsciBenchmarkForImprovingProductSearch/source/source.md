# Shopping Queries Dataset: A Large-Scale ESCI Benchmark for Improving Product Search
Source: https://arxiv.org/abs/2206.06588
Kind: pdf
Fetched: 2026-12-14T12:57:26.892385+00:00
Tool: pdfparse
Topic: rag_and_retrieval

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


had a different pool of annotators. The information that the annotators could see to assign the output labels was the detail page
of the product, as it appears on www.amazon.com website. Since
there is human annotation involved in the process, the resulting
labels are not perfect and can be noisy. We estimated the accuracy
of the human annotations by randomly sampling 100 cases per
language and carefully inspecting the assigned labels. The overall
agreement is 91%. The majority of the discrepancies (≈50% of them)
are Irrelevant cases that the judges considered valid Substitutes.
We observed some bias in the annotators to be less strict when
applying the definition of Substitute. Only a small percentage of
discrepancies (≈15%) correspond to extreme cases (for e.g., confusions between Exact and Irrelevant), which can be attributed
to annotation mistakes. We know that fine distinction between
E/S/C/I labels can be difficult in cases when the query is ambiguous
or not well specified, or when it comes to determine whether some
aspect of the product not matching the query is fundamental or
not for the customer (i.e., distinguishing between Substitute and
Irrelevant). If we consider a simpler binary distinction between
Exact and Not-Exact (grouping together Substitute, Complement,
and Irrelevant) labels, the agreement between our judgement and
that from the manual annotators increases to _>_ 96%.


**2.3** **Product Description**

Every example in the dataset contains a query–result pair, the gold
E/S/C/I label, and a number of fields that can be used as features to
train classification or ranking models. More concretely, the list of
fields (columns) for each entry are (in this order):

  - example_id: example identifier

  - query: text string representing the customer query

  - query_id: a unique identifier of the query

  - product_id: product identifier, which references a specific
product in the amazon.com site

  - product_title: the title of the product as it appears in the
amazon.com site

  - product_description: the product description field as it appears in the amazon.com site

  - product_bullet_point: the bullet point descriptions of the
product as it appears in the amazon.com site

  - product_brand: string representing the brand of the product

  - product_color: string representing the color of the product,
if applicable

  - product_locale: the locale from which the product is selected
(either US, Spain, or Japan)

  - esci_label: the output label to be predicted (E, S, C, or I)


**2.4** **Splits and Statistics**

The data is stratified by queries in three splits: _training_, _public_ test,
and _private_ test, at 70%, 15%, and 15%, respectively. We propose
three different tasks on the dataset, as described in Section 3, which
are precisely the ones from the Amazon KDD Cup ’22. [2] The training
split is intended for training the classification and ranking systems,
the public test is to be used to tune the models, and the private test
is a held-out split to be used to evaluate only the results.


2https://www.aicrowd.com/challenges/esci-challenge-for-improving-productsearch



Product Search, Benchmark Paper,


We provide two different versions of the dataset, one for Task1
(query-product ranking) and another which is a superset of the first
for Tasks 2 and 3 (multiclass product classification, and product
substitute identification). The larger version of the dataset contains
130,652 unique queries and 2,621,738 judgements, corresponding
each to a (query–result) judgement. The smaller version of the
dataset contains 48,300 unique queries and 1,118,117 rows. The
smaller version is a subset of the larger version where the simpler
queries (in terms of NDCG) are filtered out.

A summary of the Shopping Queries Dataset is given in the Tables 1 and 2 showing the statistics of the small and large version,
respectively. These tables include the number of unique queries,
the number of judgements, and the average number of judgements
per query (i.e., average depth) across the three different locales (languages). Table 3 shows the ESCI distribution of these two versions
of the dataset for only the training and public test set. [3] The class
labels are imbalanced, with label E being the most frequent, and
label C being the least.

Across languages, we can see that the proportion of English
queries (61.8% and 74.5% for the small and large versions, respectively ) is significantly larger than the proportion of Spanish (16.6%
and 11.6%) and Japanese (21.5% and 13.9%) queries. On the contrary, the average number of results per query in English is slightly
smaller than in Spanish and Japanese, which are comparable.

Finally, we can observe that the larger version is an “easier”
dataset than the smaller version, as the proportion of Exact matches
is higher (65.2% vs 43.7%) and the number of results per query is
smaller (20.1 vs 23.2).


**3** **TASKS AND EVALUATION METRICS**

This dataset can aid in building new ranking strategies and simultaneously identify interesting categories of results (i.e., substitutes)
that can be used to improve the customer experience when searching for products. Some of the potential tasks that can performed
using our Shopping Queries Dataset are:


(1) Query-Product Ranking
(2) Multiclass Product Classification
(3) Product Substitute Identification


**3.1** **Task 1: Query-Product Ranking**

Given a user specified query and a list of matched products, the goal
of this task is to rank the products so that the relevant products
are ranked above the non-relevant ones. This is similar to standard information retrieval tasks, but specifically in the context of
product search in e-commerce. The input to this task is a list of
queries and for each query a list of products, with no specific order.
The maximum number of products per query is 40, and at least
one is guaranteed to be non irrelevant (either Exact, Substitute, or
Complement). The products are described by the features explained
in Section 2. The goal is to sort for every query the list of products
in decreasing order of relevance, i.e., first the Exact matches, then
Substitutes, followed by Complements, and Irrelevants at the end.


3We omit any information on the private test set, in the current version of this
paper, as the competition is ongoing at the time of writing it.

Product Search, Benchmark Paper,


The task performance will be evaluated using Normalized Discounted Cumulative Gain (nDCG) [4] [7]. This is a commonly used
relevance metric in the literature. Highly-relevant documents appearing lower in a search results list should be penalized as the
graded relevance is reduced logarithmically proportional to the
position of the result. In our case, we have 4 degrees of relevance
for each query and product pair: Exact, Substitute, Complement,
and Irrelevant, and we set gain values of 1.0, 0.1, 0.01, and 0.0, respectively. Note that there is a corner case where nDCG is not well
defined, i.e., when all results are Irrelevant. This is not possible in
our case since all queries have at least one non irrelevant result.


**3.2** **Task 2: Multiclass Product Classification**

Given a query and a result list of products retrieved for this query,
the goal of this task is to classify each product as being an Exact, Substitute, Complement, or Irrelevant match for the query.
This is a multi-class classification problem. The input is a list of
<query,product> pairs, along with all the product features described

in Section 2. The output is a class label for each of the input pairs.
We use F1 score [5] [17] to evaluate performance of this task. We
decided to use the micro-averaged version across classes, because
the four classes are unbalanced (65.20% Exacts, 21.91% Substitutes,
2.89% Complements and 10.00% Irrelevants) and this metric is robust
for this situation.


**3.3** **Task 3: Product Substitute Identification**

This task will measure the ability of the systems to identify the
substitute products in the list of results for a given query. The
notion of “substitute” is exactly the same as in Task 2. This is a
binary classification task. For each ⟨ query,product ⟩ input pair, the
goal is to assign an output label "Substitute" or "non-Substitute".
Since the goal is to identify positive substitute cases, we will use
the F1 score to evaluate the results.


**4** **EXPERIMENTAL RESULTS**

In this section, we present a first exploration of the tasks defined
on the Shopping Queries Dataset by evaluating standard ranking
and classification approaches as baselines.


**4.1** **Baseline Models**

For the first task (query-product ranking), we propose to use the
MS MARCO Cross-Encoder Information retrieval model [6] [12, 14]
that encodes the query and product titles. We fine-tune the model
on the US part of the training set using the default hyper-parameter
configuration [7], where we set the following parameters for the CrossEncoder model: maximum length=512, activation function=identity,
and number of labels=1 (binary task). For the training hyperparameter configuration, we use MSE loss function, evaluation steps=5000,
warm-up steps=5000, learning rate=7e-6, training epochs=1, and
number of development queries=400.


[4https://en.wikipedia.org/wiki/Discounted_cumulative_gain](https://en.wikipedia.org/wiki/Discounted_cumulative_gain)
[5https://en.wikipedia.org/wiki/F-score](https://en.wikipedia.org/wiki/F-score)
[6https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-12-v2](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-12-v2)
[7https://github.com/UKPLab/sentence-transformers/blob/master/examples/](https://github.com/UKPLab/sentence-transformers/blob/master/examples/training/ms_marco/train_cross-encoder_kd.py)
[training/ms_marco/train_cross-encoder_kd.py](https://github.com/UKPLab/sentence-transformers/blob/master/examples/training/ms_marco/train_cross-encoder_kd.py)



Reddy et al.


For the JP and ES locales, we propose to fine-tune two semantic
search models, one for each locale based on a multilingual MPNet
model [8] [16] that will also map the queries and product title. We
also use the default hyper-parameter configuration [9], with cosine
similarity as the loss function, one training epoch, 100 evaluation
steps, and 200 development queries. For all the locales during training, we map the exact labels to 1.0 and the other labels (substitute,
complement and irrelevant) to 0.0 as a binary task. In addition to
this neural approach, we also experimented with the open search
engine Terrie v5.5 [10] [10], to index the entire product catalog considering the product title. To rank the results, we used the conventional
BM25 model for all three locales together.

For the other two tasks, multiclass product classification and
product substitute identification, we develop a Multilayer Perceptron (MLP) classifier, whose input is the concatenation of the representations provided by BERT multilingual base model [11] [8] for the
query and title of the product. In this approach, the BERT representations are frozen. This approach performs the following steps
(see Figure 1): (1) calculate BERT representation of the query; (2)
calculate BERT representation for product title; (3) concatenate
BERT representation of query and product title; (4) apply a fully
connected layer of 128 neurons (with 10% dropout during training)

[ _trained weights_ ]; (5) apply a classification layer [ _trained weights_ ].
We applied max–pooling to the BERT representations instead of
using the representation of the [CLS] token. For the training hyperparameter configuration, we set 4 epochs and Adam optimizer [9],
with values for epsilon, learning rate and weight decay of 1e-8,
5e-5 and 0.01, respectively.


**4.2** **Results**

Table 4 shows the results of the baselines in the public test set for
the three tasks. Results are also presented broken down by language
(English, Spanish, Japanese) corresponding to the US, ES and JP
locales.

For Task 1, we can see that the neural approach gets a much
better nDCG results than the Terrie-BM25 counterpart (0.852 vs.
0.551). It should be noted that this is not a fair comparison since we
used the default configuration for the Terrie-BM25 approach, which
obtains poor results on Japanese (due to non-Japanese specific preprocessing), thus significantly penalizing the averaged metric across
the overall data. The neural approach obtains nDCG scores in the
interval (0.840, 0.857), which are comparable across languages.

For the other two classification tasks, the BERT-based MLP classifier obtains results that are clearly better for English than for
Spanish and Japanese (e.g., for Task 2, compare the F1 for English
and Spanish, 0.685 vs. 0.580). In the future, we will investigate the
reason(s) for these substantial differences. In Task 3, the results are
still favorable to English but with smaller differences, half the size
compared to the difference seen in Task 2.

In all three tasks, but especially on classification tasks 2 and 3,
we can see that there is a large room for improvement on top of
the baseline models.


[8https://huggingface.co/sentence-transformers/all-mpnet-base-v1](https://huggingface.co/sentence-transformers/all-mpnet-base-v1)
[9https://www.sbert.net/docs/training/overview.html](https://www.sbert.net/docs/training/overview.html)
[10https://github.com/terrier-org/terrier-core](https://github.com/terrier-org/terrier-core)
[11https://huggingface.co/bert-base-multilingual-uncased](https://huggingface.co/bert-base-multilingual-uncased)

Shopping Queries Dataset



Product Search, Benchmark Paper,


**Table 4: nDCG and Micro F1 baselines scores on the public test for all the tasks.**



|Task|Model|Metric|Public Test|English|Spanish|Japanese|
|---|---|---|---|---|---|---|
|**T1**|BM25 (all locales together)<br>Fine-Tuned Cross-Encoder (EN) and MPNet (ES,JP)|nDCG|0.563<br>0.852|0.675<br>0.857|0.697<br>0.849|0.136<br>0.840|
|**T2**|Frozen BERT MLP Classifer|Micro F1|0.656|0.685|0.580|0.595|
|**T3**|Frozen BERT MLP Classifer|Micro F1|0.780|0.795|0.757|0.737|


e-commerce platforms. In _Proceedings of the 13th International Conference on Web_
_Search and Data Mining_ . 7–15.

[2] Payal Bajaj, Daniel Campos, Nick Craswell, Li Deng, Jianfeng Gao, Xiaodong

Liu, Rangan Majumder, Andrew McNamara, Bhaskar Mitra, Tri Nguyen, Mir
Rosenberg, Xia Song, Alina Stoica, Saurabh Tiwary, and Tong Wang. 2016. MS
MARCO: A Human Generated MAchine Reading COmprehension Dataset. [https:](https://doi.org/10.48550/ARXIV.1611.09268)
[//doi.org/10.48550/ARXIV.1611.09268](https://doi.org/10.48550/ARXIV.1611.09268)

[3] Mustafa Bilgic and Paul N. Bennett. 2012. Active Query Selection for Learning

Rankers. In _ACM SIGIR Conference on Research and Development in Information_
_Retrieval_ . [http://www.cs.iit.edu/~ml/pdfs/bilgic-sigir12.pdf](http://www.cs.iit.edu/~ml/pdfs/bilgic-sigir12.pdf)

[4] Nurendra Choudhary, Nikhil Rao, Sumeet Katariya, Karthik Subbian, and Chan
dan K. Reddy. 2022. ANTHEM: Attentive Hyperbolic Entity Model for Product
Search. In _Proceedings_ _of_ _the_ _Fifteenth_ _ACM_ _International_ _Conference_ _on_ _Web_
_Search and Data Mining_ (Virtual Event, AZ, USA) _(WSDM ’22)_ . Association for
Computing Machinery, New York, NY, USA, 161–171. [https://doi.org/10.1145/](https://doi.org/10.1145/3488560.3498456)
[3488560.3498456](https://doi.org/10.1145/3488560.3498456)

[5] Nurendra Choudhary, Nikhil Rao, Karthik Subbian, and Chandan K. Reddy. 2022.

Graph-based Multilingual Language Model: Leveraging Product Relations for
Search Relevance. In _Proceedings of the 21th ACM SIGKDD international conference_
_on_ _knowledge_ _discovery_ _and_ _data_ _mining_ (Washington, DC, USA) _(KDD_ _’22)_ .
Association for Computing Machinery.

[6] Nick Craswell, Bhaskar Mitra, Emine Yilmaz, Daniel Campos, Ellen M Voorhees,

and Ian Soboroff. 2021. TREC deep learning track: Reusable test collections in the
large data regime. In _Proceedings of the 44th International ACM SIGIR Conference_
_on Research and Development in Information Retrieval_ . 2369–2375.

[7] Kalervo Järvelin and Jaana Kekäläinen. 2002. Cumulated gain-based evaluation

of IR techniques. _ACM Transactions on Information Systems_ 20(4) (2002), 422–446.

[8] Jacob Devlin Ming-Wei Chang Kenton and Lee Kristina Toutanova. 2019. BERT:



![](../images/source-p5-1.png)

**Figure 1: MLP classifier whose input is the concatenation of**
**the representations provided by BERT multilingual base for**
**the query and title of the product.**


**5** **CONCLUSION**

In this paper, we introduce the Shopping Queries Dataset, a large–
scale benchmark to improve the state-of-the-art algorithms for ecommerce product search. We first provide details about the dataset
content and its main statistics. Then, we explain three evaluation
tasks, which are the ones proposed in the KDDCup’22 challenge,
and we provide some initial results from various baselines for reference. We hope the release of this dataset will spur research from the
machine learning and data mining communities into developing
scalable and high performing models for product search.


**REFERENCES**

[1] Aman Ahuja, Nikhil Rao, Sumeet Katariya, Karthik Subbian, and Chandan K

Reddy. 2020. Language-agnostic representation learning for product search on



Pre-training of Deep Bidirectional Transformers for Language Understanding. In
_Proceedings of NAACL-HLT_ . 4171–4186.

[9] Diederik P Kingma and Jimmy Ba. 2015. ADAM: A Method for Stochastic
Optimization. In _ICLR (Poster)_ .

[10] Craig Macdonald, Richard McCreadie, Rodrygo LT Santos, and Iadh Ounis. 2012.

From puppy to maturity: Experiences in developing Terrier. _Proc. of OSIR at SIGIR_
(2012), 60–63.

[11] Julian McAuley, Rahul Pandey, and Jure Leskovec. 2015. Inferring networks

of substitutable and complementary products. In _Proceedings of the 21th ACM_
_SIGKDD international conference on knowledge discovery and data mining_ . 785–
794.

[12] Tri Nguyen, Mir Rosenberg, Xia Song, Jianfeng Gao, Saurabh Tiwary, Rangan

Majumder, and Li Deng. 2016. MS MARCO: A human generated machine reading
comprehension dataset. In _CoCo@ NIPS_ .

[13] Andrea Papenmeier, Dagmar Kern, Daniel Hienert, Alfred Sliwa, Ahmet Aker,

and Norbert Fuhr. 2021. Dataset of Natural Language Queries for E-Commerce.
_Proceedings of the 2021 Conference on Human Information Interaction and Retrieval_
(2021).

[14] Nils Reimers and Iryna Gurevych. 2019. Sentence-BERT: Sentence Embeddings

using Siamese BERT-Networks. In _Proceedings of the 2019 Conference on Empirical_
_Methods in Natural Language Processing and the 9th International Joint Conference_
_on Natural Language Processing (EMNLP-IJCNLP)_ . 3982–3992.

[15] Keisuke Sakaguchi, Ronan Le Bras, Chandra Bhagavatula, and Yejin Choi. 2020.

Winogrande: An adversarial winograd schema challenge at scale. In _Proceedings_
_of the AAAI Conference on Artificial Intelligence_, Vol. 34. 8732–8740.

[16] Kaitao Song, Xu Tan, Tao Qin, Jianfeng Lu, and Tie-Yan Liu. 2020. Mpnet:

Masked and permuted pre-training for language understanding. _Advances in_
_Neural Information Processing Systems_ 33 (2020), 16857–16867.

[17] C. J. Van Rijsbergen. 1979. _Information Retrieval_ (2 ed.). Butterworth-Heinemann.

