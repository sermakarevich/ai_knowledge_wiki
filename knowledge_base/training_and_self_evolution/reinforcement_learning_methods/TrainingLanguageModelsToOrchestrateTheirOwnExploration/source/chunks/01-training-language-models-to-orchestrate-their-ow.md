# **Training Language Models to Orchestrate Their** **Own Exploration**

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
