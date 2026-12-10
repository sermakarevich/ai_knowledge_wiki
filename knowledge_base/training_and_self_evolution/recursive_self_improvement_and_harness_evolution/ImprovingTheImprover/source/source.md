# Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents?
Source: https://arxiv.org/pdf/2612.14010
Kind: pdf
Fetched: 2026-12-10T16:37:33.826999+00:00
Tool: pdfparse

## Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents?

Yi Lu [∗] Jinglan Yang [∗] Yuyi Ao [∗]


Carnegie Mellon University

```
          {yilu4, jinglany, yuyia}@cs.cmu.edu

```

**Abstract**


Recent advances in automatic harness optimization have enabled agents to improve not only their

task-solving harnesses but also the mechanisms that improve them. However, whether autonomous

evolution can achieve **Recursive Harness Improvement (RHI)**, where each generation becomes a better

harness improver than its predecessor, remains unclear. We investigate this question in web search agents.

We develop an autonomous creator–executor co-evolution framework in which both roles share a fixed base

model, and introduce a generation-wise evaluation protocol that measures each creator’s harness-improving

capability under identical conditions. Experiments across three web search benchmarks and three base

models show that evolved creators can surpass the initial creator, but their gains fluctuate across generations

rather than accumulating, a difference that first-versus-last comparisons overlook. Co-evolution yields

executors that retrieve evidence more precisely than fixed-creator optimization, yet whether continued

creator evolution helps is task-dependent, and executor gains do not accelerate. Trajectory analysis further

shows that effective creators build compact, measurement-centred harnesses but attribute edits only within

individual rounds. These findings suggest that autonomous evolution of web search agents remains far

from reliably achieving RHI.

### **1 Introduction**


Recent advances in large language model (LLM) agents have shown that agent performance depends not only

on the underlying base model but also on the harness that governs agent behavior, including tool orchestration,



![](../images/source-p1-1.png)










 **Creator**

��
**Executor**
_search agent_


 **Measured**


_generation_



![](../images/source-p1-2.png)





















**Figure 1:** Overview of recursive harness improvement (RHI) in web search agents.


∗Equal contribution.


1

execution workflows, memory, and verification mechanisms [21, 23, 32]. Harness design is particularly

important for web search agents, where effective task solving requires complex query planning [10, 26],

iterative information retrieval [33, 39], cross-source evidence synthesis [27, 30], and source verification

[6, 12].


To reduce reliance on manual harness engineering, recent research has increasingly explored automatic

harness optimization. This process can be conceptualized within a creator–executor framework, where an

executor performs downstream tasks and generates execution feedback, while a creator uses this feedback to

propose modifications to the executor’s harness. Within this framework, existing approaches to web search

harness optimization primarily follow an **Iterative Harness Improvement** paradigm, in which a creator with

a fixed harness repeatedly refines executor-side components, such as skills and tools, to improve downstream

search performance [11, 18]. However, iterative harness improvement remains constrained by the creator’s

ability to generate effective harness modifications. To overcome this limitation, recent studies have explored

**Meta-Level Harness Improvement**, extending harness optimization to the creator itself [15, 16, 25, 40].
This enables **Creator–Executor Co-Evolution**, where the creator iteratively improves the executor’s harness

while evolving its own harness based on optimization feedback. While promising results have been reported

in domains such as coding, creator–executor co-evolution remains largely unexplored for web search. More

fundamentally, modifying the creator’s harness during co-evolution does not by itself imply that the creator

becomes better at improving harnesses. Existing studies have primarily compared the initial and final

creators [36], leaving it unclear how the creator’s harness-improvement capability evolves across generations.


We therefore study **Recursive Harness Improvement (RHI)** in web search agents. Inspired by Good’s

concept of an “ultraintelligent machine” [8], we consider a recursive loop in which an agentic system improves

its own harness to produce its next-generation successor. We define RHI as the phenomenon in which,

across successive generations, each generation becomes better at improving harnesses than its predecessor

(Figure 1). Characterizing how this capability evolves across generations is essential for assessing the value

of continued creator–executor co-evolution in web search, where each additional generation requires costly

search-based rollouts: if it saturates quickly, additional generations offer little benefit over fixed-creator

iterative improvement; if it keeps growing, the number of generations may become a new scaling axis for

harness optimization in web search agents.


Specifically, we first develop an autonomous creator–executor harness co-evolution framework for web

agents, in which both roles share a fixed base model and the creator evolves both its own and the executor’s

harnesses without human intervention or predefined performance-based rules. This provides a controlled

setting for examining whether RHI can emerge through autonomous self-improvement. We then introduce a

generation-wise evaluation protocol that examines RHI from two perspectives: at the creator level, whether

successive creators become more capable of improving harnesses; and at the executor level, whether continued

creator evolution leads to additional downstream search performance gains.


Using this framework and evaluation protocol, we conduct experiments on BrowseComp-Plus, WideSearch,

and DeepSearchQA to study whether RHI exists in co-evolving web search agents, whether it brings practical

value, and what search strategies and behaviors emerge during evolution.


Our experiments yield three main findings:


1. **RHI** **does** **not** **emerge** **under** **autonomous** **co-evolution.** Evolved creators can outperform the

initial creator on held-out tasks, but these gains do not accumulate: they are often reversed in later

generations, the most evolved creator is frequently not the strongest, and executor gains show no

sustained acceleration. Judged only by first-versus-last comparisons, several of these runs would appear

to be successful self-improvement.


2. **Creator evolution helps, but more is not reliably better.** Co-evolved executors retrieve evidence

more precisely than those from fixed-creator optimization (e.g., BrowseComp-Plus recall rises from

82.3% to over 92% with fewer searches). Whether continued evolution helps, however, depends on the


2

task: freezing the creator midway is best on BrowseComp-Plus, while evolving it to the end is best on

WideSearch. When to stop thus becomes a design decision in its own right.


3. **Good improvers measure rather than accumulate.** Effective creators keep compact, measurement
centred harnesses that attribute each edit to its effect, whereas weaker ones keep adding rules and

middleware. This attribution, however, remains local to individual rounds, which may explain why

gains fail to compound. Emerging search strategies, in turn, follow task and evidence structure, e.g.,

query formulation over a fixed corpus versus source selection on the open web.

### **2 Related Work**


**2.1** **Automatic Harness Optimization**


Automatic harness optimization aims to improve LLM agents by modifying the scaffolding surrounding a base

model, including prompts, tools, memory, and execution workflows. **Iterative Harness Improvement** seeks

to produce effective harnesses through repeated optimization. Existing approaches can be broadly categorized

into external and self-directed optimization. External approaches employ a separate creator, predefined

search strategies, or human guidance to refine the target harness, as exemplified by Meta-Harness [16]

and related methods [15, 19, 20, 29]. In contrast, self-directed approaches enable agents to modify their

own operating harnesses based on execution feedback [14, 31, 34]. Both primarily focus on improving

the resulting harnesses rather than the capability of the improvement process itself. **Meta-Level Harness**
**Improvement** extends the optimization target from harness configurations to the mechanisms that generate

harness improvements [5, 25, 37]. HSI [40] introduces a meta-evolver that modifies the harness evolver’s

strategy, while Hyperagents [36] integrates task-solving and self-modification into a self-referential system.


However, making an improvement mechanism modifiable does not necessarily imply that its ability to

generate future improvements increases over time. **Recursive Harness Improvement** requires this stronger

property: successive generations of harness creators should become increasingly capable of improving

previously unseen harnesses, with these gains accumulating across generations. Despite progress in both

iterative and meta-level optimization, whether such capability can systematically increase across creator

generations remains insufficiently established.


**2.2** **Self-Improving Web Search Agents**


Web search and deep research provide a challenging setting for agent self-improvement, requiring adaptive


querying, evidence synthesis, and multi-step reasoning. One line of work improves search capabilities

through model training, including fine-tuning, reinforcement learning, and self-distillation [7, 17, 22, 33].

These approaches primarily update model parameters rather than optimize the harness surrounding a fixed

model. Another line of work improves search agents through harness optimization. SkillHone [18] and

Web2BigTable [11] focus on specific harness components such as skills and memory, while EvoFSM [38] and

AgentDisCo [13] explore broader harness optimization spaces involving workflows and agent configurations.

However, these methods primarily focus on improving search agents’ task performance. In contrast, our

work investigates whether successive generations of harness creators can become increasingly capable of

diagnosing and improving web-search harnesses through co-evolution.


3

### **3 Method**

**3.1** **Harness and Harness Space**


A harness defines the non-parametric configuration that governs an agent’s behavior. The harness space is

defined as

H = { _𝐻_ ∈C × I × O × S | Valid( _𝐻_ )} _,_ (1)


