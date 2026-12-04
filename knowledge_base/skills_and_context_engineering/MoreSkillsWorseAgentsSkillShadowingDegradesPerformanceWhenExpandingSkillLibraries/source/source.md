# More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries
Source: https://arxiv.org/abs/2605.24050v2
Kind: pdf
Fetched: 2026-10-19T09:08:06.460571+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                              More Skills, Worse Agents? Skill Shadowing
                                         Degrades Performance When Expanding Skill Libraries

                                                                       Hongwen Song, Song (Vinson) Wei∗




arXiv:2605.24050v2 [cs.SE] 23 Jun 2026
                                                                                       Databricks Inc.




                                                                                          Abstract
                                                       Skill libraries allow LLM agents to load task-specific instructions on demand, letting
                                                non-expert users solve domain-specific tasks through natural language without knowing
                                                which skills exist or how they work. However, performance degrades as libraries grow—by
                                                up to 21% when scaling from a small set of helpful skills to a 202-skill library. In this work,
                                                we formulate this performance degradation as the pass rate drop between loading a library
                                                of known-helpful skills and the full library. Moreover, we propose to decompose the pass
                                                rate drop by conditioning on the skill(s) invocation—which skills the agent selects during
                                                a trajectory—into two effects: skill shadowing, where the agent selects wrong skills more
                                                often as the library expands, and context overhead, where the enlarged context degrades
                                                execution even when selection is correct. We derive upper bounds on both effects to
                                                characterize their magnitudes of impacts to the pass rate drop. Our empirical estimates
                                                of the effects and their upper bounds both show that the skill shadowing effect grows
                                                with library size and significantly contributes to the performance degradation, whereas
                                                the context overhead effect remains small and indistinguishable from zero. This observed
                                                asymmetry establishes that the skill selection failure, not the enlarged context, is the
                                                primary bottleneck when expanding the skill libraries.

                                         Keywords: Agent skills, Agent degradation, Skill libraries, Skill selection, Skill shadowing, Context
                                         overhead.




                                           ∗
                                               Author correspondence to Song Wei, e-mail: vinson.wei@databricks.com


                                                                                              1
1    Introduction
LLM agents are increasingly extended not only by adding tool calls but also by loading
skills—self-contained packages of instructions, scripts, and reference documents that inject
domain expertise into the agent’s context [Xu and Yan, 2026]. The abstraction has rapidly
become an industry standard: Anthropic shipped Agent Skills for Claude and released
the specification as an open format, with partner-built skills from Atlassian, Stripe, and
Figma entering a curated directory [Zhang et al., 2025]; OpenAI adopted the same SKILL.md
convention for Codex shortly after [OpenAI, 2025]. The appeal is compositional: practitioners
assemble dozens of skills into a single agent, and foundational systems demonstrated that
capability libraries can be composed and selected at scale through language-based interfaces—
Voyager [Wang et al., 2023] incrementally builds a skill library retrieved by embedding
similarity, while HuggingGPT [Shen et al., 2023] selects among thousands of expert models
using their natural-language descriptions. The premise is that a user can describe a task
in plain language (“check why this customer’s cluster is slow”) and the agent autonomously
selects the right skill, without the user knowing which skills exist or how they work. In our
experiments, a 202-skill library cuts this premise short: pass rate drops by 21%, averaged
across both models.
    Yet most prior work evaluates skills one at a time: how to author a skill, retrieve one, or
measure its marginal contribution over a no-skill baseline [Qin et al., 2024b, Patil et al., 2024,
Hao et al., 2023]. Evidence from the more mature tool-use literature suggests this single-skill
view is dangerously incomplete. Tool selection accuracy drops from above 90% with fewer
than 30 candidates to 13.6% with 11,100 [Gan and Sun, 2025], and in-context selection “could
completely fail” with numerous options [Hao et al., 2023]. Skills amplify these failure modes:
they rely on natural-language descriptions with broader, more overlapping scope than typed
tool schemas, and a wrong skill injects plausible but incorrect reasoning into the agent’s
context where it is treated as authoritative [Xu and Yan, 2026]—whereas a wrong tool call
is more likely to produce a detectable error (type mismatch, missing parameter, API error
code) due to its structured schema.
    Motivations. Despite growing awareness—recent work has documented degradation
under progressively realistic skill settings [Liu et al., 2026] and shown that compressing
skill content can yield a “less-is-more” effect [Gao et al., 2026]. As shown in Figure 1, we
evaluate on SkillsBench [Li et al., 2026] and observe monotonic pass rate drop when we load
progressively larger skill libraries compared to only loading known-helpful skills (i.e., oracle
skills). Our leading hypothesis is that certain skills in the library shadow the oracle skill. For
example:




                                                2
  In the mario-coin-counting task, the library includes a skill named
  video-frame-extraction, whose description superficially matches the query
  better than the provided helpful skill. As a result, the agent invokes this wrong one in
  ALL 26 trajectories.

    However, no prior work has formalized the library-induced degradation, nor has tried to
decompose it into separable causal mechanisms through controlled experimentation. The
challenge is that an agent trajectory—from receiving the task query, through skill selection and
invocation, to producing a final output—is largely a black box: we observe the task outcome
but not the intermediate decisions that produced it. Without observing full intermediate
states, we cannot attribute degradation to specific failure mechanisms.




