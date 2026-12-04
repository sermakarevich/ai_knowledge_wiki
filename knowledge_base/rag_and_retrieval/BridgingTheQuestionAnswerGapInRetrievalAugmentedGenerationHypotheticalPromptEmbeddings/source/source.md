> PDF location: https://arxiv.org/abs/2607.29402 (source.pdf not copied: 3.0 MB > 2 MB limit; see Source field below)
# Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings
Source: https://arxiv.org/abs/2607.29402
Kind: pdf
Fetched: 2026-10-17T08:09:52.639847+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/rag_and_retrieval/research/2026-10-17
Topic: rag_and_retrieval

                             Vake et al.: Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings



                                         1




arXiv:2607.29402v1 [cs.IR] 31 Jul 2026




                               1 This project received funding from the European Union’s Horizon 2020
                             grant #101135012.

                             VOLUME 4, 2016                                                                                                    1
Date of publication xxxx 00, 0000, date of current version xxxx 00, 0000.
Digital Object Identifier 10.1109/ACCESS.2017.DOI




Bridging the Question-Answer Gap in
Retrieval-Augmented Generation:
Hypothetical Prompt Embeddings
DOMEN VAKE1,2 , JERNEJ VIČIČ1,3 , and ALEKSANDAR TOŠIĆ.1,2 ,
1
    University of Primorska, Faculty of Mathematics, Natural Sciences and Information Technologies
2
    InnoRenew CoE
3
    Research Centre of the Slovenian Academy of Sciences and Arts, The Fran Ramovš Institute
Corresponding author: Domen Vake (e-mail: domen.vake@famnit.upr.si).




      ABSTRACT Retrieval-Augmented Generation (RAG) systems synergize retrieval mechanisms with gener-
      ative language models to enhance the accuracy and relevance of responses. However, bridging the style gap
      between user queries and relevant information in document text remains a persistent challenge in retrieval-
      augmented systems, often addressed by runtime solutions (e.g., Hypothetical Document Embeddings
      (HyDE)) that attempt to improve alignment but introduce extra computational overhead at query time. To
      address these challenges, we propose Hypothetical Prompt Embeddings (HyPE), a framework that shifts
      the generation of hypothetical content from query time to the indexing phase. By precomputing multiple
      hypothetical prompts for each data chunk and embedding the chunk in place of the prompt, HyPE transforms
      retrieval into a question-question matching task, bypassing the need for runtime synthetic answer generation.
      This approach does not introduce latency but also strengthens the alignment between queries and relevant
      context. Our experimental results on six common datasets show that HyPE can improve retrieval context
      precision by up to 42 percentage points and claim recall by up to 45 percentage points, compared to standard
      approaches, while remaining compatible with re-ranking, multi-vector retrieval, query decomposition, and
      other RAG advancements.

      INDEX TERMS Dense Retrieval, Embeddings, Hypothetical Prompt Embeddings, Large Language
      Models, Retrieval-Augmented Generation


I. INTRODUCTION                                                                                      encoders or boosted similarity scoring [3]. Advanced frame-
      etrieval-augmented generation (RAG) systems have                                               works such as GraphRAG exploit graph structures to capture
R     emerged as a powerful paradigm in natural language
processing, combining the strengths of retrieval-based ap-
                                                                                                     cross-document relationships for more nuanced multi-hop
                                                                                                     or contextual queries [4]. Meanwhile, domain adaptation
proaches with the generative capabilities of large language                                          techniques focus on tailoring retrieval to specialized topics,
models (LLMs) [1]. By leveraging external knowledge                                                  ensuring that queries can be matched effectively, even in
sources, RAG systems enhance the factual accuracy and                                                areas where language models might otherwise lack expertise.
relevance of generated responses, addressing the limitations                                            Despite these efforts, a persistent hurdle in RAG remains
of standalone generative models, such as outdated knowledge                                          the mismatch between user queries, which typically adopt
or limited access to restricted information. Despite their                                           an interrogative style, and corpus content, which is usually
success, existing RAG implementations often struggle with                                            expository or declarative in nature. This style difference
aligning retrieval and generation in a way that efficiently                                          hampers the alignment of query embeddings with document
bridges the gap between user queries and relevant document                                           embeddings, occasionally allowing key information to go un-
content.                                                                                             retrieved. A notable solution to this problem is Hypothetical
   To optimize retrieval performance, researchers have ex-                                           Document Embeddings (HyDE) [5], which prompts an LLM
plored a variety of strategies, ranging from efficient chunk-                                        at query time to generate a synthetic answer, then uses that
ing (splitting texts into coherent subunits) [1], [2] to re-                                         short text as the query for retrieval.
ranking methods that refine initial retrieval results via cross-                                        In this paper, we introduce Hypothetical Prompt Embed-

2                                                                                                                                                      VOLUME 4, 2016
Vake et al.: Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings



dings (HyPE), a new approach that tackles query–document                            One direction of research attempts to alleviate this mis-
style mismatch without adding overhead to every user re-                        match by expanding documents with likely queries. For in-
quest. Rather than generating synthetic answers at inference,                   stance, Doc2Query [10] uses a sequence-to-sequence model
HyPE precomputes multiple hypothetical questions for each                       (often T5) to generate synthetic questions for each document,
corpus chunk at indexing time. These question-like prompts                      appending them to the text so that a bag-of-words ranker
are embedded and stored, so that query matching effectively                     like BM25 [11] can match real user queries more easily.
becomes a question–question retrieval problem. By shifting                      While Doc2Query often boosts first-stage recall, subsequent
hypothetical generation offline, HyPE avoids additional run-                    studies noted that the generation process can hallucinate
time LLM calls.                                                                 irrelevant expansions, leading to index bloat. Among them,
   To evaluate HyPE’s effectiveness, we compare it against                      Doc2Query– (Minus-Minus) [12] addresses this by filtering
