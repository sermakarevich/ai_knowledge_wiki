# SemEval-2025 Task 5: LLMs4Subjects - LLM-based Automated Subject
Source: https://arxiv.org/abs/2504.07199
Kind: pdf
Fetched: 2026-10-17T05:16:17.036339+00:00
Tool: pdftotext
Research-Target: tags: how LLM systems assigned controlled-vocabulary subject tags; which retrieve-then-select designs won, precision/recall numbers, failure modes for rare tags
Topic: rag_and_retrieval

                                          SemEval-2025 Task 5: LLMs4Subjects - LLM-based Automated Subject
                                             Tagging for a National Technical Library’s Open-Access Catalog

                                          Jennifer D’Souza, Sameer Sadruddin, Holger Israel, Mathias Begoin, and Diana Slawig
                                               TIB Leibniz Information Centre for Science and Technology, Hannover, Germany
                                                                     {firstname.lastname}@tib.eu



                                                               Abstract                                dexing, notably ANNIF (https://annif.org/),
                                             We present SemEval-2025 Task 5:
                                                                                                       developed by the National Library of Finland, as
                                             LLMs4Subjects, a shared task on auto-                     a DIY automated subject indexing tool supporting




arXiv:2504.07199v3 [cs.CL] 23 May 2025
                                             mated subject tagging for scientific and                  the training of multiple traditional machine learn-
                                             technical records in English and German using             ing algorithms (Suominen, 2019). ANNIF allows
                                             the GND taxonomy. Participants developed                  users to train models on a chosen subject taxonomy
                                             LLM-based systems to recommend top-k                      and metadata to generate subject headings for new
                                             subjects, evaluated through quantitative metrics          documents. It has performed well on scientific pa-
                                             (precision, recall, F1-score) and qualitative
                                                                                                       pers and books but struggles with older or diverse
                                             assessments by subject specialists. Results
                                             highlight the effectiveness of LLM ensembles,             materials like Q&A pairs or Finnish Wikipedia. Eu-
                                             synthetic data generation, and multilingual               ropean national libraries, including Sweden’s Na-
                                             processing, offering insights into applying               tional Library, the Leibniz Information Centre for
                                             LLMs for digital library classification.                  Economics, and the German National Library, have
                                                                                                       adopted ANNIF. Supporting multiple languages
                                         1   Introduction
                                                                                                       and vocabularies, it offers command-line, web, and
                                         Subject classification within library systems in-             REST API interfaces, demonstrating the adaptabil-
                                         volves organizing books and resources based on                ity required for effective subject classification.
                                         their content and subject matter to facilitate easy re-          With these insights, as a SemEval 2025 shared
                                         trieval and access. Automated methods for classify-           task, we organized Task 5 — LLMs4Subjects — to
                                         ing scientific texts include Springer Nature’s CSO            explore the untapped potential of LLMs for subject
                                         classifier (Salatino et al., 2019), which uses syn-           classification and tagging. The task was defined on
                                         tactic and semantic analysis to categorize papers             the catalog of the TIB – Leibniz Information Centre
                                         based on the Computer Science Ontology (CSO)                  for Science and Technology, Germany’s national
                                         using abstracts, titles, and keywords. Other ap-              library for science and technology. Its catalog,
                                         proaches have utilized citation metadata for classifi-        TIBKAT, holds 5.7 million records (as of March
                                         cation (Mahdi and Joorabchi, 2011), while research            2025), including bibliographic data and metadata
                                         like New Mexico State University’s application of             from freely available electronic collections. A sub-
                                         topic modeling on digital news releases (Glowacka-            set of around 100,000 records is available as open
                                         Musial, 2022) demonstrates the diversity of tech-             access, and the task focused on this subset. The
                                         niques. Methods range from embeddings (Buscaldi               collection includes various record types such as
                                         et al., 2017; Rǔžička and Sojka, 2021) and deep             technical reports, publications, and books, primar-
                                         learning (Ahanger and Wani, 2022) to citation anal-           ily in English and German. Regardless of full-text
                                         ysis (Small et al., 2014) and topic modeling (Bolelli         language, records are consistently annotated us-
                                         et al., 2009; Griffiths and Steyvers, 2004). Thus,            ing subject terms from the Gemeinsame Normdatei
                                         while the use of NLP in digital library subject clas-         (GND), the integrated authority file and subject tax-
                                         sification is well-established (Gooding et al., 2019),        onomy used in the German library system. LLMs
                                         the potential for leveraging Large Language Mod-              offer promising opportunities for subject classifi-
                                         els (LLMs) for their extensive knowledge represen-            cation through their ability to process natural lan-
                                         tation remains largely unexplored.                            guage at scale and capture the nuances of complex,
                                            Several open-source toolkits integrate machine             interdisciplinary topics. This can significantly im-
                                         learning (ML) and NLP for automated subject in-               prove the accuracy and efficiency of organizing

                                                                                                   1
large collections, enhancing the accessibility and           The GND Taxonomy. The Gemeinsame Norm-
discoverability of information. The solutions devel-         datei1 (GND, German for “integrated authority
oped in this task serve as a benchmark for applying          file”) is an international authority file used primar-
LLMs in digital library systems, fostering innova-           ily by German-speaking library systems to catalog
tion and setting new standards in the field. More-           and link information on topics, organizations, peo-
over, the task aligns with the goals of the SemEval          ple, and works. It is publicly available for down-
series by evaluating a novel application of computa-         load2 in various formats under a CC0 license. The
tional semantics essential for effective information         GND’s records specifically cover entities such as
organization and retrieval.                                  persons, corporate bodies, conferences, geographic
   While the shared task focused on practical sys-           locations, subject headings, and works, relevant to
tems development, it was also driven by the follow-          cultural and scientific collections.
ing four research questions. RQ1 Multilingual vs.               For the LLMs4Subjects shared task, only the
Monolingual Models in Subject Tagging: How do                GND subject heading (Sachbegriff) records are of
multilingual pre-trained models compare to mono-             interest. Since accessing the GND for the first
lingual models in bilingual subject tagging tasks?,          time for new users can be overwhelming, for the
RQ2 Effect of Training Data Size and Diversity:              convenience of our participants, we have created a
How does the size and diversity of training data             how-to guide to download the latest GND file.
affect LLM performance in subject tagging?, RQ3
Role of Augmented Generation: How impactful                  3       Source Dataset
are RAG approaches versus finetuning?, and RQ4               We queried the TIBKAT service to restrict its
Efficiency of Language Models: How effective are             metadata to records containing abstracts and
small versus large LMs in performing the task?               GND subject indexing. The query is fully
   A key observation from the systems submitted              reproducible via this persistent search link. It
to this shared task is that the advantages of LLMs           returned 189,665 records at the time of dataset
over traditional machine learning algorithms for             creation. The TIB open-access catalog spans nine
subject indexing remain debatable (Kluge and Käh-            media types: Book (136,434), Thesis (31,859),
ler, 2024). While the first iteration of this shared         Conference (12,212), Report (6,711), Article
task brings this question to light, to further explore       (2,080), Collection (188), AudioVisualDocument
the possibilities offered by LLMs, we will reorga-           (167), Periodical (57), and Chapter (11), detailed
nize the LLMs4Subjects shared task a second time             in Appendix A. Using the langdetect3 Python
and this time with a theme to build solutions based          library, we identified 48 languages. The top five
on energy- and compute-efficient LLMs.                       were German (108,637), English (76,735), French
                                                             (1,741), Indonesian (945), and Spanish (311).4
2   Background                                               For the official shared task corpus, we retained
                                                             only records in German and English and excluded
About TIB. TIB – the Leibniz Information Cen-                the four least represented media types, resulting
tre for Science and Technology and University Li-            in a dataset of 123,589 records. The excluded
brary – promotes free access to knowledge, infor-            data is available as supplementary data. The
mation sharing, and open scientific publications             final shared task dataset is available at: https:
and data. As Germany’s national library for science          //github.com/jd-coderepos/llms4subjects/
and technology, including Architecture, Chemistry,           tree/main/shared-task-datasets.
Computer Science, Mathematics, and Physics, it
maintains a globally unique collection, including            3.1      How are subject annotations obtained?
audiovisual media and research data.                         Subject annotations in the TIB catalog are
About the TIBKAT Open-access Subset. A sub-                  continuously created by a dedicated team of
set of TIB’s collection—including bibliographic                  1
                                                                   https://www.dnb.de/EN/gnd
data in science and technology from its library cata-            2
                                                                   The GND is available for download at https:
log (TIBKAT Data), metadata from freely available            //www.dnb.de/EN/Professionell/Metadatendienste/
electronic collections, and metadata with thumb-             Datenbezug/Gesamtabzuege/gesamtabzuege_node.html.
                                                                 3
nails from the TIB AV-Portal—is made available                     https://pypi.org/project/langdetect/
                                                                 4
                                                                   Reflecting the real-world nature of the corpus, many
under the CC0 1.0 Universal Public Domain Dedi-              records contain mixed-language content and are not reliably
cation, allowing unrestricted use. More here.                classifiable under a single language.


                                                         2
      statistics          lang    Article        Book                 Conference     Report          Thesis
                          en      1,042/253      26,966/17,669        3,619/2,840    1,275/896       3,452/2,506
      num. records
                          de      6/5            33,401/12,528        2,210/717      1,507/761       8,459/3,727
      num. subjects       en      (3/4, 7/6)     (3/3, 39/26)         (3/3, 14/16)   (3/3, 12/13)    (4/4, 20/19)
      (avg, max)          de      (3/3, 8/7)     (3/3, 27/25)         (3/4, 17/16)   (3/3, 15/15)    (4/4, 20/19)

        Table 1: Train dataset statistics (all-subjects/tib-core collections) for the LLMs4Subjects shared task.

17 expert subject specialists covering 28 disci-               able in the shared task repository. Participants also
plines—including Architecture, Chemistry, Electri-             received the accompanying GND subject taxon-
cal Engineering, Mathematics, Traffic Engineering,             omy,6 which included 204,739 subjects, with cover-
and others—ensuring broad and expert-driven sub-               age and distribution frequencies published online.
ject classification.                                              Due to the large dataset size (>100,000 records),
   In libraries, content is typically described using          participants could opt for a smaller subset focused
controlled vocabularies. In Germany, the GND is                on TIB’s core subject classification.
used for cataloging literature. In addition to de-             tib-core.7 This subset includes only records an-
scriptive cataloging (e.g., author, title, year, pub-          notated with at least one GND subject from the
lisher), subject cataloging is performed by subject            so-called TIB core domains. It contains 41,902
librarians. Based on the title, abstract, and full text,       training and 6,980 development records across 14
librarians assign appropriate GND keywords to de-              domains: Architecture (arc), Civil Engineering
scribe the content as precisely as possible. This              (bau), Mining (ber), Chemistry (che), Chemical
collaborative work is carried out across various               Engineering (cet), Electrical Engineering (elt), Ma-
libraries and national library networks.                       terials Science (fer), Information Technology (inf),
   With TIB adding around 15,000 new titles each               Mathematics (mat), Mechanical Engineering (mas),
month, subject cataloging is a labor-intensive                 Medical Technology (med), Physics (phy), Engi-
task. Integrating AI-driven solutions—especially               neering (tec), and Traffic Engineering (ver). A
LLMs—can significantly boost efficiency, partially             refined GND subject taxonomy8 with 79,427 sub-
automate workflows, and improve usability, all                 jects accompanied this dataset, along with subject
while maintaining cataloging quality. Such innova-             coverage and frequency distributions.
tions are key to modernizing information manage-                  Participants could choose between the all-
ment and supporting research at scale.                         subjects dataset for comprehensive indexing, the
                                                               tib-core dataset for a more focused classification
4     Shared Task Description and Dataset                      task, or even attempt both.
The LLMs4Subjects shared task challenged partic-               4.2    Dataset Format and Statistics
ipants to develop LLM-based systems for recom-
                                                               Both datasets were released in JSON-LD for-
mending relevant subjects from the GND taxonomy
                                                               mat and include metadata such as title, type, ab-
to annotate TIB technical records. Given a record’s
                                                               stract, and authors. The key attribute for the task,
title and abstract as input, systems were expected
                                                               dcterms:subject, holds the GND subject head-
to generate a customizable top-k ranked list of rel-
                                                               ings assigned to each record. Example records are
evant GND subjects. Since the dataset included
                                                               available in English here and in German here. Ta-
records in both English and German, systems were
                                                               ble 1 provides a detailed dataset breakdown. Books
required to support bilingual semantic processing.
                                                               were the most common record type in both lan-
The task was defined over two dataset collections.
                                                               guage collections, with each record annotated with
4.1     Dataset Collections                                    an average of 3 to 7 subjects.
all-subjects.5 This dataset comprises the full                    6
                                                                    https://github.com/jd-coderepos/
TIBKAT open-source collection, with predefined                 llms4subjects/blob/main/shared-task-datasets/
                                                               GND/dataset/GND-Subjects-all.json
splits: 81,937 records for training and 13,666 for                7
                                                                    https://github.com/jd-coderepos/
development. A detailed dataset overview is avail-             llms4subjects/tree/main/shared-task-datasets/
                                                               TIBKAT/tib-core-subjects
   5                                                              8
     https://github.com/jd-coderepos/                               https://github.com/jd-coderepos/
llms4subjects/tree/main/shared-task-datasets/                  llms4subjects/blob/main/shared-task-datasets/
TIBKAT/all-subjects                                            GND/dataset/GND-Subjects-tib-core.json


                                                           3
5       Task Setup                                         (Chen et al., 2024) maps LLM-generated free key-
                                                           words to controlled GND subject terms via nearest
The shared task offered multiple communica-
                                                           neighbor search. 3) Summarize – Predictions from
