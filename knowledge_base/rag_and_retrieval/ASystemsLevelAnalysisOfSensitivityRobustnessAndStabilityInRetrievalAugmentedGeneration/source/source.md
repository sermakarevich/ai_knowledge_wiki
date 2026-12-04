# A Systems-Level Analysis of Sensitivity, Robustness, and Stability in Retrieval-Augmented Generation
Source: https://arxiv.org/abs/2606.28337
Kind: pdf
Fetched: 2026-10-17T05:16:45.921162+00:00
Tool: pdftotext
Research-Target: when RAG fails: how answer quality moves with retrieval noise, top-k and ordering; numbers
Topic: rag_and_retrieval

                                           A Systems-Level Analysis of Sensitivity, Robustness, and Stability in
                                                           Retrieval-Augmented Generation
                                                                                    Bharath Simha Reddy Muthyam
                                                                                       Independent Researcher
                                                                                bharathreddymuthyam@gmail.com


                                         Abstract                                                                     This paper studies RAG as an empirical system under con-
                                                                                                                   trolled perturbations. We do not aim to introduce a new RAG




arXiv:2606.28337v1 [cs.IR] 29 May 2026
                                         Retrieval-Augmented Generation (RAG) systems are often                    architecture or optimize for a leaderboard result. Instead, we
                                         evaluated using final answer accuracy, even though their fail-            ask how the behavior of a fixed RAG pipeline changes when
                                         ures can originate from preprocessing, retrieval, context pack-           retrieval configuration, retrieval corruption, and random seed
                                         ing, or generation. This paper presents a controlled empirical            conditions are varied. This study intentionally prioritizes be-
                                         study of RAG sensitivity, robustness, and stability across 56             havioral analysis over leaderboard optimization. The goal is
                                         experimental runs. We evaluate how chunk size, retrieval                  to understand tradeoffs among retrieval coverage, robustness,
                                         depth (top k), embedding-based reranking, probabilistic re-               latency, stability, and generation quality.
                                         trieval noise, and repeated seeded runs affect retrieval, context
                                         packing, and generation behavior. Using a fixed 500-question                We organize the study around three research questions:
                                         QA subset mapped to 20,958 unique corpus contexts, we ana-
                                         lyze both final answer metrics and intermediate failure modes.            • RQ1. How sensitive is RAG performance to retrieval config-
                                         Across these experiments, retrieval-oriented metrics improved               uration changes such as chunk size, top k, and reranking?
                                         under broader retrieval settings, while downstream exact-match            • RQ2. How robust is RAG under controlled retrieval corrup-
                                         and F1 scores often behaved non-monotonically. We also ob-                  tion?
                                         serve preprocessing-induced answer loss under smaller chunk               • RQ3. How stable is RAG across repeated seeded runs with
                                         sizes, progressive degradation under retrieval corruption, and              identical configurations?
                                         higher observed variance in broader retrieval regimes. These
                                         findings suggest that RAG evaluation should include sensitiv-
                                                                                                               Across these questions, a recurring theme emerges: retrieval
                                         ity, robustness, stability, and multi-stage failure analysis rather
                                                                                                            improvements do not necessarily produce generation improve-
                                         than relying only on final answer accuracy.
                                                                                                            ments. Increasing retrieval depth improves Hit@k and often
                                                                                                            improves whether the gold answer appears in the packed con-
                                         1 Introduction                                                     text, but downstream EM and F1 can plateau or decline. This
                                                                                                            retrieval-generation mismatch indicates that RAG reliability
                                         Retrieval-Augmented Generation (RAG) systems are often depends on how retrieved evidence is converted into usable
                                         evaluated using final answer accuracy, despite being multi- generation context, not only on whether relevant evidence is
                                         stage pipelines whose failures can originate from preprocess- retrieved.
                                         ing, retrieval, context packing, or generation. Instead of relying    This paper makes the following contributions:
                                         only on model parameters, a RAG system retrieves relevant pas-
                                         sages from a corpus and conditions generation on the retrieved • We present a controlled empirical evaluation framework for
                                         context. This design is attractive for knowledge-intensive ques-     analyzing sensitivity, robustness, and stability in RAG sys-
                                         tion answering because the retrieval component can expose the        tems.
                                         generator to task-specific or up-to-date information.              • We quantify preprocessing-induced answer loss across chunk
                                            However, RAG reliability is difficult to understand from          sizes and show how failure can arise before retrieval begins.
                                         final answer quality alone. A low exact-match or F1 score may • We characterize retrieval-generation tradeoffs, including
                                         result from several different causes: the correct source context     cases where retrieval coverage improves while generation
                                         may not have been retrieved, the answer-bearing evidence may         quality declines.
                                         have been retrieved but excluded during context packing, or • We evaluate robustness under controlled retrieval corruption
                                         the generator may fail even when the answer is present in the        using probabilistic chunk replacement.
                                         prompt. In addition, preprocessing choices such as chunk size • We measure seed-level stability across repeated identical
                                         and filtering can remove answer-bearing text before retrieval        configurations under a moderate noise condition.
                                         begins. These stages create a multi-step reliability problem • We decompose final answer errors into retrieval, packing,
                                         rather than a single model-accuracy problem.                         and generation failure modes.


                                                                                                               1
2     Related Work                                               measurable effect, potentially influenced by the similarity be-
                                                                 tween the retrieval and reranking signals. We treat this as
