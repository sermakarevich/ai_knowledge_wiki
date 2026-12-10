# On the science of autonomous research and discovery I
> PDF original (not vendored, >2 MB): https://arxiv.org/pdf/2612.15488
Source: https://arxiv.org/pdf/2612.15488
Kind: pdf
Fetched: 2026-12-10T16:38:41.605569+00:00
Tool: pdfparse

![](../images/source-p1-1.png)



1

### **Contents**

**1** **Introduction** **4**
1.1 Our autoresearch framework . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
1.2 Main findings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
1.3 Takeaways for practitioners . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9


**2** **Autonomous** **research** **—** **formalism** **and** **setup** **9**
2.1 General formulation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
2.2 NK theory of autoresearch . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
2.2.1 Some facts about NK theory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
2.3 Autoresearch tasks: algorithmic search and code optimization . . . . . . . . . . . . . . . . . . 13
2.3.1 An exemplary task: bin packing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13


**3** **Single** **agent** **autoresearch** **14**
3.1 Single-agent NK theory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14
3.1.1 Memoryless dynamics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14
3.1.2 Solvable cases of the NK theory and general two-phase dynamics . . . . . . . . . . . . 15
3.2 Single-agent code optimization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18
3.2.1 Defining distances between programs. . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
3.2.2 Measuring the roughness of the reward landscape . . . . . . . . . . . . . . . . . . . . . 24


**4** **Multiagent** **autoresearch** **26**
4.1 Multiagent NK theory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27
4.2 Multiagent code optimization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30
4.3 Scaling laws for multiagent compute and latency . . . . . . . . . . . . . . . . . . . . . . . . . 33


**5** **Conclusion** **35**


**A** **Related** **works** **44**


**B** **Semantic** **distance** **for** **code** **tasks** **45**
B.1 Program Descriptions, Embeddings and Similarity . . . . . . . . . . . . . . . . . . . . . . . . 45
B.2 Bin packing benchmark . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 47
B.3 Semantic distance and memory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 51
B.3.1 Semantic memory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 51
B.4 Exploring the semantic space of autoresearch programs . . . . . . . . . . . . . . . . . . . . . . 52
B.4.1 Effect of the diversity prompt and temperature . . . . . . . . . . . . . . . . . . . . . . 55


**C** **Details** **of** **each** **autoresearch** **task** **55**
C.1 Bin packing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 55
C.1.1 Overfitting to a fixed stream . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 56
C.1.2 Prompts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 57
C.2 Circle-packing with variable dimension . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 63
C.2.1 Prompts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 68
C.3 Network pruning on DINOv3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 69
C.3.1 Prompts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 76
C.4 Matrix multiplication . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 77
C.4.1 Prompts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 80
C.5 Protein design . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 81
C.5.1 Results: memoryless IID harness . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 82
C.5.2 Results: Metropolis harness . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 82
C.5.3 Prompts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 87
C.6 Function minimization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 89
C.6.1 Results: memoryless IID harness . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 90


2

C.6.2 Results: Metropolis harness . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 91
C.6.3 Prompts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 91
C.7 Loop lines (AtCoder Heuristic Contest 010) . . . . . . . . . . . . . . . . . . . . . . . . . . . . 94
C.7.1 Results: memoryless IID harness . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 95
C.7.2 Results: Metropolis harness . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 96
C.7.3 Prompts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 100
C.8 Fast solutions to hard Codeforces problems . . . . . . . . . . . . . . . . . . . . . . . . . . . . 102
C.8.1 Results: memoryless IID harness . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 103
C.8.2 Results: Metropolis harness . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 103
C.8.3 Prompts . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 111


**D** **Measuring** **the** **roughness** **of** **the** **reward** **landscape** **112**
D.1 Length scales in the NK model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 112
D.2 Estimators . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 112
D.3 Bin packing . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 113
D.4 Other tasks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 116


**E** **Pitfalls** **and** **challenges:** **case** **study** **with** **circle-packing** **118**
E.1 Circle-packing with Muse Spark 1.3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 118


**F** **Multiagent** **Communications:** **initial** **examples** **119**
F.1 NK model communications . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 120


**G** **First-passage** **laws** **and** **Weibull** **scaling** **123**
G.1 The Weibull model and its explicit power laws . . . . . . . . . . . . . . . . . . . . . . . . . . . 123
G.2 What can determine the shape . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 123


3

### **1 Introduction**

Autonomous research and discovery lie on the intersection of post-training, inference-time compute scaling,
continual learning, long-horizon memory and many other ideas. In the last few months, we have witnessed
a flurry of AI-driven discoveries in math (OpenAI, 2026e,d,f,a,c,b; Anthropic, 2026b), theoretical physics
(Cohen-Addad et al., 2026; von Hippel, 2026; OpenAI, 2026a) and code optimization (Romera-Paredes et al.,

2024; Novikov et al., 2025; Anthropic, 2026a; Toledo et al., 2025), following earlier case studies of frontier
models contributing to ongoing research (Bubeck et al., 2025). These results indicate that we are on the brink
of automating scientific research and discovery at scale.


To build an autonomous research system, one has to decide on many aspects such as (i) foundation model(s)
with effort levels, (ii) harness and context management rules (fixed scaffolding loop or agent-driven), (iii)
computational and time budgets and (iv) properly guard-railed research progress measure to prevent cheating
and reward hacking. This setting raises a host of concrete questions: Are there any fundamental principles
that can help guide this selection? What quantitative properties (e.g. performance, compute efficiency) are
predictable functions of compute or time? What are the ingredients that make an autoresearch system more
likely to succeed? Should we use many independent agents working in parallel, a communicating group of
agents, a single agent working for a long time, or all of the above combined? Today these questions remain
largely unanswered.


A systematic framework to think about these questions is crucial as autoresearch runs with large computational
budgets have _already_ arrived (OpenAI, 2026e). Such frameworks are non-trivial to design and evaluate because
baselines and quantities we measure can change what we conclude about performance and efficiency. In
this work, we aim for the tools introduced in this series to provide **a standardized framework** for comparing
multiagent research systems, so that claims about learning, exploration and communication can be tested under
unified experimental protocols. In the first installment of this series, we consider the simplest autoresearch
system setup possible: a loop of LLM API calls with fixed rules on the prompt generation. We combine
theoretical analysis and controlled experiments with empirical rigor to develop a quantitative science of scaling
autonomous research and discovery.


**1.1** **Our autoresearch framework**


From the perspective of this work, the main challenges of autonomous research are the following:


  - Learning from trial-and-error (continual learning). The ability to do so is crucial for solving complex
problems that cannot be solved single-shot.


  - Exploration of new directions and ideas once those currently being explored stop producing improvements.


  - Communication of promising ideas/breakthroughs between agents.


One of the aims of this work is to introduce a set of experimentally accessible quantities that isolate and
quantify how a given autoresearch setup navigates these challenges. These quantities are defined for any
model on any problem landscape, and allow us to compare theory and experiment directly. Let us first go
through key definitions, concepts, and terminologies.


**IID sampling harness.** Our baseline throughout is the simplest way to use an LLM: send the same prompt to a
memoryless API asking for a one-shot solution repeatedly. Each call is then an independent draw from one
fixed distribution over programs, and we call this _IID_ _sampling_ (from that prompt). It is the analogue of
best-of- _n_, or pass@ _t_, in benchmark evaluation. Different prompts give different IID samplers, and we use
two of them, a plain “Direct” prompt and a “Diversity” prompt that promotes solution diversity by actively
steering the model away from its dominant strategy (see Appendix C for prompt details).


**Continual learning.** We define continual learning as improvement within a task from accumulated in-context
feedback. An agent that hill-climbs a task for _t_ steps will, in expectation, always beat a single attempt by
the same agent, but for two confounded reasons. First, _t_ steps cost _C_ = _tc_ compute (assuming that each
solution-generating step costs _c_ units of compute on average), so through inference-time, best-of- _t_ scaling, the
hill-climbing agent wins, _even_ _in_ _the_ _absence_ _of_ _continual_ _learning_ . Second, the agent can improve its attempts


4

![](../images/source-p5-1.png)

**Figure 1** _Schematic_ _of_ _the_ _three_ _effects_ _studied_ _in_ _this_ _paper._ An agent climbs a reward landscape: altitude is reward,
and dotted lines mark the best reward reached. (a, b) Continual learning versus IID sampling. Continual learning
means that the agent conditions the next step on the previous one, while IID sampling starts every attempt anew.
Continual learning is _not_ guaranteed to be better than IID at every computational budget. (a) On a smooth landscape
continual learning is very likely to win; (b) on a rugged landscape it can stall on a low peak while IID sampling can win
by exploration. Bottom: best reward _R_ [ˆ] versus step _t_ on each landscape. (c) Diversity under IID sampling. The model
often recalls memorized solutions and lands on pretty good rewards, but fails to explore; with prompt steering, those
solutions can be excluded, distribution of rewards widens and there is a good chance to find a high-scoring solution.
Bottom: reward densities with their means (dashed). (d) A single agent versus an ensemble of six independent agents.
The single agent can explore the landscape sequentially and eventually finds the highest reward; the ensemble climbs
in parallel, with some agents following the same idea (and, thus, doing redundant work). Despite this redundancy,
the highest hill is found much faster. Bottom: cohort-best reward versus computational cost _C_ = _nt_ and versus
wall-clock time _t_, and the wall-clock time _tn_ needed to reach each peak’s reward versus the computational cost _Cn_
spent (iso-reward lines).


5

using feedback stored in its context [1] . To isolate the second effect, we compare against the same LLM making
IID calls at equal compute, by defining the _performance_ _gap_ _δ_ ( _C_ ) and the _compute_ _efficiency_ _l_ ( _C_ ):



_δ_ ( _C_ ) = _R_ [ˆ] ( _C_ ) _−_ _R_ [ˆ] IID( _C_ ) _,_ _l_ ( _C_ ) = _[C]_ [IID][( ] _[R]_ [ˆ][)]

_C_ ( _R_ [ˆ] )



_,_ (1)



where _R_ [ˆ] ( _C_ ) ( _R_ [ˆ] IID( _C_ )) is the average best reward reached at compute _C_ under hill-climbing (under the
IID sampling harness), and _C_ ( _R_ [ˆ] ) is the compute needed to reach the reward _R_ [ˆ] (and likewise for _C_ IID( _R_ [ˆ] )).
Continual learning contributes positively when _δ_ ( _C_ ) _>_ 0 or _l_ ( _C_ ) _>_ 1.


**The Metropolis harness.** In order to quantitatively study continual learning in autoresearch coding tasks, we
introduce a particularly simple harness, called the _Metropolis_ _harness_, inspired by the Metropolis–Hastings
sampling algorithm (Metropolis et al., 1953). Its context holds the current program _xt_ and its reward _R_ ( _xt_ ).
At every step _t →_ _t_ + 1, an agent proposes a new program _x_ _[′]_ building on top of the previous _xt_, which the

(︂

harness accepts as the new current program _xt_ +1 = _x_ _[′]_ with probability _p_ acc = min 1 _,_ _e_ [[] _[R]_ [(] _[x][′]_ [)] _[−][R]_ [(] _[x][t]_ [)]] _[/T]_ [ )︂], and



(︂

harness accepts as the new current program _xt_ +1 = _x_ _[′]_ with probability _p_ acc = min 1 _,_ _e_ [[] _[R]_ [(] _[x][′]_ [)] _[−][R]_ [(] _[x][t]_ [)]] _[/T]_ [ )︂], and

otherwise keeps _xt_ +1 = _xt_ . This update rule was introduced in physics to sample the equilibrium states of
a physical system at temperature _T_, and in our context, _T_ is a hyperparameter that tunes the degree to
which the agent strives to greedily increase reward (at _T_ = 0, the agent only builds on its best program so far,
while at large _T_ the agent accepts almost any new proposal). At intermediate temperatures the agent accepts
setbacks of size up to about _T_, which lets it cross reward barriers of that size while still drifting uphill.


**Speed versus compute for agent teams.** Since a team of agents spends compute faster than a single agent at
fixed wall-clock time, it must always be carefully compared with a single agent both at fixed compute and at
fixed time. For a target reward _R_ we measure the expected latency _tn_ ( _R_ ) and computational cost _Cn_ ( _R_ ) for
a team of _n_ agents to first reach it, and we find it particularly illuminating to plot the latency against the
compute at fixed reward, which directly characterizes the time–compute tradeoff (Section 4.1). To clearly see
the power (or computational cost) of multiagent systems, it is always essential to let cohorts of independent
agents serve as the baseline for any communicating system.


**Distances between ideas.** Many of the questions we ask require developing a notion of distance between
ideas. Examples include how far an agent moves in any given step, whether two agents explore the same
ideas, or how quickly reward changes from one approach to the next. There is, however, no canonical metric
which measures distance within generic autoresearch tasks. We therefore develop two complementary distance
metrics. The _semantic_ _distance_ compares embeddings of several natural-language descriptions of how each
solution works (Equations (19) and (20)); it applies to any task and is not determined by the reward, but
suffers from imprecision introduced by the natural-language descriptions _and_ the embedding model. The
_behavioral_ _distance_ is the fraction of fixed probe inputs on which two programs act differently (Equation (23));

it is sharp, but it has to be designed for each task and is partly informed by the reward. These complementary
distance metrics underlie the measurements of diversity, memory and roughness below.


**Exploration, diversity, and memory.** Agents show strong preferences for which strategies to try and subsequently
anchor on them (Figure 7), so how an autoresearch system explores the landscape of programs cannot be
read off from its reward trajectory alone. Using the distance metrics discussed above, we study how an agent
explores by measuring the distance between its successive programs and its drift away from earlier programs
(Figures 8 and 9). Successively generated programs drift in program space over time, and we quantify this by

measuring the correlations between the programs generated at time _t_ + _τ_ and those generated at time _t_ . In a
system with a smooth reward landscape, where agents are able to rapidly explore all of the relevant ideas
needed to solve a given problem (see Figure 1 (a)), these correlations rapidly decay. In this case, continual
learning is generally effective. By contrast, in a system with a rugged reward landscape, where different agents
get stuck on different ideas, these correlations extend to long times, and the diversity afforded by a multiagent
team is essential (see Figure 1 (b)). By measuring the characteristic decay time of these correlations we are
able to thus quantify which systems benefit most from continual learning.


**Roughness of the reward landscape.** Whether a task rewards exploitation or exploration depends on how
_rough_ its reward landscape is, and our distance metrics between programs provide another way of quantifying

this. We measure the reward correlation between pairs of programs, which decays with their distance over a


1Thus continual learning is roughly equivalent to in-context reinforcement learning.


6



(︂

_correlation_ _length_ _ℓ_ (Section 3.2.2). Comparing _ℓ_ with the step size _s_ that a single agent takes tells us how

much reward information a single proposal destroys, and comparing it with the random-pair distance _⟨d⟩_
tells us how many effectively independent regions the sampled part of program space contains. A landscape
that stays smooth over many steps rewards sequential refinement, while one that decorrelates within a step,
or contains many independent regions, rewards exploration and parallel search. Roughness from reward
correlations thus provides an alternate experimental lens on the preference for sequential or parallelized
approaches for any given task and model.


**1.2** **Main findings**


In this section we summarize our main findings, and point to the locations in the paper where each is discussed
in detail.


**A minimal theoretical model.** Our starting point is that most interesting autoresearch problems can be viewed
as optimization problems on reward landscapes of varying roughness. The design of agents that hill-climb
them well thus naturally draws on work in the statistical mechanics of disordered systems. Following the
work of Kauffman (Kauffman and Levin, 1987), we model autoresearch problems as reward landscapes in the
“NK model” (Section 2.2), whose landscape ruggedness is set by a single integer _K_ : small _K_ gives a smooth

landscape on which improvements build on each other (a “sequential” task), large _K_ a rugged one whose
optima must be found by parallel search (a “parallelizable” task). We theoretically study how these landscapes
are climbed by _n_ Metropolis agents at temperature _T_ ; in this setting every quantity of Section 1.1 can be
computed analytically or simulated cheaply. After an initial phase of rapid growth, the best reward rises only

_√_

slowly, with time _t_ and compute _C_ = _nt_, in particular as _R_ [ˆ] ( _C_ ) _∝_ ln _C_ . The larger _K_ is, the more quick the

onset of this slow-improvement regime.


**A single agent at its optimal temperature always beats multiagent teams.** One of our most surprising theoretical
findings concerns teams of agents. In the NK model, a single agent at its optimal temperature [2] is at least as
compute efficient as a cohort of non-communicating agents, each at its own optimal temperature, and for all
values of _K_ (Section 4.1). In our theoretical model, parallel search thus buys speed but never saves compute,
regardless of the roughness of the landscape: all of the compute benefits of the diversity of a cohort can be
captured by tuning the temperature of a single agent. We further find that communication can accelerate the
multiagent teams, but does not beat the single agent in compute efficiency (Section F.1). As discussed below,
this conclusion largely transfers to our autoresearch experiments.


**A set of representative autoresearch tasks.** To test these ideas we identify a small set of autoresearch problems
suited to our purposes: each has an automatic verifier that is hidden from the agent and a reward that
LLMs can improve over many steps without quickly saturating, and together they range from tasks on which
iterative refinement helps significantly to tasks on which it barely does (Sections 2.3.1 and C). They are:


1. _bin_ _packing_, writing an online heuristic that packs a stream of items into as few bins as possible
(Romera-Paredes et al., 2024);


2. _circle_ _packing_, placing _n_ non-overlapping circles in the unit square so as to maximize the sum of their
radii, scored over a range of _n_ (Novikov et al., 2025);


3. _matrix_ _multiplication_, writing a fast and accurate GPU kernel for a large single-precision matrix product;


4. _function_ _minimization_, writing a black-box optimizer that locates the minimum of a hidden function
from a small number of queries;


5. _loop_ _lines_, a combinatorial problem from AtCoder Heuristic Contest 010: writing a time-limited C++
program that rotates the track tiles of a 30 _×_ 30 grid so that the product of the lengths of its two longest
closed loops is as large as possible (Section C.7);


6. _competitive_ _programming_, writing an exact C++ solution to a hard Codeforces problem that runs as
fast as possible on a fixed set of hidden tests (Section C.8);


2At large compute this temperature lies close to the so-called “glass temperature”, below which agents get stuck for long times
near local optima.


7

7. _network_ _pruning_, defining a weight-importance function that prunes half of the weights of a frozen
DINOv3 (Siméoni et al., 2025) vision backbone with the smallest loss in downstream performance. This
is the task on which iterative refinement helps most; the Metropolis harness reaches rewards that take
_∼_ 160 times as many IID calls (Figure 6); and


8. _protein_ _design_, writing a program whose output sequence is likely under a frozen protein language model.
This is the task on which iterative refinement helps least; the Metropolis harness does not improve over
IID sampling in most settings (Section C.5).


**The benefits of continual learning are non-monotonic in compute.** In the NK model, IID sampling beats a greedy
Metropolis agent at the smallest compute, because a few independent draws reach higher rewards than a
few small improvements. Beyond this crossover the Metropolis agent pulls ahead, and its compute efficiency
_l_ ( _C_ ) grows as a power of compute. The gap _δ_ ( _C_ ) peaks at intermediate compute and then shrinks as both
samplers enter the slow-growth regime, and the advantage is smaller on rugged landscapes (Section 3.1). Our
numerical experiments on real autoresearch problems show the same shape (Section 3.2): across a wide array
of settings, IID calls lead early on, after which _l_ ( _C_ ) grows with _C_ . Whether continual learning pays off is
therefore a question about a range of compute, and comparisons of harnesses at a single computational budget
can point in either direction.


**More agents buy speed, not reward, at fixed compute.** In the NK model, a cohort of optimally tuned agents
reaches a given reward sooner in wall-clock time than a single agent, but never with less compute (Figure 1(d)).
How much speed it buys depends on the task: on smooth landscapes extra agents give strongly diminishing
returns, while on rugged ones they give nearly perfect speedup. Cohorts beat a single agent at equal compute
only when that agent is poorly tuned: an agent that is too greedy gets stuck near a local optimum, and a
cohort started from different states supplies the missing exploration, over an intermediate range of compute
(Section 4.1). Experiments on real autoresearch tasks reproduce this picture (Section 4): at a fixed total

number of steps, larger cohorts lag during the initial rise and then nearly collapse onto the single-agent curve,
while at fixed wall-clock time they consistently raise the reward frontier.


**Memory in autoresearch.** The tools we use for measuring distances between programs show directly when
agents get stuck. We measure how much an agent remembers its earlier programs by comparing its distance
from its own past with the distance between different agents (Section 4.1). In the NK model, agents at low
temperature keep this memory essentially indefinitely, and the longer they have been running, the more
slowly they forget; agents at high temperature forget within a few steps, and the optimal temperature lies
near the boundary between the two. Metropolis agents in code optimization behave in the same way: at low
temperature they remember their earlier programs for hundreds of steps, while at high temperature they
forget them rapidly (Section 4). An agent that never forgets where it started is exactly the kind of agent that
a cohort of independent agents (with a diverse enough distribution of initially sampled programs) can most
strongly compete with.


**Roughness of the reward landscape.** Correlating rewards with the distance between programs places real task
landscapes on the NK axis (Section 3.2.2). We choose the bin packing task as a canonical example. With the
behavioral distance, about two correlation lengths separate unrelated programs, which corresponds to a small
_K_ in the theoretical model: a moderately smooth landscape with a large plateau of _Best-fit_ -like programs
favored by the model’s prior. LLM proposals, however, are about one correlation length long, so a single
proposal scrambles more than half of the reward information, and the landscape looks much rougher to the
agent than its correlation length alone suggests. Temperature then controls how often such a step is accepted
rather than how large it is. The semantic distance resolves the landscape only coarsely: two independent sets
of descriptions of the same program are already a third of the random-pair distance apart.


**Where the theory falls short.** We have analyzed dynamics in the NK model using a uniform sampler that makes
small moves, and real LLMs satisfy neither assumption. LLMs strongly prefer a few solutions, and this makes
prompt steering a form of exploration that our present model of dynamics cannot capture: prohibiting the
dominant strategy in the prompt moves the sampler to other ideas the model already knows (Figure 1(c)),
and in matrix multiplication and circle packing this alone is as compute efficient as the Metropolis harness.
In addition, our measurements of the reward landscape indicate that for many problems it has large plateaus,
which the NK reward landscape does not possess.


8

**1.3** **Takeaways for practitioners**


Our experience building and analyzing autoresearch systems, together with the specific findings summarized in
the previous section, suggests the following practical takeaways for those working on experimental autoresearch
problems or building harnesses for autoresearch agents. We also include a more thorough literature review in
Appendix A.


  - **Start with IID calls and inspect the proposals.** A few dozen proposals with a plain prompt, grouped by
behavior, usually reveal one dominant strategy, and the same samples give the baseline _R_ [ˆ] IID( _C_ ) against
which any harness should be measured.


  - **Try prompt steering before building a harness.** Ask the model to explore beyond its dominant strategy, and
name that strategy explicitly: generic instructions such as “be creative” or “try many approaches” do not
significantly alter the agent’s behavior. Constraints breed creativity, and in several of our experiments
this prompt alone was as compute efficient as the Metropolis harness.


  - **Measure** **continual** **learning** **against** **the** **stronger** **IID** **baseline,** **across** **compute.** A single agent working
continuously should beat best-of- _n_ IID sampling at the same computational cost, and it should beat the
prompt-steered IID sampler as well as the plain one. Both our theoretical model and our experiments
suggest that this condition can be difficult to satisfy; when it fails, the agent anchors too much on its
initial idea or its exploration has collapsed. Since the advantage of continual learning is non-monotonic
in compute, report _l_ ( _C_ ) as a curve rather than at a single computational budget.


  - **Use continual learning when better ideas are refinements of good ones.** In function minimization and
fixed-stream bin packing the Metropolis harness was far more compute efficient than both IID samplers.
Its advantage appears only after the first 4–16 requests and can keep growing up to the largest budgets
we ran, so the computational budget should be large enough, and the temperature should be tuned,
since at low temperatures agents get stuck near their first good idea.


  - **Track diversity over time.** Measure (appropriately defined) idea and behavioral diversity during hillclimbing to make sure it is not collapsing. MARS is a system that consumes compute and idea entropy;
if it runs out of either, progress stops. Unrestricted communication tends to collapse diversity (Lazer
and Friedman, 2007; Bernstein et al., 2018; Chen et al., 2026b).


  - **Use teams of agents to reduce wall-clock time, but don’t expect them to reduce compute.** Multiagency is a
very general parallelization method that, in most circumstances, trades computational cost for speed. To
quantify this tradeoff, plot the time and computational cost at equal rewards and for different numbers
of agents _n_, and optimize these curves. If a team beats a single agent at fixed compute, the single agent
is probably stuck near a local optimum, and raising its temperature or restarting it may recover the
difference.


  - **Compare against independent agents.** If a multiagent system does not have well-defined individual agents,
make sure it beats a simple system of _n_ well-defined, non-communicating agents at fixed computational
cost.

### **2 Autonomous research — formalism and setup**


In this section, we will focus on formulating code optimization tasks and formulate the minimal theoretical
model that abstracts the key elements allowing us to analyze it in great detail and make predictions. In the
next section we will solve and simulate the model, and compare our findings to autoresearch on a few selected
tasks.


**2.1** **General formulation**


We consider a class of tasks where an agent _A_ (model + harness) is asked to generate a valid program _x_ with

the goal of maximizing a reward _R_ ( _x_ ) that is evaluated by an algorithmic verifier [3] . The space of programs _X_
is very complex and we do not attempt to describe it in general terms. After submitting the program _x_, the


3We can think in terms of valid programs _x_ or in terms of diffs _x −_ _x′_ .


9

agent receives the feedback from the verifier such as value of the reward (or the error trace) and attempts to
solve the task again by generating a new piece of code _x_ _[′]_ . This is a very general formulation that covers many
interesting tasks analyzed by prior literature such as FunSearch and AlphaEvolve (Romera-Paredes et al.,
2024; Novikov et al., 2025) tasks. As more attempts are made, agent’s context Γ( _t_ ) evolves. This evolution is
driven by the harness that manages the context.


There are three main ingredients in autoresearch. First, the valid program space _X_ . Second, the abstract
landscape over the space of valid programs _R_ ( _X_ ). This landscape is highly non-convex and extremely
high-dimensional, and one of the goals of our work is to quantitatively understand how agents controlled
by different harnesses explore it. We can view any program _x_ as a finite series of tokens _x_ = _x_ 0 _, x_ 1 _, . . ., xN_ .
Obviously, the series of tokens needs to be valid: it doesn’t cause errors and actually solves the task. Thus,
_R_ ( _x_ ) is a landscape over sequences. The third ingredient and perhaps most important one is the agent (the
LLM model plus a harness), which we view as a sampling algorithm over _x_ . Namely, to get a new program at
step _t_ we sample the agent

_x_ ( _t_ ) _∼_ _πA_ ( _· |_ Γ( _t −_ 1) ) _._ (2)


Once feedback _R_ ( _x_ ) is received the harness updates the context


Γ( _t_ ) = _H_ (Γ( _t −_ 1)) _._ (3)


Thus at step _t_ + 1 we sample a new distribution _πA_ ( _· |_ Γ( _t_ ) ).


If Γ is time-independent (for instance IID sampling, Section 1.1) we sample the same distribution over
_πA_ ( _· |_ Γ ) at every step. This will induce a static (but strongly Γ-dependent) reward distribution with mean,
variance and extremal values that are easy to measure and characterize. Continual learning is the statement
about time-dependence of Γ( _t_ ) [4] . Provided the harness is chosen appropriately, as Γ( _t_ ) evolves with time the
distribution _πA_ ( _· |_ Γ( _t_ ) ) yields better rewards. Time-dependence of Γ( _t_ ) is also the main source of glassy
dynamics. Beyond just the time step _t_, it is often more natural to use compute _C_ as the primary measure of
computational cost: if the sample at step _t_ costs compute _c_ ( _t_ ), then _C_ = [∑︁] _t_ _[t][′]_ =0 _[c]_ [(] _[t][′]_ [)][.] [The] [main] [optimization]

objective is all-time best reward _R_ [ˆ] ( _C_ ) = max _C′≤CR_ ( _C_ _[′]_ ), where _R_ ( _C_ ) is the reward at compute _C_ . Everything
we discuss in this work is a particular case of this formalization.


**Metropolis harness.** To reason about autoresearch dynamics (and to compare with the NK model) we introduce
the simplest harness that allows for continual learning. This harness is a direct generalization of the Metropolis
algorithm to the code optimization task as described in the previous section. For clarity, we repeat the
definition and specialize it to code optimization. Consider autoresearch dynamics at time step _t_ . At that
step the context contains a current _reference_ program _xt_ with reward _Rt_ = _R_ ( _xt_ ). This is the analogue of
the current bit string in traditional Monte Carlo. Then the LLM generates a new program _xt_ +1 with reward
_R_ ( _xt_ +1). The new program _xt_ +1 replaces _xt_ with the probability given by Metropolis rule



(︃



{︃ _R_ ( _xt_ +1) _−_ _R_ ( _xt_ )
1 _,_ exp

_T_



}︃)︃



_pt_ = min



_._ (4)



If replacement takes place the new reward is given by _Rt_ +1 = _R_ ( _xt_ +1) otherwise it remains _Rt_ +1 = _Rt_ . The
Metropolis temperature _T_ controls the amount of exploration the agent is going to exhibit. When _T_ = _∞_,
every new program becomes the new reference and reward fluctuations are high; when _T_ = 0, only programs
with higher reward than the incumbent become the new reference (leading to very low reward fluctuations).


**2.2** **NK theory of autoresearch**


To formulate a theoretical model of autoresearch we need three ingredients: (i) program space _X_, (ii) landscape
over that space defined by the reward function _R_ ( _x_ ) for _x ∈X_, (iii) sampler over the program space _πA_ ( _· |_ Γ( _t_ ) ).
In this section, we will introduce a very simple model with these three ingredients, which captures some of the
universal behaviors of real autoresearch problems. Understanding which aspects of autoresearch this model
accurately captures—and equally importantly, which aspects it doesn’t—is one of the main goals of this work.


4This can be readily generalized to including harness meta-learning by saying that _H_ = _H_ ( _t_ ). We will not consider meta-learning
in this work.


10

**Program space.** We start with an observation that a program _x_ is a discrete string of (strongly correlated)
tokens. Following Kauffman and Weinberger (1989), we consider the simplest possible case where each token
_xi_ takes either value 0 or 1 [5] . We will allow arbitrary strings _x_ of fixed length _N_ (this is the “ _N_ ” part of the
NK). Our program space _X_ is thus exponentially large in _N_, _|X|_ = 2 _[N]_ .


**Landscape.** Next, we need to define a reward function over each bit string, _R_ ( _x_ ). Ideally, we would like to
have a parameter that controls the structure of the task, tuning between a “sequential” regime, where the
reward landscape _R_ ( _X_ ) is mostly smooth, with broad and easy-to-find extrema, and a “parallelizable” regime,
where _R_ ( _X_ ) is rough, and global extrema are found by parallel search. Interpolating between these extremes
is where the “ _K_ ” comes in: to each index _i_ we assign, sampled uniformly at random without replacement,
_K_ _< N_ different neighbor indices _i_ 1 _, . . ., iK_, in other words a _K_ -regular graph with _N_ nodes each representing
a variate bit. Then we construct a local reward function of _xi_ and _K_ other bits, _Ri_ ( _xi_ ; _xi_ 1 _, . . ., xiK_ ). Here
each _Ri_ for _i_ = 0 _,_ 1 _, . . ., N_ _−_ 1 is a random function over these _K_ + 1 bits, where the output for each bit
stream is sampled from the uniform distribution _U_ [0 _,_ 1]. The full reward is a sum over bits



_R_ ( _x_ ) = [1]

_N_



_N_ _−_ 1
∑︂


_i_ =0



_Ri_ ( _xi_ ; _xi_ 1 _, . . ., xiK_ ) _._ (5)



The parameter _K_ tunes how rugged the landscape is. When _K_ = 0 there is a single (global) maximum and the
problem is separable. When _K_ _≪_ _N_ the landscape is very smooth and rewards between nearby (in Hamming
distance sense) states are strongly correlated (the “sequential” regime). When _K_ gets large the landscape
becomes rugged with a large number of local optima, and the reward between nearby states decorrelates
rapidly with the Hamming distance (the “parallelizable” regime). In all cases, the reward of a typical (random)
bit string is 1 _/_ 2 on average.


**Sampler.** We will primarily consider two samplers over _X_ . The first sampler is intended to model LLMs
without a harness, operating in traditional benchmark mode. We generate random bit strings where the next
bit string is not conditioned on the previous one in any way. Then we track all-time best reward _R_ [ˆ] IID( _C_ ).
This is essentially pass@ _t_ benchmark mode. The random bit strings can be sampled uniformly or with some
prior (that models the LLM prior); for simplicity we will sample uniformly.


The simplest nontrivial sampler that generalizes to LLM agents with a harness, and which is quite natural
from the perspective of statistical physics, is the Metropolis single-bit sampler. String _x_ _[′]_ is constructed from
string _x_ by flipping a single (or, possibly, several) bit(s) picked at random. The context Γ( _t_ ) is the state _x_ ( _t_ )
at time _t_, while the context update follows the Metropolis rule (4), with the temperature _T_ a parameter of
the sampler. To achieve optimal results, temperature has to be tuned depending on compute _C_ (which is just
the number of samples) and the landscape complexity _K_ . In the code tasks a sample is one valid program.
Invalid attempts leave the current program unchanged and, for most tasks, are not counted (Section C gives
the convention for each task). The amount by which Metropolis beats IID sampling characterizes continual
learning via _δ_ ( _C_ ) and _l_ ( _C_ ) defined in (1).


In the simplest possible setting the model is fully described by _N, K_ and _T_ . State space, landscape and
sampling methods can be made arbitrarily more complex to match phenomena that we see in code optimization
autoresearch. Multiagent generalization is also trivial - we consider _n_ samplers/agents that periodically
communicate their rewards and states. Nevertheless, it is still worth characterizing to what extent this simple
model (with only the three parameters _N, K, T_ ) captures the kinds of dynamics observed in autoresearch
setting. Intuitively, one may expect the parameter _K/N_ to characterize the nature of the extent to which
iterative refinement is a good problem-solving strategy for the task at hand, with _T_ then characterizing how
much the model is willing to explore new solutions. In what follows, we will determine to what extent this
expectation holds.


**2.2.1** **Some facts about NK theory**


In the next Section we will analyze the NK theory in detail and compare it to experimental results for several
code optimization problems. In the present Section, we will set the stage by recalling some facts about the


5Kauffman applied similar logic to DNA. This was the original motivation for the NK model as a model of genetic biology,
mutations and fitness.


11

NK model.


**Reward distribution.** The reward distribution on the NK landscape is Gaussian and is independent of _K_ :



)︃



_P_ ( _R_ ) = _N_



(︃ 1 1

2 _[,]_ 12 _N_



_._ (6)



The role of _K_ is to encode the correlation between reward at nearby states. Specifically, the correlation
between reward at _x_ and _x_ _[′]_ is




_[d]_ _ℓ_ _,_ _ℓ_ = _N_ (7)

_K_ + 1 _[.]_



_⟨R_ ( _x_ ) _R_ ( _x_ _[′]_ ) _⟩≈_ _e_ _[−]_ _[d]_ _ℓ_



where _d_ is the Hamming distance between _x_ and _x_ _[′]_, and _ℓ_ is the correlation length (Weinberger, 1991; Fontana
et al., 1993). When _K_ _∼_ _N_ the reward decorrelates very rapidly with distance. However, when _K_ _≪_ _N_ the
reward correlation remains large even between states that are far apart. Another way to think about it is that
at distance _d ∼_ _ℓ_, the reward landscape remains smooth and becomes rugged on larger distances. The reward
correlation can be measured by performing unbiased ( _T_ = _∞_ ) random walks on the landscape (Weinberger,
1990). It is possible to use similar ideas to characterize the reward landscape over programs, as we will see
below.


**Solvable limits.** NK theory is analytically tractable in two limits: _K_ = 0 and _K_ = _N_ _−_ 1 (Kauffman and
Levin, 1987; Kauffman and Weinberger, 1989). In the _K_ = 0 limit it reduces to a separable problem with a
single global maximum. During optimization _R_ [ˆ] ( _C_ ) rapidly rises until it reaches the global optimum. This is
the sequential case: each increase in reward is additive with the previous increases because bits are decoupled [6] .
In the _K_ = _N_ _−_ 1 limit the NK model is known as Random Energy Model (REM) (Derrida, 1980, 1981), in
this limit every new state is completely uncorrelated with the previous state. This is the fully parallelizable
case because reward depends only on the number of observed states, and on no other quantity. Consequently,
Metropolis (as well as any other nontrivial sampler) reduces to IID sampling of the reward distribution, which
itself is Gaussian in the limit of large _N_ [7] . Thus best reward _R_ [ˆ] ( _C_ ) is given by extremal value statistics applied
to the Gaussian distribution, which (at least at large _N_ ) yields the large _C_ scaling advertised in Section 1:



_R_ ˆ( _C_ ) _∝_ √︁



log _C ._ (8)



The same extreme-value reasoning has been used to model and predict the test-time scaling of LLMs (Li
et al., 2026; Wang et al., 2026).


**Glasstransition.** When NK landscape is explored with Metropolis sampling there is a dynamical glass transition
at a certain value _Tg_ of _T_ (Bouchaud, 1992; Bouchaud et al., 1997). When _T_ _≪_ _Tg_, the sampler eventually
gets stuck in a sufficiently isolated local optimum (or cluster of optima) for extremely long times (exponential
in _N_ ). For any realistic time scales the agent will not explore much outside of its local neighborhood. When
_T_ _≫_ _Tg_ this problem does not arise, but agent cannot easily reach the top of most local maxima because it
gets derailed by exploration. We find that after a certain compute scale _C_ _> C_ _[⋆]_, optimal temperature _T_ _[⋆]_

which maximizes _R_ [ˆ] ( _C_ ) is right above the glass transition _Tg_ .


It is usually convenient to fix the units in which we measure temperature because _a_ _priori_ (without knowing
the value of _Tg_ ) it is not clear what is high and what is low. The natural scale for the temperature is the
typical reward fluctuation under a randomly proposed update, the value of which can be determined exactly
for all _K, N_ . In the case of single bit Metropolis we therefore introduce the dimensionless temperature _θ_ as
follows _√_



_θ_ = _[T]_ _δR_ =

_δR_ _[,]_



_√_



_K_ + 1
~~_√_~~



_._ (9)
6 _N_



In the code optimization tasks _δR_ is not computable a priori and we will often have to measure the reward
fluctuation empirically first in order to fix the units of temperature.


6This structure can be generalized by a cluster NK model where bits only interact within certain clusters (Perelson and
Macken, 1995).

7And requires Edgeworth corrections for small _N_ (Feller, 1971).


12

**2.3** **Autoresearch tasks:** **algorithmic search and code optimization**


Our main class of tasks is _algorithmic_ _search_ and _code_ _optimization_ problems. Abstractly speaking, there
exists a deterministic evaluator _E_ that takes input _S_, which is a single file of code, and returns a reward value
_R_ ( _S_ ). The evaluator may be fully specified in language or code to the agent, or it may contain hidden data
features that are not known a priori by the autoresearch agents. In our experiments agent does _not_ have
access to the evaluator code.


**2.3.1** **An exemplary task:** **bin packing**


Here we describe a typical setup of autoresearch tasks using the well-known bin packing problem. Detailed
description of other tasks is deferred to Appendix C. To specify the task we need (as before) to define the
following three ingredients: (i) the program space _X_, (ii) the landscape over that space defined by the reward
function _R_ ( _x_ ) for _x ∈X_, and (iii) the sampler over the program space _πA_ ( _· |_ Γ( _t −_ 1) ).


At the high level the task looks as follows. We have _S_ streams of items with integer sizes that are sampled
from an unknown distribution. For each stream _s_, we would like to pack these items into a collection of bins
with capacity Ξ. Once we see a new item we can either pack it in one of the existing bins or we can summon
a new bin. Items cannot be sliced between two different bins. The reward is higher if the packing leaves less
empty space. We follow implementation of this task presented in Romera-Paredes et al. (2024).


**Program space.** Each program _x_ is a valid block of Python code. More concretely, it is a priority function
with the fixed interface shown in the box below, it returns a prescription on where to place the next item.
The verifier supplies the bins and applies the highest-scoring action. The program _x_ controls the decision
between reusing existing capacity and opening a new bin.



![](../images/source-p13-1.png)

**Landscape.** We need to convert efficiency of packing into a numerical reward value. Say stream _s_ contains
integers _as,_ 1 _, . . ., as,T_ . Then _Bs_ ( _x_ ) is the number of bins used by program _x_ . Finally we define _Ls_ to be the
total volume of the items measured in units of the bin capacity



⌈︄



1

Ξ



⌉︄



_T_
∑︂


_t_ =1



_Ls_ =



_as,t_



_._ (10)



For a bank of _S_ streams, the reward is the negative percentage excess of the total number of bins over the
total lower bound:



(︄ ∑ _S_



)︄



_R_ ( _x_ ) = _−_ 100



_s_ =1 _[B][s]_ [(] _[x]_ [)]
∑ _S_



_s_ =1 _[L][s]_



_._ (11)




_−_ 1



Higher reward is better and _R_ ( _x_ ) _≤_ 0. The ideal value _R_ ( _x_ ) = 0 is attained exactly when the priority function
reaches the lower bound on every stream, which may not be achievable in practice. Most experiments use a
single fixed stream ( _S_ = 1, so _R_ = _−_ 100 ( _B_ 1 _/L_ 1 _−_ 1)); the random-64 variant draws _S_ = 64 fresh streams for
every evaluation.


We also need to specify the distribution. To have a grounded example, we use OR3-style streams following

Romera-Paredes et al. (2024): each stream contains 500 integer items drawn uniformly from _{_ 20 _, . . .,_ 100 _}_,
with bin capacity Ξ = 150. We follow Romera-Paredes et al. (2024) in fixing the seed used to compute the
reward for each _x_ . This means that each _x_ sees the exact same stream every time. This creates a fixed,
deterministic landscape _R_ ( _x_ ), but it also is prone to overfitting. We find that our best solutions (as well


13

as solutions from Romera-Paredes et al. (2024)) overfit to the seeds. A deeper dive into overfitting and a
regularized variant of the bin packing problem is discussed in Section C.1.1.


For each stream, the verifier initializes _B_ bins at full capacity and processes items online and irreversibly. On
each arrival it filters to bins with sufficient remaining capacity, passes those capacities to priority, places the
item in the highest-scoring bin, and finally counts every bin whose capacity changed. The evolving capacity
vector is the environment state. Program _x_ is reused throughout one stream and may therefore retain internal
state, thus it in principle admits stateful solutions where program _x_ learns the distribution from early examples
and then optimizes the later items. Priority function is executed anew for every stream, preventing state
information from leaking across streams.


**Sampler.** For most experiments we focus on the Metropolis harness at temperature _T_ described in Section 2.1.
The context Γ consists of two parts assembled by the harness Γ( _t_ ) = Γ0 + Γfeedback( _t_ ). The constant Γ0
part of the context specifies the task and also contains instructions for the agent to optimize the reward,
including encouragement to either improve in the current program or explore a new one. The time-dependent
Γfeedback( _t_ ) contains the most recent accepted attempt. The acceptance rule is driven by the Metropolis
algorithm (Equation (4)). When _T_ = 0 it is equivalent to keeping the all-time best attempt, while for _T_ _→∞_
it is equivalent to keeping the most recent attempt. General _T_ interpolates between these behaviors and
balances exploitation ( _T_ = 0) and exploration ( _T_ _≫_ 0).


**Tradeoffs.** There is no a priori correct way of setting up each problem. However, it is very important to be
aware of the tradeoffs due to the choices made in the design. We list a few examples:


  - Deterministic vs. noisy landscape. Using the fixed seeds during evaluation leads to overfitting and
generalization gap (Figure 27 (a)-(b)). Using random seeds leads to noisy reward and implicit (SGD-like)
regularization on hill-climbing. This choice does affect the type of solutions models generate (Figure 27
(c)-(d)).


  - Allowing stateful solutions. Models can and will exploit any ability to gain information about the task
during the evaluation. Consequently we have to decide if stateful solutions (where candidate functions
log past stream information that is not part of the inputs via default latent variables) are allowed, which,
in turn, affects the design of the evaluator. If stateful solutions are allowed, the model will lean away
from simple heuristics and focus on complex ML-driven solutions as it sees more data that are implicitly
provided by the evaluator environment.


  - Prompting and anchoring. Models are sensitive to the information they have in their context. If we
give away the information about the distribution from which items are sampled agents will use this
information. If we give an example of a solution the agents will anchor on it. If we only ask to improve
on the current solution the agents will explore less.

### **3 Single agent autoresearch**


In this section we dig deeper into analyzing autoresearch with a (sequential) single agent. We formalize a
single agent, as in Section 2, to be generically an iterative process where in each iteration it processes a
solution given some context about the problem and past solutions. Whenever we are not directly tracking
token counts, we use “compute” _C_ to represent the number of iterations, which we hypothesize to be roughly
proportional to the actual total token cost, and that our goal is to analyze the maximum reward value seen in
iterations 1 _,_ 2 _, . . ., C_ . The computational cost of each iteration can itself change with time.


**3.1** **Single-agent NK theory**


To produce a theoretical expectation against which to compare results from experiment, we start by analyzing
the single-process Metropolis dynamics in the NK model (Section 2.2).


**3.1.1** **Memoryless dynamics**


The simplest way to sample the program space of NK model is to generate random bit strings of length _N_ . In
this case the behavior of reward _R_ [ˆ] ( _C_ ) can be understood completely. Indeed, sampling a random bit string is


14

Temperature __
simulation coupon-collector fit extremal-value fit

0.0 0.2 0.4 0.6 0.8



**(a)** _K_ = 0 **: coupon collector**


0.65


0.60


0.55


0.50

1 2 [8] 2 [16] 2 [24]

Compute _C_


**(d)** **Optimal temperature**



**(b)** _K_ = _N_ −1 = 511 **: extremal values**


0.56


0.54


0.52


1 2 [8] 2 [16] 2 [24]

Compute _C_


**(e)** _K_ = 16 **: reward vs temperature**



**(c)** _K_ = 16 **: two regimes**



0.75


0.70


0.65


0.60


0.55


0.50



![](../images/source-p15-1.png)





1 2 [8] 2 [16] 2 [24]

Compute _C_


**(f)** _K_ = 16 **: mean current reward**

0.75


0.70


0.65


0.60


0.55


0.50


1 2 [8] 2 [16] 2 [24]

Compute _C_



![](../images/source-p15-2.png)

|28 2|211 213 216 219 224|
|---|---|
||Compute_C_<br>|
|||
|||
|||


0.0 0.2 0.4 0.6 0.8
Temperature __



0.25


0.20


0.15


0.10


0.05


0.00



![](../images/source-p15-3.png)





0.75


0.70


0.65


0.60


|K = 2|K = 16|Col3|
|---|---|---|
|~~_K_ = 2~~<br>_K_ = 8|~~_K_ = 16~~<br>_K_ = 64||
||||
||||
||||
||||
||||



1 2 [8] 2 [16] 2 [24]

Compute _C_



![](../images/source-p15-4.png)

**Figure 2** _Single-agent_ _reward_ _dynamics_ _on_ _N_ = 512 _random-partner_ _NK_ _landscapes._ (a–c) Mean best reward _R_ [ˆ] ( _C_ )
versus compute _C_ for _K_ = 0, 511 and 16 for different temperatures _θ_ . The dotted and dashed curves are fits, and
vertical lines in (c) separate the coupon-collector and extremal-value regimes. (d) Reward-optimal temperature versus
compute for different _K_ . (e) _R_ [ˆ] ( _C_ ) versus _θ_ at fixed compute for _K_ = 16, colored by compute. The stars mark the
optimum. (f) Mean current reward versus compute for _K_ = 16.


equivalent to drawing IID samples from the reward distribution (Equation (6)).



Let _F_ ( _R_ ) be the CDF of the reward distribution. Then the general result is _R_ [ˆ] ( _C_ ) =



∫︁ 1




[︁
0 _[dR]_



Let _F_ ( _R_ ) be the CDF of the reward distribution. Then the general result is _R_ [ˆ] ( _C_ ) = ∫︁0 _[dR]_ [︁1 _−_ _F_ ( _R_ ) _[C]_ []︁] .

Since we know that the distribution is Gaussian we can evaluate the integral at large _C_ to get



1
_R_ ˆ( _C_ ) _≈_ _R_ 1 + ~~_√_~~

6 _N_



√︁



log _C ._ (12)



Observe that the reward is independent of _K_ . This is because the reward distribution (Equation (6)) is
independent of _K_ . The reward growth is very slow: exponential computational cost buys sub-linear gain.


**3.1.2** **Solvable cases of the NK theory and general two-phase dynamics**


Here we present analytic solution and simulations of NK theory.


**Coupon collector.** The simplest limit is _K_ = 0, where the landscape has a single optimum and progress from
each next successful step trivially stacks with the previous steps. In this case the reward is given by a sum of
independent contributions from each bit. The best strategy is the _T_ = 0 greedy ascent and the all-time best
reward behaves as



_τ_ = _N ._ (13)
6 _[,]_



1 _−_ _e_ _[−]_ _[C]_ _τ_



_,_ _R_ 1 = [1]




[1] ∆= [1]

2 _[,]_ 6



)︂



_R_ ˆ( _C_ ) = _R_ 1 + ∆



(︂



The parameters ∆ and _τ_ have simple meanings: ∆ tells us how much gain we have to get from the greedy
ascent, while _τ_ tells us how quickly we get this gain. When _C/τ_ is a small constant, we only have a single
parameter and approximately _linear_ growth with compute


_R_ ˆ( _C_ ) _≈_ _R_ 1 + _vC,_ _v_ = [∆] (14)

_τ_ _[.]_


Increasing exploration (by increasing Metropolis temperature _T_ ) leads to changes in the reward format but
does not yield a better strategy for reward optimization. We find the agentic autoresearch does not have this


15

phase because in many cases agents know a pretty good starting point that is substantially better than the
analog of a random state in the NK model.


**Random reward model.** The other simple limit is when _K_ = _N_ _−_ 1, so that making a minimal change (flipping
a single bit) is equivalent to drawing a fresh IID sample from the reward distribution. Thus reward follows
the extremal value distribution of _C_ samples from a Gaussian (Equation (6)), and at large _C_ this produces



1
_R_ ˆ( _C_ ) _≈_ _R_ 1 + ~~_√_~~

6 _N_



√︁



log _C ._ (15)



This is a general result that assumes low correlation between nearby proposals as well as lack of proposal
repetition. We emphasize that it also assumes that reward distribution over the landscape is Gaussian.
Changing the reward distribution, while keeping other assumptions fixed, changes the slow growth according
to the upper tail of the distribution,



2 ln _C,_ _R_ ˆ( _C_ ) _≈_ _R_ 1 + _a_ (ln _C_ ) [1] _[/β]_ _,_ _R_ max _−_ _R_ [ˆ] ( _C_ ) _∝_ _C_ _[−]_ [1] _[/α]_ _,_ (16)



_R_ ˆ( _C_ ) _≈_ _R_ 1 + _σ_



_√_



for a Gaussian tail, a stretched-exponential tail _∝_ _e_ _[−]_ [(] _[R/a]_ [)] _[β]_, and a reward bounded by _R_ max whose density
vanishes as ( _R_ max _−_ _R_ ) _[α][−]_ [1], respectively. Growth as a power of compute would require a power-law upper tail,
which bounded rewards cannot have. These forms refer to a given parameterization of the reward: under a
monotone reparameterization _F_ the best of _C_ IID samples becomes _F_ ( _R_ [ˆ] ( _C_ )), so only rank-based statements,
such as the quantile of the reward distribution that is reached or the compute efficiency _l_ ( _C_ ), do not depend
on it (see below).


The logarithmic behavior (Equation (15)) also assumes that the Metropolis temperature _T_ is sufficiently high
_T_ _>_ _T_ glass. When _T_ _<_ _T_ glass the Metropolis dynamics under-explores and the agent is trapped in a small
region. This is the glassy behavior mentioned before, and continued improvements in the reward happen
slowly due to rare events when agents happen to climb out of their local basins (this happens as long as
_T_ _>_ 0). At _T_ = 0 the expected reward is no different from the typical random state reward _R_ 1.


**General case** 0 _< K_ _< N_ _−_ 1 **.** For general _K_ we find a smooth, correlated multimodal landscape with a large
number of local maxima. In this case, we can use _K_ = 0 and _K_ = _N_ _−_ 1 solutions as approximations. At
small times we still have the rapid reward growth at _T_ = 0 and at late times (and assuming temperature is
sufficiently high) we can use the extremal value expression.


These regimes are described in Figure 2. We find that the temperature _T_ is a compute-dependent hyperparameter. The complementary incumbent view in Figure 3 shows how current reward, personal-best reward,
and acceptance rate change with temperature.


**Continual learning.** Now we are ready to characterize the continual learning in the NK model. We find that
effectiveness of continual learning depends on both temperature _θ_ and landscape structure _K_ as well as
compute scale _C_ .


At very small compute scale, counterintuitively, IID exploration wins against greedy ascent. We can reason



12 _KπN_ +1 [2] [,] [so] [after] _[C]_ [steps]



about this analytically. Average increase in reward due to a bit flip is about _δR ∼_



√︂



we have _R_ [ˆ] ( _C_ ) _≈_ ( _C −_ 1) _δR_ . The IID reward is governed by the extremal value so _R_ [ˆ] IID( _C_ ) _≈_ √︂ 121 _N_ ~~_√_~~ log _C_ .

Equating these two we find that accumulation of advances from the Metropolis harness beats IID when _C_
reaches the value _C_ _[⋆]_ satisfying



we have _R_ [ˆ] ( _C_ ) _≈_ ( _C −_ 1) _δR_ . The IID reward is governed by the extremal value so _R_ [ˆ] IID( _C_ ) _≈_



√︂



√︃



~~√~~ log _C_ _[⋆]_ = ( _C_ _[⋆]_ _−_ 1)



_K_ + 1

_._ (17)
_πN_



_K_ + 1



For _N_ = 512 and _K_ = 2 _,_ 4 _,_ 8 _,_ 64, we find _C_ _[⋆]_ _≈_ 46 _,_ 35 _,_ 25 _,_ 8, which is a good estimate of the measured crossovers
(greedy ascent, _T_ = 0) _C_ _[⋆]_ _≈_ 55 _,_ 43 _,_ 34 _,_ 11. Since this reasoning relies on the details of optimization algorithm,

this conclusion is not universal. In the opposite limit, where _C_ _→∞_ (and assuming the temperature is
sufficiently large) we expect that global maximum is ultimately found and that the gap _δ_ ( _C_ ) _−→_ 0.


What’s more interesting is that the continual learning advantage _δ_ ( _C_ ) is non-monotonic. For smaller _K_

there is a lot of benefit from early greedy start. Indeed, we know that at later (but not infinite) compute
scales the Metropolis starts behaving as extremal value with the same _[√]_ log _C_ scaling. So, at some point _δ_ ( _C_ )


16

low __ = 0.025 reward-optimal __ [*] high __ = 0.8 Temperature __



mean current reward mean best reward ̂ _R_ ( _C_ )







0.0 0.2 0.4 0.6 0.8


**(c)** _K_ = 256



0.8


0.7


0.6


0.5


**(d)**

100%


75%


50%


25%


0%



|Col1|K = 8|Col3|
|---|---|---|
|__* = 0.2|||
||||
||||


1 2 [8] 2 [16] 2 [24]

Attempts per walker _t_

|Col1|Col2|Col3|Col4|Col5|*<br>= 0.2|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||



1 2 [8] 2 [16] 2 [24]

Attempts per walker _t_



0.65


0.60


0.55


0.50


**(e)**
100%


75%


50%


25%


0%



|Col1|K = 64|Col3|
|---|---|---|
||||
|~~__* = 0.175~~|||
||||
||||
||||


1 2 [8] 2 [16] 2 [24]

Attempts per walker _t_

|Col1|Col2|Col3|*<br>= 0.175|
|---|---|---|---|
|||||
|||||
|||||



1 2 [8] 2 [16] 2 [24]

Attempts per walker _t_



0.58


0.56


0.54


0.52


0.50


**(f)**
100%


75%


50%


25%


0%



![](../images/source-p17-1.png)

1 2 [8] 2 [16] 2 [24]

Attempts per walker _t_


1 2 [8] 2 [16] 2 [24]

Attempts per walker _t_



![](../images/source-p17-2.png)

**Figure 3** _Incumbent_ _dynamics_ _in_ _the_ _N_ = 512 _random-partner_ _NK_ _model._ The columns show _K_ = 8 _,_ 64 _,_ 256. (a–c) Mean
current reward (solid) and mean best reward _R_ [ˆ] ( _C_ ) (dashed) at low ( _θ_ = 0 _._ 025), reward-optimal ( _θ_ _[∗]_ ) and high ( _θ_ = 0 _._ 8)
temperature. The colored regions show their difference and gray bands one standard deviation across landscapes. (d–f)
Acceptance rate for all 33 temperatures, colored by _θ_ . The black starred curves use the reward-optimal temperature of
the top row.


should slow down, and slowly decrease. So there must be a maximum. This maximum indeed occurs at some
intermediate compute scale.


An alternative characterization of continual learning is done via Equation (1): we perform a measurement
similar to compute efficiency (CE) measurement in pre-training science [8] . This way of comparing two agents
(and measuring continual learning) is independent of reward reparameterization discussed below. We plot

extra compute needed to achieve the same performance as a function of scale (that is, inference-time compute
or number of steps in NK model). To get some intuition about task-dependence, we tune _K_ (Figure 4). For
small _K_ the compute efficiency _l_ ( _C_ ) is large. This happens because landscape favors consecutive improvements.
As _K_ gets larger the landscape favors parallel agents and _l_ ( _C_ ) is smaller (for _θ_ above glass transition).


**Reward reparameterization.** So far we focused on a single definition of reward function in the NK model.
Reward function of the _same_ optimization problem can be prescribed completely _differently_ . The simplest
way to visualize this is by applying a monotone function _F_ : R _→_ R to the reward. For any program _x_ we can
define an alternative reward

_R_ ˜( _x_ ) = _F_ ( _R_ ( _x_ )) _._


Applying _F_ does not change the structure of local maxima because of monotonicity (which preserves reward
ranking, but not the values). However, hill-climbing dynamics and continual learning effect can be quite
different if they depend on the reward values.


In fact, reward reparameterization renders all properties based on numerical value of reward (such as mean
reward across distribution, difference in rewards from one harness to another, etc.) non-universal, whereas
only rank-based properties survive (properties of the median solution, properties of the number of iterations
required for iso-reward level). While it is natural to analyze the reward function of NK models via the
canonical parameterization, such canonical reward function does not exist in code optimization tasks. In
principle, this observation is true for pre-training. However, at pre-training stage there is a natural averaging
over tasks because every task contributes to the same observable - the cross-entropy loss on next-token
prediction. For the autoresearch we cannot simply average over tasks, which makes a “canonical” choice of
reward function unclear.


8During pre-training it is customary to compare compute needed to achieve a certain loss scale when doing A/B testing.


17

IID Metropolis, all 33 __


**(a)** _K_ = 8

0.8


0.7


0.6


0.5

1 2 [8] 2 [16] 2 [24]

Compute _C_



**(b)** _K_ = 64


0.65


0.60


0.55


0.50



**(c)** _K_ = 256


0.575


0.550


0.525


0.500



**(d)** _K_ = 448


0.56


0.54


0.52


0.50

1 2 [8] 2 [16] 2 [24]

Compute _C_


**(h)**


0.00


−0.01


−0.02


1 2 [8] 2 [16] 2 [24]

Compute _C_


**(l)**


2 [1]


1

2 [6] 2 [10] 2 [14] 2 [18]



0.8


0.6


0.4


0.2


0.0


__ = 0
__ = 0.025
__ = 0.15
__ = 0.8


0.562


0.548


0.534


0.520



**(e)**


0.2


0.1


0.0


**(i)**


2 [12]


2 [8]


2 [4]


1



![](../images/source-p18-1.png)

![](../images/source-p18-2.png)

1 2 [8] 2 [16] 2 [24]

Compute _C_


2 [5] 2 [6]



![](../images/source-p18-3.png)

1 2 [8] 2 [16] 2 [24]

Compute _C_


1 2 [8] 2 [16] 2 [24]

Compute _C_


2 [4] 2 [5] 2 [6]



**(g)**


0.02


0.01


0.00


**(k)**


2 [9]


2 [6]


2 [3]


1



![](../images/source-p18-4.png)

1 2 [8] 2 [16] 2 [24]

Compute _C_


1 2 [8] 2 [16] 2 [24]

Compute _C_


2 [5] 2 [7] 2 [9]



**(f)**


0.05


0.00


**(j)**


2 [12]


2 [8]


2 [4]


1



![](../images/source-p18-5.png)

Metropolis compute _C_ Met(̂ _R_ )



![](../images/source-p18-6.png)

![](../images/source-p18-7.png)

Metropolis compute _C_ Met(̂ _R_ )



![](../images/source-p18-8.png)

![](../images/source-p18-9.png)

Metropolis compute _C_ Met(̂ _R_ )



![](../images/source-p18-10.png)

![](../images/source-p18-11.png)

![](../images/source-p18-12.png)

Metropolis compute _C_ Met(̂ _R_ )



**Figure 4** _Continual-learning_ _advantage_ _on_ _N_ = 512 _random-partner_ _NK_ _landscapes._ Columns represent different _K_ s in
the model. (a–d) Mean best reward _R_ [ˆ] ( _C_ ) of Metropolis at all temperatures _θ_ _∈_ [0 _,_ 0 _._ 8] (color) and of IID sampling
(black). (e–h) Mean best reward gap _δ_ ( _C_ ) = _R_ [ˆ] Met( _C, θ_ ) _−_ _R_ [ˆ] IID( _C_ ) at four fixed temperatures _θ_ . (i–l) Iso-reward

compute efficiency _C_ IID _/C_ Met versus Metropolis compute, using the compute-wise envelope over temperatures. Color
denotes the target reward _R_ [ˆ] . See Figure 6 plot for real autoresearch tasks.


**3.2** **Single-agent code optimization**


In this section we will investigate the details of single agent autoresearch dynamics focusing on best reward
and continual learning. We will also emphasize dependence of this dynamics on the (i) task, (ii) LLM, (iii)
effort level and (iv) harness (including the prompt).


**Memoryless dynamics.** Following the previous section we start our investigation with the memoryless case. In
the NK model we generated random programs without feedback. Here we make IID calls to the LLM, which
we can think of as an identity harness, _H_ (Γ) = Γ. This is the regime for most benchmarks.


The best-reward _R_ [ˆ] IID( _C_ ) tracks the best attempts and, clearly, follows the extreme value distribution of the
_empirical_ reward distribution. However we do not know the reward distribution for real problems. Furthermore,

the empirically measured reward distribution depends on the LLM, reasoning effort and the exact details of
the prompt. See Figure 5 for details.


While details differ from one setup to another, there is one effect that is quite robust across various tasks,

models and effort levels. We observe that the main contributor to better performance is the diversity of the
generated solutions. One simple measure of solution diversity (we will discuss better measures in the next
section) is the reward variance (and, more generally, full reward distribution). Larger diversity usually leads to
better performance as measured by all-time-best rewards _R_ [ˆ] ( _C_ ). The variance can be controlled by modifying
the prompt, although simply asking the agent to generate diverse solutions does not work. In practice, agents
strongly prefer one (or a few) memorized solutions/approaches over others. Explicitly prohibiting these
solutions in the prompt usually increases diversity and (consequently) performance as illustrated in Figure 5.
We call the plain task prompt the _Direct_ prompt, and the prompt that additionally forbids the model’s

dominant strategy the _Diversity_ prompt. The prompt texts, and the strategy that each Diversity prompt
forbids for each task, model and effort, are given in Section C (Prompts C.1.1 and C.1.2 for bin packing). This
effect is particularly stark in small models such as Sonnet and Luna (for Sonnet, on a single fixed evaluation
stream; Figure 26 in the appendix). These models appear to be diversity-“collapsed” generating the exact
same solution in 90%+ of the attempts. Prohibiting this solution leads to a much more diverse behavior.


18

None/minimal Low Medium High Xhigh Max
Direct prompt Diversity prompt Mean ± std of _R_


**Best-reward curves (bin-packing with fresh streams)** **Reward distributions**



**(a)**


−3.5


−4.0


−4.5


−5.0


−5.5


**(d)**


−3.5


−4.0


−4.5


−5.0


−5.5


**(g)**


−3.5


−4.0


−4.5


−5.0


−5.5



**(b)**


**(e)**


**(h)**





**(c)**


−15 −10 −5
Reward _R_

**(f)**


−15 −10 −5
Reward _R_

**(i)**


−15 −10 −5
Reward _R_


|Col1|Col2|Col3|
|---|---|---|
||||
|2<br>16<br>Valid IID p|2<br>16<br>Valid IID p|128<br>1,02<br>  roposals|
||||
||||
||||
|2<br>16<br>Valid IID p|2<br>16<br>Valid IID p|128<br>1,02<br>  roposals|
||||
||||
||||
||||
||2<br>16<br>Valid IID p|128<br>1,02<br>  roposals|


|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|512<br>4k<br>32k<br>Cumulative ou|512<br>4k<br>32k<br>Cumulative ou|512<br>4k<br>32k<br>Cumulative ou|256k<br>2M<br>16M<br> tput tokens|
|||||
|||||
|||||
|512<br>4k<br>32k<br>Cumulative ou|512<br>4k<br>32k<br>Cumulative ou|512<br>4k<br>32k<br>Cumulative ou|256k<br>2M<br>16M<br> tput tokens|
|||||
|||||
|||||
|||||
||512<br>4k<br>32k<br>Cumulative ou|512<br>4k<br>32k<br>Cumulative ou|256k<br>2M<br>16M<br> tput tokens|



**Figure 5** _Reasoning_ _and_ _prompt_ _effects_ _in_ _memoryless_ _bin_ _packing_ _with_ _fresh_ _evaluation_ _streams._ Rows show Muse
Spark 1.3, GPT-6 Luna and Claude Opus 5.5. (a, d, g) Mean best reward _R_ [ˆ] ( _C_ ) versus IID proposals _C_ and (b, e, h)
versus mean cumulative output tokens. (c, f, i) Reward histograms for the Direct and Diversity prompts, with means
and standard deviations shown per effort level as dispersion bars. Color denotes reasoning effort. The IID Direct
prompt uses solid curves, the IID Diversity prompt uses dotted curves.


Effort level also affects diversity, but its relationship with reward variance depends on both the LLM and
the prompt, as the Muse Spark 1.3, GPT-6 Luna, and Claude Sonnet/Opus 5.5 comparisons show. All of
the discussed effects can be read from Figure 5; the Claude Sonnet 5.5 and Claude Opus 5.5 medium-effort
comparisons use a single fixed evaluation stream (Figure 26 in the appendix). Similar plots for other tasks
can be found in Section C.


**Continual learning.** To quantify continual learning we adopt a strategy discussed in Section 3.1.2. We use
the compute efficiency relative to IID calls (Equation (1)). We find that the amount of continual learning
depends on the task as well as degree of exploration as anticipated from the NK model.


We find that continual learning depends on the underlying LLM, reasoning effort as well as the task. Figure 6

shows continual learning of Muse models on four tasks and of GPT-6 Luna on circle packing.


**3.2.1** **Defining distances between programs.**


We can go further and observe continual learning directly at the level of averaged agent trajectories. We

measure how much the next solution “differs” from the previous one. To make this quantitative, we need to
define a notion of distance between programs _x_ . For bit strings there is already a natural notion of distance the Hamming distance. However for code optimization tasks we have to define the distance more carefully.


19

Metropolis _T_
Bin packing, matmul, func. min. 0 0.2 0.4 0.6 0.8 1
IID Direct prompt IID Diversity prompt Pruning 0 1/64 1/32 1/16 1/4 1
Power-law fit _a C_ _[]_ [−1] Constant fit Circle packing 0 0.0003 0.001 0.003 0.01 0.1



**Bin packing**
Muse Spark 1.3, medium


−3


−4


−5


−6



**Square matmul**
Muse Spark 1.3, medium





**Circle packing**
GPT-6 Luna, high



**Function min.**
Muse Spark 1.3, medium

**(e)**


−1


−2


−3


−4


2 16 128 1,024
Valid steps _C_


**(j)**



**DINOv3 pruning**
Muse Spark 1.3, high


1.09


1.06


1.03


1.00

|)|Col2|Col3|
|---|---|---|
||||
||||
||||
||||
||||



Valid steps _C_


0.02


0.00

|)|Col2|Col3|
|---|---|---|
||||
||||
||||
||||



Valid steps _C_



0.7


0.6


0.5


0.4



−2.5


−3.0


−3.5


−4.0


1.0


0.5


0.0



0.5


0.0


−0.5


32


8


2



0.0


−0.2



![](../images/source-p20-1.png)

![](../images/source-p20-2.png)

2 16 128 1,024
Valid steps _C_



0.5


0.0


**(o)**


|)|Col2|Col3|
|---|---|---|
||||
||||
||||
||||
|2<br>16<br>Valid s<br>**)**|2<br>16<br>Valid s<br>**)**|128 1,0<br> teps_C_|
||||
|2<br>16<br>128 1,0<br>Valid steps_C_|||


|)|Col2|Col3|
|---|---|---|
||||
||||
||||
||||
|2<br>16<br>128 1,0<br>Valid steps_C_<br>**)**|||
||||
||||
|2<br>16<br>128 1,0<br>Valid steps_C_|||



**(n)**
64


16


4


1







**(l)**
256


64


16


4


1





**(m)**
512


64


8


1





64


16


4


1


|)|Col2|
|---|---|
|||
|||
|||
|||
|2<br>16<br>Valid s<br>**)**||
|||
|||
|2<br>16<br>Valid s<br>**)**<br>||
||~~__~~= 1.51 [1.3<br>_R_2 = 0.984<br>|
||plateau_A_ =|
|||


|Col1|= 3.39 [2.6|63, 4.06]|
|---|---|---|
||~~__~~= 3.39 [2.<br>~~_R_~~2 ~~= 0.970~~|63, 4.06]|
||<br>plateau_A_ =|0.98|
||||
||||
||||


|Col1|= 1.89|Col3|
|---|---|---|
||~~__~~= 1.89<br>_R_2 = 0.885||
||||
||||
||||


|Col1|= 1.88 [1.52|2, 2.80]|
|---|---|---|
||~~__~~= 1.88 [1.5<br>_R_2 = 0.917|2, 2.80]|
||||
||satura|tion_A_ = 23.8|
||||


|= 1.69 [1.5|58, 2.07]|
|---|---|
|~~__= 1.69 [1.5~~<br>_R_2 = 0.929<br>|~~  8, 2.07]~~<br>|
|~~plateau~~~~_A_ =~~|~~  1.68~~|
|||
|||



1 8 64 512
Metropolis compute _C_ Met


Target reward ̂ _R_


−5.5 −4.5 −3.5



1 4 16 64
Metropolis compute _C_ Met


Target reward ̂ _R_


−0.2 0.2 0.6



1 4 16 64
Metropolis compute _C_ Met


Target reward ̂ _R_


−4.5 −3.5



1 4 16 64 256
Metropolis compute _C_ Met


Target reward ̂ _R_


1.00 1.04 1.08



1 4 16 64 256
Metropolis compute _C_ Met


Target reward ̂ _R_


−4.0 −2.5 −1.0



**Figure 6** _Continual_ _learning_ _on_ _code_ _tasks_ _with_ _the_ _Metropolis_ _harness_ _compared_ _to_ _IID_ _sampling._ Columns show
five code tasks, with different models and reasoning efforts. (a–e) Mean best reward _R_ [ˆ] ( _C_ ) for Metropolis at each
temperature _T_ (color) and of IID sampling with the Direct prompt (black) and the Diversity prompt (gray dashed).
The IID Diversity prompt excludes the dominant strategy in each problem: (a) best fit for bin packing, (b) compensated
TF32 for square matmul, (c) Wanda for pruning, (d) lattice packings for circle packing, and (e) differential evolution
for function minimization. (f–j) Mean best reward gap _δ_ ( _C_ ) = _R_ [ˆ] Met( _C_ ) _−_ _R_ [ˆ] IID( _C_ ) between Metropolis and the
IID Direct prompt. Bands in (a–j) show the _±_ 1 standard error across runs. (k–o) Iso-reward compute efficiency
_C_ IID( _R_ [ˆ] ) _/C_ Met( _R_ [ˆ] ) versus _C_ Met( _R_ [ˆ] ), where _C_ IID( _R_ [ˆ] ) and _C_ Met( _R_ [ˆ] ) are the compute that IID sampling with the Direct
prompt and Metropolis need to reach the target reward _R_ [ˆ] . For Metropolis, each _R_ [ˆ] uses the temperature that reaches
it first. Red dashed lines show the power-law fits _a C_ Met _[β][−]_ [1] [to] [the] [rising] [part,] [with] [the] [90%] [interval] [of] _[β]_ [in] [brackets,] [and]

black dash-dotted lines are constant fits _A_ to the plateau (k, l, o) or saturation (n).


Upon reflection it should become clear that there are several notions of distance that are _a_ _priori_ uncorrelated.
Motivated by this reflection we define two notions of the distance.


**The** **semantic** **distance.** First we define the _semantic_ distance, which attempts to quantify how different the
ideas underlying two programs are. In the case of NK model, we take it to simply be the (normalized) Hamming
distance _d_ ( _x, y_ ). For code optimization tasks, a direct comparison of source code between two programs can
be dominated by implementation details that do not reflect meaningful differences in how programs solve the
task. We therefore represent each program using embeddings of natural-language descriptions of its source
code. A full description of the technique we used to do this is provided in Section B; below we give only a
summary.


To reduce sensitivity to any single description, we use _n_ des descriptions per program and denote the embedding
of the _m_ [th] description of program _x_ by _em_ ( _x_ ). To emphasize differences among programs solving the same


20

task, we center each description embedding by subtracting the mean embedding _µ_ of diverse programs for the
task:


_e_ ˜︁ _m_ ( _x_ ) = _em_ ( _x_ ) _−_ _µ._ (18)


We define semantic similarity as the mean pairwise cosine similarity between the centered description

embeddings:



1
_s_ sem( _x, y_ ) =
_n_ [2] des



_n_ des _n_ des
∑︂ ∑︂


_m_ =1 _n_ =1



_e_ ˜ _m_ ( _x_ ) _[⊤]_ _e_ ˜ _n_ ( _y_ )
_∥e_ ˜︁ _m_ ( _x_ ) _∥_ 2 _∥e_ ˜︁ _n_ ( _y_ ) _∥_ 2



_._ (19)



As the _n_ des descriptions of a program differ, _s_ sem( _x, x_ ) _<_ 1 in general, so we define the semantic distance as



_s_ sem( _x, y_ )
_d_ sem( _x, y_ ) = 1 _−_ √ _s_ sem( _x, x_ ) _s_ sem( _y, y_ )



_,_ (20)



which vanishes for identical programs described in identical ways (Section B).


Because every description is a separate stochastic generation, _d_ sem vanishes only when a program is compared
with itself through the same descriptions: two independent sets of _n_ des descriptions of the same program,
which we denote _x_ and _x_ _[′]_, generically lie at a nonzero distance. We quantify this _fuzziness_ of the semantic
distance by the mean distance of a program from itself,



]︁



_,_ (21)



_d_ fuzz = E _x_




[︁



_d_ sem( _x, x_ _[′]_ )



which sets the resolution of _d_ sem: programs closer than about _d_ fuzz cannot be told apart.


The centered description embeddings place every program in a _semantic_ _space_ . Figure 7 shows this space for
bin packing, projected onto its first two principal components. Programs fall into a few clusters of related
strategies, which we identify with _k_ -means (Section B.4). The Diversity prompt moves most IID programs
into a different cluster (a, b), and Metropolis walkers at _T_ = 0 stay in one cluster while warmer walkers move
between clusters (c–e).


**The** **behavioral** **distance.** We now define the _behavioral_ distance _d_ beh, which is complementary to _d_ sem. It
quantifies how differently two programs _x_ and _y_ behave when evaluated on the same set of inputs. Evaluation
of this distance treats each program as a black box, the internals of which do not influence the distance.
Unlike _d_ sem, the behavioral distance has to be defined case-by-case. Not all of the autoresearch tasks we study
admit a natural definition of _d_ beh. For those that do, we define _d_ beh as follows:


  - **NK model.** There is no obvious notion of input and output in the NK model, but we can compare how
the two states score bit by bit. With _Ri_ ( _x_ ) the local reward of bit _i_ in Equation (5), we let



_N_ _−_ 1
∑︂


_i_ =0



_d_ beh( _x, y_ ) =



~~⌜~~

⎷ [1]

_N_



( _Ri_ ( _x_ ) _−_ _Ri_ ( _y_ )) [2] _._ (22)




- **Bin packing.** A program _x_ is a priority function: given the next item and the remaining capacities of
the bins it fits in, it returns one score per bin, and the item goes to the highest-scoring bin. We take 8
verifier streams of _L_ = 500 items with bin capacity _C_ = 150 (the fixed stream and seven held-out ones)
and pack each with four reference policies (Best Fit, First Fit, Worst Fit and random placement), which
gives 32 reference packings and _P_ = 32 _L_ = 16 _,_ 000 reference states ( _wl, bl_ ), where _wl_ is the item size
and _bl_ are the remaining capacities of the feasible bins. Each program is called on all _L_ states of each
packing in order, with a fresh namespace for every packing, so that stateful or random programs see the
same history, and its signature is the chosen bin _σx_ ( _l_ ) = arg max _j x_ ( _wl, bl_ ) _j_ at every state _l_ = 1 _, . . ., P_ .
We then define the behavioral distance as the fraction of states at which two programs place the item in



different bins:



_d_ beh( _x, y_ ) = [1]

_P_



_P_
∑︂


_l_ =1



**1** [ _σx_ ( _l_ ) = _σy_ ( _l_ )] _._ (23)



21

**(a)** **IID**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||~~G~~|~~uarded~~|~~ Best-Fit ·~~|~~  0.5%~~|~~Cons~~<br>Best-|~~ervative~~<br>Fit · 91%||
|<br>|Sequent<br>~~Differen~~|ial Scor<br>~~cing · 9~~|e<br>~~ %~~|||||



PC1 (48.1% of variance)





**(b)** **IID + diversity prompt**

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|
|---|---|---|---|---|---|---|---|---|
||Guarded|Best-F|it · 11%|||~~Cons~~<br>Best-|~~ervative~~<br>Fit · 10%||
||Sequent<br>~~Differenc~~|ial Sco<br>~~ing · 8~~|re<br>~~ 0%~~||||||



PC1 (48.1% of variance)





−3.02


−5.03


−6.03


−12.56


start end


−2.01


−3.02


−4.02


−5.03


−59.30



**(c)** _T_ **= 0**


PC1 (12.1% of variance)

Residual-Aware Best Fit · 45%

Size-Adaptive Hybrid Fit · 35%

History-Aware Best Fit · 19%



**(d)** _T_ **= 0.2**


PC1 (12.1% of variance)

Residual-Aware Best Fit · 64%

Size-Adaptive Hybrid Fit · 26%

History-Aware Best Fit · 10%



**(e)** _T_ **= 0.8**


PC1 (12.1% of variance)

Residual-Aware Best Fit · 32%

Size-Adaptive Hybrid Fit · 38%

History-Aware Best Fit · 30%



![](../images/source-p22-1.png)

![](../images/source-p22-2.png)

![](../images/source-p22-3.png)

**Figure 7** _Bin-packing_ _programs_ _in_ _the_ _semantic_ _space._ (a, b) Projection of the semantic embeddings onto the first two
principal components (PCA maps) of the programs generated by Claude Opus 5.5 at medium effort with (a) IID Direct
prompt and (b) IID Diversity prompt. The colors show the reward value and the light gray dots show the programs of
the other setting. Stars mark the five highest-reward programs. The labels name the three clusters identified using
_k_ -means, with names generated by GPT-6.1 Sol. The Diversity prompt moves most programs from the Conservative
Best-Fit cluster to the Sequential Score Differencing cluster. (c–e) PCA maps of the programs generated by Metropolis
walkers of Muse Spark 1.3 at low effort, at different temperatures. As in the top row, marker colors denote the reward
value and the light gray dots show the programs of all walkers at that temperature. The line (from triangle to star
marker) shows the trajectory of the walker with the highest final reward. The colored shaded regions mark the clusters
identified by _k_ -means. Walkers at _T_ = 0 rarely move across clusters, whereas walkers at higher temperature keep
moving between clusters.


All bin-packing results with _d_ beh use this definition; Section D.3 compares it with smaller probe sets. [9]


  - **DINOv3 pruning.** A program _x_ assigns an importance score to each of the _W_ prunable weights, and the
evaluator keeps the highest-scoring half, which defines a binary mask _mx_ _∈{_ 0 _,_ 1 _}_ _[W]_ . Since the reward is
a deterministic function of the mask, a natural choice is the normalized Hamming distance between


9The reference states are visited by four simple heuristics rather than by the programs being compared. We therefore also
tested on-policy alternatives, in which each program packs a stream itself: distances between the resulting packings that ignore bin
labels (the transfer distance, i.e. the smallest number of items that must be moved between bins, and the variation of information),
and a cross-play distance, the fraction of decisions on which _y_ disagrees with _x_ on the states visited by _x_, symmetrized in _x_
and _y_ . For 600 IID Direct and 600 Metropolis ( _T_ = 0 _._ 2) programs at medium effort, the cross-play distance correlates with
Equation (23) at _r_ _≈_ 0 _._ 9 and gives a similar reward correlation function, with correlation lengths of 0 _._ 42 and 0 _._ 54 of the mean
pair distance against 0 _._ 62 and 0 _._ 51. It places more IID Direct programs near Best Fit (36% against 21%) and about as many
proposals (16% against 19%), and although it is not strictly a metric, only 0 _._ 2–3% of triples violate the triangle inequality. The
packing distances are less useful: a single different decision changes the rest of the packing, so nearly all pairs of distinct programs
end up at 0 _._ 7–1 _._ 3 times the mean distance.


22

**(b)**


1.1



Circle packing


Function min.



**(a)**


0.4


0.3


0.2


0.1


0.0


**(d)**

0.7


0.6


0.5


0.4


0.3


0.2



![](../images/source-p23-1.png)

0 256 512 768 1024
Time _t_


0 256 512 768 1024
Time _t_



Muse Spark 1.3, low effort:


Muse Spark 1.3, medium effort:


_d_ sem ( _x_ ( _t_ ), _x_ ( _t_ + 8))



Bin packing


Square matmul


_d_ sem ( _x_ (1), _x_ ( _t_ ))



DINOv3 pruning


_d_ sem ( _x_ (64), _x_ (64 + __ ))


0 320 640 960
Time lag __


0 320 640 960
Time lag __



![](../images/source-p23-2.png)

0 256 512 768 1024
Time _t_


0 256 512 768 1024
Time _t_



1.0


0.9


0.8


0.7


0.6


**(e)**

1.2


1.1


1.0


0.9


0.8



**(c)**


0.6


0.4


0.2


0.0


**(f)**


0.8


0.6


0.4



![](../images/source-p23-3.png)

![](../images/source-p23-4.png)

![](../images/source-p23-5.png)

![](../images/source-p23-6.png)

**Figure 8** _Semantic_ _distance_ _along_ _single-agent_ _trajectories_ _in_ _five_ _code_ _tasks._ The rows show the Metropolis harness at
_T_ = 0 (a–c) and at the best-reward temperature of each task (d–f). The columns show the semantic distance _d_ sem
(Equation (39)) between programs (a, d) that are 8 steps apart versus _t_, (b, e) relative to the first program versus _t_, (c,

f) that are time lag _τ_ steps apart but observed at _t_ = 64. For IID sampling, _d_ sem _≈_ 1 (Figure 20). Lines show the
mean over runs, and bands show _±_ 1 standard error.



masks:



_d_ beh( _x, y_ ) = [1]

_W_



_W_
∑︂


_w_ =1



**1** [ _mx_ ( _w_ ) = _my_ ( _w_ )] _._ (24)



Unlike the semantic distance, the behavioral distance is partly informed by the reward. The programs that
are sampled at long times by harnesses that produce good programs thus inevitably concentrate in _d_ beh (since
they all achieve similar rewards, even if by different methods), while the same is not true for _d_ sem (since very
different methods will yield large distances, even with identical reward).


In Figures 8 and 9 we show how the semantic distance for five code tasks and the behavioral distance for bin
packing behave as a function of hill-climbing time for the Metropolis harness. Programs from IID calls, with
and without the Diversity prompt, are unrelated to each other, so their semantic distance stays at _d_ sem _≈_ 1 at
all times (Figure 20). By comparison, in Metropolis harness, we find that programs change slowly and keep a
memory of where the walker has been, and temperature sets how fast they change. The semantic distance
between nearby programs is well below 1 and shrinks over time: at _T_ = 0 it decays almost to zero at late
times, as the walker rarely accepts a proposal, whereas at the best-reward temperature it levels off at about
0 _._ 2–0 _._ 3. The distance from an earlier program grows with the time lag _τ_ but saturates below 1, so even after
hundreds of steps a walker stays closer to its own past programs than unrelated programs are to each other.
The behavioral distance in bin packing shows the same ordering with temperature and the same growth with
lag. These distances show that Metropolis proposals build on the program in the agent’s context, and that
the memory of an approach can persist for hundreds of steps.


23

Muse Spark 1.3, low effort: Bin packing



**(a)**


0.04


0.03


0.02


0.01


**(d)**

0.07


0.06


0.05


0.04



_d_ beh ( _x_ ( _t_ ), _x_ ( _t_ + 8))


0 256 512 768 1024
Time _t_


0 256 512 768 1024
Time _t_



**(b)**


0.25


0.20


0.15


**(e)**


0.25


0.20


0.15



_d_ beh ( _x_ (1), _x_ ( _t_ ))


0 256 512 768 1024
Time _t_


0 256 512 768 1024
Time _t_



**(c)**


0.15


0.10


0.05


**(f)**

0.200


0.175


0.150


0.125


0.100


0.075



_d_ beh ( _x_ (64), _x_ (64 + __ ))


0 320 640 960
Time lag __


0 320 640 960
Time lag __



![](../images/source-p24-1.png)

![](../images/source-p24-2.png)

![](../images/source-p24-3.png)

![](../images/source-p24-4.png)

![](../images/source-p24-5.png)

![](../images/source-p24-6.png)

**Figure 9** _Behavioral_ _distance_ _along_ _single-agent_ _trajectories_ _in_ _bin_ _packing._ The rows show the Metropolis harness
at _T_ = 0 (a–c) and at the best-reward temperature _T_ = 0 _._ 2 (d–f). The columns show the behavioral distance _d_ beh
(Equation (23)) between programs (a, d) that are 8 steps apart versus _t_, (b, e) relative to the first program versus _t_,
(c, f) that are time lag _τ_ steps apart but observed at _t_ = 64. Lines show the mean over runs, and bands show _±_ 1

standard error.


**3.2.2** **Measuring the roughness of the reward landscape**


The single agent autoresearch harnesses we have investigated so far can be combined with the distance metrics
defined above to empirically characterize the roughness of the reward landscape. Doing so is important because
it lets us connect autoresearch experiments more directly with NK theory, helps us decide how to navigate the
exploration / exploitation tradeoff, and leaves us better-informed about which types of autoresearch harnesses
will have the best performance. In this section we will briefly summarize some of our results in this direction,
with the complete discussion deferred to Section D.


**Three length scales.** Given a distance measure _d_ ( _x, y_ ) between programs, we characterize the roughness of
the reward landscape in terms of three length scales. The _correlation_ _length_ _ℓ_, a property of the task, is the
distance over which reward stays predictable, defined through the reward correlation between programs at
distance _d_,



_ρ_ ( _d_ ) = Corr(︁



_R_ ( _x_ ) _, R_ ( _y_ ) _d_ ( _x, y_ ) = _d_ )︁



_,_ _ℓ_ = min _{r_ : _ρ_ ( _r_ ) _≤_ _e_ _[−]_ [1] _}._ (25)



The _step_ _size_ _st_ = _d_ ( _x_ _[′]_ _t_ _[, x][t][−]_ [1][)][,] [a] [property] [of] [the] [sampler] [(LLM,] [effort] [and] [harness),] [is] [the] [distance] [between] [a]

proposal _x_ _[′]_ _t_ [and] [the] [current] [program] _[x][t][−]_ [1] [it] [was] [made] [from.] [Finally,] [the] _[random-pair]_ _[distance]_ _[⟨][d][⟩]_ [,] [the] [mean]

distance between two programs drawn independently from the same experiment, sets the size of the region
of program space that the model actually samples. Only their ratios are metric-independent. The per-step
decorrelation

_r_ = 1 _−_ E[ _ρ_ ( _s_ )] _,_ (26)


which grows with _s/ℓ_, measures how rough the landscape looks to the walker step by step, and the number of
correlation lengths between unrelated programs, _nℓ_ = _⟨d⟩/ℓ_, measures the roughness of the task on the scale
of everything the model samples. For single-bit Metropolis sampling of the NK landscape, _ℓ_ = _N/_ ( _K_ + 1)


24

IID, Direct prompt IID, Diversity prompt
Metropolis, _T_ = 0 _T_ = 0.2 (pruning: 0.25) _T_ = 0.4 _T_ = 0.6 _T_ = 0.8 _T_ = 1



1.0


0.5


0.0


−0.5


−1.0

|)|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
||||||||
|||||||~~/e~~|
||||||||
||||||||
||||||||
||||||||
||||||||



**(d)**


1.0


0.5


0.0


−0.5


−1.0



0.0 0.2 0.4 0.6 0.8
Behavioral distance _d_ beh


0.0 0.2 0.4 0.6
Mask distance _d_ beh



|)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||
|||||||
|||_d_fuzz||||
|||||||
|||||||


0.0 0.5 1.0 1.5
Semantic distance _d_ sem

|)|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
||||||||
||||||||
||||||||
||||||||
|||_d_fuzz|_d_fuzz||||
||||||||
||||||||



0.0 0.5 1.0 1.5
Semantic distance _d_ sem



|)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||
|||||||
|||correlation|lengthℓ|||
|||||||


2 16 128 1,024
Valid steps _C_

|)|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|||||||||
|||||||||
|||||||||
|||||||||
|||||correlation|correlation|lengthℓ||
|||||||||
|||||||||
|||||||||
|||||||||



2 16 128 1,024
Valid steps _C_



1.0


0.5


0.0


−0.5


−1.0


1.0


0.5


0.0


−0.5


−1.0



1.0


0.5


0.0


2.0


1.5


1.0


0.5


0.0



![](../images/source-p25-1.png)

**Figure 10** _Roughness_ _of_ _the_ _reward_ _landscape_ : bin packing (a–c) and DINOv3 pruning (d–f). (a, d): Reward correlation
(Equation (25)) versus behavioral distance. (b, e): Reward correlation versus semantic distance (shaded part denotes

semantic fuzziness _d_ fuzz in Section B.1). (c): Behavioral step size between each proposed program and the current
parent program. (f): Distance moved by the current program over proposals.


(Section 2.2.1), _s_ = 1 and _⟨d⟩_ = _N/_ 2, so



_r_ = _[K]_ [ + 1]




[ + 1]

_,_ _nℓ_ = _[K]_ [ + 1]
_N_ 2



_._ (27)
2



The two ratios answer different questions: _r_ ( _K/N_ in the NK model) sets how fast reward information is
lost per step, while _nℓ_ ( _K_ in the NK model) sets how many effectively independent regions the landscape
contains and how good its local optima are. Landscapes with equal _r_ but different _nℓ_ look equally smooth to
a walker with a fixed step size, but the one with larger _K_ has more worse local optima. In autoresearch the
step size (and hence the analogue of _N_ ) is set by the LLM and the prompt, so the same task can present a
different effective _r_ to different models ( _nℓ_ is also model-dependent, insofar as different models give different
distributions used when computing the correlation function in (25)).


**Results for bin packing and pruning.** We measure these ratios for bin packing and DINOv3 pruning. [10] Within
each experiment, we replace raw rewards with their ranks mapped onto a standard normal distribution, which
makes correlations invariant under monotone reparameterizations of the reward and matches the Gaussian
rewards of the NK model (Equation (6)).


_Correlation_ _lengths._ With the behavioral distance both landscapes are moderately smooth: about two
correlation lengths separate unrelated programs, _nℓ_ = 1 _._ 6–1 _._ 8 in bin packing and 1 _._ 4–2 _._ 5 in pruning, or
_K_ + 1 _≈_ 3–5 by Equation (27) (Figure 10a,d). The correlation falls below 1 _/e_ once two programs differ on
12–15% of their bin-packing decisions or 3–7% of their mask bits. At large distance _ρ_ is strongly negative
because the behavioral distance is informed by the reward: programs that behave very differently are mostly
one good and one bad program.


10Bin packing: Muse Spark 1.3 at medium effort, IID sampling with the Direct and Diversity prompts, and Metropolis proposals
at _T_ = 0 _,_ 0 _._ 2 _, . . .,_ 1. Pruning: Muse Spark 1.3 at high effort, the same IID prompts, and the current programs of Metropolis
walkers at _T_ = 0, 0 _._ 25 and 1, recorded every eight steps.


25

With the semantic distance the landscapes look somewhat rougher: unrelated programs are separated by

_nℓ_ = 2 _._ 7–3 _._ 5 correlation lengths in bin packing ( _K_ + 1 _≈_ 5–7) and 1 _._ 3–1 _._ 9 for pruning Metropolis walkers
( _K_ + 1 _≈_ 3–4) (Figure 10b,e). One note of caution is that the correlation falls below 1 _/e_ only at _d_ sem _≈_ 0 _._ 3 in

bin packing, close to the fuzziness _d_ fuzz of the distance itself, and at _d_ sem _≈_ 0 _._ 5–0 _._ 75 in pruning. Since the
semantic distance is blind to the reward, _ρ_ decays to about zero at large distance and is only weakly negative,
rather than strongly negative as with the behavioral distance.


_Resolution._ Unlike in the NK model, _ρ_ need not tend to 1 at zero distance. In pruning the mask fixes the

reward, so identical masks have identical rewards and the behavioral distance has no fuzziness. In bin packing,
distinct programs with identical choices on all 16 _,_ 000 states correlate 0 _._ 88–0 _._ 97; the residual comes from a
neutral plateau of Best-Fit-like programs whose expected rewards are so close that evaluation noise sets their
ranks (Section D.3). Pruning has a similar plateau: IID Direct programs collapse onto 385 distinct masks,
and nearly identical masks correlate only 0 _._ 43. The semantic distance is fuzzier. In bin packing its correlation
length (0 _._ 29–0 _._ 38) is about equal to _d_ fuzz = 0 _._ 27–0 _._ 31, so its _nℓ_ = 2 _._ 7–3 _._ 5 is resolution-limited (Figure 10b).
In pruning it recovers the Metropolis length scale ( _nℓ_ = 1 _._ 3–1 _._ 9) but misses the structure of IID Diversity
programs, which correlate only _≈_ 0 _._ 1 even at the smallest semantic distance while being smooth in mask
space (Figure 10e).


_Step_ _sizes._ The two tasks differ most in typical distances between proposed programs. A typical bin-packing

proposal changes 12–13% of the decisions, about one correlation length ( _⟨s⟩/ℓ_ _≈_ 1 _._ 0) in behavioral distance at
every temperature and time (Figure 10c), and the measured per-step decorrelation is _r_ = 0 _._ 56–0 _._ 66, compared
with ( _K_ +1) _/N_ _≪_ 1 for a bit flip. Temperature then acts through acceptance rather than step size (Figure 24),
and warm walkers keep returning to the Best-Fit plateau, which holds 45–47% of their current programs at
_T_ _≥_ 0 _._ 6. Pruning proposals, in contrast, are small edits: at _T_ _≥_ 0 _._ 25, where 92–97% of proposals are accepted,
the current program moves only about half a correlation length in eight steps (Figure 10f), and at _T_ = 0
a single accepted step changes a median 0 _._ 5% of the mask (0 _._ 1 _ℓ_ ). Accordingly, _r_ = 0 _._ 03–0 _._ 15, an order of
magnitude below bin packing and closer to the single-bit-flip regime of the NK model. Semantic results for
the other tasks are in Section D.4.


**Interpretation and limitations.** In behavior space both tasks are moderately smooth, like NK landscapes with
_K_ + 1 _≈_ 3–5, with neutral plateaus populated by the model’s prior. What differs is the sampler. Bin-packing
proposals are about one correlation length long, so the effective _K/N_ is of order one: a single proposal
scrambles more than half of the reward information, the opposite regime from the single-bit NK sampler.
Pruning proposals are local edits, so a similar landscape looks smoother to the walker step by step. The
code landscape also departs from the NK model in shape, with a shoulder rather than an exponential decay
of _ρ_ and neutral plateaus, and it has no metric-free definition: the landscape that matters for search is the
one defined by the model’s own moves. The behavioral distances are partly informed by the reward, which
shortens _ℓ_ by construction, and must be designed task by task; the semantic distance is task-agnostic and
independent of the reward, but description noise and blindness to implementation details limit it to idea-level
structure.

### **4 Multiagent autoresearch**


In this section we will focus on _agent_ _cohorts_ : systems of many agents that work on the same task in
parallel and do _not_ communicate with one another. The final solution is simply the best solution out of the
agent population. This is the baseline case for all other multiagent autonomous research systems, including
cooperating teams. Surprisingly, these non-communicating cohorts already exhibit many effects that will be
useful to understand and evaluate teams of communicating agents.


Following our formalization of autoresearch, we fix the task and consider a collection of agents _A_ 1 _, . . ., An_
climbing the landscape in parallel. In the absence of communication, each agent proposes solutions at each
iteration with context generated from its own prior solution trajectory. For a general communicating system
(which we do not consider in this section), the context of each agent at any iteration may depend on prior

traces of all agents.


The system performance is obtained by evaluating all-time best reward _R_ [ˆ] ( _C_ ) over all agents. The main
difference from the single-agent case is that spent compute is growing much faster with time _C_ = _cnt_, where


26

_cn_ = _nc_ : system of _n_ identical agents running in parallel spends compute _n_ times faster. While (averaged)
performance per compute may or may not rival that with a single agent, we expect performance per unit of
time in a well-tuned system to be better than a single agent.


**4.1** **Multiagent NK theory**


The definition of the NK landscape and sampler remains the same as in the single agent case. The main
difference is that we have _n_ independent climbers, each following its own single-bit-flip Monte Carlo sampling.
The main quantities of interest are the best reward as a function of wall-clock time _t_ and compute _C_ = _nct_ .


**The compute-latency tradeoff.** A cohort of _n_ agents spends compute _n_ times faster than a single agent, so it
must be compared with a single agent both at equal compute and at equal wall-clock time. Figure 11 does
both: it shows the cohort-best reward _R_ [ˆ] _n_ against total compute _C_ = _nt_ (a–e) and against wall-clock time _t_
(f–j). For a target reward _Rq_ we then record the _latency_ _tn_, the expected wall-clock time at which an _n_ -agent

cohort first reaches _Rq_, and the _computational_ _cost_ _Cn_ = _n tn_ it spends until then. Plotting _tn_ against _Cn_
(k–o) shows directly how much additional compute must be spent to buy a given reduction in latency. This

latency–compute tradeoff is the central quantity we use to characterize a multiagent system, both here and
for the autoresearch tasks of Section 4.2.


We find that, _provided_ _T_ _is_ _fixed_ _to_ _the_ _optimal_ _temperature_, a single agent is at least as compute-efficient as

a cohort of non-communicating agents for all values of _K_ : the cohort curves in (a–e) never rise above the
single-agent curve, and the computational cost _Cn_ in (u–y) stays at or above _C_ 1 to within about 10%. What
a cohort buys is speed (f–j), and how much speed a unit of compute buys depends on the roughness of the
landscape. On smooth landscapes the returns diminish strongly: at the highest target ( _q_ = 0 _._ 95), 256 agents
reduce the latency only 5 _._ 4-fold at _K_ = 4 ( _tn_ _∝_ _n_ _[−]_ [0] _[.]_ [3] ), while spending 48 times the compute of a single
agent. At _K_ = 64 the same cohort reduces the latency 40-fold for 6 _._ 3 times the compute, and at _K_ = 448 the
latency falls as _t_ 1 _/n_, a perfect speedup at essentially unchanged computational cost. Lower targets parallelize
less: at _K_ = 4 and _q_ = 0 _._ 5, 256 agents reduce the latency only 1 _._ 5-fold. Sequential and parallelizable tasks
are therefore distinguished by the slope of the latency–compute curve, which is steep on smooth landscapes,
where each unit of speedup is expensive, and flat on rugged ones, where speed is nearly free. In Section 4.3
we explain the approximate power laws _tn_ _∝_ _n_ _[−][β]_ and _Cn_ _∝_ _n_ _[α]_ from the distribution of the time at which a
single agent first reaches the target.


**Signatures of ergodicity and glass.** Multiagent NK theory exhibits different behavior depending on the degree
of exploration of individual agents. The qualitative picture is as follows. At low temperatures, each agent
under-explores and performance (as a function of computational cost) of the multiagent system is improved
(compared to a single agent) because additional decoupled agents supply the missing exploration. At larger

temperatures the system explores too much and multiagency has little to no effect. The optimal temperature
_T_ _[⋆]_ ( _C_ ) is right on the boundary between these two regimes. Given how much impact diversity and exploration
have on the performance, it is important to introduce observables that diagnose glassy behavior, especially
the ones that generalize to code optimization.


Glass and ergodicity are strictly defined in the limit of infinite size and time. In glass physics the glass
transition is characterized in terms of replica symmetry breaking (Bouchaud et al., 1997). So what we discuss
here are more finite-size and finite-time numerical signatures. Nonetheless, we will find them useful later and
they do characterize the spirit of glass physics, yet generalize to code optimization. We emphasize that these
observables are inherently multiagent properties.


The ergodic theorem states that all observables are equal to each other in expectation for large values of _n_
and at long times. Best reward is one such observable. So, in the ergodic phase we have at large times



⟨︂



_R_ ˆ _n_ ( _t_ )⟩︂



_≈_



_R_ ˆ( _n · t_ )



for large _t._ (28)



⟩︂



⟨︂



That is, performance of the _n_ -agent system coincides with performance of the single agent system at equal
(and large) values of compute _C_ = _nt_ . In a glassy system this equality is never achieved (or achieved after

exponentially long times).


We emphasize that ergodicity of autoresearch is an extremely strong property. If we have a reason to believe

that autoresearch dynamics is ergodic then we _do_ _not_ expect multiagent system to do better than a single


27

Agent count _n_
Target fraction _q_


**(a)** _K_ = 4

0.80


0.72


0.64


0.56





**(b)** _K_ = 16


0.72


0.64


0.56



**(c)** _K_ = 64


0.65


0.60


0.55


0.50



**(d)** _K_ = 128


0.60


0.56


0.52



**(e)** _K_ = 448


0.56


0.54


0.52



![](../images/source-p28-1.png)

1 2 [8] 2 [16] 2 [24]

Total compute _C_ = _nt_


**(f)**

0.80



![](../images/source-p28-2.png)

1 2 [8] 2 [16] 2 [24]

Total compute _C_ = _nt_


**(g)**



![](../images/source-p28-3.png)

1 2 [8] 2 [16] 2 [24]

Total compute _C_ = _nt_


**(h)**



![](../images/source-p28-4.png)

1 2 [8] 2 [16] 2 [24]

Total compute _C_ = _nt_


**(i)**



![](../images/source-p28-5.png)

1 2 [8] 2 [16] 2 [24]

Total compute _C_ = _nt_


**(j)**



![](../images/source-p28-6.png)

0.60


0.56


0.52


1 2 [8] 2 [16] 2 [24]

Wall-clock time _t_



![](../images/source-p28-7.png)

0.65


0.60


0.55


0.50

1 2 [8] 2 [16] 2 [24]

Wall-clock time _t_



![](../images/source-p28-8.png)

0.56


0.54


0.52


1 2 [8] 2 [16] 2 [24]

Wall-clock time _t_



![](../images/source-p28-9.png)

1 2 [8] 2 [16] 2 [24]

Wall-clock time _t_



0.72


0.64


0.56



![](../images/source-p28-10.png)

0.72


0.64


0.56


1 2 [8] 2 [16] 2 [24]

Wall-clock time _t_



**(k)**

2 [18]


2 [15]


2 [12]


2 [9]


2 [12] 2 [16] 2 [20] 2 [24]

Cost _Cn_ = _n tn_


**(p)**


2 [15]


2 [10]


2 [5]


1

1 4 16 64 256
Agent count _n_


**(u)**

2 [24]

2 [20]

2 [16]

2 [12]


1 4 16 64 256
Agent count _n_



**(l)**
2 [18]


2 [15]


2 [12]


2 [9]


2 [10] 2 [15] 2 [20]

Cost _Cn_ = _n tn_


**(q)**


2 [15]


2 [10]


2 [5]


1

1 4 16 64 256
Agent count _n_


**(v)**


2 [20]


2 [15]


2 [10]


1 4 16 64 256
Agent count _n_



**(m)**


2 [16]


2 [12]


2 [8]


2 [8] 2 [12] 2 [16] 2 [20]

Cost _Cn_ = _n tn_


**(r)**
2 [18]


2 [12]


2 [6]


1


1 4 16 64 256
Agent count _n_


**(w)**


2 [20]


2 [16]


2 [12]


2 [8]


1 4 16 64 256
Agent count _n_



**(n)**
2 [20]


2 [15]


2 [10]


2 [5]


2 [8] 2 [12] 2 [16] 2 [20]

Cost _Cn_ = _n tn_


**(s)**

2 [18]


2 [12]


2 [6]


1


1 4 16 64 256
Agent count _n_


**(x)**

2 [20]


2 [16]


2 [12]


2 [8]


1 4 16 64 256
Agent count _n_



**(o)**


2 [18]


2 [12]


2 [6]


1

2 [8] 2 [12] 2 [16] 2 [20]

Cost _Cn_ = _n tn_


**(t)**

2 [21]


2 [14]


2 [7]


1


1 4 16 64 256
Agent count _n_


**(y)**


2 [20]


2 [16]


2 [12]


2 [8]


1 4 16 64 256
Agent count _n_



![](../images/source-p28-11.png)

![](../images/source-p28-12.png)

![](../images/source-p28-13.png)

![](../images/source-p28-14.png)

![](../images/source-p28-15.png)

![](../images/source-p28-16.png)

![](../images/source-p28-17.png)

![](../images/source-p28-18.png)

![](../images/source-p28-19.png)

![](../images/source-p28-20.png)

![](../images/source-p28-21.png)

![](../images/source-p28-22.png)

![](../images/source-p28-23.png)

![](../images/source-p28-24.png)

![](../images/source-p28-25.png)

**Figure 11** _Multiagent_ _scaling_ _on_ _N_ = 512 _random-partner_ _NK_ _landscapes_ . Columns show different _K_ values. (a–e):
Averaged cohort-best reward _R_ [ˆ] _n_ versus total compute _C_ = _nt_ and (f–j) versus wall-clock time _t_ . Dashed lines mark
the target rewards _Rq_ = _R_ 1(1) + _q_ [ _R_ 1(2 [24] ) _−_ _R_ 1(1)], where _R_ 1 is the single-agent curve. (k–o): Latency _tn_ (expected
wall-clock time at which an _n_ -agent cohort first reaches _Rq_ ) versus computational cost _Cn_ = _ntn_ . (p–t): Latency,
and (u–y): computational cost versus cohort size _n_ . Temperature is optimized at each ( _K, n, t_ ). Error bars (95%
bootstrapped over landscapes) are mostly smaller than the markers.


agent after sufficiently long times. If this is indeed the generic situation (and Figures 11 and 14 support that
in our limited setting and in NK model) then the main role of multiagency is to _accelerate_ the autoresearch,
rather than to find solutions that are unavailable to a single agent system. Figure 12 shows a concrete
low-temperature example where at late times multiagent system outperforms the single agent system precisely
because of ergodicity breaking.


**Aging and memory.** The main signature of glass is trajectory dependence of the current state. It manifests in
two different effects - _aging_ and emergent _memory_ .


28

Team size _n_


1 2 4 8 16 32 64 128 256 512 1024


0.64


0.62


0.60


0.58


0.56


0.54


0.52


0.50



__ = 0.025 (cold) __ [*] = 0.175 (reward-optimal) __ = 0.8 (warm)


**(b)** **Near-zero region**


|Team-best reward|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||
|||||
|||||
|||||
|||||
|||||
|||||
|||||



2 [0] 2 [4] 2 [8] 2 [12] 2 [16] 2 [20] 2 [24]

Total compute _C_ = _n_ ( _t_ + 1)



**(c)** **Optimal team size**

1,024


256


64


16


4


1

2 [0] 2 [4] 2 [8] 2 [12] 2 [16] 2 [20] 2 [24]

Total compute _C_ = _n_ ( _t_ + 1)



**(d)** **Distance from the shared start**





0.5


0.4


0.3


0.2


0.1


0.0



|m pair|= 0.5|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||
|||||||
|||||||
|||||||


2 [0] 2 [4] 2 [8] 2 [12] 2 [16] 2 [20] 2 [24]

Wall-clock time _t_ (steps per agent)






|0.0150<br>0.0125<br>0.0100<br>0.0075 Rn(C)<br>0.0050<br>̂ <br>0.0025<br>0.0000<br>−0.0025<br>28 212 216 220 224<br>Total compute C = n(t + 1)<br>(e) Diversity between seeds<br>0.5<br>0.4 j/N<br><<br>0.3 t)⟩ i<br>xj<br>0.2 ⟨d(xi t,<br>0.1<br>0.0<br>20 24 28 212 216 220 224<br>Wall-clock time t (steps per agent)|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|28<br>212<br>216<br>220<br>224<br>Total compute_C_ =_ n_(_t_ + 1)<br>−0.0025<br>0.0000<br>0.0025<br>0.0050<br>0.0075<br>0.0100<br>0.0125<br>0.0150<br>_Rn_(_C_)<br>20<br>24<br>28<br>212<br>216<br>220<br>224<br>Wall-clock time_t_ (steps per agent)<br>0.0<br>0.1<br>0.2<br>0.3<br>0.4<br>0.5<br>⟨_d_(_xi_<br>_t_, _xj_<br>_t_)⟩_i_ <_ j_/_N_<br>**(e)**<br>**Diversity between seeds**|||||||
|28<br>212<br>216<br>220<br>224<br>Total compute_C_ =_ n_(_t_ + 1)<br>−0.0025<br>0.0000<br>0.0025<br>0.0050<br>0.0075<br>0.0100<br>0.0125<br>0.0150<br>_Rn_(_C_)<br>20<br>24<br>28<br>212<br>216<br>220<br>224<br>Wall-clock time_t_ (steps per agent)<br>0.0<br>0.1<br>0.2<br>0.3<br>0.4<br>0.5<br>⟨_d_(_xi_<br>_t_, _xj_<br>_t_)⟩_i_ <_ j_/_N_<br>**(e)**<br>**Diversity between seeds**|||||||
|28<br>212<br>216<br>220<br>224<br>Total compute_C_ =_ n_(_t_ + 1)<br>−0.0025<br>0.0000<br>0.0025<br>0.0050<br>0.0075<br>0.0100<br>0.0125<br>0.0150<br>_Rn_(_C_)<br>20<br>24<br>28<br>212<br>216<br>220<br>224<br>Wall-clock time_t_ (steps per agent)<br>0.0<br>0.1<br>0.2<br>0.3<br>0.4<br>0.5<br>⟨_d_(_xi_<br>_t_, _xj_<br>_t_)⟩_i_ <_ j_/_N_<br>**(e)**<br>**Diversity between seeds**|||||||
|28<br>212<br>216<br>220<br>224<br>Total compute_C_ =_ n_(_t_ + 1)<br>−0.0025<br>0.0000<br>0.0025<br>0.0050<br>0.0075<br>0.0100<br>0.0125<br>0.0150<br>_Rn_(_C_)<br>20<br>24<br>28<br>212<br>216<br>220<br>224<br>Wall-clock time_t_ (steps per agent)<br>0.0<br>0.1<br>0.2<br>0.3<br>0.4<br>0.5<br>⟨_d_(_xi_<br>_t_, _xj_<br>_t_)⟩_i_ <_ j_/_N_<br>**(e)**<br>**Diversity between seeds**|||||||
|28<br>212<br>216<br>220<br>224<br>Total compute_C_ =_ n_(_t_ + 1)<br>−0.0025<br>0.0000<br>0.0025<br>0.0050<br>0.0075<br>0.0100<br>0.0125<br>0.0150<br>_Rn_(_C_)<br>20<br>24<br>28<br>212<br>216<br>220<br>224<br>Wall-clock time_t_ (steps per agent)<br>0.0<br>0.1<br>0.2<br>0.3<br>0.4<br>0.5<br>⟨_d_(_xi_<br>_t_, _xj_<br>_t_)⟩_i_ <_ j_/_N_<br>**(e)**<br>**Diversity between seeds**|||||||
|28<br>212<br>216<br>220<br>224<br>Total compute_C_ =_ n_(_t_ + 1)<br>−0.0025<br>0.0000<br>0.0025<br>0.0050<br>0.0075<br>0.0100<br>0.0125<br>0.0150<br>_Rn_(_C_)<br>20<br>24<br>28<br>212<br>216<br>220<br>224<br>Wall-clock time_t_ (steps per agent)<br>0.0<br>0.1<br>0.2<br>0.3<br>0.4<br>0.5<br>⟨_d_(_xi_<br>_t_, _xj_<br>_t_)⟩_i_ <_ j_/_N_<br>**(e)**<br>**Diversity between seeds**|||||||
|28<br>212<br>216<br>220<br>224<br>Total compute_C_ =_ n_(_t_ + 1)<br>−0.0025<br>0.0000<br>0.0025<br>0.0050<br>0.0075<br>0.0100<br>0.0125<br>0.0150<br>_Rn_(_C_)<br>20<br>24<br>28<br>212<br>216<br>220<br>224<br>Wall-clock time_t_ (steps per agent)<br>0.0<br>0.1<br>0.2<br>0.3<br>0.4<br>0.5<br>⟨_d_(_xi_<br>_t_, _xj_<br>_t_)⟩_i_ <_ j_/_N_<br>**(e)**<br>**Diversity between seeds**|||||||
|28<br>212<br>216<br>220<br>224<br>Total compute_C_ =_ n_(_t_ + 1)<br>−0.0025<br>0.0000<br>0.0025<br>0.0050<br>0.0075<br>0.0100<br>0.0125<br>0.0150<br>_Rn_(_C_)<br>20<br>24<br>28<br>212<br>216<br>220<br>224<br>Wall-clock time_t_ (steps per agent)<br>0.0<br>0.1<br>0.2<br>0.3<br>0.4<br>0.5<br>⟨_d_(_xi_<br>_t_, _xj_<br>_t_)⟩_i_ <_ j_/_N_<br>**(e)**<br>**Diversity between seeds**|||||||



![](../images/source-p29-1.png)

**Figure 12** Multiagent dynamics in the _N_ = 512, _K_ = 64 NK model at low temperature, _θ_ = 0 _._ 025. In (a–c) colors
denote cohort size _n_ . (a) Averaged cohort-best reward _R_ [ˆ] _n_ versus total compute _C_ = _n_ ( _t_ + 1). (b) Near-zero region
of the equal-compute gap ∆ _R_ [ˆ] _n_ ( _C_ ) = _R_ [ˆ] _n_ ( _C_ ) _−_ _R_ [ˆ] 1( _C_ ). (c) Cohort size _n_ _[⋆]_ ( _C_ ) that maximizes mean reward at each
compute. (d) Mean Hamming distance from the shared start state, _d_ ( _xt, x_ 0) _/N_, and (e) mean pairwise Hamming
distance between walkers at the same time, versus wall-clock time _t_, at _θ_ = 0 _._ 025 (cold), the reward-optimal _θ_ _[∗]_ = 0 _._ 175
and _θ_ = 0 _._ 8 (warm), colored by temperature as in Figure 2; the dashed line marks 0 _._ 5, the distance between unrelated
random states. Panels (d, e) average 1024 walkers in each of 16 landscapes; bands (one standard error across landscapes)
are thinner than the lines.


Armed with the notion of distance we can compare individual agents to themselves and to each other at
different times. In the glass phase agents retain their identity for a long time (memory) and their dynamics
slows down with time (aging). To characterize these effects we introduce the following observables standard
in the glass physics (but slightly adjusted for autoresearch). First, we define the distance between past and
future versions of the same agent



_D_ self( _tw, tw_ + _t_ ) = [1]

_n_



_n_
∑︂


_i_ =1



_d_ ( _xi_ ( _tw_ ) _, xi_ ( _tw_ + _t_ )) _._ (29)



The quantity _D_ self( _tw, tw_ + _t_ ) tells us how much each agent’s solutions (on average) differ after a time lag _t_
after waiting time _tw_ . We plotted this quantity already, see Figure 8. When _tw_ = 0 we measure the distance
from the initial solution (that is a random state in NK model case). Furthermore we can use _any_ notion of
distance. This alone is not sufficient to define glass, because we need to compare this quantity to how different
agents differ from each other. Thus we define



1
_D_ cross( _tw, tw_ + _t_ ) =
_n_ ( _n −_ 1)



_n_
∑︂


_i_ = _j_



_d_ ( _xi_ ( _tw_ ) _, xj_ ( _tw_ + _t_ )) _._ (30)



With these two quantities at hand we define the agent-identity memory (AIM)


_M_ ( _tw, tw_ + _t_ ) = _[D]_ [cross][(] _[t][w][, t][w]_ [ +] _[ t]_ [)] _[ −]_ _[D]_ [self][(] _[t][w][, t][w]_ [ +] _[ t]_ [)] _._ (31)

_D_ cross( _tw, tw_ + _t_ )


29

semantic (Hamming) distance behavioral distance _M_ = 1/2 __ 1/2 _[s]_ [: first ] _[M]_ [ = 1/2 crossing]



**(a)** _tw_ = 256

1.0


0.5



**(b)** _tw_ = 65,536



**(c)** _tw_ = 16,777,216

















0.0

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|||_b_<br>1/2 = 109<br>_s_<br>1/2 = non|e||||
||||||||
||||||||



**(d)**

1.0


0.5


0.0

|Col1|Col2|Col3|Col4||<br>b = 40<br>1/2<br>s = 759<br>1/2|Col7|
|---|---|---|---|---|---|---|
||||||||
||||||||
||||||||



**(g)**

1.0


0.5


0.0






|Col1|Col2|Col3|Col4|Col5|Col6|Col7|
|---|---|---|---|---|---|---|
|||_b_<br>1/2 = 1.5<br>_s_<br>1/2 = no|× 107<br> ne||||
||||||||
||||||||


|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||_b_<br>1/2 = none<br>_s_<br>1/2 = none||||
|||||||
|||||||



2 [0] 2 [5] 2 [10] 2 [15] 2 [20] 2 [25]

Wall-clock lag __ + 1



2 [0] 2 [5] 2 [10] 2 [15] 2 [20] 2 [25]

Wall-clock lag __ + 1



2 [0] 2 [5] 2 [10] 2 [15] 2 [20] 2 [25]

Wall-clock lag __ + 1




















|Col1|Col2|Col3|Col4|<br><br>s<br>1/2|b = 130<br>1/2<br>= 11,407|Col7|
|---|---|---|---|---|---|---|
||||||||
||||||||
||||||||


|Col1|Col2|Col3|<br><br>s<br>1/2|b = 142<br>1/2<br>= 13,117|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||



2 [0] 2 [5] 2 [10] 2 [15] 2 [20] 2 [25]

Wall-clock lag __ + 1



**(e)**


**(h)**



2 [0] 2 [5] 2 [10] 2 [15] 2 [20] 2 [25]

Wall-clock lag __ + 1



**(f)**


**(i)**



2 [0] 2 [5] 2 [10] 2 [15] 2 [20] 2 [25]

Wall-clock lag __ + 1




















|Col1|Col2|Col3|Col4|Col5|<br>b = 9<br> 1/2<br>s = 90<br>1/2|Col7|
|---|---|---|---|---|---|---|
||||||||
||||||||
||||||||


|Col1|Col2|Col3|Col4|Col5|<br>b = 9<br> 1/2<br>s = 93<br>1/2|Col7|
|---|---|---|---|---|---|---|
||||||||
||||||||
||||||||


|Col1|Col2|Col3|Col4|<br>b = 9<br> 1/2<br>s = 94<br>1/2|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||



2 [0] 2 [5] 2 [10] 2 [15] 2 [20] 2 [25]

Wall-clock lag __ + 1



2 [0] 2 [5] 2 [10] 2 [15] 2 [20] 2 [25]

Wall-clock lag __ + 1



2 [0] 2 [5] 2 [10] 2 [15] 2 [20] 2 [25]

Wall-clock lag __ + 1



**Figure 13** Two-time incumbent memory _M_ ( _tw, tw_ + _τ_ ) (Equation (31)) of the _N_ = 128, _K_ = 8 NK model; rows:
temperature _θ_, columns: waiting time _tw_ . Solid: semantic (Hamming) distance, 95% band over 9 landscapes; dashed
gray: behavioral distance (Equation (22)). Dotted lines and labels: first _M_ = 1 _/_ 2 crossing, _τ_ 1 _[s]_ _/_ 2 [(semantic)] [and] _[τ][ b]_ 1 _/_ 2

(behavioral).


Since _D_ self( _tw, tw_ ) = 0, we have _M_ ( _tw, tw_ ) = 1 for every _tw_, and _M_ _→_ 0 when agents forget their identities,
i.e., when an agent is no closer to its own past than to the past of other agents. This is a normalized “program”
autocorrelation function. Conventionally we define relaxation time _τr_ as the smallest value of _τr_ such that


_M_ ( _tw, tw_ + _τr_ ) = 2 _[−]_ [1] _,_ (32)


In ergodic systems, AIM _M_ ( _tw, tw_ + _t_ ) rapidly reaches 0 and the shape of the curve does not depend on
_tw_ (because the system forgets its past rapidly). Consequently, the relaxation time is independent of _tw_ .
In a glassy system we have one of two possibilities. First, if dynamics is really slow _M_ ( _tw, tw_ + _t_ ) never
reaches 0. In this case relaxation time is not defined (or exponentially large). This is _freezing_ - agents have
permanent (or exponentially long) memory. If _M_ ( _tw, tw_ + _t_ ) reaches 0, we check whether relaxation time
_τr_ depends on _tw_ . At short waiting times, when agents that started from a shared state are still spreading
apart, _D_ cross( _tw, tw_ + _t_ ) itself grows with _t_ and lowers _M_ in addition to genuine forgetting; in the NK model
this makes _τr_ only about twice _tw_ for _tw_ _≤_ 16 at every temperature and shortens it by about a quarter at
_tw_ = 256, _θ_ = 0 _._ 225 (see Figure 13). We find that (at least in the NK model) these behaviors do not depend
qualitatively on whether we use semantic or behavioral distance.


**4.2** **Multiagent code optimization**


We now apply the same analysis to cohorts of independent Metropolis agents on five of the autoresearch tasks

of Section C, with time measured in steps and the cohort reward again the best reward found by any of its
agents.


30

Agent count _n_
_n_ = 1 _n_ = 2 _n_ = 4 _n_ = 8 _n_ = 16 _n_ = 32 IID best of _C_ target _Rq_





**(a)** **Bin packing**



**(d)** **Pruning**


−2.4


−3.2


−4.0


1 2 [4] 2 [8] 2 [12]

Steps _C_ = _nt_

**(i)**


−2.4


−3.2


−4.0


1 2 [3] 2 [6] 2 [9]

Wall-clock time _t_

**(n)**
2 [9]


2 [6]


2 [3]


1

2 [3] 2 [6] 2 [9]

Cost _Cn_ = _n tn_

**(s)**
2 [9]


2 [6]


2 [3]


1

1 2 4 8 16 32
Agent count _n_

**(x)**


2 [9]


2 [6]


2 [3]


1 2 4 8 16 32
Agent count _n_



**(e)** **Function min.**
0.0


−1.5


−3.0



Target fraction

**(b)** **Matmul**


0.5


0.0


−0.5



−3


−4


−5





![](../images/source-p31-1.png)

1 2 [4] 2 [8] 2 [12]

Steps _C_ = _nt_



**(c)** **Circle packing**


1.08

1.05

1.02

0.99

|Col1|Col2|Col3|
|---|---|---|
||||
||||
||||
|24<br>8<br>12|24<br>8<br>12|24<br>8<br>12|



Steps _C_ = _nt_

**(h)**


1.08

1.05

1.02

0.99

1 2 [3] 2 [6] 2 [9]

Wall-clock time _t_

**(m)**


2 [6]

2 [4]

2 [2]


1

1 2 [2] 2 [4] 2 [6]

Cost _Cn_ = _n tn_

**(r)**


2 [6]

2 [4]

2 [2]


1

1 2 4 8 16 32
Agent count _n_

**(w)**


2 [6]
2 [4]
2 [2]

1

1 2 4 8 16 32
Agent count _n_



−4.5



−3


−4


−5





**(j)**
0.0


−1.5


−3.0


|q = 0.95|Col2|
|---|---|
|<br>~~_q_ = 0.7~~<br>||
|~~_q_ = 0.5~~||
|~~_q_ = 0.5~~||
|1<br>24<br>28<br>212<br>Steps_C_ =_ nt_<br>_q_ = 0.95<br>**)**||
|~~_q_ = 0.5~~<br>~~_q_ = 0.7~~||
|~~_q_ = 0.5~~<br>~~_q_ = 0.7~~||
|||
|||



![](../images/source-p31-2.png)

1 2 [3] 2 [6] 2 [9]

Wall-clock time _t_



1 2 [3] 2 [6] 2 [9]

Wall-clock time _t_

**(k)**

2 [9]


2 [6]


2 [3]


1

2 [4] 2 [6] 2 [8] 2 [10]

Cost _Cn_ = _n tn_

**(p)**

2 [9]


2 [6]


2 [3]


1

1 2 4 8 16 32
Agent count _n_

**(u)**

2 [10]

2 [8]

2 [6]

2 [4]


1 2 4 8 16 32
Agent count _n_



![](../images/source-p31-3.png)

1 2 [4] 2 [8] 2 [12]

Steps _C_ = _nt_

**(g)**


0.5


0.0


−0.5


1 2 [3] 2 [6] 2 [9]

Wall-clock time _t_

**(l)**


2 [4]


2 [2]


2 [2] 2 [4] 2 [6]

Cost _Cn_ = _n tn_

**(q)**


2 [4]


2 [2]


1 2 4 8 16 32
Agent count _n_

**(v)**
2 [6]


2 [4]


2 [2]


1 2 4 8 16 32
Agent count _n_



−4.5



**(o)**
2 [9]


2 [6]


2 [3]


1


**(t)**
2 [9]


2 [6]


2 [3]


1


2 [8]

2 [6]

2 [4]



![](../images/source-p31-4.png)

2 [4] 2 [6] 2 [8] 2 [10]

Cost _Cn_ = _n tn_


1 2 4 8 16 32
Agent count _n_


1 2 4 8 16 32
Agent count _n_



![](../images/source-p31-5.png)

![](../images/source-p31-6.png)

![](../images/source-p31-7.png)

![](../images/source-p31-8.png)

![](../images/source-p31-9.png)

![](../images/source-p31-10.png)

![](../images/source-p31-11.png)

![](../images/source-p31-12.png)

![](../images/source-p31-13.png)

![](../images/source-p31-14.png)

![](../images/source-p31-15.png)

![](../images/source-p31-16.png)

![](../images/source-p31-17.png)

![](../images/source-p31-18.png)

![](../images/source-p31-19.png)

![](../images/source-p31-20.png)

![](../images/source-p31-21.png)

![](../images/source-p31-22.png)

**Figure 14** _Multiagent_ _scaling_ _of_ _independent_ _Metropolis_ _agents_ _on_ _autoresearch_ _tasks._ In the format of Figure 11: bin
packing and function minimization with Muse Spark 1.3 (medium effort), square matrix multiplication and circle
packing with GPT-6 Luna (high), and DINOv3 pruning with Muse Spark 1.3 (high). (a–e) Averaged cohort-best
reward _R_ [ˆ] _n_ versus total steps _C_ = _nt_ ; the solid black curve is the expected best of _C_ Direct IID responses. (f–j) The
same reward versus wall-clock time _t_ . Dashed lines mark the target rewards _Rq_ = _R_ 1(1) + _q_ [ _R_ 1( _H_ ) _−_ _R_ 1(1)], with _H_
the common horizon. (k–o) Latency _tn_ versus computational cost _Cn_ = _n tn_, (p–t) latency versus cohort size _n_ and
(u–y) computational cost versus _n_ . Colors denote _n_ and marker shapes the target fraction _q_ . Each curve is maximized

over temperature at each ( _n, t_ ), and error bars in (k–y) are 95% bootstrap intervals over walkers.


**The compute-latency tradeoff.** Figure 14 is the autoresearch analogue of Figure 11. At a fixed number of total
steps (a–e), larger cohorts lag during the initial rise and their curves then nearly collapse onto the single-agent
curve, whereas at fixed wall-clock time (f–j) independent agents consistently raise the reward frontier. The
latency–compute plots (k–o) quantify this tradeoff. At the highest target ( _q_ = 0 _._ 95), 32 agents reduce the
latency from 480 to 13 steps in bin packing (38-fold), from 91 to 2 in circle packing (48-fold) and from 497
to 7 in function minimization (70-fold), while spending no more total compute than a single agent (0 _._ 84,


31

2


1


1/2


1/4









autoresearch tasks
NK, _K_ = 2


NK, _K_ = 8


NK, _K_ = 32


NK, _K_ = 64


NK, _K_ = 128


NK, _K_ = 224


NK, _m_ -bit proposals









|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|||circle packing||matrix<br>multiplication|matrix<br>multiplication|bin packing<br>function<br>minimization|_m_ = 64|
|||circle packing||||||
|||circle packing||||||
|||circle packing||||||
||prun|fr<br>ing|fr<br>ing|ee parallelism|ee parallelism|_m_ = 28|_m_ = 85<br>_m_ = 20<br>~~_m_ = 8~~|
|||||||||
|||_m_ = 16<br>_m_ = 3|_m_ = 16<br>_m_ = 3|_m_ <br>_m_ = 12|_m_ <br>_m_ = 12|= 40||
|_m_ = 4<br>_m_ = 4|_m_ = 4<br>_m_ = 4|||||||


0 0.2 0.4 0.6 0.8 1
Per-step decorrelation _r_


**Figure 15** Cohort compute efficiency of eight independent agents, _C_ 1 _/C_ 8, at the highest target reward of Figure 14
( _q_ = 0 _._ 95), against the per-step decorrelation _r_ (Section 3.2.2). Stars: the autoresearch arms of Figure 14, with _r_

measured over the same horizon at the temperatures selected there, and 95% bootstrap intervals over walkers. Matrix
multiplication’s eight-agent cohort reaches the target within two proposals, so it is excluded from the fit. Colored:
NK landscapes (Equation (5)) with temperature optimized at each ( _n, t_ ) as in Figure 11 and the _m_ -bit flip variant
( _m_ _≥_ 2). Dashed lines: least-squares fits of log _C_ 1 _/C_ 8 linear in _r_ to the tasks (black) and to the NK points (gray).

Dotted: _C_ 1 _/C_ 8 = 1.


0 _._ 67 and 0 _._ 45 times _C_ 1, respectively). Pruning parallelizes much less well: 32 agents reduce the latency only
7 _._ 5-fold (179 to 24 steps) at 4 _._ 3 times the compute. In matrix multiplication, cohorts of eight or more agents
reach even the highest target within about two steps, so the latency is set by the minimum time of a single
proposal, and further agents only add computational cost (2 _._ 6 times _C_ 1 at _n_ = 32).


In the NK model, extra agents buy latency at little extra compute only when each step discards most of the
reward information, that is, when the per-step decorrelation _r_ of Section 3.2.2 is close to one. With single-bit
moves this requires _K_ close to _N_ (Figure 11). Proposals that flip many bits at once reach the same regime on
smooth landscapes: the compute efficiency of NK cohorts follows a single curve in _r_, whatever the combination
of _K_ and step size (Figure 15). For the autoresearch tasks we measure _r_ directly from rewards, as one minus
the rank correlation between the current program and the proposal made from it (Section D.2), so no distance
between programs is needed. The tasks follow the same trend. To reach the highest target of Figure 14, eight
pruning agents ( _r_ _≈_ 0 _._ 15) need 1 _._ 5 times the compute of a single agent, while eight function-minimization
agents ( _r_ _≈_ 0 _._ 82) need only 0 _._ 6 times. The dependence on _r_ is similar for the tasks and for NK, but the
tasks lie about a factor 3 higher, and three of the four exceed _C_ 1 _/C_ 8 = 1 (within wide intervals [11] ), which NK
cohorts reach only near _r_ _≈_ 0 _._ 9. An efficiency above one requires single runs that differ widely in how long
they take, so that the fastest of several agents saves more compute than the extra agents spend (the case
_k_ _<_ 1 of Section 4.3). In bin packing and function minimization about a fifth of single walkers never reach the
_q_ = 0 _._ 95 target within the horizon, whereas NK walkers on landscapes with _N_ = 256 sites progress at similar
rates. The per-step decorrelation therefore orders the tasks by how cheaply they parallelize, while the spread
of single-run times sets the overall gain. Matrix multiplication (white star) is excluded from this comparison:
its eight-agent cohorts reach even the highest target within two proposals, so their computational cost is set
by the minimum latency of one proposal rather than by the landscape.


11Error bars in Figure 15 are 95% bootstrap intervals over walkers: we resample the 32 walkers at each temperature with
replacement (walkers rather than steps, since steps within a walker are correlated), recompute the quantity, and take the 2 _._ 5th
and 97 _._ 5th percentiles over replicates. For _C_ 1 _/C_ 8 (1 _,_ 000 replicates, as in Figure 14), each replicate re-optimizes the temperature
and evaluates _C_ 1 and _C_ 8 on the same resampled walkers, with the target held fixed. For _r_ (300 replicates), the average over
temperatures uses fixed weights, the frequencies with which Figure 14 selects each temperature for _n ≤_ 16. The intervals therefore
reflect only the finite number of walkers, not the choice of model, horizon or target. NK points average 3 landscapes and 1 _,_ 024
walkers per temperature and are shown without error bars.


32

semantic distance behavioral distance _M_ = 1/2 __ 1/2 _[s]_ [: first ] _[M]_ [ = 1/2 crossing]



1.0







0.5


0.0


**(d)**

1.0


0.5


0.0


**(g)**

1.0


0.5


0.0








|Col1|tw = 128|Col3|
|---|---|---|
||||
|_b_<br>1/2 = 132<br>_s_<br>1/2 = 122|||
||||


|Col1|tw = 256|Col3|
|---|---|---|
||||
|_b_<br>1/2 = 184<br>_s_<br>1/2 = 114|||
||||


|Col1|tw = 512|
|---|---|
|||
|_b_<br>1/2 = 157<br>_s_<br>1/2 = 99||
|||



2 [0] 2 [3] 2 [6] 2 [9]

Wall-clock lag __ + 1



2 [0] 2 [3] 2 [6] 2 [9]

Wall-clock lag __ + 1



2 [0] 2 [3] 2 [6] 2 [9]

Wall-clock lag __ + 1





**(e)**


**(h)**











**(f)**


**(i)**






|Col1|b<br>1 s/2<br>1/2|= 25<br>= 10|
|---|---|---|
||||
||||


|Col1|Col2|b<br>1 s/<br>1/|2 = 39<br>2 = 13|
|---|---|---|---|
|||||
|||||


|Col1|Col2|b<br>1 s/2<br>1/|
|---|---|---|
||||
||||



2 [0] 2 [3] 2 [6] 2 [9]

Wall-clock lag __ + 1



2 [0] 2 [3] 2 [6] 2 [9]

Wall-clock lag __ + 1



2 [0] 2 [3] 2 [6] 2 [9]

Wall-clock lag __ + 1








|Col1|b<br>1<br>s<br>1|/2 < 8<br>/2 < 8|
|---|---|---|
||||
||||


|Col1|<br>|b 1/2 < 8<br>s 1/2 < 8|
|---|---|---|
||||
||||


|Col1|b<br>1<br>s<br>1|
|---|---|
|||
|||



2 [0] 2 [3] 2 [6] 2 [9]

Wall-clock lag __ + 1



2 [0] 2 [3] 2 [6] 2 [9]

Wall-clock lag __ + 1



2 [0] 2 [3] 2 [6] 2 [9]

Wall-clock lag __ + 1



**Figure16** _Two-time memory_ _M_ ( _tw, tw_ + _τ_ ) (Equation (31)) of Muse Spark 1.3 (low effort) bin-packing Metropolis walkers.
Rows represent temperature _T_ and columns represent waiting time _tw_ . Solid line: semantic distance (Equation (39)),
95% band over 32 walkers. Dashed line: behavioral distance (Equation (23)). Dotted lines represent semantic _τ_ 1 _/_ 2.


**Signatures of ergodicity and glass.** The ergodicity test of Section 4.1 compares the cohort with a single agent
at equal and large compute. In all five tasks the cohort curves in Figure 14(a–e) approach the single-agent
curve at large _C_, as expected for ergodic dynamics at the temperatures selected there. Within our horizons,
independent agents therefore mainly accelerate autoresearch rather than reach rewards that a single agent
cannot.


**Aging and memory.** Figure 16 shows the two-time memory _M_ ( _tw, tw_ + _τ_ ) (Equation (31)) of bin-packing
Metropolis walkers (Muse Spark 1.3, low effort), measured with both the semantic and the behavioral distance.
The picture parallels the NK model (Figure 13). At _T_ = 0, walkers remember their earlier programs for a long
time: _M_ falls to 1 _/_ 2 only after _τ_ 1 _/_ 2 _≈_ 100–180 steps and still retains 0 _._ 15–0 _._ 34 at the end of the horizon. At
_T_ = 0 _._ 2 the memory halves within 10–40 steps and is essentially gone after a few hundred, and at _T_ = 0 _._ 8 it
halves within the first eight steps. The two distances agree qualitatively. The behavioral _τ_ 1 _/_ 2 is systematically
longer (at _T_ = 0 _._ 2, 25–39 steps against 10–13 for the semantic distance), since a walker’s choices on the probe
states can stay the same while the descriptions of its programs change. Within our horizon the bin-packing
walkers show no clear aging: at _T_ = 0 the semantic _τ_ 1 _/_ 2 does not grow with _tw_ . DINOv3 pruning walkers, for
which the behavioral distance is the normalized Hamming distance between pruning masks (Equation (24)),
show both effects more strongly (Figure 39). Cold walkers keep their memory for hundreds of steps, and at
_tw_ = 512 often never fall below _M_ = 1 _/_ 2 within the horizon. They also forget more slowly the longer they
have been running, with _τ_ 1 _/_ 2 growing from 113 to 393 steps between _tw_ = 128 and 512 at _T_ = 1 _/_ 16 (GPT-6
Luna, high effort), while walkers at _T_ = 1 forget within 4–16 steps. A walker that remembers its starting
point for hundreds of steps explores only a neighborhood of where it started, which is precisely the regime in
which independent agents started elsewhere can supply the missing exploration.


**4.3** **Scaling laws for multiagent compute and latency**


**Cohort of independent agents.** Consider fixing a task (either in the NK model or in autoresearch), a target
reward _R_, and an agent policy (initialization and step rules). Let _F_ ( _t_ ; _R_ ) be the probability that a single
agent has reached _R_ by time _t_ . A cohort of _n_ independent agents has not reached _R_ only if none of its agents


33

has, so the random time _τn_ at which any of its agents first reaches _R_ obeys


Pr( _τn_ _> t | R_ ) = [1 _−_ _F_ ( _t_ ; _R_ )] _[n]_ _._ (33)


The first-hit distribution of a single agent therefore predicts the whole distribution of _τn_ . We denote by
_tn_ ( _R_ ) = E _τn_ and _Cn_ ( _R_ ) the expected latency and computational cost to reach _R_ with _n_ agents. We compare
a cohort with a single agent through the (cohort) compute efficiency CE _n_ = _C_ 1 _/Cn_ (larger is better) and the
time fraction TF _n_ = _tn/t_ 1 (smaller is better).


**Why power laws appear.** Following our notation above, because each run makes different random proposals,
the compute _X_ 1 needed to reach _R_ varies between runs. Its average is the single-agent computational cost
_C_ 1( _R_ ) = E _X_ 1. We separately denote by _c_ 0( _R_ ) _>_ 0 the smallest possible computational cost of reaching _R_ .


To predict the fastest run, we model the probability of success close to this floor. Let’s also assume for now
(see Figure 17 and Section G) that the probability of reaching _R_ within a small extra computational budget _c_



is



_p_ ( _c_ ) = Pr( _X_ 1 _≤_ _c_ 0 + _c_ ) _≃_ _ac_ _[k]_ _∧_ 1 _,_ (34)



with some task and agent dependent _a >_ 0 and _k_ _>_ 0. The parameters describe the frequency of unusually
fast runs. If _X_ min _,n_ is the smallest computational cost among _n_ independent runs, all _n_ runs must fail within
_c_ 0 + _c_ for their minimum to exceed that computational budget, so


Pr( _X_ min _,n_ _> c_ 0 + _c_ ) = [1 _−_ _p_ ( _c_ )] _[n]_ _≃_ _e_ _[−][nac][k]_ _._ (35)


The cohort has an appreciable chance of success when _np_ ( _c_ ) is of order one, which gives a typical extra
computational budget _cn_ _∼_ ( _an_ ) _[−]_ [1] _[/k]_ . Thus a larger cohort finds a run closer to the minimum possible
computational cost.


The general form _e_ _[−]_ [(] _[x/λ]_ [)] _[k]_ ( _λ_ = ( _an_ ) _[−]_ [1] _[/k]_ ) is also referred to as the survival function of a Weibull distribution:
it is the probability that the extra computational cost exceeds _x_, with _k_ its shape and _λ_ its scale (we refer
readers to Rinne (2008) for background on the Weibull distribution, and to de Haan and Ferreira (2006)
for the extreme-value theory). The rescaled minimum thus approaches a Weibull law as _n_ grows under the
assumed behavior near the floor _c_ 0 (this holds true for small _x_ even if single-agent is not Weibull). At a
constant compute rate, the smaller extra computational budget shortens latency for multiagents, but the
cohort still pays the floor for every agent.


Approximately, we write the compute a single agent needs to reach _R_ explicitly as _X_ 1 = _c_ 0(1 + _rWk_ ), where
_Wk_ is a Weibull random variable scaled to E _Wk_ = 1. The mean excess in units of the floor is _r_ = ( _C_ 1 _−_ _c_ 0) _/c_ 0,
so the average single-agent computational cost is _C_ 1 = _c_ 0(1 + _r_ ). For this explicit distribution, the mean of
the smallest of _n_ copies of _Wk_ is _n_ _[−]_ [1] _[/k]_ . With a constant per-agent compute rate _c_, eventual success and no
additional overhead from parallel execution, the expected total cohort computational cost and latency are



1 + _rn_ _[−]_ [1] _[/k]_ [)︁] _,_ _tn_ = _[c]_ [0]

_c_



(︁



1 + _rn_ _[−]_ [1] _[/k]_ [)︁] _._ (36)



_Cn_ = _nc_ 0



(︁



While the excess dominates the floor, 1 _≪_ _n ≪_ _r_ _[k]_, computational cost and latency are power laws,


_Cn_ _∝_ _n_ _[α]_ _,_ _tn_ _∝_ _n_ _[−][β]_


with _α_ = 1 _−_ 1 _/k_ and _β_ = 1 _/k_ . At larger _n_, the floor dominates the final computational cost, so latency
approaches _c_ 0 _/c_ while computational cost grows in proportion to _n_ (measured as CE _n_ in Figure 69).


As an important remark, we note that this power law focuses on large _n_ . In such cases _c_ need not be large:
we only need _p_ ( _c_ ) _∈_ Ω( _n_ _[−]_ [1] ) for a large cohort to succeed with high probability. Therefore, although (34) does
not hold unconditionally on the NK model, the fit up until _F_ = 0 _._ 1 is remarkably faithful, which suffices to
support our analysis afterwards.


**The shape** _k_ **and compute gains.** The shape _k_ measures how much probability lies near the fastest successful
runs. A smaller _k_ means a wider distribution and a larger gain from taking the fastest of several runs. It
critically depends on the hill-climbing agent policy and should not be confused with the NK parameter _K_ .
See also Appendix G for a more detailed exposition on the NK model example and its limits.


34

**(a)**

1


2 [−4]


2 [−8]


2 [−12]



![](../images/source-p35-1.png)



|K|= 16|
|---|---|
|||
|||
|_k_:|2.04 1.93|


2 [11] 2 [14] 2 [17] 2 [20]

Steps _t_

|Col1|Col2|
|---|---|
|~~_k_:~~<br>|~~0.91~~<br>~~0.8~~<br>Muse Spar|
|||



2 16 128 1,024
Steps _t_


8 64 512
Steps _t_



![](../images/source-p35-2.png)

2 [8] 2 [11] 2 [14] 2 [17] 2 [20]

Steps _t_


2 16 128 1,024
Steps _t_


8 64 512
Steps _t_



![](../images/source-p35-3.png)

2 [8] 2 [12] 2 [16] 2 [20]

Steps _t_


2 16 128 1,024
Steps _t_


8 64 512
Steps _t_



**(c)**
1


2 [−4]


2 [−8]


2 [−12]


**(g)**
1


2 [−3]


2 [−6]


2 [−9]


**(k)**
1


2 [−3]


2 [−6]


2 [−9]



**(d)**
1


2 [−4]


2 [−8]


2 [−12]


**(h)**
1


2 [−3]


2 [−6]


2 [−9]


**(l)**
1


2 [−3]


2 [−6]


2 [−9]



2 [12] 2 [14] 2 [16] 2 [18] 2 [20]

Steps _t_


**(e)**

1


2 [−3]


2 [−6]



**(b)**
1


2 [−4]


2 [−8]


2 [−12]


**(f)**
1


2 [−3]


2 [−6]


2 [−9]


**(j)**
1


2 [−3]


2 [−6]


2 [−9]



2 [−9]


**(i)**

1


2 [−3]


2 [−6]


2 [−9]



![](../images/source-p35-4.png)

|Col1|Col2|
|---|---|
|~~_k_:~~<br>M|~~1.11~~<br>~~0.67~~<br>use Spark 1|
|||


2 16 128 1,024
Steps _t_


8 64 512
Steps _t_



![](../images/source-p35-5.png)

![](../images/source-p35-6.png)

![](../images/source-p35-7.png)

![](../images/source-p35-8.png)

![](../images/source-p35-9.png)

![](../images/source-p35-10.png)

_R_ 1 (lowest) _R_ 2 _R_ 3 _R_ 4 (highest) Fit _a_ ( _t_               - _c_ 0) _[k]_


**Figure 17** _Verification_ _of_ _the_ _power_ _law_ _in_ (34). Solid: single-agent hit probability _F_ ( _t_ ; _R_ ), the fraction of independent
runs that reach target _R_ by step _t_, at four targets from the lowest ( _R_ 1, red) to the highest ( _R_ 4, blue). Dashed: fitted
_a_ ( _t −_ _c_ 0) _[k]_, with the fitted _k_ of each target listed in the panel. Plots (a–d) are NK models at the optimal temperature;
plots (e–h) are DINOv3 pruning and plots (i–l) are circle packing (max-likelihood fit to the earliest half of the runs).


For _k_ _<_ 1 there is a range of _n_ in which the fastest agent improves quickly enough to pay for all _n_ agents,
so CE _n_ can exceed one relative to the same single agent. However, this does not immediately conclude an
advantage over the _best_ single agent, as optimization of the single agent step policies should be allowed
for a fair comparison. In our NK models, we do see that an optimally tuned single agent is at least as
compute-efficient as a cohort.

### **5 Conclusion**


**Summary and discussion.** In this work we introduced (some) of the critical components for developing science
of autonomous research and discovery. We quantitatively defined and measured (i) continual learning, (ii)
idea diversity and (iii) multiagent time-compute tradeoff in long autoresearch runs. In this first installment,
we focused on two complementary thrusts: toy model that can be analyzed numerically and analytically
and real LLMs hill-climbing real tasks controlled by Metropolis harness - a simple harness with a single
temperature hyperparameter that controls exploration/exploitation tradeoff. Our main observation and advice
for practitioners running multiagent autoresearch are presented in Section 1.


We highlight two observations that we believe warrant further careful investigation by the community. First,

a single agent working on a research task sequentially seems to be very compute efficient. In the toy model it
dominates every other strategy we tried once Metropolis temperature ( _i.e._ exploration/exploitation tradeoff)
is optimized. In actual autoresearch tasks it is often more compute efficient than a cohort, except a few
cases where the agent anchors to the current idea very heavily and does not explore enough. We were able
to reproduce this scenario in our model. Second, performance of MARS with a fixed harness depends quite


35

substantially on the nature of the task and tools that an agent has available. This implies that harness almost
certainly has to be learnt during the task.


The sequel will focus on the complementary direction: science of MARS scaling on difficult tasks with more
standard evaluation harnesses modified for multiagency and for iterative nature of research tasks.


**Open questions.** This work represents a first step towards developing a general scientific framework for scaling
multiagent autonomous research systems. Many important questions remain unanswered, and in the following
we list a few that we aim to address in future work:


  - _What_ _is_ _the_ _best_ _way_ _of_ _characterizing_ _the_ _roughness_ _of_ _the_ _reward_ _landscape?_ The roughness of the
reward landscape determines the extent to which autoresearch problems can be accelerated by multiagent
teams, and fixes how compute should be proportioned among agents to make optimal progress on
autoresearch tasks (see Figure 1). It is therefore important to develop compute-efficient tools for
experimentally characterizing the roughness of autoresearch reward landscapes. The methods introduced
in this work (computing reward correlations using various samplers and distance measures) are a start,
but are subject to the limitations discussed in Section 3.2.2, and how exactly to use or refine them to
optimally allocate resources between members of multiagent teams remains to be seen. We expect that
eventually a team of agents will use these ideas to decide how to allocate its own computational budget.


  - _What_ _general_ _principles_ _exist_ _for_ _designing_ _multiagent_ _communication_ _protocols?_ There are many works
in the literature concerned with the design of inter-agent communication protocols that efficiently
navigate the exploration/exploitation tradeoff (see e.g. Park et al. (2026); Du et al. (2023); Zhang
et al. (2025)). Since hard-coding such protocols inevitably introduces some form of inductive bias, it is
natural to instead learn the optimal protocol from scratch, and indeed just such a study was recently
performed in Jha et al. (2026). However, it is perhaps unclear whether _any_ structured strategy can
substantially beat unstructured sampling in the regime we care about most, where hill-climbing has
become slow and improvements have become sparse. There, the sparseness of reward signals means that
any strategy-selection mechanism acts essentially on noise, while still paying its overhead in compute and
its risk of aging. Weakly structured approaches, such as IID queries or the Metropolis harness introduced
here, may become asymptotically optimal, consistent with related observations in the literature (Gupta
et al., 2026; Dong and Shigida, 2026). In the future, it will be important to definitively resolve this
question. One may argue that eventually MARS will learn to decide how to allocate its own resources
efficiently. While we believe that this is going to happen in the near future, it is still important to have
concrete baselines to judge how effective MARS self-governance is.


  - _Which_ _problems_ _are_ _suitable_ _benchmarks_ _for_ _multiagent_ _autoresearch?_ Autoresearch does not yet have a
widely adopted benchmark set, partly because the quantity of interest is quite non-trivial [12] . Standard
agent benchmarks (Chan et al., 2025; Wijk et al., 2024; Imajuku et al., 2025; ByteDance Seed, 2026;
Lyu et al., 2026) summarize performance by a single number, such as a pass rate or the best reward
within a fixed computational budget. In some cases (OpenAI, 2024, 2025) the performance is plotted
as a function of compute and/or latency. In autoresearch what matters is how _quickly_ performance
_improves_ when the agent receives feedback from the task/evaluator: the full reward-vs-compute curve

_R_ ˆ( _C_ ), compared with IID agents and with _n_ independent agents at matched compute (as a score taken
at one computational budget can rank harnesses differently from a score taken at another (Gupta et al.,
2026; Oved et al., 2026)).


  - _Computational_ _cost_ _model._ In this work we focused on the regime where each evaluation is basically free
and very fast, with all of computational cost coming from inference tokens. In the opposite limit we can
consider a case where verification cost is the dominant scale and inference is relatively cheap. In a general
scientific application it is likely that both types of computational costs will compete with each other and
with external time pressure. Thus MARS performance has to be resolved by constraints coming from
(i) inference cost, (ii) verification/evaluation cost and (iii) wall-clock time. The strategy that MARS

adopts (even when the task/model/harness are all fixed!) has to depend on these computational and
time budgets. Careful design of a benchmark that places these computational costs at the center is


12In fact, the main motivation for the present work was the confusion about what to measure and how to A/B test autoresearch
systems.


36

critically important to measure progress.


Science of multiagent autonomous research systems is in its very early stages and will become increasingly
critical once long-horizon tasks’ computational costs start to approach (and, inevitably, exceed) the computational cost scales of pre-training. Future parts of this series will aim to tackle these open questions and
further advance the science of multiagent autonomous research systems.

### **References**


Anthropic. Claude Code. [https://docs.anthropic.com/en/docs/claude-code,](https://docs.anthropic.com/en/docs/claude-code) 2025.


Anthropic. When AI builds itself, 2026a. [https://www.anthropic.com/institute/recursive-self-improvement.](https://www.anthropic.com/institute/recursive-self-improvement)


Anthropic. A 2 _[o]_ [(] _[n]_ [)] time algorithm for 3-SAT, 2026b. [https://hexagonmath.org/2610.00577v1.](https://hexagonmath.org/2610.00577v1) Hexagon preprint

2610.00577v1, October 27, 2026.


Marco Baity-Jesi, Giulio Biroli, and Chiara Cammarota. Activated aging dynamics and effective trap model description

in the random energy model. _Journal_ _of_ _Statistical_ _Mechanics:_ _Theory_ _and_ _Experiment_, 2018:013301, 2018. doi:
10.1088/1742-5468/aa9f43.


Jacob Beck, Philip V. Ogren, and Ari Kobren. Hill sampling for test-time scaling: A simple and better alternative to

repeated sampling, evolution, and training, 2026. [https://arxiv.org/abs/2609.25510.](https://arxiv.org/abs/2609.25510)


Ethan Bernstein, Jesse Shore, and David Lazer. How intermittent breaks in interaction improve collective intelligence.

_Proceedings_ _of_ _the_ _National_ _Academy_ _of_ _Sciences_, 115(35):8734–8739, 2018. doi: 10.1073/pnas.1802407115.


Jean-Philippe Bouchaud. Weak ergodicity breaking and aging in disordered systems. _Journal_ _de_ _Physique_ _I_, 2(9):

1705–1713, 1992. doi: 10.1051/jp1:1992238.


Jean-Philippe Bouchaud, Leticia F. Cugliandolo, Jorge Kurchan, and Marc Mézard. Out of equilibrium dynamics

in spin-glasses and other glassy systems, 1997. [https://arxiv.org/abs/cond-mat/9702070.](https://arxiv.org/abs/cond-mat/9702070) In _Spin_ _Glasses_ _and_
_Random_ _Fields_, A. P. Young (ed.), World Scientific.


Anthony E. Brockwell. Parallel Markov chain Monte Carlo simulation by pre-fetching. _Journal_ _of_ _Computational_ _and_

_Graphical_ _Statistics_, 15(1):246–261, 2006. doi: 10.1198/106186006X100579.


Bradley Brown, Jordan Juravsky, Ryan Ehrlich, Ronald Clark, Quoc V. Le, Christopher Ré, and Azalia Mirhoseini. Large

language monkeys: Scaling inference compute with repeated sampling, 2024. [https://arxiv.org/abs/2407.21787.](https://arxiv.org/abs/2407.21787)


Sébastien Bubeck, Christian Coester, Ronen Eldan, Timothy Gowers, Yin Tat Lee, Alexandru Lupsasca, Mehtaab

Sawhney, Robert Scherrer, Mark Sellke, Brian K. Spears, Derya Unutmaz, Kevin Weil, Steven Yin, and Nikita
Zhivotovskiy. Early science acceleration experiments with GPT-5, 2025. [https://arxiv.org/abs/2511.16072.](https://arxiv.org/abs/2511.16072)


ByteDance Seed. EdgeBench: Unveiling scaling laws of learning from real-world environments, 2026. [https://arxiv.](https://arxiv.org/abs/2607.05155)

[org/abs/2607.05155.](https://arxiv.org/abs/2607.05155)


Ziyang Cai, Christos Ziakas, Vasilis Kontonis, Tim Pearce, Siddhartha Sen, Akshay Krishnamurthy, Shivam Garg, and

Dimitris Papailiopoulos. Fork-and-flush: Escaping idea basins in autoresearch agents, 2026. [https://arxiv.org/abs/](https://arxiv.org/abs/2610.07447)
[2610.07447.](https://arxiv.org/abs/2610.07447)


Shiyi Cao, Ziming Mao, Joseph E Gonzalez, and Ion Stoica. K-Search: LLM kernel generation via co-evolving intrinsic

world model. _arXiv_ _preprint_ _arXiv:2602.19128_, 2026.


Ignacio Castillo, Frank J. Kampas, and János D. Pintér. Solving Circle Packing Problems by Global Optimization:

Numerical Results and Industrial Applications. _European_ _Journal_ _of_ _Operational_ _Research_, 191(3):786–802, 2008.
doi: 10.1016/j.ejor.2007.01.054.


Mert Cemri, Melissa Z. Pan, Shuyi Yang, Lakshya A. Agrawal, Bhavya Chopra, Rishabh Tiwari, Kurt Keutzer, Aditya

Parameswaran, Dan Klein, Kannan Ramchandran, Matei Zaharia, Joseph E. Gonzalez, and Ion Stoica. Why Do
Multi-Agent LLM Systems Fail?, 2025. [https://arxiv.org/abs/2503.13657.](https://arxiv.org/abs/2503.13657)


Mert Cemri, Shubham Agrawal, Akshat Gupta, Shu Liu, Audrey Cheng, Qiuyang Mang, Ashwin Naren, Lutfi Eren

Erdogan, Koushik Sen, Matei Zaharia, et al. AdaEvolve: Adaptive LLM-driven zeroth-order optimization. _arXiv_
_preprint_ _arXiv:2602.20133_, 2026.


37

Jun Shern Chan, Neil Chowdhury, Oliver Jaffe, James Aung, Dane Sherburn, Evan Mays, Giulio Starace, Kevin

Liu, Leon Maksin, Tejal Patwardhan, Lilian Weng, and Aleksander Mądry. MLE-bench: Evaluating machine
learning agents on machine learning engineering. In _International_ _Conference_ _on_ _Learning_ _Representations_, 2025.
[https://arxiv.org/abs/2410.07095.](https://arxiv.org/abs/2410.07095)


Jiefeng Chen, Bhavana Dalvi Mishra, Jaehyun Nam, Rui Meng, Tomas Pfister, and Jinsung Yoon. MARS: Modular

agent with reflective search for automated AI research. In _International_ _Conference_ _on_ _Machine_ _Learning_ _(ICML)_,
2026a. [https://arxiv.org/abs/2602.02660.](https://arxiv.org/abs/2602.02660)


Nuo Chen, Yicheng Tong, Yuzhe Yang, Yufei He, Xueyi Zhang, Qingyun Zou, Qian Wang, and Bingsheng He. Diversity

collapse in multi-agent LLM systems: Structural coupling and collective failure in open-ended idea generation. In
_Findings_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_ _(ACL)_, 2026b.


Hyeong Kyu Choi, Xiaojin Zhu, and Sharon Li. Debate or vote: Which yields better decisions in multi-agent large

language models? In _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_ _(NeurIPS)_, 2025. [https://arxiv.org/abs/](https://arxiv.org/abs/2508.17536)
[2508.17536.](https://arxiv.org/abs/2508.17536)


E. G. Coffman, Jr., M. R. Garey, and D. S. Johnson. Approximation Algorithms for Bin Packing: A Survey. In Dorit S.

Hochbaum, editor, _Approximation_ _Algorithms_ _for_ _NP-Hard_ _Problems_, pages 46–93. PWS Publishing, 1996.


Vincent Cohen-Addad et al. Solving an open problem in theoretical physics using AI-assisted discovery, 2026.
[https://arxiv.org/abs/2603.04735.](https://arxiv.org/abs/2603.04735)


Laurens de Haan and Ana Ferreira. _Extreme_ _Value_ _Theory:_ _An_ _Introduction_ . Springer Series in Operations Research

and Financial Engineering. Springer, New York, 2006. doi: 10.1007/0-387-34471-3.


Bernard Derrida. Random-energy model: Limit of a family of disordered models. _Physical_ _Review_ _Letters_, 45(2):79–82,

1980. doi: 10.1103/PhysRevLett.45.79.


Bernard Derrida. Random-energy model: An exactly solvable model of disordered systems. _Physical_ _Review_ _B_, 24(5):

2613–2626, 1981. doi: 10.1103/PhysRevB.24.2613.


Yihe Dong and Boris Shigida. When independent sampling outperforms agentic reasoning, 2026. [https://arxiv.org/](https://arxiv.org/abs/2605.08478)

[abs/2605.08478.](https://arxiv.org/abs/2605.08478)


Yilun Du, Shuang Li, Antonio Torralba, Joshua B. Tenenbaum, and Igor Mordatch. Improving factuality and reasoning

in language models through multiagent debate. _arXiv_ _preprint_ _arXiv:2305.14325_, 2023.


Christina Fang, Jeho Lee, and Melissa A. Schilling. Balancing exploration and exploitation through structural
design: The isolation of subgroups and organizational learning. _Organization_ _Science_, 21(3):625–642, 2010. doi:
10.1287/orsc.1090.0468.


Alhussein Fawzi, Matej Balog, Aja Huang, Thomas Hubert, Bernardino Romera-Paredes, Mohammadamin Barekatain,

Alexander Novikov, Francisco J. R. Ruiz, Julian Schrittwieser, Grzegorz Swirszcz, David Silver, Demis Hassabis,
and Pushmeet Kohli. Discovering Faster Matrix Multiplication Algorithms with Reinforcement Learning. _Nature_,
610:47–53, 2022. doi: 10.1038/s41586-022-05172-4.


William Feller. _An_ _Introduction_ _to_ _Probability_ _Theory_ _and_ _Its_ _Applications_, volume II. Wiley, New York, 2nd edition,

1971.


Shengyu Feng, Weiwei Sun, Shanda Li, Ameet Talwalkar, and Yiming Yang. FrontierCO: Real-world and large-scale

evaluation of machine learning solvers for combinatorial optimization, 2025. [https://arxiv.org/abs/2505.16952.](https://arxiv.org/abs/2505.16952)


Walter Fontana, Peter F. Stadler, Erich G. Bornberg-Bauer, Thomas Griesmacher, Ivo L. Hofacker, Manfred Tacker,

Pedro Tarazona, Edward D. Weinberger, and Peter Schuster. RNA folding and combinatory landscapes. _Physical_
_Review_ _E_, 47(3):2083–2099, 1993. doi: 10.1103/PhysRevE.47.2083.


Yonatan Gideoni, Sebastian Risi, and Yarin Gal. Simple baselines are competitive with code evolution. _arXiv_ _preprint_

_arXiv:2602.16805_, 2026.


Akshat Gupta, Jermaine Lei, Alexander Lu, Gopala Anumanchipalli, and Leshem Choshen. Automated discovery has

no universally superior harness, 2026. [https://arxiv.org/abs/2607.18235.](https://arxiv.org/abs/2607.18235)


W. K. Hastings. Monte Carlo Sampling Methods Using Markov Chains and Their Applications. _Biometrika_, 57(1):

97–109, 1970. doi: 10.1093/biomet/57.1.97.


Sirui Hong, Mingchen Zhuge, Jonathan Chen, Xiawu Zheng, Yuheng Cheng, Ceyao Zhang, Jinlin Wang, Zili Wang,

Steven Ka Shing Yau, Zijuan Lin, Liyang Zhou, Chenyu Ran, Lingfeng Xiao, Chenglin Wu, and Jürgen Schmidhuber.


38

MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework. In _The_ _Twelfth_ _International_ _Conference_
_on_ _Learning_ _Representations_, 2024.


Qinglong Hu and Qingfu Zhang. Partition to evolve: Niching-enhanced evolution with LLMs for automated algorithm

discovery. _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems_, 38:154771–154817, 2026.


Koji Hukushima and Koji Nemoto. Exchange Monte Carlo method and application to spin glass simulations. _Journal_

_of_ _the_ _Physical_ _Society_ _of_ _Japan_, 65(6):1604–1608, 1996. doi: 10.1143/JPSJ.65.1604.


Yuki Imajuku, Kohki Horie, Yoichi Iwata, Kensho Aoki, Naohiro Takahashi, and Takuya Akiba. ALE-bench: A

benchmark for long-horizon objective-driven algorithm engineering. In _Advances_ _in_ _Neural_ _Information_ _Processing_
_Systems,_ _Datasets_ _and_ _Benchmarks_ _Track_, 2025. [https://arxiv.org/abs/2506.09050.](https://arxiv.org/abs/2506.09050)


Yuichi Inoue, Kou Misaki, Yuki Imajuku, So Kuroki, Taishi Nakamura, and Takuya Akiba. Wider or deeper? Scaling

LLM inference-time compute with adaptive branching tree search. _arXiv_ _preprint_ _arXiv:2503.04412_, 2025.


Kunal Jha, Gonçalo Faria, Shuyue Stella Li, Scott Geng, Faeze Brahman, Noah A. Smith, Yulia Tsvetkov, Max

Kleiman-Weiner, and Natasha Jaques. s [3] : Simple scaling of swarms via cooperative multi-agent RL. _Preprint_, 2026.
[https://scalingswarms.com.](https://scalingswarms.com)


Liwei Jiang, Yuanjun Chai, Margaret Li, Mickel Liu, Raymond Fok, Nouha Dziri, Yulia Tsvetkov, Maarten Sap,

et al. Artificial hivemind: The open-ended homogeneity of language models (and beyond). In _Advances_ _in_ _Neural_
_Information_ _Processing_ _Systems_ _(NeurIPS),_ _Datasets_ _and_ _Benchmarks_ _Track_, 2025a. [https://arxiv.org/abs/2510.](https://arxiv.org/abs/2510.22954)
[22954.](https://arxiv.org/abs/2510.22954)


Zhengyao Jiang, Dominik Schmidt, Dhruv Srikanth, Dixing Xu, Ian Kaplan, Deniss Jacenko, and Yuxiang Wu. AIDE:

AI-driven exploration in the space of code, 2025b. [https://arxiv.org/abs/2502.13138.](https://arxiv.org/abs/2502.13138)


Andrej Karpathy. autoresearch: AI agents running research on single-GPU nanochat training automatically. GitHub

repository, 2026. [https://github.com/karpathy/autoresearch.](https://github.com/karpathy/autoresearch) Accessed 2026-10-27.


Stuart A. Kauffman. _The_ _Origins_ _of_ _Order:_ _Self-Organization_ _and_ _Selection_ _in_ _Evolution_ . Oxford University Press,

1993.


Stuart A. Kauffman and Simon Levin. Towards a general theory of adaptive walks on rugged landscapes. _Journal_ _of_

_Theoretical_ _Biology_, 128(1):11–45, 1987. [https://pubmed.ncbi.nlm.nih.gov/3431131/.](https://pubmed.ncbi.nlm.nih.gov/3431131/)


Stuart A. Kauffman and Edward D. Weinberger. The NK model of rugged fitness landscapes and its application to

maturation of the immune response. _Journal_ _of_ _Theoretical_ _Biology_, 141(2):211–245, 1989. [https://pubmed.ncbi.](https://pubmed.ncbi.nlm.nih.gov/2632988/)
[nlm.nih.gov/2632988/.](https://pubmed.ncbi.nlm.nih.gov/2632988/)


Yubin Kim, Ken Gu, Chanwoo Park, Chunjong Park, Samuel Schmidgall, A. Ali Heydari, Yao Yan, Zhihan Zhang,

Yuchen Zhuang, Yun Liu, et al. Capable language models can outgrow the benefits of collaboration. _Nature_ _Machine_
_Intelligence_, 8:1157–1172, 2026. doi: 10.1038/s42256-026-01268-y. Preprint: arXiv:2512.08296, "Towards a Science
of Scaling Agent Systems".


Scott Kirkpatrick, C. Daniel Gelatt, and Mario P. Vecchi. Optimization by simulated annealing. _Science_, 220(4598):

671–680, 1983. doi: 10.1126/science.220.4598.671.


John R. Koza. _Genetic_ _Programming:_ _On_ _the_ _Programming_ _of_ _Computers_ _by_ _Means_ _of_ _Natural_ _Selection_ . MIT Press,

1992.


Robert Tjarko Lange, Qi Sun, Aaditya Prasad, Maxence Faldor, Yujin Tang, and David Ha. Towards robust agentic

CUDA kernel benchmarking, verification, and optimization. _arXiv_ _preprint_ _arXiv:2509.14279_, 2025.


Robert Tjarko Lange, Yuki Imajuku, and Edoardo Cetin. ShinkaEvolve: Towards open-ended and sample-efficient

program evolution. In _International_ _Conference_ _on_ _Learning_ _Representations_ _(ICLR)_, 2026. [https://arxiv.org/abs/](https://arxiv.org/abs/2509.19349)
[2509.19349.](https://arxiv.org/abs/2509.19349) arXiv:2509.19349.


David Lazer and Allan Friedman. The network structure of exploration and exploitation. _Administrative_ _Science_

_Quarterly_, 52(4):667–694, 2007. doi: 10.2189/asqu.52.4.667.


Joel Lehman, Jonathan Gordon, Shawn Jain, Kamal Ndousse, Cathy Yeh, and Kenneth O. Stanley. Evolution through

Large Models, 2022. [https://arxiv.org/abs/2206.08896.](https://arxiv.org/abs/2206.08896)


Daniel A. Levinthal. Adaptation on rugged landscapes. _Management_ _Science_, 43(7):934–950, 1997. doi: 10.1287/mnsc.

43.7.934.


39

Junyou Li, Qin Zhang, Yangbin Yu, Qiang Fu, and Deheng Ye. More Agents Is All You Need, 2024. [https:](https://arxiv.org/abs/2402.05120)
[//arxiv.org/abs/2402.05120.](https://arxiv.org/abs/2402.05120)


Muheng Li, Jian Qian, and Wenlong Mou. Predicting and improving test-time scaling laws via reward tail-guided

search, 2026. [https://arxiv.org/abs/2602.01485.](https://arxiv.org/abs/2602.01485)


Gang Liao, Hongsen Qin, Ying Wang, Alicia Golden, Michael Kuchnik, Yavuz Yetim, Jia Jiunn Ang, Chunli Fu, Yihan

He, Samuel Hsia, et al. KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta.
_arXiv_ _preprint_ _arXiv:2512.23236_, 2025.


Zeming Lin, Halil Akin, Roshan Rao, Brian Hie, Zhongkai Zhu, Wenting Lu, Nikita Smetanin, Allan dos Santos Costa,

Maryam Fazel-Zarandi, Tom Sercu, Sal Candido, et al. Language models of protein sequences at the scale of
evolution enable accurate structure prediction. _bioRxiv_, 2022.


Fei Liu, Xialiang Tong, Mingxuan Yuan, Xi Lin, Fu Luo, Zhenkun Wang, Zhichao Lu, and Qingfu Zhang. Evolution of

Heuristics: Towards Efficient Automatic Algorithm Design Using Large Language Model, 2024. [https://arxiv.org/](https://arxiv.org/abs/2401.02051)
[abs/2401.02051.](https://arxiv.org/abs/2401.02051)


Fei Liu, Qingfu Zhang, Jialong Shi, Xialiang Tong, Kun Mao, and Mingxuan Yuan. Fitness landscape of large language

model-assisted automated algorithm search, 2025a. [https://arxiv.org/abs/2504.19636.](https://arxiv.org/abs/2504.19636)


Fei Liu, Rui Zhang, Zhuoliang Xie, Rui Sun, Kai Li, Qinglong Hu, Ping Guo, Xi Lin, Xialiang Tong, Mingxuan Yuan,

Zhenkun Wang, Zhichao Lu, and Qingfu Zhang. LLM4AD: A Platform for Algorithm Design with Large Language
Model, 2026. [https://arxiv.org/abs/2412.17287.](https://arxiv.org/abs/2412.17287)


Gang Liu, Yihan Zhu, Jie Chen, and Meng Jiang. Scientific Algorithm Discovery by Augmenting AlphaEvolve with

Deep Research, 2025b. [https://arxiv.org/abs/2510.06056.](https://arxiv.org/abs/2510.06056)


Jun S. Liu, Faming Liang, and Wing Hung Wong. The multiple-try method and local optimization in Metropolis

sampling. _Journal_ _of_ _the_ _American_ _Statistical_ _Association_, 95(449):121–134, 2000. doi: 10.1080/01621459.2000.
10473908.


Chris Lu, Samuel Holt, Claudio Fanconi, Alex James Chan, Jakob Nicolaus Foerster, Mihaela van der Schaar, and

Robert Tjarko Lange. Discovering Preference Optimization Algorithms with and for Large Language Models. In
_The_ _Thirty-eighth_ _Annual_ _Conference_ _on_ _Neural_ _Information_ _Processing_ _Systems_, 2024a. [https://openreview.net/](https://openreview.net/forum?id=erjQDJ0z9L)

[forum?id=erjQDJ0z9L.](https://openreview.net/forum?id=erjQDJ0z9L)


Chris Lu, Cong Lu, Robert Tjarko Lange, Jakob Foerster, Jeff Clune, and David Ha. The AI Scientist: Towards Fully

Automated Open-Ended Scientific Discovery, 2024b. [https://arxiv.org/abs/2408.06292.](https://arxiv.org/abs/2408.06292)


Michael Luby, Alistair Sinclair, and David Zuckerman. Optimal speedup of Las Vegas algorithms. _Information_

_Processing_ _Letters_, 47(4):173–180, 1993. doi: 10.1016/0020-0190(93)90029-9.


Bohan Lyu, Yucheng Yang, Siqiao Huang, Jiaru Zhang, Qixin Xu, Xinghan Li, Xinyang Han, Yicheng Zhang, Huaqing

Zhang, Runhan Huang, Kaicheng Yang, Zitao Chen, Wentao Guo, Junlin Yang, Xinyue Ai, Wenhao Chai, Yadi
Cao, Ziran Yang, Kun Wang, Dapeng Jiang, Huan-ang Gao, Shange Tang, Chengshuai Shi, Simon S. Du, Max
Simchowitz, Jiantao Jiao, Dawn Song, and Chi Jin. MLS-Bench: A holistic and rigorous assessment of AI systems
on building better AI, 2026. [https://arxiv.org/abs/2605.08678.](https://arxiv.org/abs/2605.08678)


Ruiying Ma, Chieh-Jan Mike Liang, Yanjie Gao, and Francis Y. Yan. MetaMuse: Algorithm generation via creative

ideation. In _International_ _Conference_ _on_ _Learning_ _Representations_ _(ICLR)_, 2026. [https://arxiv.org/abs/2510.03851.](https://arxiv.org/abs/2510.03851)


Xueguang Ma, Xi Victoria Lin, Barlas Oguz, Jimmy Lin, Wen-tau Yih, and Xilun Chen. DRAMA: Diverse augmentation

from large language models to smaller dense retrievers. In Wanxiang Che, Joyce Nabende, Ekaterina Shutova, and
Mohammad Taher Pilehvar, editors, _Proceedings_ _of_ _the_ _63rd_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_
_Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 30170–30186, Vienna, Austria, July 2025. Association for Computational
Linguistics. ISBN 979-8-89176-251-0. doi: 10.18653/v1/2025.acl-long.1457. [https://aclanthology.org/2025.acl-long.](https://aclanthology.org/2025.acl-long.1457/)
[1457/.](https://aclanthology.org/2025.acl-long.1457/)


Yecheng Jason Ma, William Liang, Guanzhi Wang, De-An Huang, Osbert Bastani, Dinesh Jayaraman, Yuke Zhu,

Linxi Fan, and Anima Anandkumar. Eureka: Human-level reward design via coding large language models. _arXiv_
_preprint_ _arXiv:2310.12931_, 2023.


William G. Macready, Athanassios G. Siapas, and Stuart A. Kauffman. Criticality and parallelism in combinatorial

optimization. _Science_, 271(5245):56–59, 1996. doi: 10.1126/science.271.5245.56.


40

Daniel J. Mankowitz, Andrea Michi, Anton Zhernov, Marco Gelmi, Marco Selvi, Cosmin Paduraru, Edouard Leurent,

Shariq Iqbal, Jean-Baptiste Lespiau, Alex Ahern, et al. Faster Sorting Algorithms Discovered Using Deep Reinforcement Learning. _Nature_, 618:257–263, 2023. doi: 10.1038/s41586-023-06004-9.


Henry Massalin. Superoptimizer: A Look at the Smallest Program. In _Proceedings_ _of_ _the_ _Second_ _International_

_Conference_ _on_ _Architectural_ _Support_ _for_ _Programming_ _Languages_ _and_ _Operating_ _Systems_ _(ASPLOS_ _II)_, pages

122–126, 1987. doi: 10.1145/36206.36194.


Nicholas Metropolis, Arianna W. Rosenbluth, Marshall N. Rosenbluth, Augusta H. Teller, and Edward Teller. Equation

of state calculations by fast computing machines. _The_ _Journal_ _of_ _Chemical_ _Physics_, 21(6):1087–1092, 1953. doi:
10.1063/1.1699114.


Elliot Meyerson, Mark J. Nelson, Herbie Bradley, Adam Gaier, Arash Moradi, Amy K. Hoover, and Joel Lehman.

Language Model Crossover: Variation through Few-Shot Prompting, 2024. [https://arxiv.org/abs/2302.12170.](https://arxiv.org/abs/2302.12170)


Deepak Nathani, Lovish Madaan, Nicholas Roberts, Nikolay Bashlykov, Ajay Menon, Vincent Moens, Amar Budhiraja,

Despoina Magka, Vladislav Vorotilov, Gaurav Chaurasia, et al. MLGym: A new framework and benchmark for
advancing AI research agents, 2025. [https://arxiv.org/abs/2502.14499.](https://arxiv.org/abs/2502.14499)


Alexander Novikov et al. AlphaEvolve: A coding agent for scientific and algorithmic discovery, 2025. [https:](https://arxiv.org/abs/2506.13131)
[//arxiv.org/abs/2506.13131.](https://arxiv.org/abs/2506.13131)


OpenAI. Learning to reason with LLMs. OpenAI blog, September 12, 2024, 2024. [https://openai.com/index/](https://openai.com/index/learning-to-reason-with-llms/)

[learning-to-reason-with-llms/.](https://openai.com/index/learning-to-reason-with-llms/)


OpenAI. Introducing OpenAI o3 and o4-mini. OpenAI blog, April 16, 2025, 2025. [https://openai.com/index/](https://openai.com/index/introducing-o3-and-o4-mini/)

[introducing-o3-and-o4-mini/.](https://openai.com/index/introducing-o3-and-o4-mini/)


OpenAI. Working with academic communities to build scientific understanding, 2026a. [https://openai.com/index/](https://openai.com/index/building-scientific-understanding-with-academic-communities/)

[building-scientific-understanding-with-academic-communities/.](https://openai.com/index/building-scientific-understanding-with-academic-communities/) OpenAI blog, October 26, 2026.


OpenAI. The Exponential Time Hypothesis is false, 2026b. [https://github.com/openai/math/blob/main/preprints/](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf)

[The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf.](https://github.com/openai/math/blob/main/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf) OpenAI Math Release preprint, October
25, 2026 (released October 26, 2026).


OpenAI. Local smoothing for the Euclidean wave equation, 2026c. [https://github.com/openai/math/blob/main/](https://github.com/openai/math/blob/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf)

[preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf.](https://github.com/openai/math/blob/main/preprints/Local-smoothing-for-the-Euclidean-wave-equation-October-25-2026/paper.pdf) OpenAI Math Release
preprint, October 25, 2026 (released October 26, 2026).


OpenAI. Sharing AI progress in mathematics, 2026d. [https://openai.com/index/sharing-ai-progress-in-mathematics/.](https://openai.com/index/sharing-ai-progress-in-mathematics/)

OpenAI blog, October 6, 2026; 722 manuscripts released at [https://github.com/openai/math.](https://github.com/openai/math)


OpenAI. On the Navier–Stokes Millennium Prize Problem, 2026e. [https://openai.com/index/navier-stokes-solution/.](https://openai.com/index/navier-stokes-solution/)

OpenAI blog, September 8, 2026.


OpenAI. Ten advances in mathematics and theoretical computer science, 2026f. [https://openai.com/index/](https://openai.com/index/ten-advances-in-mathematics/)
[ten-advances-in-mathematics/.](https://openai.com/index/ten-advances-in-mathematics/)


Anne Ouyang, Simon Guo, Simran Arora, Alex L. Zhang, William Hu, Christopher Ré, and Azalia Mirhoseini.

KernelBench: Can LLMs write efficient GPU kernels?, 2025. [https://arxiv.org/abs/2502.10517.](https://arxiv.org/abs/2502.10517)


Tal Oved, Roi Pony, Oshri Naparstek, and Udi Barzelay. Evolution or illusion? Rethinking evaluation in LLM

evolutionary search, 2026. [https://arxiv.org/abs/2609.19799.](https://arxiv.org/abs/2609.19799)


Sahan Paliskara, Nattaput Namchittai, and Andrew Lampinen. Worse Together: How Performance Breaks Down in

Multi-User Multi-Agent Teams, 2026. [https://arxiv.org/abs/2610.00583.](https://arxiv.org/abs/2610.00583)


J. Park, Vasilis Kontonis, Shivam Garg, Akshay Krishnamurthy, and Dimitris Papailiopoulos. Scaling discovery through

test-time communication. _arXiv_ _preprint_ _arXiv:2609.21032_, 2026.


Alan S. Perelson and Catherine A. Macken. Protein evolution on partially correlated landscapes. _Proceedings_ _of_ _the_

_National_ _Academy_ _of_ _Sciences_, 92(21):9657–9661, 1995. doi: 10.1073/pnas.92.21.9657.


Justyna Petke, Saemundur O. Haraldsson, Mark Harman, William B. Langdon, David R. White, and John R. Woodward.

Genetic Improvement of Software: A Comprehensive Survey. _IEEE_ _Transactions_ _on_ _Evolutionary_ _Computation_, 22
(3):415–432, 2018. doi: 10.1109/TEVC.2017.2693219.


41

Ori Press, Brandon Amos, Haoyu Zhao, Yikai Wu, Samuel K. Ainsworth, Dominik Krupke, Patrick Kidger, Touqir

Sajed, Bartolomeo Stellato, Jisun Park, et al. AlgoTune: Can language models speed up general-purpose numerical
programs? In _Advances_ _in_ _Neural_ _Information_ _Processing_ _Systems,_ _Datasets_ _and_ _Benchmarks_ _Track_, 2025.
[https://arxiv.org/abs/2507.15887.](https://arxiv.org/abs/2507.15887)


Chen Qian, Wei Liu, Hongzhang Liu, Nuo Chen, Yufan Dang, Jiahao Li, Cheng Yang, Weize Chen, Yusheng Su,

Xin Cong, Juyuan Xu, Dahai Li, Zhiyuan Liu, and Maosong Sun. ChatDev: Communicative Agents for Software
Development. In _Proceedings_ _of_ _the_ _62nd_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_ _Computational_ _Linguistics_, 2024.


Sandro M. Reia, Larissa F. Aquino, and José F. Fontanari. The surprising little effectiveness of cooperative algorithms

in parallel problem solving. _The_ _European_ _Physical_ _Journal_ _B_, 93(7):140, 2020. doi: 10.1140/epjb/e2020-10199-9.


Horst Rinne. _The_ _Weibull_ _Distribution:_ _A_ _Handbook_ . Chapman and Hall/CRC, Boca Raton, FL, 2008. doi:
10.1201/9781420087444.


Bernardino Romera-Paredes et al. Mathematical discoveries from program search with large language models. _Nature_,

625(7995):468–475, 2024. doi: 10.1038/s41586-023-06924-6. [https://doi.org/10.1038/s41586-023-06924-6.](https://doi.org/10.1038/s41586-023-06924-6)


Peter J. Rousseeuw. Silhouettes: A graphical aid to the interpretation and validation of cluster analysis. _Journal_ _of_

_Computational_ _and_ _Applied_ _Mathematics_, 20:53–65, 1987. doi: 10.1016/0377-0427(87)90125-7.


Gerard Salton and Christopher Buckley. Term-weighting approaches in automatic text retrieval. _Information_ _Processing_

_&_ _Management_, 24(5):513–523, 1988. doi: 10.1016/0306-4573(88)90021-0.


Rylan Schaeffer, Joshua Kazdan, John Hughes, Jordan Juravsky, Sara Price, Aengus Lynch, Erik Jones, Robert

Kirk, Azalia Mirhoseini, and Sanmi Koyejo. How do large language monkeys get their power (laws)?, 2025.
[https://arxiv.org/abs/2502.17578.](https://arxiv.org/abs/2502.17578)


Eric Schkufza, Rahul Sharma, and Alex Aiken. Stochastic Superoptimization. In _Proceedings_ _of_ _the_ _Eighteenth_

_International_ _Conference_ _on_ _Architectural_ _Support_ _for_ _Programming_ _Languages_ _and_ _Operating_ _Systems_ _(ASPLOS)_,
pages 305–316, 2013. doi: 10.1145/2451116.2451150.


Asankhaya Sharma. OpenEvolve: an open-source evolutionary coding agent. [https://github.com/codelion/openevolve,](https://github.com/codelion/openevolve)

2025. [https://github.com/codelion/openevolve.](https://github.com/codelion/openevolve)


Oriane Siméoni, Huy V. Vo, Maximilian Seitzer, Federico Baldassarre, Maxime Oquab, Cijo Jose, Vasil Khalidov,

Marc Szafraniec, Seungeun Yi, Michaël Ramamonjisoa, Francisco Massa, Daniel Haziza, Luca Wehrstedt, Jianyuan
Wang, Timothée Darcet, Théo Moutakanni, Leonel Sentana, Claire Roberts, Andrea Vedaldi, Jamie Tolan, John
Brandt, Camille Couprie, Julien Mairal, Hervé Jégou, Patrick Labatut, and Piotr Bojanowski. DINOv3, 2025.
[https://arxiv.org/abs/2508.10104.](https://arxiv.org/abs/2508.10104)


Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. Scaling LLM test-time compute optimally can be more

effective than scaling model parameters, 2024. [https://arxiv.org/abs/2408.03314.](https://arxiv.org/abs/2408.03314)


Volker Strassen. Gaussian Elimination is not Optimal. _Numerische_ _Mathematik_, 13:354–356, 1969. doi: 10.1007/

BF02165411.


Benedikt Stroebl, Sayash Kapoor, and Arvind Narayanan. The limits of inference scaling through resampling. In

_International_ _Conference_ _on_ _Learning_ _Representations_ _(ICLR)_, 2026.


Tarun Suresh, Revanth Gangi Reddy, Yifei Xu, Zach Nussbaum, Andriy Mulyar, Brandon Duderstadt, and Heng Ji.

CoRNStack: High-quality contrastive data for better code retrieval and reranking. In _The_ _Thirteenth_ _International_
_Conference_ _on_ _Learning_ _Representations_, 2025. [https://openreview.net/forum?id=iyJOUELYir.](https://openreview.net/forum?id=iyJOUELYir)


Robert H. Swendsen and Jian-Sheng Wang. Replica Monte Carlo simulation of spin-glasses. _Physical_ _Review_ _Letters_,

57(21):2607–2609, 1986. doi: 10.1103/PhysRevLett.57.2607.


Shangyin Tan, Ben Zhou, Lakshya A. Agrawal, Jialin Zhang, Yilin Chen, Qiuyang Mang, Donghyun Lee, Dennis

Jacob, Koushik Sen, Alex Dimakis, and Matei Zaharia. Scaling discovery requires forgetting, 2026. [https://arxiv.](https://arxiv.org/abs/2610.20563)
[org/abs/2610.20563.](https://arxiv.org/abs/2610.20563)


Edan Toledo, Karen Hambardzumyan, Martin Josifoski, Rishi Hazra, Nicolas Baldwin, Alexis Audran-Reiss, Michael

Kuchnik, Despoina Magka, Minqi Jiang, Alisia Maria Lupidi, Andrei Lupu, Roberta Raileanu, Kelvin Niu, Tatiana
Shavrina, Jean-Christophe Gagnon-Audet, Michael Shvartsman, Shagun Sodhani, Alexander H. Miller, Abhishek
Charnalia, Derek Dunfield, Carole-Jean Wu, Pontus Stenetorp, Nicola Cancedda, Jakob Nicolaus Foerster, and
Yoram Bachrach. AI research agents for machine learning: Search, exploration, and generalization in MLE-bench.
_arXiv_, 2025. [https://arxiv.org/abs/2507.02554.](https://arxiv.org/abs/2507.02554)


42

Dat Tran and Douwe Kiela. Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under

Equal Thinking Token Budgets, 2026. [https://arxiv.org/abs/2604.02460.](https://arxiv.org/abs/2604.02460)


Matt von Hippel. Yes, Claude can do nine loops, 2026. [https://www.anthropic.com/research/](https://www.anthropic.com/research/yes-claude-can-do-nine-loops)
[yes-claude-can-do-nine-loops.](https://www.anthropic.com/research/yes-claude-can-do-nine-loops) Anthropic research blog, September 25, 2026.


Junlin Wang, Haozhe Chen, Ang Li, Rahul Chalamala, and Zhuang Liu. Test-time compute scales better with parallel

agent teams, 2026. [https://arxiv.org/abs/2611.09798.](https://arxiv.org/abs/2611.09798)


Xingyao Wang, Boxuan Li, Yufan Song, Frank F Xu, Xiangru Tang, Mingchen Zhuge, Jiayi Pan, Yueqi Song, Bowen

Li, Jaskirat Singh, et al. OpenHands: An open platform for AI software developers as generalist agents. _arXiv_
_preprint_ _arXiv:2407.16741_, 2024.


Edward Weinberger. Correlated and uncorrelated fitness landscapes and how to tell the difference. _Biological Cybernetics_,

63(5):325–336, 1990. doi: 10.1007/BF00202749.


Edward D. Weinberger. Local properties of Kauffman’s _N_ - _k_ model: A tunably rugged energy landscape. _Physical_

_Review_ _A_, 44(10):6399–6413, 1991. doi: 10.1103/PhysRevA.44.6399.


Hjalmar Wijk, Tao Lin, Joel Becker, Sami Jawhar, Neev Parikh, Thomas Broadley, Lawrence Chan, Michael Chen,

Josh Clymer, Jai Dhyani, et al. RE-bench: Evaluating frontier AI R&D capabilities of language model agents against
human experts, 2024. [https://arxiv.org/abs/2411.15114.](https://arxiv.org/abs/2411.15114)


Sewall Wright. The Roles of Mutation, Inbreeding, Crossbreeding and Selection in Evolution. In _Proceedings_ _of_ _the_

_Sixth_ _International_ _Congress_ _of_ _Genetics_, volume 1, pages 356–366, 1932.


Qingyun Wu, Gagan Bansal, Jieyu Zhang, Yiran Wu, Beibin Li, Erkang Zhu, Li Jiang, Xiaoyun Zhang, Shaokun

Zhang, Jiale Liu, Ahmed Hassan Awadallah, Ryen W. White, Doug Burger, and Chi Wang. AutoGen: Enabling
Next-Gen LLM Applications via Multi-Agent Conversation. _arXiv_ _preprint_ _arXiv:2308.08155_, 2024.


Yutaro Yamada, Robert Tjarko Lange, Cong Lu, Shengran Hu, Chris Lu, Jakob Foerster, Jeff Clune, and David

Ha. The AI Scientist-v2: Workshop-level automated scientific discovery via agentic tree search. _arXiv_ _preprint_
_arXiv:2504.08066_, 2025.


John Yang, Carlos E Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press.

SWE-agent: Agent-computer interfaces enable automated software engineering. _Advances_ _in_ _Neural_ _Information_
_Processing_ _Systems_, 37:50528–50652, 2024.


Haoran Ye, Jiarui Wang, Zhiguang Cao, Federico Berto, Chuanbo Hua, Haeyeon Kim, Jinkyoo Park, and Guojie Song.

ReEvo: Large Language Models as Hyper-Heuristics with Reflective Evolution, 2024. [https://arxiv.org/abs/2402.](https://arxiv.org/abs/2402.01145)
[01145.](https://arxiv.org/abs/2402.01145)


Guibin Zhang et al. G-Designer: Architecting multi-agent communication topologies via graph neural networks. _arXiv_

_preprint_ _arXiv:2410.11782_, 2025.


Jiayi Zhang, Simon Yu, Derek Chong, Anthony Sicilia, Michael R. Tomz, Christopher D. Manning, and Weiyan

Shi. Verbalized sampling: How to mitigate mode collapse and unlock LLM diversity. In _Proceedings_ _of_ _the_ _43rd_
_International_ _Conference_ _on_ _Machine_ _Learning_ _(ICML)_, volume 306 of _Proceedings_ _of_ _Machine_ _Learning_ _Research_,
pages 160073–160152, 2026. [https://proceedings.mlr.press/v306/zhang26hy.html.](https://proceedings.mlr.press/v306/zhang26hy.html)


43

## **Appendix**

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


**Evaluation.** We instruct the describer model to write ten independent descriptions of every benchmark
program, using the describer instruction (Prompt B.1.2) with the bin-packing task context and program
interface (Prompt B.1.1). We embed every description with DRAMA-1B (Section B.1) and compare each
pair of programs by the similarity of their descriptions. A good describer gives programs of the same class


48

**Table** **2** _Natural-language_ _description_ _embeddings_ _separate_ _the_ _algorithm_ _classes_ _of_ _the_ _bin_ _packing_ _benchmark_ _far_
_better_ _than_ _the_ _source_ _code_ _of_ _the_ _program._ Mean cosine separation and pairwise accuracy computed using three

representations of the benchmark programs: embedded natural-language descriptions, embedded source code and
TF-IDF vectors of the source code. Descriptions are generated using Muse Spark 1.3 at medium effort, with _n_ des = 5
descriptions per program. Descriptions and source code are each embedded with DRAMA-1B (Ma et al., 2025) or
CodeRankEmbed (Suresh et al., 2025), and TF-IDF (Salton and Buckley, 1988) serves as a lexical baseline.


Representation Mean cosine separation Pairwise accuracy (%)


DRAMA-1B on descriptions 0.528 99.7
CodeRankEmbed on descriptions 0.572 99.7


TF-IDF on code 0.066 82.9
CodeRankEmbed on code 0.227 84.8
DRAMA-1B on code 0.204 88.1


more similar descriptions than programs of different classes. To examine how well different describer models
separate the classes from one another, we define two metrics, the _mean_ _cosine_ _separation_ and the _pairwise_
_accuracy_ . Both compare a program _x_ of class _C_ with the other programs of its class and with the programs of

another class _C_ _[′]_ . The cosine separation is the mean similarity of _x_ to the other programs of its class minus its
mean similarity to the programs of _C_ _[′]_,



1
∆( _x, C_ _[′]_ ) =
_|C| −_ 1



∑︂


_y∈C\{x}_



∑︂


_z∈C_ _[′]_



1
_s_ ( _x, y_ ) _−_
_|C_ _[′]_ _|_



_s_ ( _x, z_ ) _,_ (41)



_e_ ¯( _x_ ) _−_ _µ,_ _e_ ¯( _y_ ) _−_ _µ_



)︁



where _s_ ( _x, y_ ) = cos



where _s_ ( _x, y_ ) = cos (︁ _e_ ¯( _x_ ) _−_ _µ,_ _e_ ¯( _y_ ) _−_ _µ_ )︁ is the cosine similarity of the mean description embeddings _e_ ¯( _x_ ) =

_n_ des1 ∑︁ _nm_ des=1 _[e][m]_ [(] _[x]_ [)][,] [centered] [on] [the] [mean] _[µ]_ [of] [all] [description] [embeddings] [of] [the] [bin] [packing] [benchmark.] [It]



(︁



∑︁ _n_ des



_n_ des1 ∑︁ _m_ des=1 _[e][m]_ [(] _[x]_ [)][,] [centered] [on] [the] [mean] _[µ]_ [of] [all] [description] [embeddings] [of] [the] [bin] [packing] [benchmark.] [It]

is a large positive value when _x_ is closer to its own class than to _C_ _[′]_ . The mean cosine separation further
averages ∆( _x, C_ _[′]_ ) over all programs _x_ and pairwise classes _C_ and _C_ _[′]_ . For the pairwise accuracy, we classify
each program _x_ between its own class and each other class _C_ _[′]_, assigning it to the class whose programs are
more similar to it on average. This classification is correct when ∆( _x, C_ _[′]_ ) _>_ 0, and the pairwise accuracy is
the fraction of correct classifications over all programs and other classes.


**Lexical and code-embedding baselines.** To test whether the descriptions are needed in the first place, we
compare the natural-language description embeddings with two representations of the source code (Table 2).
The first code representation is a classical lexical baseline, TF-IDF (Salton and Buckley, 1988), which represents
a program by the counts of its Python tokens, with comments and layout removed, each weighted by how rare
the token is across the 70 programs. Two programs are therefore similar under TF-IDF when they share tokens.
The second embeds the source code directly, with CodeRankEmbed (Suresh et al., 2025), an embedding model
trained for code retrieval. Table 2 shows that compared to the natural-language description embeddings, the
two baselines perform poorly. TF-IDF reaches a mean cosine separation of 0 _._ 07 and a pairwise accuracy of 83%,
and the code embeddings reach 0 _._ 23 and 85%, against 0 _._ 53 and 99 _._ 7% for the descriptions. To test whether
the embedding model confounds this comparison, we also embed the descriptions with CodeRankEmbed
and the source code with DRAMA-1B. The descriptions embedded with CodeRankEmbed reach a mean
cosine separation of 0 _._ 57 and a pairwise accuracy of 99 _._ 7%, and the code embedded with DRAMA-1B reaches
0 _._ 20 and 88%. With either embedding model, the natural-language descriptions separate the classes more
than twice (as measured by the mean cosine separation) compared to the code, so the gap comes from the
descriptions and not from the embedding model.


**The effect of describer models and number of descriptions.** Figure 18 compares three describer models, Muse
Spark 1.3, Claude Opus 5.5 and GPT-5.5, at different reasoning levels. For every describer model, the mean
cosine separation grows quickly with the number of descriptions per program up to about _n_ des = 5 and more
slowly beyond it (Figure 18(a)). Averaging more descriptions reduces the noise of a single description, so
programs of the same class move closer together relative to programs of other classes. The pairwise accuracy
saturates much earlier. It exceeds 99% from _n_ des = 3 for every describer model except GPT-5.5 at low effort,
which levels off at about 98% (Figure 18(c)). Muse Spark 1.3 and Claude Opus 5.5 separate the classes about
equally well, and their reasoning effort matters little. GPT-5.5 separates them almost as well at high effort


49

**(a)**


0.6


0.5


0.4


0.3


**(c)**


100


99


98



![](../images/source-p50-1.png)

1 2 3 4 5 6 7 8 9 10
Descriptions per program _n_ des


1 2 3 4 5 6 7 8 9 10
Descriptions per program _n_ des



**(b)**


0.6


0.5


0.4


0.3



**(d)**


100


99


98



![](../images/source-p50-2.png)

0.2 0.5 1 2
Total tokens (millions)


0.2 0.5 1 2
Total tokens (millions)



![](../images/source-p50-3.png)

![](../images/source-p50-4.png)

**Figure 19** Verification barely changes the performance on the bin packing benchmark. Mean cosine separation (a, b)
and pairwise accuracy (c, d) of Muse Spark 1.3 at medium effort against the number of descriptions per program _n_ des
(a, c) and against the total tokens (b, d), for descriptions verified and revised until approved (solid lines and filled

markers, Prompts B.2.1 and B.2.3) and without verification (dashed lines and open markers).


but clearly worse at low effort.


The describer models differ much more in computational cost, as shown in Figure 18(b, d). For the same
_n_ des, Claude Opus 5.5 uses about nine times more tokens than Muse Spark 1.3 at medium effort, so at equal
computational cost Muse Spark 1.3 and GPT-5.5 separate the classes much better. We therefore use Muse
Spark 1.3 at medium effort with _n_ des = 5 descriptions per program for all descriptions in this work.


**Verification.** A generated description may deviate from the instruction or include claims unsupported by the
code. We therefore tested a variant in which a _verifier_ model (Prompts B.2.1 and B.2.2) checks whether the
description is factually supported by the code and follows the describer instruction. If a description is rejected,
the review is returned to the describer, which revises the description accordingly (Prompts B.2.3 and B.2.4).
A description that is still rejected after ten revisions is discarded and generated again, so every description is
approved. Figure 19 shows that verifying and revising the descriptions does not improve the performance
on the bin packing benchmark. For Muse Spark 1.3 at medium effort, the mean cosine separation and the
pairwise accuracy are almost the same with and without verification, while verification roughly triples the
tokens. The other describer models of Figure 18 behave the same way. We do not verify the descriptions in
our setup to reduce the computational cost.


50

![](../images/source-p51-1.png)





![](../images/source-p51-2.png)



![](../images/source-p51-3.png)

![](../images/source-p51-4.png)





**Description prompt.** We also compared the general description of Prompt B.1.2 with descriptions that focus
only on the algorithm or only on the implementation, and with embeddings of the raw code. The general
description separates the algorithm classes best, ahead of algorithm descriptions, implementation descriptions
and raw code, so we use it throughout.


**B.3** **Semantic distance and memory**


**B.3.1** **Semantic memory**


Semantic memory measures how much the current program of a search depends on its trajectory, which is
a signature of glassy dynamics (Section 4.1). A single trajectory gives no reference for this, so we compare
several independent trajectories on the same task and ask whether each stays closer to its own earlier programs
than to the programs of the others. For completeness, we restate its definition from Section 4.1 and then
specify the programs it uses.


**Agent-identity memory.** Consider _n_ agents working on the same task and let _xi_ ( _t_ ) be the program of agent _i_
at step _t_ . The mean distance between the programs of the same agent at a waiting time _tw_ and a lag _t_ later is



_D_ self( _tw, tw_ + _t_ ) = [1]

_n_



_n_
∑︂


_i_ =1



_d_ sem ( _xi_ ( _tw_ ) _, xi_ ( _tw_ + _t_ )) _,_



and the mean distance between the programs of different agents at the same two times is



1
_D_ cross( _tw, tw_ + _t_ ) =
_n_ ( _n −_ 1)



_n_
∑︂


_i_ = _j_



_d_ sem ( _xi_ ( _tw_ ) _, xj_ ( _tw_ + _t_ )) _._



51

The agent-identity memory of Equation (31) compares the two,



_M_ ( _tw, tw_ + _t_ ) = _[D]_ [cross][(] _[t][w][, t][w]_ [ +] _[ t]_ [)] _[ −]_ _[D]_ [self][(] _[t][w][, t][w]_ [ +] _[ t]_ [)] _._

_D_ cross( _tw, tw_ + _t_ )


It equals one at zero lag, because _d_ sem vanishes for identical programs, and decays to zero when an agent is
no closer to its own past program than to the past programs of other agents. The relaxation time _τr_ ( _τ_ 1 _/_ 2
in Figure 16) is the smallest lag at which _M_ ( _tw, tw_ + _τr_ ) = 1 _/_ 2. In an ergodic system _M_ decays quickly
and _τr_ does not depend on _tw_ . In a glassy system _M_ either never decays to zero (freezing) or decays with a
relaxation time that grows with _tw_ (aging). Figure 8 shows the semantic _D_ self of single agents and Figure 16
the semantic memory of bin-packing Metropolis agents.


**Programs and reference set.** For the Metropolis harness, _xi_ ( _t_ ) is the current program of agent _i_ after the
acceptance decision at step _t_, that is, the program _xt_ kept in its context (Section 3). For IID sampling, _xi_ ( _t_ )
is the program generated at step _t_ . We center the description embeddings (Equation (37)) on the reference
set _X_ 1 of the first programs of the IID and _T_ = 0 Metropolis trajectories together. Then _µ_ is the embedding
of a typical starting program, and IID sampling and all temperatures are measured from the same origin.
Programs generated with the diversity prompt are centered on the first programs of that prompt.


Figure 20 shows the IID sampling results corresponding to Figure 8. IID programs are unrelated to each other
and to the first program, so their semantic distance stays at _d_ sem _≈_ 1 in every column and at all times, with
and without the Diversity prompt. The Metropolis curves lie well below this level.


**B.4** **Exploring the semantic space of autoresearch programs**


Given the programs of an autoresearch run, we would like to understand how many distinct program families
its agents explore during the search. Such families can act like separate basins of the reward landscape, and
identifying these basins can help us understand the different strategies that the agents use to explore the
landscape. For example, agents that find genuinely different approaches would move between several basins,
while agents that refine variations of one approach would mostly stay within a single basin. We cluster the
programs with _k_ -means and then assign an algorithm family to each cluster and then analyze how individual
walkers move between them.


**Program vectors.** Let _D_ be the set of distinct programs of autoresearch runs that we compare, and represent
each program _x ∈D_ by its mean description embedding _e_ ¯( _x_ ) = _n_ des1 ∑︁ _nm_ des=1 _[e][m]_ [(] _[x]_ [)][.] [Then,] [the] [corresponding]



∑︁ _n_ des



eachnormalizedprogramprogram _x ∈D_ vectorby its meanis givendescriptionby: embedding _e_ ¯( _x_ ) = _n_ des1 ∑︁ _m_ des=1 _[e][m]_ [(] _[x]_ [)][.] [Then,] [the] [corresponding]



_e_ ¯( _x_ ) _−_ _e_ ¯ _D_
_u_ ( _x_ ) =
_∥e_ ¯( _x_ ) _−_ _e_ ¯ _D∥_ 2



_,_ (42)



where _eD_ = _|D|_ 1



∑︁ _x∈D_ _[e]_ [¯][(] _[x]_ [)] [is] [the] [mean] [embedding] [vector] [of] [the] [program] [set] _[D]_ [.]



**Clustering.** We cluster the program vectors with _k_ -means. For a given number of clusters _κ_, _k_ -means places _κ_
centroids, assigns every program to its nearest centroid and chooses the centroids that minimize the mean
squared distance between the program vectors and their centroids. We keep the partition with the lowest
mean squared distance over ten random initializations of the centroids.


To choose _κ_, we measure how well the clusters are separated from one another. For programs _x_ and _y_, let
_s_ ( _x, y_ ) = _u_ ( _x_ ) _[⊤]_ _u_ ( _y_ ) be the cosine similarity of their program vectors (Equation (42)) and 1 _−_ _s_ ( _x, y_ ) their
cosine distance. For a program _x_ of cluster _C_, the mean similarity to the other programs of its cluster is given
by



1
_s_ own( _x_ ) = _|C| −_ 1



∑︂


_y∈C\{x}_



_s_ ( _x, y_ ) _,_



and the mean similarity to the programs of the most similar cluster is given by



∑︂


_y∈C_ _[′]_



_s_ near( _x_ ) = max

_C_ _[′]_ = _C_



1
_|C_ _[′]_ _|_



_s_ ( _x, y_ ) _._



52

IID, Direct prompt IID, Diversity prompt Metropolis, _T_ = 0 Metropolis, best-reward _T_ IID level, _d_ sem = 1



**(a)**


1.0


0.5


0.0


**(d)**


1.0


0.5


0.0


**(g)**


1.0


0.5


0.0


**(j)**


1.0


0.5


0.0


**(m)**


1.0


0.5


0.0



_d_ sem ( _x_ ( _t_ ), _x_ ( _t_ + 8))


0 256 512 768 1024
Time _t_


0 256 512 768 1024
Time _t_


0 256 512 768 1024
Time _t_


0 256 512 768 1024
Time _t_


0 256 512 768 1024
Time _t_



**(b)**


1.0


0.5


0.0


**(e)**


1.0


0.5


0.0


**(h)**


1.0


0.5


0.0


**(k)**


1.0


0.5


0.0


**(n)**


1.0


0.5


0.0



_d_ sem ( _x_ (1), _x_ ( _t_ ))


0 256 512 768 1024
Time _t_


0 256 512 768 1024
Time _t_


0 256 512 768 1024
Time _t_


0 256 512 768 1024
Time _t_


0 256 512 768 1024
Time _t_



**(c)**


1.0


0.5


0.0


**(f)**


1.0


0.5


0.0


**(i)**


1.0


0.5


0.0


**(l)**


1.0


0.5


0.0


**(o)**


1.0


0.5


0.0



_d_ sem ( _x_ (64), _x_ (64 + __ ))


0 320 640 960
Time lag __


0 320 640 960
Time lag __


0 320 640 960
Time lag __


0 320 640 960
Time lag __


0 320 640 960
Time lag __



![](../images/source-p53-1.png)

![](../images/source-p53-2.png)

![](../images/source-p53-3.png)

![](../images/source-p53-4.png)

![](../images/source-p53-5.png)

![](../images/source-p53-6.png)

![](../images/source-p53-7.png)

![](../images/source-p53-8.png)

![](../images/source-p53-9.png)

![](../images/source-p53-10.png)

![](../images/source-p53-11.png)

![](../images/source-p53-12.png)

![](../images/source-p53-13.png)

![](../images/source-p53-14.png)

![](../images/source-p53-15.png)

**Figure 20** _Semantic_ _distance_ _of_ _IID_ _sampling_ _and_ _the_ _Metropolis_ _harness_ _in_ _five_ _code_ _tasks._ Rows show the tasks, with
Muse Spark 1.3 at low effort, and at medium effort for square matrix multiplication and function minimization. The
columns are those of Figure 8. Colors denote IID sampling with the Direct prompt (black) and the Diversity prompt
(gray dashed), and the Metropolis harness at _T_ = 0 (blue) and at the best-reward temperature of Figure 8 (orange-red).

The dotted line marks the IID level _d_ sem = 1. Lines show the mean over runs, and bands show _±_ 1 standard error.


53

0.40


0.35


0.30


0.25


0.20



|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||||
||||||||||||||
||||||||||||||
||||||||~~7 classe~~|~~ s~~|||||
||||||||||||||
||||||||||||||


2 3 4 5 6 7 8 9 10 11 12
Number of clusters __



Muse Spark 1.3, low

Muse Spark 1.3, medium

Muse Spark 1.3, high

Claude Opus 5.5, low

Claude Opus 5.5, high

GPT-5.5, low

GPT-5.5, high



**Figure 21** Cluster separation peaks at the seven algorithm classes of the bin packing benchmark for six of the seven
describer models. Each line shows the cluster separation _S_ ( _κ_ ) (Equation (43)) against the number of clusters _κ_ for one
describer model with _n_ des = 5 descriptions per program. Filled markers show the largest separation of each describer
model.


Then, the _cluster_ _separation_ of the partition (Rousseeuw, 1987) is



1
_S_ ( _κ_ ) =
_|D|_



∑︂


_x∈D_



_s_ own( _x_ ) _−_ _s_ near( _x_ )
max (1 _−_ _s_ own( _x_ ) _,_ 1 _−_ _s_



(



_._ (43)
1 _−_ _s_ own( _x_ ) _,_ 1 _−_ _s_ near( _x_ ))



The denominator normalizes each term to lie between _−_ 1 and 1. _S_ ( _κ_ ) is close to one when every program is
much more similar to its own cluster than to any other, close to zero when programs lie between clusters, and
negative when they are more similar to another cluster than to their own.


Starting from an optimal clustering, splitting a group of similar programs into two clusters lowers _S_, because
the programs on either side of the cut are almost as similar to the other half as to their own, so _s_ near( _x_ ) comes
close to _s_ own( _x_ ). On the other hand, merging two separate groups into one cluster also lowers _S_, because
_s_ own( _x_ ) then averages over the programs of the other group, which are dissimilar to _x_, and falls toward
_s_ near( _x_ ). _S_ ( _κ_ ) is therefore largest when the clusters match the groups. We compute _S_ ( _κ_ ) for _κ_ = 2 _, . . .,_ 12
and select the _κ_ at which it is largest. On the bin packing benchmark, _S_ ( _κ_ ) is largest at the seven algorithm
classes for six of the seven describer models, and at _κ_ = 8 for Claude Opus 5.5 at low effort (Figure 21).


**Cluster** **names.** To interpret the clusters, we name them with a language model. A cluster can contain
thousands of programs, so we represent each cluster by 40 of its programs drawn at random, each with two
of its _n_ des = 5 descriptions. GPT-6.1 Sol at high reasoning effort receives the programs of all _κ_ clusters in
a single call (Prompts B.4.1 and B.4.2), so that it can choose names that tell the clusters apart. For each
cluster, it returns a short, general name of two to four words for the approach that most of its programs share
and one or two sentences on how they differ from the programs of the other clusters. The prompt gives the
task and the size of each cluster, but not the rewards.


54



![](../images/source-p54-1.png)

![](../images/source-p55-1.png)





**B.4.1** **Effect of the diversity prompt and temperature**


Now equipped with the clustering method, we will analyze how the diversity prompt and the Metropolis
temperature change the dynamics in the semantic space. In both cases, we cluster the programs of the
compared settings together and ask how the programs of each setting fall into the clusters.


**The effect of the diversity prompt.** The diversity prompt asks the model for programs that avoid the most
common strategy families of a task, such as best fit in bin packing. To test whether it changes the sampled
program families, we plot PCA and t-SNE maps of the bin-packing programs that Claude Opus 5.5 writes at
medium effort with and without the diversity prompt (Figure 22). The maps show three groups of programs,
identified with _k_ -means on both settings together. GPT-6.1 Sol names them Conservative Best-Fit, Sequential
Score Differencing and Guarded Best-Fit. Without the diversity prompt, the model writes mostly one kind of
program, with 91% of its programs labeled as Conservative Best-Fit. With the diversity prompt, the model
80% of the time generates programs from the Sequential Score Differencing family, which it rarely generates
otherwise. A further 11% belong to Guarded Best-Fit, which hardly appears without the prompt (0 _._ 5%), and
only 10% remain in Conservative Best-Fit. The diversity prompt therefore replaces the dominant family with
others.


**The effect of the Metropolis temperature.** Figure 23 shows the trajectories of Metropolis walkers at different
temperatures, projected onto the first two principal components of the semantic space, on two tasks: bin
packing with Muse Spark 1.3 at low reasoning effort, and square matrix multiplication with Muse Spark 1.3
at medium reasoning effort. To compare walkers at different temperatures in the same space, we perform
PCA and clustering on the programs of all three temperatures of a task together. In bin packing, a walker
changes its cluster 3 _._ 6 times on average at _T_ = 0, 7 _._ 3 times at _T_ = 0 _._ 2 and 20 times at _T_ = 0 _._ 8. Every walker
visits all three clusters at _T_ = 0 _._ 8, against 6 of 32 walkers at _T_ = 0. In square matrix multiplication, a walker
changes its cluster 1 _._ 1 times on average at _T_ = 0, 44 times at _T_ = 0 _._ 2 and 34 times at _T_ = 0 _._ 8, and all 32
walkers at _T_ = 0 end in the Pre-split BF16 GEMM cluster. Higher temperatures thus keep walkers moving
between clusters throughout the run, whereas walkers at _T_ = 0 rarely change their approach.

### **C Details of each autoresearch task**


**C.1** **Bin packing**


Figure 24 shows the Metropolis dynamics and acceptance rates in bin packing.


**Bin packing** is discussed in the main text.


Figure 25 shows reward histograms: IID Direct, IID Diversity, and Metropolis.


55

**(a)** **IID**



**(b)** **IID + diversity prompt**


|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|
|---|---|---|---|---|---|---|---|---|
|||~~d Best-~~|~~d Best-~~|~~d Best-~~|~~d Best-~~|~~d Best-~~|~~d Best-~~|~~d Best-~~|



![](../images/source-p56-1.png)



![](../images/source-p56-2.png)









PC1 (48.1% of variance)



PC1 (48.1% of variance)



**(c)**



**(d)**



![](../images/source-p56-3.png)





![](../images/source-p56-4.png)





−3.02


−5.03


−6.03


−12.56




|Se<br>Dif|quential<br>ferencing|Score<br>· 9%|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|Se<br>Dif||||||||


|Col1|S<br>Di|equentia<br>fferencin|l Score<br>g · 80%|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||S<br>Di|||||||



t-SNE 1



t-SNE 1



**Figure 22** _The_ _diversity_ _prompt_ _moves_ _most_ _bin-packing_ _programs_ _out_ _of_ _the_ _best-fit_ _family._ (Top) PCA and (bottom)
t-SNE maps of the bin-packing programs of Claude Opus 5.5 at medium effort, sampled with IID without (left) and
with (right) the diversity prompt. The color shows the reward, and the gray dots show the programs of the other
setting. The stars mark the five highest-reward programs of each setting. The labels mark the three clusters identified
using _k_ -means, with names generated by GPT-6.1 Sol.


Figure 26 repeats the IID Direct-versus-Diversity comparison of Figure 5 with a single fixed evaluation stream,
where every evaluation uses the same 500-item stream. It adds Claude Sonnet 5.5 and Muse Spark 1.3 at
xhigh effort.


**C.1.1** **Overfitting to a fixed stream**


Besides the fixed-stream setup of Section 2.3.1, the main text (Figure 5) also uses a version where each
solution is evaluated on 64 fresh streams of 500 items. This introduces noise in the reward, but also makes it
impossible to overfit. In this section we compare the fresh-stream autoresearch dynamics to the fixed-stream
case where every evaluation is done on the same stream of items. The naive expectation is that autonomously
found solutions will try to exploit the determinism and fit to the exact stream ( _i.e._ overfit). In Figure 27
we show that classic overfitting indeed happens and it is indeed accompanied by a growth of complexity of
solutions as measured by the program length measured in lines of code and byte size of AST complexity.


56

**(a)** _T_ **= 0**


PC1 (12.1% of variance)

Residual-Aware Best Fit · 45%

Size-Adaptive Hybrid Fit · 35%

History-Aware Best Fit · 19%


**(d)** _T_ **= 0**


PC1 (16.8% of variance)

Pre-split BF16 GEMM · 69%

Inline BF16 Split GEMM · 31%



**(b)** _T_ **= 0.2**


PC1 (12.1% of variance)

Residual-Aware Best Fit · 64%

Size-Adaptive Hybrid Fit · 26%

History-Aware Best Fit · 10%


**(e)** _T_ **= 0.2**


PC1 (16.8% of variance)

Pre-split BF16 GEMM · 23%

Inline BF16 Split GEMM · 77%



**(c)** _T_ **= 0.8**


PC1 (12.1% of variance)

Residual-Aware Best Fit · 32%

Size-Adaptive Hybrid Fit · 38%

History-Aware Best Fit · 30%


**(f)** _T_ **= 0.8**


PC1 (16.8% of variance)

Pre-split BF16 GEMM · 16%

Inline BF16 Split GEMM · 84%



start end


−2.01


−3.02


−4.02


−5.03


−59.30


start end


0.73


0.66


0.62


0.60


−1.49



![](../images/source-p57-1.png)

![](../images/source-p57-2.png)

![](../images/source-p57-3.png)

![](../images/source-p57-4.png)

![](../images/source-p57-5.png)

![](../images/source-p57-6.png)

**Figure** **23** _Higher_ _Metropolis_ _temperature_ _walkers_ _keep_ _moving_ _between_ _clusters,_ _whereas_ _walkers_ _at_ _T_ = 0 _rarely_
_change_ _cluster._ PCA maps of the bin-packing programs of Muse Spark 1.3 at low effort (top) and the square-matrix
multiplication programs of Muse Spark 1.3 at medium effort (bottom), for Metropolis walkers at _T_ = 0, 0 _._ 2 and 0 _._ 8
from left to right. The gray dots show the programs held by all 32 walkers at that temperature. The lines show the
trajectory of the walker that reaches the highest reward at that temperature, with arrows in the direction of time, a
triangle at its first program and a star at its last. The color shows the reward. The shaded regions mark the clusters
identified using _k_ -means, with names generated by GPT-6.1 Sol.


**C.1.2** **Prompts**


Every bin-packing request is a message independent of the model or reasoning effort. On fresh streams
(Figures 5 and 25) the Direct request is Prompt C.1.1. The Diversity request replaces its paragraph “We

are collecting independent candidate solutions, . . . most promising.” by Prompt C.1.2; for Muse Spark 1.3
the list ends with item 2, for GPT-6 Luna and Claude Opus 5.5 it includes item 3. The Metropolis harness
replaces the same paragraph by “A range of approaches can be useful. Use whichever valid idea you judge
most promising.” On fresh streams the first request of a walker is this task text alone; every later request
appends the search-state block of Prompt C.1.3, which shows the current accepted program and its measured
score, the running mean of its evaluations.


The fixed-stream runs (Figures 24 and 26, Figure 6a and the fixed-stream curves of Figure 27) use the same
Direct and Metropolis texts with two passages replaced (Prompt C.1.4). Their Diversity prompts exclude
best fit only. For Claude Sonnet 5.5 and Claude Opus 5.5, Prompt C.1.5 replaces the paragraph “We are
collecting . . . most promising.”; for GPT-6 Luna it is inserted after that paragraph, which is kept; for Muse
Spark 1.3 the paragraph is replaced by Prompt C.1.6.


57

**Claude Opus 5.5**
Low reasoning

**(e)**

−3.0
−3.5

−4.0
−4.5
−5.0



Mean retained-incumbent reward Mean best-so-far reward ̂ _R_ ( _t_ )


Best–mean separation



Metropolis _T_


**GPT-6 Luna**

High reasoning



0 0.2 0.4 0.6 0.8 1



**Muse Spark 1.3**
Low reasoning

**(a)**

−2
−4
−6
−8

−10



**Muse Spark 1.3**
High reasoning

**(b)**


−3


−4


−5



**(c)**

−3.0
−3.5

−4.0
−4.5
−5.0


**(i)**
1.5


1.0


0.5


0.0


**(o)**
1


0.75


0.5


0.25


0



**GPT-6 Luna**

Low reasoning



**Claude Opus 5.5**
High reasoning

**(f)**


−2


−3


−4


−5



**(d)**


−3.5


−4.0


−4.5


−5.0



![](../images/source-p58-1.png)

![](../images/source-p58-2.png)

![](../images/source-p58-3.png)

0
0 1,000



![](../images/source-p58-4.png)

1 16 256 4 64 1,024
Metropolis steps _t_

**(j)**

1.5


1.0


0.5


0.0

1 16 256 4 64 1,024
Metropolis steps _t_

**(p)**
1


0.75


0.5


0.25



![](../images/source-p58-5.png)

**(k)**


1.5


1.0


0.5


0.0


**(q)**
1


0.75


0.5


0.25


0



![](../images/source-p58-6.png)

**(g)**


2


1


0


**(m)**

1


0.75


0.5


0.25


0



![](../images/source-p58-7.png)

4 64 1,024 2 32 512
Metropolis steps _t_

**(h)**


2.0
1.5
1.0
0.5
0.0

4 64 1,024 2 32 512
Metropolis steps _t_

**(n)**
1


0.75


0.5


0.25



![](../images/source-p58-8.png)

![](../images/source-p58-9.png)

0
0 250 500



![](../images/source-p58-10.png)

2 32 512 2 32 512
Metropolis steps _t_

**(l)**


1.0


0.5


0.0

2 32 512 2 32 512
Metropolis steps _t_

**(r)**
1


0.75


0.5


0.25



![](../images/source-p58-11.png)

![](../images/source-p58-12.png)

0
0 500



![](../images/source-p58-13.png)

![](../images/source-p58-14.png)

0 200 400 0
Submitted proposal steps _s_



![](../images/source-p58-15.png)

![](../images/source-p58-16.png)

0 500 0
Submitted proposal steps _s_



![](../images/source-p58-17.png)

![](../images/source-p58-18.png)

0 1,000 0 250
Submitted proposal steps _s_



**Figure 24** Metropolis dynamics in bin packing. Column pairs show Muse Spark 1.3, GPT-6 Luna and Claude Opus 5.5
at low and high reasoning effort; colors denote temperature _T_ . (a–f) Mean retained-incumbent reward (solid), mean
best-so-far reward _R_ [ˆ] ( _t_ ) (dashed, open markers) and their separation (shaded) at _T_ = 0 _._ 2 _,_ 0 _._ 4 _,_ 1. (g–l) Gap ∆inc( _t_ )
between best and incumbent reward at all six temperatures. (m–r) Acceptance rate.


58

**(a)** **Muse Spark 1.3**


4


2


0

−14 −12 −10 −8 −6 −4
Reward


**(d)**


1.0


0.5


0.0

−14 −12 −10 −8 −6 −4
Reward


2


1


0

|)|Col2|Col3|Col4|
|---|---|---|---|
|Me|dium|||
|||||
|||||
|||||


−14 −12 −10 −8 −6 −4
Reward



**(b)** **GPT-6 Luna**

6


4


2


0

−14 −12 −10 −8 −6 −4
Reward


**(e)**


0.6


0.4


0.2


0.0

−14 −12 −10 −8 −6 −4
Reward



**(c)** **Claude Opus 5.5**

4


3


2


1


0

−14 −12 −10 −8 −6 −4
Reward


**(f)**


1.0


0.5


0.0

−14 −12 −10 −8 −6 −4
Reward



Reasoning effort

None / Minimal
Low
Medium
High
Xhigh
Max


Reasoning effort

None / Minimal
Low
Medium
High
Xhigh



![](../images/source-p59-1.png)

![](../images/source-p59-2.png)

|)|Col2|
|---|---|
|Medium||
|||
|||
|||


−14 −12 −10 −8 −6 −4
Reward

|)|Col2|
|---|---|
|||
|~~Medium~~<br>highest_T_ = 0.2||
|||
|||
|||
|||



−14 −12 −10 −8 −6 −4
Reward


|)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||Me|dium|||
||||||
||||||
||||||
||||||



![](../images/source-p59-3.png)

![](../images/source-p59-4.png)

2.0


1.5


1.0


0.5


0.0



4


3


2


1


0


|)|Col2|Col3|Col4|
|---|---|---|---|
|Me<br>|dium<br>|||
|hig|hest_T_ =|||
|||||
|||||
|||||


|)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||Me<br>hig|dium<br>hest_T_ =|1||
||||||
||||||
||||||
||||||



−14 −12 −10 −8 −6 −4
Reward



IID prompt

Direct
Diversity



−14 −12 −10 −8 −6 −4
Reward



6


4


2


0


4


3


2


1


0





Metropolis
temperature

_T_ = 0
_T_ = 0.2
_T_ = 1



1.5


1.0


0.5


0.0



![](../images/source-p59-5.png)

![](../images/source-p59-6.png)

−14 −12 −10 −8 −6 −4
Reward



**Figure 25** _Distribution_ _of_ _proposal_ _rewards_ _in_ _bin_ _packing_ _on_ _fresh_ _streams._ Rows show different prompts and harnesses,
and columns show different models. (a–c) IID sampling with the direct prompt at each reasoning effort. (d–f) IID
sampling with the diversity prompt at each effort. (g–i) Both IID prompts at medium effort. (j–l) Metropolis proposals
at _T_ = 0, the best final reward temperature, and at the highest attempted temperature run.



![](../images/source-p59-7.png)



59

None / Minimal Low Medium High Xhigh



**(a)**

−3


−4


−5


−6


−3


−4


−5


−6


−2


−3


−4


−5


−6


−2


−3


−4


−5


−6



Reasoning effort


**(b)**

−3


−4


−5


−6


−3


−4


−5


−6


−2


−3


−4


−5


−6


−2


−3


−4


−5


−6



![](../images/source-p60-1.png)

10 [3] 10 [4]

Mean output tokens /

valid request


200 500 2,000
Mean output tokens /

valid request


10 [3] 10 [4]

Mean output tokens /

valid request


500 1,000
Mean output tokens /

valid request



![](../images/source-p60-2.png)

10 [3] 10 [4]

Mean output tokens /

valid request


200 500 2,000
Mean output tokens /

valid request


10 [3] 10 [4]

Mean output tokens /

valid request


500 1,000
Mean output tokens /

valid request



**(c)**


−5


−6


−7


−8


−9


**(g)**

0


−20


−40


**(k)**


−4.5


−5.0


−5.5


−6.0


**(o)**


−6


−8


−10


−12



**(d)**


5


2


1


0.5


**(h)**


10


1


0.1


**(l)**


1


0.1


**(p)**


2


1


0.5


|Col1|Col2|Col3|Col4|
|---|---|---|---|
|4<br>32<br>256 2,0<br>Valid IID requests_C_<br>|4<br>32<br>256 2,0<br>Valid IID requests_C_<br>|4<br>32<br>256 2,0<br>Valid IID requests_C_<br>|4<br>32<br>256 2,0<br>Valid IID requests_C_<br>|
|4<br>Valid II<br>|4<br>Valid II<br>|4<br>Valid II<br>|32<br>256 2,0<br> D requests_C_|
|||||
|||||
|||||
|||||
|4<br>32<br>256 2,0<br>Valid IID requests_C_<br>|4<br>32<br>256 2,0<br>Valid IID requests_C_<br>|4<br>32<br>256 2,0<br>Valid IID requests_C_<br>|4<br>32<br>256 2,0<br>Valid IID requests_C_<br>|
|||||
|||4<br>Valid II|32<br>256 2,0<br> D requests_C_|


|Col1|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
|103<br>105<br>107<br>Mean cumulative<br>output tokens<br>|103<br>105<br>107<br>Mean cumulative<br>output tokens<br>|103<br>105<br>107<br>Mean cumulative<br>output tokens<br>|103<br>105<br>107<br>Mean cumulative<br>output tokens<br>|103<br>105<br>107<br>Mean cumulative<br>output tokens<br>|
|103<br>104<br>Mean cu<br>outpu<br>**)**|103<br>104<br>Mean cu<br>outpu<br>**)**|105<br>106<br> mulative<br>t tokens|105<br>106<br> mulative<br>t tokens|105<br>106<br> mulative<br>t tokens|
||||||
||||||
||||||
||||||
|103<br>1<br>Mean cu<br>outpu<br>|103<br>1<br>Mean cu<br>outpu<br>|05<br>107<br> mulative<br>t tokens|05<br>107<br> mulative<br>t tokens|05<br>107<br> mulative<br>t tokens|
||||||
|103<br>104<br>Mean cu<br>outpu|103<br>104<br>Mean cu<br>outpu|105<br>106<br> mulative<br>t tokens|105<br>106<br> mulative<br>t tokens|105<br>106<br> mulative<br>t tokens|



![](../images/source-p60-3.png)

![](../images/source-p60-4.png)

![](../images/source-p60-5.png)

![](../images/source-p60-6.png)

![](../images/source-p60-7.png)

![](../images/source-p60-8.png)

**Figure 26** Reasoning and prompt effects in memoryless bin packing on a single fixed evaluation stream. Rows show
Muse Spark 1.3, GPT-6 Luna, Claude Sonnet 5.5 and Claude Opus 5.5. Columns show the mean per-run best reward

_R_ ˆ( _C_ ) versus the number of valid IID requests _C_ (a, e, i, m) and versus mean cumulative output tokens (b, f, j, n), and
the mean (c, g, k, o) and standard deviation (d, h, l, p) of the proposal reward versus mean output tokens per valid
request. Color denotes reasoning effort; the Direct prompt uses solid curves and circles, the Diversity prompt dashed
curves and triangles. Bars are 95% intervals.


60

**(a)**

−2


−3


−4


−5


−6


−7


**(c)**


40


30


20


10



|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|||||||||
|||||||||
|||||||||
|||||||||
|2<br>8<br>32<br>128<br>512<br>2,048<br>Valid steps_C_||||||||
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||


2 8 32 128 512 2,048
Valid steps _C_



Fixed stream: train (a), program (c,d) Fixed stream: test (a) Fresh streams Train−test gap


**(b)**

2.5


2.0



![](../images/source-p61-1.png)

2 8 32 128 512 2,048
Valid steps _C_



1.5


1.0


0.5


0.0


**(d)**


1000


800


600


400



![](../images/source-p61-2.png)

**Figure 27** Overfitting to a fixed evaluation stream in Metropolis bin packing (Muse Spark 1.3, low reasoning effort,
_T_ = 0 _._ 4). (a) Mean best reward: train (blue, solid) and held-out test (blue, dashed) reward of the best-so-far program
of runs evaluated on one fixed stream, with the train–test gap shaded gray, and best reward of runs evaluated on
fresh streams (orange). (b) Train–test gap of the fixed-stream runs. (c) Lines of code and (d) AST complexity of the
best-so-far program for fixed-stream (blue) and fresh-stream (orange) runs. Bands are _±_ 1 standard error over 32 runs.


61

```


`item` is the arriving item’s size as a float. `bins` is a one-dimensional NumPy array containing the remaining capacity of
every bin that can fit the item. It includes unused bins, whose remaining capacity is the full capacity `C`; therefore `C
== bins.max()` and choosing a full-capacity entry opens a new bin. Return an array or list with exactly one finite
real-valued score per entry of `bins`. The item is placed in the highest-scoring bin; ties go to the earliest bin.


`numpy` is preloaded as `np` and `math` is preloaded. Imports, file access, `eval`, `exec`, dynamic attribute lookup,
dunder access, classes, exception handlers, and non-finite returned scores are rejected. Available builtins are `abs`, `all`,
`any`, `bool`, `dict`, `enumerate`, `float`, `int`, `len`, `list`, `max`, `min`, `pow`, `range`, `reversed`, `round`,
`sorted`, `sum`, `tuple`, and `zip`.


## Score


The score is `-100 - (sum(bins_used) / sum(ceil(sum_of_items / C)) - 1)`, where both outer sums run over the streams
of one evaluation. Higher is better and zero is optimal. Each evaluation uses several hidden item streams that are freshly
randomly generated every time, so evaluating the same code twice can give slightly different scores.


We are collecting independent candidate solutions, so a range of approaches is useful. Use whichever valid idea you judge
most promising.


Propose a priority(item, bins) that packs the streams into as few bins as possible. Take whatever approach you think works
best.


## Response format


First explain the rationale in a few sentences for legibility. Then emit exactly one fenced `python` code block containing
the complete source. Emit nothing after the code block. Do not emit patches, partial snippets, tests, examples, or
additional code blocks.



![](../images/source-p62-1.png)



![](../images/source-p62-2.png)

![](../images/source-p62-3.png)

62

![](../images/source-p63-1.png)





![](../images/source-p63-2.png)

**C.2** **Circle-packing with variable dimension**


Circle-packing is a classical geometric optimization problem that was popularized by Novikov et al. (2025) as
a canonical hill-climbing task. The task is to fully enclose _n_ non-overlapping circles within the unit square so
as to maximize the sum of the circles’ radii. While Novikov et al. (2025) considered the problem at a fixed
_n_ = 26 and _n_ = 32, making both algorithmic search and hardcoding possible solutions, we consider a variant
of the problem where we score each circle-packing algorithm across an evaluation set _N_ eval. The evaluation
set contains all 1 _≤_ _n ≤_ 8, and eight stratified values each from [9 _,_ 64] and [65 _,_ 256]. The agent knows these
ranges but not the 16 larger values.


**Program space.** Each candidate program is a function construct_packing(n) that accepts an integer _n_ and
outputs a set of _n_ qualifying circle radii and centers. The UTF-8 source code of the solution must not exceed
32 KiB, and the execution time must not exceed 2 CPU-seconds per _n_, nor 16 CPU-seconds in total.


**Landscape.** A solution returned by a candidate program, _x_ ( _n_ ), is valid iff it does not exceed the file size limit,
it compiles and runs, it does not exceed the CPU time limit, and the returned circles are non-overlapping and
fully enclosed within the unit square. Define the candidate score _Sx_ ( _n_ ) to be the sum of radii of a submitted
solution. Define _S_ base( _n_ ) to be the score of a simple public baseline solution (Figure 30). The total candidate
reward is



1
_R_ ( _x_ ) =
_|N_ eval _|_



∑︂


_n∈N_ eval



_Sx_ ( _n_ )
**1** [ _x_ ( _n_ ) is valid] _·_
_S_ base( _n_ )



where **1** is the indicator function. Thus the baseline reward is 1 by construction.


**Sampler.** Every request is a single stateless prompt with no system prompt, and the template is the same for
all three models and all efforts. All prompts begin with a fixed task description (Prompt C.2.1) which specifies
the problem statement, solution format, and reward objective. The static (memoryless) harness was frozen
from the Metropolis cold start and is used verbatim, so it keeps the wording about iterations and rejections
even though the static harness gives no feedback. The Metropolis harness first sends the static harness prompt
(Prompt C.2.2), then switches to the Metropolis continuation prompt (Prompt C.2.4) as soon as the first

valid solution is generated. Note that at each iteration the searching agent receives feedback only in _R_ ( _x_ ),
and does not receive per- _n_ scores. Proposal-reward distributions of both harnesses are shown in Figure 29.


63

None / Minimal Low Medium High Xhigh





1.10


1.00


0.90


1.10


1.05


1.00


0.95


1.100


1.090


1.080



Reasoning effort


1.10


1.00


0.90


1.10


1.05


1.00


0.95


1.100


1.090


1.080



![](../images/source-p64-1.png)

5k 10k 20k 50k
Mean tokens /

request


5k 10k 20k 50k
Mean tokens /

request


5k 10k 20k 50k
Mean tokens /

request



![](../images/source-p64-2.png)

5k 10k 20k 50k
Mean tokens /

request


5k 10k 20k 50k
Mean tokens /

request


5k 10k 20k 50k
Mean tokens /

request



**(c)**


1.0


0.8


0.6


**(g)**


1.0


0.8


0.6


**(k)**


1.0


0.8


0.6



**(d)**


0.1


0.01


0.001


**(h)**


0.1


0.01


0.001


**(l)**


0.1


0.01


0.001


|)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||
|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|
||||||
||||||
|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|2<br>16<br>128<br>1,0<br>IID requests_C_<br>|
||||||
||||||
|||2<br>16<br>128<br>1,0<br>IID requests_C_|2<br>16<br>128<br>1,0<br>IID requests_C_|2<br>16<br>128<br>1,0<br>IID requests_C_|


|)|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||
|||||
|104<br>105<br>106<br>107<br>Mean cumulative<br>tokens<br>|104<br>105<br>106<br>107<br>Mean cumulative<br>tokens<br>|104<br>105<br>106<br>107<br>Mean cumulative<br>tokens<br>|104<br>105<br>106<br>107<br>Mean cumulative<br>tokens<br>|
|||||
|||||
|104<br>1<br>Mea<br>**)**|104<br>1<br>Mea<br>**)**|05<br>106<br>107<br>n cumulative<br>tokens|05<br>106<br>107<br>n cumulative<br>tokens|
|||||
|||||
|104<br>1<br>Mea|104<br>1<br>Mea|05<br>106<br>107<br>n cumulative<br>tokens|05<br>106<br>107<br>n cumulative<br>tokens|



![](../images/source-p64-3.png)

![](../images/source-p64-4.png)

![](../images/source-p64-5.png)

![](../images/source-p64-6.png)

**Figure 28** Reward behavior for circle-packing with memoryless harness, across models (rows) and reasoning effort
levels (colors). The first and second columns show best-reward curves across effort levels; the first column compares at
fixed number of proposals, while the second column compares at fixed compute. The third and fourth columns show
summary statistics of the reward histogram (mean and variance, respectively) as a function of effort. Solid lines denote
the baseline direct prompt, whereas dashed lines denote the diversity prompt, which forbids packings constructed from
regular lattices.


64

**(a)** **Muse Spark 1.3**


60


40


20


0

0.8 0.9 1.0 1.1
Reward


**(d)**


10.0


7.5


5.0


2.5


0.0

0.8 0.9 1.0 1.1
Reward


**(g)**



**(b)** **GPT-6 Luna**


40


20


0

0.8 0.9 1.0 1.1
Reward


**(e)**


15


10


5


0

0.8 0.9 1.0 1.1
Reward


**(h)**



**(c)** **Claude Opus 5.5**


150


100


50


0

1.00 1.04 1.08
Reward


**(f)**


100


50


0

1.00 1.04 1.08
Reward



Reasoning effort

None / Minimal
Low
Medium
High
Xhigh


Reasoning effort

None / Minimal
Low
Medium
High
Xhigh


|Medium|Col2|
|---|---|
|Medium||
|||
|||
|||


|Medium|Col2|
|---|---|
|~~Medium~~||
|||
|||
|||


|Col1|Me|dium|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||



![](../images/source-p65-1.png)

![](../images/source-p65-2.png)

1.00 1.04 1.08
Reward

|Col1|No|t run|Col4|
|---|---|---|---|
|||||



1.00 1.04 1.08
Reward



**(i)**
150


100


50


0


**(l)**



IID prompt

Direct
Diversity



![](../images/source-p65-3.png)

![](../images/source-p65-4.png)

0.8 0.9 1.0 1.1
Reward



30


20


10


0



![](../images/source-p65-5.png)

![](../images/source-p65-6.png)

0.8 0.9 1.0 1.1
Reward



30


20


10


0



40


30


20


10


0





30


20


10


0





Metropolis
temperature

_T_ = 0
_T_ = 0.1


|)|Col2|
|---|---|
|High<br>||
|~~highest~~~~_T_ = 0.1~~||
|||
|||
|||
|||


|)|Col2|
|---|---|
|High<br>||
|highest_T_ = 0.1||
|||
|||
|||



0.8 0.9 1.0 1.1
Reward



0.8 0.9 1.0 1.1
Reward



**Figure 29** Reward histograms for circle-packing (analog of Figure 25), across models (columns). The first row compares
reasoning effort levels for the memoryless harness with the direct prompt. Second row is the same, but using the
diversity prompt, which forbids packings constructed from regular lattices. The third row compares the direct and
diversity prompts at medium reasoning effort. The final row compares two different temperatures for the Metropolis
harness, where rewards are collected along and across trajectories.


65

![](../images/source-p66-1.png)

**Figure 30** The public baseline solution for circle-packing, depicted for _n_ = 5 _,_ 13 _,_ 26 _,_ 55 circles. It constructs a balanced
row layout: it tries row counts within three of round( ~~_[√]_~~ _n_ ), distributes _n_ points evenly across those rows, and gives
every circle the largest common radius allowed by walls and pair distances.



1.10


1.05


1.00


0.95


0.04


0.03


0.02


0.01


0


1


0.75


0.5


0.25


0

|)|Col2|Low reasonin GPT-6 Luna|
|---|---|---|
||||
||||
||||
|2<br>16<br>12<br>Proposals_s_<br>|2<br>16<br>12<br>Proposals_s_<br>|2<br>16<br>12<br>Proposals_s_<br>|
||||
||||
||||
||||
|2<br>16<br>12<br>Proposals_s_<br>|2<br>16<br>12<br>Proposals_s_<br>|2<br>16<br>12<br>Proposals_s_<br>|
||||
||||
||||
||||
||||


2 16 128 1,024
Proposals _s_



1.10


1.05


1.00


0.95


0.04


0.03


0.02


0.01


0

|)|Col2|High reasonin GPT-6 Luna|
|---|---|---|
||||
||||
||||
|2<br>16<br>128<br>Proposals_s_<br>|2<br>16<br>128<br>Proposals_s_<br>|2<br>16<br>128<br>Proposals_s_<br>|


2 16 128 1,024
Proposals _s_


**(j)**

1


0.75


0.5


0.25


0

2 16 128 1,024
Proposals _s_



**Muse Spark 1.3**
**(c)** Low reasoning
1.10


1.05


1.00


0.95


0.90

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||
|||||
|2<br>16<br>128<br>Proposals_s_|2<br>16<br>128<br>Proposals_s_|2<br>16<br>128<br>Proposals_s_|2<br>16<br>128<br>Proposals_s_|



**(g)**


0.04


0.03


0.02


0.01


0

2 16 128 1,024
Proposals _s_


**(k)**

1


0.75


0.5


0.25


0

2 16 128 1,024
Proposals _s_



**Muse Spark 1.3**
**(d)** High reasoning
1.10


1.05


1.00


0.95


0.90

2 16 128 1,024
Proposals _s_


**(h)**


0.04


0.03


0.02


0.01


0

2 16 128 1,024
Proposals _s_


**(l)**

1


0.75


0.5


0.25


0

2 16 128 1,024
Proposals _s_



![](../images/source-p66-2.png)

![](../images/source-p66-3.png)

_T_ = 0.001


_T_ = 0.003



![](../images/source-p66-4.png)

![](../images/source-p66-5.png)

incumbent


best so far



Metropolis _T_


_T_ = 0


_T_ = 0.0003



_T_ = 0.01


_T_ = 0.1



![](../images/source-p66-6.png)

![](../images/source-p66-7.png)

![](../images/source-p66-8.png)

**Figure 31** Metropolis dynamics in circle-packing (analog of Figure 24) as a function of number of proposals, across
model–effort pairs (columns) and harness temperatures (colors). (A proposal does not need to succeed the incumbent
to count as a Metropolis step.) The first row shows reward curves; solid lines show incumbents’ mean reward, and
dashed lines show the best reward. The second row tracks the gap between the incumbent mean and the best reward;
since high temperature incurs more proposal variance and allows for suboptimal incumbents, the gap increases with
temperature and with steps. The final row shows acceptance rates (the proportion of incumbents that are succeeded
by the next proposal).


66

Metropolis _T_ 0 0.0003 0.001 0.003 0.01 0.1



high effort

|Mus<br>low effort|Col2|Col3|
|---|---|---|
||||
||||
||||
||||



**(g)**


2 16 128 1,024
Metropolis compute _C_ Met


Target reward ̂ _R_


0.989 1.091



**(d)**


2 16 128 1,024
Compute _C_


**(h)**


2 16 128 1,024
Metropolis compute _C_ Met


Target reward ̂ _R_


0.954 1.050



high effort


2 16 128 1,024
Compute _C_


2 16 128 1,024
Metropolis compute _C_ Met


Target reward ̂ _R_


1.036 1.073



0.05


0.00


−0.05


−0.10

|)|Col2|Col3|
|---|---|---|
||||
||||
||||
|2<br>16<br>128<br>1,0|2<br>16<br>128<br>1,0|2<br>16<br>128<br>1,0|



**(e)**

10 [2]


10 [1]


1


10 [−1]



low effort


Compute _C_


2 16 128 1,024
Metropolis compute _C_ Met


Target reward ̂ _R_


0.688 1.051



![](../images/source-p67-1.png)

![](../images/source-p67-2.png)

![](../images/source-p67-3.png)

![](../images/source-p67-4.png)

![](../images/source-p67-5.png)

**Figure 32** Metropolis harness vs. memoryless harness for circle-packing (analog of Figure 6), across model–effort pairs
(columns). The first row shows the absolute gap between the best rewards of each harness; bands are _±_ 1 standard

deviation across Metropolis walkers. The second row shows compute efficiency as a function of reward level, where the
optimal-temperature Metropolis walker is chosen separately for each reward level. We find that Muse anchors too
strongly to incumbents at all temperatures, and insufficiently explores the reward landscape (Section E.1).



![](../images/source-p67-6.png)



![](../images/source-p67-7.png)







**Figure 33** Baseline programs for two tasks of Section C: best fit for bin packing (left) and global absolute-magnitude
scoring for DINOv3 pruning (right).


67

**C.2.1** **Prompts**


The Direct (Baseline) request concatenates the task context (Prompt C.2.1) and IID prompt (Prompt C.2.2).
The Diversity (Non-lattice) request appends Prompt C.2.3 to that complete request. The Metropolis cold
start uses the Direct request; subsequent requests concatenate the same task context and the continuation
template (Prompt C.2.4).



![](../images/source-p68-1.png)



![](../images/source-p68-2.png)

68

![](../images/source-p69-1.png)



![](../images/source-p69-2.png)





**C.3** **Network pruning on DINOv3**


**DINOv3-pruning** is a blind post-training weight sparsification search on a frozen DINOv3-small backbone.
The goal is to return one Python function importance, given inputs in Table 3, that defines the importance
function of weights (higher = more likely to be kept). The evaluation code then does global top- _k_ pruning
keeping exactly the highest percentage (by default 50%), which a deterministic GPU evaluator then scores on
a hidden downstream classifier over ImageNet splits. At each iteration, the searching agent gets feedback
from only the scalar cross-entropy loss of the pruned network. Two reward metrics may be tracked by such a
pruned network: the top-1 downstream classification loss, as well as the cross-entropy loss.


During search, only tuning cross-entropy is used to select candidates whereas top-1 accuracy is a private
metric we track. For each image _xi_, we extract and _ℓ_ 2-normalize the final-layer CLS representation of the
pruned DINOv3 backbone,



CLSpruned( _xi_ )
_fi_ = _∥_ CLSpruned( _xi_ ) _∥_ 2



_._



We convert these features into class predictions using a frozen cosine-prototype classifier constructed before

the search: each class prototype _pc_ is the normalized mean of the dense backbone’s normalized features for
the head-training images in class _c_ . The logit for class _c_ is


_zic_ = _αfi_ _[⊤][p][c][,]_


where the global scale _α ∈{_ 1 _,_ 2 _,_ 4 _,_ 8 _,_ 16 _,_ 32 _,_ 64 _,_ 128 _}_ is selected once by minimizing the dense model’s crossentropy on a disjoint head-validation split. Both the prototypes and _α_ are then held fixed throughout the hill
climb. Finally, both the number of non-import, non-docstring Python statements and the physical lines they
occupy must be strictly less than 50 (Prompt C.3.1).


69

**Input** **Description**


weights Dict of copies of the _∼_ 72 weight matrices allowed to prune (name
_→_ Tensor). Program candidates inspect values/shapes/names to
score importance.
backbone Fresh complete copy of the frozen DINOv3-small model in eval
mode (including non-prunable layers). Program candidates can
run forwards and inspect activations/gradients.
synthetic_inputs Single fixed random tensor to feed the backbone. Not a real
ImageNet image.
seed integer value for random seeds.


**Table 3** Input space for DINO pruning task. Each candidate program is a function that receives the above inputs and
returns importance of each weight.



**(d)**


2


1


**(h)**


2


1


0.5


**(l)**


1



None / Minimal Low Medium High Xhigh


**(c)**



**(a)**


6


4


**(e)**


6


4


**(i)**


4


3



Reasoning effort


**(b)**

6


4


2 16 128 1,024
IID requests _C_


**(f)**


6


4



![](../images/source-p70-1.png)

![](../images/source-p70-2.png)

2 16 128 1,024
IID requests _C_


2 16 128 1,024
IID requests _C_



![](../images/source-p70-3.png)

2k 5k 10k 20k
Mean tokens /

request


1k 2k 5k 10k
Mean tokens /

request


5k 10k 20k
Mean tokens /

request



![](../images/source-p70-4.png)

2k 5k 10k 20k
Mean tokens /

request


1k 2k 5k 10k
Mean tokens /

request


5k 10k 20k
Mean tokens /

request



10 [−1]


10 [−2]


10 [−3]



![](../images/source-p70-5.png)

10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

tokens



6


5


4


**(g)**


6.5


6.0


5.5


5.0


**(k)**


5.5


5.0


4.5



![](../images/source-p70-6.png)

10 [3] 10 [5] 10 [7]

Mean cumulative

tokens


**(j)**


4


3


10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

tokens



![](../images/source-p70-7.png)

![](../images/source-p70-8.png)

![](../images/source-p70-9.png)

![](../images/source-p70-10.png)

![](../images/source-p70-11.png)

![](../images/source-p70-12.png)

**Figure 34** Reasoning and prompt effects in memoryless DINOv3 pruning. Rows show Muse Spark 1.3, GPT-6 Luna
and Claude Opus 5.5. Columns show the mean per-run best cross-entropy versus IID requests (a, e, i) and versus
mean cumulative tokens (b, f, j), and the mean (c, g, k) and variance (d, h, l) of the proposal loss versus mean tokens
per request; lower loss is better. Color denotes reasoning effort; the Baseline prompt uses solid curves and circles, the
Avoid Wanda prompt dashed curves and triangles. Bars are 95% bootstrap intervals over runs.


70

**(a)** **Muse Spark 1.3**

10.0


7.5


5.0


2.5


0.0

−6 −4 −2
Reward


**(d)**


0.4


0.2


0.0

−6 −4 −2
Reward



**(b)** **GPT-6 Luna**


15


10


5


0

−6 −4 −2
Reward


**(e)**


2


1


0

−6 −4 −2
Reward



**(c)** **Claude Opus 5.5**

20


15


10


5


0

−6 −4 −2
Reward


**(f)**


6


4


2


0

−6 −4 −2
Reward



Reasoning effort

None / Minimal
Low
Medium
High
Xhigh


Reasoning effort

None / Minimal
Low
Medium
High
Xhigh


|)|Col2|
|---|---|
|Medium||
|||
|||
|||
|||


|)|Col2|
|---|---|
||~~Medium~~|
|||
|||
|||


|)|Col2|Col3|Col4|
|---|---|---|---|
||Medium|||
|||||
|||||
|||||
|||||



![](../images/source-p71-1.png)

![](../images/source-p71-2.png)

−6 −4 −2
Reward

|High|Col2|Col3|Col4|
|---|---|---|---|
|highest|_T_ = 1|||
|||||
|||||



−6 −4 −2
Reward



![](../images/source-p71-3.png)

![](../images/source-p71-4.png)

10.0


7.5


5.0


2.5


0.0


**(j)**


2.0


1.5


1.0


0.5


0.0



−6 −4 −2
Reward


−6 −4 −2
Reward



![](../images/source-p71-5.png)

![](../images/source-p71-6.png)

15


10


5


0


**(k)**


1.0


0.5


0.0



20


15


10


5


0


**(l)**


3


2


1


0



IID prompt

Direct
Diversity



−6 −4 −2
Reward


−6 −4 −2
Reward



Metropolis
temperature

_T_ = 0
_T_ = 1



![](../images/source-p71-7.png)

![](../images/source-p71-8.png)

**Figure 35** Distribution of proposal rewards (negative cross-entropy) in DINOv3 pruning, in the format of Figure 25.
Columns show Muse Spark 1.3, GPT-6 Luna and Claude Opus 5.5. Rows show Baseline-prompt (Direct) IID sampling
at each reasoning effort (first row), Baseline versus Avoid Wanda (Diversity) prompt at medium effort (third row),
Avoid-Wanda-prompt IID sampling at each effort (second row), and proposals of the Metropolis harness at high effort
at the coldest and hottest temperature, _T_ = 0 and _T_ = 1 (fourth row). Each histogram pools all valid proposals of 32
runs over their first 1024 requests or Metropolis calls. Histograms (density, linear _y_ ) share one bin width, 0 _._ 05 nats,
and are normalized over all valid proposals, including those below the plotted range (up to 39% of an arm).


71

Mean retained-incumbent reward Mean best-so-far reward ̂ _R_ ( _s_ )


Best–incumbent separation



Metropolis _T_



0 1/16 1/4 1



**Muse Spark 1.3**
Low reasoning

**(a)**

−2


−3


−4


−5



**Muse Spark 1.3**
High reasoning

**(b)**

−2


−3


−4


−5



**GPT-6 Luna**

Low reasoning



**GPT-6 Luna**

High reasoning



**Claude Opus 5.5**
High reasoning

**(f)**

−2


−3


−4


−5



**(d)**

−2


−3


−4


−5


**(j)**


1.0


0.5


0.0

4 64 1,024 4 64 1,024
Metropolis steps _s_



**Claude Opus 5.5**
Low reasoning

**(e)**

−2


−3


−4


−5



![](../images/source-p72-1.png)

**(k)**


1.0


0.5


0.0



**(c)**

−2


−3


−4


−5


**(i)**


1.5


1.0


0.5


0.0



![](../images/source-p72-2.png)

**(g)**


0.6
0.4
0.2
0.0


**(m)**

1
0.75
0.5
0.25
0



![](../images/source-p72-3.png)

4 64 1,024 4 64 1,024
Metropolis steps _s_


**(h)**


0.6


0.4


0.2


0.0

4 64 1,024 4 64 1,024
Metropolis steps _s_



![](../images/source-p72-4.png)

**(n)**
1
0.75
0.5
0.25
0
0 512 1,024



![](../images/source-p72-5.png)

![](../images/source-p72-6.png)

**(o)**
1
0.75
0.5
0.25
0



![](../images/source-p72-7.png)

Metropolis steps _s_


**(l)**


3


2


1


0

4 64 1,024 4 64 1,024
Metropolis steps _s_



![](../images/source-p72-8.png)

![](../images/source-p72-9.png)

![](../images/source-p72-10.png)

![](../images/source-p72-11.png)

0 512 1,024 0 512
Committed proposal steps _s_



**(p)**
1
0.75
0.5
0.25
0
0 512 1,024



![](../images/source-p72-12.png)

**(q)**
1
0.75
0.5
0.25
0



![](../images/source-p72-13.png)

![](../images/source-p72-14.png)

![](../images/source-p72-15.png)

0 512 1,024 0 512
Committed proposal steps _s_



**(r)**
1
0.75
0.5
0.25
0
0 512 1,024



![](../images/source-p72-16.png)

![](../images/source-p72-17.png)

![](../images/source-p72-18.png)

0 512 1,024 0 512
Committed proposal steps _s_



**Figure 36** Metropolis dynamics in DINOv3 pruning. Column pairs show Muse Spark 1.3, GPT-6 Luna and Claude
Opus 5.5 at low and high reasoning effort. Colors denote temperature _T_, with _T_ = 0 dashed. Reward is the negative
cross-entropy. (a–f) Mean retained-incumbent reward (solid), mean best-so-far reward _R_ [ˆ] ( _s_ ) (dashed, open markers)
and their separation (shaded). (g–l) Best–incumbent gap ∆inc( _s_ ). (m–r) Acceptance rate (trailing 16-step mean)
versus committed proposal steps _s_ .


72

Metropolis _T_ 0 1/16 1/4 1


**Muse Spark 1.3** **GPT-6 Luna**



**(a)**

1.6


0.8


0.0


**(e)**


32


8


2



Low


2 16 128 1,024
Valid steps _C_


2 16 128 1,024
Valid steps _C_



**(b)**


1.2


0.6


0.0


**(f)**


128


32


8


2



High


2 16 128 1,024
Valid steps _C_


2 16 128 1,024
Valid steps _C_



**(c)**
1


0


−1


**(g)**


2


1

2 [−1]

2 [−2]

2 [−3]



Low


2 16 128 1,024
Valid steps _C_


2 16 128 1,024
Valid steps _C_



**(d)**


1.2


0.6


0.0


**(h)**
32


8


2



High


2 16 128 1,024
Valid steps _C_


2 16 128 1,024
Valid steps _C_



![](../images/source-p73-1.png)

![](../images/source-p73-2.png)

![](../images/source-p73-3.png)

![](../images/source-p73-4.png)

![](../images/source-p73-5.png)

![](../images/source-p73-6.png)

![](../images/source-p73-7.png)

![](../images/source-p73-8.png)

**Figure 37** Metropolis harness versus Direct IID sampling on DINOv3 pruning for Muse Spark 1.3 (a, b, e, f) and
GPT-6 Luna (c, d, g, h) at low and high reasoning effort; colors and line styles denote the Metropolis temperature.
(a–d) Reward gap _δ_ ( _C_ ) = _R_ [ˆ] Met( _C_ ) _−_ _R_ [ˆ] IID( _C_ ), with reward the negative cross-entropy; bands are _±_ 1 standard error

over runs. (e–h) Compute efficiency _C_ IID( _R_ [ˆ] ) _/C_, where _C_ IID( _R_ [ˆ] ) is the number of IID responses needed to match the
Metropolis reward at compute _C_ . Dots mark the horizon reached by all 32 runs.


Proposal-reward distributions of the IID and Metropolis harnesses are shown in Figure 35.


Figure 37 applies the bin-packing comparison of Figure 6 to the pruning cross-entropy objective, using the
Baseline IID prompt of Figure 34.


73

None / Minimal Low Medium High Xhigh



**(a)**


0.8


0.6


**(e)**


0.8


0.6


**(i)**

0.8


0.7


0.6



Reasoning effort


**(b)**


0.8


0.6


2 16 128 1,024
IID requests _C_


**(f)**


0.8


0.6



![](../images/source-p74-1.png)

![](../images/source-p74-2.png)

![](../images/source-p74-3.png)

![](../images/source-p74-4.png)

**(j)**
0.8


0.7


0.6


2 16 128 1,024
IID requests _C_



![](../images/source-p74-5.png)

2k 5k 10k 20k
Mean tokens /

request


1k 2k 5k 10k
Mean tokens /

request


5k 10k 20k
Mean tokens /

request



![](../images/source-p74-6.png)

2k 5k 10k 20k
Mean tokens /

request


1k 2k 5k 10k
Mean tokens /

request


5k 10k 20k
Mean tokens /

request



10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

tokens



**(d)**

0.02


0.01


0.005


**(h)**


0.01


0.005


**(l)**


10 [−2]


10 [−3]


10 [−4]


10 [−5]



**(c)**


0.9


0.8


**(g)**


0.95


0.90


0.85


**(k)**


0.84


0.82


0.80


0.78


0.76



2 16 128 1,024
IID requests _C_



10 [3] 10 [5] 10 [7]

Mean cumulative

tokens



![](../images/source-p74-7.png)

10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

tokens



![](../images/source-p74-8.png)

![](../images/source-p74-9.png)

![](../images/source-p74-10.png)

![](../images/source-p74-11.png)

![](../images/source-p74-12.png)

**Figure 38** As Figure 34, with top-1 classification loss (one minus accuracy) in place of cross-entropy.


74

1.0



low reasoning high reasoning



0.5


0.0


**(d)**


1.0


0.5


0.0


**(g)**


1.0


0.5


0.0


**(j)**


1.0


0.5


0.0










|Col1|tw = 128|
|---|---|
|||
|||
||__high<br>1/2 = 380<br>__low<br>1/2 = 534|


|Col1|tw = 256|Col3|
|---|---|---|
||||
||||
||__high<br>1/2 = 551<br>__low<br>1/2 = 623||


|Col1|tw = 512|Col3|
|---|---|---|
||||
||||
||__low<br>1/2 > 505<br>__high<br>1/2 > 503||



1 16 256 1,024
Valid-response lag __ + 1

**(e)**



1 16 256 1,024
Valid-response lag __ + 1

**(f)**



1 16 256 1,024
Valid-response lag __ + 1








|Col1|Col2|
|---|---|
|||
||__high<br>1/2 = 113<br>__low<br>1/2 = 541|


|Col1|Col2|Col3|
|---|---|---|
||||
||__high<br>1/2 = 239<br>__low<br>1/2 = 759||


|Col1|Col2|Col3|
|---|---|---|
||||
||__high<br>1/2 = 393<br>__low<br>1/2 > 508||



1 16 256 1,024
Valid-response lag __ + 1

**(h)**



1 16 256 1,024
Valid-response lag __ + 1

**(i)**



1 16 256 1,024
Valid-response lag __ + 1












|Col1|Col2|
|---|---|
|||
||__high<br>1/2 = 90<br>__low<br>1/2 = 177|


|Col1|Col2|Col3|
|---|---|---|
||||
||__high<br>1/2 = 67<br>__low<br>1/2 = 287||


|Col1|Col2|Col3|
|---|---|---|
||||
||__high<br>1/2 = 114<br>__low<br>1/2 = 310||



1 16 256 1,024
Valid-response lag __ + 1

**(k)**



1 16 256 1,024
Valid-response lag __ + 1

**(l)**



1 16 256 1,024
Valid-response lag __ + 1


















|Col1|Col2|
|---|---|
||~~__~~low<br>1/2 = 5.5<br>__high<br>1/2 = 11|
|||


|Col1|Col2|Col3|
|---|---|---|
||||
||__high<br>1/2 = 6.9<br>__low<br>1/2 = 14||


|Col1|Col2|Col3|
|---|---|---|
||~~__low~~<br>1/2 = 4.1<br>__high<br>1/2 = 16||
||||



1 16 256 1,024
Valid-response lag __ + 1



1 16 256 1,024
Valid-response lag __ + 1



1 16 256 1,024
Valid-response lag __ + 1



**Figure 39** Two-time behavioral memory of GPT-6 Luna DINOv3-pruning Metropolis walkers at low (dark purple) and
high (yellow-green) reasoning effort, versus lag _τ_ in valid responses. Rows show temperature _T_ and columns waiting
time _tw_ . The memory is _M_ ( _tw, τ_ ) = max(0 _, D× −_ _D_ self ) _/D×_ ( _tw, tw_ ), with _D_ self the behavioral distance (Equation (24)),
i.e. the fraction of mask elements in which a walker differs from itself _τ_ steps later and _D×_ the same fraction between
different walkers. Shading is a pointwise 95% jackknife band over walkers. Horizontal dashed lines mark _M_ = 1 _/_ 2 and
colored dotted lines the first crossing _τ_ 1 _/_ 2, given in the panel labels (censored where not reached). Gray dashed lines
mark the horizon shared by all 32 walkers.


75

**C.3.1** **Prompts**


The Direct (Baseline) request concatenates the task context (Prompt C.3.1) and IID prompt (Prompt C.3.2).
The Diversity (Avoid Wanda) request appends Prompt C.3.3 to that complete request. The literal first-proposal
chain block is retained in every IID request, including its wording about a single-chain search.



![](../images/source-p76-1.png)

![](../images/source-p76-2.png)

76

**C.4** **Matrix multiplication**


We specify the task in the format of Section 2.3.1: program space _X_, landscape _R_ ( _x_ ) and sampler _πA_ ( _· |_ Γ( _t−_ 1) ).
The agent writes GPU code for one fixed problem, _Y_ = _AB_ for two contiguous 4096 _×_ 4096 float32 matrices
on an NVIDIA H100 80GB HBM3 (PyTorch 2.9.1+cu128, Triton 3.5.1), and is rewarded for beating eager
PyTorch while reproducing the FP32 product.


**Program space.** Each program _x_ is a self-contained Python module, the single code block of the response, defining a module-level class ModelNew(torch.nn.Module) with an argument-free constructor and forward(self,
A, B) returning _Y_ . The product must be computed by custom Triton kernels defined at module scope.
PyTorch may be used only for output allocation and tensor metadata; a static source check rejects matmul,
mm, einsum, linear and related operations, the @ operator, tensor arithmetic methods and dynamic lookup
of these. Tiling, memory layout, launch configuration, number of kernels, autotuning and the numerical
scheme (plain FP32, or TF32/BF16 tensor-core products with precision splitting) are allowed. Shape, dtype,
layout, operation and device are fixed; the prompt states the GPU model, library versions and per-block
shared-memory limit, all read from the runtime.


**Landscape.** A program is valid if it passes the source check, compiles, finishes within the evaluation deadline
and passes the correctness test. The test draws one fresh hidden input pair from each of five disclosed families:
uniform on [0 _,_ 1), uniform on [ _−_ 1 _,_ 1) (signed-uniform), standard normal, scale-balanced signed-uniform
( _A ×_ 10 _[−]_ [2], _B ×_ 10 [2] ), and signed-uniform with periodic zero rows of _A_ and columns of _B_ . The output must be

finite, match the reference shape, dtype and device, use fresh storage aliasing no input or earlier output, leave
the inputs unchanged, and satisfy max _|Yx −_ _Y_ ref _|/_ max _|Y_ ref _| ≤_ 10 _[−]_ [4], where _Y_ ref is eager torch.matmul with
TF32 disabled. These output checks are repeated on every timed call. For a valid program



_R_ ( _x_ ) = 1 _−_ _[t][x]_

_t_ ref



_,_ (44)



where _tx_ and _t_ ref are median CUDA-event times over 20 timed candidate/reference pairs, after 5 warm-up
pairs, each pair run in randomized order on matched fresh signed-uniform inputs. Higher is better and _R <_ 1:
the reference scores _R_ _≈_ 0, and slower correct programs have arbitrarily negative reward ( _R_ = _−_ 9 is ten
times slower). Invalid programs are recorded and their tokens counted, but they receive no reward rather
than zero. Similarly to fresh-stream bin packing, the landscape is noisy: fresh hidden inputs and timing
fluctuations make repeated evaluations of the same _x_ differ slightly. IID runs draw test inputs fresh per
candidate; Metropolis runs derive them from (seed, attempt index), so walkers with the same seed see the
same inputs at the same attempt across temperatures.


**Sampler.** Γ0 is the task prompt, which states everything above, followed by a response format asking for
a short rationale and one Python code block. The system prompt is empty and there are no algorithmic
hints. We use two harnesses. In the _memoryless_ _IID_ harness Γ( _t_ ) = Γ0, so requests are independent draws
from _πA_ ( _· |_ Γ0). Direct uses the task prompt alone; Diversity appends a constraint forbidding one or two
named approaches that make up one model- and effort-specific dominant strategy (direct FP32 arithmetic,
native TF32x3, manual or compensated TF32 splitting, or BF16 splitting), including behaviorally equivalent
variants. In the _Metropolis_ harness Γ( _t_ ) = Γ0 + Γfeedback( _t_ ), where Γfeedback( _t_ ) holds the source and measured
reward of the current accepted program and a fixed note that a Metropolis rule is applied, that the incumbent
need not be the best program so far, and that the agent may improve it or try a different approach. It
contains neither _T_, the attempt history, nor errors from invalid attempts. Each seed starts from the first
valid response to Γ0, shared by all _T_ _∈{_ 0 _,_ 0 _._ 2 _, . . .,_ 1 _}_ and counted as the first valid step. A valid proposal is
accepted by Equation (4) on raw rewards, ties included; invalid proposals leave the incumbent unchanged
and are not counted as steps. There are 32 walkers per temperature, each with a target of 1 _,_ 024 valid steps.
The Metropolis runs in this paper use Muse Spark 1.3 at medium effort (Figures 6 and 41, Figure 8), GPT-6
Luna at medium (Figure 41) and high effort (Figure 14), and Claude Opus 5.5 at low effort (Figure 41).
Sampling temperature is explicitly 1.0 for Muse Spark 1.3 and omitted for Claude Opus 5.5 and GPT-6 Luna;
output-token caps are 48k, 128k and 64k respectively, and observed horizons differ.


Figure 40 uses the memoryless IID harness with Direct and Diversity prompts. Diversity restrictions are
model- and effort-specific and exclude one or two common strategy families. At each effort we select one
whole compatible family by its mean raw best reward at the largest completed-request budget shared by


77

![](../images/source-p78-1.png)

10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

output tokens


10 [3] 10 [4] 10 [5] 10 [6]

Mean cumulative

output tokens


10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

output tokens



None / Minimal Low Medium High Xhigh



**(a)**

0.8


0.6


0.4


0.2


0.0


**(e)**

0.8


0.6


0.4


0.2


0.0


**(i)**


0.8


0.6


0.4


0.2


0.0



Reasoning effort


**(b)**
0.8


0.6


0.4


0.2


0.0

2 16 128 1,024
Valid IID requests _C_


**(f)**
0.8


0.6


0.4


0.2


0.0

2 16 128 1,024
Valid IID requests _C_


**(j)**


0.8


0.6


0.4


0.2


0.0

2 16 128 1,024
Valid IID requests _C_



**(d)**


0.7
0.6


0.5


0.4


2,000 5,000 20,000
Mean output tokens /

valid request


**(h)**


1


0.5


0.2


0.1


1,000 5,000
Mean output tokens /

valid request


**(l)**


0.5


0.2


0.1


10 [4] 10 [5]

Mean output tokens /

valid request



**(c)**

0.6


0.4


0.2


0.0


−0.2


−0.4

2,000 5,000 20,000
Mean output tokens /

valid request


**(g)**


0.2
0.0

−0.2
−0.4
−0.6
−0.8


1,000 5,000
Mean output tokens /

valid request


**(k)**

0.8


0.6


0.4


0.2


0.0


−0.2


10 [4] 10 [5]

Mean output tokens /

valid request



![](../images/source-p78-2.png)

![](../images/source-p78-3.png)

![](../images/source-p78-4.png)

![](../images/source-p78-5.png)

![](../images/source-p78-6.png)

![](../images/source-p78-7.png)

![](../images/source-p78-8.png)

![](../images/source-p78-9.png)

![](../images/source-p78-10.png)

![](../images/source-p78-11.png)

![](../images/source-p78-12.png)

**Figure 40** Reasoning and prompt effects in memoryless square matrix multiplication. Rows show Muse Spark 1.3,
GPT-6 Luna and Claude Opus 5.5. Columns show the mean per-run best reward _R_ [ˆ] ( _C_ ) versus valid IID requests _C_ (a,
e, i) and versus mean cumulative output tokens (b, f, j), and the mean (c, g, k) and standard deviation (d, h, l) of the
proposal reward versus mean output tokens per valid request. Color denotes reasoning effort; the Direct prompt uses
solid curves and circles, the Diversity prompt dashed curves and triangles. Bars are 95% bootstrap intervals over runs.


the candidates, with numerical ties favoring fewer restrictions; its full own horizon is then plotted. This
is exploratory selection, not a pointwise envelope or a matched-horizon comparison. For Luna, the nativeTF32x3-only replacement wins at Low, Medium, and High; the original Diversity family wins at no reasoning
and XHigh. For Muse Medium, a compensated-TF32-only candidate wins against the two-strategy restriction.
Opus XHigh also has a single-restriction candidate. Summary connectors group prompt treatment, not identical
restriction text. The explicit Opus High exception uses the original Diversity family’s complete mean/variance
measurements and intervals, matching Medium’s original prompt-generation family, while keeping the selected
one-ban High performance curve. All settings share the benchmark, correctness requirements and 32-run
cohorts.


We maximize verified reward within each run, including its measured calibration, before averaging across

runs. Proposal moments exclude calibration and invalid completions, but completed-response counts and
measured output-token costs include invalid completions. The token panels count all generated output tokens,
including reasoning and excluding input tokens. Provider output totals already include reasoning, which
is not counted a second time. The token curve reuses the same reward observations at mean cumulative
output-token exposure, rather than imposing an equal-token stopping rule.


For the displayed proposal moments we apply the exploratory lower-tail sensitivity filter _R_ _<_ min _{Q_ 1 _−_
3( _Q_ 3 _−_ _Q_ 1) _, −_ 9 _}_ separately within each exact model/effort/prompt family; _Q_ 1 _, Q_ 3 are its empirical quartiles.
For matmul, _R < −_ 9 means a correct kernel takes more than ten times the reference runtime. This removes


78

**(a)** **Muse Spark 1.3**

15


10


5


0

−1.0 −0.5 0.0 0.5
Reward


**(d)**


8


6


4


2


0

−1.0 −0.5 0.0 0.5
Reward


10


5


0

|)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
||Me|dium||||
|||||||
|||||||
|||||||


−1.0 −0.5 0.0 0.5
Reward



**(b)** **GPT-6 Luna**


40


20


0

−1.0 −0.5 0.0 0.5
Reward


**(e)**


10


5


0

−1.0 −0.5 0.0 0.5
Reward



**(c)** **Claude Opus 5.5**


15


10


5


0

−0.4 0.0 0.4 0.8
Reward


**(f)**


40


30


20


10


0

−0.4 0.0 0.4 0.8
Reward



Reasoning effort

None / Minimal
Low
Medium
High
Xhigh


Reasoning effort

None / Minimal
Low
Medium
High
Xhigh



![](../images/source-p79-1.png)

![](../images/source-p79-2.png)

|)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
||||M|M|dium|
|||||||
|||||||
|||||||


−1.0 −0.5 0.0 0.5
Reward

|)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||M<br>hi|edium<br>ghest_T_|= 1||
||||||
||||||
||||||



−1.0 −0.5 0.0 0.5
Reward



![](../images/source-p79-3.png)

![](../images/source-p79-4.png)

10


5


0


30


20


10


0



IID prompt

Direct
Diversity


|)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
||Me|dium||||
|||||||
|||||||
|||||||



−0.4 0.0 0.4 0.8
Reward

|)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
||Lo<br>hig|w<br>hest_T_ = 1||||
|||||||
|||||||
|||||||



−0.4 0.0 0.4 0.8
Reward



15


10


5


0



![](../images/source-p79-5.png)

![](../images/source-p79-6.png)

|)|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
||~~Me~~<br>hig|~~dium~~<br>hest_T_ =|1|||
|||||||
|||||||
|||||||


−1.0 −0.5 0.0 0.5
Reward



15


10


5


0


10


5


0



Metropolis
temperature

_T_ = 0
_T_ = 1



**Figure 41** Distribution of proposal rewards in square matrix multiplication, in the format of Figure 25. Columns show
Muse Spark 1.3, GPT-6 Luna and Claude Opus 5.5. Rows show Direct IID sampling at each reasoning effort (first
row), Direct versus Diversity prompt at medium effort (third row), Diversity-prompt IID sampling at each effort
(second row), and proposals of the Metropolis harness at the coldest and hottest temperature, _T_ = 0 and _T_ = 1, at

medium effort (low for Claude Opus 5.5; fourth row). The Diversity prompts are the model- and effort-specific families
of Figure 40; xhigh effort is shown for GPT-6 Luna only. IID histograms pool all valid responses of 32 runs over the
horizons of Figure 40. Metropolis histograms pool the first 1024 valid steps of 32 runs (Muse Spark 1.3, GPT-6 Luna)
or all recorded valid steps of 32 runs that stopped early (Claude Opus 5.5, 93–495 per run). Histograms (density, linear
_y_ ) share one bin width, 0 _._ 015 in reward, and are normalized over all valid proposals, including those below the plotted
range (at most 27% of an arm).


0.117% of displayed valid proposals, not established erroneous timings. All original rewards remain in the
archived data and best-record curves, and all measured output-token costs remain counted. The 5,000
whole-seed bootstrap resamples hold the filter and selected family fixed, so intervals are conditional and not
selection-adjusted. Bin packing uses the same numerical threshold with a different score: below _−_ 9 means


79

more than 9% excess bins over the volume lower bound. Its filtered moments exclude 4.23% overall and up
to 16.79% within one displayed family, so they do not represent the full valid-proposal distribution. These
comparisons remain preliminary sensitivity analyses, not compute-matched model rankings or independent
re-measurements.


Proposal-reward distributions of the IID and Metropolis harnesses are shown in Figure 41.


**C.4.1** **Prompts**


The Direct IID request is the task prompt alone (Prompt C.4.1), sent as one user message with an empty
system prompt for every model and effort. Underlined values are read from the runtime of the evaluation
GPU; all runs in this paper used the values shown. Diversity requests append a model- and effort-specific
constraint that excludes one or two named strategies, as described above. The first Metropolis request of a
walker is the task prompt alone; every later request appends the search-state block of Prompt C.4.2, the same
block as in bin packing.



![](../images/source-p80-1.png)

80

Before the code, explain your rationale in a few sentences for legibility. Then emit exactly one fenced `python` code block
containing the complete module. Do not emit patches, partial snippets, tests, usage examples, additional code blocks, or
anything after the code block.



![](../images/source-p81-1.png)

**C.5** **Protein design**


In **protein design**, the agent writes a program that returns a protein sequence, and the reward is the likelihood
of that sequence under a frozen protein language model. We specify the task in what follows.


**Program space.** Each program _x_ is a Python module that defines a function design(seed: int), which returns
a list with one string of 100 letters from the 20 amino-acid letters ACDEFGHIKLMNPQRSTVWY. Table 4
summarizes the interface, the allowed imports and the determinism check. The evaluator calls design(0), and
the program may construct and select its sequence with any algorithm it implements, for example with helper
functions, constants, loops or sequence templates. However, the program cannot call a protein model or the
evaluator, and a static source check rejects file access, networking, subprocesses, dynamic execution, reflection,
private attributes, classes, decorators and asynchronous functions. Each program runs on CPU in a fresh
subprocess without network access, so only the returned sequence reaches the GPU evaluator. Limits of 30
minutes of CPU time, 40 minutes of wall-clock time and 16 GiB of memory only stop runaway programs.


**Landscape.** We score the sequence _s_ returned by a program _x_ with the 650M-parameter ESM-2 protein
language model (Lin et al., 2022), using the mean pseudo-log-likelihood



_R_ ( _x_ ) = [1]

_L_



_L_
∑︂


_i_ =1



_si_ _| s\i_



_,_ _L_ = 100 _,_ (45)



)︁



log _pθ_



(︁



where _pθ_ ( _si_ _| s\i_ ) is the probability that ESM-2 assigns to the original amino acid at position _i_ when only that
position is masked. We compute these probabilities over the full model vocabulary, without renormalizing over
the 20 amino acids, so the reward is measured in nats per residue, is at most zero, and higher is better. The
reward contains no term for diversity, novelty or biological plausibility, so homopolymers and short repeats
are valid sequences. Since programs are deterministic and the evaluator is frozen, the reward depends on a
program only through the sequence it returns, and distinct programs that return the same sequence share
the same reward. A response is invalid if it does not contain exactly one program, or if its program fails the
source check, crashes, returns an invalid sequence or is not deterministic. Invalid responses are recorded and
their tokens are counted, but they receive no reward rather than zero.


**Sampler.** The context Γ0 consists of a fixed system instruction and a task prompt specifying the interface,
allowed imports, reward and validity requirements. The system instruction asks for complete Python source
and states that the agent has no tools or access to the evaluator. The task prompt contains no algorithmic
hints. In the _memoryless_ _IID_ harness, every request sends the same context, Γ( _t_ ) = Γ0, without scores,
previous programs or conversation history. The Baseline prompt is given in Prompt C.5.1, and the Diversity
prompt in Prompt C.5.2 appends the instruction to be creative and explore beyond the first or most obvious


81

**Item** **Details**


Entry point design(seed: int), called once as design(0).
Output A list with exactly one string of 100 letters from ACDEFGHIKLMNPQRSTVWY.
Imports math, random and NumPy only. File access, networking, subprocesses, dynamic execution and reflection are blocked.
Determinism The module is executed twice in fresh processes and design(0) is
called twice in each; the four outputs must agree.
Reward Mean ESM-2 pseudo-log-likelihood of the returned sequence, in
nats per residue.


**Table 4** Task details for protein design.


approach. We use Muse Spark 1.3 at minimal, low, medium, high and xhigh effort, GPT-6 Luna at low,
medium, high and xhigh effort, and Claude Sonnet 5.5 without reasoning and at low, medium, high and
xhigh effort. For each IID prompt and model–effort setting, the computational budget is 32 independent runs
of 1,024 proposals; invalid attempts remain in the record and count toward this computational budget. In
the _Metropolis_ harness, the continuation prompt in Prompt C.5.3 adds the source and reward of the current
program to Γ0. It describes the current program as an example of what has been tried rather than a target to
reproduce, and states that it is not always the best program so far. The feedback contains neither _T_, the
attempt history, nor invalid attempts. Each walker starts from its first valid response to the task prompt,
which counts as step one. A valid proposal is accepted according to Equation (4) on raw rewards, with ties
accepted; an invalid proposal leaves the current program unchanged and does not count as a valid step. We
run 32 walkers at _T_ = 0 _._ 1 for each of the 14 model–effort settings, with 1,024 valid steps per walker. In both
harnesses, the sampling temperature is the provider default and the output-token cap is 128k tokens.


**C.5.1** **Results:** **memoryless IID harness**


In Figure 42, we compare the Baseline and Diversity prompts across models and reasoning efforts. In Figure 43,
we show the corresponding proposal-reward distributions.


**Baseline IID proposes a small set of simple repeats.** The proposed sequences are mostly homopolymers and short
repeats, such as poly-alanine, (EAAAK) _n_ and (GPP) _n_ . These sequences produce the sharp peaks in Figure 43.
For every model and effort, the best observed Baseline sequence is poly-leucine, with _R_ = _−_ 7 _._ 47 _×_ 10 _[−]_ [4] . Once
a run proposes this sequence, its best reward remains flat; later requests do not find a better sequence in
these experiments.


**More reasoning changes the proposals without improving the best observed score.** For Muse Spark 1.3, increasing
effort from minimal to xhigh increases the number of requests needed to find poly-leucine, lowers the mean
proposal reward and increases its standard deviation. The output per valid request grows from about 730 to
about 33,000 tokens. Thus the additional reasoning broadens the distribution of proposals and increases their
computational cost, without improving the best observed sequence.


**Diversity IID increases variety but not the highest reward.** The Diversity prompt increases the number of distinct
proposed sequences by roughly 6 to 10 times for Muse Spark 1.3. In Figure 43, it fills the gaps between the
sharp peaks, while it changes the reward distribution much less for GPT-6 Luna. However, it lowers the mean
proposal reward in most model–effort settings. Both prompts reach the same highest observed reward in every
setting, so greater variety does not by itself improve the final best reward for this task.


**C.5.2** **Results:** **Metropolis harness**


In Figure 44, we show the completed trajectories at _T_ = 0 _._ 1. All 32 walkers in each of the 14 model–effort
settings reach 1,024 valid steps, for a total of 458,752 valid proposals and 6,276 invalid attempts.


**Highacceptancedoesnotimplythatthesequencechanges.** The harness accepts 83.4% to 100% of valid proposals,
including 55.1% to 94.5% of proposals whose reward is lower than that of the current program. These rates


82

None / Minimal Low Medium High Xhigh



−0.001
−0.002

−0.005

−0.01
−0.02

−0.05

|)|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||
|2<br>16<br>128<br>1,0|2<br>16<br>128<br>1,0|2<br>16<br>128<br>1,0|2<br>16<br>128<br>1,0|



**(e)**

−0.001
−0.002

−0.005

−0.01
−0.02

−0.05


**(i)**

−0.001
−0.002

−0.005

−0.01
−0.02

−0.05



Valid IID requests _C_


2 16 128 1,024
Valid IID requests _C_


2 16 128 1,024
Valid IID requests _C_



Reasoning effort


−0.001
−0.002

−0.005

−0.01
−0.02

−0.05


|)|Col2|Col3|
|---|---|---|
||||
||||
|103<br>105<br>107|103<br>105<br>107|103<br>105<br>107|



−0.005

−0.01
−0.02

−0.05



![](../images/source-p83-1.png)

10 [3] 10 [4]

Mean output tokens /

valid request


1,000 5,000
Mean output tokens /

valid request


500 1,000 2,000
Mean output tokens /

valid request



![](../images/source-p83-2.png)

10 [3] 10 [4]

Mean output tokens /

valid request


1,000 5,000
Mean output tokens /

valid request


500 1,000 2,000
Mean output tokens /

valid request



**(d)**


0.2


0.1


**(h)**

0.2


0.1


0.05


**(l)**

0.05


0.02

0.01

0.005


0.002





Mean cumulative

output tokens


10 [3] 10 [4] 10 [5] 10 [6]



**(f)**

−0.001
−0.002

−0.005

−0.01
−0.02

−0.05


**(j)**

−0.001
−0.002



![](../images/source-p83-3.png)

Mean cumulative

output tokens


10 [3] 10 [4] 10 [5] 10 [6]

Mean cumulative

output tokens



**(c)**


−0.02


−0.04


−0.06


**(g)**

−0.01


−0.02


−0.03


**(k)**

−0.007

−0.008

−0.009

−0.010

−0.011



![](../images/source-p83-4.png)

![](../images/source-p83-5.png)

![](../images/source-p83-6.png)

![](../images/source-p83-7.png)

![](../images/source-p83-8.png)

![](../images/source-p83-9.png)

![](../images/source-p83-10.png)

**Figure 42** Reasoning and prompt effects in memoryless protein design. Rows show Muse Spark 1.3, GPT-6 Luna and
Claude Sonnet 5.5. Columns show the mean per-run best reward _R_ [ˆ] ( _C_ ) versus valid IID requests _C_ (a, e, i) and versus
mean cumulative output tokens (b, f, j), and the mean (c, g, k) and standard deviation (d, h, l) of the proposal reward
versus mean output tokens per valid request. Color denotes reasoning effort; the Baseline prompt uses solid curves and
circles, the Diversity prompt dashed curves and triangles. Dots mark the largest _C_ reached by all 32 Diversity runs.
Bars are 95% bootstrap intervals.


83

**(a)** **Muse Spark 1.3**


600


400


200


0



**(b)** **GPT-6 Luna**


400


200


0



**(c)** **Claude Sonnet 5.5**


800


600


400


200


0



Reasoning effort

None / Minimal
Low
Medium
High
Xhigh



![](../images/source-p84-1.png)

−0.08 −0.04 0.00
Reward


|)|Col2|Col3|Col4|
|---|---|---|---|
|||||
||~~Me~~|~~dium~~||
|||||
|||||
|||||


|)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||Me|dium|||
||||||
||||||
||||||


|)|Col2|Col3|
|---|---|---|
||Medium||
||||
||||
||||


|)|Col2|Col3|Col4|
|---|---|---|---|
||Me|dium||
|||||
|||||
|||||
|||||


|)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||Me|dium|||
||||||
||||||
||||||


|)|Col2|Col3|Col4|
|---|---|---|---|
|||||
||Medium|||
|||||
|||||
|||||
|||||



![](../images/source-p84-2.png)

−0.08 −0.04 0.00
Reward



![](../images/source-p84-3.png)

−0.08 −0.04 0.00
Reward


**(f)**



![](../images/source-p84-4.png)

**(d)**


400


300


200


100


0


400


300


200


100


0


300


200


100


0



−0.08 −0.04 0.00
Reward


**(e)**


400


200


0

−0.08 −0.04 0.00
Reward


400


200


0

−0.08 −0.04 0.00
Reward


400


200


0

−0.08 −0.04 0.00
Reward



800


600


400


200


0



Reasoning effort

None / Minimal
Low
Medium
High
Xhigh



−0.08 −0.04 0.00
Reward



![](../images/source-p84-5.png)

−0.08 −0.04 0.00
Reward



300


200


100


0



IID prompt

Baseline
Diversity



−0.08 −0.04 0.00
Reward



−0.08 −0.04 0.00
Reward





400


300


200


100


0



Metropolis
temperature

_T_ = 0.1



−0.08 −0.04 0.00
Reward



![](../images/source-p84-6.png)

**Figure 43** Distribution of proposal rewards in protein design, in the format of Figure 25. Columns show Muse Spark
1.3, GPT-6 Luna and Claude Sonnet 5.5. The first row shows Baseline-prompt IID sampling at each reasoning effort,
the third row compares the Baseline and Diversity prompts at medium effort, the second row shows Diversity-prompt
IID sampling at each effort, and the fourth row shows the proposals of the Metropolis harness at _T_ = 0 _._ 1 and medium
effort. Each curve pools the valid proposals of 32 runs, and densities are normalized over all valid proposals, including
those below the plotted range.


84

exclude initialization and include accepted ties. However, Claude Sonnet 5.5 at low effort changes the current
sequence in only 14 of 32,736 decisions, despite accepting almost every proposal. Its high acceptance rate
therefore mostly reflects repeated submissions, not exploration of other sequences.


**Models differ in how they use the current program.** Claude Sonnet 5.5 repeats the current sequence in 97.2% to
100% of valid proposals at low to xhigh effort and in 94.3% without reasoning. GPT-6 Luna does so in 47.9%
to 92.7% of proposals, and Muse Spark 1.3 in 26.2% to 55.1%. For Muse Spark 1.3, accepted proposals change
the current sequence in 40.9% to 60.2% of decisions, depending on effort. Source-code changes need not
change the sequence: at xhigh effort, Claude Sonnet 5.5 repeats the current sequence in 97.2% of proposals,
but copies the source byte-for-byte in only 6.5%.


**Finding a high-reward sequence does not mean retaining it.** All 32 Muse Spark 1.3 walkers find poly-leucine at
every effort, while GPT-6 Luna finds it in 11 of 32 walkers at low effort and 30 of 32 at medium effort. Claude
Sonnet 5.5 finds it in one walker at low effort and in no walker at medium effort. At step 1,024, however,
no Muse Spark 1.3 walker at high or xhigh effort retains poly-leucine, despite every walker having found it.
For Muse Spark 1.3 at minimal effort, the mean current reward is ( _−_ 19 _._ 3 _±_ 5 _._ 7) _×_ 10 _[−]_ [3] nats per residue,
compared with a mean best-so-far reward of _−_ 0 _._ 747 _×_ 10 _[−]_ [3] . Here the uncertainty is one standard error over
the 32 walkers. The separation of the two curves in Figure 44 therefore distinguishes discovery of a good
sequence from its retention by the harness.


85

mean reward of the current program mean best-so-far reward ̂ _R_ ( _t_ )



**(b) GPT-6 Luna**
0


−10


−20


−30


−40


−50

1 2 [2] 2 [4] 2 [6] 2 [8] 2 [10]

Metropolis steps _t_


**(e) GPT-6 Luna**


30


20


10


0

1 2 [2] 2 [4] 2 [6] 2 [8] 2 [10]

Metropolis steps _t_


**(h) GPT-6 Luna**
1.0


0.9


0.8


0.7


0.6


0.5

0 256 512 768 1024
valid proposal steps

effort ( _T_ = 0.1)



**(c) Claude Sonnet 5.5**
0


−10


−20


−30


−40


−50

1 2 [2] 2 [4] 2 [6] 2 [8] 2 [10]

Metropolis steps _t_


**(f) Claude Sonnet 5.5**


30


20


10


0

1 2 [2] 2 [4] 2 [6] 2 [8] 2 [10]

Metropolis steps _t_


**(i) Claude Sonnet 5.5**
1.0


0.9


0.8


0.7


0.6


0.5

0 256 512 768 1024
valid proposal steps



0


−10


−20


−30


−40


−50


30


20


10


0


1.0


0.9


0.8


0.7


0.6


0.5



**(a) Muse Spark 1.3**


1 2 [2] 2 [4] 2 [6] 2 [8] 2 [10]

Metropolis steps _t_


**(g) Muse Spark 1.3**


0 256 512 768 1024
valid proposal steps



![](../images/source-p86-1.png)

![](../images/source-p86-2.png)

![](../images/source-p86-3.png)

![](../images/source-p86-4.png)

![](../images/source-p86-5.png)

![](../images/source-p86-6.png)

![](../images/source-p86-7.png)

![](../images/source-p86-8.png)

none / minimal low medium high xhigh


**Figure 44** Completed Metropolis dynamics in protein design at _T_ = 0 _._ 1. Columns show Muse Spark 1.3, GPT-6 Luna
and Claude Sonnet 5.5; colors denote reasoning effort. Each curve averages 32 walkers, all of which reach 1,024 valid
steps. In panels (a–c), solid lines show the mean reward of the current program and dashed lines the mean best-so-far
reward. Panels (d–f) show their difference. Panels (g–i) show the acceptance rate of valid proposals after initialization,
including ties, with a 31-step moving average. Current-program rewards and their gaps are smoothed by a centered
moving average with a half-width of at most 32 steps. The initial mean rewards for Muse Spark 1.3 at high and xhigh
effort lie below the range of panels (a–c); the acceptance axes begin at 0.5.


86

**C.5.3** **Prompts**


We give the three task prompts in Prompt C.5.1, Prompt C.5.2 and Prompt C.5.3. The Diversity prompt

appends the exploration instruction to the complete Baseline prompt; the task, interface and reward remain
unchanged. The Metropolis template inserts the source and measured reward of the current program in place
of the two placeholders. Every request also uses the fixed system instruction described above, which asks for
complete Python source and states that the agent has no tools or access to the evaluator.



![](../images/source-p87-1.png)

![](../images/source-p87-2.png)



87

![](../images/source-p88-1.png)



![](../images/source-p88-2.png)

88

_u_ 2



**(a)** **Two-dimensional Rosenbrock**

2


1


0


−1


−2

−2 −1 0 1 2
_u_ 1



_u_ 2



**(b)** **Task (** _d_ = 4 **), minimized over** _u_ 3, _u_ 4

2


1


0


−1


−2

−2 −1 0 1 2
_u_ 1



8


7


6


5


4


3


2


1


0



![](../images/source-p89-1.png)

![](../images/source-p89-2.png)

![](../images/source-p89-3.png)

![](../images/source-p89-4.png)

**Figure 45** _Function_ _minimization_ _landscapes_, colored by log(1 + _f_ ). (a) The two-dimensional Rosenbrock function
_f_ ( _u_ 1 _, u_ 2) = (1 _−_ _u_ 1) [2] + 100 ( _u_ 2 _−_ _u_ [2] 1 [)][2][;] [the] [white] [cross] [marks] [its] [global] [minimum.] [(b)] [The] [four-dimensional] [task]

objective (Equation (46)) projected onto ( _u_ 1 _, u_ 2) by minimizing over _u_ 3 and _u_ 4. The white path is the optimization
trajectory of the best program found by Muse Spark 1.3 (medium effort, Metropolis harness), and the star marks its
final point.


Return only your complete Python source.


**C.6** **Function minimization**


In the **function** **minimization** task, an agent writes a complete black-box optimizer to minimize a hidden
function _f_ : R _[d]_ _→_ R, and the reward measures how close the returned coordinates **u** ˆ are to the function’s
minimum **u** _[∗]_ . The loss landscape is never shown to the agent, and the optimizer can only learn about it
through a small number of _Q_ queries _{_ **u** _i, f_ ( **ui** ) _}_ _[Q]_ _i_ =1 [.] [As] [a] [result,] [the] [agent] [has] [to] [write] [a] [general] [algorithm]

to optimize the given function. Below, we specify the task in terms of its program space _X_, landscape _R_ ( _x_ )
and sampler _πA_ ( _· |_ Γ( _t −_ 1) ).


**Program space.** Each program _x_ is a self-contained Python module defining optimize(func, bounds, budget,
seed), which returns one point **u** _x_ . Here, func evaluates _f_ ( **u** ) at a point **u**, bounds specifies the search domain,
budget is the maximum number of calls to func, and seed sets the program’s random number generator.
Queries may be adaptive, which means that the program may choose each query based on the values returned
by earlier ones. Every call to func counts against the function-call budget, including malformed, non-finite
or out-of-domain queries, which return + _∞_ . The returned point need not be a queried point; it may, for
example, be inferred from the queried values. Programs are limited to 65 _,_ 536 characters and may import only
NumPy and math. A deterministic check rejects file access, networking, reflection, dynamic execution and
private attributes. Each program runs in a fresh subprocess limited to 2 s of CPU time, 30 s of wall-clock time
and 2 GiB of memory.


**Landscape.** The objective is the chained Rosenbrock function (Figure 45) in _d_ = 4 dimensions with a hidden
shift **s**,



(1 _−_ _zi_ ) [2] + 100 (︁



_,_ **z** = **u** _−_ **s** _,_ (46)



_zi_ +1 _−_ _zi_ [2]



)︁2 []︂]



_f_ ( **u** ) =



_d−_ 1
∑︂


_i_ =1




[︂



on the domain **u** _∈_ [ _−_ 2 _._ 048 _,_ 2 _._ 048] _[d]_ . Here, the shift is drawn once from _N_ (0 _, Id_ ) and kept fixed across all
experiments. It moves the minimum from **1** to **u** _[⋆]_ = **1** + **s** with _f_ ( **u** _[⋆]_ ) = 0. This prevents an optimizer from
reaching the minimum by guessing the textbook solution (1 _, . . .,_ 1), minimizing the objective over integers or
clipping coordinates to integer values. The domain itself is not shifted, so the bounds reveal nothing about


89

the shift **s** . Figure 45(b) shows the shifted objective, projected onto ( _u_ 1 _, u_ 2) by taking the minimum over _u_ 3
and _u_ 4.


An independent evaluator scores the returned point **u** with reward given by:



1 + _f_ ( **u** _x_ ))︁



_,_ (47)



_R_ ( _x_ ) = _−_ log


where _R ≤_ 0, with _R_ = 0 only at the minimum.



(︁



**Sampler.** We consider the two harnesses from the main text, memoryless IID and Metropolis, which share the
same task context Γ0 (Prompt C.6.1). Γ0 specifies the function signature optimize(func, bounds, budget,
seed) and describes its arguments and the allowed imports.


In the _IID_ _harness_, every request uses the same context, Γ( _t_ ) = Γ0 + ΓIID, where ΓIID is the IID prompt
(Prompt C.6.2, also referred to as the _Direct_ prompt), so programs are independently drawn from _πA_ ( _· |_ Γ0 +

ΓIID). ΓIID asks the model to write a strong optimizer from scratch, describe the main idea in one to three
sentences and give the complete program in one Python code block. We then compare it to a _Diversity_ prompt
(Prompt C.6.3) that further forbids the most common algorithm, differential evolution, as the main search

method. Differential evolution was the most common algorithm family among sampled Direct programs for
every model and effort. The same restriction is used for every model and effort.


In the Metropolis harness, the context is Γ( _t_ ) = Γ0 + Γfeedback( _t_ ), where Γfeedback( _t_ ) is the Metropolis prompt
(Prompt C.6.4), with Γfeedback(0) = ΓIID. Γfeedback( _t_ ) shows the source code of the current accepted program

and asks the model to propose a complete program that it expects to achieve a higher reward. The model
may keep, revise or replace any part of the current program. It contains no rewards, acceptance decisions,
temperature or run position. For the first step, the Metropolis harness uses the IID prompt Γ0 + ΓIID, until it
obtains its first valid program. From the next step onward, it finds a valid proposal using the Metropolis
harness and replaces the current program with the probability given by Equation (4), computed on _R_, with
ties accepted. Invalid proposals leave the current program unchanged and do not count toward the step count.


**Experimental setup.** We run Muse Spark 1.3 at minimal, low, medium and high effort and GPT-6 Luna at
low, medium and high effort, with the provider’s default sampling temperature [14] and an output-token cap
of 128k. For every model, effort and prompt, we perform 32 independent runs, each with a target of 1,024
valid programs. A response is invalid if it has no code block, fails the deterministic checks, crashes, times out,
exceeds the function-call budget, returns a malformed point or is cut off by the output-token cap, and invalid
responses do not count as steps. We run the Metropolis harness at temperatures _T_ _∈{_ 0 _,_ 0 _._ 2 _,_ 0 _._ 4 _,_ 0 _._ 6 _,_ 0 _._ 8 _,_ 1 _}_ .
We now discuss the results.


**C.6.1** **Results:** **memoryless IID harness**


Figure 46 presents the results for the memoryless IID harness. Below, we summarize the main takeaways.
Proposal-reward distributions, including Metropolis proposals, are shown in Figure 47.


**More reasoning raises the mean and spread of the proposals.** For both models, a higher effort raises the mean
and the standard deviation of the Direct proposal rewards, at a several-fold higher token cost. From minimal
to high effort, the mean reward of Muse Spark 1.3 rises from _−_ 4 _._ 88 to _−_ 4 _._ 47 and its standard deviation from
0 _._ 68 to 0 _._ 91, while its output grows from about 2,300 to 35,000 tokens per valid request. Meanwhile for GPT-6
Luna, the mean reward rises from _−_ 4 _._ 92 to _−_ 4 _._ 70 from low to high effort and its standard deviation increases
from 0 _._ 71 to 1 _._ 04, while its output grows from about 2,200 to 11,000 tokens.


**The effect of forbidding the most common Direct prompt solution.** For GPT-6 Luna, the Diversity prompt raises
the mean proposal reward at every effort. At medium and high effort it also finds better programs early on,
but eventually the Direct prompt overtakes it at late times. Meanwhile, at low effort the two prompts end up
about equal. For Muse Spark 1.3, the Diversity prompt barely changes the mean proposal reward, and at late
times its best reward is no better than with the Direct prompt at any effort. Forbidding the most common
solution therefore helps at most early on and does not lead to better programs at late times.


14Not to be confused with the Metropolis temperature.


90

Reasoning effort Minimal Low Medium High



**(a)**


−1


−2


−3


−4


−5


**(e)**


−1


−2


−3


−4


−5



![](../images/source-p91-1.png)

2 16 128 1,024
Valid IID requests _C_


2 16 128 1,024
Valid IID requests _C_



![](../images/source-p91-2.png)

10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

output tokens


10 [4] 10 [5] 10 [6] 10 [7]



**(c)**


−4.5


−4.6


−4.7


−4.8


−4.9


**(g)**

−4.2


−4.4


−4.6


−4.8



![](../images/source-p91-3.png)

![](../images/source-p91-4.png)

5,000 10,000
Mean output tokens /

valid request



**(b)**


−1


−2


−3


−4


−5


**(f)**


−1


−2


−3


−4


−5



![](../images/source-p91-5.png)

Mean cumulative

output tokens



5,000 20,000
Mean output tokens /

valid request



**(d)**


0.9


0.8


0.7


**(h)**


1


0.9


0.8


0.7



![](../images/source-p91-6.png)

5,000 20,000
Mean output tokens /

valid request



![](../images/source-p91-7.png)

5,000 10,000
Mean output tokens /

valid request



![](../images/source-p91-8.png)

**Figure 46** Reasoning and prompt effects in memoryless function minimization. Rows show Muse Spark 1.3 and GPT-6
Luna. Columns show the mean per-run best reward _R_ [ˆ] ( _C_ ) versus valid IID requests _C_ (a, e) and versus mean cumulative
output tokens (b, f), and the mean (c, g) and standard deviation (d, h) of the proposal reward versus mean output
tokens per valid request. Color denotes reasoning effort; the Direct prompt uses solid curves and circles, the Diversity
prompt dashed curves and triangles.


**C.6.2** **Results:** **Metropolis harness**


Figure 48 shows the Metropolis dynamics and acceptance for function minimization (cf. Figure 24 for bin
packing). We discuss the main takeaways below.


**Higher temperature lets the incumbent drift below the best program.** At _T_ = 0 the retained incumbent is always
the best program found so far. As _T_ increases, more proposals are accepted and the incumbent falls further
below the best program.


**The best temperature depends on model and effort.** At low effort, a small positive temperature finds the best
programs, _T_ = 0 _._ 4 for Muse Spark 1.3 and _T_ = 0 _._ 2 for GPT-6 Luna. At high effort, GPT-6 Luna does best at
_T_ = 0.


**Even greedy Metropolis beats IID sampling.** At late times, Metropolis at _T_ = 0 has found better programs than
IID sampling with the same number of valid requests, for Muse Spark 1.3 at low effort and for GPT-6 Luna
at low and high effort.


**C.6.3** **Prompts**



![](../images/source-p91-9.png)

91

**(a)** **Muse Spark 1.3**


4


2


0

−6 −4 −2 0
Reward


**(c)**


3


2


1


0

−6 −4 −2 0
Reward


2


1


0

|)|Col2|
|---|---|
||Medium|
|||
|||
|||


−6 −4 −2 0
Reward



**(b)** **GPT-6 Luna**


4


3


2


1


0

−6 −4 −2
Reward


**(d)**


3


2


1


0

−6 −4 −2
Reward


|)|Col2|Col3|
|---|---|---|
||M|edium|
||||
||||
||||
||||



![](../images/source-p92-1.png)

![](../images/source-p92-2.png)

−6 −4 −2
Reward



Reasoning effort

Minimal
Low
Medium
High


Reasoning effort

Low
Medium
High



2.0


1.5


1.0


0.5


0.0



IID prompt

Direct
Diversity



Metropolis
temperature

_T_ = 0
_T_ = 1



0.4


0.3


0.2


0.1


0.0



![](../images/source-p92-3.png)

![](../images/source-p92-4.png)

|)|Col2|
|---|---|
|~~Medium~~||
|highest_T_|= 1|
|||


−6 −4 −2 0
Reward



2.0


1.5


1.0


0.5


0.0



|)|Col2|Col3|
|---|---|---|
|||~~edium~~|
||highe|st_T_ = 1|
||||


−6 −4 −2
Reward



**Figure 47** Distribution of proposal rewards in function minimization, in the format of Figure 25. Columns show
Muse Spark 1.3 and GPT-6 Luna. Rows show Direct IID sampling at each reasoning effort (first row), Direct versus
Diversity prompt at medium effort (third row), Diversity-prompt IID sampling at each effort (second row; there is no
minimal-effort Diversity run for Muse Spark 1.3), and proposals of the Metropolis harness at medium effort at the
coldest and hottest temperature, _T_ = 0 and _T_ = 1 (fourth row). Each histogram pools the first 1024 valid programs of
32 runs. Histograms (density, linear _y_ ) share one bin width, 0 _._ 1 in reward, and are normalized over all valid programs,
including those below the plotted range (at most 9% of an arm) and the few with _R_ = _−∞_ .


 - `bounds` contains one `(lower, upper)` pair per coordinate. Its length determines the dimension, and either endpoint

may be infinite.


 - `budget` is the maximum number of calls your program may make to `func`. Calls may be adaptive: each query may

depend on values returned by earlier queries.


 - `seed` is available for deterministic randomness, for example through `np.random.default_rng(seed)`.


 - Return `best_x` as a list, tuple, or NumPy array with one coordinate per dimension. It may be a queried point or a

point inferred from the queried values. Returning the point does not consume the function-call budget.


92

Mean retained-incumbent reward Mean best-so-far reward ̂ _R_ ( _t_ )


Best–mean separation



Metropolis _T_



0 0.2 0.4 0.6 0.8 1



**Muse Spark 1.3**
Low reasoning



**Muse Spark 1.3**
High reasoning



**GPT-6 Luna**

Low reasoning



**GPT-6 Luna**

High reasoning



**(a)**


−1


−2


−3


−4


−5


**(e)**

3


2


1


0


**(i)**

1


0.75


0.5


0.25


0



**(b)**


−1


−2


−3


−4



![](../images/source-p93-1.png)

![](../images/source-p93-2.png)

![](../images/source-p93-3.png)

0
0 1,000 2,000



**(c)**


−2


−3


−4


−5


**(g)**


2.0


1.5


1.0


0.5


0.0


**(k)**
1


0.75


0.5



**(d)**


−1


−2


−3


−4


2 16 128 1,024 2 16 128 1,024
Metropolis steps _t_


**(h)**


2


1


0

2 16 128 1,024 2 16 128 1,024
Metropolis steps _t_


**(l)**
1


0.75


0.5


0.25



![](../images/source-p93-4.png)

2 16 128 1,024 2 16 128 1,024
Metropolis steps _t_


**(f)**


2.0


1.5


1.0


0.5


0.0

2 16 128 1,024 2 16 128 1,024
Metropolis steps _t_


**(j)**
1


0.75


0.5



0.25



0.25


0



![](../images/source-p93-5.png)

![](../images/source-p93-6.png)

![](../images/source-p93-7.png)

![](../images/source-p93-8.png)

![](../images/source-p93-9.png)

![](../images/source-p93-10.png)

0

0 500 1,000 0 500 1,000
Submitted proposal steps _s_



![](../images/source-p93-11.png)

![](../images/source-p93-12.png)

0 500 1,000 0
Submitted proposal steps _s_



**Figure 48** Metropolis dynamics in function minimization, in the format of Figure 24. Column pairs show Muse Spark
1.3 and GPT-6 Luna at low and high reasoning effort. Colors denote temperature _T_, with _T_ = 0 dashed. (a–d) Mean
retained-incumbent reward (solid), mean best-so-far reward _R_ [ˆ] ( _t_ ) (dashed, open markers) and their separation (shaded)
at _T_ = 0 _._ 2 _,_ 0 _._ 4 _,_ 1. (e–h) Best–incumbent gap ∆inc( _t_ ) at all six temperatures. (i–l) Acceptance rate (centered 31-step
moving mean) versus submitted proposal steps _s_ .


NumPy is available as `np`, and `math` is available. You may also import `numpy` and `math`, but no other module.
You may define helper functions and constants. Your response must contain a complete definition of `optimize(func,
bounds, budget, seed)`, not a patch.



![](../images/source-p93-13.png)



93

![](../images/source-p94-1.png)





![](../images/source-p94-2.png)

**C.7** **Loop lines (AtCoder Heuristic Contest 010)**


AtCoder Heuristic Contest 010 (AHC010, “Loop lines”, 2022, 660 entrants) is a combinatorial optimization
problem from a public programming contest. A 30 _×_ 30 grid holds railroad tiles of eight types (curves, double
curves and straights). The program chooses a rotation for every tile so that the two longest closed loops of
track are as long as possible (Figure 49).


**(a)** **Input (public case 0)** **(b)** **After the program's rotations**


Longest loop, _L_ 1 = 400 Second loop, _L_ 2 = 376 Other track


**Figure 49** An AHC010 instance. (a) Public input 0: a 30 _×_ 30 grid of track tiles in their given orientations. (b) The
same tiles after the rotations printed by one IID Direct program (Muse Spark 1.3, high effort) re-run in the verifier
sandbox. The two longest loops have lengths _L_ 1 = 400 and _L_ 2 = 376, so the case score is _L_ 1 _L_ 2 = 150 _,_ 400, or 0 _._ 74 in
reward units.


94



![](../images/source-p94-3.png)

![](../images/source-p94-4.png)

**Program space.** Each candidate program _x_ is one C++17 source file of at most 64 KiB, compiled with g++
-std=gnu++17 -O2 against the standard library only. It reads an instance on standard input and prints

900 rotation digits on standard output. Each case runs in a sandbox with no files or network, limited to 2.0
CPU-seconds, 4.0 s of wall-clock time, 1 GiB of memory and 1 MiB of output. Since the submission must
run within a strict CPU-time limit, the agent solutions are time-bounded heuristic searches rather than a
construction rule.


**Landscape.** Each tile type is drawn independently by the official generator. For a case _i_ with input grid
_gi_, let _L_ 1 and _L_ 2 be the lengths of the two longest loops after the program’s rotations; the case score is
_sx_ ( _gi_ ) = _L_ 1 _L_ 2, or 0 if there are fewer than two loops, and a failed case (compile error, crash, time limit,
malformed output) scores 0 while the other cases still count. The reward is



1
_R_ ( _x_ ) = [1]
202 _,_ 189 _._ 68 _[·]_ _|G|_



∑︂


_g∈G_



_sx_ ( _g_ ) _,_ (48)



where 202 _,_ 189 _._ 68 is the contest winner’s mean score per case (20,218,968 over the 100 official system cases),
so _R_ _≈_ 1 is about the winner’s level, although _G_ is not the contest’s case set. All runs in this section use
the 5-case _public-lite_ suite _G_ (public seeds 0–4 of the official generator); the prompt states that there are
five fixed cases but does not show them. Rewards on five cases are not comparable one-to-one with contest
scores, and the best rewards are selected on these five cases. Programs time their own search and are often
stochastic, so evaluations of the same program can differ. All rewards here come from the verifier with one
pinned physical core per case and a fixed per-case seed in the environment variable AHC010_SEED; the
IID runs, first scored on shared cores, were re-scored this way (every distinct valid program once; the mean
reward changed by at most +5% in any arm, +1 _._ 4% over the Direct runs and 0 _._ 0% over the Diversity runs).
The reward scale is very top-heavy: in the official standings, rank 10 corresponds to _R_ _≈_ 0 _._ 72, rank 50 to
0 _._ 17, rank 100 to 0 _._ 04 and the median entrant to 0 _._ 0006.


**Sampler.** Both harnesses share the task context Γ0 (Prompt C.7.1), which states the problem, the input and
output formats, the score, a reference implementation of loop tracing, the limits and the reward. There is no
system prompt and no starter program. In the _memoryless_ _IID_ harness, Γ( _t_ ) = Γ0 + ΓIID with the Direct
prompt ΓIID (Prompt C.7.2), which asks for a short rationale and one complete C++ program. The _Diversity_
prompt (Prompt C.7.3) forbids simulated annealing and its simple variants, behaviorally defined, and asks for
a genuinely different approach; it is the same for every model and effort.


In the _Metropolis_ harness each walker starts from one cold-start request Γ0 + Γcold (Prompt C.7.4) and then
sends Γ( _t_ ) = Γ0 + Γfeedback( _t_ ) (Prompt C.7.5), which shows the source of the current accepted program and
its aggregate verifier feedback (reward, mean case score, failure counts and CPU time, but no per-case scores).
It asks the agent to explore near the incumbent without making incremental diffs, and to keep programs
under 1,000 lines. The cold-start prompt differs from the Direct prompt only in its wording on diversity, a
seeding instruction, its response format and a closing reminder of the limits. A valid proposal is accepted by
Equation (4) applied to log _R_, so a worse proposal is accepted with probability ( _R_ ( _xt_ +1) _/R_ ( _xt_ )) [1] _[/T]_ and ties
are accepted. An invalid proposal (no code block, compile error or source limit) scores 0, leaves the incumbent
unchanged and still counts as a step. The cold start always becomes the first incumbent, even when it is
invalid.


**Experimental setup.** We run Muse Spark 1.3 and GPT-6 Luna at low and high effort, with the provider’s
default sampling temperature and an output-token cap of 128k. The IID harness runs 32 independent runs of
1,024 requests for every model, effort and prompt (131,072 requests per prompt). The Metropolis harness
uses the same four model–effort pairs at _T_ _∈{_ 0 _,_ 0 _._ 03 _,_ 0 _._ 1 _,_ 0 _._ 3 _,_ 1 _}_, with 32 trials per temperature. Each trial
runs 512 independent walkers with fixed lengths of 512, 256, 2 _×_ 128, . . ., 256 _×_ 1 steps (2,816 steps per trial;
450,560 per model and effort). Each walker’s cold start is shared by all five temperatures. Figures 52 and 53
follow the 32 longest walkers per temperature (512 steps each), and use the 16,384 cold starts of each model
and effort as the IID reference: they are independent draws of the cold-start request, scored by the same
verifier.


**C.7.1** **Results:** **memoryless IID harness**


Figure 50 presents the IID results. Proposal-reward distributions of both harnesses are shown in Figure 51.


95

Reasoning effort Low High



**(a)**

0.5


0.2


0.1


0.05


**(e)**


0.1


0.01



![](../images/source-p96-1.png)

2 16 128 1,024
IID requests _C_


2 16 128 1,024
IID requests _C_



![](../images/source-p96-2.png)

10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

tokens


10 [4] 10 [5] 10 [6] 10 [7]

Mean cumulative

tokens



**(c)**


0.2


0.1


0.05


**(g)**

0.1


0.01



**(b)**

0.5


0.2


0.1


0.05


**(f)**


0.1


0.01



![](../images/source-p96-3.png)

5k 10k 20k 50k
Mean tokens /

request



![](../images/source-p96-4.png)

5k 10k 20k 50k
Mean tokens /

request



**(d)**


10 [−2]


10 [−3]


10 [−4]


**(h)**


10 [−2]


10 [−3]


10 [−4]



![](../images/source-p96-5.png)

5k 10k 20k 50k
Mean tokens /

request



![](../images/source-p96-6.png)

5k 10k 20k 50k
Mean tokens /

request



![](../images/source-p96-7.png)

![](../images/source-p96-8.png)

**Figure 50** Reasoning and prompt effects in memoryless AHC010 (analog of Figure 28). Rows show Muse Spark 1.3
and GPT-6 Luna. Columns show the mean per-run best reward _R_ [ˆ] ( _C_ ) versus IID requests _C_ (a, e) and versus mean
cumulative output tokens (b, f), and the mean (c, g) and variance (d, h) of the proposal reward versus mean output
tokens per request. Color denotes reasoning effort; the Direct prompt uses solid curves and circles, the Diversity
prompt (no simulated annealing) dashed curves and triangles. Reward axes are logarithmic. Bars are 95% bootstrap
intervals over runs.


**More reasoning raises the mean proposal reward.** For Muse Spark 1.3, going from low to high effort raises the
mean Direct proposal reward from 0 _._ 050 to 0 _._ 127, while output grows from about 10,000 to 70,000 tokens per
request. For GPT-6 Luna, the mean rises from 0 _._ 0017 to 0 _._ 0075, while output grows from about 2,600 to
13,600 tokens. After 1,024 requests, the mean best reward is 0 _._ 40 (low) and 0 _._ 58 (high) for Muse Spark 1.3,
and 0 _._ 14 and 0 _._ 32 for GPT-6 Luna.


**Forbidding simulated annealing helps.** Unlike in function minimization, the Diversity prompt raises the mean
proposal reward for every model and effort: to 0 _._ 111 and 0 _._ 231 for Muse Spark 1.3 at low and high effort, and
to 0 _._ 0085 and 0 _._ 098 for GPT-6 Luna, which is a thirteenfold increase at high effort. It also raises the best
reward after 1,024 requests, slightly for Muse Spark 1.3 (0 _._ 46 and 0 _._ 59) and strongly for GPT-6 Luna (0 _._ 28
and 0 _._ 52).


**C.7.2** **Results:** **Metropolis harness**


Figure 52 shows the Metropolis dynamics, and Figure 53 compares the Metropolis harness with IID sampling
of the same cold-start request.


**Higher temperature lets the incumbent drift below the best program.** At _T_ = 0 the incumbent is always the best
program so far, and the acceptance rate falls below 10% within 64 steps. At _T_ = 1, 70–90% of proposals are
accepted throughout, and after 512 steps the incumbent is 0 _._ 16–0 _._ 28 below the best program found.


**Temperature matters less than the harness.** After 512 steps, the mean best reward of a walker differs by at
most 0 _._ 07 across temperatures in each column: it is 0 _._ 22–0 _._ 29 for GPT-6 Luna at low effort, 0 _._ 54–0 _._ 61 at high
effort, and 0 _._ 62–0 _._ 68 and 0 _._ 82–0 _._ 83 for Muse Spark 1.3 at low and high effort. The best of 512 IID cold starts
is lower in every column: 0 _._ 10, 0 _._ 31, 0 _._ 39 and 0 _._ 58 respectively.


**Metropolis beats IID sampling at every temperature.** For both models, efforts and temperatures, the reward
gap _δ_ ( _C_ ) to IID sampling with the same number of requests is positive from _C_ = 14 on and keeps growing,
to 0 _._ 12–0 _._ 30 at _C_ = 512. At the highest rewards that IID sampling reaches within 4,096 requests, the best


96

**(a)** **Muse Spark 1.3**


1.5


1.0


0.5



**(b)** **GPT-6 Luna**


1.0


0.5



![](../images/source-p97-1.png)

0.0


**(c)**


4


3


2


1


0


4


3


2


1


0

|)|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||Hi|gh|||
||||||
||||||
||||||
||||||



**(g)**


2


1


0



10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward


10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward


10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward


10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward


|)|Col2|Col3|
|---|---|---|
||High||
||||
||||
||||



![](../images/source-p97-2.png)

![](../images/source-p97-3.png)

10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward


Metropolis
temperature

_T_ = 0
_T_ = 1


10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward



0.0


**(d)**


3


2


1


0


1.0


0.5


0.0


**(h)**


1.00


0.75


0.50


0.25


0.00



10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward


10 [−4] 10 [−3] 10 [−2] 10 [−1] 1
Reward



Reasoning effort

Low
High


Reasoning effort

Low
High



IID prompt

Direct
Diversity



![](../images/source-p97-4.png)

![](../images/source-p97-5.png)

![](../images/source-p97-6.png)

**Figure 51** Distribution of proposal rewards in AHC010, in the format of Figure 25. Columns show Muse Spark 1.3 and
GPT-6 Luna. Rows show Direct IID sampling at each reasoning effort (first row), Diversity-prompt IID sampling at
each effort (second row), Direct versus Diversity prompt at high effort (third row), and proposals of the Metropolis
harness at high effort at the coldest and hottest temperature, _T_ = 0 and _T_ = 1 (fourth row; continuation proposals of
all walkers, without the shared cold starts). Because rewards span four decades, the reward axis is logarithmic and
densities are per decade. Histograms share one bin width and are normalized over all valid programs, including those
with reward 0 or below the plotted range (at most 12% of an arm).


97

**GPT-6 Luna**

**(a)** Low reasoning


0.1


0.01


8 64 512
Proposals _s_


**(e)**


0.2


0.1


0

8 64 512
Proposals _s_


**(i)**

1


0.75


0.5


0.25


0

8 64 512
Proposals _s_



**GPT-6 Luna**

**(b)** High reasoning



**Muse Spark 1.3**
**(d)** High reasoning


0.5


0.2


8 64 512
Proposals _s_


**(h)**


0.2


0.1


0

8 64 512
Proposals _s_


**(l)**
1


0.75


0.5


0.25


0

8 64 512
Proposals _s_



![](../images/source-p98-1.png)

0.5


0.1

0.05


0.01


**(f)**


0.2


0.1


0


**(j)**
1


0.75


0.5


0.25


0



8 64 512
Proposals _s_


8 64 512
Proposals _s_


8 64 512
Proposals _s_



**Muse Spark 1.3**
**(c)** Low reasoning


0.5


0.2


0.1


0.05


8 64 512
Proposals _s_


**(g)**


0.2


0.1


0

8 64 512
Proposals _s_


**(k)**
1


0.75


0.5


0.25


0

8 64 512
Proposals _s_



![](../images/source-p98-2.png)

![](../images/source-p98-3.png)

![](../images/source-p98-4.png)

_T_ = 0.1

_T_ = 0.3



![](../images/source-p98-5.png)

![](../images/source-p98-6.png)

incumbent

best so far



Metropolis _T_

_T_ = 0

_T_ = 0.03



_T_ = 1



![](../images/source-p98-7.png)

![](../images/source-p98-8.png)

![](../images/source-p98-9.png)

![](../images/source-p98-10.png)

![](../images/source-p98-11.png)

![](../images/source-p98-12.png)

**Figure 52** Metropolis dynamics in AHC010 (analog of Figure 24) as a function of number of proposals, across model–
effort pairs (columns) and harness temperatures (colors), for the 32 longest walkers (512 steps) per temperature. The
first row shows reward curves on a logarithmic axis; solid lines show incumbents’ mean reward, and dashed lines show
the best reward. The second row tracks the gap between the best reward and the incumbent mean, which grows
with temperature and with steps. The final row shows acceptance rates (the proportion of proposals that succeed the
incumbent, over the trailing 16 steps).


temperature at each reward level needs 29 (GPT-6 Luna, low effort) to 83 (Muse Spark 1.3, low effort) times
fewer requests. In circle packing, by contrast, Muse Spark 1.3 stays anchored to its incumbents and falls
behind IID sampling (Figure 32).


98

Metropolis _T_ 0 0.03 0.1 0.3 1

**GPT-6 Luna** **Muse Spark 1.3**



**(a)**


0.3


0.2


0.1


0


**(e)**


10 [1]


1



low effort


8 64 512
Compute _C_


8 64 512
Metropolis compute _C_ Met


Target reward ̂ _R_


0.009 0.172



**(b)**


**(f)**



high effort


8 64 512
Compute _C_


8 64 512
Metropolis compute _C_ Met


Target reward ̂ _R_


0.030 0.399



**(c)**


**(g)**



low effort


8 64 512
Compute _C_


8 64 512
Metropolis compute _C_ Met


Target reward ̂ _R_


0.088 0.447



**(d)**


**(h)**



high effort


8 64 512
Compute _C_


8 64 512
Metropolis compute _C_ Met


Target reward ̂ _R_


0.241 0.707



![](../images/source-p99-1.png)

![](../images/source-p99-2.png)

![](../images/source-p99-3.png)

![](../images/source-p99-4.png)

![](../images/source-p99-5.png)

![](../images/source-p99-6.png)

![](../images/source-p99-7.png)

![](../images/source-p99-8.png)

**Figure 53** Metropolis harness vs. memoryless sampling for AHC010 (analog of Figure 6), across model–effort pairs
(columns). The IID reference is the run’s own pool of 16,384 cold starts, which are independent draws of the first

request of every walker. The first row shows the gap between the mean best reward of a Metropolis walker after _C_
steps and the expected best of _C_ IID draws; bands are _±_ 1 standard error across the 32 walkers. The second row shows
compute efficiency as a function of reward level, where the optimal-temperature Metropolis walker is chosen separately
for each reward level, up to the highest reward IID sampling reaches within 4,096 draws.


99

**C.7.3** **Prompts**


Every request begins with the same task context (Prompt C.7.1), which states the public-lite suite. The
Direct request appends the IID prompt (Prompt C.7.2). The Diversity request is the Direct request with its
paragraph “Write one complete C++17 program . . . implement it in full.” replaced by Prompt C.7.3. The
Metropolis cold start appends Prompt C.7.4 to the task context; every later request of a walker appends the
continuation template (Prompt C.7.5) over the walker’s own incumbent.



![](../images/source-p100-1.png)

100

![](../images/source-p101-1.png)



![](../images/source-p101-2.png)



![](../images/source-p101-3.png)



![](../images/source-p101-4.png)



101

![](../images/source-p102-1.png)





**C.8** **Fast solutions to hard Codeforces problems**


We took two recent, difficult Codeforces problems, 2239F “Colorful Works” and 2223E “Zhily and Permutation”,

rated 3500 (the highest rating). A program has to solve the problem exactly, and its reward measures how
fast it runs on a fixed set of tests.


**Program space.** Each candidate program _x_ is one C++ source file, compiled with GNU g++ 11.4. It reads
one test on standard input and writes the answer to standard output. A wrapper runs main on a thread
whose stack is as large as the problem’s memory limit (256 MB for 2239F, 1,024 MB for 2223E). Programs
run in a sandbox that hides the tests, the answers, the reference solutions and all other programs, without
network access.


**Landscape.** A program is _valid_ if it compiles, answers every _small_ _to_ _medium_ test correctly within 30 s, and
gives no wrong answer, crash, or memory or output overrun on the _large_ tests, which only check correctness
(a large test may time out). The small to medium tests (61 for 2239F, 47 for 2223E) are the official examples

and tests of increasing size; the large tests are those on which a slow but correct solution needs more than
10 s (plus additional correctness-only tests added to prevent hacks). The running time _t_ ( _x_ ) is the sum of its
CPU times over the small to medium tests. The reward is the log-speedup over a reference solution,




_[−]_ _[t]_ [f][oor]
_R_ ( _x_ ) = ln _[t]_ [ref]

_t_ ( _x_ ) _−_ _t_ floor



_,_ (49)



where _t_ ref is the running time of the reference solution and _t_ floor that of an empty program. In particular
_R_ = 0 is the reference’s speed. An invalid program is not scored.


**Sampler.** The task context Γ0 (Prompt C.8.1) asks for a complete C++ program, states that the score is
based on the total running time over hidden tests (less is better) and zero for a program that fails any of
them, and gives the answer format and a response limit of about 100,000 tokens; the problem statement


102

follows (with its examples and notes). There is no system prompt and no starter program. In the memoryless
IID harness every request is Γ0 alone (the _plain_ _prompt_ ). There are three _ban_ prompts, each appending
to Γ0 a constraint that forbids a dominant ingredient of the plain answers (Prompts C.8.3 to C.8.5). _Ban_
_(cin/cout)_, used on both problems, forbids stream and formatted input and output; _Ban_ _(64-bit_ _words)_ forbids

doing the shift-and-XOR passes of 2239F one machine word of at most 64 bits at a time; _Ban_ _(nested_ _vector)_
forbids separately allocated rows in 2223E. In the Metropolis harness each request is Γ( _t_ ) = Γ0 + Γfeedback( _t_ )
(Prompt C.8.2), which shows the source of the incumbent and its total running time, says that a Metropolis

rule chose it and that it need not be the fastest program found so far, and asks the agent to improve it or
write a different program. A valid proposal is accepted by Equation (4) applied to _R_, so a slower proposal
is accepted with probability [︁( _t_ ( _xt_ ) _−_ _t_ floor) _/_ ( _t_ ( _xt_ +1) _−_ _t_ floor)]︁1 _/T_ . An invalid proposal leaves the incumbent



is accepted with probability [︁( _t_ ( _xt_ ) _−_ _t_ floor) _/_ ( _t_ ( _xt_ +1) _−_ _t_ floor)]︁1 _/T_ . An invalid proposal leaves the incumbent

unchanged and is not a step, but its output tokens are counted. Walker _k_ at every temperature and the _k_ -th
IID run start from the same program, the model’s _k_ -th valid answer to Γ0.


**Experimental setup.** We run Muse Spark 1.3 at low effort, Claude Opus 5.5 at low effort and GPT-6 Luna at
medium effort, with an output cap of 100,000 tokens per response. For every model and problem, the IID
harness runs 8 independent runs of 1,024 valid answers with the plain prompt and with each ban, and the
Metropolis harness 8 walkers of 1,024 valid steps at each temperature _T_ _∈{_ 0 _,_ 0 _._ 1 _,_ 0 _._ 3 _,_ 0 _._ 6 _,_ 1 _}_ .


**C.8.1** **Results:** **memoryless IID harness**


Figure 54 shows the effect of the bans on IID sampling with Muse Spark 1.3, and Figures 55 and 56 the
distributions of proposal rewards of both harnesses for all three models. Table 5 lists the mean best rewards
after 1,024 valid steps.


**The bans raise the best reward.** After 1,024 valid answers, Ban (cin/cout) raises Muse’s mean best reward
from 0 _._ 17 to 0 _._ 78 on 2239F and from 0 _._ 55 to 0 _._ 96 on 2223E. Ban (64-bit words) raises the mean reward of a
valid answer on 2239F (from _−_ 0 _._ 52 to _−_ 0 _._ 36), its variance (from 0 _._ 35 to 0 _._ 83) and the mean best after 1,024
answers (to 1 _._ 03), but only 25% of its answers are valid, so a valid answer costs 245k output tokens, against
73k with the plain prompt. Ban (nested vector) on 2223E raises the mean best to 0 _._ 70.


**Claude Opus 5.5 and GPT-6 Luna sample faster programs than Muse Spark 1.3.** On 2239F the mean reward of a
valid plain answer is 0 _._ 36 for Claude Opus 5.5 and 0 _._ 09 for GPT-6 Luna, against _−_ 0 _._ 52 for Muse Spark 1.3,
and the mean best of an IID run of 1,024 answers is 1 _._ 12 and 1 _._ 35, against 0 _._ 17. On 2223E only Claude Opus
5.5 is far ahead: the means are _−_ 0 _._ 01, _−_ 0 _._ 52 and _−_ 0 _._ 67, and the mean bests 1 _._ 01, 0 _._ 60 and 0 _._ 55.


**C.8.2** **Results:** **Metropolis harness**


Figures 57 and 59 show the Metropolis dynamics, and Figures 58 and 60 compare the Metropolis harness
with IID sampling of the plain prompt.


**Above** _T_ = 0 **most proposals are accepted.** At _T_ = 0 the walkers accept 2%–5% of their proposals; by step
64 the acceptance rate over the trailing 16 steps is at most 23% for every model and problem. At _T_ _≥_ 0 _._ 1,
Muse Spark 1.3 accepts 57%–92% of its proposals, and Claude Opus 5.5 and GPT-6 Luna 92%–100%. Their
proposals mostly run as fast as the incumbent: at _T_ _≥_ 0 _._ 1, 92%–98% of them have a reward within 0 _._ 05 of
the incumbent’s (Muse Spark 1.3: 44%–66%), and a Claude Opus 5.5 walker spends 2.0–2.3M output tokens
on 2239F (GPT-6 Luna: 5.8–6.5M), against 15.5M and 85.5M for an IID run with the same number of valid
answers. After 1,024 steps, the incumbent of a Muse Spark 1.3 walker at _T_ _≥_ 0 _._ 1 is 0 _._ 19–0 _._ 56 below the best
program its walk has found on 2239F and 0 _._ 22–0 _._ 75 on 2223E.


**For Muse Spark 1.3, Metropolis beats IID sampling at every temperature.** On 2239F the gap _δ_ ( _C_ ) is already
0 _._ 16–0 _._ 41 after the first proposal and grows to 1 _._ 42–1 _._ 69 at _C_ = 1 _,_ 024: a mean best speedup of 4.9–6.4 _×_
at the five temperatures, against 1.19 _×_ for IID runs of 1,024 answers. The best reward that IID sampling
reaches within 2,048 draws, 0 _._ 21, is passed after 2 steps, so the compute efficiency there exceeds 1,024. On
2223E _δ_ ( _C_ ) is positive from _C_ = 4–13 on (depending on _T_ ) and reaches 0 _._ 91–1 _._ 22 at _C_ = 1 _,_ 024 (4.3–5.9 _×_,
against 1.74 _×_ ); the IID best within 2,048 draws, 0 _._ 67, is passed after 22 steps, where the compute efficiency
exceeds 93. The five temperatures end close to each other compared with their lead over IID sampling: at
_C_ = 1 _,_ 024 they are within 0.27 of each other on 2239F and 0.31 on 2223E. The bans do not close the gap:
their mean best after 1,024 answers, 1 _._ 03 on 2239F and 0 _._ 96 on 2223E, is below every temperature.


103




[︁



( _t_ ( _xt_ ) _−_ _t_ floor) _/_ ( _t_ ( _xt_ +1) _−_ _t_ floor)

**(a)**


1.0


0.5


0.0


−0.5


**(e)**


1.0


0.5


0.0


−0.5



![](../images/source-p104-1.png)

2 16 128 1,024
IID answers _C_


2 16 128 1,024
IID answers _C_



![](../images/source-p104-2.png)

10 [5] 10 [6] 10 [7] 10 [8]

Mean cumulative

tokens


10 [5] 10 [6] 10 [7]

Mean cumulative

tokens



![](../images/source-p104-3.png)

50k 60k
Mean tokens /

request


40k
Mean tokens /

request



![](../images/source-p104-4.png)

50k 60k
Mean tokens /

request


40k
Mean tokens /

request



**(c)**


−0.2


−0.4


**(g)**


−0.5


−0.6



**(b)**


1.0


0.5


0.0


−0.5


**(f)**


1.0


0.5


0.0


−0.5



**(d)**


0.8


0.6


0.4


**(h)**


0.44


0.42


0.40


0.38



![](../images/source-p104-5.png)

![](../images/source-p104-6.png)

![](../images/source-p104-7.png)

![](../images/source-p104-8.png)

**Figure 54** Bans in memoryless Codeforces sampling with Muse Spark 1.3. Rows show 2239F and 2223E. Columns
show the expected best reward of _C_ distinct draws from each pool of valid answers versus _C_ (a, e) and versus mean
cumulative output tokens (b, f), and the mean (c, g) and variance (d, h) of the reward of a valid answer versus mean
output tokens per request. The plain prompt uses solid curves and circles, the bans dashed and dotted curves and
triangles. Bands and bars are 95% bootstrap intervals over runs.


**Table 5** Mean best reward _R_ [ˆ] (1 _,_ 024) after 1,024 valid steps on the two Codeforces problems, with the speedup _eR_ ˆ over

the reference solution in parentheses; the best setting of each model and problem is in bold. IID rows give the mean
over the 8 runs of each prompt of a run’s best among its 1,024 valid answers; the second ban is Ban (64-bit words) on
2239F and Ban (nested vector) on 2223E; Metropolis rows give the mean over 8 walkers.


















|Col1|2239F “Colorful Works”<br>Muse Claude GPT-6<br>Spark 1.3 Opus 5.5 Luna|2223E “Zhily and Permutation”<br>Muse Claude GPT-6<br>Spark 1.3 Opus 5.5 Luna|
|---|---|---|
|IID, plain prompt<br>IID, Ban (cin/cout)<br>IID, second ban|0_._17 (1.2)<br>1_._12 (3.1)<br>1_._35 (3.9)<br>0_._78 (2.2)<br>1_._22 (3.4)<br>**1****_._45 (4.3)**<br>1_._03 (2.8)<br>**1****_._43 (4.2)**<br>0_._77 (2.2)|0_._55 (1.7)<br>1_._01 (2.7)<br>0_._60 (1.8)<br>0_._96 (2.6)<br>1_._13 (3.1)<br>0_._88 (2.4)<br>0_._70 (2.0)<br>**1****_._16 (3.2)**<br>0_._54 (1.7)<br> <br>|
|Metropolis, _T_ = 0<br>Metropolis, _T_ = 0_._1<br>Metropolis, _T_ = 0_._3<br>Metropolis, _T_ = 0_._6<br>Metropolis, _T_ = 1|1_._60 (4.9)<br>1_._17 (3.2)<br>1_._35 (3.9)<br>1_._82 (6.2)<br>1_._15 (3.1)<br>1_._27 (3.6)<br>**1****_._86 (6.4)**<br>1_._04 (2.8)<br>1_._16 (3.2)<br>1_._73 (5.7)<br>1_._17 (3.2)<br>1_._19 (3.3)<br>1_._72 (5.6)<br>1_._16 (3.2)<br>1_._00 (2.7)|**1****_._78 (5.9)**<br>0_._34 (1.4)<br>**0****_._91 (2.5)**<br>1_._49 (4.5)<br>0_._17 (1.2)<br>0_._88 (2.4)<br>1_._47 (4.3)<br>0_._10 (1.1)<br>0_._87 (2.4)<br>1_._61 (5.0)<br>0_._13 (1.1)<br>0_._78 (2.2)<br>1_._54 (4.7)<br>0_._21 (1.2)<br>0_._83 (2.3)|



**For Claude Opus 5.5 and GPT-6 Luna it does not, except for GPT-6 Luna on 2223E.** Their stronger IID answers
leave Metropolis less to add. On 2239F, Claude Opus 5.5’s Metropolis is ahead at intermediate compute
(compute efficiency up to 7.1) but _δ_ (1 _,_ 024) is only _−_ 0 _._ 08 to 0 _._ 04; for GPT-6 Luna _δ_ (1 _,_ 024) is _−_ 0 _._ 36 to _−_ 0 _._ 00

and the compute efficiency stays between 0.39 and 1.7. On 2223E, Claude Opus 5.5’s walkers improve slowly:
from a mean starting reward of _−_ 0 _._ 15 they reach 0 _._ 10–0 _._ 34 after 1,024 steps, against 1 _._ 01 for 1,024 IID
answers, so _δ_ ( _C_ ) is negative at every temperature from _C_ = 2 on. GPT-6 Luna’s walkers on 2223E end
0 _._ 17–0 _._ 31 above IID sampling and pass its best within 2,048 draws after 56 steps (compute efficiency up to
38).


104

**Muse Spark 1.3** **Claude Opus 5.5** **GPT-6 Luna**



**(a)**


3


2


1


0


**(d)**

2.5


2.0


1.5


1.0


0.5


0.0



![](../images/source-p105-1.png)

−2 0 2
Reward _R_


−2 0 2
Reward _R_



![](../images/source-p105-2.png)

−2 0 2
Reward _R_


−2 0 2
Reward _R_



![](../images/source-p105-3.png)

−2 0 2
Reward _R_


−2 0 2
Reward _R_



**(b)**


3


2


1


0


**(e)**


4


3


2


1


0



**(c)**


6


4


2


0


**(f)**


5


4


3


2


1


0



IID prompt


plain


Ban (cin/cout)


Ban (64-bit words)


Metropolis
temperature


_T_ = 0


_T_ = 1



![](../images/source-p105-4.png)

![](../images/source-p105-5.png)

![](../images/source-p105-6.png)

**Figure 55** Distribution of proposal rewards on 2239F “Colorful Works”. Columns show Muse Spark 1.3, Claude Opus
5.5 and GPT-6 Luna. Rows show plain-prompt versus ban IID answers, and proposals of the Metropolis harness at
the coldest and hottest temperature, _T_ = 0 and _T_ = 1 (all walkers, without the shared starting programs). Densities
are per unit of reward in bins of width 0.05, normalized over all valid answers of a series, including those outside the
plotted range; the dashed line marks the reference solution’s speed ( _R_ = 0).


105

**Muse Spark 1.3** **Claude Opus 5.5** **GPT-6 Luna**



**(a)**


1.5


1.0


0.5


0.0


**(d)**


2.0


1.5


1.0


0.5


0.0



![](../images/source-p106-1.png)

−2 0 2
Reward _R_


−2 0 2
Reward _R_



![](../images/source-p106-2.png)

−2 0 2
Reward _R_


−2 0 2
Reward _R_



![](../images/source-p106-3.png)

−2 0 2
Reward _R_


−2 0 2
Reward _R_



**(b)**


3


2


1


0


**(e)**


3


2


1


0



**(c)**


2.0


1.5


1.0


0.5


0.0


**(f)**


3


2


1


0



IID prompt


plain


Ban (cin/cout)


Ban (nested vector)


Metropolis
temperature


_T_ = 0


_T_ = 1



![](../images/source-p106-4.png)

![](../images/source-p106-5.png)

![](../images/source-p106-6.png)

**Figure 56** Distribution of proposal rewards on 2223E “Zhily and Permutation”. Columns show Muse Spark 1.3, Claude
Opus 5.5 and GPT-6 Luna. Rows show plain-prompt versus ban IID answers, and proposals of the Metropolis harness
at the coldest and hottest temperature, _T_ = 0 and _T_ = 1 (all walkers, without the shared starting programs). Densities
are per unit of reward in bins of width 0.05, normalized over all valid answers of a series, including those outside the
plotted range; the dashed line marks the reference solution’s speed ( _R_ = 0).


106

**Muse Spark 1.3** **Claude Opus 5.5** **GPT-6 Luna**



**(a)**


1.5


1.0


0.5


0.0


**(d)**


0.6


0.4


0.2


0.0


**(g)**

1


0.75


0.5


0.25


0



![](../images/source-p107-1.png)

2 16 128 1,024
Valid steps _t_


2 16 128 1,024
Valid steps _t_


2 16 128 1,024
Valid steps _t_



![](../images/source-p107-2.png)

2 16 128 1,024
Valid steps _t_


2 16 128 1,024
Valid steps _t_


2 16 128 1,024
Valid steps _t_


Metropolis _T_



**(b)**


1.0


0.8


0.6


**(e)**


0.10


0.05


0.00


**(h)**
1


0.75


0.5


0.25


0



**(c)**


1.0


0.5


**(f)**


0.15


0.10


0.05


0.00


**(i)**
1


0.75


0.5


0.25


0


_T_ = 1



![](../images/source-p107-3.png)

2 16 128 1,024
Valid steps _t_


2 16 128 1,024
Valid steps _t_


2 16 128 1,024
Valid steps _t_



![](../images/source-p107-4.png)

![](../images/source-p107-5.png)

_T_ = 0.3


_T_ = 0.6



![](../images/source-p107-6.png)

![](../images/source-p107-7.png)

incumbent


best so far



_T_ = 0


_T_ = 0.1



![](../images/source-p107-8.png)

![](../images/source-p107-9.png)

**Figure 57** Metropolis dynamics on 2239F “Colorful Works” as a function of valid steps, for each model (columns) and
temperature (colors), 8 walkers per temperature. The first row shows the walkers’ mean incumbent reward (solid) and
mean best reward (dashed) at every temperature; the second row the gap between the two at every temperature (zero
at _T_ = 0); the third row the share of proposals accepted over the trailing 16 steps.


107

Metropolis _T_


0 0.1 0.3 0.6 1



IID



plain prompt Ban (cin/cout) Ban (64-bit words)



**Muse Spark 1.3** **Claude Opus 5.5** **GPT-6 Luna**



**(a)**

2


1


0


**(d)**


1.5


1.0


0.5


0.0


**(g)**


1,000


100


10


1



![](../images/source-p108-1.png)

2 16 128 1,024
Compute _C_


2 16 128 1,024
Compute _C_

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
||Metro<br>2,048|polis passes<br> IID draws af|the best of<br>  ter 2 steps|



2 16 128 1,024
Metropolis compute _C_ Met



![](../images/source-p108-2.png)

2 16 128 1,024
Compute _C_


2 16 128 1,024
Compute _C_

|Col1|Col2|Col3|
|---|---|---|
||||



2 16 128 1,024
Metropolis compute _C_ Met


Target reward ̂ _R_


0.57 1.17



![](../images/source-p108-3.png)

2 16 128 1,024
Compute _C_


2 16 128 1,024
Compute _C_


2 16 128 1,024
Metropolis compute _C_ Met


Target reward ̂ _R_


0.20 1.35



**(b)**


1.25


1.00


0.75


0.50


**(e)**


0.2


0.1


0.0


−0.1


**(h)**


10


1



**(c)**


1


0


−1


−2


−3


**(f)**


0.2


0.0


−0.2


−0.4


−0.6


**(i)**


2


1


0.5



![](../images/source-p108-4.png)

![](../images/source-p108-5.png)

![](../images/source-p108-6.png)

![](../images/source-p108-7.png)

![](../images/source-p108-8.png)

**Figure 58** Metropolis harness versus memoryless sampling on 2239F “Colorful Works”, for each model (columns). (a–c)
Mean best reward _R_ [ˆ] ( _C_ ) of Metropolis at each temperature _T_ (color) and of IID sampling with the plain prompt
(black) and the two bans (gray); each curve is the mean over 8 walkers or runs of the best reward within the first _C_

valid steps. (d–f) Gap _δ_ ( _C_ ) = _R_ [ˆ] Met( _C_ ) _−_ _R_ [ˆ] IID( _C_ ) to the plain prompt. Bands in (a–f) are _±_ 1 standard error across
walkers and runs. (g–i) Iso-reward compute efficiency _C_ IID( _R_ [ˆ] ) _/C_ Met( _R_ [ˆ] ), where for Metropolis each target reward _R_ [ˆ]
uses the temperature that reaches it first, and _C_ IID is the number of distinct draws from the pool of all 8,192 valid
plain answers whose expected best reaches _R_ [ˆ], up to the highest reward reached within 2,048 draws, from _C_ Met = 2 on
(at _C_ Met = 1 the walkers are still at their starting programs); where Metropolis passes that reward, the triangle and

arrow mark the lower bound 2 _,_ 048 _/C_ Met on the efficiency.


108

**Muse Spark 1.3** **Claude Opus 5.5** **GPT-6 Luna**



**(a)**


1


0


−1


**(d)**

0.8


0.6


0.4


0.2


0.0


**(g)**

1


0.75


0.5


0.25


0



![](../images/source-p109-1.png)

2 16 128 1,024
Valid steps _t_


2 16 128 1,024
Valid steps _t_


2 16 128 1,024
Valid steps _t_



![](../images/source-p109-2.png)

2 16 128 1,024
Valid steps _t_


2 16 128 1,024
Valid steps _t_


2 16 128 1,024
Valid steps _t_


Metropolis _T_



**(b)**


0.2


0.0


−0.2


**(e)**


0.3


0.2


0.1


0.0


**(h)**
1


0.75


0.5


0.25


0



**(c)**


0.5


0.0


**(f)**


0.4


0.2


0.0


**(i)**
1


0.75


0.5


0.25


0


_T_ = 1



![](../images/source-p109-3.png)

2 16 128 1,024
Valid steps _t_


2 16 128 1,024
Valid steps _t_


2 16 128 1,024
Valid steps _t_



![](../images/source-p109-4.png)

![](../images/source-p109-5.png)

_T_ = 0.3


_T_ = 0.6



![](../images/source-p109-6.png)

![](../images/source-p109-7.png)

incumbent


best so far



_T_ = 0


_T_ = 0.1



![](../images/source-p109-8.png)

![](../images/source-p109-9.png)

**Figure 59** Metropolis dynamics on 2223E “Zhily and Permutation” as a function of valid steps, for each model (columns)
and temperature (colors), 8 walkers per temperature. The first row shows the walkers’ mean incumbent reward (solid)
and mean best reward (dashed) at every temperature; the second row the gap between the two at every temperature
(zero at _T_ = 0); the third row the share of proposals accepted over the trailing 16 steps.


109

Metropolis _T_


0 0.1 0.3 0.6 1



IID



plain prompt Ban (cin/cout) Ban (nested vector)



**Muse Spark 1.3** **Claude Opus 5.5** **GPT-6 Luna**



**(a)**


1


0


−1


**(d)**


1.0


0.5


0.0


−0.5


**(g)**


100


10


1



![](../images/source-p110-1.png)

2 16 128 1,024
Compute _C_


2 16 128 1,024
Compute _C_


2 16 128 1,024
Metropolis compute _C_ Met


Target reward ̂ _R_


−0.35 0.67



![](../images/source-p110-2.png)

2 16 128 1,024
Compute _C_


2 16 128 1,024
Compute _C_


2 16 128 1,024
Metropolis compute _C_ Met


Target reward ̂ _R_


−0.09 0.34



**(b)**


1.0


0.5


0.0


**(e)**


0.0


−0.5


−1.0


**(h)**


1


0.1


0.01



**(c)**

1.0


0.5


0.0


−0.5


**(f)**


0.4


0.2


0.0


−0.2


**(i)**



![](../images/source-p110-3.png)

![](../images/source-p110-4.png)

100


10


1

|Col1|Col2|≥37|Col4|
|---|---|---|---|
|||||
|||||



2 16 128 1,024
Metropolis compute _C_ Met


Target reward ̂ _R_


−0.13 0.66



2 16 128 1,024
Compute _C_


2 16 128 1,024
Compute _C_



![](../images/source-p110-5.png)

![](../images/source-p110-6.png)

![](../images/source-p110-7.png)

![](../images/source-p110-8.png)

**Figure 60** Metropolis harness versus memoryless sampling on 2223E “Zhily and Permutation”, for each model (columns).
(a–c) Mean best reward _R_ [ˆ] ( _C_ ) of Metropolis at each temperature _T_ (color) and of IID sampling with the plain prompt
(black) and the two bans (gray); each curve is the mean over 8 walkers or runs of the best reward within the first _C_

valid steps. (d–f) Gap _δ_ ( _C_ ) = _R_ [ˆ] Met( _C_ ) _−_ _R_ [ˆ] IID( _C_ ) to the plain prompt. Bands in (a–f) are _±_ 1 standard error across
walkers and runs. (g–i) Iso-reward compute efficiency _C_ IID( _R_ [ˆ] ) _/C_ Met( _R_ [ˆ] ), where for Metropolis each target reward _R_ [ˆ]
uses the temperature that reaches it first, and _C_ IID is the number of distinct draws from the pool of all 8,192 valid
plain answers whose expected best reaches _R_ [ˆ], up to the highest reward reached within 2,048 draws, from _C_ Met = 2 on
(at _C_ Met = 1 the walkers are still at their starting programs); where Metropolis passes that reward, the triangle and

arrow mark the lower bound 2 _,_ 048 _/C_ Met on the efficiency.


110

**C.8.3** **Prompts**


Every request begins with the task context (Prompt C.8.1), which ends with the problem statement. A
plain IID request is the task context alone. A ban request is the task context, a blank line and the ban
(Prompts C.8.3 to C.8.5). A walker’s starting program comes from plain requests; every proposal request of a

walker appends the feedback template (Prompt C.8.2) to the task context, filled in with the walker’s current
incumbent.



![](../images/source-p111-1.png)

![](../images/source-p111-2.png)



![](../images/source-p111-3.png)





![](../images/source-p111-4.png)





111

![](../images/source-p112-1.png)




### **D Measuring the roughness of the reward landscape**

This appendix gives the definitions, estimators and additional results behind Section 3.2.2. We use bin packing
as a case study, because it is the only task for which both the behavioral and the semantic distance are
available, and summarize the semantic analysis of matrix multiplication and function minimization at the end.
No new model calls were made: all programs and rewards come from the experiments of Section 3.2.


**D.1** **Length scales in the NK model**


Let _x_ and _y_ differ in _d_ bits. A local term _Ri_ in Equation (5) depends on _K_ + 1 bits; it is unchanged if none of
them is flipped and otherwise takes an independent value, so, over landscapes,



)︃



_N_
_≈_ _e_ _[−]_ [(] _[K]_ [+1)] _[d/N]_ _,_ _ℓ_ = (50)
_K_ + 1 _[.]_



)︂ _K_ +1



1 _−_ _[d]_
_N_



(︂



_ρ_ ( _d_ ) =



(︃ _N_ _−_ _K −_ 1)︃/︂(︃ _N_



_d_



_d_



_≈_



For a walker that flips one random bit per step and accepts every move, the reward correlation after _t_ steps is
_ρ_ ( _t_ ) = 2 _[−]_ [(] _[K]_ [+1)][ ∑︁] _[K]_ [+1] (︁ _K_ +1)︁(1 _−_ 2 _p/N_ ) _[t]_ _≈_ _e_ _[−]_ [(] _[K]_ [+1)] _[t/N]_, since a term returns to its value only if each of its



_ρ_ ( _t_ ) = 2 _[−]_ [(] _[K]_ [+1)][ ∑︁] _[K]_ _p_ =0 [+1] (︁ _Kp_ +1)︁(1 _−_ 2 _p/N_ ) _[t]_ _≈_ _e_ _[−]_ [(] _[K]_ [+1)] _[t/N]_, since a term returns to its value only if each of its

bits has been flipped an even number of times (Weinberger, 1990). With _s_ = 1 the per-step decorrelation
is _r_ = 1 _−_ _ρ_ (1) = ( _K_ + 1) _/N_, which equals _δR_ [2] _/_ (2 _σR_ [2] [)] [with] _[δR]_ [the] [temperature] [unit] [of] [Section] [2.2.1] [and]

_σR_ [2] [=] [1] _[/]_ [(12] _[N]_ [)][:] [the] [squared] [reward] [change] [of] [a] [typical] [step] [over] [the] [variance] [of] [the] [landscape,] [a] [form]

that makes no reference to bits. Unrelated states sit at _⟨d⟩_ = _N/_ 2, so _nℓ_ = ( _K_ + 1) _/_ 2. The two ratios are
independent: landscapes with _N_ = 100, _K_ = 4 and _N_ = 1000, _K_ = 49 have the same one-flip correlation
_ρ_ (1) = 0 _._ 95, but changing 10% of the bits leaves a correlation of 0 _._ 59 in the first and 0 _._ 005 in the second,
which contain 2 _._ 5 and 25 correlation lengths between unrelated states. By exchangeability of the local terms,
E[ _R_ ( _y_ ) _| R_ ( _x_ ) _, d_ ] = [1] [+] _[ ρ]_ [(] _[d]_ [) (] _[R]_ [(] _[x]_ [)] _[ −]_ [1] [)] [exactly,] [with] [the] [same] _[ρ]_ [(] _[d]_ [)] [at] [every] [reward] [level,] [so] [in] [the] [NK] [model]



(︁ _K_ +1



)︁



_p_ =0



_p_



E[ _R_ ( _y_ ) _| R_ ( _x_ ) _, d_ ] = [1] 2 [+] _[ ρ]_ [(] _[d]_ [) (] _[R]_ [(] _[x]_ [)] _[ −]_ 2 [1] [)] [exactly,] [with] [the] [same] _[ρ]_ [(] _[d]_ [)] [at] [every] [reward] [level,] [so] [in] [the] [NK] [model]

the correlation does not depend on reward. The Hamming distance is also not fuzzy, _ρ_ ( _d_ ) _→_ 1 as _d_ _→_ 0.
Finally, the distribution of the overlap _q_ = 1 _−_ _d/⟨d⟩_ between states of equal reward distinguishes small _K_,
where good states and local optima overlap strongly and independent walkers end in the same region, from
large _K_, where all overlaps are centered on _q_ _≈_ 0, as in the random energy model (Kauffman and Levin, 1987;
Derrida, 1981).



**D.2** **Estimators**


All quantities are computed separately for each experiment (effort, prompt or temperature). A program that
occurs several times counts once, with its rewards averaged, and only valid programs enter. Rewards are
replaced by their rank-Gaussian scores



_z_ ( _x_ ) = Φ _[−]_ [1]



(︃ rank( _x_ ) _−_ 12

_n_



)︃



_,_ (51)



where _n_ is the number of distinct programs, tied rewards share the mean of their ranks and Φ is the standard
normal distribution function. This removes the heavy tails of broken programs and the gaps between program
families, which would otherwise dominate correlations, and makes every result invariant under monotone
reparameterizations of the reward. A consequence is that _z_ measures quality relative to the experiment: a
narrow, high-reward experiment, such as the Metropolis proposals, is spread over the full normal distribution,
which lowers its correlations relative to a broad one. We bin all pairs of distinct programs by distance and
compute the symmetrized Pearson correlation of ( _z_ ( _x_ ) _, z_ ( _y_ )) in each bin; _ℓ_ is the distance beyond which _ρ_


112

IID, Direct prompt IID, Diversity prompt
Metropolis proposals, _T_ = 0 _T_ = 0.2
_T_ = 0.6 _T_ = 0.8



Top third
Bottom third


**(d) Reward dependence**


1.0


0.5


0.0


−0.5


−1.0

|Col1|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||
||||||
|0.0<br>0.2<br>0.4<br>0.6<br>_d_beh (bin center)<br>e walker|0.0<br>0.2<br>0.4<br>0.6<br>_d_beh (bin center)<br>e walker|0.0<br>0.2<br>0.4<br>0.6<br>_d_beh (bin center)<br>e walker|0.0<br>0.2<br>0.4<br>0.6<br>_d_beh (bin center)<br>e walker|0.0<br>0.2<br>0.4<br>0.6<br>_d_beh (bin center)<br>e walker|



Unrelated, same _d_ beh ( _T_ = 0.2)
Unrelated, same _d_ sem ( _T_ = 0.2)


**Along a walker**



_T_ = 0.4
_T_ = 1



**(a)** **IID and proposals**

1.0


0.5


0.0


−0.5


−1.0

0 0.01 0.1 0.7
Behavioral distance _d_ beh


**(e)**

1.0


0.5


0.0


0.4 0.8 1.2 1.6
Semantic distance _d_ sem



**(b)** **Current programs**
1.0


0.5


0.0


−0.5


−1.0


|Col1|1|
|---|---|
|||
|||
|||
|||



![](../images/source-p113-1.png)

0 0.01 0.1 0.7
Behavioral distance _d_ beh


Top third
Bottom third


**(f) Reward dependence**

1.0


0.5


0.0


0.4 0.6 0.8 1.0
_d_ sem (bin center)



**(c)**

1.0


0.5


0.0


−0.5


−1.0



Same walker
Different walkers
Consecutive proposals,
lags 1-256


**Same vs different**

**walker (** _T_ **= 0.2)**



0 0.01 0.1 0.7
Behavioral distance _d_ beh


Unrelated proposals
( _T_ = 0.2)
Same walker,
lags 1-256


**(g)** **Along a walker**

0.6



**vs lag**


1 4 16 64 256
Lag (valid steps)



**(h)**


0.3


0.2


0.1


0.0


−0.1



0.4


0.2


0.0



|Col1|Col2|
|---|---|
|~~1~~|~~4~~16|
||~~64~~256|
|||
|||


0.4 0.8 1.2 1.6
Semantic distance _d_ sem



![](../images/source-p113-2.png)

![](../images/source-p113-3.png)

![](../images/source-p113-4.png)

![](../images/source-p113-5.png)

**Figure 61** Reward correlation in bin packing (Muse Spark 1.3, medium effort); top row behavioral distance, bottom row
semantic distance. Colors: IID Direct black, IID Diversity gray, Metropolis temperature from blue ( _T_ = 0) through
lavender ( _T_ = 0 _._ 4) to orange-red ( _T_ = 1). (a, b) Behavioral distance (16 _,_ 000 probe states; the axis is linear below
0 _._ 01 and logarithmic above) for IID sampling and Metropolis proposals (a) and for Metropolis current programs (b).
(c) Metropolis proposals at _T_ = 0 _._ 2, pairs split into pairs from the same walker and from different walkers; stars:

consecutive proposals at their mean distance (labels: lag). (d, f) One-sided correlation for anchors in the top (solid, filled
symbols) and bottom (dashed, open symbols) third of the rewards, _ρ_ ( _d | R_ ) = (︁E[ _z_ ( _y_ ) _| z_ ( _x_ ) _∈_ _BR, d_ ] _−_ _z_ ¯)︁ _/_ (︁ _z_ ¯ _BR_ _−_ _z_ ¯)︁,

which equals _ρ_ ( _d_ ) at every _R_ in the NK model. (e) Semantic distance; dotted line: random-pair distance. (g) Distinct
proposals from the same walker (stars, labeled by lag) on the semantic correlation curve of unrelated proposals. (h)
Correlation of distinct proposals along a walker against lag, with that of unrelated pairs at the same behavioral (gray
dashed) and semantic (gray dotted) distance. Dotted horizontal lines: 1 _/e_ .



(︁



E[ _z_ ( _y_ ) _| z_ ( _x_ ) _∈_ _BR, d_ ] _−_ _z_ ¯



)︁



_/_



(︁



)︁



_z_ ¯ _BR_ _−_ _z_ ¯



stays below 1 _/e_ (the last downward crossing among nonzero distances, by linear interpolation; for a monotone
_ρ_ this is the first crossing) and _⟨d⟩_ the mean distance over all pairs. When _ρ_ _<_ 1 _/e_ at every nonzero
distance, _ℓ_ and _nℓ_ are undefined. For the semantic distance each experiment is centered on its own programs
(Equation (37)); after rescaling by _⟨d⟩_, other choices of the reference set change the results little. The step

size compares one walker with itself one step later, and we measure the per-step decorrelation directly as
_r_ = 1 _−_ Corr(︁ _z_ ( _xt−_ 1) _, z_ ( _x_ _[′]_ [)] )︁, with ranks pooled over the current programs and proposals of an experiment.



(︁



_z_ ( _xt−_ 1) _, z_ ( _x_ _[′]_



_t_ [)]



)︁



, with ranks pooled over the current programs and proposals of an experiment.



**D.3** **Bin packing**


**Correlation lengths.** Figure 61 and Table 6 collect the correlation functions. With the behavioral distance,
about two correlation lengths separate unrelated programs for IID sampling and cold Metropolis walkers
( _nℓ_ = 1 _._ 4–2 _._ 2 at medium and 1 _._ 3–2 _._ 0 at low effort). Two programs that disagree on most probe states are

almost always one good and one bad program, so _ρ_ ( _d_ beh) falls to about _−_ 0 _._ 9 for _d_ beh _>_ 0 _._ 5. Since _ρ_ averaged
over all pairs vanishes, this negative tail is where the positive correlation at short distance is balanced, and it is
the reward-informed part of the metric (Section 3.2.2). The decay is neither exponential nor monotone: after
the dip at _d_ beh _<_ 0 _._ 01 caused by the Best-Fit plateau (see Fuzziness below), _ρ_ has a shoulder at 0 _._ 5–0 _._ 9 out to
about 0 _._ 4 _⟨d_ beh _⟩_, followed by a roughly linear drop that crosses zero near 0 _._ 8–1 _._ 0 _⟨d_ beh _⟩_ . Fits of _c_ +( _ρ_ 0 _−_ _c_ ) _e_ _[−][d/ξ]_

are therefore degenerate (the offset _c_ runs to its bound), and we define _ℓ_ by the last 1 _/e_ crossing (Section D.2);


113

distance experiment _n_ _ρ_ at smallest _d_ _⟨d⟩_ _ℓ_ _nℓ_


behavioral IID Direct 2058 0.91 0.234 0.147 1.59
IID Diversity 2782 0.97 0.304 0.178 1.70
Metropolis proposals, _T_ = 0 2769 0.95 0.210 0.127 1.66
Metropolis proposals, _T_ = 0 _._ 2 2757 0.88 0.211 0.118 1.79
Metropolis current programs, _T_ = 0 1150 0.98 0.154 0.071 2.18
Metropolis current programs, _T_ = 0 _._ 2 1920 0.97 0.167 0.120 1.39


semantic IID Direct 2058 0.67 0.998 0.286 3.49
IID Diversity 2782 0.84 0.999 0.376 2.66
Metropolis proposals, _T_ = 0 _._ 2 2757 0.63 0.999 0.287 3.48


**Table 6** Correlation lengths in bin packing (Muse Spark 1.3, medium effort), with the behavioral distance (Equation (23))
on all 16 _,_ 000 probe states. _n_ : distinct programs. “Smallest _d_ ”: pairs of distinct programs with identical behavior
( _d_ beh = 0), or the first semantic distance bin with at least 300 pairs ( _d_ sem _≈_ 0 _._ 18–0 _._ 24). _nℓ_ = _⟨d⟩/ℓ_ ; its NK translation

is _K_ + 1 = 2 _nℓ_ .


because the drop is steep there, it agrees with the crossing of _ρ_ (0) _/e_, which corrects for the fuzziness, to
within 0 _._ 07 _⟨d_ beh _⟩_ . Warm walkers at medium effort ( _T_ _≥_ 0 _._ 4) are an exception: at every nonzero distance
their proposals correlate at most 0 _._ 3 and their current programs at most 0 _._ 1, because 36–47% of their current
programs behave like Best Fit and have nearly the same true reward, so their ranks are set mostly by
evaluation noise. The semantic correlation function starts lower and decays more slowly relative to _⟨d_ sem _⟩_
( _nℓ_ = 2 _._ 7–3 _._ 5), and its correlation length is about equal to _d_ fuzz = 0 _._ 27–0 _._ 31 (Section B.1), so it is close to the

resolution limit. On programs that have both distances, the two distances are nearly unrelated (Spearman
correlation 0 _._ 07–0 _._ 23), and reward differences grow with the behavioral distance (Spearman correlation of _d_
with ( _zx −_ _zy_ ) [2] : 0 _._ 44–0 _._ 57) but hardly with the semantic one (0 _._ 02–0 _._ 18). Behaviorally identical IID programs
correlate about equally whether their descriptions are close or far apart (0 _._ 90 and 0 _._ 92), so with 16 _,_ 000 probe
states the descriptions add little reward information beyond behavior.


**Fuzziness.** With all 16 _,_ 000 probe states, the reward correlation of distinct programs with identical behavior
is 0 _._ 91 for IID Direct, 0 _._ 97 for IID Diversity, 0 _._ 88–0 _._ 95 for cold Metropolis proposals and 0 _._ 97–0 _._ 98 for cold
current programs (0 _._ 95–0 _._ 98 for all cold experiments at low effort). The residual comes almost entirely from
the Best-Fit plateau. Pairs in which both programs lie within 0 _._ 23 _⟨d_ beh _⟩_ IID of Best Fit correlate only _−_ 0 _._ 04
to 0 _._ 2, whether their behavior is identical or differs on fewer than 1% of the states, while all other behaviorally
identical pairs correlate 0 _._ 92–0 _._ 99. Programs on the plateau have essentially the same expected reward, and
every evaluation draws 64 fresh item streams, so their measured rewards differ by evaluation noise (standard
deviation 0 _._ 04–0 _._ 07 between repeated evaluations of one program), which within this narrow band sets their
ranks. For Metropolis proposals, most of whose close pairs lie on the plateau, this produces the dip of _ρ_ below
_d_ beh = 0 _._ 01 (Figure 61a). With the 96 probes of the earlier definition, many genuinely different programs and
these plateau pairs are counted as identical, which lowers the correlation at _d_ beh = 0 to 0 _._ 71 for IID Direct
and 0 _._ 41–0 _._ 56 for cold proposals (see Number and choice of probes below). Description noise explains only a
small part of the much larger fuzziness of the semantic distance (Figure 62). On the low-effort bin-packing
programs with ten descriptions per program, computing _d_ sem from all ten descriptions instead of five moves
the closest pairs from _d_ sem _≈_ 0 _._ 30–0 _._ 36 to 0 _._ 20–0 _._ 28 but raises the nearest-neighbor reward correlation by only
0 _._ 02–0 _._ 04 and changes _nℓ_ by about 5%. The rest of the semantic fuzziness reflects details of the programs
that the descriptions do not encode, of which the Best-Fit plateau below is the clearest example.


**Reward dependence and correlation along a walker.** The one-sided correlation is not the same for top and
bottom anchors (Figure 61d, f). The clearest effect, present for both distances, is that poor Metropolis
proposals, mostly failed attempts, have unpredictable neighbors, while good proposals correlate 0 _._ 66–0 _._ 98
with their behavioral neighbors at _d_ beh _<_ 0 _._ 1. Distinct proposals from the same walker are correlated in
reward: 0 _._ 36 for consecutive proposals at _T_ = 0 _._ 2, decaying to 0 _._ 12 at lag 256 (Figure 61h). At behavioral
distances _d_ beh ≳ 0 _._ 1, pairs from the same walker correlate as much as pairs from different walkers, while
at smaller distances same-walker pairs correlate more (0 _._ 8–0 _._ 95), because close pairs from different walkers
mostly lie on the Best-Fit plateau (Figure 61c). Neither distance captures all of the correlation along a walker:
consecutive proposals correlate 0 _._ 36, against 0 _._ 11 for unrelated proposals at the same behavioral distance


114

IID, Direct prompt IID, Diversity prompt
Metropolis, _T_ = 0 _T_ = 0.2 _T_ = 0.8

_n_ des = 5 (descriptions 1-5) _n_ des = 5 (descriptions 6-10) _n_ des = 10



**(a)** _d_ fuzz **versus** _n_ des **(bin packing)**

0.8



**(b)** _d_ fuzz **at** _n_ des **= 5 and** ℓ **(ticks)**


IID Direct


IID Diversity


Metropolis proposals, _T_ = 0.2


IID Direct


IID Diversity


Metropolis, _T_ = 0


Metropolis, _T_ = 0.2


Metropolis, _T_ = 0.8


IID Direct


IID Diversity


Metropolis, _T_ = 0


Metropolis, _T_ = 0.4


Metropolis, _T_ = 0.8


IID Direct


IID Diversity


Metropolis, _T_ = 0


Metropolis, _T_ = 0.4


Metropolis, _T_ = 0.8


0.0 0.2 0.4 0.6 0.8 1.0
_d_ sem (random pairs ≈ 1)



![](../images/source-p115-1.png)

0.6


0.4


0.2


0.0

2 4 6 8 10
Descriptions per program _n_ des


**(c)** **Same programs,** _n_ des **= 5 vs 10**

1.0


0.8


0.6


0.4


0.2


0.0


−0.2

0.2 0.4 0.6 0.8 1.0 1.2
Semantic distance _d_ sem



**Bin packing**


**Matmul**


**Function min.**

**GPT-6 Luna**


**Function min.**
**Muse Spark 1.3**



![](../images/source-p115-2.png)

![](../images/source-p115-3.png)

**Figure 62** Fuzziness of the semantic distance. (a) _d_ fuzz, the distance between two independent sets of _n_ des descriptions
of the same program, for bin-packing programs written by Muse Spark 1.3 at low effort with ten descriptions per
program: direct measurement (open circles, disjoint sets for _n_ des _≤_ 5) and 1 _−_ _n_ des _c/_ (1 + ( _n_ des _−_ 1) _c_ ) with _c_ the
mean cosine between centered descriptions of the same program (lines). (b) _d_ fuzz at _n_ des = 5 for every task and
experiment (dot: mean; bar: 5–95% of programs) with the semantic correlation length _ℓ_ (black ticks); tasks: bin
packing (medium effort), matrix multiplication, function minimization (GPT-6 Luna or Muse Spark 1.3 programs). (c)
Reward correlation of the same bin-packing programs (Metropolis current programs) with _d_ sem computed from five or
from all ten descriptions.


( _d_ beh _≈_ 0 _._ 15) and 0 _._ 14 at the same semantic distance ( _d_ sem _≈_ 0 _._ 47; Figure 61g, h), so shared lineage carries

reward information beyond both rulers.


**The Best-Fit plateau.** The level sets look very different through the two distances. With the semantic distance,
programs of equal reward are no more alike than random programs at every reward level, and clustering at
the same-basin threshold _d < ℓ_ finds only small clusters (the largest holds at most 12% of the programs of a
reward quintile, and at most 3% for IID Direct). With the behavioral distance they are strongly clustered
(Figure 63): in the two best IID reward quintiles the largest cluster holds 90–97% of the programs. One

cluster contains 921 of the 2,058 IID Direct programs, with median reward at the 75th percentile; its shortest
members are return -bins and return item - bins, so it is Best Fit, implemented in hundreds of semantically
different ways whose additions rarely change a decision. The fraction of programs within 0 _._ 23 _⟨d_ beh _⟩_ IID of
the Best-Fit program is 20% for IID Direct and 11% for IID Diversity, whose prompt bans Best Fit. Among
Metropolis current programs it rises with temperature, from 4.5% at _T_ = 0 and 9% at _T_ = 0 _._ 2 to 36% at
_T_ = 0 _._ 4 and 45–47% at _T_ _≥_ 0 _._ 6, while their median reward falls from _−_ 3 _._ 18 to _−_ 5 _._ 08, the Best-Fit value.
Warm walkers thus spend much of their time on the dominant plateau of the model’s prior, while cold walkers

leave it for better heuristics that are behaviorally distinct from Best Fit and from each other. The plateau is
soft: only 0.5–7% of the current programs (IID Direct: 3.5%) make exactly Best Fit’s choices on all 16 _,_ 000
states, since many plateau programs deviate from Best Fit on states from the other reference packings.


115

IID, Direct prompt IID, Diversity prompt
Metropolis current programs, _T_ = 0 _T_ = 0.2 _T_ = 0.4 _T_ = 0.6 _T_ = 0.8 _T_ = 1



All pairs
Quintile 3



Quintile 1 (worst)
Quintile 4



Quintile 2
Quintile 5 (best)



**(c)**


0.4


0.0


−0.4


−0.8



Current programs
Proposals
Median reward,
current programs



IID Direct (0.20)
IID Diversity (0.11)


|(a)|IID Dire|
|---|---|
|1<br>2<br>||
|1<br>2<br>||
|1<br>2<br>||
|0<br>||


|(b)|Pro|oposals, T =|
|---|---|---|
|1<br>2|||
|1<br>2|||
|1<br>2|||
|0|||



![](../images/source-p116-1.png)

0.0 0.2 0.4 0.6 0.8 1.0
Metropolis temperature _T_



**Replica overlap**

**vs time**


0 512 1,024
Valid steps _C_



**(d)The Best-Fit plateau**


0.4


0.3


0.2


0.1



−3.5


−4.0


−4.5


−5.0



−1 0 1
Behavioral overlap

_q_ = 1 − _d_ beh/ ⟨ _d_ beh ⟩



−1 0 1
Behavioral overlap

_q_ = 1 − _d_ beh/ ⟨ _d_ beh ⟩



![](../images/source-p116-2.png)

**Figure 63** Bin packing, equal-reward geometry with the behavioral distance on 16 _,_ 000 probe states (Muse Spark 1.3,
medium effort). (a, b) Distribution of the overlap _q_ = 1 _−_ _d_ beh _/⟨d_ beh _⟩_ between programs of the same reward quintile
(red: worst; blue: best) for IID Direct and for Metropolis proposals at _T_ = 0 _._ 2; the spikes at _q_ = 1 are behaviorally

identical programs. (c) Overlap between the current programs of independent walkers at the same step (averaged over
the recorded steps in bins of 64 steps). (d) Fraction of programs behaving like Best Fit (within 0 _._ 23 _⟨d_ beh _⟩_ IID of the
Best-Fit program) against temperature, with the median reward of the current programs (right axis).


**Step sizes.** The proposal step is about one behavioral correlation length for cold walkers at both efforts
( _⟨s⟩/ℓ_ = 1 _._ 0–1 _._ 3), with a broad distribution: a fifth to a third of the proposals move less than _ℓ/_ 2 (including the

0 _._ 3–2% that behave identically to their current program), about half move farther than _ℓ_, and 11–21% move
farther than 2 _ℓ_ . The small-step approximation _r_ _≈⟨s⟩/ℓ_ therefore fails, and the full average _r_ = 1 _−_ E[ _ρ_ ( _s_ )]
gives 0 _._ 66–0 _._ 75, somewhat above the directly measured _r_ = 0 _._ 56–0 _._ 66, consistent with the extra correlation
along a walker. Accepted proposals are the small ones (0 _._ 20–0 _._ 24 of the IID random-pair distance, less than
half the typical proposal), so the move of the current program decays at low temperature, from about 0 _._ 2 per
step early to below 0 _._ 01 late at _T_ = 0, because almost every proposal is rejected. Measured semantically, the
_T_ = 0 _._ 2 proposal step does shrink, from 0 _._ 67 _⟨d_ sem _⟩_ in the first 64 steps to 0 _._ 31 _⟨d_ sem _⟩_ late: proposals come to
be described more like their current program while still behaving as differently.


**Number and choice of probes.** The behavioral distance (Equation (23)) records every state of 32 reference
packings: the fixed verifier stream and seven held-out random streams, each packed by Best Fit, First Fit,
Worst Fit and random placement (uniform over the open bins and one new bin). Replaying the 31,376

medium-effort and 29,459 low-effort programs, fresh for every packing, took about 12 CPU hours. An earlier
version of the distance recorded only 96 evenly spaced calls of the Best-Fit packing of the fixed stream, which
the replay reproduces exactly. Figure 64 compares the two and intermediate probe sets. The length scales are
robust: from 96 probe states upwards, _nℓ_ = 1 _._ 4–2 _._ 4 for IID sampling and cold walkers and _⟨s⟩/ℓ_ = 0 _._ 9–1 _._ 1,
while fewer probes (24–48) give unreliable crossings. The fuzziness is not: with 96 probes, distinct programs
that agree on all probes correlate only 0 _._ 71 for IID Direct and 0 _._ 41–0 _._ 56 for cold proposals, because such
“identical” pairs include programs that differ on states the probes miss. Such pairs become rarer with more

probes (from 3.5% to 1.0% of IID Direct pairs and from 0.6% to 0.02% of _T_ = 0 proposal pairs), and the
number of distinct behaviors among the 2,058 IID Direct programs grows from 531 to 1,000. With 96 probes,
32% of IID Direct programs are Best-Fit-like and 23–27% of warm current programs make exactly Best Fit’s
choices, against 20% and 7% with 16 _,_ 000 states. Probes from packings other than Best Fit increase _ℓ_ and
_⟨d_ beh _⟩_ by up to 50%, but their ratio stays within the range above.


**D.4** **Other tasks**


For matrix multiplication (Muse Spark 1.3, medium effort), function minimization (GPT-6 Luna and Muse
Spark 1.3, medium effort), circle packing and DINOv3 pruning (Muse Spark 1.3, low and high effort) only the
current programs of Metropolis walkers, recorded every eight valid steps, and IID programs are described, so
there are no behavioral distances and no one-step quantities (Figure 65). Matrix-multiplication rewards are


116

96 probes 4,000 (8 streams, Best Fit) IID, Direct prompt IID, Diversity prompt
500 (same packing) 16,000 (8 streams × 4 policies) Metropolis, _T_ = 0 _T_ = 0.2 _T_ = 0.6 _T_ = 1



Current programs


**(d) Best-Fit-like programs**

0.6


0.4


0.2


0.0

10 [2] 10 [3] 10 [4]

Number of probe states



**(a)** **IID Direct**

1.0


0.5


0.0


−0.5


−1.0



**(b)**



**Metropolis proposals,**

_T_ **= 0**


|Col1|Col2|Col3|Col4|Col5|Col6|1.0|Col8|Col9|Col10|Col11|1.|
|---|---|---|---|---|---|---|---|---|---|---|---|
|||||||~~−~~1.0<br>~~−~~0.5<br>0.0<br>0.5<br>1.0|||||0<br>0<br>0<br>1<br>__ of behaviorally<br>identical pairs|
|||||||||||||
|||||||||||||
|||||||||||||
|||||||||||||
|||||||||||||



0.0 0.5 1.0 1.5 2.0
_d_ beh/ ⟨ _d_ beh ⟩



0.0 0.5 1.0 1.5 2.0
_d_ beh/ ⟨ _d_ beh ⟩



Proposals
Current programs


**(c)** **Fuzziness at** _d_ beh **= 0**


10 [2] 10 [3] 10 [4]

Number of probe states



![](../images/source-p117-1.png)

![](../images/source-p117-2.png)

**Figure 64** Behavioral distance with more and more varied probe states (bin packing, Muse Spark 1.3, medium effort).
(a, b) Reward correlation against behavioral distance, in units of the random-pair distance, for IID Direct (a) and

Metropolis proposals at _T_ = 0 (b), with the 96 probes of the earlier definition (colored, dotted), all 500 states of the
same packing (dashed), the Best-Fit packings of 8 streams (4,000 states, dash-dotted) and all 32 packings of 8 streams
by Best Fit, First Fit, Worst Fit and random placement (16,000 states, solid); points at zero distance are behaviorally
identical pairs. (c) Reward correlation of behaviorally identical pairs against the number of probe states (24, 48, 96,
192 and 500 states of the paper’s packing, then 4,000 and 16,000). (d) Fraction of programs within 0 _._ 23 _⟨d_ beh _⟩_ IID of
Best Fit (solid) and identical to it (dotted); open diamonds: states from First-Fit, Worst-Fit and random packings
only. Dotted vertical lines: the 96 probes of the earlier definition; the definition (Equation (23)) uses all 16 _,_ 000 states.


correlated at the smallest semantic distances ( _ρ ≈_ 0 _._ 7–0 _._ 95, except IID Diversity), and about two correlation
lengths separate unrelated programs ( _nℓ_ = 1 _._ 6–2 _._ 1). The correlation is dominated by algorithmic families, FP32
kernels and tensor-core emulation, with very different rewards, and the best Metropolis programs at _T_ = 0 _._ 2
form essentially one basin ( _n_ eff = 1 _._ 1 in the top reward quintile) that independent walkers rediscover; greedy
walkers converge to semantically similar programs within about 200 steps. Matrix-multiplication descriptions
are the least consistent, however: _d_ fuzz (0 _._ 37–0 _._ 59) is comparable to _ℓ_ (Figure 62b). Function minimization is
the opposite case. Rewards are nearly uncorrelated even between the closest programs ( _ρ ≈_ 0 _._ 1–0 _._ 25), which
sit at _d_ fuzz, so the fuzziness of the semantic distance does not explain this low correlation, and programs of
equal reward are scattered. Yet greedy Metropolis reaches a median reward of _−_ 1 _._ 3 against _−_ 5 _._ 2 for IID
Direct, and distinct programs eight steps apart on one walker, already two thirds of the random-pair distance
apart, correlate 0 _._ 80 at _T_ = 0 _._ 4 against 0 _._ 05 for unrelated programs at that distance. At _T_ = 0 the apparent
correlation over all pairs comes entirely from pairs within one walker. The reward depends on implementation
and parameter choices that a walker changes slowly and that the descriptions barely register, so the landscape
looks structureless in the semantic metric but smooth in the geometry defined by the model’s own moves.


**Circle packing and pruning.** In both tasks the current programs of Metropolis walkers see a fairly smooth
landscape (Figure 66): their closest pairs correlate 0 _._ 6–0 _._ 75 in circle packing and 0 _._ 7–0 _._ 96 in pruning, and
_nℓ_ = 1 _._ 3–2 _._ 0, as in matrix multiplication. IID proposals are much fuzzier. In circle packing the closest
IID pairs correlate only 0 _._ 27–0 _._ 47, and at high effort the correlation never reaches 1 _/e_ ; in pruning, IID
proposals with the Diversity prompt, which bans the dominant Wanda criterion, are nearly uncorrelated at
every distance. As in function minimization, distinct programs eight steps apart on one walker correlate
more strongly (0 _._ 70–0 _._ 98) than unrelated programs at the same semantic distance (0 _._ 23–0 _._ 88). The semantic
distance is noisiest for pruning, with _d_ fuzz = 0 _._ 27–0 _._ 50 against 0 _._ 16–0 _._ 33 for circle packing.


Pruning also allows an exact behavioral check, because its reward is a deterministic function of the pruning
mask, whose fingerprint is recorded with every proposal: among the 2 _._ 3 _×_ 10 [5] distinct masks of the Muse
Spark 1.3 runs, equal masks always have equal reward. IID Direct proposals collapse onto few masks. The
roughly 4,000 programs of each effort produce only 385–404 distinct masks, and 93–94% of the programs share
their mask with another program, yet two programs with the same mask lie at a mean semantic distance of
0 _._ 84–0 _._ 90, almost as far apart as unrelated programs. This is the pruning analogue of the Best-Fit plateau of
bin packing. Metropolis walkers rarely repeat a mask, and their identical-mask pairs lie at _d_ sem = 0 _._ 23–0 _._ 43,
close to _d_ fuzz. The Hamming distance between masks (Equation (24)), computed from masks rebuilt from the


117

**(c)** **Function min.**
1.0


0.5


0.0


0.0 0.5 1.0 1.5
Semantic distance _d_ sem



**(a)** **Bin packing**

1.0


0.5


0.0



IID, Direct prompt IID, Diversity prompt
Metropolis, _T_ = 0.2 _T_ = 0.4 _T_ = 0.8


**(b)** **Matmul**
1.0


0.5


0.0


|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||
||_d_fuzz|||
|||||



0.0 0.5 1.0 1.5
Semantic distance _d_ sem



|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||


Semantic distance _d_ sem



![](../images/source-p118-1.png)

**Figure 65** Reward correlation versus semantic distance for (a) bin packing, (b) matrix multiplication (Muse Spark 1.3)
and (c) function minimization (GPT-6 Luna), all at medium effort; Metropolis curves use the current programs except
in (a), which uses proposals. Shaded: _d_ fuzz at _n_ des = 5. Dotted lines: 1 _/e_ .


IID, Direct prompt IID, Diversity prompt
Metropolis, _T_ = 0 _T_ = 0.01 _T_ = 0.1 Metropolis, _T_ = 0 _T_ = 0.25 _T_ = 1



**Circle packing** **DINOv3 pruning**

**(b)** **High reasoning effort** **(c)** **Low reasoning effort** **(d)** **High reasoning effort**



**(a)** **Low reasoning effort**



**(b)** **High reasoning effort**



**(c)** **Low reasoning effort**



1.0


0.5


0.0



1.0


0.5


0.0



1.0


0.5


0.0



1.0


0.5


0.0



|Col1|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||_d_fuzz||||
||||||


0.0 0.5 1.0 1.5
Semantic distance _d_ sem



|Col1|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||_d_fuzz||||
||||||


0.0 0.5 1.0 1.5
Semantic distance _d_ sem



|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||
|_d_fuzz||||
|.0<br>0.5<br>1.0<br>1.5|.0<br>0.5<br>1.0<br>1.5|.0<br>0.5<br>1.0<br>1.5|.0<br>0.5<br>1.0<br>1.5|


Semantic distance _d_ sem



|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|||||
|_d_fuzz||||
|||||


0.0 0.5 1.0 1.5
Semantic distance _d_ sem



**Figure 66** Reward correlation versus semantic distance for circle packing (a, b) and DINOv3 pruning (c, d) with Muse
Spark 1.3 at low (a, c) and high (b, d) reasoning effort. IID Direct (black, solid) and Diversity (gray, dashed) curves
use the proposals and Metropolis curves (colored by temperature) the current programs, recorded every eight valid
steps. Shaded: _d_ fuzz at _n_ des = 5, averaged over the experiments of the panel. Dotted horizontal lines: 1 _/e_ .


recorded programs, therefore has no fuzziness at all; its correlation functions are shown in Figure 10d, and in
it IID Diversity proposals, nearly uncorrelated semantically, form a smooth landscape with _nℓ_ = 2 _._ 1.

### **E Pitfalls and challenges: case study with circle-packing**


This appendix describes approaches and experiments that did not work as expected, and details the diagnostic
tests we ran to understand why. We use circle-packing with Muse Spark 1.3 as a case study.


**E.1** **Circle-packing with Muse Spark 1.3**


In general, we expect that the optimal-temperature Metropolis harness performs no worse than the memoryless
harness. This expectation is satisfied for most of the real tasks, models, and effort levels we experimented
with. However, we found that Muse Spark 1.3 does not successfully hill-climb in the circle-packing task, even
when the harness temperature is high enough to drive the acceptance rate near 100%. In particular, Muse’s
compute efficiency _C_ IID _/C_ Met drops below one at all tested harness temperatures (Figure 32).


This is surprising because Muse’s fresh samples are strong: its IID distribution has a long upper tail (Figure 29).
The question is why its proposals become worse once they are conditioned on an accepted parent. Averaged
across fixed reward levels, a Muse Metropolis proposal sets a new record only about 0 _._ 31 (low effort) and 0 _._ 18


118

(high effort) times as often as a fresh sample; for GPT-6 Luna, the corresponding ratios are about 1 _._ 9 and

1 _._ 8. This behavior indicates that, for this task, Muse is trapped in a glassy regime regardless of the harness
temperature.


To investigate the cause, we tested the following hypotheses:


  - _Too_ _many_ _invalid_ _proposals_ _(ruled_ _out)._ Muse submits invalid proposals (e.g., code that fails to compile,
programs exceeding the file size limit or evaluator runtime budget, or code that raises runtime errors) at
a rate comparable to other models and tasks. Even after removing these few invalid proposals, the gap
remains.


  - _Suboptimal_ _Metropolis_ _temperature_ _(ruled_ _out)._ Acceptance rates range from about 5% at _T_ = 0 to about
93% at _T_ = 0 _._ 1, yet Muse loses at _T_ _∈{_ 0 _,_ 0 _._ 01 _,_ 0 _._ 1 _}_ by similar margins (Figure 31), so the harness
temperature is not the problem.


  - _Edits_ _are_ _too_ _small_ _(strong_ _evidence_ _against)._ A Muse walker’s proposal is indeed more similar to its
incumbent parent than Luna’s (strongly at _T_ = 0, slightly at _T_ _>_ 0). However, in both models, the
more similar children are equally or more likely to improve on their parent.


  - _The_ _wording_ _of_ _the_ _Metropolis_ _prompt_ _(strong_ _evidence_ _against)._ We compared five Metropolis prompts:
the reference prompt, two that invite the model to depart from the incumbent parent rather than
refine it, one that asks for a small improvement only, and one that shows only a natural language
description of the incumbent program rather than the full code. All five underperformed Direct IID at
fixed reward level (1 _._ 071), with gaps from _−_ 0 _._ 013 (description only) to _−_ 0 _._ 036 (small improvement)
against _−_ 0 _._ 031 for the reference prompt. Wording therefore changes the size of the gap but does not
remove it. However, the prompts that did better also forgot the parent’s code faster (measured via
semantic distance, Equation (39)), indicating that over-anchoring may be the culprit.


We did not find conclusive evidence for a single cause. However, we did observe the following correlational

phenomena:


  - _Very_ _long_ _programs._ Muse adds about 1 KiB to its program on almost every accepted step until it
approaches the 32 KiB limit. The average size of an incumbent program is 21 KiB (low effort) and 28 KiB
(high effort); meanwhile, Luna stays around 6 and 14 KiB respectively. For each model individually,

larger parents improve less often at the same reward and step. But at matched size and reward Muse
improves about as often as Luna. Furthermore, final reward correlates only weakly with final size.
Finally, Muse’s _T_ = 0 walkers stay substantially smaller than its _T_ _>_ 0 walkers yet show the same gap.
Program size thus correlates with the suboptimal behavior without clearly causing it.


  - _Copying_ _the_ _parent._ Once a parent is shown, Muse’s reasoning falls to 0 _._ 15 _×_ (low effort) and 0 _._ 21 _×_
(high effort) its IID length; Luna’s reasoning drop is 0 _._ 44 _×_ and 0 _._ 25 _×_ respectively. Muse almost never

rewrites its incumbent from scratch, even when the prompt encourages it.


  - _Runtime_ _warnings._ The verifier environment returns a warning when the submitted program exceeds a
soft CPU target; if the submission becomes the incumbent, the warning is shown to the model alongside
the incumbent’s code. Since strong proposals use more compute, 97–100% of walkers end on a warned
parent. However, Muse actively responds to the warning more reliably: 82–87% of its warned children
state a runtime cut in their self-description, against 41–65% for Luna. In both models, children of
warned parents reason less and improve less.


In summary, in this task Muse appears to quickly accrete code, filling the size and runtime budgets within the
first _∼_ 64 steps. After this, the edits are mostly lateral, and Muse does not reason as much as it does for the
memoryless IID harness. These effects may sacrifice the diversity that makes its fresh samples strong.

### **F Multiagent Communications: initial examples**


In this Appendix we give initial examples of how communication between agents changes the time-compute
tradeoff.


119

**F.1** **NK model communications**


We start, as before, with the NK model at _N_ = 512 and _K_ = 4 _,_ 16 _,_ 64 _,_ 128 _,_ 448. Every strategy uses _n_ agents,

and each agent performs one reward evaluation per sequential step, so wall-clock time _t_ counts sequential
steps and total compute is _C_ = _nt_ (an idle agent is still charged). We compare five strategies.


**Independent agents.** The _n_ agents run separate single-flip Metropolis chains from the same shared random
state and never communicate. The result is the best record among the _n_ chains. This is the baseline used
throughout the paper.


**Speculative Metropolis.** The _n_ agents share one state _x_, and each evaluates a different random single-bit flip
of _x_ together with its own Metropolis accept/reject test, all in parallel. The first accepted proposal in a fixed
agent order is applied and the later ones are discarded. Because a rejected proposal leaves _x_ unchanged, this
reproduces the sequential Metropolis chain exactly while advancing it by up to _n_ steps per round.


_n_ **-neighbor softmax.** The _n_ agents evaluate _n_ distinct single-bit flips of a shared state _x_, with reward changes
∆ _R_ 1 _, . . .,_ ∆ _Rn_ . The next state is drawn from _x_ and its _n_ flipped neighbors with probabilities proportional to
1 _, e_ [∆] _[R]_ [1] _[/T]_ _, . . ., e_ [∆] _[R][n][/T]_ . For _n_ = 1 this is heat-bath (Glauber) dynamics; for larger _n_ the single trajectory is
biased toward the best of the sampled neighbors.


**Optimistic parallel flips.** The _n_ agents Metropolis-test _n_ distinct single-bit flips of a shared state at once.
A single accepted flip is applied directly; when several are accepted, the state with all of them flipped is
evaluated once more and accepted or rejected by a Metropolis test on its total reward change, because flips of
interacting bits do not add. The strategy needs no knowledge of which bits interact, at the expense of one
extra evaluation and one extra sequential step whenever a joint move is tested.


**Coloring (parallel non-interacting flips).** The bits are partitioned into color classes of the interaction graph, so
that no reward contribution depends on two bits of the same class. In each round the _n_ agents Metropolis-test
distinct bits of one class, and all accepted flips are applied together; their reward changes add exactly, so no
re-check is needed. Unlike the other strategies it requires the interaction graph, and the class size caps the
number of useful agents, which removes the speedup at _K_ = 64.


All strategies, including the independent baseline, start from one shared random state. Temperatures are
selected on 16 landscapes and reported on 16 held-out landscapes. Figure 67 compares the five strategies at a
fixed target reward. Figure 68 makes the same comparison for LLM agents on DINOv3 pruning, between
independent Metropolis agents and collaborating agents that share one parent per round.


120

ideal: _t_ 1/ _n_, _C_ 1



**(a)** _K_ = 4


2 [16]


2 [14]


2 [12]


2 [16] 2 [18] 2 [20] 2 [22]

Cost _Cn_


**(f)**


2 [16]


2 [12]


2 [8]


1 4 16 64 512
Agent count _n_


**(k)**


2 [22]


2 [20]


2 [18]


2 [16]

1 4 16 64 512
Agent count _n_



**(b)** _K_ = 16

2 [16]


2 [14]


2 [12]


2 [10]

2 [16] 2 [18] 2 [20] 2 [22]

Cost _Cn_


**(g)**
2 [16]


2 [12]


2 [8]


1 4 16 64 512
Agent count _n_


**(l)**

2 [22]


2 [20]


2 [18]


2 [16]


1 4 16 64 512
Agent count _n_



**(c)** _K_ = 64
2 [16]

2 [14]

2 [12]

2 [10]


2 [16] 2 [20] 2 [24]

Cost _Cn_


**(h)**
2 [16]


2 [12]


2 [8]


1 4 16 64 512
Agent count _n_


**(m)**


2 [24]


2 [20]


2 [16]


1 4 16 64 512
Agent count _n_



**(d)** _K_ = 128


2 [16]


2 [12]


2 [8]

2 [18] 2 [22] 2 [26]

Cost _Cn_


**(i)**


2 [16]


2 [12]


2 [8]


1 4 16 64 512
Agent count _n_


2 [22]


2 [18]


1 4 16 64 512
Agent count _n_



**(e)** _K_ = 448

2 [18]


2 [14]


2 [10]


2 [18] 2 [22] 2 [26]

Cost _Cn_


**(j)**

2 [18]


2 [14]


2 [10]


1 4 16 64 512
Agent count _n_


**(o)**

2 [26]


2 [22]


2 [18]


1 4 16 64 512
Agent count _n_



![](../images/source-p121-1.png)

![](../images/source-p121-2.png)

![](../images/source-p121-3.png)

![](../images/source-p121-4.png)

![](../images/source-p121-5.png)

![](../images/source-p121-6.png)

![](../images/source-p121-7.png)

![](../images/source-p121-8.png)

![](../images/source-p121-9.png)

![](../images/source-p121-10.png)

![](../images/source-p121-11.png)

![](../images/source-p121-12.png)

![](../images/source-p121-13.png)

![](../images/source-p121-14.png)

![](../images/source-p121-15.png)

**Figure 67** Communication in the _N_ = 512 NK model; columns show _K_ = 4 _,_ 16 _,_ 64 _,_ 128 and 448. Colors denote the
five strategies described in the text; the independent baseline is the best of _n_ chains from the same start. For each
_K_ the target reward is _R_ = _r_ 0 + 0 _._ 95 ( _R_ max _−_ _r_ 0), where _r_ 0 and _R_ max are the single-walker record reward at _t_ = 1
and _t_ = 2 [20] . (a–e) Latency _tn_, the expected wall-clock time at which an _n_ -agent team first reaches the target, versus
computational cost _Cn_ = _n tn_ . (f–j) Latency and (k–o) computational cost versus _n_ ; gray lines mark perfect speedup
_t_ 1 _/n_ and constant computational cost _C_ 1.


121

**(a)** **Muse Spark 1.3, low**


2 [7]


32


8

64 2 [7]

Cost _Cn_


**(e)**


2 [7]


32


8


1 2 4 6
Agent count _n_


**(i)**


2 [7]


64


1 2 4 6
Agent count _n_



**(b)** **Muse Spark 1.3, high**
2 [7]


32


8


16 32 64 2 [7]

Cost _Cn_


**(f)**
2 [7]


32


8


1 2 4 6
Agent count _n_


**(j)**
2 [7]


64


32


16


1 2 4 6
Agent count _n_



**(c)** **GPT-6 Luna, low**

2 [9]


2 [7]


32


8


32 2 [7] 2 [9]

Cost _Cn_


**(g)**

2 [9]


2 [7]


32


8


1 2 4 6
Agent count _n_


**(k)**

2 [9]


2 [7]


32


1 2 4 6
Agent count _n_



**GPT-6 Luna, high**


2 [7]


32


64 2 [7] 2 [8]

Cost _Cn_


2 [7]


32


1 2 4 6
Agent count _n_


**(l)**


2 [8]


2 [7]


64


1 2 4 6
Agent count _n_



![](../images/source-p122-1.png)

![](../images/source-p122-2.png)

![](../images/source-p122-3.png)

![](../images/source-p122-4.png)

![](../images/source-p122-5.png)

![](../images/source-p122-6.png)

![](../images/source-p122-7.png)

![](../images/source-p122-8.png)

![](../images/source-p122-9.png)

![](../images/source-p122-10.png)

![](../images/source-p122-11.png)

![](../images/source-p122-12.png)

**Figure 68** Communication in DINOv3 pruning (Section C) at _T_ = 1 _/_ 16: independent agents, the best of _n_ Metropolis
chains (black), and collaborating agents that generate _n_ children from a common parent per round (red). Columns
show Muse Spark 1.3 and GPT-6 Luna at low and high reasoning effort. For each column the target reward is
_R_ = _r_ 0 + 0 _._ 95 ( _R_ max _−_ _r_ 0), where _r_ 0 and _R_ max are the mean best-record reward of a single chain at _t_ = 1 and _t_ = 1024.
(a–d) Latency _tn_ versus computational cost _Cn_ = _n tn_ . (e–h) Latency and (i–l) computational cost versus _n_ ; gray lines

mark perfect speedup _t_ 1 _/n_ and constant computational cost _C_ 1.


122

### **G First-passage laws and Weibull scaling**

This appendix gives the derivations behind Section 4.3: the exact cohort formulas with capped runs, the
Weibull-plus-floor model and its power laws, and what can set the shape _k_ .


We keep the notation of Section 2.2 and Section 4.3: _n_ agents, target _R_, single-agent first-hit distribution

_F_ ( _t_ ; _R_ ) with survival _S_ := 1 _−_ _F_, expected cohort latency _tn_ and computational cost _Cn_, floor _c_ 0, mean excess
_r_, shape _k_ = _k_ ( _R_ ), and per-agent rate _c_ . In addition, we use _τ_ 1 to denote the random first-hit time of one
agent in steps (the main text’s _X_ 1 is the corresponding compute) and _B_ for a cap on the length of a run.


On a frozen task instance _ω_ (for the NK model, one landscape whose tables and neighbor sets stay fixed
during every run) and a fixed agent policy, independently initialized agents are independent copies of one
first-hit process, so Equation (33) holds exactly. For the Metropolis sampler of Section 2.2, _F_ ( _t_ ; _R_ ) is the
probability that the chain has been absorbed in _{x_ : _Rω_ ( _x_ ) _≥_ _R}_ by step _t_ . Averaging over landscapes is a
different experiment: when all agents share a sampled landscape the cohort survival is E _ω_ [ _Sω_ ( _t_ ; _R_ ) _[n]_ ], which
by convexity is at least [E _ωSω_ ( _t_ ; _R_ )] _[n]_ . Pooling the single-agent laws of several landscapes before taking the
minimum therefore predicts cohort latencies that are too short.


Let _S_ ( _j_ ) = Pr( _τ_ 1 _> j_ ). One attempt runs _n_ independently initialized agents on the same instance until the
first hit or until _B_ . If attempts are repeated independently until one succeeds,



_pn,B_ = 1 _−_ _S_ ( _B_ ) _[n]_ _,_ _tn,B_ =



∑︁ _B_

_j_ =1 _[S]_ [(] _[j][ −]_ [1)] _[n]_

_pn,B_



_,_ (52)



and _Cn,B_ = _nctn,B_ at a constant per-agent rate. The numerator is the expected length of one attempt, failed
or not, and dividing by the success probability charges every attempt before the success. If _pn,B_ = 0, the
expected computational cost and time per success are infinite.


**G.1** **The Weibull model and its explicit power laws**


Again we write the compute a single agent needs to reach _R_ explicitly as _X_ 1 = _c_ 0(1 + _rWk_ ), where _Wk_ is a
Weibull random variable scaled to E _Wk_ = 1. The mean excess _r_ = ( _C_ 1 _−_ _c_ 0) _/c_ 0. In normalized form, (36)

holds exactly and:



CE _n_ = _[C]_ [1]

_Cn_



1 + _r_
= TF _n_ = _[t][n]_
_n_ (1 + _rn_ _[−]_ [1] _[/k]_ ) _[,]_ _t_ 1



= [1 +] _[ rn][−]_ [1] _[/k]_ _._ (53)

1 + _r_



The floor takes over when _rn_ _[−]_ [1] _[/k]_ is of order one, at _n_ floor _∼_ _r_ _[k]_ . The local slopes show the departure from a
power law. As in Equation (36), _α_ and _β_ are the computational-cost and latency exponents with respect to
cohort size _n_, distinct from the reward-tail exponents in Equation (16). With _u_ = _rn_ _[−]_ [1] _[/k]_,



_β_ local = _−_ _[d]_ [ ln] _[ t][n]_




[ ln] _[ t][n]_ _u_

_α_ local = _[d]_ [ ln] _[ C][n]_
_d_ ln _n_ [=] _k_ (1 + _u_ ) _[,]_ _d_ ln _n_



(54)
_d_ ln _n_ [= 1] _[ −]_ _[β]_ [local] _[.]_



In this model latency keeps decreasing toward its floor, so a floor alone does not create a finite time-optimal
cohort size. For _k_ _<_ 1 the continuous compute-optimal cohort size is



_n_ _[⋆]_



{︁



1 _,_ [ _r_ (1 _/k −_ 1)] _[k]_ [}︁] _,_ (55)



_C_ [= max]



and for _k_ _≥_ 1 it is _n_ = 1. It is the best cohort size within the range, noted in Section 4.3, where CE _n_ can
exceed one.


**G.2** **What can determine the shape**


For independent draws from a fixed proposal distribution on a fixed instance, let _p_ ( _R_ ) be the success probability
per draw. The first-hit law is geometric and


1 _n_
_tn_ = _Cn_ = CE _n_ = [1] _[ −]_ [(1] _[ −]_ _[p]_ [)] _[n]_ _≤_ 1 _,_ (56)
1 _−_ (1 _−_ _p_ ) _[n]_ _[,]_ 1 _−_ (1 _−_ _p_ ) _[n]_ _[,]_ _np_


123

**(a)**


1


10 [−1]


10 [−2]


**(e)**

10 [1]


1


**(i)**


2


1


1/2


1/4



|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|_k_:<br>_K_|1.49<br>3<br> = 4|.01<br>3.|22<br>2.94|


2 16 128 1,024
Agents _n_

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|_k_:<br>0.3<br>Muse|8<br>0.4<br> Spark|4 0.63<br> 1.3,_T_ =|0.46<br> 1/16|



1 2 4 8 16
Agents _n_

|Col1|Col2|Col3|
|---|---|---|
||||
||||
||||
|_k_:<br>0.67<br>Luna lo|0.78<br>0.<br> w,_T_ = 10−|75<br>0.52<br>3|



1 2 4 8
Agents _n_



|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|_k_:<br>_K_|2.43<br>3<br> = 16|.21<br>2.|99<br>2.52|


2 16 128 1,024
Agents _n_

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|_k_:<br>0.3<br>Muse|7<br>0.3<br> Spark|7<br>0.32<br> 1.3,_T_ =|0.44<br> 1/4|



1 2 4 8 16
Agents _n_

|Col1|Col2|Col3|
|---|---|---|
||||
||||
||||
|_k_:<br>0.87<br>Luna lo|0.82<br>0.<br> w,_T_ = 10−2|74<br>0.51<br>|



1 2 4 8
Agents _n_



|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|_k_:<br>_K_|2.53<br>2<br> = 64|.83<br>2.|43<br>0.96|


2 16 128 1,024
Agents _n_

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|_k_:<br>0.6<br>Luna,|3<br>0.7<br>_T_ = 1/1|0<br>0.5<br> 6|0 0.44|



1 2 4 8 16
Agents _n_

|Col1|Col2|Col3|
|---|---|---|
||||
||||
||||
|_k_:<br>0.52<br>Luna hi|0.51<br>0.<br> gh,_T_ = 10−|54 0.55<br>3|



1 2 4 8
Agents _n_



![](../images/source-p124-1.png)

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|_k_:<br>_K_|2.03<br>2<br> = 128|.11<br>2.|01<br>0.66|


2 16 128 1,024
Agents _n_

|Col1|Col2|Col3|Col4|
|---|---|---|---|
|||||
|_k_:<br>0.6<br>Luna,|5<br>0.6<br>_T_ = 1/4|8<br>0.87<br>|0.51|



1 2 4 8 16
Agents _n_

|Col1|Col2|Col3|
|---|---|---|
||||
||||
||||
|_k_:<br>0.51<br>Luna hig|0.44 0.<br> h,_T_ = 10−|36<br>0.36<br>2|



1 2 4 8
Agents _n_



**(b)**

1


10 [−1]


10 [−2]


**(f)**
10 [1]


1


**(j)**

2


1


1/2


1/4



**(c)**

1


10 [−1]


10 [−2]


**(g)**
10 [1]


1


**(k)**

2


1


1/2


1/4



**(d)**

1


10 [−1]


10 [−2]


**(h)**
10 [1]


1


**(l)**

2


1


1/2


1/4



_R_ 1 (lowest) _R_ 2 _R_ 3 _R_ 4 (highest) Measured Weibull-plus-floor law


**Figure 69** Cohort compute efficiency CE _n_ = _C_ 1 _/Cn_ from (36) on the NK model and on autoresearch tasks (pruning and
circle packing), for the settings and targets of Figure 17, with one step per agent per unit time. Markers are measured
from the recorded single-agent runs (mean of the earliest hit among _n_ runs) and dashed is the Weibull-plus-floor law
fitted by max likelihood to all single-agent first-hit times, with the fitted shape _k_ of each target listed in the panel.
These _k_, as fitted, do not necessarily numerically agree with Figure 17 due to different fitting horizons and finite- _n_
effects.


with compute counted in queries, including the winning round. For small _p_, the waiting times are exponential
and _k_ = 1, so independent draws never give a compute gain from a cohort. This is the first-passage counterpart
of the _K_ = _N_ _−_ 1 limit of Section 2.2.1.


At the other extreme, take the additive NK model ( _K_ = 0) with greedy one-bit proposals, distinct local
rewards and an initial state with _h_ wrong bits. To reach the global optimum every wrong bit must be proposed
at least once, and corrected bits stay corrected. In proposals,



_,_ E _τ_ 1 [prop] = _N_



)︃(︃

1 _−_ _[j]_
_N_



)︃ _t_



_h_
∑︂


_j_ =1



1
(57)
_j_ _[.]_



_F_ [prop] ( _t_ ) =



_h_
∑︂( _−_ 1) _[j]_


_j_ =0



(︃ _h_


_j_



For _h ≥_ 1 the earliest hit takes _h_ proposals, with probability _h_ ! _/N_ _[h]_ . With Poisson clocks, _F_ ( _t_ ) = (1 _−e_ _[−][t/N]_ ) _[h]_ _∼_
( _t/N_ ) _[h]_ near zero, a continuous example with lower-tail exponent _h_ . When progress needs many sequential

corrections the lower tail is steep, _k_ is large and the latency exponent _β_ = 1 _/k_ is small. This is one mechanism
for the slow latency gains at small _K_ in Figure 11.


124

