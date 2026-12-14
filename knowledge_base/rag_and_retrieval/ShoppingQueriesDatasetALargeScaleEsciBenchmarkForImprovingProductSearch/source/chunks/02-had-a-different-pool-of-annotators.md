# had a different pool of annotators.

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
