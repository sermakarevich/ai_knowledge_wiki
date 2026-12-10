# **A Related works**

### **A Related works**

**NKmodels, ruggedlandscapesandMetropolisdynamics.** NK models were originally introduced to study adaptive
walks of evolving populations on tunably rugged fitness landscapes (Kauffman and Levin, 1987; Kauffman
and Weinberger, 1989), building on the fitness-landscape picture of Wright (1932), with the maturation of
the immune response as an early application. They were then used for RNA and protein evolution (Fontana
et al., 1993; Perelson and Macken, 1995) and adopted in organization science as a model of how firms and
teams search for good strategies (Levinthal, 1997). In that literature, well-connected networks converge faster
to worse peaks (Lazer and Friedman, 2007), partially isolated subgroups balance exploration and exploitation
(Fang et al., 2010; Bernstein et al., 2018) and cooperative search barely beats independent search at equal

computational cost (Reia et al., 2020).


The appeal of the model is that a single parameter interpolates between two well-understood limits. At
_K_ = 0 the landscape is additive with a single peak, while at _K_ = _N_ _−_ 1 the rewards of neighboring states
are uncorrelated and the model becomes equivalent to the random energy model (Derrida, 1980, 1981). In
between, the correlation length shrinks and the number of local optima grows with _K_ (Weinberger, 1990,
1991; Kauffman, 1993), and local search slows down in the way familiar from glassy systems (Bouchaud,
1992; Bouchaud et al., 1997; Baity-Jesi et al., 2018). The landscapes of LLM-driven algorithm search are
also multimodal and rugged (Liu et al., 2025a), which makes the NK model a natural controlled testbed for
autoresearch.


The Metropolis algorithm was introduced as a way to sample from a Boltzmann distribution (Metropolis
et al., 1953; Hastings, 1970). A proposed move is accepted with probability min(1 _, e_ [∆] _[R/T]_ ), so the chain visits
states with weight proportional to _e_ _[R/T]_ . Since the reward plays the role of a negative energy, lowering _T_
concentrates the chain on high-reward states, and the same sampler becomes an optimization heuristic, as in
simulated annealing (Kirkpatrick et al., 1983) and replica exchange (Swendsen and Wang, 1986; Hukushima
and Nemoto, 1996). Restart strategies (Luby et al., 1993) and parallel variants of Metropolis (Liu et al., 2000;
Brockwell, 2006) trade wall-clock time against total work, and in combinatorial optimization parallelism helps
only up to a critical level (Macready et al., 1996). We keep the Metropolis acceptance rule (Equation (4)) and
let an LLM supply the proposals, so that the temperature _T_ tunes exploration in the same way in the NK
model and in code tasks.


**Program search and code optimization.** Our code tasks belong to a class of optimization problems in which
a candidate solution is a program following a hard set of rules, and an external verifier scores its output.
Examples include packing problems (Coffman et al., 1996; Castillo et al., 2008), the search for fast matrix
multiplication algorithms (Strassen, 1969; Fawzi et al., 2022), and the optimization of low-level code such as
sorting routines and GPU kernels (Mankowitz et al., 2023; Ouyang et al., 2025). Before LLMs, such problems
were attacked with genetic programming (Koza, 1992), genetic improvement of existing software (Petke et al.,
2018) and superoptimization, which searches over instruction sequences either exhaustively or with Markov
chain Monte Carlo (Massalin, 1987). Stochastic Superoptimization (Schkufza et al., 2013), in particular, is
a Metropolis search over programs and the closest analogue of our harness (without the LLM component).
Recent benchmarks collect verifiable tasks of this kind for LLMs, from algorithm engineering and numerical
code to combinatorial optimization (Imajuku et al., 2025; Press et al., 2025; Feng et al., 2025).


**LLM autoresearch.** LLMs entered program search as mutation and crossover operators inside evolutionary
loops (Lehman et al., 2022; Meyerson et al., 2024). FunSearch pairs an LLM with an evaluator and an
island-based program database, and found new cap set constructions and better online bin-packing heuristics
(Romera-Paredes et al., 2024). Follow-up systems evolve heuristics together with natural-language thoughts

or reflections (Liu et al., 2024; Ye et al., 2024; Liu et al., 2026), as well as reward functions (Ma et al., 2023)
and training objectives (Lu et al., 2024a). AlphaEvolve scales the approach to whole code files and a broad
set of mathematical and engineering problems (Novikov et al., 2025). OpenEvolve and ShinkaEvolve provide
open implementations, and ShinkaEvolve adds novelty-based rejection sampling, adaptive parent selection
and a bandit over LLMs to improve sample efficiency (Sharma, 2025; Lange et al., 2026). Other variants add
deep research (Liu et al., 2025b), adaptive resource allocation across populations (Cemri et al., 2026), niching


