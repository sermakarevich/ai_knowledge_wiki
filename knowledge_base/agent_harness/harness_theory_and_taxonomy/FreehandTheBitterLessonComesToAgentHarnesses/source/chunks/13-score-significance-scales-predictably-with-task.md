# **Score significance scales predictably with task-set

**Score significance scales predictably with task-set size.** Across the full 42-comparison family,
25/42 comparisons reach unadjusted _p <_ 0 _._ 05, 18/42 have two-level bootstrap 95% CIs strictly
excluding zero, and 9/42 survive strict 42-test Holm–Bonferroni correction (10/42 under Wilcoxon
signed-rank with 42-test Holm). Within the primary family of 11 first-party comparisons, 7/11 reach
unadjusted _p <_ 0 _._ 05 and 4/11 survive 11-test Holm correction (OSWorld 2.1 Astra _p_ Holm _,_ 11 = 0 _._ 010
and Opus 0 _._ 026; AutomationBench Astra 0 _._ 001 and Opus _<_ 0 _._ 001, with ALE Opus at 0 _._ 052).
Statistical power tracks task count closely: the mean half-width of the score 95% CI shrinks
from 9.1 pp on TB-Science ( _N_ = 70) and 7.3 pp on Terminal-Bench 4 ( _N_ = 63) to 5.1 pp on
OSWorld 2.1 ( _N_ = 108), 3.9 pp on ALE ( _N_ = 105), and 2.5 pp on AutomationBench ( _N_ = 600).
Consequently, on the three larger benchmarks ( _N_ _≥_ 105), Freehand’s score lead over heavy
first-party and open-source harnesses (Codex, Claude Code, OpenCode, DeepSeek Harness) is
individually significant in nearly every setting, whereas 63–70 binary tasks over 3–5 rounds lack
power to resolve 2–6 pp differences individually.

**DeepSeek** **Harness** **pairwise** **results.** Across its 10 frontier settings, Freehand outscores
DeepSeek Harness in all 10/10 (+2 _._ 4 to +11 _._ 0 pp), with 6/10 individually significant at _p <_ 0 _._ 05—
Terminal-Bench 4 Astra (+6.0 pp, _p_ = 0 _._ 042), TB-Science Astra (+11.0 pp, _p_ = 0 _._ 034), ALE Astra
(+7.2 pp, _p <_ 0 _._ 001, _p_ Holm = 0 _._ 004), OSWorld 2.1 Astra (+9.4 pp, _p_ = 0 _._ 003), AutomationBench

Astra (+5.7 pp, _p_ _<_ 0 _._ 001, _p_ Holm _<_ 0 _._ 001), and AutomationBench Opus (+3.7 pp, _p_ = 0 _._ 002).
Cost savings over DeepSeek Harness are decisive in every setting: all 10/10 reach _p_ cost _≤_ 0 _._ 011
(9/10 surviving full 42-test Holm at _p_ Holm _≤_ 0 _._ 005, and 10/10 passing Wilcoxon at _p_ Wilc _≤_ 0 _._ 0007),

cutting per-task cost by 75%–86% on the four long-horizon GPT-6-astra benchmarks ( _R_ = 0 _._ 14–
0 _._ 25) and 72% on OSWorld 2.1 Opus ( _R_ = 0 _._ 28).

**Broad-based** **cost** **savings** **and** **runtime** **profile.** Cost reductions are overwhelming across
the entire table: 38/42 comparisons reach unadjusted _p_ cost _<_ 0 _._ 05 and 33/42 survive full 42test Holm correction on mean differences (including 10/11 first-party comparisons). Because a
handful of ultra-long scientific tasks inflate mean-cost variance on TB-Science GPT-6-astra (where

27

permutation mean tests yield _p_ cost = 0 _._ 197 vs. Codex), the rank-based Wilcoxon signed-rank
test provides an essential check: 41 of 42 comparisons survive full 42-test Holm correction under
Wilcoxon ( _p_ Wilc _<_ 0 _._ 0001 in all 11/11 first-party comparisons), confirming that Freehand lowers

