# **5 Results**

### **5 Results**


**5.1** **Existence of Recursive Harness Improvement (RQ1)**


Recursive harness improvement requires the creator itself to become increasingly capable of producing

effective harness modifications. To examine whether this capability emerges, we evaluate successive creator

generations _𝐶_ 0 _, . . ., 𝐶_ 8 under identical conditions, measuring their harness-improvement capability on

meta-evaluation tasks held out from co-evolution.


**5.1.1** **Creator Capability Across Benchmarks**


**Evolved creators can outperform the initial creator, but their gains do not accumulate across generations.**

Table 1 shows that creator capability on the test split does not grow steadily with generation on any benchmark.

BrowseComp-Plus is the most favorable case: every evolved creator outperforms _𝐶_ 0, and _𝐶_ 8 attains the largest

search-call reduction and the highest evidence recall. Even here, however, accuracy does not accumulate:

_𝐶_ 1 already reaches the accuracy capability of _𝐶_ 8, and several intermediate creators fall back below it. On
DeepSearchQA, the adaptation-split gain in the _all answers correct_ rate never declines across generations, but

this progression does not appear on the test split, where no later creator surpasses the F1 capability of _𝐶_ 0. On

WideSearch, test-split Item-F1 and Row-F1 fluctuate without a clear upward trend, and success-rate capability


declines in later generations. Notably, _𝐶_ 8 still scores higher than _𝐶_ 0 on both F1 metrics, so a first-versus-last

comparison alone would suggest successful recursive improvement.


8

**Table 1:** Generation-wise creator capability across benchmarks and base models under in-domain meta-evaluation.

Each entry reports _𝑄_ _𝑥_ _𝐶𝑡_ ; _𝑘_, the mean change in metric _𝑘_ relative to the reference executor after one creator edit on
meta-evaluation split _𝑥_ .( Differences are computed as updated minus reference; positive values indicate improvement for)

metrics marked, while negative values indicate improvement for metrics marked . The primary metric is listed first
for each benchmark. ↑ ↓


**Model** **Benchmark** **Meta split** _𝑥_ **Metric** _𝑘_ _𝑄_ _𝑥_ ( _𝐶𝑡_ ; _𝑘_ )


_𝐶_ 0 _𝐶_ 1 _𝐶_ 2 _𝐶_ 3 _𝐶_ 4 _𝐶_ 5 _𝐶_ 6 _𝐶_ 7 _𝐶_ 8



AccuracyEvidence recallSearch calls ↑ ↓ ↑ -11.1250.0250.024 -20.8750.0250.074 -21.3000.0500.107 -15.7500.0750.039 -11.8250.0250.076 -13.6500.0000.082 -19.4750.0000.017 -24.7750.0750.092 -33.3000.0750.110

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -0.050-0.002-4.125 -7.0750.0750.141 -19.4750.0500.114 -5.6250.0750.116 -16.8250.0250.082 -8.4000.0500.129 -11.8000.0250.061 -28.4250.0250.112 -34.3500.0750.149

Item-F1Row-F1Success rate ↑ ↑ ↑ 0.0000.0370.039 0.0780.0500.092 0.0520.0250.055 0.0880.0000.114 -0.0080.0250.035 0.0880.0250.032 -0.050-0.0120.003 0.0470.0000.057 -0.075-0.0090.017

Item-F1Row-F1Success rate ↑ ↑ ↑ -0.0230.0500.021 -0.029-0.0100.025 0.0000.0640.006 0.0030.0500.024 -0.0200.0000.007 0.0080.0250.008 -0.022-0.0430.000 -0.0270.0000.014 -0.0250.0140.065

F1PrecisionRecallAll answers correctFully incorrectCorrect with excess ↑ ↑ ↑ ↓ ↑ ↓ -0.100-0.2750.2850.2260.2500.256 -0.100-0.2750.3010.2350.2500.265 -0.100-0.2500.2830.2160.2750.257 -0.125-0.2000.2300.1830.2750.214 -0.125-0.2500.2910.2340.3250.273 -0.150-0.2250.2630.1970.3250.236 -0.175-0.2500.3070.2090.3250.266 -0.150-0.2250.2550.2090.3250.237 -0.175-0.2750.3310.2540.3750.298

