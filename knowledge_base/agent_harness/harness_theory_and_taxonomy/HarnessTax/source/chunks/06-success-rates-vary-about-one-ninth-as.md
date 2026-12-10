# Success rates vary about one-ninth as

Success rates vary about one-ninth as much across harnesses
for a fixed model as they do across models in a fixed harness
(Table 15). This ratio is smaller on short tasks (SWE-bench
Lite and TB2, 0.04) than on long tasks (TB4, 0.16), and
dropping comparisons at the floor or ceiling changes it little.
Model effects span Haiku 4.5 through Fable 5. Cost spread
across harnesses is 0.34–0.38 of the spread across models
on short tasks, long tasks, and the three benchmarks pooled
(SD of log cost).

_B.1.8_ _Sensitivity to Similarity Criteria_

Success-rate gap intervals are wide across 30 to 63 tasks per
benchmark. The median 90% interval used by the two onesided tests spans _±_ 4.4% on SWE-bench Lite, _±_ 6.1% on
TB2, and _±_ 7.9% on TB4. Success rates are _similar_ within
a margin only if this entire interval fits inside it, putting a
_±_ 5% margin out of reach for most comparisons. At a _±_ 5%
margin, success rates are _similar_ in 9 of the 72 comparisons,
while 61 of 72 are inconclusive (Table 11). All but one
of these 9 sit at the SWE-bench Lite ceiling or the TB4
floor, with the sole exception of Claude Code vs. Codex
with Luna on SWE-bench Lite. The median harness tax

changes little across rules. Under every rule in Table 16
(including _±_ 5% and Holm correction), the median harness
tax stays between 1.30 _×_ and 1.41 _×_, compared with 1.33 _×_
at _±_ 10%. Counting every comparison without a statistically
detectable success-rate gap yields nearly the same median
harness tax (1.36 _×_ across 70 comparisons), though it admits
gaps whose intervals reach 29%.

_B.1.9_ _Harness Tax Under Native API Formats_

The harness tax persists, though smaller, when both harnesses call the model in its provider’s native API format
with no translation between formats. Table 17 lists all 26
such comparisons: seven each on SWE-bench Lite, TB2,
and TB4, plus five on TB-Science (Claude Code vs. Pi with
Claude models, and Codex vs. Pi with GPT-5.6; no Kimi K3
comparison qualifies). Across the 13 comparisons with _sim-_
_ilar_ success rates, the harness tax has a median of 1.32 _×_
(range 1.00–2.60 _×_ ), compared with 1.30 _×_ across the 12
comparisons on SWE-bench Lite, TB2, and TB4 reported
in Section 4. Both harnesses also share the same access
method (API gateway or subscription login; Table 40) in all
13 comparisons. Because the harness tax divides the higher
mean cost by the lower, it is at least 1 even between two sets
of runs from the same pair. We therefore compare it with
that ratio across the 144 same-pair splits of SWE-bench Lite
and TB2 pairs with complete costs (Appendix G.3), which
has a median of 1.08 _×_ and a 95th percentile of 1.26 _×_ . Each
half of a split averages one run per task, matching TB4 and
TB-Science comparisons. Because pairs in the eight SWEbench Lite and TB2 comparisons average three runs per task,
we also scale the null _√_ to three runs for those eight by dividing its log ratios by 3, yielding a median of 1.05 _×_ and a

95th percentile of 1.14 _×_ . Eight of the 13 harness-tax ratios
exceed 1.26 _×_ and ten exceed 1.14 _×_ . In 100,000 resamples
of 13 ratios from the unscaled null, the median never reaches
1.32 _×_ (a descriptive check rather than a calibrated _p_ -value).

_B.1.10_ _Pareto Frontier Stability Under Task Resampling_

