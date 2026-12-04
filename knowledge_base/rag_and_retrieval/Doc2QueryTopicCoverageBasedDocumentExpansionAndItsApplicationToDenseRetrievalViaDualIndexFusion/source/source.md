# Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion
Source: https://arxiv.org/abs/2510.09557
Kind: pdf
Fetched: 2026-10-17T08:30:40.421690+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/rag_and_retrieval/research/2026-10-17
Topic: rag_and_retrieval

                                          Doc2Query++: Topic-Coverage based Document Expansion and
                                             its Application to Dense Retrieval via Dual-Index Fusion
                                                                            Tzu-Lin Kuo∗                                              Wei-Ning Chiu∗
                                                                     r12922050@ntu.edu.tw                                          r12922219@ntu.edu.tw
                                                                   National Taiwan University                                    National Taiwan University
                                                                         Taipei, Taiwan                                                Taipei, Taiwan

                                                                            Wei-Yun Ma                                                  Pu-Jen Cheng
                                                                        ma@iis.sinica.edu.tw                                      pjcheng@csie.ntu.edu.tw
                                                                         Academia Sinica                                         National Taiwan University




arXiv:2510.09557v2 [cs.IR] 13 Oct 2025
                                                                          Taipei, Taiwan                                               Taipei, Taiwan

                                         Abstract                                                                 or external resources, and document expansion (DE), which aug-
                                         Document expansion (DE) via query generation tackles vocabulary          ments documents themselves with predicted queries or contextual
                                         mismatch in sparse retrieval, yet faces limitations: uncontrolled        terms prior to indexing. While query expansion dominates due to
                                         generation producing hallucinated or redundant queries with low          its flexibility—no re-indexing required [38] - DE offers a key ad-
                                         diversity; poor generalization from in-domain training (e.g., MS         vantage: it leverages full-document context for more semantically
                                         MARCO) to out-of-domain data like BEIR; and noise from con-              grounded representations, potentially yielding stable gains over
                                         catenation harming dense retrieval. While Large Language Models          fragile, query-dependent expansions [2, 12, 25].
                                         (LLMs) enable cross-domain query generation, basic prompting                Recent neural advances have revitalized DE through query gen-
                                         lacks control, and taxonomy-based methods rely on domain-specific        eration (QG). Doc2Query [38] trains a sequence-to-sequence model
                                         structures, limiting applicability. To address these challenges, we      on in-domain data (e.g., MS MARCO) to generate synthetic queries
                                         introduce Doc2Query++, a DE framework that structures query              per document, appending them for indexing and outperforming
                                         generation by first inferring a document’s latent topics via unsu-       baselines like RM3 in sparse retrieval. Doc2Query−− [21] refines
                                         pervised topic modeling for cross-domain applicability, then using       this by filtering low-relevance queries, reducing noise and index
                                         hybrid keyword selection to create a diverse and relevant keyword        size. However, these methods face several limitations: (1) uncon-
                                         set per document. This guides LLM not only to leverage keywords,         trolled generation often produces hallucinated, redundant queries
                                         which ensure comprehensive topic representation, but also to re-         with low diversity and incomplete topic coverage; (2) they gen-
                                         duce redundancy through diverse, relevant terms. To prevent noise        eralize poorly from in-domain training to out-of-domain (OOD)
                                         from query appending in dense retrieval, we propose Dual-Index           benchmarks like BEIR [34, 48]; (3) direct query appending injects se-
                                         Fusion strategy that isolates text and query signals, boosting perfor-   mantic noise that degrades dense retrieval performance, as stronger
                                         mance in dense settings. Extensive experiments show Doc2Query++          encoders become sensitive to such distortions [51].
                                         significantly outperforms state-of-the-art baselines, achieving sub-        To address the generalizability issues inherent in prior neural
                                         stantial gains in MAP, nDCG@10 and Recall@100 across diverse             DE methods, we explore prompt-based QG via Large Language
                                         datasets on both sparse and dense retrieval.                             Models (LLMs) [8, 14, 28, 45], which offer promising cross-domain
                                                                                                                  capabilities [7, 44]. Yet, prompt-based QG still suffers from uncon-
                                         CCS Concepts                                                             trolled output, leading to similar issues of redundancy and omitted
                                                                                                                  document facets [29]. A notable exception is CCQGen [29], which
                                         • Information systems → Information retrieval; Document
                                                                                                                  incorporates concept coverage by inferring topics from a predefined
                                         representation; Retrieval effectiveness.
                                                                                                                  academic taxonomy, extracting keywords, and iteratively generat-
                                                                                                                  ing queries to address uncovered concepts—demonstrating gains in
                                         Keywords                                                                 scientific retrieval. However, CCQGen’s reliance on domain-specific
                                         Information Retrieval, Document Expansion, Topic Coverage, Query         taxonomies limits its applicability to open-domain IR, where such
                                         Generation, Dual-Index Fusion                                            structures are unavailable or impractical.
                                                                                                                     To overcome these challenges, we introduce Doc2Query++, a
                                         1    Introduction                                                        unified DE framework that ensures comprehensive topic coverage
                                         One of the central challenges in information retrieval (IR) is the       and balanced term augmentation for effective sparse and dense
                                         vocabulary mismatch problem—users often express information              retrieval. Drawing inspiration from CCQGen’s control mechanisms,
                                         needs using terms that differ from those in relevant documents,          we replace fixed taxonomies with unsupervised topic modeling (via
                                         reducing recall and hindering performance in open-domain settings        BERTopic [24]) to infer latent document topics in a domain-agnostic
                                         [20, 53]. Traditional strategies to mitigate this include query expan-   manner. We then construct a hybrid keyword set—merging topic-
                                         sion, which enriches user queries with related terms from feedback       derived terms for semantic novelty with document-specific phrases
                                                                                                                  for grounding—and prompt an LLM to generate multiple queries in
                                         ∗ Both authors contributed equally to this research.                     a single pass that collectively span all topics while incorporating
                                                                                                                                                       Kuo et al.


   Document (Topic1: UK Student Loan, Topic2: Debt & Invest-                                query appending [51], our Dual-Index Fusion isolates and
   ment Strategy, Topic3: Asset Disposal)                                                   fuses query/text embeddings, boosting both precision and
                                                                                            recall.
   I’m surprised no one has picked up on this, but the student loan is an
   exception to the rule. It’s inflation bound, you only have to pay it back           Extensive experiments on BEIR subsets of various domains show
   as a percentage of your salary if you earn over £15k. . . you don’t have to      Doc2Query++ outperforms baselines in MAP, nDCG@10 and Re-
   pay it if you lose your job, and it doesn’t affect your ability to get credit.   call@100 in both sparse and dense settings, validating its efficacy
   My advice. . . is: if you have any shares that have lost more than 10 %          across diverse domains.
   since you bought them. . . sell them and pay off your debts with those.
   The rest is down to you – are they making more than 10% a year? If               2 Related Works
   they are, don’t sell them. If your dividends are covering your payments,
   carry on as you are.                                                             2.1 Document Expansion
                             Generated Queries                                      Document expansion (DE) addresses vocabulary mismatch by en-
  Doc2Query                                 Doc2Query−−                             hancing documents with relevant terms before indexing. For a
                                                                                    document collection 𝐷 = {𝑑 1, 𝑑 2, . . . , 𝑑𝑛 }, an expansion method
  𝑞 1 can you pay out student loan         𝑞 1 can i pay my student loan if i
                                                                                    generates synthetic queries 𝑄𝑖 = {𝑞𝑖1, 𝑞𝑖2, . . . , 𝑞𝑖𝑚 } for each doc-
      with a job?                              lose my job?
                                                                                    ument 𝑑𝑖 . These queries are appended to the original document,
  𝑞 2 can you borrow from student          𝑞 2 do student loan have to be paid
                                                                                    forming an expanded document 𝑑𝑖′ = 𝑑𝑖 ∪ 𝑄𝑖 . The resulting ex-
      loan?                                    back if you lose your job?
                                                                                    panded corpus 𝐷 ′ = {𝑑 1′ , 𝑑 2′ , . . . , 𝑑𝑛′ } is then indexed and used for
  𝑞 3 do you have to pay student loan      𝑞 3 can you pay a student loan
      back?                                    back?
                                                                                    search.

    Doc2Query++ (Ours)                                                              2.1.1 Early Approaches to Document Expansion. Early document
                                                                                    expansion methods relied on external signals and statistical models.
   𝑞1    How do income-based repayment plans affect student loan burdens
         for individuals earning over £15,000 a year?
                                                                                    Heuristic approaches leveraged terms from web structures like
                                                                                    inbound anchor text and URLs [13, 19, 52], or from user behavior
   𝑞 2 How do dividend payments impact debt repayment strategies for
       investors with fluctuating income streams?                                   data like historical search queries [40, 46]. A parallel approach used
   𝑞 3 What are the key factors to consider when deciding whether to sell           statistical language models to algorithmically generate relevant
       underperforming shares to pay off debts?                                     expansion terms [18, 47].
