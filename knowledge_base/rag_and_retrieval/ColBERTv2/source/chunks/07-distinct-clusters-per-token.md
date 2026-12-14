# Distinct Clusters per Token

# Distinct Clusters per Token



75


50


25


0



(a) Number of distinct tokens
appearing in each cluster.



(b) Number of distinct clusters each token appears in.



Figure 2: Empirical CDFs analyzing semantic properties of MS MARCO token-level embeddings both encoded by ColBERT and randomly generated. The embeddings are partitioned into 2 [18] clusters and correspond to roughly 27,000 distinct tokens.


**A** **Analysis of ColBERT’s Semantic**
**Space**


ColBERT (Khattab and Zaharia, 2020) decomposes
representations and similarity computation at the
token level. Because of this compositional architecture, we hypothesize that ColBERT exhibits a
“lightweight” semantic space: without any special

re-training, vectors corresponding to each sense of
a word would cluster very closely, with only minor
variation due to context.


If this hypothesis is true, we would expect the
embeddings corresponding to each token in the
vocabulary to localize in only a small number of
regions in the embedding space, corresponding
to the contextual “senses” of the token. To validate this hypothesis, we analyze the ColBERT
embeddings corresponding to the tokens in the
MS MARCO Passage Ranking (Nguyen et al.,
2016) collection: we perform _k_ -means clustering
on the nearly 600M embeddings—corresponding
to 27,000 unique tokens—into _k_ = 2 [18] clusters.
As a baseline, we repeat this clustering with random embeddings but keep the true distribution of
tokens. Figure 2 presents empirical cumulative distribution function (eCDF) plots representing the
number of distinct non-stopword tokens appearing in each cluster (2a) and the number of distinct
clusters in which each token appears (2b). [6] Most
tokens appear in a very small fraction of the number of centroids: in particular, we see that roughly
90% of clusters have _≤_ 16 distinct tokens with


6We rank tokens by number of clusters they appear in and
designate the top-1% (under 300) as stopwords.



the ColBERT embeddings, whereas less than 50%
of clusters have _≤_ 16 distinct tokens with the random embeddings. This suggests that the centroids
effectively map the ColBERT semantic space.

Table 6 presents examples to highlight the semantic space captured by the centroids. The most
frequently appearing tokens in cluster #917 relate
to photography; these include, for example, ‘photos’ and ‘photographs’. If we then examine the
additional clusters in which these tokens appear,
we find that there is substantial semantic overlap
between these new clusters (e.g., Photos-Photo,
Photo-Image-Picture) and cluster #917. We observe a similar effect with tokens appearing in cluster #216932, comprising tornado-related terms.

This analysis indicates that cluster centroids can
summarize the ColBERT representations with high
precision. In §3.3, we propose a residual compression mechanism that uses these centroids along
with minor refinements at the dimension level to
efficiently encode late-interaction vectors.


**B** **Impact of Compression**


Our residual compression approach (§3.3) preserves approximately the same quality as the uncompressed embeddings. In particular, when applied to a vanilla ColBERT model on MS MARCO
whose MRR@10 is 36.2% and Recall@50 is
82.1%, the quality of the model with 2-bit compression is 36.2% MRR@10 and 82.3% Recall@50.
With 1-bit compression, the model achieves 35.5%

MRR@10 and 81.6% Recall@50. [7]

We also tested the residual compression approach on late-interaction retrievers that conduct
downstream tasks, namely, ColBERT-QA (Khattab et al., 2021b) for the NaturalQuestions opendomain QA task, and Baleen (Khattab et al., 2021a)
for multi-hop reasoning on HoVer for claim verification. On the NQ dev set, ColBERT-QA’s success@5 (success@20) dropped only marginally
from 75.3% (84.3%) to 74.3% (84.2%) and
its downstream Open-QA answer exact match
dropped from 47.9% to 47.7%, when using 2-bit
compression for retrieval and using the same checkpoints of ColBERT-QA otherwise.


7We contrast this with an early implementation of compression for ColBERT, which used binary representations as
in BPR (Yamada et al., 2021a) without residual centroids,
and achieves 34.8% (35.7%) MRR@10 and 80.5% (81.8%)
Recall@50 with 1-bit (2-bit) binarization. Like the original
ColBERT, this form of compression relied on a separate FAISS
index for candidate generation.

Most Common Clusters Per Token
Cluster ID Most Common Tokens

