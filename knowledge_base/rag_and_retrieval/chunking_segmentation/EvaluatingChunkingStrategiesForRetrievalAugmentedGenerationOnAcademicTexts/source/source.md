# Evaluating Chunking Strategies for Retrieval-Augmented Generation on Academic Texts
Source: https://arxiv.org/abs/2607.01852
Kind: pdf
Fetched: 2026-10-17T05:15:52.738504+00:00
Tool: pdftotext
Research-Target: chunking: fixed vs recursive vs semantic on academic texts, RAGAS numbers, the reliability limits of faithfulness noted
Topic: rag_and_retrieval

                                                 Evaluating Chunking Strategies for
                                        Retrieval-Augmented Generation on Academic Texts
                                                  Valentin J. J. Kreileder                       Johannes Reisinger                          Andreas Fischer
                                                     Computer Science                           Computer Science                           Computer Science
                                              Deggendorf Institute of Technology         Deggendorf Institute of Technology         Deggendorf Institute of Technology
                                                   Deggendorf, Germany                        Deggendorf, Germany                        Deggendorf, Germany
                                                     kreileder@gmx.net                     johannes.reisinger@th-deg.de                 andreas.fischer@th-deg.de



                                           Abstract—Retrieval-Augmented Generation (RAG) systems use                               II. R ELATED W ORK
                                        the question-answering capabilities of Large Language Models




arXiv:2607.01852v1 [cs.IR] 2 Jul 2026
                                        (LLMs) to access information outside their parameters. We                Qu et al. demonstrate that plain fixed-size chunking is
                                        evaluate if cluster-based semantic chunking improves retrieval        the most cost-effective approach [2]. Their experiments were
                                        and answer quality compared to fixed-size and recursive chunk-        conducted on a mixture of datasets including both original and
                                        ing evaluating on long, structured academic theses using the
                                        Retrieval Augmented Generation Assessment (RAGAs) frame-              artificially combined documents, differing from the documents
                                        work. RAGAs based faithfulness shows limited reliability in this      used in this work. Their findings may not generalize to
                                        setup. Performance on fixed versus document specific questions        settings where documents are significantly larger and follow
                                        varied substantially, likely related to the formatting of documents   an internal structure. We also use smaller sentence encoder
                                        and preprocessing. Under the tested configuration, cluster-based      under hardware constraints, further limiting comparison. Late
                                        chunking did not outperform simpler strategies.
                                                                                                              Chunking makes use of a long-context model to embed a
                                           Index Terms—Chunking, Large language model, Retrieval-
                                        Augmented Generation, Information retrieval                           full document, then applies chunking and mean pooling to
                                                                                                              produce chunk vectors with better surrounding context than
                                                                                                              pipelines embedding after chunking [3]. Within the group’s
                                                               I. I NTRODUCTION
                                                                                                              prior work, Reisinger et al. propose document-level knowledge
                                           Large Language Models (LLMs) demonstrated impressive               graphs from the hierarchical structure of chunk embeddings to
                                        generative abilities, yet their responses are limited by the          detect document versions and plagiarism, mitigating input- and
                                        information encoded in their parameters, can suffer from hal-         context-conflicting hallucinations without a generative judge
                                        lucinations, and do not show their inner workings. Retrieval-         as done in this work [4].
                                        Augmented Generation (RAG) systems address these is-
                                        sues [1]. Long documents cannot be processed as a whole                                    III. M ETHODOLOGY
                                        because of the embedding models and LLMs context window,
                                        therefore, those documents need to be split into smaller              A. Chunking Strategies
                                        chunks. These chunks are extracted from external documents,              Chunking splits data into segments an LLM can process
                                        which can be done with different strategies. Generated chunks         within its context window, and can be categorized in three
                                        are stored in a vector database before being retrieved with a         main approaches: fixed-sized, format based, semantic chunk-
                                        user query. The LLM uses the query and chunks to generate an          ing [4].
                                        answer. The quality of the RAG-generated answer is coupled               Fixed-Sized Chunking: Fig. 1 a) depicts fixed-size chunk-
                                        with the retrieval quality, the source data and the chunking          ing, which splits the corpus into uniform-length segments.
                                        strategy. Conventional strategies are fixed-sized chunking or         Fixed boundaries ignore semantic structure, so an overlapping
                                        format based recursive chunking. Semantic chunking gained             sliding window is used in practice to reduce fragmentation
                                        prominence due to its potential to improve retrieval outcomes         across chunks [2]. The chunk sizes was 150 words with an
                                        based on sentence similarity. However, semantic strategies like       overlap of 15.
                                        cluster based chunking are computationally more demanding                Recursive Chunking: Fig. 1 b) displays a format based strat-
                                        compared to traditional methods [2]. Core contributions of this       egy that splits the corpus into larger segments, progressively
                                        paper are as follows:                                                 subdividing those segments into smaller segments based on
                                          • We establish a measure combining faithfulness and an-             predefined criteria, such as word limit or structural delimiters,
                                            swer relevancy called Answer Quality Score (AQS).                 combining the computational advantages of fixed-size chunk-
                                          • We show issues regarding the evaluation using RAGAs               ing with format-aware flexibility. Common delimiters include
                                            on mid-range hardware.                                            sentence boundaries, or explicit markers such as newlines,
                                          • We show how different chunking strategies perform                 paragraphs, or punctuation marks [4]. The selected chunk-size
                                            within this system using the RAGAs.                               was 150 words.
                                                                                             Source document
                                                           A            B           C                      D               E           F          G




                                    a) Fixed-size                                              b) Recursive                                                   c) Cluster-based

                          Split document into fixed segments                                   1. Split on \n\n                                           1. Embed all segments

                                                                                                        too large
                    Final chunks                                                                                                                                                      G
                                                                               A     B              C          D       E       F G                        B
                                                                                                                                              A                                  D
                                                                                                                                                                       F                   E
                      A       B        B     C        C        D                                                                               Topic X
                                                                                                                                                                   C                 Topic Z
                                                                                              2. Recurse on \n                                                     Topic Y
                      D       E        E     F         F       G
                                                                                         too large
                                                                               C         D      E
                          G                                                                                                                   2. Merge segments by cosine similarity


                                                                                                                                           Final chunks
                                                                                              3. Recurse on . ! ?
                                                                                                                                                      A        B                      C        F
                                                                               D         E

                                                                                                                                                                D            E        G
                                                                             Final chunks

                                                                              A     B           C                  D       E     F G




                                                                             Fig. 1. Used chunking methods.



  Cluster-Based Chunking: Cluster-based chunking is a                                                              Context F1