F1PrecisionRecallAll answers correctFully incorrectCorrect with excess ↑ ↑ ↑ ↓ ↑ ↓ -0.075-0.0250.0590.0130.0750.041 -0.075-0.0250.0590.0030.0500.035 -0.050-0.0250.0570.0130.0400.050 -0.075-0.0210.0000.0290.0250.009 -0.050-0.042-0.025-0.0150.0030.025 -0.050-0.0120.0280.0250.0000.013 -0.050-0.0250.0290.0250.0190.004 -0.050-0.0250.0550.0330.0030.025 -0.010-0.075-0.0250.0470.0220.025

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -5.9500.0500.037 -15.975-0.0710.025 -0.016-6.6250.025 -2.8500.0340.075 -0.025-0.0286.225 -9.1250.1000.028 -9.2250.1000.018 -3.4000.1500.088 -0.018-6.6750.125

AccuracyEvidence recallSearch calls ↑ ↓ ↑ 12.8500.0250.068 -8.8000.0500.017 -0.004-3.6000.025 -0.0250.0670.025 2.5000.0750.072 -0.0380.0006.200 15.5250.0250.044 11.9250.1000.099 -4.3250.0500.029

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -12.3750.2000.221 -6.2250.2750.149 -16.475-0.0280.000 -8.4250.1260.200 -5.6500.1000.057 -8.6000.2750.229 -8.0750.2250.110 -10.5000.2250.059 -4.6250.2000.099

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -14.2000.2250.247 -0.1250.1000.087 -16.925-0.0480.000 -3.9750.1170.150 0.0750.0390.900 -1.3250.0750.089 -1.6500.0750.054 -2.5500.1750.107 -6.2750.2250.115


9



Adapt


Test


Adapt


Test


Adapt


Test


Adapt


Test


Adapt


Test



DeepSeek Flash

V4.1



BrowseComp-Plus


WideSearch


DeepSearchQA



GPT-6 Luna BrowseComp-Plus


Claude Haiku 5.5 BrowseComp-Plus

**Table 2:** metric _𝑘_ relative to the reference executor after one creator edit on meta-evaluation splitCross-benchmark generalization of creator capability. Each entry reports _𝑄_ _𝑥 𝑥_ (. _𝐶_ Metrics are defined by the _𝑡_ ; _𝑘_ ), the mean change in

meta-evaluation benchmark. Positive values indicate improvement for metrics marked, while negative values indicate
improvement for metrics marked . The primary metric is listed first for each benchmark. ↑
↓


**Evolution** **Meta evaluation** **Meta split** _𝑥_ **Metric** _𝑘_ _𝑄_ _𝑥_ ( _𝐶𝑡_ ; _𝑘_ )


_𝐶_ 0 _𝐶_ 1 _𝐶_ 2 _𝐶_ 3 _𝐶_ 4 _𝐶_ 5 _𝐶_ 6 _𝐶_ 7 _𝐶_ 8



F1PrecisionRecallAll answers correctFully incorrectCorrect with excess ↑ ↑ ↑ ↓ ↑ ↓ -0.075-0.0250.0630.0230.1000.050 -0.050-0.0250.0560.0270.0500.048 -0.100-0.0250.0550.0120.1000.043 -0.0500.0000.0210.0070.0750.024 -0.025-0.0060.0050.0000.0000.010 -0.075-0.0010.0340.0500.0000.025 -0.0500.0240.0750.0000.0190.007 -0.0500.0330.0750.0000.0390.022 -0.025-0.0500.0700.0560.0600.125

