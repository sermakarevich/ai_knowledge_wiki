# Unlike the semantic distance, the behavioral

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
