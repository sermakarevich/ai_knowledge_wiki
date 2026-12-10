# **3. Exploration through Orchestration**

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