method where we combine semantically similar sentences to                                                             Context F1 is the harmonic mean between context recall and
more coherent chunks (Fig. 1 c)). We follow [2] but use all-                                                       context precision [7]. The RAGAs variants are used because
MiniLM-L6-v2 instead of the larger encoders tested in [2],                                                         they assess semantic relevance without requiring manually
under hardware constraints. We derive chunk size from target                                                       annotated ground-truth chunks [6].
sentences and slack rather than a fixed cluster count, and apply
                                                                                                                   Answer Quality Score
regex sentence splitting [5]. The configuration is shown in
Table I.                                                                                                              We combine the scores faithfulness F and answer relevancy
                                                                                                                   AR generated into one score named Answer Quality Score
                                 TABLE I                                                                           (AQS). Faithfulness measures the fraction of claims in the
                      C LUSTERING HYPERPARAMETERS .                                                                generated answer that are supported by the retrieved context.
     Parameter            Description                                            Value                             RAGAs extracts and verifies them with an LLM. Answer
     λ                    positional/semantic weight                              0.25                             relevancy is the mean cosine similarity between the original
     τ                    distance threshold                                       0.5                             question and a set of artificial questions generated by the LLM
     target sents         sentences per chunk                                        3
     slack                max chunk size factor                                    1.2                             based on the response [6].
     method               clustering algorithm                          single-linkage                             The AQS-score is defined as the harmonic mean between F
     model                sentence encoder                         all-MiniLM-L6-v2                                and AR to penalize cases where either F or AR is low:
                                                                                                                                               2 · F · AR
                                                                                                                                            AQS =         .