Table 1: Comparison of generated queries across different                           2.1.2 Neural Model Approaches to Document Expansion. The ad-
methods for the same input document, with per-method                                vent of neural models has significantly advanced document expan-
topic-coverage.                                                                     sion techniques, shifting from heuristic-based to learning-based
                                                                                    methods. Doc2Query [38] used a sequence-to-sequence transformer
                                                                                    to produce queries, resulting in modest effectiveness gains over
                                                                                    the BM25 baseline. It was later shown that replacing this simple
diverse, relevant keywords to minimize lexical overlap. As shown                    transformer with the much larger T5 model—an approach known
in Table 1, this yields queries that cover underrepresented facets                  as DocT5Query—yielded substantially greater improvements [37].
(e.g., "Debt & Investment Strategy"), unlike prior methods that                     While the latest large language models like ChatGPT have also
focus narrowly on dominant themes. Furthermore, we extend DE                        been explored for this task, it remains unclear if they outperform
to dense retrieval—where naive appending harms precision—via                        established T5-based methods [51]. A key challenge with these
a Dual-Index Fusion strategy: we maintain separate indices for                      generative models is their tendency to include irrelevant or hallu-
original document embeddings and generated query embeddings,                        cinated terms. To address this, Doc2Query−− [21] adds a filtering
aggregating signals at inference time with tunable weighting. This                  mechanism that uses a relevance model to score generated query-
isolates noise while harnessing expansion benefits, transforming                    document pairs and retain only the queries above a set threshold.
DE from detrimental to advantageous in dense settings. Our key                      However, these methods still lack focus on the nature of generated
contributions are as follows:                                                       queries, presenting three key challenges: (1) uncontrolled genera-
        • Topic-aware document expansion: We incorporate ex-                        tion results in redundant concepts, uncovered sections, and high lex-
          plicit topic coverage into neural DE, ensuring generated                  ical overlap, restricting coverage; (2) document expansion in dense
          queries comprehensively represent each document’s seman-                  retrieval remains underexplored, with direct concatenation impair-
          tic structure.                                                            ing performance [51]; (3) as learning-based approaches trained on
        • Unsupervised topic modeling for cross-domain appli-                       in-domain data, they struggle to generalize to out-domain datasets
          cability: Leveraging BERTopic, we uncover latent struc-                   [34]. Our Doc2Query++ addresses these by guiding query genera-
          tures without pre-defined taxonomies, enabling adaptation                 tion through topic modeling, keyword extraction, and Dual-Index
          across diverse domains.                                                   Fusion.
        • Hybrid keyword selection with LLM prompting: We
          combine topic-level and document-level signals to guide                   2.2    Prompt-based Query Generation
          query generation, balancing lexical specificity and novelty.              The rise of Large Language Models (LLMs), with their robust lan-
        • Dense retrieval integration: Addressing degraded dense                    guage understanding, has enabled prompt-based generation of
          retrieval performance caused by noise injected by direct                  human-like, contextually relevant text without costly task-specific
Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion


training. Early methods like InPars [5] prompt models with docu-                              query embeddings, aggregating signals via max-pooling,
ments to create relevant queries for unsupervised IR datasets, while                          and fusing scores with a tunable weight.
Promptagator [14] uses few-shot learning with document-query                          An overview of this pipeline is illustrated in Figure 1, providing a
examples to shape output styles. Prompting has evolved, with tech-                    visual summary of the topic modeling, keyword selection, query
niques like pairwise approach, which generates relevant queries                       generation, and Dual-index Fusion components described above.
followed by less-relevant "hard negatives" to boost retriever training
[8]. Despite these advancements, existing prompting struggles to                      3.1     Topic Modeling and Representation
ensure comprehensive coverage of a document’s distinct concepts.                              Refinement
CCQGen [29] addresses this in scientific contexts by integrating a
control mechanism with a pre-defined academic topic taxonomy,                         3.1.1 Sentence-level Topic Modeling through BERTopic. To capture
guiding query generation for broader and more diverse concept cov-                    each document’s latent semantic structure without manual tuning,
erage. However, CCQGen’s fixed taxonomy restricts cross-domain                        we adopt an embedding-based clustering approach instantiated by
applicability, requiring curation for new fields. Building on our                     BERTopic. Unlike traditional lexical-based topic-modeling methods
Doc2Query++ framework, this limitation is addressed through                           [4, 26, 39], BERTopic operates directly on contextualized text em-
unsupervised topic modeling, enabling adaptive, domain-agnostic                       beddings and dynamically infers the optimal number of topics for
query generation across diverse contexts.                                             a given corpus. Since sentences are the natural minimal units that
                                                                                      represent coherent topical content, we segment each document at
                                                                                      the sentence level 1 before modeling.
3    Doc2Query++                                                                          Formally, we consider a corpus D = {𝑑 1, . . . , 𝑑 𝑁 }, where each
We introduce Doc2Query++, a unified DE framework designed to                          document 𝑑 is a set of sentences 𝑆𝑑 . We first encode every sentence
generate queries that satisfy two critical objectives: (1) Compre-
                                                                                                                              Ð
                                                                                      𝑠 from the overall sentence set S = 𝑑 ∈ D 𝑆𝑑 into an 𝑚-dimensional
hensive Topic Coverage: Generated queries should collectively                         embedding z𝑠 = 𝑓enc (𝑠) using a pre-trained, domain-specific SBERT
span all thematic areas of a document, ensuring complete topical                      encoder 𝑓enc : S → R𝑚 [41]. Next, BERTopic clusters the sentence
representation. (2) Balanced Term Augmentation: Queries must                          embeddings {z𝑠 }𝑠 ∈ S via HDBSCAN [35], a density-based algorithm
reinforce each document’s existing key terms and introduce new,                       that automatically determines the number of topic clusters, say 𝐶.
semantically relevant vocabulary to bridge lexical gaps between                       Each cluster 𝑗 ∈ {1, . . . , 𝐶} is represented by a centroid vector 𝝁 𝑗 .
documents and potential user queries. Doc2Query++ achieves these                      We then assign each sentence embedding z𝑠 to its nearest topic
goals through a structured, four-stage pipeline. Below, we provide                    cluster 𝜙 (z𝑠 ) using L2 distance:
a high-level overview of the four stages before detailing their im-
                                                                                                           𝜙 (z𝑠 ) = arg min ∥z𝑠 − 𝝁 𝑗 ∥ 2,
plementation:                                                                                                            𝑗=1,...,𝐶

    (1) Sentence-level Topic Modeling & Representation Re-                            excluding any outlier embeddings identified by HDBSCAN. Finally,
        finement: We first perform unsupervised topic modeling                        the topic representation for a document 𝑑 is the union of topics
        by clustering sentence embeddings for each document us-                       assigned to its sentences:
        ing BERTopic, identifying its latent topic set and comput-                                                    Ø
                                                                                                              𝑇 (𝑑) =    𝜙 (z𝑠 ).
        ing initial topic representations and centroids. We then use
                                                                                                                          𝑠 ∈𝑆𝑑
        an LLM to refine these topic representations into concise,
        human-readable labels via few-shot prompting.                                 This unsupervised approach allows us to model a document’s latent
    (2) Keyword Extraction and Selection: We obtain two com-                          topics by leveraging contextual embeddings, ensuring generaliz-
        plementary keyword sets—one capturing high-level themes                       ability across diverse domains.
        inferred by topic modeling and one extracting salient in-                     3.1.2 Fine-Tuning Topic Representations via LLM. Since unsuper-
        text phrases directly from each document. After merging                       vised clustering yields topic clusters without explicit labels, we
        these keyword pools into a unified candidate list, we prompt                  refine them into coherent, human-readable names to better guide
        an LLM to select a focused subset that both represents the                    the LLM in generating queries that span all specified topics. We
        document’s core topics and injects novel semantic cues.                       achieve this using BERTopic’s class-based TF-IDF (c-TF-IDF) im-
    (3) Topic-Coverage based Query Generation: Leveraging                             plementation [24], where sentences assigned to each cluster are
        the topic names and focused keyword set from previous                         concatenated into a pseudo-document. Term frequency is computed
        stages, we instruct an LLM to generate multiple queries                       within each pseudo-document, with inverse document frequency
        per document in one pass. After generating the query sets,                    measured across the cluster collection, producing weighted scores
        we apply them differently for sparse and dense retrieval                      that highlight terms both representative of and distinctive to each
        methods.                                                                      topic. From these, we select the top-𝑀 keywords as provisional
    (4) Sparse and Dense Retrieval with Expansion and Dual-                           descriptors. Next, we identify the top-𝐿 representative sentences
        Index Fusion: For sparse retrieval, we follow standard                        per topic—those whose embeddings are closest to the topic cen-
        expansion by appending generated queries to document                          troid—and feed them, along with the corresponding c-TF-IDF key-
        text. For dense retrieval, since naive appending injects se-                  words, into the LLM via few-shot prompting (see Appendix A.1) to
        mantic noise and harms dense retrievers [51], we address                      generate concise, natural-language topic names. In our experiments,
        this by proposing the Dual-Index Fusion strategy: maintain-
        ing separate indices for original document embeddings and                     1We use the sent_tokenize function from NLTK [3].
                                                                                                                                                                                              Kuo et al.



                             scam, shady, faking,
                               illegal, jailed, …
                                                                                                       Scams and Frauds
                                                                                                                              Doc Text:                                  Doc-level Keywords
                              taxicabs, industry,        (1) Driverless cars might cut                   Taxi Industry       And cab companies are better? If
       corpus                 fare, passenger,…          costs, but trust is still a big                  Regulation         you like working 20 hours per day              cab companies, 20 hours,
                                                         issue. (2) Uber drivers are
                                                                                                                             to make a halfway reasonable                   reasonable living, smell,
                             uber, lyft, rideshare,      hit-or-miss, depending on                       Ride-Sharing
                                driverless, …                                                              Services          living, maybe. Have to say I prefer            squeeze money, …
                                                         the area and time. (3) …
                                                                                                                             an Uber driver who doesn't smell
                           Topic-level keywords        Representative Sentences                        NL Topic Name
                                                                                                                             like BO from sleeping in his car,
                                                                                                                             and mess me around on the miles
                                                                                                                             to squeeze me out of more money.                  Keyword Selection
                                           c-TF-IDF
                                                                                                                              Topics:
                                                                                                                             Taxi Industry Regulation
                                                                                                                             Ride-Sharing Services                      Final Keywords

                                                                                                                              Topic-level Keywords                       taxicabs, fare, uber,
                                                                                                                                                                         rideshare, driverless, smell,
                                                                                                                             taxicabs, industry, fare, passengers        squeeze money
                                                                                                                             ,…, uber, lyft, rideshare, driverless, …
 Sentence Chunking                              Topic Modeling

  Retrieval                             Indexing
                                                        Concatenate
                                                                                           expanded          Sparse          Doc Text            Topics            Final Keywords           Few-shot
                                            Index          Doc Text
                                                                                            queries
                                                                                                                              (1) What protections exist for
                                                                                                                             passengers using Uber or cabs?
                                             doc                                            Doc Text                             (2) How might driverless                       Multi-Query
                                                                                                             Dense             ride-sharing apps like Uber                      Generation
                                                                                           expanded                                 impact fares? (3) …
                                            query                                           queries
       Dual-Index Fusion



