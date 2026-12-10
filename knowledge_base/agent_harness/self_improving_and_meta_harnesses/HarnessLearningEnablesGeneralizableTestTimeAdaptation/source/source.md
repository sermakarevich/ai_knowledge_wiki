# Harness Learning Enables Generalizable Test-Time Adaptation
Source: https://arxiv.org/pdf/2609.35738
Kind: pdf
Fetched: 2026-10-12T04:02:37.319860+00:00
Tool: pdftotext

                                                                   Harness Learning Enables
                                                               Generalizable Test-Time Adaptation
                                                                        Alvin Zhang∗† , Xuecheng Liu* , Zixuan Wang*
                                                                     Fahim Tajwar, Daman Arora, Ruslan Salakhutdinov
                                                                       Daniel Khashabi, Yuda Song‡ , Andrea Zanette‡




arXiv:2609.35738v1 [cs.CL] 28 Sep 2026
                                                                                          Abstract

                                              A language-model agent is jointly defined by its model and its harness, the executable program
                                              that organizes model calls, tool use, and information flow. Because different tasks call for different
                                              ways of organizing these operations, the harness needs to be adapted using feedback from the task
                                              at hand. We introduce harness learning, which trains a proposer model to revise a solver’s harness
                                              using execution feedback. We formulate this process as meta-learning over executable programs,
                                              with harness revisions playing the role of weight updates in gradient-based adaptation. We train
                                              the proposer with reinforcement learning, using the task performance of revised harnesses as the
                                              reward. At test time, the proposer uses feedback from successive executions on a new task to
                                              refine the harness, without performing any parameter-space update. Experiments on reasoning
                                              and multi-hop question answering show that harness learning improves revision quality and that
                                              the ability to adapt at test time transfers to unseen tasks. Policies trained on individual revisions
                                              can continue improving harnesses over multiple rounds, while the benefits of training on revision
                                              sequences vary across settings. These findings suggest a path towards continually learning agents
                                              that turn accumulated experience into generalizable improvements.

                                         1     Introduction
                                         A harness is the executable program that organizes calls to a foundation model and interactions with
                                         tools (Yang et al., 2024; Khattab et al., 2024). It determines what the model sees, which tools it can use,
                                         and how execution proceeds. Because these choices strongly shape performance (Shinn et al., 2023; Yang
                                         et al., 2024), adapting the harness provides a way to improve how a model uses its capabilities without
                                         changing its parameters (Zhang et al., 2025b; Lou et al., 2026).
                                              Execution feedback can guide choices about model calls, tool use, and intermediate outputs, but
                                         finding effective harness revisions often requires repeated experimentation at test time, and revisions that
                                         work on one task may not transfer to another. We therefore ask whether a model can learn to revise
                                         harnesses from execution feedback in a way that generalizes to new tasks. We call this problem harness
                                         learning and view it as meta-learning over executable programs (Duan et al., 2016; Finn et al., 2017). The
                                         outer loop trains a revision model, which we call the proposer, from execution outcomes, and the inner
                                         loop uses the proposer to adapt a harness from execution feedback. Training therefore learns a reusable
                                         revision procedure that can transfer to unseen tasks without updating model parameters at test time
                                         (Baxter, 2000; Andrychowicz et al., 2016).
                                              We implement harness learning by training the proposer to edit executable harness code (Figure 1).
                                         Given a task description, the current harness, and an execution report, the proposer generates a code
                                         change. We train the proposer with reinforcement learning, using the performance of the resulting harness
                                         as the reward, and optionally initialize it with supervised fine-tuning. At test time, the same proposer can
                                         be applied repeatedly, using feedback from each execution to guide the next revision.
                                             ∗ Equal contribution.
                                             † Project lead.
                                             ‡ Equal advising.




                                                                                                1
                                                                                      Policy update during training

                   Questions
                                                                                                                               Questions




              Harness hₜ₋₁        Task & Harness   Revision policy                                                           Harness hₜ
                                                                               harness.py

                                                                               # illustrative edit
                                                                               - return solver(x)
                                                                     Edit yₜ                         Apply
                                                                               + a = solver(x)
 harness.py
              Frozen solver                                                    + if not valid(a):            harness.py
                                                                                                                          Frozen solver
                                                     Proposer                                                                                    Task reward
                                                                               +   a = retry(x, a)

                               Feedback                                        + return a


          Execution report                                                                                                Execution report   Next revision




Figure 1: Harness learning. The proposer reads the task description, the current harness ht−1 , and its execution report,
and writes a code edit yt , here adding answer validation and a retry. Running the revised harness ht yields a reward and
feedback for the next round. Training updates only the proposer, and at test time both models are frozen. Figure 2 details
training.

     We evaluate harness learning on reasoning and multi-hop question answering. On Reasoning Gym
(Stojanovski et al., 2025), training improves revision quality on task families excluded from both supervised
and reinforcement learning, and in single-step revision the trained 4B proposer outperforms the 35B
teacher on average. In multi-hop question answering, a proposer trained on HotpotQA (Yang et al., 2018)
transfers to MuSiQue (Trivedi et al., 2022) and 2WikiMultihopQA (Ho et al., 2020). In both settings,
trained proposers can continue improving harnesses over successive rounds of test-time adaptation. In QA,
even a proposer trained only on seed-harness inputs continues improving revised harnesses, suggesting
generalization across adaptation contexts and tasks.
        We make the following contributions.
Learning to adapt executable harnesses at test time. We introduce harness learning as meta-
learning over executable programs: a model learns from execution outcomes how to revise the harness that
organizes model calls and tool use. At test time, the model uses execution feedback to adapt harnesses for
new tasks without any parameter updates.
Generalization to unseen tasks. We show that the capability of test-time adaptation via harness
revision transfers to reasoning tasks and question-answering benchmarks that are unseen during training.
Iterative test-time adaptation. We show that proposers trained on individual revisions can continue
improving harnesses over successive rounds of test-time adaptation. We analyze how training changes the
reliability of the revision, the structure of the auxiliary, and the use of generated tools.

2       Related Work
Harness optimization. Automated agent design optimizes language-model pipelines and workflows
(Khattab et al., 2024; Zhang et al., 2025b), with harness-specific methods using execution feedback to
revise the programs that govern agent behavior (Lee et al., 2026; Lou et al., 2026). Concurrent work also
trains dedicated models for harness construction and revision (Shao et al., 2026; Zhang et al., 2026a).
Harness-R1 trains an editor through supervised initialization and reinforcement learning with a frozen
solver, a training recipe similar to ours. JIT-Agent learns task-conditioned harness generation, repair, and
evolution. Our study frames harness revision as a learned adaptation procedure and examines whether
successive rounds of execution feedback improve performance on task families excluded from training.

Meta-learning. Meta-learning uses experience across tasks to learn an initialization or an adaptation
procedure (Duan et al., 2016; Finn et al., 2017; Hospedales et al., 2022). AdaptFlow learns a shared
workflow initialization (Zhu et al., 2025), and The Last Harness proposes an outer loop over harness-
evolution blueprints (Seong et al., 2026). Our formulation treats executable harness code as the adapted
object and trains the proposer as the adaptation rule. Treating harness code as the adapted object lets
the inner loop change control flow, tool interfaces, and the sequence of model calls, and the proposer
learns from execution feedback how to make these discrete changes. At test time, both proposer and
solver remain frozen, and graded execution feedback on development questions guides successive harness



                                                                          2
revisions. TTHE also adapts executable harnesses with frozen models, using unlabeled execution traces as
feedback (Nie et al., 2026). Appendix A discusses broader adaptation methods and evaluation protocols.

3     Preliminaries
3.1   Harness
Given a language model, a harness is the executable program that orchestrates the model’s calls throughout
a task. The harness constructs the context for each model call, controls when calls occur, executes tool
requests, and incorporates environmental feedback to support iterative problem solving. Harness design
determines how a model interacts with its environment. For example, a coding-agent harness can expose
tools for inspecting files, editing code, and running tests, then return the resulting observations to the
model (Yang et al., 2024). A harness can be changed while the model’s parameters stay fixed.

3.2   Reinforcement learning with verifiable rewards
A policy πθ (y | x) is an autoregressive language model that maps a context x to a token sequence
y = (y1 , . . . , y|y| ). In reinforcement learning with verifiable rewards, a programmatic grader evaluates
responses or their execution outcomes. Training maximizes the expected reward over a prompt distribution
D,
                                          J (θ) = Ex∼D Ey∼πθ (·|x) r(x, y) .                             (1)
                                                                         


GRPO. Group relative policy optimization (Shao et al., 2024) normalizes rewards within a group of
responses {yi }G  i=1 sampled from πθold for the same context. With rewards ri = r(x, yi ), each token of
yi receives the group-normalized advantage Âi = (ri − meanj rj )/(stdj rj + δ). Let ωi,k (θ) = πθ (yi,k |
x, yi,<k )/πθold (yi,k | x, yi,<k ) denote the token-level importance ratio. The clipped surrogate objective is
                                                                                                                    
                                                        G  |yi |
                                               1       XX                                                         
      J (θ) = Ex∼D E{yi }∼πθold (·|x)  PG                       min ωi,k (θ)Âi , clip(ωi,k (θ), 1 − ϵ, 1 + ϵ) Âi  (2)
                                             j=1 |yj | i=1 k=1


4     Harness Learning as Meta-Learning
Harness learning trains a proposer to adapt the executable harness of a fixed solver. The proposer learns
from revision outcomes during training and uses execution feedback to revise harnesses on new tasks at
test time. We first define how a harness is evaluated, then describe the adaptation loop and the procedure
used to train its revision rule.

4.1   Tasks, harnesses, and execution feedback
A task provides a description, a set of questions, and a grader that assigns scores in [0, 1]. The task is the
unit of harness adaptation. In our experiments, a task is either a Reasoning Gym family, such as maze or
sudoku, whose questions share a generator and a grader, or a multi-hop QA benchmark such as HotpotQA.
A harness h answers questions by organizing calls to the solver, tool use, and direct computation. We
keep the solver fixed and omit it from the notation.

Harness quality. Let score(h, q) denote the observed grader score from executing harness h on question
q. We evaluate a harness on a finite question set Q using its mean score,
                                                        1 X
                                           J(h; Q) =        score(h, q).                                             (3)
                                                       |Q|
                                                            q∈Q

The score is empirical and can vary across executions when the solver is stochastic. Execution also
produces traces, which we summarize together with task outcomes in an execution report. Appendix E
gives the report formats.

Question sets. We divide the full question set into subsets that serve different purposes. We use
Qfb to construct execution reports, Qscore to score candidate revisions, and Qeval to measure held-out


                                                           3
performance. Evaluation questions are disjoint from all questions used for feedback or candidate selection
during adaptation. Feedback and scoring sets may coincide when the evaluation protocol uses the same
development questions for both roles. Round subscripts indicate the sets used at a particular revision round.

4.2   Harness adaptation and the meta-learning objective
The proposer πθ defines the learned revision rule. At test time, its parameters θ and the solver’s parameters
remain fixed while the harness changes. Starting from a seed harness h0 , adaptation proceeds for T
rounds.
     At round t, the proposer input xt contains the task description, the current harness ht−1 , and a
report from executing that harness on Qfb t . The input may also include selected information from earlier
rounds. The proposer samples G responses, applies their edits, and retains a harness according to the
selection protocol,
                           yi ∼ πθ (· | xt ),                    i = 1, . . . , G,
                             h′i = Apply(ht−1 , yi ),                                                     (4)
                             ht = Select ht−1 , {h′i }G
                                                      i=1 ; Qt
                                                             score
                                                                     
                                                                         .
The index i identifies candidates within the current round. Apply extracts code edits from the generated
response and applies them to the parent harness, marking proposals invalid when their edits cannot be
parsed or applied. In our structured interface, an edit identifies a span of existing code and supplies its
replacement.
     Select evaluates candidates on the scoring questions and applies the protocol’s validity and retention
rules. For example, our Reasoning Gym protocol samples one candidate per round (G = 1), uses the same
development questions for feedback and scoring, and retains the candidate only if its development score
exceeds that of the current harness (Appendix B.1). Our QA protocol samples eight candidates, assigns a
score of zero to those that fail to parse or run, and advances to the highest-scoring candidate even when it
scores below its parent (Appendix D.3). Executing the retained harness on the next round’s feedback
questions provides the report for xt+1 .

Learning to adapt. For a fixed proposer, the revision loop maps a seed harness h0 to an adapted
harness hT and forms the inner loop of meta-learning. The outer-loop goal is to learn proposer parameters
that improve the held-out performance of the adapted harness,

                                         max E J(hT ; Qeval ) .                                       (5)
                                                            
                                              θ

Here hT is produced by Eq. (4) using πθ . The expectation averages over the training-task distribution,
sampled questions, proposed revisions, and stochastic harness executions. Training can draw from one or
several tasks, as specified in Section 5.1.
     Our training procedure uses the immediate performance of individual revisions as a surrogate for
this final-harness objective. Each update assigns credit from the candidate’s own outcome. Training
on successive revision states changes the inputs encountered by the proposer while retaining this local
objective.

4.3   Training the proposer
Training updates only the proposer. Each revision input x combines a training task, a parent harness,
and an execution report, so the input distribution D in Section 3.2 is a distribution over these revision
contexts.

Optional supervised initialization. We optionally initialize the proposer with successful teacher
revisions. For each context used to collect SFT data, a teacher receives the seed harness and its execution
report and proposes edits. We execute the resulting harnesses and retain revisions that improve on the
seed and pass the quality filters in Appendix B.2. Supervised fine-tuning maximizes the likelihood of the
retained teacher responses, providing an initialization for learning from the outcomes of the proposer’s
own revisions.




                                                        4
                                                                       Evaluate candidates
                                                       Edits           On the same scoring questions      Rewards   Advantages

                                                                                             harness.py


                            Proposer
                                                                                                                                    GRPO
    Context                                                                                                                         update
    Task description                                                                         harness.py

    Harness
    Execution report


                                                                                             harness.py




                                                                           Frozen solver



                            Multi-step training only                                 Execution report
                                                               Questions
                                                                                                                         Select best valid
                                Next input                                                                               harness

                                                               Run on fresh feedback questions
                                                                 Build next execution report

Figure 2: Reinforcement learning for harness revision. Given input xt , the proposer samples G edits to the parent
harness ht−1 . Each candidate h′i runs on the same scoring questions, which gives its reward ri and a group-normalized
advantage. For successive revision states, a selected harness ht runs on fresh feedback questions, disjoint from the scoring
questions, to form the next input xt+1 .