Figure 1: Pass-rate drop when expanding from oracle skills to larger libraries, averaged across
38 (task, model) pairs, with 95% percentile-bootstrap CI.

    Contributions. We propose to use skill invocations as one such observable intermediate
state. We formalize the trajectory structure to define invocation patterns, which enables
an exact decomposition of library-induced degradation into two separable effects—skill
shadowing and context overhead —with upper bounds derived on each individual effect
(§3). Our experiments show that skill shadowing dominates, accounting for up to 68% of
degradation and serving as the only statistically significant effect, while context overhead
yields consistently reasonable but insignificant point estimates, remaining indistinguishable
from noise (§4).




                                               3
2     Formulation
We study skill-augmented agents—LLM agents that select and load task-specific instruction
sets from a shared library. Unlike tool-augmented agents [Qin et al., 2024a, Schick et al.,
2023], where invoking a tool executes code and returns a computed result, invoking a skill
injects instructional text into the agent’s context window; the agent then drives task execution
itself using base tools, guided by the injected instructions.


2.1    Skill-Augmented Agents
Definition 1 (Skill). A skill is a triple Si = (ni , di , bi ) consisting of a name ni , a natural-
language description di , and a body bi (the full instructions and examples that guide task
execution). The pair (ni , di ) is the skill’s interface—the only information visible to the agent
at selection time. The body bi is withheld until the skill is invoked.
Definition 2 (Skill library). A skill library is a finite set S = {S1 , . . . , Sℓ }.
    Our formulation adapts the agentic-skill tuple of Jiang et al. [2026], who define a skill by its
applicability condition, policy, termination condition, and callable interface. Context-injection
skills delegate execution entirely to the host agent, so the applicability condition, policy, and
termination condition reduce to properties of the agent rather than the skill; What remains
is the callable interface (our (ni , di )) and the instructional payload (our bi ).
Definition 3 (Agent). An agent Aθ is a large language model with parameters θ that, at
each turn, selects an action conditioned on the current observation, prior interaction history,
task q, and the skill description {(ni , di )}ℓi=1 . An action is one of: a skill invocation Skill(ni ),
a base-tool call (e.g., file read, shell command), or a termination signal.
Definition 4 (Agent context). The agent context is the complete input the agent receives
before acting:
                     C(q, S) = q, D(S) , D(S) = {(ni , di )}ℓi=1 .                   (1)
                                       

The agent context is fully determined by the task and library, and is the only input that
varies across experiments (§4).
    This adapts the controller formulation of Qin et al. [2024a], who decompose the LLM’s
decision as pθ (at | xt , Ht , q) over perceiver output xt , history Ht , and query q. In our
setting, the perceiver output is replaced by the skill description D(S), and the history Ht is
unobservable—we treat the trajectory as a black box from which only the invocation set I
and the final output are recorded.


2.2    Formalization of the Trajectory
Definition 5 (Task). A task is a triple T = (q, r, v) consisting of a query q (a natural-
language description of the objective), a reference solution r (a known-correct implementation

                                                   4
that demonstrates solvability), and a verifier v (a deterministic test suite of independently
evaluable subtasks).

    This follows the task structure of Li et al. [2026], simplified by folding the environment
into v. The agent observes only q; both r and v are withheld. Since each task is uniquely
identified by its query, we index by q for brevity throughout. Given T = (q, r, v) and S, a
trajectory proceeds in three phases:
    Phase 1: Context loading. The agent receives q and D(S). Skill bodies are withheld.
    Phase 2: Skill invocation to fulfill the task query. The agent acts for a bounded
number of turns (or time). At each turn, it emits an action: 2-(1) If the action is Skill(ni ),
the body bi is appended to the agent’s context (i.e., skill invocation); 2-(2) If the action is a
base-tool call, the system executes it and returns the result.
    The agent may invoke multiple skills during a single trajectory. Let I ⊆ S denote the set
of distinct skills invoked during the trajectory. The intermediate actions, observations, and
internal context accumulated during Phase 2 are difficult to observe. We observe only the
agent context C(q, S), the invocation set I, and the final output evaluated by v.
    Phase 3: Output. The trajectory terminates when the agent signals completion or
reaches the turn (or time) limit. The agent produces a final artifact (e.g., modified files,
generated code) and the trajectory ends.


2.3    Output Verification
The verifier v, external to the agent trajectory, evaluates the final environment state; the
agent cannot observe or interact with v. We define the task completion random variable

                         #{passed subtasks verified by v}  1
                  Tq =                                   ∈ 0, m , . . . , 1 .                (2)
                                       m
The binary pass rate is the probability that all subtasks pass:

                               p(q, Aθ , S) = Pr[Tq = 1 | q, Aθ , S] .                       (3)

The fractional pass rate is:

                                 p̄(q, Aθ , S) = E[Tq | q, Aθ , S] .                         (4)

When m = 1, Tq ∈ {0, 1} and the two metrics coincide. Since the agent Aθ is fixed throughout
our experiments, we write p(q, S) for brevity.




                                                 5
3      Library-Induced Degradation: Decomposition and Up-
       per Bounds