Figure 1: Overview of the Doc2Query++ framework. The model infers latent topics via BERTopic, extracts topic- and document-
level keywords, and uses them to guide LLM-based query generation. Generated queries are appended for sparse retrieval and
fused through Dual-Index Fusion for dense retrieval.


we adopt BERTopic’s default settings (𝑀 = 10, 𝐿 = 3), which yield                                                thematic novelty, while 𝐾𝑑doc emphasize salient in-text n-grams re-
robust and coherent results.                                                                                     flecting the document’s specific content. Inspired by Lin et al.’s
                                                                                                                 Doc2Query analysis showing gains from both new and copied
                                                                                                                 terms [31], we first form a unified candidate keyword pool:
3.2    Keyword Extraction and Selection                                                                                                                 topic
                                                                                                                                            𝐾𝑑 = 𝐾𝑑             ∪ 𝐾𝑑doc .
Our initial method directly employed the top-10 c-TF–IDF keywords
from each document’s inferred topic set to guide query generation.                                               We then instruct an LLM to select a final subset 𝐾  b𝑑 ⊂ 𝐾𝑑 (with
However, this approach introduced substantial noise: many cluster-                                                b𝑑 = 10) by asking it to choose the keywords that best align with
                                                                                                                  𝐾
level keywords—while salient at the corpus level—were irrelevant to                                              the document’s core theme (see Appendix A.2 for the prompt). To
individual documents. For example, a document on simple moving                                                   verify that topic-only, document-only, and hybrid keyword sources
average crossover strategies for equity trading shares generic finan-                                            each contribute uniquely to retrieval effectiveness, we conduct an
cial terms like “market”, “trend”, and “volatility” with cryptocur-                                              ablation study in Section 4.2.3, demonstrating that our LLM-guided
rency trading documents, so unsupervised clustering can group                                                    fusion outperforms either source used in isolation.
it under a crypto-focused topic. This yields extraneous keywords
such as “blockchain", “bitcoin”, “mining”, and “smart contract” for                                              3.3      Topic-Coverage based Query Generation
the document, but none of which relate to moving averages or
                                                                                                                 Given a document 𝑑 with its inferred topic set 𝑇𝑑 and keyword
stock markets, which steers the LLM away from the document’s
                                                                                                                 list 𝐾𝑑 obtained from above stages, our goal is to generate a set of
core content.
                                                           topic                                                 𝑀 queries that collectively cover all topics in 𝑇𝑑 and incorporate
   To address this, we complement topic-level keywords 𝐾𝑑 with
                                                                                                                 relevant keywords from 𝐾𝑑 to enhance lexical diversity and rele-
document-level extraction using KeyBERT [23], whose embedding-
                                                                                                                 vance. Prior LLM-based QG methods [5, 14, 28] typically produce
based mechanism aligns with BERTopic by leveraging SBERT rep-
                                                                                                                 one query at a time without explicit mechanisms for topic coverage,
resentations to identify semantically meaningful phrases beyond
                                                                                                                 while CCQGen [29] uses iterative classification to enforce coverage,
raw token counts. Specifically, we apply KeyBERT to encode each
                                                                                                                 which can be computationally intensive. In contrast, we leverage
document and its candidate n-grams, ranking them by cosine simi-
                                                                                                                 the LLM’s autoregressive capabilities and contextual understanding
larity to the document embedding and generating a top-20 n-grams
                                                                                                                 to generate queries in batches, ensuring coverage in an efficient
(n=1–3) per document; to promote diversity and minimize redun-
                                                                                                                 manner.
dancy, we then use Maximal Marginal Relevance (MMR, 𝜆 = 0.7),
                                                            topic                                                    Specifically, we prompt the LLM with the document text, 𝑇𝑑 ,
yielding our document-level keywords 𝐾𝑑doc . Next, let 𝐾𝑑         and                                            and 𝐾𝑑 , using a few-shot template that includes 𝑛 exemplar (e.g.,
  doc
𝐾𝑑 denote the topic- and document-level keywords for document                                                    document-topic-keyword-multi-query tuples) demonstrating how
                            topic