2.1 Retrieval-Augmented Generation                               a pipeline-specific observation: reranking may help when it
                                                                 introduces a stronger or more diverse relevance signal, but
RAG systems combine information retrieval with neural gener- reordering alone does not guarantee downstream generation
ation to improve performance on knowledge-intensive tasks. gains.
Lewis et al. (2020) introduced retrieval-augmented genera-
tion as a framework in which retrieved passages condition a
sequence-to-sequence generator, making retrieval part of the
answer-generation process. More recent RAG surveys and 2.4 Robustness and Noise in RAG
evaluation work describe a broader ecosystem of retrieval,
augmentation, and generation components (Gao et al., 2023; Recent RAG robustness work has shown that retrieval-
Saad-Falcon et al., 2024). These studies motivate RAG as a augmented systems can be sensitive to irrelevant, noisy, or
modular pipeline, but many evaluations still emphasize final perturbed context (Chen et al., 2024; Perçin et al., 2025). Ro-
answer quality or component-level scores.                        bustness studies are important because deployed retrieval sys-
   The present study follows this retrieval-then-generation pat- tems rarely return perfectly clean evidence. Query-level RAG
tern, but focuses on behavioral analysis rather than model robustness work is especially relevant to this paper because
development. We study how a fixed pipeline responds to con- it treats RAG performance as a behavior that changes under
figuration changes, retrieval corruption, and repeated seeded perturbation rather than a single static score.
runs, with particular attention to how failures propagate across
                                                                    Our robustness experiment uses controlled random retrieval
stages.
                                                                 corruption. Each retrieved chunk is independently replaced by
                                                                 a random corpus chunk with probability noise percent /
2.2 Sensitivity in Retrieval Configuration                       100.  This keeps retrieval depth fixed while isolating the effect
                                                                 of corrupted evidence.
RAG behavior depends on configuration choices such as chunk
size, retrieval depth, context budget, and reranking strategy.
These choices affect both the retriever’s chance of finding
answer-bearing evidence and the generator’s ability to use that 2.5 Context Utilization and Failure Propagation
evidence once it is packed into the prompt. Existing bench-
mark and evaluation work has examined retrieval-augmented A growing body of work shows that language models do not
performance under different retrieval and context conditions always use long context reliably. The “Lost in the Middle”
(Chen et al., 2024; Gao et al., 2023), but sensitivity is often finding is particularly relevant: models can struggle to use
treated as a tuning concern rather than as a system behavior relevant information depending on its location and surrounding
to analyze directly. Our sensitivity experiments make these context (Liu et al., 2024). This supports the broader concern
configuration tradeoffs explicit by varying chunk size, top k, that retrieving more context may not monotonically improve
and reranking while holding the dataset and generator fixed.     answer quality.
                                                                        Our results are consistent with this concern. We observe
                                                                     regimes where Hit@k and gold-in-packed-context increase
2.3    Dense Retrieval and Reranking
                                                                     while EM and F1 decline, suggesting that extra context can
Dense retrieval methods such as Dense Passage Retrieval              introduce attention dilution, irrelevant evidence, or competing
(DPR) represent queries and passages in a shared vector space,       signals. We also separate retrieval failure from packing and
enabling semantic retrieval through nearest-neighbor search          generation failure, which helps explain where final answer
(Karpukhin et al., 2020). Sentence-BERT and compact models           errors arise.
such as MiniLM provide sentence-level embeddings that are
commonly used in applied retrieval pipelines (Reimers and
Gurevych, 2019; Wang et al., 2020). FAISS provides efficient
similarity search over dense vector indexes (Johnson et al.,         2.6 Stability and Variance in Generation Sys-
2021).                                                                   tems
   Recent reranking work has further emphasized that evidence
selection should account for downstream generation behavior,         RAG reproducibility depends not only on model weights and
including dynamic adjustment of retrieved-document order             datasets, but also on retrieval randomness, noise injection, and
and count and boundary-aware evidence selection under noisy          pipeline-level stochasticity. Even when a configuration is fixed,
retrieval (Sun et al., 2025, 2026).                                  repeated runs can vary if retrieval corruption or other seeded
   This study uses MiniLM embeddings and FAISS indexing.             components change. This study treats stability as an empirical
Reranking is implemented using an embedding-based similar-           property of a RAG configuration and evaluates variance across
ity signal. Under the tested conditions, reranking had limited       repeated seeded runs.


                                                                 2
Figure 1: Pipeline architecture for the controlled RAG evaluation framework. The study separates preprocessing, retrieval, packing,
generation, and failure analysis so final answer errors can be traced to pipeline stages.


3 Methodology and Evaluation Frame- track preprocessing-induced failures separately from down-
                                    stream retrieval, packing, and generation failures. Under the
  work                              smallest tested chunk size, this validation identified 23 of the
                                                                  500 QA pairs as preprocessing-unanswerable—failures that no
3.1    Pipeline Overview                                          retriever or generator could recover. Treating preprocessing as
Figure 1 shows the full pipeline. The pipeline separates pre- an evaluated stage keeps the failure analysis grounded in the
processing, retrieval, packing, generation, and failure analysis. full RAG pipeline rather than only the final generation output.
This separation is central to the paper because final answer
failure can originate from different stages.                      3.3 Chunking and Filtering
                                                                         Contexts are tokenized using the GPT-2 tokenizer and split