Token Clusters



‘photos’, ‘photo’, ‘pictures’,
917 ‘photographs’, ‘images’,

‘photography’, ‘photograph’



‘photos’ Photos-Photo, Photos-Pictures-Photo


‘photo’ Photo-Image-Picture, Photo-Picture-Photograph, Photo-Picture-Photography


‘pictures’ Pictures-Picture-Images, Picture-Pictures-Artists, Pictures-Photo-Picture


‘tornado’ Tornado-Hurricane-Storm, Tornadoes-Tornado-Blizzard


‘tornadoes’ Tornadoes-Tornado-Storms, Tornadoes-Tornado-Blizzard, Tornado-Hurricane-Storm


‘storm’ Storm-Storms, Storm-Storms-Weather, Storm-Storms-Tempest



‘tornado’, ‘tornadoes’, ‘storm’
216932

‘hurricane’, ‘storms’



Table 6: Examples of clusters taken from all MS MARCO passages. We present the tokens that appear most
frequently in the selected clusters as well as additional clusters the top tokens appear in.



LoTTE Pooled (dev)


68.0 68.5 69.0 69.5
Success@5



LoTTE Lifestyle (dev)


74.0 74.5 75.0 75.5 76.0
Success@5



250


200


150


100


50



MS MARCO


38.50 38.75 39.00 39.25 39.50 39.75
MRR@10





![](../images/source-p16-1.png)

![](../images/source-p16-2.png)

![](../images/source-p16-3.png)

![](../images/source-p16-4.png)

Figure 3: Latency vs. retrieval quality with varying parameter configurations for three datasets of different collection sizes. We sweep a range of values for the number of centroids per vector (probe), the number of bits used
for residual compression, and the number of candidates. Note that retrieval quality is measured in MRR@10 for
MS MARCO and Success@5 for LoTTE datasets. Results toward the bottom right corner (higher quality, lower
latency) are best.

![](../images/source-p17-1.png)

Words per passage



Similarly, on the HoVer (Jiang et al., 2020) dev
set, Baleen’s retrieval R@100 dropped from 92.2%
to only 90.6% but its sentence-level exact match
remained roughly the same, going from 39.2% to
39.4%. We hypothesize that the supervision methods applied in ColBERTv2 (§3.2) can also be applied to lift quality in downstream tasks by improving the recall of retrieval for these tasks. We leave
such exploration for future work.


**C** **Retrieval Latency**


Figure 3 evaluates the latency of ColBERTv2
across three collections of varying sizes, namely,
MS MARCO, LoTTE Pooled (dev), and LoTTE
Lifestyle (dev), which contain approximately 9M
passages, 2.4M answer posts, and 270k answer
posts, respectively. We average latency across three
runs of the MS MARCO dev set and the LoTTE
“search” queries. Search is executed using a Titan

V GPU on a server with two Intel Xeon Gold 6132
CPUs, each with 28 hardware execution contexts.

The figure varies three settings of ColBERTv2.
In particular, we evaluate indexing with 1-bit and
2-bit encoding (§3.4) and searching by probing the
nearest 1, 2, or 4 centroids to each query vector
(§3.5). When probing probe centroids per vector,
we score either probe _×_ 2 [12] or probe _×_ 2 [14] candidates per query. [8]

To begin with, we notice that the quality reported
on the _x_ -axis varies only within a relatively narrow
range. For instance, the axis ranges from 38.50
through 39.75 for MS MARCO, and all but two of
the cheapest settings score above 39.00. Similarly,
the _y_ -axis varies between approximately 50 milliseconds per query up to 250 milliseconds (mostly
under 150 milliseconds) using our relatively simple
Python-based implementation.

Digging deeper, we see that the best quality
in these metrics can be achieved or approached
closely with around 100 milliseconds of latency
across all three datasets, despite their various sizes
and characteristics, and that 2-bit indexing reliably
outperforms 1-bit indexing but the loss from more
aggressive compression is small.


**D** **LoTTE**


**Domain coverage** Table 9 presents the full distribution of communities in the LoTTE dev dataset.


8These settings are selected based on preliminary exploration of these parameters, which indicated that performance
for larger probe values tends to require scoring a larger number of candidates.



Writing
Recreation
Science
Technology
Lifestyle
Pooled



![](../images/source-p17-2.png)

Figure 5: LoTTE words per query


