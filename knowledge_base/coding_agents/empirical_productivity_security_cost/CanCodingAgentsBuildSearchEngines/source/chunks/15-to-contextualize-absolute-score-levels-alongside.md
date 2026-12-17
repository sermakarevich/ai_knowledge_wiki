# To contextualize absolute score levels alongside

To contextualize absolute score levels alongside rank stability, Table 9 decomposes performance across the four
scoring regimes in Table 6: 18 standalone tasks scored directly by unrescaled metrics, 13 piecewise milestone
tasks ( _ϕa,b_ ), 10 zero-at-reference normalized-gain tasks, and 6 quality-gated tasks (the five efficiency tasks
plus one relevance-gated quality task, instruction-following-embedding). Two findings anchor interpretation
of the overall leaderboard. First, on the 18 unrescaled standalone tasks, Claude Fable 5.2 averages 53.8 and
open-weight configurations range from 18.7 to 35.4 (mean 24.0). These scores closely track their 47-task
averages (52.7 and 15.3–27.6) and confirm that modest absolute levels are not artifacts of _ϕa,b_ or normalizedgain compression. Second, across the 26 tasks whose formulas embed an explicit reference anchor (the 13 _ϕa,b_
tasks, 10 normalized-gain tasks, rust-bm25-search, sparse-retrieval-pruning, and training-error-tracing),
matching each task’s embedded anchor averages 11.7 points. All five leading proprietary configurations exceed
these reference anchors on 88.5%–100.0% of tasks (mean 43.1, with Claude Fable 5.2 at 26/26 and mean 50.8),
whereas the eight open-weight models do so on 42.3%–69.2% (group mean 50.5%, score 18.5) and GPT-6
Luna averages 10.2 (10/26).

31

**Table 9** Score@1 (%) breakdown across the four scoring regimes in Table 6 and performance against formula-embedded
reference anchors across the 26 anchored tasks (13 _ϕa,b_ tasks, 10 zero-at-reference gain tasks, rust-bm25-search, sparseretrieval-pruning, and training-error-tracing). The top row shows the score obtained by matching each embedded
anchor (18.1 on _ϕa,b_, 0.0 on Gain, and 11.7 across all 26 anchored tasks), and Beat Ref. counts trials strictly exceeding
each task’s anchor score. Bold marks the highest score among the 14 configurations in each column.

**Model** **All (47)** **Raw (18)** _ϕa,b_ **(13)** **Gain (10)** **Gated (6)** **Ref. Mean (26)** **Beat Ref. (/26)**

_Formula_ _Reference_ _Anchor_ - - _18.1_ _0.0_ - _11.7_ _0/26_ _(0.0%)_

_Proprietary_ _Models_ _(6)_
Claude Fable 5.2 **52.7** **53.8** **50.7** **39.9** 75.4 **50.8** **26/26 (100.0%)**
Claude Opus 5.5 48.4 46.8 42.5 32.0 **93.3** 43.8 25/26 (96.2%)
GPT-6.1 Sol 46.4 52.1 45.0 39.6 43.9 41.4 25/26 (96.2%)
GPT-6 Astra 45.9 48.8 45.6 38.4 50.7 40.9 23/26 (88.5%)
GPT-6.1 Terra 42.5 47.0 35.3 38.1 52.1 38.6 24/26 (92.3%)
GPT-6 Luna 13.1 13.9 14.4 7.8 16.7 10.2 10/26 (38.5%)
_Proprietary_ _Mean_ _41.5_ _43.7_ _38.9_ _32.6_ _55.3_ _37.6_ _22.2/26_ _(85.3%)_

_Open-Weight_ _Models_ _(8)_

DeepSeek V4.1 Flash 1017 27.6 35.4 20.0 21.6 30.6 23.3 15/26 (57.7%)
Kimi K3.1 Pro 26.6 30.3 28.5 18.9 24.2 24.0 14/26 (53.8%)
Kimi K3 25.4 23.4 23.4 23.1 39.5 25.5 18/26 (69.2%)
Step 5 Preview 19.5 19.2 17.0 20.3 24.3 17.9 12/26 (46.2%)
MiMo-V2.6-Pro 18.6 25.3 17.7 13.9 8.5 14.2 12/26 (46.2%)
GLM 5.3 18.4 19.4 12.7 21.1 23.1 14.5 11/26 (42.3%)
GLM 5.3 Flash 16.4 18.7 14.9 15.4 14.2 14.8 12/26 (46.2%)
MiMo-V2.6-Flash 15.3 20.1 14.9 16.2 0.0 13.7 11/26 (42.3%)
_Open-Weight_ _Mean_ _21.0_ _24.0_ _18.6_ _18.8_ _20.5_ _18.5_ _13.1/26_ _(50.5%)_

