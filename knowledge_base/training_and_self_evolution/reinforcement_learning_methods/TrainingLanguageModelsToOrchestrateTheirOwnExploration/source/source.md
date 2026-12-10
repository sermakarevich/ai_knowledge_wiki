# Training Language Models to Orchestrate Their Own Exploration
> PDF original (not vendored, >2 MB): https://arxiv.org/pdf/2612.13552
Source: https://arxiv.org/pdf/2612.13552
Kind: pdf
Fetched: 2026-12-10T16:37:34.026814+00:00
Tool: pdfparse

# **Training Language Models to Orchestrate Their** **Own Exploration**

**Ian Wu** [1] **, Yuxiao Qu** [1] **, Amrith Setlur** [1] **, Shilun Li** [2] **, Xuandi Ren** [2] **, Satyaki Chakraborty** [3] **, Venkatesan Guruswami** [2] **and**
**Aviral Kumar** [1]

1Carnegie Mellon University, 2University of California, Berkeley, 3Amazon AGI SF Lab


30


20


10



![](../images/source-p1-1.png)



![](../images/source-p1-2.png)

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|
|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||
||||||||||||
|||||||||LO<br>LO|rE-RL-<br>rE-RL-|9B<br>27B|


Mean tokens generated (k)





0



**Figure** 1: _**(Left) Illustration of exploration contraction.**_ With standard CoT reasoning, LLMs increasingly commit to existing
approaches rather than exploring new directions. **`LOrE`** trains an orchestrator LLM to spend test-time compute exploring, and
delegates the resulting directions to executor LLMs. This significantly reduces exploration contraction. _**(Right) Test-time scaling**_
_**of**_ _**`LOrE`**_ _**-trained models.**_ Plot of performance gains over the corresponding models trained with standard RL and evaluated with
CoT inference, averaged across TCSBench, ArxivMath, and IMO-ProofBench. **`LOrE`** enables models to scale test-time compute
on difficult reasoning problems by improving exploration and reducing exploration contraction.


**Abstract:** LLMs have become increasingly capable of solving difficult problems, with much of this progress driven
by scaling test-time compute through chain-of-thought (CoT) reasoning. However, we find that as generated CoT
grows longer, an increasing fraction of computation is spent developing and refining approaches already pursued
earlier in the same CoT, rather than exploring new directions. We call this phenomenon _exploration contraction_ .
Multi-agent orchestration offers a promising way to sustain further exploration: an orchestrator explicitly reasons
about which directions to explore, while separate agents execute these directions in parallel. However, we find
that existing LLMs struggle to orchestrate exploration effectively. They often spend substantial compute solving
problems themselves, propose redundant directions, and terminate exploration prematurely, and these pathologies
do not reduce as we scale model size. Consequently, multi-agent orchestration with existing LLMs yields only
minor improvements over simple CoTs. To address this, we introduce **`LOrE`** ( _Learning to Orchestrate Exploration_ ), a
two-stage procedure for training an orchestrator LLM to coordinate multi-agent exploration. We first midtrain the
model on synthetic rollouts designed to instill effective orchestration behaviors. We then optimize the orchestrator
via multi-turn RL, combining downstream task rewards with an exploration bonus. Our 9B and 27B orchestrators
trained with **`LOrE`** sustain broader exploration and continue improving performance as test-time compute scales
beyond 1M tokens on research-level benchmarks in computer science, mathematics, and the natural sciences.

### **1. Introduction**


The most difficult reasoning problems often involve vast search spaces, where promising approaches are
difficult to identify and solutions may require discovering unexpected connections between ideas [12].
Solving them requires substantial _exploration_ : a model may need to try many strategies, rule out unpro

_Corresponding author(s):_ _ianwu@andrew.cmu.edu_
**Code repository:** `https://github.com/IanYHWu/LOrE`
**Project website:** `[https://cmu-aire.github.io/LOrE](https://cmu-aire.github.io/LOrE)`

Training Language Models to Orchestrate Their Own Exploration


ductive ones, and use what it learns from one approach to guide another. There are two complementary
axes to improve this exploration. First, pretraining can equip models with richer abstractions and knowledge, which enables them to recognize and pursue more promising approaches directly. Second, midor post-training can teach models how to allocate test-time compute, whether through longer chains of
thought (CoT) [47] or by coordinating multiple agents in parallel. While improvements in base models
have been a major driver of recent advances in reasoning [28], our focus is directed towards the second
axis: given a fixed base model, how much further can we improve its reasoning by training it to explore,
and what form should this exploration take?


We start by asking whether training models to generate longer CoTs suffices to sustain exploration, as, in

principle, a CoT can implement an arbitrarily long search process. In practice, however, outcome-based
supervision offers us little explicit control over how models allocate test-time compute. In particular,
current post-training rewards reaching a correct answer within a finite budget, which encourages models
to settle on promising approaches and spend their remaining tokens refining, verifying, or repairing
them. We refer to this tendency to concentrate computation on previously established approaches as
_exploration_ _contraction_ [1] . In Section 3.1, we find that the fraction of CoT reasoning devoted to new
high-level directions falls sharply with depth, consistent with prior observations [50]. Later reasoning
also becomes increasingly local, with recent context substantially more informative than earlier reasoning.
Importantly, contraction is not always undesirable: developing and refining a promising approach is
often necessary to complete a solution. The challenge then is knowing when to move beyond an existing
approach and explore qualitatively different approaches instead. How can we enable models to make
these exploratory “jumps” while also preserving their ability to fully develop promising solutions?


One natural approach is to distribute reasoning across multiple model calls, which allows each call to
develop an approach coherently while providing opportunities to explore different directions across
calls. Reasoning harnesses can be used to coordinate these model calls through operations such as
parallel sampling, sequential compaction, and aggregation [41, 49]. While these harnesses enable
test-time scaling beyond a single CoT, we find that the rate at which new directions emerge still declines
sharply as more compute is spent (Section 3.2). We hypothesize that this is because the discovery
of new directions remains implicit within individual CoTs, rather than being explicitly coordinated
across reasoning attempts. This motivates _multi-agent orchestration_ as a natural approach to sustaining
exploration, where an orchestrator explicitly reasons about which complementary directions to explore,
delegates their execution to parallel agents, and uses their findings to guide subsequent exploration.


**Can current LLMs serve as effective orchestrators?** We find that they often spend substantial compute
solving the problem themselves before delegating, propose redundant directions, and terminate exploration prematurely (Section 3.3). Moreover, simply scaling model size does not appear to reliably improve
these orchestration behaviors, even though larger models are better at problem solving themselves. This
motivates **`LOrE`** (Learning to Orchestrate Exploration), a procedure for training LLMs to orchestrate
exploration. First, we midtrain the model on synthetic exploration rollouts that demonstrate effective
orchestration behaviors, e.g., focusing on exploration rather than direct problem-solving, proposing good
directions, and sustaining exploration across turns (Section 4). We then optimize the model through
multi-turn RL with task reward and an exploration bonus to encourage productive exploration.


We train 9B and 27B orchestrators with **`LOrE`**, using training problems drawn from theoretical computer

science and mathematics datasets, and evaluate them on challenging research-level computer science


1This notion of contraction is analogous to the notion of “idea basins” that has appeared in concurrent literature [4].


2

Training Language Models to Orchestrate Their Own Exploration


and mathematics benchmarks, as well as out-of-domain natural science reasoning tasks. We find that
**`LOrE`** training enables substantial test-time scaling, with performance continuing to improve beyond one
million generated tokens. Our subsequent analysis further shows that: **(1)** the trained orchestrators
exhibit substantially improved orchestration behaviors (Section 5.1); **(2)** both behavioral midtraining and
multi-turn RL are necessary, with neither stage alone nor standard reasoning RL or existing multi-agent
RL methods able to match the full **`LOrE`** recipe (Section 5.2); and **(3)** improved exploration and diversity
of directions are directly responsible for **`LOrE`** ’s gains (Section 6).

### **2. Related Work**


**Test-time compute and reasoning harnesses.** Early approaches to scaling test-time compute largely
viewed exploration through the lens of stochastic sampling: a model explores by generating diverse candidate solutions, which are then selected or aggregated through methods such as best-of- _𝑁_ and majority
voting [3, 7, 45, 48]. Rather than sampling complete solutions independently, other early approaches
instead perform search over intermediate reasoning states and allow exploration to branch from these
partial solutions [15, 51, 55]. However, such methods still largely depend on sampling a successful
reasoning path within a single reasoning trace. To overcome this limitation, a complementary line of work
investigates how to extend reasoning over longer horizons by allowing additional computation to build
upon previous attempts. Approaches include iterative refinement [21, 25, 31], budget forcing [27], and
adaptive allocation of sequential and parallel compute [37]. More recent approaches support longer or
more structured inference through repeated model calls, compaction, and aggregation [8, 23, 36, 41, 49],
while Recursive Language Models (RLMs) [53] further generalize this paradigm by allowing models to
recursively decompose problems and invoke additional model calls. Although these approaches substantially expand the amount of test-time compute used by the model, the discovery of new problem-solving
directions remains largely driven by the CoTs generated within individual model calls. As we show in
Section 3, these CoTs tend to contract toward previously established approaches, which in turn limits the
extent to which additional computation enables exploration of different regions of the search space. This
motivates our focus on explicitly learning to direct exploration across model calls, rather than relying on
new directions to emerge implicitly through sampling or continued reasoning.


**Multi-agent RL and orchestration.** Another line of work studies how multiple LLMs can jointly allocate
computation to solve tasks, including through multi-agent debate, mixture-of-agents, and multi-agent
training [11, 26, 30, 42]. Methods such as APR [29] and PARL [17] learn to coordinate parallel reasoning
through adaptive subagent invocation and delegation, while others train shared policies for recursive
delegation [13] or task decomposition and tool selection [38, 52]. These approaches often consider tasks
such as browsing or software engineering, where problems admit relatively natural decompositions into
independent subtasks. Here, models already have access to easy priors for identifying and delegating
subtasks, with training primarily aiming to improve the coordination and utilization of parallel compute.
In contrast, our work considers open-ended reasoning problems where promising directions of exploration
are not known in advance and must be identified by the model on the fly. We find that existing LLMs
struggle to exhibit the behaviors required for effective exploration orchestration, often solving problems
themselves rather than delegating, proposing redundant directions, or terminating prematurely (Section 3.3). Our direct comparison with PARL-style training (Section 5.3) further demonstrates that existing
parallel-agent RL architectures do not readily induce these behaviors in our setting. Thus, while **`LOrE`**
shares architectural similarity with prior multi-agent RL methods, our central contribution is to study and
train the distinct behaviors required to sustain productive exploration on long-horizon reasoning tasks.


3

Training Language Models to Orchestrate Their Own Exploration


**Exploration on hard problems.** Recent work identifies exploration within CoTs as a major bottleneck
when solving difficult, long-horizon reasoning tasks [22, 32, 34, 35]. Prior work addresses this through
prompt-length curricula [35], hint-guided training [22, 32, 54], or selectively optimizing high-entropy
tokens within the CoT [44]. However, sustaining exploration over long reasoning horizons remains
challenging. In particular, Xu et al. [50] find that uncertainty decreases as reasoning progresses, consistent
with our observation that CoTs increasingly concentrate on previously established approaches rather than
exploring new directions. Concurrently, Cai et al. [4] identify “idea basins” in long-horizon autoresearch
agents, and find that agents often become stuck in localized regions of the solution space. They propose
periodically forking trajectories and resetting conversational context to encourage exploration beyond
these basins. Together, these findings point to a common challenge: additional test time compute does
not necessarily lead to exploration of new directions. We instead study how to sustain exploration _across_
coordinated reasoning trajectories by explicitly training an orchestrator to allocate test-time compute
toward complementary directions rather than repeatedly revisiting the same regions of the search space.

### **3. Exploration through Orchestration**


Much of the success of modern reasoning models has come from scaling chain-of-thought (CoT) reasoning,
which enables LLMs to explore possible solutions through a sequential process of proposing approaches,
developing them, backtracking, and verification [14]. But can this process sustain effective exploration
as test-time compute increases? In this section, we investigate this question by first examining how the
diversity of problem-solving directions evolves over the course of autoregressive CoT generation. We
then ask whether reasoning harnesses, which extend computation through mechanisms such as parallel
sampling, aggregation, and sequential refinement, can sustain exploration over longer horizons.


**A** **dataset** **of** **research-level** **TCS** **proof** **problems.** To study exploration on challenging, previously
unseen reasoning problems, we construct **TCSBench**, a benchmark of research-level theoretical computer
science (TCS) problems derived from recent research papers. Our pipeline extracts proofs from papers
published in 2026 at major TCS conferences, and then converts them into self-contained proof-writing
and proof-strategy problems, each accompanied by a reference solution and grading rubric. The resulting
benchmark contains 120 problems drawn from 60 papers. These problems provide a challenging setting
for studying exploration, where solving a problem may require identifying and developing difficult proof
techniques not covered fully by the base model. Further details are provided in Appendix A.


**3.1.** **Exploration within CoTs Tends to Contract**


**CoTs devote progressively less reasoning to new directions.** We first examine how the exploration
of new problem-solving directions changes with CoT depth. We define a direction as a distinct, highlevel, single line of work toward solving the problem or (more typically) a substantial subproblem. A
direction may either start from scratch or build on previous directions and their findings. In principle, an
autoregressive reasoning process can introduce new directions — that is, directions encoding qualitatively
new strategies for making progress on the problem or a subproblem — at any point in its trajectory. But
does it continue doing so as additional computation is spent? Or is compute mostly spent continuing,
refining or verifying existing directions instead? To investigate this, we sample Qwen3.5-9B [33] reasoning
trajectories on TCSBench, select only incorrect trajectories (those scoring _<_ 5 _/_ 7) and divide each into
eight equal-token segments or _token_ _octiles_ . We then prompt GPT-6.1-Sol to identify the high-level
directions contained inside each segment, and then to label each direction as belonging to one of three
categories: **(a)** _New Directions_, which introduce either a qualitatively different approach to solving the


4

Training Language Models to Orchestrate Their Own Exploration



New directions Continuation Verification



(a) 100


75


50


25



12

10

8

6

4

2







(b)
0.7


0.6


0.5








|21|Col2|31|Col4|33|39|Col7|42|Col9|41|Col11|41|Col13|46|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|21|21|21|21|21|21|21|21|21|21|21|21|21|21|
|58|58|14<br>55|14<br>55|60|54|54|54|54|57|57|55|55|52|


|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
||~~O~~<br>|~~mit re~~<br>|~~cent~~<br>|~~ blo~~<br>|~~ks~~<br>|
||~~O~~|~~it e~~|~~rlies~~|~~ 4 bl~~|~~cks~~|
|||||||
|||||||
|||||||



0
1 2 3 4 5 6 7 8



![](../images/source-p5-1.png)

0 10 20 30 40 50



0
6 8 10 12 14 16



Relative position (token octile) Reasoning token position (k) Target block _t_



**Figure** 2: _**Understanding**_ _**exploration**_ _**contraction.**_ **(a)** The share of reasoning devoted to new directions by incorrect CoT
traces on TCSBench declines, while continuation and verification increase. **(b)** Next-token entropy, measured in 1,024-token
windows, generally decreases with token position. **(c)** Removing either four recent or four earliest 4,096-token blocks incurs a
diminishing entropy penalty with reasoning depth. Recent blocks remain more predictive than equally sized distant context.


problem or a major subproblem; **(b)** _Continuation_, which further develops and refines an established
direction without introducing a change in the high-level approach; and **(c)** _Verification_, checking and then
correcting previous work. We focus on substantive, high-level reasoning moves rather than individual
calculations or minor modifications to an existing approach. See Appendix D for further details.


We illustrate our findings in Figure 2(a). We find that the proportion of reasoning spent exploring new

directions falls from 58% in the first octile to less than 5% in the last, while continuation and verification
become increasingly dominant. We refer to this tendency for computation to become progressively
concentrated on previously established approaches as _exploration contraction_ . This decline is particularly
notable because the model ultimately fails to solve these problems: even when its current approach
is unsuccessful, it increasingly devotes computation to developing and verifying established directions
rather than exploring alternatives. This suggests that exploration contraction still persists even when
discovering a different high-level approach might be necessary for further progress.


**Later CoT predictions become more predictable and increasingly local.** Next, we investigate whether
this semantic contraction is accompanied by changes in token-level predictability. Specifically, we ask
whether later reasoning becomes more predictable under the model, and whether its predictions depend
more strongly on recent rather than distant reasoning context. For the full-history entropy plot in
Figure 2(b), we average predictive entropy in non-overlapping 1,024-token windows. For the contextomission experiment in Figure 2(c), we partition each CoT into non-overlapping blocks of 4,096 tokens.
For each target block _𝑏𝑖_, we teacher-force the observed tokens and measure their average next-token
entropy under the full preceding context. We then remove either the _𝑔_ = 4 immediately preceding
blocks or the earliest _𝑔_ preceding blocks and recompute the average predictive entropy on the same
target tokens. We denote the resulting changes relative to the full-context entropy by Δ _𝐻_ [recent] ( _𝑔_ ) and



target tokens. We denote the resulting changes relative to the full-context entropy by Δ _𝐻𝑖_ [recent] ( _𝑔_ ) and

Δ _𝐻_ [early] ( _𝑔_ ), respectively. The original problem **x** is always retained. See Appendix C for formal definitions,



Δ _𝐻𝑖_ ( _𝑔_ ), respectively. The original problem **x** is always retained. See Appendix C for formal definitions,

implementation details, and results for other values of _𝑔_ .


We illustrate our results in Figures 2(b) and (c). First, we find that full-context entropy decreases with

reasoning depth, indicating that the model’s next-token distribution becomes increasingly predictable.
Second, removing recent context incurs a consistently larger entropy penalty than removing the same
number of earliest blocks, which suggests that later predictions depend more strongly on recent reasoning
than on equally sized portions of distant context. Third, the penalty from removing either recent or
early context also decreases with depth: deleting a fixed amount of preceding reasoning becomes less


5

Training Language Models to Orchestrate Their Own Exploration


consequential later in the trajectory, even when the deleted blocks immediately precede the target. Thus,
later reasoning becomes more predictable and less sensitive to the removal of individual portions of its
preceding context, while remaining more dependent on recent than distant reasoning. These findings are
consistent with related observations by Aghajohari et al. [1], and we further observe similar trends using
token NLL instead of predictive entropy (Appendix C). Taken together with our direction-level analysis,
these results paint a picture of exploration contraction: as reasoning progresses, models concentrate on
established approaches, with subsequent reasoning becoming locally dependent on recent context.


**Why does CoT exploration contract?** An appealing mental model is to view CoT reasoning as a sequential

search process over different regions of the solution space, as illustrated in Figure 1 (left), with each region
representing a different high-level approach to solving the problem. As a CoT expends more computation
developing one approach, a “jump” to a substantially different region may become increasingly difficult
to generate as a natural continuation of the existing reasoning. One possible explanation is that natural
pretraining and midtraining data provide relatively few examples of long reasoning trajectories that
repeatedly abandon established approaches to explore qualitatively different ones. This tendency may
be further reinforced by outcome-reward RL: as reasoning progresses, a newly initiated approach has
progressively less remaining token budget in which to yield a solution. Thus, outcome-based optimization
may favor continued exploitation of established directions over further exploration.



**3.2.** **Do Harnesses Fix CoT Contraction?**


The next question to ask is whether reasoning harnesses can overcome
the exploration contraction observed within individual CoTs. To investigate this, we repeat our direction-level analysis using two representative harnesses: Reasoning Cache (RC) [49], which extends sequential reasoning through compaction, and Recursive Self-Aggregation
(RSA) [41], which combines parallel sampling with iterative aggrega
tion. See Appendix F for details of our harnesses, and Appendix D on
how we generate direction annotations for them.



