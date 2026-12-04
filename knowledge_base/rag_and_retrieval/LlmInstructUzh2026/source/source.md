# LLM-INSTRUCT at UZH Shared Task 2026: Constraint-Aware Retrieval and Selective Debate for Paragraph-Level Argument Mining
Source: https://arxiv.org/abs/2607.20430
Kind: pdf
Fetched: 2026-10-17T05:16:05.824684+00:00
Tool: pdftotext
Research-Target: tags: retrieving tag descriptions top-k so the LLM selects from a closed set; rejection of out-of-set labels; numbers
Topic: rag_and_retrieval

                                                             LLM-I NSTRUCT at UZH Shared Task 2026:
                                                          Constraint-Aware Retrieval and Selective Debate for
                                                                 Paragraph-Level Argument Mining
                                             Phuong Huu Vu Tran1,*,** , Long Minh Vo2,*,** , Son Nguyen Minh Le1 , Hoang Van2,3
                                                                   1
                                                                     Vietnamese-German University, Vietnam
                                                                      2
                                                                        RMIT University Vietnam, Vietnam
                                                                      3
                                                                        VANGIA INNOVATIONS, Vietnam
                                                                        *
                                                                          These authors contributed equally.
                                               **
                                                  Corresponding authors: 10425032@student.vgu.edu.vn, s4215945@rmit.edu.vn
                                                                Abstract                               predictions. We therefore narrow the admissible out-
                                                                                                       put space before final generation. Candidate retrieval
                                             We present LLM-I NSTRUCT, the winning sys-                narrows the tag space; organizer-provided metadata is
                                             tem for the UZH Shared Task at ArgMining                  reused in retrieval and in per-dimension caps; decoding
                                             2026 on paragraph-level argument mining in                is projected back to the retrieved set; and final validation
                                             UN and UNESCO resolutions. The task re-                   enforces the submission schema.
                                             quires paragraph-type classification, prediction             This paper makes three contributions. First, it de-
                                             of a subset of 141 official tags, and directed            scribes the end-to-end pipeline of the first-ranked LLM-