a naive RAG implementation and HyDE across multiple                             out low-quality expansions, improving accuracy and reduc-
datasets and evaluation metrics, including precision, recall,                   ing index size for BM25-based retrieval. However, these
and faithfulness. Our results demonstrate that HyPE offers                      methods predominantly operate in a lexical retrieval space
substantial improvements in retrieval efficiency, reducing the                  rather than dense embeddings, and they store expansions as
computational burden while achieving comparable or better                       text appended to each document and, as such, act more like
retrieval accuracy and contextual relevance.                                    an enrichment of the chunks.
   The contributions of this paper are as follows:                                  Another related direction focuses on generating synthetic
                                                                                training data to train or fine-tune dense retrievers in new
   • We introduce the concept of precomputed hypothetical
                                                                                domains. Ma et al. [13] propose using a question-generation
     prompt embeddings to optimize retrieval efficiency in
                                                                                model, trained on general-purpose Question-Answer(QA)
     RAG systems.
                                                                                pairs, to generate “pseudo-queries” for domain-specific pas-
   • We provide a comprehensive performance comparison
                                                                                sages. A dual-encoder retrieval model is then trained on these
     between a Naive RAG implementation, HyDE, and
                                                                                synthetic (question, passage) pairs—effectively learning do-
     HyPE.
                                                                                main adaptation in a zero-shot setting. While powerful for
   • We present experimental results showcasing the trade-
                                                                                building domain-specialized retrievers, the method requires
     offs in retrieval quality and the effect of retrieval ap-
                                                                                re-training or fine-tuning a dense model on large-scale syn-
     proach on generation across various datasets.
                                                                                thetic data. By contrast, our approach bypasses model re-
   By shifting the hypothetical generation process from run-                    training at retrieval time and, instead, alters how we store the
time to indexing, HyPE represents a scalable and efficient                      passages (i.e., their hypothetical question embeddings).
alternative for RAG systems, offering practical benefits for                        More recently, HyDE [5] addresses query–document mis-
real-world applications requiring fast and reliable retrieval-                  match by generating a hypothetical answer or short passage at
augmented text generation. The rest of the paper is structured                  query time. Instead of embedding the user’s question directly,
as follows: Section II presents the related works and surveys,                  HyDE prompts an LLM to produce an approximate response,
Section III presents the used methodology. Follows the pre-                     then embeds that synthetic text. This is used to retrieve rel-
sentation of the experiment setting with the presentation of                    evant real documents from a vector index. While HyDE can
the datasets and the evaluation metrics. Section V presents                     improve retrieval accuracy for zero-shot question answering,
the results with thorough analysis, Section VI presents the                     it incurs an extra inference cost per user query. Additionally,
finals conclusions.                                                             the method may struggle, where the prompt queries for niche
                                                                                domain knowledge, where the model may not have sufficient
II. RELATED WORKS                                                               knowledge to produce a representative sample. Building on
Lewis et al. [1] introduced the original RAG framework,                         this line of work, Eibich et al. [14] conducted an empiri-
combining dense retrieval with generation to mitigate hal-                      cal study comparing RAG retrieval enhancements, includ-
lucination and provide grounding via external documents.                        ing HyDE, reranking, multi-query expansion, and maximal
While effective, early RAG pipelines [1], [6] often suffer                      marginal relevance (MMR). Their findings highlight HyDE’s
from limitations in retrieval precision by simply embedding                     strong performance in both recall and faithfulness metrics,
the user queries and retrieving text chunks via approximate                     while also noting its trade-offs in runtime efficiency.
nearest neighbour (ANN) search over a vector index. How-                            Several surveys have recently addressed retrieval-
ever, a persistent challenge remains: user queries are often                    augmented systems. Gupta et al. [15] and Cheng et al. [16]
phrased in question form, whereas documents or chunks are                       offer extensive taxonomies of retrieval mechanisms, iden-
stored in an expository or statement-oriented style, creating a                 tifying open challenges in domain adaptation, embedding
semantic or “lexical–conceptual” gap [7], [8]. This mismatch                    alignment, and inference efficiency. Notably, both surveys
can degrade the retrieval’s accuracy and ultimately weaken                      identify the need for methods that preserve retrieval quality
the generative model’s faithfulness.                                            while reducing reliance on runtime LLM calls.
   Cross-encoder reranking and multi-vector representa-                             In this context, our proposed Hypothetical Prompt Embed-
tions [9] enhance retrieval quality post hoc, but introduce                     dings (HyPE) introduces a novel retrieval strategy that pre-
additional inference-time latency.                                              computes hypothetical question-style prompts at indexing
VOLUME 4, 2016                                                                                                                                3
                                                   Vake et al.: Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings




                                                                 How does Retrieval-Augmented Generation (RAG)
                                                                    enhance generative artiﬁcial intelligence
                                                                            [0.33, -0.69, 0.89, ..., 0.22, 0.66]
                                                                                     models?
                                                                          [0.33, -0.69, 0.89, ..., 0.22, 0.66]
                                                                        [0.33, -0.69, 0.89, ..., 0.22, 0.66]                                             ...
                                                                                                                                                                         ...


                                                                                                                                             ...                 ...
                                                                How does Retrieval-Augmented Generation (RAG)                                                                  ...
      Retrieval-Augmented Generation (RAG) is                   modify interactions with a large language model
          a technique that grants generative                                [0.31, -0.74, 0.91, ..., 0.20, 0.63]
                                                                                      (LLM)?
              artiﬁcial intelligence models                               [0.31, -0.74, 0.91, ..., 0.20, 0.63]
          information retrieval capabilities. It                        [0.31, -0.74, 0.91, ..., 0.20, 0.63]                                                       ...
           modiﬁes interactions with a large                                                                                                       ...
      language model (LLM) so that the model
       responds to user queries with reference                                                                                                                                       ...
        to a speciﬁed set of documents, using                                                                                                              ...
                                                                What are some use cases of Retrieval-Augmented
       this information to augment information                                  Generation
                                                                            [0.35,          (RAG)?
                                                                                   -0.76, 0.89,   ..., 0.22, 0.60]
        drawn from its own vast, static training                          [0.35, -0.76, 0.89, ..., 0.22, 0.60]                              ...
         data. This allows LLMs to use domain-                          [0.35, -0.76, 0.89, ..., 0.22, 0.60]                                                       ...
      speciﬁc and/or updated information. Use                                                                                   ...
        cases include providing chatbot access
                                                                                                                                            ...
          to internal company data or giving
            factual information only from an                    How can Retrieval-Augmented Generation (RAG) be
                  authoritative source.                             used to provide chatbot access to internal                                                    ...
                                                                             [0.38, -0.71,
                                                                                  company  0.91,
                                                                                             data?..., 0.24, 0.62]
                                                                           [0.38, -0.71, 0.91, ..., 0.24, 0.62]                       ...
                                                                        [0.38, -0.71, 0.91, ..., 0.24, 0.62]




                                                                 How does Retrieval-Augmented Generation (RAG)
                                                                 ensure that a model provides factual information
                                                                        only [0.39,
                                                                             from an-0.76, 0.88, ..., 0.20,
                                                                                      authoritative         0.59]
                                                                                                      source?
                                                                           [0.39, -0.76, 0.88, ..., 0.20, 0.59]
                                                                         [0.39, -0.76, 0.88, ..., 0.20, 0.59]




