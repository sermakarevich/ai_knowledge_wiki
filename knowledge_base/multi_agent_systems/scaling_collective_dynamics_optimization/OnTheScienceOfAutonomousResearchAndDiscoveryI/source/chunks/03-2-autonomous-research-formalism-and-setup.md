# **2 Autonomous research — formalism and setup**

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