arXiv:2607.20430v1 [cs.CL] 10 May 2026
                                             relation prediction under a strict JSON schema            INSTRUCT submission under the official shared-task
                                             setting using only open-weight models up to 8B            constraints. Second, it identifies the key design choice
                                             parameters. We frame the task as constrained              behind the result: constraining admissible tags before
                                             structured prediction. The system first narrows           generation instead of asking the model to search the
                                             the candidate tag space with metadata-aware               full 141-tag inventory. Third, it reports the development
                                             dense retrieval, then applies constrained decod-          trajectory that exposed the main failure mode of early
                                             ing with per-dimension caps, escalates only               runs, namely cross-dimension over-prediction.
                                             uncertain cases to a three-agent debate branch,
                                             and finally validates the output schema. On the           2     Related Work
                                             official leaderboard, LLM-I NSTRUCT ranked
                                             1st overall, with 1st in F1 and 5th in LLM-as-            Our system combines ideas from constrained decoding,
                                             a-Judge. During development, our configura-               dense retrieval, debate-style reasoning, and argument-
                                             tion search further improved Task 1b Micro-F1             mining pipelines. In particular, it is closest to settings
                                             from 35.83% to 40.08% while keeping the in-               that restrict admissible outputs before or during decod-
                                             ternal Task 2 score at 4.421. The main lesson is          ing (Geng et al., 2023; Liu et al., 2022), while also draw-
                                             simple: reducing the decision space before gen-           ing on dense retrieval (Karpukhin et al., 2020), debate-
                                             eration improves both accuracy and submission             style control (Du et al., 2024), and prior argument-
                                             robustness. Our code and supporting scripts are           mining work (Lawrence and Reed, 2020; Stab and
                                             publicly available at: https://github.com/LLM-            Gurevych, 2017). The difference in this shared task
                                             Instruct-at-UZH-Shared-Task-2026/Method                   is that semantic plausibility alone is not enough: pre-
                                                                                                       dictions must also satisfy a strict output schema. For
                                         1   Introduction                                              broader context, our pipeline also contrasts with end-
                                                                                                       to-end and text-to-text approaches to argument mining,
                                         The UZH Shared Task at ArgMining 2026 asks partic-            including structured prediction as generation (Paolini
                                         ipants to reconstruct argumentative structure in highly       et al., 2021), end-to-end universal argument mining
                                         formal institutional texts. For each paragraph, a system      (Cao, 2023), fine-tuned LLM pipelines for AM (Cabessa
                                         must determine whether it belongs to the preambular or        et al., 2025), and recent LLM work on relation-based
                                         operative part of a document, assign a subset of 141 pre-     argument mining (Gorur et al., 2025).
                                         defined thematic tags, and recover directed argumenta-
                                         tive relations to other paragraphs in the same document.      3     Proposed Method
                                         The task is difficult because the texts are long, the label
                                         inventory is closed and structured, and the submission        Figure 1 summarizes the pipeline. The final leaderboard
                                         format is strict: non-conforming JSON is not evaluated.       run has three prediction stages followed by a submission-
                                         In other words, the benchmark requires both semantic          safety layer. We design the pipeline to satisfy these
                                         plausibility and schema-valid output.                         strict task constraints while keeping generation tightly
                                            This benchmark is better viewed as a constrained pre-      controlled. We describe its components next.
                                         diction task than as open-ended text generation. The
                                         model must reason over long institutional paragraphs,         3.1   Type stage
                                         but it must also stay within a fixed label inventory,         Each paragraph is first classified as preambular or op-
                                         preserve paragraph indices, and produce schema-valid          erative. In development, we found that a deterministic
                                                             Final leaderboard pipeline

 Input document                                        2. Tag stage                                                               Submission safety
                            1. Type stage                                                      3. Relation stage
 French paragraph text                                 prototype retrieval: Dim | Cat | Code                                      schema normalization
                            deterministic heuristic                                            locality + similarity candidates
 English translation                                   top-k closed set + caps                                                    closed-set checks
                            preambular vs. operative                                           LLM scoring + edge caps
 document metadata                                     LLM tag selection                                                          JSON validation

                                                          Selective debate in final run
                                                          3-agent rebuttal on hard cases
                                                          project back to closed set

Figure 1: System pipeline. The winning configuration reduces the decision space before final generation: dense
retrieval creates an admissible tag set, organizer-provided metadata is encoded in the tag prototypes and reused
for per-dimension caps, and high-uncertainty cases are escalated to a three-agent debate branch whose output is
projected back onto the same admissible label set before final schema validation.


Table 1: Representative triggers used by the type heuris-                     date set is rejected. Together, these controls address
tic.                                                                          the main failure mode observed during development,
  Rule type              Example opener                Predicted              namely cross-dimension over-prediction.
                                                       type                      In addition to retrieving candidate tags, the final tag
  French pream-          Considérant ..., Recon-       preambular             prompt includes up to three retrieved in-context exam-
  bular cue              naissant ..., Rappelant ...                          ples from the training release when their embedding
  French opera-          Demande ..., Souligne ...,    operative              similarity exceeds 0.70. These examples are used only
  tive cue               Attire ..., Proclame ...                             as contextual evidence for how similar paragraphs are
  English com-           Calls upon ..., Takes note    operative              tagged; they do not expand the official tag inventory,
  pound cue              ...
  Numbering pat-         1., 2), (3) at para-          operative              and the final prediction is still projected back to the
  tern                   graph start                                          retrieved closed set.
  Fallback               no cue matched                preambular
                                                                              3.3     Selective debate branch
heuristic was more stable than a pure LLM-based alter-
                                                                             We also implement a hard-case route with three open-
native, so the final configuration keeps this step rule-
                                                                             weight 8B agents-Qwen3-8B (Yang et al., 2025), Llama-
based. Specifically, we classify paragraphs as operative
                                                                             3.1-8B-Instruct (Grattafiori et al., 2024), and Ministral-
when they match explicit numbered clause patterns or
                                                                             8B-Instruct (Mistral AI, 2024)-inspired by debate-style
operative cue phrases, and otherwise default to pream-
                                                                             reasoning (Du et al., 2024).