𝑑, respectively. Here, 𝐾𝑑           provides “new-term” signals for broader                                      to distribute queries across topics while weaving in keywords (see
Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion


Appendix A.3 for the full prompt). To balance generation efficiency                            Since multiple queries may be retrieved from the same
with coverage control, we generate queries in batches of size 𝑏 = 3                            document, we aggregate their relevance using max-pooling:
until reaching 𝑀. In qualitative assessments, we observed that                                               (
                                                                                                               max 𝑆𝑞 (𝑑, 𝑗)     if Q𝑑 ≠ ∅,
single-query generation often leads to incomplete coverage by                                        𝑆𝑞 (𝑑) = 𝑗 ∈ Q𝑑
overlooking remaining topics, whereas our multi-query approach                                                 0                 if Q𝑑 = ∅.
consistently spans all facets, yielding a more faithful semantic rep-
                                                                                              i.e., if none of 𝑑’s expanded queries appear in the top–𝑛𝑞
resentation without the overhead of post-generation filtering or
                                                                                              retrieved set, then 𝑆𝑞 (𝑑) = 0.
classifiers.
                                                                                          (3) Score Fusion:
                                                                                              Finally, we combine text- and query-based scores into a
3.4      Sparse and Dense Retrieval with Expansion                                            unified relevance metric:
         and Dual-Index Fusion
                                                                                                   𝑆 (𝑑) = (1 − 𝛼) 𝑆𝑡 (𝑑) + 𝛼 𝑆𝑞 (𝑑),   𝛼 ∈ [0, 1].
Most prior document-expansion methods target sparse retrieval
alone [21, 37, 38]. Accordingly, for sparse retrieval, we also follow                    Here, sim(·, ·) denotes a similarity function (e.g., dot product
this standard document-expansion approach: we concatenate each                        or cosine). Setting 𝛼 = 0 recovers pure text-based dense retrieval,
document’s generated queries to its original text, rebuild the in-                    while 𝛼 = 1 relies solely on query-derived signals.
verted index over this expanded corpus (for example, using BM25),                        This Dual-Index Fusion strategy restores and surpasses the per-
and then perform retrieval as usual. While this approach reliably                     formance lost to naive query appending by isolating semantic noise
boosts both recall and precision in sparse retrieval by introducing                   and exploiting query expansions through principled aggregation
new terms and mitigating vocabulary mismatch, naively append-                         and fusion. We demonstrate its effectiveness across dense retrieval
ing expansions degrades dense retrieval effectiveness [51] due to                     benchmarks in Section 4.2.4.
semantic noise injected by expanded queries, which weakens the
original document embedding. To address this, we propose a Dual-                      4    Experiments
Index Fusion strategy that decouples expanded queries from raw                        Datasets. To assess the generalization of DE methods across diverse
text. Specifically, let each document 𝑑 have 𝑀 expanded queries                       domains and retrieval tasks, we evaluate on BEIR [48], a heteroge-
𝑞𝑑,1, . . . , 𝑞𝑑,𝑀 generated through a QG model. We construct two                     neous benchmark aggregating 18 public datasets spanning news,
separate indices: (1) text index I𝑡 of original document embeddings                   science, finance, social media, and more. Unlike prior work focused
v𝑑 and (2) query index I𝑞 of query embeddings u𝑑,𝑖 , each linked                      on in-domain collections like MSMARCO [1] or TREC-CAR [16],
back to its source document 𝑑. At retrieval time, given a user query                  BEIR emphasizes out-of-domain transfer, making it ideal for test-
𝑄 with embedding v𝑄 , we perform:                                                     ing cross-domain robustness. We select five representative subsets
      (1) Text retrieval We query I𝑡 to obtain the top–𝑛𝑡 document                    from BEIR to ensure diversity in domains (biomedical, scientific
          candidates                                                                  literature, finance, argumentation, and fact-checking), task types
                                                                                      (e.g., full-text retrieval, citation prediction, claim verification), and
                            D𝑡 = {𝑑 1𝑡 , . . . , 𝑑𝑛𝑡 𝑡 },                             corpus sizes:
          where each document 𝑑 ∈ D𝑡 is scored by                                            • NFCorpus [6]: Biomedical retrieval with 323 natural lan-
                                                                                               guage queries from NutritionFacts.org matched to 3,633
                       𝑆𝑡 (𝑑) = sim v𝑄 , v𝑑 .                                                   PubMed abstracts.
          This captures the similarity between the query and the                             • SCIDOCS [10]: Citation prediction framed as retrieval; 1,000
          original document embeddings.                                                         paper abstracts as queries over 25,657 scientific articles.
      (2) Query retrieval and aggregation:                                                   • FiQA-2018 [33]: Financial QA with 648 investor questions
          Simultaneously, we query I𝑞 to retrieve the top–𝑛𝑞 expanded-                          over 57,638 passages from news and reports.
          query embeddings nearest to the user query vector v𝑄 . Let                         • ArguAna [49]: Counter-argument retrieval; 1,406 debate
          Q = {𝑞 1, 𝑞 2, . . . , 𝑞 𝑁 } denote all generated queries from the                    arguments as queries over 8,674 snippets.
          entire corpus, where each 𝑞 𝑗 has a dense embedding u 𝑗 ,                          • SciFact [50]: Scientific claim verification with 300 claims
          and is associated with a source document via a mapping                                over 5,183 abstracts.
          function doc( 𝑗).                                                           Metrics. Following BEIR, we employ nDCG@10 (N@10) and Re-
          Let                                                                         call@100 (R@100) to evaluate retrieval effectiveness. N@10 weights
                                                                                      early-ranked relevant documents higher, normalized for compara-
                    H𝑞 = { 𝑗1, . . . , 𝑗𝑛𝑞 } ⊆ {1, . . . , 𝑁 }
                                                                                      bility. R@100 measures the proportion of relevant documents in
          be the indices of these retrieved query embeddings (global                  the top 100 results. We also report MAP to balance precision and
          query indices). For each document 𝑑, define the set of re-                  recall across the full ranked list.
          trieved queries originating from 𝑑 as:                                      Retrieval: For sparse retrieval, we employ BM25 [43] via PyTer-
                                                                                      rier [32] with default parameters (𝑘 1 = 0.9, 𝑏 = 0.4). Expanded doc-
                      Q𝑑 = { 𝑗 ∈ H𝑞 | doc( 𝑗) = 𝑑 }.                                  uments are formed by appending generated queries to the original
          For each 𝑗 ∈ Q𝑑 , compute the similarity score:                             text before indexing. For dense retrieval, we use Contriever [27],
                                                                                     an unsupervised dual-encoder pre-trained on large corpora for
                       𝑆𝑞 (𝑑, 𝑗) = sim v𝑄 , u 𝑗 .                                     strong zero-shot performance on BEIR. We encode passages with
                                                                                                                                                                                 Kuo et al.


                                            NFCorpus                       SCIDOCS                       FiQA-2018                       Arguana                       Scifact
 Retrieval   Method                MAP       N@10      R@100      MAP      N@10      R@100      MAP       N@10      R@100       MAP      N@10      R@100      MAP      N@10      R@100
             BM25                  0.1489     0.3223    0.2438    0.0977    0.1430    0.3433    0.2038     0.2466     0.5523    0.2381    0.3437    0.9450    0.6384    0.6776     0.9198
             Doc2Query             0.1544     0.3338    0.2470    0.1047    0.1495    0.3592    0.2348     0.2786     0.5753    0.2408    0.3475    0.9493    0.6572    0.6927    0.9248
             Doc2Query––           0.1551     0.3334    0.2495    0.1025    0.1487    0.3586    0.2336     0.2771     0.5811    0.2321    0.3312    0.9429    0.6518    0.6893     0.9186
 Sparse
             Zero-Shot LLM         0.1519     0.3221    0.2451    0.0976    0.1398    0.3397    0.2381     0.2828     0.5881    0.2463    0.3558    0.9586    0.6529    0.6878     0.9217
             Few-Shot LLM          0.1580     0.3371    0.2531    0.0967    0.1406    0.3323    0.2436     0.2877     0.5864    0.2317    0.3304    0.9465    0.6513    0.6888     0.9194
             Doc2Query++ (Ours)   0.1602     0.3415    0.2639    0.1095    0.1568    0.3749    0.2488     0.2972     0.6197    0.2487    0.3561    0.9629    0.6641    0.6945     0.9248
             Contriever            0.1618     0.3303    0.2951    0.1022    0.1459    0.3780    0.2748     0.3324     0.6564    0.2295    0.3304    0.9557    0.6218    0.6574     0.9467
             Doc2Query             0.1612     0.3401    0.2878    0.1097    0.1577    0.3697    0.2789     0.3316     0.6406    0.2373    0.3401    0.9586    0.6390    0.6785     0.9267
             Doc2Query––           0.1577     0.3353    0.2823    0.1070    0.1559    0.3631    0.2818     0.3339     0.6226    0.2364    0.3387    0.9450    0.6091    0.6498     0.8890
 Dense
             Zero-Shot LLM         0.1746     0.3522    0.3026    0.1135    0.1594    0.3905    0.3012     0.3557     0.6764    0.2504    0.3579    0.9714    0.6687    0.7069     0.9417
             Few-Shot LLM         0.1779      0.3606    0.3132    0.1177    0.1647    0.3972    0.3028     0.3579     0.6803    0.2510    0.3588    0.9707    0.6746    0.7109     0.9450
             Doc2Query++ (Ours)    0.1775    0.3612    0.3212    0.1212    0.1726    0.4141    0.3123     0.3693     0.6818    0.2512    0.3612    0.9736    0.6913    0.7289     0.9583
Table 2: Retrieval performance of different document expansion methods on NFCorpus, SCIDOCS, FiQA-2018, Arguana, and
Scifact for both sparse (BM25) and Dual-Index Fusion dense (Contriever) retrieval. Best results are shown in bold, and second-
best are underlined.



the facebook/contriever-msmarco checkpoint and index embed-                                    derive topics/keywords via BERTopic/KeyBERT, and manually craft
dings in FAISS [17] for inner-product search. To mitigate noise from                           queries to illustrate topic coverage.
query concatenation, we apply our Dual-Index Fusion strategy (ex-
plained in Section 3.4) with 𝛼 = 0.5, 𝑛𝑡 = 300 and 𝑛𝑞 = 1000.
Baselines: We compare Doc2Query++ against several document
                                                                                               4.1       Main Performance Comparison
expansion approaches. For fair comparison, all methods generate                                4.1.1 Effectiveness of Doc2Query++. Table 2 presents the retrieval
30 queries per document. LLM-based methods (including ours) use                                performance of various DE approaches across both sparse and dense
LLaMA-3.1-8B-Instruct [22] with temperature 0.8 to generate 3                                  settings. Doc2Query++ consistently achieves superior retrieval per-
queries per prompt until 30 queries are reached.                                               formance, robustly outperforming all baselines across datasets and
                                                                                               both sparse and dense retrieval settings. This validates the effec-
      • Doc2Query [38]: popular document expansion technique                                   tiveness and generalizability of our topic coverage-based Query
        using seq2seq model trained on MS MARCO to generate                                    Generation (QG) strategy.
        synthetic queries and append them to the original document
        for lexical search. We replicate the setup of Nogueira and                             4.1.2 Analysis of Doc2Query series. When comparing Doc2Query
        Lin [38] to use T5-base model and apply top-𝑘 sampling                                 and Doc2Query−−, we find that Doc2Query yields higher nDCG10
        (𝑘 = 10).                                                                              across all datasets and retrieval types—except for FiQA-2018 un-
      • Doc2Query−− [21]: Extends Doc2Query with ELECTRA                                       der dense retrieval—highlighting that Doc2Query−−’s filtering
        [9]-based filtering for low-relevance queries. We generate                             mechanism is largely in-domain specific and struggles to gen-
        an initial pool of 100 via Doc2Query, then retain the top                              eralize. In contrast, Doc2Query retains more diverse and dataset-
        30% (∼30) by cross-encoder scores.                                                     relevant terms, better supporting domain-sensitive information
      • Zero-shot LLM: As a necessary baseline—since our work                                  retrieval.
        uses an LLM rather than T5-we prompt the LLM with the
        document to generate queries without examples or filtering.                            4.1.3 Analysis Across Retrieval Paradigms. Analysis across retrieval
      • Few-shot LLM: Inspired by Promptagator [14], which demon-                              paradigms reveals a clear trend: LLM-based approaches gener-
        strates significant performance gain on 11 BEIR [48] tasks                             ally outperform Doc2Query series in the dense setting, suggesting
        by steering the LLM toward task-specific query distribu-                               dense retrievers benefit more from the semantically richer, "human-
        tions, our few-shot baseline adopts the same setup, supply-                            like" queries produced by LLMs over the lexical keyword focus of
        ing 6 query-document example pairs in the prompt.                                      Doc2Query series. In the sparse setting, Doc2Query series perfor-
                                                                                               mance is mixed but often competitive with LLMs, suggesting that
Implementation Details: All experiments ran on three NVIDIA                                    their emphasis on keyword extraction remains highly useful in the
RTX A5000 GPUs. We host LLaMA-3.1-8B-Inst [22] locally using                                   lexical overlap comparison required by sparse retrieval. Crucially,
vLLM [30], which supports all our prompt-based stages: topic rep-                              our LLM-based Doc2Query++ maintains its lead in both settings,
resentation fine-tuning, keyword selection, and query generation.                              confirming that its keyword selection and topic coverage process
For topic modeling, we apply BERTopic [24] with default settings.                              effectively ensures sufficient lexical specificity for strong sparse
Keyword extraction employs KeyBERT [23] with defaults, except en-                              retrieval without sacrificing semantic richness. Furthermore, Few-
abling use_mmr=true for non-redundant keyword selection. Both                                  shot LLM techniques consistently outperform Zero-shot in dense
rely on domain-specific SBERT encoders: BioBERT [15] for NFCor-                                retrieval. This strongly suggests that dense retrievers benefit from
pus, SPECTER [11] for SCIDOCS, all-mpnet-v2 [42] for Scifact and                               in-context learning [14], which better aligns the generated query
Arguana, and Fin-MPNET [36] for FiQA-2018. For few-shot prompt-                                semantics with the target dataset’s characteristics, a benefit that is
ing in Doc2Query++, we sample 6 held-out examples per dataset,                                 not that critical in the less-sensitive sparse setting.
Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion


                         F                 F+K             Doc2Query++
  Dataset
                N@10         R@100    N@10     R@100      N@10      R@100
  FiQA-2018     0.2789       0.5869   0.2854   0.5888     0.2972    0.6197
  SCIDOCS       0.1406       0.3323   0.1461   0.3664     0.1568    0.3749
  NFCorpus      0.3371       0.2531   0.3374   0.2519     0.3415    0.2639
  Arguana       0.3304       0.9465   0.3488   0.9622     0.3561    0.9629
  Scifact       0.6888       0.9194   0.6871   0.9211     0.6945    0.9248
Table 3: Impact of Keyword and Topic Guidance on Sparse
Retrieval. We report nDCG@10 (N@10) and Recall@100
(R@100) for three incremental configurations: F (Few-shot
                                                                                      Figure 2: Pearson Correlation between topic recall and Re-
baseline), F+K (F with Keyword Guidance), and Doc2Query++
                                                                                      trieval Gain
(F+K with Topic Coverage Guidance). The results confirm the
complementary value of both constraints.
                                                                                                          KeyBERT                 Topic               LLM
                                                                                       Dataset
                                                                                                      N@10          R@100    N@10     R@100    N@10      R@100
                                                                                       FiQA-2018      0.2663        0.5623   0.2558   0.5690   0.2619    0.5692
4.2     Study of Doc2Query++                                                           SCIDOCS        0.1433        0.3449   0.1323   0.3475   0.1437    0.3569
4.2.1 Ablation Study. We perform systematic ablation studies to                        NFCorpus       0.3172        0.2427   0.3141   0.2485   0.3253    0.2464
assess the individual contributions of each core module within our                     Arguana        0.3462        0.9450   0.3550   0.9493   0.3554    0.9557
proposed method under sparse retrieval. Specifically, we evaluate                      Scifact        0.6791        0.9192   0.6667   0.9107   0.6818    0.9223
the retrieval effectiveness across three incremental configurations:                   Avg.           0.35042       0.6028   0.3448   0.605    0.35314   0.61066
(1) Few-shot Prompting (F), which establishes a baseline using a                      Table 4: Results on five datasets comparing different Key-
basic prompt format devoid of external constraints; (2) Few-shot +                    words Extraction strategy.
Keyword Guidance (F+K), which enhances the base prompt by
incorporating extracted document keywords to lexically anchor the
generation; and finally, our full method, (3) Doc2Query++, which
extends F+K by integrating Topic Coverage Guidance (derived via                       term-frequency weighting amplifying mismatches from coverage-
BERTopic) to encourage the generation of queries that cover high-                     induced novel vocabulary, diluting original document signals in
level semantic aspects. As shown in Table 3, we observe a consistent                  the inverted index and favoring exact overlaps over broad expan-
and monotonic improvement in retrieval performance from F to                          sions—a shortfall prior methods exacerbate through uncontrolled
F+K to Doc2Query++ across all evaluated datasets. This clear trend                    generation. Nonetheless, topic recall underscores Doc2Query++’s
supports that both keyword guidance and topic guidance provide                        value in delivering complete expansions, with our Dual-Index Fu-
complementary and positive contributions to the effectiveness and                     sion mitigating sparse noise by isolating query contributions, yield-
utility of the generated queries for boosting retrieval performance.                  ing balanced gains across paradigms.
4.2.2 Effectiveness of Topic Coverage. To better understand the                       4.2.3 Effectiveness of LLM Keyword Selection. To assess the im-
contribution of topic coverage, we analyze how well the generated                     pact of our hybrid keyword selection strategy, we compare three
queries cover the topical content of their source documents and                       keyword sources across BEIR subsets: KeyBERT (document-level
how this affects retrieval performance. Specifically, we compute                      keyword extraction), Topic (aggregated keywords from BERTopic’s
the correlation between topic recall and retrieval performance                        c-TF-IDF per topic), and our LLM-based method, which synthe-
gain, measured as nDCG@10 and Recall@100 improvements over                            sizes both sources for a balanced keyword set. For each, we append
the backbone retriever. We measure topic recall by computing the                      the top-10 selected keywords to the original document before in-
overlap between a document’s gold topics and the topics inferred                      dexing, measuring nDCG@10 (precision-oriented) and Recall@100
from its generated queries. Each query is embedded and compared                       (coverage-oriented) on sparse retrieval (BM25) performance.
to topic centroids (from BERTopic) using cosine similarity. We hard-                     As shown in Table 4, our LLM-based selection yields the high-
assign each query to its nearest centroids, and define recall as:                     est average scores in both nDCG@10 (0.35314) and Recall@100
                              |Assigned Topics ∩ Gold Topics|                         (0.61066), outperforming the next best average scores in both preci-
            Topic Recall =                                                 (1)        sion and recall metrics. These results also clearly validate the un-
                                       |Gold Topics|
                                                                                      derlying motivations of our hybrid strategy by confirming the Pre-
   As shown in Figure 2, across BEIR subsets, topic recall correlates                 cision vs. Recall trade-off in keyword sources: KeyBERT gen-
strongly and positively with performance gains in dense retrieval,                    erally outperforms Topic in nDCG@10 (precision), as document-
as topic coverage enriches embeddings with diverse semantic sig-                      grounded terms reinforce existing signal. Conversely, Topic-based
nals—novel terms from underrepresented facets integrate smoothly                      selection outperforms KeyBERT in Recall@100 on most datasets
via vector averaging in models like Contriever, enhancing latent                      (4 out of 5), demonstrating that topic-level terms introduce nec-
matches without precision loss. In sparse retrieval, however, cor-                    essary diversity and broader vocabulary to boost coverage. Our
relations weaken or turn negative. We attribute this to BM25’s                        LLM selection successfully synthesizes these complementary
                                                                                                                                                                           Kuo et al.


             No Expansion       Append        Dual-Index       Gain (%)                  0.30                               Doc2Query nDCG@10
 Dataset                                                                                                                    Doc2Query Recall@100                           0.60
             N@10 R@100 N@10 R@100 N@10 R@100 N@10 R@100                                                                    Ours (30 q): nDCG@10=0.2972, Recall@100=0.6197
                                                                                         0.29                                                                              0.59
 NFCorpus    0.331   0.295   0.332   0.294   0.361   0.321    8.9    8.8
 SCIDOCS     0.146   0.374   0.154   0.399   0.173   0.414   12.1    3.8                 0.28                                                                              0.58
 FiQA-2018   0.332   0.656   0.322   0.669   0.369   0.682   11.1    1.9

                                                                                                                                                                              Recall@100
                                                                                         0.27                                                                              0.57

                                                                               nDCG@10
 Arguana     0.330   0.956   0.352   0.971   0.361   0.974   2.6     0.2
 Scifact     0.657   0.947   0.656   0.917   0.729   0.958   10.9    1.2                                                                                                   0.56
                                                                                         0.26
Table 5: Performance comparison between No-Expansion,                                                                                                                      0.55
                                                                                         0.25
Append, and Dual-Index strategies across five datasets. Gain
                                                                                                                                                                           0.54
is computed as values of Dual-Index - Second Best)/Second                                0.24
                                                                                                                                                                           0.53