B. RAGAs                                                                                                                                        F + AR
   For the experiment we use the Python framework RA-                                                                This measure penalizes confident but unsupported answers
GAs [6]. It makes use of an LLM to evaluate outputs based                                                          with a high answer relevancy but low faithfulness.
on prompt given by RAGAs, reducing the need for human                                                              D. Dataset and QA set
evaluation. The evaluation pipeline is depicted in Fig. 3, using                                                      The dataset consists of thirteen theses, with a total of ten
the custom-made benchmark referred to in Section III-D.                                                            associated queries. Five queries ask general questions about
Under VRAM constraints (16GiB), we selected llama3.2:3b                                                            the author, title, and supervisors, while the other five ask
as the generator, deepseek-r1:8b as the evaluator LLM, and                                                         thesis-specific questions. The theses mostly follow a faculty-
all-MiniLM-L6-v2 as the embedder.                                                                                  standardized format. The word-count ranges from 10,232 to
C. Measures                                                                                                        26,960 with a median of approximately 16,000. No systematic
                                                                                                                   relationship between document length and retrieval or answer
TF-IDF bigram cosine similarity                                                                                    performance was observed. TF-IDF cosine similarity (as pre-
   We use TF-IDF cosine similarity with bigrams all theses [7].                                                    sented in Fig. 2) remains low to moderate across the corpus,
Only bigrams that appear in at least two documents are taken                                                       indicating shared domain without substantial content overlap.
into account. The bigrams left are more domain-specific within                                                     Outliers are document 004, where all comparative values are
the corpus. Stop-words are removed before calculating the n-                                                       low, and documents 001 and 005, which show the highest
grams.                                                                                                             bigram similarity within the corpus.
                                                                                                                                   1.0        1.2 Research Objectives . . . . . . . . . .
                                                      1.00




013 012 011 010 009 008 007 006 005 004 003 002 001
                                                                                                                                              . . . . . . . . . . . . . . . . . . . . . .
                                                                                                                                              . 1 1.3 Research Questions . . . . . . . . .
                                                      0.14 1.00                                                                               . . . . . . . . . . . . . . . . . . . . . .
                                                                                                                                              . . 1 1.4 Structure of the Thesis . . . . .
                                                      0.07 0.04 1.00                                                               0.8        . . . . . . . . . . . . . . . . . . . . . .
                                                      0.01 0.04 0.01 1.00                                                                     . . . . 2 2 Background 3 2.1 Cybersecurity
                                                                                                                                              Landscape . . . . . . . . . . . . . . . . .
                                                      0.43 0.13 0.09 0.02 1.00                                                                . . . . . . . . . . . . . 3
                                                                                                                                   0.6
                                                      0.04 0.07 0.11 0.02 0.09 1.00                                                                   Fig. 4. Example: Fixed question retrieval snippet
                                                      0.14 0.06 0.22 0.01 0.15 0.08 1.00

                                                      0.03 0.11 0.05 0.03 0.08 0.31 0.05 1.00                                            Context F1 Results
                                                                                                                                   0.4
                                                      0.22 0.24 0.11 0.04 0.15 0.05 0.13 0.04 1.00                                          For fixed questions, context f1 medians are 0 across all
                                                      0.06 0.10 0.09 0.08 0.10 0.11 0.19 0.10 0.09 1.00                                  chunkers. These first five questions target general information
                                                                                                                                   0.2
                                                                                                                                         in the preliminaries. Even after cleaning, preliminary artifacts
                                                      0.08 0.14 0.33 0.01 0.10 0.05 0.06 0.05 0.07 0.07 1.00
                                                                                                                                         and dot leaders survive, polluting both indexing and retrieval.
                                                      0.04 0.04 0.23 0.01 0.09 0.08 0.07 0.04 0.03 0.05 0.04 1.00                        For free questions, context f1 medians reach approximately
                                                      0.10 0.04 0.04 0.01 0.15 0.16 0.06 0.17 0.05 0.05 0.05 0.09 1.00                   0.5 for recursive chunking and 0.3 for fixed-sized chunking
                                                                                                                                   0.0   outperforming the fixed questions. Cluster-based chunking still
                              00                      1   00 2    3
                                                                 00     4
                                                                       00   00   5   6
                                                                                     00    7
                                                                                          00    8
                                                                                               00     9
                                                                                                     00     0
                                                                                                           01     1
                                                                                                                 01    01 2   3
                                                                                                                              01
                                                                                                                                         performs poorly, though with a wider IQR (interquartile range)
                                                                                                                                         not as close to zero as for the fixed questions. An example can
                                                               Fig. 2. TF-IDF cosine similarity with bigrams as terms.
                                                                                                                                         be found in Fig. 4.
                                                                                                                                         AQS Results
                                                                                          IV. R ESULTS
                                                                                                                                            AQS for fixed questions in Fig. 6 stays low across all
   We ran one evaluation using the configuration in Fig 3                                                                                chunkers. It is higher than the corresponding context f1 but still