The topics covered by LoTTE cover a wide range
of linguistic phenomena given the diversity in topics and communities represented. However, since
all posts are submitted by anonymous users we do
not have demographic information regarding the
identify of the contributors. All posts are written
in English.


**Passages** As mentioned in §4, we construct
LoTTE collections by selecting passages from the
StackExchange archive with positive scores. We
remove HTML tags from passages and filter out
empty passages. For each passage we record its
corresponding query and save the query-to-passage
mapping to keep track of the posted answers corresponding to each query.


**Search queries** We construct the list of LoTTE
search queries by drawing from GooAQ queries
that appear in the StackExchange post archive. We
first shuffle the list of GooAQ queries so that in
cases where multiple queries exist for the same
answer passage we randomly select the query to
include in LoTTE rather than always selecting the
first appearing query. We verify that every query
has at least one corresponding answer passage.


**Forum** **queries** For each LoTTE topic and its
constituent communities we first compute the fraction of the total queries attributed to each individual community. We then use this distribution to
construct a truncated query set by selecting the



Figure 4: LoTTE words per passage




[Search] Writing

[Search] Recreation

[Search] Science

[Search] Technology

[Search] Lifestyle

[Search] Pooled

[Forum] Writing

[Forum] Recreation

[Forum] Science

[Forum] Technology

[Forum] Lifestyle

[Forum] Pooled



Words per query

[Search] Writing

[Search] Recreation

[Search] Science

[Search] Technology

[Search] Lifestyle

[Search] Pooled

[Forum] Writing

[Forum] Recreation

[Forum] Science

[Forum] Technology

[Forum] Lifestyle

[Forum] Pooled



![](../images/source-p18-1.png)

Answers per query



Figure 6: LoTTE answers per query


Corpus


LoTTE Search Dev Queries (Success@5)


**Writing** 76.3 47.3 75.7 79.5 78.9 **81.7**
**Recreation** 71.8 56.3 66.1 73.0 70.7 **76.0**
**Science** 71.7 52.2 66.9 67.7 73.4 **74.2**
**Technology** 52.8 35.8 55.7 54.3 56.3 **59.3**
**Lifestyle** 73.1 54.4 69.8 72.4 71.2 **75.8**
**Pooled** 65.4 45.6 63.7 66.4 67.0 **69.3**


LoTTE Forum Dev Queries (Success@5)


**Writing** 75.5 66.2 74.4 75.5 78.1 **80.8**
**Recreation** 69.1 56.6 65.9 69.0 68.9 **71.8**
**Science** 58.2 51.3 56.3 56.7 59.9 **62.6**
**Technology** 39.6 30.7 38.8 39.9 42.1 **45.0**
**Lifestyle** 61.1 48.2 61.8 62.0 61.8 **65.8**
**Pooled** 59.1 47.8 57.4 58.9 60.6 **63.7**


Table 7: Zero-shot evaluation results on the dev sets of
the LoTTE benchmark.


highest ranked queries from each community as
determined by 1) the query scores and 2) the query
view counts. We only use queries which have an
accepted answer. We ensure that each community
contributes at least 50 queries to the truncated set
whenever possible. We set the overall size of the
truncated set to be 2000 queries, though note that
the total can exceed this due to rounding and/or the
minimum per-community query count. We remove
all quotation marks and HTML tags.


**Statistics** Figure 4 plots the number of words
per passage in each LoTTE dev corpus. Figures 5
and 6 plot the number of words and number of
corresponding answer passages respectively per
query, split across search and forum queries.


**Dev Results** Table 7 presents out-of-domain evaluation results on the LoTTE dev queries. Continuing the trend we observed in 5, ColBERTv2 consistently outperforms all other models we tested.



**Licensing** **and** **Anonymity** The original StackExchange post archive is licensed under a Creative Commons BY-SA 4.0 license (sta). Personal
data is removed from the archive before being uploaded, though all posts are public; when we release LoTTE publicly we will include URLs to the
original posts for proper attribution as required by
the license. The GooAQ dataset is licensed under
an Apache license, version 2.0 (Khashabi et al.,
2021). We will also release LoTTE with a CC BYSA 4.0 license. The search queries can be used for
non-commercial research purposes only as per the
GooAQ license.


**E** **Datasets in BEIR**


