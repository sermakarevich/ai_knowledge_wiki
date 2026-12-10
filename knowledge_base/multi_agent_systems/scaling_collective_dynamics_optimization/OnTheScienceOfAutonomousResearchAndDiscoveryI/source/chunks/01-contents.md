# **Contents**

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