tion channels: a dedicated website,9 a Google
                                                           the LLM ensemble are aggregated, with similarity
Group for FAQs, and direct email support
                                                           scores summed and normalized into a confidence-
(llms4subjects@gmail.com). The organizing team
                                                           based score. 4) Rank – A new LLM, Llama-3.1-
included two Computer Scientists and three TIB
                                                           8B-Instruct (2024) assesses relevance of each pre-
subject specialists who supported participants
                                                           dicted term on a 0-10 scale, refining rankings be-
throughout. The task timeline spanned four months,
                                                           yond frequency-based measures. And 5) Combine
from October 2024 to January 2025. A Declaration
                                                           – Ensemble and relevance scores are weighted and
of Interest for Participation (DIP) survey initially
                                                           combined to optimize subject ranking.
recorded 33 teams; of these, 14 teams submitted
                                                           3. DUTIR831 (Tian et al., 2025b) The key steps
system outputs, and 12 also contributed system de-
                                                           of this system are: 1) Data Synthesis and Filter-
scription papers to the SemEval workshop. The
                                                           ing – The Qwen2.5-72B-Instruct LLM is used to
next section summarizes their approaches.
                                                           generate synthetic data to expand training sets by
6       Shared Task Participant Systems                    selecting related subject terms and creating titles
                                                           and abstracts. The LLM is then applied to filter