3.2    Dataset and Corpus                                                into non-overlapping token chunks. We evaluate chunk sizes
The QA dataset used is SQuAD v1.1 (Rajpurkar et al., 2016).              of 80, 100, 120, and 140 tokens. Non-overlapping chunking
We combined the train and validation splits, deduplicated exam-          is used to isolate the effect of chunk size without introducing
ples by context paragraph, and constructed a corpus of 20,958            overlap-based redundancy.
unique contexts. From the QA rows, we sampled a fixed 500-                  Chunks with fewer than 20 tokens are filtered out:
question evaluation subset using a fixed random seed. This
                                                                                             token count ≥ 20.                       (1)
subset was frozen across all 56 runs so that differences across
configurations reflect pipeline behavior rather than changes in             For each chunk size, we record whether the gold answer sur-
the evaluation questions.                                                vives preprocessing. This step captures preprocessing-induced
   Each unique context was assigned a constructed                        answer loss before retrieval begins.
context id, and each QA pair was mapped back to
the context id of its source paragraph. The context id
is used as the retrieval correctness signal. This is important be-       3.4   Embedding and Indexing
cause answer-string matching alone is insufficient for retrieval         Each     chunk-size     setting     has    its  own      em-
evaluation: short answers such as “South”, “5,000”, or “VH1”             bedding set and FAISS index.                      We use
may appear in many unrelated chunks. A retrieved chunk is                sentence-transformers/all-MiniLM-L6-v2,
therefore considered a retrieval hit when it comes from the              which produces 384-dimensional embeddings. Embed-
gold context id, not merely when it contains a matching                  dings are normalized before indexing. Separate indexes are
answer string.                                                           necessary because each chunk size produces a different chunk
   The preprocessing pipeline was designed to preserve this              universe and different metadata alignment.
alignment across corpus construction, chunking, filtering, re-
trieval, and evaluation. After chunking and filtering, the system
checks whether each answer-bearing example still has recover-            3.5   Retrieval and Reranking
able evidence. This validation is a deliberate evaluation-stage          The retrieval query concatenates the title and question:
check: answer-bearing text can be fragmented across chunks
or removed by filtering before retrieval begins. We therefore                                q = title + question.                   (2)


                                                                     3
  The title provides topic grounding for context-dependent                          Anchor    Chunk    top k      Rerank
questions, while the question provides the local information
                                                                                    A           80        2        off
need. FAISS retrieves the top k chunks, with:                                       B           80        5        on
                                                                                    C          140        2        on
                    top k ∈ {2, 3, 4, 5}.                  (3)                      D          140        5        off

   Reranking is evaluated in two states: on and off. When
                                                                            Table 1: Robustness anchor configurations.
enabled, reranking reorders candidate chunks using embedding
cosine similarity. Under the tested conditions, reranking had
limited measurable effect. We interpret this cautiously because                          #{qi : gold in packed context(qi ) = 0}
the reranking signal is closely related to the retrieval signal, packing failure rate =                      N
                                                                                                                                 ,
and because small top k values and packing behavior can                                                                     (5)
reduce the practical effect of reordering.                                                   #{qi : EM (qi ) = 0}
                                                                            em zero rate =                           .      (6)
                                                                                                       N
3.6 Packing                                                        For stability experiments, we compute mean and standard
                                                                 deviation across repeated seeded runs.
Retrieved chunks are packed into a generation context under
an approximate maximum context budget of 452 tokens. The
system tracks packed token count, packed chunk count, and 3.9 Experimental Environment
whether the gold answer appears in the packed context.           Experiments were conducted in Google Colab us-
   Packing is treated as a separate stage because retrieval suc- ing an NVIDIA T4 GPU runtime with Python 3.10.
cess does not guarantee that answer-bearing evidence reaches The implementation used transformers v4.40.x,
the generator.                                                   sentence-transformers v2.7.x, faiss-cpu v1.8.x,
                                                      and torch v2.2.x. Token-based chunking used the GPT-2
3.7   Generation                                      tokenizer, while generation used the FLAN-T5 tokenizer
                                                      and google/flan-t5-base. Embeddings were normal-
Generation uses google/flan-t5-base with determin- ized before indexing, and a separate IndexFlatIP FAISS
istic decoding and max new tokens = 32 (Chung et al., index was created for each chunk-size setting to preserve
2024). The prompt format is:                          metadata alignment. Generation used greedy decoding with
Context: <packed context>                             max new tokens = 32 and a 512-token truncation limit.

Question: <question>
                                                                      4     Experimental Design
Answer briefly using only the context.
If the answer is not present, say NOT_FOUND.                          4.1    Sensitivity Experiments
                                                                      The sensitivity study contains 32 baseline runs. We vary chunk
                                                                      size, retrieval depth, and reranking while holding noise at zero:
3.8   Metrics
We report final answer metrics together with intermediate di-                     chunk size ∈ {80, 100, 120, 140},                (7)
agnostic metrics. Exact Match (EM) is the strict normalized                               top k ∈ {2, 3, 4, 5},                    (8)
match between prediction and the gold answer. F1 is the token-                          rerank ∈ {off, on}.                        (9)
overlap score between prediction and gold answer. Hit@k
indicates whether any retrieved chunk comes from the gold                The purpose is not to identify a universal best configuration.
context id. Gold-in-packed-context indicates whether the              Instead, the sensitivity study characterizes how different con-
gold answer appears in the final packed context.                      figurations trade off retrieval coverage, context size, latency,
   These metrics separate stages that are often collapsed into        and generation quality.
