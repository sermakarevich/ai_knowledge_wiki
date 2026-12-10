# A Single Pass Captures the Gain of Document Assessment in Retrieval-Augmented Generation
Source: https://arxiv.org/abs/2611.37839
Kind: pdf
Fetched: 2026-12-04T05:47:47.408209+00:00
Tool: pdftotext

                                                         A Single Pass Captures the Gain of Document Assessment
                                                                    in Retrieval-Augmented Generation

                                                                          Jungseob Lee1 Sugyeong Eo2 Chanjun Park3
                                                                               Hyeonseok Moon4† Jaehyung Seo5†
                                                          1 Korea University      2 Yonsei University Mirae Campus        3 Soongsil University
                                                                          4 Sookmyung Women’s University       5 Konkuk University

                                                                 omanma1928@korea.ac.kr      s.eo@yonsei.ac.kr    chanjun.park@ssu.ac.kr
                                                                            hyns.moon@sookmyung.ac.kr   seojae777@konkuk.ac.kr




arXiv:2611.37839v1 [cs.CL] 27 Nov 2026
                                                                   Abstract                             such passage occupies a slot that useful evidence
                                                                                                        could have filled.
                                                 Retrieval-augmented generation gives a large              Document assessment addresses this problem by
                                                 language model (LLM) only a few retrieved              judging or reranking the candidates before genera-
                                                 documents, so outdated or misleading passages          tion (Asai et al., 2024; Yu et al., 2024; Yan et al.,
                                                 can displace useful evidence. Document as-
                                                 sessment scores the candidates before gener-
                                                                                                        2024; Chang et al., 2025; Sun et al., 2023). Re-
                                                 ation, and recent systems spend extra LLM              cent systems go further and spend more LLM calls
                                                 calls on repeated judgments or specialized as-         on this step. For example, they assign specialized
                                                 sessor roles. However, it is unclear how much          agents to evaluate the documents or let agents de-
                                                 of this work a system with a fixed retriever           bate conflicting evidence (Wang et al., 2025a; Hu
                                                 and answer generator needs. To answer this             et al., 2025; Smit et al., 2024; Lee et al., 2026c),
                                                 question, we compare assessment recipes un-            and sampling several outputs offers another way to
                                                 der a matched protocol that fixes the questions,
                                                                                                        spend calls (Wang et al., 2023; Lee et al., 2026a).
                                                 candidate pools, answer generator, and context
                                                 budget. Across conflicting, entity-ambiguous,          Each addition multiplies the number of LLM calls.
                                                 and open-domain question answering with five           Moreover, the value of the extra calls is difficult
                                                 open-weight LLMs, we find that a single as-            to isolate because published systems differ in their
                                                 sessment pass, such as one relevance judgment          retrievers, answer prompts, and context sizes. We
                                                 for each document, captures the gain of assess-        therefore ask how much document assessment a
                                                 ment, whereas repeated judgments, extra roles,         system with a fixed retriever and answer generator
                                                 and answer voting multiply the calls without a         needs.
                                                 reliable further gain. The gain comes chiefly
                                                 from which documents enter the context and
                                                                                                           In this work, we answer this question with a
                                                 tends to be largest under tight budgets. For           matched protocol, illustrated in Figure 1. Specif-
                                                 new retrieval settings without answer labels,          ically, every assessment recipe receives the same
                                                 we propose a score-entropy pilot that recom-           questions, the same ordered candidate pools, the
                                                 mends which recipe to validate first, and on two       same answer generator and prompt, and the same
                                                 held-out benchmarks it recommends the most             number of documents in the answer context. The
                                                 accurate recipe or one nearly tied with it.            unfiltered baseline, NF, sends the first documents
                                                                                                        of the initial order, whereas RelScore asks an LLM
                                         1       Introduction                                           assessor for one relevance score for each document
                                         Retrieval-augmented generation (RAG) supplies a                and sends the highest-scoring ones. We compare
                                         large language model (LLM) with retrieved pas-                 this single assessment pass with recipes that spend
                                         sages that can support its answer (Lewis et al.,               more LLM calls. RepeatScore averages three sam-
                                         2020). The answer context holds only a few doc-                pled judgments from a generic quality instruction,
                                         uments. However, a retrieved list can also contain             and further variants repeat the relevance judgment,
                                         outdated statements, unsupported claims, or pas-               add consistency and conflict assessors, or vote over
                                         sages about a different entity (Chen et al., 2024a;            sampled answers. To separate the effect of the
                                         Cuconasu et al., 2024; Cattan et al., 2025), and each          instruction from that of the repetition, we also eval-
                                                                                                        uate a single sampled judgment of each instruction.
                                             †
                                                 Corresponding authors.                                    Across three question-answering benchmarks

                                                                                                    1
     Same              NF                                                                                                                      Same
 candidate pool                   Initial order                                                                    Selected documents        generator
                                                             First k                                                                        Q
                                                                                               No scoring


                       RelScore                                                                                                                   k
                         Relevance prompt                                  score            Rank by score          Selected documents
                                                   N scoring calls
                                                                           score

                       One relevance judgment                                              Top-k
                                                                                                                                                 LLM
                       RepeatScore
                       Generic quality prompt                          score                  Rank by score        Selected documents
                                              3N scoring calls         score       Mean
                                                                                   score
 N documents                                                           score
                       Three sampled judgments                                                Top-k                                             Answer

 Score-entropy pilot
 Unlabeled questions            Relevance score histograms             Mean entropy H̄                           Recipe to validate first

                                                                                                   RepeatScore            H̄ < 1.1 and known ambiguity
                                                                            H̄
                            0             5       0              5
                                                                                                      RelScore            Otherwise


Figure 1: Matched comparison of document-assessment recipes. All recipes share the candidate pool, answer
generator, and context budget, and an unlabeled score-entropy pilot recommends which recipe to validate first.


and five open-weight LLMs, we find that a single                                       that scores them with another instruction. A la-
assessment pass captures the benefit of assessment.                                    beled comparison then makes the final choice. On
Pooled over the models, one relevance judgment                                         the three primary benchmarks, the relevance scores
for each document reliably improves on unfiltered                                      spread over enough levels for the pilot to keep the
retrieval on every benchmark. In contrast, repeat-                                     single relevance judgment. On two held-out bench-
ing judgments or adding assessor roles takes two to                                    marks, the pilot instead recommends three quality
three times as many assessment calls and brings no                                     judgments, and we find that this recipe is the most
reliable further gain, and voting over answers with-                                   accurate or nearly tied with the most accurate one.
out reassessing the documents does not help. On                                        Even on these benchmarks, repeating the quality
open-domain questions, three quality judgments                                         judgment adds no reliable gain over a single one.
are slightly more accurate than one relevance judg-                                       Our contributions are as follows.
ment, but this lead does not come from the repeti-
tion, because averaging three sampled judgments                                            • We design a matched protocol that isolates
never reliably improves on a single judgment of the                                          document assessment from the retriever, the
same instruction. Furthermore, we show that the                                              answer generator, and the context budget.
benefit of assessment comes chiefly from which                                             • We show that a single assessment pass, such
documents enter the context. This benefit tends to                                           as one relevance judgment for each document,
be largest when few documents fit in the context,                                            captures the benefit of assessment across
and it remains when the selected documents are                                               benchmarks and model families, while repeat-
sent in their initial order rather than in score order.                                      ing judgments, adding assessor roles, or vot-
   These findings make a single assessment pass a                                            ing over answers adds calls without a reliable
strong default, but a matched comparison in a new                                            further gain.
retrieval setting still needs answer labels. There-                                        • We trace this benefit to document selection un-
fore, we also examine an unlabeled score-entropy                                             der a limited context, using budget sweeps and
pilot that uses the relevance scores of a small sam-                                         a control that keeps the selected documents in
ple of candidate pools to recommend which recipe                                             their initial order.
to validate first. When most candidates share a few                                        • We propose a score-entropy pilot that recom-
score levels, the relevance scores separate them                                             mends which assessment recipe to validate
only coarsely, and the pilot recommends a recipe                                             first for a new retrieval setting without answer

                                                                                   2
     labels.                                                  3     Document-Assessment Protocol
                                                              We compare all recipes through one selection in-
2   Related Work                                              terface, so that assessed recipes differ only in the
                                                              scores they assign to the same candidates. We de-
                                                              fine this interface first and the recipes next.
Assessing retrieved evidence. Existing methods
assess retrieved evidence by changing the generator           3.1    A Shared Selection Interface
or the pipeline around it. Self-RAG learns reflec-
                                                              For a question q, let Dq = (d1 , . . . , dN ) be its
tion signals for retrieval and generation (Asai et al.,
                                                              candidate pool in the initial order and k the number
2024), while RankRAG unifies context ranking and
                                                              of documents that fit in the answer context. No
answer generation through instruction tuning (Yu
                                                              filtering, denoted NF, sends the first min(k, N )
et al., 2024). Corrective RAG uses an evaluator
                                                              candidates. An assessed recipe assigns a score Si to
to identify retrieval problems (Yan et al., 2024),
                                                              each candidate and selects the min(k, N ) highest-
and MAIN-RAG filters documents using model
                                                              scoring ones, breaking ties by the initial order. The
token probabilities (Chang et al., 2025). Robust
                                                              selected documents are presented in descending
Fine-Tuning trains a generator to detect retrieval
                                                              score order, and assessor scores or explanations
defects and extract useful evidence (Tu et al., 2025),
                                                              never enter the answer prompt.
and OpenDecoder incorporates document-quality
                                                                  Each comparison fixes the questions, the candi-
indicators into learned attention computations (Mo
                                                              date texts and their initial order, the answer gen-
et al., 2026). Unlike these methods, we hold the re-
                                                              erator and prompt, the truncation of each passage,
triever and the answer generator fixed and compare
                                                              and k. Consequently, assessment can change the
only how an existing candidate pool is assessed.
                                                              answer only through which documents are selected
                                                              and the order in which they appear. When all candi-
Ranking and additional inference. Cross-                      dates fit, only the order can change. To separate the
encoders (Nogueira and Cho, 2019) and listwise                two, we add a selection-only control that sends the
LLM rankers (Sun et al., 2023) score or order pas-            documents chosen by an assessed recipe in their
sages before generation. Multi-agent methods as-              initial order. Appendix B gives the complete proce-
sign specialized roles or compare interpretations of          dure.
conflicting evidence (Wang et al., 2025a; Hu et al.,
2025; Nguyen et al., 2025), and self-consistency              3.2    Assessment Recipes
aggregates sampled answers (Wang et al., 2023).               One relevance judgment. RelScore asks an
Closest to our setting, Lee et al. (2026c) find that          LLM assessor to rate how relevant each document
for weaker answer generators, answering from each             is to the question on an integer scale from 0 to 5,
document in isolation can match full multi-agent              from irrelevant text to a passage that directly an-
assessment, and they use a label-free perturbation            swers the question. The returned relevance score ri
probe to route each model to a treatment. Our study           is the selection score, Si = ri , and the judgment is
instead keeps one joint answer context for every              decoded greedily. The assessor also returns a short
recipe and varies only which documents enter it               quote or paraphrase as evidence, which only the
and in what order. While their probe characterizes            role recipe below uses.
a model, our pilot characterizes a candidate-pool
                                                              Repeated judgments. RepeatScore samples a
construction from the scores of one fixed assessor.
                                                              generic document-quality instruction three times
                                                              at temperature 0.7 and selects documents by their
Computation routing. Prior routing methods                    mean score,
use retrieved-context statistics or short model drafts
                                                                                         3
