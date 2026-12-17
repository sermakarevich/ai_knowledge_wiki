# **G Statistical Significance Analysis**

### **G Statistical Significance Analysis**

Every aggregate in Section 4 averages over 2–5 independent rounds per benchmark, so cross-round
standard deviations alone cannot separate genuine harness differences from task difficulty variation
and run-to-run stochasticity. This appendix provides a complete, task-level statistical analysis of

24

all 42 Freehand-versus-baseline comparisons in Table 2 (covering all 175 main-table evaluation
rounds, including all 10 DeepSeek Harness frontier settings), all controlled ablations in Table 7
(16 rounds), and the lower-tier and _crutch-to-cage_ capability-reversal comparisons in Table 8. No

round is added, dropped, or re-scored; every test operates directly on the identical verified per-task
records underlying the main tables.

**G.1** **Statistical Methodology**

**Unit of analysis and task-level pairing.** Within each model–benchmark setting, every harness is
evaluated on the exact same task set ( _N_ = 63, 70, 105, 108, and 600 tasks on Terminal-Bench 4,
TB-Science, Agents’ Last Exam, OSWorld 2.1, and AutomationBench, respectively). We treat
the task—never the individual `task` _×_ `round` trial—as the independent statistical unit. Pooling
_N × K_ repeated trials as independent observations would severely inflate effective sample size and
produce anti-conservative _p_ -values because repeated runs on the same task share task difficulty.
Conversely, pairing by task removes the dominant between-task variance that obscures round-level
summaries. Because rounds are independent repetitions per harness rather than paired seeds,
rounds are _not_ paired across harnesses.

**Effect sizes and hierarchical confidence intervals.** Let _y_ _[F]_

_ir_ _[F]_ [and] _[y]_ _ir_ _[B]_

**Effect sizes and hierarchical confidence intervals.** Let _yir_ [and] _[y]_ _ir_ [denote] [the] [official] [score] [(in]

percentage points, pp), per-task cost ($), or net runtime (minutes) of Freehand ( _F_ ) and a baseline
( _B_ ) on task _i ∈{_ 1 _, . . ., N_ _}_ in round _r_ . Letting _y_ ¯ _i_ _[F]_ [and] _[y]_ [¯] _i_ _[B]_ [be] [the] [within-task] [round] [averages] [and]

_di_ = _y_ ¯ _i_ _[F]_ _[−]_ _[y]_ [¯] _i_ _[B]_ [the] [paired] [task-level] [difference,] [the] [grand] [mean] [difference] [∆=] [1] ∑︁ _Ni_ =1 _[d][i]_ [coincides]

_i_ _[B]_ [the] [paired] [task-level] [difference,] [the] [grand] [mean] [difference] [∆=] _N_ [1]

_i_ _[F]_ _[−]_ _[y]_ [¯] _i_ _[B]_

_i_ _[F]_ [and] _[y]_ [¯] _i_ _[B]_

_N_

_di_ = _y_ ¯ _i_ _[−]_ _[y]_ [¯] _i_ [the] [paired] [task-level] [difference,] [the] [grand] [mean] [difference] [∆=] _N_ ∑︁ _i_ =1 _[d][i]_ [coincides]

exactly with the difference of means in Table 2. For strongly right-skewed per-task costs, we
additionally report the mean cost ratio _R_ = ¯ _c_ _[F]_ _/c_ ¯ _[B]_ ( _R <_ 1 indicates Freehand is cheaper). To
capture _both_ finite-task sampling uncertainty and LLM run-to-run stochasticity, we compute 95%
percentile confidence intervals via a two-level (hierarchical) paired cluster bootstrap ( _B_ = 20 _,_ 000
replicates; fixed seed `20261201` ): each replicate (i) resamples _N_ tasks with replacement, shared
across both harnesses, and (ii) within every drawn task, independently resamples each harness’s
rounds with replacement.

∑︁ _N_