**C.5** **Statistical Uncertainty and Paired Significance Testing**

Because each configuration completes one formal run per task under a 1–6 hour development time budget
(Section 3.2), we quantify leaderboard uncertainty at the task level following paired evaluation practice (Miller,

2024). For each configuration’s overall Score@1 in Table 1, we draw 10,000 bootstrap resamples with
replacement across the 47 tasks and report the percentile 95% confidence interval. This interval captures
combined uncertainty from cross-task sampling and single-run observation variance without isolating Stage 1
run-to-run variance on an individual task.

Unpaired confidence intervals overlap substantially because task difficulty varies widely across the 47 workloads.
Since every configuration is evaluated on the exact same 47 tasks, paired comparisons over per-task score
differences _di_ = _sA,i_ _−_ _sB,i_ remove shared task-difficulty variance. For all 91 model pairs among the 14
configurations, we compute paired bootstrap 95% confidence intervals (10,000 shared task resamples) and
unadjusted two-sided paired sign-flip permutation _p_ -values (100,000 draws). Table 10 presents the full
pairwise difference and significance matrix, and Table 11 details key within-tier and cross-tier boundary
comparisons. The results reveal three cleanly separated performance tiers: every top-five proprietary
configuration outperforms every open-weight model and GPT-6 Luna at _p_ _<_ 0 _._ 001 across all 45 pairs
(maximum _p_ = 4 _._ 0 _×_ 10 _[−]_ [4] ), and all 45 comparisons remain significant under a conservative Bonferroni

threshold of _α/_ 91 = 5 _._ 5 _×_ 10 _[−]_ [4] at _α_ = 0 _._ 05. Each of the top three open-weight models outperforms all six
lower-ranked configurations at unadjusted _p <_ 0 _._ 05 across all 18 pairs (maximum _p_ = 0 _._ 032). Within each
tier, small margins of 1–4 points remain statistically indistinguishable under paired testing.

32

**Table 10** Upper-triangular matrix of paired Score@1 differences (row minus column, in percentage points) across all 14
configurations on the 47 Search-Engine Bench tasks. Significance stars denote unadjusted two-sided paired sign-flip
permutation tests over 100,000 draws ( _[∗]_ _p <_ 0 _._ 05, _[∗∗]_ _p <_ 0 _._ 01, _[∗∗∗]_ _p <_ 0 _._ 001). Column numbers correspond to the ranked
model IDs on the left.

**#** **Model** **2** **3** **4** **5** **6** **7** **8** **9** **10** **11** **12** **13** **14**

1 Claude Fable 5.2 4.3 6.3 _[∗]_ 6.8 10.2 _[∗∗∗]_ 25.1 _[∗∗∗]_ 26.1 _[∗∗∗]_ 27.4 _[∗∗∗]_ 33.3 _[∗∗∗]_ 34.1 _[∗∗∗]_ 34.4 _[∗∗∗]_ 36.4 _[∗∗∗]_ 37.5 _[∗∗∗]_ 39.6 _[∗∗∗]_

2 Claude Opus 5.5 - 2.0 2.5 5.9 20.8 _[∗∗∗]_ 21.8 _[∗∗∗]_ 23.0 _[∗∗∗]_ 28.9 _[∗∗∗]_ 29.8 _[∗∗∗]_ 30.1 _[∗∗∗]_ 32.1 _[∗∗∗]_ 33.1 _[∗∗∗]_ 35.3 _[∗∗∗]_

3 GPT-6.1 Sol - - 0.5 3.9 18.8 _[∗∗∗]_ 19.8 _[∗∗∗]_ 21.1 _[∗∗∗]_ 27.0 _[∗∗∗]_ 27.8 _[∗∗∗]_ 28.1 _[∗∗∗]_ 30.1 _[∗∗∗]_ 31.2 _[∗∗∗]_ 33.3 _[∗∗∗]_

4 GPT-6 Astra - - - 3.4 18.3 _[∗∗∗]_ 19.3 _[∗∗∗]_ 20.6 _[∗∗∗]_ 26.5 _[∗∗∗]_ 27.3 _[∗∗∗]_ 27.6 _[∗∗∗]_ 29.6 _[∗∗∗]_ 30.7 _[∗∗∗]_ 32.8 _[∗∗∗]_

