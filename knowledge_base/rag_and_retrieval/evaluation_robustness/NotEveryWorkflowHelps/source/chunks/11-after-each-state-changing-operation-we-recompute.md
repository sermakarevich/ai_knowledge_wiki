# After each state-changing operation, we recompute

After each state-changing operation, we recompute the same frozen State. Additional retrieval under
the bare protocol raises coverage in low-coverage states but lowers SNR and increases contradiction
in noise-dominated states (Table 19). Let _F_ count re-entries before the first exit from a region. The

Table 19: **Mean state change after one additional retrieval.** ∆SNR is measured in percentile-rank
units; after each operation, State reuses the same frozen _F_ [�] disc.

Starting state ∆SNR ∆Cov ∆Con

Low coverage ( _R_ 2– _R_ 5) +0 _._ 041 +0 _._ 213 +0 _._ 011
Noise dominated ( _R_ 6) _−_ 0 _._ 079 +0 _._ 008 +0 _._ 062

**a**

1.0

0.5

0.0

|re-enters|Col2|Col3|
|---|---|---|
||||

0.0 0.5 1.0

signal-to-noise _S_

**Credit is confounded**

0.4 0.6 0.8

trajectory success rate

**Success tracks state**

0.4 0.5 0.6

region base success rate

**State transitions**

**d**

0.8

0.7

0.6

0.5

0.4

0.3

Δ _K_

0.06

0.04

0.02

0.00

−0.02

**b**

0.8

0.7

0.6

0.5

0.4

0.3

**Certain and wrong**

![](../images/source-p32-1.png)

**c**

0.3

0.2

0.1

0.0

−0.1

−0.2

−0.3

1 2 3 4 5

interaction round

![](../images/source-p32-2.png)

![](../images/source-p32-3.png)

Figure 5: **A closed loop and confounded workflow credit.** **(a)** Mean state changes after an additional
retrieval operation. **(b)** Terminal confidence and accuracy across five interaction rounds; error bars
show 95% intervals. **(c)** Trajectory success versus paired gain across the 40 candidate–region cells
( _ρ_ = 0 _._ 02). **(d)** The same cells show the stronger association between trajectory success and regional
base success ( _ρ_ = 0 _._ 67).

two-state abstraction in Proposition 1 gives Pr( _F_ _≥_ _j_ ) = _p_ _[j]_ ; with cap _L_,

E[min( _F, L_ )] =

_L_

_j_ =1

_p_ _[j]_ = _[p]_ [(1] _[ −]_ _[p][L]_ [)] _._ (12)

1 _−_ _p_

For noise-dominated states, the first-opportunity rate _p_ 1 = 0 _._ 684 predicts 1 _._ 47 wasted visits under
the homogeneous model with three retrievals remaining after the probe. The measured conditional
rates rise to _p_ 2 = 0 _._ 900 and _p_ 3 = 0 _._ 950, giving _p_ 1 + _p_ 1 _p_ 2 + _p_ 1 _p_ 2 _p_ 3 = 1 _._ 88, or 1 _._ 9 observed visits
after rounding. Low-coverage states ( _p_ = 0 _._ 312) give 0 _._ 44 under the homogeneous model.

In noise-dominated states, terminal confidence rises from 0 _._ 57 to 0 _._ 72 while accuracy falls from 0 _._ 49
to 0 _._ 31 (Figure 5b). A terminal-reward-trained policy reduces retrieval frequency from 0 _._ 76 to 0 _._ 61

32

Under review as a conference paper at ICLR 2027

across the measured confidence range, whereas the matched-state optimum falls from 0 _._ 96 to 0 _._ 03.
The tested policy therefore responds weakly to the evidence property governing retrieval value.

C.2.4 WORKFLOW CREDIT AND COUNTERFACTUAL CONTROLS

Trajectory success is the fraction of correct completions in a candidate–region cell; paired gain
contrasts that workflow with a matched no-guidance, full-registry continuation. Across 40 discoveredlibrary cells, their Spearman correlation is weak at 0 _._ 02 (95% CI [ _−_ 0 _._ 34 _,_ 0 _._ 59]). Success correlates
more strongly with regional base success at 0 _._ 67 (95% CI [0 _._ 25 _,_ 0 _._ 84]); gain’s correlation with that
base rate is _−_ 0 _._ 45. Regional base success is the matched no-guidance exact-match completion rate
on the same growing leaf. Paired gain instead uses token-level F1 and logged normalized cost, so
binary success differences are not substituted for utility. The success–gain estimate is therefore
weak and imprecise rather than evidence of zero association. The eight growing-fold leaf totals
are (623 _,_ 329 _,_ 471 _,_ 351 _,_ 774 _,_ 598 _,_ 493 _,_ 361), which sum to 4,000. Uniform candidate assignment
yields 55–164 unique questions per candidate–leaf cell, with four workflow and four matched bare
continuations per question. Success is computed from the resulting integer completion counts; paired
gain uses the inverse-probability-weighted question-level differences in Eq. 11. The reported 95%
intervals use 20,000 region-cluster bootstrap resamples (seed 20270915), resampling the eight leaves
and retaining all five candidates within each sampled leaf. An author outside the discovery pipeline