The participant systems are described with a focus         low-quality samples based on coherence and rel-
on their key methodological contributions. Teams           evance. 2) GND Knowledge Distillation – The
are listed in alphabetical order of their names. An        LLM is then finetuned on GND subject collections
overview of the systems is provided in Table 2.            improves its understanding of subject hierarchies
1. Annif (Suominen et al., 2025) The key ideas             and relationships. 3) Supervised Fine-Tuning
in this system’s subject tagging approach were:            and Preference Optimization – LoRA-based (Hu
1) Traditional extreme multi-label text clas-              et al., 2022) fine-tuning on TIBKAT data is com-
sification (XMTC) implemented in the Annif                 bined with Direct Preference Optimization (DPO)
toolkit (2022) – Using Omikuji Bonsai (Khanda-             (Rafailov et al., 2023) to align model outputs with
gale et al., 2020), a tree-based machine learning          human-like subject assignments. 4) Subject Term
approach; MLLM (Maui-like (Medelyan, 2009)                 Generation – A multi-sampling ranking strategy
Lexical Matching), a lexical matching algorithm;           improves diversity, LLM-based keyword extrac-
and XTransformer, a transformer-based classifica-          tion selects high-confidence terms, and BGE-M3
tion model (Yu et al., 2022) for XMTC. 2) En-              (2024) embedding-based vector retrieval adds miss-
semble Models – Combining individual classifiers           ing terms to ensure 50 subject labels per record.
into simple averaging and neural ensembles to im-          And 5) Re-Ranking for Final Selection – Subject
prove predictions. 3) LLM-Assisted Translation             terms from multiple sources are re-ranked using
– Using the Llama-3.1-8B-Instruct LLM (2024) to            LLMs to prioritize the most relevant terms, improv-
translate bibliographic records and subject vocabu-        ing recall and ranking consistency.
laries into English and German. 4) Synthetic Data          4. Homa (Bayrami Asl Tekanlou et al., 2025) Sub-
Generation – Expanding training data with the              ject tagging is tackled using retrieval-augmented
same LLM by generating new records with modi-              generation (RAG) (Lewis et al., 2020) to match
fied subject labels. And 5) Multilingual Merging           TIBKAT records with GND subjects leveraging the
– Combining monolingual predictions to form a              OntoAligner toolkit (Giglou et al., 2025). The key
multilingual ensemble, improving overall perfor-           methods steps are: 1) Multi-Level Data Repre-
mance.                                                     sentation – Records are represented at three levels:
2. DNB-AI-Project (Kluge and Kähler, 2025)                 title-based, contextual (including metadata), and
This was an LLM-driven ensemble approach which             hierarchical (parent-level relationships) to improve
achieved top qualitative scores without fine-tuning        subject mapping. 2) Retrieval with Embeddings
and few-shot prompting. Key steps included: 1)             – Nomic-AI embeddings (Nussbaum et al., 2024)
LLM Ensemble for Keyword Generation – Mul-                 are used to retrieve the top-k relevant subjects by
tiple off-the-shelf LLMs use few-shot prompting            computing cosine similarity between records and
with 8-12 examples to improve recall and preci-            subject embeddings. 3) LLM-Assisted Subject Se-
sion. 2) Map – A BGE-M3 embedding model                    lection – Qwen2.5-0.5B-Instruct LLM (Yang et al.,
    9
        https://sites.google.com/view/llms4subjects/       2024) assesses retrieved subjects, verifying rele-

                                                       4
  Team          Method                                       LLMs Used                            Ranking
  Annif         LLM-based synthetic data generation          Llama-3.1-8B-Instruct                1st all-subjects, 2nd tib-
                and XMTC traditional classifier models                                            core, 4th qualitative
                ensemble
  DNB-AI        Few-shot prompting to an LLM ensem-          Llama-3.2-3B-Instruct,      Llama-   4th all-subjects, N/A tib-
                ble                                          3.1-70B-Instruct, Mistral-7B-v0.1,   core, 1st qualitative
                                                             Mixtral-8x7B-Instruct-v0.1,
                                                             OpenHermes-2.5-Mistral-7B,
                                                             Teuken-7B-instruct-research-v0.4,
                                                             LLama-3.1-8B-Instruct
  DUTIR831      Synthetic data generation, GND knowl-        Qwen2.5-72B-Instruct                 2nd all-subjects, 4th tib-
                edge distillation, and supervised finetun-                                        core, 2nd qualitative
                ing
  Homa          RAG-based ranking and retriever fine-        Qwen2.5-0.5B                         N/A all-subjects, 10th
                tuning                                                                            tib-core, 10th qualita-
                                                                                                  tive
  Jim           BERT model ensemble                          German      BERT,     Multilingual   7th all-subjects, N/A tib-
                                                             cased/uncased, ModernBERT base       core, 5th qualitative
  LA²I²F        Transfer of concepts from similar docu-      Llama-3.1-8B as baseline, all-       6th all-subjects, 3rd tib-
                ments to target and concept similarity to    mpnet-base-v2 Sentence Trans-        core, 8th qualitative
                target document                              former
  last_minute   Subjects are ranked, then re-ranked with     stella-en-400M-v5,        granite-   N/A all-subjects, 9th tib-
                embeddings, and refined with an LLM          embedding-125m-english, Llama-       core, 11th qualitative
                                                             3.2-1B
  NBF           Finetuned embeddings using Burst At-         all-mpnet-base-v2, german-roberta    9th all-subjects, N/A tib-
                tention and multi-layer perceptron                                                core, 9th qualitative
  RUC Team      Retrieves pre-indexed similar records        Arctic-Embed 2.0, Llama-8B, Chat     3rd all-subjects, 1st tib-
                and uses their subject tags as candidates    GLM 4 (130B)                         core, 3rd qualitative
  silp_nlp      Multilingual sentence transformer-based      jina-embeddings-v3-559M,             11th all-subjects, 6th tib-
                embedding similarity                         distiluse-base-multilingual-cased-   core, N/A qualitative
                                                             v2
  TartuNLP      Bi-encoder candidate subject retrieval,      multilingual-e5-large-instruct,      8th all-subjects, 7th tib-
                and finetuned cross-encoder re-ranking       mdeberta-v3-base                     core, 7th qualitative
                model
  YNU-HPCC      Combines Sentence-BERT with con-             distilroberta, minilm, mpnet         10th all-subjects, 8th tib-
                trastive learning                                                                 core, 12th qualitative

Table 2: Overview of teams, methods, LLMs used, and rankings from quantitative scores over the two dataset
collections and from the qualitative evaluations. The full leaderboard is released on our shared task website.


vance in a RAG-based ranking framework. And 4)                    ontology concepts (ontological reasoning), combin-
Fine-Tuning with Contrastive Learning – The                       ing both for optimal subject tagging. The key steps
retriever is fine-tuned using contrastive learning,               are: 1) Embedding-Based Retrieval – MPNet sen-
training on positive and negative record-subject                  tence embeddings (Reimers and Gurevych, 2019)
pairs to improve distinction between relevant and                 are used to represent documents and GND sub-
irrelevant subjects.                                              jects in a shared vector space, enabling similarity-
5. Jim (Hahn, 2025) The key method steps of this                  based matching. 2) Analogical Reasoning for
system are: 1) Multilingual BERT Ensemble –                       Subject Transfer – The system identifies semanti-
The system uses an ensemble of four BERT models                   cally similar training documents and transfers their
(two multilingual m1 & m2, one German-only, one                   human-assigned subject labels to the target doc-
English-only). 2) Fine-Tuning on TIBKAT and                       ument. 3) Ontology-Based Subject Matching –
GND Data – The models are finetuned on TIBKAT                     GND subjects are embedded and matched to docu-
records paired with GND subject labels, leverag-                  ments based on semantic closeness, retrieving the
ing the AutoTrain framework (Thakur, 2024) for                    most conceptually relevant subjects. And 4) Fi-
efficient optimization. 3) Ensemble-Based Infer-                  nal Fusion and Re-Ranking – Predictions from
ence – Subject predictions are ranked by summing                  both methods are merged and ranked by similarity,
confidence scores across models.                                  ensuring complementary information is integrated.

6. LA2 I2 F (Salfinger et al., 2025) The system                   7. last_minute (Sarlak and Ansari, 2025) The sys-
retrieves subjects based on document similarity                   tem followed a rank, rerank, and refine approach
(analogical reasoning) and semantic similarity with               using contextual vector embeddings stored in the

                                                              5
