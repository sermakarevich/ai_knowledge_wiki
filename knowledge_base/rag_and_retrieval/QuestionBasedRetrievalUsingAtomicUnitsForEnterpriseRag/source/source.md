# Question-Based Retrieval using Atomic Units for Enterprise RAG
Source: https://arxiv.org/abs/2405.12363
Kind: pdf
Fetched: 2026-10-17T08:21:47.306698+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/rag_and_retrieval/research/2026-10-17
Topic: rag_and_retrieval

                                               Question-Based Retrieval using Atomic Units for Enterprise RAG

                                                                                Vatsal Raina, Mark Gales
                                                                           ALTA Institute, University of Cambridge
                                                                              {vr311,mjfg}@cam.ac.uk




                                                               Abstract                           However, the LLMs do not have implicit knowl-
                                                                                                  edge about a specific enterprise’s textual database
                                             Enterprise retrieval augmented generation            in a custom domain and hence are prone to hal-
                                             (RAG) offers a highly flexible framework for         lucinate in such situations (Xu et al., 2024b; Yu




arXiv:2405.12363v2 [cs.CL] 30 Aug 2024
                                             combining powerful large language models
                                                                                                  et al., 2023b). Additionally, the transformer-based
                                             (LLMs) with internal, possibly temporally
                                             changing, documents. In RAG, documents               (Vaswani et al., 2017) LLMs typically have a lim-
                                             are first chunked. Relevant chunks are then          ited context window (due to quadratic order in cost
                                             retrieved for a user query, which are passed         of the attention mechanism), which means informa-
                                             as context to a synthesizer LLM to generate          tion for a specific company to be queried over can-
                                             the query response. However, the retrieval step      not be directly fed-in as a prompt to the LLM. Due
                                             can limit performance, as incorrect chunks can       to limited budget, it is typically not feasible to fine-
                                             lead the synthesizer LLM to generate a false
                                                                                                  tune LLMs on a specific enterprise’s data. In par-
                                             response. This work applies a zero-shot adapta-
                                             tion of standard dense retrieval steps for more      ticular, with evolving data from ongoing projects,
                                             accurate chunk recall. Specifically, a chunk         it is challenging to maintain a constantly updated
                                             is first decomposed into atomic statements. A        company-specific LLM finetuned on new data with-
                                             set of synthetic questions are then generated        out catastrophic forgetting (Luo et al., 2023).
                                             on these atoms (with the chunk as the context).          To tackle this issue, and with retrieval augmented
                                             Dense retrieval involves finding the closest set
                                                                                                  generation (RAG) proposed by Lewis et al. (2020),
                                             of synthetic questions, and associated chunks,
                                             to the user query. It is found that retrieval with   RAG-inspired systems have rapidly become the de-
                                             the atoms leads to higher recall than retrieval      facto as a zero-shot solution for enterprise LLMs.
                                             with chunks. Further performance gain is ob-         At the essence, there are 2 steps: 1. retrieval and
                                             served with retrieval using the synthetic ques-      2. synthesis. Documents are split into indepen-
                                             tions generated over the atoms. Higher recall        dent chunks, and a retrieval process is applied to
                                             at the retrieval step enables higher performance     identify the relevant chunks to a given query. The
                                             of the enterprise LLM using the RAG pipeline.
                                                                                                  retrieved chunks (which should fit into the context
                                                                                                  window) with the query are passed as the prompt
                                         1   Introduction
                                                                                                  to the synthesizer LLM to get the desired response.
                                         Since the popularized ChatGPT as an instruction-             Currently, the bottleneck for most enterprise
                                         finetuned large language model (LLM) deployed at         LLMs is the retrieval step, where the correct in-
                                         scale to the lay market, there has been a substantial    formation is not retrieved for the LLM to answer
                                         uptake on the interest of businesses to incorporate      the question (Arora et al., 2023). Hence, this work
                                         LLMs in their products for a variety of downstream       focuses on building upon zero-shot approaches to
                                         tasks (Bahrini et al., 2023; Castelvecchi, 2023; Ba-     improve the retrieval step for RAG. A potential
                                         dini et al., 2023; Kim and Min, 2024). For most          limitation of the RAG set-up is that an embedding
                                         companies, they are interested in using such mod-        model is used to retrieve the relevant chunks effi-
                                         els as enterprise LLMs where the model can handle        ciently when given a query. Each pre-calculated
                                         queries related to proprietary on-premise data.          chunk has its corresponding embedding stored in
                                            It has been repeatedly demonstrated that these        memory, which allows the closes chunks to be re-
                                         LLMs have general (public) knowledge implic-             trieved by embedding the incoming query into the
                                         itly embedded in their parametric memory which           same space. However, there is a mismatch in trying
                                         can be extracted upon querying (Yu et al., 2023a).       to match the space of queries and chunks as each
chunk can carry a large amount of information.           wardhana et al. (2023) explore adapting end-to-end
   Instead, our work looks to represent each chunk       RAG systems for open-domain question-answering
as a set of atomic pieces of information. Min et al.     while Zhang et al. (2024) introduce RAFT for fine-
(2023) introduced atomization of text for improv-        tuning RAG systems on specific domains by learn-
ing the assessment of summary consistency. These         ing to exclude distractor documents. Additionally,
atoms can be structural (e.g. sentences of a chunk)      Siriwardhana et al. (2021); Lin et al. (2023) jointly
or unstructured where a set of atoms is generated        train the retriever and the generator for target do-
for any chunk. By embedding the atoms instead of         mains. However, our work focuses on exploring
the chunks themselves, the relevant atoms can in-        zero-shot solutions as finetuning can be a computa-
stead be identified (that correspond to a specific set   tionally infeasible procedure for many enterprises.
of chunks) for the posed query in the embedding             In terms of zero-shot approaches, there have
space. The atomic breakdown of the chunk enables         been several extensions proposed. Gao et al.
more accurate retrieval.                                 (2023a) propose hypothetical document embedding
   We further identify that even with the atomic         (HyDE) where an LLM is used to transform the
embedding representations of the chunk, a given          input query into an answer form (hallucinations are
atom and the query do not necessarily best align for     acceptable) for improved dense retrieval over the
retrieval as the former is a statement with a piece of   chunks. Similarly, Wang et al. (2023b) suggest a
information while the latter is a question about         query expansion approach termed query2doc where
locating a missing piece of information. Thus,           an LLM is used to expand the query (Jagerman
we propose generating synthetic atomic questions.        et al., 2023) with a pseudo-generated document,
Each atom has a set of questions generated, which        which they demonstrate to be effective for dense re-
in turn are embedded. Therefore, the embedded            trieval. Alternatively, we propose approaches that
incoming query is used to identify the closest set of    focus on modifying the knowledge base on which
atomic questions which in turn point to the relevant     retrieval is performed rather than modifying the
set of chunks to be passed to the synthesizer LLM        user queries as is common in GAR (Shen et al.,
in the RAG pipeline. As enterprise RAG operates          2023; Feng et al., 2023; Arora et al., 2023).
over a closed set of documents, the generation of
the atoms and corresponding synthetic questions             Song et al. (2024) retrieve a superfluous num-
is a one-off cost. Similarly, the increased set of       ber of chunks during the retrieval step. They then
embeddings to search over for the closest matches        re-rank the retrieved chunks with a re-ranker sys-
for the query embedding is of less concern given         tem to identify the most relevant set. Similarly,
the various very efficient algorithms for embedding      Wang et al. (2023c) propose FILCO to filter out
search such as FAISS (Douze et al., 2024).               the retrieved documents as an additional step in the
   Current information retrieval approaches applied      RAG pipeline. Sun et al. (2023) explore the zero-