bular. Table 1 gives representative triggers used by the
                                                                                Under this setup, a debate is triggered only for uncer-
heuristic. This reduces variance early in the pipeline
                                                                             tain paragraphs, namely cases where the top-1 tag mar-
and avoids propagating unstable type decisions to later
                                                                             gin is low under a development-tuned routing rule, the
stages.
                                                                             heuristic and generator disagree on type, or the retrieved
3.2   Metadata-aware tag retrieval and decoding                              candidates show strong overlap across competing tag
                                                                             dimensions. Each agent proposes a type/tag hypothesis,
The tag stage is the core of the system. We read the
                                                                             the agents exchange one focused rebuttal round, and
official tag CSV and keep rows whose CODE field is
                                                                             a constrained selector accepts only labels that remain
neither empty nor NA. For each remaining tag t, let dt ,
                                                                             inside the retrieved candidate set while reapplying the
ct , and yt denote its released dimension, category, and
                                                                             same per-dimension caps. Put differently, debate never
CODE fields. We textualize the tag prototype as
                                                                             expands the admissible label set; it only helps resolve
                         pt = dt ∥ ct ∥ yt ,                                 hard cases within the same retrieved closed set.

where ∥ denotes string concatenation. We then embed                           3.4     Relation stage
both pt and the paragraph text with intfloat/e5-base-v2                      Relation prediction starts from sparse candidate gen-
(Wang et al., 2022), and cosine similarity is then used                      eration rather than exhaustive all-pairs scoring. For
for dense top-k retrieval (Wang et al., 2022; Karpukhin                      clarity, Table 2 summarizes the four official relation la-
et al., 2020).                                                               bels used in Subtask 2. For each source paragraph, we
   This design makes the retrieval process metadata-                         form a candidate target set by taking all targets within
aware: dimension and category information is present                         a locality window of one paragraph and adding the top
inside the prototype text before final tag generation.                       six embedding-similar targets in the same prediction
The LLM never predicts over the full 141-tag inven-                          instance. This keeps nearby discourse links available
tory. Instead, it selects from the retrieved closed set.                     while still allowing non-adjacent semantic links.
In the final run, we apply a global cap of 5 tags per                           The Qwen3-8B generator then scores each candidate
paragraph and a per-dimension cap of 2 tags. These                           pair using only the four official labels in Table 2 or
fixed controls limit redundancy within a single semantic                     a no-edge option. We keep pairs whose confidence
region and suppress cross-dimension over-prediction.                         is at least 0.40 and cap each source paragraph at five
Finally, any decoded label outside the retrieved candi-                      outgoing edges, ranked by confidence. These filters
      Table 2: Official relation labels in Subtask 2.          analyzed artifact, all evaluated instances had English
    Label             Informal meaning                         available, so we do not present a separate French-only
                                                               case study in this version.
    supporting        strengthens or justifies another para-
                      graph
    complemental      adds compatible information with-        4.2     Models and Evaluation Protocol
                      out conflict
    modifying         narrows, qualifies, or conditions an-    The final system complies with the task policy of us-
                      other paragraph                          ing only open-weight models with at most 8B param-
    contradictive     conflicts with or contradicts another    eters. The main generator is Qwen3-8B in 4-bit infer-
                      paragraph                                ence mode (Yang et al., 2025). Dense retrieval uses
                                                               intfloat/e5-base-v2 (Wang et al., 2022). Table 3 reports
control the density of the relation graph and prevent
                                                               the deterministic settings of the best performing internal
relation prediction from becoming an unbounded all-
                                                               configuration.
pairs generation problem. Because the held-out test
release does not expose gold relation labels, we report           We report two complementary views of performance.
relation-output statistics rather than gold precision or       First, we present the official leaderboard results on the
recall for this stage.                                         test set. Because the organizers have not yet released
                                                               the exact official scores, we report rank positions rather