**Hypothesis tests, multiplicity control, and robustness checks.** Primary two-sided _p_ -values
come from a task-level paired sign-flip permutation test on _di_ with 50 _,_ 000 random sign assignments,
_p_ = (1 + # _{|d_ [¯][(] _[b]_ [)] _| ≥|d_ [¯] obs _|}_ ) _/_ (50 _,_ 000 + 1). Under the null hypothesis that the two harnesses are
exchangeable on each task, this test is distribution-free and accommodates binary scores (TerminalBench 4, TB-Science, AutomationBench), continuous partial-credit scores (Agents’ Last Exam,
OSWorld 2.1), and heavy-tailed costs and runtimes in one unified framework. To control the
family-wise error rate (FWER) at _α_ = 0 _._ 05, we apply Holm–Bonferroni adjustment at two
transparent granularities: (i) across all 42 Freehand-versus-baseline comparisons in Table 2
( _p_ Holm, computed separately for score and cost), and (ii) across the primary family of 11 first-party

comparisons ( _p_ Holm _,_ 11). As rank-based and parametric sensitivity checks, we additionally compute
the two-sided Wilcoxon signed-rank test ( _p_ Wilc)—crucial for verifying that heavy-tailed cost
reductions hold broadly across tasks rather than being driven by isolated outliers—and the paired
_t_ -test ( _pt_ ).

**Stratified cross-benchmark aggregation and sensitivity.** Multi-setting claims in Section 4.2 are
tested via a stratified version of the same procedures: permutation signs are flipped independently
within each setting and combined into the cross-setting test statistic, and two-level bootstrap
replicates are drawn independently per setting and combined. We report both macro-averaged
aggregates (equal weight per setting, matching the +5 _._ 1 pp and 45% mean per-task cost reduction
in Section 4.2) and micro-averaged aggregates (weighted by task count _N_, giving higher weight
to larger suites). For cost, we report both the reduction in aggregate mean per-task cost
(1 _−c_ ¯ _[F]_ _[/][c]_ [¯] _[B]_ [, matching Section][ 4.2][) and the equal-weight mean of per-setting percentage reductions]

_[F]_ agg _[/][c]_ [¯] _[B]_

agg [, matching Section][ 4.2][) and the equal-weight mean of per-setting percentage reductions]

25

