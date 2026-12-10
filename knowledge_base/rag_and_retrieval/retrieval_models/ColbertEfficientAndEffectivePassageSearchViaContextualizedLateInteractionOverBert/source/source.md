> PDF location: https://arxiv.org/abs/2004.12832 (source.pdf 4.7 MB, too large to copy; see Source field below)
# ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT
Source: https://arxiv.org/abs/2004.12832
Kind: pdf
Fetched: 2026-10-17T08:32:03.060498+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/rag_and_retrieval/research/2026-10-17
Topic: rag_and_retrieval

                                                           ColBERT: Efficient and Effective Passage Search via
                                                               Contextualized Late Interaction over BERT
                                                                            Omar Khattab                                                                                                  Matei Zaharia
                                                                         Stanford University                                                                                         Stanford University
                                                                       okhattab@stanford.edu                                                                                        matei@cs.stanford.edu
                                        ABSTRACT                                                                                                              105             Bag-of-Words (BoW) Model

                                        Recent progress in Natural Language Understanding (NLU) is driv-                                                                      BoW Model with NLU Augmentation




                                                                                                                                         Query Latency (ms)
                                                                                                                                                                              Neural Matching Model                            BERT-large
                                        ing fast-paced advances in Information Retrieval (IR), largely owed                                                   104             Deep Language Model
                                                                                                                                                                                                                         BERT-base
                                        to fine-tuning deep language models (LMs) for document ranking.                                                                       ColBERT (ours)

                                        While remarkably effective, the ranking models based on these LMs                                                     103




arXiv:2004.12832v2 [cs.IR] 4 Jun 2020
                                        increase computational cost by orders of magnitude over prior ap-                                                                                                                 ColBERT (full retrieval)
                                                                                                                                                                                                         fT+ConvKNRM
                                        proaches, particularly as they must feed each query–document pair                                                     102                              Duet
                                                                                                                                                                                                                       ColBERT (re-rank)
                                                                                                                                                                                      doc2query     docTTTTTquery
                                        through a massive neural network to compute a single relevance                                                                    BM25    KNRM          DeepCT

                                        score. To tackle this, we present ColBERT, a novel ranking model                                                      10   1

                                                                                                                                                                       0.15        0.20         0.25         0.30         0.35              0.40
                                        that adapts deep LMs (in particular, BERT) for efficient retrieval.                                                                                            MRR@10
                                        ColBERT introduces a late interaction architecture that indepen-
                                        dently encodes the query and the document using BERT and then                                   Figure 1: Effectiveness (MRR@10) versus Mean Query La-
                                        employs a cheap yet powerful interaction step that models their                                 tency (log-scale) for a number of representative ranking
                                        fine-grained similarity. By delaying and yet retaining this fine-                               models on MS MARCO Ranking [24]. The figure also shows
                                        granular interaction, ColBERT can leverage the expressiveness of                                ColBERT. Neural re-rankers run on top of the official BM25
                                        deep LMs while simultaneously gaining the ability to pre-compute                                top-1000 results and use a Tesla V100 GPU. Methodology and
                                        document representations offline, considerably speeding up query                                detailed results are in §4.
                                        processing. Beyond reducing the cost of re-ranking the documents
                                                                                                                                        to prior learning-to-rank methods that rely on hand-crafted fea-
                                        retrieved by a traditional model, ColBERT’s pruning-friendly in-
                                                                                                                                        tures, these models employ embedding-based representations of
                                        teraction mechanism enables leveraging vector-similarity indexes
                                                                                                                                        queries and documents and directly model local interactions (i.e.,
                                        for end-to-end retrieval directly from a large document collection.
                                                                                                                                        fine-granular relationships) between their contents. Among them,
                                        We extensively evaluate ColBERT using two recent passage search
                                                                                                                                        a recent approach has emerged that fine-tunes deep pre-trained
                                        datasets. Results show that ColBERT’s effectiveness is competitive
                                                                                                                                        language models (LMs) like ELMo [29] and BERT [5] for estimating
                                        with existing BERT-based models (and outperforms every non-
                                                                                                                                        relevance. By computing deeply-contextualized semantic repre-
                                        BERT baseline), while executing two orders-of-magnitude faster
                                                                                                                                        sentations of query–document pairs, these LMs help bridge the
                                        and requiring four orders-of-magnitude fewer FLOPs per query.
                                                                                                                                        pervasive vocabulary mismatch [21, 42] between documents and
                                        ACM Reference format:                                                                           queries [30]. Indeed, in the span of just a few months, a number
                                        Omar Khattab and Matei Zaharia. 2020. ColBERT: Efficient and Effective Pas-                     of ranking models based on BERT have achieved state-of-the-art
                                        sage Search via Contextualized Late Interaction over BERT. In Proceedings                       results on various retrieval benchmarks [3, 18, 25, 39] and have
                                        of Proceedings of the 43rd International ACM SIGIR Conference on Research                       been proprietarily adapted for deployment by Google1 and Bing2 .
                                        and Development in Information Retrieval, Virtual Event, China, July 25–30,                        However, the remarkable gains delivered by these LMs come
                                        2020 (SIGIR ’20), 10 pages.                                                                     at a steep increase in computational cost. Hofstätter et al. [9] and
                                        DOI: 10.1145/3397271.3401075
                                                                                                                                        MacAvaney et al. [18] observe that BERT-based models in the lit-
                                                                                                                                        erature are 100-1000× more computationally expensive than prior
                                                                                                                                        models—some of which are arguably not inexpensive to begin with
                                        1     INTRODUCTION                                                                              [13]. This quality–cost tradeoff is summarized by Figure 1, which
                                        Over the past few years, the Information Retrieval (IR) community                               compares two BERT-based rankers [25, 27] against a representative
                                        has witnessed the introduction of a host of neural ranking models,                              set of ranking models. The figure uses MS MARCO Ranking [24],
                                        including DRMM [7], KNRM [4, 36], and Duet [20, 22]. In contrast                                a recent collection of 9M passages and 1M queries from Bing’s
                                                                                                                                        logs. It reports retrieval effectiveness (MRR@10) on the official
                                        Permission to make digital or hard copies of all or part of this work for personal or           validation set as well as average query latency (log-scale) using a
                                        classroom use is granted without fee provided that copies are not made or distributed           high-end server that dedicates one Tesla V100 GPU per query for
                                        for profit or commercial advantage and that copies bear this notice and the full citation
                                        on the first page. Copyrights for components of this work owned by others than the              neural re-rankers. Following the re-ranking setup of MS MARCO,
                                        author(s) must be honored. Abstracting with credit is permitted. To copy otherwise, or          ColBERT (re-rank), the Neural Matching Models, and the Deep LMs
                                        republish, to post on servers or to redistribute to lists, requires prior specific permission
                                        and/or a fee. Request permissions from permissions@acm.org.
                                                                                                                                        re-rank the MS MARCO’s official top-1000 documents per query.
                                        SIGIR ’20, Virtual Event, China
                                                                                                                                                              1 https://blog.google/products/search/search-language-understanding-bert/
                                        © 2020 Copyright held by the owner/author(s). Publication rights licensed to ACM.
                                        978-1-4503-8016-4/20/07. . . $15.00                                                                  2 https://azure.microsoft.com/en-us/blog/bing-delivers-its-largest-improvement-
                                        DOI: 10.1145/3397271.3401075                                                                    in-search-experience-using-azure-gpus/
               s                                             s                s                                                         s
                                                            MLP
                                                  CNN / Match Kernels / MLP
                                                                                                                                       ∑
                                                    CNN / Match Kernels
                                                                                                                           MaxSim      MaxSim       MaxSim




                                       Document

   Query           Document                             Query                     Query         Document               Query                    Document
(a) Representation-based Similarity   (b) Query-Document Interaction              (c) All-to-all Interaction                (d) Late Interaction
         (e.g., DSSM, SNRM)            (e.g., DRMM, KNRM, Conv-KNRM)                     (e.g., BERT)                     (i.e., the proposed ColBERT)

