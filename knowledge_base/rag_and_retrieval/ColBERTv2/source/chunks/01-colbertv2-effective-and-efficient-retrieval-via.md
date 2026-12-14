# **ColBERTv2:** **Effective and Efficient Retrieval via Lightweight Late Interaction**

## **ColBERTv2:** **Effective and Efficient Retrieval via Lightweight Late Interaction**



**Keshav Santhanam** _[∗]_

Stanford University


**Christopher Potts**
Stanford University


**Abstract**



**Omar Khattab** _[∗]_

Stanford University



**Jon Saad-Falcon**
Georgia Institute of Technology


**Matei Zaharia**
Stanford University



Neural information retrieval (IR) has greatly
advanced search and other knowledgeintensive language tasks. While many neural
IR methods encode queries and documents
into single-vector representations, late
interaction models produce multi-vector representations at the granularity of each token and
decompose relevance modeling into scalable
token-level computations. This decomposition
has been shown to make late interaction more
effective, but it inflates the space footprint of
these models by an order of magnitude. In this
work, we introduce ColBERTv2, a retriever
that couples an aggressive residual compression mechanism with a denoised supervision
strategy to simultaneously improve the quality
and space footprint of late interaction. We
evaluate ColBERTv2 across a wide range
of benchmarks, establishing state-of-the-art
quality within and outside the training domain
while reducing the space footprint of late
interaction models by 6–10 _×_ .


**1** **Introduction**


Neural information retrieval (IR) has quickly dominated the search landscape over the past 2–3 years,
dramatically advancing not only passage and document search (Nogueira and Cho, 2019) but also
many knowledge-intensive NLP tasks like opendomain question answering (Guu et al., 2020),
multi-hop claim verification (Khattab et al., 2021a),
and open-ended generation (Paranjape et al., 2022).

Many neural IR methods follow a _single-vector_
_similarity_ paradigm: a pretrained language model
is used to encode each query and each document
into a single high-dimensional vector, and relevance is modeled as a simple dot product between
both vectors. An alternative is _late interaction_, introduced in ColBERT (Khattab and Zaharia, 2020),
where queries and documents are encoded at a finergranularity into multi-vector representations, and


_∗_ Equal contribution.



relevance is estimated using rich yet scalable interactions between these two sets of vectors. ColBERT produces an embedding for every token in
the query (and document) and models relevance
as the sum of maximum similarities between each
query vector and all vectors in the document.

By decomposing relevance modeling into tokenlevel computations, late interaction aims to reduce
the burden on the encoder: whereas single-vector
models must capture complex query–document relationships within one dot product, late interaction
encodes meaning at the level of tokens and delegates query–document matching to the interaction mechanism. This added expressivity comes
at a cost: existing late interaction systems impose
an order-of-magnitude larger _space footprint_ than
single-vector models, as they must store billions
of small vectors for Web-scale collections. Considering this challenge, it might seem more fruitful to focus instead on addressing the fragility of
single-vector models (Menon et al., 2022) by introducing new supervision paradigms for negative
mining (Xiong et al., 2020), pretraining (Gao and
Callan, 2021), and distillation (Qu et al., 2021).
Indeed, recent single-vector models with highlytuned supervision strategies (Ren et al., 2021b; Formal et al., 2021a) sometimes perform on-par or
even better than “vanilla” late interaction models,
and it is not necessarily clear whether late interaction architectures—with their fixed token-level
inductive biases—admit similarly large gains from
improved supervision.

In this work, we show that late interaction retrievers naturally produce lightweight token representations that are amenable to efficient storage
off-the-shelf and that they can benefit drastically
from denoised supervision. We couple those in
**ColBERTv2**, [1] a new late-interaction retriever that
employs a simple combination of distillation from