Table 8 lists the BEIR datasets we used in our evaluation, including their respective license information
as well as the numbers of documents as well as the
number of test set queries. We refer to Thakur et al.
(2021) for a more detailed description of each of
the datasets.

Our Touché evaluation uses an updated version
of the data in BEIR, which we use for evaluating the
models we run (i.e., ColBERTv2 and RocketQAv2)
as well as SPLADEv2.


Dataset License # Passages # Test Queries


ArguAna (Wachsmuth et al., 2018) CC BY 4.0 8674 1406
Climate-Fever (Diggelmann et al., 2020) Not reported 5416593 1535
DBPedia (Auer et al., 2007) CC BY-SA 3.0 4635922 400
FEVER (Thorne et al., 2018) CC BY-SA 3.0
FiQA-2018 (Maia et al., 2018) Not reported 57638 648
HotpotQA (Yang et al., 2018b) CC BY-SA 4.0 5233329 7405
NFCorpus (Boteva et al., 2016) Not reported 3633 323
NQ (Kwiatkowski et al., 2019) CC BY-SA 3.0 2681468 3452

GNU General Public
SCIDOCS (Cohan et al., 2020) 25657 1000

License v3.0

SciFact (Wadden et al., 2020) CC BY-NC 2.0 5183 300
Quora Not reported 522931 10000
Touché-2020 (Bondarenko et al., 2020) CC BY 4.0 382545 49

Dataset License
TREC-COVID (Voorhees et al., 2021) 171332 50

Agreement


Table 8: BEIR dataset information.


We also tested on the Open-QA benchmarks NQ,
TQ, and SQuAD, each of which has approximately
9k dev-set questions and muli-hop HoVer, whose
development set has 4k claims. In the compression
evaluation §B, we used models trained in-domain
on NQ and HoVer, whose training sets contain 79k
and 18k queries, respectively.


**F** **Implementation & Hyperparameters**


We implement ColBERTv2 using Python 3.7,

PyTorch 1.9, and HuggingFace Transformers
4.10 (Wolf et al., 2020), extending the original implementation of ColBERT by Khattab and Zaharia
(2020). We use FAISS 1.7 (Johnson et al., 2019) for

_k_ -means clustering, [9] though unlike ColBERT we
do not use it for nearest-neighbor search. Instead,
we implement our candidate generation mechanism
(§3.5) using PyTorch primitives in Python.

We conducted our experiments on an internal
cluster, typically using up to four 12GB Titan V
GPUs for each of the inference tasks (e.g., indexing, computing distillation scores, and retrieval)
and four 80GB A100 GPUs for training, though
GPUs with smaller RAM can be used via gradient
accumulation. Using this infrastructure, computing
the distillation scores takes under a day, training a
64-way model on MS MARCO for 400,000 steps
takes around five days, and indexing takes approximately two hours. We very roughly estimate an
upper bound total of 20 GPU-months for all experimentation, development, and evaluation performed
for this work over a period of several months.

Like ColBERT, our encoder is a
bert-base-uncased model that is shared
between the query and passage encoders and which
has 110M parameters. We retain the default vector
dimension suggested by Khattab and Zaharia
(2020) and used in subsequent work, namely,
_d_ =128. For the experiments reported in this paper,
we train on MS MARCO training set. We use
simple defaults with limited manual exploration on
the official development set for the learning rate
(10 _[−]_ [5] ), batch size (32 examples), and warm up
(for 20,000 steps) with linear decay.

Hyperparameters corresponding to retrieval are
explored in §C. We default to probe = 2, but
use probe = 4 on the largest datasets, namely,
MS MARCO and Wikipedia. By default we set
candidates = probe _∗_ 2 [12], but for Wikipedia
we set candidates = probe _∗_ 2 [13] and for MS
MARCO we set candidates = probe _∗_ 2 [14] . We
leave extensive tuning of hyperparameters to future
work.

We train on MS MARCO using 64-way tuples
for distillation, sampling them from the top-500
retrieved passages per query. The training set of
MS MARCO contains approximately 800k queries,
though only about 500k have associated labels. We
apply distillation using all 800k queries, where
each training example contains exactly one “positive”, defined as a passage labeled as positive or the
top-ranked passage by the cross-encoder teacher,
irrespective of its label.

We train for 400k steps, initializing from a pre