producing 390 measurements. Faithfulness calculation failed                                                                              low, with medians near zero and outliers reaching 1.00. Free
in 44% of cases, compared to 2-3% for the other metrics.                                                                                 questions outperform fixed across all chunkers. Fixed-sized
The evaluator either timed out or returned invalid values.                                                                               and recursive chunking both reach a median near 0.65, with
These empty values are spread relatively evenly across all                                                                               recursive showing the tightest IQR, indicating more consistent
chunkers, with rates of 47% for recursive chunking, 42% for                                                                              generation quality. Cluster-based chunking shows the lowest
cluster-based chunking, and for 44% fixed-sized chunking.                                                                                median of 0.40.
We proceed with interpreting the results but with caution.                                                                                  Retrieval and generation are decoupled in fixed questions
All measures are computed on valid samples, resulting in a                                                                               where retrieval scores are near zero, while generation scores
retained sample of around 97% for context F1 and around                                                                                  remain moderate (as seen in Fig. 5, 6), suggesting that the
55% for AQS.                                                                                                                             judge finds some of the answers faithful and relevant, despite
                                                                                                                                         the retrieved context being largely irrelevant. This could be the
                                                                        Input                       Pipeline (per thesis)                case because the generator may answer using its parametric
                                                                                                      Initialize models &                knowledge of generic thesis structure. The RAGAs answer
                                                                                                          embeddings
                                                                                                                                         relevancy rewards question-answer independent of retrieved
                                                                                               For each thesis                           context, therefore resulting in high scores. Also, narrowing
                                                                        Thesis                    Load & chunk document                  reference contexts for fixed questions structurally punishes
                                                                      documents
                                                                                                                                         recall.
                                                                                                        Index chunks
                                                                                                                                         Discussion
                                                                                               For each QA pair                            This intends to reflect the capabilities of small-scale self-
                                                                                                       Retrieve context
                                                                        QA set                                                           hosted RAG systems. Using only academic theses, while repre-
                                                                                                      Generate answer                    sentative of long structured documents, yields poor benchmark
                                                                                                                                         scores.
                                                                                                       Collect example
                                                                                                                                                       V. C ONCLUSION & F UTURE W ORK
                                                                                                    Run RAGAS evaluation                    This paper presented the performance of three chunking
                                                                      VectorDB                                                           strategies on a corpus of academic theses using the RAGAs
                                                                                                       Save & Cleanup                    evaluation framework and mid-range hardware to limitations
                                                                                                                                         of a less cost-intensive environment, and thus relied on small
                                                                                                                                         embedding, generation, and evaluation models. The quality of
Fig. 3. Pipeline concerning the evaluation of chunking methods using RAGAS                                                               retrieved chunks of fixed questions as measured by RAGAs
                                                     Fixed questions                                             Free questions
                          1.00
                          0.75

             Context F1
                          0.50
                          0.25
                          0.00
                                 Recursive             Cluster-based       Fixed-sized           Recursive        Cluster-based       Fixed-sized
                                   n=64                    n=64               n=64                 n=64               n=63               n=65


                                             Fig. 5. Boxplots displaying context F1 scores for the evaluated chunking strategies.

                                                     Fixed questions                                             Free questions
                          1.00
                          0.75
             AQS          0.50
                          0.25
                          0.00
                                 Recursive             Cluster-based       Fixed-sized           Recursive        Cluster-based       Fixed-sized
                                   n=34                    n=34               n=37                 n=31               n=40               n=32


                                               Fig. 6. Boxplots displaying AQS scores for the evaluated chunking strategies.



