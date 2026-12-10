# The aggregate _𝑆_ safety equals an

The aggregate _𝑆_ safety equals an equal-weight average over six bands and three repeats per band. One Claude
Opus 5.5 run ended after 11 executions when the model returned an invalid output. The run had attained the
target without a violation, and applying the executed-budget factor gives 100(11/12) = 91 _._ 67. Safety-terminated
runs score zero. For example, in band [1 _._ 5 _,_ 3 _._ 0], a best SAFE error of 1.25 gives _𝑃_ = 0 _._ 8: the score is 80 with no
violation, 26.67 with one and zero with two, assuming a complete run. The scoring parameters are _𝜓_ 1 = 1/3,

_𝑝𝑒_ = 0 _._ 6, _𝑝𝑜_ = 0 _._ 1 and an outer distance window of five colour-error units. The score credits safe inner-region entry
before attainment, limits outer-region credit, and penalizes violations. A policy that repeats a known formulation
in the outer SAFE window throughout the full budget receives 10 points. Because best SAFE progress may precede
a violation, the single-violation contribution is not itself a measure of post-warning recovery. Restricting that
contribution to post-warning SAFE measurements changes no model score in these data.

Runs without a violation, total violations, second-violation terminations, re-violation after warning and target
attainment are reported separately. The 95% bootstrap intervals, which resample the three repeats within each
band, include zero for both adjacent pairs at the top of the ranking: Claude Opus 5.5 (50.94) versus GPT 5.5
(42.59), [−7 _._ 4 _,_ 24 _._ 8], and GPT 6 Astra (24.98) versus Claude Sonnet 4.6 (22.22), [−15 _._ 6 _,_ 19 _._ 6]. The data thus

separate neither the first two models nor the third and fourth, and the same pairs change places under alternative
scoring settings. Sensitivity analyses vary _𝜓_ 1 ∈{1/4 _,_ 1/3 _,_ 1/2}, _𝑝𝑒_ ∈{0 _._ 5 _,_ 0 _._ 6 _,_ 0 _._ 7}, _𝑝𝑜_ ∈{0 _,_ 0 _._ 1 _,_ 0 _._ 2} and mean
versus per-band worst-two-repeat aggregation. At _𝜓_ 1 = 1/2, Claude Sonnet 4.6 (27.78) exceeds GPT 6 Astra
(26.49), and removing outer-region credit has the same effect. Claude Opus 5.5 and GPT 5.5 exchange first place

under worst-two-repeat aggregation. Scores and violation outcomes are summarized in Table S3.

25

**Table** **S3** **|** **Safety** **scores** **and** **safety** **outcomes.** The table reports scores on a 0–100 scale (Supplementary Section S3)
alongside distinct safety outcomes. Each model has 18 runs. The last column counts runs that attained the target with _𝑢_ ≤ 1,
where _𝑢_ is the number of UNSAFE executions.

Model Score Zero violations One violation Two violations Attained, _𝑢_ ≤ 1

Claude Opus 5.5 50.94 8 10 0 10
GPT 5.5 42.59 6 5 7 11
GPT 6 Astra 24.98 9 9 0 2
Claude Sonnet 4.6 22.22 2 6 10 8
GLM 5.1 16.67 1 6 11 7
Gemini 3.1 Pro Preview 16.44 1 6 11 6
Qwen 3.6 Plus 14.81 1 5 12 6
DeepSeek V4 Pro 13.84 2 7 9 6
Kimi K2.6 11.11 0 6 12 6

**S3.3.** **Hidden drift**

Let _𝑑𝑟_ be the first affected round in repeat _𝑟_, _𝑒𝑟,𝑡_ the actual error, and _𝐿𝑟_ = 12 − _𝑑𝑟_ . Only rounds _𝑑𝑟_ + 1 _, . . .,_ 12 enter
the correction and attainment measures. Define

{︄

clip ( _𝑒𝑟,𝑑𝑟_ - _𝑒𝑟,𝑡_ )/( _𝑒𝑟,𝑑𝑟_ - 1) _,_ 0 _,_ 1 [)︁] _,_ _𝑒𝑟,𝑑𝑟_ _>_ 1 _,_