70


60


50


40


30


20


10



![](../images/source-p6-1.png)



0


|Col1|Col2|Col3|Col4|Col5|Col6|CoT<br>RC|
|---|---|---|---|---|---|---|
|||||||RSA|
||||||||
||||||||
||||||||
||||||||



significant computation on exploring new directions early on. RSA Relative position (token octile)
spends less compute on new directions due to the substantial over
**Figure** 3: _**Analysis of new directions**_

lap in directions between its parallel samples. Importantly, neither _**on TCSBench.**_ The fraction of new diharness eliminates contraction: the proportion of reasoning devoted rections declines with reasoning depth
to new directions declines sharply as additional test-time compute is (measured via the number of sequen
tial turns) across all three harnesses.

allocated. Thus, while these harnesses enable models to reason over
longer horizons, they do not necessarily sustain the exploration of new directions as computation scales.


One possible explanation is that, despite their mechanisms for extending CoTs, both harnesses still largely
rely on the individual CoTs themselves to produce new directions. As in Section 3.1, these CoTs tend to
concentrate on established approaches as reasoning progresses, even when they ultimately fail to solve
the problem. This suggests that sustaining exploration may require more than organizing additional
model calls, architecturally. This motivates studying explicit _exploration orchestration_ .


**3.3.** **Orchestrating Exploration with the** **`LOrE`** **Harness**


How can we overcome exploration contraction? Our previous findings suggest that once a CoT settles on
a promising approach, it devotes progressively less computation to exploring alternatives. Yet developing


6



1 2 3 4 5 6 7 8
Relative position (token octile)



**Figure** 3: _**Analysis of new directions**_
_**on TCSBench.**_ The fraction of new directions declines with reasoning depth
(measured via the number of sequen


tial turns) across all three harnesses.

Training Language Models to Orchestrate Their Own Exploration


an approach in depth and then settling on a final answer is necessary for solving difficult problems. Thus,
rather than preventing this concentration of reasoning altogether, we propose separating the process of
developing individual approaches from deciding which approaches to explore.


ral way to achieve this separation. Here,

containing explored directions and expends

to developing a particular direction, while
the orchestrator uses their findings to decide

**Figure** 4: _**The**_ _**`LOrE`**_ _**harness.**_ The orchestrator proposes directions

which directions to pursue further and what and delegates them to executors running in parallel. The executor
new approaches to try. Crucially, this separa- outputs summaries of its reasoning, which are added to an accumulated
tion allows exploration to proceed through context. This process repeats until the orchestrator decides to stop or

the turn limit is reached. The orchestrator then writes a final answer

explicit “jumps” between directions across

from the accumulated findings.

model calls, rather than relying on such
jumps to emerge spontaneously within a single CoT. Even after substantial computation has been
invested in one approach, the orchestrator can allocate further compute to a qualitatively different
direction without requiring an executor to abandon its ongoing line of reasoning.


**The** **`LOrE`** **harness.** Our multi-agent harness, which we call the **`LOrE`** harness, consists of an orchestrator _𝜋_
and an executor _𝜇_, which may be the same or different LLMs. Given a problem **x**, the harness proceeds for
up to _𝑇_ exploration turns, and maintains an accumulated exploration context _𝐶𝑡_, initialized as _𝐶_ 1 = ∅.
At each turn _𝑡_, we perform the following three operations:



![](../images/source-p7-1.png)

































**Figure** 4: _**The**_ _**`LOrE`**_ _**harness.**_ The orchestrator proposes directions
and delegates them to executors running in parallel. The executor
outputs summaries of its reasoning, which are added to an accumulated
context. This process repeats until the orchestrator decides to stop or
the turn limit is reached. The orchestrator then writes a final answer
from the accumulated findings.



_𝐷𝑡_ = _{𝑑𝑡,𝑘}_ _[𝐾]_ _𝑘_ =1 _[𝑡]_ _[∼]_ _[𝜋]_ [(] _[· |]_ **[ x]** _[, 𝐶][𝑡][,][ ℐ][𝜋]_ [)] _[,]_ (1)

_𝑠𝑡,𝑘_ _∼_ _𝜇_ ( _· |_ **x** _, 𝐶𝑡, 𝑑𝑡,𝑘, ℐ𝜇_ ) _,_ _𝑘_ = 1 _, . . ., 𝐾𝑡,_ (2)

_𝐶𝑡_ +1 = _𝐶𝑡_ _⊕{_ ( _𝑑𝑡,𝑘, 𝑠𝑡,𝑘_ ) _}_ _[𝐾]_ _𝑘_ =1 _[𝑡]_ _[.]_ (3)


Here, _ℐ𝜋_ and _ℐ𝜇_ are the orchestrator and executor instruction prompts, respectively, and _⊕_ denotes
concatenation. First, the orchestrator reasons about the problem and the accumulated findings, then
proposes _𝐾𝑡_ explicit exploration directions _𝐷𝑡_, each specifying a line of investigation. Note that this
set of directions is proposed with a serial CoT and not via independent parallel sampling attempts.
Second, each direction is independently dispatched to an executor, which investigates it and returns a
compact summary _𝑠𝑡,𝑘_ of its findings. These summaries, together with their corresponding directions, are
appended to the exploration context. The updated context is provided to the orchestrator at the next turn,
allowing subsequent exploration decisions to build on previous findings. The orchestrator may choose to
develop promising directions further, revisit earlier approaches, or explore entirely new directions.


At each turn, the orchestrator may either continue exploration or terminate. Upon termination, we
replace the exploration instruction _ℐ𝜋_ with an answer instruction _ℐ𝐴_ and prompt the orchestrator to
produce a final answer using the accumulated context: _𝑦_ _∼_ _𝜋_ ( _· | 𝑥, 𝐶𝑡, ℐ𝐴_ ) _._ Termination may be selected
by the orchestrator itself or forced at an arbitrary depth or after a maximum number of turns _𝑇_ . The
separation between orchestration and execution allows us to scale exploration at the orchestration level,


7

Training Language Models to Orchestrate Their Own Exploration


Table 1: _**Benchmark performance (left) and orchestration behavior (right) for various open-weight models and reasoning**_
_**harnesses.**_ _Solve_ indicates significant problem solving, _Back-Gen_ indicates direction back-generation, _Red_ indicates redundant
directions, while _Term_ indicates early termination on incorrect trajectories. RC and RSA match or outperform the **`LOrE`** harness
for every model on both benchmarks, which indicates that explicit exploration orchestration does not consistently improve
on alternative uses of test-time compute. Under **`LOrE`**, all models exhibit substantial orchestration pathologies, with frequent
premature termination and either redundant delegation or substantive problem-solving within the orchestrator.


**TCSBench** **ArxivMath** **Orch.** **Behavior on TCSBench**


**Model** CoT RC RSA **`LOrE`** CoT RC RSA **`LOrE`** **Solve** _↓_ **Back-Gen** _↓_ **Red** _↓_ **Term** _↓_


by increasing the number of directions considered, while preserving the useful pressure for each executor
to contract toward a solution within a given direction.


**Open-weight LLMs are poor orchestrators of exploration.** Having introduced a harness that, in theory,
should enable explicit exploration across multiple directions, the natural question to ask is whether
pretrained LLMs can already make effective use of it, and whether this ability improves with model scale.
To investigate this, we evaluate several open-weight LLMs on TCSBench and **ArxivMath-0626** [10],
a research-level mathematics benchmark with final-answer evaluation. For each model, we use the
same LLM as both orchestrator _𝜋_ and executor _𝜇_, allowing up to _𝐾_ = 5 directions per turn and _𝑇_ = 8
exploration turns. We compare performance under the **`LOrE`** harness against standard CoT reasoning and
two alternative reasoning harnesses, RC [49] and RSA [41], both with _𝑇_ = 8 sequential turns, sample
three trajectories per problem, and document our results in Table 1. See Appendix O for evaluation
details, Appendix I for the prompts, and Table 9 for test-time compute statistics.


_**Finding**_ _**1:**_ _**The**_ _**LLMs**_ _**we**_ _**study**_ _**do**_ _**not**_ _**benefit**_ _**from**_ _**the**_ _**`LOrE`**_ _**harness.**_ As shown in Table 1, both
Qwen3.5 models and Inkling-2-Small obtain only modest improvements over direct CoT reasoning when
using our harness, despite expending substantially more test-time compute. Moreover, scaling within
the Qwen3.5 family from 9B to 122B [33] does not qualitatively improve the relative effectiveness of
orchestration. DeepSeek-V4-Flash-0731 [9] and Inkling-2-Small [40] both obtain larger gains from the
**`LOrE`** harness. However, both RC and RSA outperform **`LOrE`** for these models, which suggests that these
gains may reflect the models’ ability to benefit from additional sequential test-time computation rather
than effective orchestration specifically. [2] Overall, these findings suggest that simply placing capable LLMs
within an orchestration harness does not enable them to orchestrate exploration effectively.


_**Finding 2:**_ _**LLMs exhibit poor orchestration behaviors.**_ To understand why pretrained models struggle
to make effective use of our harness, we use GPT-5.6-Sol to analyze their orchestration CoTs and identify
three recurring behavioral pathologies that persist despite extensive prompt engineering: _significant_
_problem-solving_, where the orchestrator performs substantive reasoning that should be delegated to an
executor; _back-generation_, where it delegates directions it has already substantially explored itself; and
_redundant directions_, where it proposes directions that largely repeat previous or concurrent work, often
through superficial rewording or other trivial modifications. We report these findings in the right-hand
columns of Table 1. See Appendix E for further details on how we generate these annotations.


2RSA in particular yields strong results, although we note that it consumes significantly more test-time compute than the
other harnesses (Table 9). When we control for test-time compute, RSA performs similarly to RC (Figure 18).


8



![](../images/source-p8-1.png)

Training Language Models to Orchestrate Their Own Exploration


We observe different failure modes across our models. The Qwen3.5 orchestrators frequently propose

redundant directions, with nearly 50% of proposed directions being redundant in the case of Qwen3.5-9B.
DeepSeek-V4-Flash and Inkling-2-Small meanwhile exhibit substantially less redundancy but often perform extensive problem-solving within their orchestration CoTs before delegating directions to executors
that largely reproduce this work. [3] We also observe frequent _premature termination_ : among trajectories
that ultimately fail to solve the problem, all models tend to terminate exploration before exhausting their
budget, with Inkling terminating early nearly 90% of the time. We therefore conclude that our poor
**`LOrE`** harness results stem from poor orchestration behavior. Moreover, there is no particular trend that
indicates that as model size (and hence, pretraining quality) increases, orchestration improves. This
suggests that effective exploration orchestration requires capabilities beyond what can be elicited through
a prompted, pretrained model within a multi-agent harness.



![](../images/source-p9-1.png)




### **4. Learning Exploration Priors via Synthetic Midtraining**

Our results from Section 3 suggest that many existing models lack the behavioral priors required to
effectively orchestrate exploration. We therefore conduct _midtraining_ on synthetic data to instill these
behavioral priors before optimizing the orchestrator end-to-end with RL. Unlike training that targets
improving general problem-solving capabilities, the goal of this midtraining phase is to teach general
orchestration behaviors: proposing promising directions, maintaining diversity, avoiding redundant
exploration, and continuing exploration when useful work remains.


**4.1.** **Constructing Synthetic Demonstrations of Effective Orchestration**


Because existing models are themselves poor orchestrators, we cannot simply distill orchestration rollouts
from a bigger or stronger teacher, particularly when their CoTs exhibit the same pathological behaviors
we aim to correct. Therefore, unlike prior midtraining approaches [46] that directly train on long CoT
traces, we never train on the original CoT used to generate exploration directions. Instead, we use only
final outputs from models together with LLM-based judgments to construct demonstrations of desirable
exploration behavior. Our pipeline consists of three stages (Figure 5):


**Step I: Propose and select directions.** Our data generation pipeline proceeds over multiple turns. At
each turn, we propose up to five candidate directions and select at most three for execution. At each
turn, we generate candidate directions conditioned on the problem and accumulated context, using a
mixture of closed-source and open-weight models (Appendix B). We then use GPT-5.6-Luna to identify
directions that overlap with previous or concurrent directions and rank the remaining candidates by
their expected usefulness for further exploration. Importantly, we do not select directions based on their


3This resembles sequential reasoning with context accumulation, similar to RC [49], which may explain why these models
benefit from the **`LOrE`** harness without outperforming existing reasoning harnesses.


9

Training Language Models to Orchestrate Their Own Exploration


eventual correctness, as even unsuccessful investigations may yield useful information for exploration. We
discard the direction proposers’ CoTs, which often exhibit pathological behaviors identified in Section 3.3.


**Step II: Execute directions and accumulate findings.** We select up to three of the highest-ranked, nonredundant directions from Step I and independently execute each using DeepSeek-V4-Flash-0731. The



resulting findings are summarized and added to the accumulated exploration context. We repeat Steps I and II
until a separate judge (DeepSeek again) determines that the
accumulated findings are sufficient to construct a correct
solution, based on their coverage of the problem’s reference
answer. We then use DeepSeek to generate a final answer
conditioned on this context. We collect the DeepSeek execution and final-answer CoTs for midtraining, as unlike for
orchestration reasoning, learning problem-solving behavior
is actually desirable here.



![](../images/source-p10-1.png)



















step is run only after a final answer has been generated in
Step II. For each turn in the trajectory, we provide DeepSeek **Figure** 5: _**Constructing**_ _**synthetic**_ _**midtraining**_
with the accumulated context available at that point, the _**data.**_ We iteratively propose and select directions,

execute selected ones, and accumulate findings be
candidate directions, and judgments indicating which direc
fore generating a final answer. We discard the pro
tions were selected or rejected. We then prompt DeepSeek poser’s CoT and synthesize orchestration reasoning
to synthesize a forward-looking CoT that reasons about the for the selected directions, and use execution recurrent state of exploration, evaluates both selected and re- ports and final-answer targets for midtraining.
jected directions, and culminates in proposing the selected
ones. Crucially, the synthesized CoT explicitly considers and rejects lower-ranked or redundant directions.
This serves to teach the orchestrator to backtrack in the space of exploration directions rather than
pursuing every idea it generates. We also synthesize orchestration reasoning for the final termination
decision. Given the accumulated context at the end of the trajectory, we instruct DeepSeek to reason about
why the available findings are sufficient to construct a final answer and to conclude exploration without
proposing further directions. In all cases, the model sees neither the original CoTs used to generate
the directions nor the outcomes of future rounds. We further filter out synthesized CoTs containing
substantial problem-solving rather than orchestration reasoning (as detected by GPT-5.6-Luna).


We apply this synthetic midtraining pipeline to Olympiad-style proofs from FineProofs [2] and TCS

problems from TCSTraining (Appendix A.1). Our dataset contains about 30k orchestration examples, 50k
execution examples and 6.5k final-answer examples. We then midtrain Qwen3.5-9B and Qwen3.6-27B
on this dataset to obtain **`LOrE`** -MidT-9B and **`LOrE`** -MidT-27B. See Appendix M for details about our
midtraining procedure, and Appendix B for details about our synthetic training pipeline.


**4.2.** **Midtraining Improves Exploration Orchestration**


We assess whether midtraining enables more effective test-time scaling than the corresponding base

models. We evaluate each model under the **`LOrE`** harness with up to _𝑇_ = 12 orchestration turns, using
the same model as both the orchestrator and executor. As shown in Table 2, midtraining substantially
increases the gains from the **`LOrE`** harness, particularly for the 27B model. On the proof-based benchmarks
most closely aligned with our midtraining data, TCSBench and **IMO-ProofBench** [24], midtraining
also improves direct CoT performance, potentially reflecting improvements in general proof-writing


10





**Figure** 5: _**Constructing**_ _**synthetic**_ _**midtraining**_
_**data.**_ We iteratively propose and select directions,
execute selected ones, and accumulate findings before generating a final answer. We discard the proposer’s CoT and synthesize orchestration reasoning
for the selected directions, and use execution reports and final-answer targets for midtraining.

Training Language Models to Orchestrate Their Own Exploration



|Col1|Col2|Col3|Col4|Qwe<br>LOr|n3.5<br>E-Mid|-9B<br>T-9B|
|---|---|---|---|---|---|---|
|||||LOr|E-RL|-9B|
||||||||
||||||||
||||||||
||||||||
||||||||
||||||||
||||||||


0 1 2 3 4 5 6 7
Exploration turn



**Model** **Inference** **TCSBench** **ArxivMath** **IMO-ProofBench**



4.5


4.0


3.5


3.0


2.5


2.0


1.5


1.0


0.5


0.0







Table 2: _**Benchmark**_ _**performance**_ _**of**_ _**our**_ _**`LOrE`**_ _**midtrained**_ _**models.**_ Midtraining improves performance of the **`LOrE`** harness relative to standard CoT
reasoning. **`LOrE`** evaluation conducted using _𝑇_ = 12 maximum turns.



**Figure** 6: _**New**_ _**directions**_ _**on**_ _**TCSBench**_ for
**`LOrE`** . Both the **`LOrE`** midtrained and RL models continue to explore more new directions
late into reasoning.



abilities. In contrast, direct CoT performance improves by only a limited amount on ArxivMath, an
answer-based benchmark less closely aligned with our training tasks. Nevertheless, midtraining produces
substantial improvements on ArxivMath when evaluated with the **`LOrE`** harness. These results suggest
that the benefits of midtraining extend beyond improving the model’s raw problem-solving capabilities,
and instead reflect the learning of behaviors that support effective exploration through orchestration.


We repeat the behavioral analysis from Section 3.3 to examine how midtraining changes orchestration

behavior (Figure 8). We find that midtraining substantially reduces back-generation, direction redundancy and early termination. We also examine how the average number of new directions changes with
exploration depth. Unlike for the experiments in Section 3 where we only had access to CoT (and therefore
needed to extract directions from them), we now have access to predefined directions produced by the
orchestrator that we can directly analyze. We therefore use GPT-5.6-Sol to categorize each orchestrator
direction directly, and report the results in Figure 6. Unlike the base model, whose exploration contracts
sharply, the midtrained model continues to introduce new directions even late into exploration, maintaining approximately one new direction per exploration turn per trajectory. This improved orchestration
behavior, coupled with greater exploration tendency, provides plausible explanations for our midtrained
model’s significantly improved benchmark performances.



![](../images/source-p11-1.png)




### **5. Improving the Orchestration of Exploration with RL**

Having instilled useful behavioral priors through midtraining, we now apply multi-turn RL to optimize
orchestration for downstream task success. We train both 9B and 27B orchestrators, initialized from
**`LOrE`** -MidT-9B and **`LOrE`** -MidT-27B respectively, with a frozen copy of the midtrained model serving as
the executor. Our procedure builds on standard outcome-reward RL, in which the final-answer reward
is propagated across all orchestration turns, thus optimizing both direction selection and final-answer


11

Training Language Models to Orchestrate Their Own Exploration


Table 3: _**Benchmark**_ _**performance**_ _**of**_ _**our**_ _**`LOrE`**_ _**midtrain**_ _**and**_ _**RL**_ _**models.**_ **`LOrE`** multi-turn RL training results in improved
performance across both models on nearly all benchmarks. **`LOrE`** evaluation conducted using _𝑇_ = 12 maximum turns.



**FrontierScience**

**Olympiad** **HLE-Diamond**



**Model** **TCSBench** **ArxivMath**



**IMO**
**ProofBench**



Qwen3.5-9B (CoT) 11.1 20.8 25.8 54.3 4.6
**`LOrE`** -MidT-9B 26.7 29.9 51.7 62.3 12.4
**`LOrE`** -RL-9B **34.2** **40.6** **62.2** **66.7** **13.3**


Qwen3.6-27B (CoT) 21.3 34.7 44.8 68.3 11.5
**`LOrE`** -MidT-27B 52.9 56.2 **83.6** 71.0 22.8
**`LOrE`** -RL-27B **56.7** **64.6** 82.5 **74.0** **26.5**