to the RAG pipeline look at improving the quality        shot use of LLMs as alternatives for traditional
of dense retrieval through generation augmented          re-rankers. Arora et al. (2023) additionally incorpo-
retrieval (GAR), where a query is rewritten for high     rate the re-rank steps with GAR in an iterative feed-
recall retrieval. However, we focus our attention        back loop. Leveraging the comparative abilities of
on representing the chunks more efficiently for re-      LLMs, Qin et al. (2023) propose using pairwise
trieval (information retrieval literature explore such   comparisons for the re-ranking of retrieved docu-
approaches - see Section 2. The contributions: an        ments. Alternatively, Sarthi et al. (2024) propose
exploration of how the retrieval step in the enter-      RAPTOR as an iterative technique to pass a summa-
prise RAG pipeline is improved with structured and       rized context (based on the retrieved documents) to
unstructured atomic representation of a document         the synthesizer. Iter-RetGen by Shao et al. (2023)
chunk and further improvement with the generation        follow a similar iterative summarization strategy
of atomic questions.                                     with LLMs. Finally, ActiveRAG (Xu et al., 2024a)
                                                         encourages the synthesizer to consider parametric
2   Related Work                                         memory rather than just relying on the set of re-
                                                         trieved documents. Gao et al. (2023b) summarize
Recently, several works have extended RAG (Zhao          all advanced RAG approaches as additional pre-
et al., 2024). Many approaches finetune the com-         retrieval or post-retrieval steps. Pre-retrieval steps
ponents of the RAG pipeline. For example, Siri-          include query routing, query re-writing and query
expansion. Post-retrieval steps include re-ranking             a set of chunks are generated by splitting all
summarization and fusion. The synthetic question               text into distinct paragraphs.
retrieval over atomized units from the document set
is a form of pre-retrieval that operates on the knowl-     2. Retrieve: For a given user query, the relevant
edge store rather than on the user query. Hence,              set of chunks are retrieved.
our work remains complementary with all forms of
                                                           3. Synthesize: The original query and the re-
post-retrieval RAG. See Appendix Figure 3.
                                                              trieved chunks are passed to a synthesis model
   Traditionally, retrieval of relevant documents for
                                                              to generate a response to the query using the
a given query has been well studied (Hambarde
                                                              provided chunk information as the context.
and Proenca, 2023) with approaches such as BM25
(Robertson et al., 2009). In recent years, dense         Here, the focus is on improving the retrieval step
retrieval approaches have dominated as efficient         of the enterprise RAG pipeline. For the scope of
retrieval processes where queries and documents          the data considered in this work, we assume that
are represented as dense vectors (embeddings) and        the answer to a specific query is present in only
documents are retrieved based on the similarity          one chunk (i.e. there are no unanswerable queries
between these vectors. Semantically meaningful           and multiple chunks are not required to deduce the
vectors have been possible with the series of regu-      answer to a question). Therefore, the retrieval step
larly updated sentence transformers for generating       task can be defined as follows:
general purpose embeddings including Sentence-
BERT (Reimers and Gurevych, 2019), ConSERT               Task Let R(q; c) ∈ 0, 1 denote an oracle
(Yan et al., 2021), SimCSE (Gao et al., 2021), Dif-      relevancy function that returns 1 if a chunk, c,
fCSE (Chuang et al., 2022), sentence-T5 (Ni et al.,      contains the answer to the user query q and 0
2022) and E5 (Wang et al., 2022). More recently,         otherwise. Given a set of N chunks, {c}1:N ,
there have been a series of more powerful embed-         and a user queryP q, retrieve chunk ck such that
ding models that adapt instruction-finetuned lan-        R(q; ck ) = 1 but i̸=k R(q; ci ) = 0.
guage models as embedders (Li et al., 2023; Meng
et al., 2024; Muennighoff et al., 2024; Wang et al.,     Next, we describe the various approaches
2023a; BehnamGhader et al., 2024). Therefore,            for the retrieval step of enterprise RAG systems.
this work restricts exploration to dense retrieval.      The focus is on zero-shot approaches that can be
   In recent information retrieval literature, Chen      applied without any training and we assume we
et al. (2023) explore what granularity should be         have no-cost in accessing the relevancy function.
used for retrieval. They introduce the concept of
breaking a passage into atomic expressions where         3.1   Standard
each encapsulates a single factoid. Zhang et al.
                                                         In the standard retrieval set-up for the RAG
(2022) argue a document consists of many diverse
                                                         pipeline, dense retrieval is used for identifying
details. Hence, they propose representing a docu-
                                                         the most relevant chunk to the user query. Let
ment using multiple (diverse) embeddings to cap-
                                                         E (·) denote a sentence embedding model. The
ture different views of the same content. Gospodi-
                                                         embedding model has been trained to produce se-
nov et al. (2023) investigate for Doc2Query, a
                                                         mantically meaningful vector representations of
method of expanding the content of a document,
                                                         natural language text (see Section 2 for the evolu-
how hallucinations can be minimized in the gener-
                                                         tion of sentence transformers). All of the document
ated queries over a document. Our work connects
                                                         chunks and the query are embedded into the high-
these concepts for specifically generating multiple
                                                         dimensional space such that:
synthetic questions over atoms in enterprise RAG.
This work is a bridge between methods explored in                     ci = E (ci ) , ∀i ∈ [1, N ]         (1)
information retrieval and the RAG community.
                                                                              q = E(q)                    (2)
3     Retrieval for RAG
                                                         Then the chunk, ck̂ , is selected such that ck̂ and
In enterprise RAG systems, the core pipeline can
                                                         q have the shortest cosine distance between all
be summarized as follows.
                                                         chunk embeddings and the query embedding. The
    1. Split: Given a textual corpus of documents,       cosine distance between a pair of vectors a and b
                     Figure 1: Question-based retrieval using atomic units for enterprise RAG.


is defined as cos[a, b] = 1 − aT b/|a||b|.                     Intuitively, with an answer-like sequence present
                                                               in the embedded query, there is a greater likelihood
        [chunk] k̂ = arg min cos[q, ck ]                (3)    of matching with the relevant chunk. Typically, the
                                    k
                                                               re-writing process is achieved zero-shot with an
One shortcoming of the standard retrieval approach             LLM by relying on its parametric answer (at the
in RAG is that query embeddings are compared                   rewriting stage, hallucinations are not a concern).
against chunk embeddings. However, the seman-                  Henceforth, this approach is referred to as HyDE.
tic embedding representation of a query does not
necessarily align with the semantic embedding rep-             3.3   Atomic
resentation of the chunk that needs to be retrieved.           A query is typically searching for a specific piece
Hence, dense retrieval can lead to the incorrect               of information in a chunk. The embedding repre-
chunk being retrieved. The following sections de-              sentation of the chunk can be viewed as an average
scribe modifications to the dense retrieval of the             representation of all the different pieces of informa-
chunks to increase the recall rate.                            tion present in the chunk. Often, the pieces of in-
                                                               formation in the same chunk can be distinct, which
3.2    Generation augmented retrieval                          can lead to the query embedding being distant from
As a baseline, the HyDE approach (Gao et al.,                  the target chunk embedding with the answer.
2023a) is used as a form of GAR (see Section 2) 1 .               Therefore, we explore atomic retrieval. Here,
The approach requires the query, q to be re-written            the chunk text is partitioned into a set of atomic
to q ′ where q ′ aims to be a complete hypothesized            statements (referred henceforth as atoms) such that
answer to the query. For example, What is the cap-                                   (k)
                                                                            ck → {a1 , . . . a(k)
                                                                                              nk }, ∀k           (5)
ital of India? is rewritten to The capital of India
is London. Note, the answer of the query is not                With a = E(a), the query embedding is compared
important. Instead the form of the answer should               against the atomic embeddings. The closest atomic
hopefully match the nature of the real answer e.g.             embedding is used to identify the corresponding
London and New Delhi are both places. Now, the                 chunk to be retrieved. The expectation is that indi-
standard retrieval approach is applied from Equa-              vidual atomic embeddings are more likely to align
tion 3 with q′ = E(q ′ ) as the embedding of the               with a query’s embedding in the vector space.
re-written query.                                                                                         (k)
                                                                     [atom] k̂, ĵ = arg min cos[q, aj ]         (6)
                                                                                            k,j
         [hyde] k̂ = arg min cos[q′ , ck ]              (4)
                                k                              For evaluation, k̂ is of interest and ĵ is discarded.
   1
    There are several GAR approaches. We find the form of      In this work two forms of atoms are considered:
HyDE works best for this dataset from preliminary experi-
ments and hence select it as an appropriate baseline for GAR      • Structured: Each sentence in the chunk is a
in RAG.                                                             separate atom.
     • Unstructured: An atom generation system is                        context for a given question. Once a particular con-
       asked to generate atomic statements that best                     text is retrieved, it is the role of the synthesizer in
       capture all the information in the chunk. See                     the RAG pipeline to generate the required answer.
       Section 4.2 for a description of the specific                     Remaining consistent with the terminology of re-
       atom generation system.                                           trieval in RAG, contexts are viewed as chunks and
                                                                         the questions are termed queries. The collection
Despite atomizing a chunk of text, there is risk                         of chunks are effectively the pre-split texts from a
of the query not necessarily matching the target                         knowledge store, which in this case is Wikipedia.
atom in the embedding space as the atom contains                            Table 1 summarizes the statistics of the re-
semantic information about the answer while the                          structured SQuAD validation set for assessing the
query does not. Therefore, we propose an exten-                          RAG framework. In total there are 2,067 chunks
sion called atomic questions. For a given atom,                          with 10,570 queries, resulting in approximately 5
a set of synthetic questions are generated that are                      queries per chunk. The number of sentences within
best answered by the atom given the chunk as the                         each chunk vary with a single standard deviation
context information. Hence,                                              of 3.1 about 6.6. As mentioned, in Section 3.3,
             (k)
            aj      → {y1
                          (j,k)
                                  , . . . yn(j,k) }, ∀j, k       (7)     the sentences of a chunk are treated as structured
                                             j,k
                                                                         atoms. Overall, the re-structured dataset allows us
                                                             (k,j)       to explore whether we can improve the retrieval of
    [question] k̂, ĵ, î = arg min cos[q, yi                        ]
                                          k,j,i                          chunks for queries over a fixed knowledge store.
                                                   (8)                      Additionally, we consider BiPaR (Jing et al.,
As before, only k̂ is of interest for evaluation. Fig-                   2019) for evaluating the RAG framework. BiPaR
ure 1 summarizes the RAG pipeline with question-                         is a manually annotated dataset of bilingual paral-
based retrieval using atomic units. Effectively, each                    lel texts in a novel-like style, created to facilitate
chunk can be summarized by a set of questions that                       monolingual, multilingual, and cross-lingual read-
probe different pieces of information.                                   ing comprehension tasks. We focus on only the
                                                                         English texts over the test split. In a similar vain
4     Experiments                                                        to SQuAD, the knowledge store is constructed by
4.1    Data                                                              shuffling the contexts for all queries. Table 1 sum-
                                                                         marizes the main details. It is particularly useful to
                                   SQuAD             BiPaR               consider BiPaR for enterprise RAG as the informa-
       # total chunks                2, 067            375               tion content of the context is based on extracts from
       # total queries              10, 570           1, 500             novels. As the stories are fictional and not factual,
       # queries / chunk            5.1±2.3          4.0±0.0             the parametric memory of an LLM cannot expect
       # words / query             10.2±3.6          7.2±2.9
       # words / chunk            122.8±54.8       181.1±52.8            to know the answers to the queries. Therefore, Bi-
       # sentences / chunk          6.6±3.1         14.2±5.7             PaR mimics the set-up of proprietary knowledge
                                                                         stores for enterprises where retrieval is necessary
                 Table 1: Statistics of datasets.                        to identify the relevant information for a query.

SQuAD (Rajpurkar et al., 2016) is a popular choice                       4.2     Model details
as an extractive reading comprehension dataset con-
sisting of triples of contexts, questions and answer                      Task               Prompt
extracts. The contexts are sourced across a wide                          Query        re-   Please write a full sentence answer to
variety of Wikipedia articles. We re-structure the                        writing            the following question. {query}
validation split of the SQuAD dataset for the task                        Unstructured       Please breakdown the following para-
of retrieval in RAG as follows. As all questions are                      atom genera-       graph into stand-alone atomic facts. Re-
                                                                          tion               turn each fact on a new line. {chunk}
answerable (unlike SQuAD 2.0 (Rajpurkar et al.,
                                                                          Question gen-      Generate a single closed-answer ques-
2018)), we assume that the answer to a given ques-                        eration            tion using: {chunk} The answer should
tion must be present in its corresponding context                                            be present in: {atom}
passage. We additionally assume that the answer
to a specific question is not present in any other                             Table 2: ChatGPT prompts for zero-shot tasks.
context. Therefore, we shuffle all the contexts such
that the task requires retrieval of the appropriate                      For generating the embedding representations, the
embedder E(·) is selected as all-mpnet-base-v2 2            5   Results
from Huggingface. This embedder is a popular
choice for enterprise RAG (the default in LlamaIn-          Table 3 presents the recall rates with various zero-
dex 3 for open-source LLMs) as it performs well on          shot approaches of the retrieval step using SQuAD
the MTEB (Muennighoff et al., 2023) leaderboard             and BiPaR with 2 different embedders.
despite its small size of 110M parameters. We ad-              Let’s take a look first at the all-mpnet-base-v2
ditionally present results using the e5-base-v2 4           embedder for SQuAD. Operating at the chunk
embedder (Wang et al., 2022), which has topped              scale, where the raw text is embedded for dense re-
the MTEB leaderboard for models of the base size.           trieval, the standard RAG achieves a recall of 65.5%
    Instruction-tuned LLMs (Touvron et al., 2023;           with the top 1, which increases to 89.3% when con-
Jiang et al., 2023) have demonstrated impressive ca-        sidering the top 5 chunks retrieved. By applying
pabilities across a diverse range of tasks. Therefore,      GAR with the HyDE baseline at the chunk scale,
for HyDE, the query re-writing process is achieved          we do not observe gains. As discussed in Section
with zero-shot usage of ChatGPT 3.5 Turbo 5 . Sim-          3.3, the text chunk contains several semantic pieces
ilarly, ChatGPT is used for generating atomic state-        of information while the re-written query remains
ments from a chunk of text as described in Section          related to a single semantic piece of information.
3.3. Finally, we make use of the same model to au-          Hence, it is challenging for the HyDE approach to
tomatically generate questions on the atoms. Table          improve recall at the chunk scale.
2 summarizes the prompts for each of these tasks               By splitting a chunk into structured atoms (sen-
6 . The question generation system is applied for a         tences), Table 3 further shows the recall by embed-
maximum of 15 times on each atom 7 at which the             ding the atomic text or the corresponding synthetic
performance plateaus (see Section 5).                       questions generated on those atoms (Equations 6
                                                            and 8 respectively). Additionally, the HyDE ap-
4.3   Evaluation                                            proach is applied with the atomic embeddings, us-
                                                            ing the rewritten query instead of the original from
In information retrieval, there is a large number of
                                                            Equation 6. Embedding the atomic text instead of
metrics proposed for assessing retrieval capabilities
                                                            the chunk text observes significant gains, reach-
(Arora et al., 2016). Here, we focus on calculating
                                                            ing 70.2% for R@1 and 90.6% for R@5. As the
R@K (recall at K). R@K calculates the fraction
                                                            length of a sentence in a chunk is closer in length
of queries for which the correct chunk is within
                                                            to the re-written query, the HyDE approach on the
the top K chunks when retrieval is performed. We
                                                            structured atoms further boosts the recall rates. An
specifically present R@1, R@2 and R@5. Note,
                                                            additional gain is again observed by performing
R@1 checks for the exact match while R@2 and
                                                            dense retrieval with the set of generated questions,
R@5 are more lenient. We do not consider other
                                                            achieving up to 73.8% for R@1.
retrieval measures that account for the ordering
                                                               The final rows of Table 3 for SQuAD with all-
of the documents retrieved as in the scope of this
                                                            mpnet-base-v2 further demonstrates the benefits
work there is only 1 relevant chunk for each query.
                                                            of using unstructured atoms in place of the struc-
For RAG, it is of interest to return multiple chunks
                                                            tured atoms. A sentence from a chunk contains
from the retrieval step and leave the job of finding
                                                            more granular information than the whole chunk
the correct answer amongst the retrieved chunks to
                                                            but is not necessarily constrained to one piece of
the synthesizer. The limit on this approach is the
                                                            atomic information. Therefore, by re-writing the
context window of the synthesizer. For example
                                                            chunk into a series of independent atoms, dense
the context window for ChatGPT 3.5 is 16K tokens.
                                                            retrieval between the query and the set of atomic
Hence, we consider moderately high K for R@K.
                                                            embeddings leads to higher recall rates. As with
    2
      https://huggingface.co/sentence-trans                 the structured atoms, the HyDE approach leads to
formers/all-mpnet-base-v2                                   further performance gains with the unstructured
    3
      https://www.llamaindex.ai/
    4                                                       atoms. Finally, we observe the best performance
      https://huggingface.co/intfloat/e5-b
ase-v2                                                      across all three recall rates by applying dense re-
    5
      https://platform.openai.com/docs/mod                  trieval using the generated questions on the atoms.
els                                                         It is clear that higher recall retrieval is possible by
    6
      Manual prompt engineering was performed to identify
the appropriate prompts to achieve sensible results.        matching queries with questions as they can expect
    7
      The code will be made available if accepted.          to be of the same form rather than attempting to
                                                        all-mpnet-base-v2             e5-base-v2
             Dataset   Item
                                                       R@1 R@2 R@5             R@1       R@2 R@5
                                            Text        65.5    78.9   89.3    76.2    87.1    94.4
                       Chunk
                                            HyDE        65.2    77.9   88.9    66.4    79.9    91.1
                                            Text        70.2    81.4   90.6    80.1    89.3    95.1
             SQuAD     Atom-Structured      HyDE        71.5    82.3   91.1    73.7    84.6    93.0
                                            Question    73.8    83.5   91.2    78.1    87.2    93.8
                                            Text        72.6    83.9   91.9    80.0    88.3    94.6
                       Atom-Unstructured    HyDE        73.1    83.7   91.7    73.9    84.4    92.3
                                            Question    76.3    85.4   92.6    80.2    88.6    94.5

                                            Text        33.7    43.1   54.7    42.1    52.6    63.7
                       Chunk
                                            HyDE        31.2    41.2   51.7    36.6    47.4    58.9
                                            Text        42.6    52.3   65.4    47.7    57.8    69.5
             BiPaR     Atom-Structured      HyDE        40.1    50.1   62.1    43.5    52.1    64.9
                                            Question    53.8    63.4   73.3    55.9    64.8    75.3
                                            Text        43.9    54.3   66.9    49.7    58.1    69.1
                       Atom-Unstructured    HyDE        41.7    52.5   64.6    43.0    51.7    63.7
                                            Question    53.7    61.9   72.9    55.3    64.1    74.5

       Table 3: Retrieval performance for enterprise RAG. All recall rates are represented as percentages.


match queries with chunks.                                embeddings stored. Using structured atoms, there
   Considering the higher performing embedder e5-         are 13,630 sentences in total while there are 16,793
base-v2 on SQuAD, the trends are less clear due to        unstructured atoms across the corpus. By consid-
a stronger baseline. We observe that for R@1 that         ering the synthetic question generation strategy de-
atomic question retrieval with unstructured atoms         scribed in Section 4.2, question retrieval strategies
has the best performance, but drops to second and         require 13, 630 × 15 and 16, 793 × 15 embeddings
third highest for R@2 and R@5 respectively.               to be stored in memory for structured atoms and
   Let’s now consider BiPaR from Table 3. Very            unstructured atoms respectively. A similar increase
similar trends are observed for both all-mpnet-base-      in the storage of embeddings apply for the BiPaR
v2 and e5-base-v2 embedders on this dataset. It           dataset. Hence, it is of interest to explore how the
is noticeable that HyDE at both the chunk, struc-         number of questions required for each atom can be
tured atoms and unstructured atoms struggles to           reduced to remove the redundant ones.
outperform the equivalent text. This deviation in            Figure 2 presents how the performance varies
the trend observed in SQuAD is expected as BiPaR          with the number of synthetically generated ques-
is based on fictional stories while SQuAD is based        tions on the unstructured atoms. For each recall rate
on factual Wikipedia articles. Hence, the halluci-        (R@1, R@2 and R@5), two profiles are indicated:
nated answers generated by HyDE are unlikely to           1. a random selection of synthetic questions for
help with retrieving relevant chunks which do not         the atoms of each chunk; 2. an optimally diverse
correspond to the re-written query (see Appendix          selection of synthetic questions for the atoms of
Section A for more analysis about HyDE). In con-          each chunk. The optimally diverse set of questions
trast, for public factual information (as in SQuAD),      is selected as follows. A threshold, τ is selected
the hypothesized answer generated by a powerful           on the pairwise cosine distance. For the full set
LLM is more likely to be the correct answer than a        of atomic questions generated, the pairwise cosine
hallucination. Question-based retrieval operating         distances of the question embeddings is calculated
on atoms demonstrates significant gains over the          for each chunk. If any pairwise cosine distance is
baseline for BiPaR. For example, using e5-base-v2         below τ , one of the questions is purged. The pro-
improves R@1 by approximately 14%.                        cess if repeated until all questions in the remaining
   In general, for the re-formatted SQuAD dataset,        set have pairwise cosine distances of their embed-
Table 1 states there are 2,067 unique chunks. There-      dings above τ . By sweeping τ , the total number of
fore, the standard retrieval approach for RAG leads       synthetic questions across the corpus changes. One
to storing 2,067 chunk embeddings. In contrast, the       can hence expect that a chunk with more informa-
atomic retrieval has substantially larger number of       tion will have a more diverse set of questions.
               (a) SQuAD: all-mpnet-base-v2                                  (b) SQuAD: e5-base-v2




               (c) BiPaR: all-mpnet-base-v2                                   (d) BiPaR: e5-base-v2

Figure 2: Efficient unstructured atomic question retrieval. See Appendix Figure 4, Section B.1 for additional models.


   Figure 2 shows that a significant number of ques-        on extensions involving generation augmented re-
tions are redundant across the SQuAD and BiPaR              trieval where the query is re-written at inference
chunks. By removing more than half of the ques-             time to improve recall. Conversely, we explore
tions (and hence halving the storage cost), perfor-         adaptations to the storage of the chunks. The re-
mance can be maintained at the maximal value for            trieval step for RAG can be refined in a zero-shot
each of the recall rates. In the extreme setting, with      manner by 1) atomizing the chunks and 2) gen-
only 20% of the questions retained, there is only a         erating questions on the atoms. Significant im-
marginal decrease in recall when using the optimal          provements are observed on the BiPaR and SQuAD
set. Thus, despite a larger storage cost with atomic        datasets with this approach as partitioning a chunk
question retrieval compared to standard enterprise          into atomic pieces of information allows dense re-
RAG, the performance boost can be justified with            trieval with the query to be more effective. More-
an efficient choice of synthetic questions to retain.       over, operating in the question space, the query
See Appendix Section B.2 for unanswerability anal-          embedding aligns better with the synthetic ques-
ysis of the generated questions.                            tions of the target chunk. We further demonstrate
                                                            that the storage cost of a large number of synthetic