FIGURE 1: Illustration of the Hypothetical Prompt Embeddings (HyPE) framework, showcasing the process of precomputing
hypothetical questions during indexing to optimize retrieval efficiency in Retrieval-Augmented Generation (RAG) systems.


time. This shifts the burden of LLM generation to the offline                                        Algorithm 1 HyPE Indexing Phase (offline)
phase.                                                                                               Require: Corpus D = {d1 , . . . , dM }; chunker C; generator
                                                                                                         LLM G; encoder f ; prompts-per-chunk k
III. METHODOLOGY                                                                                     Ensure: Vector index E mapping embeddings to chunks
HyPE addresses the challenge of aligning user queries and                                             1: E ← ∅
relevant content by pre-computing hypothetical prompts at                                             2: for all document d ∈ D do
the indexing stage, contrasting with HyDE’s runtime genera-                                           3:     C ← C(d)                ▷ split d into coherent chunks
tion of synthetic answers. This shift avoids additional infer-                                        4:     for all chunk c ∈ C do
ence overhead per query and improves retrieval precision by
                                                                                                                                                          
                                                                                                      5:         Q ← G G ENERATE Q UESTIONS(c), k
ensuring that both user queries and stored embeddings share                                           6:         for all question q ∈ Q do
a question-like form.                                                                                 7:             v ← f (q)                   ▷ embed question
   The method begins by splitting the corpus D into coherent                                          8:             E ← E ∪ (v, c)
chunks                                                                                                9:         end for
C1 , C2 , . . . , Cn , where each chunk provides a self-contained                                    10:     end for
unit of information. For each chunk Ci , an LLM G generates                                          11: end for
multiple hypothetical prompts Qi = qi1 , qi2 , . . . , qik , simu-                                   12: return E
lating possible user queries that the chunk might answer. This
offline step does not introduce any additional computational
cost at query time, as no new prompts need to be generated
for each user request.                                                                               When a user query q arrives, it is embedded into q = f (q).
   Each hypothetical prompt qij is then mapped to an embed-                                          The system then locates the nearest vij vectors within E, and
ding                                                                                                 retrieves the associated chunks for final answer generation by
vij = f (qij ) ∈ Rd using a pre-trained dense retrieval model                                        an LLM. Although the pipeline remains structurally similar
f . Rather than storing these prompt embeddings separately,                                          to a Naive RAG, the key difference is that HyPE matches
we associate each vij with the original chunk Ci , thus build-                                       questions against questions, rather than questions against
ing an index of vector–chunk pairs:                                                                  chunk text.
                                                                                                        At present HyPE treats every generated question in the set
                                                                                                     Qi = {qi1 , . . . , qik } with equal importance: each prompt is
            E = {(v11 , C1 ), (v12 , C1 ), . . . , (vnk , Cn )}
                                                                                                     embedded once and contributes a single vector to the index.
   Each chunk is effectively represented multiple times, once                                        We do not yet attempt to decide which hypothetical questions
for each hypothetical prompt. This extends the coverage of                                           are “better” or discard those that are less representative.
how queries may be phrased and matched.                                                              Determining prompt quality is an open issue—and likely to
   The retrieval process at runtime follows a standard approx-                                       be domain-dependent. In settings where domain knowledge
imate nearest-neighbor (ANN) search in the vector space.                                             is available (e.g. biomedical literature or legal texts) con-
4                                                                                                                                                                                          VOLUME 4, 2016
Vake et al.: Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings



ditioning the LLM on that knowledge could produce more                          ison and isolates the effect of moving hypothetical content
accurate or stylistically appropriate questions, which in turn                  creation from the query stage (HyDE) to the indexing stage
should strengthen retrieval. Investigating prompt scoring and                   (HyPE).
domain-specific generation therefore remains future work.
                                                                                   Retriever Pipeline   Augmentation stage      Context Space
Algorithm 2 HyPE Retrieval Phase (online)                                          Naive RAG            /                       prompt-to-document
                                                                                   HyDE                 Inference               document-to-document
Require: User query q; encoder f ; index E; top-k                                  HyPE                 Indexing                prompt-to-prompt
Ensure: Relevant chunk set R                                                          TABLE 1: Key differences of compared pipelines.
 1: vq ← f (q)
 2: R ← ANN_S EARCH(E, vq , k)          ▷ k nearest vectors
                                                                                   For evaluating the RAG pipelines, we used the
    return R
                                                                                RAGChecker framework [19], a comprehensive evaluation
                                                                                toolkit developed by Amazon Science for assessing both
   This question–question alignment increases the probabil-
                                                                                retrieval and generation performance in RAG systems. It
ity of finding the correct chunks for two main reasons. First,
                                                                                provides structured metrics to analyse retrieval effectiveness
many embedding models exhibit style-based clustering [17].
                                                                                through context precision, which measures how many re-
Texts of similar form (e.g., interrogative sentences) often lie
                                                                                trieved passages are relevant, and claim recall, which assesses
closer in the vector space. As a result, a user’s real-world
                                                                                whether all necessary information is retrieved.
query naturally aligns more closely with the hypothetical
                                                                                   For generation, RAGChecker evaluates faithfulness, en-
prompts that share its interrogative style. Second, generating
                                                                                suring the generated text remains grounded in the retrieved
multiple hypothetical queries per chunk broadens the “se-
                                                                                passages, along with the hallucination rate, which identifies
mantic reach,” covering a wider range of possible question
                                                                                unsupported claims, and context utilization, which measures
formulations. Even if a user query is phrased in a slightly
                                                                                how effectively retrieved passages contribute to responses.
different way, there is a higher chance that at least one of the
                                                                                Additionally, it assesses robustness through noise sensitivity,
chunk’s hypothetical questions closely corresponds to it.
                                                                                testing the system’s response to query variations, and self-
   Another advantage of HyPE lies in how it addresses the
                                                                                knowledge, which quantifies the model’s ability to recognize
inherent chunking tradeoff in retrieval systems. If chunks
                                                                                when it lacks sufficient information. Additionally, it com-
are too large, their embeddings become less precise because
                                                                                putes precision, recall, and F1 scores, providing an overall
they encode a mix of multiple concepts, making vector-based
                                                                                measure of retrieval and response accuracy [20].
similarity less reliable [18]. Conversely, reducing chunk size
improves embedding specificity but risks losing crucial sur-
                                                                                A. DATASETS