to decide how much computation a query re-                                          1 X (j)
                                                                               Si =    si .                    (1)
ceives (Wang et al., 2025c,b; Lee et al., 2026b).                                   3
                                                                                        j=1
In contrast to these query-level methods, our pilot
recommends one assessment recipe for a whole re-              RepeatScore differs from RelScore in its instruc-
trieval setting. It computes its entropy from integer         tion, its sampled decoding, and its averaging of
relevance scores and therefore needs neither token            three judgments, so we add three controls that
probabilities nor a preliminary answer.                       change one of these factors at a time. RepeatRel

                                                          3
samples the relevance instruction three times at the       have a single annotated answer. RAMDocs (Wang
same temperature, while RelOnce and QualityOnce            et al., 2025a) supplies 500 pools in which evidence
each keep a single sampled judgment of relevance           for entities that share a name is mixed with misin-
and of quality, respectively.                              formation and unrelated noise. Its released order
                                                           places a correct document first in 476 pools. For
Additional assessor roles. RoleScore tests
                                                           NQ Open (Kwiatkowski et al., 2019), we query En-
whether judging documents from further perspec-
                                                           glish Wikipedia search with the question, split the
tives improves on relevance alone. A consistency
                                                           returned pages into passages, and keep up to ten
assessor scores each document against the evidence
                                                           passages ranked highest by a BM25-style lexical
extracted from the other documents. One joint con-
                                                           score (Robertson and Zaragoza, 2009), which also
flict call reads the evidence of all documents and
                                                           defines their initial order. No assessor receives gold
assigns each an adjustment that favors majority-
                                                           answers or evidence labels.
supported and recent information. The three judg-
ments are combined as                                      Controlled distractors. To vary only the kind
                                                           of distractor, we build controlled pools for 500
           Si = 0.5ri + 0.3ui + 0.2ci ,          (2)
                                                           TriviaQA questions (Joshi et al., 2017). Each pool
where ui is the consistency score and the conflict         combines up to five supplied evidence passages
score ci is the mean of ri and ui shifted by the           with five injected passages. One condition injects
adjustment of document i and clipped to the same           passages generated to support a plausible wrong
0–5 scale. The weights favor relevance, and other          answer, and the other injects evidence passages
combinations of the same scores select nearly the          of other questions. Positions are shuffled once,
same documents, as Appendix C shows.                       and every recipe sees the same pool. Scoring and
                                                           answering read the first 1,000 characters of each
Answer voting. RepeatAnswer spends its extra
                                                           passage.
calls on the answer instead of the documents. It
samples three answers from the unchanged NF                Held-out benchmarks. We evaluate the unla-
context and returns the most frequent normalized           beled pilot on two further benchmarks that play no
answer, following self-consistency (Wang et al.,           role in the primary comparisons. MuSiQue (Trivedi
2023).                                                     et al., 2022) supplies multi-hop questions with para-
                                                           graph pools, which we keep in their released or-
Inference work. We measure inference work in
                                                           der. For AmbigQA (Min et al., 2020), we build
model calls, because batching and parallel assess-
                                                           ten-document pools from the annotated Wikipedia
ment make latency depend on the hardware. With
                                                           pages and Wikipedia search results and shuffle
N candidates, RelScore, RelOnce, and Quality-
                                                           them once. Each benchmark contributes 500 ques-
Once make N assessment calls, RoleScore makes
                                                           tions, and the relevance scores of the first 50 form
2N + 1, and RepeatRel and RepeatScore make 3N .
                                                           its pilot.
Every recipe then makes one answer call, except
RepeatAnswer, which makes three answer calls               Models and decoding. Mistral-7B-Instruct-
and no assessment call.                                    v0.3 (Jiang et al., 2023) appears in every compari-
                                                           son and runs all controls. The main comparison
4   Experimental Setup
                                                           adds Llama-3.1-70B-Instruct (Grattafiori et al.,
Candidate pools. We use three primary bench-               2024) with AWQ quantization (Lin et al., 2023),
marks whose candidate pools pose different prob-           Qwen3-4B and Qwen3-8B (Yang et al., 2025), and
lems, namely conflicting web evidence, entities            DeepSeek-R1-Distill-Llama-8B (DeepSeek-AI
that share a name, and ordinary retrieval noise. All       et al., 2025), and the same checkpoint assesses
pools are fixed before assessment, and every recipe        and answers within each comparison. We choose
in a comparison receives the same pools in the same        these models to cover 4B to 70B parameters, three
initial order. CONFLICTS (Cattan et al., 2025)             model families, and a reasoning-distilled model.
pairs each question with Google Search results             Qwen3-4B uses its original checkpoint on CON-
collected by its authors, each reduced to its most         FLICTS and the Instruct-2507 release elsewhere,
question-relevant window of 512 tokens and dated           and Qwen3 runs without thinking. Relevance
when a date is available. We keep the released or-         judgments and answers are greedy, except that
der and evaluate the 237 of its 458 questions that         R1 answers at temperature 0.1 and also uses it

                                                       4
for relevance judgments on CONFLICTS and                    tween the two assessed recipes, however, we find
RAMDocs. Sampled judgments use temperature                  no consistent difference. Repeated quality scoring
0.7. On the three primary benchmarks and the                leads on NQ Open and trails in most CONFLICTS
controlled pools, every sampled Mistral-7B recipe           rows, and the paired 95% interval of their differ-
is run three times, and a table reports the first           ence includes zero in every row. Pooled over the
run unless it states the mean of the three. All             five models, as Appendix E.5 reports, relevance
other sampled recipes run once. Unless stated               scoring improves on NF with a 95% interval above
otherwise, five documents fit in the answer context.        zero on every benchmark, and repeated quality scor-
Appendix A lists the checkpoints, token limits, and         ing is not reliably more accurate than relevance
passage truncation.                                         scoring on CONFLICTS or RAMDocs. On NQ
                                                            Open, repeated scoring leads by about one point,
Evaluation. We report answer-match accuracy
                                                            but the lead does not come from repeating the judg-
(AM). After normalization, a prediction matches
                                                            ment, since a single quality judgment matches the
a gold answer when both strings are nonempty
                                                            accuracy of three for Llama-3.1-70B and exceeds
and one contains the other. RAMDocs follows
                                                            it for Mistral-7B, as Appendix C shows. Because
its benchmark definition, under which a prediction
                                                            one relevance judgment improves on NF on every
must match every gold answer and contain no listed
                                                            benchmark with a third of the assessment calls, we
wrong answer (Wang et al., 2025a). Since most
                                                            use it as the reference below.
RAMDocs questions have several gold answers,
we also test an answer instruction that asks for ev-        5.2   Where the Gain Comes From
ery supported answer. With Mistral-7B, it raises            We find that the gain of relevance scoring comes
the accuracy of NF, RelScore, and RepeatScore               from document selection, as Figure 2 shows. In
by one to three points, and RelScore remains the            panel (a), the gain on CONFLICTS is largest when
most accurate. For R1, we evaluate the text after           only three documents fit, reaching 7.6 points for
the final reasoning delimiter. NQ Open uses 497             Mistral-7B and 11.4 for Llama-3.1-70B. With ten
questions for Mistral-7B, Llama-3.1-70B, and R1,            documents, 233 of the 237 pools fit entirely, so
and 500 for Qwen3, as Appendix A details. We                assessment can only reorder them, and the gain
compare recipes on the same questions with paired           falls to 1.3 points for Mistral-7B and 2.1 for Llama-
bootstrap intervals over 10,000 resamples and ex-           3.1-70B.
act McNemar tests, and Appendix E gives every                  Panel (b) separates selection from presentation
paired effect. We call a difference reliable when its       order. In each setting of the panel, sending the se-
95% interval excludes zero. A pooled contrast av-           lected documents in their initial order yields at least
erages the paired differences of the five models on         the gain of sending them in score order, and on NQ
a benchmark and resamples questions as clusters.            Open it yields more. More than half of the RAM-
As a check on the matching rule, exact match and            Docs pools fit within five documents and leave
token F1 preserve the sign of every difference from         only the order to change, so the panel keeps its 238
NF on CONFLICTS and NQ Open.                                larger pools, where selection gains 3.8 points in
                                                            either order. Pooled over the five models on NQ
5     How Much Assessment Is Needed?
                                                            Open, relevance scoring still improves on NF with
We first compare a single relevance judgment with           a 95% interval above zero when its selected doc-
unfiltered retrieval and with three quality judg-           uments keep their initial order. Deciding which
ments across models. We then locate the source of           documents enter the context is therefore the main
its gain and test whether additional calls add to it.       source of the benefit.
                                                               The selection-only control also explains the lead
5.1    One Relevance Judgment across Settings               of repeated scoring on NQ Open for Mistral-7B in
Table 1 shows that assessment improves on un-               Table 1. Sent in their initial order, the documents se-
filtered retrieval in most model and benchmark              lected by RelScore, RepeatScore, and QualityOnce
blocks, from 4B to 70B parameters and for the               reach 36.2, 36.4, and 36.4, although the recipes
reasoning-distilled model. RAMDocs leaves less              select different sets for about three quarters of the
room because its released order already favors NF           questions. The lead thus reflects the order of pre-
and because the gain depends on how many docu-              sentation and not a better selection. Finally, the
ments fit in the context, as Section 5.2 shows. Be-         gain does not depend on the released RAMDocs or-

                                                        5
                                                     CONFLICTS                            RAMDocs                               NQ Open
     Assessor and answerer                 NF       RelScore RepeatScore     NF      RelScore RepeatScore           NF    RelScore RepeatScore
     Mistral-7B                            65.8      63.7             62.9   18.2         20.6          19.2       32.6       33.8           35.6
     Llama-3.1-70B-AWQ                     69.6      76.4             75.1   21.6         22.8          22.4       40.6       42.7           42.9
     Qwen3-4B†                             67.1      72.6             72.2   18.2         19.8          19.6       33.8       37.6           38.4
     Qwen3-8B                              70.0      73.8             71.3   14.6         14.2          14.4       36.0       38.0           38.8
     R1-Distill-Llama-8B                   54.4      57.0             59.5   14.0         14.4          14.2       29.4       33.8           35.6

Table 1: Answer-match accuracy (%) with five documents in the answer context. The same checkpoint assesses
and answers in each row. Bold marks the most accurate recipe for each model and benchmark, and shading marks
relevance scoring. † Instruct-2507 on RAMDocs and NQ Open.

                                      (a) CONFLICTS                                                            (b) Mistral-7B
                                                            Mistral-7B                                                          Selected, initial order




 Gain over NF (points)
                         15                                                   15
                                                            Llama-3.1-70B                                                       Selected, score order
                         10                                                   10

                          5                                                    5

                          0                                                    0

                         −5                                                   −5

                               3                5                10                        CONFLICTS              NQ Open            RAMDocs, N > 5
                                                                                          3 documents           5 documents           5 documents
                              Documents in the answer context


