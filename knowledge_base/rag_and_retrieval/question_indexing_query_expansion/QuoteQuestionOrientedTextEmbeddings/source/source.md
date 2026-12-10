# QuOTE: Question-Oriented Text Embeddings
Source: https://arxiv.org/abs/2502.10976
Kind: pdf
Fetched: 2026-10-17T08:09:52.502887+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/rag_and_retrieval/research/2026-10-17
Topic: rag_and_retrieval

                                                              QuOTE: Question-Oriented Text Embeddings
                                                       Andrew Neeser                                 Kaylen Latimer                                 Aadyant Khatri
                                                       aneeser24@vt.edu                         latime.kaylen22@svvsd.org                            aadyant@vt.edu
                                                         Virginia Tech                            St. Vrain Valley Schools                            Virginia Tech
                                                             USA                                            USA                                           USA

                                                                               Chris Latimer                             Naren Ramakrishnan
                                                                         chris.latimer@vectorize.io                            naren@vt.edu
                                                                                 Vectorize.io                                  Virginia Tech
                                                                                    USA                                            USA




arXiv:2502.10976v1 [cs.IR] 16 Feb 2025
                                         ABSTRACT                                                                   results to optimize latency and computation costs in iterative or
                                         We present QuOTE (Question-Oriented Text Embeddings), a novel              repetitive query scenarios.
                                         enhancement to retrieval-augmented generation (RAG) systems,                  Our work aligns with this vein of ‘advancing R for G’, partic-
                                         aimed at improving document representation for accurate and nu-            ularly focusing on improving the modeling of document chunks
                                         anced retrieval. Unlike traditional RAG pipelines, which rely on           as they are embedded. One of our key insights is that documents
                                         embedding raw text chunks, QuOTE augments chunks with hypo-                can often be more effectively represented by the questions they
                                         thetical questions that the chunk can potentially answer, enriching        can answer, rather than solely by their direct content. To this end,
                                         the representation space. This better aligns document embeddings           for each chunk, we propose generating a set of questions that the
                                         with user query semantics, and helps address issues such as ambi-          chunk is likely to answer, embedding these alongside the original
                                         guity and context-dependent relevance. Through extensive exper-            content. We refer to such embeddings as Question-Oriented Text
                                         iments across diverse benchmarks, we demonstrate that QuOTE                Embeddings (QuOTE). See Fig. 1 for how QuOTE works.
                                         significantly enhances retrieval accuracy, including in multi-hop
                                         question-answering tasks. Our findings highlight the versatility of
                                         question generation as a fundamental indexing strategy, opening
                                         new avenues for integrating question generation into retrieval-
                                         based AI pipelines.

                                         KEYWORDS
                                         Retrieval Augmented Generation, Question Generation, Synthetic
                                         Questions.

                                         1   INTRODUCTION
                                         Retrieval-augmented generation (RAG [35, 36, 40]) serves as a sig-
                                         nificant contribution to the deployment and acceptance of LLMs in
                                         practice. Given a user’s prompt, RAG retrieves relevant information
                                         from a document collection, augments (prefixes) it to the user’s
                                         prompt, thus helping ensure that any generated content can be
                                         accurate, pertinent, and grounded in up-to-date information. In
                                         a typical RAG implementation, at pre-query time, the corpus is
                                         broken down into chunks, which are stored as vector embeddings.
                                         At query time, these chunks are searched and used to augment the
                                         user’s prompt. Several variants of RAG have been proposed over             Figure 1: Overview of QuOTE. Documents are split into
                                         the years [2, 4, 13] to address specific use cases and challenges.         chunks and processed by a question generator (LLM) to cre-
                                            RAG has helped reinforce the criticality of information retrieval       ate relevant questions. Chunks along with the questions
                                         (IR) as a vital component of modern NLP and AI pipelines. De-              they purport to answer are embedded in a vector database.
                                         spite this resurgence, much of the focus has been on enhancing             At query time, a retriever and deduplicator processes user
                                         the G (generation) component, often leaving advancements in the            queries to generate final responses.
                                         R (retrieval) aspect comparatively underexplored. Recently, some
                                         notable efforts have emerged to address this imbalance.
                                            For example, Anthropic introduced contextual retrieval [1] where          This paper makes the following contributions.
                                         each chunk is augmented with additional context before embed-                 (1) We demonstrate that the idea of embedding (hypothetical)
                                         ding; this approach is claimed to reduce incorrect chunk retrieval                questions along with text chunks significantly enhances
                                         rates by up to 67%. Similarly, recent works have explored prompt                  retrieval performance, particularly in scenarios where nu-
                                         caching [8], a strategy to reuse previously retrieved or generated                anced understanding of the content is required. This idea
                                                                                                                1
                                                                          Andrew Neeser, Kaylen Latimer, Aadyant Khatri, Chris Latimer, and Naren Ramakrishnan


          holds promise beyond RAG by opening up the possibility                2.4     Distractions vs Noise in RAG
          of question generation as a fundamental indexing strategy.            Cuconasu et al. [5] study the performance of RAG for QA tasks in
      (2) We prioritize retrieval performance rather than generation            the presence of so-called distracting and noise documents. Distract-
          quality in our evaluation, and conduct an exhaustive empir-           ing documents are those with high retrieval scores, but that do not
          ical analysis of QuOTE with multiple language models, sev-            contain the answer; noise documents are picked at random from the
          eral key datasets, a range of query workloads, and compare            corpus. The interesting finding from this study was that while dis-
          it versus other RAG benchmarks. This gives insight into               tracting documents lead to performance deterioration as expected,
          specific regions of the configuration space where QuOTE               noise documents lead to improved performance, presumably due
          performs best and future directions of research.                      to better reliance on pretrained reasoning. However, these findings
      (3) Beyond empirical results, we characterize the features of             are somewhat questioned by recent work [18], which suggests that
          RAG settings where (and why) QuOTE works, and how we                  noise documents can degrade system reliability in certain settings,
          can anticipate performance improvements prior to embark-              calling for further investigation.
          ing on QuOTE-style indexing for given corpora.

2     RELATED WORK                                                              2.5     Real vs Hypothetical Embeddings
Many studies have highlighted the impact of key design choices                  Contextual retrieval techniques, such as Anthropic’s approach to
for the success of a RAG implementation [25, 27, 31].                           augmenting chunks with additional information before embedding,
                                                                                have emerged as promising ways to reduce retrieval errors. Sim-
                                                                                ilarly, Hypothetical Document Embeddings (HyDE) [7] involve
2.1     Dense vs Sparse Retrievers
                                                                                generating synthetic text based on the query and embedding it
The debate between dense and sparse retrievers continues into                   alongside real documents. These methods aim to capture query-
RAG research [3, 30]. Dense retrievers, such as those based on                  specific nuances, resulting in more robust retrieval in open-domain
vector embeddings, excel at capturing semantic similarity, making               and QA contexts. Our work builds on these approaches by leverag-
them particularly effective for nuanced queries. However, sparse                ing question-based chunk representations for improved relevance.
retrievers like BM25 and TF-IDF continue to dominate in scenarios
where explicit token matches, such as named entities, acronyms, or
abbreviations, are critical to relevance. This distinction has led to           2.6     Supporting Asymmetric QA Tasks
hybrid approaches in many RAG systems, which combine dense and                  In many QA scenarios, particularly in customer support and enter-
sparse retrievers. For example, a typical implementation involves               prise search, there exists a fundamental asymmetry: user queries are
first running a keyword-based sparse retrieval to gather an initial             often brief, while answers require detailed, structured information.
pool of relevant chunks, followed by a dense retrieval to refine the            RAG systems addressing this imbalance have incorporated tech-
results.                                                                        niques such as hierarchical retrieval [20], multi-hop reasoning [22],
                                                                                and weighted retrieval pipelines [15] to bridge this gap. Recent