3.5    Submission safety                                       than absolute scores. Second, we report the internal
The final stage focuses on submission validity. It nor-        development trajectory that guided system selection and
malizes schema variants at ingestion, validates required       revealed the main failure mode. Following the shared-
keys before export, enforces the official relation label       task setup, our internal evaluation uses Task 1 scores
set, checks paragraph-index consistency, and attempts          together with a Task 2 score derived from judge-based
to repair malformed JSON up to three times when neces-         relation assessment. Code, prompts, and supporting
sary. This component is essential because submissions          scripts are publicly available at our GitHub repository.
that violate the required format do not receive an official     Component             Setting
score.                                                          Generator             Qwen3-8B (4-bit)
                                                                Reasoning budget      256
4     Experiments                                               Embeddings            intfloat/e5-base-v2
                                                                Language path         English if available, else French
4.1    Data and Official Setting                                Type mode             heuristic
                                                                Tag retrieval         cosine top-k, k = 40
The shared task contains two subtasks. Subtask 1 pre-           Tag textualization    Dimensions | Categories | CODE
dicts paragraph type (preambular or operative) and a            Tag decoding          threshold 0.33; max 5 tags
multi-label subset of 141 official tags. Subtask 2 pre-         Per-dimension cap     max 2 tags per dimension
dicts paragraph-to-paragraph links and labels each di-          Relation candidates   window = 1, k = 6
                                                                Relation filtering    threshold 0.40; max 5 edges/source
rected relation as contradictive, supporting, complemen-        RAG examples          k = 3, minimum cosine score 0.70
tal, or modifying. Official ranking averages an auto-           Debate                enabled for hard cases
mated F1 metric and an LLM-as-a-Judge score. Be-                JSON repair           max 3 retries
cause the public leaderboard reports ranks rather than         Table 3: Key settings of the strongest internal configura-
absolute values, we report official rank positions and         tion and the final leaderboard submission.
complement them with internal development metrics.
   The organizers release a large unlabelled training set
drawn from 2, 695 UN resolutions from the UN-RES               4.3     Results
corpus associated with the SpiritRAG resource (Gao
                                                               4.3.1    Final Rank on the Official Leaderboard
et al., 2025), together with a held-out UNESCO eval-
uation split. We use the task release as provided by           Table 5 gives the official leaderboard ranks. The main
the organizers and do not introduce additional training        empirical outcome is straightforward: LLM-I NSTRUCT
labels. The texts are provided in French, with English         ranked 1st overall. The table also shows the strongest
translations provided by the task organizers to support        competing teams and our earlier submission, LLM-
non-French-speaking participants. In our final configu-        Instruct-2, which corresponds to the earlier Phase2-style
ration, Task 1 and Task 2 read the English field when-         configuration.
ever it is available and otherwise fall back to the original      This pattern is consistent with the design priorities
French paragraph. We prioritize English when available         of the system. The gains appear strongest when the
because the organizer-provided translations simplified         benchmark rewards valid structured output. The official
prompt design, qualitative inspection, and debugging           rank-1 outcome therefore supports our central claim that
for a non-French-speaking team. The task page also re-         schema-aware control layers are useful for paragraph-
leases a CSV file, evaluation_dimensions_updated.csv,          level argument mining under hard output constraints. It
containing the official tag inventory together with di-        also aligns with the internal trajectory in Table 4, where
mension and category metadata. Our method uses this            the earlier submission LLM-Instruct-2 ranked below the
file directly in both retrieval and decoding. In the current   final LLM-I NSTRUCT system.
         Run       Dominant setting                          T1a Acc T1a F1 T1b P T1b R T1b F1 T2 Judge
         Phase_0 Initial baseline from the internal script    72.19    69.69   54.92     26.59      35.83         4.421
         Phase_1 Recall-oriented tagging; looser selection    85.81    83.21   21.57     30.11      25.13         4.388
                 increased over-prediction
         Phase_2 Further recall-oriented tuning; cross-       85.77    83.16   21.53     30.09      25.10         4.364
                 dimension false positives remained high
         Phase_3 Final constraint-aware run with              86.08    83.49   49.94     33.47      40.08         4.421
                 metadata-aware retrieval, selective de-
                 bate, per-dimension caps, and closed-set
                 validation