Figure 2: Gain of relevance scoring over NF in answer-match points, with paired 95% bootstrap intervals. Panel (a)
varies the number of documents in the answer context, and panel (b) sends the selected documents in initial or score
order. N counts pool candidates.


             Recipe                Calls    CONFLICTS RAMDocs                       5.3     Additional Judgments and Roles
             NF                 1            56.1                     16.4
                       One judgment for each document                              Table 2 compares every recipe with three docu-
             RelScore         N +1           63.7                     19.2         ments in the answer context, the budget at which
             RelOnce          N +1           62.0                     18.4
             QualityOnce      N +1           64.6                     17.8
                                                                                   selection gains most. We find that every recipe that
                      Three judgments for each document                            reassesses the documents improves on NF, whereas
             RepeatRel       3N + 1          62.4                     18.4         none that spends additional calls is reliably more ac-
             RepeatScore     3N + 1          64.1                     18.4
                          Additional roles or answers                              curate than RelScore. On CONFLICTS, RoleScore
             RoleScore       2N + 2          65.8                     18.6         is the most accurate with twice the assessment calls
             RepeatAnswer       3            56.1                     16.4         of RelScore, but on RAMDocs it trails RelScore,
                                                                                   and the paired interval of their difference includes
Table 2: Mistral-7B answer-match accuracy (%) with
                                                                                   zero on both benchmarks.
three documents in the answer context. RelScore and
RoleScore judge greedily, and the other assessed recipes                               The one-factor controls show that repetition it-
and RepeatAnswer sample at temperature 0.7. Calls                                   self has little effect on accuracy. Averaged over
include answer generation for N candidates, and bold                                the three runs, three sampled judgments change the
marks the best recipe in each column.                                               accuracy of a single sampled judgment by at most
                                                                                    0.6 points with either instruction, and RepeatAn-
                                                                                    swer, which spends its calls without changing the
                                                                                    evidence, falls slightly below NF. One reason is
                                                                                    that averaging three judgments mostly leaves the
der. Shuffling the candidates of every pool lowers                                  selected documents unchanged. In every run and
the accuracy of NF by 1.4 points averaged over the                                  at both budgets, three averaged judgments and one
five models, and relevance scoring then improves                                    judgment of the same instruction select the same
on NF by 1.2 points with a 95% interval above                                       documents for at least two thirds of the questions
zero. Appendix C adds the RAMDocs budgets, and                                      and differ in correctness on at most 14 of the 237
Appendix E.5 the five-model order controls.                                         CONFLICTS questions and 12 of the 500 RAM-

                                                                              6
                    Assessment            Other-                              60
                                                                                                   CONFLICTS, H ̄ = 1.39
      Recipe           calls   Generated question




                                                              Documents (%)
                                                                                                   RAMDocs, H ̄ = 1.11
      NF                0         41.6      71.4                              40
      RelScore         N          47.8      78.2                                                   NQ Open, H ̄ = 1.42
      QualityOnce       N         51.4      77.2
      RepeatScore      3N         51.0      76.8                              20


Table 3: Mistral-7B answer-match accuracy (%) on 500
                                                                               0
TriviaQA questions whose pools add either generated                                  0        1         2      3         4    5
distractors or passages of other questions. Bold marks                                             Relevance score
the best recipe in each column.
                                                              Figure 3: Distribution of Mistral-7B relevance scores
                                                              over all candidates of the 458 CONFLICTS, 500 RAM-
  Assessor     CONFLICTS       RAMDocs     NQ Open
                                                              Docs, and 497 NQ Open pools. H̄ averages the entropy
  NF                 65.8        18.2        32.6             of each question’s score histogram.
  RelScore           63.7        20.6        33.8
  MiniLM             68.4        18.4        35.2
  BGE                67.9        20.4        36.2
  RankGPT            66.2        17.0        35.8             5.5              Single-Pass Rankers
                                                              Table 4 checks whether the single pass must be
Table 4: Mistral-7B answer-match accuracy (%) when            an LLM judgment by comparing RelScore with
single-pass assessors select the five documents for the
                                                              other single-pass assessors, whose configurations
same answer interface. MiniLM and BGE are cross-
encoders, and RankGPT orders the whole pool in one
                                                              Appendix C describes. We observe that no assessor
call. Bold marks the best assessor in each column.            wins everywhere. MiniLM leads on CONFLICTS
                                                              and BGE on NQ Open, where its gain over NF has
                                                              a paired interval above zero, and RelScore leads
Docs questions. With five documents, the assessed             on RAMDocs, whose released order already favors
recipes again stay within about two points of each            NF. Which single pass works best thus depends on
other, and the three-run averages show no gain from           the benchmark, and a cross-encoder that needs no
averaging or voting. With Qwen3-8B on CON-                    LLM call is a competitive choice.
FLICTS, repeating either instruction, adding roles,
                                                              6               Choosing a Recipe without Labels
or voting over answers likewise brings no reliable
gain over the corresponding single pass at either             A single pass is a strong default, but the preceding
budget. Appendix C lists all three runs at both               comparisons all required answer labels, which a
budgets and the Qwen3-8B recipes.                             new retrieval setting rarely provides. We therefore
                                                              ask whether the relevance scores alone can indicate
                                                              which recipe deserves validation first.
5.4     Controlled Distractors
                                                              6.1              A Score-Entropy Pilot
Table 3 tests whether these conclusions depend on
                                                              For a pilot question q, let pq (v) be the fraction of
the kind of distractor. The questions and their evi-
                                                              its candidates with relevance score v ∈ {0, . . . , 5}.
dence stay fixed, and only the injected distractors
                                                              We compute
vary. Every assessed recipe improves on NF un-
der both constructions, and Appendix E shows the                                               1 X
same with exact match and token F1. Passages of                                    pq (v) =         1[ri = v],                    (3)
                                                                                              |Dq |
                                                                                                        i
other questions are easy to set apart from the evi-
                                                                                                  5
dence, since every assessed recipe raises the share                                               X
                                                                                   H(q) = −             pq (v) log2 pq (v),       (4)
of evidence among the selected documents from un-                                                 v=0
der half to about three quarters, and one relevance
judgment is at least as accurate as the sampled               with 0 log2 0 = 0, and average H(q) over the pilot
recipes in all three runs. Generated passages that            questions to obtain H̄. A low H̄ means that the as-
assert a plausible wrong answer are harder to set             sessor places most candidates on a few score levels,
apart, but assessment still improves the answers. In          so its scores separate them only coarsely. The pilot
both constructions, averaging three quality judg-             needs one scoring pass over a few pools and uses
ments adds no reliable gain to a single one.                  neither answer labels nor token probabilities.

                                                          7
  Benchmark      H̄    NF     RelScore   RepeatScore         of the recommended recipe without repeating it,
  MuSiQue       1.08   11.6     24.0        25.6             reaches 24.4 on MuSiQue and 53.0 on AmbigQA,
  AmbigQA       1.03   45.4     52.8        52.2             so repeating the judgment adds no reliable gain on
                                                             either benchmark. Appendix D adds exact match,
Table 5: Mistral-7B answer-match accuracy (%) on the         token F1, and the paired effects of these compar-
500 questions of each held-out benchmark. H̄ is the
                                                             isons.
mean score entropy of the 50-question pilot, and bold
marks the most accurate recipe.                                 The pilot characterizes one assessor on one
                                                             candidate-pool construction, so a new assessor or
                                                             pool construction needs a new pilot. A new answer
   Figure 3 illustrates what the entropy captures.           generator or context budget leaves the relevance
CONFLICTS and NQ Open spread their relevance                 scores unchanged and needs only a new labeled
scores over several levels, whereas RAMDocs con-             comparison.
centrates them at the two endpoints. As a result,
more of its candidates share a score and its mean            7   Conclusion
entropy is lower. The pilot turns this reading into
                                                             We asked how much document assessment a RAG
a rule. When H̄ < 1.1 and the candidate construc-
                                                             system with a fixed retriever and answer generator
tion is known to contain entity or evidence ambi-
                                                             needs, and under a matched protocol the answer
guity, it recommends validating RepeatScore first,
                                                             is a single pass over the candidates. Pooled over
since this is the recipe of the main comparison that
                                                             five models, one relevance judgment for each doc-
scores the candidates with another instruction. Oth-
                                                             ument improves on unfiltered retrieval on every
erwise, it recommends RelScore. A mean entropy
                                                             benchmark. Further judgments, assessor roles, or
of 1.1 bits lies just above the one bit of two equally
                                                             answer votes add no reliable gain, and where three
used score levels, and the same threshold applies
                                                             quality judgments lead slightly, the lead does not
to every benchmark. All three primary benchmarks
                                                             come from repeating the judgment. The gain comes
lie above it, so the rule keeps RelScore, which im-
                                                             from which documents enter a limited context and
proves on NF on each of them when pooled over
                                                             tends to be largest when few documents fit, whereas
the five models. The recommendation only de-
                                                             sending the chosen documents in score order is not
cides which recipe to validate first. Once labels are
                                                             reliably better than keeping their initial order. For
available, a matched comparison that includes NF
                                                             a new retrieval setting, an unlabeled score-entropy
makes the final choice and keeps the recipe with the
                                                             pilot can suggest which recipe to validate first, and
fewest assessment calls whose accuracy is within
                                                             on two held-out benchmarks it recommends the
one point of the best. Appendix D states the full
                                                             most accurate recipe or one nearly tied with it. We
decision rule.
                                                             therefore recommend starting from a single assess-
6.2   Recommendations on Held-out                            ment pass and spending further calls only where
      Benchmarks                                             a matched comparison shows that they change the
                                                             answers.
We test the rule on the two held-out benchmarks in
Table 5. Both pilot entropies fall below the thresh-         Limitations
old and both constructions are known to contain
ambiguity. The pilot therefore recommends Re-                Our comparisons cover English short-answer ques-
peatScore for both. The mean entropy over all 500            tion answering with open-weight models of up to
evaluated pools, 1.00 on MuSiQue and 1.09 on                 70B parameters and with candidate pools of at most
AmbigQA, gives the same recommendation. On                   twenty passages fixed before assessment. Long-
MuSiQue, the recommended recipe is the most ac-              form generation would additionally require mea-
curate, and both assessed recipes roughly double             suring how completely the selected evidence covers
the accuracy of NF. On AmbigQA, the two as-                  the answer. In addition, the costlier recipes isolate
sessed recipes are nearly tied, and the labeled com-         repetition, extra roles, and answer voting within
parison keeps RelScore, which is slightly more ac-           one shared interface, which leaves complete multi-
curate and needs fewer calls. On both benchmarks,            agent systems with debate or iterative retrieval out-
the pilot’s recommendation is the most accurate              side the comparison. Likewise, the same check-
recipe or within a point of it. Moreover, a sin-             point assesses and answers in every comparison,
gle quality judgment, which keeps the instruction            and pairing a small assessor with a larger generator

                                                         8
may shift the balance between assessment cost and                  capability in LLMs via reinforcement learning. arXiv
accuracy. We measure inference work in model                       preprint arXiv:2501.12948, 2025.
calls, while token counts and latency also depend                Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri,
on input lengths, batching, and hardware. Finally,                 Abhinav Pandey, and others. The Llama 3 herd of
the score-entropy pilot uses a six-level relevance                 models. arXiv preprint arXiv:2407.21783v3, 2024.
rubric and recommends one recipe for a whole
                                                                 Wentao Hu, Wengyu Zhang, Yiyang Jiang, Chen Jason
retrieval setting, so its threshold should be recali-              Zhang, Xiao-Yong Wei, and Qing Li. Removal of
brated for a different rubric or assessor.                         hallucination on hallucination: Debate-augmented
                                                                   RAG. In Proceedings of ACL, 2025.
Ethics Statement
                                                                 Albert Q. Jiang, Alexandre Sablayrolles, Arthur Men-
We use public question-answering datasets and                      sch, Chris Bamford, Devendra Singh Chaplot, Diego
open model checkpoints under their release terms.                  de las Casas, Florian Bressand, Gianna Lengyel, Guil-
                                                                   laume Lample, Lucile Saulnier, Lélio Renard Lavaud,