2.2     Retrievers vs Rerankers                                                 efforts in this domain include query-expansion strategies [34] and
Many RAG systems employ a two-step pipeline: a fast retriever                   retrieval conditioning [39] to better align user intent with document
selects the top-k candidate chunks, and a reranker, typically a com-            granularity.
putationally intensive cross-encoder, reorders these candidates for
final use. While rerankers generally improve the quality of retrieved
                                                                                2.7     Neural Information Retrieval
results, recent research [12] cautions against extending reranking to
larger candidate sets. Beyond a certain threshold, performance tends            Neural information retrieval methods aim to model complex seman-
to plateau and may even degrade, likely due to noise introduced in              tic relationships and contextual relevance more effectively than
larger retrieval pools. These findings underscore the importance                traditional approaches. While approaches like ColBERT [16] and
of balancing efficiency and effectiveness in the retrieval-reranking            DPR [26] have made significant strides in dense retrieval, they
pipeline.                                                                       continue to struggle with nuanced information seeking behav-
                                                                                iors, involving hierarchical relationships, managing distributed
                                                                                information across multiple documents, and dealing with context-
2.3     Exact search vs Approximate Nearest                                     dependent relevance ranking.
        Neighbors (ANN)
Approximate nearest neighbor (ANN) techniques [11] have become
the de facto standard for scalable dense retrieval due to their ability         2.8     End-to-End RAG Systems
to handle large corpora efficiently. However, exact search methods,             Fully integrated, end-to-end RAG systems (e.g., from companies
while computationally more demanding, offer greater precision in                like Vectorize.io) are becoming increasingly popular for tasks re-
certain use cases, such as high-stakes QA tasks. Several studies [21,           quiring seamless interaction between retrieval and generation. Re-
37] compare these approaches, highlighting trade-offs in latency,               cent work [28] has focused on optimizing these systems for effi-
accuracy, and robustness to query variations. For instance, ANN                 ciency, scalability, and robustness. End-to-end designs often inte-
methods may struggle with long-tail queries or datasets containing              grate prompt caching, hybrid retrieval, and adaptive reranking to
subtle semantic distinctions.                                                   achieve state-of-the-art performance across diverse NLP tasks.
                                                                           2
QuOTE: Question-Oriented Text Embeddings


Algorithm 1 Building the QuOTE Index (Pseudocode)                           3.2    Embedding
Require: Corpus C, LLM, VectorDB, NumQuestions                              Instead of storing just the original chunk embedding, we store each
 1: function BuildQuoteIndex(C, LLM, VectorDB, NumQues-                     generated question (along with the original chunk) in the vector
    tions)                                                                  database. In Section 5.2 we demonstrate that the performance of
 2:     P ← SplitCorpus(𝐶)          ⊲ Split into chunks/passages            QuOTE is agnostic to the choice of embedding model.
 3:     for all 𝑝 ∈ P do
 4:        𝑄 ← LLMGenerateQuestions(𝑝, NumQuestions)                        3.3    Retrieval and Deduplication at Query Time
 5:         for all 𝑞 ∈ 𝑄 do
 6:             𝑑𝑜𝑐 ← 𝑞∥𝑝      ⊲ concatenate or store separately            During query time, multiple retrieved “documents” often reference
 7:             VectorDB.Add(doc, metadata={originalChunk: p})              the same underlying chunk. Hence, a deduplication step is necessary
 8:         end for                                                         to ensure we select the top-k distinct chunks, avoiding wasted slots.
 9:     end for                                                             To this purpose we ‘over-retrieve’ top-𝑘 × 𝑀 results (for some
10: end function
                                                                            value of 𝑀) from the question-based embeddings. (Note that this
                                                                            de-duplication step is unique to the QuOTE pipeline and is not a
                                                                            feature in classical RAG pipelines.)
Algorithm 2 Querying the QuOTE Index (Pseudocode)
Require: UserQuery 𝑢, VectorDB, 𝑘, 𝑀                                        4     DATASETS AND METRICS
                                                                            While there exist a variety of datasets for RAG evaluation (see Ta-
    1: function QuoteQuery(𝑢, VectorDB, 𝑘, 𝑀)
                                                                            ble 1) not all are geared toward evaluating retrieval performance as
    2:    𝑢𝑒𝑚𝑏 ← Embed(𝑢)
                                                                            distinct from generation, which is our focus here. For instance, QA
    3:    R ← VectorDB.Query(𝑢𝑒𝑚𝑏 , 𝑡𝑜𝑝 = 𝑘 × 𝑀)
                                                                            datasets where we are evaluated against the quality of the generated
    4:    uniqueResults ← Deduplicate(R)
                                                                            answer, or where the original ground truth chunks are not available,
    5:    finalContexts ← TopK(𝑢𝑛𝑖𝑞𝑢𝑒𝑅𝑒𝑠𝑢𝑙𝑡𝑠, 𝑘)
                                                                            do not support assessing the performance of QuOTE in helping im-
    6:    answer ← LLM(𝑈 𝑠𝑒𝑟𝑄𝑢𝑒𝑟𝑦 ∥ 𝑓 𝑖𝑛𝑎𝑙𝐶𝑜𝑛𝑡𝑒𝑥𝑡𝑠)
                                                                            prove retrieval of relevant chunks. Accordingly, we focus on three
    7:    return answer
                                                                            benchmark datasets commonly used for question answering: Natu-
    8: end function
                                                                            ral Questions (NQ) [17], SQuAD [23, 24], and MultiHop-RAG [33].
                                                                            These datasets vary in complexity, domain coverage, and the style
3        QUOTE                                                              of questions, providing a broad platform to test the retrieval capa-
QuOTE can be viewed in the lineage of query reformulation [32]              bilities of our approach.
and multi-hop reasoning [19], but takes a unique perspective by
focusing on question generation as a fundamental indexing strategy.         4.1    Natural Questions (NQ)
As discussed earlier, the naive RAG approach can fail to capture            The Natural Questions (NQ) dataset [17] is a large-scale benchmark,
the intent behind user queries, especially when queries are succinct        with questions directly sourced from real user queries and answers
(e.g., entity lookups) or require extracting specific details from a        keyed to Wikipedia articles. The dataset is split into approximately
chunk. In QuOTE we transform each chunk of text into multiple               307k training examples and roughly 7.8k each in the development
(question + chunk) representations capturing a range of opportuni-          and test sets. For each query, the dataset provides the relevant
ties for retrieval. Note that each generated question (plus chunk) is       passages (long answer) and the precise phrases or entities (short
then stored as a separate “document” or embedding in the vector             answer) where the answer resides.
database.                                                                       One non-trivial issue pertains to multiple, highly similar passages
   See Algorithm 1 for pseudocode to illustrate how QuOTE builds            in the same article. For example, consider passages about the song