cost on the vast majority of individual tasks rather than merely on outliers. Normalized runtime is
fastest on average for Freehand (31.7 min across the 10 Astra/Opus settings, 13.0% faster than
Pi at _p <_ 0 _._ 001 and 9.8% faster than DeepSeek Harness), with large speedups on OSWorld 2.1,
Terminal-Bench 4, ALE, and AutomationBench, while running longer than Codex on TB-Science
GPT-6-astra (+23 _._ 5 min, _p <_ 0 _._ 001), where Codex frequently terminates earlier with lower pass
rates.

**Table 12** Complete task-level paired significance tests for all 42 **Freehand** -versus-baseline comparisons
in Table 2. _[†]_ First-party harness. ∆: Freehand minus baseline score (pp); 95% CI via two-level cluster
bootstrap (20 _,_ 000 replicates); _p_ : two-sided paired sign-flip permutation (50 _,_ 000 replicates); _p_ Holm: Holm–
Bonferroni adjusted over all 42 score comparisons (bold indicates _p_ Holm _<_ 0 _._ 05). W/T/L: tasks where
Freehand’s round-averaged score is higher/equal/lower. Cost _R_ = ¯ _c_ _[F]_ _/c_ ¯ _[B]_ ( _<_ 1: Freehand cheaper; bold
indicates Holm-adjusted _p_ cost _<_ 0 _._ 05 over all 42 cost tests); _p_ cost _/p_ Wilc reports sign-flip permutation and
Wilcoxon signed-rank _p_ -values on task cost differences. ∆ _t_ : normalized net runtime difference in minutes
(Appendix H; bold indicates Freehand faster with _p <_ 0 _._ 05; _[‡]_ cell-level aligned difference, raw task-level

_p <_ 0 _._ 001).

Benchmark Model Baseline ∆(pp) 95% CI _p_ _p_ Holm W/T/L Cost _R_ 95% CI _p_ cost _/p_ Wilc ∆ _t_ ( _p_ )

Codex _[†]_ +2.5 [ _−_ 3.8, +8.9] 0.414 1.00 13/45/5 0.54 [0.41, 0.68] _<_ 0.001 / _<_ 0.001 _−_ 0.2 (0.822)
OpenCode +2.9 [ _−_ 3.5, +9.5] 0.390 1.00 12/44/7 0.63 [0.55, 0.71] _<_ 0.001 / _<_ 0.001 _−_ 2.4 (0.009)
mini-swe-agent +3.5 [ _−_ 3.5, +10.5] 0.312 1.00 14/40/9 0.77 [0.56, 1.00] 0.046 / _<_ 0.001 _−_ 0.4 (0.730)
Pi +6.0 [ _−_ 1.6, +14.0] 0.113 1.00 15/41/7 0.82 [0.73, 0.94] _<_ 0.001 / _<_ 0.001 _−_ 0.6 (0.561)
DeepSeek Harness +6.0 [0.0, +12.7] 0.042 0.834 16/40/7 0.20 [0.17, 0.23] _<_ 0.001 / _<_ 0.001 _−_ 14.5 ( _<_ 0.001)

Claude Code _[†]_ +7.0 [ _−_ 1.0, +14.9] 0.060 1.00 20/34/9 0.69 [0.61, 0.78] _<_ 0.001 / _<_ 0.001 _−_ 4.3 (0.037)
OpenCode +13.0 [+4.8, +21.9] 0.001 0.047 21/36/6 0.77 [0.62, 0.97] 0.030 / 0.014 _−_ 3.8 (0.479)
Pi +4.8 [ _−_ 1.9, +11.7] 0.100 1.00 17/37/9 0.65 [0.53, 0.79] _<_ 0.001 / _<_ 0.001 _−_ 7.8 (0.037)
DeepSeek Harness +4.4 [ _−_ 3.2, +12.1] 0.205 1.00 20/34/9 0.82 [0.71, 0.97] 0.011 / 0.001 +4.2 (0.133)