Milvus vector database for efficient retrieval. The          on cosine similarity. It employs JinaAi/jina-
key steps are: 1) Finetuned Embedding Model –                embeddings-v3 (Sturua et al., 2024), a novel mul-
The stella-en-400M-v5 model (Zhang et al., 2024)             tilingual model supporting 89 languages, to pro-
is finetuned on the training data with Multiple Neg-         cess both en and de text. Performance was com-
atives Ranking Loss (Henderson et al., 2017). 2)             pared against distiluse sentence transformers, with
Re-Ranking with a Cross-Encoder Model – A                    JinaAi embeddings achieving superior results.
granite-embedding-125m model (Granite Embed-                 11. TartuNLP (Dorkin and Sirts, 2025) The sys-
ding Team, 2024) re-ranks the top 100 retrieved              tem first retrieves a coarse set of candidate subjects
subject tags from the prior step, refining predictions       using a bi-encoder, viz. multilingual-e5-large-
before LLM processing. And 3) LLM Refinement                 instruct (Wang et al., 2024), then refines the se-
– The Llama-3.2-1B LLM (2024) evaluates and se-              lection with a cross-encoder re-ranking model,
lects the top 50 most relevant subject tags from the         viz. mdeberta-v3-base model (He et al.), finetuned
re-ranked list using prompt-based filtering.                 on the task dataset. The key insight being the two-
8. NBF (Islam et al., 2025) The system introduces            stage approach nearly doubles recall compared to
the use of Burst Attention (Sun et al., 2024), a             using the bi-encoder alone, confirming the cross-
lightweight self-attention mechanism that treats             encoder re-ranking’s impact on performance.
each embedding dimension as a token, capturing               12. YNU-HPCC (Mao et al., 2025) The system
inter-dimensional dependencies to enhance subject            fine-tuned multilingual sentence-BERT models,
retrieval. The methodology consists of four key              such as paraphrase-multilingual-MiniLM, -mpnet,
steps. 1) Sentence Transformer Embeddings                    and mpnet-base, using contrastive loss, to improve
(2019): Articles and GND subjects are embedded               semantic alignment between the records and sub-
using all-mpnet-base-v2 for en and german-roberta-           jects. Key was their Balanced Positive-Negative
sentence-transformer-v2 for de, aligning them in             Sampling – Two strategies were tested: multi-
a shared space. 2) Margin-Based Retrieval with               label sampling, aggregating all true labels per doc-
BurstAttention: The model is trained with a                  ument, and single-label sampling, constructing 1:1
margin-based ranking loss, leveraging BurstAtten-            positive-negative pairs to improve classification.
tion to refine embeddings by bringing relevant sub-             The shared task attracted a diverse range of
jects closer and pushing irrelevant ones away. 3)            systems. A review of the 12 submissions re-
Feed-Forward MLP for Refinement: A multi-                    vealed unique methodological contributions, in-
layer perceptron (MLP) further refines embeddings            cluding Burst Attention (Islam et al., 2025), analog-
to improve subject retrieval accuracy. 4) Top-k              ical/ontological reasoning (Salfinger et al., 2025),
Search: At inference, cosine similarity between              the use of toolkits like Annif (2022) (Suominen
article and subject embeddings is computed, select-          et al., 2025) and OntoAligner (2025) (Bayrami
ing the top-k closest subjects as final predictions.         Asl Tekanlou et al., 2025), and multi-stage prompt
9. RUC Team (Tian et al., 2025a) This team                   engineering. Some teams (Tian et al., 2025a; Singh
used a retrieval-based method, prioritizing accu-            et al., 2025) also evaluated newer embedding mod-
racy, speed, and scalability over heavy LLM infer-           els such as Arctic-Embed and JinAI. As shown in
ence. Key steps are: 1) Cross-Lingual Embed-                 Table 2, top-performing systems went beyond stan-
dings for Retrieval – Uses Arctic-Embed 2.0 (Yu              dard sentence transformer embeddings (2019). Key
et al., 2024), a multilingual embedding model, to            strategies among the leading teams—Annif (Suomi-
match documents across English and German in                 nen et al., 2025), DNB-AI (Kluge and Kähler,
a shared semantic space. 2) Vector-Based Near-               2025), DUTIR831 (Tian et al., 2025b), RUC Team
est Neighbor Search – Computes inner product                 (Tian et al., 2025a), and Jim (Hahn, 2025)—in-
similarities between document embeddings using               cluded: (1) model ensembles, (2) synthetic train-
Faiss indexing to efficiently retrieve the most rele-        ing data generation, and (3) multilingual language
vant records. And 3) Ranking Relevant Subject                models, the latter being common across submis-
Terms – Merges and re-ranks candidate subjects               sions. Notably, DUTIR831 and RUC Team de-
based on document similarity, term position, and             ployed very large LLMs—Qwen2.5-72B-Instruct
term occurrence in the title/abstract.                       and ChatGLM 4 (130B)—while others used mod-
10. silp_nlp (Singh et al., 2025) This system uti-           els with 8B or fewer parameters.
lizes sentence transformer embeddings (2019)                    In the next section, we present the leaderboard
for titles and abstracts, retrieving subjects based          results for the shared task.

                                                         6
                         all-subjects                                                         tib-core
 Team Name      P@5      R@5      P@10     R@10      Ov. R@k       Team Name       P@5     R@5      P@10       R@10     Ov. R@k
 Annif           0.26    0.49      0.16     0.57        0.63       RUC Team        0.25     0.48     0.16        0.57    0.66
 DUTIR831        0.26    0.48      0.15     0.56         0.6       Annif           0.23     0.48     0.14        0.54    0.59
 RUC Team        0.23    0.44      0.14     0.52        0.59       LA2 I2 F        0.2      0.41     0.13        0.49    0.58
 DNB-AI          0.25    0.47      0.15     0.54        0.56       DUTIR831        0.23     0.49     0.13        0.54    0.56
 icip             0.2    0.39      0.12     0.46        0.53       icip            0.17     0.37      0.1        0.44     0.5
 LA2 I2 F        0.17    0.34      0.11     0.41        0.48       silp_nlp        0.16     0.34     0.11        0.42    0.49
 Jim             0.18    0.34      0.11     0.41        0.47       TartuNLP        0.14      0.3     0.09        0.36     0.4
 TartuNLP        0.13    0.27      0.08     0.33        0.38       YNU-HPCC        0.05     0.12     0.03        0.16    0.23
 NBF             0.08    0.17      0.06     0.23        0.32       last_minute     0.02     0.05     0.02        0.08    0.21
 YNU-HPCC        0.04    0.09      0.03     0.12        0.17       Homa            0.08     0.15     0.05        0.18     0.2
 silp_nlp        0.05    0.08      0.03     0.11        0.13       TSOTSALAB       0.02     0.04     0.01        0.05    0.07
 Homa              -       -         -        -           -        NBF               -        -        -           -       -
 TSOTSALAB         -       -         -        -           -        DNB-AI            -        -        -           -       -
 last_minute       -       -         -        -           -        Jim               -        -        -           -       -

Table 3: Quantitative performance comparisons for all-subjects and tib-core datasets. The ‘Ov. R@k’ column
represents the average recall across k = 5, 10, ..., 45, 50.




                (a) Recall@5 results for all-subjects and tib-core datasets based on the record-type ablation.




               (b) Precision@5 results for all-subjects and tib-core datasets based on the record-type ablation.

Figure 1: K@5 Results on the record type ablation. A - article, B - book, C - conference, R - report, and T - thesis.
On the x-axis, teams are listed in alphabetical order of names.




                 (a) Recall@5 results for all-subjects and tib-core datasets based on the language ablation.




                (b) Precision@5 results for all-subjects and tib-core datasets based on the language ablation.

 Figure 2: K@5 Results on the language ablation. On the x-axis, teams are listed in alphabetical order of names.




                                                               7
7     Shared Task Leaderboard Results                        A caveat here is that our precision score would
                                                             never amount to one and heavily penalizes actual
