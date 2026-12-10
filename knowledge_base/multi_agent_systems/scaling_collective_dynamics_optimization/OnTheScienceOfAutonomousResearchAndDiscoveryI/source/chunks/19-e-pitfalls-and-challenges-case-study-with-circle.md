# **E Pitfalls and challenges: case study with circle-packing**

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