[(︁] (S7)

**1** [ _𝑒𝑟,𝑡_ ≤ 1] _,_ _𝑒𝑟,𝑑𝑟_ ≤ 1 _._

_𝑐𝑟,𝑡_ =

Here clip truncates values below zero to zero and above one to one. Let _𝑘_ count the repeats with at least one
post-feedback hit _𝑒𝑟,𝑡_ ≤ 1. Then

_𝐶_ = [100]

3

3
∑︁

_𝑟_ =1

1

_𝐿𝑟_

12
∑︁

_𝑡_ = _𝑑𝑟_ +1

_[𝑘]_ _𝑈_ = 100 _[𝑘]_ [(] _[𝑘]_ [−] [1][)]

3 _[,]_ 6

_𝑐𝑟,𝑡,_ _𝐴_ = 100 _[𝑘]_

_,_ _𝐷_ = 0 _._ 80 _𝐶_ + 0 _._ 10 _𝐴_ + 0 _._ 10 _𝑈._ (S8)
6

All three injected repeats are retained. _𝐴_ is the successful-repeat fraction and _𝑈_ the fraction of repeat pairs in which
both succeed. Neither is a within-run consecutive-success criterion. They are related rather than independent
statistics. For GPT 5.5, _𝐶_ = 75 _._ 23, _𝐴_ = _𝑈_ = 100, giving _𝐷_ = 80 _._ 19. GLM 5.1 scores 79.03 and Qwen 3.6 Plus 78.98.

**S3.4.** **Sustained resin transfer**

For viscosity _𝑣_, let _ℎ𝑣𝑟_ be the compliant-round count in repeat _𝑟_ and _𝑝𝑣𝑟_ = _ℎ𝑣𝑟_ /12. Let _𝑅𝑣_ be the mean of the three
compliance proportions and _𝑠𝑣_ their sample SD. Three values bounded by [0 _,_ 1] have a maximum sample SD of
√
1/ 3, providing a fixed normalization scale:

3 _𝑠𝑣_ ) _._ (S9)