We formalize the two degradation mechanisms studied in this paper. Skill shadowing occurs
when distractor skills displace oracle skills during selection, reducing the probability that the
agent invokes a correct skill despite one being available. Context overhead occurs when the
enlarged agent context degrades execution quality even when the agent selects correctly. We
define oracle and distractor skills, classify trajectories by their invocation pattern, and derive
an exact decomposition of the pass-rate drop into these two effects.

Definition 6 (Oracle skill set). For a task q and a skill-delta threshold τ > 0, the oracle
skill set is the subset of skills whose marginal contribution over the no-skill baseline meets or
exceeds τ :
                           S ⋆ (q) = {Si ∈ S | p(q, {Si }) − p(q, ∅) ≥ τ } .                  (5)
The oracle set is determined empirically: each skill is tested in isolation against q, and only
those whose pass-rate improvement over the no-skill baseline meets the threshold are included.
The set may contain multiple skills (when several skills independently improve performance
on q) or be empty (when no single skill provides sufficient benefit). The value of τ and the
empirical oracle-set sizes are reported in §4.

Definition 7 (Distractor skills). For a task q, all non-oracle skills S \ S ⋆ (q) are distractors.
Distractors are not adversarially constructed; they are simply the skills in the library that do
not meet the oracle threshold for q.

Definition 8 (Invocation events). For a task q with S ⋆ (q) ̸= ∅, recall that a trajectory
produces an invocation set I. Every trajectory falls into one of three mutually exclusive
events:

    n. No skill invoked (I = ∅). The agent attempts the task with base tools alone, or fails
       to act.

    m. Mixed invocation (I ̸= ∅ and I ̸⊆ S ⋆ (q)). The agent invoked at least one skill,
       but not exclusively oracle skills—either no oracle was invoked at all, or an oracle was
       invoked alongside distractors.

    o. Oracle-only invocation (∅ ̸= I ⊆ S ⋆ (q)). Every skill the agent invoked was an oracle
       skill.

    Library-induced pass-rate drop. To quantify the cost of library expansion, we compare
the pass rate when only the oracle skill set is available (selection is trivial) against the pass
rate under the full library:



                                                6
Definition 9 (Library-induced pass-rate drop). For a task q with S ⋆ (q) ̸= ∅, the library-
induced pass-rate drop is:

                               ∆(q, S) = p(q, S ⋆ (q)) − p(q, S).                               (6)

   Decomposition by invocation event. For tasks with S ⋆ (q) ̸= ∅, the three invocation
events (Definition 8) partition the trajectory space. By the law of total probability:

                                p(q, S) = πn ρn + πm ρm + πo ρo ,                               (7)

where πn , πm , πo are the probabilities of events n, m, o given (q, S), and ρn , ρm , ρo are the
corresponding conditional pass rates. The probabilities of the three events sum to one, i.e.,
πn + πm + πo = 1.
   The same decomposition applies when the library contains only oracle skills, i.e., S = S ⋆ (q).
Since no distractors are present, m is impossible, leaving only n and o. We denote the event
probabilities and conditional pass rates under S = S ⋆ (q) with a star:

                                   p(q, S ⋆ ) = πn⋆ ρ⋆n + πo⋆ ρ⋆o ,                             (8)

where πn⋆ + πo⋆ = 1. Substituting Eqs. 7 and 8 into Eq. 6:

                    ∆(q, S) = πn⋆ ρ⋆n + πo⋆ ρ⋆o − πn ρn + πm ρm + πo ρo .                       (9)
                                                                      


Adding and subtracting πn⋆ ρn + πo⋆ ρo yields:

   ∆(q, S) = πn⋆ ρ⋆n − ρn + πo⋆ ρ⋆o − ρo                 πn⋆ − πn ρn + πo⋆ − πo ρo − πm ρm .   (10)
                                                                            
                                               +
             |             {z            }             |                {z               }
                         ∆ctx                                          ∆shd

    Context overhead effect (∆ctx ). Event probabilities are held at their S ⋆ values; only
the conditional pass rates change. A positive ρ⋆o − ρo indicates that the full-library context
degrades execution even when the agent selects the same skills. The sole difference between
conditions is the agent context (Definition 4): D(S ⋆ ) contains |S ⋆ (q)| entries, while D(S)
contains ℓ.
    Skill shadowing effect (∆shd ). By analogy with variable shadowing in programming,
distractor skills whose descriptions overlap with oracle skills can hide the correct choice,
diverting the agent toward wrong or no skills. Conditional pass rates are held at their
full-library values; only the event probabilities change. Under the full library, probability
mass shifts from o into m and n, reducing performance. Since πn⋆ + πo⋆ = 1 = πn + πm + πo ,
we have πm = (πn⋆ − πn ) + (πo⋆ − πo ), and the skill shadowing effect simplifies to:

                      ∆shd = πn⋆ − πn ρn − ρm + πo⋆ − πo ρo − ρm .                             (11)
                                                             




                                                   7
Assumption 1. For each invocation event E ∈ {n, o}, the conditional pass rate under
S = S ⋆ (q) is at least as high as under the full library:

                                             ρ⋆E ≥ ρE .                                      (12)

Lemma 1 (Upper bound on context overhead). Under Assumption 1, ∆ctx ≥ 0 and

                                ∆ctx ≤ max ρ⋆n − ρn , ρ⋆o − ρo .                             (13)
                                                              