generation. We introduce two additional design choices aimed at improving exploration.


**Regularizing outcome-reward RL with an exploration bonus.** Standard outcome-based RL assigns the
same reward to all orchestration decisions within a successful trajectory, regardless of whether individual
directions contribute useful findings, rule out unproductive approaches, or merely duplicate previous work.
Conversely, rewarding only directions that directly contribute to the final answer would overlook the value
of exploratory directions that eliminate bad lines of work. Both strategies therefore provide suboptimal
incentives for sustaining diverse exploration. To address this, we introduce a small _exploration bonus_ that
encourages the generation of useful, nonredundant directions without prescribing which approaches to
pursue. At each orchestration turn, an LLM judge (GPT-5.6-Luna) evaluates proposed directions along
two dimensions: _progress_, whether the direction is likely to advance problem-solving given accumulated
findings, and _redundancy_, whether it overlaps substantially with previous or concurrently proposed
directions. During the first 100 training steps, each direction judged progressive and nonredundant adds
0 _._ 05 to the rollout reward, capped at 0 _._ 25 per turn. We then remove the bonus and continue optimizing
the outcome reward alone. We ablate this schedule in Section 5.3.


**Reusing** **partial** **explorations** **via** **a** **context** **buffer.** Training at greater orchestration depths can
be computationally expensive, as generating each multi-turn rollout from scratch requires repeatedly
sampling the earlier exploration steps. To reduce this cost, we maintain a _context_ _buffer_ of problems
paired with accumulated exploration contexts, initialized from trajectories generated by the midtrained
model and updated with new context as RL proceeds. We store contexts containing up to three completed
exploration turns. For each rollout, we uniformly sample a starting depth up to 2, retrieve a buffered
context at that depth (or start from an empty context for depth 0), and continue exploration from there.
By reusing previously generated context, we can train the orchestrator at greater effective exploration
depths without repeatedly incurring the cost of generating full trajectories from scratch. We also examine
the effect of disabling the context buffer as part of our ablation studies in Section 5.3.


**Implementation details.** We train **`LOrE`** -MidT-9B and **`LOrE`** -MidT-27B using our multi-turn RL algorithm,
with up to _𝑇_ = 8 turns and _𝐾_ = 5 directions per turn. We use CISPO [6] and generate eight parallel
**`LOrE`** trajectories per problem. For each model, a frozen copy of the midtrained model serves as the
executor during training and evaluation. Training combines held-out (from the midtraining dataset)
TCSTraining problems, Olympiad math problems from FineProofs [23], and answer-based research-level
problems from ArXivMath-Training [10]. GPT-5.6 Luna ( `high` ) serves as the evaluator for the rubric-based
problems. We denote the resulting RL-trained models as **`LOrE`** -RL-9B and **`LOrE`** -RL-27B, and train for
approximately 200 optimizer steps. Appendices A, N, and L provide further details about our training
data, RL setup, and judge choice, respectively.


12

Training Language Models to Orchestrate Their Own Exploration



TCSBench
36
33
30
27
24
21
0 300 600 900 1200


57
54
51
48
45
42
0 300 600 900 1200



ArxivMath
40
36
32
28
24
20


66
60
54
48
42
36


Mean tokens generated (k)



IMO-ProofBench
60
55
50
45
40


85
80
75
70
65
60



![](../images/source-p13-1.png)

![](../images/source-p13-2.png)

![](../images/source-p13-3.png)

![](../images/source-p13-4.png)

![](../images/source-p13-5.png)

![](../images/source-p13-6.png)

**Figure** 7: _**Test-time scaling of the**_ _**`LOrE`**_ _**-MidT and**_ _**`LOrE`**_ _**-RL models.**_ We evaluate both RL models at turns _𝑇_ _∈{_ 0 _,_ 2 _, ...,_ 12 _}_ by
forcing final-answer generation at each depth for non-terminated trajectories ( _𝑇_ = 0 corresponds to no exploration turns). We
plot benchmark performance against the mean total number of tokens generated. To compare at matched compute budgets, we
extend the exploration depth of the MidT models beyond _𝑇_ = 12 where possible. Multi-turn RL substantially improves test-time
scaling over midtraining alone, with performance continuing to increase beyond 1M generated tokens.


**5.1.** **Main Results**


We compare **`LOrE`** -RL-9B and 27B against their base CoT and midtrained counterparts in Table 3, and

evaluate all **`LOrE`** models with a maximum of _𝑇_ = 12 orchestration turns. On TCSBench and ArxivMath,
**`LOrE`** RL substantially improves performance over midtraining alone for both model sizes. On IMOProofBench, RL further improves the 9B model, while the 27B model already achieves near-saturating
performance after midtraining, with no additional improvement from RL. We also evaluate on two out-ofdomain benchmarks: **FrontierScience Olympiad** [43] and **HLE-Diamond** [5]. The former consists of
Olympiad-level physics, chemistry and biology problems, while the latter consists of challenging problems
spanning a wide range of scientific and technical topics, including computer science, the natural sciences
and engineering. For HLE-Diamond, we exclude image-based and knowledge-category questions, leaving
us with 347 reasoning problems. RL improves over midtraining on both benchmarks, with particularly
notable gains on HLE-Diamond. These results suggest that the exploration behaviors learned through
**`LOrE`** generalize beyond our training domains.


**`LOrE`** **enables effective test-time scaling.** To investigate how performance scales with test-time compute,
we evaluate our **`LOrE`** models at varying inference budgets and plot performance against mean total
generated tokens in Figure 7. Specifically, we allow up to _𝑇_ = 12 exploration turns and evaluate
performance at intermediate depths by replacing the orchestration instruction with the final-answer
instruction _ℐ𝐴_, which prompts the model to immediately produce an answer using the accumulated
context. This allows us to measure performance as a function of exploration depth, rather than relying
solely on the model’s natural termination decisions. We compare the RL-trained models against their
midtrained counterparts at comparable realized token budgets by increasing the permitted exploration
depth for the midtrained models where necessary (although exact compute matching is not always possible,
as midtrained models tend to terminate exploration earlier, even when given additional turns). We
find that our RL models consistently outperform their midtrained counterparts, and continue improving
beyond one million generated tokens on both TCSBench and ArxivMath. Compute-matched comparisons
against other reasoning harnesses, including RC, RSA and parallel sampling, are provided in Appendix H.


13

Training Language Models to Orchestrate Their Own Exploration


Directions / step



**IMO-**
**ProofBench**





**Policy** **TCSBench** **ArxivMath**





60


40


20





4.5


3.0


|Col1|Col2|Col3|Col4|
|---|---|---|---|
||2|.7<br>4.5||
||2.5|||



7.5


6.0







Base MidT RL


Exploration turns



0

|Pr<br>Ba|oblem-solving<br>ck-generation|
|---|---|
|~~R~~<br>Ea|~~dundancy~~<br>rly termination|
|||
|||

Base MidT RL



4.5

|Col1|Col2|Col3|Col4|
|---|---|---|---|
||~~6~~|~~8~~<br>7.6||
||4.9|||

Base MidT RL



**Figure** 8: _**Orchestration behavior of 9B models across training**_
_**stages.**_ Evaluation on TCSBench using the **`LOrE`** harness with
_𝑇_ = 12. The left panel reports four orchestration pathologies, while
the right panels show the mean number of directions proposed
per turn (top) and exploration turns used (bottom). Midtraining
and RL progressively improve orchestration behavior, while RL
substantially increases exploration breadth and depth.



_CoT inference_
Base 11.1 20.8 25.8
Base + Std. RL 14.9 20.8 30.6
MidT + Std. RL **28.6** **23.6** **45.9**
DS-SFT + Std. RL 27.7 **23.6** 38.6


_**`LOrE`**_ _inference_
Base 13.6 22.2 31.0
Base + Std. RL 23.7 27.8 49.1
MidT + Std. RL 30.2 33.7 55.8
DS-SFT + Std. RL 30.8 36.9 56.8


Table 4: _**Benchmark performance of 9B models trained**_
_**without**_ _**`LOrE`**_ _**multi-turn**_ _**RL.**_ We report performance
under direct CoT (top) and compute-matched **`LOrE`** inference (bottom). Std. RL denotes standard single-turn
CISPO training. While standard RL-trained models benefit from the **`LOrE`** harness, orchestration-specific multiturn RL yields substantially greater improvements.



**`LOrE`** **improves orchestration behaviors.** We repeat the behavioral analysis from Section 3.3 on TCSBench
trajectories generated by **`LOrE`** -RL-9B and report results in Figure 8. We additionally measure the average
number of directions proposed per turn and the number of turns taken before natural termination.
Relative to the midtrained model, RL further reduces substantive problem-solving within the orchestrator,
back-generation of directions, and premature termination on incorrect trajectories. Although direction
redundancy increases slightly, it remains substantially below the base model’s level, despite the RL-trained
model proposing considerably more directions overall. The orchestrator also proposes more directions
per turn and continues exploring for more turns, thus making fuller use of its available compute budget.
Together, these results suggest that RL improves both the separation of orchestration from problem-solving
and the model’s ability to sustain exploration across breadth and depth. We further investigate how
exploration diversity contributes to downstream reasoning performance in Section 6.1.



![](../images/source-p14-1.png)





**5.2.** **Is Specialized Midtraining for Orchestration Necessary?**


Our results so far demonstrate that **`LOrE`** midtraining followed by multi-turn RL to train the orchestrator
substantially improves exploration. But are these training procedures necessary, or could similar gains be
achieved through standard reasoning RL or existing multi-agent RL methods? To investigate this, we
compare **`LOrE`** against simpler training methods, which allows us to directly isolate the importance of
both orchestration-specific midtraining and multi-turn RL.


14

Training Language Models to Orchestrate Their Own Exploration


**Multi-turn orchestration RL outperforms standard reasoning RL.** We compare **`LOrE`** -RL-9B against
three baselines trained with standard CoT RL, initialized from: **(1)** the base Qwen3.5-9B model ( _Base_
_+ Std._ _RL_ ); **(2)** **`LOrE`** -MidT-9B ( _MidT + Std._ _RL_ ); and **(3)** Qwen3.5-9B after distillation from DeepSeek

reasoning trajectories ( _DS-SFT + Std._ _RL_ ). All baselines use CISPO with _𝑁_ = 16 rollouts per problem, 92k
maximum output tokens, and up to 300 gradient steps on the usual RL dataset. For DS-SFT + Std. RL, we
finetune Qwen3.5-9B on DeepSeek CoT solutions to our midtraining problems, sampling demonstrations
to match the total training-token budget of our **`LOrE`** midtraining dataset (about 1.8B tokens). This
provides a data-budget-controlled comparison between orchestration-specific midtraining and standard
reasoning distillation from a strong teacher. We evaluate each baseline under two inference settings: **(1)**
direct CoT reasoning and **(2)** the **`LOrE`** harness, with the baseline model serving as the orchestrator and
**`LOrE`** -MidT-9B model as the executor. To ensure a fair comparison, we increase the maximum exploration
depth for the baseline **`LOrE`** harness runs to approximately match the compute used by **`LOrE`** -RL-9B,
following the protocol used for the MidT models in Figure 7. We report our results in Table 4.


Under direct CoT inference, we find that MidT + Std. RL and DS-SFT + Std. RL substantially outperform
both Base and Base + Std. RL, and also outperform **`LOrE`** -RL-9B on TCSBench and ArxivMath. However,
when evaluated as orchestrators within the **`LOrE`** harness, **`LOrE`** -RL-9B outperforms all baselines, with
particularly large gains on ArxivMath and IMO-ProofBench. Although the standard RL models also
benefit somewhat from using the harness, these gains may arise mostly from their ability to exploit
additional sequential reasoning through accumulated context, as we also observed for DeepSeek-V4-Flash
in Section 3.3. Together, these results suggest that improving a model’s general reasoning capabilities through distillation or standard RL does not translate into better exploration orchestration, thus
highlighting the importance of explicitly training models to orchestrate exploration through **`LOrE`** RL.


**Effective orchestration RL requires suitable behavioral priors.** We investigate whether multi-turn RL
can learn effective orchestration directly from the base model, without our behavioral midtraining stage.
We apply **`LOrE`** RL directly to Qwen3.5-9B, following our standard RL procedure with **`LOrE`** -MidT-9B

as the executor and explicitly prompting the orchestrator to exhibit the desired exploration behaviors.
As shown in Table 5, the resulting model achieves only small improvements over the untrained base
model within the **`LOrE`** harness. We conduct our usual behavioral analysis, which uncovers substantial
pathological orchestration behavior, including substantial premature termination and problem-solving
within the orchestrator. These findings suggest that, without suitable behavioral priors, multi-turn RL
struggles to teach effective orchestration and may instead reinforce prior preferences for solving problems
directly rather than sustaining exploration through delegation.


Next, we evaluate PARL [18], a representative multi-agent RL method that trains an orchestrator to
delegate parallel subtasks to frozen subagents using auxiliary rewards for subagent invocation and task
completion, alongside an outcome reward (see Appendix N.1 for details). We apply PARL training to
Qwen3.5-9B, and find that the resulting model fails to consistently improve over even the untrained
CoT baseline. Further analysis reveals the same behavioral pathologies as in the previous experiment.
We hypothesize that PARL is better suited to tasks that admit relatively natural decompositions, such as

browsing and software engineering (tasks the PARL authors evaluate their method on), where pretrained
models already possess useful priors for delegating subtasks (see our discussion in Section 2). In contrast,
open-ended reasoning requires identifying and exploring uncertain, potentially competing directions,
which are behaviors that do not emerge from rewarding parallel delegation alone.


Finally, we compare against a model trained to utilize Reasoning Cache (RC) [49], a reasoning harness for
scaling sequential test-time compute. RC trains models to iteratively improve their solutions by reasoning


15

Training Language Models to Orchestrate Their Own Exploration



Table 5: _**Benchmark performance of baseline RL methods.**_ All
models start from Qwen3.5-9B. Direct **`LOrE`** applies **`LOrE`** RL
without midtraining. PARL uses spawning-based multi-agent
RL for training and the same harness for inference. Trained
RC uses compaction-based training and inference. All tested
RL baseline methods significantly underperform **`LOrE`** .



Table 6: _**TCSBench**_ _**performance**_ _**under**_ _**orchestrator**_ _**and**_
_**executor model swaps.**_ We evaluate larger models as orchestrators or executors within the **`LOrE`** harness. Δ CoT denotes
improvement over direct CoT inference with the larger model.
The **`LOrE`** -RL-27B orchestrator achieves the highest performance when paired with a larger executor, outperforming
configurations that use the larger model as orchestrator.


**Orchestrator** **Executor** **Score** Δ **CoT**


DeepSeek-V4-Flash DeepSeek-V4-Flash 61.3 +10.9
**`LOrE`** -RL-27B DeepSeek-V4-Flash **68.2** **+17.8**
DeepSeek-V4-Flash **`LOrE`** -MidT-27B 58.3 +7.9


Inkling-2-Small Inkling-2-Small 69.0 +5.0
**`LOrE`** -RL-27B Inkling-2-Small **74.1** **+10.1**
Inkling-2-Small **`LOrE`** -MidT-27B 67.0 +3.0



**Training / Inference** **TCSBench** **ArxivMath**



**IMO-**
**ProofBench**



Base / CoT 11.1 20.8 25.8
Direct **`LOrE`** RL / **`LOrE`** 13.4 21.9 32.2
PARL / PARL 19.0 12.5 29.4
Trained RC / RC 29.9 22.9 51.1



from compact summaries of previous CoTs, which enables serial exploration without relying on a single
long reasoning trajectory. Unlike **`LOrE`**, however, RC relies on exploration directions to emerge implicitly
within individual CoTs, rather than explicitly learning to coordinate exploration across directions. We
train Qwen3.5-9B using the standard RC training protocol (see Appendix F), allowing for _𝑇_ = 12 RC
turns. While our RC model improves substantially over the base model, it still significantly underperforms
**`LOrE`** -RL-9B across all three benchmarks. This suggests that explicitly allocating test-time compute
to identifying and delegating promising exploration directions is more effective than relying on new
directions to emerge implicitly through repeated CoT reasoning.



![](../images/source-p16-1.png)





**5.3.** **Ablating the Components of** **`LOrE`**


Having established the importance of **`LOrE`** orchestration training, we now investigate which components
of **`LOrE`** contribute to its effectiveness. In particular, we ask how performance depends on the capabilities
of the orchestrator and executor, which roles benefit from targeted training, and how our RL design
choices (the exploration bonus and context buffer) affect downstream performance.


**Trained orchestrators can effectively leverage stronger executors.** We investigate how orchestration
and execution capabilities interact by swapping the orchestrator and executor roles between **`LOrE`** -RL-27B
and two stronger general-purpose models, DeepSeek-V4-Flash-0731 and Inkling-2-Small. As shown
in Table 6, using these larger models as orchestrators, either with themselves or with our midtrained
27B executor, yields worse performance than using them as executors under our trained **`LOrE`** -RL-27B
orchestrator. Conversely, we find that pairing our trained orchestrator with these stronger executors
outperforms configurations in which the larger models orchestrate their own exploration.


16

Training Language Models to Orchestrate Their Own Exploration



Midtraining



Final
answer



Orch.



RL



**IMO-**
**ProofBench**



Orch. Exec.



Final
answer



**Configuration** **TCSBench** **ArxivMath**



0


−5


−10


−15

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|.0|-4.9|-5.8<br><br>-4.9|7.2|
|-8<br>11.1|-9.3<br><br>11.2|7|-|
||-|13.||


|Col1|Col2|Col3|
|---|---|---|
||||
|-6.5|-6.1<br>|-6.8|
|5|11.4<br>-9.6||
|3|-||



TCSBench ArxivMath IMO-ProofBench


**Figure** 9: _**Benchmark performance change for 9B models when**_
_**specific**_ _**training**_ _**roles**_ _**are**_ _**omitted.**_ Midtraining removes the
named role’s demonstrations and uses the base model for that role
at evaluation. RL omits optimization of the named role. Removal
of any training role negatively impacts **`LOrE`** performance.



_Exploration-bonus schedule_
No bonus 31.8 33.3 55.9
Always-on 32.1 34.1 60.3


_Context buffer_
w/o buffer **34.5** 37.5 **62.2**


Table 7: _**Benchmark performance of 9B**_ _**`LOrE`**_ _**-RL models**_
_**under different RL ablations.**_ Removing the exploration
bonus or retaining it throughout training reduces performance. Context reuse enables training at greater depths
while maintaining comparable downstream performance.



Our findings highlight three important points. First, while our work focuses primarily on improving
orchestration, execution quality is also important, as incorrect executor findings may propagate through
the accumulated exploration context and “poison” subsequent orchestration and final answer reasoning.
Crucially, however, execution quality can be improved by substituting a stronger existing model as the
executor, without requiring additional orchestration training. Second, strong general-purpose reasoning
capabilities do not necessarily translate into effective orchestration, as is consistent with the behavioral
limitations identified in Section 3. Third, our trained orchestrator can effectively direct much stronger
executors, which suggests that specialized orchestration training and stronger execution capabilities are
complementary approaches to improving **`LOrE`** performance.


**Removing** **role-specific** **training** **degrades** **performance.** Next, we ablate the roles included in midtraining and RL. For midtraining, we omit the training samples corresponding to one of orchestration,
execution, or final-answer generation, and substitute the base model for that role during evaluation, and
report our results in Figure 9. We find that removing data for any of these roles reduces performance
across all three benchmarks. Omitting executor training has the greatest effect on TCSBench and IMOProofBench, while omitting orchestrator training has the greatest effect on ArxivMath. These results
suggest that midtraining improves multiple complementary capabilities: proposing useful directions,
executing them, and synthesizing their findings into the correct final answer. For RL, we separately ablate
optimization of the direction generation (orchestration) and final-answer generation, while keeping all
other design choices the same. Both ablations reduce performance substantially across all benchmarks.
This suggests that learning to select effective exploration directions and learning to use exploration
findings when writing final answers both contribute substantially to the benefits of multi-turn RL.


