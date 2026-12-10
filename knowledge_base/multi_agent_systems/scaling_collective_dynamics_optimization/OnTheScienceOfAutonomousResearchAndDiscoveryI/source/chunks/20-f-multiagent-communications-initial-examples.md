# **F Multiagent Communications: initial examples**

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