Pi stays on the cost–success Pareto frontier when tasks are
resampled with replacement. We redraw the tasks 10,000
times (sharing each draw across every pair on a benchmark),
recompute each pair’s success rate and mean cost per run,
and record whether the pair lies on the frontier (Table 18).
Pi with Luna, the cheapest pair, lies on the frontier in almost
every draw. Some Pi pair other than Pi with Luna lies on the
frontier in 73% and 72% of draws on SWE-bench Lite and
TB2, and in over 99% of draws on TB4 and TB-Science.

_B.1.11_ _Comparison with Published Leaderboard Scores_

Our success rates agree with the TB-Science leaderboard
and are mostly below the TB4 leaderboard (Table 19). On
TB-Science, every leaderboard value lies inside our 95%

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**

_Table 10._ Tests of the two-harness comparisons per benchmark. Differ / after Holm: comparisons whose gap is statistically detectable

before and after Holm correction within the benchmark. Equivalent: _similar_ success rates within _±_ 10% (two one-sided tests). Smallest
gap found: normal approximation of the success-rate gap detected with 80% power (Appendix G.3). Ratio: mean cost per run of the more
expensive harness divided by that of the cheaper harness.

**Success rates** **Costs**

**Smallest gap**

**found**

**Differ /**
**after Holm**

**Ratio:** **median**

**(range)**

**Benchmark** **Comparisons**

**Differ /**
**after Holm** **Equivalent**

SWE-bench Lite 24 1/0 15 7.9% 16/16 1.44 (1.0–5.1)
TB2 24 0/0 11 10.4% 16/9 1.33 (1.1–2.6)
TB4 24 1/0 10 14.2% 19/12 1.52 (1.0–6.1)
TB-Science 18 1/0 6 12.5% 12/10 1.41 (1.0–7.9)

_Table 11._ Two-harness comparisons counted by outcome per benchmark. “All three” pools SWE-bench Lite, TB2, and TB4. Equivalent:

_similar_ success rates (two one-sided tests). Because a small gap can be both statistically detectable and within _±_ 10%, “differ” and
“equivalent” can overlap. Floor and ceiling: both pairs below 10% or both above 90%.

**All**
**three**

**TB-**
**Science**

**Comparisons of two harnesses**

**SWE-bench**

**Lite** **TB2** **TB4**

Comparisons 24 24 24 72 18
Success rates differ 1 0 1 2 1
after Holm correction 0 0 0 0 0
Success rates equivalent within _±_ 10% 15 11 10 36 6
Neither different nor equivalent within _±_ 10% 8 13 13 34 11
Success rates equivalent within _±_ 5% 5 0 4 9 3
Neither different nor equivalent within _±_ 5% 18 24 19 61 14

Comparisons off the floor and ceiling 18 24 17 59 11
success rates differ 1 0 1 2 1
success rates equivalent within _±_ 10% 9 11 3 23 1
success rates equivalent within _±_ 5% 1 0 0 1 0

Smallest gap found with 80% power, normal approximation (%) 8 10 14 11 13
after Holm correction 11 15 20        - 17

Costs differ 16 16 19 51 12
after Holm correction 16 9 12 37 10

_Table 12._ Every statistically detectable success-rate gap between two harnesses running the same model, plus the TB-Science comparisons
with Opus 5.5. Appendix B.1.2 reports the TB-Science gap with Sol when passing runs that fetched benchmark material count as failed.
Gap: higher minus lower success rate. _p_ : exact sign-fip test, Holm-adjusted within the benchmark.

_p_ **after**

**Holm**

**Benchmark** **Model** **Harnesses** **Success rates (%)**

**Gap (%)**

**[95% interval]**

SWE-bench Lite Claude Opus 4.8 Codex vs. Pi 88.9 vs. 82.2 +6.7 [+2.2, +12.2] 0.75
TB4 Claude Opus 4.8 Codex vs. Pi 28.6 vs. 11.1 +17.5 [+7.9, +28.6] 0.08
TB-Science Claude Opus 5.5 Claude Code vs. Codex 64.3 vs. 60.0 +4.3 [ _−_ 8.6, +17.1] 1.00
not statistically detectable

TB-Science Claude Opus 5.5 Claude Code vs. Pi 64.3 vs. 54.3 +10.0 [ _−_ 1.4, +21.4]
not statistically detectable

TB-Science Claude Opus 5.5 Codex vs. Pi 60.0 vs. 54.3 +5.7 [ _−_ 4.3, +15.7]
not statistically detectable

1.00

1.00

TB-Science GPT-5.6 Sol Claude Code vs. Codex 30.0 vs. 17.1 +12.9 [+2.9, +22.9] 0.40

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**

_Table 13._ Every comparison of two harnesses running the same model, expanding Table 2. Cost: mean cost per run of the first harness

divided by that of the second on tasks where both runs have a recorded cost (61–63 of 63 on TB4, and 63–70 of 70 on TB-Science).
Success: success rate of the first harness minus the second (%). Bold: statistically detectable. –: not evaluated. Appendix B.1.2 reports
Claude Code’s TB-Science gaps with Sol and Luna when passing runs that fetched benchmark material count as failed.

**SWE-bench Lite** **TB2** **TB4** **TB-Science**

**Model** **Harnesses** **Cost** **Success** **Cost** **Success** **Cost** **Success** **Cost** **Success**

Claude Fable 5 Claude Code vs. Codex **1.49** _×_ +1.1 1.09 _×_ +3.3 1.13 _×_ _−_ 14.3 **1.34** _×_ _−_ 7.1
Claude Code vs. Pi **2.00** _×_ +1.1 **1.63** _×_ +4.4 **2.14** _×_ _−_ 4.8 1.04 _×_ _−_ 11.4
Codex vs. Pi **1.34** _×_ +0.0 **1.49** _×_ +1.1 **1.91** _×_ +9.5 **0.82** _×_ _−_ 4.3
Claude Opus 5.5 Claude Code vs. Codex **1.61** _×_ _−_ 2.2 **1.23** _×_ _−_ 6.7 **0.77** _×_ _−_ 3.2 0.89 _×_ +4.3
Claude Code vs. Pi **1.63** _×_ +0.0 **1.32** _×_ +0.0 1.00 _×_ +0.0 1.03 _×_ +10.0
Codex vs. Pi 1.01 _×_ +2.2 1.07 _×_ +6.7 **1.29** _×_ +3.2 1.16 _×_ +5.7
Claude Opus 4.8 Claude Code vs. Codex **1.41** _×_ _−_ 2.2 **0.75** _×_ _−_ 3.3 **0.62** _×_ _−_ 7.9 **0.52** _×_ _−_ 1.4
Claude Code vs. Pi **2.06** _×_ +4.4 **1.33** _×_ _−_ 3.3 **1.31** _×_ +9.5 **0.69** _×_ _−_ 4.3
Codex vs. Pi **1.47** _×_ **+6.7** **1.77** _×_ +0.0 **2.10** _×_ **+17.5** **1.37** _×_ _−_ 2.9
Claude Sonnet 4.6 Claude Code vs. Codex 1.02 _×_ _−_ 2.2 0.87 _×_ _−_ 1.1 **0.57** _×_ +1.6     -     Claude Code vs. Pi 0.99 _×_ +2.2 **1.20** _×_ _−_ 3.3 **0.58** _×_ +0.0              -              Codex vs. Pi 0.96 _×_ +4.4 **1.37** _×_ _−_ 2.2 0.93 _×_ _−_ 1.6              -              Claude Haiku 4.5 Claude Code vs. Codex 1.09 _×_ _−_ 5.6 1.21 _×_ +3.3 **1.18** _×_ +0.0     -     Claude Code vs. Pi 1.14 _×_ _−_ 7.8 1.14 _×_ _−_ 6.7 0.93 _×_ +0.0              -              Codex vs. Pi 1.05 _×_ _−_ 2.2 0.95 _×_ _−_ 10.0 **0.79** _×_ +0.0              -              GPT-5.6 Sol Claude Code vs. Codex **2.74** _×_ +4.4 **1.49** _×_ _−_ 2.2 **3.86** _×_ _−_ 6.3 **3.26** _×_ **+12.9**
Claude Code vs. Pi **3.50** _×_ +3.3 **2.62** _×_ _−_ 6.7 **6.10** _×_ _−_ 9.5 **7.93** _×_ +10.0
Codex vs. Pi **1.27** _×_ _−_ 1.1 **1.76** _×_ _−_ 4.4 **1.58** _×_ _−_ 3.2 **2.43** _×_ _−_ 2.9
GPT-5.6 Luna Claude Code vs. Codex **4.30** _×_ +0.0 **1.34** _×_ +2.2 **1.39** _×_ +3.2 1.21 _×_ +0.0
Claude Code vs. Pi **5.09** _×_ +2.2 **1.86** _×_ _−_ 2.2 **2.16** _×_ +4.8 **3.15** _×_ +0.0
Codex vs. Pi **1.18** _×_ +2.2 **1.39** _×_ _−_ 4.4 **1.55** _×_ +1.6 **2.60** _×_ +0.0
Kimi K3 Claude Code vs. Codex **1.59** _×_ +4.4 1.15 _×_ +1.1 **0.67** _×_ +4.8 **0.67** _×_ +0.0
Claude Code vs. Pi **1.72** _×_ +4.4 **1.38** _×_ _−_ 1.1 **0.44** _×_ +4.8 **0.61** _×_ +2.9
Codex vs. Pi 1.08 _×_ +0.0 1.20 _×_ _−_ 2.2 0.77 _×_ +0.0 0.95 _×_ +2.9

interval for the same pair (Table 6). On TB4, our score in
the leaderboard’s harness is lower for four of our five listed
models (all except Sol), though our 95% interval excludes
the leaderboard value only for Fable 5. Refusals by Opus 5.5
end 9 of its 63 runs in Claude Code, 7 in Codex, and 8 in Pi,
and the verifier fails all 24 of these runs. In 3 more Codex
runs, Codex retries a refused request and the run passes (Appendix G.1). The leaderboard does not state how it scores
refusals. Our TB2 runs use TB2.0, and TB2.1 changed 28
of its 89 tasks, 11 of them in our sample (Terminal-Bench
team, 2026a). On those 11 tasks, our pairs succeed in 47.1%
of runs, compared with 82.7% on the other 19. The two of
our models with published TB2.0 results in Claude Code
succeed more often in our runs: Sonnet 4.6 in 62.2% vs.
51.9%, and Haiku 4.5 in 41.1% vs. 27.5% (Terminal-Bench
team, 2026a; Merrill et al., 2026). SWE-bench Lite has no
published result for any of our models (SWE-bench team,
2026). We do not compare with provider launch posts,
which report each model’s best configuration (for example,
Opus 5.5 at its best effort level and with fallback models
when safeguards intervene (Anthropic, 2026b)).

_B.1.12_ _Task-Level Success Differences Across Harnesses_

With the same model, harnesses pass partly different tasks
on TB2, and one task, pypi-server, accounts for most of
these differences. The task-by-task differences between harnesses are 16% larger than run-to-run noise would produce
( _p_ = 0 _._ 045; Appendix G.3). In 8 cases, a model passes
a task across all three runs in one harness and in none in
another, compared with about 3.2 expected from noise (Table 20). Without pypi-server, the differences exceed noise
by only 0.9% ( _p_ = 0 _._ 50).

**Results by benchmark.** On SWE-bench Lite, the excess
of 29% ( _p_ = 0 _._ 011) rests on one task: without scikit-learn13241, it falls to 17.5% ( _p_ = 0 _._ 089). The test can also
overstate task differences there: when we split one pair’s
own three runs into two groups, one of the three splits shows
a 19% excess ( _p_ = 0 _._ 003; Appendix G.3). TB4 and TBScience have one run per task and pair, so the test does not
apply.

**Robustness.** On TB2, the excess remains statistically detectable on the 19 tasks that TB2.1 left unchanged (35%,
_p_ = 0 _._ 005) and when Haiku 4.5, Kimi K3, or Opus 5.5 is

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**

_Table 14._ Pooled tests per benchmark, averaging each pair of harnesses across the models both evaluate (Appendix G.3). Average: Pi’s

success rate minus the other harness’s (in %) for success rate, and the geometric mean across models of the ratio of mean cost per run for
cost. Intervals: 95% task-cluster bootstrap. _p_ : sign-flip test. After Holm: adjusted across all eight pooled success tests or all twelve pooled
cost tests. Odds ratio: Pi vs. the other harness from conditional logistic regression, with a 95% interval clustered by task.

**Benchmark** **Harnesses** **Models** **Average** **95% interval** _p_ _p_ **after Holm** **Odds ratio [95% interval]**

_Success rate:_ _Pi’s minus the other harness’s, averaged over models (%)_
TB4 Pi _−_ Claude Code 8 _−_ 0.6 [ _−_ 4.2, +3.2] 0.828 1.000 0.92 [0.58, 1.48]
TB4 Pi _−_ Codex 8 _−_ 3.4 [ _−_ 6.9, +0.2] 0.086 0.685 0.65 [0.40, 1.04]
SWE-bench Lite Pi _−_ Claude Code 8 _−_ 1.3 [ _−_ 3.8, +1.1] 0.384 1.000 0.75 [0.44, 1.29]
SWE-bench Lite Pi _−_ Codex 8 _−_ 1.5 [ _−_ 4.0, +1.0] 0.305 1.000 0.71 [0.40, 1.25]
TB2 Pi _−_ Claude Code 8 +2.4 [ _−_ 0.7, +5.8] 0.217 1.000 1.45 [0.88, 2.38]
TB2 Pi _−_ Codex 8 +1.9 [ _−_ 1.3, +5.6] 0.340 1.000 1.36 [0.80, 2.30]
TB-Science Pi _−_ Claude Code 6 _−_ 1.2 [ _−_ 5.0, +2.9] 0.641 1.000 0.86 [0.53, 1.41]
TB-Science Pi _−_ Codex 6 +0.2 [ _−_ 2.9, +3.3] 1.000 1.000 1.03 [0.68, 1.55]

_Cost:_ _ratio of mean cost per run, geometric mean over models_
TB4 Claude Code / Pi 8 1.31 [1.16, 1.51] _<_ 0.001 _<_ 0.001
TB4 Codex / Pi 8 1.28 [1.16, 1.41] _<_ 0.001 _<_ 0.001
TB4 Claude Code / Codex 8 1.03 [0.92, 1.18] 0.585 0.585
SWE-bench Lite Claude Code / Pi 8 1.97 [1.84, 2.15] _<_ 0.001 _<_ 0.001
SWE-bench Lite Codex / Pi 8 1.16 [1.08, 1.25] _<_ 0.001 0.001
SWE-bench Lite Claude Code / Codex 8 1.70 [1.59, 1.83] _<_ 0.001 _<_ 0.001
TB2 Claude Code / Pi 8 1.50 [1.38, 1.70] _<_ 0.001 _<_ 0.001
TB2 Codex / Pi 8 1.35 [1.19, 1.58] _<_ 0.001 _<_ 0.001
TB2 Claude Code / Codex 8 1.12 [1.02, 1.23] 0.045 0.135
TB-Science Claude Code / Pi 6 1.50 [1.32, 1.72] _<_ 0.001 _<_ 0.001
TB-Science Codex / Pi 6 1.41 [1.24, 1.57] _<_ 0.001 _<_ 0.001
TB-Science Claude Code / Codex 6 1.08 [0.97, 1.23] 0.264 0.528

_Table 15._ Variation in success rate and cost across harnesses (for a fixed model) and across models (in a fixed harness), measured

as noise-corrected standard deviations (SD) with 95% bootstrap intervals. Success rate is in percent, and cost is in natural-log units
( _e_ [0] _[.]_ [40] = 1 _._ 49). Ratio: harness SD divided by model SD. Pooled: SWE-bench Lite, TB2, and TB4. Off the floor and ceiling: drops
comparisons whose two pairs are both below 10% or both above 90%. TB4’s cost rows use the 17 of 24 harness comparisons and 59 of 84
model comparisons whose pairs have a recorded cost on every task, while TB-Science’s cost row uses all comparisons across the 59 of 70
tasks where every pair has a recorded cost.

**Success rate:** **SD (%)** **Cost:** **SD of log cost**

**Benchmark** **Across harnesses** **Across models** **Ratio** **Across harnesses** **Across models** **Ratio**

SWE-bench Lite 0.0 [0.0, 3.3] 15.5 [8.4, 21.7] 0.00 0.45 [0.42, 0.49] 0.97 [0.93, 1.01] 0.46
TB2 0.8 [0.0, 4.9] 11.7 [6.6, 16.3] 0.07 0.25 [0.19, 0.34] 0.97 [0.94, 1.02] 0.26
SWE-bench Lite and TB2 0.5 [0.0, 3.6] 13.7 [9.2, 17.9] 0.04 0.37 [0.34, 0.41] 0.97 [0.94, 1.00] 0.38
off the floor and ceiling 0.7 [0.0, 3.8] 13.8 [9.3, 18.1] 0.05 0.37 [0.34, 0.42] 0.97 [0.94, 1.00] 0.38

TB4 3.0 [0.0, 5.7] 19.5 [15.9, 23.1] 0.16 0.49 [0.41, 0.58] 1.44 [1.33, 1.54] 0.34
off the floor and ceiling 3.7 [0.0, 6.8] 20.4 [16.6, 24.1] 0.18 0.55 [0.45, 0.66] 1.43 [1.32, 1.53] 0.38

_Pooled_ 1.8 [0.0, 3.8] 15.9 [13.0, 18.7] 0.11 0.40 [0.37, 0.44] 1.11 [1.07, 1.15] 0.36
off the floor and ceiling 2.1 [0.0, 4.2] 16.2 [13.3, 19.1] 0.13 0.42 [0.38, 0.47] 1.10 [1.06, 1.14] 0.38

TB-Science 2.8 [0.0, 5.7] 20.6 [17.2, 23.9] 0.13 0.54 [0.46, 0.60] 1.34 [1.26, 1.42] 0.40

left out ( _p_ = 0 _._ 013–0 _._ 039). It is not statistically detectable
without runs that ended at the turn cap (14%, _p_ = 0 _._ 053),
when Fable 5, Opus 4.8, Sonnet 4.6, Sol, or Luna is left out
( _p_ = 0 _._ 050–0 _._ 34), when each model runs only in the two
harnesses that use the model provider’s native API format
(20%, _p_ = 0 _._ 11), or for Opus 5.5 alone, whose harnesses
differ on few tasks.

**Single-harness control check.** If our setup, rather than the
harnesses, produced these differences, separate sets of runs
of a single harness would show them too. Unmodified or
nearly unmodified Codex evaluates GPT-5.6 Sol and Luna
on the same 30 TB2 tasks across four sets of runs: the set
behind Section 4 (the only set with web search, in 171 of its
180 runs), the output cap’s paired control, and the preview

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**

_Table 16._ Harness tax under stricter and looser rules for _similar_ success rates across SWE-bench Lite, TB2, and TB4. Comparisons:

comparisons meeting the rule overall and per benchmark (SWE-bench Lite / TB2 / TB4). Largest gap: largest observed success-rate gap
among them (%). Detectable: statistically detectable cost ratios. Floor and ceiling: both pairs below 10% or both above 90%.

**Largest** **Harness tax** **Cost**

**Rule** **Comparisons** **gap** **median** **largest** **detectable**

90% interval within _±_ 10% (main text) 36 (15 / 11 / 10) 4.4 1.33 _×_ 5.09 _×_ 25
90% interval within _±_ 7.5% 21 (11 / 4 / 6) 2.2 1.34 _×_ 4.30 _×_ 16
90% interval within _±_ 5% 9 (5 / 0 / 4) 2.2 1.34 _×_ 4.30 _×_ 7
95% interval within _±_ 10% 27 (12 / 8 / 7) 4.4 1.37 _×_ 4.30 _×_ 21
_±_ 10%, after Holm correction 15 (9 / 0 / 6) 2.2 1.41 _×_ 4.30 _×_ 12
_±_ 10%, off the floor and ceiling 23 (9 / 11 / 3) 4.4 1.30 _×_ 5.09 _×_ 15
Gap not statistically detectable 70 (23 / 24 / 23) 14.3 1.36 _×_ 6.10 _×_ 49
Every comparison with costs 72 (24 / 24 / 24) 17.5 1.37 _×_ 6.10 _×_ 51

_Table 17._ Harness tax when both harnesses call the model in its provider’s native API format (Claude Code vs. Pi with Claude models,

and Codex vs. Pi with GPT-5.6), with no translation between formats. Success: success rates of the more expensive / cheaper harness.
Equivalent: _similar_ success rates within _±_ 10% (two one-sided tests). Cost ratio: more expensive divided by cheaper mean cost per run on
tasks where both runs have a recorded cost, with 95% task-bootstrap intervals. Same-pair null: the same ratio between two halves of one
pair’s runs.

**Benchmark** **Model** **More expensive / cheaper** **Success (%)** **Equivalent** **Cost ratio [95%]**

SWE-bench Lite Claude Fable 5 Claude Code / Pi 97.8 / 96.7 yes 2.00 _×_ [1.76, 2.33]
SWE-bench Lite Claude Opus 5.5 Claude Code / Pi 94.4 / 94.4 yes 1.63 _×_ [1.48, 1.84]
SWE-bench Lite Claude Opus 4.8 Claude Code / Pi 86.7 / 82.2 yes 2.06 _×_ [1.53, 3.05]
SWE-bench Lite Claude Sonnet 4.6 Pi / Claude Code 64.4 / 66.7 yes 1.02 _×_ [0.85, 1.16]
SWE-bench Lite Claude Haiku 4.5 Claude Code / Pi 52.2 / 60.0 no 1.14 _×_ [0.94, 1.36]
SWE-bench Lite GPT-5.6 Sol Codex / Pi 73.3 / 74.4 yes 1.27 _×_ [1.16, 1.41]
SWE-bench Lite GPT-5.6 Luna Codex / Pi 55.6 / 53.3 yes 1.18 _×_ [1.05, 1.31]
TB2 Claude Fable 5 Claude Code / Pi 75.6 / 71.1 no 1.63 _×_ [1.22, 2.19]
TB2 Claude Opus 5.5 Claude Code / Pi 78.9 / 78.9 yes 1.32 _×_ [1.21, 1.48]
TB2 Claude Opus 4.8 Claude Code / Pi 68.9 / 72.2 no 1.33 _×_ [1.07, 1.88]
TB2 Claude Sonnet 4.6 Claude Code / Pi 62.2 / 65.6 yes 1.20 _×_ [1.03, 1.44]
TB2 Claude Haiku 4.5 Claude Code / Pi 41.1 / 47.8 no 1.14 _×_ [0.96, 1.39]
TB2 GPT-5.6 Sol Codex / Pi 78.9 / 83.3 no 1.76 _×_ [1.45, 2.17]
TB2 GPT-5.6 Luna Codex / Pi 72.2 / 76.7 no 1.39 _×_ [1.07, 1.99]
TB4 Claude Fable 5 Claude Code / Pi 28.6 / 33.3 no 2.14 _×_ [1.38, 3.43]
TB4 Claude Opus 5.5 Pi / Claude Code 57.1 / 57.1 yes 1.00 _×_ [0.80, 1.25]
TB4 Claude Opus 4.8 Claude Code / Pi 20.6 / 11.1 no 1.31 _×_ [1.01, 1.77]
TB4 Claude Sonnet 4.6 Pi / Claude Code 3.2 / 3.2 yes 1.72 _×_ [1.06, 2.72]
TB4 Claude Haiku 4.5 Pi / Claude Code 0.0 / 0.0 yes 1.07 _×_ [0.85, 1.36]
TB4 GPT-5.6 Sol Codex / Pi 38.1 / 41.3 no 1.58 _×_ [1.24, 1.95]
TB4 GPT-5.6 Luna Codex / Pi 9.5 / 7.9 yes 1.55 _×_ [1.18, 1.97]
TB-Science Claude Fable 5 Claude Code / Pi 14.3 / 25.7 no 1.04 _×_ [0.87, 1.25]
TB-Science Claude Opus 5.5 Claude Code / Pi 64.3 / 54.3 no 1.03 _×_ [0.84, 1.28]
TB-Science Claude Opus 4.8 Pi / Claude Code 10.0 / 5.7 no 1.44 _×_ [1.11, 1.84]
TB-Science GPT-5.6 Sol Codex / Pi 17.1 / 20.0 no 2.43 _×_ [1.65, 3.41]
TB-Science GPT-5.6 Luna Codex / Pi 4.3 / 4.3 yes 2.60 _×_ [1.83, 3.53]

Median over the 13 comparisons with equivalent success 1.32 _×_
Same-pair null, two runs of one pair (144 splits): median; 95th percentile 1.08 _×_ ; 1.26 _×_
Same-pair null scaled to three runs per task: median; 95th percentile 1.05 _×_ ; 1.14 _×_

**HarnessTax:** **How Much Does the Harness Matter for Coding Agents?**

_Table 18._ How often each pair lies on the cost–success frontier when tasks are redrawn (% of 10,000 draws). Bold: on the observed

frontier (Figure 2). Sonnet 4.6 and Haiku 4.5 are not evaluated on TB-Science (–). Last two rows: how often at least one of the harness’s
non-Luna pairs lies on the frontier (% of draws), and the mean number of its pairs on the frontier.

**SWE-bench Lite** **TB2** **TB4** **TB-Science**

**Claude**

**Code** **Codex** **Pi**

**Claude**

**Code** **Codex** **Pi**

**Claude**

**Code** **Codex** **Pi**

**Model**

**Claude**

**Code** **Codex** **Pi**

Claude Fable 5 **33** 38 34 0 0 0 0 _<_ 1 3 0 0 0
Claude Opus 5.5 0 **92** **57** 0 **87** **46** **74** **54** 72 **97** 26 **62**
Claude Opus 4.8 0 3 _<_ 1 0 1 0 0 0 0 _<_ 1 0 0
Claude Sonnet 4.6 0 0 0 0 0 _<_ 1 _<_ 1 0 0 - - Claude Haiku 4.5 0 0 0 0 0 0 0 7 _<_ 1 - - GPT-5.6 Sol 0 0 0 1 _<_ 1 25 0 22 _>_ **99** 0 18 _>_ **99**
GPT-5.6 Luna 25 **78** _>_ **99** 22 17 _>_ **99** **63** **56** _>_ **99** 27 37 **100**
Kimi K3 0 0 0 _<_ 1 0 4 10 _<_ 1 _<_ 1 1 1 _<_ 1

Any pair but its Luna
pair on the frontier

33 95 73 1 87 72 76 66 _>_ 99 97 40 _>_ 99

Pairs on the frontier (mean) 0.6 2.1 1.9 0.2 1.0 1.7 1.5 1.4 2.8 1.2 0.8 2.6

_Table 19._ Published success rates (%) compared with ours. Published: for TB4 and TB-Science, the leaderboard value for the same model