F1PrecisionRecallAll answers correctFully incorrectCorrect with excess ↑ ↑ ↑ ↓ ↑ ↓ -0.075-0.0250.0590.0020.0500.033 -0.0250.0000.0460.0120.0000.032 -0.075-0.025-0.0100.0590.0250.025 -0.075-0.0250.0110.0590.0750.038 -0.0040.0000.0000.0110.0000.005 -0.075-0.0250.0590.0110.0750.038 -0.002-0.050-0.0250.0540.0250.027 -0.013-0.039-0.0500.0070.0000.025 -0.004-0.0250.0110.0250.0020.000

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -0.125-0.103-7.100 15.300-0.025-0.044 -21.900-0.075-0.125 -0.020-3.8000.025 14.600-0.050-0.051 -0.125-0.073-7.800 -0.025-0.0624.000 -0.007-4.2000.025 10.100-0.050-0.060

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -8.7000.0000.019 15.900-0.0250.018 -19.600-0.100-0.054 -0.025-0.0322.000 15.7000.0000.041 -0.025-0.073-3.600 -0.025-0.0078.300 -0.075-0.0032.300 -0.0758.7000.010

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -13.200-0.0180.000 -0.025-0.052-9.100 -2.5000.0000.017 -13.600-0.050-0.006 -15.9000.0250.010 -23.000-0.100-0.064 -0.050-0.033-7.900 -0.050-0.040-8.400 -0.025-0.025-1.000

AccuracyEvidence recallSearch calls ↑ ↓ ↑ -25.300-0.075-0.061 -22.300-0.025-0.048 -12.0000.0500.039 -24.100-0.025-0.075 -31.600-0.050-0.111 -36.400-0.0280.000 -16.800-0.025-0.046 -13.100-0.025-0.104 -14.200-0.050-0.057



BrowseComp-Plus DeepSearchQA


DeepSearchQA BrowseComp-Plus


WideSearch BrowseComp-Plus



Adapt


Test


Adapt


Test


Adapt


Test



**Adaptation-split gains transfer to held-out tasks on BrowseComp-Plus, but not on DeepSearchQA or**
**WideSearch.** For BrowseComp-Plus, _𝐶_ 8 achieves identical accuracy capability on both splits, with evidence

recall and search-call reductions slightly larger on the test split. For DeepSearchQA and WideSearch, gains

on the adaptation split do not carry over consistently: test-split gains are much smaller and do not follow the

adaptation-split trajectory. Improvement on the tasks a creator adapts to is therefore not a reliable indicator of

improvement on unseen tasks.


**5.1.2** **Creator Capability Across Base Models**


**Base models shape distinct patterns of capability growth and harness modification.** Comparing creators

of three base models on BrowseComp-Plus (Table 1), we observe distinct growth patterns: DeepSeek

Flash V4.1’s evolved creators consistently outperform its initial creator on the test split, Claude Haiku 5.5

fluctuates without surpassing its initial test accuracy, and GPT-6 Luna shows stronger adaptation gains in later

generations. The editing traces also reveal distinct modification patterns for addressing inefficient search.

DeepSeek Flash V4.1 combines changes to tools, skills, and prompts, including retrieval-interface redesign,

whereas GPT-6 Luna and Claude Haiku 5.5 mainly refine search guidance through prompts. Thus, the base

model shapes not only how creator capability grows, but also how creators modify the harness.


**5.1.3** **Cross-Benchmark Generalization of Creator Capability**


**Cross-benchmark transfer is limited and depends on the evolution benchmark.** Table 2 shows that

what transfers, if anything, depends on the source benchmark. BrowseComp-Plus DeepSearchQA
→
transfers mainly as answer precision: all nine creators improve precision on the test split, consistent with


10

**Table 3:** Held-out test performance of the final executor _𝐸_ 8 under different optimization settings using DeepSeek Flash
V4.1. Each setting is evolved and evaluated on the same benchmark for _𝐾_ = 8 rounds, and scores are computed on

held-out test tasks excluded from evolution feedback.


**BrowseComp-Plus**
**Strategy** **Acc.** **(%)** ↑ **Rec.** **(%)** ↑ **Search** ↓


Static Executor 90.0 83.8 65.1

Fixed Creator 95.0 82.3 21.4

Partial Co-Evolution **97.5** **92.2** **14.8**

Full Co-Evolution 92.5 92.0 16.4


**WideSearch**
**Strategy** **Item-F1** ↑ **Row-F1** ↑ **SR** ↑