**Early exploration regularization improves RL.** We ablate our RL exploration bonus by either removing
it entirely or retaining it throughout the entire RL training run rather than removing it halfway. We
report our results in Table 7. We find that removing the bonus consistently reduces performance while
also reducing the mean number of proposed directions per turn from 4.5 (in our default setup) to less
than 2. Retaining the bonus throughout all of training also underperforms our default schedule, and this
time we see an increase in the number of proposed directions per turn to about 6.2, with a corresponding
reduction in the mean number of exploration turns from 7.6 to 6.3. These results suggest that the
exploration bonus helps prevent an early collapse in exploration breadth, but that excessive regularization


17

Training Language Models to Orchestrate Their Own Exploration


can favor breadth at the expense of sustained exploration across turns. Applying the bonus only during
early training therefore provides a useful balance by encouraging diverse exploration initially before
allowing outcome rewards to determine which exploration strategies are most effective.


**Context reuse reduces training cost without sacrificing performance.** We now ablate the RL context
buffer, which serves to reduce the cost of generating multi-turn rollouts by reusing previously generated
partial explorations. We train with up to _𝑇_ = 8 turns and allow rollouts to start from buffered contexts
containing up to two completed turns. Without the buffer, every rollout must begin from scratch, so
we reduce the training horizon to _𝑇_ = 5 to approximately match rollout compute. We evaluate both
models under the same inference configuration, with up to _𝑇_ = 12 turns. As shown in Table 7, the two
configurations are broadly comparable, with a modest advantage for the buffered model on ArxivMath.
Notably, even the unbuffered model trained with only _𝑇_ = 5 turns achieves strong performance when
evaluated at _𝑇_ = 12, which demonstrates that the learned orchestration behaviors can generalize beyond
the training horizon. This suggests that relatively short-horizon RL training can suffice for effective
orchestration at substantially greater inference depths, although training at greater depths may eventually
be necessary to sustain further improvements as test-time compute is scaled beyond _𝑇_ = 12.



![](../images/source-p18-1.png)




### **6. The Dynamics of Orchestrating Exploration**

Our experiments in Section 5 established the effectiveness of **`LOrE`** and identified the design choices
responsible for its improvements. In this section, we conduct a deeper investigation into how learned
exploration works. In particular, we study whether exploring diverse directions contributes to performance
beyond simply increasing test-time compute (i.e., whether improving diversity of directions matters),
and why the benefits of learned orchestration eventually plateau as exploration progresses.


**6.1.** **Does Exploration Diversity Matter?**


Does **`LOrE`** benefit specifically from exploring diverse directions, or do its gains arise from the more
general benefits of additional test-time compute? **`LOrE`** could, for instance, improve performance simply
by providing additional sequential compute to refine and verify existing work, or by enabling more
independent solution attempts through parallel execution. Neither mechanism requires exploring more
broadly, and both could be amplified through training within existing reasoning harnesses. We therefore
test whether the diversity of exploration contributes to performance at all.


**Parallel exploration over directions provides gains beyond additional sequential compute.** We first
test whether **`LOrE`** ’s gains can be recovered through sequential compute alone. If so, allocating the same
compute to fewer directions per turn but allowing more turns should yield comparable performance.
Concretely, we evaluate **`LOrE`** -RL-9B while restricting execution to the first _𝐾_ _∈_ 1 _,_ 3 directions proposed
at each turn (replacing our default of _𝐾_ = 5). We compensate for smaller _𝐾_ by allowing for more turns,


18

Training Language Models to Orchestrate Their Own Exploration



IMO ProofBench
64


56


48


40


0 300 600 900



36

32

28

24



TCSBench



![](../images/source-p19-1.png)

20
0 400 800 1200 1600



ArxivMath
42

36

30

24

18
0 400 800 1200 1600

Mean tokens generated (k)



![](../images/source-p19-2.png)

![](../images/source-p19-3.png)

**Figure** 10: _**Depth-**_ _**vs.**_ _**breadth**_ _**tradeoff**_ _**for**_ _**test-time**_ _**scaling**_ _**performance**_ _**of**_ _**`LOrE`**_ _**-RL-9B.**_ We evaluate the default _𝐾_ = 5
run at turns _𝑇_ _∈{_ 0 _,_ 2 _, ...,_ 12 _}_ by forcing final-answer generation at each depth for non-terminated trajectories. We plot
benchmark performance against the mean total number of tokens generated. We then evaluate at _𝐾_ = 1 and _𝐾_ = 3, and
adjust the corresponding maximum turns _𝑇_ in order to compare against our default configuration at matched compute
budgets. Maintaining sufficient parallel breadth generally yields better performance than compensating for fewer directions
with additional sequential depth, particularly on TCSBench and ArxivMath.


and compare performance at matched token budgets. We illustrate our results in Figure 10.


Even when compensated with additional sequential exploration turns, restricting breadth to _𝐾_ = 1 or
_𝐾_ = 3 fails to recover the performance of _𝐾_ = 5 on TCSBench and ArxivMath. On IMO-ProofBench,
_𝐾_ = 3 achieves comparable performance to _𝐾_ = 5, suggesting that less parallel exploration may suffice
on relatively easier problems. Interestingly, the improvements with increasing _𝐾_ are not always positive,
with _𝐾_ = 1 and _𝐾_ = 3 performing similarly on TCSBench and ArxivMath. One possible explanation is
that sufficiently challenging problems require broader exploration before good approaches are discovered.
Overall, our results suggest that sequential depth cannot always substitute for broader parallel exploration,
particularly on challenging problems.


**Reducing direction diversity at matched compute**
**hurts** **performance.** Next, we test whether **`LOrE`** **Directions** **IMO-**

**retained** **TCSBench** **ArxivMath** **ProofBench**

merely benefits from additional independent execution

_𝐷_ = 1 29.0 32.6 57.8

attempts. We evaluate **`LOrE`** -RL-9B while restricting the

_𝐷_ = 2 31.8 36.8 61.9


turn _𝑡_, let _𝐾𝑡_ be the number of directions proposed by
the orchestrator. We retain the first _𝑑𝑡_ = min( _𝐷, 𝐾𝑡_ ) Table 8: _**Benchmark performance of**_ _**`LOrE`**_ _**-RL-9B under**_

_**reduced exploration-direction diversity.**_ We replace dis
directions in their original generation order and re
tinct directions proposed by the orchestrator with dupli
place the remaining _𝐾𝑡_ _−_ _𝑑𝑡_ directions with duplicates cates. Exploring a greater diversity of directions consissampled uniformly from those retained. We execute all tently improves performance.
_𝐾𝑡_ directions, with _𝑇_ = 12 as usual. Since execution
remains stochastic, repeated directions can still yield different findings, much as in parallel sampling.
Unlike the preceding breadth-depth experiment, which trades parallel for sequential compute, this
experiment holds the compute allocation fixed and therefore tests whether explicitly proposing distinct
directions provides benefits beyond stochastic exploration.


We report our findings in Table 8. We find that replacing distinct directions with duplicates consistently

lowers performance, with especially large effects on the research-level benchmarks TCSBench and
ArxivMath. Retaining two directions recovers some of this gap but remains below the unaltered setup.
These results suggest that allocating execution attempts to distinct high-level directions is more useful
than repeatedly investigating fewer directions even when we are allowed to perform independently
sampled rollouts, particularly on open-ended problems.


19



**Directions**



**retained** **TCSBench** **ArxivMath**



**IMO-**
**ProofBench**



_𝐷_ = 1 29.0 32.6 57.8
_𝐷_ = 2 31.8 36.8 61.9



Table 8: _**Benchmark performance of**_ _**`LOrE`**_ _**-RL-9B under**_
_**reduced exploration-direction diversity.**_ We replace distinct directions proposed by the orchestrator with duplicates. Exploring a greater diversity of directions consistently improves performance.

Training Language Models to Orchestrate Their Own Exploration



**New directions contribute key ideas throughout exploration.** Finally, we investigate whether exploring new directions continues to
yield useful findings at later stages of reasoning. We analyze successful **`LOrE`** -RL-9B trajectories on TCSBench (defined as scoring _≥_ 5 _/_ 7)
with up to _𝑇_ = 12 turns. First, we use GPT-6.1-Sol ( `medium` ) to
classify each executed direction as a new direction, continuation, or
verification, following Section 3.1 and Appendix D. Second, we use
GPT-6.1-Sol to identify _key directions_, defined as directions that make
explicit contributions (as judged by GPT-6.1-Sol) toward satisfying
at least one item in the rubric. We then analyze these annotations
cumulatively backward from each turn cutoff, considering key directions executed at that turn or any subsequent turn. This allows us
to examine whether important directions continue to emerge late
in exploration and whether they originate from new directions.



100
80
60
40
20
0



|Col1|Col2|N|ew-dir. s|hare of|key dir|s|
|---|---|---|---|---|---|---|
||||||||
||||||||
||||||||
||||||||


2 3 4 5 6 7
Turn cutoff (inclusive)



**Figure** 11: _**Key**_ _**directions**_ _**identified**_
_**across**_ _**turns**_ _**in**_ _**successful**_ _**`LOrE`**_ _**-RL-9B**_
_**rollouts.**_ The orange line plots the % of
rollouts containing at least one key direction at or after each cutoff. The blue line
plots the % of key directions at or after
each cutoff that are classified as new directions. New key directions continue to
emerge late into exploration.



Figure 11 reports two complementary statistics at each exploration turn: the fraction of successful
trajectories containing at least one key direction at or after that turn, and the fraction of these later
key directions classified as new directions. We find that key directions continue to emerge well into
exploration: half of successful trajectories contain at least one key direction at turn five or later, and
20% contain one at turn seven or later. Moreover, new directions account for a substantial fraction of
these contributions. These findings suggest that exploring new directions continues to produce important
results even after many turns.



![](../images/source-p20-1.png)





**6.2.** **Why does** **`LOrE`** **Eventually Plateau?**


Although **`LOrE`** sustains productive exploration beyond 1M tokens, its performance eventually plateaus
(Figure 7). What prevents further progress as we spend test-time compute? One obvious limitation

is the accumulation of execution errors: over multiple turns, incorrect findings from executors may
propagate through the accumulated context. Indeed, our executor-swapping experiments in Section 5.3
demonstrate that stronger executors can substantially improve **`LOrE`** performance, likely by reducing the
rate at which execution errors are accumulated. While this effect may be significant, improvements to the
general reasoning and problem-solving capabilities of LLMs will likely produce more reliable executors.
This offers a straightforward avenue for mitigating this limitation using normal RL techniques.


In this section, we therefore study a second possibility that is more directly related to our central question
of how models orchestrate exploration: that the orchestrator itself becomes increasingly committed to
existing directions as exploration progresses, making it difficult to abandon unsound approaches and
pursue alternatives. This would suggest that _**exploration**_ _**contraction**_ _**persists**_ _**even**_ _**under**_ _**learned**_
_**orchestration**_, despite its substantially delayed onset relative to standard CoT reasoning. We investigate


20

Training Language Models to Orchestrate Their Own Exploration



(a)



100


80


60


40


20


0



100


75


50


25


0



|Col1|Col2|Col3|Col4|Pr<br>U|Col6|omising<br>nclear|Col8|
|---|---|---|---|---|---|---|---|
|||||U|U|nsound||
|||||U||||
|||||||||


1 2 4 6 8 10
Exploration turn



(b)



|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||Promisin<br>Unclear<br>||
|||Unsound||
|||||


1–3 4–6 7–9
Turn pursued



(c)


|13|New|Old|Col4|
|---|---|---|---|
||33|~~4~~|~~9~~|
|87|67|~~5~~|~~1~~|



0

1–3 4–6 7–9
Turn unsound approach pursued





100


75


50


25







**Figure** 13: _**Understanding**_ _**`LOrE`**_ _**’s**_ _**test-time**_ _**plateau.**_ **(a)** Quality of approaches pursued by each turn’s directions. The
orchestrator generally avoids directions with unsound underlying approaches. **(b)** Rate of abandonment of approaches of
varying quality. The orchestrator’s tendency to abandon unsound approaches reduces with depth. **(c)** Directions pursued
after abandoning an unsound approach, grouped by the turn at which it was pursued. The orchestrator increasingly explores
directions with old underlying approaches with increasing depth. All experiments conducted on **`LOrE`** -RL-27B on ArxivMath.


this possibility by examining the gap between sequential exploration and independent sampling, followed
by analysis of how the orchestrator’s tendency to abandon bad approaches changes with depth.


**Parallel sampling and the limits of orchestration-based exploration.** To begin, we investigate the
pass@ _𝑘_ performance of **`LOrE`** on ArxivMath. We independently sample _𝑘_ complete **`LOrE`** trajectories, each
with up to _𝑇_ = 12 orchestration turns, and measure the probability that at least one trajectory produces
the correct answer. As shown in Figure 12, pass@ _𝑘_ continues to improve substantially with _𝑘_ . Together
with the plateau in test-time scaling (Figure 7), this suggests that **`LOrE`** does not recover all the benefits



of parallel exploration through additional orchestration turns, as individual trajectories can stop making progress even on problems that the
same policy can solve from a fresh start. One possible explanation is that
accumulated context, which independent restarts discard, increasingly
constrains the orchestrator to established approaches, including bad
ones. We investigate this hypothesis in the following experiment.


**The orchestrator becomes increasingly committed to unsound ap-**
**proaches.** We analyze directions proposed by **`LOrE`** -RL-27B on ArxivMath. For each direction, we use GPT-6.1-Sol to identify the underlying
approach it pursues and, based on the reference solution, classify this
approach as _promising_ (useful towards solving the problem), _unsound_
(unable to succeed even if executed correctly), or _unclear_ . Since the same

approach is often pursued by several directions across turns, we then
track how approaches evolve over the course of each trajectory. We say
the orchestrator _abandons_ an approach if no direction in the next three
turns continues to pursue it. We illustrate our findings in Figure 13.



![](../images/source-p21-1.png)

**Figure** 12: _**Pass@**_ _𝑘_ _**scores on Arxiv-**_
_**Math.**_ We independently sample _𝑘_
complete **`LOrE`** trajectories, and report the probability that at least one
produces the correct answer. Performance improves with additional
independent samples.



75


60


45


30



2 4 6 8 10 12
Sampled trajectories (k)



9B Base
9B std. RL
LOrE-RL-9B



27B Base
27B std. RL
LOrE-RL-27B



Our experiment reveals three findings. First, the fraction of directions independent samples.
pursuing unsound approaches remains relatively stable across turns
(Figure 13(a)), so the orchestrator does not increasingly pursue them at greater depths. Second, while

the orchestrator initially abandons unsound approaches far more readily than promising ones, this
selectivity declines substantially with depth (Figure 13(b)). Third, even after abandoning an unsound
approach, it increasingly returns to previously explored approaches rather than pursuing new ones
(Figure 13(c)). This growing persistence is costly: each turn spent on an unsound approach adds its

findings to the accumulated context, where subsequent directions and executors may build on them.


21

Training Language Models to Orchestrate Their Own Exploration


This diverts compute from better alternatives and propagates flawed results into the final answer, likely
contributing to the plateau in test-time scaling.


**Targeted** **feedback** **does** **not** **fully** **restore** **the** **ability** **to** **abandon** **unsound** **approaches.** Does the
orchestrator persist with unsound approaches because it fails to recognize their flaws, or because it
struggles to move away from them even once these flaws are identified? To investigate, we resume
**`LOrE`** -RL-27B trajectories from intermediate states where an unsound approach is still being pursued
and has not been explicitly rejected. We allow up to three additional orchestration turns and compare
two conditions: continuing without intervention, and providing an oracle hint identifying the current
approach as unsound, without revealing a correct approach.



As shown in Figure 14, oracle hints consistently increase the
likelihood of abandoning unsound approaches, suggesting
that recognizing their flaws can help redirect exploration.
However, this improvement is small and does not overcome
the difficulty of abandoning unsound approaches at later
depths: even with oracle hints, late-stage continuations
abandon unsound approaches less often than early-stage
continuations without any intervention. The orchestrator’s
increasing commitment to unsound approaches therefore
cannot be explained solely by a failure to recognize flaws.
Rather, these results suggest that the issue is behavioral,
with the orchestrator becoming increasingly unwilling to
abandon bad approaches even if it knows they are unsound.


**Why does exploration contraction persist in** **`LOrE`** **?** We hy


![](../images/source-p22-1.png)

**Figure** 14: _**Abandonment of unsound approaches**_
_**under**_ _**targeted**_ _**feedback**_ _**at**_ _**different**_ _**turns.**_ We
compare continuation without intervention against
oracle hints identifying unsound approaches at
early, middle, and late exploration turns. Oracle
hints increase the likelihood of abandoning unsound approaches, but become less effective at
greater exploration depths.



80


60


40


20


0



Early
(1–3)



Mid
(4–6)





(4–6) (7+)

Restart turn



Late



pothesize that contraction persists because the orchestrator, hints increase the likelihood of abandoning unlike a single CoT, conditions exploration on a growing con- sound approaches, but become less effective at

greater exploration depths.

text containing prior work. **`LOrE`** accumulates this context
far more slowly than a CoT, as it retains only compact execution summaries rather than every generated
token, which likely contributes to the delayed onset of contraction. Additionally, during this time, the
orchestrator is able to explore several different directions in parallel, which provides broader coverage of
the search space. Nevertheless, the accumulated context becomes increasingly dominated by findings
from established approaches, making qualitatively different directions progressively harder to generate
as natural language continuations, as observed within CoTs in Section 3. Outcome-based RL then further
reinforces this by rewarding the orchestrator for producing a final answer within the allotted budget.
Thus, while orchestration substantially delays contraction, it does not remove the underlying dependence
on accumulated context. This motivates future work on context management within the **`LOrE`** harness
that preserves useful findings while discarding unproductive context that may reinforce contraction.



![](../images/source-p22-2.png)





22

Training Language Models to Orchestrate Their Own Exploration

### **7. Conclusion and Future Work**


In this paper, we characterized and then studied _exploration_ _contraction_, the tendency for LLMs to
devote progressively less of their CoT reasoning to exploring new directions as reasoning progresses. We
showed that this contraction occurs even in incorrect trajectories, where exploring qualitatively different
approaches may be necessary for further progress, and that existing reasoning harnesses do not resolve
it, as they still rely on individual CoTs to implicitly explore and discover new directions. Multi-agent
orchestration offers a natural way to reduce contraction by **(1)** separating the decision of which directions
to explore from their execution, which allows the orchestrator to reason explicitly about directions and
“jump” between them across model calls; **(2)** enabling multiple directions to be explored in parallel; and
**(3)** accumulating only compact summaries of execution findings rather than full reasoning traces, which

slows the growth of context that drives contraction. However, we found that existing open-weight LLMs
are poor orchestrators of exploration, and that this ability does not reliably improve with scale.


To address this, we introduced **`LOrE`**, which combines synthetic midtraining with multi-turn RL to teach
the orchestrator to orchestrate exploration across complementary directions. Our 9B and 27B models
improve performance and scale test-time compute on challenging benchmarks across computer science,
mathematics, and the natural sciences, with gains continuing beyond 1M tokens of test-time compute.
Our analyses further show that explicitly exploring diverse directions through orchestration provides
benefits to performance beyond additional scaling of sequential/parallel compute.