Reinforcement learning from revision outcomes. For each input, we sample candidate revisions
as in Eq. (4) and evaluate them on a common scoring set from the same task. During training, scoring
questions are disjoint from those used to construct the input’s execution report. An evaluable candidate
receives reward
                                         ri = J(h′i ; Qscore ) + vi ,                                (6)
where vi is an auxiliary reward for edit validity and successful execution. These rewards determine the
group-normalized advantages used by GRPO (Section 3.2). Appendix B.3 specifies the validity terms for
Reasoning Gym, where a failed edit receives only the validity credit accumulated before the failure and
explicit no-change responses are scored by executing the parent. Figure 2 illustrates the update.

Training on successive revision states. Single-step training treats each parent harness and report as
an independent revision context. Training on successive revisions constructs additional contexts from
selected candidate harnesses and their refreshed execution reports. For Reasoning Gym, we refresh these
states between offline training phases; for QA, we generate revision sequences online. Each state uses the
same immediate-reward update, so both procedures train the proposer to improve the harness presented
in its current input. Section 5.1 and Appendix B.4 describe the configurations. We call the resulting
configurations Single-step RL and Multistep RL. Either trained proposer can be applied over multiple
revision rounds at test time.

5       Experiments
To evaluate harness learning, we organize our experiments around three questions:
• Do learned revisions generalize to tasks unseen during training?
• Does successive test-time revision improve harnesses beyond a single revision?
• Does training on revision sequences improve adaptation over training on individual revisions?
We study these questions in two settings with separately trained proposers. Reasoning Gym tests
generalization across diverse synthetic task families from a minimal seed harness that makes one solver
call. Multi-hop question answering tests whether learned revisions improve an existing retrieval workflow.

5.1       Experimental setup
Table 1 summarizes the two settings, and Appendices B and D give the full protocols. Unseen (OOD)
tasks are excluded from the proposer’s supervised fine-tuning and reinforcement learning. Seed denotes
the unrevised seed harness, and Base denotes revisions generated by the base proposer before training.


                                                                 5
                                    Base      SFT       Single-step RL        Teacher (35B)    Seed     Best of eight

                         (a) Seen tasks                         (b) Unseen tasks                      (c) OOD mean (21)
                  1.00




 Held-out score
                  0.75

                  0.50

                  0.25

                  0.00
                          Color cube Geometry    Maze            Complex Anagrams Sudoku                Base    SFT     RL   Teacher
                            (SFT)      (RL)     (both)           arithmetic

Figure 3: Single-step harness revision. Held-out scores on format-varied questions for (a) three seen and (b) three
unseen families. Bars average eight proposals, and black lines mark the teacher. (c) Mean over 21 unseen families with one
standard error. Circles mark oracle best-of-eight scores, selected on held-out scores, and the dashed line marks the seed. Full
results are in Table 9.

SFT, Single-step RL, and Multistep RL denote training configurations, and each resulting proposer can
perform single-step or multistep revision at test time. For Reasoning Gym, canonical questions use the
benchmark’s standard format, while format-varied questions present the same tasks in alternative formats.

                         Table 1: Experimental settings. Oracle best-of-N statistics select candidates by held-out score.

                             Reasoning Gym                                            Multi-hop QA
Models                       Qwen3.5-4B proposer and solver                          Qwen3-4B proposer, Qwen3-8B solver
Training                     SFT on 35B-teacher revisions, then RL;                  RL from Base; Multistep RL trains on online
                             Multistep RL continues from Single-step RL              revision runs
Tasks                        21 SFT and 5 RL families; 21 unseen families            Train on HotpotQA; MuSiQue and
                                                                                     2WikiMultihopQA unseen
Revision                     8 independent proposals on format-varied                80 independent proposals; 4 runs of 10 rounds,
                             questions; 5 rounds of one proposal, kept only if       8 proposals per round
                             development score improves
Reported                     Held-out score; best of eight as an oracle               Held-out exact match; best of N as an oracle



5.2               Learning transferable revisions on Reasoning Gym
Generalization of individual revisions. Both training stages improve mean single-revision scores
on 21 unseen families, from 0.32 for Base to 0.62 after RL (Figure 3, Appendix B.1). The improvement
appears in the mean over all proposals, so it does not depend on selecting the best candidate. After RL,
the average proposal already exceeds the seed harness, while Base and SFT proposals fall below it on
average.

Comparison with the teacher. On the 21 unseen families, the trained 4B proposer’s revisions score
above those of its 35B teacher on average (0.62 versus 0.56) under the same revision protocol. The
teacher achieves higher scores under oracle best-of-eight selection. Learning from execution outcomes after
supervised initialization can therefore raise average proposal quality above the teacher’s. Appendix B.1
details the comparison, including the treatment of failed edits and zero-scoring harnesses.

Gains across revision rounds. On format-varied questions, Single-step RL obtains most of its five-
round gain in the first revision, while SFT improves more gradually across rounds (Figure 4b). On
canonical questions, the two proposers improve on similar schedules (Figure 4a). Section 6.3 discusses
why later revisions add less.

Sequential versus independent revision. With five sequential proposals, the retained harness
approaches or exceeds the oracle best of eight independent proposals and exceeds their average (Figure


                                                                          6
                  Base       SFT   Single-step RL       Multistep RL       Seed   Mean of eight      Five rounds     Best of eight

                         (a) Canonical                      (b) Format-varied                     (c) Proposal budget
                  1.00




 Held-out score
                  0.75

                  0.50

                  0.25

                  0.00
                         0    1    2     3   4      5       0     1    2      3   4     5           Base   SFT     Single- Multi-
                               Revision round                      Revision round                                  step RL step RL

Figure 4: Multistep harness revision on unseen families. (a) Canonical and (b) format-varied held-out scores over
five rounds, averaged over 15 unseen families. Harnesses are retained by development score on separate questions that also
supply feedback, and Multistep RL is shown at round five. (c) Eight independent proposals and five sequential revisions on
format-varied questions. Hollow circles mark oracle best-of-eight scores, dashed lines mark the seed, and error bars show one
standard error across families.

4c). Building on the current best harness therefore uses a small proposal budget effectively. Appendix C.2
gives in-domain and per-family results.

5.3               Adapting retrieval workflows on unseen QA benchmarks
Progress over successive revisions. Both RL proposers continue to improve beyond the first revision
and finish above Base on all three benchmarks, including the two unseen ones, while Base ends below the
seed on HotpotQA and MuSiQue (Figure 5a–c). Improvement also persists over more rounds than on
Reasoning Gym, and the first revision accounts for only one third to two thirds of the ten-round gain.
Section 6.3 discusses this difference.

Sequential versus independent revision. On MuSiQue, Single-step RL averages 0.15 exact match
for independent revisions, only marginally above the seed (Table 23), versus 0.27 after ten revision rounds.
On both unseen benchmarks, the average final run of each RL proposer exceeds even the oracle best of 80
independent proposals (Figure 5d–e). Average improvement from the seed therefore does not fully capture
a proposer’s ability to improve harnesses through repeated adaptation. Each run uses 80 proposals, so the
comparison matches the number of proposals per run and leaves total compute and feedback unmatched.

5.4               Effect of training on revision sequences
Training on successive revision contexts with immediate rewards does not consistently improve on training
on individual revisions. On Reasoning Gym, Multistep RL ends above Single-step RL on canonical
questions and below it on format-varied questions (Figure 4a,b), and training on fixed later-round states
also shows no gain (Appendix C.3). In QA, the two configurations reach nearly identical final scores (Figure
5a–c). In both settings, proposers trained only on individual revisions already improve harnesses over
successive rounds, which suggests that iterative improvement can emerge from single-revision training.

6             Analysis and Discussion
We examine how training changes the reliability and structure of proposals, and what these changes
suggest about repeated revision.

6.1               Training improves proposal reliability
Training reduces the fraction of proposals that fail to produce a runnable harness or score zero on the
development questions (Figure 6a,d; Table 10). On unseen Reasoning Gym families, most of the reduction
comes from RL, and SFT alone leaves the rate nearly unchanged. In QA, RL from the base proposer
produces a similar reduction. A trained proposer therefore supplies more viable candidates to selection in
each round, which may help sustain progress across successive revisions.


                                                                       7
                                            Base         Single-step RL            Multistep RL        Mean of 4 runs       Best run

                            Independent mean            10-round mean          Seed         Oracle@8       Best of 80 (oracle)       Best of 4 chains
                        (a) HotpotQA                  (b) MuSiQue                   (c) 2Wiki                     (d) MuSiQue                      (e) 2Wiki
                             (ID)                        (OOD)                       (OOD)                           (OOD)                          (OOD)
                                            0.3
                                                                         0.6                              0.6
              0.6



Held-out EM
                                                                         0.5
              0.5                                                                                         0.4
                                            0.2
                                                                         0.4
              0.4                                                                                         0.2
                                                                         0.3

              0.3                           0.1
                                                                         0.2                              0.0
                    0        5         10         0        5        10         0        5         10
                                                   Revision round
Figure 5: Independent and sequential QA revision. (a,b,c) Held-out exact match over ten rounds. Solid lines average
four runs, and dashed lines show the running maximum across runs. (d,e) On the unseen benchmarks, light bars average
80 independent revisions and dark bars average the final scores of four ten-round runs with the same 80-proposal budget.
Circles, diamonds, and triangles mark the oracle best of 8, the best of 80, and the best over all rounds and runs. Dashed
lines mark the seed. Appendix D.4 gives the protocol.

6.2                 Qualitative analysis of learned harnesses
On Reasoning Gym, SFT and Single-step RL mostly generate interpreter
loops, which let the solver formulate a computation as code and delegate its                                                             Shared retrieval
execution to the runtime (Figure 6b; Table 17). Interpreter loops are also the
most common structure in the SFT data (48% of teacher revisions; Appendix                                                            Retrieve first-hop passages

B.2) and remain dominant after RL. Under a composition directive, helpers
contribute to the answer in only a minority of the harnesses that integrate                                                            Summarize passages;
                                                                                                                                         form next query
them into the solver’s tool loop (Figure 6c), and composition rewards do
not yield consistent gains (Appendix C.4). Unsuccessful composed harnesses                                                          Retrieve second-hop passages
often pair a correct helper algorithm with failures in question parsing, tool
communication, or answer extraction (Table 20), so a generated component                                                             Seed                Revised

contributes only when these interfaces also work.                                                                                 Summarize            Answer from
                                                                                                                                  second hop
     In QA, RL preserves multi-hop retrieval, while Base sometimes reduces                                                                              both hops'
                                                                                                                                                         passages
the harness to a single solver call or removes the solver (Figure 6e). A
                                                                                                                                  Answer from
common RL revision keeps summaries for guiding the next retrieval and                                                            both summaries
passes retrieved passages directly to the answering call (Figure 7), which
separates the evidence needed to formulate a query from the evidence needed                                                         Answer                Answer

to answer. Other revisions add a third retrieval hop or search again when                                                    Figure 7: A learned QA
a draft answer is absent from the retrieved passages (Figure 12). In both                                                    revision. The answering
settings, the trained proposers change how the harness organizes computation                                                 call reads retrieved passages
                                                                                                                             directly (red), and first-hop
and information. Their transfer to unseen tasks suggests that they learn a
                                                                                                                             summaries still guide
reusable adaptation capability from execution outcomes.
                                                                                                                             retrieval.

6.3                 Repeated revision
The seed harness may explain why QA gains accumulate over more rounds
than Reasoning Gym gains. On Reasoning Gym, single-step revisions commonly introduce interpreter
loops. In the composition experiments, a correct helper algorithm may still fail to contribute through
the surrounding parsing and tool interfaces, which is one obstacle to further gains. The QA seed already
contains a retrieval workflow whose depth, evidence access, and search triggers can each be refined in
later rounds. Differences in training and selection procedures prevent attributing this contrast solely to
the starting harness.
     Repeated revision also tests whether a policy remains useful as its own edits change the adaptation
context. In QA, Single-step RL trains on seed-harness inputs yet continues to improve revised harnesses
at test time (Figure 5). This continued improvement suggests that the learned revision skills of Single-step
RL extend to intermediate harnesses and execution reports beyond those encountered in training, as well
as to unseen benchmarks.



                                                                                        8
                                                  Base       SFT           Single-step RL           Multistep RL         Structural    Functional
                                                        Reasoning Gym                                                                  Multi-hop QA
                                    Interpreter     Algorithm      Other                                       Passages       Summaries      Single call      No solver


                   (a) Reliability                        (b) Structure                (c) Composition                     (d) Reliability                  (e) Structure
            60                                    100                             60                               60                             100
                                                                                       11/24
                                                                                                     12/32


Share (%)   30                                     50                             30                               30                              50
                                                                                                                                                                  84%
                                                          77%      78%                       4/24                                                                         69%
                                                                                                        3/32                                               47%

             0                                      0                              0                                 0                               0
                   n.        at      D                    SFT Single-step                   SFT Single-step                  A   ue  ki
                 no                                                                                                        tQ SiQ 2Wi
                                                                                                                                                         se
                                  OO
                                                                                                                                                               RL    RL
                          rm                                      RL                                RL
             Ca         Fo                                                                                              po
                                                                                                                                                     Ba
                                                                                                                      t        u
                                                                                                                                                              p    tep
                                                                                                                   Ho
                                                                                                                                                            ste
                                                                                                                             M                             le-   ultis
                                                                                                                                                         ng    M
                                                                                                                                                     Si

 Figure 6: Proposal reliability and harness structure. (a) Failed or zero-scoring proposals in Reasoning Gym (15
 canonical, 12 format-varied, and 5 unseen families). (b) Harness classes on five unseen families without a composition
 directive. (c) Composition under a helper-tool directive on four unseen families. Structural composition places helpers in the
 solver’s tool loop, and functional composition also requires a helper to contribute to the answer. (d) Failed or zero-scoring
 proposals in QA (320 candidates per benchmark and method). (e) Structures of retained QA harnesses over ten rounds,
 pooled over three benchmarks (n = 120 per method), where Passages and Summaries denote multi-hop retrieval from
 passages or solver summaries. Counts are in Tables 10 and 17.

    Our experiments on training with revision sequences change the parent harnesses and execution