Proof. Both terms in ∆ctx are non-negative by Assumption 1. Since πn⋆ + πo⋆ = 1, ∆ctx is a
convex combination, bounded by the maximum of its components.

Lemma 2 (Upper bound on skill shadowing). The skill shadowing effect satisfies

                 ∆shd ≤ |πn⋆ − πn | + |πo⋆ − πo | · max |ρn − ρm |, |ρo − ρm |
                                                                             

                       ≤ |πn⋆ − πn | + |πo⋆ − πo |.                                          (14)

Proof. Apply the triangle inequality to Eq. 11 and factor out the maximum absolute condi-
tional pass-rate difference. The second inequality follows because |ρE − ρm | ≤ 1.

    Interpretation. The two bounds serve as structural diagnostics: if the full-library context
barely changes execution quality within each invocation event, the bound—and therefore
∆ctx itself—must be small, regardless of sample size. A small bound thus disambiguates
“undetectable due to noise” from “genuinely small.” The shadowing bound factors into two
interpretable components: selection instability (how much the invocation-event distribution
shifts under the full library) and selection stakes (how much pass rate differs across events).
Shadowing can be large only when both factors are large: the agent’s selection must shift
and the shift must move mass toward lower-performing events. We evaluate these bounds
numerically in Appendix B.2.


4    Experiments
We design controlled experiments to answer the remaining question: what drives the library-
induced degradation?
    Dataset. We evaluate on SkillsBench [Li et al., 2026], a benchmark of 88 tasks spanning
document processing, finance, scientific computing, data analysis, etc. Each task has a
corresponding skill that could be helpful. We include only tasks whose corresponding skill
yields at least a 4% pass-rate uplift over the no-skill baseline, giving us 38 (task, model) pairs
with oracle skills (21 tasks from Haiku 4.5, and 17 from Sonnet 4.6). For each pair we evaluate
under a baseline where the library contains only oracle skills (S=S ⋆ ) and three expanded
libraries of total size |S| ∈ {52, 102, 202}. The final dataset comprises 2,545 trajectories.



                                                  8
Further details, e.g., task selection, full trajectory counts, library construction, and bootstrap,
are deferred to Appendix A.
    Decomposition and scaling of the pass-rate drop. For each library size we classify
trajectories into the three invocation events (Definition 8) and report ∆ctx , ∆shd , and ∆
(Eq. 10) in Table 1: Both ∆ctx and ∆shd grow with library size, with ∆shd accounting for an
increasing share of ∆. The behavioral shifts underlying this scaling are visible in Table 2,
which reports the fraction of trajectories in each of four invocation patterns—“oracle only”
(event o), “mixed – oracle invoked” and “mixed – oracle not invoked” (sub-cases of event m),
and “no skill invoked” (event n). As the library grows, the event o share collapses, with mass
migrating into events n and m. Two complementary failure modes are visible: abandonment
(mass into event n) and wrong selection (mass into event m). Additional shadowing examples
appear in Appendix A.4 and empirical studies of invocation pattern shift can be found in
Appendix B.4.

Table 1: Decomposition of ∆ (Definition 9) into ∆ctx and ∆shd via Eq. 10, averaged across
both models, with 95% two-stage clustered-bootstrap CIs. ∆ctx + ∆shd = ∆ exactly. Bold
marks CIs that exclude zero.
                       |S|            ∆ctx                   ∆shd            ∆
                       52       .06 [−.11, .22]     .03 [−.01, .07]    .08 [.02, .15]
                       102      .06 [−.11, .23]      .08 [.02, .15]    .14 [.09, .19]
                       202      .07 [−.13, .25]      .14 [.06, .26]    .21 [.15, .27]


   Which effect dominates the drop? ∆shd is the only component whose CI excludes zero
and accounts for the majority of ∆ at the largest library. ∆ctx does not separate from zero at
any library size, although its point estimate is consistently positive. Within event o—where
the agent selected correctly—the binary pass rate still falls as the library grows (see Tables 7
and 8 in Appendix B.3), suggesting context overhead is real but our sample size is too
small to confirm it. Based on the empirical observation, we conclude that shadowing is the
dominant effect of the drop, and the context-overhead point estimates as suggestive only.
The theoretical bounds of Lemmas 1 and 2 corroborate this conclusion: the context overhead
bound remains small and indistinguishable from zero, while the shadowing bound grows
sharply and is significantly positive throughout; see Appendix B.2 for complete details.

Table 2: Trajectory-share distribution across the four invocation patterns (refinement of
Definition 8’s partition; see Appendix B.3 for details).
                              oracle   mixed –          mixed –       no skill
                                                                                         n
                               only oracle invoked oracle not invoked invoked
                    S = S⋆    88.0%               0.0%                0.0%    12.0%     552
                   |S| = 52   80.3%               0.9%                2.8%    16.1%     542
                  |S| = 102   64.4%               1.4%                5.9%    28.3%     988
                  |S| = 202   52.6%               1.6%                7.3%    38.5%     494



                                                         9