[9https://github.com/facebookresearch/faiss](https://github.com/facebookresearch/faiss)



finetuned checkpoint using 32-way training examples and 150k steps. To generate the top- _k_ passages per training query, we apply two rounds, following Khattab et al. (2021b). We start from a
model trained with hard triples (akin to Khattab
et al. (2021b)), train with distillation, and then use
the distilled model to retrieve for the second round
of training. Preliminary experiments indicate that
quality has low sensitivity to this initialization and
two-round training, suggesting that both of them
could be avoided to reduce the cost of training.

Unless otherwise stated, the results shown represent a single run. The latency results in §3 are
averages of three runs. To evaluate for Open-QA retrieval, we use evaluation scripts from Khattab et al.
(2021b), which checks if the short answer string
appears in the (titled) Wikipedia passage. This
adapts the DPR (Karpukhin et al., 2020) evaluation
code. [10] We use the preprocessed Wikipedia Dec
2018 dump released by Karpukhin et al. (2020).
For out-of-domain evaluation, we elected to follow Thakur et al. (2021) and set the maximum
document length of ColBERT, RocketQAv2, and
ColBERTv2 to 300 tokens on BEIR and LoTTE.
Formal et al. (2021a) selected maximum sequence
length 256 for SPLADEv2 both on MS MARCO
and on BEIR for both queries and documents, and
we retained this default when testing their system
on LoTTE. Unless otherwise stated, we keep the
default query maximum sequence length for ColBERTv2 and RocketQAv2, which is 32 tokens. For
the ArguAna test in BEIR, as the queries are themselves long documents, we set the maximum query
length used by ColBERTv2 and RocketQAv2 to
300. For Climate-FEVER, as the queries are relatively long sentence claims, we set the maximum
query length used by ColBERTv2 to 64.

We use the open source BEIR implementation [11]

and SPLADEv2 evaluation [12] code as the basis for
our evaluations of SPLADEv2 and ANCE as well
as for BM25 on LoTTE. We use the Anserini (Yang
et al., 2018a) toolkit for BM25 on the Wikipedia
Open-QA retrieval tests as in Khattab et al. (2021b).
We use the implementation developed by the Rock
etQAv2 authors for evaluating RocketQAv2. [13]


[10https://github.com/facebookresearch/DPR/blob/](https://github.com/facebookresearch/DPR/blob/main/dpr/data/qa_validation.py)
[main/dpr/data/qa_validation.py](https://github.com/facebookresearch/DPR/blob/main/dpr/data/qa_validation.py)

[11https://github.com/UKPLab/beir](https://github.com/UKPLab/beir)
[12https://github.com/naver/splade](https://github.com/naver/splade)
[13https://github.com/PaddlePaddle/RocketQA](https://github.com/PaddlePaddle/RocketQA)

Topic Communities # Passages # Search queries # Forum queries



Writing


Recreation


Science


Technology


Lifestyle



ell.stackexchange.com 108143 433 1196
literature.stackexchange.com 4778 7 58
writing.stackexchange.com 29330 23 163
linguistics.stackexchange.com 12302 22 116
worldbuilding.stackexchange.com 122519 12 470


rpg.stackexchange.com 89066 91 621
boardgames.stackexchange.com 20340 67 179
scifi.stackexchange.com 102561 343 852
photo.stackexchange.com 51058 62 350


chemistry.stackexchange.com 39435 245 267
stats.stackexchange.com 144084 137 949
academia.stackexchange.com 76450 66 302
astronomy.stackexchange.com 14580 15 88
earthscience.stackexchange.com 6734 10 50
engineering.stackexchange.com 12064 16 77
datascience.stackexchange.com 23234 15 156
philosophy.stackexchange.com 27061 34 124


superuser.com 418266 441 648
electronics.stackexchange.com 205891 118 314
askubuntu.com 296291 132 480
serverfault.com 323943 148 506
webapps.stackexchange.com 31831 77 55


pets.stackexchange.com 10070 20 87
lifehacks.stackexchange.com 7893 2 50
gardening.stackexchange.com 20601 16 182
parenting.stackexchange.com 18357 10 87
crafts.stackexchange.com 3094 4 50
outdoors.stackexchange.com 13324 16 76
coffee.stackexchange.com 2249 11 50
music.stackexchange.com 47399 65 287
diy.stackexchange.com 82659 135 732
bicycles.stackexchange.com 35567 40 229
mechanics.stackexchange.com 27680 98 246


Table 9: Per-community distribution of LoTTE dev dataset passages and questions.