rounding context. HyPE mitigates this issue by ensuring that
each stored vector represents a specific piece of information                   We evaluated our approach on six datasets, chosen to test dis-
within a chunk, while retrieval still returns the entire chunk                  tinct aspects of RAG systems. MS MARCO [21], a large-scale
with its broader context. This allows the system to retain                      question-answering benchmark, and Ragas-WikiQA2 evalu-
the benefits of detailed, fine-grained embeddings without                       ate general-purpose retrieval in real-world scenarios. RAG-
sacrificing the context for accurate retrieval.                                 dataset-120003 and MultiHopRAG [22] emphasize multi-
   HyPE invokes the language model once per chunk,                              hop reasoning, requiring systems to synthesize information
prompting it to return a set of m hypothetical questions in                     across multiple documents. RAGBench [23] tests hybrid tasks
a single call. Consequently, a corpus consisting of n chunks                    demanding both precise retrieval and coherent generation.
requires n LLM calls during indexing, regardless of how                         Finally, Single-Topic RAG dataset4 focuses on narrow do-
many prompts are generated for each chunk. While this                           mains, assessing precision in specialized contexts. A concise
upfront cost can be substantial for very large datasets, it is                  summary of their key statistics is given in Table 2.
paid only once and is strictly proportional to the dataset size.                   All datasets already come pre-segmented into chunks,
After the index is built, HyPE’s online path involves nothing                   except for RAG-dataset-12000 that contains a single context
more than standard vector search, incurring no additional                       block, and MultiHopRAG, which contains multiple larger
LLM calls at query time and keeping serving latency and                         documents. For these two cases, we manually split the source
operating cost flat even as query volume grows.                                 text into segments of maximum 500 tokens, overlapping each
                                                                                segment by 50 tokens to preserve cross-boundary coherence.
IV. EXPERIMENTS                                                                 This approach, while straightforward, may not be optimal
We evaluated three RAG pipelines to assess retrieval and                        as the choice of chunking strategy can significantly impact
generation performance as presented in Table 1. While a                         retrieval effectiveness and quality of generation. Accord-
naïve retriever establishes how much can be achieved without                    ingly, we apply the same chunking procedure across all three
any style-bridging, HyDE is the only published RAG compo-                         2 https://huggingface.co/datasets/explodinggradients/ragas-wikiqa
nent that explicitly targets the same “question-to-statement”                     3 https://huggingface.co/datasets/neural-bridge/rag-dataset-12000
gap as HyPE, albeit at inference time via synthetic-answer                         4 https://www.kaggle.com/datasets/samuelmatsuoharris/
generation. Including HyDE therefore yields a good compar-                      single-topic-rag-evaluation-dataset

VOLUME 4, 2016                                                                                                                                         5
                                               Vake et al.: Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings




FIGURE 2: The image depicts the workflows of three retrieval-augmented generation (RAG) pipelines tested in the experi-
ments: Naive RAG, HyDE, and HyPE. Blue components show parts of the pipeline that are the same across all setups and the
green components show additional steps in the pipelines.



             Analyze the input text and generate essential questions that, when answered, capture
             the main points and core meaning of the text. The questions should be exhaustive and
              understandable without context. When possible, named entities should be referenced
              by their full name. Only answer with questions where each question should be written
                               in its own line (separated by newline) with no preﬁx.


                                              FIGURE 3: Prompt used to generate hypothetical prompts

TABLE 2: Descriptive statistics of the six datasets used in our study. For each dataset we list its thematic focus, the number
of gold question–answer pairs, the total number of text chunks created by our preprocessing, and the average chunk length in
tokens.
                         Corpus                      Domain / Focus           # Q&A pairs      # Chunks      Avg. chunk len. (tokens)
                         MS MARCO                  Web search passages           82326          676193                 82
                         RAGBench                 Mixed downstream tasks         73286          317563                173
                         Ragas-WikiQA              Wikipedia factoid QA           232             460                 688
                         RAG-dataset-12000        General knowledge QA            9600           18321                378
                         MultiHopRAG               Multi-hop reasoning            2556            3101                443
                         Single-Topic RAG         Narrow domain articles           80             1324                467



pipelines for consistency in our experiments, but we note                          testing, published benchmark scores place it in the top tier of
that different pipelines might benefit from tailored chunking                      7-13 B open-source LLMs for instruction following and QA,
strategies. We leave an in-depth exploration of chunk size,                        so it provides competitive generation quality while remaining
overlap, and other segmentation heuristics as a direction for                      fully replicable.
future research.
                                                                                    V. RESULTS WITH ANALYSIS
B. EVALUATION METRICS
                                                                                   In Table 3, we compare the three retrieval methods across six
For all pipelines, we tested retrieval depths k ∈ {1, 3, 5, 10}.
                                                                                   datasets and varying numbers of retrieved chunks (k). Each
At k = 5, we additionally compared cosine similarity and
                                                                                   cell reports context precision (how many of the retrieved
Euclidean distance functions to assess their impact on chunk
                                                                                   chunks directly match the query’s needs) and claim recall
relevance ranking. The embedding model chosen for all
                                                                                   (how many relevant pieces of information are captured).
pipelines was bge-m3 [24] for dense vector representations.
                                                                                   Overall, HyPE improves recall by about 16 percentage points
The generator LLM used was Mistral-NeMo5 .
                                                                                   and precision by about 20 percentage points compared to
   We chose Mistral-NeMo because its openly released
                                                                                   Naive RAG, on average. The difference can be even larger
weights make the model easy for anyone to download and
                                                                                   on specific datasets, such as Single-Topic RAG at k = 1
run, ensuring that every result in this paper can be reproduced
                                                                                   where HyPE surpasses Naive RAG by more than 40 per-
without relying on a commercial API. During the time of
                                                                                   centage points in precision and at k = 10 surpasses by 44.6
    5 https://mistral.ai/news/mistral-nemo/                                        percentage points in recall. Although HyPE performs slightly
6                                                                                                                                              VOLUME 4, 2016
           Vake et al.: Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings



           below Naive RAG on MS MARCO at k = 1, it catches up or                                                  method
                                                                                                                      Naive
                                                                                                                      HyDE
           exceeds Naive RAG at deeper retrieval. For RAGBench and                                            80




                                                                                         Retriever Claim Recall
                                                                                                                      HyPE

           Ragas-WikiQA, HyPE also achieves strong gains, especially
           at lower k values, indicating its ability to retrieve the correct                                  60
           chunks accurately.
                                                                                                              40
                               method