5 GPT-6.1 Terra - - - - 14.9 _[∗∗∗]_ 15.9 _[∗∗∗]_ 17.2 _[∗∗∗]_ 23.1 _[∗∗∗]_ 23.9 _[∗∗∗]_ 24.2 _[∗∗∗]_ 26.2 _[∗∗∗]_ 27.3 _[∗∗∗]_ 29.4 _[∗∗∗]_

6 DeepSeek V4.1 Flash 1017 - - - - - 1.0 2.2 8.1 _[∗]_ 9.0 _[∗]_ 9.2 _[∗]_ 11.2 _[∗∗]_ 12.3 _[∗∗∗]_ 14.5 _[∗∗∗]_

7 Kimi K3.1 Pro - - - - - - 1.2 7.1 _[∗∗]_ 8.0 _[∗∗]_ 8.2 _[∗]_ 10.2 _[∗∗∗]_ 11.3 _[∗∗∗]_ 13.5 _[∗∗∗]_

8 Kimi K3 - - - - - - - 5.9 _[∗]_ 6.7 _[∗]_ 7.0 _[∗]_ 9.0 _[∗∗∗]_ 10.1 _[∗∗]_ 12.3 _[∗∗∗]_

9 Step 5 Preview - - - - - - - - 0.8 1.1 3.1 4.2 6.4 _[∗]_

10 MiMo-V2.6-Pro - - - - - - - - - 0.3 2.3 3.4 5.5
11 GLM 5.3 - - - - - - - - - - 2.0 3.1 5.3
12 GLM 5.3 Flash - - - - - - - - - - - 1.1 3.3
13 MiMo-V2.6-Flash - - - - - - - - - - - - 2.2
14 GPT-6 Luna - - - - - - - - - - - - 

**Table 11** Representative paired comparisons across within-tier and cross-tier boundaries on all 47 tasks. ∆ gives the
mean per-task difference ( _A −_ _B_ ), Paired SE is the standard error of per-task differences, Paired 95% CI uses 10,000
bootstrap resamples, and _p_ is from an unadjusted two-sided paired sign-flip permutation test (100,000 draws).

**Comparison (** _A_ **vs.** _B_ **)** ∆ **(pts)** **Paired SE** **Paired 95% CI** _p_ **-value**

Claude Fable 5.2 vs. Claude Opus 5.5 +4 _._ 3 3.16 [ _−_ 2 _._ 3 _,_ +10 _._ 0] 0.187

Claude Fable 5.2 vs. GPT-6.1 Sol +6 _._ 3 3.08 [+0 _._ 6 _,_ +12 _._ 5] 0.042
Claude Fable 5.2 vs. GPT-6 Astra +6 _._ 8 3.63 [ _−_ 0 _._ 1 _,_ +14 _._ 1] 0.067

Claude Fable 5.2 vs. GPT-6.1 Terra +10 _._ 2 2.36 [+5 _._ 8 _,_ +14 _._ 9] _<_ 0 _._ 001
GPT-6.1 Sol vs. GPT-6 Astra +0 _._ 5 2.65 [ _−_ 4 _._ 8 _,_ +5 _._ 6] 0.855

GPT-6.1 Terra vs. DeepSeek V4.1 Flash 1017 +14 _._ 9 3.42 [+8 _._ 4 _,_ +21 _._ 7] _<_ 0 _._ 001
DeepSeek V4.1 Flash 1017 vs. Kimi K3.1 Pro +1 _._ 0 3.10 [ _−_ 4 _._ 8 _,_ +7 _._ 1] 0.754
DeepSeek V4.1 Flash 1017 vs. Kimi K3 +2 _._ 2 4.16 [ _−_ 5 _._ 7 _,_ +10 _._ 4] 0.602

Kimi K3 vs. Step 5 Preview +5 _._ 9 2.52 [+1 _._ 0 _,_ +10 _._ 7] 0.022

Step 5 Preview vs. GPT-6 Luna +6 _._ 4 3.08 [+0 _._ 7 _,_ +12 _._ 6] 0.039

**C.6** **Category-Level Breakdowns**

Complementing the analysis in Section 4.2, Tables 12 and 13 report complete 14-model Score@1 breakdowns
across all taxonomy dimensions, design axes, and provenance splits.

