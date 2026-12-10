# **2. Efficiency Modeling**

### **2. Efficiency Modeling**

This section formalizes value, per-layer resource denominators, cross-layer propagation, and the noninferiority quality gate shared across Sections 3–6 (full notation summary in Appendix B, Table 17).


**2.1.** **Definition**

We evaluate a system _𝑠_ = ( _𝑚, ℎ_ )—a single model _𝑚_ or multi-model policy **m** inside harness _ℎ_ —on

a task suite X. Each task _𝑥_ ends with a normalized verifier score _𝑞_ ( _𝑥_ ; _𝑠_ ) ∈[0 _,_ 1], inducing binary
acceptance _𝑎_ ( _𝑥_ ; _𝑠_ ) ∈{0 _,_ 1} (pass/fail on binary suites, or strict full credit _𝑎_ ( _𝑥_ ; _𝑠_ ) = **1** [ _𝑞_ ( _𝑥_ ; _𝑠_ ) = 1]
on partial-credit suites; Appendix B.2), with task weight _𝑤_ ( _𝑥_ ) _>_ 0 (such as professional completion


6

MiniMax Code: Harness Engineering for Agent Efciency


time (Kwa et al., 2025); _𝑤_ ( _𝑥_ ) ≡ 1 in all experiments here, summing over scheduled runs).



**Definition** **2.1** (Efficiency) **.** Let _𝑐𝑘_ ( _𝑥_ ; _𝑠_ ) ≥ 0 be the amount of scarce resource _𝑘_ consumed on task
_𝑥_ (accepted or not), and _𝑐_ [sh] _𝑘_ [(] _[𝑠]_ [)] [≥] [0 be shared consumption not attributable to a single task (such as]



_𝑥_ (accepted or not), and _𝑐_ [sh] _𝑘_ [(] _[𝑠]_ [)] [≥] [0 be shared consumption not attributable to a single task (such as]


_𝐴_ _𝑘_
cross-task switching recap or global coordinator overhead). Delivered value and resource- efficiency
are



_𝑘_ [(] _[𝑠]_ [)]



_𝑊_ ( _𝑠_ ) =



∑︁



_._
(1)



_𝑥_ ∈X



_𝑊_ ( _𝑠_ )
_𝑤_ ( _𝑥_ ) _𝑎_ ( _𝑥_ ; _𝑠_ ) _,_ _𝜂𝑘_ ( _𝑠_ ) =
∑



_𝑥_ ∈X _[𝑐][𝑘]_ [(] _[𝑥]_ [;] _[ 𝑠]_ [)] [+] _[𝑐]_ [sh] _𝑘_



Three properties govern all later measurements. First, _𝜂𝑘_ is a _ratio of totals_, not a mean of per-task

_𝑊_
ratios: rejected runs add zero to and their full cost to the denominator, so failing cheaply never looks
efficient; at _𝑤_ ≡ 1, 1/ _𝜂_ tok is tokens per accepted task (on continuous-score suites without a binary
pass threshold, we pair mean quality _𝑄_ ( _𝑠_ ) = |X|1 ∑︁ _𝑥_ ∈X _[𝑞]_ [(] _[𝑥]_ [;] _[ 𝑠]_ [)] [with per-task spend] _[ 𝐶][𝑘]_ [(] _[𝑠]_ [)/|X|][, matching]



pass threshold, we pair mean quality _𝑄_ ( _𝑠_ ) = |X|1 ∑︁ _𝑥_ ∈X _[𝑞]_ [(] _[𝑥]_ [;] _[ 𝑠]_ [)] [with per-task spend] _[ 𝐶][𝑘]_ [(] _[𝑠]_ [)/|X|][, matching]

quality-weighted value _𝑊𝑄_ = |X| _𝑄_ via ( _𝐶𝑘_ /|X|)/ _𝑄_ = _𝐶𝑘_ / _𝑊𝑄_ ). Second, the token and attention layers
share the numerator _𝑊_ ( _𝑠_ ), while the leverage layer prices reusable capabilities by dimensionless
return Λ _𝑐_ in saved tokens or minutes per unit of capability cost, allowing gains across all three layers

_𝑚_ _ℎ_ _ℎ_
to compose over a task stream (Section 2.3). Third, holding fixed across harnesses 1 and 0 defines
the harness gain ratio and cross-model interaction:



∑︁




[|] _[ ℎ]_ [0][;] _[𝑚]_ [new][)]