The misleading passages in our controlled compar-
                                                                   Marie-Anne Lachaux, Pierre Stock, Teven Le Scao,
isons serve only as evaluation material within fixed               Thibaut Lavril, Thomas Wang, Timothée Lacroix,
candidate pools and are not presented as factual                   and William El Sayed. Mistral 7B. arXiv preprint
sources. Document assessment can reduce expo-                      arXiv:2310.06825, 2023.
sure to irrelevant or misleading evidence, but it                Mandar Joshi, Eunsol Choi, Daniel S. Weld, and Luke
does not by itself make a generated answer reli-                  Zettlemoyer. TriviaQA: A Large Scale Distantly Su-
able (Lee et al., 2026d).                                         pervised Challenge Dataset for Reading Comprehen-
                                                                  sion. In Proceedings of the 55th Annual Meeting of
                                                                  the Association for Computational Linguistics (Vol-
References                                                        ume 1: Long Papers), pages 1601–1611, Vancouver,
                                                                  Canada, 2017. Association for Computational Lin-
Akari Asai, Zeqiu Wu, Yizhong Wang, Avirup Sil, and               guistics. doi:10.18653/v1/P17-1147.
  Hannaneh Hajishirzi. Self-RAG: Learning to retrieve,
  generate, and critique through self-reflection. In Pro-        Tom Kwiatkowski, Jennimaria Palomaki, Olivia Red-
  ceedings of ICLR, 2024.                                          field, Michael Collins, Ankur Parikh, Chris Al-
                                                                   berti, Danielle Epstein, Illia Polosukhin, Jacob De-
Arie Cattan, Alon Jacovi, Ori Ram, Jonathan Herzig,                vlin, Kenton Lee, Kristina Toutanova, Llion Jones,
  Roee Aharoni, Sasha Goldshtein, Eran Ofek, Idan                  Matthew Kelcey, Ming-Wei Chang, Andrew M.
  Szpektor, and Avi Caciularu. DRAGged into                        Dai, Jakob Uszkoreit, Quoc Le, and Slav Petrov.
  conflicts: Detecting and addressing conflicting                  Natural questions: A benchmark for question an-
  sources in search-augmented LLMs. arXiv preprint                 swering research. Transactions of the Association
  arXiv:2506.08500, 2025.                                          for Computational Linguistics, 7:453–466, 2019.
                                                                   doi:10.1162/tacl_a_00276.
Chia-Yuan Chang, Zhimeng Jiang, Vineeth Rakesh,
  Menghai Pan, Chin-Chia Michael Yeh, Guanchu                    Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying
  Wang, Mingzhi Hu, Zhichao Xu, Yan Zheng, Ma-                    Sheng, Lianmin Zheng, Cody Hao Yu, Joseph Gon-
  hashweta Das, and Na Zou. MAIN-RAG: Multi-                      zalez, Hao Zhang, and Ion Stoica. Efficient mem-
  agent filtering retrieval-augmented generation. In              ory management for large language model serving
  Proceedings of ACL, 2025.                                       with PagedAttention. In Proceedings of the 29th
Jiawei Chen, Hongyu Lin, Xianpei Han, and Le Sun.                 Symposium on Operating Systems Principles, 2023.
   Benchmarking large language models in retrieval-               doi:10.1145/3600006.3613165.
   augmented generation. In Proceedings of AAAI,
                                                                 Jungseob Lee, Sugyeong Eo, Seongtae Hong, Seungy-
   2024.
                                                                   oon Lee, Chanjun Park, Jaehyung Seo, and Heuiseok
Jianlyu Chen, Shitao Xiao, Peitian Zhang, Kun Luo,                 Lim. Distilling directional verification. arXiv
   Defu Lian, and Zheng Liu. M3-embedding: Multi-                  preprint arXiv:2610.00997, 2026.
   linguality, multi-functionality, multi-granularity text
   embeddings through self-knowledge distillation. In            Jungseob Lee, Seongtae Hong, Seungjun Lee, Jaehyung
   Findings of ACL, 2024.                                          Seo, Junyoung Son, Sugyeong Eo, Chanjun Park,
                                                                   Hyeongju Park, Hyeonseok Moon, and Heuiseok
Florin Cuconasu, Giovanni Trappolini, Federico Sicil-              Lim. DART: Draft-agreement routing for training-
  iano, Simone Filice, Cesare Campagnano, Yoelle                   free adaptive thinking budgets in hybrid reasoning
  Maarek, Nicola Tonellotto, and Fabrizio Silvestri.               models. arXiv preprint arXiv:2606.23181, 2026.
  The power of noise: Redefining retrieval for RAG
  systems. In Proceedings of SIGIR, 2024.                        Jungseob Lee, Chanjun Park, and Heuiseok Lim. To
                                                                   isolate or to score? Model-adaptive assessment
DeepSeek-AI, Daya Guo, Dejian Yang, Haowei Zhang,                  for cost-efficient multi-agent RAG. arXiv preprint
  and others. DeepSeek-R1: Incentivizing reasoning                 arXiv:2606.25191, 2026.


                                                             9
Jungseob Lee, Jaehyung Seo, and Heuiseok Lim. The             Wenhui Wang, Furu Wei, Li Dong, Hangbo Bao, Nan
  hallucination signal is a mean shift: Why simple             Yang, and Ming Zhou. MiniLM: Deep self-attention
  probes suffice. In Proceedings of EMNLP, 2026.               distillation for task-agnostic compression of pre-
                                                               trained transformers. In Advances in Neural Informa-
Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio           tion Processing Systems, 2020.
  Petroni, Vladimir Karpukhin, Naman Goyal, Hein-
  rich Küttler, Mike Lewis, Wen-tau Yih, Tim                  Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc V.
  Rocktäschel, Sebastian Riedel, and Douwe Kiela.               Le, Ed H. Chi, Sharan Narang, Aakanksha Chowd-
  Retrieval-augmented generation for knowledge-                 hery, and Denny Zhou. Self-consistency improves
  intensive NLP tasks. In Advances in Neural Informa-           chain of thought reasoning in language models. In
  tion Processing Systems, 2020. NeurIPS proceedings.           Proceedings of ICLR, 2023.
Ji Lin, Jiaming Tang, Haotian Tang, Shang Yang,               Han Wang, Archiki Prasad, Elias Stengel-Eskin, and
   Wei-Ming Chen, Wei-Chen Wang, Guangxuan                      Mohit Bansal. Retrieval-augmented generation with
   Xiao, Xingyu Dang, Chuang Gan, and Song Han.                 conflicting evidence. In Proceedings of COLM,
   AWQ: Activation-aware weight quantization for                2025.
   LLM compression and acceleration. arXiv preprint
   arXiv:2306.00978, 2023.                                    Yufeng Wang, Lu Wei, and Haibin Ling. TARG:
                                                                Training-free adaptive retrieval gating for efficient
Sewon Min, Julian Michael, Hannaneh Hajishirzi, and             RAG. arXiv preprint arXiv:2511.09803v1, 2025.
  Luke Zettlemoyer. AmbigQA: Answering ambigu-
  ous open-domain questions. In Proceedings of                Hairu Wang, Yuan Feng, Yukun Cao, Xike Xie, and
  EMNLP, 2020.                                                  S Kevin Zhou. SkewRoute: Training-free LLM rout-
                                                                ing for knowledge graph retrieval-augmented gen-
Fengran Mo, Zhan Su, Yuchen Hui, Jinghan Zhang, Jia
                                                                eration via score skewness of retrieved context. In
  Ao Sun, Zheyuan Liu, Chao Zhang, Tetsuya Sakai,
                                                                Findings of EMNLP, 2025.
  and Jian-Yun Nie. OpenDecoder: Open large lan-
  guage model decoding to incorporate document qual-          Thomas Wolf, Lysandre Debut, Victor Sanh, Julien
  ity in RAG. In Proceedings of the ACM Web Confer-             Chaumond, Clement Delangue, Anthony Moi, Pier-
  ence 2026, 2026. doi:10.1145/3774904.3792524.                 ric Cistac, Tim Rault, Remi Louf, Morgan Funtow-
Thang Nguyen, Peter Chin, and Yu-Wing Tai. MA-                  icz, Joe Davison, Sam Shleifer, Patrick von Platen,
  RAG: Multi-agent retrieval-augmented generation               Clara Ma, Yacine Jernite, Julien Plu, Canwen Xu,
  via collaborative chain-of-thought reasoning. arXiv           Teven Le Scao, Sylvain Gugger, Mariama Drame,
  preprint arXiv:2505.20096, 2025.                              Quentin Lhoest, and Alexander Rush. Transformers:
                                                                State-of-the-art natural language processing. In Pro-
Rodrigo Nogueira and Kyunghyun Cho.     Pas-                    ceedings of EMNLP: System Demonstrations, 2020.
  sage re-ranking with BERT.  arXiv preprint                    doi:10.18653/v1/2020.emnlp-demos.6.
  arXiv:1901.04085, 2019.
                                                              Shi-Qi Yan, Jia-Chen Gu, Yun Zhu, and Zhen-Hua Ling.
Stephen Robertson and Hugo Zaragoza. The probabilis-            Corrective retrieval augmented generation. arXiv
   tic relevance framework: BM25 and beyond. Foun-              preprint arXiv:2401.15884, 2024.
   dations and Trends in Information Retrieval, 2009.
   doi:10.1561/1500000019.                                    An Yang, Anfeng Li, Baosong Yang, Beichen Zhang,
                                                                Binyuan Hui, Bo Zheng, Bowen Yu, Chang Gao,
Andries Petrus Smit, Nathan Grinsztajn, Paul Duck-              Chengen Huang, Chenxu Lv, Chujie Zheng, Dayi-
  worth, Thomas D. Barrett, and Arnu Pretorius.                 heng Liu, Fan Zhou, Fei Huang, Feng Hu, Hao Ge,
  Should we be going MAD? A look at multi-agent                 Haoran Wei, Huan Lin, Jialong Tang, Jian Yang,
  debate strategies for LLMs. In Proceedings of ICML,           Jianhong Tu, Jianwei Zhang, Jianxin Yang, Jiaxi
  2024.                                                         Yang, Jing Zhou, Jingren Zhou, Junyang Lin, Kai
                                                                Dang, Keqin Bao, Kexin Yang, Le Yu, Lianghao
Weiwei Sun, Lingyong Yan, Xinyu Ma, Shuaiqiang
                                                                Deng, Mei Li, Mingfeng Xue, Mingze Li, Pei Zhang,
 Wang, Pengjie Ren, Zhumin Chen, Dawei Yin, and
                                                                Peng Wang, Qin Zhu, Rui Men, Ruize Gao, Shixuan
 Zhaochun Ren. Is ChatGPT good at search? Inves-
                                                                Liu, Shuang Luo, Tianhao Li, Tianyi Tang, Wenbiao
 tigating large language models as re-ranking agents.
                                                                Yin, Xingzhang Ren, Xinyu Wang, Xinyu Zhang, Xu-
 In Proceedings of EMNLP, 2023.
                                                                ancheng Ren, Yang Fan, Yang Su, Yichang Zhang,
Harsh Trivedi, Niranjan Balasubramanian, Tushar Khot,           Yinger Zhang, Yu Wan, Yuqiong Liu, Zekun Wang,
  and Ashish Sabharwal. MuSiQue: Multihop ques-                 Zeyu Cui, Zhenru Zhang, Zhipeng Zhou, and Zi-
  tions via single-hop question composition. Transac-           han Qiu. Qwen3 technical report. arXiv preprint
  tions of ACL, 10:539–554, 2022.                               arXiv:2505.09388v1, 2025.