reports used for training and keep each reward local to a single revision (Section 4.3). They leave open
whether training that assigns credit across rounds would make longer revision chains more effective.
Supervised demonstrations of successive revisions, or different distributions of intermediate harnesses and
feedback, could yield larger gains from multistep training.

 7           Conclusion
Harness learning trains a proposer to adapt a frozen solver’s executable harness using execution feedback,
with both models’ parameters fixed at test time. On 21 unseen Reasoning Gym families, SFT followed by
RL raises mean single-step revision scores from 0.32 with the base proposer to 0.62, with the trained 4B
proposer outperforming its 35B teacher on average. In multi-hop QA, a proposer trained with RL from
the base proposer on HotpotQA transfers to unseen benchmarks. Policies trained on individual revisions
also improve harnesses over multiple rounds, suggesting that learned revision skills remain useful as the
harness changes.
 Limitations and future work. Training uses prescribed revision prompts and a fixed solver, with one
 teacher for Reasoning Gym supervision. Future work could explore stronger teachers or direct RL from
 models with prior knowledge of harness design, train tool-using proposers to inspect and test designs, and
 jointly optimize proposer and solver following concurrent work (Ornith, 2026b;a). We emphasize transfer
 to unseen tasks and longer tool-use trajectories (Appendix F).

 Acknowledgment
This work was partially carried out at the Advanced Research Computing at Hopkins (ARCH) core facility
(Skipjack), which is supported by the National Science Foundation (NSF) grant number OAC1920103. The
authors thank the CMU FLAME center and the CMU Babel Compute Cluster for compute support for
this project. This research also used resources of the Oak Ridge Leadership Computing Facility (OLCF)
and Argonne Leadership Computing Facility (ALCF)] which are a DOE Office of Science User Facility.
This work was supported by an award from the ASCR Leadership Computing Challenge (ALCC) under
project ERCAP0034861. Part of this work was supported by the National Science Foundation under
Grant CCF-2106778. YS acknowledge and thank the support of NSF AI Institute for Societal Decision
Making AI-SDM grant IIS2229881. FT gratefully acknowledges the support of Qualcomm Innovation
Fellowship and Bosch Research and Technology Center.




                                                                                             9
References
Marcin Andrychowicz, Misha Denil, Sergio Gómez, Matthew W Hoffman, David Pfau, Tom Schaul,
 Brendan Shillingford, and Nando de Freitas. Learning to learn by gradient descent by gradient descent.
 In D. Lee, M. Sugiyama, U. Luxburg, I. Guyon, and R. Garnett, editors, Advances in Neural Information
 Processing Systems, volume 29. Curran Associates, Inc., 2016. URL https://proceedings.neurips.
 cc/paper/2016/hash/fb87582825f9d28a8d42c5e5e5e8b23d-Abstract.html.
Jonathan Baxter. A model of inductive bias learning. Journal of Artificial Intelligence Research, 12:149–198,
  2000. doi: 10.1613/jair.731. URL https://jair.org/index.php/jair/article/view/10253.
Yan Duan, John Schulman, Xi Chen, Peter L. Bartlett, Ilya Sutskever, and Pieter Abbeel. RL2 : Fast
  reinforcement learning via slow reinforcement learning. arXiv preprint arXiv:1611.02779, 2016. URL
  https://arxiv.org/abs/1611.02779.
Chelsea Finn, Pieter Abbeel, and Sergey Levine. Model-agnostic meta-learning for fast adaptation of
 deep networks. In Proceedings of the 34th International Conference on Machine Learning, volume 70 of
 Proceedings of Machine Learning Research, pages 1126–1135. PMLR, 2017. URL https://proceedings.
 mlr.press/v70/finn17a.html.
Prannay Hebbar, Yogendra Manawat, Samuel Verboomen, Alesia Ivanova, Selvam Palanimalai, Kunal
  Bhatia, and Vignesh Baskaran. SIA: Self Improving AI with Harness & Weight Updates. arXiv preprint
  arXiv:2605.27276, 2026. URL https://arxiv.org/abs/2605.27276.
Xanh Ho, Anh-Khoa Duong Nguyen, Saku Sugawara, and Akiko Aizawa. Constructing a multi-hop
 QA dataset for comprehensive evaluation of reasoning steps. In Proceedings of the 28th International
 Conference on Computational Linguistics, pages 6609–6625, 2020. doi: 10.18653/v1/2020.coling-main.
 580. URL https://aclanthology.org/2020.coling-main.580/.
Timothy Hospedales, Antreas Antoniou, Paul Micaelli, and Amos Storkey. Meta-learning in neural
  networks: A survey. IEEE Transactions on Pattern Analysis and Machine Intelligence, 44(9):5149–5169,
  2022. doi: 10.1109/TPAMI.2021.3079209. URL https://arxiv.org/abs/2004.05439.
Lisheng Huang, Chen Yang, Hao Zhou, Huatong Song, Zongchao Chen, Ran Le, Yang Song, Wayne Xin
  Zhao, and Tao Zhang. Evo-Bench: Can Language Models Improve Agent Harness? arXiv preprint
  arXiv:2608.09096, 2026. URL https://arxiv.org/abs/2608.09096.
Dongwei Jiang, Alvin Zhang, Andrew Wang, Nicholas Andrews, and Daniel Khashabi. Feedback friction:
 Llms struggle to fully incorporate external feedback. arXiv preprint arXiv:2506.11930, 2025. URL
 https://arxiv.org/abs/2506.11930.
Omar Khattab, Arnav Singhvi, Paridhi Maheshwari, Zhiyuan Zhang, Keshav Santhanam,
 Sri Vardhamanan A, Saiful Haq, Ashutosh Sharma, Thomas Joshi, Hanna Moazam, Heather
 Miller, Matei Zaharia, and Christopher Potts.  DSPy: Compiling Declarative Language
 Model Calls into State-of-the-Art Pipelines.  In International Conference on Learning
 Representations, 2024.  URL https://proceedings.iclr.cc/paper_files/paper/2024/hash/
 f1cf02ce09757f57c3b93c0db83181e0-Abstract-Conference.html.
Haechan Kim, Yoonho Lee, Gisang Lee, Chelsea Finn, and Kangwook Lee. Whale: A simple recipe for
 joint harness-weight optimization, 2026. URL https://arxiv.org/abs/2609.00196.
Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab, and Chelsea Finn. Meta-
  Harness: End-to-End Optimization of Model Harnesses. arXiv preprint arXiv:2603.28052, 2026. URL
  https://arxiv.org/abs/2603.28052.
Gaotang Li, Bhavana Dalvi Mishra, Zifeng Wang, Jun Yan, Yanfei Chen, Chun-Liang Li, Long T. Le,
 Rujun Han, George Lee, Hanghang Tong, Chen-Yu Lee, and Tomas Pfister. RubricEM: Meta-RL with
 Rubric-guided Policy Decomposition beyond Verifiable Rewards. arXiv preprint arXiv:2605.10899, 2026.
 URL https://arxiv.org/abs/2605.10899.
Minhua Lin, Juncheng Wu, Zijun Wang, Zhan Shi, Yisi Sang, Bing He, Zewen Liu, Tianxin Wei,
 Zongyu Wu, Zhiwei Zhang, Dakuo Wang, Xiang Zhang, Benoit Dumoulin, Cihang Xie, Yuyin Zhou,
 Suhang Wang, and Hanqing Lu. Harness Updating Is Not Harness Benefit: Disentangling Evolution
 Capabilities in Self-Evolving LLM Agents. arXiv preprint arXiv:2605.30621, 2026. URL https:
 //arxiv.org/abs/2605.30621.


                                                     10
Shu Liu, Shubham Agarwal, Monishwaran Maheswaran, Mert Cemri, Zhifei Li, Qiuyang Mang, Ashwin
  Naren, Ethan Boneh, Audrey Cheng, Melissa Z. Pan, Alexander Du, Kurt Keutzer, Alvin Cheung,
  Alexandros G. Dimakis, Koushik Sen, Matei Zaharia, and Ion Stoica. EvoX: Meta-Evolution for
  Automated Discovery. arXiv preprint arXiv:2602.23413, 2026. URL https://arxiv.org/abs/2602.
  23413.
Xinghua Lou, Miguel Lázaro-Gredilla, Antoine Dedieu, Carter Wendelken, Wolfgang Lehrach, and Kevin P.
  Murphy. AutoHarness: improving LLM agents by automatically synthesizing a code harness. arXiv
  preprint arXiv:2603.03329, 2026. URL https://arxiv.org/abs/2603.03329.

Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler Hallinan, Luyu Gao, Sarah Wiegreffe, Uri Alon,
 Nouha Dziri, Shrimai Prabhumoye, Yiming Yang, Shashank Gupta, Bodhisattwa Prasad Majumder,
 Katherine Hermann, Sean Welleck, Amir Yazdanbakhsh, and Peter Clark. Self-Refine: Iterative
 Refinement with Self-Feedback. In Advances in Neural Information Processing Systems, volume 36, pages
 46534–46594, 2023. doi: 10.52202/075280-2019. URL https://proceedings.neurips.cc/paper_
 files/paper/2023/hash/91edff07232fb1b55a505a9e9f6c0ff3-Abstract-Conference.html.

Jun Nie, Yonggang Zhang, Jun Song, Qianshu Cai, Dahai Yu, Yike Guo, Xinmei Tian, and Bo Han.
  TTHE: Test-time harness evolution. arXiv preprint arXiv:2607.08124, 2026. URL https://arxiv.org/
  abs/2607.08124.
Xuying Ning, Dongqi Fu, Tianxin Wei, Hanqing Zeng, Yuanchen Bei, Bingxuan Li, Zihao Li, Qifan Wang,
 Xiang Shen, Yifan Wu, Jiayi Liu, Hong Li, Yinglong Xia, Xiangjun Fan, Hanghang Tong, and Jingrui
 He. EvoHarness-RL: Learning self-evolving runtime harness for long-horizon LLM agents. arXiv preprint
 arXiv:2608.05446, 2026. URL https://arxiv.org/abs/2608.05446.
Ornith. Ornith-1.5: From Self-Scaffolding to Self-Improvement. Ornith Blog, August 2026a. URL
  https://ornith.ai/ornith_1_5.html.

Ornith. Ornith-1.0: Self-Scaffolding LLMs for Agentic Coding. Ornith Blog, June 2026b. URL https:
 //ornith.ai/ornith_1_0.html.
Haebin Seong, Li Yin, Haoran Zhang, and Zhan Shi. The Last Harness You’ll Ever Build. arXiv preprint
  arXiv:2604.21003, 2026. URL https://arxiv.org/abs/2604.21003.
Shuai Shao, Kangning Zhang, Qingyao Li, Shijian Wang, Hao Wang, Wenxiang Jiao, Yuan Lu, Yi Guo,
  Weiwen Liu, and Weinan Zhang. Harness-R1: Learning to Edit Executable Runtime Harnesses from
  Agent Failure Trajectories. arXiv preprint arXiv:2608.02276, 2026. URL https://arxiv.org/abs/
  2608.02276.
Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan
  Zhang, Y. K. Li, Y. Wu, and Daya Guo. DeepSeekMath: Pushing the limits of mathematical reasoning
  in open language models. arXiv preprint arXiv:2402.03300, 2024. URL https://arxiv.org/abs/2402.
  03300.
Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao.
 Reflexion:  language agents with verbal reinforcement learning. In Advances in Neu-
 ral Information Processing Systems, volume 36, pages 8634–8652, 2023.      doi:   10.
 52202/075280-0377.   URL https://proceedings.neurips.cc/paper_files/paper/2023/hash/
 1b44b878bb782e6954cd888628510e90-Abstract-Conference.html.
Zafir Stojanovski, Oliver Stanley, Joe Sharratt, Richard Jones, Abdulhakeem Adefioye, Jean Kaddour, and
  Andreas Köpf. Reasoning Gym: Reasoning Environments for Reinforcement Learning with Verifiable
  Rewards. arXiv preprint arXiv:2505.24760, 2025. URL https://arxiv.org/abs/2505.24760.

Fahim Tajwar, Yiding Jiang, Abitha Thankaraj, Sumaita Sadia Rahman, J Zico Kolter, Jeff Schneider,
  and Ruslan Salakhutdinov. Training a generally curious agent, 2025. URL https://arxiv.org/abs/
  2502.17543.
Hao Tang, Darren Key, and Kevin Ellis. WorldCoder, a Model-Based LLM Agent: Building World Models
  by Writing Code and Interacting with the Environment, 2024. URL https://arxiv.org/abs/2402.
 12275.



                                                  11
Harsh Trivedi, Niranjan Balasubramanian, Tushar Khot, and Ashish Sabharwal. MuSiQue: Multihop
 questions via single-hop question composition. Transactions of the Association for Computational
 Linguistics, 10:539–554, 2022. doi: 10.1162/tacl_a_00475. URL https://aclanthology.org/2022.
 tacl-1.31/.
Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and Anima
 Anandkumar. Voyager: An Open-Ended Embodied Agent with Large Language Models, 2023. URL
 https://arxiv.org/abs/2305.16291.
Wenxiao Wang, Priyatham Kattakinda, and Soheil Feizi. Do Agent Optimizers Compound? A Continual-
 Learning Evaluation on Terminal-Bench 2.0. arXiv preprint arXiv:2607.14004, 2026a. URL https:
 //arxiv.org/abs/2607.14004.
Yike Wang, Huaisheng Zhu, Zhengyu Hu, Yige Yuan, Zhengyu Chen, Shakti Senthil, Hannaneh Hajishirzi,
  Yulia Tsvetkov, Pradeep Dasigi, and Teng Xiao. Rethinking the Evaluation of Harness Evolution for
  Agents. arXiv preprint arXiv:2607.12227, 2026b. URL https://arxiv.org/abs/2607.12227.

John Yang, Carlos Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and
  Ofir Press. SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering. In
  Advances in Neural Information Processing Systems, volume 37, pages 50528–50652, 2024. doi:
  10.52202/079017-1601. URL https://proceedings.neurips.cc/paper_files/paper/2024/hash/
  5a7c947568c1b1328ccc5230172e1e7c-Abstract-Conference.html.

Lu Yang, Zelai Xu, Minyang Xie, Jiaxuan Gao, Zhao Shok, Yu Wang, and Yi Wu. MAGE: Meta-
  Reinforcement Learning for Language Agents toward Strategic Exploration and Exploitation. arXiv
  preprint arXiv:2603.03680, 2026. URL https://arxiv.org/abs/2603.03680.
Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William Cohen, Ruslan Salakhutdinov, and
  Christopher D. Manning. HotpotQA: A dataset for diverse, explainable multi-hop question answering.
  In Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing, pages
  2369–2380, 2018. doi: 10.18653/v1/D18-1259. URL https://aclanthology.org/D18-1259/.