_[𝜂][𝑘]_ [(] _[𝑚, ℎ]_ [1][)] _𝐼𝑘_ = _[𝐺][𝑘]_ [(] _[ℎ]_ [1]

_𝜂𝑘_ ( _𝑚, ℎ_ 0) _[,]_ _𝐺𝑘_ ( _ℎ_ 1 | _ℎ_ 0 ~~;~~ _𝑚_ old)



_𝐺𝑘_ ( _ℎ_ 1 | _ℎ_ 0; _𝑚_ ) = _[𝜂][𝑘]_ [(] _[𝑚, ℎ]_ [1][)]



_𝐺_ _[𝑘]_ _𝑘_ [(] ( _[ℎ]_ _ℎ_ [1] 1 | [|] _[ ℎ]_ _ℎ_ [0] 0 ~~;~~ _[𝑚]_ _𝑚_ [new] old) [)] _[,]_ (2)



where _𝐺𝑘_ _>_ 1 indicates a transferable harness gain and _𝐼𝑘_ measures whether that gain grows or shrinks
on a stronger or external model (Section 6.4).


**2.2.** **Three Layers: Denominators and Metrics**

**Token layer.** Across all _𝑁_ tot = [∑︁] _𝑥_ ∈X _[𝑁][𝑥]_ [model requests of the suite (including any shared coordinator]

calls), request _𝑗_ reads _𝐿_ _𝑗_ input tokens ( _𝜅_ _𝑗_ from prefix cache) and generates _𝑜_ _𝑗_ output tokens. Singlemodel weighted token cost normalizes uncached input to _𝛼_ u = 1:



_,_ _𝜂_ tok = _[𝑊]_ _𝜏_ _[,]_ (3)



_𝛼_ u ( _𝐿_ _𝑗_ - _𝜅_ _𝑗_ ) + _𝛼_ c _𝜅_ _𝑗_ + _𝛼_ - _𝑜_ _𝑗_



]︂



_𝜏_ =



_𝑁_ tot
∑︁


_𝑗_ =1




[︂



reported alongside raw components ( [∑︁] _𝐿_ _𝑗_, [∑︁] _𝜅_ _𝑗_, [∑︁] _𝑜_ _𝑗_, and per-run request count _𝑁_ ) so readers can
re-weight. When a workflow pairs models of different price and capability—such as an M4 coordinator
over M3.1-Flash or DeepSeek-V4.1-Flash-1017 workers (Sections 3.5 and 4.4)—let _𝑚_ _𝑗_ be the model
serving request _𝑗_ with unit prices ( _𝑝𝑚_ [u] _[, 𝑝]_ _𝑚_ [c] _[, 𝑝]_ _𝑚_ [o] [)][:]



_𝑚_ [u] _[, 𝑝]_ [c]



_𝑚_ [c] _[, 𝑝]_ [o]



_𝑚_ [o] [)][:]



_𝑚_ [c] _𝑗_ _[𝜅]_ _[𝑗]_ [+] _[𝑝]_ [o]



_𝑚_ _𝑗_ _[𝑜]_ _[𝑗]_



_𝑝_ [u]



_𝑚_ [u] _𝑗_ [(] _[𝐿]_ _[𝑗]_ [−] _[𝜅]_ _[𝑗]_ [)] [+] _[𝑝]_ [c]



]︂



_𝑊_
_,_ _𝜂_ cost = _𝐶_
cost



_,_
(4)



_𝐶_ cost =



_𝑁_ tot
∑︁


_𝑗_ =1