44

(Hu and Zhang, 2026) or tree search (Jiang et al., 2025b; Inoue et al., 2025). All of these systems call the

model through an API and keep the search logic in a fixed outer loop, where LLM computational budget and
evolution machinery ( _harness_ ) can be explicitly controlled (Beck et al., 2026; Gideoni et al., 2026; Gupta
et al., 2026; Oved et al., 2026; Brown et al., 2024; Schaeffer et al., 2025; Snell et al., 2024; Stroebl et al., 2026).
The control allows researchers to monitor properties of the solutions found such as program diversity (Jiang
et al., 2025a; Ma et al., 2026; Zhang et al., 2026).


**Agentic autoresearch and multi-agent systems.** Beyond calling LLM APIs with a fixed outer loop, a second
line of work gives a coding agent a workspace and lets it decide what to run. Software engineering agents
(Yang et al., 2024; Wang et al., 2024; Anthropic, 2025) have been turned into research agents that write code,

run experiments and iterate on the results (Lu et al., 2024b; Yamada et al., 2025; Jiang et al., 2025b; Toledo
et al., 2025; Chen et al., 2026a; Karpathy, 2026), evaluated on machine learning engineering and research
benchmarks (Chan et al., 2025; Wijk et al., 2024; Nathani et al., 2025) such as GPU kernel optimization
(Lange et al., 2025; Liao et al., 2025; Cao et al., 2026). Such agent-driven autoresearch systems are scaled to

run at an extremely large scale, with groups of order 10 [4] concurrent agents on the Navier–Stokes Millennium
Prize problem (OpenAI, 2026e).


However, many problems still require careful research in multiagent systems. Long-running agents tend to
plateau: independent runs of the same agent stay in distinct “idea basins” (Cai et al., 2026), and single,
parallel and communicating agents all stall as they accumulate history unless the search state is periodically
discarded (Tan et al., 2026). Whether many agents beat a single carefully curated one also remains debated:
multiagent frameworks often assign roles, let agents converse or debate, or learn the communication topology
(Qian et al., 2024; Hong et al., 2024; Wu et al., 2024; Du et al., 2023; Zhang et al., 2025), but much of their

gain can be matched by sampling and voting (Li et al., 2024; Choi et al., 2025), and they fail in systematic
ways (Cemri et al., 2025). In controlled comparisons, the benefit of coordination shrinks as single agents
become more capable (Kim et al., 2026), a single agent matches or outperforms multiagent systems at equal
thinking-token budgets (Tran and Kiela, 2026), and independent sampling beats agentic reasoning at fixed
computational cost on competitive programming (Dong and Shigida, 2026). Agents that act for different users
can end up worse off than a single agent acting for everyone (Paliskara et al., 2026), and dense communication
accelerates diversity collapse (Chen et al., 2026b). On the other hand, communicating teams can match many
more independent agents on hard tasks (Park et al., 2026), and many small parallel teams beat both one
large team and independent agents at matched compute (Wang et al., 2026). These mixed results motivate
our compute- and time-matched comparison of independent agents against a single agent, together with the
first-passage analysis of Section 4.3, which predicts when a cohort should help.


While this first release does not pursue agentic autoresearch, we will go into them in depth in future series.





### **B Semantic distance for code tasks**

This section specifies how we estimate the semantic distance for code programs (Section 3). Directly comparing
the source code of two programs can conflate genuine algorithmic differences with superficial or implementationlevel changes. Two programs may implement the same algorithm while differing substantially in variable
names, control flow, data structures or code organization. On the other hand, two programs with similar code
can implement different algorithms, and a direct comparison of their code may treat them as the same. As a
result, embeddings computed directly from code may be sensitive to implementation choices that are irrelevant
to the underlying algorithm. We therefore compare programs through the natural-language descriptions
of their approach. Below, we describe how the descriptions of the programs are generated, embedded and
compared.

**B.1** **Program Descriptions, Embeddings and Similarity**

**Program descriptions.** A natural-language description should capture how a program solves the task rather
than how it is written, so that programs implementing the same idea are described alike. The description
model (the _describer_ ) receives the task context and the source code of the program (Prompt B.1.1). The task
context describes the problem and the program interface. For bin packing (Section 2.3.1), for example, it
states that items arrive one at a time and must be placed in fixed-capacity bins so that as few bins as possible

45

are used. It also states that the given program implements priority(item, bins), which returns a priority for
each bin that can hold the current item, and that the item is placed in the highest-priority bin. Prompt B.1.2
asks the describer for the overall approach the program uses to solve the task. This includes the main ideas
that determine its behavior and how they work together. We instruct the describer to not restate the task or
list code elements, and to only use comments when they agree with the code.