Figure 2: Schematic diagrams illustrating query–document matching paradigms in neural IR. The figure contrasts existing
approaches (sub-figures (a), (b), and (c)) with the proposed late interaction paradigm (sub-figure (d)).

Other methods, including ColBERT (full retrieval), directly retrieve                   These increasingly expressive architectures are in tension. While
the top-1000 results from the entire collection.                                   interaction-based models (i.e., Figure 2 (b) and (c)) tend to be su-
   As the figure shows, BERT considerably improves search preci-                   perior for IR tasks [8, 21], a representation-focused model—by iso-
sion, raising MRR@10 by almost 7% against the best previous meth-                  lating the computations among q and d—makes it possible to pre-
ods; simultaneously, it increases latency by up to tens of thousands               compute document representations offline [41], greatly reducing
of milliseconds even with a high-end GPU. This poses a challenging                 the computational load per query. In this work, we observe that
tradeoff since raising query response times by as little as 100ms is               the fine-grained matching of interaction-based models and the pre-
known to impact user experience and even measurably diminish                       computation of document representations of representation-based
revenue [17]. To tackle this problem, recent work has started ex-                  models can be combined by retaining yet judiciously delaying the
ploring using Natural Language Understanding (NLU) techniques                      query–document interaction. Figure 2 (d) illustrates an architec-
to augment traditional retrieval models like BM25 [32]. For exam-                  ture that precisely does so. As illustrated, every query embedding
ple, Nogueira et al. [26, 28] expand documents with NLU-generated                  interacts with all document embeddings via a MaxSim operator,
queries before indexing with BM25 scores and Dai & Callan [2] re-                  which computes maximum similarity (e.g., cosine similarity), and
place BM25’s term frequency with NLU-estimated term importance.                    the scalar outputs of these operators are summed across query
Despite successfully reducing latency, these approaches generally                  terms. This paradigm allows ColBERT to exploit deep LM-based
reduce precision substantially relative to BERT.                                   representations while shifting the cost of encoding documents of-
   To reconcile efficiency and contextualization in IR, we propose                 fline and amortizing the cost of encoding the query once across
ColBERT, a ranking model based on contextualized late interac-                     all ranked documents. Additionally, it enables ColBERT to lever-
tion over BERT. As the name suggests, ColBERT proposes a novel                     age vector-similarity search indexes (e.g., [1, 15]) to retrieve the
late interaction paradigm for estimating relevance between a query                 top-k results directly from a large document collection, substan-
q and a document d. Under late interaction, q and d are separately                 tially improving recall over models that only re-rank the output of
encoded into two sets of contextual embeddings, and relevance is                   term-based retrieval.
evaluated using cheap and pruning-friendly computations between                        As Figure 1 illustrates, ColBERT can serve queries in tens or
both sets—that is, fast computations that enable ranking without                   few hundreds of milliseconds. For instance, when used for re-
exhaustively evaluating every possible candidate.                                  ranking as in “ColBERT (re-rank)”, it delivers over 170× speedup
   Figure 2 contrasts our proposed late interaction approach with                  (and requires 14,000× fewer FLOPs) relative to existing BERT-based
existing neural matching paradigms. On the left, Figure 2 (a) illus-               models, while being more effective than every non-BERT baseline
trates representation-focused rankers, which independently compute                 (§4.2 & 4.3). ColBERT’s indexing—the only time it needs to feed
an embedding for q and another for d and estimate relevance as                     documents through BERT—is also practical: it can index the MS
a single similarity score between two vectors [12, 41]. Moving to                  MARCO collection of 9M passages in about 3 hours using a single
the right, Figure 2 (b) visualizes typical interaction-focused rankers.            server with four GPUs (§4.5), retaining its effectiveness with a space
Instead of summarizing q and d into individual embeddings, these                   footprint of as little as few tens of GiBs. Our extensive ablation
rankers model word- and phrase-level relationships across q and d                  study (§4.4) shows that late interaction, its implementation via
and match them using a deep neural network (e.g., with CNNs/MLPs                   MaxSim operations, and crucial design choices within our BERT-
[22] or kernels [36]). In the simplest case, they feed the neural net-             based encoders are all essential to ColBERT’s effectiveness.
work an interaction matrix that reflects the similiarity between                       Our main contributions are as follows.
every pair of words across q and d. Further right, Figure 2 (c) illus-
                                                                                        (1) We propose late interaction (§3.1) as a paradigm for efficient
trates a more powerful interaction-based paradigm, which models
                                                                                            and effective neural ranking.
the interactions between words within as well as across q and d at
                                                                                        (2) We present ColBERT (§3.2 & 3.3), a highly-effective model
the same time, as in BERT’s transformer architecture [25].
                                                                                            that employs novel BERT-based query and document en-
                                                                                            coders within the late interaction paradigm.
    (3) We show how to leverage ColBERT both for re-ranking on
                                                                                                                 score
        top of a term-based retrieval model (§3.5) and for searching
        a full collection using vector similarity indexes (§3.6).
    (4) We evaluate ColBERT on MS MARCO and TREC CAR, two                             MaxSim          MaxSim                MaxSim
        recent passage search collections.




                                                                                                                                           Offline Indexing
                                                                             Query Encoder, fQ              Document Encoder, fD
2   RELATED WORK
Neural Matching Models. Over the past few years, IR researchers
have introduced numerous neural architectures for ranking. In                      Query                          Document
this work, we compare against KNRM [4, 36], Duet [20, 22], Con-
vKNRM [4], and fastText+ConvKNRM [10]. KNRM proposes a                   Figure 3: The general architecture of ColBERT given a query
differentiable kernel-pooling technique for extracting matching          q and a document d.
signals from an interaction matrix, while Duet combines signals
from exact-match-based as well as embedding-based similarities
for ranking. Introduced in 2018, ConvKNRM learns to match n-
                                                                         they generally achieve significantly smaller speedups than our re-
grams in the query and the document. Lastly, fastText+ConvKNRM
                                                                         designed architecture for IR, due to their generic nature, and more
(abbreviated fT+ConvKNRM) tackles the absence of rare words
                                                                         aggressive optimizations often come at the cost of lower quality.
from typical word embeddings lists by adopting sub-word token
                                                                            Efficient NLU-based Models. Recently, a direction emerged
embeddings.
                                                                         that employs expensive NLU computation offline. This includes
   In 2018, Zamani et al. [41] introduced SNRM, a representation-
                                                                         doc2query [28] and DeepCT [2]. The doc2query model expands
focused IR model that encodes each query and each document as
                                                                         each document with a pre-defined number of synthetic queries
a single, sparse high-dimensional vector of “latent terms”. By pro-
                                                                         queries generated by a seq2seq transformer model that is trained to
ducing a sparse-vector representation for each document, SNRM
                                                                         generate queries given a document. It then relies on a BM25 index
is able to use a traditional IR inverted index for representing docu-
                                                                         for retrieval from the (expanded) documents. DeepCT uses BERT
ments, allowing fast end-to-end retrieval. Despite highly promising
                                                                         to produce the term frequency component of BM25 in a context-
results and insights, SNRM’s effectiveness is substantially outper-
                                                                         aware manner, essentially representing a feasible realization of the
formed by the state of the art on the datasets with which it was
                                                                         term-independence assumption with neural networks [23]. Lastly,
evaluated (e.g., see [18, 38]). While SNRM employs sparsity to al-
                                                                         docTTTTTquery [26] is identical to doc2query except that it fine-
low using inverted indexes, we relax this assumption and compare
                                                                         tunes a pre-trained model (namely, T5 [31]) for generating the
a (dense) BERT-based representation-focused model against our
                                                                         predicted queries.
late-interaction ColBERT in our ablation experiments in §4.4. For a
                                                                            Concurrently with our drafting of this paper, Hofstätter et al. [11]
detailed overview of existing neural ranking models, we refer the
                                                                         published their Transformer-Kernel (TK) model. At a high level, TK
readers to two recent surveys of the literature [8, 21].
                                                                         improves the KNRM architecture described earlier: while KNRM
   Language Model Pretraining for IR. Recent work in NLU
                                                                         employs kernel pooling on top of word-embedding-based inter-