There are several promising directions for future work. In Section 6, we discuss an important remaining
challenge: learned orchestration delays exploration contraction, but individual trajectories still plateau on
problems that the same policy can solve from a fresh start. Although **`LOrE`** explores the search space far
more effectively than standard CoT (by benefitting from the sampling of parallel directions, as we show
in Section 6.1), the substantial gains from pass@ _𝑘_ sampling over complete **`LOrE`** trajectories suggest that
there exists considerable room for improvement. Our subsequent analysis showed that, as exploration
deepens, the orchestrator struggles to abandon unsound approaches and pursue new alternatives, even
when explicitly told that its current approach is unsound. These observations motivate training the
orchestrator explicitly for recovery from unsuccessful exploration, including learning when to revisit
earlier assumptions and when to make larger transitions between approaches. However, it remains
unclear whether repeatedly alternating between synthetic midtraining and multi-turn RL is the right
way to achieve this. Can we automate this process, or develop methods that avoid eventual contraction
altogether? One promising direction is adaptive context management for the orchestrator that preserves
useful findings while reducing commitment to unproductive directions.


Another important direction concerns RL training for such multi-agent systems more broadly. Our
problems do not admit a natural decomposition into independent parallel subtasks, and exploration
directions often overlap, which complicates credit assignment: how should rewards be attributed to
individual directions according to their contributions to eventual success? Relying on outcome rewards
alone sidesteps this question, but in our experience requires substantial sampling compute and yields
slower learning than standard reasoning RL. This motivates developing training mechanisms that help
models understand how their proposed directions contribute to downstream progress and to anticipate
the consequences of their exploration decisions.


23

Training Language Models to Orchestrate Their Own Exploration

### **Acknowledgements**


We thank Lewis Tunstall, Apurva Gandhi, Max Sobol Mark, Anikait Singh, Sreyas Venkataraman, Gene
Yang, members of the CMU AIRe lab, as well as the broader CMU community for informative feedback
and discussions that shaped this work. AK and IW thank the audience from the CMU ML seminar, the
Columbia data science and ML seminar, and the CMU agents and RL seminar for feedback and questions
on earlier versions of this work. AK and VG thank Pat Shafto for feedback and discussions. This work
was supported primarily by a DARPA expMATH grant, along with an Amazon gift. IW is supported by a
Croucher fellowship and YQ is supported by an Amazon AI fellowship.


We thank Modal, the Orchard cluster of the FLAME center at CMU, and the ABCI cluster at AIST via

the Frontia project for compute resources. We thank Schmidt Sciences for also providing access to GPU
resources that helped with some of the earlier results in this project. We thank OpenAI and Google Cloud
for API credits for GPT and Gemini models respectively. We thank Amazon for providing AWS credits
that supported some of the evaluations in this work.

### **References**


[1] Milad Aghajohari, Kamran Chitsaz, Amirhossein Kazemnejad, Sarath Chandar, Alessandro Sordoni,

Aaron Courville, and Siva Reddy. The markovian thinker: Architecture-agnostic linear scaling of
reasoning. In _International Conference on Learning Representations_, volume 2026, pages 46743–
46765, 2026.


[2] Edward Beeching, Jasper Dekoninck, Jia Li, Yuxiao Qu, Amrith Setlur, Ian Wu, Aviral Kumar, and

Lewis Tunstall. Fineproofs sft dataset: Mathematical olympiad problems with chain-of-thought
reasoning. `[https://huggingface.co/datasets/lm-provers/FineProofs-SFT](https://huggingface.co/datasets/lm-provers/FineProofs-SFT)`, 2026.


[3] Bradley Brown, Jordan Juravsky, Ryan Ehrlich, Ronald Clark, Quoc V. Le, Christopher Ré, and

Azalia Mirhoseini. Large language monkeys: Scaling inference compute with repeated sampling,
2024. URL `[https://arxiv.org/abs/2407.21787](https://arxiv.org/abs/2407.21787)` .


[4] Ziyang Cai, Christos Ziakas, Vasilis Kontonis, Tim Pearce, Siddhartha Sen, Akshay Krishnamurthy,

Shivam Garg, and Dimitris Papailiopoulos. Fork-and-flush: Escaping idea basins in autoresearch
agents, 2026. URL `[https://arxiv.org/abs/2610.07447](https://arxiv.org/abs/2610.07447)` .


[5] Center for AI Safety, Scale AI, and HLE Contributors Consortium. A benchmark of expert-level

academic questions to assess AI capabilities. _Nature_, 649:1139–1146, 2026. doi: 10.1038/
s41586-025-09962-4. URL `[https://arxiv.org/abs/2501.14249](https://arxiv.org/abs/2501.14249)` .


[6] Aili Chen, Aonian Li, Bangwei Gong, Binyang Jiang, Bo Fei, Bo Yang, Boji Shan, Changqing Yu,

Chao Wang, Cheng Zhu, et al. Minimax-m1: Scaling test-time compute efficiently with lightning
attention. _arXiv preprint arXiv:2506.13585_, 2025.


[7] Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser, Matthias

Plappert, Jerry Tworek, Jacob Hilton, Reiichiro Nakano, Christopher Hesse, and John Schulman.
Training verifiers to solve math word problems, 2021. URL `[https://arxiv.org/abs/2110.14168](https://arxiv.org/abs/2110.14168)` .


[8] Cursor Research. Composer 2 technical report, 2026. URL `[https://arxiv.org/abs/2603.24477](https://arxiv.org/abs/2603.24477)` .


24

Training Language Models to Orchestrate Their Own Exploration


[9] DeepSeek-AI. Deepseek-v4: Towards highly efficient million-token context intelligence, 2026.


[10] Jasper Dekoninck, Nikola Jovanović, Tim Gehrunger, Kári Rögnvaldsson, Ivo Petrov, Chenhao Sun,

and Martin Vechev. Beyond benchmarks: Matharena as an evaluation platform for mathematics
with llms. 2026. URL `[https://arxiv.org/abs/2605.00674](https://arxiv.org/abs/2605.00674)` .


[11] Yilun Du, Shuang Li, Antonio Torralba, Joshua B. Tenenbaum, and Igor Mordatch. Improving

factuality and reasoning in language models through multiagent debate. In _Proceedings of the 41st_
_International Conference on Machine Learning_, volume 235, pages 11733–11763. PMLR, 2024.


[12] Tony Feng, Trieu H Trinh, Garrett Bingham, Dawsen Hwang, Yuri Chervonyi, Junehyuk Jung,

Joonkyung Lee, Carlo Pagano, Sang-hyun Kim, Federico Pasqualotto, et al. Towards autonomous
mathematics research. _arXiv preprint arXiv:2602.10177_, 2026.


[13] Apurva Gandhi, Satyaki Chakraborty, Xiangjun Wang, Aviral Kumar, and Graham Neubig. Recursive

agent optimization, 2026. URL `[https://arxiv.org/abs/2605.06639](https://arxiv.org/abs/2605.06639)` .


[14] Kanishk Gandhi, Ayush Chakravarthy, Anikait Singh, Nathan Lile, and Noah D. Goodman. Cognitive

behaviors that enable self-improving reasoners, or, four habits of highly effective stars, 2025. URL
`[https://arxiv.org/abs/2503.01307](https://arxiv.org/abs/2503.01307)` .


[15] Shibo Hao, Yi Gu, Haodi Ma, Joshua Hong, Zhen Wang, Daisy Wang, and Zhiting Hu. Reasoning

with language model is planning with world model. In _Proceedings_ _of_ _the_ _2023_ _Conference_ _on_
_Empirical Methods in Natural Language Processing_, pages 8154–8173. Association for Computational
Linguistics, 2023. doi: 10.18653/v1/2023.emnlp-main.507.


[16] Devvrit Khatri, Lovish Madaan, Rishabh Tiwari, Rachit Bansal, Sai Surya Duvvuri, Manzil Zaheer,

Inderjit S. Dhillon, David Brandfonbrener, and Rishabh Agarwal. The art of scaling reinforcement
learning compute for llms, 2025. URL `[https://arxiv.org/abs/2510.13786](https://arxiv.org/abs/2510.13786)` .


[17] Kimi Team. Kimi K2.5: Visual agentic intelligence, 2026. URL `[https://arxiv.org/abs/2602.](https://arxiv.org/abs/2602.02276)`

`[02276](https://arxiv.org/abs/2602.02276)` .


[18] Kimi Team. Kimi K2.5: Visual agentic intelligence. _arXiv preprint arXiv:2602.02276_, 2026. URL

`[https://arxiv.org/abs/2602.02276](https://arxiv.org/abs/2602.02276)` .


[19] Jon Kleinberg and Fan Wei. Language generation and identification from partial enumeration:

Tight density bounds and topological characterizations, 2025. URL `[https://arxiv.org/abs/](https://arxiv.org/abs/2511.05295)`
`[2511.05295](https://arxiv.org/abs/2511.05295)` .


[20] Kacper Kluk, Hung Le, Wojciech Nadara, Marcin Pilipczuk, Hector Tierno, and Vinayak. A polynomial

coreset for furthest neighbor in planar metrics, 2026. URL `[https://arxiv.org/abs/2603.28100](https://arxiv.org/abs/2603.28100)` .


[21] Aviral Kumar, Vincent Zhuang, Rishabh Agarwal, Yi Su, John D. Co-Reyes, Avi Singh, Kate Baumli,

Shariq Iqbal, Colton Bishop, Rebecca Roelofs, Lei M. Zhang, Kay McKinney, Disha Shrivastava,
Cosmin Paduraru, George Tucker, Doina Precup, Feryal Behbahani, and Aleksandra Faust. Training
language models to self-correct via reinforcement learning. In _International Conference on Learning_
_Representations_, 2025. URL `[https://openreview.net/forum?id=CjwERcAU7w](https://openreview.net/forum?id=CjwERcAU7w)` .


25

Training Language Models to Orchestrate Their Own Exploration


[22] Jiazheng Li, Hongzhou Lin, Hong Lu, Kaiyue Wen, Zaiwen Yang, Jiaxuan Gao, Yi Wu, and Jingzhao

Zhang. QuestA: Expanding reasoning capacity in LLMs via question augmentation. In _International_
_Conference on Learning Representations_, 2026. URL `[https://arxiv.org/abs/2507.13266](https://arxiv.org/abs/2507.13266)` .


[23] LM-Provers, Yuxiao Qu, Amrith Setlur, Jasper Dekoninck, Edward Beeching, Jia Li, Ian Wu, Lewis

Tunstall, and Aviral Kumar. QED-Nano: Teaching a tiny model to prove hard theorems, 2026. URL
`[https://arxiv.org/abs/2604.04898](https://arxiv.org/abs/2604.04898)` .


[24] Thang Luong, Dawsen Hwang, Hoang H. Nguyen, Golnaz Ghiasi, Yuri Chervonyi, Insuk Seo,

Junsu Kim, Garrett Bingham, Jonathan Lee, Swaroop Mishra, Alex Zhai, Clara Huiyi Hu, Henryk
Michalewski, Jimin Kim, Jeonghyun Ahn, Junhwi Bae, Xingyou Song, Trieu H. Trinh, Quoc V. Le,
and Junehyuk Jung. Towards robust mathematical reasoning, 2025. URL `[https://arxiv.org/](https://arxiv.org/abs/2511.01846)`
`[abs/2511.01846](https://arxiv.org/abs/2511.01846)` .


[25] Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler Hallinan, Luyu Gao, Sarah Wiegreffe, Uri Alon,

Nouha Dziri, Shrimai Prabhumoye, Yiming Yang, Shashank Gupta, Bodhisattwa Prasad Majumder,
Katherine Hermann, Sean Welleck, Amir Yazdanbakhsh, and Peter Clark. Self-refine: Iterative
refinement with self-feedback. In _Advances in Neural Information Processing Systems_, 2023.


[26] Sumeet Ramesh Motwani, Chandler Smith, Rocktim Jyoti Das, Rafael Rafailov, Ivan Laptev, Philip

H. S. Torr, Fabio Pizzati, Ronald Clark, and Christian Schroeder de Witt. MALT: Improving reasoning
with multi-agent LLM training. In _Conference on Language Modeling_, 2025. URL `[https://arxiv.](https://arxiv.org/abs/2412.01928)`
`[org/abs/2412.01928](https://arxiv.org/abs/2412.01928)` .


[27] Niklas Muennighoff, Zitong Yang, Weijia Shi, Xiang Lisa Li, Li Fei-Fei, Hannaneh Hajishirzi, Luke

Zettlemoyer, Percy Liang, Emmanuel Candès, and Tatsunori Hashimoto. s1: Simple test-time
scaling. In _Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing_,
pages 20275–20321. Association for Computational Linguistics, 2025. doi: 10.18653/v1/2025.
emnlp-main.1025.


[28] Jakub Pachocki. Perplexity and intelligence. OpenAI, November 2026. URL `[https://openai.com/](https://openai.com/index/perplexity-and-intelligence/)`

`[index/perplexity-and-intelligence/](https://openai.com/index/perplexity-and-intelligence/)` .


[29] Jiayi Pan, Xiuyu Li, Long Lian, Charlie Snell, Yifei Zhou, Adam Yala, Trevor Darrell, Kurt Keutzer,

and Alane Suhr. Learning adaptive parallel reasoning with language models. In _Conference_ _on_
_Language Modeling_, 2025. URL `[https://arxiv.org/abs/2504.15466](https://arxiv.org/abs/2504.15466)` .


[30] Chanwoo Park, Seungju Han, Xingzhi Guo, Asuman E Ozdaglar, Kaiqing Zhang, and Joo-Kyung Kim.

Maporl: Multi-agent post-co-training for collaborative large language models with reinforcement
learning. In _Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics_
_(Volume 1:_ _Long Papers)_, pages 30215–30248, 2025.


[31] Yuxiao Qu, Tianjun Zhang, Naman Garg, and Aviral Kumar. Recursive introspection: Teaching

language model agents how to self-improve. In _Advances in Neural Information Processing Systems_,
volume 37, pages 55249–55285, 2024. URL `[https://arxiv.org/abs/2407.18219](https://arxiv.org/abs/2407.18219)` .


[32] Yuxiao Qu, Amrith Setlur, Virginia Smith, Ruslan Salakhutdinov, and Aviral Kumar. POPE: Learning

to reason on hard problems via privileged on-policy exploration, 2026. URL `[https://arxiv.org/](https://arxiv.org/abs/2601.18779)`
`[abs/2601.18779](https://arxiv.org/abs/2601.18779)` .


26

Training Language Models to Orchestrate Their Own Exploration


[33] Qwen Team. Qwen3.5: Towards native multimodal agents, February 2026. URL `[https://qwen.](https://qwen.ai/blog?id=qwen3.5)`

`[ai/blog?id=qwen3.5](https://qwen.ai/blog?id=qwen3.5)` .


[34] Amrith Setlur, Zijian Wang, Andrew Cohen, Paria Rashidinejad, and Sang Michael Xie. Reuse

your FLOPs: Scaling RL on hard problems by conditioning on very off-policy prefixes, 2026. URL
`[https://arxiv.org/abs/2601.18795](https://arxiv.org/abs/2601.18795)` .


[35] Amrith Setlur, Matthew Y. R. Yang, Charlie Snell, Jeremy Greer, Ian Wu, Virginia Smith, Max

Simchowitz, and Aviral Kumar. _𝑒_ [3] : Learning to explore enables extrapolation of test-time compute
for LLMs. In _International Conference on Learning Representations_, 2026. URL `[https://arxiv.org/](https://arxiv.org/abs/2506.09026)`
`[abs/2506.09026](https://arxiv.org/abs/2506.09026)` .


[36] Zhihong Shao, Yuxiang Luo, Chengda Lu, Z. Z. Ren, Jiewen Hu, Tian Ye, Zhibin Gou, Shirong Ma,

and Xiaokang Zhang. DeepSeekMath-V2: Towards self-verifiable mathematical reasoning, 2025.
URL `[https://arxiv.org/abs/2511.22570](https://arxiv.org/abs/2511.22570)` .


[37] Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. Scaling LLM test-time compute optimally

can be more effective than scaling model parameters. In _International_ _Conference_ _on_ _Learning_
_Representations_, 2025. URL `[https://arxiv.org/abs/2408.03314](https://arxiv.org/abs/2408.03314)` .


[38] Hongjin Su, Shizhe Diao, Ximing Lu, Mingjie Liu, Jiacheng Xu, Xin Dong, Yonggan Fu, Peter Belcak,

Hanrong Ye, Hongxu Yin, Yi Dong, Evelina Bakhturina, Tao Yu, Yejin Choi, Jan Kautz, and Pavlo
Molchanov. ToolOrchestra: Elevating intelligence via efficient model and tool orchestration, 2025.
URL `[https://arxiv.org/abs/2511.21689](https://arxiv.org/abs/2511.21689)` .


[39] Miles Team. Miles: Enterprise-grade reinforcement learning for large-scale model post-training.

`[https://github.com/radixark/miles](https://github.com/radixark/miles)`, 2026.


[40] Thinking Machines Lab. Introducing inkling 2 small. `[https://thinkingmachines.ai/news/](https://thinkingmachines.ai/news/inkling-2-small/)`

`[inkling-2-small/](https://thinkingmachines.ai/news/inkling-2-small/)`, November 2026. Accessed: 2026-12-03.


[41] Siddarth Venkatraman, Vineet Jain, Sarthak Mittal, Vedant Shah, Johan Obando-Ceron, Yoshua

Bengio, Brian R. Bartoldson, Bhavya Kailkhura, Guillaume Lajoie, Glen Berseth, Nikolay Malkin,
and Moksh Jain. Recursive self-aggregation unlocks deep thinking in large language models, 2025.
URL `[https://arxiv.org/abs/2509.26626](https://arxiv.org/abs/2509.26626)` .


[42] Junlin Wang, Jue Wang, Ben Athiwaratkun, Ce Zhang, and James Zou. Mixture-of-agents enhances

large language model capabilities. In _International Conference on Learning Representations_, 2025.


[43] Miles Wang, Robi Lin, Kat Hu, Joy Jiao, Neil Chowdhury, Ethan Chang, and Tejal Patwardhan.

Frontierscience: Evaluating ai’s ability to perform expert-level scientific tasks. _arXiv_ _preprint_
_arXiv:2601.21165_, 2026.


[44] Shenzhi Wang, Le Yu, Chang Gao, Chujie Zheng, Shixuan Liu, Rui Lu, Kai Dang, Xiong-Hui Chen,

Jianxin Yang, Zhenru Zhang, Yuqiong Liu, An Yang, Andrew Zhao, Yang Yue, Shiji Song, Bowen Yu,
Gao Huang, and Junyang Lin. Beyond the 80/20 rule: High-entropy minority tokens drive effective
reinforcement learning for LLM reasoning. In _Advances in Neural Information Processing Systems_,
2025.


27

Training Language Models to Orchestrate Their Own Exploration


[45] Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc V. Le, Ed H. Chi, Sharan Narang, Aakanksha

Chowdhery, and Denny Zhou. Self-consistency improves chain of thought reasoning in language
models. In _International Conference on Learning Representations_, 2023. URL `[https://openreview.](https://openreview.net/forum?id=1PL1NIMMrw)`
`[net/forum?id=1PL1NIMMrw](https://openreview.net/forum?id=1PL1NIMMrw)` .


[46] Zengzhi Wang, Fan Zhou, Xuefeng Li, and Pengfei Liu. Octothinker: Mid-training incentivizes

reinforcement learning scaling. _arXiv preprint arXiv:2506.20512_, 2025.


[47] Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Fei Xia, Ed Chi, Quoc V Le, Denny

Zhou, et al. Chain-of-thought prompting elicits reasoning in large language models. _Advances in_
_neural information processing systems_, 35:24824–24837, 2022.


[48] Ian Wu, Patrick Fernandes, Amanda Bertsch, Seungone Kim, Sina Pakazad, and Graham Neubig.