a single score. Hit@k measures whether retrieval reached
the correct source context. Gold-in-packed-context measures
whether answer-bearing evidence survived packing. EM and F1           4.2    Robustness Experiments
measure whether the generator produced the expected answer.      The robustness study contains 12 runs across four anchor con-
Reporting all four allows the analysis to distinguish retrieval  figurations (Table 1). Noise levels are 10%, 20%, and 30%. For
failures from packing and generation failures.                   each retrieved chunk, noise injection replaces the chunk with a
   We define failure rates as:                                   random corpus chunk with probability noise percent /
                         #{qi : gold chunk retrieved(qi ) = 0}   100.   The number of retrieved chunks remains fixed. Noise
retrieval failure rate =                                       , injection and stability experiments use fixed random seeds for
                                         N
                                                           (4) reproducibility; Appendix D provides the pseudocode.


                                                                  4
        Group            Chunk      top k      Rerank   Noise
        A 80 k2 off           80       2        off      20
        B 80 k2 on            80       2        on       20
        C 140 k5 off         140       5        off      20
        D 140 k5 on          140       5        on       20

Table 2: Stability configurations. Each group is repeated with three
seeds.


                   Chunk size      Preserved    Lost
                       80            477        23
                       100           486        14
                                                                           Figure 2: Preprocessing-induced QA answer loss across chunk sizes.
                       120           491         9
                       140           497         3

    Table 3: Preprocessing-induced answer survival by chunk size.


4.3     Stability Experiments
The stability study contains 12 repeated-seed runs across four
groups (Table 2). Each group is repeated with seeds 1, 2,
and 3. Noise is fixed at 20% because it provides a moderate
stress condition: strong enough to induce variability, but not
so destructive that the pipeline collapses.


5      Results
5.1     Preprocessing Answer Survival                                           Figure 3: Baseline Hit@k increases with retrieval depth.
Smaller chunk sizes caused more preprocessing-induced an-
swer loss. With chunk size 80, 23 of the 500 QA pairs lost
their answer after filtering. With chunk size 140, only 3 QA
pairs were lost (Table 3; Figure 2).                                       representative configurations that make this tradeoff visible
   Smaller non-overlapping chunks fragment contexts more                   without listing all 32 sensitivity runs.
aggressively and produce short tail chunks that are removed by
the token-count filter. When an answer appears in a removed                   This pattern is one of the clearest examples of non-
chunk or is separated from necessary context, the question                 monotonic RAG behavior in the study. The system retrieves
becomes unanswerable before retrieval begins.                              more gold-context evidence at higher top k, but the genera-
   Chunking is not a neutral preprocessing step. It changes the            tor does not consistently convert that additional evidence into
answerability of the evaluation set and should be considered               better answers.
part of the RAG system behavior. This supports the broader
                                                                              Higher top k increases the probability of retrieving the
claim that RAG failures can originate before retrieval.
                                                                           gold context, but it also increases the amount of context passed
                                                                           into generation. Larger packed contexts may dilute attention,
5.2     Sensitivity to Retrieval Configuration                             introduce irrelevant evidence, or create competition between
                                                                           answer-bearing and distractor content.
Increasing top k improved retrieval coverage. Averaged
across baseline configurations, Hit@k increased from 0.726 at                This is the central retrieval-generation mismatch of the study.
top k=2 to 0.834 at top k=5. Gold-in-packed-context also                   Retrieval coverage and packed-context coverage are necessary
increased from 0.699 to 0.796 across the same range (Figure 3).            but not sufficient for answer quality. Figure 5 connects this
This indicates that retrieval depth reliably improves coverage,            mismatch to input-token growth: broader retrieval produces
but coverage alone does not determine whether retrieved evi-               longer prompts, and several high-token configurations show
dence is usable for generation.                                            weaker F1. A configuration can retrieve more evidence while
   However, final answer quality did not follow the same mono-             making generation harder. Therefore, RAG evaluation should
tonic pattern. Mean F1 peaked at top k=3 and then decreased                report retrieval and generation metrics separately and should
at higher retrieval depths (Table 4; Figure 4). Table 5 highlights         avoid treating deeper retrieval as automatically better.


                                                                       5
      top k     Hit@k     Gold     EM       F1      Tokens
         2       0.726    0.699   0.455    0.510    242.3
         3       0.778    0.749   0.481    0.540    341.3
         4       0.807    0.778   0.408    0.474    425.0
         5       0.834    0.796   0.367    0.426    470.2

       Table 4: Baseline means grouped by retrieval depth.




                                                                         Figure 5: Relationship between input token count and F1, supporting
                                                                         the context-overload interpretation.




Figure 4: Baseline F1 shows non-monotonic behavior as retrieval
depth increases.



5.3 Configuration Tradeoffs Rather Than a Uni-
    versal Optimum

The strongest EM configuration in the baseline grid was chunk
size 120 with top k=3, for both rerank off and rerank on. The              Figure 6: F1 degradation under increasing retrieval corruption.
strongest F1 region included chunk size 120 with top k=3
and chunk size 140 with top k=3. In contrast, the highest
Hit@k occurred at chunk size 140 with top k=5, while the
highest gold-in-packed-context occurred at chunk size 120
                                                                         5.4    Robustness Under Retrieval Noise