Table 4: Internal development trajectory. T1a is paragraph-type classification; T1b is tag assignment. T2 Judge is
the internal LLM-as-a-Judge weighted relation score. The main correction from Phase 1/2 to Phase 3 is precision
recovery under a similar recall regime, consistent with the over-prediction diagnosis.

            Team              F1   Judge   Final                         Variant                   P       R      F1      ∆
            LLM-Instruct      1       5     1                            Subset baseline        37.24   22.76   28.26     –
            Prompteam         5       1     2                            No RAG examples        37.52   16.68   23.09 -5.17
            Argchestrators    2       6     3                            CODE-only prototype    27.89   16.23   20.52 -7.74
            HybridArguer      4       3     3                            No closed-set filter   37.45   23.08   28.56 +0.30

            LLM-Instruct-2∗   7       4     6                    Table 6: Subset component diagnostics for Task 1b on
                                                                 a stratified 12-document subset under the same fast de-
Table 5: Official leaderboard ranks from the UZH
                                                                 coding setting. Removing retrieved examples mainly
Shared Task. ∗ LLM-I NSTRUCT-2 is our first submis-
                                                                 reduces recall, while replacing metadata-aware proto-
sion and corresponds to the earlier Phase2-style run.
                                                                 types with CODE-only prototypes substantially reduces
4.3.2   Development trajectory                                   both precision and F1. Closed-set filtering has little
Table 4 summarizes the main development phases. We               effect on F1 but is retained for schema safety.
explain the phases explicitly because the most useful            Box 4.3.3: Representative model output
lesson from development is not merely that the final run         Paragraph (English). “While acknowledging that the num-
                                                                 ber of compulsory school years may vary between countries,
scored higher, but why it scored higher.                         [the Conference] considers it desirable that the number of ac-
   The pattern is informative. Early recall-oriented             tual years of schooling should in no case be less than seven,
configurations raised coarse paragraph-type scores but           and notes that this minimum is already exceeded in many
harmed Task 1b badly. The reason was over-prediction:            countries.”
                                                                 Type. operative
loose tag selection created many cross-dimension false           Tags. LAW_REG, ISC_1
positives. The final run corrected this failure mode by          Outgoing relations. 2, 4, 7 → complemental.
combining metadata-aware retrieval before generation,            Interpretation. A legal-regulatory recommendation aligned
retrieved examples in the tag prompt, per-dimension              with nearby policy paragraphs.
caps during selection, and strict closed-set validation             We also inspected Phase 3 errors by tag dimension.
after decoding.                                                  The largest false-positive counts came from broad di-
                                                                 mensions such as Policy theme (623 FP), Teachers
4.3.3   Component diagnostics                                    (547 FP), Legal frameworks (388 FP), Curriculum (325
We next report a compact component diagnosis, keeping            FP), and Education level (321 FP). The most frequent
only the results that show clear accuracy or robustness          false-positive tags were LAW_REG (194 FP), POL_EIE
effects. The subset ablations use the same stratified            (161 FP), T_OTHER (137 FP), POL_CUR (110 FP),
12-document subset and the same fast decoding setting,           and PEDAG_OTHER (93 FP). This supports the over-
so they should be read as relative component evidence            prediction diagnosis: broad policy-related dimensions
rather than absolute final-system scores. Details are in         are semantically close to many paragraphs and are there-
Table 6.                                                         fore easy to over-select under recall-oriented prompting.
    The strongest component effect comes from metadata-             Performance also varied strongly by tag frequency.
aware prototypes: replacing the Dimension | Category |           For tags appearing more than 20 times in the internal
CODE prototype with CODE-only text reduces subset                reference, Phase 3 achieved 57.22% precision, 33.71%
Task 1b F1 by 7.74 points. Retrieved examples are also           recall, and 42.43% F1. For medium-frequency tags
useful: removing them lowers recall from 22.76% to               with 6–20 references, F1 dropped to 16.61%; for rare
16.68% and F1 by 5.17 points. By contrast, closed-set            tags with at most five references, F1 was only 2.51%.
filtering does not materially change subset F1, but it pre-      Thus, the constraint-aware design reduced broad over-
vents out-of-candidate and invalid raw tags from reach-          prediction but did not solve sparse-label recognition.
ing the final JSON. A full-corpus per-dimension-cap                 More concretely, disabling closed-set filtering intro-
ablation shows a smaller regularization effect: remov-           duced 8 official tags outside the retrieved candidate set
ing the cap changes F1 from 40.26% to 39.84% and                 and 5 invalid raw tags in the trace, even though the sub-
increases false positives from 3,529 to 3,575.                   set F1 changed only marginally. We therefore retain this
    Box 4.3.3 shows a representative output.                     step as a reliability guard rather than an accuracy-driven