**a** Hand-designed library

**b** What success tracks

success

∼ gain

success
∼ base rate

gain
∼ base rate

|ρ = +0.08|top quartile|
|---|---|
||top quartile<br>by success|
|4|of 12 highest-success<br>cells lose utility|

|Col1|discovered<br>hand-designed|
|---|---|
|||

−0.8 −0.6 −0.4 −0.2 0.0 0.2 0.4 0.6 0.8 1.0
Spearman _ρ_

0.2

0.1

0.0

−0.1

0.2 0.3 0.4 0.5 0.6 0.7 0.8
trajectory success rate

Figure 6: **Success** **does** **not** **rank** **workflow** **utility.** **(a)** Success versus paired gain for the independently hand-designed library; open markers denote the top quartile by trajectory success. **(b)**
Correlation summaries for both the discovered and hand-designed libraries. Bars report Spearman
correlations, and error bars show 95% intervals from 20,000 region-cluster bootstrap resamples.

constructs six workflows under the same registry. Across these 48 cells, success–gain correlation
remains weak: 0 _._ 08 (95% CI [ _−_ 0 _._ 15 _,_ 0 _._ 32]). Success correlates with regional base success at 0 _._ 75
(95% CI [0 _._ 39 _,_ 0 _._ 86]), while paired gain and base success have a near-zero point estimate ( _ρ ≈_ 0 _._ 00).
Changing library construction thus preserves the dissociation and supports admission by paired
improvement over absence, rather than trajectory success alone.

C.3 STRATEGY-LEVEL VERIFICATION

The figures and split estimates in this section use the same question-level growing, certification, and
test ledgers. Independent certification bounds in Table 11 determine deployment. Region definitions
are given in Table 6.

The fixed workflow is harmful in _R_ 1 ( _−_ 0 _._ 310 growing-fold utility gain) and has little estimated gain
in _R_ 4 ( _−_ 0 _._ 025), while its gains in the other six regions range from 0 _._ 135 to 0 _._ 272. On held-out
questions, state-gated admission of that same workflow improves F1 by 3.3 points and utility by 3.8
points over global deployment (Figure 7b). Figure 8 extends the comparison to all five candidate
workflows and shows the independently certified assignments. Weighted by the held-out region
shares, the growing-fold advantage of the selected workflows over the fixed multi-hop workflow in
the five regions where they differ is approximately 0.026 utility.

The selected growing estimate exceeds its independent certification estimate in six of eight leaves,
while _R_ 4 and _R_ 6 move in the opposite direction. The mean growing-minus-certification shift is 0.047,
with leafwise shifts from _−_ 0 _._ 017 to +0 _._ 080.

33

Under review as a conference paper at ICLR 2027

0.4

0.3

0.2

0.1

0.0

−0.1

−0.2

−0.3

−0.4

**a Fixed workflow: regional gain**

F1

Utility

**b Global vs state-gated**

![](../images/source-p34-1.png)

R1
_n_ =134

R2
_n_ =64

R3
_n_ =90

R4 R5 R6 R7 R8
_n_ =69 _n_ =159 _n_ =118 _n_ =118 _n_ =69

Frozen evidence-state region

R4
_n_ =69

R5
_n_ =159

R6
_n_ =118

R7
_n_ =118

![](../images/source-p34-2.png)

0.35 0.40 0.45 0.50
Held-out score

Figure 7: **Evidence-state admission improves deployment of a fixed workflow.** **(a)** The globally
selected multi-hop-completion workflow has inverse-probability-weighted paired utility advantage
over bare in each frozen region of the 4,000-question growing fold. Labels give assigned question
counts; error bars are percentile 95% question-bootstrap intervals. These are the multi-hop cells in
Figure 8. **(b)** On held-out NQ, HotpotQA, and 2Wiki questions, the same workflow under global
LCB deployment versus region-gated single-workflow deployment achieves F1 0 _._ 470 _→_ 0 _._ 503 and
utility 0 _._ 405 _→_ 0 _._ 443 (Table 2).