Retriever Context Precision
                                  Naive
                          80      HyDE
                                  HyPE
                                                                                                              20
                          70
                                                                                                                              1           3              5            10
                          60                                                                                                      Number of Documents Retrieved (k)
                          50                                                                      FIGURE 5: Box plot comparison of Retriever Claim Re-
                          40                                                                      call across different numbers of documents retrieved (k) for
                          30                                                                      three methods: Naive, HyDE, and HyPE. The plot illustrates
                          20                                                                      the distribution and variability of precision scores for each
                                          1           3              5            10              method and retrieval depth.
                                              Number of Documents Retrieved (k)
           FIGURE 4: Box plot comparison of Retriever Context Preci-
           sion across different numbers of documents retrieved (k) for                           faithfulness, indicating that its retrieval strategy provides
           three methods: Naive, HyDE, and HyPE. The plot illustrates                             more relevant and coherent supporting text for genera-
           the distribution and variability of precision scores for each                          tion. However, the performance on noise sensitivity metrics
           method and retrieval depth.                                                            presents a more nuanced picture. For ’Noise sensitivity in
                                                                                                  relevant contexts’, HyPE registers a higher score compared
              Figure 4 compares Retriever Context Precision across                                to Naive RAG and HyDE. Within the evaluation frame-
           different numbers of documents retrieved (k) for the Naive,                            work [19], [20], this higher score signifies worse perfor-
           HyDE, and HyPE methods revealing significant improve-                                  mance, suggesting the generator makes more errors when
           ment in precision, using HyPE. As the number of retrieved                              relevant retrieved documents are affected by noise. A poten-
           documents increases from 1 to 10, HyPE consistently demon-                             tial explanation lies in HyPE’s retrieval of multiple copies
           strates higher precision. Its precision is notably superior to                         of the relevant chunks. Although beneficial for faithfulness
           both Naive and HyDE methods. This suggests that HyPE’s                                 through reinforcement, this very redundancy could increase
           approach of precomputing hypothetical questions during the                             the generator’s susceptibility to errors since noise is repeated
           indexing phase effectively aligns retrieved content with user                          along with relevant information. Conversely, HyPE shows
           queries, reducing the semantic mismatch often encountered                              marginally better performance on ’Noise sensitivity in irrel-
           in traditional methods. The narrower interquartile ranges for                          evant contexts’ (achieving a slightly lower score), indicating
           HyPE further indicate its consistency in retrieving relevant                           slightly improved handling of noise associated with irrelevant
           information across varying retrieval depths.                                           documents compared to the baseline methods.
              Additionally, the figure 5 of claim recall complements                                 HyPE also exhibits lower hallucination rates compared
           these findings. Claim recall measures the proportion of rele-                          to Naive RAG and HyDE, reinforcing the idea that better-
           vant information successfully retrieved from the documents.                            aligned retrieval reduces the likelihood of introducing incor-
           The balanced performance in both metrics highlights HyPE’s                             rect or unsupported claims. Although these results are based
           effectiveness in bridging the gap between user queries and                             on a single LLM, the trend is likely to generalize across
           relevant document content.                                                             different models, as improvements in retrieval typically trans-
              The comparison in Figure 6 shows that for all three                                 late to improved generation performance. However, the exact
           methods the choice between Euclidean and Cosine distance                               degree of impact may vary depending on the LLM’s retrieval
           metrics does not significantly impact their effectiveness.                             dependence and sensitivity to context quality. The combina-
              In Figure 7 we report generator metrics: context utilization,                       tion of improved context grounding, reduced hallucinations,
           noise sensitivity, hallucination, self-knowledge, and faithful-                        and stronger response alignment highlights HyPE’s potential
           ness. These scores are properties of the generator language                            for enhancing the reliability of RAG systems.
           model, not of the retriever itself. Because HyPE intervenes                               Figure 8 compares the overall F1 scores for retrievers and
           only in the retrieval stage, we keep the generator LLM                                 generators of the pipelines through the datasets. With the
           fixed and any other foundation model could be dropped in                               exception of the MS MARCO dataset where all three methods
           without changing the retrieval logic. Accordingly, shifts in                           show comparable performance, the F1 scores show, that
           these metrics across pipelines reflect how the quality of the                          HyPE consistently outperforms the other two methods, par-
           retrieved context influences a given LLM’s behaviour, rather                           ticularly in datasets like Single Topic RAG and RAG-dataset-
           than inherent differences between language models.                                     12000, where the complexity and specificity of queries de-
              HyPE consistently achieves higher context utilization and                           mand precise retrieval.
           VOLUME 4, 2016                                                                                                                                                  7
                                      Vake et al.: Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings



                             Dataset@k                 Naive                      HyDE                           HyPE
                                                 Precision Recall           Precision Recall               Precision Recall
                           RAG-12000@1           55.8        34.7           55.1      33.3                 82.6       63.6
                           RAG-12000@3           36.5        44.2           36.6      42.8                 73.0       76.2
                           RAG-12000@5           31.3        49.0           32.0      47.9                 66.9       80.1
                           RAG-12000@10          26.4        56.1           27.4      55.6                 56.1       84.6
                           MS MARCO@1            73.6        56.2           69.8      52.4                 68.7       50.2
                           MS MARCO@3            70.2        74.5           67.2      70.0                 66.9       70.2
                           MS MARCO@5            67.6        80.6           65.5      76.8                 65.6       77.3
                           MS MARCO@10           61.5        85.7           60.7      82.8                 62.5       84.0
                           MultiHop@1            36.2        21.9           35.6      21.9                 43.7       27.2
                           MultiHop@3            32.7        35.3           31.9      34.4                 42.2       43.2
                           MultiHop@5            30.3        39.9           30.3      39.8                 40.1       50.6
                           MultiHop@10           25.8        46.2           26.8      47.6                 37.5       59.2
                           RAGBench@1            65.0        38.7           58.7      33.9                 65.7       39.5
                           RAGBench@3            62.8        54.2           56.5      48.5                 63.0       58.0
                           RAGBench@5            60.0        60.7           54.3      55.3                 60.7       65.6
                           RAGBench@10           55.1        68.8           49.9      63.8                 57.1       74.6
                           Single-Topic@1        28.7        15.6           22.5      8.5                  68.8       32.9
                           Single-Topic@3        27.5        22.9           20.8      18.2                 64.6       63.0
                           Single-Topic@5        25.2        26.8           24.5      28.6                 64.5       69.0
                           Single-Topic@10       21.2        36.8           19.6      36.4                 63.0       81.4
                           WikiQA@1              51.7        32.5           53.0      31.7                 86.6       61.1
                           WikiQA@3              47.4        57.1           48.7      56.7                 84.2       77.9
                           WikiQA@5              40.1        65.0           43.8      67.6                 84.7       85.6
                           WikiQA@10             33.4        79.1           38.2      78.9                 81.9       90.4