Static Executor 0.663 0.426 0.050

Fixed Creator 0.646 0.477 **0.075**

Partial Co-Evolution 0.685 0.498 0.050

Full Co-Evolution **0.726** **0.509** 0.050


the single-answer optimization pressure of BrowseComp-Plus, though this transfer does not strengthen

consistently across generations. WideSearch BrowseComp-Plus transfers only as search efficiency: all nine
→
creator generations reduce search calls on both splits, but accuracy mostly falls below that of the reference

executor. DeepSearchQA BrowseComp-Plus yields no consistent benefit, with accuracy mostly falling
→
below that of the reference executor on both splits. Creators thus appear to carry over benchmark-specific

strategies rather than a general capability to improve harnesses.


**More evolved creators do not necessarily generalize better across benchmarks.** Although the source

benchmark shapes which advantages transfer, further evolution on it does not consistently strengthen them.

Experience accumulated on the source benchmark is not uniformly reusable: on BrowseComp-Plus, _𝐶_ 8

achieves the largest test search-call reduction and evidence recall gain, yet after transfer to DeepSearchQA

its test F1 capability (0.002) falls below that of _𝐶_ 1 (0.032). Differences in search environments, answer

requirements, and evaluation formats require creators to adapt such experience. Further evolution on the

source benchmark therefore does not reliably translate into stronger improvement on a new benchmark.


**5.2** **Benefits of Creator–Executor Co-Evolution (RQ2)**


We further investigate whether co-evolution translates into better downstream executor performance. We


compare four settings: static execution, fixed-creator optimization, full co-evolution, and partial co-evolution,

in which the creator co-evolves with the executor for the first half of the rounds and is then frozen for the

remainder.


**Co-evolved executors exhibit stronger information acquisition.** As shown in Table 3, all three optimization

settings substantially reduce the search cost of the static executor on BrowseComp-Plus, cutting the average

number of search calls by 67% (Fixed Creator), 77% (Partial Co-Evolution), and 75% (Full Co-Evolution).

However, only co-evolution turns this efficiency gain into stronger information acquisition. Under Fixed

Creator, fewer searches also lead to reduced evidence coverage, with recall slightly declining from 83.8% to

82.3%. In contrast, both co-evolution settings use even fewer search calls while raising evidence recall to 92.2

and 92.0. The co-evolved executors therefore do not simply search less; they retrieve the supporting evidence

more precisely with fewer queries. A similar trend holds on WideSearch: both co-evolution settings achieve


11

**Figure** **2:** Generation-wise executor performance _𝑟_ ¯ _𝑡_ _[𝑥]_ [(] _[𝑘]_ [)] [on] [BrowseComp-Plus] [using] [DeepSeek] [Flash] [V4.1] [under]

different optimization settings, on (a) the evolution set ( _𝑥_ = evo) and (b) the held-out test set ( _𝑥_ = test). For Partial
Co-Evolution, creator evolution stops at generation _𝑡_ _[★]_ = 4, while executor optimization continues.


higher Row-F1 than Fixed Creator, and Item-F1 increases with the extent of creator evolution, reaching 0.726

under Full Co-Evolution, further demonstrating the benefits of creator evolution for fine-grained information

retrieval.


**Executor performance improves steadily but does not accelerate under co-evolution.** As shown in

Figure 2, executor performance does not increase monotonically under any optimization setting. Since

evolution is not performance-gated, regressions are retained and may only be repaired in later rounds.
Correspondingly, the acceleration _𝑎𝑡_ _[𝑥]_ [(] _[𝑘]_ [)][ computed from these curves alternates in sign across generations,]


indicating that co-evolution does not speed up improvement. Instead, co-evolution sustains an overall favorable

trend on the test split: under Full Co-Evolution, recall and accuracy trend upward while search calls trend

downward, although the accuracy gains are small (within three of the 40 test tasks). This trend is particularly

evident for recall, which improves at every generation from _𝐸_ 0 to _𝐸_ 6 (83.8% to 89.6%) and reaches 92.0% at

