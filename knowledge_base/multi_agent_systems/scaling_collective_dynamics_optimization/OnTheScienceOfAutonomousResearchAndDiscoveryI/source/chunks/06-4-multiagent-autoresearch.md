# **4 Multiagent autoresearch**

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
