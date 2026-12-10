# **3 Method**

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