an index, and Algorithm 2 for how it is queried. We next describe           “’Heroes”’ by David Bowie from the Wikipedia article titled “Heroes
key stages of the pipeline (see Fig. 1):                                    (David Bowie song)”. This article has two passages that are nearly
                                                                            identical, differing only in minor wording (e.g., “in the UK” vs. “in
3.1       Question Generation at Pre-Query Time                             the United Kingdom”). These slight variations do not change the
We split the corpus into smaller passages (or chunks). For each             factual content but result in multiple, nearly duplicate contexts.
chunk, we prompt an LLM to generate a set of questions that the                 Such minor differences unnecessarily fragment the dataset into
chunk can answer. While question generation is a well studied topic         multiple contexts, each labeled as distinct. This discrepancy com-
in NLP [9, 10, 41]. The quality and diversity of generated questions        plicates retrieval-based evaluations because systems are penalized
play a significant role in QuOTE’s effectiveness. We use an LLM             if they return an almost-correct chunk that differs by only a few
with prompt engineering (see Section 5.1) to create a representative        words from the one labeled as ground-truth.
set of questions with specificity and coverage. By creating mul-                To address this issue, we merge highly similar chunks based on
tiple question-based embeddings for each chunk, QuOTE better                a text-similarity threshold, combining their respective questions
captures diverse user queries that reference the same text in dif-          into a single context group. This merging strategy reduces noise
ferent ways. If a user’s query is similar (semantically) to one of          and ensures that semantically equivalent passages (or chunks) are
the chunk-generated questions, that chunk becomes more likely to            treated as one, allowing retrieval mechanisms to focus on true
rank highly, leading to more accurate retrieval.                            distinctions in content rather than trivial rephrasings.
                                                                        3
                                                                         Andrew Neeser, Kaylen Latimer, Aadyant Khatri, Chris Latimer, and Naren Ramakrishnan


Table 1: Overview of candidate datasets for RAG evaluation. SQuAD, MultiHop-RAG, and Natural Questions are included to
help evaluate retrieval performance. Other datasets (ELI5, HotpotQA, Frames, TriviaQA) were considered but are excluded
either because they are geared toward assessing generation quality or for other reasons described.

 Dataset             Description / Focus                                              Included or        Rationale
                                                                                      Excluded?

 SQuAD [23]          Over 100k crowd-sourced QA pairs from Wikipedia articles         ✓                  Classic reading comprehension benchmark with
                     (single-hop). Requires precise extractive answers (spans).                          moderate passage lengths. Ideal for testing single-
                                                                                                         hop retrieval.

 MultiHop-           2,555 queries requiring retrieval from multiple documents.       ✓                  Explicitly tests multi-document retrieval and
 RAG [33]            Each question links to a list of fact sentences across differ-                      cross-sentence reasoning. Straightforward cor-
                     ent sources, ensuring genuine multi-hop reasoning.                                  pus chunking (4-sentence blocks) with traceable
                                                                                                         ground truth.

 Natural     Ques-   Real Google Search queries mapped to Wikipedia, featuring        ✓                  Reflects real user queries. Large scale and diverse.
 tions (NQ) [17]     both short and long answers. Demands chunking of lengthy                            Useful for evaluating open-domain QA in a prac-
                     documents.                                                                          tical setting.
 ELI5 [6]            A long-form QA dataset (272k questions from the “Explain         ✗                  Official data no longer accessible due to Red-
                     Like I’m Five” subreddit). Open-ended questions requiring                           dit API changes. No well-defined short-answer
                     paragraph-length answers.                                                           ground truth chunks; original passages are diffi-
                                                                                                         cult to re-obtain.
 HotpotQA [38]       113k Wikipedia-based QA pairs designed for multi-hop rea-        ✗                  Context is provided in disjointed sentence lists,
                     soning. Includes supporting sentence-level “facts.”                                 complicating chunk-based retrieval. MultiHop-
                                                                                                         RAG’s more document-centric structure provides
                                                                                                         a natural benchmark.
 Frames [29]         824 multi-hop questions requiring 2–15 Wikipedia articles.       ✗                  Highly specialized queries with small question
                     Complex domain with no provided corpus (web scraping                                count (824), and no pre-fetched Wikipedia corpus.
                     needed).                                                                            Overly complex to integrate.
 TriviaQA [14]       650k question-answer-evidence triples from various sources,      ✗                  Not all questions have explicit matching docu-
                     often requiring multi-document reasoning. Focuses on “trivia-                       ments. Already have coverage of multi-hop via
                     style” queries.                                                                     MultiHop-RAG. Would require extensive chunk-
                                                                                                         ing / ground-truth alignment.


4.2    SQuAD                                                                  article as ground truth. We use the following metrics aimed at
The Stanford Question Answering Dataset (SQuAD) [23] is widely                capturing whether QuOTE can precisely isolate the article along
recognized as a benchmark for reading comprehension and extrac-               with the correct answer span.
tive QA. Each question is associated with an exact answer span
                                                                                      • Context Accuracy (C@k): The fraction of queries for
in the corresponding article, ideal for our extractive evaluation
                                                                                        which the correct paragraph-level context is retrieved within
purposes.
                                                                                        the top-𝑘 results. If a system retrieves the exact paragraph
                                                                                        containing the short answer at any rank ≤ 𝑘, we consider
4.3    MultiHop-RAG                                                                     it a successful retrieval.
MultiHop-RAG [33] is specifically designed to test multi-hop ques-                    • Title Accuracy (T@k): The fraction of queries for which
tion answering. Unlike SQuAD and NQ, which pair each question                           the correct article-level title is found among the top-𝑘 re-
with a single relevant paragraph or article, MultiHop-RAG asso-                         sults. This is a coarser (i.e., easier) measure compared to
ciates multiple ground-truth documents with each query. For in-                         paragraph-level context accuracy but still offers insight into
stance, a query such as: “Which company is being scrutinized by                         whether the system can identify the right document (for
multiple news outlets for anticompetitive practices and is also sus-                    instance, the correct Wikipedia page).
pected of foul play by individuals in other reports?” will require
cross-referencing two or more articles to gather the necessary evi-            MultiHop-RAG queries can reference multiple relevant documents.
dence.                                                                         Consequently, we employ:

                                                                                      • Full Match Accuracy (Full@k): All evidence pieces re-
4.4    Evaluation Metrics                                                               quired by the query must be found within the top-𝑘 re-
For Natural Questions (NQ) and SQuAD, each query typically has                          trieved results. If even one piece of critical evidence is miss-
a single correct Wikipedia article and a specific paragraph in that                     ing, the query is marked as a failure under this measure.
                                                                          4
QuOTE: Question-Oriented Text Embeddings


       • Partial Match Accuracy (Part@k): Because missing one                 advanced prompting yields modest but meaningful improvements
         or more documents can still lead to a partially correct an-          in precisely identifying relevant questions for specific passages.
         swer, we measure the percentage of required evidence found
         in the top-𝑘 results. This measure highlights how retrieval          5.2    QuOTE Performance vis-a-vis Embedding
         errors degrade performance. For instance, a system might                    Model
         retrieve 2 of the 3 needed documents (66.7% partial match),          Table 4 compares Naive vs. QuOTE modes on three datasets—
         which can be useful for partial downstream reasoning but             SQuAD (single-hop), NQ (single-hop), and MultiHop-RAG (multi-
         might not yield the fully correct answer.                            hop) across a range of datasets. We report Top-𝑘 context/title
   This two-level evaluation (full vs. partial) captures the difficulty       accuracy for SQuAD and NQ, and full/partial match for Multi-