( [1]

( _S_ ∑︁ _s_ [(1] _[ −]_ _[R][s]_ [)).] [We] [further] [perform] [a] [leave-one-benchmark-out] [sensitivity] [analysis] [dropping] [each]

benchmark in turn, plus exact two-sided binomial sign tests on win counts.

_S_

∑︁

**Equivalence and capability-reversal interaction tests.** Because failing to reject a null difference
does not prove equality, where Section 5.2 notes unchanged accuracy upon removing context
self-management, we report 90% bootstrap intervals corresponding to two one-sided tests (TOST)
at _α_ = 0 _._ 05 against a _±_ 3 pp equivalence margin (comparable to Freehand’s cross-round SD). To
test the central _crutch-to-cage_ reversal directly—rather than comparing significance across tiers
informally—we compute the paired difference-in-differences (DiD) interaction on the identical 63
Terminal-Bench 4 tasks,

lower _,i_

frontier _,i_

(︁ _s_ ¯FH

FH

lower _,i_ _[−]_ _[s]_ [¯][FP]

_δi_ =

(︁ _s_ ¯FH

FH

frontier _,i_ _[−]_ _[s]_ [¯][FP]

)︁ _,_

)︁ _−_

and test _H_ 0 : E[ _δi_ ] = 0 via task-level sign-flip permutation, two-level cluster bootstrap, paired
_t_ -test, and Wilcoxon signed-rank test.

**Accounting** **note** **on** **baseline** **cost** **records.** All Freehand trials have complete token and
cost logs, whereas a subset of baseline trials (notably Gemini CLI on Terminal-Bench 4 and
6–10 Codex/Claude Code trials per round on ALE) have incomplete harness-reported usage that
represents a lower bound on true cost. Because omitted baseline tokens can only understate
baseline cost, all reported cost-reduction tests in Freehand’s favor are conservative with respect
to this limitation.

**G.2** **Cross-Benchmark Aggregate Significance and Robustness**

Table 10 summarizes the stratified cross-benchmark tests across all frontier settings. Relative to
first-party harnesses across all 11 settings, Freehand delivers a macro-averaged gain of +5.1 pp
(95% CI [+3.3, +7.0] pp, _p <_ 0 _._ 001; micro-averaged +5.4 pp, _p <_ 0 _._ 001) while cutting aggregate

mean per-task cost by 45.4% (95% CI [36.1%, 52.0%], _p <_ 0 _._ 001; equal-weight mean of per-setting
reductions 42.9%, [36.5%, 46.6%]). Freehand outperforms the first-party harness in all 11 of 11
settings on both score and cost (exact two-sided binomial sign test, _p_ = 0 _._ 00098 _<_ 0 _._ 001). Across
the 10 GPT-6-astra and Claude Opus 5.5 settings, Freehand likewise achieves highly significant
score gains and cost reductions against every third-party harness: +6.4 pp at 32.7% lower mean
cost vs. OpenCode ( _p <_ 0 _._ 001), +3.9 pp at 25.9% lower mean cost and 13.0% shorter normalized
runtime vs. Pi ( _p <_ 0 _._ 001), and +5.8 pp at 74.4% lower mean cost and 9.8% shorter normalized
runtime vs. DeepSeek Harness ( _p <_ 0 _._ 001 on score and cost, _p_ = 0 _._ 010 on runtime; equal-weight
mean per-setting cost reduction 55.4%, [51.0%, 57.8%]).

Most stringently, even when each of the 11 settings is matched adversarially against whichever
baseline achieved the highest score in that setting (Codex, DeepSeek Harness, Gemini CLI, Pi,
Claude Code, Pi, DeepSeek Harness, Pi, DeepSeek Harness, Pi, and Pi), Freehand maintains
a statistically significant lead of +2.7 pp (95% CI [+0.9, +4.5] pp, _p_ _<_ 0 _._ 001; micro-averaged
+1.9 pp, _p <_ 0 _._ 001) alongside a 36.9% reduction in mean cost ( _p <_ 0 _._ 001) and faster normalized

runtime ( _−_ 0 _._ 9 min macro). Table 11 further confirms via leave-one-benchmark-out analysis that
dropping any entire benchmark leaves the macro score advantage between +4.80 and +5.52 pp and
the mean cost reduction between 38.3% and 50.4% (all _p <_ 0 _._ 001), ruling out single-benchmark
dominance.

**G.3** **Complete Per-Setting Pairwise Comparisons**

Table 12 reports task-level paired tests for all 42 Freehand-versus-baseline comparisons in Table 2.
Freehand achieves a higher mean score in 42 of 42 comparisons (+1 _._ 0 to +15 _._ 7 pp) and a lower
mean cost in 42 of 42 comparisons ( _R_ = 0 _._ 14 to 0 _._ 95).

26

**Table** **10** Stratified cross-benchmark significance tests of aggregate frontier claims. Macro ∆weights
every setting equally (matching Section 4.2); Micro ∆weights settings by task count _N_ . Cost red. denotes
reduction in aggregate mean per-task cost 1 _−_ _c_ ¯ _[F]_ agg _[/][c]_ [¯] _[B]_ agg [(equal-weight] [averages] [of] [per-setting] [1] _[ −]_ _[R]_ [are]

42.9%, 43.6%, 29.4%, 21.5%, 55.4%, and 31.5%, respectively, all _p_ _<_ 0 _._ 001). CIs from stratified twolevel paired cluster bootstrap (20 _,_ 000 replicates); two-sided _p_ -values from stratified task-level sign-flip
permutation (50 _,_ 000 replicates). Macro ∆ _t_ uses normalized runtimes (Appendix H). _[∗]_ Adversarially selects
the highest-scoring baseline in each setting. _[‡]_ Includes cell-level aligned OSWorld 2.1 DeepSeek Harness
averages.

Freehand vs. Settings Macro ∆(pp) 95% CI _p_ Micro ∆( _p_ ) Cost red. 95% CI _p_ cost Macro ∆ _t_ ( _p_ )

First-party harness 11 +5.1 [+3.3, +7.0] _<_ 0.001 +5.4 ( _<_ 0.001) 45.4% [36.1%, 52.0%] _<_ 0.001 _−_ 1.2 (0.380)
First-party (Astra & Opus) 10 +4.9 [+3.0, +6.8] _<_ 0.001 +5.3 ( _<_ 0.001) 47.4% [36.3%, 55.0%] _<_ 0.001 _−_ 1.3 (0.299)
OpenCode 10 +6.4 [+4.5, +8.3] _<_ 0.001 +5.1 ( _<_ 0.001) 32.7% [19.8%, 41.5%] _<_ 0.001 _−_ 0.3 (0.839)
Pi 10 +3.9 [+2.1, +5.8] _<_ 0.001 +2.5 ( _<_ 0.001) 25.9% [13.1%, 34.4%] _<_ 0.001 _−_ 4.8 ( _<_ 0.001)
DeepSeek Harness 10 +5.8 [+3.7, +7.9] _<_ 0.001 +5.1 ( _<_ 0.001) 74.4% [69.3%, 78.4%] _<_ 0.001 _−_ 3.5 (0.010)

Strongest baseline per setting _[∗]_ 11 +2.7 [+0.9, +4.5] _<_ 0.001 +1.9 ( _<_ 0.001) 36.9% [26.4%, 45.5%] _<_ 0.001 _−_ 0.9 _[‡]_

**Table 11** Leave-one-benchmark-out sensitivity for **Freehand** vs. first-party harnesses (macro-averaged
over remaining settings). Both accuracy gains (+4.80 to +5.52 pp) and cost reductions (38.3%–50.4%
mean cost; 38.7%–45.6% avg-setting) remain highly significant ( _p <_ 0 _._ 001) regardless of which benchmark
is excluded.

Sensitivity subset Settings Macro ∆(pp) 95% CI _p_ Mean cost red. 95% CI Avg-setting red. _p_ cost

Excluding Terminal-Bench 4 8 +4.91 [+2.93, +6.90] _<_ 0.001 49.1% [35.8%, 57.8%] 44.9% _<_ 0.001
Excluding TB-Science 9 +5.52 [+3.74, +7.37] _<_ 0.001 50.4% [45.0%, 55.1%] 44.6% _<_ 0.001
Excluding Agents’ Last Exam 9 +5.36 [+3.15, +7.57] _<_ 0.001 44.7% [34.5%, 51.9%] 41.0% _<_ 0.001
Excluding OSWorld 2.1 9 +4.80 [+2.63, +6.95] _<_ 0.001 38.3% [26.1%, 46.6%] 38.7% _<_ 0.001
Excluding AutomationBench 9 +5.02 [+2.78, +7.29] _<_ 0.001 45.6% [36.2%, 52.3%] 45.6% _<_ 0.001