TABLE 3: Performance comparison of retrieval methods across datasets using context precision and claim recall metrics (bigger
is better) with varying numbers of retrieved context chunks (k). Gradient intensity reflects metric strength (lighter to darker
green indicates lower to higher values), with bold entries highlighting the best-performing method for each configuration.

                                             Horizontal Retriever Claim Recall                                                     Distance Metric

         Naive                                                                                54.1%                                    euclidean
                                                                                             53.6%
                                                                                                                                       cosine
Method
                                                                                          51.4%
         HyDE                                                                               52.6%
                                                                                                                    70.2%
         HyPE                                                                                                         71.5%

                 0   10          20              30             40                50                  60          70
                                                      Recall Score@5 (%)
                                           Horizontal Retriever Context Precision
                                                                                  42.6%
         Naive                                                                   42.3%


Method
                                                                                41.7%
         HyDE                                                                   41.6%
                                                                                                                       63.3%
         HyPE                                                                                                          63.5%

                 0    10              20               30                  40                  50              60
                                                    Precision Score@5 (%)

FIGURE 6: Comparison of Retriever Claim Recall and Context Precision across three retrieval methods using two distance
metrics: Euclidean and Cosine. Performance measured at k = 5.


   The MS MARCO benchmark stands out as an outlier in                           matching, leaving less room for augmentation techniques
our results, exhibiting comparable retrieval efficacy across                    to provide significant added value. Secondly, the high lexi-
the Naive RAG, HyDE, and HyPE pipelines. This con-                              cal overlap inherent between its web search-derived queries
vergence can be attributed to several factors inherent to                       and corresponding passages substantially reduces the query-
the dataset that limit the differential impact of HyPE’s en-                    document style gap that HyPE aims to mitigate. Lastly, the
hancements. Firstly, MS MARCO utilizes short, answer-                           high baseline retrieval scores observed in our experiments
centric passages (typically around 60 tokens), which facil-                     on MS MARCO, achieved even without augmentation using
itates strong baseline performance via direct query-passage                     a powerful dense embedding model, suggest a performance

8                                                                                                                                     VOLUME 4, 2016
 Vake et al.: Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings



 TABLE 4: Aggregate performance across the six evaluation datasets (mean ± sd). For metrics marked ↑, higher is better; for
 those marked ↓, lower is better. Best value in each row is marked in bold.
                                          Metric                                Naive          HyDE           HyPE
                                          Retriever claim recall ↑            53.6 ± 19.0    52.6 ± 17.8   71.5 ± 12.5
                                          Retriever context precision ↑       42.3 ± 17.4    41.6 ± 15.9   63.5 ± 13.8
                                          Generator context utilisation ↑     40.0 ± 13.1    39.0 ± 15.7    53.5 ± 7.8
                                          Generator faithfulness ↑            52.2 ± 15.0    51.4 ± 14.8    69.3 ± 6.0
                                          Generator hallucination ↓           26.0 ± 11.9    25.1 ± 11.4    19.9 ± 8.2
                                          Noise sensitivity (irrelevant) ↓     7.5 ± 3.8      7.2 ± 2.7     7.2 ± 4.0
                                          Noise sensitivity (relevant) ↓      13.8 ± 7.8      14.2 ± 6.6    21.0 ± 4.4
                                          Self-knowledge ↓                     6.0 ± 3.4      5.4 ± 2.6     3.3 ± 1.4
                                          Overall F1 ↑                        27.9 ± 9.7      27.2 ± 9.6    37.6 ± 7.7
                                          Overall precision ↑                 35.2 ± 8.4      33.8 ± 7.5    42.6 ± 7.6
                                          Overall recall ↑                    37.9 ± 14.1    38.5 ± 13.9    50.4 ± 6.8



                     Method
           80           Naive
                        HyDE
                        HyPE
           60



Metric Value
           40


           20


               0
                              ion                    va nt                      an  t              n
                                                                                                 ati
                                                                                                                          e
                                                                                                                         dg         lne
                                                                                                                                        ss
                          zat                      rel                        lev                    o               wle
                   nte                                 e                     irre            cin                                  hfu
                      xt                       in                                           llu                Self k           Fai t
                         uti li              ity                     ity
                                                                        in                  Ha                       no
                   Co                     sit iv                  sit
                                     sen                              iv
                                                               sen
                                    ise                     ise
                                    No                     No
                                                                     Generator Metric
 FIGURE 7: Comparative box plot analysis of various generator metrics when using one of the three retrieval methods,
 highlighting the performance differences among the methods in terms of their effectiveness and reliability in generating accurate
 and contextually relevant responses.


 saturation effect, where further architectural refinements                         Nine metrics achieve an adjusted p < 0.10 in both compar-
 struggle to yield significant marginal improvements. Con-                          isons, and five of those also satisfy the stricter p < 0.065
 sequently, while HyPE offers substantial gains on datasets                         step that corresponds to the minimum attainable exact level.
 characterized by longer documents and greater stylistic di-                        Effect sizes are uniformly medium to large: Cliff’s |δ| ranges
 vergence between queries and context, its advantages are less                      from 0.44 to 0.72, implying that a random sample from
 pronounced given the specific properties of the MS MARCO                           HyPE exceeds its baseline counterpart in roughly 70–85%
 passage retrieval task.                                                            of the paired datasets. The only metric without a discernible
    Given the small paired sample size and the absence of                           difference is noise-sensitivity in irrelevant context (padj =
 any firm evidence for normality, we adopt the distribution-                        1.0, |δ| < 0.11), indicating that all methods degrade equally
 free Wilcoxon signed-rank test with Holm–Bonferroni ad-                            when faced with distractor passages. Taken together with
 justment instead of a paired t-test.                                               the statistics in Table 4, these findings show that HyPE’s
    Across all eleven metrics, the Wilcoxon results in Table 5                      improvements are both statistically reliable and practically
 indicate a consistent advantage for HyPE over both baselines.                      meaningful.
 VOLUME 4, 2016                                                                                                                                  9
                                                Vake et al.: Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings



                    Single-Topic RAG dataset                            RAG-dataset-12000                                        MS MARCO
           40%                                                                                                 40%
                                                           50%




F1 Score (%)
           30%                                                                                                 30%
                                                           40%
           20%                                             30%                                                 20%
                                                           20%
           10%                                                                                                 10%
                                                           10%
               0%                                           0%                                                  0%


           35%
                             RAGBench                                              WikiQA                                       MultiHopRAG
                                                           50%
           30%                                                                                                 25%
                                                           40%