component.                                                    6   Conclusion
4.4   Output statistics                                       We presented a compact, constraint-aware, and
                                                              submission-safe system for paragraph-level argument
Operationally, the final submission JSON is organized         mining in UN and UNESCO resolutions. The system
by recommendation-level TEXT_ID values. The final             combines metadata-aware dense retrieval, constraint-
artifact contains 89 prediction instances spanning 44         aware decoding, selective debate for high-uncertainty
unique source documents, where the source document            cases, sparse relation prediction, and explicit schema
title is read from METADATA.structure.doc_title. All          validation. Taken together, these results suggest that un-
runtime and output counts reported below are computed         der hard output constraints, carefully designed control
at this prediction-instance level.                            layers and selectively applied multi-agent reasoning can
    Because the held-out test release does not expose         be as important as stronger generation.
gold relation labels, we cannot compute candidate re-
call or per-label precision/recall against gold for the       Ethics Statement. Our system is intended for re-
final submission. We therefore report descriptive out-        search benchmarking on institutional text, not au-
put statistics directly from the final submission artifact.   tonomous legal or policy decision-making. Its design
Across these prediction instances, the final system pro-      keeps intermediate decisions auditable and makes its
duced 13,323 directed edges among 132,840 possible            constraints explicit.
within-instance paragraph pairs, for a graph density of
10.03%. All four official relation labels are present:
8,949 complemental, 4,199 supporting, 160 modifying,          References
and 15 contradictive. Non-adjacent links were com-
mon: 9,566 edges, or 71.80%, spanned more than one            Jérémie Cabessa, Hugo Hernault, and Umer Mushtaq.
                                                                2025. Argument mining with fine-tuned large lan-
paragraph.
                                                                guage models. In Proceedings of the 31st Inter-
                                                                national Conference on Computational Linguistics,
4.5   Compute report
                                                                pages 6624–6635, Abu Dhabi, UAE. Association for
The final run was executed on 2×NVIDIA GeForce                  Computational Linguistics.
RTX 3090 24GB GPUs and processed the 89 prediction
instances in 1:42:03, averaging 68.81 seconds per pre-        Lang Cao. 2023. Autoam: An end-to-end neural model
diction instance, 2.07 seconds per paragraph, or 34.5           for automatic and universal argument mining. In
                                                                Advanced Data Mining and Applications, pages 517–
minutes per 1k paragraphs.
                                                                531, Cham. Springer Nature Switzerland.
5     Discussion                                              Yilun Du, Shuang Li, Antonio Torralba, Joshua B.
                                                                Tenenbaum, and Igor Mordatch. 2024. Improving
5.1   System Strengths and Advancements                         factuality and reasoning in language models through
Four implementation choices appear central. First,              multiagent debate. In Proceedings of the 41st Inter-
metadata-aware tag prototypes are important: the                national Conference on Machine Learning, ICML’24.
                                                                JMLR.org.
CODE-only diagnostic produced the largest observed
subset drop. Second, retrieved examples improve recall        Yingqiang Gao, Fabian Winiger, Patrick Montjourides,
by supplying paragraph-level usage context without ex-          Anastassia Shaitarova, Nianlong Gu, Simon Peng-
panding the label inventory. Third, admissibility rules         Keller, and Gerold Schneider. 2025. SpiritRAG: A
improve reliability by projecting predictions back to the       Q&A System for Religion and Spirituality in the
retrieved official candidate set. Fourth, per-dimension         United Nations Archive. In Proceedings of the 2025
caps act as a modest regularizer, reducing false positives      Conference on Empirical Methods in Natural Lan-
on the full corpus even though their absolute F1 effect         guage Processing: System Demonstrations, pages
is smaller than the retrieval-related components.               26–41.