with top k=5.
                                                                         Retrieval corruption caused progressive degradation. Averaged
   The chunk 120, top k=5 case is especially informative. It
                                                                         across the four robustness anchors, Hit@k decreased from
achieved the highest gold-in-packed-context rate in the base-
                                                                         0.711 at 10% noise to 0.561 at 30% noise. Mean F1 decreased
line grid, yet its EM and F1 dropped sharply relative to the
                                                                         from 0.548 to 0.442, while retrieval failure and packing fail-
moderate-depth top k=3 setting. This is not a retrieval fail-
                                                                         ure increased (Table 6; Figures 6 and 7). The degradation is
ure in the usual sense; it is a case where evidence availability
                                                                         gradual rather than abrupt, which suggests that RAG reliability
and generation quality diverge. One plausible explanation is
                                                                         weakens as retrieval evidence is increasingly corrupted instead
that the broader retrieval depth increased the packed-token
                                                                         of failing only after a single threshold.
load, making the generator more vulnerable to context over-
load or truncation effects. This interpretation is consistent with          Random chunk replacement reduces the probability that
the token-growth trend in Table 4 and Figure 5. The result               retrieved evidence comes from the gold context. This affects
makes the retrieval-generation mismatch concrete: placing                downstream packing because fewer answer-bearing chunks are
answer-bearing evidence into the prompt is necessary, but not            available to include in the prompt. Generation quality then
sufficient, for reliable generation.                                     declines because the generator receives weaker or missing
   This pattern should not be read as a single universal op-             evidence.
timum. Instead, different configurations optimize different                 RAG degradation under retrieval corruption is progressive
properties. Broader retrieval improves coverage but increases            rather than binary. The system does not simply work or fail;
context length and latency. Moderate retrieval depth can bal-            instead, errors propagate across retrieval, packing, and genera-
ance coverage and generation quality. Larger chunks reduce               tion. This supports the need for robustness evaluation before
preprocessing answer loss but can contribute to heavier con-             deployment, especially for applications where retrieval quality
texts. These tradeoffs are the point of the sensitivity analysis.        may vary.


                                                                     6
                   Observation                             Chunk     top k        Rerank    Hit@k     Gold      EM        F1
                   Strong EM/F1 region                       120        3           off      0.790    0.766    0.496     0.556
                   Same region with rerank                   120        3           on       0.790    0.766    0.496     0.556
                   Highest Hit@k                             140        5           off      0.850    0.804    0.454     0.524
                   Highest gold-in-packed / mismatch         120        5           off      0.842    0.818    0.196     0.242
                   High-context degradation case             140        4           off      0.820    0.812    0.260     0.322

Table 5: Representative sensitivity configurations. The table emphasizes tradeoffs rather than presenting the full 32-run grid: retrieval-oriented
metrics can be strongest in broader regimes, while generation quality can peak elsewhere.


       Noise     Hit@k     Gold      EM        F1      Ret. fail                    Group            EM       EM std      F1      F1 std
        10%      0.711     0.672    0.421     0.548      0.289                      A 80 k2 off      0.357    0.0058     0.456    0.0091
        20%      0.639     0.604    0.373     0.485      0.361                      B 80 k2 on       0.357    0.0058     0.456    0.0091
        30%      0.561     0.541    0.339     0.442      0.439                      C 140 k5 off     0.381    0.0140     0.491    0.0108
                                                                                    D 140 k5 on      0.381    0.0140     0.491    0.0108
      Table 6: Mean robustness metrics by retrieval noise level.
                                                                                  Table 7: Stability summary across three seeds per group.




       Figure 7: Retrieval failure increases as noise increases.              Figure 8: F1 standard deviation across repeated seeded runs.




5.5     Stability Across Repeated Seeded Runs                               5.6    Multi-Stage Failure Analysis

The small strict retrieval groups exhibited lower observed vari-
ance, while the broader 140/k5 groups showed moderately Failure analysis is one of the core contributions of this study. A
higher variance. The 80/k2 groups had F1 standard deviation final answer failure can arise from at least three distinct stages:
of 0.0091, while the 140/k5 groups had F1 standard deviation
of 0.0108 (Table 7; Figure 8).                                     • Retrieval failure: no retrieved chunk comes from the gold
                                                                     context id.
   Broader retrieval regimes include more chunks and therefore • Packing failure: answer-bearing evidence is not present in
more opportunities for random corruption to alter the packed         the final packed context.
context. Larger chunks and higher top k can improve cov- • Generation failure: answer-bearing evidence is available,
erage, but they also increase the number and size of context         but the generated answer does not match the gold answer.
units affected by noise. Because each group uses three seeds,
the stability results should be read as observed variance under       These failure modes should not be collapsed into a single
a controlled stress condition rather than as a broad statisti- final accuracy metric. For example, an EM-zero result caused
cal claim. A lower-variance configuration can still perform by retrieval failure has a different engineering implication from
poorly, and a higher-performing configuration can show greater an EM-zero result caused by generation failure after successful
variability. This reinforces the paper’s tradeoff framing: config- retrieval. The first suggests retrieval or indexing issues; the
urations differ across coverage, generation quality, robustness, second suggests context use, prompting, or model limitations.
latency, and stability.                                            This distinction is central to diagnosing RAG behavior.


                                                                        7