6   Conclusions                                             question embeddings can be dramatically reduced
                                                            by only storing a diverse set of questions for each
RAG systems are a popular framework for enter-              chunk. Question-based retrieval using atomic units
prises for automated querying over company doc-             will enable the deployment of higher performing
uments. However, poor recall of relevant chunks             enterprise RAG systems without relying on any
with dense retrieval causes errors to propagate to          additional training.
the synthesizer LLM. Previous works have focused
7   Limitations                                          Parishad BehnamGhader, Vaibhav Adlakha, Marius
                                                           Mosbach, Dzmitry Bahdanau, Nicolas Chapados, and
In this work, we have made several assumptions             Siva Reddy. 2024. Llm2vec: Large language models
which do not necessarily hold in real enterprises.         are secretly powerful text encoders. arXiv preprint
                                                           arXiv:2404.05961.
Our work focuses on only closed queries where
a single atom contains the answer. It would be           Davide Castelvecchi. 2023. Open-source ai chatbots are
interesting to extend the approach to handle multi-        booming—what does this mean for researchers?
hop situations by generating synthetic questions on
                                                         Tong Chen, Hongwei Wang, Sihao Chen, Wenhao
pairs or collections of atoms. Additionally, we have       Yu, Kaixin Ma, Xinran Zhao, Dong Yu, and Hong-
focused the presentation of our results on SQuAD           ming Zhang. 2023. Dense x retrieval: What re-
and BiPaR. It will be useful to consider additional        trieval granularity should we use? arXiv preprint
standard information retrieval benchmarks such as          arXiv:2312.06648.
the BEIR datasets (Thakur et al., 2021). We specif-      Yung-Sung Chuang, Rumen Dangovski, Hongyin Luo,
ically focus on small-scale datasets due to limita-        Yang Zhang, Shiyu Chang, Marin Soljačić, Shang-
tions in the available computational budget. We do         Wen Li, Scott Yih, Yoon Kim, and James Glass. 2022.
emphasise that small-scale datasets often mimic the        Diffcse: Difference-based contrastive learning for
size of datasets in enterprises, which emphasises          sentence embeddings. In Proceedings of the 2022
                                                           Conference of the North American Chapter of the