5.2   Limitations                                             Saibo Geng, Martin Josifoski, Maxime Peyrard, and
                                                                Robert West. 2023. Grammar-constrained decoding
There are three main limitations in this work. First, the       for structured NLP tasks without finetuning. In Pro-
relation stage is less mature than the tag stage and re-        ceedings of the 2023 Conference on Empirical Meth-
mains sensitive to candidate generation and confidence          ods in Natural Language Processing, pages 10932–
thresholds. Second, our component diagnostics are not           10952, Singapore. Association for Computational
a full factorial ablation. Several toggles are evaluated        Linguistics.
on a stratified subset under a faster decoding setting, so    Deniz Gorur, Antonio Rago, and Francesca Toni. 2025.
they should be interpreted as relative component evi-           Can large language models perform relation-based
dence rather than absolute final-system scores. Third,          argument mining? In Proceedings of the 31st Inter-
the default path prioritizes English translations when          national Conference on Computational Linguistics,
available, so additional cross-lingual analysis on French-      pages 8518–8534, Abu Dhabi, UAE. Association for
only cases would be valuable in future work.                    Computational Linguistics.
Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri,
  Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle,
  Aiesha Letman, Akhil Mathur, Alan Schelten, Alex
  Vaughan, Amy Yang, Angela Fan, Anirudh Goyal,
  Anthony Hartshorn, Aobo Yang, Archi Mitra, Archie
  Sravankumar, Artem Korenev, Arthur Hinsvark, and
  542 others. 2024. The llama 3 herd of models.
  Preprint, arXiv:2407.21783.
Vladimir Karpukhin, Barlas Oguz, Sewon Min, Patrick
  Lewis, Ledell Wu, Sergey Edunov, Danqi Chen, and
  Wen-tau Yih. 2020. Dense passage retrieval for open-
  domain question answering. In Proceedings of the
  2020 Conference on Empirical Methods in Natural
  Language Processing (EMNLP), pages 6769–6781,
  Online. Association for Computational Linguistics.
John Lawrence and Chris Reed. 2020. Argument min-
  ing: A survey. Computational Linguistics, 45(4):765–
  818.
Tianyu Liu, Yuchen Eleanor Jiang, Nicholas Monath,
  Ryan Cotterell, and Mrinmaya Sachan. 2022. Autore-
  gressive structured prediction with language models.
  In Findings of the Association for Computational Lin-
  guistics: EMNLP 2022, pages 993–1005, Abu Dhabi,
  United Arab Emirates. Association for Computational
  Linguistics.
Mistral AI. 2024. Model card for ministral-8b-instruct-
 2410. Accessed 2026-04-16.
Giovanni Paolini, Ben Athiwaratkun, Jason Krone,
  Jie Ma, Alessandro Achille, Rishita Anubhai, Ci-
  cero Nogueira dos Santos, Bing Xiang, and Stefano
  Soatto. 2021. Structured prediction as translation
  between augmented natural languages. Preprint,
  arXiv:2101.05779.
Christian Stab and Iryna Gurevych. 2017. Parsing argu-
  mentation structures in persuasive essays. Computa-
  tional Linguistics, 43(3):619–659.
Liang Wang, Nan Yang, Xiaolong Huang, Binxing
  Jiao, Linjun Yang, Daxin Jiang, Rangan Majumder,
  and Furu Wei. 2022. Text embeddings by weakly-
  supervised contrastive pre-training. arXiv preprint
  arXiv:2212.03533.
An Yang, Anfeng Li, Baosong Yang, Beichen Zhang,
  Binyuan Hui, Bo Zheng, Bowen Yu, Chang Gao,
  Chengen Huang, Chenxu Lv, Chujie Zheng, Day-
  iheng Liu, Fan Zhou, Fei Huang, Feng Hu, Hao
  Ge, Haoran Wei, Huan Lin, Jialong Tang, and 41
  others. 2025. Qwen3 technical report. Preprint,
  arXiv:2505.09388.