of multi-hop retrieval where multiple documents must be combined              Hop. Despite large differences in baseline quality (e.g., jinaai vs.
to arrive at a final answer.                                                  WhereIsAI vs. Alibaba), note that QuOTE generally improves re-
                                                                              trieval metrics (especially Top-1 Context Accuracy or Full@20) re-
5     EVALUATION                                                              gardless of the underlying embedding model. QuOTE often raises Top-
We conduct a comprehensive evaluation to answer the below ques-               1 Context Accuracy by 5–17 points on SQuAD and 1–3 points on
tions:                                                                        NQ, and can improve Full@20 by up to several points in MultiHop-
                                                                              RAG. MultiHop-RAG remains challenging, as even large gains may
      (1) (Section 5.1) Is QuOTE able to automatically generate ques-
                                                                              yield relatively modest absolute numbers (e.g., 9% or 10% full match
          tions that improve the performance of retrieval-augmented
                                                                              at 𝑘 = 5). However, QuOTE still outperforms or closely matches a
          generation?
                                                                              naive approach across all embedding models.
      (2) (Section 5.2) How sensitive is QuOTE performance to the
          choice of embedding model?                                          5.3    Effect of Number of Questions
      (3) (Section 5.3) How many questions must be generated for
          QuOTE to be effective?                                              One key factor in question-oriented retrieval is deciding how many
      (4) (Section 5.4) How does QuOTE compare to HyDE, the state-            questions an LLM should generate for each chunk of text. Gener-
          of-the-art approach to query enrichment?                            ating too few may overlook critical details, while generating too
      (5) (Section 5.5) How negligible or significant is QuOTE’s dedu-        many can introduce redundancy or noise. We therefore tested mul-
          plication overhead?                                                 tiple settings across our three datasets (Natural Questions, SQuAD,
      (6) (Section 5.6) Because QuoTE uses an LLM for question gen-           and MultiHop-RAG), varying the number of questions (1, 5, 10, 15,
          eration as well as for answer generation, can we employ a           20, 30) and also including an ‘LLM decides’ setting. In each case, we
          cheaper model for question generation and does this signif-         measure how Context Accuracy and Title Accuracy changes, or
          icantly affect performance?                                         in the case of MultiHop-RAG, how Full Match and Partial Match
      (7) (Section 5.7) Can we characterize the properties of contexts        scores are affected.
          for which QuOTE has selective superiority?                             To systematically investigate the effect of varying the number
                                                                              of generated questions, we parameterize our LLM prompt to either
5.1     Effect of Different Prompts to Generate                               generate:
        Questions                                                                   • Fixed # Questions: If a desired quantity num_questions is
                                                                                       provided, the prompt includes a directive such as:
A central consideration for QuOTE-style indexing is how the prompt
                                                                                       "Generate exactly {num_questions} questions
itself influences the quality of generated questions. We compare
                                                                                       to properly capture all the important parts
two main prompt templates:
                                                                                       of the text."
       • Basic Prompt: Instructs the model to “Generate enough
                                                                                    • An LLM Decides # Questions: Here, the LLM is simply
         questions to properly capture all the important parts of the
                                                                                       instructed to:
         text”. The questions are short, direct, and do not include
         advanced reasoning cues.                                                      "Generate enough questions to properly capture
       • Complex Prompt: Adds instructions for more detailed or                        all the important parts of the text."
         multi-hop reasoning. In MultiHop-RAG, for example, the                  SQuAD. Table 5 shows that as the number of generated questions
         complex prompt explicitly requests multi-hop questions               per chunk increases from 5 to around 10 or 20, Top-1 Context Ac-
         referencing multiple pieces of information. In SQuAD or              curacy rises from about 73% to as high as 76%, and Top-5 surpasses
         NQ, it encourages short factual queries without referencing          97% in most settings. Title Accuracy also remains consistently high,
         the text directly, thereby aiming for more robust coverage           crossing 99% even at Top-1 for 10+ questions. Interestingly, letting
         of the chunk’s content.                                              the LLM decide how many questions to generate (“LLM Decides”)
We compare the performance of both these prompts with a naive                 yields a strong Top-1 Context Accuracy of 76.17% and Top-1 Title
RAG implementation. As Table 3 shows, the Complex Prompt                      Accuracy of 99.30%.
achieves the highest Top-1 Context Accuracy overall. Title Accu-                   • Naive vs. 10 questions. A naive approach (66.60% Top-1
racy metrics remain near-perfect across all methods beyond Top-1,                     Context) significantly lags behind generating 10 questions
indicating that differences among prompts are most pronounced at                      (74.91% Top-1), showing that question augmentation dra-
the paragraph selection level. These observations suggest that more                   matically helps correct chunk retrieval.
                                                                          5
                                                                       Andrew Neeser, Kaylen Latimer, Aadyant Khatri, Chris Latimer, and Naren Ramakrishnan


                       Table 2: Prompt templates for Natural Questions (NQ), SQuAD, and MultiHop-RAG.


     Dataset + Prompt            Prompt Text (Single String)
     NQ and SQuAD (Basic)        "Generate numerous questions to properly capture all the important parts of the text. Separate each
                                 question-answer pair by a new line only; do not use bullets. Format each question-answer pair on a
                                 single line as ’Question? Answer’ without any additional separators or spaces around the question mark.
                                 Text:\{chunk_text\}"

     NQ and SQuAD (Com-          "Read the following text and generate numerous factual question-answer pairs designed to resemble authentic
     plex)                       user search queries and natural language variations. Each question should accurately and semantically capture
                                 important aspects of the text, with varying lengths and complexities that mirror real-world search patterns.
                                 Include both shorter, keyword-focused questions such as ’who founded Tesla Motors’ and longer, natural
                                 style questions like ’when did Elon Musk first start Tesla company’. Incorporate ’how’ and ’why’ questions
                                 to reflect genuine user curiosity. Avoid using phrases like ’according to the text’ and abstain from
                                 pronouns by specifying names or entities. Ensure questions are not overly formal or artificial, maintaining
                                 a natural query style. Immediately follow each question with its precise answer on the same line, formatted
                                 as ’Question? Answer’, without any additional formatting or commentary. Each pair should be on its own line.
                                 Text:\{chunk_text\}"

     MultiHop-RAG (Basic)        "Generate enough multi-hop questions along with their answers to properly capture all the important parts
                                 of the text. These questions should require integrating multiple pieces of information to answer. Separate
                                 each question-answer pair by a new line only; do not use bullets. Format each question-answer pair on a
                                 single line as ’Question? Answer’ without any additional separators or spaces around the question mark.
                                 Text:\{chunk_text\}"

     MultiHop-RAG (Com-          "Read the following text and generate complex, multi-hop questions that require integrating multiple pieces
     plex)                       of information from the text to answer. The questions should involve reasoning and synthesis, referring
                                 to different parts or aspects of the text. Do not use phrases like ’according to the text’, ’mentioned in
                                 the text’, or ’in the text’. All questions should be one sentence long. Never use pronouns in questions;
                                 instead, use the actual names or entities. Format each question on a single new line as Question? Answer
                                 without any additional separators or spaces around the question mark. Text:\{chunk_text\}"