Language-model inference is stochastic, so repeated calls of the describer on the same program give different
descriptions. We therefore generate _n_ des independent descriptions of each program, which reduces the
dependence on any single description. We also tested a verifier that checks each description against the
code and has the describer revise descriptions that miss key details of the algorithm. Interestingly, this
verification does not improve how well the descriptions separate algorithm classes (Section B.2), so we do not
use verification and revision as they increase the computational cost.

![](../images/source-p46-1.png)

![](../images/source-p46-2.png)

**Embedding.** We embed each description with DRAMA-1B (Ma et al., 2025), a dense retriever trained to
match natural-language queries with relevant documents, which returns unit-norm embeddings. Each program
_x_ therefore has _n_ des embeddings _{em_ ( _x_ ) _}_ _[n]_ _m_ [des] =1 [,] [one] [for] [each] [of] [its] [descriptions.] [Description] [embeddings] [of]

programs for the same task can share a large common component. When this component is large relative
to the program-specific residuals, it makes programs appear highly similar even when those residuals differ
substantially. To remove it, we subtract a fixed reference mean _µ_, estimated from a reference set _X_ 1:

1
_µ_ =
_|X_ 1 _| n_ des

∑︂

_x∈X_ 1

_n_ des
∑︂

_m_ =1

_em_ ( _x_ ) _._ (37)

The reference set _X_ 1 sets the origin against which programs are compared, so its choice depends on the
analysis. For the semantic memory analysis (Section B.3.1), _X_ 1 contains the first programs of the trajectories
and _µ_ is the mean embedding of the starting programs.

**Semantic similarity.** We compare two programs _x_ and _y_ by the mean cosine similarity between their centered
description embeddings,

_n_ des
∑︂ cos

_n_ =1

1
_s_ sem( _x, y_ ) =
_n_ [2] des

_n_ des
∑︂

_m_ =1

(︁

_em_ ( _x_ ) _−_ _µ,_ _en_ ( _y_ ) _−_ _µ_ )︁

_a_ _[⊤]_ _b_
_,_ cos( _a, b_ ) =
_∥a∥_ 2 _∥b∥_ 2

_._ (38)

**Semantic distance.** We define semantic distance as 1 _−_ _s_ sem( _x, y_ ). We further normalize it because the _n_ des
descriptions of a program differ, so _s_ sem( _x, x_ ) _<_ 1 in general and 1 _−_ _s_ sem( _x, y_ ) would not vanish for identical
programs. Dividing the similarity by the self-similarities of the two programs gives the normalized distance:

_s_ sem( _x, y_ )
_d_ sem( _x, y_ ) = 1 _−_ √ _s_ sem( _x, x_ ) _s_ sem( _y, y_ )

which vanishes for identical programs described in identical ways.

_,_ (39)

**Fuzziness of the semantic distance.** Because every description of a program is a separate stochastic generation,
the semantic distance between two programs vanishes only when they happen to be the same programs
described in the exact same way. Thus two independent sets of descriptions of the same program generically

46

**Table 1** The seven algorithms of the bin packing benchmark and the high-level descriptions used to generate programs.

Algorithm Description

Best Fit Among feasible already-open bins, select the bin with the smallest remaining capacity after
placement. Open a new bin only when no already-open bin can accommodate the item.

Worst Fit Among feasible already-open bins, select the bin with the largest remaining capacity after
placement. Open a new bin only when no already-open bin can accommodate the item.

Almost Worst Fit Order feasible already-open bins by their remaining capacity after placement, from largest to
smallest, and select the second bin in this ordering. Select the only feasible bin when there is
one, and open a new bin when there is none.

Fixed-Target Fit A threshold strictly between zero and one specifies the desired fraction of bin capacity
remaining after placement. Among feasible already-open bins, select the bin whose
remaining-capacity fraction after placement is closest to the given threshold. Open a new bin
only when no already-open bin can accommodate the item.

First Fit Examine already-open bins in their creation order and place the arriving item in the first bin
with sufficient remaining capacity. Open a new bin only when no already-open bin can
accommodate the item.

Thresholded Bin A threshold strictly between zero and one specifies the largest fraction of bin capacity that
Completion may remain after placement. Among feasible already-open bins satisfying this threshold,

select the bin with the smallest remaining capacity after placement. Open a new bin when no
already-open bin satisfies the threshold, even if another already-open bin could accommodate
the item.

Sum of Squares For each possible placement among the bins supplied to the program, compute the resulting
numbers of partially filled bins at each fill level and select the placement that minimizes the
sum of the squared counts. This rule evaluates how a placement changes the distribution of
the currently observable bin states rather than only the remaining capacity of the selected bin
after placement.

lie at a nonzero distance, which sets the resolution of _d_ sem. We quantify this “fuzziness” of the semantic
distance by the mean distance of a program from itself,

]︁