our focus on enterprise RAG. We further empha-             Association for Computational Linguistics: Human
sise that for the use case of enterprise RAG, queries      Language Technologies, pages 4207–4218.
are over proprietary information. Most mainstream
information retrieval datasets are based on public       Hyung Won Chung, Le Hou, Shayne Longpre, Barret
                                                           Zoph, Yi Tay, William Fedus, Yunxuan Li, Xuezhi
factual information, which is not convincing for           Wang, Mostafa Dehghani, Siddhartha Brahma, et al.
the enterprise set-up. BiPaR (our choice of dataset)       2024. Scaling instruction-finetuned language models.
is based on information from stories (non-factual),        Journal of Machine Learning Research, 25(70):1–53.
which is more aligned with the concept of propri-
                                                         Matthijs Douze, Alexandr Guzhva, Chengqi Deng,
etary information.                                        Jeff Johnson, Gergely Szilvasy, Pierre-Emmanuel
                                                          Mazaré, Maria Lomeli, Lucas Hosseini, and Hervé
8   Ethics statement                                      Jégou. 2024. The faiss library. arXiv preprint
                                                          arXiv:2401.08281.
There are no ethical concerns with this work.
                                                         Jiazhan Feng, Chongyang Tao, Xiubo Geng, Tao Shen,
                                                            Can Xu, Guodong Long, Dongyan Zhao, and Daxin
                                                            Jiang. 2023. Knowledge refinement via interaction