Table 3: Key retrieval results across Natural Questions (NQ), SQuAD, and MultiHop-RAG for Naive, Basic, and Complex
prompting strategies. For NQ and SQuAD, we report Top-1 (𝐶@1) and Top-5 (𝐶@5) Context Accuracy, along with Top-1 (𝑇 @1)
and Top-5 (𝑇 @5) Title Accuracy. For MultiHop-RAG, we present Full Match at 𝑘 = 5 and 𝑘 = 20 (Full@5, Full@20), and Partial
Match (Part@5, Part@20). Bolded entries denote the best performance for each metric.

                         Natural Questions (NQ)                          SQuAD                                     MultiHop-RAG
      Method
                   C@1      C@5       T@1       T@5       C@1       C@5        T@1        T@5       Full@5      Full@20      Part@5      Part@20
      Naive       32.92%    89.23%   99.85%   100.00%    82.58%    96.00%     98.70%     99.13%      8.00%       21.50%       29.6%        50.0%
      Basic       34.77%    92.46%   99.85%   100.00%    85.82%    98.16%     99.46%     99.89%      3.00%       16.50%       27.7%        47.5%
      Complex     38.00%    92.15%   99.69%   100.00%    90.26%    98.81%     99.68%     99.78%      8.50%       26.50%       31.7%        54.9%


     • Diminishing returns. Beyond 10–15 questions, the gains                      • Title Accuracy. By contrast, Title Accuracy climbs above
       in Top-1 Context Accuracy plateau around 74–76%. For                          79% at Top-1 (with 15–20 questions), indicating that ques-
       instance, 20 questions achieve 76.66%, comparable to 10                       tion generation consistently helps the system find the right
       questions at 74.91%.                                                          article, even if the precise paragraph-level retrieval remains
                                                                                     challenging.
  Natural Questions (NQ). We observe a similar pattern in Natural
                                                                                MultiHop-RAG. Because MultiHop-RAG tasks require retrieving
Questions (Table 5). The naive approach (and letting the LLM decide
                                                                             all relevant documents, we track both Full Match Accuracy and
automatically) both hover around 61–64% Top-1 Context Accuracy.
                                                                             Partial Match Statistics. As seen in Table 5:
Generating 15 or 20 questions per chunk can push Top-1 Context
Accuracy slightly higher, surpassing 64%. In general, Title Accuracy               • Full Match Accuracy. Baseline naive retrieval (LLM Naive)
improves more noticeably, approaching or exceeding 79% at Top-1                      achieves only about 10% at 𝑘 = 5 and 37% at 𝑘 = 20. Using
when 15+ questions are used.                                                         question generation with 5 or 10 questions can improve the
                                                                                     𝑘 = 5 Full Match from 10–12% to 15–16%, and from 19% to
     • Moderate Gains. Unlike SQuAD, the gains from adding                           24–25% at 𝑘 = 10. Even at higher 𝑘 values (15 or 20), best-
       more questions in NQ are more modest (e.g., from 61% to                       case Full Match remains in the 30–35% range, underscoring
       65% in Top-1 Context Accuracy).                                               the challenge of truly multi-hop retrieval. Interestingly,
                                                                        6
QuOTE: Question-Oriented Text Embeddings


Table 4: Performance of Naive vs. QuOTE modes on SQuAD, NQ, and MultiHop-RAG, across five embedding models. Per-row
bolded entries denote the better value for that metric.

                                                                       SQuAD                   NQ                      MultiHop-RAG
     Embedding Model                                Approach
                                                                    C@1     C@20       C@1      C@20      Full@5     Full@20    Part@5   Part@20
                                                    Naive           59.94     96.35    54.25    91.59      6.50       25.50      29.2      55.7
     Alibaba-NLP/gte-base-en-v1.5
                                                    QuOTE           77.16     97.68    57.18    92.72      9.00       27.50      32.0      56.9
                                                    Naive           68.59     97.58    51.15    92.59       7.00      32.50      33.6      62.0
     text-embedding-3-small
                                                    QuOTE           79.07     96.69    51.57    90.16       7.00      27.50      33.7      56.0
                                                    Naive           69.49     96.98    56.84    94.14      4.00       23.00      31.8      57.9
     WhereIsAI/UAE-Large-V1
                                                    QuOTE           80.64     97.51    58.35    94.31      9.00       27.00      31.4      54.9
                                                    Naive           65.45     94.45    53.87    93.76      4.50       25.00      26.0      53.0
     jinaai/jina-embeddings-v3
                                                    QuOTE           76.97     96.94    55.17    93.72      6.50       24.00      29.9      51.6
                                                    Naive           65.53     95.03    50.77    87.23      5.00       20.50      26.8      51.2
     sentence-transformers/all-MiniLM-L6-v2
                                                    QuOTE           72.35     97.75    51.19    88.57      5.50       20.00      26.9      47.0


Table 5: Performance comparison across different numbers of generated questions on SQuAD, NQ, and MultiHop-RAG datasets.
Results show Context and Title Accuracy at different k values for SQuAD and NQ, and Full/Partial Match for MultiHop-RAG.
Bolded entries denote the best performance per metric.

                                     SQuAD                                      NQ                                  MultiHop-RAG
    Questions
                        C@1       C@5      T@1     T@5      C@1       C@5        T@1       T@5      Full@5         Full@20     Part@5    Part@20
    Naive               67.11     90.06    96.45   98.34    32.92     89.23      99.85     100.00       8.00        22.50       29.8       50.7
    1 Question          66.02     90.12    96.07   98.58   32.46      91.85      100.00    100.00       15.00       30.00       37.0      61.2
    5 Questions         77.05     94.90    97.81   99.24   35.85      92.46       99.69    100.00       12.00       33.00       37.9      61.6
    10 Questions        77.58     95.03    97.39   98.41   35.85      92.46       99.54    100.00       16.00       35.00       38.2      62.2
    15 Questions        77.22     94.05    96.49   97.47   38.31      90.92       99.69    100.00       14.00       34.00       32.1      60.3
    20 Questions        76.24     93.07    95.73   96.45   35.85      92.31       99.69    100.00       14.00       35.00       34.9      63.8
    30 Questions        76.05     92.18    95.05   95.73   34.00      90.15       99.54     99.69       11.00       30.00       31.5      58.5
    LLM Decides         77.65     93.97    96.30   97.13    38.00     92.15      99.69     100.00       18.00       35.00       41.9       62.7


       letting the LLM decide (without specifying a question count)                    • In multi-hop scenarios, partial match is also improved by
       yields 18% at 𝑘 = 5 and 35% at 𝑘 = 20.                                            question generation, indicating that the system at least
     • Partial Match. We also evaluate the average percentage of                         retrieves some relevant documents more reliably.
       required evidence retrieved. Generating around 5–20 ques-
       tions consistently pushes partial match rates above 50–60%                   Overall, most datasets show a sweet spot around 10–15 questions,
       at 𝑘 = 15 or 𝑘 = 20, compared to 35–45% with naive re-                    balancing coverage with potential redundancy. Although letting the
       trieval. This indicates that even when the system does not                LLM fully decide the number of questions can yield strong results
       achieve a complete full match, it still locates some of the               in certain cases (e.g., SQuAD), the performance varies by dataset.
       essential documents for partial reasoning.                                Consequently, the optimal question count appears to depend on
                                                                                 domain complexity and the specifics of the QA task.
   These findings confirm that, while multi-hop queries remain