Weizhe Yuan, Richard Yuanzhe Pang, Kyunghyun Cho, Xian Li, Sainbayar Sukhbaatar, Jing Xu, and
 Jason E. Weston. Self-Rewarding Language Models. In Proceedings of the 41st International Conference
 on Machine Learning, volume 235 of Proceedings of Machine Learning Research, pages 57905–57923.
 PMLR, 2024. URL https://proceedings.mlr.press/v235/yuan24d.html.
Ruiqing Yue, Yu Cui, Zhuoyu Sun, Sicheng Pan, Xianhong Xue, Tingyu Li, Ting Li, Wenzhuo Zhu,
 Yi Chen, Yifei Liu, Baohan Huang, Zhe Cui, Haibin Zhang, and Cong Zuo. Ecdysis: Efficient and
 effective training of runtime harnesses for LLM agents. arXiv preprint arXiv:2609.11677, 2026. URL
 https://arxiv.org/abs/2609.11677.

Eric Zelikman, Yuhuai Wu, Jesse Mu, and Noah Goodman. STaR: Bootstrapping Reasoning With
  Reasoning. In Advances in Neural Information Processing Systems, volume 35, pages 15476–15488,
  2022. doi: 10.52202/068431-1126. URL https://proceedings.neurips.cc/paper_files/paper/
  2022/hash/639a9a172c044fbb64175b5fad42e9a5-Abstract-Conference.html.
Eric Zelikman, Eliana Lorch, Lester Mackey, and Adam Tauman Kalai. Self-Taught Optimizer (STOP):
  Recursively Self-Improving Code Generation. In First Conference on Language Modeling, 2024. URL
  https://arxiv.org/abs/2310.02304.
Guanning Zeng, Jiani Wang, Wenjie Ma, Shaofeng Yin, Chenyang Wang, Shichen Liu, Angjoo Kanazawa,
 Wode Ni, Xiuyu Li, Andrea Zanette, and Haiwen Feng. [schema]: Frontier Models with Our Harness
 Achieve ∼99% on ARC-AGI-3 Public. Impossible Research, 2026. URL https://schema-harness.
 github.io/.

Guibin Zhang, Leo Lu, Fangzhou Xie, Kang Zhu, Junhao Wang, Zhifei Xie, Zhaochen Yu, Zihang Liu,
 Zhongxiang Sun, Qiankun Li, Yue Liao, Heng Chang, Xiaobin Hu, Qibing Ren, Wangchunshu Zhou,
 Chuanrui Hu, Yafeng Deng, and Shuicheng Yan. JIT-Agent: Scaling Harness Intelligence via Just-
 in-Time Harness Evolution. arXiv preprint arXiv:2608.25593, 2026a. URL https://arxiv.org/abs/
 2608.25593.




                                                 12
Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, and Jeff Clune. Darwin Godel Machine: Open-
  Ended Evolution of Self-Improving Agents. arXiv preprint arXiv:2505.22954, 2025a. URL https:
  //arxiv.org/abs/2505.22954.

Jiayi Zhang, Jinyu Xiang, Zhaoyang Yu, Fengwei Teng, Xiong-Hui Chen, Jiaqi Chen, Mingchen
  Zhuge, Xin Cheng, Sirui Hong, Jinlin Wang, Bingnan Zheng, Bang Liu, Yuyu Luo, and Chenglin
  Wu. AFlow: Automating Agentic Workflow Generation. In International Conference on Learn-
  ing Representations, 2025b. URL https://proceedings.iclr.cc/paper_files/paper/2025/hash/
  5492ecbce4439401798dcd2c90be94cd-Abstract-Conference.html.

Luan Zhang, Ruochen Zhou, Dandan Song, Zhengyu Chen, Yuhang Tian, Jun Yang, Huipeng Ma, Chenhao
  Li, Guangyuan Feng, Xudong Li, Yizhou Jin, and Yan Xu. HarnessCompass: Guiding Automatic
  Harness Evolution toward Generalizable and Effective Agent Harnesses. arXiv preprint arXiv:2608.01918,
  2026b. URL https://arxiv.org/abs/2608.01918.
Zheyuan Zhang, Zehao Wen, Alvin Zhang, Andrew Wang, Jianwen Xie, Daniel Khashabi, and Tianmin
  Shu. Agentodyssey: Open-ended long-horizon text game generation for test-time continual learning
  agents, 2026c. URL https://arxiv.org/abs/2606.24893.
Zheyuan Zhang, Alvin Zhang, Daniel Khashabi, and Tianmin Shu. Continual learning mechanisms
  compose for long-horizon memorization, 2026d. URL https://arxiv.org/abs/2609.06986.
Runchuan Zhu, Bowen Jiang, Lingrui Mei, Fangkai Yang, Lu Wang, Haoxiang Gao, Fengshuo Bai, Pu Zhao,
  Qingwei Lin, Saravan Rajmohan, and Dongmei Zhang. AdaptFlow: Adaptive Workflow Optimization via
  Meta-Learning. arXiv preprint arXiv:2508.08053, 2025. URL https://arxiv.org/abs/2508.08053.
Adam Zweiger, Jyothish Pari, Han Guo, Ekin Akyürek, Yoon Kim, and Pulkit Agrawal. Self-Adapting
 Language Models. arXiv preprint arXiv:2506.10943, 2025. URL https://arxiv.org/abs/2506.10943.




                                                  13
A    Extended Related Work
Harness optimization and learned editors. Harness optimization improves executable agent pro-
grams through search or learned editing policies. DSPy optimizes modular language-model pipelines, while
AFlow searches over code-based workflows (Khattab et al., 2024; Zhang et al., 2025b). Meta-Harness and
AutoHarness revise harnesses from execution feedback (Lee et al., 2026; Lou et al., 2026), and Ecdysis
aggregates failures across instances to guide repairs (Yue et al., 2026). EvoHarness-RL learns to manage
external belief, progress, and experience state during execution (Ning et al., 2026). WHALE (Kim et al.,
2026) alternates model weight updates with optimization of the harness with a stronger harness proposer,
improving agent performance beyond optimizing a single component alone.

Comparison with contemporary work. Harness-R1, JIT-Agent, and Ornith are contemporary efforts
to learn harness construction or revision. They share our interest in learning from execution outcomes
and differ from our work in training signal, adaptation process, and scope of transfer evaluation (Table 2).

Harness-R1. Shao et al. (2026) train a dedicated editor with GPT-5.5 demonstrations followed by
GRPO, keeping the target agent frozen. Their SFT, RL, validation, and test partitions contain disjoint
instances from the same three benchmarks. They also evaluate patches on instances withheld from
adaptation feedback and transfer the editor to unseen target models. Our transfer evaluation excludes
entire reasoning families from both training stages and tests a HotpotQA-trained policy on MuSiQue and
2WikiMultihopQA. During Harness-R1 training, rewards come from rerunning the batch that supplied the
failure feedback; our scoring questions are disjoint from the feedback questions. Their procedure generates
patches without successive refinement of the same patch, whereas we study repeated revision and training
on successive revision states. Supervised initialization followed by RL is shared with our Reasoning Gym
setting. Our QA proposer starts RL directly from the base proposer, with no teacher-generated revision
demonstrations (Section 5.1).

JIT-Agent. Zhang et al. (2026a) learn task-conditioned harness generation, repair, and evolution within
a four-module protocol. Training combines teacher SFT, execution-based DPO, supervised repair, and
Evo-GDPO, which rewards improvements over archive incumbents while accounting for task performance,
latency, and cost. Its streaming setting also accumulates execution experience to improve subsequent
harnesses. JIT-Agent and our work both study learned adaptation from feedback. JIT-Agent organizes
adaptation around task instances and an expanding harness archive; our revision sequences update a
current harness evaluated across multiple instances within a task family, with transfer measured on families
or benchmarks excluded from training.

Ornith. Ornith-1.0 jointly trains a policy to generate scaffolds and solve tasks using rewards from
solution rollouts (Ornith, 2026b). Ornith-1.5 extends this loop to jointly optimize task generation, harness
generation, and solution rollouts (Ornith, 2026a). These contemporary releases couple improvements in
scaffolding with changes to the task-solving policy. Our training updates only the proposer and keeps the
solver fixed, so harness improvements are evaluated with unchanged solver parameters. At test time, both
models remain fixed while execution feedback guides code revision.

Table 2: Contemporary approaches to learned harness adaptation. Columns give each method’s training signal
and adaptation process. The accompanying text compares their transfer evaluations.

Work              Training                                 Adaptation
Harness-R1        Teacher SFT followed by GRPO           Edit a frozen target agent’s executable harness
                                                         from failure feedback.
JIT-Agent         Teacher SFT, execution-based DPO, su- Generate, repair, and evolve task-conditioned har-
                  pervised repair, and Evo-GDPO          nesses using an expanding archive.
Ornith            Joint RL for scaffolding and solving; Improve harness generation together with the task-
                  Ornith-1.5 also trains task generation solving policy.
Harness
Learning          SFT then RL on Reasoning Gym; direct Revise a current harness with a fixed solver; study
                  RL on QA                             transfer and repeated adaptation.




                                                    14
Meta-learning. Meta-learning uses experience across tasks to improve adaptation to new tasks
(Hospedales et al., 2022). MAML learns an initialization for gradient-based adaptation (Finn et al.,
2017), while RL2 encodes a reinforcement learning algorithm in a recurrent policy (Duan et al., 2016).
AdaptFlow learns a shared workflow initialization through language-guided updates (Zhu et al., 2025).
The Last Harness proposes an outer loop over harness-evolution blueprints (Seong et al., 2026), and
EvoX jointly evolves solutions and their search strategies (Liu et al., 2026). Meta-RL methods also
learn to use interaction histories and reflections (Yang et al., 2026), convert rubric-based judgments into
reusable guidance (Li et al., 2026), or train LLMs on diverse interaction trajectories to learn transferable
exploration strategies, enabling adaptation to unseen tasks through environmental feedback in context
without further parameter updates (Tajwar et al., 2025). Our proposer maps a harness and execution
feedback to a code revision. Training uses immediate revision rewards as a greedy surrogate for final
harness quality (Section 4.3).

Self-improvement. Self-improvement methods use feedback to update outputs, memory, code, or
model parameters. Self-Refine revises model outputs (Madaan et al., 2023), and Reflexion stores verbal
reflections for later attempts (Shinn et al., 2023). Feedback can also fail to sustain improvement (Jiang
et al., 2025). STOP improves the program that proposes code changes (Zelikman et al., 2024), and the
Darwin Gödel Machine evolves agent code through a candidate archive (Zhang et al., 2025a). TTHE
adapts harnesses from unlabeled execution traces with fixed model parameters (Nie et al., 2026).
     Other self-improvement methods update model parameters from self-generated training signals. STaR
trains on generated rationales yielding correct answers (Zelikman et al., 2022), and Self-Rewarding
Language Models construct training preferences from model-generated rewards (Yuan et al., 2024). SEAL
learns to generate fine-tuning data and update directives (Zweiger et al., 2025), while SIA combines
harness and model-weight updates (Hebbar et al., 2026). Harness learning trains a separate proposer from
revision outcomes with a fixed solver. At test time, both models remain frozen, and graded development
feedback guides harness edits.

Evaluation of harness evolution. Harness evaluation accounts for solver capability, feedback, and
search budgets. Wang et al. (2026b) examine benchmark overfitting under matched feedback and
inference budgets, while Lin et al. (2026) distinguish generating useful updates from benefiting from them.
HarnessCompass studies transfer through constrained edits and richer feedback (Zhang et al., 2026b),
and Evo-Bench evaluates evolution across held-out task suites (Huang et al., 2026). Continual-learning
evaluations test whether gains persist as tasks arrive (Wang et al., 2026a). Our experiments fix the solver
within each benchmark, separate development feedback from held-out scoring, and report average proposal
scores, best-of-eight scores, and successive-revision performance. Evaluations across benchmarks and on
families excluded from both training phases test transfer of the learned adaptation procedure.

Continual learning agents. Continual learning agents must acquire knowledge and skills from ongoing
interaction while retaining useful experience. AgentOdyssey evaluates these abilities through procedurally
generated, long-horizon text games, with diagnostics for exploration, world knowledge, and episodic
memory (Zhang et al., 2026c). Methods address this challenge at both the parameter and program levels.
For parametric memory, Zhang et al. (2026d) show that composing generative replay, self-distillation, and
weight regularization with merged LoRA improves retention across sequential fine-tuning tasks. At the
program level, Voyager accumulates reusable executable skills (Wang et al., 2023), while WorldCoder
and Schema construct and revise executable world models from interaction feedback to support planning
(Tang et al., 2024; Zeng et al., 2026). Harness learning complements these directions by learning how to
revise the program that organizes model calls and tool use, with model parameters fixed at test time.

B     Reasoning Gym Training and Evaluation
B.1    Evaluation protocol
We evaluate revision on training and unseen families, with canonical and format-varied questions (Table 3).
Each family has disjoint development and held-out sets. We use development instances for feedback and
harness selection, and held-out instances, which remain hidden from the proposer, measure performance.
    Single-step evaluation samples independent revisions of the seed harness from a fixed report. Multistep
evaluation revises the best harness retained so far using its development report. At round t, the input


                                                    15
Table 3: Reasoning Gym evaluation settings. Instance counts, proposal counts, and revision rounds are per task
family.

                            Setting                                        Value
                            Development instances                             25
                            Held-out instances                                75
                            Independent proposals, single-step                 8
                            Revision rounds, multistep                         5
                            Proposals per revision round                       1
                            Maximum generation attempts per proposal           3
                            Response budget per attempt (tokens)          32,768