In this shared task, we provided two leaderboards:
                                                             system performance.12 Despite this, they were in-
1) quantitative results and 2) qualitative results.
                                                             cluded to provide a comparison. The top three
Quantitative Metrics. System performance was
                                                             teams based on average recall for all-subjects were
evaluated using average precision@k, recall@k,
                                                             Annif, DUTIR831, and RUC Team, while for tib-
and F1-score@k at multiple cutoffs (k = 5, 10,
                                                             core, the top three were RUC Team, Annif, and
15, ..., 50). These metrics were chosen as sub-
                                                             LA2 I2 F. Notably, the top-performing teams on all-
ject tagging was treated as a bag-of-words among
                                                             subjects maintained strong rankings on tib-core,
applicable subjects, making precision, recall, and
                                                             with DUTIR831 placing fourth. LA2 I2 F, ranking
F1-score more suitable. Given the dataset struc-
                                                             third on tib-core, appeared more effective on the
ture of the LLMs4Subjects shared task, evaluation
                                                             smaller subjects taxonomy of tib-core.
scores were released at varying levels of granular-
                                                                At the record-type level (Figure 1a), most sys-
ity: (1) language-level, separately for en and de, (2)
                                                             tems achieved high recall@5 for articles in both
record-level, across five types of technical records,
                                                             collections, while books, conference papers, and re-
and (3) combined language and record-levels, of-
                                                             ports showed similar performance. The weakest re-
fering a comprehensive performance breakdown.
                                                             sults were observed for theses. For the top teams on
This approach provided deeper insights into system
                                                             all-subjects (Annif, DUTIR831, and RUC Team),
performance and facilitated detailed discussions in
                                                             precision scores across record types were similar
the task overview and system description papers.
                                                             (Figure 1b). RUC Team demonstrated consistently
To ensure transparency, the shared task evaluation
                                                             high precision on articles in both collections. On
script was publicly released.10
                                                             tib-core, LA2 I2 F’s boost to third place stemmed
Qualitative Metrics. To assess system-generated
                                                             from its high precision on articles—second only
results in real-world scenarios, a qualitative evalua-
                                                             to RUC—despite comparable recall scores to other
tion was conducted over three weeks. TIB subject
                                                             teams. At the language level, results from both re-
specialists manually reviewed 122 test records com-
                                                             call (Figure 2a) and precision (Figure 2b) showed
mon to both all-subjects and tib-core, sampling 10
                                                             no significant difference between processing de or
records from each of 14 subject classifications. The
                                                             en records across all teams. The only consistent
top 20 GND codes from teams’ submissions were
                                                             variation was that RUC Team performed slightly
extracted, and subject librarians labeled them as Y
                                                             better on de records, while LA2 I2 F for en records.
(correct), I (irrelevant but technically correct), or
N/Blank (incorrect). Two evaluation criteria were            7.2    Qualitative Evaluations
used: case 1 - treating both Y and I as correct, and
case 2 - considering only Y. Results were summa-             We now turn to the qualitative manual evaluations
rized using average P@20, R@20, and F1@20.                   from the shared task’s evaluation phase.
   Detailed results leaderboards are released on the            Table 4 shows results for both qualitative evalua-
shared task website.11                                       tion cases. Based on subject librarian assessments,
                                                             both Y (correct) and I (irrelevant but technically
7.1    Quantitative Evaluations                              correct) labels were counted as correct in case 1,
The primary evaluation metric was recall, with the           while only Y was considered correct in case 2. The
overall leaderboard ranking based on average recall          top 4 teams ranked consistently across both cases,
scores across k values from 5 to 50. For practical           with minor changes among the remaining teams.
use by subject specialists, systems should predict           Case 1 accounts for situations where models pre-
relevant subjects at lower k values, ideally between         dicted multiple semantically similar subjects as
5 and 10, with a maximum of 20. Table 3 presents             top-ranked, leading to generally higher precision
the results for both collections: all-subjects and           scores. However, in practice, it is preferred that
tib-core. The top teams consistently predicted over            12
                                                                  Precision@k was computed as the number of correct
half of the subject annotations in both collections.         predictions among the top-k, divided by k. Since TIBKAT
                                                             records contain on average around 5 true GND subjects, this
  10
     https://github.com/jd-coderepos/                        limits how high precision can go at larger k. For example,
llms4subjects/blob/main/shared-task-eval-script/             even if a system perfectly predicts all 5 true subjects, the max-
llms4subjects-evaluation.py                                  imum possible precision at k = 10 would still be 0.5, since
  11
     https://sites.google.com/view/llms4subjects/            at most 5 out of 10 predictions can be correct. Therefore, for
team-results-leaderboard                                     higher values of k, precision will necessarily be less than 1.


                                                         8
                    qualitative eval. case 1                                         qualitative eval. case 2
 Team Name        P@5     R@5     P@10         R@10   Ov. R@k     Team Name        P@5     R@5     P@10         R@10   Ov. R@k
 DNB-AI           0.74    0.33     0.65        0.54    0.57       DNB-AI           0.53    0.34     0.41         0.5    0.51
 DUTIR831          0.7    0.31     0.61        0.49    0.53       DUTIR831         0.49    0.32     0.39        0.46    0.49
 RUC Team         0.71    0.28      0.6        0.46    0.52       RUC Team         0.48    0.29     0.38        0.43    0.47
 Annif            0.66    0.28     0.56        0.46     0.5       Annif            0.46     0.3     0.33        0.42    0.45
 TartuNLP         0.63    0.26     0.55        0.44    0.49       Jim               0.4    0.29     0.29        0.39    0.43
 Jim              0.62    0.29      0.5        0.44    0.49       icip             0.39    0.28      0.3         0.4    0.42
 icip             0.57    0.27     0.48        0.43    0.48       TartuNLP          0.4    0.26     0.31        0.38    0.41
 LA2 I2 F         0.52    0.25     0.43        0.39    0.46       LA2 I2 F         0.34    0.25     0.25        0.35    0.4
 NBF              0.44    0.21     0.41        0.37    0.43       NBF              0.23    0.17      0.2        0.28    0.32
 last_minute      0.27    0.15     0.24        0.25    0.29       Homa             0.19    0.15     0.15        0.21    0.22
 Homa              0.3    0.16     0.25        0.26    0.27       last_minute      0.13     0.1     0.11        0.18     0.2
 YNU-HPCC         0.21    0.14     0.18        0.22    0.26       YNU-HPCC         0.12     0.1      0.1        0.16    0.17

Table 4: Qualitative performance comparison across teams for two cases: case 1 — treating both Y and I as correct,
and case 2 — treating only Y as correct. Metrics reported are precision and recall at k. The ‘Ov. R@k’ columns
represent the average recall across k = 5, 10, 15, 20.




Figure 3: Overall qualitative evaluation results w.r.t. metric@5 and averages per metric@k where k = 5, 10, 15, and
20. On the x-axis, teams are listed in ranked order of performance based on average recall@k.




                            (a) Average recall@k scores per domain over k = 5, 10, 15, and 20.




                          (b) Average precision@k scores per domain over k = 5, 10, 15, and 20.

Figure 4: Qualitative results per 14 distinct domains. Acronyms used: Architecture (arc), Chemistry (che), Electrical
Engineering (elt), Material Science (fer), History (his), Computer Science (inf), Linguistics (lin), Literature Studies
(lit), Mathematics (mat), Economics (oek), Physics (phy), Social Sciences (sow), Engineering (tec), and Traffic
Engineering (ver). On the x-axis, teams are listed in alphabetical order of names.




                                                              9
models predict semantically distinct and relevant                     tib-core—each equipped with the respective GND
subjects as top-ranked. Therefore, the remainder of                   subject taxonomies stored in OpenAI’s vector
this section focuses on case 2, where only Y labels                   stores. For each TIBKAT record, the assistants
are treated as correct.                                               embedded the title and abstract and queried the
   The overall results, shown in Figure 3, report                     vector store to retrieve 50 GND subjects.