Across the full 14-model cohort, three quantitative patterns stand out. First, although GPT-6 Luna (13.1
overall) lowers the proprietary group mean, proprietary configurations maintain a wide lead across pipeline
and data categories (+15.8 to +29.0 points) except on Model Training (+7.2) and Code (+3.0), where even
weaker models achieve competitive scores (for instance, GPT-6 Luna reaches 29.1 on Model Training versus
9.4 on Core Search Pipeline). Second, the +43.4-point group gap on quality-gated efficiency tasks (57.5
versus 14.1) reflects a bimodal outcome distribution: Claude Opus 5.5 (91.9) and Claude Fable 5.2 (90.5)
clear both gates reliably, GPT-6.1 Terra (62.5), GPT-6.1 Sol (52.7), and GPT-6 Astra (47.5) lose credit
on partial gate failures, and three configurations (GPT-6 Luna, MiMo-V2.6-Pro, and MiMo-V2.6-Flash)
score 0.0 across all five tasks. Third, while all 14 configurations score lower on baseline-improvement tasks
than on from-scratch tasks (proprietary mean 35.3 versus 43.2 and open-weight mean 15.9 versus 22.3), the
proprietary–open-weight margin remains tightly bounded between +19.4 and +21.5 points across starting
point, network policy, compute environment, and task provenance.

33

**Table 12** Full 14-model Score@1 (%) breakdown across the three search-stack stages and six primary data types (all 23
GPU tasks run on an identical single NVIDIA A100-SXM4 40GB GPU). Bold marks the highest score in each column.

**All** **Search-Stack Stage** **Data Type**

**Model** **(47)** **Pipe. (31)** **Train (8)** **RAG (8)** **Text (19)** **LDoc (8)** **Vec (6)** **MM (6)** **Struct (5)** **Code (3)**

_Proprietary_ _Models_ _(6)_
Claude Fable 5.2 **52.7** **56.0** 39.0 **53.9** **57.0** 52.4 52.4 **53.5** 45.6 **37.9**
Claude Opus 5.5 48.4 49.2 **43.0** 50.8 55.3 **53.2** 51.5 47.8 21.9 31.2
GPT-6.1 Sol 46.4 50.2 33.2 44.8 47.3 40.4 **55.6** 49.6 **46.0** 33.1
GPT-6 Astra 45.9 46.2 37.6 53.2 49.4 49.5 53.8 47.4 25.7 29.7
GPT-6.1 Terra 42.5 44.1 33.9 45.2 42.6 45.5 53.9 40.9 33.3 30.0
GPT-6 Luna 13.1 9.4 29.1 11.4 12.9 16.6 6.8 14.5 15.5 11.2
_Proprietary_ _Mean_ _41.5_ _42.5_ _36.0_ _43.2_ _44.1_ _42.9_ _45.7_ _42.3_ _31.3_ _28.8_

_Open-Weight_ _Models_ _(8)_

DeepSeek V4.1 Flash 1017 27.6 27.0 24.9 32.5 26.3 34.5 30.6 22.4 22.4 30.2
Kimi K3.1 Pro 26.6 22.4 33.4 35.9 28.2 31.4 19.4 33.7 13.3 26.4
Kimi K3 25.4 20.4 41.9 28.2 28.4 30.8 16.0 23.2 16.2 30.2
Step 5 Preview 19.5 16.6 30.9 19.1 21.7 20.4 23.4 17.5 5.6 22.2
MiMo-V2.6-Pro 18.6 17.5 24.7 16.9 18.1 21.4 6.2 21.3 22.8 27.0
GLM 5.3 18.4 14.8 28.1 22.4 21.7 20.6 20.1 4.0 18.0 17.3
GLM 5.3 Flash 16.4 13.2 30.0 15.0 18.6 17.2 8.9 14.5 10.7 27.7
MiMo-V2.6-Flash 15.3 13.2 16.7 22.0 11.8 25.0 9.2 14.7 14.7 25.8
_Open-Weight_ _Mean_ _21.0_ _18.1_ _28.8_ _24.0_ _21.9_ _25.2_ _16.7_ _18.9_ _15.5_ _25.8_

**Gap (** ∆ **, Prop.** _−_ **Open)** **+20.5** **+24.4** **+7.2** **+19.2** **+22.2** **+17.7** **+29.0** **+23.4** **+15.8** **+3.0**

**Table 13** Full 14-model Score@1 (%) breakdown across starting point, optimization objective, network policy, compute
environment, and task provenance. Bold marks the highest score in each column.

**Starting Point** **Objective** **Network** **Compute** **Provenance**

**Model** **Scratch (37)** **Base. (10)** **Qual. (42)** **Eff. (5)** **API (26)** **Off. (21)** **CPU (24)** **GPU (23)** **Res. (32)** **Exp. (15)**