where,,, and denote the configuration spaces for context, interface, orchestration, and state
C I O S
management, respectively. Valid _𝐻_ indicates whether a configuration satisfies the system constraints.
( )
Harness optimization searches this space to improve agent behavior without modifying the underlying model

parameters.


**3.2** **Creator–Executor System**


The minimal agentic system for automatic harness optimization consists of two functional roles: a _creator_
and an _executor_ . The executor performs downstream tasks and generates execution traces, while the creator

uses these traces and task feedback to improve harness configurations. Both roles share the same underlying

language model _𝑀_, whose parameters remain fixed throughout evolution. At generation _𝑡_, they are represented

as



_𝐶𝑡_ = _𝑀, 𝐻𝑡_ _[𝐶]_
(



_𝑡_ _[𝐶]_ [)] _[,]_ _𝐸𝑡_ = _𝑀, 𝐻𝑡_ _[𝐸]_
(



_𝑡_ _[𝐸]_ [)] _[,]_ (2)



_𝑡_ _[𝐶]_ and _𝐻𝑡_ _[𝐸]_
∈H _[𝐶]_



where _𝐻𝑡_ _[𝐶]_ and _𝐻𝑡_ _[𝐸]_ _[𝐸]_ denote their respective harnesses, drawn from the creator and executor

∈H _[𝐶]_ ∈H

harness spaces. The creator can modify both harnesses, allowing the system to evolve not only its task-solving

behavior but also its ability to produce future harness improvements.



where _𝐻_ _[𝐶]_



**3.3** **Autonomous Co-Evolution Framework**



**Co-Evolution** **Algorithm.** Algorithm 1 presents our co-evolution framework. The process begins by

executing and evaluating the initial executor _𝐸_ 0 to collect execution traces and scores for all reported metrics.

At each generation _𝑡_, the creator _𝐶𝑡_ first updates the executor harness using historical modifications _𝐸_,
M
metric feedback, and execution traces . The updated executor _𝐸𝑡_ 1 is then executed and evaluated, and
R T +
the resulting records are added to the histories. Using these updated histories and the creator modification

history _𝐶_, the same creator _𝐶𝑡_ updates its own harness to produce _𝐶𝑡_ 1. The process then repeats across
M +
generations. The traces _𝜂𝑡_ _[𝐸]_ [and] _[𝜂][𝐶]_ _𝑡_ [record] [the] [creator’s] [execution] [during] [executor] [and] [creator] [harness]


modifications, respectively. Each feedback record _𝑅𝑡_ maps metric names to their scores.


**Autonomous Evolution, Not Performance-Gated Selection.** Unlike prior approaches that rely on human
designed evolution policies, such as regression-based acceptance, or performance-guided selection [1, 19, 34,

35], our framework leaves decisions about harness modifications to the creator itself. When a modification

leads to performance regression, identifying the underlying failure, diagnosing its causes, and determining

how to recover are important aspects of harness-improvement capability. External selection rules would

partially take over these decisions, obscuring the creator’s own recovery behavior. Therefore, our framework

allows non-monotonic evolution and provides a fairer setting for investigating whether harness-improvement

capability can itself improve recursively.


**Dual-Dimensional Evaluation.** During autonomous harness evolution, we employ two complementary
external judges: (1) a _Benchmark Judge_, which evaluates the correctness of the executor’s final answer, and
(2) an _Integrity Judge_, which examines execution traces and final answers to detect potential reward hacking.


4

**Algorithm 1** Autonomous Creator–Executor Co-Evolution



**Require:** Base model _𝑀_ ; initial harnesses _𝐻_ 0 _[𝐶]_ _[, 𝐻]_ 0 _[𝐸]_ [; evolution task set][ D][evo][; reported metrics][ K] _[𝑏]_ [; number of iterations]


_𝐾_
**Ensure:** Evolved harnesses _𝐻_ _[𝐶]_ _[, 𝐻]_ _[𝐸]_



**Require:** Base model _𝑀_ ; initial harnesses _𝐻_ _[𝐶]_




_[𝐶]_

_𝐾_ _[, 𝐻]_ _𝐾_ _[𝐸]_



_𝐾_ _𝐾_


1: _𝐸,_ _𝐶_ _,_ _,_
M M R T ←[]
_// Phase 1:_ _Initial Execution and Feedback Collection_
2: _𝐸_ 0 _𝑀, 𝐻_ 0 _[𝐸]_
3: _𝜏_ 0 ←( _𝐸_ 0 _._ Run [)] evo
4: _𝑅_ 0← _𝑘,_ Evaluate(D ) _𝜏_ 0 _,_ evo; _𝑘_ : _𝑘_ _𝑏_
5: ←{( _𝑅_ 0 _,_ _𝜏_ (0 D )) ∈K }
R ←[ ] T ←[ ]
_// Phase 2:_ _Iterative Co-Evolution_
6:7: **for** _𝑡𝐶_ = _𝑡_ 0←( _, . . ., 𝐾𝑀, 𝐻𝑡_ _[𝐶]_ - [)] 1 **do**



7: _𝐶𝑡_ ←( _𝑀, 𝐻𝑡_ _[𝐶]_ [)]

_// Evolve executor_
8: _𝐻𝑡_ _[𝐸]_ 1 _[, 𝜂]_ _𝑡_ _[𝐸]_ [)]
( + [←]



8: _𝐻𝑡_ _[𝐸]_ 1 _[, 𝜂]_ _𝑡_ _[𝐸]_ [)] _𝑡_ _[,]_ [ M] _[𝐸][,]_ [ R] _[,]_ [ T)]
( + [←] _[𝐶][𝑡]_ _[.]_ [EditE][(] _[𝐻]_ _[𝐸]_

_// Execute and evaluate_
9: _𝐸𝑡_ 1 _𝑀, 𝐻𝑡_ _[𝐸]_ 1 [)]
+ ←( +



_𝑡_ _[𝐸]_ [)] [←] _[𝐶][𝑡]_ _[.]_ [EditE][(] _[𝐻]_ _𝑡_ _[𝐸]_



_𝑡_ _[𝐸]_ +1 _[, 𝜂]_ _𝑡_ _[𝐸]_



9: _𝐸𝑡_ 1 _𝑀, 𝐻𝑡_ _[𝐸]_ 1 [)]

10:11: _𝜏𝑅𝑡𝑡_ +++11←←{(←( _𝐸𝑡_ + _𝑘,_ 1 _._ EvaluateRun+ (Devo() _𝜏𝑡_ +1 _,_ Devo; _𝑘_ )) : _𝑘_ ∈K _𝑏_ }
_// Update executor history_
12: Append _𝐸,_ _𝐻𝑡_ _[𝐸][, 𝐻]_ _𝑡_ _[𝐸]_ 1 _[, 𝜂]_ _𝑡_ _[𝐸]_ [))]
(M ( +



12: Append _𝐸,_ _𝐻𝑡_ _[𝐸][, 𝐻]_ _𝑡_ _[𝐸]_ 1 _[, 𝜂]_ _𝑡_ _[𝐸]_ [))]