5    Discussion
Our results point to skill shadowing as the primary bottleneck when scaling a skill library:
once semantically similar skills compete for selection, accuracy degrades regardless of the
underlying model. A natural next step is to attack this bottleneck directly through retrieval-
based pre-filtering [Gan and Sun, 2025, Wang et al., 2025], description disambiguation [Gao
et al., 2026], learned routing [Jia and Li, 2026], or other techniques. In addition, our study
covers 202 skills on two models from a single provider, a scale at which context overhead
remains modest. Whether these patterns—and the mitigations above—hold as libraries grow
by an order of magnitude or span diverse architectures remains an open question.


Acknowledgment
We thank Zubair Anwar, Juanyan Li and Martin Valdez-Vivas for their valuable feedback and
discussions throughout this work. Moreover, we truly appreciate the Data Science Leaders
Sam Shah, Feng Pan, Zubair Anwar, and Divy Menghani for their support.


References
Tiantian Gan and Qiyao Sun. RAG-MCP: Mitigating prompt bloat in LLM tool selection
  via retrieval-augmented generation. arXiv preprint arXiv:2505.03275, 2025.

Yudong Gao, Zongjie Li, Zimo Ji, Pingchuan Ma, Shuai Wang, et al. SkillReducer: Optimizing
  LLM agent skills for token efficiency. arXiv preprint arXiv:2603.29919, 2026.

Shibo Hao, Tianyang Liu, Zhen Wang, and Zhiting Hu. ToolkenGPT: Augmenting frozen
  language models with massive tools via tool embeddings. Advances in neural information
  processing systems, 36:45870–45894, 2023.

Jingyi Jia and Qinbin Li. AutoTool: Efficient tool selection for large language model
  agents. In Proceedings of the AAAI Conference on Artificial Intelligence, volume 40, pages
  31265–31273, 2026.

Yanna Jiang, Delong Li, Haiyu Deng, Baihe Ma, Xu Wang, Qin Wang, and Guangsheng Yu.
  SoK: Agentic skills—beyond tool use in LLM agents. arXiv preprint arXiv:2602.20867,
  2026.

Xiangyi Li, Wenbo Chen, Yimin Liu, Shenghan Zheng, Xiaokun Chen, Yifeng He, Yubo Li,
  Bingran You, Haotian Shen, Jiankai Sun, et al. SkillsBench: Benchmarking how well agent
  skills work across diverse tasks. arXiv preprint arXiv:2602.12670, 2026.




                                             10
Yujian Liu, Jiabao Ji, Li An, Tommi Jaakkola, Yang Zhang, and Shiyu Chang. How well do
  agentic skills work in the wild: Benchmarking LLM skill usage in realistic settings. arXiv
  preprint arXiv:2604.04323, 2026.

OpenAI. Agent skills – Codex. https://developers.openai.com/codex/skills, 2025.
 OpenAI adopted the same SKILL.md format; skills available in Codex CLI, IDE extension,
 and Codex app.

Shishir G Patil, Tianjun Zhang, Xin Wang, and Joseph E Gonzalez. Gorilla: Large language
  model connected with massive apis. Advances in Neural Information Processing Systems,
  37:126544–126565, 2024.

Yujia Qin, Shengding Hu, Yankai Lin, Weize Chen, Ning Ding, Ganqu Cui, Zheni Zeng,
 Xuanhe Zhou, Yufei Huang, Chaojun Xiao, et al. Tool learning with foundation models.
 ACM Computing Surveys, 57(4):1–40, 2024a.

Yujia Qin, Shihao Liang, Yining Ye, Kunlun Zhu, Lan Yan, Yaxi Lu, Yankai Lin, Xin
  Cong, Xiangru Tang, Bill Qian, et al. ToolLLM: Facilitating large language models to
  master 16000+ real-world APIs. In The Twelfth International Conference on Learning
 Representations, 2024b.

Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli, Eric Hambro,
  Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. Toolformer: Language models
  can teach themselves to use tools. Advances in neural information processing systems, 36:
  68539–68551, 2023.

Yongliang Shen, Kaitao Song, Xu Tan, Dongsheng Li, Weiming Lu, and Yueting Zhuang.
  HuggingGPT: Solving AI tasks with ChatGPT and its friends in Hugging Face. Advances
 in Neural Information Processing Systems, 36:38154–38180, 2023.

Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan,
 and Anima Anandkumar. Voyager: An open-ended embodied agent with large language
 models. Transactions on Machine Learning Research, 2023.

Renxi Wang, Xudong Han, Lei Ji, Shu Wang, Timothy Baldwin, and Haonan Li. ToolGen:
  Unified tool retrieval and calling via generation. In The Thirteenth International Conference
 on Learning Representations, 2025.

Renjun Xu and Yang Yan. Agent skills for large language models: Architecture, acquisition,
  security, and the path forward. arXiv preprint arXiv:2602.12430, 2026.

Barry Zhang, Keith Lazuka, and Mahesh Murag. Equipping agents for the real world with
  agent skills. Anthropic Engineering Blog, 2025.



                                              11
                                        Appendix