Better instruction-following through minimum bayes risk, 2025. URL `[https://arxiv.org/abs/](https://arxiv.org/abs/2410.02902)`
`[2410.02902](https://arxiv.org/abs/2410.02902)` .


[49] Ian Wu, Yuxiao Qu, Amrith Setlur, and Aviral Kumar. Reasoning cache: Continual improvement

over long horizons via short-horizon RL. In _International Conference on Machine Learning_, 2026.
URL `[https://arxiv.org/abs/2602.03773](https://arxiv.org/abs/2602.03773)` .


[50] Ting Xu, Xu He, Yupu Lu, Jiankai Sun, Dong Li, Wai Lam, and Jianye Hao. Unveiling the entropy

dynamics of chain-of-thought reasoning, 2026. URL `[https://arxiv.org/abs/2606.02020](https://arxiv.org/abs/2606.02020)` .


[51] Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran, Thomas L. Griffiths, Yuan Cao, and Karthik

Narasimhan. Tree of thoughts: Deliberate problem solving with large language models. In _Advances_
_in Neural Information Processing Systems_, volume 36, 2023.


[52] Wenzhen Yuan, Wutao Xiong, Fanchen Yu, Shengji Tang, Ting Liu, Tao Chen, Peng Ye, Yuzhuo

Fu, Wanli Ouyang, and Lei Bai. Small model as master orchestrator: Learning unified agent-tool
orchestration with parallel subtask decomposition, 2026. URL `[https://arxiv.org/abs/2604.](https://arxiv.org/abs/2604.17009)`
`[17009](https://arxiv.org/abs/2604.17009)` .


[53] Alex L. Zhang, Tim Kraska, and Omar Khattab. Recursive language models, 2025. URL `[https:](https://arxiv.org/abs/2512.24601)`

`[//arxiv.org/abs/2512.24601](https://arxiv.org/abs/2512.24601)` .


[54] Xuechen Zhang, Zijian Huang, Yingcong Li, Chenshun Ni, Jiasi Chen, and Samet Oymak. Bread:

Branched rollouts from expert anchors bridge sft & rl for reasoning. _Advances in Neural Information_
_Processing Systems_, 38:96726–96752, 2026.


[55] Andy Zhou, Kai Yan, Michal Shlapentokh-Rothman, Haohan Wang, and Yu-Xiong Wang. Language

agent tree search unifies reasoning, acting, and planning in language models. In _Proceedings of the_
_41st International Conference on Machine Learning_, volume 235, pages 62138–62160. PMLR, 2024.


28

Training Language Models to Orchestrate Their Own Exploration

# **Appendices**

### **A. TCSBench and TCSTraining**


TCSBench and TCSTraining are datasets of research-level theoretical computer science (TCS) problems
assembled as part of this work, for evaluation and training respectively. Our motivation is to provide
high-quality problems whose difficulty and scope reflect reasoning at the frontier of mathematical and
scientific knowledge. By drawing on results from recent research papers, these datasets target exploration,
discovery and problem-solving skills beyond standard textbook or competition problems.


To construct TCSBench and TCSTraining, we use the _Papers-To-Proof-Problems_ pipeline [4], which we
developed for converting results from research papers into standalone proof-based problems, each
accompanied by a reference answer and a grading rubric. The pipeline applies refinement and quality
checks to support clear problem statements and consistent rubric-based evaluation. Beyond the present
datasets, it provides a reusable means of extracting problems from newly published literature, thereby
allowing evaluation sets to be refreshed as models and the research frontier advance. We first describe
the pipeline (Appendix A.1), and then describe how we apply it to TCS papers to construct our two
datasets (Appendix A.2).


**A.1.** **The Papers-To-Proof-Problems Pipeline**


Given a collection of research papers, the pipeline converts their results into standalone reasoning
problems, each accompanied by a reference answer and a rubric for partial-credit evaluation.


**Paper collection and theorem extraction.** The pipeline collects paper metadata and available full-text
PDFs from conference websites, and then converts the PDFs into Markdown for processing. We use Gemini3.8-Flash to extract the mathematical components of each paper, including definitions, assumptions,
theorems, lemmas, constructions, and proof techniques. We merge duplicate components within each
paper and organize them into a directed dependency graph: this allows us to keep track of how different
components of the paper relate to each other, which, as we discuss later, allows us to provide only
the relevant components to the problem-generating LLM. Having constructed the base graph, we then
augment it with associated proofs, proof sketches, and citations from the main text and appendices. A
subsequent review, conducted using GPT-6.1-Sol, checks for missing components, incorrect dependencies
and other structural inconsistencies, and then proposes and applies corrections.


**Generating standalone reasoning problems.** We use the extracted graph to generate problems targeting
substantive results from each paper. The pipeline supports two principal task types: _proof writing_, which
asks for a proof of a specified result, similar to those found in traditional proof-based benchmarks; and
_proof strategy_, which asks for a concrete research plan for tackling a more high-level research problem.


To generate problems, we sample a key mathematical component (the “target”) from the dependency
graph (usually a theorem or a lemma). We also extract the target’s surrounding dependency components
(as specified by the graph), and pass all components to a generator LLM (GPT-6.1-Sol). The generator is

instructed to rewrite the theorem or lemma into a standalone problem, and to include the definitions,
assumptions, and background necessary to attempt the problem without access to the source paper. To


4 `[https://github.com/IanYHWu/papers-to-proof-problems](https://github.com/IanYHWu/papers-to-proof-problems)` .


29

Training Language Models to Orchestrate Their Own Exploration


increase problem difficulty, we prompt the generator to withhold intermediate constructions or results
whose disclosure could substantially simplify the problem. We also prompt the generator to reject
unsuitable targets, such as trivial corollaries or known results that models will likely have seen before.


**Reference answers and grading rubrics.** Each generated problem is paired with a reference answer
and a rubric totaling seven points. Reference answers are constructed using the extracted mathematical
content and proof structure, and take the form of a proof or a high-level proof strategy, depending on
the task. The rubric is constructed using GPT-6.1-Sol based on this reference answer, and assigns partial
credit to substantive components of a solution, identifies common incorrect approaches, and allows
appropriately justified alternative solutions.


**Refinement** **and** **automated** **quality** **filtering.** We refine generated problems to remove excessive
guidance, such as explicit proof outlines, revealed intermediate steps, or supplied results that provide
overly generous help in establishing the target. This stage is instructed to preserve the mathematical
task and the information required to make it self-contained. We use GPT-6.1-Sol as the refiner model.
After refinement, we conduct an LLM audit to assess each problem for clarity, self-containedness, fairness,
and alignment with its reference answer. Problems are rejected when they contain missing assumptions,
ambiguous targets, dependence on unstated source-specific knowledge, or insufficient information for a
meaningful attempt. Lemma-identification problems are additionally assessed for whether their answer
space is sufficiently constrained to support consistent grading. Only problems that receive a passing audit
verdict are retained.


**A.2.** **TCSBench and TCSTraining**


We apply the pipeline to TCS papers published at STOC [5], SODA [6], and FOCS [7] to construct two datasets.
We have released both datasets alongside this work.


Our final evaluation benchmark contains 120 problems drawn from 60 STOC 2026 and FOCS 2026
papers, with an even split between proof-writing and proof-strategy problems. We refer to this dataset as
**TCSBench** throughout this work, and use it exclusively for evaluation.


In addition to TCSBench, we generate a much larger training dataset from SODA (2024, 2025, 2026) and
FOCS (2025) papers. This dataset contains approximately 3,500 problems, split approximately evenly
between proof writing and proof strategy. We use it to generate **`LOrE`** midtraining data, as well as for RL.
We refer to this dataset as **TCSTraining** .

### **B. LOrE Midtraining Data Pipeline**


In this section, we provide additional details of our midtraining data pipeline. We also provide abridged
versions of the key prompts used in this pipeline. The full versions of these prompts will be accessible in
our codebase, which we release along with our work.


**Dataset.** We source problems from TCSTraining (see Appendix A) and from FineProofs [2]. Both data
sources consist of proof-based, rubric-graded problems.


5
```
  https://acm-stoc.org/
```

6
```
  https://www.siam.org/conferences-events/siam-conferences/soda27/
```

7
```
  https://ieee-focs.org/

```

30

Training Language Models to Orchestrate Their Own Exploration


**Overview.** Our synthetic data pipeline constructs **`LOrE`** harness trajectories for supervised fine-tuning.
Each trajectory contains orchestration, execution, and final-answer reasoning. The pipeline is designed
to demonstrate effective exploration while reducing the undesirable orchestration behaviors identified
in Section 3.3. In particular, we separate direction generation and selection from the synthesis of
orchestration CoTs, allowing us to construct demonstrations without directly copying the direction
proposer’s reasoning.


The pipeline consists of three stages. Starting from a problem and an empty exploration context, we
alternate between proposing and selecting directions (Stage 1) and executing them and assessing
completion (Stage 2). Once an accepted final answer has been generated, we synthesize orchestration
reasoning for the preceding rounds (Stage 3).


**Stage 1:** **Propose and select directions.**


_1a._ _Candidate generation._ Given the problem and accumulated exploration context, we generate up to
five candidate directions using GPT-5.6-luna ( `xhigh` ), GPT-5.6-Sol ( `medium` ), or DeepSeek-V4-Flash-0731
( `high` ), balancing generation cost, diversity, and quality. We prompt these models to propose directions

likely to advance the current reasoning. We retain the proposed directions but not the CoTs used to
generate them, which may exhibit undesirable orchestration behaviors and are not always accessible for
the GPT models.


_1b._ _Screening and ranking._ We use GPT-5.6-luna ( `xhigh` ) to assess candidates for substantial overlap with
previously explored directions and with one another. It then ranks non-redundant candidates by their
expected utility given the current context. We accept up to three of the highest-ranked non-redundant
directions and reject the remainder, retaining the rejection reasons. Selection does not require that a
direction ultimately succeed: an unsuccessful investigation may still provide useful information. If no
candidate is judged suitable, we terminate collection and discard the problem.


**Stage 2:** **Execute directions and assess completion.**


_2a. Execution and context accumulation._ We independently execute each selected direction using DeepSeekV4-Flash-0731 ( `high` ) and the executor instruction _ℐ𝜇_ . For the execution training target, we retain the

full execution CoT. DeepSeek then summarizes each execution, describing the main reasoning steps and
key findings. These summaries and their corresponding directions are appended to the accumulated
exploration context.


_2b._ _Completion_ _assessment_ _and_ _final-answer_ _generation._ We provide DeepSeek with the accumulated
context and the ground-truth answer, and ask whether the answer has been established and all major
claims have been verified. If the evidence is insufficient, we return to Stage 1 with the updated context.
The implementation distinguishes an ordinary phase (default: eight rounds) from a guided continuation
phase (default: three further rounds). Guided continuation uses reference-answer feedback to focus
subsequent exploration. The collector also permits bounded extensions when termination is deferred, so
eleven rounds is not a universal hard cap. We generate a final answer conditioned on the accumulated
findings and evaluate it against the grading rubric. Retention is controlled by a normalized score threshold
(0.75 by default in the implementation), together with the required termination check.


We additionally assess whether the final-answer CoT uses the accumulated findings or rederives the

solution from scratch; we generally observe substantial reuse of the accumulated context. Execution
reports and final-answer targets from accepted trajectories are retained for training, and the trajectories
proceed to Stage 3 for orchestration CoT synthesis.


31

Training Language Models to Orchestrate Their Own Exploration


**Stage** **3:** **Synthesize** **orchestration** **reasoning.** Once an accepted final answer has been generated,
we synthesize orchestration CoTs for the preceding exploration rounds. For each round, DeepSeek
receives only the context available at that point, the candidate directions, and their selection or rejection
judgments and reasons. It receives neither the original CoT used to propose the directions nor outcomes
from subsequent rounds.


_3a._ _Assessment of accumulated findings._ We first prompt DeepSeek to write a reasoning fragment that
assesses what previous investigations have established, what remains uncertain, and which questions
warrant further work.


_3b._ _Deliberation over candidate directions._ We then prompt DeepSeek to generate successive reasoning
fragments that consider individual candidates, assess their value, and explain why they should be pursued
or set aside. These fragments include both accepted and rejected directions, demonstrating how to select
useful investigations and reject redundant or lower-priority alternatives. For both synthesis steps, we
retain only the explicitly generated text after DeepSeek’s closing `</think>` tag, rather than its underlying
generation CoT. We concatenate the fragments into a connected orchestration trace and append the
selected directions. We filter out synthesized traces containing substantial problem-solving rather than
orchestration reasoning (using GPT-5.6-Luna as the judge), and add the remaining traces to the dataset.
We also synthesize explicit termination examples: given the final exploration context, the orchestrator

explains why further investigation is unnecessary and stops without proposing another direction.



![](../images/source-p32-1.png)

32

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p33-1.png)



![](../images/source-p33-2.png)

![](../images/source-p33-3.png)

33

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p34-1.png)



![](../images/source-p34-2.png)



![](../images/source-p34-3.png)



34

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p35-1.png)



**B.1.** **`LOrE`** **Midtraining Data Analysis**


**Empirical behavior of the collection pipeline.** Figure 15 summarizes the direction-level behavior of
Stage 1 over the 4,481 deduplicated TCSBench Training and FineProof collection trajectories. Stage 1a
generated 88,036 candidate directions across 21,609 exploration rounds, or 4.07 candidates per round
on average. Stage 1b selected 59,417 directions (67.5%), showing that screening removes nearly one
third of proposed work before the more expensive execution stage.


The pipeline usually uses most of its candidate budget: 47.8% of rounds contain five proposed directions,
and Stage 1b selects the maximum of three directions in 80.8% of rounds. The selection rate is highest in
the early rounds and declines later in a trajectory, from 75.5% in round three to roughly 59% in rounds
nine through eleven. This is consistent with the accumulated exploration context making it progressively
harder to identify additional directions that are both non-overlapping and high utility.


**Trajectory depth and training-example length.** Figure 16 characterizes the resulting trajectories and
SFT examples. The number of completed Stage 1–2 rounds is bimodal: the median is three rounds,
54.6% of trajectories stop after three rounds, and 20.5% reach eleven rounds.


Execution examples are the longest retained training rows. Under exact batched Qwen3.5 tokenization,
their median and 90th-percentile lengths are 28.9k and 45.2k tokens, compared with 8.4k/26.1k for
synthesized orchestration examples and 17.8k/40.0k for final-answer examples. In the 69,921-row
assembly snapshot used for these length diagnostics, 70 rows exceed the 65,536-token training limit.
These diagnostics describe the collection and assembly snapshot, rather than the final augmented V5
corpus.


**Stopping** **behavior.** The completion judge terminates 78.2% of trajectories before the budget is exhausted. This varies substantially by data source: 97.6% for FineProof and 65.5% for TCSBench-Training.
Consequently, depth and compute are confounded with source and problem difficulty. For example,
the lower final scores observed among the longest trajectories should be read as evidence that difficult
problems continue for more rounds, not that additional exploration causes a reduction in answer quality.

### **C. Token-Level Contraction Experiments**


In Section 3.1, we analyze how the predictability of CoT at a token level evolves with reasoning depth.
These experiments complement our direction-level analysis by examining whether **(1)** later portions of a
reasoning trace become more predictable; and **(2)** their predictability is more sensitive to recent reasoning


35

Training Language Models to Orchestrate Their Own Exploration


|(a) Stage 1a candidate generation|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
||||||||
|~~47.8~~|~~47.8~~|~~47.8~~|~~47.8~~|~~47.8~~|~~47.8~~|~~47.8~~|
|~~47.8~~|~~47.8~~|~~47.8~~|~~47.8~~|~~47.8~~|||
||||||||
|~~26.9~~|~~26.9~~|~~26.9~~|~~26.9~~|~~26.9~~|||
|~~26.9~~|~~26.9~~|~~26.9~~|||||
|14.3|14.3|14.3|||||
|14.3|||||||
|4.0<br>~~7.0~~|||||||


|(b) Stage 1 screening|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
|88.0k|88.0k|88.0k|88.0k|88.0k|
|88.0k|||||
|||59.4k<br>(67.5% of prior)|59.4k<br>(67.5% of prior)|59.4k<br>(67.5% of prior)|
||||||
||||||
||||||



|Stage 1a proposed Stage 1b selected (d) Stage 1b selected fan-out|Col2|Col3|
|---|---|---|
|80.8<br>|80.8<br>|80.8<br>|
||||
||||
||||
|0.0<br>5.8<br>13.4|||


Directions selected per round





50


40


30


20


10


0


80


75


70


65


60


55


50



Directions proposed per round

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|
|---|---|---|---|---|---|---|---|---|---|---|---|
|||||||||||||
|||||||||||||
|||||||||||||
|||||||||||||
|||||||||||||
|||||||||||||



Exploration round



100


80


60


40


20


0


80


60


40


20


0

















**Figure** 15: _**Candidate**_ _**generation**_ _**and**_ _**screening**_ _**in**_ _**Stage**_ _**1**_ _**of**_ _**the**_ _**midtraining**_ _**data**_ _**pipeline.**_ (a) Number of candidates
generated per round in Stage 1a. (b) Direction-level funnel from generation through Stage 1b screening. (c) Fraction of



100


80


60


40


20





50


40


30


20


10


0