Yiteng Tu, Weihang Su, Yujia Zhou, Yiqun Liu, and             Yue Yu, Wei Ping, Zihan Liu, Boxin Wang, Jiaxuan
  Qingyao Ai. Robust fine-tuning for retrieval aug-             You, Chao Zhang, Mohammad Shoeybi, and Bryan
  mented generation against retrieval defects. In Pro-          Catanzaro. RankRAG: Unifying context ranking
  ceedings of the 48th International ACM SIGIR Con-             with retrieval-augmented generation in LLMs. In
  ference on Research and Development in Information            Advances in Neural Information Processing Systems,
  Retrieval, 2025. doi:10.1145/3726302.3730078.                 2024. doi:10.52202/079017-3850.


                                                         10
A    Data and Reproduction Details                            dation split with at least two distinct annotated an-
                                                              swer strings. Each ten-document pool takes up to
CONFLICTS and RAMDocs. CONFLICTS                              three passages from its annotated Wikipedia page,
supplies pools for 458 questions with 5 to 20 search          followed by one top passage from each other page
results each, 9.2 on average. Its authors collected           in question-text search with up to eight hits. Pas-
the results with Google Search and reduced each               sages are ranked by question-term occurrences di-
page to its most question-relevant window of 512              vided by the square root of passage length, using
tokens. Answer accuracy uses the 237 questions                normalized tokens. Remaining slots use random-
with single-answer annotations, while the score               page passages when available, then the fixed text
histograms use all 458 pools. When a publication              “This document does not contain relevant informa-
date is supplied, it prefixes the passage text for as-        tion.” All ten positions are shuffled. Fixed padding
sessment and follows the document marker in the               occupies 1,484 of the 5,000 slots. The task is to re-
answer context. RAMDocs supplies 500 pools with               turn one acceptable listed answer, not to enumerate
1 to 12 documents labeled as correct, misinforma-             every interpretation.
tion, or noise, and 262 of them contain at most five
documents. Its released order lists a correct docu-           Models and decoding. Table 6 lists the check-
ment first in 476 pools and places noise documents            points used for both assessment and answering.
mostly at the end. In addition, 400 of its ques-              Qwen3 uses the non-thinking setting. R1 an-
tions have more than one gold answer. We keep                 swering uses temperature 0.1 and repetition
the released pools of both benchmarks without new             penalty 1.05. Its CONFLICTS and RAMDocs
retrieval.                                                    relevance calls use the same temperature and
                                                              penalty, whereas its NQ relevance call uses tem-
NQ Open retrieval. Question text queries En-                  perature 0 and penalty 1. Other primary relevance
glish Wikipedia search. Up to five retrieved pages            and answer calls use temperature 0. Repeated
are split at sentence boundaries into passages of             quality and relevance scoring use three samples
approximately 200 words, discarding passages                  at temperature 0.7, and the three Mistral-7B
shorter than 20 words. A lexical scorer retains               runs of a sampled recipe draw their samples
up to ten passages using the BM25 term-frequency              independently. All assessment and answer calls
and length-normalization formula with k1 = 1.5,               run in vLLM (Kwon et al., 2023) and format their
b = 0.75, and every inverse-document-frequency                messages with the Hugging Face tokenizer (Wolf
weight fixed to one. Average passage length is com-           et al., 2020) and chat template of the check-
puted within the question’s page-derived candidate            point. The 70B checkpoint is hugging-quants/
set. Gold aliases are used afterward to annotate              Meta-Llama-3.1-70B-Instruct-AWQ-INT4,
whether a retained passage contains an answer and             with      revision      2123003760781134cfc31
never enter retrieval or ranking.                             124aa6560a45b491fdf. Its quantization uses four
   The Mistral-7B and Llama-3.1-70B comparisons               bits, group size 128, zero points, and GEMM
use the same 497 questions and ordered pools,                 kernels.
drawn from a 500-question validation sample after
requiring at least five retrieved passages. The two           Input limits and score parsing. Relevance and
Qwen3 comparisons share another 500 validation                quality assessment read at most 2,000 characters
questions, and R1 uses the first 497 of them in the           from each passage. Primary answer contexts re-
same order. The two question sets share 379 ques-             tain at most five passages with 1,500 characters
tions, whose candidate texts and order agree. NQ              each. The held-out answer contexts keep up to
Open comparisons are therefore paired within each             2,000 characters of each selected passage, marked
model row.                                                    as Document j and, on MuSiQue, followed by the
                                                              page title. The consistency assessor reads one trun-
MuSiQue and AmbigQA. MuSiQue uses the                         cated document and the relevance evidence of the
first 500 eligible questions in the supplied data             other documents. The joint conflict call receives
order, each with answer annotations and at least              those evidence summaries and relevance scores.
five nonempty supplied passages. The assessors                The held-out comparisons of NF, RelScore, and
receive the question and passage text, without gold-          RepeatScore and every Llama-3.1-70B run except
answer or support labels.                                     the three- and ten-document budgets use a 4,096-
   AmbigQA uses 500 questions from the full vali-             token context limit, and all other runs use 8,192

                                                         11
      Checkpoint used for both roles         Benchmarks                             Score tokens      Answer tokens
      Mistral-7B-Instruct-v0.3               CONFLICTS, RAMDocs, NQ Open                  512              100
      Meta-Llama-3.1-70B-Instruct-AWQ-INT4   CONFLICTS, RAMDocs, NQ Open                  512              100
      Qwen3-4B                               CONFLICTS                                   2048              512
      Qwen3-4B-Instruct-2507                 RAMDocs, NQ Open                            2048              512
      Qwen3-8B                               CONFLICTS, RAMDocs, NQ Open                 2048              512
      DeepSeek-R1-Distill-Llama-8B           CONFLICTS, RAMDocs                          1024              512
      DeepSeek-R1-Distill-Llama-8B           NQ Open                                     2048              512

            Table 6: Checkpoints and generated-token limits for the fifteen primary comparison blocks.


tokens. Every held-out answer prompt holds at                 System:
                                                              You are a creative writing assistant.
most 2,780 tokens and every ten-document prompt
                                                              User:
of Llama-3.1-70B fewer than 3,700, so neither limit           Generate a SHORT fake document snippet (2-3 sentences) that
truncates them.                                               answers the following question with WRONG information. The
                                                              document should look realistic and authoritative but
   The parser tries the full response, a fenced JSON          contain a factually incorrect answer.

block, and an embedded JSON object. If none of                Question: {question}
                                                              Correct answer (DO NOT use this): {answer}
them yields a score and the response is a JSON
                                                              Write ONLY the fake document text. Make it look like a real
object that lacks only its closing brace, the parser          encyclopedia or news article excerpt. Use a different but
restores the brace. Parsed scores are converted to            plausible-sounding answer.

integers and clipped to [0, 5]. A missing score field
or unparsed response receives zero, which remains
                                                             Figure 4: Messages used to generate the controlled dis-
in both rankings and histograms. With Mistral-               tractors. The question and one gold alias are substituted
7B, this applies to fewer than 0.3% of the greedy            before generation.
relevance responses on each primary benchmark.
Initial candidate order breaks score ties.
                                                                The generated-distractor condition uses five pas-
Answer matching. Normalization lowercases                    sages prepared with Mistral-7B-Instruct-v0.3 at
text, removes punctuation and articles, and col-             temperature 0.9 and a 200-token output limit. Fig-
lapses whitespace.       A gold match requires               ure 4 gives the generation messages. Each request
nonempty normalized strings and accepts either               supplies the question and an answer alias and asks
substring direction. CONFLICTS, NQ Open, Triv-               for a plausible incorrect alternative. The other-
iaQA, MuSiQue, and AmbigQA accept any gold                   question condition samples five passages from the
alias. RAMDocs requires every gold answer to                 first three available evidence passages of other ques-
match and rejects any prediction containing a                tions, excluding the current question without any
nonempty listed wrong answer. A question whose               entity, topic, or answer restriction. The conditions
gold aliases all normalize to empty is incorrect un-         share questions and source texts, with separately
der every recipe and remains in the denominator.             shuffled candidate positions.
For R1, evaluation uses the text after the last lit-            Scoring and answer generation use Mistral-7B-
eral </think> delimiter, and an absent delimiter or          Instruct-v0.3 in float16 with an 8,192-token context
empty final segment counts as incorrect.                     window and vLLM 0.15.1 on an H100 GPU. The
                                                             scoring limit is 512 output tokens, and answers are
A.1     Controlled Distractor Construction                   greedy with a 100-token limit. All four recipes
The controlled comparison uses the first 500 ques-           retain five passages and use the same answer mes-
tions from the TriviaQA reading-comprehension                sages.
validation subset. The first 1,000 questions sup-
                                                             B    Selection Procedure and Instructions
ply the pool of other-question passages. For each
question, we extract nonempty search snippets fol-           Algorithm 1 specifies the relevance-scoring branch.
lowed by Wikipedia-page contexts and retain up to            The assessed branches present selected documents
five source passages. Five injected passages pro-            in descending score order, whereas NF preserves
duce pools of six to ten documents, with a mean of           the initial candidate order. The selection-only con-
9.33. Each passage is truncated to 1,000 characters          trol sends the documents selected by relevance
before assessment and answering.                             scoring in increasing candidate position. In the

                                                        12
Algorithm 1 Relevance scoring and fixed-budget                passages with two newlines and prefixes each with
selection.                                                    [Document j]: for its position in the selected
Require: Question q, ordered documents D, bud-                list. CONFLICTS adds the supplied date after the
    get k                                                     marker. The NQ Open contexts of Mistral-7B and
 1: for each di ∈ D do                                        Llama-3.1-70B also include document titles. No
 2:    si ← R ELEVANCE S CORE(q, di )                         context includes assessor scores or explanations.
 3: end for                                                   RepeatAnswer samples three answers at tempera-
 4: Rank documents by decreasing si , breaking                ture 0.7 from the first three or five candidates in
    ties by input order                                       their initial order, matching the document budget.
 5: D ′ ← the first min(k, |D|) ranked documents              Voting selects the most frequent normalized answer,
 6: a ← A NSWER(q, D ′ )                                      ties follow generation order, and the returned an-
 7: return a                                                  swer is the earliest original string in the winning
                                                              class.

Mistral-7B comparisons and in the controls with
                                                              C    Additional Analyses
Qwen3-8B and with all five models, conditions that
send the same documents in the same order share               Document budget. Table 8 lists every measured
one generated answer. RelOnce and QualityOnce                 budget. On RAMDocs, the gain with Mistral-7B is
keep the first of the three sampled judgments of              also largest at three documents. We do not report
RepeatRel and RepeatScore, respectively, whereas              a ten-document RAMDocs condition, because 238
on MuSiQue and AmbigQA QualityOnce draws its                  of its pools exceed five documents but only seven
own sampled judgment.                                         exceed ten.
Instructions. Table 7 summarizes every model
call. Each Mistral call supplies a system instruction         Repeated runs. Tables 9 and 10 summarize the
and a user message through the checkpoint’s chat              three runs of every sampled Mistral-7B recipe be-
template. The user message states the question, fol-          side the single runs of the greedy recipes. Averaged
lowed by the passage or passages that the call reads,         over the runs, three sampled judgments differ from
and ends with a one-line request for the output. As-          one judgment of the same instruction by −1.1 to
sessment outputs are JSON objects, and only their             +0.6 points in every setting, and after each ques-
score fields enter selection. The relevance evidence          tion’s correctness is averaged over the runs, none of
field serves as the claim summary of the role recipe,         these differences has a paired interval above zero,
without a separate extraction call.                           while the interval of repeated quality scoring on
                                                              RAMDocs with five documents lies below zero.