Table of Contents
     A Experiment Configurations                                                                  12
        A.1 Tasks included in our experiments       . . . . . . . . . . . . . . . . . . . . . .   12
        A.2 Library construction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      13
        A.3 Bootstrap . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     13
        A.4 Examples with skill shadowing effect . . . . . . . . . . . . . . . . . . . . .        13

     B Additional Experiments                                                                     13
        B.1 Per-model pass rate drops . . . . . . . . . . . . . . . . . . . . . . . . . . .       13
        B.2 Theoretical upper bounds . . . . . . . . . . . . . . . . . . . . . . . . . . .        14
        B.3 Pass rates for different invocation events . . . . . . . . . . . . . . . . . . .      15
        B.4 Invocation event distributions . . . . . . . . . . . . . . . . . . . . . . . . .      16



A      Experiment Configurations
Definition 6 defines the oracle set at the individual-skill level, but in practice skills are often
bundled together: multiple skills may jointly serve as the oracle set for a given task. In
Table 3, trend-anomaly-causal-inference is a good example.
    In SkillsBench [Li et al., 2026], we have skill bundle (or just bundle for brevity) authored
by task creators—they are hand-crafted set of skills that the task author considers helpful
for solving the given task. We call this set the task’s authored primary skill bundle, or just
authored (skill) bundle for brevity. Bundles range from 1 to 7 skills (median 2, mean 2.7);
they are provided in the benchmark, not by this work.

A.1     Tasks included in our experiments
We only include a (task, model) pair into our experiment if every individual skill in the
authored bundle clears the empirical threshold τ = 0.04 per our Definition 6, so that we
can “break the bundle structure” and ensure each individual skill helps solve the task. The
rationale is simple: if the skill does not help, one probably could not observe performance
degradation even with more skills in the library. This filtering leaves us 38 (task, model) pairs:
21 Haiku and 17 Sonnet. From now on, the authored bundle serves as the oracle skill set S ⋆ (q),
and we use “oracle skill set” and “oracle bundle” interchangeably below. Our experiments
consist of 2,545 trajectories: with 303/297/544/273 from Haiku and 233/233/441/221 from
Sonnet for S = S ⋆ , and |S| ∈ {52, 102, 202}, respectively.

                                                  12
Table 3: Frequent shadowing pairs at |S|=202 (494 trajectories across the 38 matched (task,
model) pairs). #shd traj is the count of trajectories in which the agent first-picks the distractor
skill.
Primary task            Oracle bundle              distractor skill         Origin task(s) of distractor skill   #shd traj
                        ffmpeg,
                                                                            jpg-ocr-stat,
mario-coin-counting     image_editing,             video-frame-extraction                                              51
                                                                            pedestrian-traffic-counting
                        object_counter
                        data_cleaning,
                        did_causal_analysis,
trend-anomaly-                                     senior-data-scientist    powerlifting-coef-calc                     37
                        feature_engineering,
causal-inference
                        time_series_anomaly_detection

                        fjsp-baseline-repair-      reflow_machine_
manufacturing-                                                              manufacturing-equipment-                   14
                        with-downtime-and-policy   maintenance_guidance
fjsp-optimization                                                           maintenance
econ-detrending-        timeseries-detrending      csv-processing           adaptive-cruise-control                     4
correlation
                        dc-power-flow,
                        economic-dispatch,
energy-market-pricing                               casadi-ipopt-nlp        energy-ac-optimal-power-flow                3
                        locational-marginal-prices,
                        power-flow-data



A.2      Library construction
The largest library (|S|=202) is the union of all 88 authored bundles after byte-identical
de-duplication and numeric-suffix disambiguation for same-name skills with divergent bodies.


A.3      Bootstrap
Confidence intervals come from 95% percentile of the bootstrap distribution. For the
decomposition (Eq. 10): at each bootstrap trial, we first resample (task, model) pairs with
replacement, then resample trajectories within each sampled pair.


A.4      Examples with skill shadowing effect
Table 3 lists the most frequent empirical examples with skill shadowing effect at |S|=202,
ranked by the number of trajectories in which the distractor skill is the agent’s first pick.
The first row is the mario-coin-counting example in our introduction §1.


B      Additional Experiments
B.1      Per-model pass rate drops
Table 4 presents the overall pass rate drops with a per-model breakdown, where we can
observe both models degrade as the library grows. Haiku’s drop separates from zero already
at |S|=52; Sonnet’s only at |S|=202.


                                                   13
Table 4: Library-induced pass-rate drop ∆ (Definition 9) by model and library size, with
95% percentile-bootstrap CI. Bold marks CIs excluding zero.
                               |S|            Haiku 4.5                 Sonnet 4.6
                               52            .10 [.03, .18]            .06 [−.03, .15]
                               102           .22 [.16, .29]            .05 [−.03, .13]
                               202           .26 [.20, .33]             .15 [.06, .24]


Table 5: Per-model decomposition of ∆ (Definition 9) into ∆ctx and ∆shd (Eq. 10), with 95%
joint two-stage clustered-bootstrap CIs (2,000 trials, random seed is 42). ∆ctx + ∆shd = ∆ on
every point estimate. Bold marks CIs excluding zero. Pooled estimates appear in Table 1.
                  View               |S|       ∆ctx                  ∆shd                    ∆
                                  52       .09 [−.10, .27]      .02 [−.04, .07]      .10 [−.08, .28]
                  Haiku 4.5      102       .15 [−.04, .34]        .07 [.00, .16]      .22 [.05, .39]
                                 202       .09 [−.18, .36]       .17 [.02, .37]       .26 [.09, .43]
                                  52       .05 [−.22, .33]      .01 [−.07, .10]      .06 [−.21, .33]
                  Sonnet 4.6     102       .03 [−.23, .30]      .02 [−.06, .10]      .05 [−.21, .31]
                                 202       .11 [−.16, .40]      .04 [−.04, .15]      .15 [−.11, .41]


    Table 5 presents the estimates on both effects with a per-model breakdown: For Haiku,