Best in percentage.                                                                      0.23
                                                                                                0 30 50   100         200         300         400          500       600
                                                                                                                Number of Generated Queries per Document


                                                                           Figure 3: Retrieval performance (nDCG@10 and Recall@100)
strengths, generating a balanced final keyword set that establishes
                                                                           on FiQA-2018 with varying numbers of generated queries
strong guidance for the subsequent topic-coverage-guided query
                                                                           using Doc2Query. Performance peaks around 100 queries
generation framework.
                                                                           and degrades afterward, while our coverage-aware method
4.2.4 Effectiveness of Dual-Index Fusion. To assess the effective-         (30 queries) outperforms even the best Doc2Query setting.
ness of our proposed Dual-Index Fusion strategy for dense retrieval,
we compare two dense indexing strategies for each document ex-
pansion method: the Append strategy, which is identical to sparse          As shown in Figure 3, both nDCG@10 and Recall@100 increase as
retrieval document expansion where generated queries are simply            more queries are added, peaking at around 100 queries. However,
concatenated to the original text before encoding, and our proposed        beyond that point, performance drops significantly, revealing a
Dual-Index Fusion strategy (Section 3.4), which encodes the orig-          saturation point where excessive queries introduce redundancy or
inal text and generated queries independently and aggregates their         noise rather than improving coverage. In contrast, Doc2Query++
scores via weighted fusion at retrieval time. As shown in Table 5, the     proves that effectiveness is a function of topical breadth, not just
Dual-Index Fusion approach consistently outperforms the simpler            query quantity. Our method uses only 30 queries per document,
Append strategy across all evaluated QG methods, datasets, and             yet outperforms Doc2Query at its optimal point (nDCG@10: 0.2972
metrics. These consistent improvements align with prior work sug-          vs. 0.2902; Recall@100: 0.6197 vs. 0.5981). Naive scaling cannot
gesting that naively appending generated queries often degrades            substitute for structured, coverage-aware query generation.
strong dense bi-encoders by integrating excessive semantic noise
into the original document embeddings [51]. In contrast, Dual-Index        5       Conclusion
Fusion enables more robust retrieval by preserving both the origi-         This work revisits document expansion in the era of LLM, arguing
nal document and the generated query information independently             that coverage, not quantity, is the missing dimension in neural ex-
before aggregating their scores.                                           pansion. Through Doc2Query++, we demonstrate that structuring
                                                                           query generation around a document’s latent topics fundamentally