_,_ (40)

_d_ fuzz = E _x_

[︁

_d_ sem( _x, x_ _[′]_ )

where _x_ _[′]_ denotes the same program represented by an independent set of _n_ des descriptions.

We measured this distance on the 14 _,_ 230 bin-packing programs written by Muse Spark 1.3 at low effort,

comparing embeddings generated by 5 descriptions with those generated by 5 additional independently-queried
descriptions. Comparing the mean embedding of descriptions 1–5 with that of descriptions 6–10 of the same
program gives _d_ fuzz = 0 _._ 28–0 _._ 35, depending on the setting (5–95% of programs: 0 _._ 15–0 _._ 49), about a third
of the semantic distance between unrelated programs ( _≈_ 1). As a function of the number of descriptions,
_d_ fuzz( _n_ ) = 1 _−_ _nc/_ (1 + ( _n −_ 1) _c_ ), with _c_ the mean cosine between the centered descriptions of the same
program, [13] to within 0 _._ 005 for every _n_ = 1 _, . . .,_ 5. With this relation, _d_ fuzz at _n_ des = 5 is 0 _._ 27–0 _._ 31 for the
medium-effort bin-packing programs, 0 _._ 37–0 _._ 59 for square matrix multiplication and 0 _._ 22–0 _._ 34 for function
minimization, and it decreases only slowly with the number of descriptions ( _≈_ 0 _._ 2 at _n_ des = 10 for bin packing).
This limit does not affect the bin packing benchmark, whose seven classes are far apart, but it matters when
comparing variants of one idea, as in the reward correlations of Section D.

**B.2** **Bin packing benchmark**

To evaluate our method and to understand the role of its design choices, we construct the bin packing
benchmark, which consists of programs with known algorithm classes. We use it to compare the performance
and computational cost of different describer models, description prompts and the number of descriptions per
program.

13If the centered description embeddings of a program have equal norms and every pair of different descriptions has mean cosine
_c_, the mean _m_ of _n_ of them has _|m|_ [2] = (1 + ( _n −_ 1) _c_ ) _/n_ in units of the squared norm: the _n_ diagonal terms contribute 1 and the
_n_ ( _n −_ 1) others _c_ . The means _mA_ and _mB_ of two disjoint sets of _n_ descriptions have _mA · mB_ = _c_, since all _n_ [2] cross pairs are
different descriptions. Their cosine is therefore _nc/_ (1 + ( _n −_ 1) _c_ ), the Spearman–Brown formula for the reliability of an average
of _n_ measurements, and 1 _−_ cos( _mA, mB_ ) is _d_ sem of Equation (39). It gives _d_ fuzz = 1 _−_ _c_ for _n_ = 1 and _d_ fuzz _≈_ (1 _−_ _c_ ) _/_ ( _nc_ ) for
large _n_ .

47

Muse Spark 1.3, low
Claude Opus 5.5, low
GPT-5.5, low

Claude Opus 5.5, high
GPT-5.5, high

**(b)**

0.6

0.5

0.4

0.3

**(a)**

0.6

0.5

0.4

0.3

**(c)**

100

99

98

97

96

![](../images/source-p48-1.png)

1 2 3 4 5 6 7 8 9 10
Descriptions per program _n_ des

1 2 3 4 5 6 7 8 9 10
Descriptions per program _n_ des

**(d)**

100

99

98

97

96

![](../images/source-p48-2.png)

0.1 1 10
Total tokens (millions)

0.1 1 10
Total tokens (millions)

![](../images/source-p48-3.png)

![](../images/source-p48-4.png)

**Figure 18** Separation of the seven algorithm classes of the bin packing benchmark by the descriptions of different
describer models. (a, b) Mean cosine separation and pairwise accuracy (c, d) against the number of descriptions per
program _n_ des (a, c) and against the total tokens used to generate the descriptions (b, d), with one point for each _n_ des
from 1 to 10. Colors denote the describer model and markers its reasoning effort. Muse Spark 1.3 at medium effort is
the default describer model used in this work.

**Benchmark Generation.** We constructed a benchmark of programs that implement seven different heuristic
algorithms for the online bin packing problem: first fit, best fit, worst fit, almost worst fit, fixed-target fit,
thresholded bin completion and sum of squares (Table 1). For each algorithm, we gave GPT-5.5 the task
context and a high-level description of the algorithm and asked it to write an executable program. To obtain
diverse implementations, we also gave it the programs we had already accepted for that algorithm and required
the new program to differ substantively from them in its mathematical realization, control flow, data flow,
helper decomposition or data representation. We then used Claude Opus 5.5 as a verifier to check whether the
program implements the algorithm correctly, and accepted the programs that passed. We kept ten accepted
programs per algorithm, resulting in 70 total programs.