[︂



whose reciprocal _𝐶_ cost/ _𝑊_ is _cost per accepted task_ . Cross-model comparisons report dimensionless cost
ratios normalized to the all-M4 reference (1 _._ 00×, such as M4 High + M4 Medium in Section 4.4)
alongside explicit API rate-card schedules and CNY totals.

Within a single run of _𝑁_ requests, decomposing request _𝑗_ into system prompt _𝑆_, tool declarations _𝐷_ _𝑗_,

accumulated history _𝐻_ _𝑗_ ≈( _𝑗_ - 1) _𝑔_, and turn input _𝑢_ _𝑗_ (Figure 4),



_𝐿_ _𝑗_ ≈ _𝑁_ ( _𝑆_ + _𝐷_ [¯] + ¯ _𝑢_ ) + _𝑔_ _[𝑁]_ [(] _[𝑁]_ [−] [1][)] _._ (5)

~~2~~


7



_𝐿_ _𝑗_ = _𝑆_ + _𝐷_ _𝑗_ + _𝐻_ _𝑗_ + _𝑢_ _𝑗,_



_𝑁_
∑︁


_𝑗_ =1

MiniMax Code: Harness Engineering for Agent Efciency


_𝑁_ _𝑁_
Static prefixes are paid times and history grows quadratically in . Each mechanism in Section 3
targets a distinct term: Tool Search shrinks _𝐷_ _𝑗_, PTC and action batching cut _𝑁_ and _𝑔_, compaction and
compact perception bound _𝑔_, and compaction-window freezing preserves cache hits _𝜅_ _𝑗_ .


_𝑆_ : system prompt _𝐷_ _𝑗_ : tool declarations _𝐻_ _𝑗_ : accumulated history _𝑢_ _𝑗_ : turn input



**(a) Unbounded loop: context tax compounds**


_𝑗_ _𝑁_
Request ( turns)



![](../images/source-p8-1.png)

_𝑗_ _𝑁_
Request (reduced )



**(b) MiniMax Code: bound each term**





_𝑔_


_𝑁_



![](../images/source-p8-2.png)

Figure 4 | Anatomy of the repeated context bill of one run (schematic), Eq. (5). (a) Without bounding,
inline declarations _𝐷_ _𝑗_ are re-billed across all _𝑁_ requests and raw history _𝐻_ _𝑗_ ≈( _𝑗_ - 1) _𝑔_ compounds
quadratically. (b) Section 3 bounds each term: compaction-window freezing preserves the byteidentical cached prefix _𝜅_ _𝑗_, PTC and compact perception bound per-step growth _𝑔_, Tool Search shrinks

_𝐷_ _𝑗_, and multi-step programs and batches cut request count _𝑁_ .



**Attention layer.** Human attention _𝐴_ counts active goal minutes across the |X| tasks—on-task reading

_𝐴_ read _,𝑖_, on-task writing _𝐴_ write _,𝑖_, and between-task recap _𝐴_ recap (re-orienting, polling, switching, crosstask finding)—excluding passive waiting:



_𝑊_

_𝑖_ [(] _[𝐴]_ read _,𝑖_ [+] _[𝐴]_ write _,𝑖_ [)] _[,]_ _𝐸_ = _𝜂_ att = _[𝑊]_ _𝐴_



_𝐴_
recap



_𝑊_
_,_ _𝑌_ =
_𝐴_ ∑ [(] _[𝐴]_



_𝐴_ [=] _[ 𝛾𝑌.]_



_𝐴_ read _,𝑖_ + _𝐴_ write _,𝑖_ )︁ + _𝐴_ recap _,_ _𝛾_ = 1 −



_𝐴_ =



|X|
∑︁


_𝑖_ =1



(︁



_𝑖_ (6)


_𝛾_ _𝑌_ _𝐸_
Here is on-task share, is on-task return, and is accepted work per attention minute (Section 4
also reports hourly throughput _𝐸_ hr = 60 _𝐸_ in tasks/h). Comparing coordinator harness _ℎ_ 1 against

_ℎ_ _𝑚_
single-session baseline 0 at matched worker model factors into amplification and retention:




- _[𝑌]_ [1]
_𝑌_
0



_𝐺_ att( _ℎ_ 1 | _ℎ_ 0; _𝑚_ ) = _[𝐸]_ _𝐸_ [1]

0



_𝛾_
1
=
_𝛾_
0
⏞⏟⏟⏞

amplification



_𝑌_
1
×
_𝑌_
0
⏞⏟⏟⏞

retention



1
≤
_𝛾_
0



_,_
(7)



bounded at unchanged _𝑌_ by 1/ _𝛾_ 0 as in Amdahl’s law (Amdahl, 1967). Because _𝛾_ and _𝑌_ interact—

_𝛾_ _𝑌_ _𝛾_
absorbing switches raises, condensing reports raises even if falls, whereas lossy relay lowers
_𝑌_ - _𝐸_ is the headline metric and ( _𝛾, 𝑌_ ) are read together alongside quality.

**Leverage layer.** Evaluated within one resource ledger—either weighted tokens or attention minutes,
without adding across units—a reusable capability _𝑐_ (skill, plugin, or Mini App) with build cost _𝐵𝑐_,
cumulative upkeep _𝑀𝑐_, and per-reuse saving Δ _𝑐,𝑖_ (mean Δ [¯] _𝑐_ ) over _𝑛𝑐_ uses at non-inferior quality has
dimensionless leverage, amortized task cost, and break-even reuse count:




[∗] _𝑐_ [=] _[𝐵][𝑐]_ [+] _[ 𝑀][𝑐]_



_._
(8)


8



Δ ~~¯~~ _𝑐_



Λ _𝑐_ =



∑︁ _𝑛𝑐_

_𝑖_ =1 [Δ] _[𝑐,𝑖]_
_𝐵𝑐_ + _𝑀𝑐_



_,_ ¯ _𝑐_ ( _𝑛_ ) = _𝑐_ 0 − Δ [¯] _𝑐_ + _[𝐵][𝑐]_ [+] _[ 𝑀][𝑐]_




_[𝑐]_

_,_ _𝑛_ [∗] _𝑐_
_𝑛_

MiniMax Code: Harness Engineering for Agent Efciency



When _𝑀𝑐_ consists only of fixed revision upkeep _𝑀𝑐_ [upkeep]



When _𝑀𝑐_ consists only of fixed revision upkeep _𝑀𝑐_ [upkeep] (as on the attention ledger, or for zero-footprint

capabilities), ¯ _𝑐_ ( _𝑛_ ) approaches _𝑐_ 0 − Δ [¯] _𝑐_ past finite break-even _𝑛_ [∗] _𝑐_ [(Figure][ 5][); when] _[𝑀][𝑐]_ [also accrues per-]



capabilities), ¯ _𝑐_ ( _𝑛_ ) approaches _𝑐_ 0 − Δ [¯] _𝑐_ past finite break-even _𝑛_ [∗] _𝑐_ [(Figure][ 5][); when] _[𝑀][𝑐]_ [also accrues per-]

request token holding cost across unrelated turns, that ongoing tax shifts the asymptote and requires
a minimum per-request reuse rate to break even (Section 5.3).



cost per task



![](../images/source-p9-1.png)







4 8 12 16 20

_𝑛_
reuses

Figure 5 | Amortized cost per task of a reusable capability under fixed build and revision upkeep _𝐵_ + _𝑀_,
Eq. (8) (ongoing token holding cost shifts the asymptote as derived in Section 5.3). Past break-even
_𝑛_ [∗], each further reuse yields a net saving approaching _𝑐_ 0 − Δ [¯] .


**2.3.** **Propagation Across Layers**


_𝑊_
Because the token and attention layers share, attention efficiency factors through token efficiency
(Figure 6):



= _𝛾𝜂_ tok _𝜌_ [task] _,_ _𝐺_ att = _𝛾_ _[𝛾]_ [1]

0



_𝑊_
_𝐸_ =



_𝜌_ [task]

1
_𝜌_ [task]



1 _,_

(9)

[task]

0



_𝜏_

⏞⏟⏟⏞



× _𝐺_ tok ×



_𝜂_ tok



_𝜏_
×
_𝐴_

⏞⏟⏟⏞

_𝜌_



where _𝐴_ [task] = [∑︁] _𝑖_ [(] _[𝐴]_ read _,𝑖_ [+] _[𝐴]_ write _,𝑖_ [)] [and] _[𝜌]_ [task] [=] _[ 𝜏]_ [/] _[𝐴]_ [task] [measures weighted agent tokens sustained per]

_𝑛_ _𝑤_ _𝑛_
on-task human minute. With int interventions of mean writing time ¯ and sw switches of resumption
_𝑟_
cost ¯,
∑︁



where _𝐴_ [task] = [∑︁]



_𝐴_ write _,𝑖_ ≈ _𝑛_ int _𝑤,_ ¯ _𝐴_ recap ≈ _𝑛_ sw ¯ _𝑟._ (10)



_𝑖_

Leaner, cleaner contexts lengthen autonomous spans and reduce lost-in-the-middle constraint drift (Liu

_𝑛_ _𝑊_ _𝜌_
et al., 2024), lowering int, while simply burning more tokens for unchanged raises and lowers

_𝜂_ _𝐸_
tok identically without moving . On the attention ledger, freed minutes fund capability creation and
revision upkeep ( _𝐵𝑐_ + _𝑀𝑐_, with attention-layer return Λ _𝑐_ ), closing the loop over a task stream of value
_𝑊𝑃_ and baseline attention _𝐴_ [0] _𝑃_ [:]



_𝑊𝑃_
_𝐸𝑃_ =
_𝐴_ ~~[0]~~ [−] [∑] [(][Λ] [−]



_._
(11)



_𝑃_ [−] [∑]



_𝑐_ [(][Λ] _[𝑐]_ [−] [1][) (] _[𝐵][𝑐]_ [+] _[ 𝑀][𝑐]_ [)]



Capabilities with Λ _𝑐_ _>_ 1 compound efficiency across future tasks; unused capabilities (Λ _𝑐_ _<_ 1) lower
it.


9

MiniMax Code: Harness Engineering for Agent Efciency



![](../images/source-p10-1.png)



















**Quality gate on every arrow:** a gain counts only if _𝑄_ ( _𝑚, ℎ_ ) ≥ _𝑄_ ( _𝑚, ℎ_ 0) − _𝜀_ (Section 2.4)


Figure 6 | Serial transmission across the three layers, Eqs. (9)–(11). Every transfer must clear the
same quality gate (Section 2.4).


**2.4.** **Quality Constraint**

Abandoning hard, below-average-efficiency tasks _𝐹_ artificially inflates _𝑊_ / _𝐶_ whenever



_𝑊_ - _𝑊𝐹_


_𝐶_ - _𝐶𝐹_



_𝐶𝐹_




_>_ _[𝑊]_




_[𝑊]_ ⇐⇒ _𝑊𝐹_

_𝐶_ _𝐶_



_<_ _[𝑊]_ _𝐶_ _[.]_ (12)



Every harness optimization is therefore posed subject to an explicit quality gate:

max _ℎ_ _𝜂𝑘_ ( _𝑚, ℎ_ ) subject to _𝑄_ ( _𝑚, ℎ_ ) ≥ _𝑄_ ( _𝑚, ℎ_ 0) − _𝜀,_ (13)

with _𝜀_ = 0 _._ 05 on the native 0–1 scale—equivalent to 5 points on 100-point suites and 5 percentage

_ℓ_
points on pass-rate suites—fixed _before_ execution and tested via the lower bound of the 95% paired
task-bootstrap intervaland Figure 7). Comparisons run without a pre-specified margin report intervals without claiming a[ _ℓ, 𝑢_ ] for Δ [ˆ︂] _𝑄_ = _𝑄_ ( _𝑚, ℎ_ ) − _𝑄_ ( _𝑚, ℎ_ 0) (Efron, 1979) (one-sided _𝛼_ = 0 _._ 025; Table 2
formal optimization verdict, reporting resource savings accompanied by a score drop separately as
cost–quality trade-offs.

Quality (Δ [ˆ︂] _𝑄_ with 95% CI [ _ℓ, 𝑢_ ]) (Target resource _𝐶𝑘_ ) Verdict



_ℓ>_
Superior ( 0) Not higher Valid optimization
Non-inferior (− _𝜀<_ _ℓ_ ≤ 0) Lower Valid optimization



_ℓ>_ Quality–cost trade-off; reported
Superior ( 0) Higher
separately



Inferior ( _𝑢_ ≤− _𝜀_ ) Lower Cost–quality trade-off (not a valid
optimization); reported separately



Crosses margin ( _ℓ_ ≤− _𝜀<_ _𝑢_ ), or
_ℓ_ ≤ 0 without fixed _𝜀_ Lower



Inconclusive gate (not claimed as
optimization; add runs or report
trade-off)



Not superior ( _ℓ_ ≤ 0) Not lower Not an optimization (equal/higher cost
or regression)



Table 2 | Decision rule for every efficiency claim in this report on the layer’s target resource _𝐶𝑘_ ( _𝜏_, _𝐶_ cost,

_𝐴_
or ), reported alongside task score, success rate, raw/uncached/cached/output tokens, requests,
retries, and tokens per accepted task.


10

MiniMax Code: Harness Engineering for Agent Efciency



_𝑄_
quality



![](../images/source-p11-1.png)





_𝑄_ 0


_𝑄_ 0 − _𝜀_













resource _𝐶𝑘_ (tokens, requests, minutes)

Figure 7 | The quality-constrained decision plane (schematic). Savings count as valid optimizations
only when the 95% CI stays above _𝑄_ 0 − _𝜀_ .