4.2.5 Impact of Fusion Weight on Retrieval Performance. We con-
                                                                           changes how expansions contribute to retrieval — turning a pre-
ducted an analysis of the fusion weight 𝛼 in our Dual-Index Fusion
                                                                           viously ad-hoc process into one that is interpretable, controllable,
strategy, revealing its critical role in balancing text and query con-
                                                                           and generalizable across domains. Our findings yield several key
tributions, with detailed results in Figure 4 (Appendix). Precision
                                                                           takeaways for the IR community: (1) Coverage-guided expansion
(nDCG@10) peaks at 𝛼 ≈ 0.3–0.5 for FiQA and 𝛼 ≈ 0.5–0.6 for
                                                                           consistently outperforms uncontrolled generation, confirming that
SCIDOCS, declining as query dominance (𝛼 → 1.0) undermines
                                                                           diversity and completeness drive retrieval gains; (2) The proposed
ranking accuracy. Recall rises with 𝛼, enhancing coverage, but all
                                                                           Dual-Index Fusion reframes expansion for dense models, showing
methods drop at 𝛼 = 1.0, highlighting text embeddings’ essential
                                                                           that decoupling text and generated queries converts what was once
semantic depth. This positions 𝛼 as a precision–recall tuner, with
                                                                           harmful noise into a complementary retrieval signal; and (3) when
optimal values (≃ 0.3–0.6) maximizing ranking quality and higher
                                                                           guided by topic and keyword, LLMs can act as structured knowl-
settings boosting recall, suggesting potential for dynamic optimiza-
                                                                           edge expanders, suggesting a path toward controllable and domain-
tion. Notably, Doc2Query and Doc2Query– show recall declines for
                                                                           agnostic IR augmentation. Beyond performance, Doc2Query++
𝛼 > 0, underperforming text-only baselines due to their expansions’
                                                                           highlights an important conceptual shift: document expansion need
limited semantic diversity.
                                                                           not rely solely on data-driven fine-tuning but can instead be ar-
4.2.6 Effect of Query Quantity on Retrieval Performance. A key             chitecturally constrained to ensure semantic completeness. This
research question we sought to answer is: Why do we need to con-           principle invites future research on (1) adaptive topic control mecha-
sider topic coverage when generating queries? Wouldn’t generating          nisms that dynamically adjust expansion according to document or
more queries eventually cover all aspects of a document? To inves-         query characteristics and (2) retrieval-informed feedback loops that
tigate this, we designed an experiment using the FiQA-2018 dataset         iteratively refine topic coverage based on observed retrieval gaps.
under sparse retrieval, scaling the number of Doc2Query-generated          Also, extending these ideas to multilingual and cross-modal set-
queries per document from 0 up to 600 (e.g., 30, 50, 100, 200, etc.).      tings further offers a compelling test of Doc2Query++’s generality,
Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion


pushing toward a generation framework that is not only effective                         [23] Maarten Grootendorst. 2020. KeyBERT: Minimal keyword extraction with BERT.
but also adaptive and interpretable across retrieval paradigms.                               doi:10.5281/zenodo.4461265
                                                                                         [24] Maarten Grootendorst. 2022. BERTopic: Neural topic modeling with a class-based
                                                                                              TF-IDF procedure. arXiv preprint arXiv:2203.05794 (2022).
                                                                                         [25] Ben He and Iadh Ounis. 2009. Studying Query Expansion Effectiveness. In
References                                                                                    Advances in Information Retrieval, Mohand Boughanem, Catherine Berrut,
 [1] Payal Bajaj, Daniel Campos, Nick Craswell, Li Deng, Jianfeng Gao, Xiaodong               Josiane Mothe, and Chantal Soule-Dupuy (Eds.). Springer Berlin Heidelberg,
     Liu, Rangan Majumder, Andrew McNamara, Bhaskar Mitra, Tri Nguyen, et al.                 Berlin, Heidelberg, 611–619.
     2016. Ms marco: A human generated machine reading comprehension dataset.            [26] Thomas Hofmann. 2013. Probabilistic latent semantic analysis. arXiv preprint
     arXiv preprint arXiv:1611.09268 (2016).                                                  arXiv:1301.6705 (2013).
 [2] Bodo Billerbeck and Justin Zobel. 2004. Questioning query expansion: An exam-       [27] Gautier Izacard, Mathilde Caron, Lucas Hosseini, Sebastian Riedel, Piotr Bo-
     ination of behaviour and parameters. In Proceedings of the 15th Australasian             janowski, Armand Joulin, and Edouard Grave. 2021. Unsupervised dense in-
     database conference-Volume 27. 69–76.                                                    formation retrieval with contrastive learning. arXiv preprint arXiv:2112.09118
 [3] Steven Bird and Edward Loper. 2004. NLTK: The Natural Language Toolkit.                  (2021).
     In Proceedings of the ACL Interactive Poster and Demonstration Sessions. As-        [28] Vitor Jeronymo, Luiz Bonifacio, Hugo Abonizio, Marzieh Fadaee, Roberto Lotufo,
     sociation for Computational Linguistics, Barcelona, Spain, 214–217. https:               Jakub Zavrel, and Rodrigo Nogueira. 2023. Inpars-v2: Large language mod-
     //aclanthology.org/P04-3031/                                                             els as efficient dataset generators for information retrieval. arXiv preprint
 [4] David M. Blei, Andrew Y. Ng, and Michael I. Jordan. 2003. Latent dirichlet               arXiv:2301.01820 (2023).
     allocation. J. Mach. Learn. Res. 3, null (March 2003), 993–1022.                    [29] SeongKu Kang, Bowen Jin, Wonbin Kweon, Yu Zhang, Dongha Lee, Jiawei Han,
 [5] Luiz Bonifacio, Hugo Abonizio, Marzieh Fadaee, and Rodrigo Nogueira. 2022.               and Hwanjo Yu. 2025. Improving scientific document retrieval with concept
     Inpars: Unsupervised dataset generation for information retrieval. In Proceedings        coverage-based query set generation. In Proceedings of the Eighteenth ACM
     of the 45th International ACM SIGIR Conference on Research and Development               International Conference on Web Search and Data Mining. 895–904.
     in Information Retrieval. 2387–2392.                                                [30] Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng,
 [6] Vera Boteva, Demian Gholipour, Artem Sokolov, and Stefan Riezler. 2016. A                Cody Hao Yu, Joseph Gonzalez, Hao Zhang, and Ion Stoica. 2023. Efficient
     full-text learning to rank dataset for medical information retrieval. In European        memory management for large language model serving with pagedattention. In
     Conference on Information Retrieval. Springer, 716–722.                                  Proceedings of the 29th symposium on operating systems principles. 611–626.
 [7] Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan,              [31] Jimmy Lin, Rodrigo Nogueira, and Andrew Yates. 2022. Pretrained transformers
     Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda               for text ranking: Bert and beyond. Springer Nature.
     Askell, et al. 2020. Language models are few-shot learners. Advances in neural      [32] Craig Macdonald and Nicola Tonellotto. 2020. Declarative Experimentation
     information processing systems 33 (2020), 1877–1901.                                     inInformation Retrieval using PyTerrier. In Proceedings of ICTIR 2020.
 [8] Aditi Chaudhary, Karthik Raman, and Michael Bendersky. 2023. It’s All Relative!–    [33] Macedo Maia, Siegfried Handschuh, André Freitas, Brian Davis, Ross McDermott,
     A Synthetic Query Generation Approach for Improving Zero-Shot Relevance                  Manel Zarrouk, and Alexandra Balahur. 2018. Www’18 open challenge: financial
     Prediction. arXiv preprint arXiv:2311.07930 (2023).                                      opinion mining and question answering. In Companion proceedings of the the
 [9] Kevin Clark, Minh-Thang Luong, Quoc V Le, and Christopher D Manning. 2020.               web conference 2018. 1941–1942.
     Electra: Pre-training text encoders as discriminators rather than generators.       [34] Watheq Mansour, Shengyao Zhuang, Guido Zuccon, and Joel Mackenzie. 2024.
     arXiv preprint arXiv:2003.10555 (2020).                                                  Revisiting document expansion and filtering for effective first-stage retrieval. In
