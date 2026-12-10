# **6. The Dynamics of Orchestrating Exploration**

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