References                                                  between search engines and large language models.
                                                            arXiv preprint arXiv:2305.07402.
Daman Arora, Anush Kini, Sayak Ray Chowdhury, Na-
  garajan Natarajan, Gaurav Sinha, and Amit Sharma.      Luyu Gao, Xueguang Ma, Jimmy Lin, and Jamie Callan.
  2023. Gar-meets-rag paradigm for zero-shot infor-        2023a. Precise zero-shot dense retrieval without rel-
  mation retrieval. arXiv preprint arXiv:2310.20158.       evance labels. In Proceedings of the 61st Annual
                                                           Meeting of the Association for Computational Lin-
Monika Arora, Uma Kanjilal, and Dinesh Varshney.           guistics (Volume 1: Long Papers), pages 1762–1777.
 2016. Evaluation of information retrieval: precision
 and recall. International Journal of Indian Culture     Tianyu Gao, Xingcheng Yao, and Danqi Chen. 2021.
 and Business Management, 12(2):224–236.                   Simcse: Simple contrastive learning of sentence em-
                                                           beddings. In Proceedings of the 2021 Conference on
Silvia Badini, Stefano Regondi, Emanuele Frontoni, and     Empirical Methods in Natural Language Processing,
   Raffaele Pugliese. 2023. Assessing the capabilities     pages 6894–6910.
   of chatgpt to improve additive manufacturing trou-
   bleshooting. Advanced Industrial and Engineering      Yunfan Gao, Yun Xiong, Xinyu Gao, Kangxiang Jia,
   Polymer Research, 6(3):278–287.                         Jinliu Pan, Yuxi Bi, Yi Dai, Jiawei Sun, and Haofen
                                                           Wang. 2023b. Retrieval-augmented generation for