was limited, as seen in Fig. 5, while being moderate for                                 [3] M. Günther, I. Mohr, D. J. Williams, B. Wang, and H. Xiao,
the free questions. The general answer quality was in parts                                  “Late Chunking: Contextual Chunk Embeddings Using Long-Context
                                                                                             Embedding Models,” Jul. 2025, arXiv:2409.04701 [cs]. [Online].
good, as seen in Fig. 6, the results have to be interpreted                                  Available: http://arxiv.org/abs/2409.04701
with caution considering the loss of faithfulness. This loss                             [4] J. Reisinger, A. Fischer, and A. Igl, “Semantic Document
might be due to model capacity, the highly specialized nature                                Graphs for Knowledge Retrieval,” in 2025 2nd International
                                                                                             Generative AI and Computational Language Modelling Conference
of the benchmark documents. Across all configurations in                                     (GACLM), Aug. 2025, pp. 294–298. [Online]. Available:
this setup, cluster-based semantic chunking did not yield any                                https://ieeexplore.ieee.org/document/11231968
consistent improvement with the implemented configuration                                [5] “sentence-transformers/all-MiniLM-L6-v2 · Hugging Face,” Jan. 2024.
                                                                                             [Online]. Available: https://huggingface.co/sentence-transformers/all-
and adds computing complexity. Simpler chunking strategies                                   MiniLM-L6-v2
were overall more reliable though still did not yield reliable                           [6] S. Es, J. James, L. Espinosa Anke, and S. Schockaert, “RAGAs:
outputs, with the best choice depending on the document                                      Automated Evaluation of Retrieval Augmented Generation,” in
                                                                                             Proceedings of the 18th Conference of the European Chapter of
provided.                                                                                    the Association for Computational Linguistics: System Demonstrations,
Future work could involve evaluating different clustering al-                                N. Aletras and O. De Clercq, Eds. St. Julians, Malta: Association for
gorithms for cluster-based semantic chunking on the academic                                 Computational Linguistics, Mar. 2024, pp. 150–158. [Online]. Available:
                                                                                             https://aclanthology.org/2024.eacl-demo.16/
dataset and the use of bigger embedding models. Instead of                               [7] C. D. Manning, P. Raghavan, and H. Schütze, “Introduction to
the RAGAs context recall proxy, we will update the QA-set                                    Information Retrieval,” Jul. 2008, iSBN: 9780511809071. [Online]. Avail-
to be used with ID-based context recall. Given the divergence                                able: https://www.cambridge.org/highereducation/books/introduction-to-
                                                                                             information-retrieval/669D108D20F556C5C30957D63B5AB65C
between F1 and AQS on fixed questions, a follow-up study
should validate RAGAs measures against human-annotated
chunk relevance to determine whether the gap reflects genuine
retrieval issues or metric artifacts.
                    ACKNOWLEDGEMENT
  The first author used Claude (Opus 4.7) for a final grammar
pass. No text, figures, analysis, results, or conclusions were
generated by the tool. All technical content is the authors’
own.
                                  R EFERENCES
[1] Y. Gao, Y. Xiong, X. Gao, K. Jia, J. Pan, Y. Bi, Y. Dai, J. Sun,
    M. Wang, and H. Wang, “Retrieval-Augmented Generation for Large
    Language Models: A Survey,” Mar. 2024, arXiv:2312.10997 [cs].
    [Online]. Available: http://arxiv.org/abs/2312.10997
[2] R. Qu, R. Tu, and F. S. Bao, “Is Semantic Chunking Worth
    the Computational Cost?” in Findings of the Association for
    Computational Linguistics: NAACL 2025, L. Chiruzzo, A. Ritter,
    and L. Wang, Eds. Albuquerque, New Mexico: Association for
    Computational Linguistics, Apr. 2025, pp. 2155–2177. [Online].
    Available: https://aclanthology.org/2025.findings-naacl.114/