[10] Arman Cohan, Sergey Feldman, Iz Beltagy, Doug Downey, and Daniel S Weld.                 Proceedings of the 47th international ACM SIGIR conference on Research and
     2020. Specter: Document-level representation learning using citation-informed            Development in information retrieval. 186–196.
     transformers. arXiv preprint arXiv:2004.07180 (2020).                               [35] Leland McInnes and John Healy. 2017. Accelerated hierarchical density based
[11] Arman Cohan, Sergey Feldman, Iz Beltagy, Doug Downey, and Daniel S. Weld.                clustering. In 2017 IEEE international conference on data mining workshops
     2020. SPECTER: Document-level Representation Learning using Citation-                    (ICDMW). IEEE, 33–42.
     informed Transformers. In ACL.                                                      [36] mukaj. 2024. mukaj/fin-mpnet-base. https://huggingface.co/mukaj/fin-mpnet-
[12] Kevyn Collins-Thompson. 2009. Reducing the risk of query expansion via                   base Model card on Hugging Face.
     robust constrained optimization. In Proceedings of the 18th ACM Conference          [37] Rodrigo Nogueira, Jimmy Lin, and AI Epistemic. 2019. From doc2query to
     on Information and Knowledge Management. New York, NY, USA, 837–846.                     docTTTTTquery. Online preprint 6, 2 (2019).
     doi:10.1145/1645953.1646059                                                         [38] Rodrigo Nogueira, Wei Yang, Jimmy Lin, and Kyunghyun Cho. 2019. Document
[13] Nick Craswell, David Hawking, and Stephen Robertson. 2001. Effective                     expansion by query prediction. arXiv preprint arXiv:1904.08375 (2019).
     site finding using link anchor information. In Proceedings of the 24th              [39] Christos H Papadimitriou, Hisao Tamaki, Prabhakar Raghavan, and Santosh
     annual international ACM SIGIR conference on Research and development in                 Vempala. 1998. Latent semantic indexing: A probabilistic analysis. In Proceedings
     information retrieval. 250–257.                                                          of the seventeenth ACM SIGACT-SIGMOD-SIGART symposium on Principles
[14] Zhuyun Dai, Vincent Y Zhao, Ji Ma, Yi Luan, Jianmo Ni, Jing Lu, Anton Bakalov,           of database systems. 159–168.
     Kelvin Guu, Keith B Hall, and Ming-Wei Chang. 2022. Promptagator: Few-shot          [40] Jeremy Pickens, Matthew Cooper, and Gene Golovchinsky. 2010. Reverted index-
     dense retrieval from 8 examples. arXiv preprint arXiv:2209.11755 (2022).                 ing for feedback and expansion. In Proceedings of the 19th ACM international
[15] Pritam Deka, Anna Jurek-Loughrey, et al. 2022. Evidence Extraction to Validate           conference on Information and knowledge management. 1049–1058.
     Medical Claims in Fake News Detection. In International Conference on Health        [41] Nils Reimers and Iryna Gurevych. 2019. Sentence-BERT: Sentence Embed-
     Information Science. Springer, 3–15.                                                     dings using Siamese BERT-Networks. In Proceedings of the 2019 Conference on
[16] Laura Dietz, Manisha Verma, Filip Radlinski, and Nick Craswell. 2017. TREC               Empirical Methods in Natural Language Processing. Association for Computa-
     Complex Answer Retrieval Overview.. In TREC.                                             tional Linguistics. https://arxiv.org/abs/1908.10084
[17] Matthijs Douze, Alexandr Guzhva, Chengqi Deng, Jeff Johnson, Gergely Szilvasy,      [42] Nils Reimers and Iryna Gurevych. 2021. sentence-transformers/all-mpnet-base-
     Pierre-Emmanuel Mazaré, Maria Lomeli, Lucas Hosseini, and Hervé Jégou. 2024.             v2. https://huggingface.co/sentence-transformers/all-mpnet-base-v2
     The Faiss library. (2024). arXiv:2401.08281 [cs.LG]                                 [43] S. E. Robertson and S. Walker. 1994. Some Simple Effective Approximations to
[18] Miles Efron, Peter Organisciak, and Katrina Fenlon. 2012. Improving re-                  the 2-Poisson Model for Probabilistic Weighted Retrieval. In SIGIR ’94, Bruce W.
     trieval of short texts through document expansion. In Proceedings of the                 Croft and C. J. van Rijsbergen (Eds.). Springer London, London, 232–241.
     35th international ACM SIGIR conference on Research and development in              [44] Victor Sanh, Albert Webson, Colin Raffel, Stephen H Bach, Lintang Sutawika,
     information retrieval. 911–920.                                                          Zaid Alyafeai, Antoine Chaffin, Arnaud Stiegler, Teven Le Scao, Arun Raja, et al.
[19] Nadav Eiron and Kevin S McCurley. 2003. Analysis of anchor text for web                  2021. Multitask prompted training enables zero-shot task generalization. arXiv
     search. In Proceedings of the 26th annual international ACM SIGIR conference             preprint arXiv:2110.08207 (2021).
     on Research and development in informaion retrieval. 459–460.                       [45] Sonal Sannigrahi, Thiago Fraga-Silva, Youssef Oualil, and Christophe Van Gy-
[20] George W. Furnas, Thomas K. Landauer, Louis M. Gomez, and Susan T. Dumais.               sel. 2024. Synthetic query generation using large language models for virtual
     1987. The vocabulary problem in human-system communication. Commun.                      assistants. In Proceedings of the 47th International ACM SIGIR Conference on
     ACM 30, 11 (1987), 964–971.                                                              Research and Development in Information Retrieval. 2837–2841.
[21] Mitko Gospodinov, Sean MacAvaney, and Craig Macdonald. 2023. Doc2Query–:            [46] Falk Scholer, Hugh E Williams, and Andrew Turpin. 2004. Query association
     when less is more. In European Conference on Information Retrieval. Springer,            surrogates for web search. Journal of the American Society for Information
     414–422.                                                                                 Science and Technology 55, 7 (2004), 637–650.
[22] Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Ab-             [47] Tao Tao, Xuanhui Wang, Qiaozhu Mei, and ChengXiang Zhai. 2006. Language
     hishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schel-                  model information retrieval with document expansion. In Proceedings of the
     ten, Alex Vaughan, et al. 2024. The llama 3 herd of models. arXiv preprint               Human Language Technology Conference of the NAACL, Main Conference.
     arXiv:2407.21783 (2024).                                                                 407–414.
                                                                                                                                                                                                                                                                  Kuo et al.


[48] Nandan Thakur, Nils Reimers, Andreas Rücklé, Abhishek Srivastava, and Iryna                                                                                                       A.1   Prompt for Topic Name Refinement
     Gurevych. 2021. Beir: A heterogenous benchmark for zero-shot evaluation of
     information retrieval models. arXiv preprint arXiv:2104.08663 (2021).                                                                                                               Few-shot Template for Natural Language Topic Name Gen-