6     Discussion                                                         that improve retrieval coverage may reduce generation quality
                                                                         or efficiency. In applied RAG systems, configuration tuning
6.1    Retrieval-Generation Mismatch                                     should therefore consider retrieval coverage, answer quality,
                                                                         context length, and runtime cost jointly rather than optimizing
The main finding is that retrieval and generation quality are            any single metric in isolation.
not monotonically correlated. Increasing top k improves
Hit@k and gold-in-packed-context, but answer quality peaks
at moderate retrieval depth and declines in broader regimes.             6.5    Stability and Reproducibility
One interpretation is that retrieving more evidence can make
                                                                         The stability experiments provide an exploratory view of
the generation problem harder, even when it makes the retrieval
                                                                         repeated-run variability under moderate noise. The observed
problem easier.
                                                                         differences are modest, but they support the idea that broader
   This mismatch matters because RAG evaluation often re-                retrieval regimes can show higher variance. Because only three
ports retrieval-oriented and answer-oriented metrics together,           seeds are used per group, these results should be treated as
which can make retrieval improvements appear to be a proxy               an initial stability analysis rather than a definitive statistical
for answer improvements (Lewis et al., 2020; Chen et al., 2024;          characterization.
Saad-Falcon et al., 2024). Our results support a more cautious
interpretation: retrieval coverage is a necessary condition for
grounded generation, but the generator must still identify and           6.6    Reranking Under Tested Conditions
use the correct evidence inside a limited and potentially noisy
                                                                         Reranking had limited measurable effect in both baseline and
context.
                                                                         stability settings. This result should be interpreted carefully.
                                                                         The reranker used an embedding-based similarity signal related
6.2    Context Overload and Attention Dilution                           to the original retrieval signal, and small top k values or
                                                                         packing behavior may have limited the effect of reordering.
The sensitivity results support a context-overload interpretation.       The result does not imply that reranking is generally ineffective;
Higher top k increases average input tokens, and higher input-           rather, it indicates that reranking design and signal diversity
token regimes show weaker EM/F1 in several configurations.               matter when reranking is expected to improve RAG behavior.
This does not isolate a single mechanism, but it is consistent              This result highlights that reranking effectiveness depends
with attention dilution, irrelevant evidence, and conflicting            not only on reranker quality, but also on signal diversity and
context competing with the answer-bearing passage.                       downstream packing dynamics.
   The practical implication is that retrieval depth should be
tuned jointly with chunk size and context budget. More context
is not automatically better context.                                     7     Recommendations
6.3    Robustness Under Corruption                                       These results point to practical evaluation habits rather than a
                                                                         single preferred configuration. The recommendations below
Noise experiments show that retrieval corruption causes pro-             emphasize separating pipeline stages and tuning for tradeoffs
gressive degradation across the pipeline. The degradation ap-            instead of optimizing only final answer accuracy.
pears in retrieval metrics, packed-context metrics, final answer         • Evaluate retrieval and generation separately instead of rely-
metrics, and failure rates. This is important for real-world RAG           ing only on EM/F1.
systems because retrieval quality can degrade due to domain              • Track gold-in-packed-context and failure rates to identify
shift, ambiguous queries, embedding mismatch, stale indexes,               where failures occur.
or noisy corpora.                                                        • Tune top k jointly with chunk size and context budget.
   The anchor configurations also show that robustness is                • Monitor input token length to avoid context overload.
configuration-dependent. Broader retrieval can provide re-               • Test retrieval-corruption robustness before deployment.
dundancy, but it also increases context load. Strict retrieval can       • Measure seed-level stability for critical configurations.
be more predictable, but it may be more fragile when the few             • Use stronger or signal-diverse rerankers if reranking is ex-
retrieved chunks are corrupted.                                            pected to provide measurable gains.

6.4    Computational Tradeoffs
                                                                         8     Limitations and Threats to Validity
The sensitivity results also show a systems cost tradeoff. In-
creasing retrieval depth and using larger chunks increases the           The current study focuses on controlled experimental settings
amount of context passed to the generator, which raises input-           and leaves broader architectural and retrieval variations for
token usage and can increase latency. Averaged across baseline           future work. Experiments use a single dense embedding
configurations, increasing top k from 2 to 5 raised mean in-             model, MiniLM, and a single generator model, FLAN-T5-
put tokens from 242.3 to 470.2 and mean latency from 1549.9              base. Results may differ with larger instruction-tuned models,
ms to 2534.1 ms. These costs matter because the same settings            domain-specific retrievers, or stronger generators. Reranking is


                                                                     8
embedding-based and uses a signal closely related to retrieval;     10.1609/aaai.v38i16.29728. URL https://ojs.aaai.
a cross-encoder reranker or hybrid retriever may produce differ-    org/index.php/AAAI/article/view/29728.
ent behavior. Chunking uses non-overlapping token windows
only, while overlapping or semantic chunking may reduce Hyung Won Chung, Le Hou, Shayne Longpre, Barret Zoph,
answer fragmentation. Retrieval noise is random corruption          Yi Tay, William Fedus, Yunxuan Li, Xuezhi Wang, Mostafa
rather than adversarial or semantically similar distractor injec-   Dehghani, Siddhartha Brahma, Albert Webson, Shixi-
tion. Finally, the stability study uses three seeds per group,      ang Shane Gu, Zhuyun Dai, Mirac Suzgun, Xinyun Chen,
which is sufficient for exploratory variance analysis but not for   Aakanksha    Chowdhery, Alex Castro-Ros, Marie Pellat,
broad statistical claims.                                           Kevin   Robinson,  Dasha Valter, Sharan Narang, Gaurav
   Internal validity threats include the use of answer-string       Mishra,   Adams  Wei   Yu, Vincent Zhao, Yanping Huang,