Terminal-Bench 4
( _N_ = 63)

TB-Science
( _N_ = 70)

Agents’ Last Exam
( _N_ = 105)

OSWorld 2.1
( _N_ = 108)

AutomationBench
( _N_ = 600)

GPT-6-astra

Claude Opus 5.5

GPT-6-astra

Claude Opus 5.5

GPT-6-astra

Claude Opus 5.5

GPT-6-astra

Claude Opus 5.5

GPT-6-astra

Claude Opus 5.5

Gemini 4 Carbon [Gemini] [CLI] _[†]_ +7.6 [ _−_ 0.6, +16.2] 0.047 0.856 22/28/13 0.64 [0.56, 0.75] _<_ 0.001 / _<_ 0.001 +0.7 (0.905)

Codex _[†]_ +5.7 [ _−_ 2.9, +14.3] 0.142 1.00 20/41/9 0.66 [0.38, 1.25] 0.197 / _<_ 0.001 +23.5 ( _<_ 0.001)
OpenCode +2.9 [ _−_ 5.2, +11.0] 0.446 1.00 15/45/10 0.86 [0.52, 1.51] 0.731 / _<_ 0.001 +11.1 (0.039)
Pi +1.0 [ _−_ 7.1, +9.0] 0.883 1.00 15/42/13 0.92 [0.60, 1.48] 0.888 / _<_ 0.001 +11.5 (0.016)
DeepSeek Harness +11.0 [0.0, +21.9] 0.034 0.737 24/36/10 0.14 [0.09, 0.24] _<_ 0.001 / _<_ 0.001 _−_ 9.4 (0.300)

Claude Code _[†]_ +1.0 [ _−_ 8.1, +10.0] 0.891 1.00 15/40/15 0.63 [0.52, 0.77] _<_ 0.001 / _<_ 0.001 _−_ 3.2 (0.681)
OpenCode +15.7 [+6.2, +25.2] _<_ 0.001 0.010 28/35/7 0.86 [0.68, 1.14] 0.258 / 0.075 +14.3 (0.105)
Pi +8.1 [ _−_ 0.5, +16.7] 0.018 0.450 21/43/6 0.74 [0.62, 0.89] _<_ 0.001 / _<_ 0.001 _−_ 34.2 (0.001)
DeepSeek Harness +5.7 [ _−_ 3.8, +15.2] 0.170 1.00 21/35/14 0.67 [0.54, 0.84] _<_ 0.001 / _<_ 0.001 +19.3 (0.010)

Codex _[†]_ +3.9 [0.0, +8.2] 0.045 0.856 32/58/15 0.44 [0.34, 0.58] _<_ 0.001 / _<_ 0.001 +1.0 (0.307)
OpenCode +3.9 [+0.5, +7.7] 0.016 0.421 29/57/19 0.55 [0.47, 0.66] _<_ 0.001 / _<_ 0.001 _−_ 3.6 ( _<_ 0.001)
Pi +1.0 [ _−_ 1.7, +3.9] 0.469 1.00 23/64/18 0.75 [0.66, 0.86] _<_ 0.001 / _<_ 0.001 _−_ 0.5 (0.623)
DeepSeek Harness +7.2 [+3.0, +12.0] _<_ 0.001 0.004 32/57/16 0.25 [0.22, 0.29] _<_ 0.001 / _<_ 0.001 _−_ 3.3 (0.021)