[1Code, models, and LoTTE data are maintained at https:](https://github.com/stanford-futuredata/ColBERT)
[//github.com/stanford-futuredata/ColBERT](https://github.com/stanford-futuredata/ColBERT)

a cross-encoder and hard-negative mining (§3.2)
to boost quality beyond any existing method, and
then uses a _residual compression_ mechanism (§3.3)
to reduce the space footprint of late interaction by
6–10 _×_ while preserving quality. As a result, ColBERTv2 establishes state-of-the-art retrieval quality both _within_ and _outside_ its training domain with
a competitive space footprint with typical singlevector models.


When trained on MS MARCO Passage Ranking, ColBERTv2 achieves the highest MRR@10 of
any standalone retriever. In addition to in-domain
quality, we seek a retriever that generalizes “zeroshot” to domain-specific corpora and long-tail topics, ones that are often under-represented in large
public training sets. To this end, we evaluate ColBERTv2 on a wide array of _out-of-domain_ benchmarks. These include three Wikipedia Open-QA
retrieval tests and 13 diverse retrieval and semanticsimilarity tasks from BEIR (Thakur et al., 2021). In
addition, we introduce a new benchmark, dubbed
**LoTTE**, for Long-Tail Topic-stratified Evaluation
for IR that features 12 domain-specific search
tests, spanning StackExchange communities and
using queries from GooAQ (Khashabi et al., 2021).
LoTTE focuses on relatively long-tail topics in
its passages, unlike the Open-QA tests and many
of the BEIR tasks, and evaluates models on their
capacity to answer natural search queries with a
practical intent, unlike many of BEIR’s semanticsimilarity tasks. On 22 of 28 out-of-domain tests,
ColBERTv2 achieves the highest quality, outperforming the next best retriever by up to 8% relative
gain, while using its compressed representations.


This work makes the following contributions:


1. We propose ColBERTv2, a retriever that combines denoised supervision and residual compression, leveraging the token-level decomposition of late interaction to achieve high
robustness with a reduced space footprint.


2. We introduce LoTTE, a new resource for outof-domain evaluation of retrievers. LoTTE focuses on natural information-seeking queries
over long-tail topics, an important yet understudied application space.


3. We evaluate ColBERTv2 across a wide range
of settings, establishing state-of-the-art quality within and outside the training domain.



**2** **Background & Related Work**


**2.1** **Token-Decomposed Scoring in Neural IR**


Many neural IR approaches encode passages as
a single high-dimensional vector, trading off the
higher quality of cross-encoders for improved efficiency and scalability (Karpukhin et al., 2020;
Xiong et al., 2020; Qu et al., 2021). ColBERT’s (Khattab and Zaharia, 2020) late interaction paradigm addresses this tradeoff by computing multi-vector embeddings and using a scalable “MaxSim” operator for retrieval. Several
other systems leverage multi-vector representations, including Poly-encoders (Humeau et al.,
2020), PreTTR (MacAvaney et al., 2020), and
MORES (Gao et al., 2020), but these target
attention-based re-ranking as opposed to ColBERT’s scalable MaxSim end-to-end retrieval.

ME-BERT (Luan et al., 2021) generates tokenlevel document embeddings similar to ColBERT,
but retains a single embedding vector for queries.
COIL (Gao et al., 2021) also generates token-level
document embeddings, but the token interactions
are restricted to lexical matching between query
and document terms. uniCOIL (Lin and Ma, 2021)
limits the token embedding vectors of COIL to a
single dimension, reducing them to scalar weights
that extend models like DeepCT (Dai and Callan,
2020) and DeepImpact (Mallia et al., 2021). To
produce scalar weights, SPLADE (Formal et al.,
2021b) and SPLADEv2 (Formal et al., 2021a) produce a sparse vocabulary-level vector that retains
the term-level decomposition of late interaction
while simplifying the storage into one dimension
per token. The SPLADE family also piggybacks on
the language modeling capacity acquired by BERT
during pretraining. SPLADEv2 has been shown
to be highly effective, within and across domains,
and it is a central point of comparison in the experiments we report on in this paper.


**2.2** **Vector Compression for Neural IR**


There has been a surge of recent interest in compressing representations for IR. Izacard et al. (2020)
explore dimension reduction, product quantization
(PQ), and passage filtering for single-vector retrievers. BPR (Yamada et al., 2021a) learns to directly
hash embeddings to binary codes using a differentiable tanh function. JPQ (Zhan et al., 2021a) and
its extension, RepCONC (Zhan et al., 2022), use
PQ to compress embeddings, and jointly train the
query encoder along with the centroids produced

by PQ via a ranking-oriented loss.


SDR (Cohen et al., 2021) uses an autoencoder to
reduce the dimensionality of the contextual embeddings used for attention-based re-ranking and then
applies a quantization scheme for further compression. DensePhrases (Lee et al., 2021a) is a system
for Open-QA that relies on a multi-vector encoding of passages, though its search is conducted
at the level of individual vectors and not aggregated with late interaction. Very recently, Lee et al.
(2021b) propose a quantization-aware finetuning
method based on PQ to reduce the space footprint
of DensePhrases. While DensePhrases is effective
at Open-QA, its retrieval quality—as measured by
top-20 retrieval accuracy on NaturalQuestions and
TriviaQA—is competitive with DPR (Karpukhin
et al., 2020) and considerably less effective than
ColBERT (Khattab et al., 2021b).


In this work, we focus on late-interaction retrieval and investigate compression using a residual
compression approach that can be applied off-theshelf to late interaction models, without special
training. We show in Appendix A that ColBERT’s
representations naturally lend themselves to residual compression. Techniques in the family of residual compression are well-studied (Barnes et al.,
1996) and have previously been applied across several domains, including approximate nearest neighbor search (Wei et al., 2014; Ai et al., 2017), neural
network parameter and activation quantization (Li
et al., 2021b,a), and distributed deep learning (Chen
et al., 2018; Liu et al., 2020). To the best of our
knowledge, ColBERTv2 is the first approach to use
residual compression for scalable neural IR.


**2.3** **Improving the Quality of Single-Vector**
**Representations**


Instead of compressing multi-vector representations as we do, much recent work has focused
on improving the quality of single-vector models, which are often very sensitive to the specifics
of supervision. This line of work can be decomposed into three directions: (1) distillation of more
expressive architectures (Hofstätter et al., 2020;
Lin et al., 2020) including explicit denoising (Qu
et al., 2021; Ren et al., 2021b), (2) hard negative
sampling (Xiong et al., 2020; Zhan et al., 2020a,
2021b), and (3) improved pretraining (Gao and
Callan, 2021; O˘guz et al., 2021). We adopt similar
techniques to (1) and (2) for ColBERTv2’s multivector representations (see §3.2).



|score<br>MaxSim MaxSim|Col2|
|---|---|
|**MaxSim**|**MaxSim**|


Figure 1: The late interaction architecture, given a
query and a passage. Diagram from Khattab et al.
(2021b) with permission.


**2.4** **Out-of-Domain Evaluation in IR**


Recent progress in retrieval has mostly focused on
large-data evaluation, where many tens of thousands of annotated training queries are associated
with the test domain, as in MS MARCO or Natural Questions (Kwiatkowski et al., 2019). In these
benchmarks, queries tend to reflect high-popularity
topics like movies and athletes in Wikipedia. In
practice, user-facing IR and QA applications often
pertain to domain-specific corpora, for which little
to no training data is available and whose topics
are under-represented in large public collections.

This out-of-domain regime has received recent
attention with the BEIR (Thakur et al., 2021) benchmark. BEIR combines several existing datasets
into a heterogeneous suite for “zero-shot IR” tasks,
spanning bio-medical, financial, and scientific domains. While the BEIR datasets provide a useful testbed, many capture broad semantic relatedness tasks—like citations, counter arguments, or
duplicate questions–instead of natural search tasks,
or else they focus on high-popularity entities like
those in Wikipedia. In §4, we introduce LoTTE, a
new dataset for out-of-domain retrieval, exhibiting
natural search queries over long-tail topics.


**3** **ColBERTv2**


We now introduce ColBERTv2, which improves

the quality of multi-vector retrieval models (§3.2)
while reducing their space footprint (§3.3).


**3.1** **Modeling**


ColBERTv2 adopts the late interaction architecture
of ColBERT, depicted in Figure 1. Queries and passages are independently encoded with BERT (Devlin et al., 2019), and the output embeddings encoding each token are projected to a lower dimension.
During offline indexing, every passage _d_ in the
corpus is encoded into a set of vectors, and these



![](../images/source-p3-1.png)

vectors are stored. At search time, the query _q_ is
encoded into a multi-vector representation, and its
similarity to a passage _d_ is computed as the summation of query-side “MaxSim” operations, namely,
the largest cosine similarity between each query token embedding and all passage token embeddings:



_j_ (1)



_Sq,d_ =



_N_



_i_ =1



_M_
max



max _j_

_j_ =1 _[Q][i][ ·][ D][T]_



KL-Divergence loss to distill the cross-encoder’s
scores into the ColBERT architecture. We use KLDivergence as ColBERT produces scores (i.e., the
sum of cosine similarities) with a restricted scale,
which may not align directly with the output scores
of the cross-encoder. We also employ in-batch
negatives per GPU, where a cross-entropy loss is
applied to the positive score of each query against
all passages corresponding to other queries in the
same batch. We repeat this procedure once to refresh the index and thus the sampled negatives.


Denoised training with hard negatives has been
positioned in recent work as ways to bridge the
gap between single-vector and interaction-based
models, including late interaction architectures like
ColBERT. Our results in §5 reveal that such supervision can improve multi-vector models dramatically, resulting in state-of-the-art retrieval quality.


**3.3** **Representation**


We hypothesize that the ColBERT vectors cluster

into regions that capture highly-specific token semantics. We test this hypothesis in Appendix A,
where evidence suggests that vectors corresponding to each sense of a word cluster closely, with
only minor variation due to context. We exploit
this regularity with a _residual_ representation that
dramatically reduces the space footprint of late interaction models, completely _off-the-shelf_ without
architectural or training changes. Given a set of
centroids _C_, ColBERTv2 encodes each vector _v_ as
the index of its closest centroid _Ct_ and a _quantized_
vector ˜ _r_ that approximates the residual _r_ = _v −_ _Ct_ .
At search time, we use the centroid index _t_ and
residual ˜ _r_ recover an approximate ˜ _v_ = _Ct_ + ˜ _r_ .

To encode ˜ _r_, we quantize every dimension of _r_
into one or two bits. In principle, our _b_ -bit encoding of _n_ -dimensional vectors needs _⌈_ log _|C|⌉_ + _bn_
bits per vector. In practice, with _n_ = 128, we use
four bytes to capture up to 2 [32] centroids and 16 or
32 bytes (for _b_ = 1 or _b_ = 2) to encode the residual. This total of 20 or 36 bytes per vector contrasts
with ColBERT’s use of 256-byte vector encodings
at 16-bit precision. While many alternatives can be
explored for compression, we find that this simple
encoding largely preserves model quality, while
considerably lowering storage costs against typical 32- or 16-bit precision used by existing late
interaction systems.


This centroid-based encoding can be considered
a natural extension of product quantization to _multi-_



where _Q_ is an matrix encoding the query with _N_
vectors and _D_ encodes the passage with _M_ vectors.
The intuition of this architecture is to align each
query token with the most contextually relevant
passage token, quantify these matches, and combine the partial scores across the query. We refer
to Khattab and Zaharia (2020) for a more detailed
treatment of late interaction.


**3.2** **Supervision**


Training a neural retriever typically requires _posi-_
_tive_ and _negative_ passages for each query in the
training set. Khattab and Zaharia (2020) train
ColBERT using the official _⟨_ q, d [+], d _[−]_ _⟩_ triples
of MS MARCO. For each query, a positive _d_ [+] is
human-annotated, and each negative _d_ _[−]_ is sampled
from unannotated BM25-retrieved passages.

Subsequent work has identified several weaknesses in this standard supervision approach
(see §2.3). Our goal is to adopt a simple, uniform
supervision scheme that selects challenging negatives and avoids rewarding false positives or penalizing false negatives. To this end, we start with
a ColBERT model trained with triples as in Khattab et al. (2021b), using this to index the training
passages with ColBERTv2 compression.

For each training query, we retrieve the top- _k_
passages. We feed each of those query–passage
pairs into a cross-encoder reranker. We use a
22M-parameter MiniLM (Wang et al., 2020) crossencoder trained with distillation by Thakur et al.
(2021). [2] This small model has been shown to exhibit very strong performance while being relatively efficient for inference, making it suitable
for distillation.

We then collect _w_ -way tuples consisting of a
query, a highly-ranked passage (or labeled positive), and one or more lower-ranked passages. In
this work, we use _w_ = 64 passages per example.
Like RocketQAv2 (Ren et al., 2021b), we use a


[2https://huggingface.co/cross-encoder/](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2)
[ms-marco-MiniLM-L-6-v2](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2)

_vector_ representations. Product quantization (Gray,
1984; Jegou et al., 2010) compresses a single vector
by splitting it into small sub-vectors and encoding
each of them using an ID within a codebook. In
our approach, each representation is already a matrix that is naturally divided into a number of small
vectors (one per token). We encode each vector
using its nearest centroid plus a residual. Refer
to Appendix B for tests of the impact of compression on retrieval quality and a comparison with a
baseline compression method for ColBERT akin to
BPR (Yamada et al., 2021b).


**3.4** **Indexing**


Given a corpus of passages, the indexing stage
precomputes all passage embeddings and organizes their representations to support fast nearestneighbor search. ColBERTv2 divides indexing into
three stages, described below.

**Centroid** **Selection.** In the first stage, ColBERTv2 selects a set of cluster centroids _C_ . These
are embeddings that ColBERTv2 uses to support residual encoding (§3.3) and also for nearestneighbor search (§3.5). Standardly, we find that
setting _|C|_ proportionally to the square root of
_n_ embeddings in the corpus works well empirically. [3]

Khattab and Zaharia (2020) only clustered the vectors after computing the representations of all passages, but doing so requires storing them uncompressed. To reduce memory consumption, we apply
_k_ -means clustering to the embeddings produced by
invoking our BERT encoder over only a sample of
all passages, proportional to the square root of the
collection size, an approach we found to perform
well in practice.

**Passage** **Encoding.** Having selected the centroids, we encode every passage in the corpus. This
entails invoking the BERT encoder and compressing the output embeddings as described in §3.3,
assigning each embedding to the nearest centroid
and computing a quantized residual. Once a chunk
of passages is encoded, the _compressed_ representations are saved to disk.

**Index** **Inversion.** To support fast nearestneighbor search, we group the embedding IDs that
correspond to each centroid together, and save this
_inverted list_ to disk. At search time, this allows us
to quickly find token-level embeddings similar to
those in a query.


3We round down to the nearest power of two larger than
16 _×_ ~~_[√]_~~ _n_ embeddings, inspired by FAISS (Johnson et al., 2019).



**3.5** **Retrieval**


Given a query representation _Q_, retrieval starts with
candidate generation. For every vector _Qi_ in the
query, the nearest _n_ probe _≥_ 1 centroids are found.
Using the inverted list, ColBERTv2 identifies the
passage embeddings close to these centroids, decompresses them, and computes their cosine similarity with every query vector. The scores are then
grouped by passage ID for each query vector, and
scores corresponding to the same passage are maxreduced. This allows ColBERTv2 to conduct an
approximate “MaxSim” operation per query vector.
This computes a lower-bound on the true MaxSim
(§3.1) using the embeddings identified via the inverted list, which resembles the approximation explored for scoring by Macdonald and Tonellotto
(2021) but is applied for candidate generation.

These lower bounds are summed across the
query tokens, and the top-scoring _n_ candidate candidate passages based on these approximate scores
are selected for ranking, which loads the complete
set of embeddings of each passage, and conducts
the same scoring function using all embeddings
per document following Equation 1. The result
passages are then sorted by score and returned.


**4** **LoTTE: Long-Tail, Cross-Domain**
**Retrieval Evaluation**


We introduce **LoTTE** (pronounced latte), a new

dataset for **Lo** ng- **T** ail **T** opic-stratified **E** valuation
for IR. To complement the out-of-domain tests of
BEIR (Thakur et al., 2021), as motivated in §2.4,
LoTTE focuses on _natural user queries_ that pertain
to _long-tail topics_, ones that might not be covered
by an entity-centric knowledge base like Wikipedia.
LoTTE consists of 12 test sets, each with 500–2000
queries and 100k–2M passages.

The test sets are explicitly divided by topic, and
each test set is accompanied by a validation set of
_related but disjoint_ queries _and_ passages. We elect
to make the passage texts disjoint to encourage
more realistic out-of-domain transfer tests, allowing for minimal development on related but distinct
topics. The test (and dev) sets include a “pooled”
setting. In the pooled setting, the passages and
queries are aggregated across all test (or dev) topics
to evaluate out-of-domain retrieval across a larger
and more diverse corpus.

Table 1 outlines the composition of LoTTE. We
derive the topics and passage corpora from the
_answer_ _posts_ across various StackExchange fo

Dev Test
Topic Question Set