matching for gold-in-packed-context and EM/F1, which can            Andrew    Dai, Hongkun   Yu, Slav Petrov, Ed H. Chi, Jeff
understate semantically correct answers or overstate evidence       Dean,  Jacob  Devlin, Adam  Roberts, Denny Zhou, Quoc V.
presence when answer strings are ambiguous. We mitigate             Le, and  Jason Wei. Scaling instruction-finetuned language
retrieval ambiguity by using context id for Hit@k rather            models.   Journal of  Machine  Learning Research, 25(70):
than answer text alone. External validity threats include the       1–53, 2024.
fixed 500-question QA subset, the single corpus, and the tested
                                                                  Yunfan Gao, Yun Xiong, Xinyu Gao, Kangxiang Jia, Jinliu
range of retrieval depths.
                                                                    Pan, Yuxi Bi, Yi Dai, Jiawei Sun, Meng Wang, and Haofen
   Results should therefore be interpreted as behavioral ob-
                                                                    Wang. Retrieval-augmented generation for large language
servations under the tested pipeline configuration rather than
                                                                    models: A survey. arXiv preprint arXiv:2312.10997, 2023.
universal properties of all RAG systems.
                                                                  Jeff Johnson, Matthijs Douze, and Hervé Jégou. Billion-scale
                                                                     similarity search with GPUs. IEEE Transactions on Big
9    Conclusion                                                     Data, 7(3):535–547, 2021. doi: 10.1109/TBDATA.2019.
This paper presented a controlled empirical analysis of RAG          2921572.
sensitivity, robustness, and stability across 56 runs. The re- Vladimir Karpukhin, Barlas Oguz, Sewon Min, Patrick Lewis,
sults show that RAG systems are configuration-sensitive and       Ledell Wu, Sergey Edunov, Danqi Chen, and Wen-tau Yih.
that improved retrieval coverage does not necessarily translate   Dense passage retrieval for open-domain question answer-
into improved generation quality. Smaller chunks increase         ing. In Proceedings of the 2020 Conference on Empirical
preprocessing-induced answer loss, while broader retrieval       Methods in Natural Language Processing, pages 6769–6781.
regimes improve coverage but can introduce context overload       Association for Computational Linguistics, 2020.
and higher variance. Under retrieval corruption, degradation
is progressive and propagates through retrieval, packing, and Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni,
generation. These findings support evaluating RAG systems         Vladimir Karpukhin, Naman Goyal, Heinrich Kuttler, Mike
as multi-stage pipelines rather than only through final answer    Lewis, Wen-tau Yih, Tim Rocktäschel, Sebastian Riedel,
accuracy. As RAG systems move into production and high-           and Douwe Kiela. Retrieval-augmented generation for
reliability applications, understanding where and why failures    knowledge-intensive NLP tasks. In Advances in Neural
emerge may become as important as improving final bench-          Information Processing Systems, volume 33, 2020.
mark accuracy itself.
                                                                Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape,
                                                                  Michele Bevilacqua, Fabio Petroni, and Percy Liang. Lost
Acknowledgements                                                  in the middle: How language models use long contexts.
                                                                 Transactions of the Association for Computational Linguis-
The author used generative AI tools, including OpenAI ChatG-      tics, 12:157–173, 2024.
PT/Codex and Anthropic Claude, for limited assistance with
editorial refinement, LaTeX formatting, proofreading, and tar- Sezen Perçin, Xin Su, Qutub Sha Syed, Phillip Howard, Alek-
geted coding support during development. All experimental         sei Kuvshinov, Leo Schwinn, and Kay-Ulrich Scholl. In-
design, implementation decisions, analysis, interpretation, and   vestigating   the robustness of retrieval-augmented genera-
final scientific conclusions were performed and verified by the   tion  at the query level. In Proceedings of the Fourth Work-
author.                                                           shop   on  Generation, Evaluation and Metrics (GEM), pages
                                                                  439–457, Vienna, Austria and virtual meeting, 2025. As-
                                                                  sociation for Computational Linguistics. URL https:
References                                                       //aclanthology.org/2025.gem-1.38/.

Jiawei Chen, Hongyu Lin, Xianpei Han, and Le Sun. Bench- Pranav Rajpurkar, Jing Zhang, Konstantin Lopyrev, and Percy
   marking large language models in retrieval-augmented gen-    Liang. SQuAD: 100,000+ questions for machine compre-
   eration. In Proceedings of the AAAI Conference on Artificial hension of text. In Proceedings of the 2016 Conference on
   Intelligence, volume 38, pages 17754–17762, 2024. doi:       Empirical Methods in Natural Language Processing, pages


                                                              9
    2383–2392, Austin, Texas, 2016. Association for Compu- text reports the key mean and variance patterns directly.
    tational Linguistics. doi: 10.18653/v1/D16-1264. URL
    https://aclanthology.org/D16-1264/.
                                                                   C     Prompt