Claude Code _[†]_ +4.2 [+0.5, +8.2] 0.007 0.200 34/53/18 0.52 [0.44, 0.67] _<_ 0.001 / _<_ 0.001 _−_ 5.5 ( _<_ 0.001)
OpenCode +2.7 [ _−_ 0.7, +6.4] 0.039 0.827 30/55/20 0.75 [0.61, 0.89] _<_ 0.001 / _<_ 0.001 _−_ 2.4 (0.176)
Pi +4.4 [+0.7, +8.2] 0.002 0.077 38/52/15 0.82 [0.69, 0.95] _<_ 0.001 / _<_ 0.001 _−_ 1.5 (0.321)
DeepSeek Harness +2.6 [ _−_ 2.0, +7.3] 0.233 1.00 30/54/21 0.53 [0.42, 0.66] _<_ 0.001 / _<_ 0.001 _−_ 2.8 (0.149)

Codex _[†]_ +8.0 [+2.8, +13.5] 0.001 0.039 40/35/33 0.29 [0.21, 0.42] _<_ 0.001 / _<_ 0.001 _−_ 11.3 ( _<_ 0.001)
OpenCode +5.4 [+0.4, +10.7] 0.022 0.531 39/33/36 0.37 [0.28, 0.48] _<_ 0.001 / _<_ 0.001 _−_ 13.3 ( _<_ 0.001)
Pi +4.3 [ _−_ 0.3, +9.0] 0.032 0.727 44/32/32 0.53 [0.41, 0.68] _<_ 0.001 / _<_ 0.001 _−_ 8.1 ( _<_ 0.001)
DeepSeek Harness +9.4 [+3.0, +15.8] 0.003 0.089 47/34/27 0.22 [0.17, 0.27] _<_ 0.001 / _<_ 0.001 _−_ 15.4 ( _<_ 0.001)

Claude Code _[†]_ +5.2 [+1.1, +9.7] 0.003 0.095 42/38/28 0.47 [0.39, 0.56] _<_ 0.001 / _<_ 0.001 _−_ 12.7 ( _<_ 0.001)
OpenCode +9.2 [+4.2, +14.5] _<_ 0.001 0.002 48/39/21 0.77 [0.59, 1.05] 0.050 / _<_ 0.001 _−_ 1.7 (0.391)
Pi +7.2 [+1.9, +12.9] 0.006 0.166 45/34/29 0.75 [0.57, 1.03] 0.033 / _<_ 0.001 _−_ 6.2 (0.151)
DeepSeek Harness +2.4 [ _−_ 2.1, +7.1] 0.261 1.00 31/47/30 0.28 [0.16, 0.59] _<_ 0.001 / _<_ 0.001 _−_ 10.5 (0.003)

Codex _[†]_ +4.8 [+2.2, +7.2] _<_ 0.001 0.003 71/498/31 0.69 [0.67, 0.70] _<_ 0.001 / _<_ 0.001 _−_ 0.2 ( _<_ 0.001)
OpenCode +5.0 [+2.6, +7.4] _<_ 0.001 0.002 75/496/29 0.68 [0.66, 0.69] _<_ 0.001 / _<_ 0.001 _−_ 0.6 ( _<_ 0.001)
Pi +1.7 [ _−_ 0.5, +3.8] 0.087 1.00 54/509/37 0.95 [0.94, 0.97] _<_ 0.001 / _<_ 0.001 0.0 (0.950)
DeepSeek Harness +5.7 [+3.2, +8.2] _<_ 0.001 0.001 81/488/31 0.57 [0.55, 0.58] _<_ 0.001 / _<_ 0.001 _−_ 1.6 ( _<_ 0.001)

Claude Code _[†]_ +6.5 [+3.8, +9.3] _<_ 0.001 0.001 95/465/40 0.70 [0.69, 0.71] _<_ 0.001 / _<_ 0.001 _−_ 0.1 ( _<_ 0.001)
OpenCode +3.4 [+0.9, +5.9] 0.003 0.081 71/486/43 0.83 [0.82, 0.84] _<_ 0.001 / _<_ 0.001 _−_ 0.2 ( _<_ 0.001)
Pi +1.1 [ _−_ 1.3, +3.6] 0.364 1.00 60/495/45 0.93 [0.91, 0.94] _<_ 0.001 / _<_ 0.001 _−_ 0.1 ( _<_ 0.001)
DeepSeek Harness +3.7 [+1.1, +6.2] 0.002 0.062 70/491/39 0.79 [0.78, 0.80] _<_ 0.001 / _<_ 0.001 _−_ 0.4 ( _<_ 0.001)