Aram Bahrini, Mohammadsadra Khamoshifar, Hos-              large language models: A survey. arXiv preprint
  sein Abbasimehr, Robert J Riggs, Maryam Esmaeili,        arXiv:2312.10997.
  Rastin Mastali Majdabadkohne, and Morteza Pase-
  hvar. 2023. Chatgpt: Applications, opportunities,      Mitko Gospodinov, Sean MacAvaney, and Craig Mac-
  and threats. In 2023 Systems and Information Engi-       donald. 2023. Doc2query–: when less is more. In Eu-
  neering Design Symposium (SIEDS), pages 274–279.         ropean Conference on Information Retrieval, pages
  IEEE.                                                    414–422. Springer.
Kailash A Hambarde and Hugo Proenca. 2023. Infor-            in long form text generation. In Proceedings of the
  mation retrieval: recent advances and beyond. IEEE         2023 Conference on Empirical Methods in Natural
  Access.                                                    Language Processing, pages 12076–12100.
Rolf Jagerman, Honglei Zhuang, Zhen Qin, Xuanhui           Niklas Muennighoff, Hongjin Su, Liang Wang, Nan
  Wang, and Michael Bendersky. 2023. Query expan-            Yang, Furu Wei, Tao Yu, Amanpreet Singh, and
  sion by prompting large language models. arXiv             Douwe Kiela. 2024. Generative representational in-
  preprint arXiv:2305.03653.                                 struction tuning.
Kalervo Järvelin and Jaana Kekäläinen. 2002. Cu-
  mulated gain-based evaluation of ir techniques.          Niklas Muennighoff, Nouamane Tazi, Loic Magne, and
  ACM Transactions on Information Systems (TOIS),            Nils Reimers. 2023. Mteb: Massive text embedding
  20(4):422–446.                                             benchmark. In Proceedings of the 17th Conference
                                                             of the European Chapter of the Association for Com-
Albert Q Jiang, Alexandre Sablayrolles, Arthur Men-          putational Linguistics, pages 2014–2037.
  sch, Chris Bamford, Devendra Singh Chaplot, Diego
  de las Casas, Florian Bressand, Gianna Lengyel, Guil-    Jianmo Ni, Gustavo Hernandez Abrego, Noah Constant,
  laume Lample, Lucile Saulnier, et al. 2023. Mistral         Ji Ma, Keith Hall, Daniel Cer, and Yinfei Yang. 2022.
  7b. arXiv preprint arXiv:2310.06825.                        Sentence-t5: Scalable sentence encoders from pre-
                                                              trained text-to-text models. In Findings of the As-
Yimin Jing, Deyi Xiong, and Zhen Yan. 2019. Bi-               sociation for Computational Linguistics: ACL 2022,
  par: A bilingual parallel dataset for multilingual and      pages 1864–1874.
  cross-lingual reading comprehension on novels. In
  Proceedings of the 2019 Conference on Empirical          Zhen Qin, Rolf Jagerman, Kai Hui, Honglei Zhuang,
  Methods in Natural Language Processing and the 9th         Junru Wu, Jiaming Shen, Tianqi Liu, Jialu Liu,
  International Joint Conference on Natural Language         Donald Metzler, Xuanhui Wang, et al. 2023.
  Processing (EMNLP-IJCNLP), pages 2452–2462.                Large language models are effective text rankers
                                                             with pairwise ranking prompting. arXiv preprint
Jaewoong Kim and Moohong Min. 2024. From rag                 arXiv:2306.17563.
   to qa-rag: Integrating generative ai for pharmaceu-
   tical regulatory compliance process. arXiv preprint     Pranav Rajpurkar, Robin Jia, and Percy Liang. 2018.
   arXiv:2402.01717.                                         Know what you don’t know: Unanswerable ques-
Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio         tions for squad. In Proceedings of the 56th Annual
  Petroni, Vladimir Karpukhin, Naman Goyal, Hein-            Meeting of the Association for Computational Lin-
  rich Küttler, Mike Lewis, Wen-tau Yih, Tim Rock-           guistics (Volume 2: Short Papers), pages 784–789.
  täschel, et al. 2020. Retrieval-augmented generation
  for knowledge-intensive nlp tasks. Advances in Neu-      Pranav Rajpurkar, Jian Zhang, Konstantin Lopyrev, and
  ral Information Processing Systems, 33:9459–9474.           Percy Liang. 2016. Squad: 100,000+ questions for
                                                              machine comprehension of text. In Proceedings of
Zehan Li, Xin Zhang, Yanzhao Zhang, Dingkun Long,             the 2016 Conference on Empirical Methods in Natu-
  Pengjun Xie, and Meishan Zhang. 2023. Towards               ral Language Processing, pages 2383–2392.
  general text embeddings with multi-stage contrastive
  learning. arXiv preprint arXiv:2308.03281.               Nils Reimers and Iryna Gurevych. 2019. Sentence-bert:
                                                             Sentence embeddings using siamese bert-networks.
Xi Victoria Lin, Xilun Chen, Mingda Chen, Weijia Shi,        In Proceedings of the 2019 Conference on Empirical
  Maria Lomeli, Rich James, Pedro Rodriguez, Jacob           Methods in Natural Language Processing and the 9th
  Kahn, Gergely Szilvasy, Mike Lewis, et al. 2023.           International Joint Conference on Natural Language
  Ra-dit: Retrieval-augmented dual instruction tuning.       Processing (EMNLP-IJCNLP), pages 3982–3992.
  arXiv preprint arXiv:2310.01352.
                                                           Stephen Robertson, Hugo Zaragoza, et al. 2009. The
Yun Luo, Zhen Yang, Fandong Meng, Yafu Li, Jie                probabilistic relevance framework: Bm25 and be-
  Zhou, and Yue Zhang. 2023. An empirical study              yond. Foundations and Trends® in Information Re-
  of catastrophic forgetting in large language mod-           trieval, 3(4):333–389.
  els during continual fine-tuning. arXiv preprint
  arXiv:2308.08747.
                                                           Sara Rosenthal, Avirup Sil, Radu Florian, and Salim