Nils Reimers and Iryna Gurevych. Sentence-BERT: Sentence
  embeddings using siamese BERT-networks. In Proceed-
                                                                   Context: <packed context>
  ings of the 2019 Conference on Empirical Methods in Nat-
  ural Language Processing and the 9th International Joint         Question: <question>
  Conference on Natural Language Processing, pages 3982–
  3992, Hong Kong, China, 2019. Association for Compu-             Answer briefly using only the context.
  tational Linguistics. doi: 10.18653/v1/D19-1410. URL             If the answer is not present, say NOT_FOUND.
  https://aclanthology.org/D19-1410/.
Jon Saad-Falcon, Omar Khattab, Christopher Potts, and Matei
  Zaharia. ARES: An automated evaluation framework for D Noise Injection Pseudocode
  retrieval-augmented generation systems. In Proceedings
  of the 2024 Conference of the North American Chapter
                                                            for chunk in retrieved_chunks:
  of the Association for Computational Linguistics: Hu-
                                                               if random() < noise_percent / 100:
  man Language Technologies (Volume 1: Long Papers),              chunk = random_chunk_from_corpus()
  pages 338–354, Mexico City, Mexico, 2024. Association
  for Computational Linguistics. doi: 10.18653/v1/2024.
  naacl-long.20. URL https://aclanthology.org/
  2024.naacl-long.20/.                                      E Graph Catalog
Jiashuo Sun, Xianrui Zhong, Sizhe Zhou, and Jiawei Han.            Main paper figures include the pipeline architecture diagram,
   DynamicRAG: Leveraging outputs of large language model          preprocessing answer loss, baseline Hit@k vs. top k, base-
   as feedback for dynamic reranking in retrieval-augmented        line F1 vs. top k, baseline F1 vs. input tokens, noise F1, noise
   generation, 2025. URL https://arxiv.org/abs/                    retrieval failure, and stability F1 standard deviation. Additional
   2505.07233.                                                     plots are available in the supplementary material, including
                                                                   EM vs. top k, gold-in-packed-context vs. top k, latency
Jiashuo Sun, Pengcheng Jiang, Saizhuo Wang, Jiajun Fan,
                                                                   vs. top k, noise Hit@k, noise EM, noise gold-in-packed-
   Heng Wang, Siru Ouyang, Ming Zhong, Yizhu Jiao, Cheng-
                                                                   context, noise packing failure, noise EM-zero failure, average
   song Huang, Xueqiang Xu, Pengrui Han, Peiran Li, Jiaxin
                                                                   noisy chunks, stability EM standard deviation, stability Hit@k
   Huang, Ge Liu, Heng Ji, and Jiawei Han. Rethinking
                                                                   standard deviation, and stability F1 mean.
   the reranker: Boundary-aware evidence selection for ro-
   bust retrieval-augmented generation, 2026. URL https:
   //arxiv.org/abs/2602.03689.
Wenhui Wang, Furu Wei, Li Dong, Hangbo Bao, Nan Yang,
 and Ming Zhou. MiniLM: Deep self-attention distillation
 for task-agnostic compression of pre-trained transformers.
 In Advances in Neural Information Processing Systems, vol-
 ume 33, 2020.



A      Compact Run Summary
Table 8 reports representative configurations from the sensi-
tivity and robustness experiments. The selected rows cover
the strongest generation region, retrieval-heavy configurations,
a retrieval-generation mismatch case, and the 20% noise an-
chors. The complete 44-run sensitivity and robustness table is
provided in the supplementary material.


B      Stability Group Summary
Table 9 provides the group-level stability summary used in
Section 5.4. The table is kept in the appendix because the main


                                                                  10
 Role                                       Run      Chunk        k     Rerank      Noise        Hit@k          Gold       EM      F1
 Best EM / high F1 region                    19       120         3        off            0       0.790      0.766        0.496   0.556
 Same region with rerank                     20       120         3        on            0        0.790      0.766        0.496   0.556
 Highest Hit@k                               31       140         5        off           0        0.850      0.804        0.454   0.524
 Highest gold-in-packed / mismatch case      23       120         5        off            0       0.842      0.818        0.196   0.242
 Noise anchor A at 20%                       37        80         2        off           20       0.566      0.502        0.324   0.423
 Noise anchor B at 20%                       38        80         5        on            20       0.692      0.630        0.394   0.519
 Noise anchor C at 20%                       39       140         2        on            20       0.592      0.608        0.394   0.508
 Noise anchor D at 20%                       40       140         5        off           20       0.706      0.676        0.380   0.489

Table 8: Representative sensitivity and robustness runs used to connect the appendix to the main-paper tradeoff analysis.




            Group            Chunk     k    Rerank    Noise           Seeds      EM           EM std       F1          F1 std
            A 80 k2 off        80      2      off       20             3         0.357        0.0058      0.456    0.0091
            B 80 k2 on         80      2      on        20             3         0.357        0.0058      0.456    0.0091
            C 140 k5 off      140      5      off       20             3         0.381        0.0140      0.491    0.0108
            D 140 k5 on       140      5      on        20             3         0.381        0.0140      0.491    0.0108

               Table 9: Stability group summary from stability master group summary.csv.




                                                             11