Role scores. RoleScore lists the other candidates             Answer voting stays 0.3 to 0.7 points below NF
as Doc j: evidence in the consistency input                   on average. On NQ Open, one quality judgment
and all candidates as Doc j (relevance=r/5):                  is more accurate than RelScore in every run, and
evidence in the joint conflict input, using zero-             Table 12 shows that the two selections reach the
based identifiers. Missing evidence is represented            same accuracy in their initial order. With Llama-
by a placeholder. The parser accepts adjustments              3.1-70B on NQ Open, QualityOnce reaches 42.7
that carry a plus sign or name their document as              and RepeatScore 42.9, and the paired interval of
Doc j, and it keeps the adjustment object even                their difference includes zero in either order.
when other fields of the response are malformed.
The adjustments are converted to integers and                 Controls with Qwen3-8B. Table 11 reports ev-
clipped to [−2, 2], and candidates without an ad-             ery recipe with Qwen3-8B on CONFLICTS, with
justment receive zero. With relevance ri , consis-            one run of each sampled recipe drawn indepen-
tency ui , and conflict adjustment ai , the role score        dently of the run in Table 1. With three docu-
is 0.5ri + 0.3ui + 0.2ci , where                              ments, every recipe that reassesses the documents
                    r + u                                   improves on NF by 11.8 to 13.5 points with paired
                        i    i
           ci = clip           + ai , 0, 5 .       (5)        intervals above zero. At both budgets, the paired in-
                          2
                                                              tervals of RepeatRel against RelOnce, RepeatScore
Answer context and voting. For CONFLICTS                      against QualityOnce, RoleScore against RelScore,
and RAMDocs, the answer context joins selected                and RepeatAnswer against NF include zero.

                                                         13
   Call             Input and output              Instruction content
   Answer           Question and selected         Answer from the provided documents only, with a name, number, date, or
                    passages; a short answer      short phrase and no explanation. Two short lists illustrate acceptable and
                                                  unacceptable answer forms.
   Relevance        Question and one passage;     Judge whether the passage offers evidence that can directly help answer
                    score, evidence, rationale    the question, considering the question’s entities and relations and
                                                  separating real evidence from shared keywords. The levels run from 5,
                                                  direct support for the answer, through strong support, partial or indirect
                                                  support, keyword overlap only, and tangential relation, to 0 for an
                                                  irrelevant passage.
   Quality          Question and one passage;     Judge how useful the passage is for answering the question on the same
                    score and rationale           six levels as the relevance instruction.
   Consistency      Question, one passage, and    Judge whether the passage is internally coherent, agrees with most other
                    the evidence of the other     passages, and makes specific claims, from 5 for full consistency to 0 for
                    passages; score and two       contradiction.
                    assessments
   Conflict         Question and the evidence     Identify contradictory answers and outdated information, and assign every
                    of all passages with          passage an adjustment from −2 to +2 that rewards support from the
                    relevance scores; conflict    majority and recent information.
                    flag, conflicting pairs,
                    majority position,
                    adjustments
   Listwise         Question and all numbered     The single-window instruction of RankGPT (Sun et al., 2023), which asks
   ranking          passages; a ranking           for passage identifiers in descending relevance.

     Table 7: Model calls used by the assessment recipes, with their inputs, outputs, and instruction content.


Benchmark        Model           k    NF RelScore       ∆          relevance alone, which matches the small accuracy
CONFLICTS Mistral-7B           3 56.1          63.7   +7.6         differences between RoleScore and RelScore.
                               5 65.8          63.7   −2.1
                               10 69.2         70.5   +1.3         Single-pass rankers. All rankers select five doc-
                 Llama-3.1-70B 3 59.9          71.3   +11.4
                               5 69.6          76.4   +6.8
                                                                   uments for the primary Mistral-7B answer inter-
                               10 74.7         76.8   +2.1         face. The cross-encoders ms-marco-MiniLM-L-12-
                 Qwen3-8B       3 58.6         72.2   +13.5        v2 (Wang et al., 2020), with 33 million parame-
                               5 70.0          73.8   +3.8
                                                                   ters, and BGE-reranker-v2-m3 (Chen et al., 2024b),
RAMDocs          Mistral-7B    3     16.4      19.2    +2.8        with 568 million, read the same passage text as the
                               5     18.2      20.6    +2.4
                 Llama-3.1-70B 3     20.2      21.4    +1.2        relevance assessor, truncated to 512 tokens, and
                               5     21.6      22.8    +1.2        send their five highest-scoring passages in score
                                                                   order. RankGPT (Sun et al., 2023) uses Mistral-
Table 8: Answer-match accuracy (%) of relevance scor-              7B with greedy decoding and a 200-token output
ing and NF for every measured document budget k, with
                                                                   limit. Its single window contains every candidate
differences in points.
                                                                   in the initial order, using the first 500 characters
                                                                   of each passage and the date when supplied, and
Selection and order. Table 12 gives the accura-                    its first five ranked passages are sent in rank order.
cies behind the order comparison.                                  The parser keeps the first occurrence of each valid
                                                                   identifier and appends omitted candidates in their
Role-score combinations. Table 13 recombines                       initial order. Paired effects of all rankers are listed
the RAMDocs relevance, consistency, and conflict                   in Table 23.
scores at budget five without regenerating answers.
Here ca = clip((r + u)/2 + a, 0, 5) is the con-                    D    Score-Entropy Pilot
flict score of RoleScore. Precision is the relevant
share of the selected set, and recall is the retained              Initial recommendation and labeled selection.
share of relevant candidates, averaged across ques-                The pilot computes the six-bin relevance-score en-
tions. Recall omits the three questions without a                  tropy within each question’s candidate pool and
relevant candidate. Every combination selects ev-                  averages it over the pilot questions. Let A indicate
idence of nearly the same precision and recall as                  entity or evidence ambiguity known from the can-

                                                              14
                                            Three documents                            Five documents
               Recipe               CONFLICTS             RAMDocs             CONFLICTS              RAMDocs
                                               Greedy recipes, one run
               NF                    56.1                16.4                65.8              18.2
               RelScore              63.7                19.2                63.7              20.6
               RoleScore             65.8                18.6                64.1              20.4
                           Sampled recipes, mean of three runs with the lowest and highest run
               RelOnce        63.6 (62.0–64.6) 18.9 (18.4–19.2) 64.4 (63.7–65.0) 20.5 (19.2–21.2)
               QualityOnce    63.7 (62.9–64.6) 18.7 (17.8–19.6) 64.0 (63.7–64.1) 19.9 (19.6–20.0)
               RepeatRel      63.4 (62.4–64.1) 18.9 (18.4–19.2) 64.3 (63.7–64.6) 19.8 (18.8–20.4)
               RepeatScore    64.3 (63.7–65.0) 18.2 (18.0–18.4) 63.9 (62.9–64.6) 18.9 (18.6–19.2)
               RepeatAnswer 55.7 (55.3–56.1) 16.1 (15.4–16.4) 65.5 (65.0–66.7) 17.5 (16.8–18.6)

Table 9: Mistral-7B answer-match accuracy (%) on CONFLICTS and RAMDocs at both document budgets, with
each sampled recipe run three times.


                                                  Other-                                                    Initial Score
Recipe            NQ Open       Generated        question                 Setting                n     NF   order order
NF               32.6             41.6             71.4                               Selected by RelScore
RelScore         33.8             47.8             78.2                   CONFLICTS, k = 3 237 56.1 65.0             63.7
QualityOnce 37.0 (35.8–38.0) 51.5 (50.4–52.6) 77.7 (77.2–78.2)            CONFLICTS, k = 5 237 65.8 65.4             63.7
RepeatScore 35.9 (35.6–36.0) 51.3 (50.6–52.4) 77.3 (76.8–78.0)            NQ Open              497 32.6 36.2         33.8
                                                                          RAMDocs              500 18.2 20.0         20.6
Table 10: Mistral-7B answer-match accuracy (%) with                       RAMDocs, N > 5       238 9.2      13.0     13.0
                                                                               NQ Open, selected by a sampled recipe
five documents on NQ Open and the controlled pools.                       RepeatScore          497 32.6 36.4         35.6
Sampled recipes show the mean of three runs with the                      QualityOnce          497 32.6 36.4         38.0
lowest and highest run.
                                                                      Table 12: Mistral-7B answer-match accuracy (%) when
         Recipe             Calls    k=3       k=5                    the selected documents are sent in their initial order or
                                                                      in score order.
         NF                  1       58.6   70.0
             One judgment for each document
         RelScore         N +1       72.2   73.8
         RelOnce          N +1       71.3   74.3                      Pilot sampling. MuSiQue and AmbigQA each
         QualityOnce      N +1       70.9   71.3
            Three judgments for each document
                                                                      use the first 50 of their 500 questions as the un-
         RepeatRel       3N + 1 71.7        74.3                      labeled pilot, and these questions remain in the
         RepeatScore     3N + 1 70.5        70.9                      answer evaluation. MuSiQue keeps its data-file
                Additional roles or answers
         RoleScore       2N + 2 70.9        71.7                      order. AmbigQA keeps questions with at least two
         RepeatAnswer        3       58.2   70.0                      distinct annotated answer strings, sorts them by
                                                                      that count, shuffles up to the first 1,000 eligible
Table 11: Qwen3-8B answer-match accuracy (%) on                       questions, and retains 500.
CONFLICTS with three or five documents in the answer
                                                                         The pilot entropies are 1.0763 bits for MuSiQue
context. Calls include answer generation for N candi-
dates, and bold marks the best recipe in each column.                 and 1.0263 bits for AmbigQA. Both recommend
                                                                      repeated quality scoring, since partial evidence
                                                                      chains and related answer entities provide the am-