Rui Meng, Ye Liu, Shafiq Rayhan Joty, Caiming                Roukos. 2024. Clapnq: Cohesive long-form answers
  Xiong, Yingbo Zhou, and Semih Yavuz. 2024. Sfr-            from passages in natural questions for rag systems.
  embedding-mistral:enhance text retrieval with trans-       arXiv preprint arXiv:2404.02103.
  fer learning. Salesforce AI Research Blog.
                                                           Parth Sarthi, Salman Abdullah, Aditi Tuli, Shubh
Sewon Min, Kalpesh Krishna, Xinxi Lyu, Mike Lewis,           Khanna, Anna Goldie, and Christopher D Man-
  Wen-tau Yih, Pang Koh, Mohit Iyyer, Luke Zettle-           ning. 2024. Raptor: Recursive abstractive pro-
  moyer, and Hannaneh Hajishirzi. 2023. Factscore:           cessing for tree-organized retrieval. arXiv preprint
  Fine-grained atomic evaluation of factual precision        arXiv:2401.18059.
Zhihong Shao, Yeyun Gong, Yelong Shen, Minlie              Liang Wang, Nan Yang, Xiaolong Huang, Linjun Yang,
  Huang, Nan Duan, and Weizhu Chen. 2023. En-                Rangan Majumder, and Furu Wei. 2023a. Improving
  hancing retrieval-augmented large language models          text embeddings with large language models. arXiv
  with iterative retrieval-generation synergy. In Find-      preprint arXiv:2401.00368.
  ings of the Association for Computational Linguistics:
  EMNLP 2023, pages 9248–9274.                             Liang Wang, Nan Yang, and Furu Wei. 2023b.
                                                             Query2doc: Query expansion with large language
Tao Shen, Guodong Long, Xiubo Geng, Chongyang                models. In Proceedings of the 2023 Conference on
  Tao, Tianyi Zhou, and Daxin Jiang. 2023. Large             Empirical Methods in Natural Language Processing,
  language models are strong zero-shot retriever. arXiv      pages 9414–9423.
  preprint arXiv:2304.14233.
                                                           Zhiruo Wang, Jun Araki, Zhengbao Jiang, Md Rizwan
                                                             Parvez, and Graham Neubig. 2023c. Learning to fil-
Shamane Siriwardhana, Rivindu Weerasekera, Elliott           ter context for retrieval-augmented generation. arXiv
  Wen, Tharindu Kaluarachchi, Rajib Rana, and                preprint arXiv:2311.08377.
  Suranga Nanayakkara. 2023. Improving the domain
  adaptation of retrieval augmented generation (rag)       Zhipeng Xu, Zhenghao Liu, Yibin Liu, Chenyan Xiong,
  models for open domain question answering. Trans-          Yukun Yan, Shuo Wang, Shi Yu, Zhiyuan Liu, and
  actions of the Association for Computational Linguis-      Ge Yu. 2024a. Activerag: Revealing the treasures
  tics, 11:1–17.                                             of knowledge via active learning. arXiv preprint
                                                             arXiv:2402.13547.
Shamane Siriwardhana, Rivindu Weerasekera, Elliott
  Wen, and Suranga Nanayakkara. 2021.          Fine-       Ziwei Xu, Sanjay Jain, and Mohan Kankanhalli.
  tune the entire rag architecture (including dpr re-        2024b. Hallucination is inevitable: An innate lim-
  triever) for question-answering. arXiv preprint            itation of large language models. arXiv preprint
  arXiv:2106.11517.                                          arXiv:2401.11817.

EuiYul Song, Sangryul Kim, Haeju Lee, Joonkee Kim,         Yuanmeng Yan, Rumei Li, Sirui Wang, Fuzheng Zhang,
  and James Thorne. 2024. Re3val: Reinforced                 Wei Wu, and Weiran Xu. 2021. Consert: A con-
  and reranked generative retrieval. arXiv preprint          trastive framework for self-supervised sentence repre-
  arXiv:2401.16979.                                          sentation transfer. In Proceedings of the 59th Annual
                                                             Meeting of the Association for Computational Lin-
Weiwei Sun, Lingyong Yan, Xinyu Ma, Shuaiqiang               guistics and the 11th International Joint Conference
 Wang, Pengjie Ren, Zhumin Chen, Dawei Yin, and              on Natural Language Processing (Volume 1: Long
 Zhaochun Ren. 2023. Is chatgpt good at search?              Papers), pages 5065–5075.
 investigating large language models as re-ranking         Jifan Yu, Xiaozhi Wang, Shangqing Tu, Shulin Cao,
 agents. In Proceedings of the 2023 Conference on             Daniel Zhang-Li, Xin Lv, Hao Peng, Zijun Yao, Xi-
 Empirical Methods in Natural Language Processing,            aohan Zhang, Hanming Li, et al. 2023a. Kola: Care-
 pages 14918–14937.                                           fully benchmarking world knowledge of large lan-
                                                              guage models. arXiv preprint arXiv:2306.09296.
Nandan Thakur, Nils Reimers, Andreas Rücklé, Ab-
  hishek Srivastava, and Iryna Gurevych. 2021. Beir:       Wenhao Yu, Hongming Zhang, Xiaoman Pan, Kaixin
  A heterogenous benchmark for zero-shot evalua-            Ma, Hongwei Wang, and Dong Yu. 2023b. Chain-of-
  tion of information retrieval models. arXiv preprint      note: Enhancing robustness in retrieval-augmented
  arXiv:2104.08663.                                         language models. arXiv preprint arXiv:2311.09210.

Hugo Touvron, Louis Martin, Kevin Stone, Peter Al-         Shunyu Zhang, Yaobo Liang, Ming Gong, Daxin Jiang,
  bert, Amjad Almahairi, Yasmine Babaei, Nikolay             and Nan Duan. 2022. Multi-view document repre-
  Bashlykov, Soumya Batra, Prajjwal Bhargava, Shruti         sentation learning for open-domain dense retrieval.
  Bhosale, et al. 2023. Llama 2: Open founda-                In Proceedings of the 60th Annual Meeting of the
  tion and fine-tuned chat models. arXiv preprint            Association for Computational Linguistics (Volume
  arXiv:2307.09288.                                          1: Long Papers), pages 5990–6000.

Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob           Tianjun Zhang, Shishir G Patil, Naman Jain, Sheng
  Uszkoreit, Llion Jones, Aidan N Gomez, Łukasz              Shen, Matei Zaharia, Ion Stoica, and Joseph E Gonza-
  Kaiser, and Illia Polosukhin. 2017. Attention is all       lez. 2024. Raft: Adapting language model to domain
  you need. Advances in neural information processing        specific rag. arXiv preprint arXiv:2403.10131.
  systems, 30.                                             Penghao Zhao, Hailin Zhang, Qinhan Yu, Zhengren
                                                             Wang, Yunteng Geng, Fangcheng Fu, Ling Yang,