F1 Score (%)
           25%                                                                                                 20%
           20%                                             30%
                                                                                                               15%
           15%                                             20%                                                 10%
           10%
                                                           10%                                                  5%
            5%
            0%                                              0%                                                  0%
                    1        3          5        10                 1          3            5       10                  1         3          5         10
                        Retrieved Chunks (k)                            Retrieved Chunks (k)                                Retrieved Chunks (k)

                                                                               Method

                                                              Naive                 HyDE              HyPE
  FIGURE 8: Bar chart comparison of F1 scores across six different datasets for three retrieval methods. Each subplot represents
  a dataset and shows the F1 scores for varying numbers of retrieved chunks (k = 1, 3, 5, 10).


  TABLE 5: Wilcoxon signed-rank tests (HyPE vs. each base-                              VI. CONCLUSION
  line). Holm-adjusted p-values below 0.065 and Cliff’s |δ| ≥                           The paper presents Hypothetical Prompt Embeddings
  0.56 are bold.                                                                        (HyPE), a framework that pre-computes hypothetical
           Metric                          HyPE vs Naive   HyPE vs HyDE                 prompts at indexing time to reshape retrieval in RAG
           Overall precision                0.094 / 0.56    0.063 / 0.72                pipelines into a prompt-to-prompt matching process. Our
           Overall recall                   0.086 / 0.44    0.086 / 0.58
                                                                                        experimental findings show that HyPE surpasses both Naive
           Overall F1                       0.063 / 0.56    0.063 / 0.61
           Retriever claim recall           0.063 / 0.61    0.063 / 0.67                RAG and HyDE on multiple datasets and metrics, with
           Retriever context precision      0.094 / 0.67    0.063 / 0.72                notable gains in precision and recall. By eliminating the
           Generator context utilisation    0.063 / 0.67    0.063 / 0.61                need for query-time synthetic answer generation and instead
           Noise sens. (relevant)           0.063 / 0.61    0.063 / 0.67
           Self-knowledge                   0.086 / 0.64    0.086 / 0.64
                                                                                        relying on strategically generated questions offline, HyPE
           Hallucination                    0.086 / 0.42    0.156 / 0.28                improves efficiency and provides stronger alignment between
           Noise sens. (irrelevant)         1.000 / 0.03    1.000 / 0.11                user queries and relevant content.
           Faithfulness                     0.063 / 0.67    0.063 / 0.72                   Although HyPE may not outperform every specialized
           Numbers are “adjusted p / |δ|”.
                                                                                        RAG variant in all domains, it offers a flexible and modular
                                                                                        upgrade to existing pipelines. Swapping in pre-computed
                                                                                        question embeddings remains compatible with advances in
     Although HyPE is evaluated here as a stand-alone re-                               chunking, re-ranking, multi-vector retrieval, and fine-tuning
  triever, its design is orthogonal to other retrieval-side opti-                       large language models. HyPE also integrates smoothly into
  mization approaches and therefore combinable with them.                               agent-based systems, where prompt-level alignment can help
  For example, the pre-computed question vectors can feed into                          specialized retrieval sub-agents handle distinct query types
  query-decomposition modules (which break multi-hop ques-                              more effectively.
  tions into simpler sub-queries), query-expansion or rewriting                            Looking ahead, combining HyPE with GraphRAG, which
  steps (such as Doc2Query or RePlug), and even re-ranking or                           maps information from documents or chunks as graph nodes,
  multi-vector fusion frameworks like BM25 or ColBERT. In                               may further enhance multi-hop reasoning and retrieval accu-
  these composite pipelines HyPE simply replaces the original                           racy in complex scenarios. Such a hybrid approach could be
  passage vectors while leaving the higher-level orchestration                          especially valuable for building robust RAG systems.
  intact, making it a drop-in upgrade rather than a competing                              Another direction for future research involves investigat-
  subsystem.                                                                            ing the chunking tradeoff in the context of expanding LLM
  10                                                                                                                                             VOLUME 4, 2016
Vake et al.: Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings



context windows. As language models evolve to accommo-                            [15] R. Gupta et al., “A comprehensive survey of retrieval-augmented gener-
date larger input lengths, it becomes increasingly feasible to                         ation: Evolution, current landscape and future directions,” arXiv preprint
                                                                                       arXiv:2410.12837, 2024.
supply bigger chunks as prompts. However, larger chunks                           [16] S. Cheng, B. Y. Lin, and X. Ren, “A survey on knowledge-oriented
can dilute semantic specificity in their embeddings, resulting                         retrieval-augmented generation,” arXiv preprint arXiv:2503.10677, 2025.
in less precise vector matching. This tension between main-                       [17] N. Reimers, “Sentence-bert: Sentence embeddings using siamese bert-
                                                                                       networks,” arXiv preprint arXiv:1908.10084, 2019.
taining detailed embeddings and preserving broader context                        [18] V. Karpukhin, B. Oğuz, S. Min, P. Lewis, L. Wu, S. Edunov, D. Chen, and
may become more pronounced as context windows expand.                                  W.-t. Yih, “Dense passage retrieval for open-domain question answering,”
Further testing of chunk size and indexing depth with HyPE                             arXiv preprint arXiv:2004.04906, 2020.
                                                                                  [19] D. Ru, L. Qiu, X. Hu, T. Zhang, P. Shi, S. Chang, C. Jiayang, C. Wang,
would help clarify how embedding precision balances with                               S. Sun, H. Li et al., “Ragchecker: A fine-grained framework for diagnosing
retrieval breadth.                                                                     retrieval-augmented generation,” arXiv preprint arXiv:2408.08067, 2024.
                                                                                  [20] D. Ru, L. Qiu, X. Hu, T. Zhang, P. Shi, S. Chang, J. Cheng, C. Wang,
   Finally, we plan to validate HyPE on multilingual RAG                               S. Sun, H. Li, Z. Zhang, B. Wang, J. Jiang, T. He, Z. Wang, P. Liu,
benchmarks to confirm that the question-question alignment                             Y. Zhang, and Z. Zhang, “Ragchecker: A fine-grained framework for
holds across languages and writing systems.                                            diagnosing retrieval-augmented generation,” 2024. [Online]. Available:
                                                                                       https://arxiv.org/abs/2408.08067
   Overall, HyPE demonstrates that shifting from question-                        [21] T. Nguyen, M. Rosenberg, X. Song, J. Gao, S. Tiwary, R. Majumder, and