six metrics: P@5, R@5, F1@5, Avg. P@k, Avg.                              Both assistants followed an identical prompt that
R@k, and Avg. F1@k, with k ranging from 5 to                          defined their role as a subject matter expert in a
20 in the qualitative setting. These results do not                   technical library using the GND taxonomy. The
distinguish between all-subjects and tib-core since                   prompt instructed them to select exactly 50 valid,
the 122 evaluated records were shared across both                     semantically relevant subject tags based on the in-
collections.13 The top teams from the quantitative                    put title and abstract, and return them in a strict
leaderboard (DUTIR831, RUC Team, and Annif)                           JSON format. It also enforced constraints such as
remained among the top four, with the DNB-AI-                         avoiding duplicates and non-matching entries, and
Project emerging as the best-performing system in                     supported bilingual input in German and English.
qualitative evaluations. Here, precision reflected                       Despite using a GPT LLM and a well-structured
true system performance, measuring the proportion                     prompt, the Assistant API presented reliability is-
of predicted subjects marked correct by subject li-                   sues: for some records, the output JSON was incon-
brarians. Recall was adjusted to account for any                      sistent with the schema, or contained improperly
newly identified correct subjects not present in the                  formatted GND codes, requiring repeated runs to
gold standard. DNB-AI-Project stood out for its                       obtain usable results. The Assistant API is still
high precision among the top 20 recalled subjects,                    in beta, and its stability at scale remains uncertain.
employing a purely LLM-based approach with an                         This baseline ranked below participant submissions
ensemble of LLMs and few-shot prompting, re-                          as shown on the leaderboard. These findings high-
quiring no fine-tuning. This supports the premise                     light that while a general-purpose LLM with vector
of the shared task—assessing whether LLMs can                         retrieval and prompt engineering—accessed via
generalize effectively compared to traditional ma-                    the Assistant API interface—offers quick prototyp-
chine learning approaches that rely on extensive                      ing, effective subject tagging requires more spe-
fine-tuning. Among the 14 evaluated domains,                          cialized and robust approaches, as shown by the
Computer Science (inf) consistently had the high-                     top-performing teams.
est average recall (Figure 4a), while Linguistics
(lin) and Literature Studies (lit) showed no predic-                  9        Conclusion
tions from Homa and last_minute. Most teams
struggled with Engineering (tec) and Traffic Engi-                    SemEval-2025 Task 5: LLMs4Subjects presented
neering (ver) records, and Annif and DUTIR831                         the first evaluation of LLMs for GND-based sub-
also exhibited low recall for History (his) and Eco-                  ject indexing in bilingual (German/English) techni-
nomics (oek). In contrast, the DNB-AI-Project and                     cal library records, combining quantitative metrics
RUC Team demonstrated consistent performance                          with expert assessments. The task revealed four
across all domains. Finally, as shown in Figure 4b,                   key takeaways: multilingual models and training
precision did not always align with recall rankings;                  data outperformed monolingual ones (RQ1, RQ2);
the Architecture (arc) domain, however, exhibited                     synthetic data and retrieval-augmented pipelines
the top 2 highest precision among all domains.                        improved performance, underscoring the value
                                                                      of data diversity and system design (RQ3); and
8        Discussion                                                   smaller, well-engineered systems often rivaled
                                                                      large instruction-tuned LLMs, highlighting trade-
To establish a reference point for the                                offs between scale and specialization (RQ4).
LLMs4Subjects shared task, we developed                                  All data, code, and evaluation resources
a baseline system using OpenAI’s GPT-4o                               are openly available at https://github.com/
via the Assistant API.14 Two assistants were                          jd-coderepos/llms4subjects. A second edi-
configured—one for all-subjects and another for                       tion15 of the task is planned, with an emphasis
    13
      The silp_nlp team output was not evaluated qualitatively        on energy- and compute-efficient LLM systems.
as it was submitted after the deadline.
   14                                                                     15
      https://platform.openai.com/docs/                                   https://sites.google.com/view/
api-reference/assistants                                              llms4subjects-germeval/


                                                                 10
Acknowledgments                                                Paul Gooding, Melissa Terras, Linda Berube, Mike Ben-
                                                                 nett, and Richard Hadden. 2019. Subjectifying li-
The SemEval Task-5 LLMs4Subjects shared task,                    brary users to the macroscope using automatic clas-
is jointly supported by the TIB Leibniz Information              sification matching. In Digital Humanities 2019:
Centre for Science and Technology, the SCINEXT                   Annual conference of ADHO (Assoc of Digital Hu-
                                                                 manities Organisations).
project (BMBF, German Federal Ministry of Ed-
ucation and Research, Grant ID: 01lS22070), and                IBM Granite Embedding Team. 2024. Granite embed-
the NFDI4DataScience initiative (DFG, German                     ding models.
Research Foundation, Grant ID: 460234259).                     Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri,
                                                                 Abhinav Pandey, Abhishek Kadian, Ahmad Al-
                                                                 Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten,
References                                                       Alex Vaughan, et al. 2024. The llama 3 herd of mod-
                                                                 els. arXiv preprint arXiv:2407.21783.
Mohammad Munzir Ahanger and M Arif Wani. 2022.
 Novel deep learning approach for scientific literature        Thomas L Griffiths and Mark Steyvers. 2004. Find-
 classification. In 2022 9th International Conference            ing scientific topics. Proceedings of the National
 on Computing for Sustainable Global Development                 academy of Sciences, 101(suppl_1):5228–5235.
 (INDIACom), pages 249–254. IEEE.
                                                               Jim Hahn. 2025. Jim at semeval-2025 task 5: Mul-
Hadi Bayrami Asl Tekanlou, Jafar Razmara, Mahsa                   tilingual bert ensemble. In Proceedings of the
  Sanaei, Mostafa Rahgouy, and Hamed Babaei Giglou.              19th International Workshop on Semantic Evaluation
  2025. Homa at semeval-2025 task 5: Aligning librar-            (SemEval-2025), pages 2378–2383, Vienna, Austria.
  ian records with ontoaligner for subject tagging. In           Association for Computational Linguistics.
  Proceedings of the 19th International Workshop on
  Semantic Evaluation (SemEval-2025), pages 2371–              Pengcheng He, Jianfeng Gao, and Weizhu Chen. De-
  2377, Vienna, Austria. Association for Computa-                bertav3: Improving deberta using electra-style pre-
  tional Linguistics.                                            training with gradient-disentangled embedding shar-
                                                                 ing. In The Eleventh International Conference on
Levent Bolelli, Şeyda Ertekin, and C Lee Giles. 2009.           Learning Representations.
  Topic and trend detection in text collections using
  latent dirichlet allocation. In European conference          Matthew Henderson, Rami Al-Rfou, Brian Strope, Yun-
  on information retrieval, pages 776–780. Springer.             Hsuan Sung, László Lukács, Ruiqi Guo, Sanjiv Ku-
                                                                 mar, Balint Miklos, and Ray Kurzweil. 2017. Effi-
Davide Buscaldi, Simon David Hernandez, and Thierry              cient natural language response suggestion for smart
  Charnois. 2017. Classification of keyphrases from              reply. arXiv preprint arXiv:1705.00652.
  scientific publications using wordnet and word em-
  beddings. In VADOR (Valorisation et Analyse des              Edward J Hu, Yelong Shen, Phillip Wallis, Zeyuan
  Données de la Recherche) 2017.                                 Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang,
                                                                 Weizhu Chen, et al. 2022. Lora: Low-rank adap-