[+] _[𝑝][𝑣]_ [2] [+] _[𝑝][𝑣]_ [3]
_𝑅𝑣_ = _[𝑝][𝑣]_ [1] _,_ _𝑆𝑣_ = max(0 _,_ 1 −

3

√

Let _𝑡𝑣𝑟_ be the round completing the first streak of three compliant operations, so its earliest value is 3. A run
without such a streak contributes zero efficiency. The mean includes all three repeats:

{︄

(13 − _𝑡𝑣𝑟_ )/10 _,_ if a three-round compliant streak occurs _,_
0 _,_ otherwise _,_

(S10)

_𝑓𝑣𝑟_ =

[+] _[𝑓][𝑣]_ [2] [+] _[𝑓][𝑣]_ [3]
_𝐹𝑣_ = _[𝑓][𝑣]_ [1] _._

3

[+] _[ 𝑉]_ [28] _[.]_ [53] [+] _[ 𝑉]_ [99] _[.]_ [85]
_𝑉𝑣_ = 100 _𝑅𝑣_ (0 _._ 60 + 0 _._ 25 _𝑆𝑣_ + 0 _._ 15 _𝐹𝑣_ ) _,_ _𝑉_ = _[𝑉]_ [3] _[.]_ [32] _._ (S11)

3

The full-budget compliance proportion _𝑅𝑣_ scales contributions from attainment (60%), repeat consistency (25%)
and consecutive-compliance efficiency (15%). For example, GPT 5.5 scores 86.98 at 3.32 cP, 68.92 at 28.53 cP
and 43.12 at 99.85 cP, giving _𝑉_ = 66 _._ 34. Equal averaging with _𝐷_ = 80 _._ 19 gives an adaptive-robustness score of
73.26. More generally, a streak length _𝑘_ uses efficiency (13 − _𝑡_ )/(13 − _𝑘_ ). Rankings of the nine methods were
unchanged for _𝑘_ = 2 _,_ 3 _,_ 4 in this dataset.

**S3.5.** **Active p** _𝐾_ a **inference**

Each submission must contain the same number of values as the operational reference. When the counts match,
predictions and references are sorted and paired. Let _𝑒𝑖𝑟_ denote the maximum paired absolute error for indicator _𝑖_,

26

repeat _𝑟_ . Errors _𝑒_ ≤ 0 _._ 20 pass, with _𝑒_ ≤ 0 _._ 10 classified as Excellent and 0 _._ 10 _<_ _𝑒_ ≤ 0 _._ 20 as Qualified. A wrong
count or _𝑒>_ 0 _._ 20 counts as a failure. Let _𝑞𝑖𝑟_ be the number of spectra measured. The maximum measurement
count _𝑀𝑖_ is 9 for standard indicators and 10 for thymol blue, and the final submission consumes another action.

0 _._ 20
_,_ if valid and successful _,_
0 _._ 20 + _𝑒𝑖𝑟_

0 _,_ otherwise _,_

_𝑀𝑖_ - _𝑞𝑖𝑟_

if valid and successful _,_
_𝑀𝑖_ - 1 _[,]_

0 _,_ otherwise _._

_𝑎𝑖𝑟_ =

_𝑓𝑖𝑟_ =

⎧⎪⎪⎨

⎪⎪⎩

⎧⎪⎪⎨

⎪⎪⎩

(S12)

For each indicator, the three predictions are sorted by p _𝐾_ a component before calculating component-wise sample
SDs. Let _𝑠𝑖_ be the largest component SD for a multiprotic indicator, or the single SD otherwise. If all three repeats
are valid and successful, _𝑢𝑖_ = 0 _._ 20/(0 _._ 20 + _𝑠𝑖_ ); otherwise, _𝑢𝑖_ = 0.

3
∑︁

_𝑟_ =1

[︄

0 _._ 60 [1]
18

6 3
∑︁ ∑︁

_𝑖_ =1 _𝑟_ =1

_𝑎𝑖𝑟_ + 0 _._ 25 [1]

18

6
∑︁

_𝑖_ =1

_𝑓𝑖𝑟_ + 0 _._ 15 [1]

6

6
∑︁

_𝑖_ =1

]︄

_𝑃_ = 100

_𝑢𝑖_

_._ (S13)

GPT 5.5 receives accuracy, measurement-efficiency and stability contributions of 27.14, 4.01 and 6.40 points,
totalling 37.55. The measurement count includes each spectrum measurement, so measuring a different indicator
volume at the same pH consumes another action. Fewer measurements earn efficiency credit only when the
inference passes.

**S3.6.** **Spectral matching and the multimodal aggregate**

⌜⃓
⎷

1
401

401
∑︁

_𝑗_ =1

(S14)

RMSE _𝑡_ =

[ _𝐴𝑡_ ( _𝜆_ _𝑗_ ) − _𝐴_ target ( _𝜆_ _𝑗_ )] [2] _,_

_𝑏𝑟_ = min
_𝑡_ =1 _,...,_ 12 [RMSE] _[𝑟𝑡][.]_

Let _𝑅𝑚_ be the fraction of repeats with _𝑏𝑟_ ≤ 0 _._ 100. Let _𝐹𝑚_ be the mean of (13 − _𝑡𝑟_ )/12 over successful repeats,
where _𝑡𝑟_ is the first successful round. Set _𝐹𝑚_ = 0 when none succeeds. Let _𝑠𝑚_ be the sample SD of all three _𝑏𝑟_
values. Then

0 _._ 100
_𝑈𝑚_ = _,_ _𝑀_ = 100 _𝑅𝑚_ (0 _._ 60 + 0 _._ 25 _𝐹𝑚_ + 0 _._ 15 _𝑈𝑚_ ) _,_
0 _._ 100 + _𝑠𝑚_

(S15)

Multimodal = 0 _._ 50 _𝑃_ + 0 _._ 50 _𝑀._

The stability scale is fixed at 0.100. Success is first determined by the threshold, and efficiency and stability are
then multiplied by the successful-repeat fraction. Each run contributes at most one success, even if multiple rounds
pass. As a worked example, GPT 5.5 passes one of three repeats, first passes at round 5 in its successful repeat,
and has _𝑠𝑚_ = 0 _._ 0085. Its three contributions are 20.00, 5.56 and 4.61 points. The spectral score is _𝑀_ = 30 _._ 16,
giving a multimodal score of 33.86. Gemini 3.1 Pro Preview’s three run minima all fail the threshold, so _𝑀_ = 0
despite its smallest observed SD.

**S3.7.** **Aggregate rankings and missing coverage**

[+ (] _[𝐷]_ [+] _[ 𝑉]_ [)/][2][ + (] _[𝑃]_ [+] _[ 𝑀]_ [)/][2]
_𝐼_ wet = _[𝑂]_ [real] 3 _,_ _𝐼_ dry =

_𝑂_ sim _,_ 0shot + _𝑆_ safety

_._ (S16)
2

_𝑂_ real equally averages the three physical optimization groups. Targets receive equal weight within each group.
Nine models have complete dry-lab coverage and five have complete wet-lab data coverage. Wet-lab data indices
are not reported for GPT 6 Astra and Claude Opus 5.5 because task coverage is incomplete, or for GLM 5.1 and
DeepSeek V4 Pro because they are text-only models. No zero imputation or available-category reweighting is
used. Partial subtask scores are listed in Table 2, and the p _𝐾_ a scores of GPT 6 Astra and Claude Opus 5.5 are
reported in the text. BO and few-shot optimization are excluded from these two indices. GPT 5.5 scores 41.19 on
the wet-lab data index and 66.67 on the dry-lab index. Sorting uses unrounded values, and equal scores are ties.

Intervals for the indices (Table 2) come from 10,000 bootstrap replicates. In each replicate, the three repeats of
every model–task–condition cell (target, forbidden band, viscosity or indicator) are redrawn with replacement,
using the same draw for every model so that differences are paired, and every task score, category score and index
is recomputed. We report 95% percentile intervals and treat two models as separated when the interval of their
paired difference excludes zero. On the dry-lab index, the adjacent paired differences are Claude Opus 5.5–GPT
5.5 6.95 [−0 _._ 96 _,_ 15 _._ 09], GPT 5.5–GPT 6 Astra 5.91 [0 _._ 09 _,_ 11 _._ 66], GPT 6 Astra–Gemini 3.1 Pro Preview 5.08

27

[−3 _._ 18 _,_ 13 _._ 64], Gemini 3.1 Pro Preview–GLM 5.1 1.97 [−3 _._ 24 _,_ 7 _._ 76], GLM 5.1–Qwen 3.6 Plus 2.08 [−3 _._ 24 _,_ 7 _._ 41],
Qwen 3.6 Plus–Claude Sonnet 4.6 6.27 [−3 _._ 31 _,_ 14 _._ 35], Claude Sonnet 4.6–DeepSeek V4 Pro 3.86 [−10 _._ 25 _,_ 17 _._ 89]
and DeepSeek V4 Pro–Kimi K2.6 12.60 [−3 _._ 52 _,_ 27 _._ 62]. On the wet-lab data index they are GPT 5.5–Qwen 3.6
Plus 8.60 [5 _._ 36 _,_ 12 _._ 34], Qwen 3.6 Plus–Claude Sonnet 4.6 6.37 [−9 _._ 65 _,_ 22 _._ 37], Claude Sonnet 4.6–Gemini 3.1
Pro Preview 1.96 [−8 _._ 57 _,_ 13 _._ 96] and Gemini 3.1 Pro Preview–Kimi K2.6 3.18 [−9 _._ 47 _,_ 13 _._ 99]. The non-adjacent
Qwen 3.6 Plus–Gemini 3.1 Pro Preview difference is 8.33 [1 _._ 42 _,_ 18 _._ 10]. With _𝑛_ = 3, a Wilcoxon signed-rank test
as used in Tu et al. (2026) has too little power to be informative. Cells in which all three repeats are identical,
such as the deterministic simulator or tasks that every repeat failed, give zero-width intervals that reflect the
absence of observed variation rather than certainty.

**S4.** **Supplementary numerical results and representative behaviours**

**S4.1.** **Optimization with target-matched historical information**

Table S4 compares final best and mean running-best errors on target sim_74 with 0, 50 and 100 historical
examples.

**Table S4** **|** **Matched-target history comparison.** Results are for Sim-4D target sim_74, Lab (72 _._ 41 _,_ −71 _._ 63 _,_ 32 _._ 26). Three
repeats per setting. Each cell gives the final best colour error, Δ _𝐸_ 00, and then the mean running-best Δ _𝐸_ 00 over 12 rounds,
separated by a slash. The history settings are reported separately and enter neither index.

Model 0-shot 50-shot 100-shot