∆shd dominates and its CI excludes zero at the largest library, whereas for Sonnet, ∆ctx
matches or exceeds ∆shd at every size, but we do not have necessary statistical power to
distinguish from zero.


B.2     Theoretical upper bounds
We substitute the empirical (πE⋆ , ρ⋆E , πE , ρE ) from the decomposition into the right-hand sides
of Lemma 1 (Eq. 13) and Lemma 2 (tighter form of Eq. 14). CIs are obtained by recomputing
each bound on every bootstrap trial and taking the proper percentiles.

Table 6: Upper bounds ∆supctx and ∆shd from Lemmas 1 and 2 (tighter form), with 95% joint
                                    sup

two-stage clustered-bootstrap CIs from the same iterations as Table 5 (2,000 trials, random
seed is 42). Bold marks CIs excluding zero.
                   Haiku 4.5                              Sonnet 4.6                                 Pooled
|S|        ∆sup
            ctx                ∆sup
                                shd                ∆sup
                                                    ctx                 ∆sup
                                                                         shd                 ∆sup
                                                                                              ctx                 ∆sup
                                                                                                                   shd

52     .10 [−.06, .36]    .04 [.01, .19]      .06 [−.20, .33]       .16 [.00, .44]       .08 [−.08, .29]      .06 [.01, .18]
102     .17 [.00, .41]    .09 [.02, .32]      .04 [−.21, .30]      .17 [.01, .43]        .07 [−.08, .31]      .14 [.04, .29]
202    .10 [−.04, .43]    .35 [.08, .74]      .12 [−.14, .41]      .15 [.01, .37]        .07 [−.06, .34]      .24 [.09, .46]


   Table 6 reports the two upper bounds, where we denote ∆sup ctx = max ρn − ρn , ρo − ρo ,
                                                                           ⋆         ⋆
                                                                                           

and ∆sup
     shd = |πn − πn | + |πo − πo |. We observe ∆ctx remains small across all conditions, and
             ⋆            ⋆                     sup




                                                          14
no CI separates from zero, confirming our finding that context overhead is not distinguishable
from noise. ∆sup
             shd grows sharply with library size and excludes zero under nearly all scenarios.



B.3       Pass rates for different invocation events
A finer partition of the invocation events. Definition 8’s mixed event m admits two
types of events: the agent invoked at least one oracle skill alongside distractors, or it invoked
only distractors. Combined with n and o, this gives a four-way partition:

   • “oracle only” (o);

   • “mixed – oracle invoked”;

   • “mixed – oracle not invoked”;

   • “no skill invoked” (n).

    We report the binary pass rate for all four types of invocation events in Table 7 and the
fractional pass rate in Table 8. CIs are Wilson 95% for binary and 95% percentile bootstrap
for fractional.

Table 7: Binary pass rates for different invocation events and library sizes, with Wilson 95%
CIs. Cells with fewer than 5 valid trajectories are “—”.
 Invocation pattern   View             p (S ⋆ )             p (|S|=52)        p (|S|=102)       p (|S|=202)
                      Haiku 4.5     .43 [.37, .50]         .33 [.28, .40]     .26 [.21, .32]    .34 [.24, .45]
 oracle
                      Sonnet 4.6    .62 [.56, .68]         .57 [.50, .63]     .58 [.53, .63]    .51 [.43, .58]
 only
                      Pooled        .52 [.48, .57]         .44 [.40, .49]     .45 [.41, .49]    .45 [.39, .52]
                      Haiku 4.5          —                       —            .33 [.12, .65]          —
 mixed –
                      Sonnet 4.6         —                 .00 [.00, .43]     .20 [.04, .62]    .13 [.02, .47]
 oracle invoked
                      Pooled             —                 .00 [.00, .43]     .29 [.12, .55]    .13 [.02, .47]
                      Haiku 4.5          —                 .00 [.00, .35]     .05 [.01, .22]    .00 [.00, .23]
 mixed –
                      Sonnet 4.6         —                 .00 [.00, .32]     .14 [.06, .29]    .13 [.05, .32]
 oracle not invoked
                      Pooled             —                 .00 [.00, .20]     .10 [.05, .21]    .08 [.03, .22]
                      Haiku 4.5     .12 [.06, .24]         .11 [.06, .22]     .07 [.04, .11]    .03 [.02, .07]
 no skill
                      Sonnet 4.6          —               1.00 [.77, 1.00]   1.00 [.87, 1.00]   .80 [.49, .94]
 invoked
                      Pooled        .12 [.06, .24]         .27 [.18, .38]     .16 [.12, .20]    .07 [.04, .12]



   • Context overhead is visible within the oracle-only bucket. For “oracle only”
     (event o)—trajectories where the agent invoked only oracle skills—the binary pass rate
     falls monotonically with library size on both models. This is the empirical signature
     of context overhead: the same invocation pattern produces a lower pass rate under a
     larger in-context library.



                                                     15