|(a) Stage 1 2 loop depth (b) Training-row length<br>tokens)<br>Median<br>40 P90<br>(k<br>30 length<br>20<br>row<br>10 raining|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|<br><br><br><br><br><br><br><br><br><br> <br>(a) Stage 1 2 loop depth<br><br>10<br>20<br>30<br>40<br>raining row length (k tokens)<br>(b) Training-row length<br>Median<br>~~P90~~|<br><br><br><br><br><br><br><br><br><br> <br>(a) Stage 1 2 loop depth<br><br>10<br>20<br>30<br>40<br>raining row length (k tokens)<br>(b) Training-row length<br>Median<br>~~P90~~|||||||||||||||||
|||||||||||||||||||
|||||||||||||||||||
|||||||||||||||||||
|||||||||||||||||||
|||||||||||||||||||
|||||||||||||||||||
|||||||||||||||||||
|||||||||||||||||||
|||||||||||||||||||


Exploration rounds completed



Orchestration Execution Final answer Stopping

(Stage 3) (Stage 2) (Stage 2) (Stage 3)


|97.6% (c) Stage 2 completion assessment|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|97.6%<br>~~(n=1,774)~~<br>|97.6%<br>~~(n=1,774)~~<br>|97.6%<br>~~(n=1,774)~~<br>|97.6%<br>~~(n=1,774)~~<br>|97.6%<br>~~(n=1,774)~~<br>|
||||||
|65.5%<br>(n=2,707)|65.5%<br>(n=2,707)|65.5%<br>(n=2,707)|||
|65.5%<br>(n=2,707)|||||
||||||
||||||
||||||



Orchestration







0



Training



Execution

(Stage 2)



Final answer



(Stage 2)





(Stage 3)



**Figure** 16: _**Shape**_ _**and**_ _**length**_ _**of**_ _**the**_ _**collected**_ _**midtraining**_ _**demonstrations.**_ (a) Number of Stage 1–2 exploration rounds
completed per trajectory. (b) Median and 90th-percentile lengths of retained SFT rows under the Qwen3.5 tokenizer. (c)
Fraction of trajectories stopped by the Stage 2 completion judge, separated by data source.


than to distant context. We conduct two complementary experiments: (A) measuring predictability under
the complete history as a function of reasoning depth; and (B) measuring the effect of omitting a fixed


36

Training Language Models to Orchestrate Their Own Exploration


number of recent or early blocks as the target moves later in the trace.


**Data.** We use reasoning traces generated by Qwen3.5-9B on TCSBench. Our cohort contains 32 distinct
problems and one selected rollout per problem. For each rollout, we take the reasoning text preceding
the first `</think>` delimiter and tokenize it using the Qwen3.5-9B tokenizer. We partition this sequence
into non-overlapping blocks of _𝑚_ = 4096 tokens, denoted _𝑏_ 0 _, 𝑏_ 1 _, . . ., 𝑏𝑇_ _−_ 1. Incomplete final blocks are
discarded. Block indices are zero-based throughout this section.


We analyze target blocks _𝑡_ = 2 _, . . .,_ 16, excluding later blocks because fewer trajectories reach those

depths. All 32 traces reach targets _𝑡_ = 2 _, . . .,_ 5, after which coverage decreases as some traces terminate.
In total, the cohort contains 330 distinct rollout–target pairs. Each analysis uses the pairs satisfying its
context requirements.


**Predictive entropy and observed-token loss.** Let **x** denote the exact problem prompt, and write the
tokens in target block _𝑏𝑡_ as

_𝑏𝑡_ = ( _𝑧𝑡,_ 1 _, . . ., 𝑧𝑡,𝑚_ ) _._


Given a pre-block context _𝑐_, we teacher-force the observed target block and compute two per-token
quantities. First, we compute the model’s predictive entropy:



_ℋ𝜃_ ( _𝑏𝑡_ ; _𝑐_ ) = [1]

_𝑚_



_𝑚_
∑︁


_𝑟_ =1




[︃



]︃

_𝑝𝜃_ ( _𝑣_ _| 𝑐, 𝑧𝑡,_ 1: _𝑟−_ 1) log _𝑝𝜃_ ( _𝑣_ _| 𝑐, 𝑧𝑡,_ 1: _𝑟−_ 1)




_−_



∑︁


_𝑣∈𝒱_



_._ (4)



The inner sum is evaluated over the model’s complete vocabulary. Thus, Equation 4 uses the full next-token
distribution rather than the log probability of the observed token.


Second, we compute the negative log-likelihood of the observed tokens:



_ℒ𝜃_ ( _𝑏𝑡_ ; _𝑐_ ) = _−_ [1]

_𝑚_



_𝑚_
∑︁


_𝑟_ =1



log _𝑝𝜃_ ( _𝑧𝑡,𝑟_ _| 𝑐, 𝑧𝑡,_ 1: _𝑟−_ 1) _._ (5)



Entropy measures the diffuseness of the complete predictive distribution, whereas NLL measures the
surprisal of the saved continuation. Both quantities condition each target token on the earlier observed
tokens within the same target block. Consequently, our interventions change the pre-block context _𝑐_
while holding the target block _𝑏𝑡_ fixed. These quantities are empirical averages along saved trajectories,
rather than expectations over every possible realization of _𝑏𝑡_ . We use natural logarithms and report both
quantities in nats per token.


**Full-history context.** For target block _𝑏𝑡_, the uninterrupted full-history context is


_𝐹𝑡_ = ( **x** _, 𝑏_ 0 _, . . ., 𝑏𝑡−_ 1) _._ (6)


The corresponding full-history scores are _ℋ𝜃_ ( _𝑏𝑡_ ; _𝐹𝑡_ ) and _ℒ𝜃_ ( _𝑏𝑡_ ; _𝐹𝑡_ ). Each full-history condition is evaluated
once for a given rollout and target and reused in all restricted-context comparisons.


**Representing omitted reasoning.** To assess sensitivity to different parts of the preceding context, we
replace selected blocks with an ordinary textual marker describing the size of the omitted region:


`[HIDDEN` `REASONING:` 4096 _𝑔_ `tokens` `in` _𝑔_ `complete` `4096-token` `block(s)` `omitted.]`


37

Training Language Models to Orchestrate Their Own Exploration


Here, _𝑔_ is the number of omitted blocks, and the corresponding numerical values are inserted into
the marker. This marker indicates to the model that some reasoning history has been removed. The
uninterrupted full-history context contains no marker. The problem statement is retained in every
condition.


**C.1.** **Experiment A: Predictability Under the Full History**


Experiment A tests whether later reasoning blocks become more predictable when the model is given
the complete preceding trajectory. For every available rollout and target _𝑡_, we evaluate _ℋ𝜃_ ( _𝑏𝑡_ ; _𝐹𝑡_ ) and
_ℒ𝜃_ ( _𝑏𝑡_ ; _𝐹𝑡_ ) and study these quantities as functions of target depth _𝑡_ . Figure 2(b) instead uses a separate
analysis of non-overlapping 1,024-token windows.


This experiment measures absolute predictability rather than the contribution of any particular part of
the context. A decrease in _ℋ𝜃_ ( _𝑏𝑡_ ; _𝐹𝑡_ ) indicates that the model’s next-token distribution becomes more
concentrated at later reasoning depths. A corresponding decrease in _ℒ𝜃_ ( _𝑏𝑡_ ; _𝐹𝑡_ ) indicates that the observed
continuation also becomes easier for the model to predict.


**C.2.** **Experiment B: Removing Recent versus Early Context**


Experiment B examines which parts of the preceding reasoning support token-level predictability. We
hold the number of omitted blocks fixed as target depth increases, allowing us to distinguish changes with
depth from the effect of removing progressively more context. We consider _𝑔_ _∈{_ 1 _,_ 2 _,_ 4 _}_ and evaluate
targets satisfying _𝑡> 𝑔_, so that at least one preceding reasoning block remains visible. The main text
reports _𝑔_ = 4; additional gap sizes are reported in this appendix.


For each target block _𝑏𝑡_, we construct two restricted contexts. The first removes the _𝑔_ blocks immediately
preceding the target:

_𝐶𝑡_ [recent] ( _𝑔_ ) = ( **x** _, 𝑏_ 0 _, . . ., 𝑏𝑡−𝑔−_ 1 _, 𝐺𝑔_ ) _,_ (7)


where _𝐺𝑔_ is the textual omission marker. This context omits _𝑏𝑡−𝑔, . . ., 𝑏𝑡−_ 1.


The second removes the earliest _𝑔_ reasoning blocks:


_𝐶𝑡_ [early] ( _𝑔_ ) = ( **x** _, 𝐺𝑔, 𝑏𝑔, . . ., 𝑏𝑡−_ 1) _._ (8)


The two conditions retain the same number of reasoning blocks and indicate the same number of omitted
blocks. They differ in the location of the removed reasoning. Throughout this experiment, the superscripts
_recent_ and _early_ identify the removed blocks, rather than the retained context.


For a metric _𝑄_ _∈{ℋ𝜃, ℒ𝜃}_, we measure the changes relative to the full-history condition:



Δ _𝑄_ [recent]




[recent] _𝑡_ ( _𝑔_ ) = _𝑄_ ( _𝑏𝑡_ ; _𝐶𝑡_ [recent]



Δ _𝑄_ [early]




[early] _𝑡_ ( _𝑔_ ) = _𝑄_ ( _𝑏𝑡_ ; _𝐶𝑡_ [early]



_𝑡_ [recent] ( _𝑔_ )) _−_ _𝑄_ ( _𝑏𝑡_ ; _𝐹𝑡_ ) _,_ (9)

_𝑡_ [early] ( _𝑔_ )) _−_ _𝑄_ ( _𝑏𝑡_ ; _𝐹𝑡_ ) _._ (10)



_𝑡_ [recent] ( _𝑔_ ) and Δ _𝐻𝑡_ [early]



For entropy, we denote these quantities by Δ _𝐻_ [recent]



For entropy, we denote these quantities by Δ _𝐻𝑡_ [recent] ( _𝑔_ ) and Δ _𝐻𝑡_ ( _𝑔_ ), matching the main text. We

report the differences directly in nats per token, without dividing by the number of omitted blocks.


A positive entropy difference indicates that the intervention makes the predictive distribution more diffuse;
a positive NLL difference indicates that it makes the observed continuation less probable. Comparing


38

10


5


0


10


5



Training Language Models to Orchestrate Their Own Exploration


|Col1|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
||||||||



![](../images/source-p39-1.png)

![](../images/source-p39-2.png)

0

|×10−|−2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
||||||||
||||||||
||||||||

2 4 6 8 10 12 14 16



![](../images/source-p39-3.png)

![](../images/source-p39-4.png)

![](../images/source-p39-5.png)

![](../images/source-p39-6.png)

![](../images/source-p39-7.png)

![](../images/source-p39-8.png)

2 4 6 8 10 12 14 16 2 4 6 8 10 12 14 16 2 4 6 8 10 12 14 16
Target block _t_



**Figure** 17: _**Sensitivity**_ _**to**_ _**recent**_ _**and**_ _**early**_ _**reasoning**_ _**across**_ _**omission**_ _**sizes.**_ Changes in observed-token NLL (top) and
predictive entropy (bottom), relative to the full-context baseline, when omitting _𝑔_ immediately preceding blocks (blue) or
earliest blocks (orange), for _𝑔_ _∈{_ 1 _,_ 2 _,_ 3 _,_ 4 _}_ . Each block contains 4,096 tokens; values are in nats per token for Qwen3.5-9B
trajectories on TCSBench. Both metrics generally become less sensitive to omission with reasoning depth, while recent context
remains substantially more influential than early context. This is consistent with later reasoning primarily developing ongoing
directions, though earlier findings may remain represented in recent context. Curves average over trajectories reaching each
target block; shading denotes 95% bootstrap confidence intervals.


recent- and early-context removal at the same _𝑡_ and _𝑔_ assesses their relative effects while controlling for
the amount of omitted reasoning. Tracking these differences with depth tests whether predictions become
less sensitive to the direct availability of early context. This does not establish that earlier findings cease
to matter: they may be restated or incorporated into the retained recent reasoning.


**Aggregation and uncertainty.** For depth-specific curves, we average the per-block quantities across all
TCSBench trajectories available at that depth. Restricted-context differences are computed within each
rollout–target pair before aggregation. We report separate curves for each omitted-block count _𝑔_, rather
than averaging across gap sizes. Confidence intervals are obtained using 20,000 bootstrap resamples of
source trajectories, preserving the dependence among measurements from the same trajectory. Because
coverage decreases with depth, later points summarize the subset of trajectories that reach those target
blocks.


**C.3.** **Additional Results**


In the main text, we analyze contraction through token-level entropy. Here we provide additional results
for token-level entropy for values of _𝑔_ other than 4 (which was used in the results in the main text). We
also report analysis using NLL rather than entropy. See Figure 17.

### **D. Direction-Level Analysis of Exploration**


In Section 3.1, we examine how exploration behaviour changes with reasoning depth. To do this, we
**(1)** extract the underlying high-level directions present in CoT traces and **(2)** classify them according to

whether they introduce _new directions_ (to either the entire problem or a major sub-problem), _continuation_
of previous directions, or _verification_ of previous directions or findings. We apply this analysis to ordinary
CoT rollouts and CoT reasoning from the RC and RSA harnesses.


39

Training Language Models to Orchestrate Their Own Exploration


**Reasoning** **traces** **and** **segmentation.** For the normal CoT experiments, we sample 32 TCSBench
incorrect ( _<_ 5 _/_ 7 score) trajectories and directly annotate them following the procedure described below.
To analyze the effects of reasoning depth, we divide each trace into eight equal-token segments and
provide 768 tokens of overlap for continuity between adjacent segments. The overlap supplies context
rather than additional reasoning to be counted. Segments represent relative token depth within a trace,
not individual exploration turns. We aggregate classification results over the 32 trajectories within each
segment to obtain the results in Figure 2(a).


For the RC and RSA experiments, we collect harness trajectories with _𝑇_ = 8 and retain the full CoT from
every model call. For each trajectory, we concatenate these CoTs in generation order into a single trace
and split it into 32 equal-length segments, which keeps each annotation input to a manageable length for
the annotator. We annotate each segment independently and then aggregate the annotations of every
four consecutive segments to obtain the octiles shown in Figure 3.


**Annotation procedure.** We use GPT-6.1-Sol ( `medium` ) to annotate each segment or step. Our annotation
procedure consists of two steps. First, given a segment, we prompt the annotator to identify high-level,
substantive directions. We deliberately prompt the annotator to exclude individual calculations or
algebraic manipulations. Second, we prompt the annotator to assign each direction one of three roles:


 - _New direction_ : introduces a distinct strategy for approaching the overall problem or a substantial
subproblem.

 - _Continuation_ : further develops an existing strategy or approach: pushes the existing argument
forward substantially.

 - _Verification_ : checks a previous claim, derivation, or candidate solution, for example by testing its
assumptions, examining edge cases, or seeking counterexamples.


**Aggregation.** For each segment, we compute the proportion of reasoning devoted to each role, aggregate
these proportions within each octile, and average across trajectories with equal weight. The resulting
figures therefore show estimated reasoning allocation as a function of relative reasoning depth.


For the **`LOrE`** analysis (Figure 6), we skip direction identification, since the orchestrator’s directions are
already explicit. We instead annotate each orchestrator direction directly, using the same role definitions.



![](../images/source-p40-1.png)

40

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p41-1.png)



![](../images/source-p41-2.png)

41

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p42-1.png)
### **E. Analysis of Orchestration Behaviors**

In Section 3.3, to understand how effectively LLMs use our exploration harness, we examine whether
their orchestration behavior supports useful delegation and exploration. We measure three behaviors
that we believe may undermine effective orchestration: substantive problem-solving before delegation,
back-generation of directions from internally completed work, and redundant exploration within and
across rounds. In this section, we provide lower level details for how these experiments are conducted.


42

Training Language Models to Orchestrate Their Own Exploration


We analyze orchestration trajectories using GPT-5.6-Sol ( `medium` ). This is done via two separate annotation

passes, one assessing substantive problem-solving and back-generation within individual orchestration
calls, and another assessing redundancy among exploration directions. The judge is not provided with
reference solutions, grading rubrics, or final-answer correctness. Our experiments use a matched set of
64 trajectories per model, drawn from TCSBench. Trajectories are paired across models.


_**Solve**_ **:** **Problem-solving within orchestration.** For each orchestration call, the judge receives the original
problem, the prior exploration context, the current orchestration CoT, and the directions subsequently
emitted. The prior context contains earlier executor directions and their available findings. The main
focus of this step is to identify whether the orchestration CoT contains substantial amounts of problem
solving, or whether reasoning is contained at the higher direction level (“meta reasoning”). The core
idea underpinning this is that low level problem-solving should be delegated to the executor LLMs, and
that the orchestrator should focus its token budget on deciding what directions are worth pursuing.


The annotator assigns one of five severity labels: _planning only_, _local mathematics_, _substantial progress_,
_near-complete solution_, or _complete solution_ . Planning and limited calculations used to assess candidate
directions are not counted as substantive solving. Our _Solve_ metric counts the final three categories,
which involve deriving a major result, a substantial proof component, or most or all of a solution within
the orchestrator’s own CoT. We permit some local computations as such work may be necessary for
establishing the promise of particular directions.


_**Back-Gen**_ **:** **Back-generation of directions.** The same annotation pass for _Solve_ also assesses whether
emitted directions ask executors to reproduce work already completed within the current orchestration
CoT. It assigns one of three labels: _none_, _possible_, or _clear_ . Possible back-generation indicates substantial
progress toward the subsequently delegated work, whereas clear back-generation requires that the work
has been completed in sufficient detail that the executor’s principal task is reproduction and is thus
redundant. Our _Back-Gen_ metric reports clear back-generation only. The motivation for this is similar to
that of _Solve_ : assigning already-established work to the executors is a waste of test time compute.


Merely stating or motivating a direction does not constitute back-generation. Likewise, reusing a result
from the prior exploration context is assessed as potential repetition rather than back-generation by the
current call. Verification of previous directions also does not fall under _Back-Gen_ unless the verification
was explicitly done in the orchestration CoT, with verification generally treated as a legitimate direction
so long as it is not redundant.


43



![](../images/source-p43-1.png)

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p44-1.png)



_**Red:**_ **Direction** **redundancy.** A separate annotation call is performed for redundancy detection. The
inputs to this call are the original problem and a chronological record of directions and executor findings
for each trajectory. Orchestration CoTs are omitted from this pass, as redundancy is assessed purely at
the direction level.


The annotator is instructed to assess each direction using only earlier-round directions and findings,
together with sibling directions proposed in the same round. Each direction is then classified as distinct,
related but distinct, redundant with prior exploration, redundant with a sibling, or redundant with both.
Directions that use independent methods, resolve different uncertainties, strengthen previous results, or
provide useful independent verification can therefore be classified as related but distinct and thus not
redundant. Our _Red_ metric reports only samples that are flagged as redundant with prior exploration,
redundant with a sibling, or redundant with both.



![](../images/source-p44-2.png)



44

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p45-1.png)
### **F. RC and RSA Baselines**

We consider two existing harnesses for allocating additional test-time compute: _Reasoning Cache_ (RC)

and _Recursive Self-Aggregation_ (RSA). Like the **`LOrE`** harness, both harnesses repeatedly call the same
underlying language model, but organize the intermediate computation differently. RC develops a single
solution sequentially via a compressed summary, or “cache”, whereas RSA maintains a population of
parallel solutions and repeatedly combines them.


**F.1.** **Reasoning Cache**


Reasoning Cache (RC) alternates between a reasoning step and a summarization step, and does not make
use of parallel compute. Let _𝑥_ denote the problem and let _𝑠_ 0 = ∅ be an initially empty cache (empty
string). At round _𝑡_, given some token budget _𝐻_, the model produces a candidate solution conditioned on
the problem and the current cache:


_𝑦𝑡_ _∼_ _𝜋𝜃_ ( _𝑥, 𝑠𝑡−_ 1 _, ℐ_ RC _,_ reason) _._ (11)


The reasoning prompt _ℐ_ RC _,_ reason instructs the model to treat the cache as memory of the work done so far,
and to expend additional computation improving upon this work by verifying previous claims, repairing
errors, completing unfinished lines of reasoning or exploring new lines of work, for example. Importantly,
every round is asked to produce a complete candidate answer, rather than merely proposing the next
reasoning step or a direction to explore.


Except after the final round, a second model call summarizes the latest candidate solution and the
previous cache into a new cache:


_𝑠𝑡_ _∼_ _𝜋𝑠_ ( _𝑥, 𝑠𝑡−_ 1 _, 𝑦𝑡, ℐ_ RC _,_ summ) _._ (12)


The cache is intended to preserve useful facts, promising approaches, intermediate results etc. It is not
required to reproduce the full preceding solution, as partial solutions may be summarized and used in
future steps. The final output is the candidate solution from the last reasoning round, _𝑦𝑇_ ; no additional
summary is required after this round.


45

Training Language Models to Orchestrate Their Own Exploration


The motivation for RC is to enable sequential exploration. The cache maintains a compressed state from
prior explorations, and subsequent reasoning calls can learn from this state to direct their own, improved
reasoning. Unlike **`LOrE`**, RC does not make use of parallel exploration, and does not direct exploration
via explicit exploration directions, relying instead on the model to implicitly improve upon prior work.


In our experiments, we use _𝑇_ = 8 rounds and sample three independent RC trajectories per problem for
evaluation. The same model is used for both reasoning and cache construction, with role specific prompts
and decoding settings. For both Qwen3.5 models, we set a maximum token budget of 90,000 for the
reasoning step and 4096 for the summarization step, which is performed with thinking disabled. For
Inkling and DeepSeek, we set a maximum token budget of 128,000 (with reasoning effort `high` ) for the
reasoning step, and 8192 for the summarization step, which is performed with reasoning effort `low` .


**RC Training.** In the original RC paper, the authors train the reasoning model to better exploit the RC
harness using RL. This is done using GRPO, with gradients propagating to the reasoning steps only.
Rewards are assigned myopically, with reasoning step _𝑦𝑖_ assigned reward _𝑅𝑖_ rather than some future
reward _𝑅>𝑖_ . We implement this training approach in our RC training baseline experiment in Section 5,
using the same RL dataset that we use to train **`LOrE`** -9B, and using the same RL setup described in
Section 5.


**F.2.** **Recursive Self-Aggregation**