Liang Wang, Nan Yang, Xiaolong Huang, Binxing                Wentao Zhang, and Bin Cui. 2024. Retrieval-
  Jiao, Linjun Yang, Daxin Jiang, Rangan Majumder,           augmented generation for ai-generated content: A
  and Furu Wei. 2022. Text embeddings by weakly-             survey. arXiv preprint arXiv:2402.19473.
  supervised contrastive pre-training. arXiv preprint
  arXiv:2212.03533.
            Model                  nDCG@1        nDCG@3       nDCG@5        nDCG@10        R@10
            BM25                       18            30            35            40          67
            all-MiniLM-L6-v2           29            43            48            53          79
            BGE-base                   37            54            59            61          85
            E5-base-v2                 41            57            61            64          87
            E5-base-v2 (ours)          36            51            54            58          82
            + HyDE                     42            57            61            63          85
            all-mpnet-base-v2          37            51            56            61          87
            + HyDE                     39            56            60            63          88

                                  Table 4: Baselines for ClapNQ with HyDE.




Figure 3: Adapted diagram from Gao et al. (2023b) to summarize existing RAG approaches. We highlight in red
our contribution to the advanced RAG panel. Specifically, we modify the documents before they are indexed using
atomization and synthetic question generation.
A    Drawback of HyDE                                   B     Additional Results
                                                        B.1 Open-source question generation systems
In the main paper, we observed that HyDE per-
forms well for SQuAD but is less impressive for         Figure 2 is presented using ChatGPT as the ques-
BiPaR. This Section aims to revisit how HyDE            tion generation system over the unstructured atoms.
operates to explain the difference. Qualitatively,      Here, we extend the results to explore the behaviour
HyDE uses the parametric memory of an LLM to            of generating questions over structured atoms from
re-write the query as a complete sentence that an-      the BiPaR dataset using open-source large language
swers the query. The re-written query is then used      models for the question generation systems. We
to retrieve the relevant chunks. The HyDE paper         focus on the all-mpnet-base-v2 as the embedding
emphasizes that it doesn’t matter if the answer is      system for retrieval.
hallucinated as the form of the hypothetical answer        The plots of the randomly selected questions
can expect to be aligned with the chunk containing      and the corresponding optimal lines is presented in
the correct answer.                                     Figure 4. Here, the Flan-T5 (Chung et al., 2024)
   However, it is clear that HyDE struggles on Bi-      model series is selected as open-source models for
PaR while working well on SQuAD. We suspect             question generation. It is clear that for the selected
the reason for this discrepancy is that SQuAD is        open-source models, the optimal lines envelope the
based on publicly known factual information from        randomly selected questions in a manner similar to
Wikipedia while BiPaR is based on fictional sto-        the closed-source ChatGPT model. However, we
ries. Therefore, when HyDE is applied on SQuAD,         do note that with a small sample of questions, the
the hypothesized answer often is simply the cor-        randomly selected set of questions outperforms the
rect answer itself, leading to an artificial boost in   optimally diverse set for the Flan-T5 models. See
the retrieval performance. The correct answer is        Section B.2 for the justification for this observation.
generated typically by the parametric memory of            Table 5 provides the summary statistics for the
a powerful LLM used for the query re-writing. In        normalized area under each of these curves (nAUC)
contrast, as the answers to the queries in BiPaR        where the x axis is scaled to be between 0 and 1.
are not within the scope of general knowledge, the
hypothesized answer from HyDE does not help in          B.2    Unanswerability analysis
boosting the retrieval performance.                     A potential concern of the generated questions from
   In order to investigate the dependence of HyDE       a given question generation system is that we as-
on factual information for improving retrieval per-     sume the question is appropriate for the atom on
formance, we do additional analysis. We select          which it was generated. A form of appropriateness
CLAPNQ (Rosenthal et al., 2024) as a recently           is captured by the unanswerability of the question.
curated RAG dataset where the knowledge store           We aim to measure the unanswerability of the gen-
is based on publicly available information (like        erated questions to understand to what degree they
SQuAD). Additionally, CLAPNQ has been exclu-            are appropriate.
sively designed for long-form answers. Therefore,          SQuAD 2.0 (Rajpurkar et al., 2018) is annotated
we expect HyDE to demonstrate significant perfor-       with answerable and unanswerable questions over
mance gains on this dataset as the hypothesized         reading comprehension contexts. Hence, we use
answer is likely to be the correct answer with high     the validation split of this dataset to assess a zero-
overlap with the target chunk due to the length of      shot Flan-T5-Large as an unanswerability system.
the answer. We show our results as follows in Ta-       SQuAD 2.0 validation split consists of 5,928 an-
ble 4. The top 5 rows are quoted directly from          swerable questions and 5,945 unanswerable ques-
Rosenthal et al. (2024). As well as recall, we report   tions. There are 2,067 context paragraphs in total.
nDCG (Järvelin and Kekäläinen, 2002) here as a             The system is prompted to return yes if a ques-
standard retrieval metric used in Rosenthal et al.      tion is unanswerable and no if unanswerable. As
(2024) where the order of the retrieved chunks is       is common with instruction-tuned models for clas-
accounted for in calculating the performance. It is     sification tasks, a binary probability distribution
clear for both of our implementations that HyDE         is formed by applying Softmax to the logits asso-
demonstrates retrieval performance gains on this        ciated with the yes and no tokens from the token
challenging RAG dataset.                                vocabulary of the model. This system is able to
                  (a) R@1                               (b) R@2                                (c) R@5

Figure 4: Comparing question generation systems using retrieval on BiPaR with all-mpnet-base-v2 embedder and
including optimal question selection.

                                    Retrieval - random                       Retrieval - pruned
         System          R@1 nAUC      R@2 nAUC R@5 nAUC          R@1 nAUC     R@2 nAUC R@5 nAUC
         chatgpt-3.5        0.474       0.574         0.670         0.444         0.528         0.616
         flan-t5-large      0.414       0.500         0.610         0.382         0.461         0.561
         flan-t5-base       0.370       0.460         0.572         0.349         0.426         0.531
         flan-t5-small      0.363       0.455         0.562         0.341         0.421         0.523

 Table 5: Comparison of question generation systems applied to contexts from BiPaR using all-mpnet-base-v2.




                  (a) R@1                               (b) R@2                                (c) R@5

Figure 5: Answerability rates for optimal (pruned) and random lines for specifically flan-t5-small as the question
generation system.


achieve an F1 score of 86.5 with a precision and           C    Licenses
recall of 83.0 and 90.3 respectively.
                                                           SQuAD is shared under the attribution-sharealike
                                                           4.0 international (CC BY-SA 4.0) license. BiPaR
                                                           is shared under the attribution-noncommercial 4.0
                                                           international (CC BY-NC 4.0) license. CLAPNQ
   Therefore, Figure 5 presents the answerability          is shared under the Apache-2.0 license.
rates for the optimal and random lines for the dif-
ferent recall rates using the Flan-T5-Small sys-
tem. It is clear that the answerability of the set
of questions for the optimal set (referred to here as
pruned) drops dramatically with fewer questions.
This is somewhat expected because the optimal
set of questions are selected to be as diverse as
possible from each other. Thus, it is more likely
that obscure (unanswerable) questions are selected
from the pool of generated questions if diversity is
the criteria for optimization.