to-document to question-to-question alignment leads to tan-                            L. Deng, “Ms marco: A human-generated machine reading comprehension
gible gains in retrieval accuracy and cost-effectiveness. As                           dataset,” 2016.
                                                                                  [22] Y. Tang and Y. Yang, “Multihop-rag: Benchmarking retrieval-augmented
RAG solutions continue to evolve, offline prompt generation                            generation for multi-hop queries,” 2024.
strategies like HyPE can serve as a foundation for more                           [23] R. Friel, M. Belyi, and A. Sanyal, “Ragbench: Explainable bench-
efficient generation.                                                                  mark for retrieval-augmented generation systems,” arXiv preprint
                                                                                       arXiv:2407.11005, 2024.
                                                                                  [24] J. Chen, S. Xiao, P. Zhang, K. Luo, D. Lian, and Z. Liu, “Bge m3-
                                                                                       embedding: Multi-lingual, multi-functionality, multi-granularity text em-
REFERENCES
                                                                                       beddings through self-knowledge distillation,” 2024.
 [1] P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küt-
     tler, M. Lewis, W.-t. Yih, T. Rocktäschel et al., “Retrieval-augmented
     generation for knowledge-intensive nlp tasks,” Advances in Neural Infor-
     mation Processing Systems, vol. 33, pp. 9459–9474, 2020.
 [2] A. J. Yepes, Y. You, J. Milczek, S. Laverde, and R. Li, “Financial report
     chunking for effective retrieval augmented generation,” arXiv preprint
     arXiv:2402.05131, 2024.
 [3] P. Mishra, A. Mahakali, and P. S. Venkataraman, “Searchd-advanced
     retrieval with text generation using large language models and cross
     encoding re-ranking,” in 2024 IEEE 20th International Conference on                                    DOMEN VAKE (M.S.) received the B.S. and M.S.
     Automation Science and Engineering (CASE). IEEE, 2024, pp. 975–                                        degrees in Computer Science from University of
     980.                                                                                                   Primorska, Slovenia. He is currently pursuing the
 [4] M. Yasunaga, H. Ren, A. Bosselut, P. Liang, and J. Leskovec, “Qa-                                      Ph.D. degree in Computer Science at the Faculty
     gnn: Reasoning with language models and knowledge graphs for question                                  of Mathematics, Natural Sciences and Informa-
     answering,” arXiv preprint arXiv:2104.06378, 2021.                                                     tion Technologies (FAMNIT) in the Department
 [5] L. Gao, X. Ma, J. Lin, and J. Callan, “Precise zero-shot dense retrieval                               of Information Sciences and Technologies (DIST).
     without relevance labels,” arXiv preprint arXiv:2212.10496, 2022.                                      Previously, he worked as a programmer at InnoRe-
 [6] G. Izacard, P. Lewis, M. Lomeli, L. Hosseini, F. Petroni, T. Schick,                                   new and now serves as an assistant researcher with
     J. Dwivedi-Yu, A. Joulin, S. Riedel, and E. Grave, “Few-shot learning with                             affiliations both at InnoRenew and UP FAMNIT.
     retrieval augmented language models,” arXiv preprint arXiv:2208.03299,       His research interests include Artificial Intelligence with a larger focus on
     vol. 1, no. 2, p. 4, 2022.                                                   Large Language Models and their usage, as well as blockchain technology.
 [7] G. W. Furnas, T. K. Landauer, L. M. Gomez, and S. T. Dumais, “The
     vocabulary problem in human-system communication,” Communications
     of the ACM, vol. 30, no. 11, pp. 964–971, 1987.
 [8] R. Nogueira, W. Yang, J. Lin, and K. Cho, “Document expansion by query
     prediction,” arXiv preprint arXiv:1904.08375, 2019.
 [9] L. Xiong, C. Wu, I. Yamada, Z. Du, X. Lu, J. Yang, and J. Lin,
     “Approximate nearest neighbor negative contrastive learning for dense
     text retrieval,” in International Conference on Learning Representations
     (ICLR), 2021.
                                                                                                            JERNEJ VIČIČ Associate professor and research
[10] R. Nogueira, J. Lin, and A. Epistemic, “From doc2query to doctttttquery,”
                                                                                                            associate at the University of Primorska and Re-
     Online preprint, vol. 6, no. 2, 2019.
                                                                                                            search Centre of the Slovenian Academy of Sci-
[11] S. Robertson, H. Zaragoza et al., “The probabilistic relevance framework:
                                                                                                            ences and Arts. His research focuses on artificial
     Bm25 and beyond,” Foundations and Trends® in Information Retrieval,
     vol. 3, no. 4, pp. 333–389, 2009.                                                                      intelligence, natural language processing compu-
[12] M. Gospodinov, S. MacAvaney, and C. Macdonald, “Doc2query–: when
                                                                                                            tational linguistics, and distributed systems. Jernej
     less is more,” in European Conference on Information Retrieval. Springer,                              is also the head of the laboratory DLTLT at the
     2023, pp. 414–422.                                                                                     UP FAMNIT. In 2023, Jernej Vičič received the
[13] J. Ma, I. Korotkov, Y. Yang, K. Hall, and R. McDonald, “Zero-shot neu-                                 Golden Plaque of the University of Primorska.
     ral passage retrieval via domain-targeted synthetic question generation,”
     arXiv preprint arXiv:2004.14503, 2020.
[14] P. Eibich, N. Zhou, N. Rajani, D. Khashabi, D. Roth, and E. Durmus, “Ar-
     agog: A large-scale evaluation of retrieval-enhanced generation methods,”
     arXiv preprint arXiv:2404.01037, 2024.

VOLUME 4, 2016                                                                                                                                                11
                                              Vake et al.: Bridging the Question-Answer Gap in Retrieval-Augmented Generation: Hypothetical Prompt Embeddings



                          ALEKSANDAR TOŠIĆ received his B.S. (2011),
                          M.S. (2016), and Ph.D. (2022) degrees in Com-
                          puter Science from the University of Primorska,
                          Slovenia. He is currently an Assistant Professor
                          at the University of Primorska and a Researcher
                          at the InnoRenew CoE, Izola, Slovenia. He previ-
                          ously served as a Young Researcher at InnoRenew
                          CoE and a Teaching Assistant at the University
                          of Primorska. His research interests include dis-
                          tributed systems, privacy and security, sensors, and
distributed ledger technologies. Dr. Tošić is a recipient of the Solemn Charter
of the University of Primorska (2023) and the University Recognition for
Academic and Research Achievements (2021).




12                                                                                                                                            VOLUME 4, 2016