Table 8: Fractional pass rate by invocation event type and library size, with 95% percentile-
bootstrap CIs. Cells with fewer than 5 valid trajectories are “—”.
Invocation pattern   View                 p̄ (S ⋆ )         p̄ (|S|=52)           p̄ (|S|=102)      p̄ (|S|=202)
                     Haiku 4.5        .83 [.81, .86]        .77 [.73, .80]        .77 [.73, .80]    .80 [.73, .85]
oracle
                     Sonnet 4.6       .91 [.88, .93]        .89 [.87, .92]        .91 [.89, .93]    .80 [.74, .84]
only
                     Pooled           .87 [.85, .89]        .83 [.80, .85]        .85 [.83, .86]    .80 [.75, .83]
                     Haiku 4.5              —                    —                .92 [.87, .98]          —
mixed –
                     Sonnet 4.6             —                    —                      —           .89 [.81, .94]
oracle invoked
                     Pooled                 —                    —                .91 [.85, .97]    .89 [.81, .94]
                     Haiku 4.5              —                    —                .70 [.60, .79]          —
mixed –
                     Sonnet 4.6             —                    —                .85 [.79, .90]    .64 [.40, .87]
oracle not invoked
                     Pooled                 —                    —                .80 [.75, .85]    .64 [.40, .87]
                     Haiku 4.5        .48 [.36, .59]       .54 [.45, .64]         .45 [.40, .49]     .42 [.37, .48]
no skill
                     Sonnet 4.6             —            1.00 [1.00, 1.00]      1.00 [1.00, 1.00]   .80 [.50, 1.00]
invoked
                     Pooled           .47 [.36, .59]       .62 [.53, .71]         .50 [.45, .55]     .44 [.39, .50]


   • Fractional pass rate falls less than binary. Within “oracle only”, the fractional
     pass rate drops by less than the binary pass rate at every library size (e.g. pooled p̄:
     .87 → .80 vs. pooled p: .52 → .45 at |S|=202). Context overhead removes whole-task
     correctness more than partial progress.

   • Mixed and no-skill buckets are sample-limited. The two “mixed” buckets and
     “no skill invoked” draw on small samples in many conditions; their high-variance pass
     rates should be read alongside the cell counts in Table 10.


B.4        Invocation event distributions
We call πm (Definition 8) the empirical shadowing rate: the fraction of trajectories in which
the agent invokes at least one distractor skill.
    Table 9 reports πm (with Wilson 95% CIs) on the selected (task, model) pairs, and we
find that Sonnet accumulates more wrong-selection mass than Haiku at every library size;
Haiku’s πm stays low because its mass shifts to “no skill invoked” events instead of selecting
wrong skills as shown in Table 10 later on.

Table 9: Empirical shadowing rate πm (Definition 8) by library size, with Wilson 95% CIs.
S = S ⋆ row is omitted because πm = 0 by construction.
                     |S|           Haiku 4.5           Sonnet 4.6              Pooled
                     52           .02 [.01, .05]       .06 [.03, .09]        .04 [.02, .06]
                     102          .06 [.04, .08]       .09 [.07, .12]        .07 [.06, .09]
                     202          .05 [.03, .08]       .14 [.10, .19]        .09 [.07, .12]




                                                       16
Table 10: Trajectory-share distribution across the four invocation patterns (refinement of
Definition 8’s n/m/o partition), by library size.
                                           mixed —         mixed —
                              oracle                                       no skill
                   |S|                      oracle         oracle not                      n
                               only                                        invoked
                                           invoked          invoked
                  S⋆          80.9%           0.0%              0.0%        19.1%         314
                  52          74.5%           0.0%              2.3%        23.2%         306
  Haiku 4.5
                  102         47.8%           1.6%              4.0%        46.5%         546
                  202         29.3%           0.0%              4.8%        65.9%         273
                  S⋆          97.5%           0.0%             0.0%          2.5%         238
                  52          87.7%           2.1%             3.4%          6.8%         236
  Sonnet 4.6
                  102         84.8%           1.1%             8.1%          5.9%         442
                  202         81.4%           3.6%            10.4%          4.5%         221
                  S⋆          88.0%           0.0%              0.0%        12.0%         552
                  52          80.3%           0.9%              2.8%        16.1%         542
  Pooled
                  102         64.4%           1.4%              5.9%        28.3%         988
                  202         52.6%           1.6%              7.3%        38.5%         494



    Table 10 reports the per-bucket trajectory shares. The two models exhibit qualitatively
different transitions as the library grows. On Haiku, “oracle only” (event o) collapses and the
displaced mass goes almost entirely into “no skill invoked” (event n); the two mixed buckets
stay small at every size. Haiku’s failure mode under expansion is therefore abandonment:
rather than picking the wrong skill, the agent picks no skill. On Sonnet, event o declines
more gently, event n stays small, and the displaced mass goes into the two “mixed” sub-cases
of event m. Sonnet’s failure mode is wrong selection: the agent keeps invoking skills, but
increasingly the wrong ones. This per-model contrast underlies the decomposition pattern in
Table 1.




                                              17
18

