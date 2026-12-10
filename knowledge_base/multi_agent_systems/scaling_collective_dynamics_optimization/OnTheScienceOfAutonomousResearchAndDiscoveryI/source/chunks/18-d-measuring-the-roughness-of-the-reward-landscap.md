# **D Measuring the roughness of the reward landscape**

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