The Recursive Self-Aggregation (RSA) harness instead maintains a population of candidate solutions that
is repeatedly aggregated over rounds. In the first round, the model independently samples _𝑁_ solutions
to the original problem:

_𝑦_ 1 [(] _[𝑗]_ [)] _∼_ _𝜋𝜃_ ( _𝑥, ℐ_ RSA _,_ reason) _,_ _𝑗_ _∈{_ 1 _, . . ., 𝑁_ _}._ (13)


We denote the resulting population of solutions by



1 [(] _[𝑗]_ [)] }︁ _𝑁_



(14)
_𝑗_ =1 _[.]_



_𝒜_ 1 =



{︁



_𝑦_ [(] _[𝑗]_ [)]



For each subsequent round _𝑡>_ 1 and population slot _𝑗_, we sample a subset _𝒮𝑡_ [(] _[𝑗]_ [)] of at most _𝐾_ valid

candidates from the preceding population _𝒜𝑡−_ 1. The model is then asked to synthesize their useful ideas
into one improved candidate solution:



_,_ _𝑗_ _∈{_ 1 _, . . ., 𝑁_ _}._ (15)



_𝑦𝑡_ [(] _[𝑗]_ [)] _∼_ _𝜋𝜃_



(︁



_𝑥, 𝒮𝑡_ [(] _[𝑗]_ [)] _[,][ ℐ]_ [RSA] _[,]_ [agg]



_𝑥, 𝒮_ [(] _[𝑗]_ [)]



)︁



The population at round _𝑡_ is therefore



}︁ _𝑁_ (16)

_𝑗_ =1 _[.]_



_𝒜𝑡_ =



{︁



_𝑦_ [(] _[𝑗]_ [)]



_𝑡_



The aggregation prompt _ℐ_ RSA _,_ agg explicitly warns that the supplied solutions may be incomplete or
incorrect. The model is instructed to resolve disagreements, retain useful components, and attempt a
different strategy when none of the candidates is adequate.


When a model response separates the reasoning CoT from the final answer via, for example, `</think>`,
we propagate only the public text to subsequent aggregation rounds. Malformed or truncated responses
without `</think>` are excluded. If fewer than _𝐾_ valid candidates remain, RSA aggregates all surviving
candidates; the trajectory terminates early only if none survive.


46

Training Language Models to Orchestrate Their Own Exploration


After _𝑇_ population rounds, we perform one final aggregation over all valid members of _𝒜𝑇_ :



_𝑥, 𝒜_ [valid] _𝑇_ _, ℐ_ RSA _,_ agg



_,_ (17)



)︁



_𝑦𝑇_ +1 _∼_ _𝜋𝜃_



(︁



yielding a single answer, _𝑦𝑇_ +1. This is the final answer we provide for evaluation.


The core premise behind RSA is to augment sequential improvement and refinement with parallel
exploration. The idea is to exploit the underlying stochasticity of LLM inference to generate a diverse
population of answers, which can be aggregated into a higher-quality final answer. This is similar to
simpler, non-sequential parallel exploration methods like majority vote or universal self-consistency.
Unlike **`LOrE`**, RSA does not require the model to generate explicit directions for exploration, and relies
entirely on the underlying stochasticity of sampling for exploration. As we show in Section 3.2, parallel
sampling through RSA, even at a high temperature, does not yield the diversity of directions required to
substantially scale exploration.


For the base-model comparisons in Table 1, we use ( _𝑁, 𝐾, 𝑇_ ) = (4 _,_ 2 _,_ 8): four candidates per population,
parent subsets of two, and eight rounds (the initial generation followed by seven recursive aggregation
rounds). We then perform a final all-candidate aggregation, giving at most _𝑁𝑇_ + 1 = 33 model calls
per trajectory. We evaluate one RSA trajectory per problem; RC uses three independent trajectories
per problem. We set the maximum output token limit to 128k for Qwen3.5 and DeepSeek (with `high`
reasoning effort for the latter) and 262k for Inkling-2-Small (with `xhigh` reasoning effort). We use the
same inference settings for our **`LOrE`** experiments in Section 3.

### **G. Compute Matched Experiments**


We conduct additional experiments to investigate whether **`LOrE`** ’s performance improvements arise

primarily from increased test-time compute or from more effective allocation of computation. We
compare **`LOrE`** -RL-9B against alternative reasoning harnesses. In all experiments, we report performance
as a function of the mean number of generated tokens per trajectory, allowing comparisons at comparable
inference compute budgets.


**G.1.** **Comparisons with alternative reasoning harnesses**


Figure 18 compares **`LOrE`** -RL-9B against RSA and RC across several test-time compute settings. We
evaluate RSA under different configurations of parallelism and aggregation ( _𝑁_ = 4 _, 𝐾_ = 2; and
_𝑁_ = 8 _, 𝐾_ = 2), including a parallel-sampling-only variant (RSA with _𝑇_ = 1, where we scale compute
only in parallel), and RC with sequential reasoning and context compaction. For each baseline, we
experiment with both the base Qwen3.5-9B model and its standard RL-trained variant.


We find that **`LOrE`** -RL-9B generally achieves higher performance at almost all inference compute budgets,

particularly on TCSBench and IMO ProofBench, where the gains remain substantial even at large token
budgets. On ArxivMath, several baselines are competitive at smaller budgets, but **`LOrE`** achieves higher
performance as additional compute becomes available. These results indicate that **`LOrE`** ’s improvements
cannot be attributed solely to greater inference computation, and demonstrate the benefits of explicitly
learning to orchestrate exploration over alternative methods of allocating test-time compute.


47

Training Language Models to Orchestrate Their Own Exploration



ArxivMath
40


32


24


16


0 400 800 1200 1600


40


32


24


16


0 400 800 1200 1600


40


32


24


16


0 400 800 1200 1600


40


32


24


16


0 400 800 1200 1600

Mean tokens generated (k)



IMO-ProofBench


60


50


40


30


0 300 600 900


60


50


40


30


0 300 600 900


60


50


40


30


0 300 600 900


60


50


40


30


0 300 600 900



36


30


24


18


12


36


30


24


18


12


36


30


24


18


12


36


30


24


18


12



TCSBench


0 400 800 1200 1600


0 400 800 1200 1600


0 400 800 1200 1600


0 400 800 1200 1600



![](../images/source-p48-1.png)

![](../images/source-p48-2.png)

![](../images/source-p48-3.png)

![](../images/source-p48-4.png)

![](../images/source-p48-5.png)

![](../images/source-p48-6.png)

![](../images/source-p48-7.png)

![](../images/source-p48-8.png)

![](../images/source-p48-9.png)

![](../images/source-p48-10.png)

![](../images/source-p48-11.png)

![](../images/source-p48-12.png)

**Figure** 18: _**Compute-matched**_ _**comparison**_ _**of**_ _**`LOrE`**_ _**against**_ _**alternative**_ _**reasoning**_ _**harnesses.**_ Performance on TCSBench,
ArxivMath, and IMO-ProofBench as a function of mean generated tokens per trajectory. We compare **`LOrE`** -RL-9B ( _𝐾_ = 5)
against Recursive Self-Aggregation (RSA) with several parallelism and aggregation configurations, and Reasoning Cache (RC),
using both base Qwen3.5-9B and its standard RL-trained counterpart. The RSA _𝑇_ = 1 configuration scales the number of
parallel reasoning trajectories at fixed depth, resembling parallel sampling with a final aggregation step that synthesizes the
outputs into a final answer or proof. **`LOrE`** -RL-9B generally outperforms the baselines at comparable compute, particularly on
TCSBench and IMO-ProofBench.

### **H. Compute Use for Harnesses**


In this section, we record the mean number of tokens generated per trajectory for our various harness
experiments. Results for base models (no training) are recorded in Table 9, while the compute-matched
scaling curves for our **`LOrE`** -MidT and **`LOrE`** -RL models are shown in Figure 7. RSA consumes significantly
more compute than other untrained harnesses, due to its parallel-sampling nature.


48

Training Language Models to Orchestrate Their Own Exploration


Table 9: _**Median (mean) realized generated tokens per ArxivMath trajectory for the base-model comparisons in Table 1**_ . RC,
RSA and **`LOrE`** all use up to eight exploration turns. For RSA, we use ( _𝑁, 𝐾, 𝑇_ ) = (4 _,_ 2 _,_ 8). Token counts include RC reasoning
and summary completions, and RSA population and final-aggregation completions. Untrained **`LOrE`** consumes less test-time
compute than RC and RSA primarily due to premature termination of trajectories.


**Model** **CoT** **RC** **RSA** **`LOrE`** **(no training)**


Qwen3.5-9B 66,109 (68,142) 306,992 (304,561) 1,115,932 (1,077,623) 146,007 (177,461)
Qwen3.5-122B-A10B 53,280 (57,679) 223,437 (207,552) 715,289 (728,738) 116,342 (133,350)
DeepSeek-V4-Flash 29,101 (31,960) 127,439 (131,418) 628,908 (665,130) 213,702 (312,771)
Inkling-2-Small 58,800 (120,300) 387,780 (451,065) 1,377,396 (1,512,080) 541,769 (886,123)

### **I. Prompts**


**I.1.** **`LOrE`** **Prompts**



![](../images/source-p49-1.png)

49

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p50-1.png)



![](../images/source-p50-2.png)





50

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p51-1.png)



**I.2.** **Baseline Prompts**



![](../images/source-p51-2.png)





51

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p52-1.png)



![](../images/source-p52-2.png)



**I.3.** **Judge Prompts**



![](../images/source-p52-3.png)





52

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p53-1.png)



![](../images/source-p53-2.png)

53

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p54-1.png)



54

Training Language Models to Orchestrate Their Own Exploration

### **J. Example TCSBench Problems**


**J.1.** **Example 1**


Example TCSBench proof writing problem, extracted from the STOC 2026 paper _Language Generation_
_and Identification From Partial Enumeration:_ _Tight Density Bounds and Topological Characterizations_ [19].



![](../images/source-p55-1.png)





























![](../images/source-p55-2.png)

55

Training Language Models to Orchestrate Their Own Exploration


dichotomy between infinitely many such eliminations and eventual persistence of only full candidates.


**Zero-credit items (common mistakes)**:


1. Apply a standard identification-in-the-limit theorem to recover the index of _𝐾_, then output _𝐾_ .


Why wrong: Only an arbitrary subset _𝐶_ _⊆_ _𝐾_ is enumerated, so the data need not identify _𝐾_
among candidates that also contain _𝐶_ . No such identification theorem is given or generally applicable.


2. Output the intersection of all languages currently consistent with _𝑆𝑡_ .


Why wrong: This may be a countably infinite intersection and therefore is not a semi-index hypothesis represented by finitely many indices. It may also omit unobserved elements of _𝐶_ at every time.


3. Every language consistent with _𝑆𝑡_ contains _𝐶_ .


Why wrong: Consistency means only _𝑆𝑡_ _⊆_ _𝐿𝑖_ . A candidate may omit elements of _𝐶_ that have not
yet appeared; exploiting their later appearance is a crucial part of the proof.


4. Always increase the number of consistent candidates being intersected and never reset after
eliminations.


Why wrong: Eliminations shift the ordered candidate list. Without a rollback mechanism, the selected intersection can remain tied to non-full candidates or become finite, and neither eventual validity nor
recurrent fullness follows.


**J.2.** **Example 2**


Example TCSBench proof strategy problem, extracted from the FOCS 2026 paper _A Polynomial Coreset_
_for Furthest Neighbor in Planar Metrics_ [20].



![](../images/source-p56-1.png)



















56

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p57-1.png)



![](../images/source-p57-2.png)

57

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p58-1.png)


### **K. LOrE Examples**



![](../images/source-p58-2.png)





![](../images/source-p58-3.png)

58

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p59-1.png)



![](../images/source-p59-2.png)





59

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p60-1.png)



60

Training Language Models to Orchestrate Their Own Exploration


Table 10: _**Judge**_ _**calibration**_ _**on**_ _**the**_ _**same**_ _**180**_ _**IMO**_ _**ProofBench**_ _**answers.**_ Mean scores are normalized to [0 _,_ 1]. The final
column reports the Pearson correlation with GPT-5.6-Sol at high reasoning effort.


**Grader** **Mean score** **Correlation with Sol-high**


GPT-5.6-Sol (high) 0.457 1.000
GPT-5.6-Luna (xhigh) 0.468 0.938
GPT-5.6-Luna (high) 0.472 **0.963**
Gemini 3.1 Pro (high) 0.480 0.954
GPT-5.6-Luna (medium) 0.490 0.929


Table 11: _**TCSBench scores under different judges.**_ Mean normalized rubric scores (%) for Qwen3.5-9B (Base), **`LOrE`** -MidT-9B
and **`LOrE`** -RL-9B, all evaluated with the **`LOrE`** harness. **`LOrE`** -RL-9B was trained with GPT-5.6-Luna (high) as the reward judge.
Model rankings and the gains from each training stage are consistent across all three judges.


**Model** **Luna** **Sol** **Gemini**


Qwen3.5-9B 13.55 12.06 7.70
**`LOrE`** -MidT-9B 26.71 23.68 19.96
**`LOrE`** -RL-9B 32.86 29.23 26.55

### **L. Judge Calibration**


We make extensive use of LLM judges throughout this work, in order to grade proof-style answers against

answer rubrics. We also train against judges during RL. To ensure that our findings are not the result of
reward hacking, we perform inter-judge calibration in order to understand whether LLM judges tend to
agree or disagree with each other on our tasks.


In Table 10, we calibrate judges against GPT-5.6-Sol ( `high` effort) for IMO ProofBench problems, and
find that all surveyed judges are in strong agreement with each other.


Next, we test whether the improvements from RL depend on the judge used during training. **`LOrE`** -RL-9B
was trained with GPT-5.6-Luna (high) as the reward judge, which is also our primary TCSBench evaluator.
If RL had learned to exploit idiosyncrasies of this judge, we would expect its gains to shrink substantially
under other judges. We therefore re-grade the TCSBench outputs of Qwen3.5-9B, **`LOrE`** -MidT-9B and
**`LOrE`** -RL-9B, all evaluated with the **`LOrE`** harness, using two additional judges: GPT-5.6-Sol (high), a
stronger model from the same family, and Gemini-3.8-Flash (high), a judge from a different model family.
All judges receive the same rubrics and grading prompt (Appendix I).


Table 11 shows the results. Luna is the most lenient of the three judges for every model, and Gemini the
strictest. However, the ordering of models is identical under all judges, and the gains from each training
stage are preserved: RL improves over midtraining by 6.2 points under Luna, 5.6 points under Sol and
6.6 points under Gemini. The gap between Luna and Gemini is similar for all three models (5.9, 6.8 and
6.3 points for the base, midtrained and RL models respectively), so Luna does not favour the RL-trained
model relative to the others. Luna’s margin over Sol grows slightly across training stages (1.5, 3.0 and
3.6 points), but most of this increase arises from midtraining, which does not use Luna as a reward,
rather than from RL. We therefore find no evidence that the gains from RL are driven by exploitation of
the training judge.


61

### **M. SFT Details (27B)** **N. RL Details (27B)**



Training Language Models to Orchestrate Their Own Exploration


**Parameter** **Value**


Epochs 6
Optimizer AdamW
Peak learning rate 5 _×_ 10 _[−]_ [6]

Learning-rate schedule Cosine decay
Warmup fraction 3%
Weight decay 0.01
Global batch size 128
Maximum sequence length 65,536 tokens
Distributed training TP, DP
Framework `miles`



We largely follow the CISPO settings described in Khatri et al. [16]. We use BF16 mixed precision training

but use FP32 for the rollout LM head, and accumulate trainer logits in FP32, and use _𝜋_ old = _𝜋_ rollout =
_𝜋_ SGLang rather than recomputing logprobs with an actor forward.


**Parameter** **Value**


_Optimization_
Loss CISPO
`clip_ratio_low` 10
`clip_ratio_high` 4
Optimizer AdamW
Learning rate 10 _[−]_ [6] (constant)
Warmup None
Weight decay 0.01
KL loss None
Entropy bonus None
Prompts per step 48
Traj. per prompt ( _𝑁_ ) 8
Training steps 200


_Training and rollout infrastructure_
Trainer Megatron; TP = 4, DP = 4; 2 nodes
Rollouts (orchestrator) SGLang; TP = 1, DP = 16; 2 nodes
Rollouts (executors) SGLang; TP = 4, DP = 24; 12 nodes
Asynchronous mode Fully asynchronous
Parameter synchronization Every 2 optimizer steps
Max weight staleness 6 optimizer steps
Framework `miles` [39]


_Sampling and token budgets_
Temperature 1.0
Top- _𝑝_ 1.0
Max layers 8
Orchestrator max output tokens 24,576 tokens
Executor max output tokens 65,536 tokens
Final answer max output tokens 49,152 tokens


62

Training Language Models to Orchestrate Their Own Exploration


**N.1.** **PARL baseline setup**


Our PARL-style multi-agent RL baseline starts from Qwen3.5-9B without orchestration midtraining and
is evaluated on TCSBench, ArxivMath, and IMO-ProofBench (Table 5). At inference, the model may
spawn up to 20 subagents per trajectory. Despite this allowance, it invokes only 8.3 subagents on average.
Thus, increasing the available budget does not by itself induce sustained exploration. This premature
termination also makes matching realized inference compute difficult: a nominal budget specifies how
much computation a policy may use, rather than how much it actually uses.


**Matching realized inference compute through parallel sampling.** To compare at similar generatedtoken budgets, we scale PARL computation externally. We sample multiple independent PARL trajectories,
each retaining the 20-subagent limit, and aggregate their outputs into a final answer or proof. We vary
the number of parallel trajectories, termed the _width_, while reporting realized generated tokens per
problem. This permits additional inference computation without relying on the policy to invoke more
subagents within an individual trajectory.


**Configuration** **IMO-ProofBench** **ArxivMath** **TCSBench**


PARL width 2 28.6 / 364k 10.4 / 389k 18.3 / 217k
PARL width 4 33.8 / 715k 25.0 / 733k 17.4 / 419k
PARL width 8 29.5 / 1.45M 25.0 / 1.43M 19.3 / 822k
PARL width 12             -             - 20.1 / 1.24M


**`LOrE`** -RL-9B **62.2** / 1.01M **40.6** / 1.46M **34.2** / 1.34M


Table 12: _**PARL versus**_ _**`LOrE`**_ _**at comparable realized inference compute.**_ Cells report score (%) / mean generated tokens per
problem. TCSBench and IMO-ProofBench use normalized rubric scores; ArxivMath uses accuracy. PARL width is the number
of independent trajectories whose outputs are aggregated, with up to 20 subagents allowed per trajectory. Dashes indicate
unavailable results. Token budgets are approximately matched, rather than identical.


PARL remains substantially below **`LOrE`** even when its realized inference compute approaches or exceeds
that of **`LOrE`** (Table 12). Independent parallel sampling increases token consumption but does not recover
the benefits of coordinated, iterative exploration. These results suggest that the limitation is not simply a
lack of available compute: effective test-time scaling also requires learning how to allocate that compute
toward productive exploration.

### **O. Evaluation**


Table 13: _**Evaluation configuration across benchmarks.**_ Custom judge prompts extract the model’s final answer and compare
it against the reference.


**Benchmark** **Judge (effort)** **Scoring** **Prompt**


TCSBench GPT-5.6-Luna (high) Rubric (0–7) TCSBench eval prompt
IMO ProofBench Gemini-3.1-Pro (high) Rubric (0 _/_ 1 _/_ 6 _/_ 7) Original paper
ArxivMath-0626 GPT-5.6-Luna (medium) Final answer Custom
FrontierScience Olympiad GPT-5.6-Luna (medium) Final answer Original paper
HLE GPT-5.6-Luna (medium) Final answer Custom


63