significantly harder, carefully chosen question sets (i.e., 10–20 ques-          5.4      Comparison with HyDE
tions) yield noticeable improvements over a naive approach.                      A popular technique for query enrichment is HyDE, which gen-
                                                                                 erates a hypothetical document at query time before embedding
     • Generating more questions typically improves retrieval per-               it and retrieving relevant chunks. Although HyDE can improve
       formance, but returns diminish beyond about 10–15 ques-                   coverage, it requires an LLM call for each incoming query, intro-
       tions per chunk.                                                          ducing significant latency. In contrast, QuOTE moves question
     • Even a moderate number of questions (5–10) can outper-                    generation to index time, incurring a one-time cost but speeding up
       form naive retrieval by a wide margin in both single-hop                  the overall querying process. We compare Naive RAG (no query
       (NQ, SQuAD) and multi-hop (RAG) settings.                                 transformations), HyDE, and QuOTE on all three benchmarks.
                                                                            7
                                                                        Andrew Neeser, Kaylen Latimer, Aadyant Khatri, Chris Latimer, and Naren Ramakrishnan


For SQuAD and NQ we showcase Top-1 Context Accuracy and                      of the model size—helps QuOTE hone in on the correct article. Once
for MultiHop-RAG (multi-hop), because queries need multiple                  we allow for more retrieved chunks (Top-10 or Top-20), nearly all
pieces of evidence, we focus on Full Match at 𝑘 = 20.                        approaches exceed 98–99% Context Accuracy. This suggests that
   Table 6 shows that while HyDE sometimes boosts accuracy com-              question augmentation significantly reduces misalignment with rel-
pared to a Naive approach, its per-query LLM calls lead to a                 evant passages. The main trade-off is that gpt-4o and gpt-4o-mini
drastic rise in average retrieval time (+1–2 seconds per query).             exhibit slightly higher Top-1 Context Accuracy (up to ∼ 76%) com-
By contrast, QuOTE often equals or surpasses Naive’s retrieval               pared to cheaper models (70–74%); however, local LLMs still offer
accuracy with only a modest query-time overhead, as most of its              near-parity in mid- to high-𝑘 retrieval settings with notably lower
work is done in the indexing phase.                                          inference cost.
   Overall, these findings illustrate that while HyDE can be valu-
able in certain multi-hop or complex queries, it incurs a substantial         5.7     Effect of the Number of Contexts on
latency cost. In fact, HyDE can be viewed as primarily a test-time                    Retrieval Accuracy
compute innovation. QuOTE offers significant advantages: higher              Analysis of the impact of the number of contexts on retrieval perfor-
retrieval accuracy than Naive in most cases, a one-time, amortized           mance reveals distinct patterns between SQuAD and NQ, reflecting
cost for question generation, and dramatic query latency improve-            their fundamentally different dataset characteristics.
ments over HyDE.

5.5    Effect of Deduplication
Deduplication is essential in QuOTE because each chunk can be
indexed multiple times—once per generated question—leading to
redundant matches at query time. Again, We compare Naive RAG,
HyDE and QuOTE. When 𝑘 = 1, deduplication is unnecessary,
as only one chunk is retrieved. However, when 𝑘 ∈ {5, 10, 20},
QuOTE systems fetch more than 𝑘 results from the vector index
(e.g., 𝑘 × 5) and then deduplicate by original chunk text. This extra
step introduces a small overhead, but we find that QuOTE remains
much faster than HyDE (which invokes an LLM at each query) and
substantially outperforms Naive in Top-1 Context Accuracy.
                                                                             Figure 2: Distribution of contexts per title in SQuAD (N=442
   Table 7 shows a head-to-head comparison of the three approaches
                                                                             titles). The mean of 42.74 contexts per title and maximum of
on a SQuAD subset. Each approach processes 923 queries for all
                                                                             149 contexts demonstrate the dataset’s high context density.
benchmarks, we see that Naive is the fastest and QuOTE the most
accurate. The added overhead incurred by QuOTE over Naive
small relative to the cost of per-query generation in HyDE. Hence,             SQuAD exhibits a rich context structure, with 442 titles having
QuOTE obtains both superior accuracy and faster query times than             a mean of 42.74 contexts per title (median=36). This substantial
HyDE, while incurring a one-time cost for indexing. In settings              density, ranging from 5 to 149 contexts per title, creates significant
where repeated queries are common, paying a higher index-time                potential for confusion with naive retrieval approaches, particularly
cost can significantly improve responsiveness and end-user experi-           when similar passages exist within the same document.
ence.

5.6    Can we use a Cheaper LLM for Question
       Generation?
An important practical consideration in RAG-based pipelines is
whether cheaper, smaller models can generate effective questions
for indexing, or if premium, large-scale LLMs (e.g., GPT-4) are
necessary. To investigate, we experimented with a variety of local
language models (e.g., gemma2-9b, llama3-8b, and qwen2.5-7b),
as well as gpt-4o-mini, gpt-4o, and a baseline Naive approach
that relies solely on the chunk text without question generation. All
runs were conducted on a SQuAD-based subset. Table 8 summarizes
the results in terms of Top-𝑘 Context Accuracy and Top-𝑘 Title                Figure 3: Distribution of contexts per title in Natural Ques-
Accuracy.                                                                     tions (N=48,525 titles). The highly concentrated distribution
   We observe that even smaller models such as llama3.2-3b                    around a median of 1 context per title indicates predomi-
achieve over 70% Top-1 Context Accuracy—only a few percent-                   nantly singular contexts.
age points behind the more capable gpt-4o-mini or gpt-4o mod-
els. For nearly all models, Top-1 Title Accuracy remains around or             In stark contrast, NQ presents a much sparser context landscape.
above 98%, indicating that the question generation step—regardless           Across its 48,525 titles, NQ maintains a mean of just 1.52 contexts
                                                                         8
QuOTE: Question-Oriented Text Embeddings


Table 6: Comparison of Naive, HyDE, and QuOTE across three QA tasks. The fastest (lowest time) and most accurate (highest
accuracy) entries in each column are bolded. In SQuAD, Naive is fastest while QuOTE achieves the highest accuracy; for NQ, Naive
runs fastest while HyDE slightly outperforms the others in accuracy; and in MultiHop-RAG, Naive remains fastest, whereas
QuOTE attains the highest full-match rates.


                                     SQuAD                                   NQ                              MultiHop-RAG
       Approach Time(s)           ms/q      C@1       C@5    Time(s)     ms/q     C@1     C@5     Time(s)    ms/q    Full@5 Full@20
       Naive           99.97 108.31 79.31% 95.88% 198.96 187.34 32.92% 89.23%      3.10    15.14                      7.00%     23.00%
       HyDE           1176.20 1274.32 76.60% 92.63% 2707.56 2549.49 33.23% 90.46% 1155.80 4157.83                     6.00%     23.50%
       QuOTE           130.56 141.46 90.03% 98.48% 388.38 365.71 38.00% 92.15% 926.41 100.75                          8.00%     29.00%


Table 7: Comparison of retrieval approaches. Index=time to
build database (seconds), Query=time to process all queries
(seconds), ms/q=milliseconds per query, C@1=Context accu-
racy, T@1=Title accuracy. Bold indicates best per column.

     App        Index      Query         ms/q      C@1      T@1
     Naive       10.36     99.97      108.31       79.31%   96.64%
     HyDE       10.14     1176.20     1274.32      76.60%   94.58%
     QuOTE      170.32     130.56      141.46      90.03%   98.37%