[49] Henning Wachsmuth, Shahbaz Syed, and Benno Stein. 2018. Retrieval of the
     best counterargument without prior topic knowledge. In Proceedings of the                                                                                                           eration
     56th Annual Meeting of the Association for Computational Linguistics (Volume
     1: Long Papers). 241–251.                                                                                                                                                           You will extract a short topic label from given documents and keywords.
[50] David Wadden, Shanchuan Lin, Kyle Lo, Lucy Lu Wang, Madeleine van Zuylen,                                                                                                           Here are four examples of topics you created before:
     Arman Cohan, and Hannaneh Hajishirzi. 2020. Fact or fiction: Verifying scientific                                                                                                   Example 1
     claims. arXiv preprint arXiv:2004.14974 (2020).                                                                                                                                     Sample texts from this topic:
[51] Orion Weller, Kyle Lo, David Wadden, Dawn Lawrie, Benjamin Van Durme,                                                                                                               • But if you believe the price will go down, the only way to buy low and
     Arman Cohan, and Luca Soldaini. 2023. When do generative query and document                                                                                                            sell high is to sell first and buy later.
     expansions fail? a comprehensive study across methods, retrievers, and datasets.                                                                                                    • With your comment, you have stated that your scenario is that you
     arXiv preprint arXiv:2309.08541 (2023).                                                                                                                                                believe that the stock will go up long term, but you also believe that the
[52] THW Westerveld, Wessel Kraaij, and Djoerd Hiemstra. 2002. Retrieving web                                                                                                               stock is at a short-term peak and will drop in the near future.
     pages using content, links, urls and anchors. In Tenth Text REtrieval Conference,                                                                                                   • You believe that the stock is a long-term buy, but for some reason you
     TREC-10 2001. National Institute for Science and Technology (NIST), 663–672.                                                                                                           are guessing that the stock will drop in the short-term.
[53] Le Zhao and Jamie Callan. 2010. Term necessity prediction. In Proceedings
     of the 19th ACM international conference on Information and knowledge                                                                                                               Keywords: stock, the stock price, stock price, stock is, the price, buy, sell,
     management. 259–268.                                                                                                                                                                value, share
                                                                                                                                                                                         Topic: Short-Term Stock Trading
                                                                                                                                                                                         Example 2
                                                                                                                                                                                         ...
                                                                                                                                                                                         Example 3
                                                                                                         0.42                                                                            ...
              0.17
                                                                                                                                                                                         Example 4
                                                                                                         0.40                                                                            ...
              0.16




    nDCG@10                                                                                 Recall@100
                                                                                                         0.38
              0.15                                                                                                                                                                       Your Task
                                                                                                                                                                                         Sample texts from this topic: [DOCUMENTS]
                                                                                                         0.36
              0.14         Doc2Query                                                                                  Doc2Query
                                                                                                                                                                                         Keywords: [KEYWORDS]
                           Doc2Query--                                                                                Doc2Query--
                           Zero-shot                                                                                  Zero-shot                                                          **Crucial Output Instruction:**
                           Few-shot                                                                      0.34         Few-shot
              0.13
                           Doc2Query++ (Ours)
                           Text Only ( =0.0)
                                                                                                                      Doc2Query++ (Ours)
                                                                                                                      Text Only ( =0.0)
                                                                                                                                                                                         You MUST generate a single line as your response.
                     0.0     0.1   0.2   0.3    0.4   0.5   0.6   0.7   0.8     0.9   1.0                       0.0     0.1   0.2   0.3    0.4   0.5   0.6   0.7   0.8     0.9   1.0     This line MUST start EXACTLY with ‘topic: ‘ (including the space
                                   (fusion weight for expanded queries index)                                                 (fusion weight for expanded queries index)
                                                                                                                                                                                         after the colon).
                                                                          (a) SCIDOCS                                                                                                    Following ‘topic: ‘, provide ONLY the concise topic label.
                                                                                                                                                                                         Do NOT add any other text, explanations, numbering, markdown,
                                                                                                                                                                                         or any content before or after this single line.
                                                                                                         0.68
              0.36
                                                                                                                                                                                         Topic:
                                                                                                         0.66
              0.34

                                                                                                         0.64


                                                                                            Recall@100
              0.32

    nDCG@10                                                                                              0.62                                                                          A.2   Prompt for Keywords Selection
              0.30

                                                                                                         0.60
                           Doc2Query                                                                                  Doc2Query
              0.28
                           Doc2Query--
                           Zero-shot
                                                                                                                      Doc2Query--
                                                                                                                      Zero-shot
                                                                                                                                                                                         Prompt Template for Keyword Selection
                           Few-shot                                                                      0.58         Few-shot
              0.26         Doc2Query++ (Ours)                                                                         Doc2Query++ (Ours)
                           Text Only ( =0.0)                                                                          Text Only ( =0.0)
                     0.0     0.1   0.2   0.3    0.4   0.5   0.6   0.7   0.8
                                   (fusion weight for expanded queries index)
                                                                                0.9   1.0                       0.0     0.1   0.2   0.3    0.4   0.5   0.6   0.7   0.8
                                                                                                                              (fusion weight for expanded queries index)
                                                                                                                                                                           0.9   1.0     You will receive a document along with a set of candidate keywords. Your
                                                                                                                                                                                         task is to select the keywords that best align with the core theme of the
                                                                        (b) FiQA-2018                                                                                                    document. Exclude keywords that are too broad or less relevant. You may
                                                                                                                                                                                         list up to [final keyword num] keywords, using only the keywords in the
                                                                                                                                                                                         candidate keyword set:
Figure 4: Impact of fusion weight 𝛼 on retrieval performance                                                                                                                             Document: [DOCUMENT]
across different document expansion methods.                                                                                                                                             Candidate keyword set: [Topic-Level Keywords + Document-Level Key-
                                                                                                                                                                                         words]
                                                                                                                                                                                         Final Keywords:



                                                                                                                                                                                       A.3   Prompt for Topic-Coverage Multi-Query
A               Full Prompts for Query Generation                                                                                                                                            Generation
                                                                                                                                                                                         Few-shot Template for Multi-Query Generation from Doc-
Here, we provide all the prompts used in Doc2Query++, including
                                                                                                                                                                                         ument and Keywords
prompts for topic name refinement (described in Section 3.1.2),
Keywords Selection (describe in Section 3.2), and Topic-Coverage                                                                                                                         You are an expert assistant in crafting search queries for a given passage
Multi-Query Generation (described in Section 3.3).2                                                                                                                                      that cover specified topics and make use of given keywords. The following
                                                                                                                                                                                         are some examples:
                                                                                                                                                                                         Example 1
                                                                                                                                                                                         Article: You have a good thing going. One of the luxuries of being invested
                                                                                                                                                                                         in an index fund for the long term is that you don’t have to sweat the
                                                                                                                                                                                         inevitable short term dips in the market. Instead, look at the opportunity
2 Furthermore, we provide the fewshot examples of all the datasets used in topic                                                                                                         that presents itself on market dips: now your monthly investment is get-
refinement and topic-coverage multi-query generation in the anonymous github.                                                                                                            ting in at a lower price. Buy low, sell high. Don’t lose money. These are
https://anonymous.4open.science/r/doc2queryPlusPlus-41BB/
Doc2Query++: Topic-Coverage based Document Expansion and its Application to Dense Retrieval via Dual-Index Fusion



     common mantras for long term investment mentality. 5-8 years is plenty
     of time – I’d call it medium-term. As you get closer to your goals (2-3 years
     out) you should start slowly moving money out of your index fund and
     start dollar cost averaging out into cash or short-term bonds (but that’s
     another question). Keep putting money in, wait, and sell high. If it’s not
     high, wait another year or two to buy the house. A lot of people do the
     opposite for their entire lives: buying high, panic selling on the dips, then
     buying again when it goes up. That’s bad! I recommend a search on dollar
     cost averaging, which is exactly what you are doing right now with your
     monthly investments.
     Topics: Index-fund investing, Dollar-cost averaging, Investment horizon
     planning
     Keywords: index fund, long-term investment, market dips, "buy low, sell
     high", "don’t lose money", medium-term horizon (5–8 years), cash/short-
     term bonds, panic selling, monthly contributions, dollar cost averaging
     Generated Queries:
     • How does dollar cost averaging help with index fund investing during
         market dips?
     • When should I transition from index funds to cash or short-term bonds
         for medium-term goals?
     • What are the benefits of long-term investment strategy versus panic
         selling during market downturns?
     Example 2
     ...
     Example 3
     ...
     Example 4
     ...
     Example 5
     ...
     Example 6
     ...


     Your Task:
     Now generate 3 relevant queries for this passage that collectively cover
     specified topics by using given keywords:
     Passage: <document 𝑑 >
     Topics: <topics 𝑇𝑑 >
     Keywords: <keywords 𝐾𝑑 >
     Queries:

