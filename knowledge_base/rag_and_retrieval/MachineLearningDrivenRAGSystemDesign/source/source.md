# Machine Learning-Driven RAG System Design
PDF: https://arxiv.org/abs/2611.36150 (source.pdf not copied: 3577743 bytes > 2 MB limit; run dir /Users/sergii/.local/share/agentic_factory/distill/dec-distill-13-1796363260/source.pdf)
Source: https://arxiv.org/abs/2611.36150
Kind: pdf
Fetched: 2026-12-04T05:47:44.302584+00:00
Tool: pdftotext

                                               Machine Learning-Driven RAG System Design


                                        Anastasia Orlova1 , Nina Gubina1 , Aleksei Dmitrenko1 , Arsen Sarkisyan1 , Nikita Vetoshkin1 ,
                                             Anastasiia Gorbunova1 , Ivan Dubrovsky2 , Julia Razlivina1 , Bogdan Neterebskii1 ,
                                                                            Andrei Dmitrenko1,3
                                                         1
                                                             Center for AI in Chemistry, ITMO University, St. Petersburg, Russia
                                                              2
                                                                NSS Lab, AI Institute, ITMO University, St. Petersburg, Russia




arXiv:2611.36150v2 [cs.AI] 2 Dec 2026
                                                                              3
                                                                                D ONE AG, Zurich, Switzerland

                                                                              andrei.dmitrenko@d-one.ai


                                                                                           Abstract
                                                  Retrieval-Augmented Generation (RAG) has become a standard approach for
                                                  grounding large language models in external knowledge, yet its performance
                                                  depends critically on a large number of interacting design choices. Systematic opti-
                                                  mization of these choices remains costly, as each configuration must be evaluated
                                                  through full pipeline execution. In this work, we propose to treat RAG optimization
                                                  as a prediction problem, using surrogate models to approximate the functional
                                                  dependencies between configuration parameters and performance metrics. Using
                                                  a stage-wise configurable RAG framework, we conduct large-scale experiments
                                                  across three chemistry QA domains, systematically evaluating 648 configurations
                                                  per domain and publicly releasing the resulting datasets of configurations and
                                                  evaluation metrics. Surrogate models trained on this data achieve strong predictive
                                                  accuracy (R2 ≥ 0.84 across all metrics and domains), and SHAP-IQ-based analy-
                                                  sis of the learned models reveals consistent parameter interaction patterns across
                                                  domains — despite substantial differences in corpus characteristics. We exploit this
                                                  cross-domain regularity in transfer experiments: surrogate predictions generalize to
                                                  unseen domains without target-domain training data on two transfer-robust metrics,
                                                  and achieve full transfer across all six metrics with as little as 10% of target-domain
                                                  data for selected domain pairs. Finally, we apply surrogate models to optimize
                                                  RAG configurations over an expanded search space of 61,152 candidates, recov-
                                                  ering top-performing configurations in seconds rather than days, with gains of up
                                                  to +0.09 in key retrieval and generation evaluation metrics. Together, these results
                                                  demonstrate that RAG design spaces are structured, transferable, and efficiently
                                                  optimizable via surrogate modeling.


                                        1    Introduction
                                        Retrieval-Augmented Generation (RAG) has become a standard paradigm for open-domain question
                                        answering, addressing limitations of large language models (LLMs) in factual reliability, up-to-date
                                        knowledge, and domain-specific expertise [1, 2]. A typical RAG system consists of a retrieval
                                        component, which fetches relevant passages from a knowledge base, and a generative model, which
                                        conditions both on those passages and the initial query to produce an answer [3]. Despite impressive
                                        results, RAG remains difficult to tune: performance depends sensitively on a large number of design
                                        choices, including chunk size, retriever type, reranking strategies, and others [4, 5]. These parameters
                                        interact in complex, non-linear ways, making RAG optimization a computationally expensive process
                                        that typically relies on extensive brute-force experimentation [4]. This challenge is further exacerbated
                                        by domain specificity: optimal configurations vary substantially across domains due to differences in

                                        40th Conference on Neural Information Processing Systems (NeurIPS 2026).
content structure, terminology, and query distributions [6]. Existing approaches, which often treat
domains uniformly and optimize components in isolation, fail to capture these domain-dependent
interactions [7, 8].
Scientific domains pose additional challenges for RAG [9, 10, 11]. In scientific domains both the
structure of knowledge and the distribution of queries differ substantially from general-purpose text.
For example, in chemistry, documents are long and densely packed with domain-specific terminology
and highly specified illustrations, and small errors in retrieval can lead to significant drops in answer
accuracy. Moreover, chemistry is inherently heterogeneous, spanning multiple subfields, each with
distinct data characteristics and linguistic patterns [12, 13, 14, 15, 16]. This makes chemistry a
challenging and representative testbed for studying RAG behavior.
The structured yet domain-dependent behavior of RAG performance suggests that, despite its apparent
complexity, the design space may exhibit underlying regularities that can be learned and exploited. We
therefore ask: Can RAG performance be modeled with a surrogate that generalizes across different
domains and supports efficient optimization? To enable systematic investigation, we introduce a
RAG-based system for question answering over chemical literature. Using three QA datasets from
different chemical domains, we perform a large-scale exploration of the RAG configuration space,
evaluating 648 distinct configurations per domain. Our contributions are fourfold:

      1. We train machine learning models to predict RAG evaluation metrics from configuration
         parameters. We demonstrate that these models achieve strong predictive performance with
         R2 ≥ 0.84 across all domains and metrics, suggesting that RAG configuration space can
         be effectively modeled within a given domain. We publicly release all datasets of RAG
         configurations and evaluation metrics to facilitate future research.
      2. Through feature importance analysis, we find that despite variations in corpus characteristics
         across domains, consistent patterns emerge in the importance and interactions of RAG
         parameters. This suggests that insights derived from the surrogate model are likely to
         generalize across domains. At the same time, the analysis reveals several findings that
         contradict common assumptions: reranking can hurt performance, hybrid search is not
         always beneficial, and LLM choice is not the dominant factor — patterns that are invisible
         to standard empirical evaluation.
      3. By evaluating surrogate models across multiple domains, we identify two RAG performance
         metrics, namely Golden DOI Recall and Scientific Fact Recall, that remain robust under
         transfer. These stable metrics can therefore be used to reliably model and predict RAG
         performance in new domains. Moreover, we show that incorporating as little as 10% of
         target-domain data enables transfer across all evaluated metrics for selected domain pairs.
      4. We leverage surrogate models to guide RAG parameter optimization. Validating the predicted
         configurations in real-world experiments reveals that the identified configurations improve
         overall RAG quality broadly: while optimizing for only two target metrics, we observe gains
         of up to +0.08 in Cosine Similarity, +0.09 in ROUGE-L Recall, and +0.06 in Golden DOI
         MRR across non-target metrics. This demonstrates the feasibility of machine learning-driven
         RAG system design.

The code for the experimental pipeline and the constructed dataset of RAG configurations
with corresponding evaluation metrics are publicly available at https://github.com/ai-chem/
RAG-system-design.

2   Related Work

RAG for scientific QA. RAG has emerged as the dominant paradigm for scientific question
answering across diverse domains, where factual precision, multi-step reasoning, and deep domain-
specific knowledge are essential [17, 18, 19, 20, 21]. Chemistry QA is particularly demanding, as
it involves retrieval and reasoning over molecular properties, reaction conditions, and experimental
protocols and has prompted the development of dedicated evaluation frameworks [22, 23, 24, 25].
These works primarily focus on dataset construction and end-to-end performance evaluation, treating
RAG configuration as fixed or tuned heuristically. As a result, the question of whether effective RAG
configurations generalize across different domains has not been systematically studied. We address


                                                   2
this gap directly, showing that surrogate models trained on one chemical domain can guide effective
RAG optimization in another.

Hyperparameter tuning in RAG systems. Early approaches to RAG configuration relied on
heuristic choices or manual grid search, treating design decisions as largely independent and domain-
agnostic [4, 26, 27, 28, 29]. As the complexity of RAG pipelines grew, it became clear that exhaustive
search was insufficient, prompting the development of dedicated optimization frameworks that
formalize the search over configuration spaces [30, 31, 32, 33, 34]. More recently, automated
approaches have emerged that treat RAG tuning as a search problem, reducing the need for manual
intervention through algorithm-driven exploration [8, 35, 36, 37]. However, existing methods
primarily focus on sequential evaluation of candidate configurations and use surrogate models
only implicitly for search guidance on a specific dataset. In contrast, surrogate-based optimization in
AutoML explicitly models the relationship between hyperparameters and downstream performance
[38, 39, 40]. To the best of our knowledge, surrogate modeling has not previously been applied
to RAG configuration spaces for interpretable analysis of parameter interactions and cross-domain
optimization. In this work, we treat RAG performance as a learnable function of configuration
parameters, enabling systematic analysis of interaction effects, efficient optimization without repeated
pipeline evaluations, and transfer of configuration knowledge across domains.


3   Experimental Framework

RAG framework. To enable systematic experimentation with RAG configurations, we develop a
stage-wise configurable RAG system designed to support natural-language querying of chemistry
research literature. The system combines hybrid semantic search — fusing dense vector retrieval with
sparse full-text search — with an LLM generation backend to produce grounded, contextually accurate
responses to research questions. Ingested scientific articles are parsed from PDF, cleaned, chunked,
and indexed in both a PostgreSQL vector store and a full-text search engine (Meilisearch [41]),
enabling simultaneous lexical and semantic retrieval across the literature corpus. Multimodal retrieval
is supported through parallel indexing of extracted scientific figures using vision-language embeddings
(OpenCLIP [42]), allowing the system to surface relevant tables and images alongside textual evidence.
The system’s modular architecture decouples the retrieval, reranking, and generation stages, permitting
independent configuration of embedding models, rerankers, and LLM backends without changes to
the core pipeline. Answer quality is assessed through a built-in evaluation framework. A detailed
description of the system is provided in Appendix A. RAG system implementation is available at
https://github.com/ai-chem/ChemX-RAG.

Benchmark. To systematically evaluate the performance of different configurations of the RAG sys-
tem, we select three chemistry QA datasets spanning distinct subdomains: Oxazolidinone Antibiotics
(OA), Chelate Metal Complexes (MC), and Nanozymes (NZ). Each question is linked to its source
document and supporting evidence, enabling joint evaluation of retrieval and generation quality.
These datasets are part of SPECTRA, a broader chemistry QA benchmark comprising more than
2000 questions across 8 subdomains and 6 scenario types of increasing complexity. A description of
the benchmark composition and taxonomy is provided in Appendix B. For each of the three selected
datasets, we construct a representative subset of 50 question–answer pairs covering 5 single-turn
scenarios (10 questions per scenario), ensuring balanced coverage of question scenarios and answer
types. This representative subset enables systematic evaluation of hundreds of RAG configurations
while remaining feasible in terms of runtime and cost. The three datasets used in this study are
publicly available at https://github.com/ai-chem/RAG-system-design.

RAG configuration space and evaluation metrics. To study the behavior of our RAG system
in a controlled and systematic manner, we define a configuration space comprising 648 possible
configurations (Figure 1B). This space captures the key design choices across all stages of the pipeline,
spanning parameters associated with document processing, retrieval, reranking, and generation. Each
configuration is evaluated on 50 selected questions within a domain using the following set of metrics:

       • Retrieval metrics: Golden DOI Recall measures whether at least one relevant document is
         retrieved, while Golden DOI MRR reflects how highly the correct document is ranked.


                                                   3
       • Generation metrics: These metrics assess similarity between the generated and reference
         answers. Cosine Similarity captures embedding-based semantic similarity, BERTScore
         Recall measures semantic coverage using contextual embeddings, and ROUGE-L Recall
         evaluates sequence overlap. Domain-specific correctness is captured by Scientific Fact
         Recall. See Appendix D for details.

For each metric, we report the average value across 50 questions in the benchmark, yielding a single
performance vector per configuration and domain.

Corpus-level features. To quantitatively analyze the differences between the domains and to enable
modeling of domain-dependent RAG performance, we represent each articles corpus using a set of
descriptive features capturing statistical, structural, linguistic, and semantic properties.

       • Statistical features describe corpus size and document length distribution: number of docu-
         ments in the corpus, average document length (in tokens), standard deviation of document
         lengths, and total number of tokens in the corpus.
       • Structural features capture document organization and multimodal content: fraction of
         documents containing tables, fraction of documents containing figures, average number of
         sections per document, and average number of references per document.
       • Linguistic features characterize textual complexity and domain specificity: average sen-
         tence length (in words), number of unique tokens in the corpus, ratio of unique tokens to
         total tokens, fraction of domain-specific terms, and fraction of text containing chemical
         formulas or LaTeX expressions.
       • Embedding-based features summarize the semantic structure of the corpus using docu-
         ment embeddings: variance of document embeddings, average cosine similarity between
         document embeddings, and number of clusters estimated via k-means.

These features provide a compact representation of domain characteristics and enable the surrogate
model to capture differences between datasets and generalize across domains. A comprehensive
description of each feature is provided in Appendix C.

Experimental workflow. Our experimental pipeline consists of several stages, as illustrated in
Figure 1. We begin by selecting three QA datasets (OA, MC, NZ) from SPECTRA, each comprising
five question scenarios and a total of 150 questions. We then define a combinatorial RAG configuration
space covering 648 distinct parameter settings. Each configuration is evaluated using a suite of metrics
capturing both generation quality and retrieval quality. In parallel, we extract corpus-level descriptors
that characterize each domain in terms of scale, structure, language, and semantic properties. We
perform large-scale RAG experiments across all configurations and selected domains, resulting in
configuration–performance datasets that aggregate metric values across questions. These datasets
are then used to train surrogate models that approximate the mapping from RAG parameters to
performance metrics augmented with corpus-level features in cross-domain settings to provide
the model with domain context. Finally, the trained surrogates enable efficient exploration and
optimization of the RAG design space, allowing us to identify high-performing configurations.

4     Experiments and Results
4.1   Surrogate Modeling of RAG Design Space

For each of the three domains, we build a supervised dataset consisting of 648 data points. Each
point corresponds to a specific RAG configuration and six evaluation metrics obtained by running the
RAG system under that configuration. We publicly release these datasets at https://github.com/
ai-chem/RAG-system-design to facilitate future research on RAG configuration modeling and
optimization. These datasets serve as the basis for training surrogate models to predict evaluation
metrics from RAG parameters (see Appendix E for implementation details).
Given the strong predictive performance of the surrogate models (R2 ≥ 0.84 across all domains and
metrics; Table 9), we treat their learned representations as reliable proxies for the true RAG configu-
ration space and apply SHAP-IQ [43] to analyze the contribution of individual RAG parameters and


                                                   4
 A. Chemistry Benchmark                                    D. Corpus-Level Features                                     F. Surrogate Modeling
                                                                                   #1       #N
  Articles from   OA            MC           NZ              .md                                                           RAG       Сorpus            Cross-domain
    3 domains                                                                                                            Configs     features          generalization
                                                                                                                                                           OA
      10 QAs ×
                                                                                                           Surrogate models
   5 scenarios                                                Articles               Chunks        Embedding Map                                        NZ       MC
                       10 × 5     10 × 5   10 × 5                                                                            OA MC NZ
   per domain
                           scenario_1                                                                                        OA + N% MC                Importance
 Ready-to-use              scenario_2          150 QA                Scale: docs tokens chars                                    ...                   analysis
                             ...
   benchmark                                               Corpus    Structure: tables figures sections
 with 150 QAs              scenario_5
                                                          features   Language: terms chemicals formulas                  Predicted generation
                                                                     Semantics: variance similarity                        metrics retrieval
 B. RAG Configuration Space
   search_mode 3         chunk_size/overlap 4              E. Large-Scale Experiments                                   G. RAG Optimization
  [dense, sparse,      [1200/300, 800/200,
  hybrid]              500/125, 300/75]                          Domains            Configurations         QAs           Expanded configuration space
   reranker 3            dense_k 3                                  3             ×      648       ×        50            61152 configs
  [jina-reranker-m0,   [5, 10, 20]
  none, zerank-1]                                                                                                        Multi-objective Optuna search
   llm_model 2           sparse_k 3                                               Systematic RAG runs                                     config
  [gpt-oss-20b,        [5, 10, 20]                                                                                          Optuna
  mistral-small3.2]
                                                                                                                                                     Surrogate
                                                                                   Score & aggregate                       sampler        N trials   model
   3 × 3 × 2 × 4 × 3 × 3 = 648 configs
                                                                                                                                          scores
                                                                     Configuration-performance datasets
                                                                                                                                Optimization settings
 C. Evaluation Metrics                                      Config       Metric 1       Metric 2    ...   Metric 6        Within-domain        Cross-domain
                                                             C1                                     ...                    OA      OA            MC    NZ
  At the beginning of 2023, compound
  S587 (also known as TBAJ‑587) was in                       C2                                     ...
                                                    RAG                                                                  Select high-performing configurations
  a Phase 1 clinical trial                                    ...           ...             ...     ...      ...
                                                                                                                   OA
                                                                                                                          search_mode reranker
                                                             CN                                     ...
  ✓ Generation Quality          ✓ Retrieval Quality                                                                       llm_model sparse_k dense_k
   cosine_similarity            golden_doi_recall              ...          ...             ...     ...      ...          chunk_size/overlap
                                                               CN                                   ...            MC
   rouge_l_recall               golden_doi_mrr                                                                           RAG validation
   bert_score_recall                                           ...          ...             ...     ...      ...
                                                                                                                         Optimized
                                                               CN                                   ...            NZ              vs Best grid          ↑ / ↓
   scientific_fact_recall                                                                                                 config       config



Figure 1: End-to-end pipeline for modeling and optimizing the RAG design space. Starting from
a multi-domain chemistry benchmark (A), we define a combinatorial RAG configuration space
(B) and perform large-scale RAG evaluations (E) to construct configuration–performance datasets.
Each configuration is assessed using multiple quality metrics (C). We augment experiments with
corpus-level features (D) and use the resulting datasets to train surrogate models (F), which are further
used to guide RAG optimization (G).


their higher-order interactions. As shown in Figure 2B, the overall density of feature interactions and
the distribution of importance across parameters vary: e.g., in OA the interaction network is relatively
dense, indicating a broader set of viable parameter combinations, whereas in MC and NZ it is more
concentrated around a few dominant features, suggesting a more constrained configuration space.
These interaction structures surface several non-obvious findings that would be difficult to detect
through standard empirical evaluation. First, reranking consistently exhibits a negative main effect in
OA and MC — contrary to the widespread assumption that rerankers improve RAG performance.
Second, hybrid search consistently exhibits low main effects across all three domains, suggesting
that the benefit of combining dense and sparse retrieval is corpus-dependent. Third, and perhaps
most surprisingly, LLM choice has a weaker effect than commonly assumed: the common intuition
that a more capable LLM always yields better results does not hold uniformly across configurations
and domains. These patterns are invisible to standard grid search or manual ablations, which lack
the statistical power to disentangle main effects from interactions — underscoring the value of
surrogate-based analysis as a diagnostic tool for RAG design.
Surprisingly, despite the substantial differences in structural integrity, linguistic patterns, and statistical
properties across three domains (as shown in Figure 2A), the SHAP-IQ analysis reveals remarkably
consistent patterns across all three domains. In particular, parameters related to the underlying
language model and reranker choice consistently exhibit the strongest negative effects. Similarly,
retrieval-related components, such as chunk-size, dense-k and sparse-k, repeatedly appear as
central nodes in the interaction networks. The persistence of these motifs across domains suggests
that RAG performance is governed by shared mechanisms that generalize beyond domain-specific
corpus characteristics, suggesting that insights from one domain can inform RAG design in others.
We additionally asses the robustness of these interpretations to changes in the RAG configuration
space (see Appendix G). Extending the set of generation models to include Qwen3-8B reveals that


                                                                                        5
A. Domain Corpus-Level Analysis                                      /    OA         MC       NZ
                                      Statistical                                     Structural                                Linguistic                      Embedding
                                                                                                                                                                                                    PCA




 Normalized value




B. RAG Parameters Importance                                   /    Pairwise Interactions:          negative         positive   / Main Effects:      negative     positive

OA                                                                              MC                   dense-search
                                                                                                                                                  NZ                    dense-search
                               dense-search                                                                                                                                              sparse-k
                                                    sparse-k                                                          sparse-k
                    hybrid-search                                                         hybrid-search                                                   hybrid-search

                                                               dense-k                                                            dense-k                                                             dense-k

     sparse-search                                                               sparse-search                                                    sparse-search

                                                                   chunk-size                                                        chunk-size                                                         chunk-size

 jina-reranker-m0                                                               jina-reranker-m0                                                  jina-reranker-m0

                                                         mistral-small3.2                                                   mistral-small3.2                                                   mistral-small3.2
                    no-reranker                                                            no-reranker                                                    no-reranker
                                               gpt-oss-20b                                                           gpt-oss-20b
                                    zerank-1                                                              zerank-1                                                                      gpt-oss-20b
                                                                                                                                                                             zerank-1



Figure 2: The analysis of the RAG configuration space across three chemistry domains. (A) Compari-
son of corpus characteristics across three domains: structural, linguistic, embeddings and statistical
features are each compressed via PCA into a single aggregate score, enabling compact cross-domain
comparison. (B) Feature interaction networks reveal both domain-specific structure and shared
patterns: while OA exhibits a denser interaction graph and MC/NZ are more concentrated around
a few dominant parameters, key components—particularly language model and retrieval-related
parameters—consistently emerge as central across all domains.


the direction of certain feature contributions remains relatively stable, while their magnitudes and
interaction patterns are more sensitive to the composition of the configuration space. These findings
suggest that surrogate-based analysis can uncover persistent dependencies among RAG parameters,
although quantitative importance estimates should be interpreted in the context of the specific design
space considered.

4.2                 Generalization Across Domains

To assess whether surrogate models generalize beyond a single domain, we first evaluate whether
models trained on one domain are directly applied to a different domain without any target-domain
data. Table 1 reports R2 scores for different combinations of training and test domains. We observe
that generalization performance varies substantially across metrics. In particular, metrics such as
Golden DOI Recall and Scientific Fact Recall are consistently predicted with high R2 across all
train–test combinations. Golden DOI MRR also transfers reasonably well in most cases, with the
notable exception of the NZ → OA pair, where R2 = 0. Together, these results indicate that Golden
DOI Recall, Scientific Fact Recall, and — in most cases — Golden DOI MRR capture aspects of
RAG behavior that are stable across domains and can therefore be reliably transferred from one
domain to another.
We then study another transfer setting, where a model trained on a source domain is augmented
with a limited amount of the target domain data. Specifically, we train a LightGBM model with
default parameters on one full domain dataset and incrementally add a fraction of the target domain
experiments. Since this setting combines configurations from multiple domains into a single training
dataset, we incorporate PCA-compressed corpus-level features to provide the model with a compact
representation of domain characteristics, enabling it to distinguish and adapt to different data distribu-
tions. As shown in Figure 4, when augmented with a complete source domain dataset, as little as 10%


                                                                                                               6
Table 1: Out-of-domain generalization of surrogate models measured by R2 scores across RAG
performance metrics. All standard deviations are < 0.01. Golden DOI Recall and Scientific Fact
Recall achieve consistently high R2 across all train–test combinations, indicating that these metrics
reflect stable and transferable properties of RAG systems across domains.
Train    Test   BERTScore        Cosine        Golden        Golden        ROUGE-L        Scientific Fact
                  Recall        Similarity    DOI MRR       DOI Recall      Recall            Recall
         NZ         0.63           0.39           0.74          0.92          0.63              0.83
MC
         OA         0.52           0.52           0.67          0.70          0.60              0.88
         MC        −0.05          −0.05           0.48          0.88          0.01              0.76
NZ
         OA        −1.69          −0.69           0.00          0.57         −0.47              0.61
         MC         0.76           0.64           0.70          0.77          0.61              0.90
OA
         NZ         0.43           0.10           0.56          0.76          0.43              0.73



of the target domain’s data (∼ 65 real RAG experiments) is sufficient to achieve strong predictive
performance with R2 > 0.8 across all metrics for certain domain pairs (MC+NZ, OA+NZ). This is
particularly notable given that MC and OA concern small molecules, while NZ covers nanomaterials
— suggesting that effective transfer is possible even across substantially different chemical domains.
This result has important practical implications for the computational efficiency of RAG optimization.
Evaluating all 648 configurations requires approximately 324 compute-hours per domain, assuming
an average runtime of 30 minutes per configuration. In contrast, cross-domain adaptation requires
only 65 additional RAG evaluations (approximately 32.5 compute-hours) to achieve strong predictive
performance for selected domain pairs, reducing the target-domain evaluation cost by nearly an order
of magnitude once a source-domain surrogate is available.

4.3     RAG Parameter Optimization via Surrogate Modeling

As a proof-of-concept, we evaluate whether surrogate models are sufficiently accurate to guide RAG
configuration optimization. Importantly, we extend the search space to 61,152 possible candidates
beyond the configurations observed during training, thereby testing the surrogate’s ability to generalize
to previously untested configurations. We treat the surrogates as objective functions within an Optuna-
based [44] multi-objective hyperparameter search, jointly optimizing for Golden DOI Recall and
Scientific Fact Recall — metrics that demonstrated strong robustness in transfer experiments. The
optimizer produces a Pareto-optimal set of configurations, from which we retain only those whose
predicted performance exceeds that of the top configurations observed in the original RAG design
space. The configurations identified as optimal are then evaluated on the actual RAG system to
obtain ground-truth performance. Full implementation details, including search space definition and
candidate selection procedure, are provided in Appendix H.
For our experiments we consider three settings that reflect different levels of target-domain data
availability:

         • In-domain transfer. The surrogate is trained on a given domain and used to optimize RAG
           configurations for that same domain.
         • Augmented transfer. The surrogate is trained on a full source-domain dataset augmented
           with a small fraction (10–20%) of target-domain experiments. This simulates a practical
           scenario where some target-domain data is available but exhaustive evaluation is infeasible.
         • Out-of-domain transfer. The surrogate is trained on two full source domains with no
           target-domain data. This represents the most challenging transfer setting, testing whether
           knowledge from two domains is sufficient to guide optimization in a third. We focus on
           NZ as the target domain, where transfer occurs across a fundamental chemical boundary —
           from small-molecule chemistry (OA, MC) to nanomaterials.

As demonstrated in Figure 3, surrogate-guided optimization consistently identifies configurations
that lie in the proximity of the Pareto front. In other words, while optimizing for Golden DOI Recall
and Scientific Fact Recall, we identify configurations consistently ranking among the best across
all metrics for all three domains and transfer settings. Interestingly, some configurations show only
minor improvements for the two target metrics, while delivering +0.08 for Cosine Similarity, +0.09
for ROUGE-L Recall, and +0.06 for Golden DOI MRR (see more examples of such configurations


                                                   7
                                     Base    In-domain       Augmented   Out-of-domain

      OA                                MC                                               NZ




Figure 3: RAG configuration optimization results across three domains (OA, MC, NZ). Each subplot
shows configurations from the original grid search plotted by mean retrieval metrics (Golden DOI
Recall, Golden DOI MRR) and mean generation metrics (Cosine Similarity, BERTScore Recall,
ROUGE-L Recall, Scientific Fact Recall), with colored points highlighting configurations identified
by surrogate-guided optimization under three settings: in-domain, augmented transfer, and out-of-
domain transfer. Across all domains and settings, the identified configurations consistently lie on or
near the Pareto front of the original grid search, demonstrating that surrogate-guided optimization
reliably discovers high-performing configurations across both retrieval and generation metrics.


in Appendix H). Such cases highlight the practical utility of the surrogate-guided optimization,
since the two optimization targets serve as reliable proxies for overall RAG performance. Notably,
Optuna completes 1 surrogate-guided trial in ∼ 0.03 seconds in contrast to approximately 30 minutes
required to execute a standalone RAG experiment (including document processing, RAG run, and
metrics evaluation). Beyond reducing the computational cost of exploring candidate configurations,
surrogate-guided optimization also makes more effective use of a limited real RAG evaluations
budget. This is demonstrated by its comparison with the random-search baseline, where it achieves
a 100% win rate across all three domains, compared to 10–30% for random search under the same
simulated evaluation budget (see Appendix H.3 for details).


5     Discussion

Our results collectively support the concept of ML-driven RAG system design. While this work
focuses on scientific RAG in the chemistry domain, the underlying framework is domain-agnostic
and applicable to any setting where RAG pipeline evaluation is costly. In the following, we discuss
four aspects of this concept in detail: the interpretable structure exposed by surrogate models, the
potential for cross-domain transfer to reduce experimentation cost, the broader implications for RAG
system design in a rapidly evolving ecosystem, the current limitations of the approach, and directions
for further research.

5.1   From Black Box to Structured Design Space

Our results demonstrate that the RAG configuration space is not a black box — it can be efficiently
modeled with compact, accurate surrogate models that expose interpretable structure. Beyond
predictive accuracy, surrogate-based analysis via SHAP-IQ reveals parameter interactions that would
be practically invisible through empirical experimentation alone. Manual ablations, which typically
vary one parameter at a time, cannot capture higher-order interaction effects, and this limitation has
practical consequences: configurations that appear optimal under single-parameter ablations may
in fact be suboptimal, because their performance depends on parameter combinations that ablations
never jointly explore.
Another insight that can be derived from the feature importance analysis is that some parameters
that are widely considered to be impactful for RAG appear to have a rather modest contribution. In
SHAP-IQ plots, we observed that for some domains, reranking strategies or hybrid search modes
consistently exhibit low or no main effects. This suggests that engineering effort directed at these


                                                         8
components may yield limited returns and that practitioners would be better served by focusing on
the parameters that vividly drive performance.
The consistency of some patterns across domains with substantially different corpus characteristics
suggests that they reflect intrinsic properties of the RAG pipeline architecture itself, rather than
artifacts of any particular dataset. More broadly, this challenges the common assumption that
RAG tuning is inherently domain-specific: while corpus characteristics do influence the optimal
configuration, some aspects of the underlying interaction structure remain stable, suggesting that
principled RAG design can be grounded in transferable, data-driven insights rather than purely
domain-specific heuristics.

5.2   Reducing Experimentation via Cross-Domain Transfer

Surrogate models trained on one domain retain partial predictive validity when applied to another.
Even without any target-domain experiments, models transfer reasonably well on Golden DOI Recall
and Scientific Fact Recall. This suggests that the core retrieval and generation behavior of a RAG
pipeline is partly governed by configuration choices that are stable across domains, even when corpus
characteristics differ substantially. Moreover, with as little as 10% of target-domain data — as few as
65 RAG experiments — full predictive accuracy is recovered across all metrics for selected domain
pairs. To put this in perspective, 65 configurations are approximately equivalent to a grid of merely 3
parameters with 4 values each — a minimal exploration effort that is nonetheless sufficient to achieve
high surrogate accuracy.
Together, these findings point to a practical two-stage strategy for deploying RAG systems in new
domains: begin with a source-domain surrogate for cheap initial optimization, then refine with a
small number of target-domain experiments. This approach substantially reduces the cost of RAG
configuration without sacrificing predictive accuracy.

5.3   Towards ML-Driven RAG System Design

The landscape of RAG system design is not static. LLMs are evolving rapidly: effective context
windows are growing, multimodal capabilities are expanding, and reasoning abilities are improving.
Each of these advances has direct implications for RAG architecture. Parameters that represent
critical bottlenecks under one generation of models may become negligible under the next, while new
components and interaction patterns emerge. These dynamics render exhaustive manual tuning in-
creasingly inadequate as a design methodology. Surrogate-based configuration analysis offers a more
principled alternative: rather than re-running large-scale experiments each time the underlying models
or infrastructure change, a surrogate model can be updated incrementally and queried efficiently to
identify high-performing configurations. Beyond optimization, such models provide interpretable
estimates of parameter importance and interaction structure, enabling systematic understanding of
which pipeline components drive performance and how this changes as the ecosystem evolves. We
argue that ML-driven RAG design of this kind should become a standard methodology for building
and maintaining domain-specific retrieval systems, standalone or embedded in agentic solutions.

5.4   Limitations

Several limitations of the proposed approach should be noted. First, surrogate generalization is not
guaranteed for domains that differ substantially from those seen during training — corpora with
highly unusual structural or statistical properties may fall outside the learned distribution. Second, the
quality of the surrogate depends critically on the diversity of the initial configuration grid: a poorly
designed or overly narrow grid may yield a surrogate that is accurate within a limited region of the
search space but unreliable when extrapolating to unseen configurations. Third, our analysis assumes
a fixed and predefined set of RAG parameters, which may not capture the full complexity of more
heterogeneous pipeline architectures — such as those involving query rewriting, multi-step retrieval,
or dynamic context selection.

5.5   Future Work

Beyond the contributions of this work, surrogate-based RAG design raises a number of interesting
questions that warrant further investigation. First, broader validation across a larger and more diverse


                                                    9
set of domains — both within chemistry and beyond — is needed to confirm the generality of
the observed patterns. Second, an important open question concerns the deployment of surrogate
models in real-world RAG systems, where data distributions are not static. In production settings,
corpus characteristics, query distributions, and available pipeline components may shift over time.
Understanding how surrogate models degrade under such drift and how they can be efficiently
updated or recalibrated without rerunning large-scale experiments is a critical step towards practical
adoption of ML-driven RAG design. Closely related to this is the question of moving from offline to
online optimization. While the current framework operates in an offline setting, extending it to an
online regime — where the surrogate is updated incrementally as new evaluations become available
and actively guides the selection of the most informative configurations to evaluate next — would
enable continuous, cost-efficient RAG optimization as pipelines and data evolve. Finally, future work
could explore how different optimization objectives and candidate selection strategies influence the
final RAG configurations. A systematic comparison of alternative selection strategies and objective
formulations could help identify trade-offs between retrieval and generation quality and develop more
robust approaches to surrogate-guided RAG optimization across diverse domains.

6   Conclusion
We present a proof-of-concept for ML-driven RAG system design — a paradigm in which surrogate
models replace exhaustive experimentation as the primary tool for understanding and optimizing RAG
configuration spaces. Using three chemistry QA domains as a testbed, we construct datasets of 648
RAG configurations per domain and show that surrogate models accurately predict evaluation metrics
from RAG parameters. SHAP-IQ-based analysis reveals consistent and counterintuitive interaction
patterns across domains that would be difficult to detect through standard empirical evaluation. We
further demonstrate that surrogate models generalize across domains. Surrogate-guided search over
an expanded configuration space identifies high-performing configurations in seconds rather than
days — a result that underscores the broader potential of ML-driven RAG system design for efficient,
interpretable, and transferable pipeline optimization.

7   Acknowledgments
This work was supported by the Ministry of Economic Development of the Russian Federation (IGK
000000C313925P4C0002), agreement No139-15-2025-010.

References
 [1] Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman
     Goyal, Heinrich Küttler, Mike Lewis, Wen tau Yih, Tim Rocktäschel, Sebastian Riedel, and
     Douwe Kiela. Retrieval-augmented generation for knowledge-intensive nlp tasks, 2021.
 [2] Gautier Izacard and Edouard Grave. Leveraging passage retrieval with generative models for
     open domain question answering. In Proceedings of the 16th conference of the european chapter
     of the association for computational linguistics: main volume, pages 874–880, 2021.
 [3] Yunfan Gao, Yun Xiong, Xinyu Gao, Kangxiang Jia, Jinliu Pan, Yuxi Bi, Yixin Dai, Jiawei Sun,
     Haofen Wang, Haofen Wang, et al. Retrieval-augmented generation for large language models:
     A survey. arXiv preprint arXiv:2312.10997, 2(1):32, 2023.
 [4] Xiaohua Wang, Zhenghua Wang, Xuan Gao, Feiran Zhang, Yixin Wu, Zhibo Xu, Tianyuan
     Shi, Zhengyuan Wang, Shizheng Li, Qi Qian, et al. Searching for best practices in retrieval-
     augmented generation. In Proceedings of the 2024 Conference on Empirical Methods in Natural
     Language Processing, pages 17716–17736, 2024.
 [5] Sofia Bennani and Charles Moslonka. A systematic analysis of chunking strategies for reliable
     question answering, 2026.
 [6] Shamane Siriwardhana, Rivindu Weerasekera, Elliott Wen, Tharindu Kaluarachchi, Rajib
     Rana, and Suranga Nanayakkara. Improving the domain adaptation of retrieval augmented
     generation (rag) models for open domain question answering. Transactions of the Association
     for Computational Linguistics, 11:1–17, 2023.


                                                 10
 [7] Matan Orbach, Ohad Eytan, Benjamin Sznajder, Ariel Gera, Odellia Boni, Yoav Kantor, Gal
     Bloch, Omri Levy, Hadas Abraham, Nitzan Barzilay, et al. An analysis of hyper-parameter
     optimization methods for retrieval augmented generation. arXiv preprint arXiv:2505.03452,
     2025.
 [8] Jia Fu, Xiaoting Qin, Fangkai Yang, Lu Wang, Jue Zhang, Qingwei Lin, Yubo Chen, Dongmei
     Zhang, Saravan Rajmohan, and Qi Zhang. Autorag-hp: Automatic online hyper-parameter
     tuning for retrieval-augmented generation. In Findings of the Association for Computational
     Linguistics: EMNLP 2024, pages 3875–3891, 2024.
 [9] Akari Asai, Jacqueline He, Rulin Shao, Weijia Shi, Amanpreet Singh, Joseph Chee Chang, Kyle
     Lo, Luca Soldaini, Sergey Feldman, Mike D’Arcy, et al. Synthesizing scientific literature with
     retrieval-augmented language models. Nature, pages 1–7, 2026.
[10] Ines Besrour, Jingbo He, Tobias Schreieder, and Michael Färber. Squai: Scientific question-
     answering with multi-agent retrieval-augmented generation. In Proceedings of the 34th ACM
     International Conference on Information and Knowledge Management, page 6603–6608. ACM,
     November 2025.
[11] Junyong Lin, Lu Dai, Ruiqian Han, Yijie Sui, Ruilin Wang, Xingliang Sun, Qinglin Wu, Min
     Feng, Hao Liu, and Hui Xiong. Scirgen: Synthesize realistic and large-scale rag dataset for
     scientific research, 2025.
[12] Xuan Wang, Vivian Hu, Xiangchen Song, Shweta Garg, Jinfeng Xiao, and Jiawei Han. Chemner:
     Fine-grained chemistry named entity recognition with ontology-guided distant supervision. In
     Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing,
     pages 5227–5240, 2021.
[13] Anastasia Vepreva, Julia Razlivina, Mariia Eremeyeva, Nina Gubina, Anastasia Orlova, Aleksei
     Dmitrenko, Kapranova Xenia, Susan Jyakhwo, Nikita A Vasilev, Arsen Sarkisyan, et al. Chemx:
     A collection of chemistry datasets for benchmarking automated information extraction. In
     The Thirty-ninth Annual Conference on Neural Information Processing Systems Datasets and
     Benchmarks Track.
[14] Anastasia Vepreva, Julia Razlivina, Maria Eremeeva, Nina Gubina, Anastasia Orlova, Aleksei
     Dmitrenko, Ksenya Kapranova, Susan Jyakhwo, Nikita Vasilev, Arsen Sarkisyan, et al. Bench-
     marking agentic systems in automated scientific information extraction with chemx. arXiv
     preprint arXiv:2510.00795, 2025.
[15] Keith T Butler, Daniel W Davies, Hugh Cartwright, Olexandr Isayev, and Aron Walsh. Machine
     learning for molecular and materials science. Nature, 559(7715):547–555, 2018.
[16] Taketomo Isazawa and Jacqueline M Cole. Single model for organic and inorganic chemical
     named entity recognition in chemdataextractor. Journal of chemical information and modeling,
     62(5):1207–1213, 2022.
[17] Pradeep Dasigi, Kyle Lo, Iz Beltagy, Arman Cohan, Noah A Smith, and Matt Gardner. A dataset
     of information-seeking questions and answers anchored in research papers. In Proceedings
     of the 2021 Conference of the North American Chapter of the Association for Computational
     Linguistics: Human Language Technologies, pages 4599–4610, 2021.
[18] Yoonjoo Lee, Kyungjae Lee, Sunghyun Park, Dasol Hwang, Jaehyeon Kim, Hong-in Lee,
     and Moontae Lee. Qasa: advanced question answering on scientific articles. In International
     Conference on Machine Learning, pages 19036–19052. PMLR, 2023.
[19] Haotian Chen, Qingqing Long, Meng Xiao, Xiao Luo, Wei Ju, Chengrui Wang, Xuezhi Wang,
     Yuanchun Zhou, and Hengshu Zhu. Scirerankbench: Benchmarking rerankers towards scientific
     retrieval-augmented generated llms. arXiv preprint arXiv:2508.08742, 2025.
[20] Shruti Singh, Nandan Sarkar, and Arman Cohan. Scidqa: A deep reading comprehension dataset
     over scientific papers. In Proceedings of the 2024 Conference on Empirical Methods in Natural
     Language Processing, pages 20908–20923, 2024.


                                                11
[21] Tim Baumgärtner, Ted Briscoe, and Iryna Gurevych. Peerqa: A scientific question answering
     dataset from peer reviews. In Proceedings of the 2025 Conference of the Nations of the Americas
     Chapter of the Association for Computational Linguistics: Human Language Technologies
     (Volume 1: Long Papers), pages 508–544, 2025.
[22] Geemi P Wellawatte, Huixuan Guo, Magdalena Lederbauer, Anna Borisova, Matthew Hart,
     Marta Brucka, and Philippe Schwaller. Chemlit-qa: a human evaluated dataset for chemistry
     rag tasks. Machine Learning: Science and Technology, 6(2):020601, 2025.
[23] Xianrui Zhong, Bowen Jin, Siru Ouyang, Yanzhen Shen, Qiao Jin, Yin Fang, Zhiyong Lu,
     and Jiawei Han. Benchmarking retrieval-augmented generation for chemistry. arXiv preprint
     arXiv:2505.07671, 2025.
[24] Gongyao Jiang and Qiong Luo. Chemistrag: Table-based retrieval-augmented generation for
     chemistry question answering.
[25] Ivan Dubrovsky, Kamil Fatkhiev, Anastasia Vepreva, Anastasia Orlova, Nina Gubina, Dina
     Shakirova, Rodion Golovinskii, Al Abbass Mohamed, Andrei Dmitrenko, Nikolay O Nikitin,
     et al. Chempaperbench: A multi-domain benchmark for literature-grounded chemical reasoning
     of llm-based multi-agent systems. In 2025 IEEE International Conference on Data Mining
     Workshops (ICDMW), pages 68–75. IEEE, 2025.
[26] Paulo Finardi, Leonardo Avila, Rodrigo Castaldoni, Pedro Gengo, Celio Larcher, Marcos Piau,
     Pablo Costa, and Vinicius Caridá. The chronicles of rag: The retriever, the chunk and the
     generator. arXiv preprint arXiv:2401.07883, 2024.
[27] Siran Li, Linus Stenzel, Carsten Eickhoff, and Seyed Ali Bahrainian. Enhancing retrieval-
     augmented generation: a study of best practices. In Proceedings of the 31st International
     Conference on Computational Linguistics, pages 6705–6717, 2025.
[28] Tolga Şakar and Hakan Emekci. Maximizing rag efficiency: A comparative analysis of rag
     methods. Natural Language Processing, 31(1):1–25, 2025.
[29] Adel Ammar, Anis Koubaa, Omer Nacar, and Wadii Boulila. Optimizing retrieval-augmented
     generation: analysis of hyperparameter impact on performance and efficiency. arXiv preprint
     arXiv:2505.08445, 2025.
[30] Jiajie Jin, Yutao Zhu, Zhicheng Dou, Guanting Dong, Xinyu Yang, Chenghao Zhang, Tong Zhao,
     Zhao Yang, and Ji-Rong Wen. Flashrag: A modular toolkit for efficient retrieval-augmented
     generation research. In Companion Proceedings of the ACM on Web Conference 2025, pages
     737–740, 2025.
[31] Dongkyu Kim, Byoungwook Kim, Donggeon Han, and Matouš Eibich. Autorag: Auto-
     mated framework for optimization of retrieval augmented generation pipeline. arXiv preprint
     arXiv:2410.20878, 2024.
[32] Harcharan Singh Kabbay. Streamlining ai application: Mlops best practices and platform
     automation illustrated through an advanced rag based chatbot. In 2024 2nd International
     Conference on Sustainable Computing and Smart Systems (ICSCSS), pages 1304–1313. IEEE,
     2024.
[33] Matthew Barker, Andrew Bell, Evan Thomas, James Carr, Thomas Andrews, and Umang Bhatt.
     Faster, cheaper, better: Multi-objective hyperparameter optimization for llm and rag systems.
     arXiv preprint arXiv:2502.18635, 2025.
[34] Muhammed Yusuf Kartal, Suha Kagan Kose, Korhan Sevinç, and Burak Aktas. Ragsmith:
     A framework for finding the optimal composition of retrieval-augmented generation methods
     across datasets. arXiv preprint arXiv:2511.01386, 2025.
[35] Xiaqiang Tang, Qiang Gao, Jian Li, Nan Du, Qi Li, and Sihong Xie. Mba-rag: a bandit approach
     for adaptive retrieval-augmented generation through question complexity. In Proceedings of the
     31st International Conference on Computational Linguistics, pages 3248–3254, 2025.


                                                12
[36] Soyeong Jeong, Jinheon Baek, Sukmin Cho, Sung Ju Hwang, and Jong C Park. Adaptive-rag:
     Learning to adapt retrieval-augmented large language models through question complexity. In
     Proceedings of the 2024 Conference of the North American Chapter of the Association for
     Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pages
     7036–7050, 2024.
[37] Siddhant Ray, Rui Pan, Zhuohan Gu, Kuntai Du, Shaoting Feng, Ganesh Ananthanarayanan,
     Ravi Netravali, and Junchen Jiang. Metis: fast quality-aware rag systems with configuration
     adaptation. In Proceedings of the ACM SIGOPS 31st symposium on operating systems principles,
     pages 606–622, 2025.
[38] Frank Hutter, Holger H Hoos, and Kevin Leyton-Brown. Sequential model-based optimization
     for general algorithm configuration. In International conference on learning and intelligent
     optimization, pages 507–523. Springer, 2011.
[39] Jeroen van Hoof and Joaquin Vanschoren. Hyperboost: Hyperparameter optimization by
     gradient boosting surrogate models, 2021.
[40] Martin Wistuba and Josif Grabocka. Few-shot bayesian optimization with deep kernel surrogates,
     2021.
[41] Meilisearch. Meilisearch: An open-source search engine. https://github.com/
     meilisearch/meilisearch. Software, accessed November 2026.
[42] Gabriel Ilharco, Mitchell Wortsman, Ross Wightman, Cade Gordon, Nicholas Carlini, Rohan
     Taori, Achal Dave, Vaishaal Shankar, Hongseok Namkoong, John Miller, Hannaneh Hajishirzi,
     Ali Farhadi, and Ludwig Schmidt. Openclip, July 2021. If you use this software, please cite it
     as below.
[43] Maximilian Muschalik, Hubert Baniecki, Fabian Fumagalli, Patrick Kolpaczki, Barbara Ham-
     mer, and Eyke Hüllermeier. shapiq: Shapley interactions for machine learning. Advances in
     Neural Information Processing Systems, 37:130324–130357, 2024.
[44] Takuya Akiba, Shotaro Sano, Toshihiko Yanase, Takeru Ohta, and Masanori Koyama. Optuna:
     A next-generation hyperparameter optimization framework. In Proceedings of the 25th ACM
     SIGKDD international conference on knowledge discovery & data mining, pages 2623–2631,
     2019.
[45] Datalab. Marker: Convert documents to markdown and json. Software. Accessed November
     2026.
[46] MinIO. MinIO: High-performance s3-compatible object storage. Software. Accessed November
     2026.
[47] pgvector Contributors. pgvector: Open-source vector similarity search for postgresql. Software.
     Accessed November 2026.
[48] Yu. A. Malkov and D. A. Yashunin. Efficient and robust approximate nearest neighbor search
     using hierarchical navigable small world graphs. IEEE Transactions on Pattern Analysis and
     Machine Intelligence, 42(4):824–836, 2020.
[49] Saba Sturua, Isabelle Mohr, Mohammad Kalim Akram, Michael Günther, Bo Wang, Markus
     Krimmel, Feng Wang, Georgios Mastrapas, Andreas Koukounas, Nan Wang, and Han Xiao.
     jina-embeddings-v3: Multilingual embeddings with task lora, 2024.
[50] Jina AI. jina-reranker-m0: Multilingual multimodal reranker. Model card, 2025. Released April
     8, 2025.
[51] Nicholas Pipitone, Ghita Houir Alami, Advaith Avadhanam, Anton Kaminskyi, and Ashley
     Khoo. zELO: Elo-inspired training method for rerankers and embedding models, 2025.
[52] OpenRouter. OpenRouter: Api documentation. Online documentation. Accessed November
     2026.


                                                13
[53] Ollama. Ollama: Run large language models locally. Software. Accessed November 2026.
[54] Jason Priem, Heather Piwowar, and Richard Orr. Openalex: A fully-open index of scholarly
     works, authors, venues, institutions, and concepts. arXiv preprint arXiv:2205.01833, 2022.




                                              14
A     RAG System
A.1   Overview

Our system represents a Retrieval-Augmented Generation pipeline tailored for chemistry research
literature. The system accepts natural-language queries, retrieves the most relevant passages and
figures from a pre-indexed corpus of chemistry articles, and synthesizes a grounded response using
a configurable LLM backend. All generated answers are tied directly to retrieved source material,
mitigating hallucination and ensuring traceability to primary literature. Main system components are
summarized in Table 2.
Table 2: Components of the RAG system, detailing functional modules, implementation technologies,
and their roles.
 Functional Block            Technology                   Role
 PDF Processing              Marker PDF [45]              Converts PDF documents to Markdown and ex-
                                                          tracts embedded images
 Object Storage              MinIO (S3-compatible) [46]   Persists raw PDF files and extracted figure images
 Vector Database             PostgreSQL + pgvector        Stores text and image embeddings; serves approxi-
                             [47] (HNSW [48])             mate KNN queries
 Text Embedding              JinaEmbV3 [49] (1024-dim)    Encodes text chunks and queries into dense vectors
                                                          for semantic retrieval
 Image Embedding             OpenCLIP ViT-B/32 (512-      Encodes extracted scientific figures and text
                             dim) [42]                    queries for multimodal retrieval
 Full-Text Search            Meilisearch [41]             Lexical (sparse) retrieval over the full document
                                                          corpus
 Reranker                    Jina Reranker M0 [50] /      Cross-encoder rescoring of merged dense+sparse
                             Zerank-1 [51]                candidates
 LLM Generation (cloud)      OpenRouter API [52]          Cloud gateway providing access to multiple hosted
                                                          LLMs; model selected by price or throughput
 LLM Generation (local)      Ollama [53]                  Local open-weight inference server



A.2   Document Ingestion and Preprocessing

Articles are ingested from PDF files referenced by a CSV manifest containing document metadata
(DOI, file path, title, publisher, publication year). PDF-to-Markdown conversion is performed by
a Marker PDF server [45], which extracts both textual content and embedded images from each
document. The resulting Markdown is passed through a multi-stage preprocessing pipeline:

      1. Section filtration — A rule-based paragraph filtrator removes non-scientific boilerplate
         sections (preamble, references, acknowledgments, author biographies, ethics statements,
         funding disclosures) to retain only scientifically relevant content.
      2. Table extraction — A dedicated table grabber identifies and extracts chemical data tables,
         preserving captions and surrounding context for retrieval.
      3. Text normalization — A Markdown cleaner removes formatting artifacts and normalizes
         whitespace and symbol encoding.
      4. Chunking — The cleaned text is segmented into fixed-size overlapping chunks using a
         configurable tokenization strategy, ensuring that sentence and paragraph boundaries are
         preserved across chunk boundaries.

A.3   Indexing and Storage

Preprocessed text chunks are encoded using the JinaEmbV3 text embedding model (1024-dimensional
vectors) [49] and stored in a PostgreSQL database extended with the pgvector plugin [47]. A
Hierarchical Navigable Small World (HNSW) [48] index is constructed over the embedding column
to support efficient approximate k-nearest-neighbour (KNN) queries. Concurrently, the same text
chunks are indexed in a Meilisearch [41] full-text search engine to enable lexical retrieval. Extracted
scientific figures are encoded with an OpenCLIP ViT-B/32 vision-language model (512-dimensional
vectors) [42] and stored in a separate image table, also with an HNSW index. Binary artifacts (original
PDFs and image files) are persisted in an S3-compatible object store (MinIO [46]). A hash-based


                                                  15
change-detection mechanism enables incremental reprocessing, so only modified or newly added
documents trigger reindexing.

A.4     Retrieval Pipeline

At query time, the system executes a hybrid search comprising two parallel retrieval branches:

         • Dense retrieval: The user query is encoded with JinaEmbV3, and the top-k most similar text
           chunks are retrieved from the pgvector HNSW index. Optionally, results can be filtered to
           a specific subset of articles by DOI.
         • Sparse retrieval: The same query is issued to Meilisearch, returning an independent ranked
           list of k lexically relevant chunks.

The two ranked lists are fused into a single candidate set using a score averaging strategy: for each
unique chunk that appears in one or both result sets, a combined score is computed as the arithmetic
mean of its dense and sparse scores (treating the score as 0 when the chunk is absent from a branch).
The merged candidates are then sorted by this combined score in descending order.
The merged candidate set is passed to a cross-encoder reranker, which rescores every candidate
against the raw query and produces a final ordering. Two reranker options are supported: Jina
Reranker M0 [50] (default) and Zerank-1 [51] (based on a sentence-transformers CrossEncoder).
All reranked chunks — up to k unique entries are forwarded to the LLM as context; no additional
truncation is applied after reranking. In parallel, the query is encoded with the OpenCLIP text encoder
and a separate image KNN search retrieves the top-k (default k = 5) most relevant scientific figures.
The modular design of the system exposes a flexible configuration space over retrieval and reranking
components. Dense and sparse retrieval can be used independently or jointly in a hybrid setting, the
reranker can be removed or replaced, and retrieval depth parameters (k) for each branch can be tuned
independently. This flexibility enables systematic exploration of RAG system design choices and
their impact on performance.

A.5     Generation

The assembled context — consisting of ranked text chunks and optionally retrieved figures — is
forwarded to the LLM generation backend together with the user’s original query. Generation is
governed by a fixed system prompt that establishes the model’s role and behavior constraints:

      You are a Chemistry Research Assistant with deep expertise. For advanced chemistry
      questions, you must rephrase the query into clear English, call the ‘rag_search‘ tool, and
      synthesise your answer strictly from the tool output. For basic school-level chemistry
      questions, answer directly without calling the tool. For questions unrelated to chemistry,
      politely decline. When ‘rag_search‘ is used, base the answer exclusively on the retrieved
      content. If the tool returns no results or no sufficiently relevant passages, reply: "I did not
      find relevant information in the knowledge base" and do not attempt to answer. If the tool
      returns partial information, answer only within those boundaries and state explicitly what is
      unknown. Always respond in the user’s language. You are permitted to call ‘rag_search‘ at
      most once per user message.

This prompt enforces strict grounding: any query that exceeds basic chemistry knowledge triggers a
retrieval tool call, and empty or irrelevant retrieval results produce an explicit "not found" response
rather than a hallucinated answer.
Two generation backends are supported and are interchangeable via configuration:

         • Ollama: Local inference server supporting open-weight models.
         • OpenRouter: Cloud-based API gateway providing access to a broad model catalog with
           configurable selection by price or throughput.


                                                    16
                  Table 3: Inference configurations of the locally hosted LLMs.

            Parameter         Mistral-Small-3.2-24B      GPT-OSS-20B       Qwen-3-8B
            Temperature                0.15                   1.0              0.6
            Top-p                       0.9                   0.9             0.95
            Top-k                       40                    40               20
            Min-p                       0.0                   0.0              0.0
            Repeat penalty              1.1                   1.1              1.0
            Max tokens               Unlimited             Unlimited        Unlimited
            Quantization             Q4_K_M                Q4_K_M           Q4_K_M
            Thinking mode            Disabled               Enabled          Enabled


In this study, we report experiments using three locally hosted LLMs served via Ollama: Mistral-
Small-3.2-24B, GPT-OSS-20B, and Qwen-3-8B. The models were used with their default inference
parameters (see Table 3).
Responses are streamed token-by-token to the frontend via Server-Sent Events (SSE), minimising
perceived latency. A lightweight Next.js/React web interface serves as the user-facing client.

A.6   Configuration and Deployment

The system is fully containerized and deployed via Docker Compose. All infrastructure services
run as isolated containers with well-defined inter-service communication, enabling reproducible
deployment on a single host or a small cluster. Table 4 lists each deployed service, its technology,
default exposed port, and function within the system.

Table 4: Deployment architecture of the RAG system, summarizing core services, underlying
technologies, and their functional roles.

 Service           Technology         Function
 Application       Python             Hosts the RAG pipeline, REST API, and SSE streaming
 server            (FastAPI     /     endpoint
                   asyncio)
 Vector            PostgreSQL         Stores document chunks, embeddings (text 1024-dim, im-
 database          15 + pgvector      age 512-dim), and article metadata; serves HNSW KNN
                                      queries
 Full-text         Meilisearch        Maintains an inverted index over all text chunks for sparse
 search engine                        retrieval
 Object storage    MinIO (S3-         Persists original PDF files and extracted figure images;
                   compatible)        accessed via S3 API
 PDF conver-       Marker PDF         Converts uploaded PDF documents to structured Mark-
 sion server                          down and extracts embedded images

The pipeline consists of two stages. During ingestion, PDFs are parsed into Markdown and images,
embedded, and indexed across PostgreSQL (dense), Meilisearch (sparse), and MinIO (images).
During inference, a user query triggers parallel dense and sparse retrieval, optional reranking, and
response generation by the configured LLM backend.
All pipeline components — embedding models, retrieval depth, reranker, chunking parameters, and
generation backend — are controlled via a YAML configuration profile without code modification,
enabling systematic experimentation across configurations and document corpora.

A.7   Hardware Requirements

The system requires dedicated GPU hardware due to local LLM inference via Ollama. The minimum
recommended configuration for reproducing the experiments is summarized below. Only one LLM is
loaded at a time, so VRAM requirements are determined by the largest model in use. Embedding


                                                 17
(JinaEmbV3) and reranking (Jina Reranker M0) are served via external APIs and do not contribute to
local VRAM usage. Hardware requirements are summarized in Table 5.

             Table 5: Minimum hardware requirements for reproducing experiments.

 Resource         Minimum         Notes
 GPU VRAM         24 GB           GPT-OSS-20B and Mistral-Small-3.2-24B require ∼12–14 GB at
                                  4-bit quantization
 System RAM       32 GB           ∼16–20 GB for Ollama model weights; remaining memory for
                                  PostgreSQL (∼2 GB), Meilisearch (∼1 GB), MinIO (∼512 MB),
                                  Marker PDF server (∼2 GB), and application server
 CPU              8 cores         Supports parallel ingestion, chunking, and serving of container-
                                  ized services
 Storage          100 GB SSD      Raw PDFs, extracted images (MinIO), PostgreSQL data and
                                  HNSW indexes, and Meilisearch index




                                               18
B     SPECTRA
B.1   Document Corpus

All questions in SPECTRA are grounded in facts from open-access scientific publications (Gold or
Diamond access based on OpenAlex [54]), ensuring full reproducibility and enabling the inclusion of
complete PDF documents in the retrieval corpus. The corpus spans 8 chemical domains selected to
cover diverse data types (numerical measurements, molecular structures, spectroscopic data, reaction
schemes) and research areas (Table 6).
Table 6: Chemical domains in SPECTRA with the number of source articles per domain. Each
domain covers a distinct area of chemistry with characteristic data types.

 Domain                      Description                                              Articles   Questions
 Nanoparticle Antibacteri-   Antibacterial activity of inorganic nanoparticles          41         245
 als                         against standard and multidrug-resistant bacterial
                             strains, characterized by MIC and zone-of-inhibition
                             data.
 Antibiotic-NP Synergy       Combined antibacterial effects of nanoparticles and        40         254
                             conventional antibiotics, including synergy metrics
                             (FIC, fold increase) across standard and MDR strains.
 Nanozymes                   Catalytic properties of enzyme-mimicking nanopar-          40         240
                             ticles, covering composition, morphology, substrate
                             specificity, and kinetic parameters.
 Benzimidazole Antibiotics   Structures and minimum inhibitory concentrations of        40         239
                             benzimidazole-based antibiotics against various bacte-
                             rial species.
 Oxazolidinone Antibiotics   Oxazolidinone-class antibiotic structures and in-          40         246
                             hibitory concentrations against various bacterial
                             species, with extraction provenance metadata.
 Chelate Metal Complexes     Thermodynamic stability constants (log K) of metal-        62         275
                             ligand chelate complexes (Ga, Gd, Tc, Lu) for MRI
                             contrast agent design.
 Eye Drops                   Ophthalmic therapy of the corneal surface and tissues.     30         263
 Supramolecular Drug Sys-    Photostability of pharmaceutical co-crystals and cy-       40         245
 tems                        clodextrin inclusion complexes, relating crystal form
                             and host-guest chemistry to degradation resistance.

Although all domains fall within biomedical and materials chemistry, they differ substantially in
RAG-relevant characteristics such as document length, corpus size, and answer structure.
The retrieval database contains 333 articles: 224 directly referenced by at least one question, and 109
additional topically related articles that serve as retrieval distractors.

B.2   Question Scenarios

Questions are organized into six scenarios targeting distinct reasoning capabilities, from simple fact
extraction to multi-turn dialogue.
      1. Direct Fact Retrieval (Single-hop). Extraction of a specific value or statement from a
         single source. Tests basic retrieval and information extraction. Requires a standard RAG
         configuration.
      2. Sequential Retrieval (Multi-hop). The answer to a first sub-question serves as the search
         key for a second source. Tests query decomposition and chained reasoning.
      3. Conditional Retrieval. Multiple conditions from different sources must be satisfied simul-
         taneously. Tests cross-document reasoning and set intersection.
      4. Comparison. Entities extracted from separate sources must be compared quantitatively or
         qualitatively. Tests parallel retrieval and comparative reasoning.


                                                   19
      5. Aggregation (Set Query). All entities satisfying a condition must be collected from across
         the corpus. Tests retrieval completeness and aggregation.
      6. Multi-turn Dialogue. A sequence of thematically linked questions that may draw on
         different source articles within the same domain. Consecutive questions may share a
         topic, shift to a related subtopic, or address the same entity from a different angle. Tests
         context-dependent retrieval and coherent reasoning across topic transitions.

B.3   Question Modifications

Orthogonally to scenarios, each question may carry one or more of three modification types. These
modifications introduce additional complexity without changing the underlying reasoning pattern.

Multimodal. The answer is obtainable only from a non-textual source and is not duplicated in the
article body. We distinguish two subtypes: table, where the answer must be read from a structured
data table, and image, which covers all visual evidence (spectra, microscopy images, reaction schemes,
plots).

Constrained. The question includes metadata-level conditions that restrict which sources are
relevant: theme constraints specify a topical focus (e.g., “in studies on silver nanoparticles for wound
healing”), temporal constraints reference publication dates or time periods of reported experiments,
and source constraints target specific journals, authors, or article titles.

Negative (Null/Quality). Questions designed to probe robustness: conflicting sources present con-
tradictory answers across papers; incorrect queries contain factually invalid premises; unanswerable
queries have no answer in the corpus. This tests hallucination resistance and appropriate abstention.
The full distribution of questions across the scenario-modification matrix is reported in Table 7.

Table 7: Distribution of questions across the scenario-modification matrix (% of total within each
scenario). “Base” denotes questions without additional modifications. Total count shown as absolute
number.
      Scenario         Base (%)     Multimodal (%)     Constrained (%)     Negative (%)     Total
      1. Single-hop       47.5            29.9                25.1               8.4        646
      2. Multi-hop        20.3            42.4                53.8               9.5        158
      3. Conditional      39.1            33.7                39.1               9.5        169
      4. Comparison       35.5            45.8                21.7              13.3        166
      5. Aggregation      49.1            17.4                41.9               4.2        167
      6. Multi-turn       42.2            29.5                31.8               6.4        701
      Total               42.0            31.3                32.0              7.9         2007




                                                  20
C     Corpus-Level Features
We describe each document collection using a fixed set of deterministic corpus-level features. These
features are computed once per domain from the processed Markdown articles and the corresponding
chunk embeddings. They are designed to capture corpus scale, document organization, linguistic
complexity, and semantic structure, and are used as dataset descriptors for the surrogate model.
For each dataset, let N denote the number of documents, Li the length of document i in tokens, Ci
its length in characters, and ei the normalized document embedding obtained by averaging all valid
chunk embeddings belonging to that document.

C.1   Statistical Features

Document and size features quantify the amount of textual evidence available to the RAG system and
the variability of document lengths across the corpus.

Number of Documents. This feature is defined as the total number of article records in the dataset.
It measures the breadth of the corpus and determines how many source documents may be retrieved
for a question.

Token-Based Document Length. We compute the mean and standard deviation of document
lengths measured in tokens:
                                        N
                                     1 X
                                L̄ =       Li .                                 (1)
                                     N i=1
Together, these statistics capture the typical amount of text per article and the degree of length
heterogeneity in the corpus.

Total TokenPCorpus Size. The total token corpus size is the sum of token counts across all
documents, i Li . Larger corpora increase the retrieval search space and may require different
retrieval depths or chunking strategies.

Character-Based Corpus Size. We also compute the mean, standard deviation, and total corpus
size at the character level. These statistics are included because character length can reflect formatting
density, formula-heavy text, and extraction artifacts that are not fully captured by token counts.

C.2   Structure Features

Structure features characterize how scientific information is organized inside documents. They reflect
the presence of tables, figures, sections, and references, all of which can influence retrieval behavior
and answer grounding.

Tables. We measure both the fraction of documents containing at least one detected table and
the average number of tables per document. Tables are detected from Markdown and HTML table
patterns. These features indicate how often information is presented in structured tabular form rather
than plain prose.

Figures. We measure both the fraction of documents containing at least one detected figure and the
average number of figures per document. Figures are counted using figure captions and non-artifact
image links. These features approximate the degree of multimodal content in the corpus.

Sections. We compute the average number of meaningful Markdown headings per document after
excluding metadata headings such as author information, acknowledgements, funding statements,
and supplementary material. This feature captures the internal segmentation of scientific articles.

References. We compute the average number of bibliography entries detected in the references
section of each document. This provides a proxy for article type and scientific context density.


                                                   21
C.3   Linguistic Features

Linguistic features describe textual complexity and domain specificity. They are computed from
normalized document text using sentence tokenization, lemmatization, and domain-specific named
entity recognition.

Sentence Length. We compute the mean number of tokens per sentence, averaged across documents.
Longer sentences often indicate denser scientific writing and may make both retrieval matching and
generation more challenging.

Vocabulary Size. Vocabulary size is defined as the number of unique lemmas observed across
the dataset. It measures lexical diversity and helps distinguish narrow, repetitive corpora from
heterogeneous corpora containing many distinct terms.

Technical Term Density. We estimate the average fraction of alphabetic word tokens that belong
to recognized scientific or technical term spans. Formula-like spans are excluded so that textual
terminology and symbolic notation are not conflated.

Chemical Name Density. We compute the average fraction of alphabetic word tokens that are
identified as chemical entities by the chemical named entity recognizer. This feature captures how
strongly the corpus is centered on explicit chemical compounds and materials.

Chemical Formula Density. We compute the fraction of lexical tokens that match formula-like
patterns, such as molecular formulas or compact chemical identifiers. This captures symbolic
chemical notation that may be important for exact retrieval.

Formula Density. We measure the fraction of document characters covered by detected LaTeX
expressions. This reflects the amount of mathematical or symbolic notation in the extracted text.

C.4   Embedding Features

Embedding features summarize the semantic geometry of the dataset. Chunk embeddings are first
parsed from the indexed chunk records. For each article, all valid chunk embeddings are averaged to
obtain a document-level vector, and the resulting document vectors are normalized before computing
corpus-level statistics.

Embedding Coverage. We count how many documents have at least one valid chunk embedding.
This feature verifies embedding coverage and distinguishes missing embeddings from genuinely
small corpora.

Embedding Variance. We compute the mean variance of document embeddings across embedding
dimensions. Higher values indicate greater semantic spread among documents, while lower values
suggest a more homogeneous corpus.

Average Pairwise Similarity. We compute the mean cosine similarity between all pairs of document
embeddings:
                                    2       X
                                               cos(ei , ej ),                                (2)
                                M (M − 1) i<j
where M is the number of documents with valid embeddings. This feature measures semantic
coherence of the corpus.

Semantic Cluster Count. We estimate the number of semantic clusters in the dataset using k-
means. Candidate values of k are evaluated up to a maximum of 8, and the final value is selected
using an elbow criterion based on the inertia curve.

Cluster Separation. For the selected clustering, we report the silhouette score when at least two
clusters are present. This statistic measures how well separated the inferred semantic groups are.


                                                22
D     Evaluation Metrics
We evaluate the performance of the selected RAG system configurations using a suite of deterministic
metrics that assess both retrieval quality and answer generation. These metrics are computationally
efficient, reproducible, and do not rely on external language model judgments, ensuring stability
across repeated runs.
The evaluation protocol is structured along the two main stages of the RAG pipeline: retrieval and
generation.

D.1   Retrieval Metrics

Retrieval metrics quantify the ability of the system to identify and rank relevant scientific documents
and text segments. Poor retrieval performance directly propagates to downstream hallucinations in
generation.

Document-Level Retrieval We first evaluate whether the retriever successfully identifies relevant
source documents:

       • Golden DOI Recall. Measures the fraction of ground-truth documents (identified by DOI)
         that are retrieved. Formally, this is the recall between the set of gold DOIs and the DOIs
         associated with retrieved chunks. Values range from 0 to 1.
       • Golden DOI MRR (Mean Reciprocal Rank). Evaluates how highly the first relevant
         document is ranked:
                                                             1
                                                 MRR =          ,                                (3)
                                                           rank
         where rank denotes the position of the first correct document. This metric is particularly
         informative for reranking quality.

D.2   Deterministic Generation Metrics

Generation metrics evaluate the quality of model outputs with respect to a reference answer. Unlike
traditional metrics that penalize verbosity, our evaluation emphasizes recall-oriented completeness,
reflecting the importance of capturing all relevant scientific facts.

Fact-Level Completeness

       • Scientific Fact Recall. The primary metric for generation quality. It decomposes the
         reference answer into atomic statements and uses a Natural Language Inference (NLI)
         model to estimate whether each statement is entailed by the generated output. This approach
         ensures robustness to paraphrasing while penalizing factual inconsistencies.

Semantic and Lexical Completeness

       • BERTScore Recall. Computes semantic similarity between reference and generated text
         using contextual embeddings. Unlike strict fact-based metrics, it tolerates paraphrasing but
         may overlook subtle factual discrepancies.
       • ROUGE-L Recall. Captures the longest common subsequence between reference and
         generated text, reflecting structural alignment and ordering of information.
       • Cosine Similarity. Measures the cosine similarity between embedding representations
         of the generated and reference answers. This metric provides a coarse-grained estimate
         of semantic alignment, capturing overall similarity in meaning but being less sensitive to
         fine-grained factual correctness.




                                                  23
E    ML Pipeline
Data Processing Raw experimental tables containing RAG configuration parameters and evaluation
scores are split into input features and a multi-dimensional target matrix. For each dataset, the data
are randomly shuffled and split into training and test subsets using an 80/20 split with a fixed random
seed of 42.

Model Training The task is formulated as multi-output regression. The pipeline trains 5 ensemble-
based candidate models: CatBoost, XGBoost, LightGBM, ExtraTrees, and Random Forest. A
shared preprocessing stage is applied before model fitting: numerical features are standardized with
StandardScaler, while categorical features are encoded using one-hot encoding. Models that do
not natively support multi-output regression are wrapped with MultiOutputRegressor, so that one
regressor is trained per target metric. Each candidate model is evaluated using three-fold shuffled
cross-validation on the training set. The optimization criterion is RMSE averaged over all predicted
targets.

Best Model Selection Model selection is performed in two stages. First, all candidate model
families are ranked by cross-validated RMSE. The top-performing models are then passed to the
hyperparameter tuning stage using grid search (parameter grids are represented in Table 8). Hyperpa-
rameter tuning uses the same three-fold cross-validation protocol and minimizes RMSE. After tuning,
the model with the lowest cross-validated RMSE is selected as the final model. To estimate the
stability of the selected configuration, the best tuned model is refitted 5 times with different random
seeds, and the pipeline reports mean and standard deviation of train and test RMSE, MAE, and R².

                       Table 8: Hyperparameter grids used for model tuning.

                     Model             Parameter                 Values
                     CatBoost          iterations                250, 400, 600
                                       learning_rate             0.03, 0.06
                                       depth                     3, 4, 6, 8
                                       l2_leaf_reg               1, 3
                     XGBoost           n_estimators              250, 400, 600
                                       learning_rate             0.03, 0.06
                                       max_depth                 2, 3, 4, 6
                                       subsample                 0.85, 1.0
                     LightGBM          n_estimators              250, 400, 600
                                       learning_rate             0.03, 0.06
                                       num_leaves                7, 15, 31, 63
                                       min_child_samples         10, 20
                     ExtraTrees        n_estimators              300, 500, 800
                                       max_depth                 None, 8, 16, 24
                                       min_samples_leaf          1, 2
                                       max_features              sqrt, 1.0
                     RandomForest      n_estimators              300, 500, 800
                                       max_depth                 None, 8, 16, 24
                                       min_samples_leaf          1, 2
                                       max_features              sqrt, 1.0




                                                  24
F     Surrogate Modeling Results
In-domain. Following the pipeline described in Appendix E, for each of the three domains, we
train ML model on RAG parameter configurations to predict RAG evaluation metrics on the same
dataset it was trained. The results are summarized in Table 9. The models achieve strong predictive
performance reaching R2 ≥ 0.84 across all domains and metrics.

Table 9: Results of in-domain RAG configuration space modeling within OA, MC and NZ domains
reported as R2 values. All standard deviations are < 0.01.
Train dataset   Best model    BERTScore     Cosine        Golden      Golden      ROUGE-L   Scientific Fact
                                Recall     Similarity    DOI MRR     DOI Recall    Recall       Recall
MC              LightGBM         0.89         0.87            0.92      0.97        0.86         0.94
NZ              XGBoost          0.97         0.95            0.97      0.99        0.96         0.97
OA              CatBoost         0.84         0.84            0.91      0.96        0.85         0.95


Since a random train/test split may place highly similar configurations in both sets, resulting in
optimistic estimates of generalization due to interpolation between neighboring configurations, we
additionally evaluated the models using leave-one-parameter-out (LOPO) experiments for the nu-
merical parameters (chunk_size, dense_k, and sparse_k). In each experiment, all configurations
containing a specific parameter value were held out from training and used exclusively for testing. We
did not apply LOPO to search_mode, reranker, or llm_model, as this would require predicting
unseen categorical values, which is not a meaningful evaluation for tree-based surrogate models. As
shown in Table 10, the surrogate generalizes well to unseen values of chunk_size and sparse_k,
achieving performance comparable to that of the 80/20 random split reported in Table 9. The results
for dense_k are more mixed, particularly for retrieval metrics. This is consistent with our SHAP-IQ
analysis, which identified dense_k as one of the most influential parameters. Nevertheless, the
surrogate maintains strong predictive performance even under this more challenging evaluation, sug-
gesting that it captures meaningful structure in the RAG design space rather than merely interpolating
between observed configurations.

Table 10: Performance of in-domain surrogate models under leave-one-parameter-out (LOPO) evalu-
ation within OA, MC and NZ domains reported as R2 values. In each experiment, all configurations
containing a particular parameter value were excluded from training and used exclusively for testing.
All standard deviations are < 0.01.
Dataset      Held-out        BERT Score    Cosine         Golden      Golden      ROUGE-L   Scientific Fact
            parameter          Recall     Similarity     DOI MRR     DOI Recall    Recall       Recall
             dense_k            0.37        0.32             0.70       0.34        0.26         0.84
OA          sparse_k            0.78        0.73             0.77       0.66        0.68         0.91
           chunk_size           0.76        0.73             0.87       0.93        0.74         0.94
             dense_k            0.54        0.34             -2.30     -2.30        0.65         0.87
MC          sparse_k            0.87        0.82             0.87      0.86         0.85         0.94
           chunk_size           0.80        0.74             0.82      0.94         0.74         0.92
             dense_k            0.74        0.26             -7.02     -3.52        0.23         0.71
NZ          sparse_k            0.95        0.92             0.88      0.85         0.90         0.95
           chunk_size           0.93        0.88             0.95      0.97         0.90         0.94



Augmented cross-domain transfer. To enable the surrogate to generalize across domains, we
augment the RAG configuration features with PCA-compressed corpus-level descriptors that provide
the model with a compact representation of domain characteristics. We train a LightGBM model
on one full source-domain dataset and incrementally add an increasing fraction of target-domain
experiments, evaluating predictive performance at each step. A consistent model architecture with
default hyperparameters is used across all runs to ensure comparability. The results for all domain
pairs are shown in Figure 4, with the minimum fraction of target-domain data required to achieve
R2 > 0.8 across all metrics highlighted for each pair.




                                                        25
Figure 4: Augmented cross-domain transfer performance across all domain pairs. Each subplot
shows R2 as a function of the fraction of target-domain data added to a full source-domain training
set, evaluated separately for each RAG evaluation metric. The dashed vertical and horizontal lines
intersect at the minimum fraction of target-domain data required to achieve R2 > 0.8 across all
metrics.




                                                26
G         Impact of Configuration Space Changes on Surrogate Model
          Interpretability
To examine the robustness of surrogate-based interpretations to changes in the RAG configuration
space, we extend the original experimental design by introducing Qwen-3-8B as an additional
option for the generation model. All other configuration parameters and their possible values remain
unchanged.
We first train surrogate models on the extended configuration space across all three chemistry domains
(OA, MC, and NZ), following the same training and evaluation protocol as in the original experiments.
The resulting predictive performance is reported in Table 11. We then apply SHAP-IQ to the
trained surrogates to quantify individual feature contributions and pairwise interactions, with the
corresponding interaction networks presented in Figure 5.

Table 11: Results of in-domain RAG configuration space modeling within OA, MC and NZ domains
under extended configuration space reported as R2 values. All standard deviations are < 0.01.
Train dataset            Best model            BERTScore                     Cosine                Golden                  Golden              ROUGE-L                     Scientific Fact
                                                 Recall                     Similarity            DOI MRR                 DOI Recall            Recall                         Recall
MC                       LightGBM                     0.85                    0.77                      0.94                  0.97                    0.80                       0.91
NZ                       XGBoost                      0.94                    0.80                      0.97                  0.98                    0.91                       0.95
OA                       CatBoost                     0.79                    0.75                      0.92                  0.95                    0.80                       0.92


Pairwise Interactions:        negative         positive   / Main Effects:     negative      positive

OA                                                               MC                                                               NZ
                           dense-search                                                     dense-search                                                     dense-search
              hybrid-search              sparse-k                              hybrid-search              sparse-k                            hybrid-search                sparse-k


     sparse-search                              dense-k              sparse-search                                dense-k              sparse-search                              dense-k




 jina-reranker-m0                                   chunk-size    jina-reranker-m0                                   chunk-size   jina-reranker-m0                                    chunk-size




      no-reranker                              qwen3-8b                no-reranker                                qwen3-8b              no-reranker                              qwen3-8b



                zerank-1           mistral-small3.2                              zerank-1              mistral-small3.2                          zerank-1            mistral-small3.2
                           gpt-oss-20b                                                      gpt-oss-20b                                                      gpt-oss-20b




Figure 5: SHAP-IQ feature interaction networks for the extended RAG configuration space across
three chemistry domains (OA, MC, and NZ). The extended space includes Qwen-3-8B as an additional
generation model, while all other configuration parameters remain unchanged.

Comparison with the original SHAP-IQ networks (Figure 2B) reveals changes in both feature
contributions and pairwise interactions. In particular, chunk-size becomes a more prominent
negative contributor, while positive interactions become less pronounced in OA and MC, whereas
NZ exhibits a more connected interaction structure. Notably, these changes extend beyond the LLM-
related features, despite all retrieval and reranking parameter options remaining unchanged. At the
same time, several patterns persist: dense-k retains a positive main effect across all three domains,
while LLM and reranker configurations continue to exhibit predominantly negative main effects,
highlighting again that their contributions to RAG performance are not uniformly beneficial. These
findings suggest that the direction of certain feature contributions is relatively robust, whereas their
magnitudes and interactions are more sensitive to the composition of the configuration space. Thus,
surrogate-based analysis can uncover persistent dependencies among RAG parameters, although
quantitative importance estimates should be interpreted in the context of the specific design space
considered.




                                                                                               27
H     RAG Parameter Optimization

H.1   Implementation

In our optimization experiments we explore the expanded RAG configuration space demonstrated
in Table 12. We treat the surrogates as objective functions within an Optuna-based multi-objective
hyperparameter search, jointly optimizing for Golden DOI Recall and Scientific Fact Recall, running
2000 trials per experiment. From the obtained optimal configurations, we retain only those whose
predicted performance exceeds that of the top configurations observed in the original RAG design
space:

       • For in-domain, we consider two restriction levels: top-5 configurations observed in the
         original grid search for the given domain, and top-10 configurations that perform well across
         all three domains simultaneously. The former tests optimization within a domain-specific
         candidate pool, while the latter additionally enforces cross-domain robustness — identifying
         configurations that are strong regardless of domain.
       • For augmented transfer, candidate configurations are restricted to the top-5 configurations
         from the original grid search for the target domain, with top-10 as a fallback when fewer
         than five candidates meet the predicted performance threshold. We restrict to target-domain
         candidates here — rather than cross-domain ones — since the surrogate is trained on
         multiple domains and is expected to have sufficient signal to identify strong target-specific
         configurations.
       • For out-of-domain transfer, we apply the same restriction strategy as in the augmented set-
         ting: top-5 target-domain configurations, with top-10 as a fallback. This ensures consistency
         across transfer settings and allows for direct comparison of optimization quality across the
         two regimes.

To resolve ties between configurations with similar predicted scores (a common effect in tree-based
models), we select the computationally cheaper option (e.g., configurations with fewer chunks passed
to the LLM context) and additionally derive a robust configuration by taking the mode over parameter
values across top-performing predictions.

Table 12: Expanded hyperparameter search space explored in optimization experiments. The
parameters dense_k and sparse_k are jointly active only in the hybrid retrieval mode.

                    Parameter              Search Space
                    chunk_size             {300, 400, 500, . . . , 1600}
                    dense_k                {5, 6, 7, . . . , 30}
                    sparse_k               {5, 6, 7, . . . , 30}
                    search_mode            {dense-only, hybrid, sparse-only}
                    reranker               {jina-reranker-m0, none, zerank-1}
                    llm_model              {gpt-oss-20b, mistral-small3.2}
                    Total configurations   61,152



H.2   Results

The obtained configurations for each datasets pair and optimization setup, as well as the deltas
between the performance of an identified configuration evaluated on the real RAG system and a
baseline from the original grid search are summarized in Tables 13, 14, 15, 16, 17, 18. Each row
reports the delta between the performance of an identified configuration evaluated on the real RAG
system and a baseline from the original grid search. Baselines and selection strategies differ for each
run, as reflected in the ’Baseline’ and ’Selection strategy’ columns, respectively. Positive values
indicate improvement over the baseline. The reported configurations were selected by maximizing
the surrogate-predicted objective, and therefore small negative deltas after validation are expected
due to surrogate prediction errors and the presence of several near-optimal configurations with very
similar performance.


                                                    28
Table 13: In-domain optimization results for OA domain, reported as deltas between the performance
of an identified configuration and a baseline from the original grid search.
Domain   Baseline Selection   Configuration                 Golden Scientific BERT     Cosine   ROUGE Golden
                  strategy                                   DOI    Fact      Score     Simi-    -L    DOI
                                                            Recall Recall Recall       larity   Recall MRR
                              search_mode: hybrid
                              chunk_size: 700
                              dense_k: 24
OA       top-10   cheapest    sparse_k: 27                  +0,014   +0,001   +0,003   +0,027   +0,039   +0,026
         all                  reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 175
                              search_mode: hybrid
                              chunk_size: 900
                              dense_k: 19
OA       top-10     mode      sparse_k: 20                  -0,029   +0,002   0,000    +0,029   +0,012   +0,016
         all                  reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 225
                              search_mode: hybrid
                              chunk_size: 500
                              dense_k: 19
OA       top-5    cheapest    sparse_k: 15                  -0,017   +0,001   -0,046   -0,068   -0,095   -0,045
         OA                   reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 125
                              search_mode: hybrid
                              chunk_size: 600
                              dense_k: 26
OA       top-5      mode      sparse_k: 17                  -0,007   +0,002   +0,023   +0,044   +0,066   -0,014
         OA                   reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 150




H.3   Comparison with Random Search

To assess the effectiveness of in-domain surrogate-guided optimization relative to uninformed config-
uration selection, we introduce a random-search baseline in a simulated optimization setting. For
each chemistry domain, we use the 648 RAG configurations with precomputed Golden DOI Recall
and Scientific Fact Recall scores to simulate an optimization experiment under a limited evaluation
budget. The configurations are partitioned into 148 initially known configurations and a pool of
500 candidates. The split is constructed such that exactly 10 of 500 candidates outperform the best
initially known configuration in terms of the sum of the two recall metrics. During the simulation, the
precomputed scores of the 500 candidates are treated as unknown and revealed only when a candidate
is selected for evaluation.
Both methods are allocated an equal budget of 10 rel RAG evaluations per run, with 10 runs conducted
using random seeds 0–9. Random search selects 10 uniformly sampled candidates. For surrogate-
guided optimization, a domain-specific ML model is first cross-validated and fitted on the 148 initially
known configurations, Optuna’s TPE sampler then performs 1000 inexpensive surrogate-based trials,
after which the 10 unique candidates with the highest predicted sums of the two recall metrics are
selected for simulated evaluation. Their precomputed scores are retrieved to emulate real RAG
evaluations. For both methods, the final configuration is selected based on the highest observed sum
of the two metrics. A run is counted as a win if the selected configuration outperforms the best
initially known configuration. We report the win rate across 10 runs, along with the mean and sample
standard deviation of the two recall metrics for the final selected configurations.
As shown in Table 19, surrogate-guided optimization consistently outperforms random search across
all three domains under the same real RAG evaluations budget. Random search achieves win rates
of 30%, 30%, and 10% for OA, MC, and NZ, respectively, whereas surrogate-guided optimization
achieves 100% across all domains. The surrogate-guided approach also yields higher average values
for both target metrics, demonstrating its advantage over random configuration selection.


                                                      29
Table 14: In-domain optimization results for MC domain, reported as deltas between the performance
of an identified configuration and a baseline from the original grid search.
Domain   Baseline Selection   Configuration                 Golden Scientific BERT     Cosine   ROUGE Golden
                  strategy                                   DOI    Fact      Score     Simi-    -L    DOI
                                                            Recall Recall Recall       larity   Recall MRR
                              search_mode: hybrid
                              chunk_size: 700
                              dense_k: 20
MC       top-10   cheapest    sparse_k: 24                  -0,021   +0,001   +0,035   +0,065   +0,099   +0,034
         all                  reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 175
                              search_mode: hybrid
                              chunk_size: 800
                              dense_k: 18
MC       top-10     mode      sparse_k: 20                  -0,021   +0,001   +0,025   +0,045   +0,087   +0,037
         all                  reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 200
                              search_mode: hybrid
                              chunk_size: 1100
                              dense_k: 17
MC       top-5    cheapest    sparse_k: 19                  -0,059   0,001    +0,013   +0,060   +0,083   +0,008
         MC                   reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 275
                              search_mode: hybrid
                              chunk_size: 1400
                              dense_k: 20
MC       top-5      mode      sparse_k: 20                  -0,028   0,000    +0,018   +0,062   +0,068   +0,007
         MC                   reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 350



H.4   Human Study of Optimized Configurations

To complement the automatic evaluation metrics, we qualitatively inspected some representative QA
examples from the OA domain where surrogate-guided optimization changed the generated answers.
As shown in Table 20, the optimized configurations correctly recovered scientific facts that were
missed by the baseline RAG system, including numerical values, confidence intervals, and compound
identities. In some cases, neither configuration produced a fully correct answer, but the optimized
system yielded responses closer to the reference answer.




                                                      30
Table 15: In-domain optimization results for NZ domain, reported as deltas between the performance
of an identified configuration and a baseline from the original grid search.
Domain   Baseline Selection   Configuration                 Golden Scientific BERT     Cosine   ROUGE Golden
                  strategy                                   DOI    Fact      Score     Simi-    -L    DOI
                                                            Recall Recall Recall       larity   Recall MRR
                              search_mode: dense-only
                              chunk_size: 800
                              dense_k: 20
NZ       top-10   cheapest    sparse_k: 0                   -0,031   -0,001   -0,010   -0,023   +0,026   -0,008
         all                  reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 200
                              search_mode: dense-only
                              chunk_size: 800
                              dense_k: 27
NZ       top-10     mode      sparse_k: 0                   +0,010   -0,001   -0,015   -0,013   +0,017   +0,001
         all                  reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 200
                              search_mode: hybrid
                              chunk_size: 800
                              dense_k: 20
NZ       top-5    cheapest    sparse_k: 25                  0,000    -0,001   +0,008   -0,002   +0,024   -0,001
         NZ                   reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 200
                              search_mode: hybrid
                              chunk_size: 800
                              dense_k: 25
NZ       top-5      mode      sparse_k: 20                  +0,010   -0,001   -0,011   -0,003   -0,020   -0,005
         NZ                   reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 200




                                                      31
Table 16: In-domain optimization results for OA, MC, and NZ domains. Here, surrogate model
trained on all three domains is used to optimize configurations for each domain. Each row reports
the delta between the performance of an identified configuration and a baseline from the original grid
search.
Target   Baseline Selection   Configuration                 Golden Scientific BERT     Cosine   ROUGE Golden
domain            strategy                                   DOI    Fact      Score     Simi-    -L    DOI
                                                            Recall Recall Recall       larity   Recall MRR
                              search_mode: hybrid
                              chunk_size: 800
                              dense_k: 16
OA       top-5    cheapest    sparse_k: 25                  -0,024   0,000    +0,004   +0,029   +0,036   +0,008
         OA                   reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 200
                              search_mode: hybrid
                              chunk_size: 800
                              dense_k: 20
OA       top-5      mode      sparse_k: 25                  -0,024   +0,002   0,000    +0,038   0,001    +0,020
         OA                   reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 200
                              search_mode: hybrid
                              chunk_size: 800
                              dense_k: 17
MC       top-5    cheapest    sparse_k: 20                  -0,031   +0,001   +0,029   +0,049   +0,093   +0,053
         MC                   reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 200
                              search_mode: hybrid
                              chunk_size: 800
                              dense_k: 26
MC       top-5      mode      sparse_k: 20                  0,000    +0,001   +0,025   +0,075   +0,088   +0,056
         MC                   reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 200
                              search_mode: hybrid
                              chunk_size: 800
                              dense_k: 16
NZ       top-5    cheapest    sparse_k: 20                  -0,010   0,000    -0,005   -0,007   +0,006   -0,006
         NZ                   reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 200
                              search_mode: hybrid
                              chunk_size: 800
                              dense_k: 28
NZ       top-5      mode      sparse_k: 16                  +0,010   0,000    +0,001   +0,003   +0,040   -0,015
         NZ                   reranker: zerank-1
                              llm_model: mistral-small3.2
                              chunk_overlap: 200




                                                      32
Table 17: Augmented domain transfer optimization results for OA, MC, and NZ domains. Each
row reports the delta between the performance of an identified configuration and a baseline from the
original grid search.
Train     Target   Baseline Selection    Configuration                 Golden Scientific BERT     Cosine   ROUGE Golden
domains   domain            strategy                                    DOI    Fact      Score     Simi-    -L    DOI
                                                                       Recall Recall Recall       larity   Recall MRR
                                         search_mode: hybrid
                                         chunk_size: 700
                                         dense_k: 24
100%      MC       top-5    cheapest     sparse_k: 11                  -0,042   +0,001   +0,034   +0,064   +0,116   +0,035
OA+                MC                    reranker: zerank-1
20% MC                                   llm_model: mistral-small3.2
                                         chunk_overlap: 175
                                         search_mode: hybrid
                                         chunk_size: 800
                                         dense_k: 16
100%      MC       top-5      mode       sparse_k: 11                  -0,042   +0,001   +0,030   +0,044   +0,070   +0,055
OA+                MC                    reranker: zerank-1
20% MC                                   llm_model: mistral-small3.2
                                         chunk_overlap: 200
                                         search_mode: hybrid
                                         chunk_size: 1400
                                         dense_k: 26
100%      MC       top-10   cheapest =   sparse_k: 20                  -0,028   +0,002   -0,066   -0,094   -0,136   +0,027
NZ+                MC         mode       reranker: zerank-1
20% MC                                   llm_model: mistral-small3.2
                                         chunk_overlap: 350
                                         search_mode: dense-only
                                         chunk_size: 1100
                                         dense_k: 18
100%      NZ       top-5    cheapest     sparse_k: 0                   -0,038   -0,001   -0,020   -0,011   -0,039   +0,010
OA+                NZ                    reranker: zerank-1
10% NZ                                   llm_model: mistral-small3.2
                                         chunk_overlap: 275
                                         search_mode: dense-only
                                         chunk_size: 1100
                                         dense_k: 22
100%      NZ       top-5      mode       sparse_k: 0                   -0,038   -0,001   -0,005   -0,005   -0,019   -0,004
OA+                NZ                    reranker: zerank-1
10% NZ                                   llm_model: mistral-small3.2
                                         chunk_overlap: 275
                                         search_mode: hybrid
                                         chunk_size: 1200
                                         dense_k: 19
100%      NZ       top-10   cheapest     sparse_k: 29                  -0,007   0,000    +0,001   -0,013   -0,041   +0,013
MC+                NZ                    reranker: zerank-1
10% NZ                                   llm_model: mistral-small3.2
                                         chunk_overlap: 300
                                         search_mode: hybrid
                                         chunk_size: 1200
                                         dense_k: 21
100%      NZ       top-10     mode       sparse_k: 29                  +0,003   0,000    +0,013   -0,039   -0,067   +0,021
MC+                NZ                    reranker: zerank-1
10% NZ                                   llm_model: mistral-small3.2
                                         chunk_overlap: 300




                                                           33
Table 18: Out-of-domain transfer optimization results for OA, MC, and NZ domains. Each row
reports the delta between the performance of an identified configuration and a baseline from the
original grid search.
Train     Target    Baseline Selection   Configuration                 Golden Scientific BERT      Cosine   ROUGE Golden
domains   domain             strategy                                   DOI    Fact      Score      Simi-    -L    DOI
                                                                       Recall Recall Recall        larity   Recall MRR
                                         search_mode: hybrid
                                         chunk_size: 800
                                         dense_k: 24
100%      NZ        top-10   cheapest    sparse_k: 25                  +0,021    0,000   -0,005    -0,010   0,003    -0,014
OA+                 all                  reranker: zerank-1
100%                                     llm_model: mistral-small3.2
MC                                       chunk_overlap: 200
                                         search_mode: hybrid
                                         chunk_size: 1000
                                         dense_k: 24
100%      NZ        top-10     mode      sparse_k: 22                  0,000     0,000   +0,016     0,004   +0,018   -0,006
OA+                 all                  reranker: zerank-1
100%                                     llm_model: mistral-small3.2
MC                                       chunk_overlap: 250




Table 19: Comparison of surrogate-guided optimization and random search across three chemistry
domains under an equal 10 of ten real RAG evaluations per run. Results are reported as mean ±
standard deviation.
       Domain      Method                 Win Rate (%)          Golden DOI Recall         Scientific Fact Recall
                   Random Search                   30              0.86 ± 0.07                    0.84 ± 0.09
       OA
                   Surrogate-guided               100              0.91 ± 0.00                    0.90 ± 0.00
                   Random Search                   30              0.83 ± 0.05                    0.83 ± 0.15
       MC
                   Surrogate-guided               100              0.89 ± 0.00                    0.94 ± 0.00
                   Random Search                   10              0.85 ± 0.04                    0.89 ± 0.12
       NZ
                   Surrogate-guided               100              0.90 ± 0.00                    0.98 ± 0.00




Table 20: Qualitative comparison of baseline and optimized RAG answers on questions from the OA
domain.
 Question (short)                     Ground Truth              Baseline RAG                Optimized RAG
 MIC of tedizolid against M. tu-      0.25 µg/mL                0.5 mg/L                    0.25 mg/L
 berculosis
 Tedizolid non-inferiority 95%        −2.0 to 6.5               −10% to 10%                 −2.0 to 6.5
 CI
 Oxazolidinone in Gao et al.          Delpazolid                Contezolid                  Delpazolid
 (2023) crossover study
 Antibiotic with Ki  =                Linezolid                 Not identified              Contezolid
 182.26 µM and MIC = 2
 µg/mL
 MIC values of vancomycin             Both 2 µg/mL              Vancomycin > 256            Vancomycin 1 µg/mL;
 and linezolid                                                  µg/mL                       linezolid 2 µg/mL




                                                           34
NeurIPS Paper Checklist
    1. Claims
       Question: Do the main claims made in the abstract and introduction accurately reflect the
       paper’s contributions and scope?
       Answer: [Yes]
       Justification: Yes. All main claims made in the abstract and introduction are directly
       supported by experimental results. Surrogate model accuracy is reported in Table 1, cross-
       domain transfer results are shown in Figure 4, and optimization results are validated through
       real RAG experiments in Figure 3.
       Guidelines:
          • The answer [N/A] means that the abstract and introduction do not include the claims
             made in the paper.
          • The abstract and/or introduction should clearly state the claims made, including the
             contributions made in the paper and important assumptions and limitations. A [No] or
             [N/A] answer to this question will not be perceived well by the reviewers.
          • The claims made should match theoretical and experimental results, and reflect how
             much the results can be expected to generalize to other settings.
          • It is fine to include aspirational goals as motivation as long as it is clear that these goals
             are not attained by the paper.
    2. Limitations
       Question: Does the paper discuss the limitations of the work performed by the authors?
       Answer: [Yes]
       Justification: Limitations are provided in section 5.4.
       Guidelines:
          • The answer [N/A] means that the paper has no limitation while the answer [No] means
             that the paper has limitations, but those are not discussed in the paper.
          • The authors are encouraged to create a separate “Limitations” section in their paper.
          • The paper should point out any strong assumptions and how robust the results are to
             violations of these assumptions (e.g., independence assumptions, noiseless settings,
             model well-specification, asymptotic approximations only holding locally). The authors
             should reflect on how these assumptions might be violated in practice and what the
             implications would be.
          • The authors should reflect on the scope of the claims made, e.g., if the approach was
             only tested on a few datasets or with a few runs. In general, empirical results often
             depend on implicit assumptions, which should be articulated.
          • The authors should reflect on the factors that influence the performance of the approach.
             For example, a facial recognition algorithm may perform poorly when image resolution
             is low or images are taken in low lighting. Or a speech-to-text system might not be
             used reliably to provide closed captions for online lectures because it fails to handle
             technical jargon.
          • The authors should discuss the computational efficiency of the proposed algorithms
             and how they scale with dataset size.
          • If applicable, the authors should discuss possible limitations of their approach to
             address problems of privacy and fairness.
          • While the authors might fear that complete honesty about limitations might be used by
             reviewers as grounds for rejection, a worse outcome might be that reviewers discover
             limitations that aren’t acknowledged in the paper. The authors should use their best
             judgment and recognize that individual actions in favor of transparency play an impor-
             tant role in developing norms that preserve the integrity of the community. Reviewers
             will be specifically instructed to not penalize honesty concerning limitations.
    3. Theory assumptions and proofs
       Question: For each theoretical result, does the paper provide the full set of assumptions and
       a complete (and correct) proof?


                                                  35
  Answer: [N/A]
  Justification: The paper does not include theoretical results.
  Guidelines:
     • The answer [N/A] means that the paper does not include theoretical results.
     • All the theorems, formulas, and proofs in the paper should be numbered and cross-
       referenced.
     • All assumptions should be clearly stated or referenced in the statement of any theorems.
     • The proofs can either appear in the main paper or the supplemental material, but if
       they appear in the supplemental material, the authors are encouraged to provide a short
       proof sketch to provide intuition.
     • Inversely, any informal proof provided in the core of the paper should be complemented
       by formal proofs provided in appendix or supplemental material.
     • Theorems and Lemmas that the proof relies upon should be properly referenced.
4. Experimental result reproducibility
  Question: Does the paper fully disclose all the information needed to reproduce the main ex-
  perimental results of the paper to the extent that it affects the main claims and/or conclusions
  of the paper (regardless of whether the code and data are provided or not)?
  Answer: [Yes]
  Justification: We provide all algorithms implementation details in the Appendix E and G,
  including parameter grids for models and random states.
  Guidelines:
     • The answer [N/A] means that the paper does not include experiments.
     • If the paper includes experiments, a [No] answer to this question will not be perceived
       well by the reviewers: Making the paper reproducible is important, regardless of
       whether the code and data are provided or not.
     • If the contribution is a dataset and/or model, the authors should describe the steps taken
       to make their results reproducible or verifiable.
     • Depending on the contribution, reproducibility can be accomplished in various ways.
       For example, if the contribution is a novel architecture, describing the architecture fully
       might suffice, or if the contribution is a specific model and empirical evaluation, it may
       be necessary to either make it possible for others to replicate the model with the same
       dataset, or provide access to the model. In general. releasing code and data is often
       one good way to accomplish this, but reproducibility can also be provided via detailed
       instructions for how to replicate the results, access to a hosted model (e.g., in the case
       of a large language model), releasing of a model checkpoint, or other means that are
       appropriate to the research performed.
     • While NeurIPS does not require releasing code, the conference does require all submis-
       sions to provide some reasonable avenue for reproducibility, which may depend on the
       nature of the contribution. For example
       (a) If the contribution is primarily a new algorithm, the paper should make it clear how
            to reproduce that algorithm.
       (b) If the contribution is primarily a new model architecture, the paper should describe
            the architecture clearly and fully.
       (c) If the contribution is a new model (e.g., a large language model), then there should
            either be a way to access this model for reproducing the results or a way to reproduce
            the model (e.g., with an open-source dataset or instructions for how to construct
            the dataset).
       (d) We recognize that reproducibility may be tricky in some cases, in which case
            authors are welcome to describe the particular way they provide for reproducibility.
            In the case of closed-source models, it may be that access to the model is limited in
            some way (e.g., to registered users), but it should be possible for other researchers
            to have some path to reproducing or verifying the results.
5. Open access to data and code


                                           36
   Question: Does the paper provide open access to the data and code, with sufficient instruc-
   tions to faithfully reproduce the main experimental results, as described in supplemental
   material?
  Answer: [Yes]
  Justification: We provide links to public repositories with datasets and code.
   Guidelines:
      • The answer [N/A] means that paper does not include experiments requiring code.
      • Please see the NeurIPS code and data submission guidelines (https://neurips.cc/
        public/guides/CodeSubmissionPolicy) for more details.
      • While we encourage the release of code and data, we understand that this might not
        be possible, so [No] is an acceptable answer. Papers cannot be rejected simply for not
        including code, unless this is central to the contribution (e.g., for a new open-source
        benchmark).
      • The instructions should contain the exact command and environment needed to run to
        reproduce the results. See the NeurIPS code and data submission guidelines (https:
        //neurips.cc/public/guides/CodeSubmissionPolicy) for more details.
      • The authors should provide instructions on data access and preparation, including how
        to access the raw data, preprocessed data, intermediate data, and generated data, etc.
      • The authors should provide scripts to reproduce all experimental results for the new
        proposed method and baselines. If only a subset of experiments are reproducible, they
        should state which ones are omitted from the script and why.
      • At submission time, to preserve anonymity, the authors should release anonymized
        versions (if applicable).
      • Providing as much information as possible in supplemental material (appended to the
        paper) is recommended, but including URLs to data and code is permitted.
6. Experimental setting/details
   Question: Does the paper specify all the training and test details (e.g., data splits, hyperpa-
   rameters, how they were chosen, type of optimizer) necessary to understand the results?
  Answer: [Yes]
  Justification: We specify these details in Appendix E and G.
   Guidelines:
      • The answer [N/A] means that the paper does not include experiments.
      • The experimental setting should be presented in the core of the paper to a level of detail
        that is necessary to appreciate the results and make sense of them.
      • The full details can be provided either with the code, in appendix, or as supplemental
        material.
7. Experiment statistical significance
   Question: Does the paper report error bars suitably and correctly defined or other appropriate
   information about the statistical significance of the experiments?
  Answer: [Yes]
  Justification: We report error bars for all the trained ML models.
   Guidelines:
      • The answer [N/A] means that the paper does not include experiments.
      • The authors should answer [Yes] if the results are accompanied by error bars, confidence
        intervals, or statistical significance tests, at least for the experiments that support the
        main claims of the paper.
      • The factors of variability that the error bars are capturing should be clearly stated (for
        example, train/test split, initialization, random drawing of some parameter, or overall
        run with given experimental conditions).
      • The method for calculating the error bars should be explained (closed form formula,
        call to a library function, bootstrap, etc.)


                                            37
        • The assumptions made should be given (e.g., Normally distributed errors).
        • It should be clear whether the error bar is the standard deviation or the standard error
          of the mean.
        • It is OK to report 1-sigma error bars, but one should state it. The authors should
          preferably report a 2-sigma error bar than state that they have a 96% CI, if the hypothesis
          of Normality of errors is not verified.
        • For asymmetric distributions, the authors should be careful not to show in tables or
          figures symmetric error bars that would yield results that are out of range (e.g., negative
          error rates).
        • If error bars are reported in tables or plots, the authors should explain in the text how
          they were calculated and reference the corresponding figures or tables in the text.
 8. Experiments compute resources
    Question: For each experiment, does the paper provide sufficient information on the com-
    puter resources (type of compute workers, memory, time of execution) needed to reproduce
    the experiments?
    Answer: [Yes]
    Justification: We provide the information on the computer resources in Table 4.
    Guidelines:
        • The answer [N/A] means that the paper does not include experiments.
        • The paper should indicate the type of compute workers CPU or GPU, internal cluster,
          or cloud provider, including relevant memory and storage.
        • The paper should provide the amount of compute required for each of the individual
          experimental runs as well as estimate the total compute.
        • The paper should disclose whether the full research project required more compute
          than the experiments reported in the paper (e.g., preliminary or failed experiments that
          didn’t make it into the paper).
 9. Code of ethics
    Question: Does the research conducted in the paper conform, in every respect, with the
    NeurIPS Code of Ethics https://neurips.cc/public/EthicsGuidelines?
    Answer: [Yes]
    Justification: The research conducted in the paper conforms, in every respect, with the
    NeurIPS Code of Ethics.
    Guidelines:
        • The answer [N/A] means that the authors have not reviewed the NeurIPS Code of
          Ethics.
        • If the authors answer [No], they should explain the special circumstances that require a
          deviation from the Code of Ethics.
        • The authors should make sure to preserve anonymity (e.g., if there is a special consid-
          eration due to laws or regulations in their jurisdiction).
10. Broader impacts
    Question: Does the paper discuss both potential positive societal impacts and negative
    societal impacts of the work performed?
    Answer: [N/A]
    Justification: This work presents a methodological framework for RAG system optimization
    and does not introduce new capabilities that could directly cause harm. The societal impact
    is expected to be limited to reduced computational cost of RAG system development, which
    has positive implications for research efficiency and accessibility.
    Guidelines:
        • The answer [N/A] means that there is no societal impact of the work performed.
        • If the authors answer [N/A] or [No], they should explain why their work has no societal
          impact or why the paper does not address societal impact.


                                              38
       • Examples of negative societal impacts include potential malicious or unintended uses
          (e.g., disinformation, generating fake profiles, surveillance), fairness considerations
          (e.g., deployment of technologies that could make decisions that unfairly impact specific
          groups), privacy considerations, and security considerations.
       • The conference expects that many papers will be foundational research and not tied
          to particular applications, let alone deployments. However, if there is a direct path to
          any negative applications, the authors should point it out. For example, it is legitimate
          to point out that an improvement in the quality of generative models could be used to
          generate Deepfakes for disinformation. On the other hand, it is not needed to point out
          that a generic algorithm for optimizing neural networks could enable people to train
          models that generate Deepfakes faster.
       • The authors should consider possible harms that could arise when the technology is
          being used as intended and functioning correctly, harms that could arise when the
          technology is being used as intended but gives incorrect results, and harms following
          from (intentional or unintentional) misuse of the technology.
       • If there are negative societal impacts, the authors could also discuss possible mitigation
          strategies (e.g., gated release of models, providing defenses in addition to attacks,
          mechanisms for monitoring misuse, mechanisms to monitor how a system learns from
          feedback over time, improving the efficiency and accessibility of ML).
11. Safeguards
    Question: Does the paper describe safeguards that have been put in place for responsible
    release of data or models that have a high risk for misuse (e.g., pre-trained language models,
    image generators, or scraped datasets)?
    Answer: [N/A]
    Justification: The paper does not produce data or models that have a high risk for misuse.
    Guidelines:
       • The answer [N/A] means that the paper poses no such risks.
       • Released models that have a high risk for misuse or dual-use should be released with
          necessary safeguards to allow for controlled use of the model, for example by requiring
          that users adhere to usage guidelines or restrictions to access the model or implementing
          safety filters.
       • Datasets that have been scraped from the Internet could pose safety risks. The authors
          should describe how they avoided releasing unsafe images.
       • We recognize that providing effective safeguards is challenging, and many papers do
          not require this, but we encourage authors to take this into account and make a best
          faith effort.
12. Licenses for existing assets
    Question: Are the creators or original owners of assets (e.g., code, data, models), used in
    the paper, properly credited and are the license and terms of use explicitly mentioned and
    properly respected?
    Answer: [Yes]
    Justification: The paper cites the authors of the used packages (Optuna, SHAP-IQ).
    Guidelines:
       • The answer [N/A] means that the paper does not use existing assets.
       • The authors should cite the original paper that produced the code package or dataset.
       • The authors should state which version of the asset is used and, if possible, include a
          URL.
       • The name of the license (e.g., CC-BY 4.0) should be included for each asset.
       • For scraped data from a particular source (e.g., website), the copyright and terms of
          service of that source should be provided.
       • If assets are released, the license, copyright information, and terms of use in the
          package should be provided. For popular datasets, paperswithcode.com/datasets
          has curated licenses for some datasets. Their licensing guide can help determine the
          license of a dataset.


                                             39
      • For existing datasets that are re-packaged, both the original license and the license of
        the derived asset (if it has changed) should be provided.
      • If this information is not available online, the authors are encouraged to reach out to
        the asset’s creators.
13. New assets
   Question: Are new assets introduced in the paper well documented and is the documentation
   provided alongside the assets?
   Answer: [Yes]
   Justification: We provide comprehensive documentation for RAG framework and experi-
   mental code in our repositories.
   Guidelines:
      • The answer [N/A] means that the paper does not release new assets.
      • Researchers should communicate the details of the dataset/code/model as part of their
        submissions via structured templates. This includes details about training, license,
        limitations, etc.
      • The paper should discuss whether and how consent was obtained from people whose
        asset is used.
      • At submission time, remember to anonymize your assets (if applicable). You can either
        create an anonymized URL or include an anonymized zip file.
14. Crowdsourcing and research with human subjects
   Question: For crowdsourcing experiments and research with human subjects, does the paper
   include the full text of instructions given to participants and screenshots, if applicable, as
   well as details about compensation (if any)?
   Answer: [N/A]
   Justification: The paper does not involve crowdsourcing nor research with human subjects.
   Guidelines:
      • The answer [N/A] means that the paper does not involve crowdsourcing nor research
        with human subjects.
      • Including this information in the supplemental material is fine, but if the main contribu-
        tion of the paper involves human subjects, then as much detail as possible should be
        included in the main paper.
      • According to the NeurIPS Code of Ethics, workers involved in data collection, curation,
        or other labor should be paid at least the minimum wage in the country of the data
        collector.
15. Institutional review board (IRB) approvals or equivalent for research with human
    subjects
   Question: Does the paper describe potential risks incurred by study participants, whether
   such risks were disclosed to the subjects, and whether Institutional Review Board (IRB)
   approvals (or an equivalent approval/review based on the requirements of your country or
   institution) were obtained?
   Answer: [N/A]
   Justification: The paper does not involve crowdsourcing nor research with human subjects.
   Guidelines:
      • The answer [N/A] means that the paper does not involve crowdsourcing nor research
        with human subjects.
      • Depending on the country in which research is conducted, IRB approval (or equivalent)
        may be required for any human subjects research. If you obtained IRB approval, you
        should clearly state this in the paper.
      • We recognize that the procedures for this may vary significantly between institutions
        and locations, and we expect authors to adhere to the NeurIPS Code of Ethics and the
        guidelines for their institution.


                                            40
       • For initial submissions, do not include any information that would break anonymity (if
          applicable), such as the institution conducting the review.
16. Declaration of LLM usage
    Question: Does the paper describe the usage of LLMs if it is an important, original, or
    non-standard component of the core methods in this research? Note that if the LLM is used
    only for writing, editing, or formatting purposes and does not impact the core methodology,
    scientific rigor, or originality of the research, declaration is not required.
    Answer: [N/A]
    Justification: The core method development in this research does not involve LLMs as any
    important, original, or non-standard components.
    Guidelines:
       • The answer [N/A] means that the core method development in this research does not
          involve LLMs as any important, original, or non-standard components.
       • Please refer to our LLM policy in the NeurIPS handbook for what should or should not
          be described.




                                           41

