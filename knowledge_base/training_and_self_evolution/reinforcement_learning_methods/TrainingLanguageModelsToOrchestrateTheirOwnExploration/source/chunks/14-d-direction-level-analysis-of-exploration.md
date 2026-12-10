# **D. Direction-Level Analysis of Exploration**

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