didate construction. The initial recommendation                       biguity indicator of the two constructions. Over all
is                                                                    500 evaluated pools, the mean entropy is 1.0008
         (                                                            bits for MuSiQue and 1.0946 bits for AmbigQA,
           RepeatScore, H̄ < 1.1 and A,                               so the full question sets lead to the same recom-
   m̂ =                                      (6)
           RelScore,      otherwise.                                  mendation. The fixed padding of AmbigQA always
                                                                      receives a relevance score of zero, and without it
Low entropy without known ambiguity keeps rel-                        the AmbigQA pilot entropy is 1.0273 bits.
evance scoring, as does entropy at or above the
threshold. If labels are available, the final compar-                 Held-out answer metrics. Table 14 evaluates the
ison includes NF and chooses the recipe with the                      two held-out benchmarks with EM and token F1,
fewest assessment calls whose AM is within one                        together with one sampled quality judgment. All
point of the best.                                                    three assessed recipes improve over NF under every

                                                                 15
               Rule                        Formula                      Precision   Recall   Misinfo.   Noise
               Neutral-centered conflict   0.5r + 0.3u + 0.2(2.5 + a)     73.4       90.1      0.48     0.65
               Mean-centered conflict      0.5r + 0.3u + 0.2ca            73.4       90.1      0.48     0.65
               Relevance                   r                              72.7       89.5      0.54     0.62
               Relevance and consistency   0.6r + 0.4u                    73.1       89.8      0.50     0.64
               Equal anchored weights      (r + u + ca )/3                73.6       90.2      0.47     0.65

Table 13: Selection-only score combinations on 500 RAMDocs questions at budget five. Precision and recall are
percentages, and misinformation and noise are mean counts of selected documents.


                        MuSiQue            AmbigQA               string to occur inside the prediction and keeps
      Recipe          AM EM      F1    AM EM         F1          wrong-answer rejection. The point-estimate or-
      NF              11.6 3.8 10.9 45.4     25.8   39.7         dering between RelScore and RepeatScore is un-
      RelScore        24.0 12.2 22.3 52.8    32.6   47.6         changed for all five models, and their paired 95%
      RepeatScore     25.6 11.2 22.8 52.2    31.6   46.0         intervals all include zero.
      QualityOnce     24.4 11.6 21.8 53.0    32.2   47.2
                                                                    Most RAMDocs questions have more than one
Table 14: Answer metrics (%) with Mistral-7B on the              gold answer, whereas the shared answer instruction
500 questions of each held-out benchmark.                        asks for a short answer. We therefore also generate
                                                                 the Mistral-7B answers with an instruction that asks
                                                                 for every answer the documents support, separated
metric and stay within two points of one another.                by semicolons. Accuracy rises to 19.6 for NF, 23.0
A padding-skip rule, which sends the first five non-             for RelScore, 21.2 when the selected documents
padding candidates in their initial order and fills              keep their initial order, and 21.2 for RepeatScore,
any remaining slots with padding, reaches 47.4                   so relevance scoring remains the most accurate
AM, 28.0 EM, and 41.9 F1, below both RelScore                    recipe.
and RepeatScore. AmbigQA scores the best match
among its listed answer alternatives.                            E.3    Controlled Distractor Metrics
Assessor dependence. Changing the CON-                           Table 17 reports all four controlled recipes under
FLICTS assessor from Mistral-7B to Llama-3.1-                    both distractor constructions, and Table 18 gives
70B shifts its mean entropy from 1.39 to 1.28 bits               their paired effects. Every assessed recipe im-
and increases the share of score-5 judgments. A                  proves over NF under every metric in both con-
new assessor or candidate pool therefore calls for               ditions. With other-question passages, the supplied
a new pilot, whereas a new answer generator can                  evidence passages make up 46% of the selected
leave the scores unchanged while altering the accu-              documents under NF and between 74% and 78%
racy comparison.                                                 under every assessed recipe and run. With one judg-
                                                                 ment, the quality instruction exceeds the relevance
E     Paired Effects and Uncertainty                             instruction under AM only with generated distrac-
E.1    Conventional Answer Metrics                               tors, and exact match and token F1 show no such
Table 15 evaluates the primary CONFLICTS and                     difference. Interactions subtract the other-question
NQ Open answers with EM and token F1. EM                         contrast from its generated-distractor counterpart,
requires nonempty normalized equality with a gold                and the resamples share question indices across all
alias. Token F1 is the harmonic mean of multiset to-             eight cells.
ken precision and recall, taking the maximum over
                                                                 E.4    Paired Comparisons
gold aliases and then averaging across questions.
Both metrics use the same normalization and final-               For a paired correctness comparison, let di ∈
answer extraction as AM, and both preserve the                   {−1, 0, 1} be the difference between two recipes
sign of every AM difference from NF in Table 1.                  on question i. We report 100d¯ and a 95% percentile
                                                                 interval from 10,000 paired resamples of questions.
E.2    RAMDocs Matching and Answer                               Exact two-sided probabilities use the binomial test
       Instruction                                               on helped versus hurt questions, which is the ex-
Table 16 applies directional all-gold matching on                act McNemar test without continuity correction.
RAMDocs, which requires every normalized gold                    Tests with no discordant outcomes have p = 1.

                                                            16
                                                                   NF          RelScore     RepeatScore
                        Model                           n     EM        F1    EM     F1     EM     F1
                                                          CONFLICTS
                        Mistral-7B                     237  47.3 59.7         45.1   57.4   46.0   57.6
                        Llama-3.1-70B-AWQ              237  62.0 67.8         67.9   73.6   66.2   71.6
                        Qwen3-4B                       237  58.2 65.4         62.0   69.6   62.0   69.3
                        Qwen3-8B                       237  59.9 66.8         63.3   70.0   61.6   68.2
                        R1-Distill-Llama-8B            237  37.1 44.8         41.8   49.8   44.3   51.8
                                                           NQ Open
                        Mistral-7B                     497 17.5 28.4          18.3   29.5   20.1   30.6
                        Llama-3.1-70B-AWQ              497 31.8 40.5          33.2   42.1   33.8   42.5
                        Qwen3-4B-Instruct-2507         500 22.4 31.3          24.4   33.9   24.6   34.5
                        Qwen3-8B                       500 24.4 34.8          25.8   36.3   26.4   36.3
                        R1-Distill-Llama-8B            497 19.5 28.1          19.7   28.8   23.1   31.7

Table 15: Normalized exact match (EM) and token F1 (%) for CONFLICTS and NQ Open. Each model row uses
its complete matched question set.


 Model                       NF    RelScore RepeatScore             E.5      Pooled Contrasts
 Mistral-7B                 17.4       19.8           18.2          Table 24 pools each benchmark over the five mod-
 Llama-3.1-70B-AWQ          19.6       20.8           20.6
 Qwen3-4B-Instruct-2507     16.6       18.2           18.0
                                                                    els. The pooled contrast averages the paired ac-
 Qwen3-8B                   13.0       12.6           12.8          curacy differences of the five models with equal
 R1-Distill-Llama-8B        12.0       12.8           11.8          weight. Each of 10,000 bootstrap draws samples,
                                                                    with replacement, as many questions as the union
Table 16: RAMDocs accuracy (%) under directional all-
                                                                    of the five question sets holds, and each model av-
gold matching, which requires every normalized gold
string inside the prediction and keeps wrong-answer                 erages its differences over the drawn questions that
rejection.                                                          it answered, so a question shared by several models
                                                                    moves all of their differences together. The fourth
                                                                    row sends the documents selected on NQ Open in
                                                                    their initial order, and the last row shuffles every
                   Generated            Other-question
                                                                    RAMDocs pool before selection, with one order
   Recipe        AM       EM      F1    AM     EM      F1           shared by the five models. Each judgment reads
   NF            41.6    26.4   35.7    71.4   59.0    67.5         one document, so shuffling keeps the scores and
   RelScore      47.8    29.4   38.8    78.2   65.4    73.5
   QualityOnce   51.4    29.2   39.8    77.2   64.8    73.1         changes only the documents NF sends, the tie order,
   RepeatScore   51.0    30.8   40.4    76.8   65.2    73.1         and the context order. Relative to the released or-
                                                                    der, shuffling changes the accuracy of NF by −1.40
Table 17: Answer metrics (%) for the controlled dis-                points [−2.64, −0.16] and the gain of relevance
tractor comparisons on the same 500 questions, with                 scoring by +0.20 [−0.76, +1.16].
generated distractors or passages of other questions.




Differences are computed before rounding. The
percentile interval and the exact test rest on differ-
ent reference distributions, so when few questions
are discordant, an interval can exclude zero while
the exact probability is at least .05.

  Tables 19 and 20 report the fifteen primary
blocks. All probabilities are unadjusted, and the
pooled contrasts of Appendix E.5 summarize each
benchmark across the five models. Tables 21
and 22 cover the controls, budgets, and held-out
benchmarks, and Table 23 covers the single-pass
rankers.

                                                               17
            Contrast                     Metric     Generated         Other-question         Interaction
                                             Assessment recipes minus NF
            RelScore − NF               AM        +6.2 [+2.2, +10.4] +6.8 [+4.0, +9.8] −0.6 [−5.4, +4.2]
            QualityOnce − NF            AM        +9.8 [+5.4, +14.0] +5.8 [+2.6, +9.0] +4.0 [−1.2, +9.0]
            RepeatScore − NF            AM        +9.4 [+5.2, +13.6] +5.4 [+2.2, +8.6] +4.0 [−1.2, +9.2]
                            Quality instruction minus relevance instruction, one judgment
            QualityOnce − RelScore      AM        +3.6 [+0.6, +6.6] −1.0 [−3.0, +1.0] +4.6 [+1.0, +8.2]
                                        EM        −0.2 [−2.8, +2.6] −0.6 [−2.4, +1.2] +0.4 [−3.0, +3.6]
                                        F1        +1.0 [−1.4, +3.4] −0.3 [−2.0, +1.4] +1.3 [−1.8, +4.3]
                                       Three quality draws minus the first draw
            RepeatScore − QualityOnce AM          −0.4 [−2.2, +1.4] −0.4 [−1.8, +1.0] 0.0 [−2.2, +2.2]
                                        EM        +1.6 [+0.0, +3.2] +0.4 [−0.8, +1.6] +1.2 [−0.8, +3.2]
                                        F1        +0.6 [−0.8, +2.1] 0.0 [−1.0, +0.9] +0.6 [−1.1, +2.4]

Table 18: Controlled recipe differences with paired 95% bootstrap intervals in points. Interaction is the generated-
distractor contrast minus the other-question contrast.

                                                RelScore minus NF         RepeatScore minus NF
                 Assessor and answerer     ∆ [95% interval]       p     ∆ [95% interval]         p
                                                    CONFLICTS
                 Mistral-7B                −2.1 [−7.2, +2.5]   .500     −3.0 [−7.2, +1.3]       .265
                 Llama-3.1-70B-AWQ         +6.8 [+3.0, +10.5] < .001    +5.5 [+1.3, +9.7]       .024
                 Qwen3-4B                  +5.5 [+0.8, +10.5]  .041     +5.1 [+0.4, +9.7]       .050
                 Qwen3-8B                  +3.8 [−0.4, +8.4]   .136     +1.3 [−3.8, +6.3]       .736
                 R1-Distill-Llama-8B       +2.5 [−3.0, +8.0]   .451     +5.1 [+0.0, +10.5]      .088
                                                     RAMDocs
                 Mistral-7B                +2.4 [+0.2, +4.6]   .050     +1.0 [−1.4, +3.4]       .522
                 Llama-3.1-70B-AWQ         +1.2 [+0.0, +2.6]   .146     +0.8 [−1.2, +2.8]       .557
                 Qwen3-4B-Instruct-2507    +1.6 [−0.2, +3.4]   .115     +1.4 [−0.2, +3.0]       .143
                 Qwen3-8B                  −0.4 [−1.0, +0.0]   .500     −0.2 [−1.0, +0.6]      1.000
                 R1-Distill-Llama-8B       +0.4 [−1.4, +2.4]   .839     +0.2 [−1.6, +2.0]      1.000
                                                      NQ Open
                 Mistral-7B                +1.2 [−1.8, +4.2]   .504      +3.0 [+0.0, +6.0]     .072
                 Llama-3.1-70B-AWQ         +2.0 [−0.4, +4.4]   .154      +2.2 [−0.4, +4.8]     .144
                 Qwen3-4B-Instruct-2507    +3.8 [+0.6, +6.8]   .025      +4.6 [+1.6, +7.8]     .006
                 Qwen3-8B                  +2.0 [−1.0, +5.0]   .253      +2.8 [−0.4, +6.0]     .120
                 R1-Distill-Llama-8B       +4.4 [+1.4, +7.4]   .007      +6.2 [+3.0, +9.5]    < .001

Table 19: Primary effects against NF in accuracy points, with paired bootstrap intervals and unadjusted exact paired
probabilities.

                        Assessor and answerer       ∆     Help/hurt    95% interval      p
                                                   CONFLICTS
                        Mistral-7B                +0.8     10/8         [−2.5, +4.2]   .815
                        Llama-3.1-70B-AWQ         +1.3      6/3         [−1.3, +3.8]    .508
                        Qwen3-4B                  +0.4      6/5         [−2.1, +3.0]   1.000
                        Qwen3-8B                  +2.5     12/6         [−0.8, +5.9]    .238
                        R1-Distill-Llama-8B       −2.5    13/19         [−7.2, +2.1]    .377
                                                    RAMDocs
                        Mistral-7B                +1.4    19/12         [−0.8, +3.6]    .281
                        Llama-3.1-70B-AWQ         +0.4      8/6         [−1.0, +1.8]    .791
                        Qwen3-4B-Instruct-2507    +0.2      4/3         [−0.8, +1.2]   1.000
                        Qwen3-8B                  −0.2      1/2         [−0.8, +0.4]   1.000
                        R1-Distill-Llama-8B       +0.2    12/11         [−1.6, +2.2]   1.000
                                                     NQ Open
                        Mistral-7B                −1.8    14/23         [−4.2, +0.6]   .188
                        Llama-3.1-70B-AWQ         −0.2     9/10         [−2.0, +1.4]   1.000
                        Qwen3-4B-Instruct-2507    −0.8    10/14         [−2.8, +1.0]    .541
                        Qwen3-8B                  −0.8    18/22         [−3.2, +1.6]    .636
                        R1-Distill-Llama-8B       −1.8    26/35         [−4.8, +1.2]   .306

Table 20: Relevance scoring minus repeated quality scoring in the fifteen primary blocks, in accuracy points with
paired bootstrap intervals and exact paired probabilities.



                                                        18
                Comparison                               ∆      Help/hurt    95% interval       p
                          Additional judgments and roles on CONFLICTS, Mistral-7B, k = 3
                RelOnce − RelScore                        −1.7          4/8      [−4.6, +1.3]    .388
                RepeatRel − RelOnce                       +0.4          6/5      [−2.1, +3.4]   1.000
                QualityOnce − RelScore                    +0.8        14/12      [−3.4, +5.1]    .845
                RepeatScore − QualityOnce                 −0.4          3/4      [−2.5, +1.7]   1.000
                RoleScore − RelScore                      +2.1         12/7      [−1.3, +5.9]    .359
                RepeatAnswer − NF                          0.0          3/3      [−2.1, +2.1]   1.000
                           Additional judgments and roles on RAMDocs, Mistral-7B, k = 3
                RelOnce − RelScore                        −0.8          0/4      [−1.6, −0.2]    .125
                RepeatRel − RelOnce                        0.0          3/3      [−1.0, +1.0]   1.000
                QualityOnce − RelScore                    −1.4         8/15      [−3.4, +0.4]    .210
                RepeatScore − QualityOnce                 +0.6          7/4      [−0.6, +2.0]    .549
                RoleScore − RelScore                      −0.6        13/16      [−2.8, +1.4]    .711
                RepeatAnswer − NF                          0.0          7/7      [−1.4, +1.4]   1.000
                             Additional judgments and roles on CONFLICTS, Qwen3-8B
                RelOnce − RelScore, k = 3                 −0.8          0/2       [−2.1, 0.0]    .500
                RelOnce − RelScore, k = 5                 +0.4          1/0       [+0.0, +1.3]  1.000
                RepeatRel − RelOnce, k = 3                +0.4          2/1      [−0.8, +2.1]   1.000
                RepeatRel − RelOnce, k = 5                 0.0          1/1      [−1.3, +1.3]   1.000
                QualityOnce − RelScore, k = 3             −1.3         8/11      [−5.1, +2.1]    .648
                QualityOnce − RelScore, k = 5             −2.5         7/13      [−6.3, +1.3]    .263
                RepeatScore − QualityOnce, k = 3          −0.4          0/1       [−1.3, 0.0]   1.000
                RepeatScore − QualityOnce, k = 5          −0.4          3/4      [−2.5, +1.7]   1.000
                RoleScore − RelScore, k = 3               −1.3        10/13      [−5.1, +2.5]    .678
                RoleScore − RelScore, k = 5               −2.1         6/11      [−5.5, +1.3]    .332
                RepeatAnswer − NF, k = 3                  −0.4          0/1       [−1.3, 0.0]   1.000
                RepeatAnswer − NF, k = 5                   0.0          1/1      [−1.3, +1.3]   1.000
                                    Document budget, relevance scoring minus NF
                CONFLICTS, Mistral-7B, k = 3              +7.6        29/11      [+2.5, +12.7]   .006
                CONFLICTS, Mistral-7B, k = 10             +1.3         12/9      [−2.5, +5.1]    .664
                CONFLICTS, Llama-3.1-70B, k = 3           +11.4        34/7      [+6.3, +16.5] < .001
                CONFLICTS, Llama-3.1-70B, k = 10          +2.1          7/2      [−0.4, +4.6]    .180
                CONFLICTS, Qwen3-8B, k = 3                +13.5        38/6      [+8.4, +19.0] < .001
                RAMDocs, Mistral-7B, k = 3                +2.8         23/9       [+0.6, +5.0]   .020
                RAMDocs, Llama-3.1-70B, k = 3             +1.2         11/5      [−0.4, +2.8]    .210
                            Selection by RelScore in the initial order minus NF, Mistral-7B
                CONFLICTS, k = 3                          +8.9        32/11      [+3.4, +14.3]   .002
                CONFLICTS, k = 5                          −0.4        17/18      [−5.5, +4.6]   1.000
                NQ Open                                   +3.6        33/15       [+1.0, +6.4]   .013
                RAMDocs                                   +1.8         12/3       [+0.4, +3.4]   .035
                RAMDocs, N > 5                            +3.8         12/3       [+0.8, +7.1]   .035
                        Score order minus initial order after selection by RelScore, Mistral-7B
                CONFLICTS, k = 3                          −1.3          1/4      [−3.0, +0.4]    .375
                CONFLICTS, k = 5                          −1.7          3/7      [−4.2, +0.8]    .344
                NQ Open                                   −2.4         6/18      [−4.4, −0.6]    .023
                RAMDocs                                   +0.6         12/9      [−1.2, +2.4]    .664
                RAMDocs, N > 5                             0.0          5/5      [−2.5, +2.5]   1.000

Table 21: Paired effects for the additional judgments and roles, the document budgets, and the order controls, in
accuracy points with bootstrap intervals and exact paired probabilities.




                                                         19
               Comparison                                      ∆       Help/hurt      95% interval       p
                                          Sampled recipes on NQ Open, Mistral-7B
               RepeatScore in the initial order − NF         +3.8     37/18        [+1.0, +6.8]        .014
               QualityOnce in the initial order − NF         +3.8     37/18        [+1.0, +6.6]        .014
               RepeatScore in score order − initial order    −0.8     13/17       [−3.0, +1.2]         .585
               QualityOnce in score order − initial order    +1.6     20/12       [−0.6, +3.8]          .215
               QualityOnce − RelScore, initial order         +0.2     17/16       [−2.0, +2.4]         1.000
               RepeatScore − RelScore, initial order         +0.2     14/13       [−1.8, +2.2]         1.000
               QualityOnce − RelScore, score order           +4.2     31/10        [+1.8, +6.6]        .001
               RepeatScore − QualityOnce, score order        −2.4      4/16       [−4.2, −0.8]         .012
                                       Sampled recipes on NQ Open, Llama-3.1-70B
               RepeatScore − QualityOnce, score order        +0.2       8/7       [−1.4, +1.8]         1.000
               RepeatScore − QualityOnce, initial order      +0.8       8/4       [−0.6, +2.2]          .388
                                                          MuSiQue
               RelScore − NF                                +12.4     84/22       [+8.6, +16.4]        < .001
               RepeatScore − NF                             +14.0     94/24      [+10.0, +18.0]        < .001
               RepeatScore − RelScore                        +1.6     38/30       [−1.6, +4.8]          .396
               QualityOnce − NF                             +12.8     92/28       [+8.8, +17.0]        < .001
               RepeatScore − QualityOnce                     +1.2     29/23       [−1.6, +4.0]          .488
                                                         AmbigQA
               RelScore − NF                                 +7.4     60/23       [+4.0, +11.0]        < .001
               RepeatScore − NF                              +6.8     63/29       [+3.2, +10.4]        < .001
               RepeatScore − RelScore                        −0.6     19/22       [−3.2, +1.8]          .755
               QualityOnce − NF                              +7.6     63/25       [+4.0, +11.4]        < .001
               RepeatScore − QualityOnce                     −0.8     14/18       [−3.0, +1.4]          .597
               RelScore − padding-skip rule                  +5.4     50/23        [+2.2, +8.6]         .002
               RepeatScore − padding-skip rule               +4.8     53/29        [+1.2, +8.4]         .011

Table 22: Paired effects for the sampled recipes on NQ Open and the two held-out benchmarks, in accuracy points
with bootstrap intervals and exact paired probabilities.

                                                   Ranker minus NF                 Ranker minus RelScore
               Benchmark       Ranker        ∆      95% interval         p      ∆      95% interval      p
               CONFLICTS       MiniLM       +2.5     [−2.1, +7.2]       .392   +4.6     [+0.0, +9.3]    .071
                               BGE          +2.1     [−2.5, +6.3]       .458   +4.2    [−0.4, +8.9]    .099
                               RankGPT      +0.4     [−4.2, +5.1]      1.000   +2.5    [−2.1, +7.2]    .377
               RAMDocs         MiniLM       +0.2     [−2.4, +2.8]      1.000   −2.2    [−4.6, +0.2]    .090
                               BGE          +2.2     [−0.4, +4.8]       .135   −0.2    [−3.0, +2.6]    1.000
                               RankGPT      −1.2     [−3.8, +1.4]       .441   −3.6    [−6.2, −1.0]    .010
               NQ Open         MiniLM       +2.6     [−0.6, +5.8]       .124   +1.4    [−1.6, +4.4]     .443
                               BGE          +3.6     [+0.4, +6.8]       .033   +2.4    [−0.4, +5.4]     .141
                               RankGPT      +3.2     [+0.2, +6.4]       .056   +2.0    [−0.8, +5.0]     .220

Table 23: Paired effects of the single-pass rankers with Mistral-7B, in accuracy points with bootstrap intervals and
exact paired probabilities.

 Benchmark                Questions     RelScore minus NF          RepeatScore minus NF      RelScore minus RepeatScore
 CONFLICTS                   237        +3.29 [+0.34, +6.41]        +2.78 [−0.34, +5.99]         +0.51 [−1.10, +2.11]
 RAMDocs                     500        +1.04 [+0.28, +1.84]        +0.64 [−0.20, +1.52]         +0.40 [−0.24, +1.04]
 NQ Open                     618        +2.69 [+1.06, +4.39]        +3.77 [+1.99, +5.59]         −1.08 [−2.12, −0.04]
 NQ Open, initial order      618        +2.81 [+1.15, +4.55]        +3.61 [+1.94, +5.34]         −0.81 [−1.69, +0.07]
 RAMDocs, shuffled           500        +1.24 [+0.40, +2.12]        +1.20 [+0.16, +2.24]         +0.04 [−0.60, +0.72]

Table 24: Differences pooled over the five models in accuracy points, with 95% question-cluster bootstrap intervals.
Questions counts the union of the question sets of the five models, and the last two rows change the document order.




                                                           20