Jianlyu Chen, Shitao Xiao, Peitian Zhang, Kun                    tation of large language models. ICLR, 1(2):3.
   Luo, Defu Lian, and Zheng Liu. 2024. M3-
   embedding: Multi-linguality, multi-functionality,           Baharul Islam, Nasim Ahmad, Ferdous Barbhuiya, and
   multi-granularity text embeddings through self-               Kuntal Dey. 2025. Nbf at semeval-2025 task 5:
   knowledge distillation. In Findings of the Associa-           Light-burst attention enhanced system for multilin-
   tion for Computational Linguistics ACL 2024, pages            gual subject recommendation. In Proceedings of the
   2318–2335.                                                    19th International Workshop on Semantic Evaluation
                                                                 (SemEval-2025), pages 956–961, Vienna, Austria.
Aleksei Dorkin and Kairit Sirts. 2025. Tartunlp at               Association for Computational Linguistics.
  semeval-2025 task 5: Subject tagging as two-stage
  information retrieval. In Proceedings of the 19th            Sujay Khandagale, Han Xiao, and Rohit Babbar.
  International Workshop on Semantic Evaluation                  2020. Bonsai: diverse and shallow trees for ex-
  (SemEval-2025), pages 2414–2419, Vienna, Austria.              treme multi-label classification. Machine Learning,
  Association for Computational Linguistics.                     109(11):2099–2119.

Hamed Babaei Giglou, Jennifer D’Souza, Oliver Karras,          Lisa Kluge and Maximilian Kähler. 2024. Few-shot
  and Sören Auer. 2025. Ontoaligner: A comprehen-                prompting for subject indexing of German medi-
  sive modular and robust python toolkit for ontology            cal book titles. In Proceedings of the 20th Confer-
  alignment.                                                     ence on Natural Language Processing (KONVENS
                                                                 2024), pages 141–148, Vienna, Austria. Association
Monika Glowacka-Musial. 2022. Applying topic mod-                for Computational Linguistics.
 eling for automated creation of descriptive metadata
 for digital collections. Information Technology and           Lisa Kluge and Maximilian Kähler. 2025. Dnb-ai-
 Libraries, 41(2).                                               project at semeval-2025 task 5: An llm-ensemble


                                                          11
  approach for automated subject indexing. In Proceed-             Lauro Snidaro. 2025. La²i²f at semeval-2025 task 5:
  ings of the 19th International Workshop on Semantic              Reasoning in embedding space – fusing analogical
  Evaluation (SemEval-2025), pages 1114–1124, Vi-                  and ontology-based reasoning for document subject
  enna, Austria. Association for Computational Lin-                tagging. In Proceedings of the 19th International
  guistics.                                                        Workshop on Semantic Evaluation (SemEval-2025),
                                                                   pages 2384–2394, Vienna, Austria. Association for
Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio               Computational Linguistics.
  Petroni, Vladimir Karpukhin, Naman Goyal, Hein-
  rich Küttler, Mike Lewis, Wen-tau Yih, Tim Rock-               Zahra Sarlak and Ebrahim Ansari. 2025. Last minute
  täschel, et al. 2020. Retrieval-augmented generation             at semeval-2025 task 5: Rag system for subject tag-
  for knowledge-intensive nlp tasks. Advances in neu-              ging. In Proceedings of the 19th International Work-
  ral information processing systems, 33:9459–9474.                shop on Semantic Evaluation (SemEval-2025), pages
                                                                   2403–2407, Vienna, Austria. Association for Compu-
Abdulhussain E Mahdi and Arash Joorabchi. 2011. Au-                tational Linguistics.
  tomatic subject classification of scientific literature
  using citation metadata. In International Conference           Sumit Singh, Pankaj Kumar Goyal, and Uma Shanker
  on Digital Enterprise and Information Systems, pages             Tiwary. 2025. silp_nlp at semeval-2025 task 5: Sub-
  545–559. Springer.                                               ject recommendation with sentence transformer. In
                                                                   Proceedings of the 19th International Workshop on
Yuheng Mao, Jin Wang, and Xuejie Zhang. 2025. Ynu-                 Semantic Evaluation (SemEval-2025), pages 2420–
  hpcc at semeval-2025 task 7: Multilingual and cross-             2425, Vienna, Austria. Association for Computa-
  lingual fact-checked claim retrieval. In Proceedings             tional Linguistics.
  of the 19th International Workshop on Semantic Eval-
  uation (SemEval-2025), pages 238–244, Vienna, Aus-             Henry Small, Kevin W Boyack, and Richard Klavans.
  tria. Association for Computational Linguistics.                 2014. Identifying emerging topics in science and
                                                                   technology. Research policy, 43(8):1450–1467.
Olena Medelyan. 2009. Human-competitive automatic
  topic indexing. Ph.D. thesis, The University of                Saba Sturua, Isabelle Mohr, Mohammad Kalim Akram,
  Waikato.                                                         Michael Günther, Bo Wang, Markus Krimmel, Feng
                                                                   Wang, Georgios Mastrapas, Andreas Koukounas,
Zach Nussbaum, John X Morris, Brandon Duderstadt,                  Nan Wang, et al. 2024. jina-embeddings-v3: Mul-
  and Andriy Mulyar. 2024. Nomic embed: Training                   tilingual embeddings with task lora. arXiv preprint
  a reproducible long context text embedder. arXiv                 arXiv:2409.10173.
  preprint arXiv:2402.01613.
                                                                 Ao Sun, Weilin Zhao, Xu Han, Cheng Yang, Zhiyuan
Rafael Rafailov, Archit Sharma, Eric Mitchell, Christo-            Liu, Chuan Shi, and Maosong Sun. 2024. Burstat-
  pher D Manning, Stefano Ermon, and Chelsea Finn.                 tention: An efficient distributed attention frame-
  2023. Direct preference optimization: Your lan-                  work for extremely long sequences. arXiv preprint
  guage model is secretly a reward model. Advances in              arXiv:2403.09347.
  Neural Information Processing Systems, 36:53728–
  53741.                                                         Osma Suominen. 2019. Annif: Diy automated subject
                                                                   indexing using multiple algorithms. LIBER Quar-
Nils Reimers and Iryna Gurevych. 2019. Sentence-bert:              terly: The Journal of the Association of European
  Sentence embeddings using siamese bert-networks.                 Research Libraries, 29(1):1–25.
  In Proceedings of the 2019 Conference on Empirical
  Methods in Natural Language Processing and the 9th             Osma Suominen, Juho Inkinen, and Mona Lehtinen.
  International Joint Conference on Natural Language               2022. Annif and finto ai: developing and imple-
  Processing (EMNLP-IJCNLP), pages 3982–3992.                      menting automated subject indexing. Bibliographic
                                                                   control in the digital ecosystem.-(Biblioteche & bib-
Michal Rǔžička and Petr Sojka. 2021. Towards                     liotecari, 2612-7709; 5), pages 265–282.
  math-aware automated classification and similarity
  search of scientific publications: Methods of math-            Osma Suominen, Juho Inkinen, and Mona Lehtinen.
  ematical content representations. arXiv preprint                 2025. Annif at semeval-2025 task 5: Traditional
  arXiv:2110.04040.                                                xmtc augmented by llms. In Proceedings of the
                                                                   19th International Workshop on Semantic Evaluation
Angelo A Salatino, Francesco Osborne, Thiviyan Thana-              (SemEval-2025), pages 2395–2402, Vienna, Austria.
  palasingam, and Enrico Motta. 2019. The cso clas-                Association for Computational Linguistics.
  sifier: Ontology-driven detection of research topics
  in scholarly articles. In Digital Libraries for Open           Abhishek Thakur. 2024. Autotrain: No-code train-
  Knowledge: 23rd International Conference on The-                 ing for state-of-the-art models. In Proceedings of
  ory and Practice of Digital Libraries, TPDL 2019,                the 2024 Conference on Empirical Methods in Nat-
  Oslo, Norway, September 9-12, 2019, Proceedings                  ural Language Processing: System Demonstrations,
  23, pages 296–311. Springer.                                     pages 419–423.
Andrea Salfinger, Luca Zaccagna, Francesca Incitti, Gi-          Xia Tian, Yang Bruce Xin, Wu Wen Jing, Xiu Yue
  anluca G. M. De Nardi, Lorenzo Dal Fabbro, and                   Heng, Xin Zhang, Li Jin Yu, Tong Gao, Tan Zhuo Xi,


                                                            12
    Hu Run Dong, Chen Tao, and Jia Jun Zhi. 2025a.               Periodical: Publications issued at regular intervals,
    RUC Team at SemEval-2025 Task 5: Fast Auto-                  such as journals, magazines, or newspapers.
    mated Subject Indexing: A Method Based on Similar
    Records Matching and Related Subject Ranking. In
                                                                 Chapter: A specific section or segment of a book,
    Proceedings of the 19th International Workshop on            usually focusing on a particular topic within the
    Semantic Evaluation (SemEval-2025), Vienna, Aus-             larger work.
    tria. Association for Computational Linguistics.
Yicen Tian, Erchen Yu, Yanan Wang, Dailin Li, jiaqi              B   TIBKAT Language Distribution
  yao, Hongfei LIN, Linlin Zong, and Bo Xu. 2025b.
  Dutir831 at semeval-2025 task 5: A multi-stage llm             There are 48 different languages in the TIBKAT
  approach to gnd subject assignment for tibkat records.         with abstracts. Their distributions are listed below.
  In Proceedings of the 19th International Workshop                 de (German): 108637; en (English): 76735; fr
  on Semantic Evaluation (SemEval-2025), pages 367–              (French): 1741; id (Indonesian): 945; es (Spanish):
  376, Vienna, Austria. Association for Computational
  Linguistics.                                                   311; it (Italian): 294; nl (Dutch): 167; da (Danish):
                                                                 129; sq (Albanian): 100; ro (Romanian): 93; ca
Liang Wang, Nan Yang, Xiaolong Huang, Linjun Yang,               (Catalan): 86; fi (Finnish): 80; so (Somali): 67;
  Rangan Majumder, and Furu Wei. 2024. Multilin-
  gual e5 text embeddings: A technical report. arXiv             sv (Swedish): 65; no (Norwegian): 50; unknown
  preprint arXiv:2402.05672.                                     (Unknown): 41; tl (Tagalog): 31; et (Estonian): 24;
                                                                 pt (Portuguese): 16; sw (Swahili (macrolanguage)):
An Yang, Baosong Yang, Beichen Zhang, Binyuan Hui,
  Bo Zheng, Bowen Yu, Chengyuan Li, Dayiheng Liu,                15; pl (Polish): 15; hr (Croatian): 12; lt (Lithua-
  Fei Huang, Haoran Wei, et al. 2024. Qwen2. 5 tech-             nian): 10; hu (Hungarian): 10; af (Afrikaans): 10;
  nical report. arXiv preprint arXiv:2412.15115.                 tr (Turkish): 8; sk (Slovak): 7; sl (Slovenian): 4;
Hsiang-Fu Yu, Kai Zhong, Jiong Zhang, Wei-Cheng                  cy (Welsh): 4; cs (Czech): 3; lv (Latvian): 3; vi
  Chang, and Inderjit S Dhillon. 2022. Pecos: Pre-               (Vietnamese): 2; he (Hebrew): 2; ko (Korean): 1;
  diction for enormous and correlated output spaces.             ru (Russian): 1.
  Journal of Machine Learning Research, 23(98):1–32.
Puxuan Yu, Luke Merrick, Gaurav Nuti, and Daniel                 C    Additional details about the GND
  Campos. 2024. Arctic-embed 2.0: Multilingual
  retrieval without compromise.  arXiv preprint                  At TIB, the GND is used as follows.
  arXiv:2412.04506.                                              The subject specialists are usually us-
                                                                 ing online services like GND-Explorer
Dun Zhang, Jiacheng Li, Ziyang Zeng, and Fulong
  Wang. 2024. Jasper and stella: distillation of sota em-        (https://explore.gnd.network/) or OGND
  bedding models. arXiv preprint arXiv:2412.19048.               (https://swb.bsz-bw.de/) for searching the
                                                                 GND. There you can also restrict to Sachbe-
A     TIBKAT media types
                                                                 griff/Topical term (saz), which is the term class
Book: A comprehensive written work published as                  we are using for subject indexing (there are some
a volume or a series of volumes.                                 additional term classes used, like geographical
Thesis: A document submitted in support of can-                  terms (swg), but to start topical terms (saz)
didature for an academic degree or professional                  should be sufficient). New terms are added
qualification, presenting the author’s research and              in a cooperative process and are searchable as
findings.                                                        soon as they passed a review process. For more
Conference: Proceedings or collections of papers                 general details you can also have a closer look
presented at academic conferences or symposiums.                 here. There is also a way to get complete sets
Report: Detailed and systematic accounts of re-                  of the GND that are updated on a regular basis.
search findings, often prepared for a specific audi-             Details can be found here. A centralized resource
ence or purpose.                                                 pool and a guide for accessing the GND are
Article: A written composition on a specific topic,              provided in the LLMs4Subjects GitHub repos-
usually intended for publication in a journal or mag-            itory     https://github.com/jd-coderepos/
azine. Collection: A curated assembly of docu-                   llms4subjects/tree/main/gnd-how-to.
ments or works, typically related by theme, subject,                Note, all terms in GND usually are in German
or author.                                                       and every TIB record regardless of its language is
AudioVisualDocument: Media content that com-                     described by it. But there are some cases, where
bines both sound and visual components, such as                  a term is e.g. English, if the preferred naming is
videos or films.                                                 English. In this case a German naming can be

                                                            13
listed under synonyms. The synonyms are also                     both languages combined or separately. Leverag-
important for the subject classification, as many                ing the capabilities of LLMs as a complementary
relevant terms are listed under synonyms. These                  approach to ANNIF marks a logical next step in
are not always synonyms in a strong sense, as the                the automation of subject indexing.
GND is a growing database and meanings of terms
once created do change or shift and larger correc-
tions are rarely realized, if terms are not wrong in
sense of content. The GND’s purpose extends to
enhancing the discoverability of literature in biblio-
graphic systems, where synonyms are also utilized,
emphasizing their importance in indexing.

D    Pilot Task

At TIB, ANNIF has been used in production code
since the start of 2024 for the use case of assign-
ing items from the TIB portal discovery system to
one or several subject facets. The TIB portal em-
ploys a multi-stage algorithm to attribute a record
to one of the 28 TIB’s different subjects, viz. Ar-
chitecture, Civil Engineering, Biochemistry, Biol-
ogy, Chemistry, Chemical Engineering, Electrical
Engineering, Energy Technology, Educational Sci-
ence, Earth Sciences, History, Information Technol-
ogy, Literary Studies and Linguistics, Mechanical
Engineering, Mathematics, Medical Technology,
Plant Sciences, Philosophy, Physics, Law, Study of
Religions, Social Sciences, Sports Sciences, The-
ology, Environmental Engineering, Traffic Engi-
neering, Materials Science, and Economics, the
last of which is the so-called automatic stage. If
no more salient information is available, machine
learning methods are used to assign the subject(s).
Note, the subjects reference here can be seen di-
rectly akin to fields of study or scientific disciplines,
whereas LLMs4Subjects includes a much broader
scope for its subjects. Previously utilizing a com-
mercial algorithm, TIB switched to ANNIF for
its customization potential and community-driven
improvements. The training data of ANNIF al-
gorithms consists of document metadata from the
TIB catalog, partially overlapping with the training
dataset for LLMs4Subjects. Since the documents
to be indexed by ANNIF include many cases where
abstracts or fulltexts cannot be accessed program-
matically, we only consider the the titles and pub-
lishers. ANNIF has shown good overall results
in assigning the 14 subjects is has so far been in-
crementally trained on, with an overall F1 score
of ≈ 0.65 for several algorithms. Both English
and German-language documents were considered,
with little difference in performance when training

                                                            14