emphasizes the importance pre-training language representation
                                                                         action, TK uses a Transformer [34] component for contextually
models in an unsupervised fashion before subsequently fine-tuning
                                                                         encoding queries and documents before kernel pooling. TK estab-
them on downstream tasks. A notable example is BERT [5], a bi-
                                                                         lishes a new state-of-the-art for non-BERT models on MS MARCO
directional transformer-based language model whose fine-tuning
                                                                         (Dev); however, the best non-ensemble MRR@10 it achieves is 31%
advanced the state of the art on various NLU benchmarks. Nogueira et
                                                                         while ColBERT reaches up to 36%. Moreover, due to indexing docu-
al. [25], MacAvaney et al. [18], and Dai & Callan [3] investigate
                                                                         ment representations offline and employing a MaxSim-based late
incorporating such LMs (mainly BERT, but also ELMo [29]) on dif-
                                                                         interaction mechanism, ColBERT is much more scalable, enabling
ferent ranking datasets. As illustrated in Figure 2 (c), the common
                                                                         end-to-end retrieval which is not supported by TK.
approach (and the one adopted by Nogueira et al. on MS MARCO
and TREC CAR) is to feed the query–document pair through BERT
and use an MLP on top of BERT’s [CLS] output token to produce a          3    COLBERT
relevance score. Subsequent work by Nogueira et al. [27] introduced      ColBERT prescribes a simple framework for balancing the quality
duoBERT, which fine-tunes BERT to compare the relevance of a             and cost of neural IR, particularly deep language models like BERT.
pair of documents given a query. Relative to their single-document       As introduced earlier, delaying the query–document interaction can
BERT, this gives duoBERT a 1% MRR@10 advantage on MS MARCO               facilitate cheap neural re-ranking (i.e., through pre-computation)
while increasing the cost by at least 1.4×.                              and even support practical end-to-end neural retrieval (i.e., through
   BERT Optimizations. As discussed in §1, these LM-based                pruning via vector-similarity search). ColBERT addresses how to
rankers can be highly expensive in practice. While ongoing ef-           do so while still preserving the effectiveness of state-of-the-art
forts in the NLU literature for distilling [14, 33], compressing [40],   models, which condition the bulk of their computations on the
and pruning [19] BERT can be instrumental in narrowing this gap,         joint query–document pair.
   Even though ColBERT’s late-interaction framework can be ap-              deep transformer architecture, which computes a contextualized
plied to a wide variety of architectures (e.g., CNNs, RNNs, trans-          representation of each token.
formers, etc.), we choose to focus this work on bi-directional transformer-     We denote the padding with masked tokens as query augmen-
based encoders (i.e., BERT) owing to their state-of-the-art effective-      tation, a step that allows BERT to produce query-based embeddings
ness yet very high computational cost.                                      at the positions corresponding to these masks. Query augmentation
                                                                            is intended to serve as a soft, differentiable mechanism for learning
                                                                            to expand queries with new terms or to re-weigh existing terms
3.1 Architecture                                                            based on their importance for matching the query. As we show in
Figure 3 depicts the general architecture of ColBERT, which com-            §4.4, this operation is essential for ColBERT’s effectiveness.
prises: (a) a query encoder fQ , (b) a document encoder f D , and (c)           Given BERT’s representation of each token, our encoder passes
the late interaction mechanism. Given a query q and document d,             the contextualized output representations through a linear layer
fQ encodes q into a bag of fixed-size embeddings Eq while f D en-           with no activations. This layer serves to control the dimension
codes d into another bag Ed . Crucially, each embeddings in Eq and          of ColBERT’s embeddings, producing m-dimensional embeddings
Ed is contextualized based on the other terms in q or d, respectively.      for the layer’s output size m. As we discuss later in more detail,
We describe our BERT-based encoders in §3.2.                                we typically fix m to be much smaller than BERT’s fixed hidden
   Using Eq and Ed , ColBERT computes the relevance score be-               dimension.
tween q and d via late interaction, which we define as a summation              While ColBERT’s embedding dimension has limited impact on
of maximum similarity (MaxSim) operators. In particular, we find            the efficiency of query encoding, this step is crucial for controlling
the maximum cosine similarity of each v ∈ Eq with vectors in Ed ,           the space footprint of documents, as we show in §4.5. In addition, it
and combine the outputs via summation. Besides cosine, we also              can have a significant impact on query execution time, particularly
evaluate squared L2 distance as a measure of vector similarity. In-         the time taken for transferring the document representations onto
tuitively, this interaction mechanism softly searches for each query        the GPU from system memory (where they reside before processing
term tq —in a manner that reflects its context in the query—against         a query). In fact, as we show in §4.2, gathering, stacking, and
the document’s embeddings, quantifying the strength of the “match”          transferring the embeddings from CPU to GPU can be the most
via the largest similarity score between tq and a document term td .        expensive step in re-ranking with ColBERT. Finally, the output
Given these term scores, it then estimates the document relevance           embeddings are normalized so each has L2 norm equal to one.
by summing the matching evidence across all query terms.                    The result is that the dot-product of any two embeddings becomes
   While more sophisticated matching is possible with other choices         equivalent to their cosine similarity, falling in the [−1, 1] range.
such as deep convolution and attention layers (i.e., as in typical              Document Encoder. Our document encoder has a very similar
interaction-focused models), a summation of maximum similarity              architecture. We first segment a document d into its constituent to-
computations has two distinctive characteristics. First, it stands          kens d 1d 2 ...dm , to which we prepend BERT’s start token [CLS] fol-
out as a particularly cheap interaction mechanism, as we examine            lowed by our special token [D] that indicates a document sequence.
its FLOPs in §4.2. Second, and more importantly, it is amenable             Unlike queries, we do not append [mask] tokens to documents. Af-
to highly-efficient pruning for top-k retrieval, as we evaluate in          ter passing this input sequence through BERT and the subsequent
§4.3. This enables using vector-similarity algorithms for skipping          linear layer, the document encoder filters out the embeddings corre-
documents without materializing the full interaction matrix or even         sponding to punctuation symbols, determined via a pre-defined list.
considering each document in isolation. Other cheap choices (e.g.,          This filtering is meant to reduce the number of embeddings per doc-
a summation of average similarity scores, instead of maximum) are           ument, as we hypothesize that (even contextualized) embeddings
possible; however, many are less amenable to pruning. In §4.4, we           of punctuation are unnecessary for effectiveness.
conduct an extensive ablation study that empirically verifies the ad-           In summary, given q = q 0q 1 ...ql and d = d 0d 1 ...dn , we compute
vantage of our MaxSim-based late interaction against alternatives.          the bags of embeddings Eq and Ed in the following manner, where
                                                                            # refers to the [mask] tokens:

3.2    Query & Document Encoders
Prior to late interaction, ColBERT encodes each query or document
                                                                                Eq := Normalize( CNN( BERT(“[Q]q 0q 1 ...ql ##...#”) ) )        (1)
into a bag of embeddings, employing BERT-based encoders. We
share a single BERT model among our query and document en-                     Ed := Filter( Normalize( CNN( BERT(“[D]d 0d 1 ...dn ”) ) ) )     (2)
coders but distinguish input sequences that correspond to queries
and documents by prepending a special token [Q] to queries and
another token [D] to documents.                                              3.3    Late Interaction
   Query Encoder. Given a textual query q, we tokenize it into its           Given the representation of a query q and a document d, the rel-
BERT-based WordPiece [35] tokens q 1q 2 ...ql . We prepend the token         evance score of d to q, denoted as Sq,d , is estimated via late in-
[Q] to the query. We place this token right after BERT’s sequence-           teraction between their bags of contextualized embeddings. As
start token [CLS]. If the query has fewer than a pre-defined number          mentioned before, this is conducted as a sum of maximum sim-
of tokens Nq , we pad it with BERT’s special [mask] tokens up                ilarity computations, namely cosine similarity (implemented as
to length Nq (otherwise, we truncate it to the first Nq tokens).             dot-products due to the embedding normalization) or squared L2
This padded sequence of input tokens is then passed into BERT’s              distance.
                                                                                  (unlike our approach in §3.6). To begin with, our query serving sub-
                                Õ                                                 system loads the indexed documents representations into memory,
                   Sq,d :=                   max Eqi · ETd                  (3)   representing each document as a matrix of embeddings.
                                           j ∈[ |E |]      j
                                               d
                             i ∈[ |Eq |]
                                                                                      Given a query q, we compute its bag of contextualized embed-
   ColBERT is differentiable end-to-end. We fine-tune the BERT                    dings Eq (Equation 1) and, concurrently, gather the document repre-
encoders and train from scratch the additional parameters (i.e., the              sentations into a 3-dimensional tensor D consisting of k document
linear layer and the [Q] and [D] markers’ embeddings) using the                   matrices. We pad the k documents to their maximum length to
Adam [16] optimizer. Notice that our interaction mechanism has                    facilitate batched operations, and move the tensor D to the GPU’s
no trainable parameters. Given a triple hq, d + , d − i with query q,             memory. On the GPU, we compute a batch dot-product of Eq and
positive document d + and negative document d − , ColBERT is used                 D, possibly over multiple mini-batches. The output materializes a
to produce a score for each document individually and is optimized                3-dimensional tensor that is a collection of cross-match matrices
via pairwise softmax cross-entropy loss over the computed scores                  between q and each document. To compute the score of each docu-
of d + and d − .                                                                  ment, we reduce its matrix across document terms via a max-pool
                                                                                  (i.e., representing an exhaustive implementation of our MaxSim
3.4    Offline Indexing: Computing & Storing                                      computation) and reduce across query terms via a summation. Fi-
                                                                                  nally, we sort the k documents by their total scores.
       Document Embeddings
                                                                                      Relative to existing neural rankers (especially, but not exclu-
By design, ColBERT isolates almost all of the computations between                sively, BERT-based ones), this computation is very cheap that, in
queries and documents, largely to enable pre-computing document                   fact, its cost is dominated by the cost of gathering and transferring
representations offline. At a high level, our indexing procedure is               the pre-computed embeddings. To illustrate, ranking k documents
straight-forward: we proceed over the documents in the collection                 via typical BERT rankers requires feeding BERT k different inputs
in batches, running our document encoder f D on each batch and                    each of length l = |q| + |di | for query q and documents di , where
storing the output embeddings per document. Although indexing                     attention has quadratic cost in the length of the sequence. In con-
a set of documents is an offline process, we incorporate a few                    trast, ColBERT feeds BERT only a single, much shorter sequence of
simple optimizations for enhancing the throughput of indexing. As                 length l = |q|. Consequently, ColBERT is not only cheaper, it also
we show in §4.5, these optimizations can considerably reduce the                  scales much better with k as we examine in §4.2.
offline cost of indexing.
   To begin with, we exploit multiple GPUs, if available, for faster              3.6     End-to-end Top-k Retrieval with ColBERT
encoding of batches of documents in parallel. When batching, we
                                                                                  As mentioned before, ColBERT’s late-interaction operator is specifi-
pad all documents to the maximum length of a document within
                                                                                  cally designed to enable end-to-end retrieval from a large collection,
the batch.3 To make capping the sequence length on a per-batch
                                                                                  largely to improve recall relative to term-based retrieval approaches.
basis more effective, our indexer proceeds through documents in
                                                                                  This section is concerned with cases where the number of docu-
groups of B (e.g., B = 100,000) documents. It sorts these documents
                                                                                  ments to be ranked is too large for exhaustive evaluation of each
by length and then feeds batches of b (e.g., b = 128) documents of
                                                                                  possible candidate document, particularly when we are only inter-
comparable length through our encoder. This length-based bucket-
                                                                                  ested in the highest scoring ones. Concretely, we focus here on
ing is sometimes refered to as a BucketIterator in some libraries
                                                                                  retrieving the top-k results directly from a large document collec-
(e.g., allenNLP). Lastly, while most computations occur on the GPU,
                                                                                  tion with N (e.g., N = 10, 000, 000) documents, where k  N .
we found that a non-trivial portion of the indexing time is spent on
                                                                                     To do so, we leverage the pruning-friendly nature of the MaxSim
pre-processing the text sequences, primarily BERT’s WordPiece to-
                                                                                  operations at the backbone of late interaction. Instead of apply-
kenization. Exploiting that these operations are independent across
                                                                                  ing MaxSim between one of the query embeddings and all of one
documents in a batch, we parallelize the pre-processing across the
                                                                                  document’s embeddings, we can use fast vector-similarity data
available CPU cores.
                                                                                  structures to efficiently conduct this search between the query
   Once the document representations are produced, they are saved
                                                                                  embedding and all document embeddings across the full collec-
to disk using 32-bit or 16-bit values to represent each dimension.
                                                                                  tion. For this, we employ an off-the-shelf library for large-scale
As we describe in §3.5 and 3.6, these representations are either
                                                                                  vector-similarity search, namely faiss [15] from Facebook.4 In par-
simply loaded from disk for ranking or are subsequently indexed
                                                                                  ticular, at the end of offline indexing (§3.4), we maintain a mapping
for vector-similarity search, respectively.
                                                                                  from each embedding to its document of origin and then index all
                                                                                  document embeddings into faiss.
3.5    Top-k Re-ranking with ColBERT
                                                                                     Subsequently, when serving queries, we use a two-stage pro-
Recall that ColBERT can be used for re-ranking the output of an-                  cedure to retrieve the top-k documents from the entire collection.
other retrieval model, typically a term-based model, or directly                  Both stages rely on ColBERT’s scoring: the first is an approximate
for end-to-end retrieval from a document collection. In this sec-                 stage aimed at filtering while the second is a refinement stage. For
tion, we discuss how we use ColBERT for ranking a small set of                    the first stage, we concurrently issue Nq vector-similarity queries
k (e.g., k = 1000) documents given a query q. Since k is small, we                (corresponding to each of the embeddings in Eq ) onto our faiss in-
rely on batch computations to exhaustively score each document                    dex. This retrieves the top-k 0 (e.g., k 0 = k/2) matches for that vector
   3 The public BERT implementations we saw simply pad to a pre-defined length.       4 https://github.com/facebookresearch/faiss
over all document embeddings. We map each of those to its docu-           sets) as a “local” evaluation set. Along with the official develop-
ment of origin, producing Nq × k 0 document IDs, only K ≤ Nq × k 0        ment set, we use this held-out set for testing our models as well as
of which are unique. These K documents likely contain one or more         baselines in §4.3. We do so to avoid submitting multiple variants
embeddings that are highly similar to the query embeddings. For           of the same model at once, as the organizers discourage too many
the second stage, we refine this set by exhaustively re-ranking only      submissions by the same team.
those K documents in the usual manner described in §3.5.                      TREC CAR. Introduced by Dietz [6] et al. in 2017, TREC CAR
   In our faiss-based implementation, we use an IVFPQ index (“in-         is a synthetic dataset based on Wikipedia that consists of about
verted file with product quantization”). This index partitions the        29M passages. Similar to related work [25], we use the first four of
embedding space into P (e.g., P = 1000) cells based on k-means clus-      five pre-defined folds for training and the fifth for validation. This
tering and then assigns each document embedding to its nearest cell       amounts to roughly 3M queries generated by concatenating the
based on the selected vector-similarity metric. For serving queries,      title of a Wikipedia page with the heading of one of its sections.
when searching for the top-k 0 matches for a single query embed-          That section’s passages are marked as relevant to the corresponding
ding, only the nearest p (e.g., p = 10) partitions are searched. To       query. Our evaluation is conducted on the test set used in TREC
improve memory efficiency, every embedding is divided into s (e.g.,       2017 CAR, which contains 2,254 queries.
s = 16) sub-vectors, each represented using one byte. Moreover,
the index conducts the similarity computations in this compressed            4.1.2 Implementation. Our ColBERT models are implemented
domain, leading to cheaper computations and thus faster search.           using Python 3 and PyTorch 1. We use the popular transformers5
                                                                          library for the pre-trained BERT model. Similar to [25], we fine-tune
                                                                          all ColBERT models with learning rate 3 × 10−6 with a batch size
4     EXPERIMENTAL EVALUATION                                             32. We fix the number of embeddings per query at Nq = 32. We set
We now turn our attention to empirically testing ColBERT, address-        our ColBERT embedding dimension m to be 128; §4.5 demonstrates
ing the following research questions.                                     ColBERT’s robustness to a wide range of embedding dimensions.
   RQ1 : In a typical re-ranking setup, how well can ColBERT bridge          For MS MARCO, we initialize the BERT components of the Col-
the existing gap (highlighted in §1) between highly-efficient and         BERT query and document encoders using Google’s official pre-
highly-effective neural models? (§4.2)                                    trained BERTbase model. Further, we train all models for 200k itera-
   RQ2 : Beyond re-ranking, can ColBERT effectively support end-          tions. For TREC CAR, we follow related work [2, 25] and use a dif-
to-end retrieval directly from a large collection? (§4.3)                 ferent pre-trained model to the official ones. To explain, the official
   RQ3 : What does each component of ColBERT (e.g., late interac-         BERT models were pre-trained on Wikipedia, which is the source
tion, query augmentation) contribute to its quality? (§4.4)               of TREC CAR’s training and test sets. To avoid leaking test data
   RQ4 : What are ColBERT’s indexing-related costs in terms of            into train, Nogueira and Cho’s [25] pre-train a randomly-initialized
offline computation and memory overhead? (§4.5)                           BERT model on the Wiki pages corresponding to training subset of
                                                                          TREC CAR. They release their BERTlarge pre-trained model, which
                                                                          we fine-tune for ColBERT’s experiments on TREC CAR. Since fine-
4.1    Methodology                                                        tuning this model is significantly slower than BERTbase , we train
   4.1.1 Datasets & Metrics. Similar to related work [2, 27, 28],         on TREC CAR for only 125k iterations.
we conduct our experiments on the MS MARCO Ranking [24]                      In our re-ranking results, unless stated otherwise, we use 4 bytes
(henceforth, MS MARCO) and TREC Complex Answer Retrieval                  per dimension in our embeddings and employ cosine as our vector-
(TREC-CAR) [6] datasets. Both of these recent datasets provide            similarity function. For end-to-end ranking, we use (squared) L2
large training data of the scale that facilitates training and evaluat-   distance, as we found our faiss index was faster at L2-based re-
ing deep neural networks. We describe both in detail below.               trieval. For our faiss index, we set the number of partitions to
   MS MARCO. MS MARCO is a dataset (and a corresponding                   P =2,000, and search the nearest p = 10 to each query embedding to
competition) introduced by Microsoft in 2016 for reading compre-          retrieve k 0 = k = 1000 document vectors per query embedding. We
hension and adapted in 2018 for retrieval. It is a collection of 8.8M     divide each embedding into s = 16 sub-vectors, each encoded using
passages from Web pages, which were gathered from Bing’s results          one byte. To represent the index used for the second stage of our
to 1M real-world queries. Each query is associated with sparse            end-to-end retrieval procedure, we use 16-bit values per dimension.
relevance judgements of one (or very few) documents marked as                4.1.3 Hardware & Time Measurements. To evaluate the latency
relevant and no documents explicitly indicated as irrelevant. Per         of neural re-ranking models in §4.2, we use a single Tesla V100 GPU
the official evaluation, we use MRR@10 to measure effectiveness.          that has 32 GiBs of memory on a server with two Intel Xeon Gold
   We use three sets of queries for evaluation. The official devel-       6132 CPUs, each with 14 physical cores (24 hyperthreads), and 469
opment and evaluation sets contain roughly 7k queries. However,           GiBs of RAM. For the mostly CPU-based retrieval experiments in
the relevance judgements of the evaluation set are held-out by Mi-        §4.3 and the indexing experiments in §4.5, we use another server
crosoft and effectiveness results can only be obtained by submitting      with the same CPU and system memory specifications but which
to the competition’s organizers. We submitted our main re-ranking         has four Titan V GPUs attached, each with 12 GiBs of memory.
ColBERT model for the results in §4.2. In addition, the collection        Across all experiments, only one GPU is dedicated per query for
includes roughly 55k queries (with labels) that are provided as ad-
ditional validation data. We re-purpose a random sample of 5k
queries among those (i.e., ones not in our development or training           5 https://github.com/huggingface/transformers
Method                                  MRR@10 (Dev)        MRR@10 (Eval)     Re-ranking Latency (ms)           FLOPs/query
BM25 (official)                               16.7                 16.5                      -                          -
KNRM                                          19.8                 19.8                       3                 592M (0.085×)
Duet                                          24.3                 24.5                      22                   159B (23×)
fastText+ConvKNRM                             29.0                 27.7                      28                    78B (11×)
BERTbase [25]                                 34.7                  -                      10,700                97T (13,900×)
BERTbase (our training)                       36.0                  -                      10,700                97T (13,900×)
BERTlarge [25]                                36.5                 35.9                    32,900               340T (48,600×)
ColBERT (over BERTbase )                      34.9                 34.9                     61                      7B (1×)

Table 1: “Re-ranking” results on MS MARCO. Each neural model re-ranks the official top-1000 results produced by BM25.
Latency is reported for re-ranking only. To obtain the end-to-end latency in Figure 1, we add the BM25 latency from Table 2.


Method                          MRR@10 (Dev)         MRR@10 (Local Eval)    Latency (ms)         Recall@50     Recall@200        Recall@1000
BM25 (official)                       16.7                   -                     -                  -              -               81.4
BM25 (Anserini)                       18.7                  19.5                  62                 59.2           73.8             85.7
doc2query                             21.5                  22.8                  85                 64.4           77.9             89.1
DeepCT                                24.3                   -                 62 (est.)            69 [2]         82 [2]           91 [2]
docTTTTTquery                         27.7                  28.4                  87                 75.6           86.9             94.7
ColBERTL2 (re-rank)                   34.8                  36.4                  -                 75.3            80.5            81.4
ColBERTL2 (end-to-end)                36.0                  36.7                 458                82.9            92.3            96.8

Table 2: End-to-end retrieval results on MS MARCO. Each model retrieves the top-1000 documents per query directly from the
entire 8.8M document collection.

retrieval (i.e., for methods with neural computations) but we use          documents online, leaving only a negligible cost. We estimate the
up to all four GPUs during indexing.                                       FLOPs per query of each model using the torchprofile6 library.
                                                                              We now proceed to study the results, which are reported in Ta-
                                                                           ble 1. To begin with, we notice the fast progress from KNRM in
                                                                           2017 to the BERT-based models in 2019, manifesting itself in over
4.2    Quality–Cost Tradeoff: Top-k Re-ranking                             16% increase in MRR@10. As described in §1, the simultaneous
In this section, we examine ColBERT’s efficiency and effectiveness         increase in computational cost is difficult to miss. Judging by their
at re-ranking the top-k results extracted by a bag-of-words retrieval      rather monotonic pattern of increasingly larger cost and higher ef-
model, which is the most typical setting for testing and deploying         fectiveness, these results appear to paint a picture where expensive
neural ranking models. We begin with the MS MARCO dataset. We              models are necessary for high-quality ranking.
compare against KNRM, Duet, and fastText+ConvKNRM, a repre-                   In contrast with this trend, ColBERT (which employs late inter-
sentative set of neural matching models that have been previously          action over BERTbase ) performs no worse than the original adap-
tested on MS MARCO. In addition, we compare against the nat-               tation of BERTbase for ranking by Nogueira and Cho [25, 27] and
ural adaptation of BERT for ranking by Nogueira and Cho [25],              is only marginally less effective than BERTlarge and our training
in particular, BERTbase and its deeper counterpart BERTlarge . We          of BERTbase (described above). While highly competitive in effec-
also report results for “BERTbase (our training)”, which is based on       tiveness, ColBERT is orders of magnitude cheaper than BERTbase ,
Nogueira and Cho’s base model (including hyperparameters) but              in particular, by over 170× in latency and 13,900× in FLOPs. This
is trained with the same loss function as ColBERT (§3.3) for 200k          highlights the expressiveness of our proposed late interaction mech-
iterations, allowing for a more direct comparison of the results.          anism, particularly when coupled with a powerful pre-trained LM
    We report the competition’s official metric, namely MRR@10,            like BERT. While ColBERT’s re-ranking latency is slightly higher
on the validation set (Dev) and the evaluation set (Eval). We also         than the non-BERT re-ranking models shown (i.e., by 10s of mil-
report the re-ranking latency, which we measure using a single             liseconds), this difference is explained by the time it takes to gather,
Tesla V100 GPU, and the FLOPs per query for each neural ranking            stack, and transfer the document embeddings to the GPU. In partic-
model. For ColBERT, our reported latency subsumes the entire               ular, the query encoding and interaction in ColBERT consume only
computation from gathering the document representations, moving            13 milliseconds of its total execution time. We note that ColBERT’s
them to the GPU, tokenizing then encoding the query, and applying          latency and FLOPs can be considerably reduced by padding queries
late interaction to compute document scores. For the baselines,            to a shorter length, using smaller vector dimensions (the MRR@10
we measure the scoring computations on the GPU and exclude                 of which is tested in §4.5), employing quantization of the document
the CPU-based text preprocessing (similar to [9]). In principle,
the baselines can pre-compute the majority of this preprocessing
(e.g., document tokenization) offline and parallelize the rest across         6 https://github.com/mit-han-lab/torchprofile
vectors, and storing the embeddings on GPU if sufficient memory                                           have been tested on this dataset. These results directly mirror those
exists. We leave these directions for future work.                                                        with MS MARCO.

                                                                                                          4.3     End-to-end Top-k Retrieval




 Million FLOPs (log-scale)
                             109         BERT base (our training)
                                                                                                          Beyond cheap re-ranking, ColBERT is amenable to top-k retrieval di-
                                                                                                 2000
                                         ColBERT                                                          rectly from a full collection. Table 2 considers full retrieval, wherein
                             108                                                             500
                                                                                                   1000
                             107                                      50
                                                                                 100
                                                                                         200
                                                                                                          each model retrieves the top-1000 documents directly from MS
                                         k=10
                                                         20                                               MARCO’s 8.8M documents per query. In addition to MRR@10 and
                             106                                                                          latency in milliseconds, the table reports Recall@50, Recall@200,
                             105                                                                          and Recall@1000, important metrics for a full-retrieval model that
                             104     k=10           20           50        100        5002000             essentially filters down a large collection on a per-query basis.
                                                                                  200     1000               We compare against BM25, in particular MS MARCO’s official
                             103
                                     0.27        0.29     0.31        0.33            0.35         0.37   BM25 ranking as well as a well-tuned baseline based on the Anserini
                                                                                                          toolkit.7 While many other traditional models exist, we are not
                                                          MRR@10
                                                                                                          aware of any that substantially outperform Anserini’s BM25 im-
Figure 4: FLOPs (in millions) and MRR@10 as functions                                                     plementation (e.g., see RM3 in [28], LMDir in [2], or Microsoft’s
of the re-ranking depth k. Since the official BM25 ranking                                                proprietary feature-based RankSVM on the leaderboard).
is not ordered, the initial top-k retrieval is conducted with                                                We also compare against doc2query, DeepCT, and docTTTT-
Anserini’s BM25.                                                                                          Tquery. All three rely on a traditional bag-of-words model (pri-
                                                                                                          marily BM25) for retrieval. Crucially, however, they re-weigh the
   Diving deeper into the quality–cost tradeoff between BERT and                                          frequency of terms per document and/or expand the set of terms
ColBERT, Figure 4 demonstrates the relationships between FLOPs                                            in each document before building the BM25 index. In particular,
and effectiveness (MRR@10) as a function of the re-ranking depth                                          doc2query expands each document with a pre-defined number
k when re-ranking the top-k results by BM25, comparing ColBERT                                            of synthetic queries generated by a seq2seq transformer model
and BERTbase (our training). We conduct this experiment on MS                                             (which docTTTTquery replaced with a pre-trained language model,
MARCO (Dev). We note here that as the official top-1000 ranking                                           T5 [31]). In contrast, DeepCT uses BERT to produce the term fre-
does not provide the BM25 order (and also lacks documents beyond                                          quency component of BM25 in a context-aware manner.
the top-1000 per query), the models in this experiment re-rank the                                           For the latency of Anserini’s BM25, doc2query, and docTTTT-
Anserini [37] toolkit’s BM25 output. Consequently, both MRR@10                                            query, we use the authors’ [26, 28] Anserini-based implementation.
values at k = 1000 are slightly higher from those reported in Table 1.                                    While this implementation supports multi-threading, it only utilizes
   Studying the results in Figure 4, we notice that not only is Col-                                      parallelism across different queries. We thus report single-threaded
BERT much cheaper than BERT for the same model size (i.e., 12-                                            latency for these models, noting that simply parallelizing their
layer “base” transformer encoder), it also scales better with the                                         computation over shards of the index can substantially decrease
number of ranked documents. In part, this is because ColBERT                                              their already-low latency. For DeepCT, we only estimate its latency
only needs to process the query once, irrespective of the number of                                       using that of BM25 (as denoted by (est.) in the table), since DeepCT
documents evaluated. For instance, at k = 10, BERT requires nearly                                        re-weighs BM25’s term frequency without modifying the index
180× more FLOPs than ColBERT; at k = 1000, BERT’s overhead                                                otherwise.8 As discussed in §4.1, we use ColBERTL2 for end-to-
jumps to 13,900×. It then reaches 23,000× at k = 2000. In fact, our                                       end retrieval, which employs negative squared L2 distance as its
informal experimentation shows that this orders-of-magnitude gap                                          vector-similarity function. For its latency, we measure the time for
in FLOPs makes it practical to run ColBERT entirely on the CPU,                                           faiss-based candidate filtering and the subsequent re-ranking. In
although CPU-based re-ranking lies outside our scope.                                                     this experiment, faiss uses all available CPU cores.
                                                                                                             Looking at Table 2, we first see Anserini’s BM25 baseline at 18.7
                               Method                                 MAP         MRR@10                  MRR@10, noticing its very low latency as implemented in Anserini
                               BM25 (Anserini)                        15.3        -                       (which extends the well-known Lucene system), owing to both
                               doc2query                              18.1        -                       very cheap operations and decades of bag-of-words top-k retrieval
                               DeepCT                                 24.6        33.2                    optimizations. The three subsequent baselines, namely doc2query,
                                                                                                          DeepCT, and docTTTTquery, each brings a decisive enhancement
                               BM25 + BERTbase                        31.0        -
                               BM25 + BERTlarge                       33.5        -                       to effectiveness. These improvements come at negligible overheads
                                                                                                          in latency, since these baselines ultimately rely on BM25-based
                               BM25 + ColBERT                         31.3        44.3                    retrieval. The most effective among these three, docTTTTquery,
                                        Table 3: Results on TREC CAR.                                     demonstrates a massive 9% gain over vanilla BM25 by fine-tuning
                                                                                                          the recent language model T5.

   Having studied our results on MS MARCO, we now consider
                                                                                                              7 http://anserini.io/
TREC CAR, whose official metric is MAP. Results are summarized                                                 8 In practice, a myriad of reasons could still cause DeepCT’s latency to differ
in Table 3, which includes a number of important baselines (BM25,                                         slightly from BM25’s. For instance, the top-k pruning strategy employed, if any, could
doc2query, and DeepCT) in addition to re-ranking baselines that                                           interact differently with a changed distribution of scores.
    Shifting our attention to ColBERT’s end-to-end retrieval effec-                                            Basic ColBERT Indexing

tiveness, we see its major gains in MRR@10 over all of these end-to-                                  +multi-GPU document processing

end models. In fact, using ColBERT in the end-to-end setup is supe-                              +per-batch maximum sequence length
                                                                                                             +length-based bucketing
rior in terms of MRR@10 to re-ranking with the same model due
                                                                                                            +multi-core pre-processing
to the improved recall. Moving beyond MRR@10, we also see large                                                                          0   10000       20000   30000   40000   50000
gains in Recall@k for k equals to 50, 200, and 1000. For instance,                                                                           Throughput (documents/minute)
its Recall@50 actually exceeds the official BM25’s Recall@1000 and
                                                                                                Figure 6: Effect of ColBERT’s indexing optimizations on the
even all but docTTTTTquery’s Recall@200, emphasizing the value
                                                                                                offline indexing throughput.
of end-to-end retrieval (instead of just re-ranking) with ColBERT.

4.4      Ablation Studies                                                                       4.5       Indexing Throughput & Footprint
                                                                                                Lastly, we examine the indexing throughput and space footprint
                                                                                                of ColBERT. Figure 6 reports indexing throughput on MS MARCO
                                                                                                documents with ColBERT and four other ablation settings, which
       BERT [CLS]-based dot-product (5-layer) [A]
                                                                                                individually enable optimizations described in §3.4 on top of basic
       ColBERT via average similarity (5-layer) [B]

 ColBERT without query augmentation (5-layer) [C]
                                                                                                batched indexing. Based on these throughputs, ColBERT can index
                             ColBERT (5-layer) [D]
                                                                                                MS MARCO in about three hours. Note that any BERT-based model
                            ColBERT (12-layer) [E]                                              must incur the computational cost of processing each document
            ColBERT + e2e retrieval (12-layer) [F]                                              at least once. While ColBERT encodes each document with BERT
                                                      0.22 0.24 0.26 0.28 0.30 0.32 0.34 0.36   exactly once, existing BERT-based rankers would repeat similar
                                                                    MRR@10
                                                                                                computations on possibly hundreds of documents for each query.
Figure 5: Ablation results on MS MARCO (Dev). Between
brackets is the number of BERT layers used in each model.                                       Setting            Dimension(m)          Bytes/Dim         Space(GiBs)       MRR@10
                                                                                                Re-rank Cosine                 128                   4               286            34.9
                                                                                                End-to-end L2                  128                   2               154            36.0
    The results from §4.2 indicate that ColBERT is highly effective
                                                                                                Re-rank L2                     128                   2               143            34.8
despite the low cost and simplicity of its late interaction mechanism.
                                                                                                Re-rank Cosine                  48                   4                54            34.4
To better understand the source of this effectiveness, we examine a                             Re-rank Cosine                  24                   2                27            33.9
number of important details in ColBERT’s interaction and encoder
architecture. For this ablation, we report MRR@10 on the validation                             Table 4: Space Footprint vs MRR@10 (Dev) on MS MARCO.
set of MS MARCO in Figure 5, which shows our main re-ranking
ColBERT model [E], with MRR@10 of 34.9%.                                                            Table 4 reports the space footprint of ColBERT under various
    Due to the cost of training all models, we train a copy of our                              settings as we reduce the embeddings dimension and/or the bytes
main model that retains only the first 5 layers of BERT out of 12                               per dimension. Interestingly, the most space-efficient setting, that
(i.e., model [D]) and similarly train all our ablation models for 200k                          is, re-ranking with cosine similarity with 24-dimensional vectors
iterations with five BERT layers. To begin with, we ask if the fine-                            stored as 2-byte floats, is only 1% worse in MRR@10 than the most
granular interaction in late interaction is necessary. Model [A]                                space-consuming one, while the former requires only 27 GiBs to
tackles this question: it uses BERT to produce a single embedding                               represent the MS MARCO collection.
vector for the query and another for the document, extracted from
BERT’s [CLS] contextualized embedding and expanded through a                                    5     CONCLUSIONS
linear layer to dimension 4096 (which equals Nq × 128 = 32 × 128).                              In this paper, we introduced ColBERT, a novel ranking model that
Relevance is estimated as the inner product of the query’s and the                              employs contextualized late interaction over deep LMs (in particular,
document’s embeddings, which we found to perform better than                                    BERT) for efficient retrieval. By independently encoding queries
cosine similarity for single-vector re-ranking. As the results show,                            and documents into fine-grained representations that interact via
this model is considerably less effective than ColBERT, reinforcing                             cheap and pruning-friendly computations, ColBERT can leverage
the importance of late interaction.                                                             the expressiveness of deep LMs while greatly speeding up query
    Subsequently, we ask if our MaxSim-based late interaction is bet-                           processing. In addition, doing so allows using ColBERT for end-to-
ter than other simple alternatives. We test a model [B] that replaces                           end neural retrieval directly from a large document collection. Our
ColBERT’s maximum similarity with average similarity. The results                               results show that ColBERT is more than 170× faster and requires
suggest the importance of individual terms in the query paying                                  14,000× fewer FLOPs/query than existing BERT-based models, all
special attention to particular terms in the document. Similarly,                               while only minimally impacting quality and while outperforming
the figure emphasizes the importance of our query augmentation                                  every non-BERT baseline.
mechanism: without query augmentation [C], ColBERT has a no-                                       Acknowledgments. OK was supported by the Eltoukhy Family
ticeably lower MRR@10. Lastly, we see the impact of end-to-end                                  Graduate Fellowship at the Stanford School of Engineering. This
retrieval not only on recall but also on MRR@10. By retrieving                                  research was supported in part by affiliate members and other
directly from the full collection, ColBERT is able to retrieve to the                           supporters of the Stanford DAWN project—Ant Financial, Facebook,
top-10 documents missed entirely from BM25’s top-1000.                                          Google, Infosys, NEC, and VMware—as well as Cisco, SAP, and the
NSF under CAREER grant CNS-1651570. Any opinions, findings,                               [25] Rodrigo Nogueira and Kyunghyun Cho. 2019. Passage Re-ranking with BERT.
and conclusions or recommendations expressed in this material are                              arXiv preprint arXiv:1901.04085 (2019).
                                                                                          [26] Rodrigo Nogueira, Jimmy Lin, and AI Epistemic. 2019. From doc2query to
those of the authors and do not necessarily reflect the views of the                           docTTTTTquery. (2019).
National Science Foundation.                                                              [27] Rodrigo Nogueira, Wei Yang, Kyunghyun Cho, and Jimmy Lin. 2019. Multi-Stage
                                                                                               Document Ranking with BERT. arXiv preprint arXiv:1910.14424 (2019).
                                                                                          [28] Rodrigo Nogueira, Wei Yang, Jimmy Lin, and Kyunghyun Cho. 2019. Document
REFERENCES                                                                                     Expansion by Query Prediction. arXiv preprint arXiv:1904.08375 (2019).
 [1] Firas Abuzaid, Geet Sethi, Peter Bailis, and Matei Zaharia. 2019. To Index or Not    [29] Matthew E Peters, Mark Neumann, Mohit Iyyer, Matt Gardner, Christopher
     to Index: Optimizing Exact Maximum Inner Product Search. In 2019 IEEE 35th                Clark, Kenton Lee, and Luke Zettlemoyer. 2018. Deep contextualized word
     International Conference on Data Engineering (ICDE). IEEE, 1250–1261.                     representations. arXiv preprint arXiv:1802.05365 (2018).
 [2] Zhuyun Dai and Jamie Callan. 2019. Context-Aware Sentence/Passage Term               [30] Yifan Qiao, Chenyan Xiong, Zhenghao Liu, and Zhiyuan Liu. 2019. Under-
     Importance Estimation For First Stage Retrieval. arXiv preprint arXiv:1910.10687          standing the Behaviors of BERT in Ranking. arXiv preprint arXiv:1904.07531
     (2019).                                                                                   (2019).
 [3] Zhuyun Dai and Jamie Callan. 2019. Deeper Text Understanding for IR with             [31] Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee, Sharan Narang,
     Contextual Neural Language Modeling. arXiv preprint arXiv:1905.09217 (2019).              Michael Matena, Yanqi Zhou, Wei Li, and Peter J Liu. 2019. Exploring the
 [4] Zhuyun Dai, Chenyan Xiong, Jamie Callan, and Zhiyuan Liu. 2018. Convolutional             limits of transfer learning with a unified text-to-text transformer. arXiv preprint
     neural networks for soft-matching n-grams in ad-hoc search. In Proceedings of the         arXiv:1910.10683 (2019).
     eleventh ACM international conference on web search and data mining. 126–134.        [32] Stephen E Robertson, Steve Walker, Susan Jones, Micheline M Hancock-Beaulieu,
 [5] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2018. Bert:             Mike Gatford, et al. 1995. Okapi at TREC-3. NIST Special Publication (1995).
     Pre-training of deep bidirectional transformers for language understanding.          [33] Raphael Tang, Yao Lu, Linqing Liu, Lili Mou, Olga Vechtomova, and Jimmy Lin.
     arXiv preprint arXiv:1810.04805 (2018).                                                   2019. Distilling task-specific knowledge from BERT into simple neural networks.
 [6] Laura Dietz, Manisha Verma, Filip Radlinski, and Nick Craswell. 2017. TREC                arXiv preprint arXiv:1903.12136 (2019).
     Complex Answer Retrieval Overview.. In TREC.                                         [34] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones,
 [7] Jiafeng Guo, Yixing Fan, Qingyao Ai, and W Bruce Croft. 2016. A deep relevance            Aidan N Gomez, Lukasz Kaiser, and Illia Polosukhin. 2017. Attention is all
     matching model for ad-hoc retrieval. In Proceedings of the 25th ACM International         you need. In Advances in neural information processing systems. 5998–6008.
     on Conference on Information and Knowledge Management. ACM, 55–64.                   [35] Yonghui Wu, Mike Schuster, Zhifeng Chen, Quoc V Le, Mohammad Norouzi,
 [8] Jiafeng Guo, Yixing Fan, Liang Pang, Liu Yang, Qingyao Ai, Hamed Zamani,                  Wolfgang Macherey, Maxim Krikun, Yuan Cao, Qin Gao, Klaus Macherey, et al.
     Chen Wu, W Bruce Croft, and Xueqi Cheng. 2019. A deep look into neural                    2016. Google’s neural machine translation system: Bridging the gap between
     ranking models for information retrieval. arXiv preprint arXiv:1903.06902 (2019).         human and machine translation. arXiv preprint arXiv:1609.08144 (2016).
 [9] Sebastian Hofstätter and Allan Hanbury. 2019. Let’s measure run time! Extending     [36] Chenyan Xiong, Zhuyun Dai, Jamie Callan, Zhiyuan Liu, and Russell Power.
     the IR replicability infrastructure to include performance aspects. arXiv preprint        2017. End-to-end neural ad-hoc ranking with kernel pooling. In Proceedings
     arXiv:1907.04614 (2019).                                                                  of the 40th International ACM SIGIR conference on research and development in
[10] Sebastian Hofstätter, Navid Rekabsaz, Carsten Eickhoff, and Allan Hanbury.               information retrieval. 55–64.
     2019. On the effect of low-frequency terms on neural-IR models. In Proceedings       [37] Peilin Yang, Hui Fang, and Jimmy Lin. 2018. Anserini: Reproducible ranking
     of the 42nd International ACM SIGIR Conference on Research and Development in             baselines using Lucene. Journal of Data and Information Quality (JDIQ) 10, 4
     Information Retrieval. 1137–1140.                                                         (2018), 1–20.
[11] Sebastian Hofstätter, Markus Zlabinger, and Allan Hanbury. 2019. TU Wien@           [38] Wei Yang, Kuang Lu, Peilin Yang, and Jimmy Lin. 2019. Critically Examining
     TREC Deep Learning’19–Simple Contextualization for Re-ranking. arXiv preprint             the” Neural Hype” Weak Baselines and the Additivity of Effectiveness Gains
     arXiv:1912.01385 (2019).                                                                  from Neural Ranking Models. In Proceedings of the 42nd International ACM SIGIR
[12] Po-Sen Huang, Xiaodong He, Jianfeng Gao, Li Deng, Alex Acero, and Larry                   Conference on Research and Development in Information Retrieval. 1129–1132.
     Heck. 2013. Learning deep structured semantic models for web search using            [39] Zeynep Akkalyoncu Yilmaz, Wei Yang, Haotian Zhang, and Jimmy Lin. 2019.
     clickthrough data. In Proceedings of the 22nd ACM international conference on             Cross-domain modeling of sentence-level evidence for document retrieval. In
     Information & Knowledge Management. 2333–2338.                                            Proceedings of the 2019 Conference on Empirical Methods in Natural Language Pro-
[13] Shiyu Ji, Jinjin Shao, and Tao Yang. 2019. Efficient Interaction-based Neural             cessing and the 9th International Joint Conference on Natural Language Processing
     Ranking with Locality Sensitive Hashing. In The World Wide Web Conference.                (EMNLP-IJCNLP). 3481–3487.
     ACM, 2858–2864.                                                                      [40] Ofir Zafrir, Guy Boudoukh, Peter Izsak, and Moshe Wasserblat. 2019. Q8bert:
[14] Xiaoqi Jiao, Yichun Yin, Lifeng Shang, Xin Jiang, Xiao Chen, Linlin Li, Fang Wang,        Quantized 8bit bert. arXiv preprint arXiv:1910.06188 (2019).
     and Qun Liu. 2019. Tinybert: Distilling bert for natural language understanding.     [41] Hamed Zamani, Mostafa Dehghani, W Bruce Croft, Erik Learned-Miller, and
     arXiv preprint arXiv:1909.10351 (2019).                                                   Jaap Kamps. 2018. From neural re-ranking to neural ranking: Learning a sparse
[15] Jeff Johnson, Matthijs Douze, and Hervé Jégou. 2017. Billion-scale similarity           representation for inverted indexing. In Proceedings of the 27th ACM International
     search with GPUs. arXiv preprint arXiv:1702.08734 (2017).                                 Conference on Information and Knowledge Management. ACM, 497–506.
[16] Diederik P Kingma and Jimmy Ba. 2014. Adam: A method for stochastic opti-            [42] Le Zhao. 2012. Modeling and solving term mismatch for full-text retrieval. Ph.D.
     mization. arXiv preprint arXiv:1412.6980 (2014).                                          Dissertation. Carnegie Mellon University.
[17] Ron Kohavi, Alex Deng, Brian Frasca, Toby Walker, Ya Xu, and Nils Pohlmann.
     2013. Online controlled experiments at large scale. In SIGKDD.
[18] Sean MacAvaney, Andrew Yates, Arman Cohan, and Nazli Goharian. 2019. Cedr:
     Contextualized embeddings for document ranking. In Proceedings of the 42nd
     International ACM SIGIR Conference on Research and Development in Information
     Retrieval. ACM, 1101–1104.
[19] Paul Michel, Omer Levy, and Graham Neubig. 2019. Are Sixteen Heads Really
     Better than One?. In Advances in Neural Information Processing Systems. 14014–
     14024.
[20] Bhaskar Mitra and Nick Craswell. 2019. An Updated Duet Model for Passage
     Re-ranking. arXiv preprint arXiv:1903.07666 (2019).
[21] Bhaskar Mitra, Nick Craswell, et al. 2018. An introduction to neural information
     retrieval. Foundations and Trends® in Information Retrieval 13, 1 (2018), 1–126.
[22] Bhaskar Mitra, Fernando Diaz, and Nick Craswell. 2017. Learning to match using
     local and distributed representations of text for web search. In Proceedings of
     the 26th International Conference on World Wide Web. International World Wide
     Web Conferences Steering Committee, 1291–1299.
[23] Bhaskar Mitra, Corby Rosset, David Hawking, Nick Craswell, Fernando Diaz,
     and Emine Yilmaz. 2019. Incorporating query term independence assumption
     for efficient retrieval and ranking using deep neural networks. arXiv preprint
     arXiv:1907.03693 (2019).
[24] Tri Nguyen, Mir Rosenberg, Xia Song, Jianfeng Gao, Saurabh Tiwary, Rangan
     Majumder, and Li Deng. 2016. MS MARCO: A Human-Generated MAchine
     Reading COmprehension Dataset. (2016).