**G.4** **Controlled Ablations and the Crutch-to-Cage Interaction Test**

Tables 13 and 14 extend the same paired framework to the controlled factor ablations (Table 7)
and the cross-scale _crutch-to-cage_ comparisons (Table 8).

**Controlled ablations (Table 13).** _(1) Removing context self-management (_ _`w/o`_ _`Self-Management`_ _):_
Score differences are near zero on both benchmarks ( _−_ 0 _._ 3 pp on TB4, _p_ = 1 _._ 00; +0 _._ 3 pp on ALE,
_p_ = 0 _._ 820). On ALE ( _N_ = 105), the 90% TOST bootstrap interval [ _−_ 2.0, +2.6] pp lies entirely

28

within the _±_ 3 pp equivalence margin, formally confirming score equivalence; on TB4 ( _N_ = 63),
the 90% interval [ _−_ 5.1, +4.4] pp is wider than _±_ 3 pp, so the data show no detectable difference
without formally certifying equivalence at _±_ 3 pp. Meanwhile, replacing self-management with
90% fixed compaction significantly increases per-task cost on ALE (1 _._ 18 _×_, _p <_ 0 _._ 001) and yields a
modest increase on TB4 (1 _._ 06 _×_, _p_ = 0 _._ 132). _(2)_ _Restoring_ _Codex’s_ _prompt_ _and_ _tools_ _(_ _`+Codex`_
_`Prompt+Tools`_ _):_ Cost jumps highly significantly on both benchmarks (1 _._ 52 _×_ on TB4 and 1 _._ 67 _×_
on ALE, both _p <_ 0 _._ 001). Accuracy drops significantly on ALE ( _−_ 3 _._ 8 pp, 95% CI [ _−_ 7.6, _−_ 0.5],
_p_ = 0 _._ 016; Holm-adjusted over the 4 ablation score tests _p_ = 0 _._ 064) and trends in the same
direction on TB4 ( _−_ 2 _._ 5 pp, _p_ = 0 _._ 428, underpowered at _N_ = 63).

**Lower-tier** **models** **and** **direct** **Crutch-to-Cage** **interaction** **tests** **(Table** **14).** On TerminalBench 4 ( _N_ = 63, 5 rounds), first-party harnesses outscore Freehand on every lower-tier model:
Claude Code leads by +6.7 pp on Claude Sonnet 5.5 (Freehand _−_ 6 _._ 7 pp, _p_ = 0 _._ 024; Holmadjusted over the two registered lower-tier pairs _p_ = 0 _._ 047), Codex leads by +5.7 pp on GPT-6 Sol
(Freehand _−_ 5 _._ 7 pp, _p_ = 0 _._ 057, paired _t_ -test _p_ = 0 _._ 043, while Freehand remains 58% cheaper

at _R_ = 0 _._ 42, _p_ _<_ 0 _._ 001), and on self-hosted DeepSeek V4.1 Flash DeepSeek Harness leads by
+5.1 pp across 5 rounds (28.9% vs. 23.8%, Table 8).

Crucially, testing the _crutch-to-cage_ hypothesis directly via the paired capability _×_ harness DiD
interaction on the identical 63 Terminal-Bench 4 tasks (Table 14) confirms that the reversal is
statistically significant rather than a chance fluctuation:

 - Claude family (Sonnet 5.5 _→_ Opus 5.5, Claude Code): Freehand’s gap flips from _−_ 6 _._ 7 pp to
+7 _._ 0 pp—a net reversal of +13.7 pp (95% CI [+4.1, +23.5] pp; sign-flip _p <_ 0 _._ 001, two-family