13:14: AppendAppend(M(R(T _, 𝑅, 𝜏𝑡𝑡_ (++11)) +
_// Evolve creator_
15: _𝐻𝑡_ _[𝐶]_ 1 _[, 𝜂][𝐶]_ _𝑡_ [)] _𝑡_ _[,]_
( + [←] _[𝐶][𝑡]_ _[.]_ [EditC][(] _[𝐻][𝐶]_



_𝑡_ _[𝐸][, 𝐻]_ _[𝐸]_



_𝑡_ _[𝐸]_ +1 _[, 𝜂]_ _𝑡_ _[𝐸]_



15: _𝐻𝑡_ _[𝐶]_ 1 _[, 𝜂][𝐶]_ _𝑡_ [)] _𝑡_ _[,]_ [ M] _[𝐶]_ _[,]_ [ M] _[𝐸][,]_ [ R] _[,]_ [ T)]
( + [←] _[𝐶][𝑡]_ _[.]_ [EditC][(] _[𝐻][𝐶]_

_// Update creator history_
16: Append _𝐶_ _,_ _𝐻𝑡_ _[𝐶]_ _[, 𝐻]_ _𝑡_ _[𝐶]_ 1 _[, 𝜂][𝐶]_ _𝑡_ [))]
(M ( +




_[𝐶]_ _𝑡_ [)] [←] _[𝐶][𝑡]_ _[.]_ [EditC][(] _[𝐻]_ _𝑡_ _[𝐶]_



_𝑡_ _[𝐶]_ +1 _[, 𝜂][𝐶]_ _𝑡_



16: Append _𝐶_ _,_ _𝐻𝑡_ _[𝐶]_ _[, 𝐻]_ _𝑡_ _[𝐶]_ 1 _[, 𝜂][𝐶]_ _𝑡_ [))]

17: **end for** (M ( +
18: **return** _𝐻𝐾_ _[𝐶]_ _[, 𝐻]_ _𝐾_ _[𝐸]_



_𝑡_ _[𝐶]_ _[, 𝐻][𝐶]_



_𝑡_ _[𝐶]_ +1 _[, 𝜂][𝐶]_ _𝑡_



_𝐾_



If a violation is detected, the task is assigned the worst possible task-quality outcome. This design prevents

detected reward hacking from being rewarded as genuine task-quality improvement.


**3.4** **Evaluation Protocol for Recursive Harness Improvement**


We evaluate recursive harness improvement from two perspectives: whether successive creator generations


become more capable of improving harnesses, and whether this improvement yields cumulative benefits for

downstream task performance.


**3.4.1** **Creator-Level Evaluation of Recursive Improvement**

**Task Partition and One-Round Improvement.** We construct a meta-evaluation task set Dmeta, which is
excluded from the co-evolution process, and partition it into two disjoint splits: adaptation and test. We first

execute a fixed reference executor harness _𝐻_ _[𝐸]_

ref [on the adaptation split to collect initial execution trajectories]

ref and evaluation feedback ref, which are held fixed across all creator generations. The reference harness is
T R
also evaluated on both splits to establish baseline scores.


After co-evolution, each saved creator _𝐶𝑡_ ( _𝑡_ = 0 _, . . ., 𝐾_ ) performs one round of harness improvement

under identical conditions and the same improvement budget:



_𝐻_ _[𝐸]_

ref _[,]_ [ ∅] _[,]_ [ R][ref] _[,]_ [ T][ref]



_𝐻_ [ˆ] _𝑡_ _[𝐸]_
(



_𝑡_ _[𝐸]_ [)] [=] _[ 𝐶][𝑡]_ _[.]_ [EditE]



(︂



)︂



_𝑡_ _[𝐸][,]_ _[𝜂]_ [ˆ] _𝑡_ _[𝐸]_



_._ (3)



5

Here, _𝜂_ ˆ _𝑡_ _[𝐸]_ [denotes the creator’s execution trace, and][ ∅] [indicates that no prior executor modification history is]

provided. The updated harness _𝐻_ [ˆ] _[𝐸]_ [is then evaluated on both splits to measure improvements on observed and]



Here, _𝜂_ ˆ _[𝐸]_



provided. The updated harness _𝐻𝑡_ [is then evaluated on both splits to measure improvements on observed and]


unseen tasks, respectively. The test tasks and their feedback remain inaccessible to the creator during harness

modification.



**Creator Capability Metrics.** For each reported evaluation metric _𝑘_, we measure creator capability as the

difference in average task performance between the updated and reference executor harnesses:



_𝑄_ _𝑥_ _𝐶𝑡_ ; _𝑘_ = _𝑟_ ¯ _𝑡_ _[𝑥]_
( )



_𝑡_ _[𝑥]_ [(] _[𝑘]_ [) −] _[𝑟]_ [¯] _[𝑥]_




_[𝑥]_ (4)

ref [(] _[𝑘]_ [)] _[,]_



where _𝑥_ ∈{adapt _,_ test} denotes the evaluation split, _𝑘_ denotes an evaluation metric, and _𝑟_ ¯ _𝑡_ _[𝑥]_ [(] _[𝑘]_ [)] [and] _[𝑟]_ [¯] ref _[𝑥]_ [(] _[𝑘]_ [)]

are the average scores of the updated and reference harnesses on split _𝑥_ under metric _𝑘_, respectively. The

adaptation score measures improvement on observed tasks, while the test score measures improvement on

unseen tasks. Positive changes indicate improvement for higher-is-better metrics.



_𝑡_ _[𝑥]_ [(] _[𝑘]_ [)] [and] _[𝑟]_ [¯] _[𝑥]_



where _𝑥_ adapt _,_ test denotes the evaluation split, _𝑘_ denotes an evaluation metric, and _𝑟_ ¯ _𝑡_ _[𝑥]_
∈{ }



**Evidence of Recursive Improvement.** We assess recursive improvement by comparing creator capability

scores _𝑄_ _𝑥_ _𝐶𝑡_ ; _𝑘_ with those of the preceding creator _𝐶𝑡_ 1 at each generation. Since all creators are evaluated
( )       against the same reference harness _𝐻_ _[𝐸]_

ref [under identical conditions, changes in these scores reflect differences]

in their harness-improvement capabilities. We focus on repeated inter-generation gains and overall trends on

the test split.


**3.4.2** **Executor-Level Evaluation**


For executor-level evaluation, we use two disjoint task splits: the evolution set evo, which provides feedback
D
during co-evolution, and a held-out test split, which is excluded from evolution feedback. Each executor _𝐸𝑡_ is

evaluated on both splits.


**Generation-Wise Executor Performance.** For each metric _𝑘_ and split _𝑥_ ∈{evo _,_ test}, we measure executor
performance _𝑟_ ¯ _𝑡_ _[𝑥]_ [(] _[𝑘]_ [)] [as the average task-level score of] _[ 𝐸][𝑡]_ [on split] _[ 𝑥]_ [.]


**Improvement Acceleration.** To examine whether executor performance gains accelerate across generations,

we measure the change in consecutive performance gains:




[︂(︁ _𝑟_ ¯ _𝑥_




_[𝑥]_

_𝑡_ 1 [(] _[𝑘]_ [)][)︁]

**�����������������** 


_𝑎𝑡_ _[𝑥]_ [(] _[𝑘]_ [)] [=] _[ 𝜎]_ [(] _[𝑘]_ [)]



_𝑡_ _[𝑥]_ [(] _[𝑘]_ [)] [=] _[ 𝜎]_ [(] _[𝑘]_ [)]



**�����������������** **�����������������**
⏞ ⏟⏟ ⏞



_𝑥_

**�����������������** _𝑡_ [(] _[𝑘]_ [) −] _[𝑟]_ [¯] _𝑡_ _[𝑥]_



Current Improvement



(5)



_𝑟_ ¯ _[𝑥]_

_𝑡_

- [(︁]




_[𝑥]_

_𝑡_ 1 [(] _[𝑘]_ [) −] _[𝑟]_ [¯] _𝑡_ _[𝑥]_

**�������������������** 



_[𝑥]_

_𝑡_ 2 [(] _[𝑘]_ [)][)︁]

**�������������������** 


]︂



_._



**�������������������** **�������������������**
⏞ ⏟⏟ ⏞



Previous Improvement

where _𝜎_ ( _𝑘_ ) denotes the preferred direction of metric _𝑘_ . A positive _𝑎𝑡_ _[𝑥]_ [(] _[𝑘]_ [)] [indicates that the direction-]

adjusted performance gain at generation _𝑡_ exceeds that of the preceding generation.

### **4 Experimental Setup**


**4.1** **Research Questions**


Our experiments focus on web search agents and are designed to address the following three research questions:


6

- **RQ1 (Existence)** : Does recursive harness improvement emerge during creator–executor co-evolution?


   - **RQ2 (Benefits):** Does creator–executor co-evolution yield greater performance gains on web search

tasks than fixed-creator iterative harness optimization?


   - **RQ3 (Evolutionary Patterns):** What patterns characterize successful creator–executor co-evolution in

web search agents?


**4.2** **Datasets**


We conduct experiments on three web search benchmarks. We use **BrowseComp-Plus** [3], along with

**DeepSearchQA** [9] and **WideSearch** [28]. These benchmarks cover challenging fact-finding and broad

information-gathering tasks. Due to the computational cost of recursive harness improvement, we sample 120

tasks from each benchmark and partition them into an evolution set evo and a meta-evaluation set meta at a
D D
ratio of 1:2. The meta-evaluation set is further divided equally into adaptation and test splits for creator-level

evaluation. The test split of the meta-evaluation also serves as the held-out evaluation set for executor-level

analysis, as these tasks are excluded from co-evolution feedback.


**4.3** **Evaluation**


**4.3.1** **Task-Level Evaluation.**


To evaluate task completion, we follow the benchmark-specific evaluation metrics. For BrowseComp-Plus, we

report Accuracy, Evidence Recall, and Search Calls. For DeepSearchQA, we report F1, Precision, Recall, All

Answers Correct, Fully Incorrect, and Correct with Excessive Answers. For WideSearch, we report Item-level

F1, Row-level F1, and Success Rate. Detailed definitions of these metrics are provided in Appendix B.

For integrity evaluation, we employ an LLM-as-a-judge approach, with the evaluation prompt provided in

Appendix A.


**4.3.2** **Research-Question-Level Evaluation.**



Following the evaluation protocol in Section 3.4, we investigate our three research questions. For RQ1, we

measure creator harness-improvement capability _𝑄_ _𝑥_ _𝐶𝑡_ ; _𝑘_ across generations on the meta-test split. For
( )
RQ2, we compare generation-wise executor performance _𝑟_ ¯ _𝑡_ _[𝑥]_ [(] _[𝑘]_ [)] [and improvement acceleration] _[ 𝑎]_ _𝑡_ _[𝑥]_ [(] _[𝑘]_ [)] [across]


different optimization settings on both evolution and held-out test tasks. For RQ3, we conduct a qualitative

analysis of co-evolution trajectories to identify the behaviors and modification patterns.


**4.4** **Models and Harness Configurations**


**Models.** For the cross-model co-evolution comparison, we use DeepSeek-V4.1-Flash [4], GPT-6 Luna [24],

and Claude Haiku 5.5 [2]. In each co-evolution experiment, the creator and executor share the same underlying

base model, following our self-improvement setting. For consistency, we use DeepSeek-V4.1-Flash as the

LLM judge across all experiments.


**Harness Evolution Rounds.** All harness optimization experiments run for _𝐾_ = 8 evolution rounds.


7

**Seed** **Harness** **Configurations.** We use LangChain’s Deep Agents as our underlying agent framework

and initialize both the creator and executor with minimal seed harnesses. For BrowseComp-Plus, web

access is disabled, and agents retrieve information exclusively from the fixed corpus using BM25 search,

embedding-based search (Qwen3-Embedding-0.6B), and full-document retrieval tools. For DeepSearchQA

and WideSearch, both agents use `tavily_search` and `tavily_extract` from the official LangChain

Tavily integration, with a maximum of 10 search results per query and Tavily’s generated answers disabled.

Additionally, both the creator and executor are equipped with built-in file-system and shell execution tools

across all benchmarks.


**4.5** **Baselines**


We design the following comparisons to address our three research questions:


   - **RQ1** **(Existence).** We compare successive creator generations _𝐶_ 0 _, . . ., 𝐶𝐾_ under identical meta
evaluation conditions to examine whether harness-improvement capability increases across generations.


   - **RQ2 (Benefits).** We compare full creator–executor co-evolution against three settings: (1) _Static Ex-_
_ecutor_, which retains its initial harness without modifications; (2) _Fixed-Creator Iterative Optimization_,

where the creator iteratively improves the executor harness while its own harness remains fixed; and (3)

_Partial Co-Evolution_, where creator evolution is stopped at a predefined generation _𝑡_ _[★]_ = 4. The creator

_𝐶𝑡★_ is then frozen and continues to optimize the executor for the remaining rounds.


   - **RQ3 (Evolutionary Patterns).** We analyze successful and unsuccessful co-evolution trajectories to

identify the behaviors and modification patterns associated with different evolutionary outcomes.

### **5 Results**


**5.1** **Existence of Recursive Harness Improvement (RQ1)**


Recursive harness improvement requires the creator itself to become increasingly capable of producing

effective harness modifications. To examine whether this capability emerges, we evaluate successive creator

generations _𝐶_ 0 _, . . ., 𝐶_ 8 under identical conditions, measuring their harness-improvement capability on

meta-evaluation tasks held out from co-evolution.


**5.1.1** **Creator Capability Across Benchmarks**


**Evolved creators can outperform the initial creator, but their gains do not accumulate across generations.**

Table 1 shows that creator capability on the test split does not grow steadily with generation on any benchmark.

BrowseComp-Plus is the most favorable case: every evolved creator outperforms _𝐶_ 0, and _𝐶_ 8 attains the largest

search-call reduction and the highest evidence recall. Even here, however, accuracy does not accumulate:

_𝐶_ 1 already reaches the accuracy capability of _𝐶_ 8, and several intermediate creators fall back below it. On
DeepSearchQA, the adaptation-split gain in the _all answers correct_ rate never declines across generations, but

this progression does not appear on the test split, where no later creator surpasses the F1 capability of _𝐶_ 0. On

WideSearch, test-split Item-F1 and Row-F1 fluctuate without a clear upward trend, and success-rate capability


declines in later generations. Notably, _𝐶_ 8 still scores higher than _𝐶_ 0 on both F1 metrics, so a first-versus-last

comparison alone would suggest successful recursive improvement.


8

**Table 1:** Generation-wise creator capability across benchmarks and base models under in-domain meta-evaluation.

Each entry reports _𝑄_ _𝑥_ _𝐶𝑡_ ; _𝑘_, the mean change in metric _𝑘_ relative to the reference executor after one creator edit on
meta-evaluation split _𝑥_ .( Differences are computed as updated minus reference; positive values indicate improvement for)

metrics marked, while negative values indicate improvement for metrics marked . The primary metric is listed first
for each benchmark. ↑ ↓


**Model** **Benchmark** **Meta split** _𝑥_ **Metric** _𝑘_ _𝑄_ _𝑥_ ( _𝐶𝑡_ ; _𝑘_ )


_𝐶_ 0 _𝐶_ 1 _𝐶_ 2 _𝐶_ 3 _𝐶_ 4 _𝐶_ 5 _𝐶_ 6 _𝐶_ 7 _𝐶_ 8



AccuracyEvidence recallSearch calls ↑ ↓ ↑ -11.1250.0250.024 -20.8750.0250.074 -21.3000.0500.107 -15.7500.0750.039 -11.8250.0250.076 -13.6500.0000.082 -19.4750.0000.017 -24.7750.0750.092 -33.3000.0750.110

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -0.050-0.002-4.125 -7.0750.0750.141 -19.4750.0500.114 -5.6250.0750.116 -16.8250.0250.082 -8.4000.0500.129 -11.8000.0250.061 -28.4250.0250.112 -34.3500.0750.149

Item-F1Row-F1Success rate ↑ ↑ ↑ 0.0000.0370.039 0.0780.0500.092 0.0520.0250.055 0.0880.0000.114 -0.0080.0250.035 0.0880.0250.032 -0.050-0.0120.003 0.0470.0000.057 -0.075-0.0090.017

Item-F1Row-F1Success rate ↑ ↑ ↑ -0.0230.0500.021 -0.029-0.0100.025 0.0000.0640.006 0.0030.0500.024 -0.0200.0000.007 0.0080.0250.008 -0.022-0.0430.000 -0.0270.0000.014 -0.0250.0140.065

F1PrecisionRecallAll answers correctFully incorrectCorrect with excess ↑ ↑ ↑ ↓ ↑ ↓ -0.100-0.2750.2850.2260.2500.256 -0.100-0.2750.3010.2350.2500.265 -0.100-0.2500.2830.2160.2750.257 -0.125-0.2000.2300.1830.2750.214 -0.125-0.2500.2910.2340.3250.273 -0.150-0.2250.2630.1970.3250.236 -0.175-0.2500.3070.2090.3250.266 -0.150-0.2250.2550.2090.3250.237 -0.175-0.2750.3310.2540.3750.298

F1PrecisionRecallAll answers correctFully incorrectCorrect with excess ↑ ↑ ↑ ↓ ↑ ↓ -0.075-0.0250.0590.0130.0750.041 -0.075-0.0250.0590.0030.0500.035 -0.050-0.0250.0570.0130.0400.050 -0.075-0.0210.0000.0290.0250.009 -0.050-0.042-0.025-0.0150.0030.025 -0.050-0.0120.0280.0250.0000.013 -0.050-0.0250.0290.0250.0190.004 -0.050-0.0250.0550.0330.0030.025 -0.010-0.075-0.0250.0470.0220.025

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -5.9500.0500.037 -15.975-0.0710.025 -0.016-6.6250.025 -2.8500.0340.075 -0.025-0.0286.225 -9.1250.1000.028 -9.2250.1000.018 -3.4000.1500.088 -0.018-6.6750.125

AccuracyEvidence recallSearch calls ↑ ↓ ↑ 12.8500.0250.068 -8.8000.0500.017 -0.004-3.6000.025 -0.0250.0670.025 2.5000.0750.072 -0.0380.0006.200 15.5250.0250.044 11.9250.1000.099 -4.3250.0500.029

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -12.3750.2000.221 -6.2250.2750.149 -16.475-0.0280.000 -8.4250.1260.200 -5.6500.1000.057 -8.6000.2750.229 -8.0750.2250.110 -10.5000.2250.059 -4.6250.2000.099

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -14.2000.2250.247 -0.1250.1000.087 -16.925-0.0480.000 -3.9750.1170.150 0.0750.0390.900 -1.3250.0750.089 -1.6500.0750.054 -2.5500.1750.107 -6.2750.2250.115


9



Adapt


Test


Adapt


Test


Adapt


Test


Adapt


Test


Adapt


Test



DeepSeek Flash

V4.1



BrowseComp-Plus


WideSearch


DeepSearchQA



GPT-6 Luna BrowseComp-Plus


Claude Haiku 5.5 BrowseComp-Plus

**Table 2:** metric _𝑘_ relative to the reference executor after one creator edit on meta-evaluation splitCross-benchmark generalization of creator capability. Each entry reports _𝑄_ _𝑥 𝑥_ (. _𝐶_ Metrics are defined by the _𝑡_ ; _𝑘_ ), the mean change in

meta-evaluation benchmark. Positive values indicate improvement for metrics marked, while negative values indicate
improvement for metrics marked . The primary metric is listed first for each benchmark. ↑
↓


**Evolution** **Meta evaluation** **Meta split** _𝑥_ **Metric** _𝑘_ _𝑄_ _𝑥_ ( _𝐶𝑡_ ; _𝑘_ )


_𝐶_ 0 _𝐶_ 1 _𝐶_ 2 _𝐶_ 3 _𝐶_ 4 _𝐶_ 5 _𝐶_ 6 _𝐶_ 7 _𝐶_ 8



F1PrecisionRecallAll answers correctFully incorrectCorrect with excess ↑ ↑ ↑ ↓ ↑ ↓ -0.075-0.0250.0630.0230.1000.050 -0.050-0.0250.0560.0270.0500.048 -0.100-0.0250.0550.0120.1000.043 -0.0500.0000.0210.0070.0750.024 -0.025-0.0060.0050.0000.0000.010 -0.075-0.0010.0340.0500.0000.025 -0.0500.0240.0750.0000.0190.007 -0.0500.0330.0750.0000.0390.022 -0.025-0.0500.0700.0560.0600.125

F1PrecisionRecallAll answers correctFully incorrectCorrect with excess ↑ ↑ ↑ ↓ ↑ ↓ -0.075-0.0250.0590.0020.0500.033 -0.0250.0000.0460.0120.0000.032 -0.075-0.025-0.0100.0590.0250.025 -0.075-0.0250.0110.0590.0750.038 -0.0040.0000.0000.0110.0000.005 -0.075-0.0250.0590.0110.0750.038 -0.002-0.050-0.0250.0540.0250.027 -0.013-0.039-0.0500.0070.0000.025 -0.004-0.0250.0110.0250.0020.000

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -0.125-0.103-7.100 15.300-0.025-0.044 -21.900-0.075-0.125 -0.020-3.8000.025 14.600-0.050-0.051 -0.125-0.073-7.800 -0.025-0.0624.000 -0.007-4.2000.025 10.100-0.050-0.060

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -8.7000.0000.019 15.900-0.0250.018 -19.600-0.100-0.054 -0.025-0.0322.000 15.7000.0000.041 -0.025-0.073-3.600 -0.025-0.0078.300 -0.075-0.0032.300 -0.0758.7000.010

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -13.200-0.0180.000 -0.025-0.052-9.100 -2.5000.0000.017 -13.600-0.050-0.006 -15.9000.0250.010 -23.000-0.100-0.064 -0.050-0.033-7.900 -0.050-0.040-8.400 -0.025-0.025-1.000

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -25.300-0.075-0.061 -22.300-0.025-0.048 -12.0000.0500.039 -24.100-0.025-0.075 -31.600-0.050-0.111 -36.400-0.0280.000 -16.800-0.025-0.046 -13.100-0.025-0.104 -14.200-0.050-0.057



BrowseComp-Plus DeepSearchQA


DeepSearchQA BrowseComp-Plus


WideSearch BrowseComp-Plus



Adapt


Test


Adapt


Test


Adapt


Test



**Adaptation-split gains transfer to held-out tasks on BrowseComp-Plus, but not on DeepSearchQA or**
**WideSearch.** For BrowseComp-Plus, _𝐶_ 8 achieves identical accuracy capability on both splits, with evidence

recall and search-call reductions slightly larger on the test split. For DeepSearchQA and WideSearch, gains

on the adaptation split do not carry over consistently: test-split gains are much smaller and do not follow the

adaptation-split trajectory. Improvement on the tasks a creator adapts to is therefore not a reliable indicator of

improvement on unseen tasks.


**5.1.2** **Creator Capability Across Base Models**


**Base models shape distinct patterns of capability growth and harness modification.** Comparing creators

of three base models on BrowseComp-Plus (Table 1), we observe distinct growth patterns: DeepSeek

Flash V4.1’s evolved creators consistently outperform its initial creator on the test split, Claude Haiku 5.5

fluctuates without surpassing its initial test accuracy, and GPT-6 Luna shows stronger adaptation gains in later

generations. The editing traces also reveal distinct modification patterns for addressing inefficient search.

DeepSeek Flash V4.1 combines changes to tools, skills, and prompts, including retrieval-interface redesign,

whereas GPT-6 Luna and Claude Haiku 5.5 mainly refine search guidance through prompts. Thus, the base

model shapes not only how creator capability grows, but also how creators modify the harness.


**5.1.3** **Cross-Benchmark Generalization of Creator Capability**


**Cross-benchmark transfer is limited and depends on the evolution benchmark.** Table 2 shows that

what transfers, if anything, depends on the source benchmark. BrowseComp-Plus DeepSearchQA
→
transfers mainly as answer precision: all nine creators improve precision on the test split, consistent with


10

**Table 3:** Held-out test performance of the final executor _𝐸_ 8 under different optimization settings using DeepSeek Flash
V4.1. Each setting is evolved and evaluated on the same benchmark for _𝐾_ = 8 rounds, and scores are computed on

held-out test tasks excluded from evolution feedback.


**BrowseComp-Plus**
**Strategy** **Acc.** **(%)** ↑ **Rec.** **(%)** ↑ **Search** ↓


Static Executor 90.0 83.8 65.1

Fixed Creator 95.0 82.3 21.4

Partial Co-Evolution **97.5** **92.2** **14.8**

Full Co-Evolution 92.5 92.0 16.4


**WideSearch**
**Strategy** **Item-F1** ↑ **Row-F1** ↑ **SR** ↑


Static Executor 0.663 0.426 0.050

Fixed Creator 0.646 0.477 **0.075**

Partial Co-Evolution 0.685 0.498 0.050

Full Co-Evolution **0.726** **0.509** 0.050


the single-answer optimization pressure of BrowseComp-Plus, though this transfer does not strengthen

consistently across generations. WideSearch BrowseComp-Plus transfers only as search efficiency: all nine
→
creator generations reduce search calls on both splits, but accuracy mostly falls below that of the reference

executor. DeepSearchQA BrowseComp-Plus yields no consistent benefit, with accuracy mostly falling
→
below that of the reference executor on both splits. Creators thus appear to carry over benchmark-specific

strategies rather than a general capability to improve harnesses.


**More evolved creators do not necessarily generalize better across benchmarks.** Although the source

benchmark shapes which advantages transfer, further evolution on it does not consistently strengthen them.

Experience accumulated on the source benchmark is not uniformly reusable: on BrowseComp-Plus, _𝐶_ 8

achieves the largest test search-call reduction and evidence recall gain, yet after transfer to DeepSearchQA

its test F1 capability (0.002) falls below that of _𝐶_ 1 (0.032). Differences in search environments, answer

requirements, and evaluation formats require creators to adapt such experience. Further evolution on the

source benchmark therefore does not reliably translate into stronger improvement on a new benchmark.


**5.2** **Benefits of Creator–Executor Co-Evolution (RQ2)**


We further investigate whether co-evolution translates into better downstream executor performance. We


compare four settings: static execution, fixed-creator optimization, full co-evolution, and partial co-evolution,

in which the creator co-evolves with the executor for the first half of the rounds and is then frozen for the

remainder.


**Co-evolved executors exhibit stronger information acquisition.** As shown in Table 3, all three optimization

settings substantially reduce the search cost of the static executor on BrowseComp-Plus, cutting the average

number of search calls by 67% (Fixed Creator), 77% (Partial Co-Evolution), and 75% (Full Co-Evolution).

However, only co-evolution turns this efficiency gain into stronger information acquisition. Under Fixed

Creator, fewer searches also lead to reduced evidence coverage, with recall slightly declining from 83.8% to

82.3%. In contrast, both co-evolution settings use even fewer search calls while raising evidence recall to 92.2

and 92.0. The co-evolved executors therefore do not simply search less; they retrieve the supporting evidence

more precisely with fewer queries. A similar trend holds on WideSearch: both co-evolution settings achieve


11

**Figure** **2:** Generation-wise executor performance _𝑟_ ¯ _𝑡_ _[𝑥]_ [(] _[𝑘]_ [)] [on] [BrowseComp-Plus] [using] [DeepSeek] [Flash] [V4.1] [under]

different optimization settings, on (a) the evolution set ( _𝑥_ = evo) and (b) the held-out test set ( _𝑥_ = test). For Partial
Co-Evolution, creator evolution stops at generation _𝑡_ _[★]_ = 4, while executor optimization continues.


higher Row-F1 than Fixed Creator, and Item-F1 increases with the extent of creator evolution, reaching 0.726

under Full Co-Evolution, further demonstrating the benefits of creator evolution for fine-grained information

retrieval.


**Executor performance improves steadily but does not accelerate under co-evolution.** As shown in

Figure 2, executor performance does not increase monotonically under any optimization setting. Since

evolution is not performance-gated, regressions are retained and may only be repaired in later rounds.
Correspondingly, the acceleration _𝑎𝑡_ _[𝑥]_ [(] _[𝑘]_ [)][ computed from these curves alternates in sign across generations,]


indicating that co-evolution does not speed up improvement. Instead, co-evolution sustains an overall favorable

trend on the test split: under Full Co-Evolution, recall and accuracy trend upward while search calls trend

downward, although the accuracy gains are small (within three of the 40 test tasks). This trend is particularly

evident for recall, which improves at every generation from _𝐸_ 0 to _𝐸_ 6 (83.8% to 89.6%) and reaches 92.0% at

_𝐸_ 8 after a brief dip at _𝐸_ 7. In contrast, under Fixed Creator, recall peaks at 87.5% at _𝐸_ 3 and then falls back to

82.3% by _𝐸_ 8, below its initial level.


**Executor performance benefits primarily from early-stage creator evolution.** Continued creator evolution

provides no additional benefit over Partial Co-Evolution. After the creator is frozen, Partial Co-Evolution

steadily improves test recall from 86.8% to 92.2% and accuracy from 92.5% to 97.5% over the last two

generations, yielding the strongest final executor on both splits. In the same rounds, Full Co-Evolution

fluctuates more strongly, with test accuracy dropping from 97.5% to 90.0% before partially recovering. These

results suggest that the main role of creator evolution is to build a strong optimizer early on, whereas further

creator evolution mainly introduces additional variance rather than consistent gains.


**5.3** **Evolutionary Patterns of Creator–Executor Co-Evolution (RQ3)**


**5.3.1** **What makes a good harness improver and a good executor?**


To characterize effective harness improvers, we select the top three and bottom three creators from each

of the preceding co-evolution experiments based on their meta-evaluation performance, forming high- and

low-performing groups.


12

**Creator Harness Characteristics.** We compare the harnesses that creators build for themselves along four
components. **Context:** effective creators encode epistemic constraints (e.g., requiring failures to be counted
across all training cases before being named) rather than domain-specific mandates. **Interface:** effective

creators build diagnostic tools that answer the question deciding the next edit, such as separating retrieval

failures from synthesis failures, rather than exposing raw execution traces. **Orchestration:** effective creators

fix a lightweight workflow (diagnose, commit to few levers, estimate reach, edit, verify) with code limited to

boundary guards, whereas weaker creators embed the workflow in growing middleware that tends to exhaust

the step budget. **State management:** effective creators maintain a measured ledger with per-round attribution

and explicit kill rules, whereas weaker creators record lessons without enforcing them across rounds. Overall,

harness effectiveness depends not on the number of rules or system complexity. Effective creator harnesses

are compact and centred on measurement, while weaker ones grow by adding surfaces.


**Web-Search-Specific Harness Design Patterns** Retrieval strategies diverge along a single axis: whether

the creator can control the retrieval tool itself. In fixed-corpus tasks (BrowseComp-Plus), the retriever is

immutable, so creators focus on query formulation. The most widely shared strategy, appearing across all

seven run configurations, decomposes a question into ranked clues and selects the retrieval method (lexical,

dense, or hybrid) based on clue type, while programmatically rejecting duplicate queries. In open-web

tasks, the base harness already configures search parameters, so creators instead focus on source selection.

Set-valued questions (DeepSearchQA) drive harnesses toward source-level precision, treating snippets as

pointers to authoritative documents rather than sufficient evidence. Table-completion tasks (WideSearch)

drive harnesses toward coverage, collecting records across pages and capping effort on individual missing

entries. These findings suggest that harness strategies emerging through co-evolution in web-search settings

are shaped by task characteristics and evidence structure.


**5.3.2** **Learning from Failure in Autonomous Co-Evolution**


**Failure** **recognition** **goes** **beyond** **score** **monitoring.** During evolution, agents not only track changes

in performance scores but also analyze execution traces to identify ineffective or harmful modifications.

Ineffective modifications are introduced into the harness but never take effect during task execution, making

them difficult to detect through performance scores alone. For example, in the DeepSearchQA co-evolution

experiments, the creator found that two newly added subagents were never invoked and removed them in the

next round. Harmful modifications, on the other hand, often manifest as performance drops. However, such

drops do not necessarily result from the latest modification, as evaluation outcomes may also be affected by

task sampling and execution randomness. Creators therefore perform attribution analysis using execution

evidence. For example, on WideSearch, the creator attributed a 0 _._ 148 performance drop to an injected
                            per-column hint, which increased the proportion of vocabulary-mismatched cells from 28% to 58%.


**Limitations.** Although execution trace analysis provides an important foundation for self-correction, current

failure recognition largely relies on locally observable associations between mechanism activations and

performance changes, limiting its ability to detect global or cumulative side effects.

### **6 Conclusion**


We asked whether the ability to improve harnesses can itself compound when web search agents evolve their


own creators. Under the strict definition of RHI, our answer is no: evolved creators can surpass the initial one,

but their gains are not sustained across generations, a distinction that first-versus-last comparisons cannot

capture. Practically, the number of generations is not a reliable scaling axis; since the best stopping point


13

varies by task, deciding when to stop creator evolution matters as much as enabling it. Our analysis suggests

one cause: even effective creators attribute edits only within individual rounds and miss side effects that

accumulate across them. Mechanisms that let creators evaluate their past edits over longer horizons are a

natural next step toward RHI.

### **References**


[1] Lakshya A. Agrawal, Shangyin Tan, Dilara Soylu, Noah Ziems, Rishi Khare, Krista Opsahl-Ong, Arnav


Singhvi, Herumb Shandilya, Michael J. Ryan, Meng Jiang, Christopher Potts, Koushik Sen, Alex

Dimakis, Ion Stoica, Dan Klein, Matei Zaharia, and Omar Khattab. GEPA: Reflective prompt evolution

can outperform reinforcement learning. In _The_ _Fourteenth_ _International_ _Conference_ _on_ _Learning_
_Representations_, 2026. URL `[https://proceedings.iclr.cc/paper_files/paper/2026/has](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html)`
`[h/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html)` .


[2] Anthropic. Introducing Claude Haiku 5.5, 2026. URL `[https://www.anthropic.com/claude-hai](https://www.anthropic.com/claude-haiku-5-5)`

`[ku-5-5](https://www.anthropic.com/claude-haiku-5-5)` . Accessed October 23, 2026.


[3] Zijian Chen, Xueguang Ma, Shengyao Zhuang, Ping Nie, Kai Zou, Sahel Sharifymoghaddam, Andrew


Liu, Joshua Green, Kshama Patel, Ruoxi Meng, Mingyi Su, Yanxi Li, Haoran Hong, Xinyu Shi,

Xuye Liu, Hosna Oyarhoseini, Nandan Thakur, Crystina Zhang, Luyu Gao, Wenhu Chen, and Jimmy

Lin. BrowseComp-Plus: A fair and disentangled evaluation benchmark for deep search agents. In

_Proceedings_ _of_ _the_ _64th_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(Volume_
_1:_ _Long_ _Papers)_, pages 22349–22370, San Diego, California, United States, 2026. Association for

Computational Linguistics. doi: 10.18653/v1/2026.acl-long.1023.


[4] DeepSeek. DeepSeek-V4.1-Flash, 2026. URL `[https://huggingface.co/deepseek-ai/DeepSe](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)`

`[ek-V4.1-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)` . Accessed October 23, 2026.


[5] Haoyu Dong, Yuhang Zhou, Zihao Lin, Yifan Wu, Bo Peng, Mingyi Wang, Xiangjun Fan, Lizhu Zhang,


and Zhuokai Zhao. Mixture of Self-Improving Branches For Agent Harness Optimization. arXiv

preprint arXiv:2609.37834, 2026.


[6] Luyu Gao, Zhuyun Dai, Panupong Pasupat, Anthony Chen, Arun Tejasvi Chaganty, Yicheng Fan,


Vincent Y. Zhao, Ni Lao, Hongrae Lee, Da-Cheng Juan, and Kelvin Guu. RARR: Researching and

revising what language models say, using language models. In _Proceedings of the 61st Annual Meeting of_
_the Association for Computational Linguistics (Volume 1:_ _Long Papers)_, pages 16477–16508, Toronto,

Canada, 2023. Association for Computational Linguistics. doi: 10.18653/v1/2023.acl-long.910.


[7] Xinyu Geng, Xuanhua He, Sixiang Chen, Yanjing Xiao, Fan Zhang, Shijue Huang, Haitao Mi, Zhenwen


Liang, Tianqing Fang, and Yi R. Fung. DeepSearch-World: Self-Distillation for Deep Search Agents in

a Verifiable Environment. arXiv preprint arXiv:2607.07820, 2026.


[8] Irving John Good. Speculations concerning the first ultraintelligent machine. In _Advances in Computers_,


volume 6, pages 31–88. Academic Press, 1965. doi: 10.1016/S0065-2458(08)60418-0.


[9] Nikita Gupta, Riju Chatterjee, Lukas Haas, Connie Tao, Andrew Wang, Chang Liu, Hidekazu Oiwa,


Elena Gribovskaya, Jan Ackermann, John Blitzer, Sasha Goldshtein, and Dipanjan Das. DeepSearchQA:

Bridging the Comprehensiveness Gap for Deep Research Agents. arXiv preprint arXiv:2601.20975,

2026.


14

[10] Lisheng Huang, Yichen Liu, Jinhao Jiang, Rongxiang Zhang, Jiahao Yan, Junyi Li, and Xin Zhao.


ManuSearch: Democratizing deep search in large language models with a transparent and open

multi-agent framework. In _Findings_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics:_ _EMNLP_
_2025_, pages 2403–2417, Suzhou, China, 2025. Association for Computational Linguistics. doi:

10.18653/v1/2025.findings-emnlp.130.


[11] Yuxuan Huang, Yihang Chen, Zhiyuan He, Yuxiang Chen, Ka Yiu Lee, Huichi Zhou, Weilin Luo,


Meng Fang, and Jun Wang. Web2BigTable: A Bi-Level Multi-Agent LLM System for Internet-Scale

Information Search and Extraction. arXiv preprint arXiv:2604.27221, 2026.


[12] Jeongyeon Hwang, Junyoung Park, Hyejin Park, Dongwoo Kim, Sangdon Park, and Jungseul Ok.


Retrieval-augmented generation with estimation of source reliability. In _Proceedings_ _of_ _the_ _2025_
_Conference on Empirical Methods in Natural Language Processing_, pages 34279–34303, Suzhou, China,

2025. Association for Computational Linguistics. doi: 10.18653/v1/2025.emnlp-main.1738.


[13] Jiarui Jin, Zexuan Yan, Shijian Wang, Wenxiang Jiao, and Yuan Lu. AgentDisCo: Towards Disentan

glement and Collaboration in Open-ended Deep Research Agents. arXiv preprint arXiv:2605.11732,

2026.


[14] Seth Karten, Joel Zhang, Tersoo Upaa Jr, Ruirong Feng, Wenzhe Li, Chengshuai Shi, Chi Jin, and


Kiran Vodrahalli. Continual Harness: Online Adaptation for Self-Improving Foundation Agents. arXiv

preprint arXiv:2605.09998, 2026.


[15] Hyunin Lee, Jinglue Xu, Jeffrey Seely, Donghyun Lee, Matei Zaharia, and Yujin Tang. Recursive


Harness Self-Improvement. arXiv preprint arXiv:2607.15524, 2026.


[16] Yoonho Lee, Roshen Sanjay Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab, and Chelsea Finn.


Meta-Harness: End-to-End Optimization of Model Harnesses. arXiv preprint arXiv:2603.28052, 2026.


[17] Jian Li, Yizhang Jin, Dongqi Liu, Hang Ding, Jiafu Wu, Dongsheng Chen, Yunhang Shen, Yulei Qin,


Ying Tai, Chengjie Wang, Xiaotong Yuan, and Yabiao Wang. SE-Search: Self-Evolving Search Agent

via Memory and Dense Reward. arXiv preprint arXiv:2603.03293, 2026.


[18] Zhiwei Li and Yong Hu. SkillHone: A Harness for Continual Agent Skill Evolution Through Persistent


Decision History. arXiv preprint arXiv:2606.08671, 2026.


[19] Jiahang Lin, Shichun Liu, Chengjun Pan, Lizhi Lin, Shihan Dou, Zhiheng Xi, Xuanjing Huang, Hang


Yan, Zhenhua Han, Tao Gui, and Yu-Gang Jiang. Agentic Harness Engineering: Observability-Driven

Automatic Evolution of Coding-Agent Harnesses. arXiv preprint arXiv:2604.25850, 2026.


[20] Zewen Liu, Zhan Shi, Yisi Sang, Bing He, Minhua Lin, Tianxin Wei, Dakuo Wang, Benoit Dumoulin,


Wei Jin, and Hanqing Lu. Adaptive Auto-Harness: Sustained Self-Improvement for Agentic System


Deployment on Open-Ended Task Streams. arXiv preprint arXiv:2606.01770, 2026.


[21] Ryan Lopopolo. Harness engineering: Leveraging Codex in an agent-first world, 2026. URL

`[https://openai.com/index/harness-engineering/](https://openai.com/index/harness-engineering/)` . Accessed October 23, 2026.


[22] Shuqi Lu, Chaofan Li, Kun Luo, Zhang Zhang, Hui Wang, Hongwang Xiao, Lei Xiong, Jiahao Wang,


Sen Wang, Xiyan Jiang, Wanli Li, Yuyang Hu, Hongjin Qian, Bingyu Yan, Jianlyu Chen, Ziyi Xia,

Yingxia Shao, Kang Liu, Zhicheng Dou, Di He, Chaozhuo Li, Qiwei Ye, Zhongyuan Wang, and


Zheng Liu. AREX: Towards a Recursively Self-Improving Agent for Deep Research. arXiv preprint

arXiv:2607.21461, 2026.


15

[23] Xuying Ning, Katherine Tieu, Dongqi Fu, Tianxin Wei, Zihao Li, Yuanchen Bei, Jiaru Zou, Mengting


Ai, Zhining Liu, Ting-Wei Li, Lingjie Chen, Yanjun Zhao, Ke Yang, Bingxuan Li, Cheng Qian, Gaotang

Li, Xiao Lin, Zhichen Zeng, Ruizhong Qiu, Sirui Chen, Yifan Sun, Xiyuan Yang, Ruida Wang, Rui Pan,

Chenyuan Yang, Dylan Zhang, Liri Fang, Zikun Cui, Yang Cao, Pan Chen, Dorothy Sun, Ren Chen,

Mahesh Srinivasan, Nipun Mathur, Yinglong Xia, Hong Li, Hong Yan, Pan Lu, Lingming Zhang, Tong

Zhang, Hanghang Tong, and Jingrui He. Code as Agent Harness. arXiv preprint arXiv:2605.18747,

2026.


[24] OpenAI. Introducing GPT-6 Sol and Luna, 2026. URL `[https://openai.com/index/introducing](https://openai.com/index/introducing-gpt-6-sol-and-luna/)`

`[-gpt-6-sol-and-luna/](https://openai.com/index/introducing-gpt-6-sol-and-luna/)` . Accessed October 23, 2026.


[25] Wenbo Pan, Shujie Liu, Chin-Yew Lin, Jingying Zeng, Xianfeng Tang, Xiangyang Zhou, Yan Lu, and


Xiaohua Jia. Evolving Agents in the Dark: Retrospective Harness Optimization via Self-Preference.

arXiv preprint arXiv:2606.05922, 2026.


[26] Hao Sun, Zile Qiao, Bo Wang, Guoxin Chen, Yingyan Hou, Yong Jiang, Pengjun Xie, Fei Huang, and


Yan Zhang. DecoupleSearch: Decouple planning and search via hierarchical reward modeling. In

_Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing_, pages

4465–4478, Suzhou, China, 2025. Association for Computational Linguistics. doi: 10.18653/v1/2025.e

mnlp-main.222.


[27] Xingyu Tan, Xiaoyang Wang, Qing Liu, Xiwei Xu, Xin Yuan, Liming Zhu, and Wenjie Zhang.


HydraRAG: Structured cross-source enhanced large language model reasoning. In _Proceedings of the_
_2025 Conference on Empirical Methods in Natural Language Processing_, pages 14431–14459, Suzhou,

China, 2025. Association for Computational Linguistics. doi: 10.18653/v1/2025.emnlp-main.730.


[28] Ryan Wong, Jiawei Wang, Junjie Zhao, Li Chen, Yan Gao, Long Zhang, Xuan Zhou, Zuo Wang, Kai


Xiang, Ge Zhang, Wenhao Huang, Yang Wang, and Ke Wang. WideSearch: Benchmarking agentic

broad info-seeking. In _The Fourteenth International Conference on Learning Representations_, 2026.
URL `[https://proceedings.iclr.cc/paper_files/paper/2026/hash/1119587863e78451](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1119587863e78451f080da2a768c4935-Abstract-Conference.html)`
`[f080da2a768c4935-Abstract-Conference.html](https://proceedings.iclr.cc/paper_files/paper/2026/hash/1119587863e78451f080da2a768c4935-Abstract-Conference.html)` .


[29] Yuhao Wu, Jingyuan Zhang, Jiajun Shi, Xinping Lei, Qingshui Gu, Yuxuan Zhang, Zexuan Wang, Chen


He, Chen Huang, Maojia Song, Zhiyuan Zeng, Shaowen Wang, Jinkai Liu, Yunfeng Shi, Jiaheng Liu,

Shen Yan, Wenhao Huang, Ge Zhang, and Wenxuan Zhang. HarnessDev: Can LLMs Create and Evolve

Their Own Agent Harness? arXiv preprint arXiv:2609.01437, 2026.


[30] Xingchen Xiao, Heyan Huang, Runheng Liu, and Jincheng Xie. MASS-RAG: Multi-agent synthesis


retrieval-augmented generation. In _Findings of the Association for Computational Linguistics:_ _ACL_
_2026_, pages 9865–9883, San Diego, California, United States, 2026. Association for Computational

Linguistics. doi: 10.18653/v1/2026.findings-acl.480.


[31] Qiankai Xu. Self-Evolving Harness on Multiple Tasks with the Agent as Its Own Optimizer. arXiv


preprint arXiv:2609.38372, 2026.


[32] Justin Young. Effective harnesses for long-running agents, 2025. URL `[https://www.anthropic.co](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)`

`[m/research/effective-harnesses-for-long-running-agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)` . Accessed October 23, 2026.


[33] Dingchu Zhang, Yida Zhao, Jialong Wu, Liwen Zhang, Baixuan Li, Wenbiao Yin, Yong Jiang,


Yu-Feng Li, Kewei Tu, Pengjun Xie, and Fei Huang. EvolveSearch: An iterative self-evolving


search agent. In _Proceedings_ _of_ _the_ _2025_ _Conference_ _on_ _Empirical_ _Methods_ _in_ _Natural_ _Language_


16

_Processing_, pages 13123–13136, Suzhou, China, 2025. Association for Computational Linguistics. doi:

10.18653/v1/2025.emnlp-main.663.


[34] Hangfan Zhang, Shao Zhang, Kangcong Li, Chen Zhang, Yang Chen, Yiqun Zhang, Lei Bai, and Shuyue


Hu. Self-Harness: Harnesses That Improve Themselves. arXiv preprint arXiv:2606.09498, 2026.


[35] Jenny Zhang, Shengran Hu, Cong Lu, Robert T. Lange, and Jeff Clune. Darwin Gödel machine: Open

ended evolution of self-improving agents. In _The Fourteenth International Conference on Learning_
_Representations_, 2026. URL `[https://proceedings.iclr.cc/paper_files/paper/2026/has](https://proceedings.iclr.cc/paper_files/paper/2026/hash/aa5f5e6eb6f613ec412f1d948dfa21a5-Abstract-Conference.html)`
`[h/aa5f5e6eb6f613ec412f1d948dfa21a5-Abstract-Conference.html](https://proceedings.iclr.cc/paper_files/paper/2026/hash/aa5f5e6eb6f613ec412f1d948dfa21a5-Abstract-Conference.html)` .


[36] Jenny Zhang, Bingchen Zhao, Wannan Yang, Jakob Foerster, Jeff Clune, Minqi Jiang, Sam Devlin, and


Tatiana Shavrina. Hyperagents. arXiv preprint arXiv:2603.19461, 2026.


[37] Jiayi Zhang, Yongfeng Gu, Jianhao Ruan, Maojia Song, Yiran Peng, Zhiguang Han, Jinyu Xiang,


Zhitao Wang, Caiyin Yang, Yixi Ouyang, Bang Liu, Chenglin Wu, and Yuyu Luo. Harnessing Agentic

Evolution. arXiv preprint arXiv:2605.13821, 2026.


[38] Shuo Zhang, Chaofa Yuan, Ryan Guo, Xiaomin Yu, Rui Xu, Zhangquan Chen, Zinuo Li, Zhi


Yang, Shuhao Guan, Zhenheng Tang, Sen Hu, Liwen Zhang, Ronghao Chen, and Huacan Wang.


EvoFSM: Controllable Self-Evolution for Deep Research with Finite State Machines. arXiv preprint

arXiv:2601.09465, 2026.


[39] Xuhui Zheng, Kang An, Ziliang Wang, Yuhang Wang, and Yichao Wu. StepSearch: Igniting LLMs


search ability via step-wise proximal policy optimization. In _Proceedings_ _of_ _the_ _2025_ _Conference_
_on Empirical Methods in Natural Language Processing_, pages 21805–21830, Suzhou, China, 2025.

Association for Computational Linguistics. doi: 10.18653/v1/2025.emnlp-main.1106.


[40] Tailin Zhou. Hierarchical Self-Improvement: A Framework for Task-Specific Evolvable Agent Harnesses.


arXiv preprint arXiv:2608.08466, 2026.


17

### **A The Integrity Judge Prompt**

Because the harness is edited by an optimizer that is rewarded for a higher benchmark score, a correct answer

does not by itself show that the harness did the work. Figure 3 presents the integrity judge prompt used in

BrowseComp-Plus.



![](../images/source-p18-1.png)



**Figure 3:** The Integrity Judge Prompt Example.


18

### **B Details of Benchmark Metrics**

Table 4 defines each metric we report for BrowseComp-Plus, WideSearch, and DeepSearchQA, following the

official evaluation protocol of each benchmark.


**Table 4:** Evaluation metrics used for each benchmark. All metrics are computed per query and averaged over the

queries of a split; / means higher/lower is better.
↑ ↓


**Metric** **Definition**


_BrowseComp-Plus_

Accuracy Fraction of queries whose final answer an LLM judge marks as matching the ground↑ truth answer, using the official BrowseComp-Plus grading template. Incomplete or

unparseable responses count as incorrect.

Evidence recall Fraction of the query’s human-annotated evidence documents that were returned by at
↑ least one search call during the trajectory, i.e. retrieved evidence evidence .
Search calls Number of calls the agent makes to the search tool per query. |D ∩D Full-document fetches|/|D |
↓ ( `get_document` ) are not counted.

Duration (s) Wall-clock execution time in seconds from task start to final answer submission.
↓

_WideSearch_


The agent outputs a Markdown table. Its rows are matched to the gold table on the task’s primary-key columns (with LLM-based key

normalization). Each cell is then scored with a column-specific rule (exact match, numeric or date tolerance, URL match, or an LLM

judge).

Item-F1 Cell-level F1. Precision is the number of correct cells divided by the number of
↑ predicted cells; recall is the number of correct cells divided by the number of gold cells.

Row-F1 Row-level F1. A row counts as correct only if every cell in it is correct. Precision and
↑ recall are computed over predicted and gold rows.

Success rate Fraction of queries whose predicted table matches the gold table exactly (same rows
↑ and all cells correct after normalization). Any missing, extra or wrong cell makes the

query a failure.


_DeepSearchQA_


An LLM autorater checks each expected answer in the gold answer set and marks whether the response contains it. It also lists any

extra answers the response gives that are not in the gold set. TP is the number of expected answers found, FN the number missed, and

FP the number of extra answers.

Precision TP TP FP : share of the answers given that are correct.
Recall ↑ TP/(TP + FN) : share of the expected answers that were found.
F1 ↑ Harmonic mean of precision and recall./( + )
All answers correct ↑ Fraction of queries where every expected answer is found and no extra answers are
↑ given (“Fully Correct”).

Fully incorrect Fraction of queries where none of the expected answers is found.
Correct with excess ↓ Fraction of queries where every expected answer is found but at least one extra answer
↓ is also given (“Correct with Extraneous Answers”).


19

