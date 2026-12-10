# **Reward reparameterization.** So far we focused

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