xt contains the task description, the retained harness h⋆t−1 , and its report on Qdev . Applying an edit
yt ∼ πθ (· | xt ) produces a candidate h′t , which we retain only if its development score improves,
                                      (
                                       h′t ,     if J(h′t ; Qdev ) > J(h⋆t−1 ; Qdev ),
                                h⋆t =                                                                (7)
                                       h⋆t−1 , otherwise.

Methods share the seed harness and initial report within each comparison. Each subsequent round
uses fresh feedback from the retained harness, whose held-out score we measure after every round.
Appendices E.1 and E.2 give the revision template, execution report, and branch instruction.
     We score every proposal, including zero-scoring harnesses, and exclude the seed from proposal counts.
Edits are parsed only from the final answer, and a rejected edit receives error feedback and may be retried
within the attempt budget. Failed edits and declared no-change proposals retain the parent score. For
single-step revision we report mean and best-of-eight held-out scores, and for multistep revision the score
of the development-selected harness (Tables 9 and 13). Table 10 separates failed edits from zero-scoring
harnesses, and Appendix C.1 examines sensitivity to the treatment of failed edits.
     Unseen families exclude all SFT and RL families. Table 9 reports every evaluated family, its training
exposure, and exclusions from the main figures. The main figures exclude five unseen families that
both the 4B proposers and the teacher find hard to address with an algorithmic harness: knight_swap,
letter_jumble, modulo_grid, sokoban, and ab (marked †). Over all 26 unseen families, mean scores are
0.282 for Base, 0.415 for SFT, 0.528 for Single-step RL, and 0.501 for the teacher.
    The seed harness calls the solver once and extracts its answer. The fixed tool-loop baseline supplies
Python execution for up to five turns and is shared across families. The teacher uses the same revision
and scoring protocol and the same feedback reports.
    Single-step figures include the seed baseline. Multistep curves plot retained-harness scores (Eq. (7)),
and the multistep columns of Table 16 report the best proposal over rounds; the two scores differ by at
most 0.002 in any family mean. Figure 4 compares both protocols on the shared unseen families, and
Tables 9 and 14 give per-family results. Aggregate uncertainty is one standard error across families,
computed after averaging repeated runs within each family, and per-family shading gives the range across
runs.

Scope of revision comparisons. Single-step and multistep evaluation differ in proposal budget and
prompting. Independent proposals use a branch instruction and regenerate the seed report. Sequential
revisions share a fixed initial report and then use feedback from retained harnesses. Our comparisons of
successive and independent revision do not isolate the contribution of feedback, because the protocols also
differ in parent harness and candidate selection. Appendix C.2 details the Reasoning Gym family subsets,
and Appendix D.4 describes the corresponding QA comparison and proposal budgets.
     Composition experiments compare standard prompts with prompts augmented by a helper-tool
directive (Appendix E.3). Structural composition means that a harness integrates helpers into the solver’s
tool loop, and functional composition additionally requires a helper to contribute to the answer. Table 17
reports the audit counts.

B.2   SFT corpus and training
SFT uses first-round teacher revisions on the task families in Table 4, keeping those that improve seed
performance and pass execution checks.


                                                     16
Table 4: Task families used for SFT and RL on Reasoning Gym. The unseen-family evaluation excludes every
family used in either phase.

      Phase    Families
      SFT      advanced_geometry,     binary_alternation,       bitwise_arithmetic,      boxnet,
               calendar_arithmetic,   color_cube_rotation,     count_bits,   countdown,    dice,
               fraction_simplification, jugs, knights_knaves, largest_island, maze, mini_sudoku,
               prime_factorization, products, simple_equations, syllogism, tower_of_hanoi,
               tsumego
      RL       codeio, maze, rotten_oranges, simple_geometry, tower_of_hanoi



     Each collection context gives the teacher the seed’s development score, outcome counts, and failed
questions with trace excerpts, and the teacher independently revises a Python harness that exposes
solve(model, question). We execute each applied edit on the same set in a guarded sandbox. Accepted
examples preserve completions verbatim, including reasoning, edits, and change manifests. Table 5 gives
the collection budgets and corpus size. Each collection run samples eight first-round teacher proposals
and retains one to six of them. Some collection runs add a directive asking the teacher to give the solver
a Python execution tool; SFT training prompts omit this directive. Under the structural audit taxonomy
(Appendix C.4), 207 of the 432 examples (48%) are interpreter loops.
     To enter the corpus, a candidate must satisfy J(h′ ; Qdev ) ≥ max{J(h0 ; Qdev ) + 0.08, 0.40} and pass
screens for answer echoing, duplicate code, and output-interface violations. Claude Opus 5 reviewers
re-execute surviving candidates on development, held-out, and format-varied questions and inspect them
for oracle access, memorization, and grader exploitation. No held-out question text enters the corpus.
      Four-fold family-disjoint cross-validation over all 432 examples selects the duration of LoRA training.
We then train on the full corpus for that duration and merge the adapters into the base model. Table 5
lists the optimization settings.

Limitations of supervised data. Our Reasoning Gym SFT corpus contains only first-round revisions
from a single teacher and is concentrated in interpreter loops and direct algorithmic solutions. Some
collection runs also use explicit directives to encourage tool use. This supervision may limit the range
of revision strategies learned during SFT, particularly for improving harnesses over successive rounds.
Appendix F discusses stronger supervision and alternative initializations.

                           Table 5: Supervised data collection and training settings.

 Setting                                         Value
  Data collection
 Teacher                                         Qwen3.6-35B-A3B
 Development instances per context               25 (16 generated for largest_island and tsumego)
 Failed examples in the report                   Up to 8, with question text and trace excerpts
 Teacher proposals per context                   8
 Retained examples                               432
  Optimization
 Adapter                                         LoRA, rank 32 and scaling parameter 32
 Target modules                                  All attention and MLP projections, including gated-delta-net
                                                 projections
 Context length                                  32,768 tokens
 Learning rate and schedule                      10−4 , cosine decay, 10% warmup
 Batch size and accumulation                     1 example, 4 accumulation steps
 Duration selection                              Median best epoch from 4-fold cross-validation with disjoint
                                                 families
 Final training duration                         Approximately 2.9 epochs




                                                         17
B.3   Single-step RL
Single-step RL uses a fixed pool of contexts pairing a task family, parent harness, and execution report.
Feedback and reward instances share a family and use disjoint seeds. Table 6 lists contexts built from the
seed and stronger parent harnesses.

             Table 6: Single-step RL context pool. Training contexts by family and parent harness.

                          Family                Seed parent    Stronger parent    Total
                          tower_of_hanoi                100                 100     200
                          codeio                        100                 100     200
                          rotten_oranges                100                   0     100
                          simple_geometry               100                   0     100
                          maze                           40                   0      40
                          Total                         440                 200     640


     The task-score term in Eq. (6) is mean grader credit on the scoring set, including partial credit. The
validity reward is
                          vi = 0.05 1[yi parses] + 0.10 1[h′i ̸= ⊥] + 0.15 ρrun (h′i ),                  (8)
where ρrun is the fraction of scoring trials that complete. With unit task-score weight, a harness that
completes every trial but answers incorrectly earns 0.30. Failed edits earn only accrued validity credit.
We execute and score the parent for no-change responses.
     We sample revisions asynchronously with vLLM, apply each edit, execute the harness with the
frozen solver, and compute task and validity rewards. Each sampled batch receives one policy update
with group-normalized advantages and a loss averaged over response tokens. Table 7 gives the sampling,
optimization, and execution settings.

      Table 7: Single-step RL settings. Solver execution settings are shared between training and evaluation.

 Setting                                               Value
   Proposer sampling and optimization
 Initialization                                       SFT checkpoint
 Candidates per context (G)                           8
 Contexts per update                                  40
 Learning rate                                        10−6
 Updates per sampled batch                            1
 Training duration                                    1 epoch over 640 contexts, 16 updates
 KL penalty / entropy bonus                           None / none
 Sampling temperature                                 0.6
 Prompt / response budgets                            12,288 / 16,384 tokens
 Reported checkpoint                                  Update 10
  Harness execution
 Solver                                               Frozen Qwen3.5-4B, non-thinking
 Solver temperature                                   0.7
 Solver response allowance                            Minimum configured budget of 32,768 tokens
 Scoring instances per context                        25, with partial credit
 Timeout per scoring trial                            300 seconds


     Single-step RL denotes the checkpoint selected at update 10; rows marked later use update 16.
Appendix C.3 reports additional training configurations with changes to the composition directive,
training pool, and reward terms.

B.4   Multistep RL
Multistep RL on Reasoning Gym trains in two offline phases, each with the immediate-reward update
of Section 4.3, and refreshes the revision states between them (Table 8). Each revision receives the full
response budget.



                                                        18
      Each state’s report comes from rescoring its harness on 25 canonical development questions and
lists outcome counts and up to eight failing instances. The proposer receives the report, parent, task
description, and revision instruction. All candidates share the context’s scoring questions.

                                           Table 8: Offline training on successive revision states.

 Stage                                     Procedure
 Initialization                            Start from the reported Single-step RL checkpoint (update 10).
 First phase                               Train for 9 updates on 62 stored parent harnesses with room for improvement.
 State refresh                             Advance each parent to its best sampled revision when it improves by at least 0.01,
                                           rescore all states on the same 25 development questions, and keep states at least 0.10
                                           below their family’s best score.
 Second phase                              Train for 15 updates on 246 states that pass the same filter, most drawn from earlier
                                           revision runs. The final checkpoint is reported as Multistep RL.


     The later-round-state experiment (Appendix C.3) trains on a fixed mixture of contexts from SFT
revision runs. Multistep RL and the later-round-state run share the inference protocol in Appendix B.1.
On HotpotQA, Multistep RL generates its training states online (Section 4.3).

B.5                      Training curves
Figure 8 shows reward and rollout outcomes for single-step RL, with one unsmoothed point per GRPO
update. Appendix C.3 reports the additional training configurations and their evaluation results.


                               (a)                                                                    (b)
                                                                                                1.0

                         0.6




    Reward / pass rate                                                       Rollout fraction
                         0.4
                                                                                                0.5


                         0.2



                         0.0                                                                    0.0
                               1     5             10              16                                 1         5               10                 16
                                         GRPO step                                                                   GRPO step

                                            Total reward                                                    Ran successfully         Load error
                                            Solver pass rate                                                All trials failed        Parse error
                                                                                                            Static rejection         Patch error

Figure 8: Reasoning Gym RL training. (a) Mean reward with one standard error, task score, and the validity-reward
baseline. The open circle marks the reported checkpoint. (b) Rollout outcomes. The large variance comes from the prompt
distribution, since a batch may mix tasks from different families. Training settings are in Appendix B.3.




C                 Additional Reasoning Gym Results and Analyses
Methods and proposal accounting follow Appendix B. Single-step RL denotes checkpoint 10 unless specified
otherwise. Table 15 defines additional training configurations, and Appendix C.4 defines composition
rewards.
    Each caption states whether its scores are held-out scores or the development scores used for selection.
Missing scores appear as –, and blank cells denote evaluations that were not run.


                                                                        19
  C.1                              Single-step results
  Figure 9 groups single-step results by training exposure, and Table 9 reports every evaluated family,
  including those excluded from the main comparison. The mean score measures average proposal quality,
  the best-of-eight score measures performance with candidate selection, and the fixed tool-loop harness
  serves as a common baseline. On the 27 families with teacher results in the 28-family comparison, mean
  scores are 0.600 for Single-step RL and 0.567 for the teacher.

                                        SFT RL    SFT+RL                     OOD                                   OOD (21)
                                 1.00




heldout-75 score (all 8 slots)
                                 0.75


                                 0.50


                                 0.25


                                 0.00
                                              color cube
                                                                                                                   SFT


                                                                                                                         Single-step RL   Teacher (35B)
                                                                                                            Base
                                             countdown
                                         rotten oranges
                                               geometry
                                                    maze
                                                   hanoi
                                                  arc 1d
                                             basic arith.
                                                  caesar
                                            circuit logic
                                        complex arith.
                                          count primes
                                                   emoji
                                              family rel.
                                               anagrams
                                           leg counting
                                           palindromes
                                        poly. equations
                                             poly. mult.
                                               power fn.
                                          shortest path
                                                 sudoku

                                         Base     SFT      Single-step RL        Teacher (35B)   seed harness        best-of-8

  Figure 9: Single-step revision by training exposure. Bars give mean held-out scores over eight proposals, and black
  marks give the teacher. In the OOD summary panel, circles mark best-of-eight scores, the dashed line marks the seed, and
  error bars show one standard error across families. Table 9 lists every family and marks those excluded from the main
  comparison.


       Table 10 counts failed edits and zero-scoring harnesses over all attempted proposals, including unusable
  edits. An applied edit can receive no task credit, so a zero score alone does not establish that the code is
  invalid.

  Sensitivity to failed-edit scoring. Table 11 compares retaining the parent score, assigning zero, and
  excluding failed edits on eleven format-varied families and nineteen unseen families, which differ from
  the main comparison sets. Single-step RL exceeds the teacher on unseen families under all three rules.
  Excluding zero-scoring harnesses conditions the metric on success and can reverse this comparison, so our
  main results include zeros. On this nineteen-family evaluation, 30 of the teacher’s 152 proposals score
  zero, compared with 19 for Single-step RL.




                                                                            20
Table 9: Single-step revision by task family. Entries report mean / best-of-eight scores across all eight attempted
proposals on 75 held-out instances per family, and Tool loop gives the score of the fixed tool-loop harness. Single-step
RL uses the selected checkpoint at update 10, later is update 16, and Teacher is the 35B model. Families marked † are
excluded from the 28-family comparison (Appendix B.1). Teacher averages cover 32 families overall and 27 in the 28-family
comparison.

                                                                                 Single-step Single-step
  Family                        Exposure Tool loop              Base      SFT        RL      RL (later)      Teacher
  color_cube_rotation       SFT                   0.75 0.19 / 0.80 0.75 / 0.84   0.60 / 0.84   0.76 / 0.82 0.32 / 1.00
  countdown                 SFT                   0.55 0.30 / 0.62 0.42 / 0.68   0.38 / 0.70   0.55 / 0.66 0.28 / 1.00
  codeio                    RL                    0.32 0.24 / 0.29 0.17 / 0.29   0.27 / 0.34   0.30 / 0.36           –
  rotten_oranges            RL                    0.45 0.39 / 1.00 0.21 / 0.44   0.45 / 1.00   0.44 / 1.00 1.00 / 1.00
  simple_geometry           RL                    0.53 0.40 / 0.68 0.34 / 0.56   0.48 / 0.58   0.55 / 0.57 0.83 / 1.00
  maze                      SFT+RL                0.95 0.05 / 0.36 0.68 / 0.93   0.86 / 0.95   0.87 / 0.97 0.97 / 0.99
  tower_of_hanoi            SFT+RL                0.24 0.04 / 0.15 0.09 / 0.28   0.32 / 0.40   0.29 / 0.39 0.14 / 0.37
  ab†                       OOD                   0.39 0.08 / 0.47 0.28 / 0.56   0.16 / 0.43   0.33 / 0.52 0.21 / 1.00
  arc_1d                    OOD                   0.79 0.46 / 0.81 0.73 / 0.85   0.63 / 0.81   0.76 / 0.81 0.71 / 0.81
  basic_arithmetic          OOD                   0.91 0.12 / 0.32 0.67 / 0.93   0.88 / 0.93   0.70 / 0.95 0.87 / 1.00
  caesar_cipher             OOD                   0.97 0.17 / 0.55 0.24 / 0.91   0.59 / 0.99   0.68 / 0.98 0.69 / 0.96
  circuit_logic             OOD                   0.13 0.21 / 0.57 0.12 / 0.25   0.31 / 0.77   0.28 / 0.77 0.47 / 0.68
  complex_arithmetic        OOD                   1.00 0.23 / 0.79 0.88 / 1.00   0.86 / 1.00   0.96 / 1.00 0.77 / 0.97
  count_primes              OOD                   0.99 0.59 / 0.69 0.61 / 0.99   0.99 / 1.00   0.80 / 1.00 0.76 / 1.00
  emoji_mystery             OOD                   0.66 0.34 / 1.00 0.59 / 1.00   0.73 / 1.00   0.77 / 1.00 0.75 / 1.00
  family_relationships      OOD                   0.75 0.35 / 0.63 0.48 / 0.75   0.70 / 0.80   0.59 / 0.81 0.62 / 0.83
  group_anagrams            OOD                   0.91 0.08 / 0.63 0.27 / 0.85   0.63 / 0.95   0.69 / 0.92 0.16 / 1.00
  knight_swap†              OOD                   0.01 0.18 / 0.53 0.00 / 0.02   0.08 / 0.49   0.05 / 0.32 0.24 / 0.53
  leg_counting              OOD                   0.44 0.04 / 0.12 0.23 / 0.56   0.43 / 0.57   0.55 / 0.60 0.18 / 0.37
  letter_jumble†            OOD                   0.29 0.38 / 0.57 0.23 / 0.31   0.34 / 0.41   0.34 / 0.44 0.48 / 0.65
  mahjong_puzzle            OOD                   0.49 0.34 / 0.80 0.41 / 0.72   0.48 / 0.81   0.50 / 0.68 0.47 / 0.83
  modulo_grid†              OOD                   0.01 0.02 / 0.07 0.02 / 0.05   0.02 / 0.04   0.03 / 0.05 0.14 / 0.92
  n_queens                  OOD                   0.43 0.01 / 0.11 0.22 / 0.41   0.26 / 0.51   0.41 / 0.52 0.48 / 1.00
  palindrome_partitioning   OOD                   0.43 0.00 / 0.00 0.32 / 1.00   0.15 / 0.49   0.27 / 0.76 0.47 / 1.00
  polynomial_equations      OOD                   0.90 0.48 / 0.97 0.49 / 0.97   0.86 / 1.00   0.70 / 0.99 0.53 / 0.99
  polynomial_multiplication OOD                   0.85 0.35 / 1.00 0.75 / 0.96   0.83 / 0.92   0.75 / 0.91 0.72 / 1.00
  power_function            OOD                   0.76 0.60 / 0.80 0.69 / 0.80   0.58 / 0.80   0.74 / 0.79 0.74 / 0.84
  propositional_logic       OOD                   0.18 0.07 / 0.23 0.14 / 0.24   0.14 / 0.23   0.13 / 0.20 0.05 / 0.23
  puzzle24                  OOD                   0.84 0.93 / 0.95 0.95 / 0.99   0.94 / 0.99   0.90 / 0.99 0.94 / 0.97
  shortest_path             OOD                   0.15 0.06 / 0.31 0.15 / 0.35   0.30 / 0.88   0.28 / 0.44 0.35 / 0.35
  sokoban†                  OOD                   0.00 0.03 / 0.20 0.01 / 0.04   0.03 / 0.12   0.03 / 0.08 0.17 / 0.68
  sudoku                    OOD                   0.88 0.42 / 1.00 0.48 / 0.96   0.94 / 1.00   0.67 / 1.00 0.70 / 1.00
  zebra_puzzles             OOD                   0.97 0.81 / 1.00 0.82 / 1.00   0.85 / 0.99   0.81 / 1.00 0.34 / 1.00
  mean, all 33                                    0.57 0.27 / 0.58 0.41 / 0.65   0.52 / 0.72   0.53 / 0.71 0.52 / 0.84
  mean, 28 families                               0.65 0.29 / 0.61 0.46 / 0.73   0.59 / 0.79   0.60 / 0.78 0.57 / 0.86
  mean, 21 OOD families                           0.69 0.32 / 0.63 0.49 / 0.78   0.62 / 0.83   0.62 / 0.81 0.56 / 0.85
  mean, 27 teacher families                       0.66 0.30 / 0.63 0.47 / 0.75   0.60 / 0.81   0.61 / 0.80 0.57 / 0.86




                                                           21
Table 10: Proposal validity by evaluation set. Each method attempts eight proposals per family. A failed edit yields
no scorable harness (Appendix B.1), and a zero-scoring harness has a recorded score of zero on 25 development instances.
The combined rate is the number of failed edits plus zero-scoring harnesses, divided by attempted proposals. The canonical,
format-varied, and unseen (OOD) sets contain 15, 12, and 5 families, respectively.

                                                                                           Zero-scoring Combined
               Evaluation set   Method                     Attempted       Failed edits     harnesses     rate
               Canonical        Base                                120              1                45         38%
                                SFT                                 120              0                27         23%
                                Single-step RL                      120              0                18         15%
                                Single-step RL (later)              120              0                14         12%
               Format-varied    Base                                 96              4                29         34%
                                SFT                                  96              0                21         22%
                                Single-step RL                       96              0                 6          6%
                                Single-step RL (later)               96              0                 8          8%
               OOD              Base                                 40              0                15         38%
                                SFT                                  40              1                13         35%
                                Single-step RL                       40              0                 3          8%
                                Single-step RL (later)               40              0                 3          8%




Table 11: Sensitivity to failed-edit scoring. Columns give held-out mean scores when a failed edit keeps the seed score
(Seed), scores zero (Zero), or is excluded (Applied). No edit counts proposals that produce no revised harness. Each family
has eight proposals.

                                            Format-varied (11 families)                   Unseen (19 families)
              Method                     No edit    Seed     Zero     Applied     No edit     Seed    Zero    Applied
              Base                              0   0.254 0.254           0.254           5   0.304   0.274    0.304
              SFT                               0   0.415 0.415           0.415           0   0.400   0.400    0.400
              Single-step RL                    0   0.576 0.576           0.576           0   0.501   0.501    0.501
              Single-step RL (later)            0   0.551 0.551           0.551           1   0.526   0.519    0.525
              Multistep RL                                                                1   0.534   0.528    0.535
              Composition-prompt RL
              (update 10)                       0   0.526    0.526        0.526           1   0.496   0.491    0.493
              Harder-task RL
              (update 14)                       0 0.600 0.600             0.600           0 0.561 0.561        0.561
              Teacher (35B)                     0 0.551 0.551             0.551           4 0.471 0.447        0.472
All methods receive the same feedback reports. Format-varied results for Base, SFT, and Single-step RL come from the
main evaluation run; other rows come from separate evaluation runs. Scoring rules are compared within each row. Blank
cells denote evaluations that were not run.




                                                              22
C.2              Multistep results
Each question format covers 24 families under the revision and promotion protocol in Appendix B.1.
Twelve original families are supplemented with twelve families excluded from the main proposers’ SFT
and RL training. The additional families were selected partly by their earlier mean single-step scores
(Table 12).

   Table 12: Selection of additional multistep evaluation families. The criteria use the earlier single-step results.

  Selection group                          Criteria
  First six families                       Single-step RL outperforms SFT, which outperforms Base; the best of eight RL
                                           proposals reaches the fixed tool-loop baseline; the seed leaves room for improvement.
  Remaining six                            The performance-ordering requirement is relaxed to both trained proposers out-
                                           performing Base.


    The canonical and format-varied sets use different family lists (Table 14). Figure 4 uses the 15 unseen
families shared with the single-step comparison. We average repeated runs within each family before
computing aggregate scores and standard errors. Each additional family has one run per method.
     All three trained proposers finish above Base on the expanded held-out sets, with similar canonical
scores and the highest format-varied score from Single-step RL (Table 13). Figure 10 separates seen and
unseen families across revision rounds.

Table 13: Held-out performance after five revisions. Mean over 24 families per question format. Gains over Base are
paired within families and reported as mean ± one standard error.

                                                                Canonical                   Format-varied
                                   Method             Score      Gain over Base       Score        Gain over Base
                                   Base               0.593                            0.498
                                   SFT                0.698       0.105 ± 0.030        0.688        0.189 ± 0.058
                                   Single-step RL     0.699       0.106 ± 0.044        0.725        0.226 ± 0.051
                                   Multistep RL       0.701       0.109 ± 0.038        0.649        0.150 ± 0.051




                                           Base       SFT            Single-step RL         Multistep RL        Seed


                           (a) Canonical              (b) Canonical                   (c) Format-varied                 (d) Format-varied
                           in-domain (5)                OOD (19)                        in-domain (7)                       OOD (17)
                 1.0



Held-out score
                 0.8
                 0.6
                 0.4
                 0.2
                 0.0
                       0   1   2   3   4   5      0   1     2    3     4    5     0     1      2    3   4   5       0     1   2   3   4     5

                                                                 Revision round
Figure 10: Held-out performance over revision rounds. Each point scores the harness that development-set selection
retains after that round. Panels split families by question format and training exposure, with family counts in parentheses.
A revision run keeps the seed until it promotes a proposal, and diamonds mark the seed score averaged over runs in each
question format. Bands show one standard error across families, computed after averaging repeated runs within each family.


    Table 14 reports development scores after rounds 1 and 5. On caesar_cipher, the ordering of
SFT and Single-step RL reverses between canonical and format-varied questions. Figure 11 shows the
family-level revision curves across the original and additional families in both formats.



                                                                           23
Table 14: Multistep revision by task family: canonical questions. Columns r1 and r5 score the harness retained
after rounds 1 and 5 on 25 development instances per family. All methods start from the same seed, so the Seed column is
shared. Exposure labels follow Table 9. Families below the dividing line form the additional evaluation set (Appendix C.2)
and have one run per method. Scores for the other families average repeated runs within each family. The format-varied
results continue in the next panel.

Family                        Exposure     Seed         Base           SFT           Single-step RL       Multistep RL
                                                      r1     r5      r1    r5        r1            r5     r1          r5
basic_arithmetic              OOD           0.49    0.56   0.58    0.49    0.92    0.49          0.87    0.79        0.91
bf                            OOD           0.00    0.00   0.00    0.04    0.04    0.00          0.00    0.00        0.04
color_cube_rotation           SFT           0.17    0.29   0.33    0.80    0.88    0.80          0.80    0.71        0.82
count_primes                  OOD           0.16    0.16   1.00    1.00    1.00    0.96          1.00    0.97        0.97
countdown                     SFT           0.57    0.57   0.57    0.57    0.72    0.57          0.60    0.67        0.68
cryptarithm                   OOD           0.47    0.47   0.52    0.47    0.47    0.47          0.49    0.48        0.48
maze                          SFT+RL        0.08    0.08   0.64    0.96    1.00    0.64          0.88    0.84        0.97
products                      SFT           0.48    1.00   1.00    0.92    1.00    1.00          1.00    1.00        1.00
propositional_logic           OOD           0.16    0.16   0.16    0.16    0.16    0.16          0.16    0.16        0.17
rotten_oranges                RL            0.20    0.20   0.44    0.20    0.56    1.00          1.00    0.48        0.55
sudoku                        OOD           0.65    0.65   0.65    0.92    0.92    0.96          1.00    0.95        0.99
word_ladder                   OOD           0.06    0.06   0.06    0.06    0.06    0.10          0.10    0.07        0.07
ab                            OOD           0.48    0.64   0.64    0.48    0.56    0.48          0.48    0.48        0.48
arc_1d                        OOD           0.72    0.72   0.80    0.80    0.80    0.72          0.72    0.84        0.88
caesar_cipher                 OOD           0.00    0.00   0.64    0.16    0.88    0.00          0.07    0.88        1.00
complex_arithmetic            OOD           0.69    0.81   1.00    1.00    1.00    1.00          1.00    1.00        1.00
emoji_mystery                 OOD           0.01    0.01   1.00    1.00    1.00    1.00          1.00    0.84        0.84
family_relationships          OOD           0.52    0.52   0.56    0.72    0.72    0.68          0.80    0.56        0.72
group_anagrams                OOD           0.56    0.56   0.56    0.56    0.56    0.56          0.96    0.96        0.96
leg_counting                  OOD           0.52    0.52   0.52    0.56    0.56    0.52          0.52    0.52        0.52
mahjong_puzzle                OOD           0.76    0.76   0.80    0.76    0.76    0.76          0.76    0.76        0.76
n_queens                      OOD           0.80    0.80   0.80    0.80    0.80    0.80          0.80    0.80        0.80
palindrome_partitioning       OOD           0.16    0.16   0.16    0.24    0.60    0.20          0.60    0.16        0.88
polynomial_multiplication     OOD           0.80    0.80   0.80    0.84    0.96    0.80          1.00    0.88        1.00
mean                                        0.40    0.44   0.59    0.61    0.71    0.61          0.69    0.66        0.73



Table 14: Multistep revision by task family: format-varied questions (continued). Columns and evaluation
protocol match the canonical panel. Families below the dividing line form the additional evaluation set.

Family                        Exposure     Seed         Base           SFT           Single-step RL       Multistep RL
                                                      r1     r5      r1    r5        r1            r5     r1          r5
basic_arithmetic              OOD           0.43    0.43   0.43    0.80    0.93    0.84          0.92    0.58        0.86
codeio                        RL            0.28    0.28   0.28    0.33    0.35    0.29          0.40    0.31        0.38
color_cube_rotation           SFT           0.25    0.25   0.41    0.45    0.84    0.70          0.74    0.70        0.74
count_primes                  OOD           0.08    0.68   0.72    0.32    0.94    0.87          0.98    0.96        0.96
countdown                     SFT           0.54    0.54   0.73    0.61    0.65    0.63          0.70    0.54        0.69
maze                          SFT+RL        0.04    0.04   0.12    0.94    0.94    0.80          0.92    0.91        1.00
propositional_logic           OOD           0.17    0.22   0.22    0.17    0.17    0.17          0.17    0.17        0.17
rotten_oranges                RL            0.28    0.28   0.44    0.68    0.72    0.94          0.94    0.40        0.46
simple_geometry               RL            0.04    0.25   0.32    0.36    0.58    0.56          0.58    0.59        0.64
sudoku                        OOD           0.65    0.65   0.89    0.92    0.98    1.00          1.00    0.96        1.00
tower_of_hanoi                SFT+RL        0.10    0.10   0.10    0.11    0.30    0.22          0.38    0.35        0.46
word_ladder                   OOD           0.01    0.11   0.11    0.06    0.09    0.01          0.05    0.01        0.06
ab                            OOD           0.64    0.64   0.64    0.64    0.72    0.64          0.64    0.64        0.64
arc_1d                        OOD           0.72    0.72   0.84    0.72    0.76    0.72          0.72    0.72        0.84
caesar_cipher                 OOD           0.00    0.59   0.63    0.88    0.88    0.96          1.00    1.00        1.00
complex_arithmetic            OOD           0.80    0.80   0.80    0.85    1.00    0.80          1.00    1.00        1.00
emoji_mystery                 OOD           0.01    1.00   1.00    0.01    0.84    1.00          1.00    0.84        0.84
family_relationships          OOD           0.48    0.48   0.48    0.48    0.76    0.68          0.80    0.84        0.84
group_anagrams                OOD           0.56    0.56   0.56    0.56    0.56    0.88          0.96    0.88        0.96
leg_counting                  OOD           0.52    0.52   0.52    0.52    0.56    0.52          0.72    0.56        0.56
mahjong_puzzle                OOD           0.80    0.80   0.80    0.80    0.80    0.80          0.80    0.80        0.80
n_queens                      OOD           0.80    0.80   0.80    0.80    0.80    0.80          0.80    0.80        0.80
palindrome_partitioning       OOD           0.20    0.20   0.20    0.20    1.00    0.64          0.64    0.28        0.28
polynomial_multiplication     OOD           0.72    0.72   0.84    0.72    1.00    1.00          1.00    0.92        0.96
mean                                        0.38    0.49   0.54    0.54    0.72    0.69          0.74    0.66        0.71




                                                           24
                                                                     Base       SFT        Single-step RL       Multistep RL             Seed
                                                   Basic                                                            Color cube
                                                arithmetic                            BF                             rotation                       Count primes
                                  1.0




                                  0.5




                                  0.0




Retained harness score (dev-25)
                                            Countdown                            Cryptarithm                          Maze                              Products
                                  1.0




                                  0.5




                                  0.0

                                            Propositional
                                                logic                           Rotten oranges                       Sudoku                         Word ladder
                                  1.0




                                  0.5




                                  0.0
                                        0   1     2   3      4   5          0   1     2   3   4     5       0   1     2   3      4   5          0   1    2   3     4   5

                                                                                          Revision round

Figure 11: Development scores by family over revision rounds. (a) Original families, canonical questions. Curves
track the harness retained after each revision; diamonds mark the seed. Parts (b)–(d) continue on the following pages.




                                                                                               25
                                                                 Base       SFT        Single-step RL        Multistep RL        Seed
                                                                                                                                                Complex
                                                 AB                             ARC-1D                       Caesar cipher                      arithmetic
                                  1.0




                                  0.5




                                  0.0

                                                                               Family




Retained harness score (dev-25)
                                            Emoji mystery                   relationships                   Group anagrams                  Leg counting
                                  1.0




                                  0.5




                                  0.0

                                                                                                              Palindrome                     Polynomial
                                            Mahjong puzzle                      n-queens                      partitioning                  multiplication
                                  1.0




                                  0.5




                                  0.0
                                        0    1   2   3   4   5          0   1     2   3    4     5      0    1   2   3   4   5          0   1     2   3      4   5

                                                                                      Revision round

Figure 11: Development scores by family (continued). (b) Additional families, canonical questions. These families
were selected as described in Appendix C.2 and have one run per method.




                                                                                            26
                                                                      Base       SFT        Single-step RL        Multistep RL            Seed
                                                    Basic                                                            Color cube
                                                 arithmetic                          CodeIO                           rotation                       Count primes
                                  1.0




                                  0.5




                                  0.0

                                                                                                                 Propositional




Retained harness score (dev-25)
                                              Countdown                                Maze                          logic                           Rotten oranges
                                  1.0




                                  0.5




                                  0.0


                                            Simple geometry                          Sudoku                      Tower of hanoi                       Word ladder
                                  1.0




                                  0.5




                                  0.0
                                        0    1     2   3      4   5          0   1     2   3   4     5       0   1     2   3      4   5          0   1   2   3   4    5

                                                                                           Revision round

Figure 11: Development scores by family (continued). (c) Original families, format-varied questions. Shading shows
the minimum-to-maximum range across repeated runs within each family.




                                                                                                27
                                                                 Base       SFT        Single-step RL        Multistep RL        Seed
                                                                                                                                                Complex
                                                 AB                             ARC-1D                       Caesar cipher                      arithmetic
                                  1.0




                                  0.5




                                  0.0

                                                                               Family




Retained harness score (dev-25)
                                            Emoji mystery                   relationships                   Group anagrams                  Leg counting
                                  1.0




                                  0.5




                                  0.0

                                                                                                              Palindrome                     Polynomial
                                            Mahjong puzzle                      n-queens                      partitioning                  multiplication
                                  1.0




                                  0.5




                                  0.0
                                        0    1   2   3   4   5          0   1     2   3    4     5      0    1   2   3   4   5          0   1     2   3      4   5

                                                                                      Revision round

Figure 11: Development scores by family (continued). (d) Additional families, format-varied questions, with one run
per method and family. Axes and method colors match parts (a)–(c).




                                                                                            28
C.3    Training variants
Composition-prompt RL requests helper tools, while harder-task training changes the training pool and
reward (Table 15). Both start from SFT and use G = 8, a learning rate of 10−6 , and no KL penalty, as in
the main run. Because data, prompts, and reward terms can change together across configurations, each
comparison measures the effect of the full configuration.

Table 15: Additional training configurations. Both variants use 20 contexts per update, compared with 40 in the
main RL run.

 Setting                  Composition-prompt RL                           Harder-task RL
 Training pool            600 contexts combining low-scoring cases from   694 contexts from seven families listed below
                          the single-step RL pool (Appendix B.3) with
                          additional data; includes 100 maze and 100
                          sokoban contexts
 Prompt                   Helper-composition directive                    Canonical questions without a composition
                                                                          directive
 Reward                   Eq. (6)                                         Eq. (9), with revised validity terms and a
                                                                          structural-composition bonus
 Training updates         16                                              14
 Evaluated checkpoints    10 and 16                                       14
The harder-task pool contains sokoban, modulo_grid, ab, leg_counting, rotten_oranges, codeio, and simple_geometry.
Prompt texts appear in Appendix E.3.


     Composition-prompt RL produces fewer structurally composed harnesses at the later checkpoint,
decreasing from 12 to 7 among 40 probe draws as the mean score increases slightly (Table 17). The score
increase suggests that task reward can favor interpreter loops even when the prompt requests helper tools.
    The harder-task pool contains families with room to improve over the fixed tool-loop harness and low
expected scores for constant answers. Its reward includes a structural-composition bonus,

                          rhard = 0.05 1[loaded] + 0.10 ρrun + J(h′ ; Q) + 0.15 C(h′ ),                              (9)

where Q is the scoring set, ρrun is the fraction of trials that complete, and C(h′ ) indicates whether the
harness passes the structural composition screen. No recorded rollout passes the screen. The run therefore
measures the combined effect of the harder pool and revised validity terms, with no reward from the
composition bonus.
     Harder-task RL scores above both evaluation runs of Single-step RL on the format-varied families
(0.600 versus 0.576 and 0.506; Table 16), and composition-prompt RL exceeds the main run at its update-
16 checkpoint (0.599). Harder-task RL finishes below Single-step RL after repeated revision on both
development formats. Its nineteen-family evaluation includes training families and therefore measures a
mixture of seen and unseen tasks.

Later-round training states. A separate run uses a fixed pool of 465 contexts from SFT revision
sequences, comprising 240 first-round contexts, 155 later-round contexts, and 70 from revision runs that
remain at the seed. Training starts from SFT, follows Appendix B.3, and runs for 22 updates; we evaluate
checkpoint 16. The multistep run in Appendix B.4 refreshes states between phases.
    The checkpoint reaches a round-five development score of 0.615, compared with 0.660 for Single-step
RL, a paired difference of −0.045 ± 0.048 across twelve families. Gains over rounds 2 through 5 are similar,
providing no evidence that the fixed later-round states improve repeated revision.

C.4    Harness composition
We audit generated harnesses for two properties: structural composition, where helpers are integrated
into the solver’s tool loop, and functional composition, where a helper contributes to the answer. Table 17
reports both rates by evaluation group.
    On the eleven-family format-varied set, the composition directive increases the composition-prompt
model’s score but lowers Single-step RL’s score (Table 18). In five-family probes, the composition-reward
checkpoints also score lower with the directive.




                                                          29
Table 16: Training variants under single-step and multistep evaluation. Single-step columns average all eight
proposals on 75 held-out instances per family. Round 5 columns report the best proposal over five rounds on 25 development
instances per family, using the original twelve-family sets.

                                                   Single-step (75 held-out)        Round 5 (25 development)
                   Method                      Format-varied       19-family set    Canonical     Format-varied
                   Base                                                     0.304        0.496            0.398
                   SFT                                   0.463              0.400        0.645            0.625
                   Single-step RL                        0.506              0.501        0.660            0.649
                   Single-step RL (later)                                   0.526
                   Multistep RL                                             0.534        0.637            0.618
                   Composition-prompt RL
                   (update 10)                           0.526              0.496
                   Composition-prompt RL
                   (update 16)                           0.599
                   Harder-task RL
                   (update 14)                    0.600 / 0.595             0.561        0.640            0.643
                   Teacher (35B)                          0.551             0.471
Single-step format-varied results cover eleven families and use the same feedback reports as the main single-step comparison.
SFT and Single-step RL values in this column come from a second evaluation run; the main run gives 0.415 and 0.576
(Table 11). Replicate scores are separated by a slash. The nineteen-family set includes families used in harder-task training.
Blank cells were not evaluated.

                         Table 17: Harness composition by prompt and training setting.

Method                                     n               Structural                Functional           Most common class
 Unseen families, without a directive
SFT                                       39                           0                     0            Interpreter loop (30)
Single-step RL                            40                           0                     0            Interpreter loop (31)
 Unseen families, composition directive
SFT                                       24                           11                    4            Tool loop + helper (12)
Single-step RL                            32                           12                    3            Interpreter loop (17)
Composition-prompt RL
(update 10, without directive)            32                           0                     0            Interpreter loop (29)
Composition-prompt RL
(update 10)                               32                           7                     5            Interpreter loop (24)
 Composition-prompt RL, checkpoint probes with the directive
Composition-prompt RL
(update 10)                           40                     12                              6            Interpreter loop (27)
Composition-prompt RL
(update 16)                           40                      7                              3            Interpreter loop (33)
 Composition directive, comparison across training stages
Base                                    38                              0                    0            Algorithm (21)
SFT                                     40                             18                    5            Tool loop + helper (19)
Single-step RL                          40                             15                    5            Interpreter loop (22)
 Guarded directive, helper with solver fallback
SFT                                        40                          0                     0            Algorithm (40)
Single-step RL                             40                          0                     0            Algorithm (39)
Composition-prompt RL
(update 10)                                40                          0                     0            Algorithm (40)
Composition-prompt RL
(update 16)                                40                          0                     0            Algorithm (39)
n counts audited harnesses generated from development feedback. Structural and Functional count harnesses meeting the
criteria in Appendix B.1. Parentheses give counts for the most common class. Groups are separate evaluations, so counts are
comparable within groups. Where specified, evaluations use the helper-composition directive. The guarded directive requests
a helper with a solver fallback.

Table 18: Held-out scores with and without the composition directive. Scores average eight proposals per family
over eleven format-varied families, each evaluated on 75 held-out instances. All methods receive the same feedback reports,
and all 88 proposals in each condition have recorded scores.

                            Method                          Without directive          With directive
                            Single-step RL                                   0.506                0.461
                            Composition-prompt RL
                            (update 10)                                      0.526                0.559



                                                                  30
     A guarded directive requesting a deterministic helper with a solver fallback produces direct algorithmic
solutions in 158 of 160 draws. No draw meets the structural or functional composition criteria (Table 17).
Directive versions are specified in Appendix E.3.

Composition rewards. We compare tool-use and combined-reward variants, both initialized from SFT
and trained on the composition-prompt pool with the task-specific helper directive. Each checkpoint
is probed on five families with and without the directive, with eight proposals per family. A separate
twelve-family evaluation measures repeated revision.
     The added reward combines structural composition with a proxy for successful tool use. Let F (h′ )
average each scoring trial’s task score multiplied by an indicator that a tool result reaches the solver, with
F (h′ ) = 0 unless the structural screen passes. The reward is

                                 rcomp (h, y) = r(h, y) + wf F (h′ ) + ws C(h′ ),                          (10)

where C(h′ ) is the structural indicator in Eq. (9). The tool-use reward uses (wf , ws ) = (0.3, 0); the
combined reward uses (1.0, 0.15). The audit assesses the helper’s contribution to the answer separately
from the reward proxy.
    Under the tool-use reward, composed tool loops decline from 25 of 40 draws at initialization to one at
checkpoint 14. At checkpoint 12, the combined reward retains 16 of 40 composed loops, but its round-five
development score remains below Single-step RL (Table 19). These probes do not isolate the effects of the
reward terms.

Table 19: Repeated revision after composition-reward training. Round-five development scores on twelve canonical
families, using the selection protocol in Appendix B.1 and 25 development instances per family.

                             Method               Checkpoint        Round-five score
                             SFT                  Initialization               0.645
                             Single-step RL       10                           0.660
                             Tool-use reward      14                           0.624
                             Combined reward      12                           0.624
                             Combined reward      20                           0.630


     Helper outputs reaching the solver in successful trials remain less common, and composed harnesses
score below interpreter loops sampled during the same updates.
     The checkpoint-12 inspection identifies parsing, tool communication, and answer extraction failures
around correct helpers, including breadth-first search for maze, backtracking for sudoku, and a primality
sieve for count_primes (Table 20).

       Table 20: Observed failures in composed harnesses. Examples from the checkpoint-12 inspection.

 Component                  Observed failure                          Consequence
 Question parsing           The parser misses the goal marker.        Questions are routed to a fallback model
                                                                      call.
 Answer extraction          The harness returns an unsolved grid.     The submitted answer is incomplete.
 Tool communication         A tool message is malformed.              The tool interaction cannot execute.



D     Multi-Hop QA Training and Evaluation
D.1    Datasets and retrieval
HotpotQA provides in-domain evaluation using 5.23 million Wikipedia abstracts from its full-wiki corpus.
We sample disjoint sets of 2,000 training, 500 development, and 300 held-out test questions from its
training split.
    MuSiQue and 2WikiMultihopQA provide out-of-domain evaluation. We pool all supplied support
and distractor paragraphs from their development splits (20 per question for MuSiQue-Ans and 10 for
2WikiMultihopQA) and deduplicate them by title and text. We partition each development split into


                                                       31
disjoint development and held-out test sets, stratified by hop count for MuSiQue and question type for
2WikiMultihopQA. Table 21 lists the corpora and question counts. Development and test questions are
disjoint from each other and from the 2,000-question training pool.
     HotpotQA answers are compared by normalized exact match (lower-casing and removal of punctuation,
articles, and extra whitespace). On MuSiQue and 2WikiMultihopQA, a prediction is also correct if it
matches one of the gold answer’s listed aliases, following the official 2WikiMultihopQA script.

          Table 21: Multi-hop QA evaluation data. Retrieval corpora and question pools per benchmark.

Benchmark             Retrieval corpus                          Dev pool    Test   Split source
HotpotQA              5.23M Wikipedia abstracts (full-wiki)           500    300   train split, disjoint subsets
MuSiQue               21,100 paragraphs pooled from the dev           500    299   dev split, hop-stratified
                      questions
2WikiMultihopQA       54,957 paragraphs pooled from the dev           500    300   dev split, type-stratified
                      questions



D.2     RL training
On HotpotQA, RL starts from the base proposer without an SFT stage and generates its training contexts
online. For each context, we run the parent harness with traces on six feedback questions Qfb . The
report lists the solver and retrieval calls, the final answer, whether it matches the gold answer, and which
gold supporting documents were retrieved or missed. Each context also fixes 64 scoring questions Qscore
on which all G = 8 candidates are scored. Both sets come from the 2,000-question training pool, and
each context’s draw is seeded by its index. The proposer receives the parent harness, the report, and
the revision instruction, and answers with a short diagnosis followed by one Python code block, without
mutation hints.
      The reward is exact match on the scoring questions plus a validity bonus,
                                      (
                                        J(h′i ; Qscore ) + 0.1 h′i ̸= ⊥
                                 ri =                                                                       (11)
                                        0                      otherwise,

where h′i ̸= ⊥ requires that the response contains a code block that parses, defines run, has at most 200
lines, and completes the scoring run. Questions on which the harness raises an exception or exceeds its
call budgets count as incorrect inside J, so there is no separate partial-completion term.

Single-step RL. Every context uses the seed harness as parent with its own feedback and scoring draw.
The pool holds 320 contexts, consumed once in 80 updates of four contexts each. We report the checkpoint
after the final update as Single-step RL.

Multistep RL. Parents come from 32 revision runs that the evolving policy advances, so the training
states come from successive revisions. Each run starts at the seed harness, and contexts are ordered by
run, so each run is visited once every eight updates. When a run is revisited, the candidate from its
previous context with the highest exact match on the scoring questions becomes the new parent, following
the best-of-eight rule used at inference. A run keeps its parent if none of the eight candidates executes.
Ten visits per run give 320 contexts and 80 updates per phase. The two policies share every other setting
(Table 22), so the comparison isolates the source of the parent harness.

D.3     Multistep evaluation
All three benchmarks use the same two-hop retrieve-and-summarize seed. Each proposer performs four
independent revision runs of T = 10 rounds from this seed. In each round, each run draws six feedback
questions from the development pool and executes its current harness on them with traces. The report
lists traces, answer correctness, gold answers, and retrieved or missed supporting documents (Appendix
E.2). Sixty-four scoring questions from the same pool, disjoint from all feedback questions of the round,
are shared by the four runs. Development questions can recur across rounds, while feedback and scoring
questions remain disjoint within each round. Each run samples G = 8 revisions and advances to the


                                                      32
Table 22: RL settings on multi-hop QA. Single-step and Multistep RL share all settings unless noted. Training and
evaluation use the same solver execution settings.

 Setting                                              Value
  Contexts
 Parent harness                                       Seed (Single-step); state of a revision run advanced by the
                                                      policy (Multistep)
 Feedback / scoring questions                         6 / 64, disjoint, from a 2,000-question training pool
 Revision runs × depth (Multistep)                    32 × 10; commit by best-of-8 scoring exact match
 Contexts per phase                                   320
   Proposer sampling and optimization
 Initialization                                       Base Qwen3-4B, thinking enabled (no SFT)
 Candidates per context (G)                           8
 Contexts per update                                  4
 Learning rate                                        10−6
 Updates per sampled batch                            1 (clip ratio 0.2, token-mean loss)
 Training duration                                    Single-step: 80 updates; Multistep: 80 updates
 KL penalty / entropy bonus                           KL-to-reference loss, coefficient 10−3 / none
 Sampling temperature, top-p                          1.0, 1.0
 Prompt / response budgets                            10,240 / 8,192 tokens
 Reported checkpoint                                  Single-step: update 80; Multistep: update 80
  Harness execution
 Solver                                               Frozen Qwen3-8B, non-thinking
 Solver temperature, top-p, top-k                     0.6, 0.95, 20
 Solver response allowance                            2,048 tokens (16,384-token context)
 Retrieval                                            BM25 over 5.23M Wikipedia abstracts
 Call budgets per question                            12 solver calls, 12 retrievals
 Timeout                                              120 s per solver call; 900 s per scoring run



candidate with the highest scoring exact match, even when it scores below its parent. The Reasoning
Gym protocol retains a candidate only when it improves the development score (Appendix B.1).
     A revision whose code does not parse, does not define run, exceeds 200 lines, or fails its scoring run
scores zero, and a run keeps its harness only if all eight revisions fail. After each round, we score the four
current harnesses on the full test set and report their mean. Dashed curves in the first three panels of
Figure 5 show the highest held-out score reached across all four runs up to each round. Random draws
are seeded per round, so every proposer, including Base, sees the same feedback and scoring questions in
the same round.

Sampling and execution. The proposer samples with temperature 1.0 and thinking enabled, with a
response budget of 10,240 tokens. Base is the untrained Qwen3-4B under the same settings. Harnesses
execute with the solver settings of Table 22. A scoring run is limited to 600 seconds and a test run to
1,800 seconds. The solver has a budget of 12 calls, and every retrieval returns at most 20 passages.

D.4    Single-step evaluation
Proposal generation and scoring. For each dataset and RL checkpoint, we generate 80 independent
proposals from the seed harness, using the round-one reports of the four revision runs and 20 samples
per report. The pool size matches the 80 proposals that one revision run consumes in ten rounds. Each
proposal receives the seed code and its execution feedback, produces one revised harness, and is scored by
exact match on the held-out test set listed in Table 21. Edits that fail to parse or compile receive zero.
Identical programs share one execution, and all 80 proposals contribute to the reported statistics.
     Table 23 reports the unselected mean, the fraction strictly exceeding the seed, and the failed-edit rate.
Oracle@8 is the expected maximum held-out score among eight proposals sampled uniformly without
replacement from the 80. Best-of-80 is the maximum over the entire pool. Both oracle statistics select
candidates by held-out score, so they describe the quality of the generated proposals and do not correspond
to a deployable selection rule.




                                                       33
                        BM25 retrieval        Solver call          Added or changed by the proposer                       Summary passed forward

            (a) Seed harness                 (b) Evidence rewiring                              (c) Third retrieval hop            (d) Verification branch
                Question                            Question                                           Question                             Question


             Search: question                   Search: question                                    Search: question                    Search: question


           Summarize passages                  Summarize passages                                 Summarize passages                   Summarize passages


             Write next query                   Write next query         passages                   Write next query                    Write next query


summary       Search: query                       Search: query                                      Search: query                        Search: query


                                                                                    summaries
           Summarize passages                 Answer from passages                                Summarize passages                       Draft answer
                                                                                                                                          from passages

          Answer from summaries                     Answer                                          Write next query
                                                                                                                                          Draft appears
                                                                                                                                          in passages?
                 Answer                                                                              Search: query                                 no
                                                                                                                                       Search: draft answer
                                                                                                Answer from summaries                                           yes
                                                                                                  and new passages
                                                                                                                                          Answer from
                                                                                                                                          new passages
                                                                                                        Answer
                                                                                                                                             Answer

Figure 12: Seed QA harness and three edits from adopted RL harnesses (abridged). Red outlines mark additions
and changes. (a) The seed retrieves twice and answers from solver summaries. (b) The answering call reads both hops’
retrieved passages. (c) A third retrieval hop precedes answering. (d) The harness accepts a draft answer only if it appears in
the retrieved passages. Otherwise the draft becomes a retrieval query, and the solver answers from the new passages.

Table 23: Independent single-step QA revision. Each row summarizes 80 proposals. The >seed column gives the
fraction of proposals scoring strictly above the seed, and Failed gives the failed-edit rate. Oracle@8 and best-of-80 select on
held-out scores.

Dataset                           Training                   Seed              Mean                   Oracle@8            Best-of-80          >seed           Failed
HotpotQA                          Single-step RL            0.3900          0.4105                        0.5399              0.5800         71.3%             1.3%
                                  Multistep RL              0.3900          0.4131                        0.5209              0.5833         77.5%             1.3%
MuSiQue                           Single-step RL            0.1438          0.1467                        0.2126              0.2408         58.8%             5.0%
                                  Multistep RL              0.1438          0.1551                        0.2034              0.2408         67.5%             2.5%
2WikiMultihopQA                   Single-step RL            0.2500          0.3090                        0.4746              0.5200         67.5%             1.3%
                                  Multistep RL              0.2500          0.2748                        0.4374              0.5433         58.8%             0.0%



Comparison with successive revision. Figure 5 compares these scores with the mean final score of
four ten-round revision runs, whose selection uses only the scoring questions. Triangles show the highest
held-out score reached across all ten rounds and four runs. Each run samples 80 candidates, matching
the independent pool’s proposal count, while the four-run mean and best-run score use 320 proposals in
total. The best-run score is therefore not a matched-budget comparison with the best of 80 independent
revisions. The two evaluations also distribute feedback differently. Independent proposals share four seed
reports, and successive revision obtains feedback on intermediate harnesses. Seed performance is measured
separately for the independent and successive evaluations; horizontal dashed lines in the bar panels show
the independent-evaluation baseline.




                                                                             34
E     Implementation Details
E.1   Structured harness revision
The following schematic excerpt describes the revision interface. It is not the complete production prompt.
The proposer receives the task family and configuration, the current harness source and development
score, and an execution report. It is asked to diagnose observed failures, make a targeted change without
hard-coding answers, and preserve the harness entry point.
  Revision input and output
  Task family and configuration: <TASK_DESCRIPTION>
  Current harness and score: <PARENT_HARNESS_AND_DEV_SCORE>
  Execution feedback: <REPORT>

  Propose a targeted revision as SEARCH/REPLACE edits against the current source.
  Explain the change and identify the failures it is expected to fix and any likely regressions.

    Edits must match the current source and parse as a revised harness. The response includes a change
manifest describing the edits and predicted effects; an unchanged harness must be declared as such. Invalid
responses receive parsing or validation feedback and may be retried within the attempt budget in Table 3.

E.2   Execution feedback
For Reasoning Gym, the report provides development-set scores and instance outcomes, failed-example
trace excerpts, changes since earlier revisions, and the retained harness’s revision history. Independent
proposals share the same parent and report. Their branch instruction directs different proposals toward
distinct failure mechanisms, while successive revision obtains new feedback from the retained harness
(Appendix B.1). This distinction matters when comparing proposal budgets and adaptation over rounds.
    Successive-state training supplies up to K passing and K failing examples, each with the question,
harness answer, expected answer, and outcome (Appendix B.4). Multi-hop QA supplies six development
questions per revision run, with execution traces, answer correctness, gold answers, and retrieved or missed
supporting documents (Appendix D).

E.3   Composition directives
Composition experiments compare the standard revision request with one that additionally asks for a
reusable computational helper integrated into the solver’s tool loop. A more restrictive variant requests
task-specific helpers instead of a generic code interpreter, along with checks of the resulting answer. These
directives describe the desired harness structure; the structural and functional audits in Appendix C.4
measure what the proposals actually achieve. The study’s different training configurations and reward
terms are specified in Table 15 and Eq. (10).




                                                     35
F    Limitations and Future Work
Teacher capability and proposer initialization. Our Reasoning Gym supervision is limited to
the harness designs produced by a single 35B teacher. Stronger teachers could provide more diverse
harness designs and multistep revision demonstrations, potentially better preparing the proposer for
subsequent multistep RL. Another direction is to start RL from a model with prior training in harness
design and revision. Our QA experiments already use direct RL without teacher demonstrations. Whether
an initialization with more knowledge of harness design improves exploration and transfer remains an
open question.

Agentic training of the proposer. Current training uses prescribed revision prompts and externally
generated execution reports. The proposer does not choose its own code-inspection or execution steps
before submitting a revision. Future work could train the proposer inside a tool-using harness, allowing
it to inspect code, run targeted tests, compare candidate designs, and revise them using the resulting
observations. This would extend training from producing edits to choosing how to investigate and improve
a harness, and could help explore designs that are difficult to elicit through prompt directives alone.

Joint training and longer-horizon tasks. We keep the solver fixed during training, so our experiments
do not examine whether learning to generate harnesses and learning to use them can reinforce each other.
Concurrent work such as Ornith jointly trains scaffold generation and task solving (Ornith, 2026b;a).
An extension of harness learning could jointly optimize the proposer and solver while retaining the goal
of generalizable adaptation. A key question is whether this training yields revision skills that transfer
to unseen task families and remain useful as the solver changes, particularly on tasks requiring longer
sequences of tool use and intermediate decisions.




                                                   36