_𝐸_ 8 after a brief dip at _𝐸_ 7. In contrast, under Fixed Creator, recall peaks at 87.5% at _𝐸_ 3 and then falls back to

82.3% by _𝐸_ 8, below its initial level.


**Executor performance benefits primarily from early-stage creator evolution.** Continued creator evolution

provides no additional benefit over Partial Co-Evolution. After the creator is frozen, Partial Co-Evolution

steadily improves test recall from 86.8% to 92.2% and accuracy from 92.5% to 97.5% over the last two

generations, yielding the strongest final executor on both splits. In the same rounds, Full Co-Evolution

fluctuates more strongly, with test accuracy dropping from 97.5% to 90.0% before partially recovering. These

results suggest that the main role of creator evolution is to build a strong optimizer early on, whereas further

creator evolution mainly introduces additional variance rather than consistent gains.


**5.3** **Evolutionary Patterns of Creator–Executor Co-Evolution (RQ3)**


**5.3.1** **What makes a good harness improver and a good executor?**


To characterize effective harness improvers, we select the top three and bottom three creators from each

of the preceding co-evolution experiments based on their meta-evaluation performance, forming high- and

low-performing groups.


12

**Creator Harness Characteristics.** We compare the harnesses that creators build for themselves along four
components. **Context:** effective creators encode epistemic constraints (e.g., requiring failures to be counted
across all training cases before being named) rather than domain-specific mandates. **Interface:** effective

creators build diagnostic tools that answer the question deciding the next edit, such as separating retrieval

failures from synthesis failures, rather than exposing raw execution traces. **Orchestration:** effective creators

fix a lightweight workflow (diagnose, commit to few levers, estimate reach, edit, verify) with code limited to

boundary guards, whereas weaker creators embed the workflow in growing middleware that tends to exhaust

the step budget. **State management:** effective creators maintain a measured ledger with per-round attribution

and explicit kill rules, whereas weaker creators record lessons without enforcing them across rounds. Overall,

harness effectiveness depends not on the number of rules or system complexity. Effective creator harnesses

are compact and centred on measurement, while weaker ones grow by adding surfaces.


**Web-Search-Specific Harness Design Patterns** Retrieval strategies diverge along a single axis: whether

the creator can control the retrieval tool itself. In fixed-corpus tasks (BrowseComp-Plus), the retriever is

immutable, so creators focus on query formulation. The most widely shared strategy, appearing across all

seven run configurations, decomposes a question into ranked clues and selects the retrieval method (lexical,

dense, or hybrid) based on clue type, while programmatically rejecting duplicate queries. In open-web

tasks, the base harness already configures search parameters, so creators instead focus on source selection.

Set-valued questions (DeepSearchQA) drive harnesses toward source-level precision, treating snippets as

pointers to authoritative documents rather than sufficient evidence. Table-completion tasks (WideSearch)

drive harnesses toward coverage, collecting records across pages and capping effort on individual missing

entries. These findings suggest that harness strategies emerging through co-evolution in web-search settings

are shaped by task characteristics and evidence structure.


**5.3.2** **Learning from Failure in Autonomous Co-Evolution**


**Failure** **recognition** **goes** **beyond** **score** **monitoring.** During evolution, agents not only track changes

in performance scores but also analyze execution traces to identify ineffective or harmful modifications.

Ineffective modifications are introduced into the harness but never take effect during task execution, making

them difficult to detect through performance scores alone. For example, in the DeepSearchQA co-evolution

experiments, the creator found that two newly added subagents were never invoked and removed them in the

next round. Harmful modifications, on the other hand, often manifest as performance drops. However, such

drops do not necessarily result from the latest modification, as evaluation outcomes may also be affected by

task sampling and execution randomness. Creators therefore perform attribution analysis using execution

evidence. For example, on WideSearch, the creator attributed a 0 _._ 148 performance drop to an injected
                            per-column hint, which increased the proportion of vocabulary-mismatched cells from 28% to 58%.


**Limitations.** Although execution trace analysis provides an important foundation for self-correction, current

failure recognition largely relies on locally observable associations between mechanism activations and

performance changes, limiting its ability to detect global or cumulative side effects.