Table 8: Comparison of different models on a SQuAD subset.
We report Context Accuracy (C@k) and Title Accuracy (T@k)
at k=1 and k=5. Best value(s) in each column are bolded.                     Figure 4: Percentage increase in Top-1 retrieval accuracy with
                                                                             QuOTE compared to naive retrieval across the number of
      Model                      C@1       C@5      T@1     T@5              contexts. SQuAD shows steady improvement that grows with
                                                                             the number of contexts, reaching 20.7% improvement at size
      Naive                      66.60     92.80    98.32   99.44
                                                                             100, while NQ shows consistent but variable gains up to 18.3%.
      QuOTE gemma2-9b            74.49     96.93    99.09   99.72
      QuOTE gpt-4o-mini          76.73     97.20    98.81   99.30
      QuOTE gpt-4o               76.38     96.72    99.09   99.58            approximately 18% for a moderate number of contexts. Although
      QuOTE llama3-8b            73.58     95.95    99.09   99.79            the magnitude of the improvements varies, QuOTE consistently en-
      QuOTE llama3.1-8b          71.42     96.09    99.09   99.72            hances the retrieval accuracy in most contexts, although its impact
      QuOTE llama3.2-3b          70.86     94.90    98.81   99.65            is more variable than in SQuAD.
      QuOTE phi4                 74.07     95.95    98.81   99.30               These insights demonstrate how dataset characteristics funda-
      QuOTE qwen2.5-7b           72.05     96.23    99.02   99.72            mentally influence QuOTE’s effectiveness. For collections with
                                                                             many contexts per document like SQuAD, QuOTE provides in-
                                                                             creasingly valuable disambiguation as document length grows. For
per title, with a median of 1, indicating that most titles have unique       collections like NQ where most documents contain just a single
contexts.                                                                    relevant chunk, QuOTE still provides consistent benefits, though
   These structural differences manifest clearly in QuOTE’s relative         the magnitude varies with the number of contexts.
performance gains (Figure 4). For SQuAD, we observe a steady
increase in QuOTE’s advantage as the number of contexts grows.               6    DISCUSSION
Starting from around 8% improvement in a small number of con-                This work has demonstrated how the use of questions to augment
texts, it increases consistently to about 16% at moderate number of          representations of documents can yield significant improvement
contexts, and continues to improve to exceed the improvement 20%             in information retrieval for RAG applications. The need for dedu-
for a larger number of contexts. This steady improvement trend               plication introduced by our approach does not incur a significant
aligns with the increasing challenge of disambiguating similar con-          overhead and can instead improve retrieval quality across a range
texts in longer documents.                                                   of benchmarks.
   NQ shows a more constrained but generally positive pattern,                  There are several possible directions of future work. One promis-
reflecting its simpler context structure. The improvements start             ing direction is the development of a self-improving indexing strat-
at about 6% for a small number of contexts and reach peaks of                egy, possibly with an LLM fine-tuning approach, that adapts over
                                                                         9
                                                                                         Andrew Neeser, Kaylen Latimer, Aadyant Khatri, Chris Latimer, and Naren Ramakrishnan


time. Specifically, we could monitor user queries and their corre-                             [18] Alexandria Leto, Cecilia Aguerrebere, Ishwar Bhati, Ted Willke, Mariano Tepper,
sponding feedback (e.g., whether the user found the retrieved con-                                  and Vy Ai Vo. 2024. Toward Optimal Search and Retrieval for RAG. arXiv preprint
                                                                                                    arXiv:2411.07396 (2024).
text helpful) and selectively ingest new or corrected query–context                            [19] Jiawei Li, Mucheng Ren, Yang Gao, and Yizhe Yang. 2023. Ask to Understand:
pairs into the index.                                                                               Question Generation for Multi-hop Question Answering. In China National
                                                                                                    Conference on Chinese Computational Linguistics. Springer, 19–36.
   A second direction of future research involves developing prompt                            [20] Ye Liu, Kazuma Hashimoto, Yingbo Zhou, Semih Yavuz, Caiming Xiong, and
optimization frameworks (e.g., through automated prompt search or                                   Philip S Yu. 2021. Dense hierarchical retrieval for open-domain question answer-
via reinforcement learning) to improve question-generation quality.                                 ing. arXiv preprint arXiv:2110.15439 (2021).
                                                                                               [21] Yury Malkov, Alexander Ponomarenko, Andrey Logvinov, and Vladimir Krylov.
By systematically tuning prompts, we may generate more precise                                      2014. Approximate nearest neighbor algorithm based on navigable small world
and context-rich questions for each chunk.                                                          graphs. Information Systems 45 (2014), 61–68.
   Finally, we can imagine embedding some documents as-is and                                  [22] Vaibhav Mavi, Anubhav Jangra, and Adam Jatowt. 2022. Multi-hop Question
                                                                                                    Answering. arXiv preprint arXiv:2204.09140 (2022). https://doi.org/10.48550/
others with our augmented questions, developing a hybrid approach                                   arXiv.2204.09140 Published at Foundations and Trends in Information Retrieval.
to RAG. To support the design of such systems, we intend to explore                            [23] P Rajpurkar. 2016. Squad: 100,000+ questions for machine comprehension of
                                                                                                    text. arXiv preprint arXiv:1606.05250 (2016).
the development of scaling laws w.r.t. all the parameters studied                              [24] Pranav Rajpurkar, Robin Jia, and Percy Liang. 2018. Know what you don’t know:
here.                                                                                               Unanswerable questions for SQuAD. arXiv preprint arXiv:1806.03822 (2018).
                                                                                               [25] Keshav Rangan and Yiqiao Yin. 2024. A fine-tuning enhanced RAG system with
                                                                                                    quantized influence measure as AI judge. Scientific Reports 14, 1 (2024), 27446.