provisional tree action simultaneous LCB > 0

Query repair

Multi-hop completion

Evidence denoising

Contradiction resolution

Lightweight confirmation

![](../images/source-p34-3.png)

|-0.0297|+0.0825|+0.2414|+0.0281|+0.1807|+0.0745|+0.0537|+0.0866|
|---|---|---|---|---|---|---|---|
|-0.3096|+0.1692|+0.1952|-0.0255|**+0.2720**|+0.1352|+0.2050|+0.1830|
|-0.0561|+0.0440|+0.0660|-0.0031|+0.0703|**+0.1741**|+0.1513|+0.0420|
|-0.0395|**+0.2133**|+0.0487|-0.0126|+0.0586|+0.1432|**+0.2693**|+0.0554|
|**+0.0396**|+0.0685|+0.1005|+0.0103|+0.1855|+0.0533|+0.0843|**+0.2210**|

R1 R2 R3 R4 R5 R6 R7 R8
16.1% 7.6% 12.4% 8.2% 18.9% 15.8% 11.7% 9.3%

Policy-tree region (test share)

0.2

0.1

0.0

−0.1

−0.2

−0.3

Figure 8: **Growing-fold workflow advantage by region.** Cells show inverse-probability-weighted
paired utility advantage over bare under deployment decoding for five candidates and eight frozen
regions. The 40 cells use the same 4,000 growing questions as Figure 7, with one uniformly assigned
candidate per question and 55–164 assigned questions per cell. The outline marks the largest positive
growing estimate in each region; dots indicate which frozen provisional assignments subsequently
pass independent simultaneous-LCB certification (Table 11). Percentages below regions are held-out
test shares, not growing-fold cell supports.

Table 20: **Independent split supports and selected-action estimates.** Growing, certification, and
test sets are question-disjoint. Growing standard errors use assignment-weighted question-level
variation. Certifcation estimates and bounds appear in Table 11.

Region Growing _n_ Grow est. Grow S.E. Cert. _n_ Cert. est. Test _n_

_R_ 1 623 0.040 0.019 324 0.010 484
_R_ 2 329 0.213 0.035 151 0.139 228
_R_ 3 471 0.241 0.030 228 0.161 373
_R_ 4 351 0.028 0.021 169 0.045 245
_R_ 5 774 0.272 0.028 381 0.205 568
_R_ 6 598 0.174 0.026 307 0.176 473
_R_ 7 493 0.269 0.032 254 0.191 351
_R_ 8 361 0.221 0.037 186 0.153 278

34

Under review as a conference paper at ICLR 2027

C.4 SENSITIVITY OF THE VERIFIED MAP

We vary candidate-pool size _|W|_ and maximum tree depth _d_ max, rerunning Discover, Verify, tree
construction, and certification. Discovery trajectories, total verification budget, growing/certification
folds, support thresholds, and the one-sided 95% simultaneous confidence level remain fixed. Growing
and certification both use deployment decoding (temperature 0.2, top- _p_ = 0 _._ 95). This is configuration
sensitivity; Appendix B.3 measures variability of pipeline construction. The cost-weight analysis
below is reported separately.

The table reports aggregate scores, coverage, and changes in matched leaf labels. An unchanged leaf
label does not imply unchanged per-question routing when thresholds are refitted.

Table 21: **Sensitivity to candidate-pool size and tree depth.** Each empirical row re-runs the full
pipeline. “Deployed candidates” counts candidates occupying at least 1 certified region; “Leaf labels
changed” counts matched leaves whose deployed action differs from the default configuration, relative
to the eight default regions (Table 6); refitted thresholds may change per-question routing even when
labels agree. Depth variants use maximum-overlap matching between refitted and default regions.
Results are macro-averaged over NQ, HotpotQA, and 2WikiMultiHopQA with _λ_ = 0 _._ 1.

Leaf labels

Factor Setting Leaves Deployed Cov. _C_

changed F1 _U_ �F1

Pool size _|W|_

Tree depth _d_ max

3 8 3 64.9% 0.638 3 0.509 0.445
5 (default) 8 5 75.7% 0.589 0 0.528 0.469
8 8 6 78.1% 0.581 1 0.531 0.473

2 4 3 71.5% 0.610 2 0.507 0.446
3 (default) 8 5 75.7% 0.589 0 0.528 0.469
4 16 5 74.8% 0.595 3 0.524 0.465