REFERENCES                                                                                     [26] Benjamin Reichman and Larry Heck. 2024. Dense Passage Retrieval: Is it Retriev-
 [1] [n. d.]. Anthropic Contextual Retrieval. https://www.anthropic.com/news/                       ing?. In Findings of the Association for Computational Linguistics: EMNLP 2024.
     contextual-retrieval.                                                                          13540–13553.
 [2] Raviteja Anantha, Tharun Bethi, Danil Vodianik, and Srinivas Chappidi.                    [27] Tolga Şakar and Hakan Emekci. 2024. Maximizing RAG efficiency: A comparative
     2023. Context tuning for retrieval augmented generation. arXiv preprint                        analysis of RAG methods. Natural Language Processing (2024), 1–25.
     arXiv:2312.05708 (2023).                                                                  [28] Alireza Salemi and Hamed Zamani. 2024. Evaluating Retrieval Quality in
 [3] Xilun Chen, Kushal Lakhotia, Barlas Oğuz, Anchit Gupta, Patrick Lewis, Stan                    Retrieval-Augmented Generation. In Proceedings of the 47th International ACM
     Peshterliev, Yashar Mehdad, Sonal Gupta, and Wen-tau Yih. 2021. Salient phrase                 SIGIR Conference on Research and Development in Information Retrieval (Wash-
     aware dense retrieval: can a dense retriever imitate a sparse one? arXiv preprint              ington DC, USA) (SIGIR ’24). Association for Computing Machinery, New York,
     arXiv:2110.06918 (2021).                                                                       NY, USA, 2395–2400. https://doi.org/10.1145/3626772.3657957
 [4] Xin Cheng, Xun Wang, Xingxing Zhang, Tao Ge, Si-Qing Chen, Furu Wei,                      [29] Hannes Schulz, Jeremie Zumer, Layla El Asri, and Shikhar Sharma. 2017. A
     Huishuai Zhang, and Dongyan Zhao. 2024. xRAG: Extreme Context Com-                             frame tracking model for memory-enhanced dialogue systems. arXiv preprint
     pression for Retrieval-augmented Generation with One Token. arXiv preprint                     arXiv:1706.01690 (2017).
     arXiv:2405.13792 (2024).                                                                  [30] Christopher Sciavolino, Zexuan Zhong, Jinhyuk Lee, and Danqi Chen. 2021.
 [5] Florin Cuconasu, Giovanni Trappolini, Federico Siciliano, Simone Filice, Cesare                Simple entity-centric questions challenge dense retrievers. arXiv preprint
     Campagnano, Yoelle Maarek, Nicola Tonellotto, and Fabrizio Silvestri. 2024. The                arXiv:2109.08535 (2021).
     power of noise: Redefining retrieval for rag systems. In Proceedings of the 47th          [31] Shamane Siriwardhana, Rivindu Weerasekera, Elliott Wen, Tharindu Kalu-
     International ACM SIGIR Conference on Research and Development in Information                  arachchi, Rajib Rana, and Suranga Nanayakkara. 2023. Improving the domain
     Retrieval. 719–729.                                                                            adaptation of retrieval augmented generation (RAG) models for open domain
 [6] Angela Fan, Yacine Jernite, Ethan Perez, David Grangier, Jason Weston, and                     question answering. Transactions of the Association for Computational Linguistics
     Michael Auli. 2019. ELI5: Long form question answering. arXiv preprint                         11 (2023), 1–17.
     arXiv:1907.09190 (2019).                                                                  [32] Mingyang Song and Mao Zheng. 2024. A Survey of Query Optimization in Large
 [7] Luyu Gao, Xueguang Ma, Jimmy Lin, and Jamie Callan. 2022. Precise Zero-                        Language Models. arXiv preprint arXiv:2412.17558 (2024).
     Shot Dense Retrieval without Relevance Labels. arXiv preprint arXiv:2212.10496            [33] Yixuan Tang and Yi Yang. 2024. Multihop-rag: Benchmarking retrieval-
     (2022).                                                                                        augmented generation for multi-hop queries. arXiv preprint arXiv:2401.15391
 [8] In Gim, Guojun Chen, Seung-seob Lee, Nikhil Sarda, Anurag Khandelwal, and Lin                  (2024).
     Zhong. 2024. Prompt cache: Modular attention reuse for low-latency inference.             [34] Liang Wang, Nan Yang, and Furu Wei. 2023. Query2doc: Query expansion with
     Proceedings of Machine Learning and Systems 6 (2024), 325–338.                                 large language models. arXiv preprint arXiv:2303.07678 (2023).
 [9] Michael Heilman and Noah A. Smith. 2009. Ranking Automatically Generated                  [35] Xiaohua Wang, Zhenghua Wang, Xuan Gao, Feiran Zhang, Yixin Wu, Zhibo Xu,
     Questions as a Shared Task. In Proceedings of the AIED Workshop on Question                    Tianyuan Shi, Zhengyuan Wang, Shizheng Li, Qi Qian, et al. 2024. Searching
     Generation. Brighton, UK.                                                                      for best practices in retrieval-augmented generation. In Proceedings of the 2024
[10] Michael Heilman and Noah A. Smith. 2010. Good Question! Statistical Ranking                    Conference on Empirical Methods in Natural Language Processing. 17716–17736.
     for Question Generation. In Proceedings of the North American Chapter of the              [36] Shangyu Wu, Ying Xiong, Yufei Cui, Haolun Wu, Can Chen, Ye Yuan, Lianming
     Association for Computational Linguistics (NAACL). Los Angeles, CA.                            Huang, Xue Liu, Tei-Wei Kuo, Nan Guan, et al. 2024. Retrieval-augmented gener-
[11] Piotr Indyk and Rajeev Motwani. 1998. Approximate nearest neighbors: towards                   ation for natural language processing: A survey. arXiv preprint arXiv:2407.13193
     removing the curse of dimensionality. In Proceedings of the thirtieth annual ACM               (2024).
     symposium on Theory of computing. 604–613.                                                [37] Lee Xiong, Chenyan Xiong, Ye Li, Kwok-Fung Tang, Jialin Liu, Paul Bennett,
[12] Mathew Jacob, Erik Lindgren, Matei Zaharia, Michael Carbin, Omar Khattab,                      Junaid Ahmed, and Arnold Overwijk. 2020. Approximate nearest neighbor nega-
     and Andrew Drozdov. 2024. Drowning in Documents: Consequences of Scaling                       tive contrastive learning for dense text retrieval. arXiv preprint arXiv:2007.00808
     Reranker Inference. arXiv preprint arXiv:2411.11767 (2024).                                    (2020).
[13] Ziyan Jiang, Xueguang Ma, and Wenhu Chen. 2024. Longrag: Enhancing retrieval-             [38] Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William W Cohen, Ruslan
     augmented generation with long-context llms. arXiv preprint arXiv:2406.15319                   Salakhutdinov, and Christopher D Manning. 2018. HotpotQA: A dataset for di-
     (2024).                                                                                        verse, explainable multi-hop question answering. arXiv preprint arXiv:1809.09600
[14] Mandar Joshi, Eunsol Choi, Daniel S Weld, and Luke Zettlemoyer. 2017. Triviaqa:                (2018).
     A large scale distantly supervised challenge dataset for reading comprehension.           [39] Hamed Zamani, Michael Bendersky, Donald Metzler, Honglei Zhuang, and Xu-
     arXiv preprint arXiv:1705.03551 (2017).                                                        anhui Wang. 2022. Stochastic retrieval-conditioned reranking. In Proceedings of
[15] Rajat Khanda. 2024. Agentic AI-Driven Technical Troubleshooting for Enterprise                 the 2022 ACM SIGIR International Conference on Theory of Information Retrieval.
     Systems: A Novel Weighted Retrieval-Augmented Generation Paradigm. arXiv                       81–91.
     preprint arXiv:2412.12006 (2024).                                                         [40] Penghao Zhao, Hailin Zhang, Qinhan Yu, Zhengren Wang, Yunteng Geng,
[16] Omar Khattab and Matei Zaharia. 2020. Colbert: Efficient and effective passage                 Fangcheng Fu, Ling Yang, Wentao Zhang, and Bin Cui. 2024. Retrieval-augmented
     search via contextualized late interaction over bert. In Proceedings of the 43rd               generation for ai-generated content: A survey. arXiv preprint arXiv:2402.19473
     International ACM SIGIR conference on research and development in Information                  (2024).
     Retrieval. 39–48.                                                                         [41] Yuchen Zhuang, Yue Yu, Kuan Wang, Haotian Sun, and Chao Zhang. 2023. Toolqa:
[17] Tom Kwiatkowski, Jennimaria Palomaki, Olivia Redfield, Michael Collins, Ankur                  A dataset for llm question answering with external tools. Advances in Neural
     Parikh, Chris Alberti, Danielle Epstein, Illia Polosukhin, Jacob Devlin, Kenton                Information Processing Systems 36 (2023), 50117–50143.
     Lee, et al. 2019. Natural questions: a benchmark for question answering research.
     Transactions of the Association for Computational Linguistics 7 (2019), 453–466.
                                                                                          10

