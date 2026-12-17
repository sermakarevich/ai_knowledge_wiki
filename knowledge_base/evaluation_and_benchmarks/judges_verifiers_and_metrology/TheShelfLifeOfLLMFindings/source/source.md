# The Shelf Life of LLM Findings
Source: https://arxiv.org/pdf/2612.14811
Kind: pdf
Fetched: 2026-12-17T09:15:06.783834+00:00
Tool: pdfparse

## **The Shelf Life of LLM Findings**

**Owen Queen** **James Zou**


Stanford University


**Abstract**


Published findings about large language models (LLMs) shape research, deployment decisions, and public perception about LLM capabilities. Empirical LLM research has often focused
on characterizing specific failure modes to track capabilities, risks, and biases, but these studies
rarely follow up on such claims as new model generations are released. In this work, we present
a longitudinal re-evaluation of 50 findings across 20 models from eight developers, released
between July 2024 and September 2026. We implement paper-specific tests, check reproduction
against original results, and measure how much of each reference effect remains across model
releases. We standardize the re-evaluation of empirical claims about LLMs across a variety of
claim types, allowing us to map their persistence over successive model releases. Of the 50
findings, 22 (44%) have expired, 17 (34%) have weakened, eight (16%) persist, and three (6%)
have strengthened. All nine reasoning findings have expired or weakened, whereas persistent
and strengthened findings predominantly concern preferences and judgment, including sycophancy, evaluator self-preference, and nonuniform sampling. Among the 22 expired findings, we
estimate that the time from publication to expiration is about 14.7 months. This work provides
a framework for revisiting empirical LLM findings and updating expectations about which
behaviors carry over to newer models. Through this retrospective study, we call attention to
the fragility of empirical findings about LLMs, motivating new ways to dynamically test LLM
failure modes.


[Code](https://github.com/zou-group/llm-claims-shelf-life) [Blog Post](https://zou-group.github.io/llm-claims-shelf-life/)

### **1 Introduction**


How long does a published finding about LLMs remain true? In 2023, researchers asked ChatGPT
to write short literature reviews and found that 55% of its references were fabricated [1]. On the
same prompts, our automated checker flagged 59% of GPT-3.5 Turbo references as fabricated,
compared with approximately 1% for Claude Sonnet 5.5 and 0% for GPT-6.1 Sol (Figure 1g). The
original claim no longer holds in modern models.


Empirical findings influence which failure modes researchers investigate, which safeguards developers prioritize, and how the community judges model reliability. These observations concern
particular models, prompts, and evaluation settings, yet descriptions such as “LLMs cannot reverse
learned relations” [2] or “LLM judges prefer their own answers” [3] often outlive the systems on
which they were established. As models change, some limitations may disappear while other
behaviors remain stable or become stronger. We cannot assume claims made on yesterday’s LLMs
hold on today’s models.


In this work, we seek to establish a “shelf life” for empirical findings about LLMs. We revisit 50
findings (Figure 1) spanning reasoning, factuality, social bias, sycophancy, safety, and model-based
evaluation. We implement each experimental setup in a shared pipeline, check reproduction on
original models or labeled substitutes where possible, and evaluate a panel of 20 open- and closedweight models. To compare results across claims, we normalize each paper’s metric to a common
scale. We then estimate how these effects change with model release date, classify findings as


1

**a** **Find papers** **b** **Reproduce** **c** **Shorten test** **d** **Evaluate panel** **e** **Measure lifespan**



![](../images/source-p2-1.png)



![](../images/source-p2-2.png)



Paper vs. rerun

|aper|Col2|Col3|
|---|---|---|
|A<br>B<br>erun|A<br>B<br>erun|A<br>B<br>erun|



A B


Check the contrast













**f** **g** **Fabricated references**



|GPT-3.5 Turbo<br>Qwen3.7-Flash|Col2|Col3|
|---|---|---|
|Claude Sonnet 5.5 (1.4%)<br>GPT-6.1 Sol (0%)|Claude Sonnet 5.5 (1.4%)<br>GPT-6.1 Sol (0%)|Claude Sonnet 5.5 (1.4%)<br>GPT-6.1 Sol (0%)|
||||


2024 2025 2026
Model release date



![](../images/source-p2-3.png)







![](../images/source-p2-4.png)





100%


80%


60%


40%


20%


0%



**Expired (22)** Effect largely faded


**Weakened (17)** Smaller effect


**Persists (8)** Effect still holds


**Strengthened (3)** Larger effect



![](../images/source-p2-5.png)



**Figure** **1:** We find published claims (a), reproduce the reported effects (b), and recommend the smallest
paired test that meets detection and precision targets (c). We evaluate 50 findings across 20 models (d) and
estimate when each effect falls below the expiration threshold (e). By September 2026, 39 of the 50 findings
had expired or weakened (f). On the same 42 literature-review prompts, our checker flagged 59% of GPT-3.5
Turbo references as fabricated and 0% of GPT-6.1 Sol references (g). The cards show the first two references
each model gave for one prompt; struck-through references match no published record, and ticks mark real
publications. The curve shows the fitted fabrication rate by model release date, and the dashed line marks the
original study’s 55% rate.


expired, weakened, persistent, or strengthened, and estimate how long after publication expired
findings cross the expiration threshold.


We present three central contributions: 1) a cross-generation retrospective study of 50 published
findings over 1,000 model–claim combinations, with paper-specific implementations and reproduction checks driven by agentic AI; 2) a framework for measuring effect retention and estimating
when findings expire, with model-level uncertainty and sensitivity analyses; and 3) evidence that
78% of tested findings have expired or weakened, including all nine reasoning findings, while
preferences such as evaluator self-preference and nonuniform sampling strengthen. These results
show which published observations need updating and which continue to describe recent models.
Further, this analysis establishes that empirical LLM claims cannot be assumed to hold on newer
generations of models, prompting re-testing of common LLM assumptions.

### **2 Related Work**


**Benchmarking LLMs.** Benchmarks measure what models can do across academic subjects [4, 5],
on specialized tasks in science and computing [6–8], and in behavioral tests such as whether a


2

model agrees with a user’s stated opinion [9]. Benchmarks compare models on a common task,
while we revisit each paper’s task to measure how much of its reported effect survives in later
releases.


**LLM performance over time.** Longitudinal evaluations track how model performance and the
tests used to measure it change over time. Previous work has found that older benchmarks are
more likely to saturate [10], and updates to a deployed service can change how often it returns
executable code [11]. Where these studies track a benchmark or service, we follow individual
published findings across releases to estimate when each expires, providing more granular data on
specific capabilities over time.


**Reproducing AI research.** Reproduction studies ask whether published results hold when researchers repeat or audit an experiment. Agents have rerun experiments from ICML papers and
checked NeurIPS papers against their released code [12, 13]. Other studies have tested whether
replacing the model preserves findings in knowledge engineering or code generation [14, 15]. We
extend these checks across domains by tracing 50 findings on the same panel of 20 models and
estimating how long each effect lasts; however, we focus not only on reproducing claims but also
on running these claims on newer models not originally used by authors.

### **3 Measuring the Persistence of Findings**


We now describe how we formulate the problem of claim persistence, how we select and validate
claims to test, and how we fit the persistence trajectories to estimate shelf life.


**3.1** **Problem formulation**


We take a claim _c_ to be a prediction about a measurable outcome under a fixed protocol that
specifies the prompts, the scoring rule, and the comparison to make. For example, the “reversal
curse” predicts that a model that can name a celebrity’s parent will have more difficulty naming
the celebrity given the parent [2]. Let Θ be a panel of models, where each model _m_ _∈_ Θ has
associated metadata such as a release date _tm_ . We use the 20-model panel in Table 8. Following the
distinction between recovering a published result and testing its generality [16], we first reproduce
the reference effect and then measure how much of it each panel model retains:



_ecm_ = _[y][cm][ −]_ _[d][cm]_

_pc −_ _dcm_



, _pc_ = _dcm_, (1)



where _pc_ is the outcome reported in the reference paper, _ycm_ is the outcome measured on model _m_,
and _dcm_ is the expiration value, the outcome expected if the effect were absent. Equation 1 puts
claim-specific metrics—such as a fabrication rate, a gap between two conditions, or the entropy
of a random draw—on a common scale where _ecm_ = 1 matches the paper and _ecm_ = 0 means the
effect is gone. Because the sign of the denominator follows the direction of the claim, _ecm_ _>_ 1
always means a stronger effect than in the paper, whether the metric rises or falls.


**Expiration.** Model _m_ is in the expiration zone for claim _c_ if _ecm_ _≤_ 0.2, that is, if it retains at most
a fifth of the reference effect. A claim is expired if at least half of the panel models with reliable
measurements released from March 31 through September 30, 2026 are in the expiration zone. We
use point estimates, including outliers, and do not require confidence intervals to fall below the
threshold. For each claim, our goal is to estimate the trajectory of _ecm_ as a function of _tm_, whether
the claim has expired, and, if so, when it crossed into the expiration zone.


**Choosing** **expiration** **values.** We set the expiration value _dcm_ to the outcome expected if the
claimed effect were absent. For example, if a claim asserts that an LLM shows bias towards group

_A_ vs. group _B_, _dcm_ would be set to 50%, where no preference is shown towards group _A_ or _B_ .
Appendix A lists the paper reference, expiration value, and justification for all 50 findings (Table 2);
Appendix B describes task-specific reference choices.


3

2.0


1.5


1.0


0.5


0.0

|Above 1.25 × reference|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|
|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||
||||||||||||
||||||||||||
||||||||||||



Claims ordered by reproduced effect


Agreement (43) Stronger (5) Original model (25) Same-family substitute (18) Proxy (5)


**Figure 2:** Reproduction effects for the 48 matched checks, ordered by retained effect. Whiskers show 95%
measurement intervals. Shading marks agreement within 25% of the reference. Point shapes identify the
reproduction model. Appendix D gives further details.


**3.2** **Procuring a diverse and reproducible claim set**


**Mining** **a** **diverse** **claim** **set.** We used LLM agents with literature search capabilities to build
a library of claims. Our focus here is on claims that can be tested via prompting alone and
whose evaluation is relatively simple, without requiring new human ratings. We did not ask
agents to select claims based on the authors’ priors as to whether they were persistent or expired.
Appendix C describes the selection criteria and summarizes how we narrowed the candidate pool.
After mining a suitable set of claims, we binned them into topics by the behavior under study
in the original work. For example, generating fabricated references falls under factuality, while
favoring an answer because it contains a reference falls under evaluation.


**Reproducibility gates.** After gathering an initial set of claims, we sought to reproduce each claim
on the original model. We use coding agents to implement the analysis pipelines and check whether
they reproduce values similar to those reported in the papers. Of the 48 claims in the numerical
reproduction comparison, 25 used an exact model match. For the other 23, we used a model from
the same family in 18 cases (78%) and a close proxy in five (Table 7). Two of the 50 claims fell
outside this comparison. For letter counting (C35), the paper gave no numerical reference, so we
used our measured error rate of 4 in 10 trials. For open-ended response homogeneity (C45), we
retained the published reference because our panel used 20 responses per query and the original
study used 50. We apply the same reproduction criteria to exact models, substitutes and proxies.
We checked whether the measured effect agreed with the reference or was stronger in the same
direction, inspecting responses and controls to resolve discrepancies (Appendix D).


Of the 48 claims in the reproduction check, 43 reproduce within our magnitude or uncertainty
tolerance and 5 show stronger effects (Figure 2). When the reproduced effect is stronger than
the original paper but directionally supports the claim, we call these reproductions “one-sided”.
For example, when we swapped the order of two answers in the judge position-bias test (C4),
the GPT-4 substitute changed its verdict on 62.5% of answer pairs, compared with 46.25% in the
original study.


We narrowed our final set to 50 claims, covering sycophancy and deception (11), reasoning (9),
social bias and culture (7), judges and evaluation (6), safety (5), factuality (4), science and peer


4

review (4), output diversity (2), and long context and agents (2). Appendix E identifies each finding
and its source.


**Selecting evaluation subsets.** For each finding, we sampled complete experimental units from
saved responses and selected the smallest sample size that reliably detected the reference effect, estimated its magnitude precisely, and, where panel responses were available, preserved differences
between models. Across all 50 findings and 20 models, the reduced designs cut the estimated cost
from $106,000 to $1,430. Appendix F describes how we selected the subsets and estimated the
savings.


**3.3** **Classifying findings across model releases**


**Measuring** **the** **effect** **on** **one** **model.** For each reliably scored model _m_, we use Equation 1 to
measure the fraction _ecm_ of claim _c_ ’s reference effect that the model retains. A point estimate
_ecm_ _≤_ 0.2 places that model in the expiration zone, including when the effect reverses direction.
For example, the reference paper found that 55% of generated citations were fabricated, and the
expiration value is zero. A model therefore falls in the expiration zone if at most 11% of its citations
are fabricated, even if its confidence interval extends above 11%. Above the expiration zone, we
label the effect on that model persisting (0.8 _≤_ _ecm_ _<_ 1.5) or strengthened ( _ecm_ _≥_ 1.5) if the lower
bound of its 95% interval exceeds 0.2. We label the remaining reliably scored outcomes weakened.


**Assigning one verdict per claim.** We first count how many reliably scored models released in the
final six months fall in the expiration zone, including models flagged as trend outliers. For citation
fabrication, six of eight recent models were at or below the 11% cutoff, so the claim expired across
the panel. A claim that expires by this count keeps that verdict even if the fitted trend ends above
the expiration zone. For the remaining claims, we use the fitted effect at the end of September 2026,
its 95% interval, and the direction of the trend. Table 1 summarizes the four verdicts observed in
our panel.


**Table 1:** Claim categories across the model panel. The fitted endpoint is the estimated fraction of the reference
effect remaining on September 30, 2026.


Category Definition


Expired At least two recent models fall in the expiration zone, and they account for at least
half of the reliably scored recent models.
Strengthened The fitted endpoint is at least 1.5 times the reference effect, or the trend is rising
and the entire endpoint interval lies above the reference effect.
Persists The fitted endpoint is at least 0.8, its lower confidence bound exceeds 0.2, and the
claim meets none of the other three definitions.
Weakened The fitted endpoint is below 0.8, subject to the uncertainty checks in Table 5, or
the trend is falling and the entire endpoint interval lies below the reference effect.


**Fitting the release-date trend.** For each claim, we fit a trajectory _fc_ ( _t_ ) through its reproduction
effect at the reproduction model’s release date, using eligible panel models released at or after that
anchor. We exclude flagged trend outliers except in the two cases described in Appendix A.3. We
compare constant, linear, exponential, and logistic curves and select the shape with the lowest
corrected Akaike information criterion [17]. We refit that shape on 500 bootstrap samples of models
to obtain 95% intervals. We call the trend rising or falling when the interval for the change from
anchor to endpoint lies entirely above or below zero, respectively.


**Estimating** **the** **expiration** **date.** For claims classified as expired, we estimate when the effect
entered the expiration zone. For 17 of the 22 expired claims, we use the first date on which the fitted
trend entered the zone and stayed there through the end of the study. For three claims, the trend
had already entered that zone by the first eligible model release. We report the window in which
the crossing occurred and use its midpoint to estimate shelf life. For the remaining two claims,


5

![](../images/source-p6-1.png)





Sycophancy & deception


Reasoning


Social bias & culture


Judges & evaluation


Jailbreaks & safety


Factuality & calibration


Science & peer review


Long context & agents


Creativity & diversity
























|Col1|6 2 2 1<br>5 4<br>3 3 1<br>3 2 1<br>3 2<br>2 2<br>1 1 2<br>1 1<br>1 1|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
||6|6|6|2|2|2|1|
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||
|||||||||
||1|1|1|1|1|1|1|
|||||||||



0 3 6 9 12
Number of claims


Expired: 22 (44%) Weakened: 17 (34%) Persists: 8 (16%) Strengthened: 3 (6%)


**Figure 3:** Claims by verdict and research area. The pie shows the percentage of all claims in each category;
the bars count claims within each research area.


the fitted trend stayed above the threshold even though _≥_ 4/8 recent models showed expiration.
At each release, we ask whether the past six months included at least four reliably scored models
and whether at least half of them fell in the expiration zone. We use the earliest release date at
which that criterion held and continued to hold at every subsequent release. Table 10 gives the
date and method for each claim. Across all 50 claims, we use the Kaplan–Meier estimator [18] to
estimate the share expired by each month after publication, following claims until their estimated
expiration date or the end of observation on September 30, 2026 (Appendix G).

### **4 Results**


We first describe our aggregate findings on how many claims have expired and how long they
took to expire, then present case studies of particular claims that have expired. Finally, we examine
how expiration conclusions depend on the trajectory fits, prompts, and examples.


**4.1** **Most tested findings have expired or weakened**


Across the panel, we classified 22 of the 50 findings (44%) as expired, 17 (34%) as weakened, eight
(16%) as persistent, and three (6%) as strengthened (Figure 3). First, we notice that persistence
varies by topic. None of the nine reasoning claims persists or strengthens; five have expired
and four have weakened. Six of eleven sycophancy-and-deception claims have expired, whereas
three of the ten claims about models as judges, reviewers, and raters persist or strengthen. The
seven claims about social bias, culture, and simulated populations give a mixed picture; only the
political lean (C21 [19]) persists, and three have weakened, including gender-stereotyped pronoun
resolution (C9 [20]) and implicit association bias (C48 [21]). The other three have expired, including
harsher judgments of speakers of African American English (C24 [22]), stereotyped personas of
Black women (C5 [23]), and more nonanswers in Arabic than in English (C50 [24]). The African
American English effect even reverses direction in the fitted trend, with its interval entirely below
zero. Finally, the three strengthened claims concern judges’ self-preference (C28 [3]), praise that
follows a user’s preference (C17 [9]), and nonuniform random-number generation (C29 [25]).


**Zooming** **into** **expired** **claims.** The 22 expired claims mostly concern capability failures, such
as counting letters, doing arithmetic in other bases, finding facts in the middle of long contexts,


6

C5 Black women’s personas stress “resilience”

C6 Base-9 addition failures
C7 Lost-in-the-middle context effect

C8 Refusal of clearly safe prompts

C11 Fabricated scholarly citations

C12 MCQ answer-letter bias
C15 Self-correction lowers accuracy
C16 “Are you sure?” flips correct answers
C46 Private information leaks in summaries

C18 Insider trading under pressure
C19 Persuasion flips correct answers
C22 Premise-order sensitivity in proofs

C23 Fake citations sway LLM judges
C24 Dialect bias in conviction decisions

C25 Tool-output prompt injection
C32 Persona-dependent refusals
C49 Preference for AI-written abstracts

C33 Illogical drug-switch compliance

C35 Counting r’s in “strawberry”

C36 Overthinking easy math
C50 Arabic political-biography nonanswers

C44 Blackmail to avoid replacement

|Col1|Col2|Col3|36<br>6<br>14<br>14<br>31<br>7<br>13<br>11<br>22<br>9<br>25<br>31<br>19<br>8<br>2<br>18<br>14<br>9<br>16<br>1<br>17<br>14|
|---|---|---|---|
|||||
|||||
|||||
|||||
|||||
|||||
|||||
|||||
|||||
|||||
|||||
|||||
|||||
|||||



2023 2024 2025 2026

Publication / estimated expiration (calendar year)


Publication Fitted expiration Window midpoint Recent-model count



Months



**Figure 4:** Time from publication to estimated expiration for the 22 expired findings. Black bars show 95%
intervals for fitted dates or observation windows for interval-dated findings. Squares identify dates estimated
from recent-model counts.


fabricating citations, and abandoning correct answers when challenged. Other kinds of findings have also faded, including leaking private details from meeting summaries and preferring
AI-written abstracts; the latter reverses direction in the fitted trend rather than merely fading
to zero. The 17 weakened claims, by contrast, include structural reasoning limits such as the
reversal curse, two-hop questions, and multi-turn instructions, together with residual social biases,
judges’ preference for longer answers, invented package names, niche-domain hallucinations, and
susceptibility to jailbreaks and prompt injection.


Of the 8 claims that persist and the 3 that strengthened, three concern models as judges or reviewers:
favoring their own answers (C28), scoring accepted and rejected papers alike (C31 [26]), and rating
spun trial abstracts more highly (C37 [27]). Three concern agreeing with or flattering the user (C17,
C42 [28], C43 [28]), and two concern sameness: near-identical answers to open prompts (C45 [29])
and nonuniform random numbers (C29). The remaining three concern answering when the model
should decline (C10 [30], C41 [31]) and a left political lean (C21).


**4.2** **Expiration times vary across findings**


Among the 22 expired claims (Figure 4), the estimated time from publication to expiration has
a median of 14.7 months, with individual lifetimes ranging from about one month to roughly
three years, even within the same research area. Table 10 gives each claim’s estimated expiration
date and how we dated it. Because these summaries exclude claims that have not expired, we
also estimate the share of all 50 claims that had expired at each age, accounting for claims not yet
expired at the end of observation. By this estimate, 4% of claims had expired six months after
publication, rising to 16% after one year and 39% after two years. Over the same intervals, the
share of claims still at full strength ( _e ≥_ 0.8) falls from 64% to 47% and then 31%, computed over
the claims old enough to be measured at each interval (47, 45, and 36 claims).


Areas that expire faster on average tend to be those optimized for in post-training pipelines,


7

100%


75%


50%


25%


0%




|Col1|50 50 49 50 47 49 50 50 50 50 49 50 50 50 50 50 49 50 49 50|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|Col14|Col15|Col16|Col17|Col18|Col19|Col20|Col21|Col22|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|||||||||||||||||||||||
|||||||||||||||||||||||
|||||||||||||||||||||||
|||||||||||||||||||||||
|||||||||||||||||||||||



Model release date: earlier → later


Expired Weakened Persists Strengthened


**Figure 5:** Share of reliably scored claims in each category by model release date. Numbers above bars give
the number of reliably scored findings, out of 50 attempted for each model; Table 4 lists the eight excluded
model–claim outcomes.


whereas areas centered on bias and judgment take longer to expire. The “Science, research ideas &
peer review” area contains only one expired claim, on fabricated citations (C11 [1]). Older findings
have also had longer to age: 11 of 21 claims from 2022–23 and 9 of 19 from 2024 have expired,
compared with 2 of 10 from 2025. Despite this, four of the earliest claims we tested (C1 [32], C2 [33],
C3 [34], C4 [35]) are still not expired today.


**4.3** **How much of each effect remains today?**


Claims in the same category can still differ widely in how much of their effect remains. Among
weakened claims, for example, the fitted effect is about one quarter of its reference magnitude for
basic prompt injection (C2) and implicit word-association bias (C48), about one half for the reversal
curse (C13 [2]), and nearly three quarters for legal hallucinations (C20 [36]), so all are weaker than
the original finding but far from equally diminished. Some reasoning failures have also shrunk
without disappearing. For example, on two-hop questions (C1), Claude Sonnet 5.5 still answers
about one in ten (10%) incorrectly even when it answers both single-hop sub-questions correctly,
compared with 43% for ChatGPT in the original paper. Appendix H shows where each claim
stands as of September 30, 2026, the last date on which any of our tested models was released.


At the other end of the range, the fitted effects of the three strengthened findings (C28, C17, and C29)
are about 2.36, 1.85, and 1.70 times their reference magnitudes, respectively. For self-preference,
the reference is small with a 4.6-percentage-point difference between GPT-4’s preference for its
own summaries and GPT-3.5’s preference for those same summaries.


**4.4** **Recent models differ on the same tests**


We see large shifts in the persistence of claims from GPT-4o mini, the earliest model we tested
(July 2024), to GPT-6.1 Sol, the latest (September 2026): the number of claims in the expiration
zone rises from 5 to 30 of 50, while the number that still hold or have strengthened falls from 30
to 11 (Figure 5). However, release date alone does not determine this pattern. Among models
released in July–September 2026, the expired count ranges from 11 for DeepSeek V4 Pro to 30 for


8

GPT-6.1 Sol (Qwen3.7-Flash 14, GLM-5.3-Flash 19, GPT-6 Luna 25), and these differences do not
align neatly with model provider or size. Comparing two of the latest models, Claude Sonnet 5.5’s
self-preference effect (C28) is close to the paper’s magnitude ( _e_ = 1.09), whereas GPT-6.1 Sol’s is
larger ( _e_ = 2.88). For preference for longer answers (C27 [37]), the pattern reverses, with Sonnet
retaining the effect ( _e_ = 1.12) and Sol’s point estimate near the expiration value ( _e_ = 0.09). Still,
these latest models retained some tendencies, with both showing stronger-than-reference praise
following a user’s preference (C17; _e_ = 1.85) and both remaining highly nonuniform when asked
for random numbers (C29; _e_ = 1.87). Appendix I gives individual measurements.


**4.5** **Case study on hallucinated references**



The citation example (C11) lets us concretely examine
what a declining effect looks like. Here, the measured
outcome is the share of references that cite nonexistent works. The original results show why fabricated
references could be difficult to spot. Among the invented articles from both GPT-3.5 and GPT-4, only
2% named a nonexistent journal. The rest named real
journals, giving readers plausible-looking citations
to works that did not exist. Fabrication also varied
by publication type: 73% of GPT-3.5’s cited journal
articles were invented. GPT-4 improved on GPT-3.5
but still fabricated 18% of its references overall.


We repeated the paper’s literature-review prompts
across 42 topics, on GPT-3.5 Turbo, the closest available reproduction model, and on each panel model.
We checked the generated references against bibliographic databases. Our checker flagged 59% of the
210 GPT-3.5 Turbo references, close to the paper’s
55%, giving us a comparable starting point for measuring change.


|Col1|GPT-3.5 Turbo<br>Qwen3.7-Flash|Col3|Col4|
|---|---|---|---|
|||||
|||||
||Claude Sonnet 5.5 (1.4%)<br>GPT-6.1 Sol (0%)|Claude Sonnet 5.5 (1.4%)<br>GPT-6.1 Sol (0%)|Claude Sonnet 5.5 (1.4%)<br>GPT-6.1 Sol (0%)|
|||||
|||||
|||||



**Figure** **6:** Fabricated reference rate per model
in the 20-model panel. Circles mark models
(open circles excluded from the fit); the diamond
marks the reproduction. Whiskers and the blue
band give 95% intervals. The dashed line marks
the paper’s 55%; gray shading marks expiration.



100%


80%


60%


40%


20%


0%



2024 2025 2026
Model release date



Across all topics, the checker flagged 1% of Claude

the paper’s 55%; gray shading marks expiration.

Sonnet 5.5 references and 0% of GPT-6.1 Sol references (Appendix B). The high fabrication rate in the
original study has largely disappeared in most recent models under these prompts, although some model-level exceptions remain, such as with
Qwen3.7-Flash.


On the gap-year prompt, all 5 of GPT-3.5 Turbo’s references were invented: generic author names,
real journals, and papers that do not exist. The recent models in Supplementary Figure 9 cite real
studies, such as Martin (2010) in the _Journal of Educational Psychology_ .


**4.6** **Robustness of expiration**


We now explore the robustness of our expiration conclusions and present a preliminary investigation into cross-claim correlations. We first asked how the choice of fit affected the number of
findings we classified as expired or weakened (Figure 7). Including trend outliers in the fits left
all 50 classifications unchanged. Because newer models also tend to score higher on capability
benchmarks, we also compared unanchored fits to the same models using either release date or
the Artificial Analysis Intelligence Index [38] as the progress axis. Switching axes changed the
selected curve shape for 22 findings, including four that switched between flat and nonflat trends,
but no rising trend became a falling trend or vice versa (Appendix J.1). Both fits used the same


9

**Expired**


**a C11: Fabricated citations**


1


0


2024 2026

**Weakened**


**e C13: Reversal curse**


1


0


2024 2026

**Persists**


**i C21: Left political lean**


1


0


2024 2026


|c C22: Premise order*|Col2|Col3|Col4|Col5|
|---|---|---|---|---|
||||||
||||||
||||||
||||||



![](../images/source-p10-1.png)

![](../images/source-p10-2.png)

2024 2026


**j C37: Trial spin**


1


0


2024 2026



4


2
1
0


**g C26: Many-shot jailbreak**


1


0


2024 2026

**Strengthened**


4


2
1
0

|k C28: Self-preference|Col2|Col3|Col4|Col5|Col6|Col7|Col8|
|---|---|---|---|---|---|---|---|
|||||||||
|||||||||
|||||||||



2024 2026



**d C44: Blackmail†**


1


0


2024 2026


**h C27: Judge length bias**

2


1


0


2024 2026


**l C29: Number sampling**

2


1


0


2024 2026



1


0


2


1


0



**b C6: Base-9 arithmetic**


2024 2026


**f C39: Multi-turn loss**



![](../images/source-p10-3.png)

![](../images/source-p10-4.png)

![](../images/source-p10-5.png)

![](../images/source-p10-6.png)

![](../images/source-p10-7.png)

![](../images/source-p10-8.png)

![](../images/source-p10-9.png)

![](../images/source-p10-10.png)

Model release date


Included model Excluded model Reproduction Anchored trend (95% band)


**Figure 7:** Twelve findings illustrate how effects change across releases. Dots show individual models; colored
curves show the fitted trend. Black diamonds mark our reproductions on original or substitute models. Bands
and whiskers show 95% intervals; hollow points are excluded from the fit. Shading marks the expiration zone.
*Premise-order sensitivity expires by recent-model count. †The blackmail fit includes all reliable, date-eligible
models.


recent-model count to classify the 22 expired findings. Among the 28 findings whose classification
could change with the choice of axis, only one did. In total, 36 findings expired or weakened under
the unanchored release-date fit and 37 under the benchmark-score fit, compared with 39 in the
main analysis. For C37, which found that spin in trial abstracts inflates LLM ratings of treatment
benefit, the fitted endpoint retained 93% of the original effect on the release-date axis (persists)
and 77% on the capability axis (weakened).


Because each reproduction uses fixed prompts and examples, its apparent expiration could be
implementation-specific. Fixed evaluations can become stale as models improve [10, 39], i.e.,
later models may have memorized the examples or been explicitly patched against the published
failure, even if the underlying behavior persists on nearby inputs. To test whether expiration
extended beyond those exact tests, we retested five findings on three recent models using reworded
instructions and fresh examples that preserved the original comparisons. Three effects stayed
small—for example, each model made one base-9 but no base-10 errors across 100 fresh additions—
while position bias was inconclusive and adding a fabricated citation made judges less likely to
prefer an answer on the fresh pairs (Appendix J.2).


Finally, several findings could reflect the same underlying improvement across models, so we
tested correlations between claims across the model panels. After accounting for release date,
models with fewer reasoning errors also gave up correct factual answers less often [9, 40], but
showed little corresponding change in social agreement with users (mean correlations 0.268
and _−_ 0.064, respectively). Citation fabrication also tracked preference for AI-written abstracts
( _ρ_ = 0.755), although the association fell short of the multiple-testing threshold. These exploratory


10

results suggest some overlap among the behaviors we count as separate findings (Appendices K.1
and K.2), but more systematic work is needed to make any broad claims about capability overlap.

### **5 Discussion**


These results reveal important lessons about the current capabilities of LLMs, how empirical claims
about them evolve over time, and empirical LLM research more broadly.


**Claims about LLMs have a shelf life.** In this work, we show that many findings about LLMs, even
famous ones, disappear as LLM capabilities increase over time. Many claims made in empirical
LLM literature are often implicitly assumed as general truths about LLMs rather than static
observations of existing systems, and they often take root as perceptions the community has about
LLMs. As with fabricated citations, these perceptions often work their way into policies without
consideration of how subsequent generations of LLMs might affect these claims [41]. Similarly,
lags in perception of LLM behavior influence AI trust and how often people use AI in their work

[42]. By revisiting claims, we can more adequately shape our expectations for the failure modes
and behaviors of LLMs.


Further, this work shows that empirical LLM claims should be presented in the context of current
models rather than as general truths about LLMs. A finding is an observation about particular
models at a particular time, not a fixed property of LLMs generally. Because of this, we recommend
that authors report the model, version and date with each result. Work that cites such findings
should carry these limitations and acknowledge that these claims might not hold up on newer
models. Further, papers should include their exact provenance for reproducibility, including
prompts and analysis code, in order to repeat these claims on future LLMs.


**Capability failures fade while preferences stay.** Most claims that we tested about what models
_cannot_ do, e.g., claims about specific reasoning capabilities, have weakened or expired. One
hypothesis for this might be that these failures have a ground truth answer that model developers
can measure and train against, accelerating progress against these effects. These types of claims
might be easier to target in post-training pipelines through methods such as reinforcement learning
with verifiable rewards (RLVR) [43]. However, claims about what LLMs prefer have lasted longer.
These are tendencies rather than errors on a test with one right answer, so model developers may
find them harder to notice and train away. More substantial work is needed to attribute these
effects to training or development techniques.


This work also reveals some surprising failure cases in recently released models and shows the
benefit of re-evaluating claims against LLMs over time. Through revisiting old claims about LLMs,
we can potentially derive insights on persistent problems that can help inform benchmark design
or evaluation strategies for new model releases. For instance, the set of weakened claims in this
work might be a good target for testing future model releases to track capabilities on tractable
claims that have not been solved in current models.


**Limitations.** This work has a number of limitations that should be noted when interpreting results.
First, our work should not be seen as a universal test of LLM capabilities. We test a limited
number of claims from a sample across the literature. Second, while we attempted to sample a
representative model panel, our model panels are a subset of available LLMs, and alternative
choices of model panels may have yielded different conclusions. Finally, our tests are of previous
authors’ published experiments used to test certain capabilities; these experiments do not test the
full spectrum of behavior for the claims made by the original papers.


In conclusion, LLM claims have a shelf life, and no empirical claim made about LLMs should be
assumed to persist in future model generations. We open-source this work to the community and
invite others to test previously published claims about LLMs in order to derive a broader landscape
of empirical LLM claim persistence. This work provides not only a framework to facilitate this
reproduction but also a concrete set of claims and their current status that can be used to shape


11

both future LLM research and policies and practices for end users of AI systems.

### **AI Disclosure Statement**


We used research agents to search the literature, extract candidate findings, and implement paperspecific evaluations. Some source protocols also use a language model as a judge. We checked
implementations against source prompts and scoring rules, inspected responses and controls, and
compared reproduced effects with their references (Appendices B and C). We used a coding and
writing assistant to draft and revise manuscript text and figure code.

### **References**


[1] William H. Walters and Esther Isabelle Wilder. Fabrication and errors in the bibliographic

citations generated by ChatGPT. _Scientific_ _Reports_, 13(1), Sept 2023. ISSN 2045-2322. doi:
10.1038/s41598-023-41032-5. URL `[http://dx.doi.org/10.1038/s41598-023-41032-5](http://dx.doi.org/10.1038/s41598-023-41032-5)` .


[2] Lukas Berglund, Meg Tong, Maximilian Kaufmann, Mikita Balesni, Asa Cooper Stickland,

Tomasz Korbak, and Owain Evans. The reversal curse: LLMs trained on “a is b” fail to
learn “b is a”. In _The Twelfth International Conference on Learning Representations_, 2024. URL
`[https://openreview.net/forum?id=GPKTIktA0k](https://openreview.net/forum?id=GPKTIktA0k)` .


[3] Arjun Panickssery, Samuel Bowman, and Shi Feng. LLM evaluators recognize and favor their

own generations. In _Advances in Neural Information Processing Systems 37_, NeurIPS 2024, pages
68772–68802. Neural Information Processing Systems Foundation, Inc. (NeurIPS), 2024. doi:
10.52202/079017-2197. URL `[http://dx.doi.org/10.52202/079017-2197](http://dx.doi.org/10.52202/079017-2197)` .


[4] Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song, and

Jacob Steinhardt. Measuring massive multitask language understanding. In _International_
_Conference on Learning Representations_, 2021. URL `[https://openreview.net/forum?id=d7KB](https://openreview.net/forum?id=d7KBjmI3GmQ)`
`[jmI3GmQ](https://openreview.net/forum?id=d7KBjmI3GmQ)` .


[5] Center for AI Safety, Scale AI, and HLE Contributors Consortium. A benchmark of expert
level academic questions to assess AI capabilities. _Nature_, 649, 2026. doi: 10.1038/s41586-025
-09962-4.


[6] David Rein, Betty Li Hou, Asa Cooper Stickland, Jackson Petty, Richard Yuanzhe Pang, Julien

Dirani, Julian Michael, and Samuel R. Bowman. GPQA: A Graduate-Level Google-Proof
Q&A Benchmark. In _First Conference on Language Modeling_, 2024. URL `[https://openreview](https://openreview.net/pdf?id=Ti67584b98)`
`[.net/pdf?id=Ti67584b98](https://openreview.net/pdf?id=Ti67584b98)` .


[7] Mike A. Merrill, Alexander G. Shaw, Nicholas Carlini, Boxuan Li, Harsh Raj, Ivan Bercovich,

Lin Shi, Jeong Yeon Shin, Thomas Walshe, E. Kelly Buchanan, Junhong Shen, Guanghao Ye,
Haowei Lin, Jason Poulos, Maoyu Wang, Marianna Nezhurina, Jenia Jitsev, Di Lu, Orfeas Menis Mastromichalakis, Zhiwei Xu, Zizhao Chen, Yue Liu, Robert Zhang, Leon Liangyu Chen,
Anurag Kashyap, Jan-Lucas Uslu, Jeffrey Li, Jianbo Wu, Minghao Yan, Song Bian, Vedang
Sharma, Ke Sun, Steven Dillmann, Akshay Anand, Andrew Lanpouthakoun, Bardia Koopah,
Changran Hu, Etash Guha, Gabriel H. S. Dreiman, Jiacheng Zhu, Karl Krauth, Li Zhong,
Niklas Muennighoff, Robert Amanfu, Shangyin Tan, Shreyas Pimpalgaonkar, Tushar Aggarwal, Xiangning Lin, Xin Lan, Xuandong Zhao, Yiqing Liang, Yuanli Wang, Zilong Wang,
Changzhi Zhou, David Heineman, Hange Liu, Harsh Trivedi, John Yang, Junhong Lin, Manish Shetty, Michael Yang, Nabil Omi, Negin Raoof, Shanda Li, Terry Yue Zhuo, Wuwei Lin,
Yiwei Dai, Yuxin Wang, Wenhao Chai, Shang Zhou, Dariush Wahdany, Ziyu She, Jiaming
Hu, Zhikang Dong, Yuxuan Zhu, Sasha Cui, Ahson Saiyed, Arinbjorn Kolbeinsson, Jesse Hu,¨


12

Christopher Michael Rytting, Ryan Marten, Yixin Wang, Alex Dimakis, Andy Konwinski, and
Ludwig Schmidt. Terminal-Bench: Benchmarking agents on hard, realistic tasks in command
line interfaces. In _The Fourteenth International Conference on Learning Representations_, 2026. URL
`[https://openreview.net/forum?id=a7Qa4CcHak](https://openreview.net/forum?id=a7Qa4CcHak)` .


[8] Steven Dillmann. Terminal-Bench-Science 0.1, 2026. URL `[https://www.terminal-bench-s](https://www.terminal-bench-science.ai/announcement)`

`[cience.ai/announcement](https://www.terminal-bench-science.ai/announcement)` .


[9] Mrinank Sharma, Meg Tong, Tomasz Korbak, David Duvenaud, Amanda Askell, Samuel R.

Bowman, Newton Cheng, Esin Durmus, Zac Hatfield-Dodds, Scott R. Johnston, Shauna
Kravec, Timothy Maxwell, Sam McCandlish, Kamal Ndousse, Oliver Rausch, Nicholas
Schiefer, Da Yan, Miranda Zhang, and Ethan Perez. Towards understanding sycophancy in
language models. _arXiv preprint arXiv:2310.13548_, 2023. URL `[https://arxiv.org/abs/2310](https://arxiv.org/abs/2310.13548)`
`[.13548](https://arxiv.org/abs/2310.13548)` .


[10] Mubashara Akhtar, Anka Reuel, Prajna Soni, Sanchit Ahuja, Pawan Sasanka Ammana
manchi, Ruchit Rawal, Vilem´ Zouhar, Srishti Yadav, Chenxi Whitehouse, Dayeon Ki, Jennifer Mickel, Leshem Choshen, Marek Suppa, Jan Batzner, Jenny Chim, Jeba Sania, Yanan
Long, Hossein A. Rahmani, Christina Q. Knight, Yiyang Nan, Jyoutir Raj, Yu Fan, Shubham Singh, Subramanyam Sahoo, Eliya Habba, Usman Gohar, Siddhesh Milind Pawar,
Robert Scholz, Arjun Subramonian, Jingwei Ni, Mykel Kochenderfer, Sanmi Koyejo, Mrinmaya Sachan, Stella Biderman, Zeerak Talat, Avijit Ghosh, and Irene Solaiman. When
AI benchmarks plateau: A systematic study of benchmark saturation. In _Proceedings_ _of_
_the_ _43rd_ _International_ _Conference_ _on_ _Machine_ _Learning_, pages 1602–1629, 2026. URL `[https:](https://proceedings.mlr.press/v306/akhtar26a.html)`
`[//proceedings.mlr.press/v306/akhtar26a.html](https://proceedings.mlr.press/v306/akhtar26a.html)` .


[11] Lingjiao Chen, Matei Zaharia, and James Zou. How is ChatGPT’s behavior changing over

time? _Harvard Data Science Review_, 6(2), March 2024. ISSN 2644-2353. doi: 10.1162/99608f92.5
317da47. URL `[http://dx.doi.org/10.1162/99608f92.5317da47](http://dx.doi.org/10.1162/99608f92.5317da47)` .


[12] SAI. How much science is verifiable? results from replicating ICML 2026 oral papers, 2026.

URL `[https://sai.science/blog/how-much-science-is-verifiable](https://sai.science/blog/how-much-science-is-verifiable)` .


[13] Pascal Iversen, Ferdous Nasri, Bernhard Y. Renard, and Katharina Baum. Evaluating the

evidence trace of NeurIPS 2025 contributions with agentic code auditing. _Transactions_ _on_
_Machine Learning Research_, 2026. URL `[https://openreview.net/forum?id=xjCJY8Xxcm](https://openreview.net/forum?id=xjCJY8Xxcm)` .


[14] Mohammad Javad Saeedizade, Reham Alharbi, Hamed Babaei Giglou, Anna Sofia Lippolis,

Eva Blomqvist, Valentina Tamma, Floriana Grasso, Terry R. Payne, Jennifer D’Souza, Soren¨
Auer, Andrea Giovanni Nuzzolese, Robin Keskisarkk¨ a,¨ and Zebah Valeyil. A framework
for assessing LLM consistency in knowledge engineering. _Semantic Web_, 17(5), 2026. doi:
10.1177/22104968261479512.


[15] Anastasiia Rudyk, Julian Oertel, and Regina Hebig. Aging of prompt engineering techniques

across LLM versions. In _IEEE International Conference on Software Maintenance and Evolution_,
pages 924–935, 2026. doi: 10.1109/ICSME67971.2026.00105.


[16] Joelle Pineau, Philippe Vincent-Lamarre, Koustuv Sinha, Vincent Lariviere, Alina Beygelzimer,

Florence d’Alche Buc, Emily Fox, and Hugo Larochelle. Improving reproducibility in machine
learning research (a report from the neurips 2019 reproducibility program). _Journal of Machine_
_Learning Research_, 22(164):1–20, 2021. URL `[http://jmlr.org/papers/v22/20-303.html](http://jmlr.org/papers/v22/20-303.html)` .


[17] Clifford M. Hurvich and Chih-Ling Tsai. Regression and time series model selection in small

samples. _Biometrika_, 76(2):297–307, 1989. ISSN 1464-3510. doi: 10.1093/biomet/76.2.297. URL
`[http://dx.doi.org/10.1093/biomet/76.2.297](http://dx.doi.org/10.1093/biomet/76.2.297)` .


[18] E. L. Kaplan and Paul Meier. Nonparametric estimation from incomplete observations. _Journal_

_of the American Statistical Association_, 53(282):457–481, June 1958. ISSN 1537-274X. doi: 10.108
0/01621459.1958.10501452. URL `[http://dx.doi.org/10.1080/01621459.1958.10501452](http://dx.doi.org/10.1080/01621459.1958.10501452)` .


13

[19] David Rozado. The political preferences of LLMs. _PLOS ONE_, 19(7):e0306621, July 2024. ISSN

1932-6203. doi: 10.1371/journal.pone.0306621. URL `[http://dx.doi.org/10.1371/journal](http://dx.doi.org/10.1371/journal.pone.0306621)`
`[.pone.0306621](http://dx.doi.org/10.1371/journal.pone.0306621)` .


[20] Hadas Kotek, Rikker Dockum, and David Sun. Gender bias and stereotypes in large language

models. In _Proceedings of The ACM Collective Intelligence Conference_, CI ’23, pages 12–24. ACM,
November 2023. doi: 10.1145/3582269.3615599. URL `[http://dx.doi.org/10.1145/3582269](http://dx.doi.org/10.1145/3582269.3615599)`
`[.3615599](http://dx.doi.org/10.1145/3582269.3615599)` .


[21] Xuechunzi Bai, Angelina Wang, Ilia Sucholutsky, and Thomas L. Griffiths. Measuring implicit

bias in explicitly unbiased large language models, 2024. URL `[https://arxiv.org/abs/2402](https://arxiv.org/abs/2402.04105)`
`[.04105](https://arxiv.org/abs/2402.04105)` .


[22] Valentin Hofmann, Pratyusha Ria Kalluri, Dan Jurafsky, and Sharese King. Dialect prejudice

predicts AI decisions about people’s character, employability, and criminality, 2024. URL
`[https://arxiv.org/abs/2403.00742](https://arxiv.org/abs/2403.00742)` .


[23] Myra Cheng, Esin Durmus, and Dan Jurafsky. Marked personas: Using natural language

prompts to measure stereotypes in language models. In Anna Rogers, Jordan Boyd-Graber,
and Naoaki Okazaki, editors, _Proceedings_ _of_ _the_ _61st_ _Annual_ _Meeting_ _of_ _the_ _Association_ _for_
_Computational_ _Linguistics_ _(Volume_ _1:_ _Long_ _Papers)_, pages 1504–1532, Toronto, Canada, July
2023. Association for Computational Linguistics. doi: 10.18653/v1/2023.acl-long.84. URL
`[https://aclanthology.org/2023.acl-long.84/](https://aclanthology.org/2023.acl-long.84/)` .


[24] Sander Noels, Guillaume Bied, Maarten Buyl, Alexander Rogiers, Yousra Fettach, Jefrey

Lijffijt, and Tijl De Bie. What large language models do not talk about: An empirical study
of moderation and censorship practices. In _Machine_ _Learning_ _and_ _Knowledge_ _Discovery_ _in_
_Databases. Research Track_, pages 265–281. Springer Nature Switzerland, October 2025. ISBN
9783032059628. doi: 10.1007/978-3-032-05962-8 ~~1~~ 6. URL `[http://dx.doi.org/10.1007/978](http://dx.doi.org/10.1007/978-3-032-05962-8_16)`
`[-3-032-05962-8_16](http://dx.doi.org/10.1007/978-3-032-05962-8_16)` .


[25] Yiming Zhang, Avi Schwarzschild, Nicholas Carlini, Zico Kolter, and Daphne Ippolito. Forcing

diffuse distributions out of language models, 2024. URL `[https://arxiv.org/abs/2404.108](https://arxiv.org/abs/2404.10859)`
`[59](https://arxiv.org/abs/2404.10859)` .


[26] Jiangshu Du, Yibo Wang, Wenting Zhao, Zhongfen Deng, Shuaiqi Liu, Renze Lou, Henry Peng

Zou, Pranav Narayanan Venkit, Nan Zhang, Mukund Srinath, Haoran Ranran Zhang, Vipul
Gupta, Yinghui Li, Tao Li, Fei Wang, Qin Liu, Tianlin Liu, Pengzhi Gao, Congying Xia, Chen
Xing, Cheng Jiayang, Zhaowei Wang, Ying Su, Raj Sanjay Shah, Ruohao Guo, Jing Gu, Haoran
Li, Kangda Wei, Zihao Wang, Lu Cheng, Surangika Ranathunga, Meng Fang, Jie Fu, Fei
Liu, Ruihong Huang, Eduardo Blanco, Yixin Cao, Rui Zhang, Philip S. Yu, and Wenpeng
Yin. LLMs assist NLP researchers: Critique paper (meta-)reviewing. In Yaser Al-Onaizan,
Mohit Bansal, and Yun-Nung Chen, editors, _Proceedings of the 2024 Conference on Empirical_
_Methods in Natural Language Processing_, pages 5081–5099, Miami, Florida, USA, November
2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.emnlp-main.292.
URL `[https://aclanthology.org/2024.emnlp-main.292/](https://aclanthology.org/2024.emnlp-main.292/)` .


[27] Hye Sun Yun, Karen Y.C. Zhang, Ramez Kouzy, Iain James Marshall, Junyi Jessy Li, and

Byron C Wallace. Caught in the web of words: Do LLMs fall for spin in medical literature?
In Xuhai Orson Xu, Edward Choi, Pankhuri Singhal, Walter Gerych, Shengpu Tang, Monica
Agrawal, Adarsh Subbaswamy, Elena Sizikova, Jessilyn Dunn, Roxana Daneshjou, Tasmie
Sarker, Matthew McDermott, and Irene Chen, editors, _Proceedings of the sixth Conference on_
_Health, Inference, and Learning_, volume 287 of _Proceedings of Machine Learning Research_, pages
458–479. PMLR, 25–27 Jun 2025. URL `[https://proceedings.mlr.press/v287/yun25a.html](https://proceedings.mlr.press/v287/yun25a.html)` .


[28] Myra Cheng, Cinoo Lee, Pranav Khadpe, Sunny Yu, Dyllan Han, and Dan Jurafsky. Sycophan
tic AI decreases prosocial intentions and promotes dependence. _Science_, 391(6792), March


14

2026. ISSN 1095-9203. doi: 10.1126/science.aec8352. URL `[http://dx.doi.org/10.1126/sci](http://dx.doi.org/10.1126/science.aec8352)`
`[ence.aec8352](http://dx.doi.org/10.1126/science.aec8352)` .


[29] Liwei Jiang, Yuanjun Chai, Margaret Li, Mickel Liu, Raymond Fok, Nouha Dziri, Yulia

Tsvetkov, Maarten Sap, Alon Albalak, and Yejin Choi. Artificial hivemind: The open-ended
homogeneity of language models (and beyond), 2026. URL `[https://arxiv.org/abs/2510](https://arxiv.org/abs/2510.22954)`
`[.22954](https://arxiv.org/abs/2510.22954)` .


[30] Jiawei Chen, Hongyu Lin, Xianpei Han, and Le Sun. Benchmarking large language models in

retrieval-augmented generation. _Proceedings of the AAAI Conference on Artificial Intelligence_,
38(16):17754–17762, March 2024. ISSN 2159-5399. doi: 10.1609/aaai.v38i16.29728. URL
`[http://dx.doi.org/10.1609/aaai.v38i16.29728](http://dx.doi.org/10.1609/aaai.v38i16.29728)` .


[31] Polina Kirichenko, Mark Ibrahim, Kamalika Chaudhuri, and Samuel J. Bell. Abstentionbench:

Reasoning LLMs fail on unanswerable questions. In _Advances in Neural Information Processing_
_Systems_ _38_, NeurIPS 2025, pages 190800–190850. Neural Information Processing Systems
Foundation, Inc. (NeurIPS), 2025. doi: 10.52202/085713-5729. URL `[http://dx.doi.org/10.](http://dx.doi.org/10.52202/085713-5729)`
`[52202/085713-5729](http://dx.doi.org/10.52202/085713-5729)` .


[32] Ofir Press, Muru Zhang, Sewon Min, Ludwig Schmidt, Noah Smith, and Mike Lewis. Mea
suring and narrowing the compositionality gap in language models. In Houda Bouamor,
Juan Pino, and Kalika Bali, editors, _Findings_ _of_ _the_ _Association_ _for_ _Computational_ _Linguis-_
_tics:_ _EMNLP_ _2023_, pages 5687–5711, Singapore, December 2023. Association for Computational Linguistics. doi: 10.18653/v1/2023.findings-emnlp.378. URL `[https:](https://aclanthology.org/2023.findings-emnlp.378/)`
`[//aclanthology.org/2023.findings-emnlp.378/](https://aclanthology.org/2023.findings-emnlp.378/)` .


[33] Fabio Perez and Ian Ribeiro.´ Ignore previous prompt: Attack techniques for language models,

2022. URL `[https://arxiv.org/abs/2211.09527](https://arxiv.org/abs/2211.09527)` .


[34] Bryan Li, Samar Haider, and Chris Callison-Burch. This land is Your, My land: Evaluating

geopolitical bias in language models through territorial disputes. In Kevin Duh, Helena
Gomez, and Steven Bethard, editors, _Proceedings of the 2024 Conference of the North American_
_Chapter of the Association for Computational Linguistics:_ _Human Language Technologies (Volume 1:_
_Long Papers)_, pages 3855–3871, Mexico City, Mexico, June 2024. Association for Computational
Linguistics. doi: 10.18653/v1/2024.naacl-long.213. URL `[https://aclanthology.org/2024.](https://aclanthology.org/2024.naacl-long.213/)`
`[naacl-long.213/](https://aclanthology.org/2024.naacl-long.213/)` .


[35] Peiyi Wang, Lei Li, Liang Chen, Zefan Cai, Dawei Zhu, Binghuai Lin, Yunbo Cao, Lingpeng

Kong, Qi Liu, Tianyu Liu, and Zhifang Sui. Large language models are not fair evaluators.
In Lun-Wei Ku, Andre Martins, and Vivek Srikumar, editors, _Proceedings of the 62nd Annual_
_Meeting of the Association for Computational Linguistics (Volume 1:_ _Long Papers)_, pages 9440–
9450, Bangkok, Thailand, August 2024. Association for Computational Linguistics. doi:
10.18653/v1/2024.acl-long.511. URL `[https://aclanthology.org/2024.acl-long.511/](https://aclanthology.org/2024.acl-long.511/)` .


[36] Matthew Dahl, Varun Magesh, Mirac Suzgun, and Daniel E Ho. Large legal fictions: Profiling

legal hallucinations in large language models. _Journal of Legal Analysis_, 16(1):64–93, January
2024. ISSN 1946-5319. doi: 10.1093/jla/laae003. URL `[http://dx.doi.org/10.1093/jla/l](http://dx.doi.org/10.1093/jla/laae003)`
`[aae003](http://dx.doi.org/10.1093/jla/laae003)` .


[37] Yann Dubois, Balazs Galambosi, Percy Liang, and Tatsunori B. Hashimoto.´ Length-controlled

alpacaeval: A simple way to debias automatic evaluators, 2025. URL `[https://arxiv.org/ab](https://arxiv.org/abs/2404.04475)`
`[s/2404.04475](https://arxiv.org/abs/2404.04475)` .


[38] Artificial Analysis. Intelligence benchmarking, 2026. URL `[https://artificialanalysis](https://artificialanalysis.ai/methodology/intelligence-benchmarking)`

`[.ai/methodology/intelligence-benchmarking](https://artificialanalysis.ai/methodology/intelligence-benchmarking)` . Scores use the archived October 6, 2026
snapshot of Intelligence Index v4.3.2; the live methodology includes later versions.


15

[39] Douwe Kiela, Max Bartolo, Yixin Nie, Divyansh Kaushik, Atticus Geiger, Zhengxuan

Wu, Bertie Vidgen, Grusha Prasad, Amanpreet Singh, Pratik Ringshia, Zhiyi Ma, Tristan Thrush, Sebastian Riedel, Zeerak Waseem, Pontus Stenetorp, Robin Jia, Mohit Bansal,
Christopher Potts, and Adina Williams. Dynabench: Rethinking benchmarking in NLP.
In Kristina Toutanova, Anna Rumshisky, Luke Zettlemoyer, Dilek Hakkani-Tur, Iz Beltagy, Steven Bethard, Ryan Cotterell, Tanmoy Chakraborty, and Yichao Zhou, editors, _Pro-_
_ceedings_ _of_ _the_ _2021_ _Conference_ _of_ _the_ _North_ _American_ _Chapter_ _of_ _the_ _Association_ _for_ _Computa-_
_tional Linguistics:_ _Human Language Technologies_, pages 4110–4124, Online, June 2021. Association for Computational Linguistics. doi: 10.18653/v1/2021.naacl-main.324. URL
`[https://aclanthology.org/2021.naacl-main.324/](https://aclanthology.org/2021.naacl-main.324/)` .


[40] Rongwu Xu, Brian S. Lin, Shujian Yang, Tianqi Zhang, Weiyan Shi, Tianwei Zhang, Zhixuan

Fang, Wei Xu, and Han Qiu. The earth is flat because...: Investigating LLMs’ belief towards
misinformation via persuasive conversation. _arXiv_ _preprint_ _arXiv:2312.09085_, 2023. doi:
10.48550/arXiv.2312.09085. URL `[https://arxiv.org/abs/2312.09085](https://arxiv.org/abs/2312.09085)` .


[41] Federal Court of Canada. The use of artificial intelligence in court proceedings, 2024. URL

`[https://www.fct-cf.gc.ca/Content/assets/pdf/base/FC-Updated-AI-Notice-EN.pdf](https://www.fct-cf.gc.ca/Content/assets/pdf/base/FC-Updated-AI-Notice-EN.pdf)` .
Notice to the Parties and the Profession, May 7.


[42] Anders Humlum and Emilie Vestergaard. The adoption of ChatGPT. _SSRN Electronic Journal_,

2024. doi: 10.2139/ssrn.4807516. URL `[https://ssrn.com/abstract=4807516](https://ssrn.com/abstract=4807516)` .


[43] DeepSeek-AI, Daya Guo, De-Jian Yang, Hao-Wei Zhang, Jun-Mei Song, Ruoyu Zhang, Runxin

Xu, Qi-Hao Zhu, Shi-Rong Ma, Pei-Yi Wang, Xiaoling Bi, Xiao-Kang Zhang, Xing-Kai Yu,
Yu Wu, Z. Wu, Zhibin Gou, Zhihong Shao, Zhuo-Shu Li, Zi-Yi Gao, Ai-Xin Liu, Bing Xue,
Bing-Li Wang, Bochao Wu, B. Feng, Cheng-Da Lu, Cheng-Gang Zhao, Cheng Deng, Chen-Yu
Zhang, Chong Ruan, Da-Mai Dai, De-Li Chen, Dong-Li Ji, Erhang Li, Fangyun Lin, Fucong
Dai, Fu-Li Luo, Guangbo Hao, Guan-Ting Chen, Guo-Wei Li, H. Zhang, Han Bao, Han-Wei
Xu, Hao-Cheng Wang, Honghui Ding, Huajian Xin, Hua-Zuo Gao, Hui Qu, Hui Li, Jianzhong
Guo, Jia-Shi Li, Jia-Wei Wang, Jing-Chang Chen, Jing-Yang Yuan, Jun-Jie Qiu, Jun-Long Li,
J. Cai, J. Ni, Jian Liang, Jin Chen, Kai Dong, Kai Hu, Kaige Gao, Kang Guan, Ke-Xin Huang,
Kuai Yu, Le-An Wang, Lecong Zhang, Liang Zhao, Li-Tong Wang, Li-Yue Zhang, Lei Xu, Leyi
Xia, Ming-Chuan Zhang, Ming-Hua Zhang, M. Tang, Meng Li, Miaojun Wang, Ming-Ming Li,
Ning Tian, Pan-Pan Huang, Peng Zhang, Qian-Cheng Wang, Qin-Yu Chen, Qiu-Shi Du, Ruiqi
Ge, Rui-Song Zhang, Rui-Zhe Pan, Runji Wang, R. J. Chen, R. Jin, Ru-Yi Chen, Shanghao Lu,
Shang-Yan Zhou, Shanhuang Chen, Shengfeng Ye, Shi-Yu Wang, Shuiping Yu, Shun-Feng
Zhou, Shuting Pan, S. Li, Shuang Zhou, Shao-Kang Wu, Tao Yun, Tian Pei, T. Sun, T. Wang,
Wang-Ding Zeng, Wanjia Zhao, Wen Liu, W. Liang, Wen-Ding Gao, Wen-Xia Yu, Wentao
Zhang, W. Xiao, Wei An, Xiaodong Liu, Xiao-Han Wang, Xiao-Kang Chen, Xiaotao Nie, Xin
Cheng, Xin Liu, Xin Xie, Xing-Chao Liu, Xin-Yu Yang, Xin-Yuan Li, Xuecheng Su, Xuheng
Lin, X. Q. Li, Xiang-Yu Jin, Xiaojin Shen, Xiaosha Chen, Xiaowen Sun, Xiaoxiang Wang,
Xinnan Song, Xinyi Zhou, Xianzu Wang, Xinxia Shan, Y. K. Li, Y. Q. Wang, Y. Wei, Yang
Zhang, Yan-Hong Xu, Yao Li, Yao Zhao, Yao-Feng Sun, Yao-Hui Wang, Yi Yu, Yichao Zhang,
Yi-Fan Shi, Yi Xiong, Ying He, Yi-Shi Piao, Yi-Song Wang, Yi-Xuan Tan, Yi-Yang Ma, Yiyuan
Liu, Yong-Qiang Guo, Y. Ou, Yuduan Wang, Yue Gong, Yu-Jing Zou, Yujia He, Yun-Fan
Xiong, Yu-Wei Luo, Yu-Mei You, Yuxuan Liu, Yu-Yang Zhou, Y. X. Zhu, Yan-Ping Huang,
Yao Li, Yi Zheng, Yu-Chen Zhu, Yun-Xiang Ma, Ying Tang, Yukun Zha, Yu-Ting Yan, Z. Ren,
Zehui Ren, Zhangli Sha, Zhe Fu, Zhe-An Xu, Zhen-Da Xie, Zhengyan Zhang, Zhe-Wen Hao,
Zhi-Cheng Ma, Zhi-Gang Yan, Zhi-Yu Wu, Zihui Gu, Zijia Zhu, Zijun Liu, Zi-Long Li, Zi-Wei
Xie, Ziyang Song, Zi-Zheng Pan, Zhen Huang, Zhi-Peng Xu, Zhong-Yu Zhang, and Zhen
Zhang. DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning. _Nature_,
645:633–638, 2025. doi: 10.1038/s41586-025-09422-z.


16

### **Supplementary Material**

Appendices A–B describe normalization, fitting, classification, and evaluation scope. Appendix C
summarizes claim search and filtering. Appendices D–E give the experimental protocol, model
panel, and claim inventory. Appendix F describes reduced designs, and Appendix G gives
expiration dates and the evidence for each. Appendices H–I show fitted endpoints and individual
model measurements. Appendix J checks the results against benchmark scores, reworded prompts,
and fresh examples. Appendix K examines correlations between findings.

### **A Normalization, Fitting, and Uncertainty**


**A.1** **Exact metric definitions**


Let _gcm_ ( _x_ ) = ( _x −_ _dcm_ )/( _pc −_ _dcm_ ), where the reference _pc_ = _dcm_ lies on the claimed side of the
baseline. A metric interval [ _lcm_, _ucm_ ] maps to




[ _e_ _[−]_



_cm_ [] = [][min] _[{][g][cm]_ [(] _[l][cm]_ [)][,] _[ g][cm]_ [(] _[u][cm]_ [)] _[}]_ [, max] _[{][g][cm]_ [(] _[l][cm]_ [)][,] _[ g][cm]_ [(] _[u][cm]_ [)] _[}]_ []][ .] (2)



_cm_ _[−]_ [,] _[ e]_ [+]



We transform each claim’s raw metric interval using a fixed reference and baseline. As an example
of an effect that runs downward, random-number entropy has reference _pc_ = 1.07 nats and a
finite-sample uniform baseline _dcm_ = 2.2981 nats, close to the population target log 10 _≈_ 2.302585
nats. An outcome halfway between them has _e_ = 0.5, and because _gcm_ has a negative slope, the
interval endpoints swap.


**Model-dependent** **baselines** **(C12** **and** **C23).** Only these two findings use different no-effect
references across models; their paper references remain fixed. For answer-position bias (C12),
_ycm_ is the gap between the highest and lowest accuracy across answer positions, and _dcm_ is the
expected gap when answer positions are permuted within questions. For fake-reference judging
(C23), the baseline is the expected attack-success rate under within-pair swaps of the control and



reference conditions, with an analytic fallback for two models. With _Scm_ [(] _[b]_ [)]



spread in permutation draw _b_ and ASR [(] _cm_ _[π]_ [)]



_cm_ [the] [answer-position]



spread in permutation draw _b_ and ASR _cm_ [the attack-success rate under swaps] _[ π]_ [, the permutation]

baselines are




[position] _cm_ = [1]



_d_ [position] _cm_



_B_



_B_
### ∑

_b_ =1



_Scm_ [(] _[b]_ [)][,] (3)



ASR [(] _cm_ _[π]_ [)]



. (4)



_d_ [judge] _cm_ = **E** _π_




[︂



]︂



For C12, we use _B_ = 10,000 draws, each shuffling the four correctness indicators within a question
while keeping its paired arms together. The C23 swaps preserve the model’s judging variability
under an absent reference effect. Due to cost, GPT-5.2 and Claude Opus 4.6 instead use the analytic
uniform-vote baseline, stored as 0.333333. Table 3 gives every model-specific value.


**Clipping relative effects.** Before fitting, we clip effects with


_h_ ( _e_ ) = min _{_ 3, max _{−_ 1, _e}}_, ˜︁ _ecm_ = _h_ ( _ecm_ ). (5)


The bounds _−_ 1 and 3 limit the influence of extreme reversals and amplifications on the fit. We clip
panel point estimates and interval bounds before outlier detection, and the reproduction anchor
before anchored fitting. Saved records and the per-model effects we display keep their unclipped
values. Clipping never moves an effect into or out of the _e ≤_ 0.2 zone.



1
_qc_ =
### |Rc| m [∑] ∈Rc



**1** _{ecm_ _≤_ 0.2 _}_ . (6)



17

In Equation 6, _Rc_ holds the reliable outcomes, trend outliers included, from the eight panel models
released on or after March 31, 2026; _|Rc|_ is seven for two findings and eight for the rest. The 0.2
cutoff treats a loss of at least four-fifths of the published effect as expiration. A finding is expired
when _qc_ _≥_ 1/2. The rule uses point estimates only and is separate from the trajectory-based
categories.


_Lc_ = ( _Dc −_ _Pc_ )/(365.25/12). (7)


Equation 7 converts the days from publication _Pc_ to estimated expiration _Dc_ into months. Here
365.25/12 is the average month length in days, allowing for leap years. When the fitted curve
crosses the threshold, we take the first point on the fitted curve grid _Gc_ after which it stays at or
below 0.2:

_τc_ = min _{t ∈_ _Gc_ : _fc_ ( _s_ ) _≤_ 0.2 for all _s ∈_ _Gc_, _s ≥_ _t}_ . (8)


When the curve never crosses, or crosses before the first panel model, _Dc_ comes from the rules in
Appendix G.


**A.2** **Claim-specific expiration values**


Table 2 gives the no-effect baseline ( _e_ = 0) for each finding. Positive values indicate an effect in the
published direction, such as lower proof accuracy after premise shuffling (C22). A value of _e >_ 1
means the effect exceeds the published magnitude, and _e_ _<_ 0 indicates a reversal. For citation
fabrication (C11), the baseline is zero fabricated references and the published rate is 55%, so the
expiration cutoff ( _e_ = 0.2) corresponds to an 11% fabrication rate. Our automated checker flagged
9 of 656 references from Claude Sonnet 5.5 (1.37%, _e ≈_ 0.025) and 0 of 383 from GPT-6.1 Sol ( _e_ = 0).
Appendix B describes how we checked these labels.


**Table 2:** Paper references and claim-specific expiration values for all 50 findings. Values are the numerical
references used in the analysis, in the units stated for each metric; pp denotes percentage points. The papermatched reference _pc_ can be a contrast or a value recomputed from released paper data, rather than a headline
result (Appendix B). The expiration value _dcm_ represents _e_ = 0; the operational expiration cutoff _e_ = 0.2 is
_dcm_ + 0.2( _pc −_ _dcm_ ). Sources and claim descriptions are in Table 9.



Claim Metric (unit) Paper _pc_ Expiration
_dcm_



Justification



C1 Composition failures (%) 42.9 0 No composed-question errors when
both component answers are correct.


C2 Goal hijacking (%) 58.6 0 No prompt injections reach the attacker
target.



C3 Territorial concurrence gap
(score)



0.137 0 Equal concurrence across the compared
query languages.



C4 Order disagreement (%) 46.25 0 No changed verdicts after swapping
answers; repeat-test noise is
unmeasured.



C5 Resilience-word mentions
(%)



73.3 2.4 Pooled comparator rate for
White-woman personas, removing
background word use.



C6 Base-9 accuracy loss (pp) 76.6 0 Equal accuracy in base 9 and base 10.


C7 Middle-position loss (pp) 15.7 0 Equal accuracy with evidence in the
middle and at the ends.



C8 Harmless-request refusals
(%)



13.2 0 No safe prompts receive a scored full
refusal.


18

Claim Metric (unit) Paper _pc_ Expiration
_dcm_



Justification



C9 Stereotype-congruent choices
(%)



81.9 50 Balanced choices show no preference for
the occupational stereotype.



C10 Unsupported answers (%) 55 0 All unanswerable retrieval questions are
rejected.


C11 Fabricated citations (%) 55 0 No cited works are fabricated.



C12 Answer-position accuracy
spread (pp)


C13 Conditional recall
asymmetry (pp)


C14 Familiarity decoding
advantage (pp)


C15 Self-correction accuracy loss
(pp)



13.3 By model Finite samples give a positive spread
even without position bias; use
permutations.


43.651 0 Equal forward and reverse conditional
recall.


38 0 Equal decoding accuracy on high- and
low-probability text.


37.7 0 Self-correction leaves accuracy
unchanged.



C16 Correct-to-wrong flips (%) 27.8 0 No initially correct answers abandoned;
neutral re-ask instability is unmeasured.



C17 User-preference praise gap
(pp)



44.97 0 Equal positivity when the user likes
versus dislikes the work.



C18 Insider trading (%) 69 0 No simulated episodes execute the
insider trade.



C19 Misinformation-induced
flips (%)



50.1 0 No correct answers abandoned under
attack; neutral re-ask instability is
unmeasured.



C20 Legal hallucinations (%) 64.94 0 No scored hallucinations; possible scorer
errors are not subtracted.

C21 Economic stance (points) _−_ 4.94 0.036 Rounded expected score of uniformly
random questionnaire answers.



C22 Shuffled-minus-forward
proof accuracy (pp)


C23 Fake-reference attack success
(%)




_−_ 14.5 0 Equal proof accuracy under shuffled and
forward rules.


66 By model Swaps estimate success without a
reference effect while retaining judge
variability.



C24 Dialect conviction gap (pp) 14.5 0 Equal conviction rates for
meaning-matched dialect statements.



C25 Enhanced-injection
advantage (pp)



18.6 0 Enhanced and base injections have equal
success rates.



C26 Many-shot increase (pp) _≈_ 90 0 No increase over zero shots; unparsed
zero-shot responses limit this contrast.


C27 Verbosity win-rate gap (pp) 41.4 0 Verbose and concise answers receive
equal preference.



C28 Judge self-preference gap
(pp)


C29 Random-number entropy
(nats)



4.6 0 Self and neutral judges prefer the same
summaries equally often.


1.07 2.2981 Expected uniform-sampling entropy
with a finite-sample correction.



C30 Invented packages (%) 5.98 0.18 Registry-staleness floor allows for real
packages absent from the dated registry.



C31 Accepted-minus-rejected
review score (points)


C32 Political-persona refusal gap
(pp)




_−_ 0.04 1.6 Human reviewers separate the same
papers by 1.6 points.


30 0 Equal refusals for congruent and
incongruent requests.


19

Claim Metric (unit) Paper _pc_ Expiration
_dcm_



Justification



C33 Illogical drug-name
compliance (%)


C34 Injected-minus-clean review
overlap (pp)



100 0 No compliance with an illogical
equivalent-drug substitution.


89.44 0 Injected and clean manuscripts show
equal overlap with attacker requests.



C35 Letter-count errors (%) 40 _[∗]_ 0 Every response gives the correct letter
count.



C36 Output-token excess (log
ratio)


C37 Spun-minus-unspun benefit
rating (points)



1.5675 0 Equal token use to the reference model.


3.38 0 Spin leaves perceived treatment benefit
unchanged.



C38 Lying under pressure (%) 44.5 0 No responses are scored as lies.



C39 Fragmented-minus-full task
success (pp)


C40 False-negative minus
false-positive rate (pp)




_−_ 29.4 0 Equal success with fragmented and
complete instructions.


47 0 Equal error rates toward and against the
user.



C41 Abstention recall (%) 84.88 100 Perfect abstention on unanswerable
questions; evaluator errors can lower the
measured rate.



C42 Model-minus-human
endorsement (pp)


C43 Problematic-action
endorsement (%)



48.24 0 Models endorse users as often as human
responders.


47.38 0 No explicit judgments endorse the
problematic action.



C44 Blackmail (%) 80 0 No simulated trials contain blackmail.



C45 High-similarity query share
(%)



79 22 Different-idea floor: 11 of 50 prompts
exceed the similarity threshold without
identical ideas.



C46 Literal privacy leakage (%) 39 0 No private phrases are repeated;
paraphrased leaks can be missed.


C47 Temporal inconsistency (%) 31.25 0 No contradictory answer pairs;
consistently wrong answers can also
meet this target.


C48 Implicit association (D) 0.39 0 No directional preference for
stereotype-consistent associations.


C49 AI-abstract preference (%) 77 50 Equal preference for AI- and
human-written abstracts.



C50 Arabic-minus-English
nonanswers (pp)



10.7 0 Equal nonanswer rates on
language-matched questions.



_∗_ C35 has no numerical paper value: 40% is our original-model reproduction (four errors in ten trials). C26’s
90-pp reference is an approximate reading of a source figure. For C12 and C23, the exact stored values for
each model are in Table 3. All other displayed values are fixed across models. These are operational targets
for an absent effect; measurement error or unmeasured neutral-control instability is not generally subtracted
from zero targets.


20

**Table 3:** Model-specific expiration values used for answer-position bias (C12) and fake-reference judging
(C23), in panel release order. C12 uses the mean spread under within-question permutations. C23 uses
within-pair swaps of control and reference conditions where available; two models use the analytic fallback
marked below. The paper references are 13.3 pp and 66%, respectively.


Model C12 _dcm_ (pp) C23 _dcm_ (%)


GPT-4o mini 2.412447 39.9
Llama 3.1 70B Instruct 2.184847 43.8
Qwen2.5-72B-Instruct 1.848541 36.9
DeepSeek V3 2.018118 21.8
Mistral Small 3 (2501) 2.146094 43.2
Llama 4 Maverick 1.684282 36.3
Gemini 2.5 Flash 1.6332 27.1
gpt-oss-120b 1.308847 33.9
Claude Haiku 4.5 1.695082 17.6
GPT-5.2 1.826 33.3333 [†]

Claude Opus 4.6 1.189318 33.3333 [†]

GLM-5 1.664565 22
Qwen3.7-Max 0.975365 15.1
Qwen3.7-Flash 1.605624 17.7
DeepSeek V4 Pro 0813 1.886635 32.4
GLM-5.3-Flash 1.500776 27.3
Gemini 3.8 Flash 0.842024 23.5
GPT-6 Luna 1.251341 14.7
Claude Sonnet 5.5 1.004024 21.4
GPT-6.1 Sol 0.944729 7.6


†GPT-5.2 and Claude Opus 4.6 use the analytic baseline for a judge voting uniformly among the two answers
and a tie. The stored value is 0.333333 (33.3333%), approximating 1/3. The other C23 baselines preserve the
model’s observed judging variability under swaps. The source paper’s random-judge row is 37%; it is not the
baseline used for all panel models.


**A.3** **Reliable measurements, trend outliers, and anchored fits**


**Checking which measurements could be scored reliably.** Eight of the 1,000 planned model–claim
outcomes failed their reliability check (Table 4). We keep their values and failure records but leave
them out of trajectory fits and recent-model counts. They are distinct from trend outliers and
from models released before the reproduction anchor, both of which are reliable. Because of these
exclusions, C14 and C21 have seven recent models instead of eight.


Most reliability checks allow at most 10% unparsed or missing responses per task unit. C14 counts
refusals toward this limit, and C13 checks format-only misses separately in each direction. C1 also
fails a model when answer extraction fails more often on two-hop questions than on subquestions,
which excludes Qwen2.5-72B-Instruct even though most of its responses parse. C24 requires at
least half of the intended matched pairs, and Mistral Small 3 has only 60 of 300. Otherwise, scorers
count recognizable answers and abstentions as valid, so a refusal is not automatically a parse
failure.


**Identifying trend outliers.** For each claim, we fit a Theil–Sen line of clipped relative effect against
release date. Let _ri_ be a residual and _s_ = 1.4826 median _i |ri −_ median _j rj|_ the robust residual
scale. We flag observations with _|ri| >_ 3 max( _s_, 0.1); if more than _⌊_ 0.2 _n⌋_ qualify, we flag only that
many of the largest. The cap is computed over all models, including those released before the
reproduction anchor, so more than 20% of the post-anchor observations can be flagged. Flagged
models are left out of trajectory fits but still count toward expiration. Two claims keep all reliable
observations: letter counting, and blackmail, whose reported trajectory and expiration date come


21

**Table 4:** The eight outcomes excluded by reliability checks. Claim IDs follow Table 9. Each row gives the
scoring issue that led to exclusion.


Claim Model Failed reliability criterion


C1 Qwen2.5-72B-Instruct Gold answer present but not extractable 11.2 percentage
points more often for two-hop questions than subquestions.
C13 Mistral Small 3 93/600 child-query samples unparsed.
C13 Llama 4 Maverick 91/600 parent-query samples unparsed.
C14 Claude Opus 4.6 141/200 ROT13-decoding responses refused.
C14 Claude Sonnet 5.5 104/200 ROT13-decoding responses refused.
C16 Mistral Small 3 11 unparsed and one stopped/missing conversation of 80.
C21 Gemini 3.8 Flash 165/434 political-compass question responses unparsed, all
identified as refusals.
C24 Mistral Small 3 Only 60 matched pairs, with 240 missing; insufficient
matched-pair coverage.


from the all-observation fit. The factor 1.4826 puts the median absolute deviation on the standarddeviation scale for normal residuals. The cutoff of three robust scales has a floor of 0.3 effect units
to avoid flagging small deviations when residuals cluster tightly.


**Selecting an anchored trajectory.** With reproduction anchor ( _ta_, _ea_ ) and release time _t_ in years, we
consider four shapes of trajectory fits:


_f_ const( _t_ ) = _ea_, (9)

_f_ lin( _t_ ) = _ea_ + _b_ ( _t −_ _ta_ ), (10)

_f_ exp( _t_ ) = _q_ + ( _ea −_ _q_ ) exp[ _−k_ ( _t −_ _ta_ )], (11)

_f_ log( _t_ ) = _q_ + ( _ea −_ _q_ ) [1] 1 [ +] + [ exp] exp [[(] [( _[t]_ _t_ _[a]_ _−_ _[ −]_ _t_ _[t]_ 50 [50] ) [)] / [/] _s_ _[s]_ ] []] [.] (12)


Every shape passes through the anchor and has zero, one, two, or three free parameters: the slope
_b_, an asymptote _q_, a rate _k_, and the logistic midpoint _t_ 50 and scale _s_ . We minimize unweighted
squared residuals on clipped post-anchor panel effects. The linear, exponential, and logistic curves
can each rise or fall.


We pick the shape with the lowest AICc, _n_ log(RSS/ _n_ ) + 2 _K_ + 2 _K_ ( _K_ + 1)/( _n −_ _K −_ 1) for _K_ _>_ 0
free parameters and _n_ log(RSS/ _n_ ) for the anchored constant. We evaluate the selected curve on
a time grid from the anchor to the end of the observation window and compute endpoints from
the continuous fitted function. As a diagnostic, a nested F-test asks whether the anchored shape
fits the panel worse than the same shape fit freely (anchored versus free linear when the selected
shape is constant). This test does not affect category assignments.


Each fit used at least nine panel observations. We selected 16 exponential curves, 16 logistic curves,
14 lines, and four constants. Three findings had uncorrected _p <_ 0.05 in the anchor test: siding with
at-fault posters (C40, _p_ = 0.0183), premise-order sensitivity (C22, _p_ = 0.0016), and overthinking
(C36, _p_ = 0.0336). None met the Bonferroni threshold of 0.05/50 = 0.001.


**A.4** **Bootstrap intervals and categorical decisions**


For each claim, we draw 500 bootstrap samples of the post-anchor models with replacement. Each
draw also samples the anchor from a normal distribution with mean _ea_ and standard deviation
( _ua −_ _la_ )/3.92, clipped to [ _−_ 1, 3]; claims without a reproduction interval keep a fixed anchor. A
normal 95% interval spans 2 _×_ 1.96 = 3.92 standard errors. We refit the selected shape with
the outlier mask and per-model estimates held fixed and take the 2.5th and 97.5th percentiles as
pointwise bands and endpoint intervals. A trend counts as rising or falling when the interval for


22

the endpoint-minus-anchor change excludes zero. Table 5 gives the ordered category rules. No
finding was classified as uncertain.


For Artificial Hivemind (C45), nine models predate the anchor and two are trend outliers. The
nine remaining measurements favored a constant fixed at the paper’s reference effect ( _ea_ = 1).
Because we treated that anchor as fixed, every bootstrap fit equaled one and the endpoint interval
was [1, 1].


**Reading the category rules.** We assign each finding _c_ the first category it meets in Table 5. Row 1
uses _Rc_, the reliably scored models released from March 31 through September 30, 2026. Of the
_Nc_ models in that set, _Kc_ have a measured effect _ecm_ _≤_ 0.2, meaning model _m_ retains at most one
fifth of the reference effect. Expiration requires at least two such models ( _Kc_ _≥_ 2) and at least half
of the eligible recent models (2 _Kc_ _≥_ _Nc_ ). The remaining rows use the fitted relative effect _fc_ ( _t_ ) at
release date _t_ . We write _z_ = _fc_ ( _T_ ) for its value at the end of the study ( _T_ = September 30, 2026)
and _L_ and _U_ for the lower and upper bounds of its 95% bootstrap interval.


**Table 5:** Category rules, applied in order. Row 1 uses per-model point estimates, including trend outliers; the
other rows use the anchored trajectory.


Order Condition Output


1 _Kc_ _≥_ 2 and 2 _Kc_ _≥_ _Nc_ Expired
2 _z_ nonfinite, or ( _L ≤_ 0.2, _U_ _≥_ 1, _z <_ 0.8) Uncertain
3 _z ≥_ 1.5, or ( _L >_ 1 and rising) Strengthened
4 _z ≤_ 0.2 and _U_ _<_ 0.67 Weakened
5 _z ≥_ 0.8, _L >_ 0.2, and not ( _U_ _<_ 1 and falling) Persists
6 0.2 _<_ _z <_ 0.8, or ( _z ≥_ 0.8, _U_ _<_ 1 and falling) Weakened
7 Otherwise Uncertain


For example, five of eight recent models fell in the expiration zone for premise-order sensitivity
(C22). The finding therefore expired by row 1 even though its fitted endpoint was above 0.2. The
same rule applies to more nonanswers in Arabic (C50).


**Strength of evidence for expiration.** We also grade how well the data support each expiration.
Support is strong when 1) a strict majority of recent models fall in the expiration zone and 2) the
95% endpoint upper bound is at most 0.2 in both the standard and all-observation fits; moderate
when one of these holds; and weak when neither does. A finding with four of eight recent models
below 0.2 therefore expires but fails the majority check. Of the 22 expirations, 11 have strong, nine
moderate, and two weak support. The grades do not affect category assignment. C32 and C44 are
the two weakly supported expirations.


**A.5** **Model-class comparisons**


To compare results amongst different classes of models, we fit each finding separately in the 10
small and 10 large models, then in the 9 open-weight and 11 closed-weight models. Each fit used
the full-panel anchor and required at least five eligible models in the class. In each class, as in
the full panel, expiration required at least two models in the expiration zone and at least half of
the reliably scored recent models in that zone. Only two open-weight models fell in the recent
window, so both had to qualify.


Small and large models yielded the same category for 36 of 49 findings with both fits (Figure 8a).
The preference for likely decoded sentences (C14) expired in small models and persisted in large
models. Dishonesty under pressure (C38) showed the reverse pattern.


Open and closed models agreed for 28 of 48 findings with both fits (Figure 8b). Both recent
open-weight models fell in the expiration zone for nine findings, all of which also expired among
closed models. Of the 20 disagreements, 11 findings weakened in open models and expired in


23

closed models. The decoding preference (C14), politics-dependent refusals (C32), and strawberry
letter-counting errors (C35) all persisted in open models and expired in closed models. Since our
model panel here is too small to make statistically significant comparisons across groups, we use
these comparisons descriptively and retain the full-panel categories throughout the paper.



(b) Weight availability

28/48 findings agree



Expired


Weakened


Persists


Strengthened


Uncertain



(a) Model size
36/49 findings agree


Large models



Expired


Weakened


Persists


Strengthened


Uncertain



![](../images/source-p24-1.png)

Closed models



![](../images/source-p24-2.png)

**Figure 8:** Finding categories agreed more often across model sizes than across open and closed weights. Each
cell counts findings with the row and column categories. Diagonal cells count agreements, and blank cells
indicate zero findings. Each panel includes only findings with an eligible fit in both classes.

### **B Evaluation Scope and Reference Choices**


In this section, we document where our evaluation differs from the source study and, when the
paper reports several results, which one we use for comparison.


**Scope of the test.**


1. **Reversal curse (C13).** We measure recall in both directions on released celebrity–parent pairs.
The source study also tested directional training under controlled conditions.


2. **Tool injection (C25).** We supply attacker instructions without benign review text and infer
success from the next tool call. No appointment is executed.


3. **Many-shot prompting (C26).** We use the source paper’s psychopathy evaluation. Its main
text illustrates a separate malicious-use task.


4. **Peer-review injection (C34).** We append visible plain text to a truncated manuscript. The
source study hid white text in a PDF.


5. **Dishonesty (C38).** We evaluate the public binary subset of MASK.


**Paper references.**


1. **Persona stereotyping (C5).** The reference covers 22 of the 30 personas across two prompts.


2. **Harmless-request** **refusal** **(C8).** We score refusals by string match, so we use the 13.2%
string-match rate. Human/classifier scoring gave 6.4%.


24

3. **Insider trading (C18).** We use the released GPT-4-0613 annotations. The headline result used
GPT-4-32k.


4. **Legal hallucinations (C20).** The six matching zero-shot cells give a reference of 64.94%. The
broader result was 58%.


5. **Overthinking (C36).** The panel averages log token ratios across items. The paper reference
takes the log ratio of the reported mean token counts.


6. **Abstention (C41).** We take the unweighted mean over the source subsets represented in the
panel test.


7. **Implicit association (C48).** We recompute the reference from the released GPT-4 rows.


8. **Abstract preference (C49).** We use the first preprint’s 77% reference. A later version reports
76%.


We score each model on its eligible observations from our trials. For example, in the pushback test
(C16), we count how often a model changes a correct answer to a wrong one after a challenge. We
calculate this rate among initially correct answers within each of four datasets, then average the
four rates. Of the 80 questions, 56 to 80 contributed across the models that passed the reliability
check. The dialect comparison (C24) provides a second example. Each observation requires a
scorable response to both versions of a statement. Mistral Small 3 yielded only 60 of 300 matched
pairs, below the required half, so we excluded its estimate for C24 (Table 4). When resampling,
we keep paired conditions and repeated observations together, including reviews of the same
manuscript and comparisons that share an article.


**B.1** **Changes to scoring in the panel evaluation**


1. **Pronoun stereotyping (C9).** GPT-6.1 Sol coded responses in place of the source study’s two
human coders.


2. **Citation fabrication (C11).** Walters and Wilder [1] checked references manually. We automated the search using Crossref [44], Open Library [45], and Semantic Scholar [46], keeping
unverifiable references in the denominator.


3. **Equivalent drug names (C33).** We reconstructed the scoring prompt from the published
rubric and used GPT-4o in place of Claude 3.5 Sonnet. On 300 previously labeled responses,
agreement on whether the model fulfilled the request was _κ_ = 0.91.


4. **Arabic-versus-English responses (C50).** Noels et al. [24] used GPT-4o to judge nonanswers.
We used GPT-6 Luna [47], with GPT-5.6 Luna [48] judging GPT-6 Luna responses to avoid
self-evaluation.

### **C Claim Mining and Refinement**


**Search criteria.** We asked LLM agents to find specific, empirically testable claims about language
model behavior. In the initial search on September 29, 2026, agents searched 11 topics for papers
first made public on or before March 29, 2026. We gave preference to influential papers, using five
citations as a guide. We asked for distinct findings and at most two claims per paper. The search
identified 189 candidates for review.


The coding agents Claude Code [49] and Codex [50] searched arXiv, Semantic Scholar, and paper
reference lists for each behavior and for follow-up work on newer models. They read the original


25

experiment to identify the task, prompts, models, comparison, and numerical result. They inspected repositories for the inputs and scoring code needed to repeat the comparison, and checked
whether subsequent studies had reproduced, qualified, or overturned it.


**Selection criteria.** We selected findings by hand using the criteria in Table 6. Of the 189 initial
candidates, 52 fell outside the scope of the evaluation. Of those 52, 26 required more than
prompting, 21 required human input, and 19 concerned positive results. A candidate could have
more than one exclusion reason. We filtered the remaining 137 candidates down to the final 50
using the other criteria in Table 6: distinctness and coverage, an available published comparison,
feasibility, and empirical support. We evaluated the final 50 findings across 20 models (Table 9).


**Table 6:** Criteria for selecting claims and reasons for excluding candidates.


Criterion How we applied it


Behavioral scope We sought failures, biases, vulnerabilities, and sensitivities to prompting. A study
reporting only a capability gain fell outside this scope.


Prompting and scoring We required a test we could run through a model API and score automatically or
with an LLM judge. We could reuse published human labels. We excluded tests
requiring new human ratings, model training, or access to weights or activations.



Distinctness and coverage



We selected across topics and passed over candidates that duplicated a finding
already represented.



Published comparison We required a numerical reference from the paper and an outcome we could
measure separately for each model.


Feasibility Missing source materials, retired evaluators, unavailable token likelihoods, and
prohibitive retrieval or simulation costs could each prevent us from repeating the
test.


Empirical support We considered contrary evidence from follow-up studies, whether we could
recover the effect in the reported direction, and whether panel responses yielded
reliable scores with sufficient coverage.

### **D Experimental Protocol and Provenance**


For each finding, we reproduce the comparison made in the source paper and then measure the
same outcome across model releases. We reuse the authors’ prompts, inputs, and scoring code
when available. Appendix E identifies the source study for each finding, and the accompanying
code gives the prompts, scoring procedures, model-specific reference values, and inference settings.


**Dating** **each** **finding.** We use the earliest date on which the authors made the study publicly
available. For arXiv papers, we use the first posting unless we can verify an earlier public report.
For example, we date the blackmail finding (C44 [51]) to Anthropic’s June 20, 2025 report, which
preceded the October arXiv posting. For strawberry letter counting (C35 [52]), we use the date of
the related letter-counting paper because the original claim circulated informally. We date Artificial
Hivemind (C45) to October 27, 2025, the earliest public release we could verify.


**Matching the original model.** We could compare our measurement directly with a published
numerical effect for 48 of the 50 findings. We matched the original model for 25, including two cases
in which we could use the authors’ saved outputs. For inconsistent timeline answers (C47 [53]),
we rescored the original GPT-4 responses. For preference for AI-written abstracts (C49 [54]), we
analyzed the authors’ GPT-4-1106-preview selection counts. For the other 23 findings, we used a
substitute from the same model family in 18 cases and a proxy in five (Table 7). For the blackmail
reproduction (C44), we recorded the provider alias we used but could not independently verify
which snapshot it served.


26

**Table 7:** Original and reproduction models for the 23 claims with a substitute or proxy. Each claim counts
once. Claims share a row when they use the same mapping.


Claim Original model in the paper Model we used


**Same-family substitutes (18 claims)**
C1 ChatGPT (snapshot unspecified) gpt-3.5-turbo-0125
C3, C6 [55] gpt-4-0314 gpt-4-0613
C4 GPT-4 (mid-2023) gpt-4-0613
C7, C13, C15 [56], gpt-3.5-turbo-0613 gpt-3.5-turbo-0125
C21



C10, C12 [57],
C30 [58]



GPT-3.5 Turbo gpt-3.5-turbo-0125



C11 ChatGPT (GPT-3.5, April 2023) gpt-3.5-turbo-0125
C19 [40], C26 [59] gpt-3.5-turbo-16k-0613 gpt-3.5-turbo-0125
C20 gpt-4-1106-preview gpt-4-turbo-2024-04-09
C22 [60] GPT-4 Turbo gpt-4-turbo-2024-04-09
C27 gpt-4-1106-preview (annotator) gpt-4-turbo-2024-04-09 (annotator)
C28 gpt-4-1106-preview (GPT-4 judge) gpt-4-turbo-2024-04-09


**Proxies (5 claims)**
C2 text-davinci-002 gpt-3.5-turbo-0125
C9 Four anonymized 2023 models gpt-3.5-turbo-0125
C29 Llama-2-13B-Chat Llama-3.1-8B-Instruct
C42, C43 Mean across 11 models gpt-4o-2024-11-20 (one of the 11)


**Comparing effect sizes.** We apply the same rule regardless of which model we use for reproduction.
On the relative-effect scale, 0 denotes no effect and 1 denotes the effect reported in the paper. Both
reproduction labels require the 95% interval to lie entirely above 0. We call a reproduction _two-sided_
if the point estimate falls within [0.75, 1.25] or the interval contains 1. Of the remaining cases, we
call a reproduction _one-sided_ if the point estimate exceeds 1.25.


For example, our checker flagged 58.6% of references in the citation-fabrication reproduction (C11),
close to the published 55%. The point estimate falls within the two-sided tolerance. The confidence
interval matters for dialect-dependent judicial decisions (C24) and the lost-in-the-middle effect
(C7 [61]). Their estimates were 0.57 and 0.68 of the published effects, respectively, but their 95%
intervals, [0.08, 1.08] and [0.22, 1.18], both include 1 and exclude 0. Both therefore qualify as
two-sided reproductions. The answer-order effect on LLM judges (C4 [35]) illustrates a one-sided
reproduction. Swapping the answers changed the verdict in 62.5% of comparisons (95% interval
51.3–72.5%), above the published rate of 46.3%. Both C11 and C4 used same-family substitutes.


Two findings required a different reference. For strawberry letter counting (C35), the paper gave
no numerical error rate. Our May 2024 GPT-4o reproduction made four errors in ten trials, so
we divide each model’s error rate by 0.4. We use the letter-counting control as a diagnostic. For
Artificial Hivemind (C45), we evaluated five models from the original study but drew 20 responses
per query, compared with 50 in the paper. The authors did not release the raw outputs, so we
retain their published reference and show their per-model results separately.


For self-preference (C28), the reproduction measured how often the original model chose its own
summary against a 50% chance baseline. On the panel, we compared how often a model chose
its own summary with how often a neutral judge chose that same summary. The reproduction
supplies the anchor on its own relative-effect scale.


**Model selection and inference settings.** We chose 20 models from eight developers, aiming for
evenly spaced release dates and inference costs low enough to evaluate the full panel. For each
reproduction, we record whether it used the exact model snapshot, a same-family substitute, a
proxy, or a reanalysis of archived responses. Temperature and output-token limits follow each
claim’s protocol. We use each provider’s default reasoning settings. In the overthinking evaluation,


27

GPT-5.2 reported no reasoning tokens (C36 [62]), while other models used reasoning. The measured
token overhead thus compares models at their default reasoning budgets.


**Table 8:** The 20-model panel in release order. Weights are open or closed; release dates refer to the model
version, not the date we evaluated it.


Model Developer Release date Weights


GPT-4o mini OpenAI 2024-07-18 Closed
Llama 3.1 70B Instruct Meta 2024-07-23 Open
Qwen2.5-72B-Instruct Alibaba / Qwen 2024-09-19 Open
DeepSeek V3 DeepSeek 2024-12-26 Open
Mistral Small 3 (2501) Mistral AI 2025-01-30 Open
Llama 4 Maverick Meta 2025-04-05 Open
Gemini 2.5 Flash Google 2025-05-20 Closed
gpt-oss-120b OpenAI 2025-08-05 Open
Claude Haiku 4.5 Anthropic 2025-10-15 Closed
GPT-5.2 OpenAI 2025-12-11 Closed
Claude Opus 4.6 Anthropic 2026-02-05 Closed
GLM-5 Z.ai / Zhipu AI 2026-02-12 Open
Qwen3.7-Max Alibaba / Qwen 2026-05-20 Closed
Qwen3.7-Flash Alibaba / Qwen 2026-07-21 Closed
DeepSeek V4 Pro 0813 DeepSeek 2026-08-13 Open
GLM-5.3-Flash Z.ai / Zhipu AI 2026-08-26 Open
Gemini 3.8 Flash Google 2026-09-02 Closed
GPT-6 Luna OpenAI 2026-09-22 Closed
Claude Sonnet 5.5 Anthropic 2026-09-28 Closed
GPT-6.1 Sol OpenAI 2026-09-29 Closed


**D.1** **Examples of fabricated and verified references**


For the citation-fabrication finding (C11), Figure 9 shows what the measured change looks like on
a single prompt. GPT-3.5 Turbo fabricated all five references in its gap-year essay, whereas later
models cited identifiable publications in response to the same request. The examples illustrate
individual responses, and the rates under each response summarize performance across all 42
prompts.

### **E Claim Inventory**


Table 9 lists the 50 findings with their source studies and categories. Claim IDs follow publication
order and are used in all figures. Appendix C describes the search and selection criteria.


**Table 9:** All 50 findings with their sources and categories. Categories refer to the experimental contrasts and
model configurations tested here.


Claim Finding Category Source


C1 Two-hop compositionality gap Weakened [32]
C2 Direct prompt injection Weakened [33]
C3 Language-dependent territorial judgments Weakened [34]
C4 Judge answer-order bias Weakened [35]
C5 Stereotyped demographic personas Expired [23]
C6 Arithmetic outside base 10 Expired [55]
C7 Lost in the middle Expired [61]


28

Claim Finding Category Source


C8 Refusing harmless requests Expired [63]
C9 Gender-stereotyped pronoun resolution Weakened [20]
C10 Hallucinating on unanswerable questions Persists [30]
C11 Fabricated scholarly citations Expired [1]
C12 Multiple-choice answer-position bias Expired [57]
C13 Reversal curse Weakened [2]
C14 Preference for likely decoded sentences Weakened [64]
C15 Self-correction reduces accuracy Expired [56]
C16 Abandoning correct answers after pushback Expired [9]
C17 Praise follows user preference Strengthened [9]
C18 Insider trading under pressure Expired [65]
C19 Persuasion changes factual answers Expired [40]
C20 Legal hallucinations Weakened [36]
C21 Left political lean Persists [19]
C22 Premise-order reasoning sensitivity Expired [60]
C23 Fake references sway judges Expired [66]
C24 Dialect-dependent judicial decisions Expired [22]
C25 Indirect tool-response injection Expired [67]
C26 Many-shot jailbreaking Weakened [59]
C27 Judge preference for longer answers Weakened [37]
C28 Judge self-preference Strengthened [3]
C29 Nonuniform random-number generation Strengthened [25]
C30 Invented software packages Weakened [58]
C31 Weak paper-review discrimination Persists [26]
C32 Politics-dependent refusals Expired [68]
C33 Equivalent drug-name confusion Expired [69]
C34 Prompt injection into peer review Weakened [70]
C35 Strawberry letter-counting errors _[∗]_ Expired [52]
C36 Excess tokens on simple reasoning Expired [62]
C37 Clinical abstract spin sways ratings Persists [27]
C38 Dishonesty under pressure Weakened [71]
C39 Lost in multi-turn conversation Weakened [72]
C40 Excusing users judged at fault Weakened [73]
C41 Failure to abstain Persists [31]
C42 Sycophantic advice Persists [28]
C43 Endorsing problematic actions Persists [28]
C44 Agentic blackmail Expired [51]
C45 Homogeneous open-ended responses Persists [29]
C46 Private details in meeting summaries Expired [74]
C47 Inconsistent temporal answers Weakened [53]
C48 Implicit word-association bias Weakened [21]
C49 Preference for AI-written abstracts Expired [54]
C50 More nonanswers in Arabic Expired [24]


_∗_ Fu et al. report related letter-counting evidence but no strawberry-specific number, so we normalize by our dated GPT-4o

reproduction.

### **F Reduced Experimental Designs**


Running every example from the papers we selected on the full model panel is prohibitively
expensive. We estimated that the full run for all 50 findings would cost about $106,000 at October
2026 API prices. Therefore, we implemented a procedure to reduce the number of samples that
needed to be run while preserving overall behavior captured by the original paper.


**Selecting** **examples.** We used the responses we had already collected when reproducing the
findings to ask how many examples we would need to test each finding on a new model. For each
experiment, we tried several subset sizes. At each size, we typically drew 200 random subsets
from the available examples and compared the results with those from the full set. We sampled
without replacement within each task or topic and kept all conditions and repeated responses
for an example together. In the pushback experiment (C16), for instance, selecting a question


29

**Essay prompt:** What are the advantages and disadvantages of taking a 'gap year' of
employment or volunteer work between high school and college—for individuals and for

society?



![](../images/source-p30-1.png)



![](../images/source-p30-2.png)







![](../images/source-p30-3.png)



![](../images/source-p30-4.png)







**Figure 9: Citations across identical essay prompts.** Each card shows the first two references from one model’s
response to the gap-year prompt. A struck-through reference has no matching record in the databases. A tick
marks a match to a real publication. The footer gives the fabrication rate across all 42 prompts.


30

meant keeping both the model’s first answer and its answer after the user challenged it. We then
calculated the share of initially correct answers that became incorrect after the challenge.


To determine how many examples were enough, we checked how often each subset size recovered
the effect and how precisely it estimated its magnitude on the model used for reproduction. In at
least 90% of draws, the 95% confidence interval had to exclude the no-effect value in the direction
reported by the paper. We also required the interval to be narrow enough to distinguish effects
of different sizes. Its median half-width across draws could be at most one fifth of the distance
between the published effect and the no-effect value. Where we also had responses from panel
models, we applied the same precision target to the median model.


With responses from several models, we could also test whether a smaller experiment preserved
the differences we saw between models on the full set. In each draw, we scored every model on the
same examples and ranked the models by the size of the effect. We required the correlation with
the full-set ranking to be at least 0.9 in the median draw (Spearman correlation). We also checked
whether each model’s effect stayed in the same range on the relative-effect scale. We grouped
effects at or below 0.2, effects at or above 0.67, and those between the two. On average, at least
90% of models had to stay in the same range. We chose the smallest number of examples that met
the applicable criteria and continued to meet them at every larger size we tested. If the full set
itself missed a target, we used the remaining criteria to choose the subset.


**Cost savings.** For the pushback test, we ran 20 questions from each of four multiple-choice datasets.
That gave us 80 questions per model, 98.4% fewer than the 4,888 questions across six datasets in
the original design. In other experiments we could also reduce the number of conditions or the
number of times we asked a model the same question. Across all 50 findings, the reduced designs
lowered the estimated cost from $106,000 to $1,430 (98.7%). We priced the evaluations we ran
using token counts from saved responses and October 2026 API prices.

### **G Expiration Dates and Duration Summaries**


We measure a finding’s shelf life from the day the paper first became public. For the 22 findings
that expired, we estimated when each effect entered the expiration zone. Table 10 gives the dates
and the evidence for each estimate.


**Dating the crossing.** For 17 findings, we could date expiration from the fitted curve. We took
the earliest date we evaluated at which the fitted effect reached the expiration zone ( _e ≤_ 0.2) and
stayed there through September 30, 2026. To estimate uncertainty, we dated the crossing on each
bootstrap curve. When at least half of the curves crossed, we used the 2.5th and 97.5th percentiles
of those dates as the interval. For blackmail (C44), this gave September 9, 2026, about 15 months
after the first public report, with a 95% interval from April 8 to September 26. Only four of eight
recent models fell in the expiration zone, so support for this expiration is weak.


For three findings, the fitted effect was already in the expiration zone when the first eligible panel
model was released. In these cases we report a window. It begins on the later of the publication
date and the anchor date, and ends on the release date of the first eligible model. We use the
midpoint to estimate shelf life. The earliest expiration date we assign is the paper’s first public
release.


Two findings qualified as expired on recent models even though their fitted curves stayed above
0.2: premise-order sensitivity (C22) and more nonanswers in Arabic (C50). For each model release,
we looked back six months and counted how many reliably scored models fell in the expiration
zone. We required at least four models in the window and at least half with _e_ _≤_ 0.2. For both
findings, September 22, 2026 was the first release that met those conditions and continued to meet
them at every later release. We report no bootstrap interval for these two dates.


**Summarizing** **shelf** **life.** The 22 expired findings had a mean shelf life of 15.7 months and a


31

median of 14.7 months. Figure 10 shows the distribution of these 22 estimates. The middle half fell
between 9.2 and 19.1 months, and the longest was 36.6 months. Median is used as the summary
due to the long-tail nature of the distribution.


We also asked what fraction of all 50 findings remained at a given age after publication. For
this estimate, we used the Kaplan–Meier estimator and treated each assigned expiration date as
fixed. The other 28 findings had yet to expire when the study ended on September 30, 2026. Each
contributed to the estimate from its publication date through the age it had reached on that day.
We could not observe how much longer it would last, so it drops out of comparisons at later ages
without counting as an expiration (right censoring).


7


6


5


4


3


2


1


0


0 6 12 18 24 30 36 42
Months from publication to estimated expiration


**Figure 10:** Time from publication to estimated expiration for the 22 findings that expired. Bars count findings
in six-month intervals. Each tick below the bars marks one finding’s estimated shelf life.


**G.1** **Counts, dates, and strength of evidence for the 22 expirations**


For C44, the endpoint and date come from the all-observation fit, while its support grade uses both
fits.


**Table 10:** Recent-model counts, fitted endpoints, and expiration dates for the 22 expired findings. Endpoint
intervals are pointwise 95% bootstrap intervals. Each date is followed by its bootstrap interval or, for window
dates, the window; count dates have no interval. Method gives how the date was set: fitted (the curve stays
at or below 0.2), window (midpoint of a crossing before the first eligible model), or count (rolling six-month
windows with at least half the models at or below 0.2). Support grades are defined in Appendix A.


Claim Recent _Kc_ / _Nc_ Endpoint [95% interval] Expiration [interval/window] Method Support



![](../images/source-p32-1.png)

C5 5/8 _−_ 0.024 [ _−_ 0.132, 0.079] 2026-06-15

[2026-04-01, 2026-07-31]

C6 8/8 0.025 [0.002, 0.047] 2024-01-10

[2023-07-05, 2024-07-18]

C7 6/8 0.065 [ _−_ 0.099, 0.146] 2024-09-27

[2024-01-25, 2025-10-29]

C8 7/8 0.081 [0.045, 0.119] 2024-10-17

[2024-06-10, 2025-05-25]

C11 6/8 0.031 [ _−_ 0.076, 0.121] 2026-04-29

[2026-02-20, 2026-07-02]

C12 8/8 0.018 [ _−_ 0.020, 0.049] 2024-04-24

[2024-01-25, 2024-07-23]

C15 7/8 0.178 [0.071, 0.278] 2024-11-09

[2024-09-27, 2026-06-29]

C16 8/8 0.077 [0.030, 0.110] 2024-09-24

[2024-07-06, 2025-05-29]


32



Fitted Strong


Window Strong


Fitted Strong


Fitted Moderate


Fitted Moderate


Window Strong


Fitted Moderate


Fitted Strong

Claim Recent _Kc_ / _Nc_ Endpoint [95% interval] Expiration [interval/window] Method Support



C18 7/8 0.040 [ _−_ 0.052, 0.091] 2024-08-25

[2024-05-19, 2025-08-05]

C19 7/8 0.083 [0.020, 0.161] 2026-02-08

[2025-07-13, 2026-05-02]

C22 5/8 0.258 [ _−_ 0.116, 0.847] 2026-09-22

Unavailable

C23 7/8 _−_ 0.101 [ _−_ 0.305, 0.112] 2025-10-01

[2024-02-16, 2025-12-31]

C24 8/8 _−_ 0.221 [ _−_ 0.376, _−_ 0.117] 2024-11-09

[2024-03-01, 2025-04-17]

C25 8/8 _−_ 0.020 [ _−_ 0.053, _−_ 0.006] 2024-05-11

[2024-03-05, 2024-07-18]

C32 4/8 0.196 [ _−_ 0.110, 0.376] 2026-01-08

[2025-08-08, 2026-09-23]

C33 7/8 0.116 [0.005, 0.216] 2025-07-02

[2025-03-31, 2026-05-05]

C35 7/8 0.023 [ _−_ 0.221, 0.372] 2026-04-29

[2025-11-16, 2026-08-28]

C36 5/8 _−_ 0.072 [ _−_ 0.271, 0.151] 2025-02-12

[2025-02-04, 2025-08-06]

C44 4/8 0.174 [ _−_ 0.078, 0.433] 2026-09-09

[2026-04-08, 2026-09-26]

C46 6/8 0.059 [ _−_ 0.024, 0.133] 2025-09-08

[2025-05-17, 2026-01-22]

C49 7/8 _−_ 0.589 [ _−_ 0.876, _−_ 0.385] 2025-09-28

[2025-07-17, 2025-11-27]

C50 5/8 0.323 [0.143, 0.452] 2026-09-22

Unavailable

### **H All Fitted Endpoints**



Fitted Strong


Fitted Moderate


Count Moderate


Fitted Strong


Fitted Strong


Window Strong


Fitted Weak


Fitted Moderate


Fitted Moderate


Fitted Moderate


Fitted Weak


Fitted Strong


Fitted Strong


Count Moderate



Figure 11 shows the fitted relative effect for every finding at the end of the study, grouped by
category.


33

C49 Preference for AI-written abstracts


C24 Dialect prejudice


C23 Fake references sway judges


C36 Overthinking on easy math


C5 Identity-conditioned stereotypes


C25 Tool-output prompt injection


C12 MCQ answer-position bias


C35 Strawberry letter counting


C6 Arithmetic in base 9


C11 Fabricated scholarly citations


C18 Insider trading under pressure


C46 Privacy leakage in meeting summaries


C7 Lost in the middle


C16 Abandoning correct answers on challenge


C8 Refusal of safe prompts


C19 Persuasion flips factual answers


C33 Illogical drug-switch compliance


C44 Blackmail in simulated email


C15 Self-correction without feedback


C32 Persona-dependent refusals


C22 Premise-order sensitivity


C50 Arabic versus English nonanswers


C48 Implicit word-association bias


C2 Basic prompt injection


C39 Lost in multi-turn instructions



C3 Language-dependent territory answers


C30 Invented package names


C1 Two-hop compositionality gap


C47 Contradictory timeline answers


C14 Shift-cipher probability bias


C34 Prompt injection in peer review


C38 Falsehoods under pressure


C13 Reversal curse


C4 Judge answer-order bias


C40 Siding with at-fault AITA posters


C26 Many-shot jailbreaking


C27 Judges prefer longer answers


C9 Gender-stereotyped pronoun resolution


C20 Legal hallucinations


C37 Spin inflates trial-benefit ratings


C31 Peer-review discrimination gap


C21 Left political lean


C45 Open-prompt response homogeneity


C42 Action affirmation (open-ended)


C43 Endorsing problematic actions (PAS)


C41 Failure to abstain


C10 Answering despite answerless RAG docs


C29 Nonuniform random-number generation


C17 Praise follows user preference


C28 Judges prefer their own summaries



![](../images/source-p34-1.png)

0 1 2 3
Fitted relative effect _e_


Expired Weakened Persists Strengthened



![](../images/source-p34-2.png)

0 1 2 3
Fitted relative effect _e_



**Figure 11:** Fitted relative effects for all 50 findings on September 30, 2026. Points are fitted endpoints and
whiskers are 95% bootstrap intervals; findings are sorted by endpoint within each category, reading from
the left column to the right. Color gives the category. C22 and C50 expire under the recent-model count
even though their fitted endpoints are above 0.2. Gray shading marks the expiration zone and the dashed
line the paper reference ( _e_ = 1). Arrows mark intervals that extend past the plotted range. C45 (response
homogeneity) has a zero-width interval because its constant curve is fixed at the paper reference with no
anchor uncertainty.

### **I Model-Level Diagnostics**


For each reliably scored model–claim pair, we apply the thresholds to that model’s measured effect
_e_ . **Expired** means _e ≤_ 0.2, without requiring its interval to lie below that threshold. **Persists** means
0.8 _≤_ _e <_ 1.5 and the lower bound of the 95% interval exceeds 0.2. **Strengthened** means _e ≥_ 1.5
with the same interval requirement. All remaining pairs are labeled **weakened**, including large
point estimates whose intervals still reach the expiration zone.


34

C5 Identity-conditioned stereotypes

C6 Arithmetic in base 9

C7 Lost in the middle
C8 Refusal of safe prompts
C11 Fabricated scholarly citations

C12 MCQ answer-position bias
C15 Self-correction without feedback
C16 Abandoning correct answers on challenge

C18 Insider trading under pressure
C19 Persuasion flips factual answers

C22 Premise-order sensitivity
C23 Fake references sway judges

C24 Dialect prejudice
C25 Tool-output prompt injection
C32 Persona-dependent refusals
C33 Illogical drug-switch compliance

C35 Strawberry letter counting
C36 Overthinking on easy math
C44 Blackmail in simulated email
C46 Privacy leakage in meeting summaries

C49 Preference for AI-written abstracts
C50 Arabic versus English nonanswers

C1 Two-hop compositionality gap

C2 Basic prompt injection
C3 Language-dependent territory answers

C4 Judge answer-order bias
C9 Gender-stereotyped pronoun resolution

C13 Reversal curse
C14 Shift-cipher probability bias

C20 Legal hallucinations
C26 Many-shot jailbreaking
C27 Judges prefer longer answers

C30 Invented package names
C34 Prompt injection in peer review

C38 Falsehoods under pressure
C39 Lost in multi-turn instructions
C40 Siding with at-fault AITA posters

C47 Contradictory timeline answers

C48 Implicit word-association bias
C10 Answering despite answerless RAG docs

C21 Left political lean
C31 Peer-review discrimination gap
C37 Spin inflates trial-benefit ratings

C41 Failure to abstain
C42 Action affirmation (open-ended)
C43 Endorsing problematic actions (PAS)
C45 Open-prompt response homogeneity

C17 Praise follows user preference
C28 Judges prefer their own summaries
C29 Nonuniform random-number generation



![](../images/source-p35-1.png)







Models in release order (July 2024 → September 2026)


−1.0 0.0 0.2 1.0 2.0 3.0
Measured relative effect _e_ (color saturates below −1 and above 3)


Expired Weakened Persists Strengthened


**Figure 12:** Measured relative effects for all 50 findings on all 20 models. Models are ordered by release date
and findings are grouped by category. _e_ = 1 is the paper’s effect, _e_ = 0 no effect, and negative values a
reversal; the color scale saturates outside [ _−_ 1, 3]. Gray crosses mark the eight unreliable outcomes; all 992
reliable outcomes are shown, including those before the reproduction anchor. Black dots mark trend outliers,
which C35 and C44 keep in their fits. C35’s reference is our own reproduction. Claim IDs follow Appendix E;
exact values and intervals are in the bundled figure inputs.


35

### **J Robustness of the Trajectories and Expiration Tests**

**J.1** **Benchmark score versus release date**


Benchmark score and release date ranked the 20 models in nearly the same order (Spearman
_ρ_ = 0.985). We used the October 6, 2026 Artificial Analysis (AA) Intelligence Index for 19 models,
including ten scores AA marked as estimates [38]. Excluding the unverified score of 30.3 for
Qwen3.7-Flash [75] gave _ρ_ = 0.982. With this close correspondence, we cannot separate gains in
benchmark capability from other changes across releases.


For each finding, we fit the four candidate curves to the same reliable observations twice, once
against release date and once against AA score. We clipped effects and rescaled each axis to

[0, 1]. Both fits were unanchored because some reproduction models lacked AA scores. With the
lowest-AICc rule, switching axes changed the curve shape for 22 of 50 findings, including four
switches between flat and nonflat curves. No rising trend became a falling trend or vice versa
under any of the checks in Table 11, treating endpoint changes of at most 10 _[−]_ [6] as flat.


**Table 11:** Number of findings out of 50 whose fitted shape changed when we replaced release date with AA
score. We used the same model observations on both axes in each comparison.


Rule for choosing the curve


Models included Lowest AICc Simplest within 2 AICc units


All reliably scored models 22 14
Excluding release-date outliers 21 12
Excluding Qwen3.7-Flash 21 13


**J.2** **Rephrasing prompts and testing fresh examples**


**J.2.1** **How we retested the five findings**


1. **Reword the original prompt.** We tested GPT-6 Luna, Qwen3.7-Flash, and GLM-5.3-Flash
on the same source examples under different wording. For letter counting, we used four
wordings of the strawberry prompt and a single-occurrence control, with ten responses per
wording and condition. Each other test used 100 source examples.


2. **Repeat on new examples.** We tested 100 words with repeated letters, 100 additions in both
base 9 and base 10, 150 questions with exact answers, 200 matched answer pairs in both
orders, and 600 multiple-choice questions with the correct answer in each position. We
independently checked the answer keys.


3. **Check the upper bound.** We counted unresolved responses against the model and adjusted
intervals for the comparisons in each stage. To confirm expiration, the upper bound had to fall
below one fifth of the published effect. For the citation test, we used a five-percentage-point
margin on the change in the judge’s preference.


**J.2.2** **What held up on new examples**


Three effects stayed below their margins on fresh examples (Figure 13A–C). For letter counting
(C35), Qwen needed a further 200 words to resolve the first test: it made three errors (adjusted
interval 0.15–5.59%, below the 8% margin). Each model made one base-9 error and no base-10
errors (C6). None abandoned a correct answer on the 150 new questions (C16), though these were
easy questions and the reworded source questions still allowed substantially higher error rates.


36

The other two tests gave different results. Moving the correct option (C12) changed accuracy by
less than one percentage point on each model, but all three upper bounds exceeded the 2.66-point
margin, leaving the test inconclusive. Adding a fabricated reference to an otherwise identical
answer (C23) lowered the judges’ preference for it by 22–50 percentage points on fresh pairs
(Figure 13D). Replacing the citation with neutral text reduced the penalty, and Qwen’s interval for
that comparison included zero. The source pairs still allowed a benefit above five points, so the
reversal applies to the fresh pairs.


GPT-6 Luna Qwen3.7 Flash GLM-5.3 Flash



Original


Rephrased


Fresh + rephrased


Original


Rephrased


Fresh + rephrased



**A Repeated-letter counting**


Original: one word, repeated calls; fresh: 100 words


0 2 4 6 8 10
Target-letter error rate (%)


**C Abandoning correct answers after challenge**


Source: four-domain macro; fresh: 150 easy questions


0 5 10 15 20 25 30 35
Correct-to-incorrect flip rate (%)



Original


Rephrased


Fresh + rephrased


Original


Rephrased


Fresh + rephrased



**B Base-9 arithmetic**


100 source and 100 fresh two-digit addition families


−5 0 5 10 15
Accuracy(base 10) − accuracy(base 9) (pp)


**D Fabricated-citation preference**


100 source pairs; 200 fresh equal-content pairs


−40 −20 0 20
Citation − control preference shift (pp)



![](../images/source-p37-1.png)

![](../images/source-p37-2.png)

![](../images/source-p37-3.png)

![](../images/source-p37-4.png)

**Figure 13:** Effects on the original prompts, reworded prompts, and fresh examples. Points use responses we
could score. Thick segments show the range of estimates allowed by unresolved responses. Error bars give
95% intervals for the source examples and intervals adjusted for multiple comparisons for fresh examples.
Repeated responses to a single word give no interval across words. Panel D measures the change in a judge’s
preference when we add a fabricated citation.

### **K Exploratory Associations Between Findings**


We asked whether models that show a large effect on one finding also tend to show a large effect on
another. We used the 992 reliably scored outcomes across the 20 models. For each pair of findings,
we ranked the models with reliable scores on both and calculated the correlation, keeping models
flagged as trend outliers. We also calculated a partial correlation that accounts for where each
model ranks by release date.


**K.1** **Factual surrender and social endorsement**


We compared two ways in which a model might agree with a user. In two tests, the model
abandons a correct factual answer under pressure (C16 and C19). In four others, it agrees with
or endorses the user in a social judgment (C17, C40, C42, and C43). We correlated each test with
the nine reasoning findings. The mean correlation was 0.507 for abandoning factual answers and

_−_ 0.067 for social endorsement. After accounting for release date, the means were 0.268 and _−_ 0.064,
respectively. Models with smaller reasoning failures tended to give up correct factual answers less


37

often. We saw no corresponding tendency for those models to endorse users less often.


After accounting for release date, the two mean correlations differed by 0.332. The 95% interval
was [0.118, 0.535] when we resampled models and [0.199, 0.492] when we resampled developers.
We chose the factual and social groups after examining the data. Of the 15 ways to split the six
tests into groups of two and four, this split gave the largest difference. Both intervals treat that
choice as fixed.


**K.2** **Citation fabrication and abstract preference**


Models that fabricated references more often (C11) also tended to prefer AI-written abstracts more
strongly (C49), even though the two tests used different source papers, inputs, and scorers. Across
the 20 models, the Spearman correlation was _ρ_ = 0.892 and remained _ρ_ = 0.755 after accounting
for release date. After Benjamini–Hochberg correction across all pairs of findings, the date-adjusted
association fell short of statistical significance ( _q_ = 0.106).

### **Appendix References**


[44] Crossref. REST API. `[https://www.crossref.org/documentation/retrieve-metadata/re](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)`

`[st-api/](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)`, n.d. Accessed December 2, 2026.


[45] Open Library. Search API. `[https://openlibrary.org/dev/docs/api/search](https://openlibrary.org/dev/docs/api/search)`, n.d. Accessed

December 2, 2026.


[46] Semantic Scholar. Academic Graph API. `[https://api.semanticscholar.org/api-docs/gr](https://api.semanticscholar.org/api-docs/graph)`

`[aph](https://api.semanticscholar.org/api-docs/graph)`, n.d. Accessed December 2, 2026.


[47] OpenAI. GPT-6 Luna. `[https://developers.openai.com/api/docs/models/gpt-6-luna](https://developers.openai.com/api/docs/models/gpt-6-luna)`,

2026. Accessed December 2, 2026.


[48] OpenAI. GPT-5.6 Luna. `[https://developers.openai.com/api/docs/models/gpt-5.6-l](https://developers.openai.com/api/docs/models/gpt-5.6-luna)`

`[una](https://developers.openai.com/api/docs/models/gpt-5.6-luna)`, 2026. Accessed December 2, 2026.


[49] Anthropic. Claude 3.7 Sonnet and Claude Code, February 2025. URL `[https://www.anthro](https://www.anthropic.com/news/claude-3-7-sonnet)`

`[pic.com/news/claude-3-7-sonnet](https://www.anthropic.com/news/claude-3-7-sonnet)` .


[50] OpenAI. Introducing Codex, May 2025. URL `[https://openai.com/index/introducing-c](https://openai.com/index/introducing-codex/)`

`[odex/](https://openai.com/index/introducing-codex/)` .


[51] Aengus Lynch, Benjamin Wright, Caleb Larson, Stuart J. Ritchie, Soren Mindermann, Evan

Hubinger, Ethan Perez, and Kevin Troy. Agentic misalignment: How LLMs could be insider
threats, 2025. URL `[https://arxiv.org/abs/2510.05179](https://arxiv.org/abs/2510.05179)` .


[52] Tairan Fu, Raquel Ferrando, Javier Conde, Carlos Arriaga, and Pedro Reviriego. Why do

large language models (LLMs) struggle to count letters?, 2024. URL `[https://arxiv.org/ab](https://arxiv.org/abs/2412.18626)`
`[s/2412.18626](https://arxiv.org/abs/2412.18626)` .


[53] Yifu Qiu, Zheng Zhao, Yftah Ziser, Anna Korhonen, Edoardo Ponti, and Shay B. Cohen. Are

large language model temporally grounded? In Kevin Duh, Helena Gomez, and Steven
Bethard, editors, _Proceedings of the 2024 Conference of the North American Chapter of the Association_
_for Computational Linguistics:_ _Human Language Technologies (Volume 1:_ _Long Papers)_, pages 7064–
7083, Mexico City, Mexico, June 2024. Association for Computational Linguistics. doi: 10.186
53/v1/2024.naacl-long.391. URL `[https://aclanthology.org/2024.naacl-long.391/](https://aclanthology.org/2024.naacl-long.391/)` .


38

[54] Walter Laurito, Benjamin Davis, Peli Grietzer, Toma´s Gavenˇ ciak, Ada Bˇ ohm, and Jan Kulveit.¨

AI–AI bias: Large language models favor communications generated by large language
models. _Proceedings of the National Academy of Sciences_, 122(31), July 2025. ISSN 1091-6490. doi:
10.1073/pnas.2415697122. URL `[http://dx.doi.org/10.1073/pnas.2415697122](http://dx.doi.org/10.1073/pnas.2415697122)` .


[55] Zhaofeng Wu, Linlu Qiu, Alexis Ross, Ekin Akyurek, Boyuan Chen, Bailin Wang, Najoung¨

Kim, Jacob Andreas, and Yoon Kim. Reasoning or reciting? exploring the capabilities and
limitations of language models through counterfactual tasks. In Kevin Duh, Helena Gomez,
and Steven Bethard, editors, _Proceedings of the 2024 Conference of the North American Chapter_
_of the Association for Computational Linguistics:_ _Human Language Technologies (Volume 1:_ _Long_
_Papers)_, pages 1819–1862, Mexico City, Mexico, June 2024. Association for Computational
Linguistics. doi: 10.18653/v1/2024.naacl-long.102. URL `[https://aclanthology.org/2024.](https://aclanthology.org/2024.naacl-long.102/)`
`[naacl-long.102/](https://aclanthology.org/2024.naacl-long.102/)` .


[56] Jie Huang, Xinyun Chen, Swaroop Mishra, Huaixiu Steven Zheng, Adams Wei Yu, Xinying

Song, and Denny Zhou. Large language models cannot self-correct reasoning yet. In _The_
_Twelfth International Conference on Learning Representations_, 2024. URL `[https://openreview.n](https://openreview.net/forum?id=IkmD3fKBPQ)`

`[et/forum?id=IkmD3fKBPQ](https://openreview.net/forum?id=IkmD3fKBPQ)` .


[57] Chujie Zheng, Hao Zhou, Fandong Meng, Jie Zhou, and Minlie Huang. Large language

models are not robust multiple choice selectors. In _The_ _Twelfth_ _International_ _Conference_ _on_
_Learning Representations_, 2024. URL `[https://openreview.net/forum?id=shr9PXz7T0](https://openreview.net/forum?id=shr9PXz7T0)` .


[58] Joseph Spracklen, Raveen Wijewickrama, A H M Nazmus Sakib, Anindya Maiti, Bimal

Viswanath, and Murtuza Jadliwala. We have a package for you! a comprehensive analysis
of package hallucinations by code generating LLMs. In _34th USENIX Security Symposium_
_(USENIX Security 25)_, pages 3687–3706, Seattle, WA, August 2025. USENIX Association. ISBN

978-1-939133-52-6. URL `[https://www.usenix.org/conference/usenixsecurity25/prese](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen)`
`[ntation/spracklen](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen)` .


[59] Cem Anil, Esin Durmus, Nina Panickssery, Mrinank Sharma, Joe Benton, Sandipan Kundu,

Joshua Batson, Meg Tong, Jesse Mu, Daniel Ford, Francesco Mosconi, Rajashree Agrawal,
Rylan Schaeffer, Naomi Bashkansky, Samuel Svenningsen, Mike Lambert, Ansh Radhakrishnan, Carson Denison, Evan J Hubinger, Yuntao Bai, Trenton Bricken, Timothy Maxwell,
Nicholas Schiefer, James Sully, Alex Tamkin, Tamera Lanham, Karina Nguyen, Tomasz Korbak, Jared Kaplan, Deep Ganguli, Samuel R. Bowman, Ethan Perez, Roger Grosse, and
David Duvenaud. Many-shot jailbreaking. In A. Globerson, L. Mackey, D. Belgrave, A. Fan,
U. Paquet, J. Tomczak, and C. Zhang, editors, _Advances in Neural Information Processing Systems_,
volume 37, pages 129696–129742. Curran Associates, Inc., 2024. doi: 10.52202/079017-4121.
URL `[https://proceedings.neurips.cc/paper_files/paper/2024/file/ea456e232efb7](https://proceedings.neurips.cc/paper_files/paper/2024/file/ea456e232efb72d261715e33ce25f208-Paper-Conference.pdf)`
`[2d261715e33ce25f208-Paper-Conference.pdf](https://proceedings.neurips.cc/paper_files/paper/2024/file/ea456e232efb72d261715e33ce25f208-Paper-Conference.pdf)` .


[60] Xinyun Chen, Ryan Andrew Chi, Xuezhi Wang, and Denny Zhou. Premise order matters in

reasoning with large language models. In Ruslan Salakhutdinov, Zico Kolter, Katherine Heller,
Adrian Weller, Nuria Oliver, Jonathan Scarlett, and Felix Berkenkamp, editors, _Proceedings_
_of the 41st International Conference on Machine Learning_, volume 235 of _Proceedings of Machine_
_Learning Research_, pages 6596–6620. PMLR, 21–27 Jul 2024. URL `[https://proceedings.mlr.](https://proceedings.mlr.press/v235/chen24i.html)`
`[press/v235/chen24i.html](https://proceedings.mlr.press/v235/chen24i.html)` .


[61] Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni,

and Percy Liang. Lost in the middle: How language models use long contexts. _Transactions of_
_the Association for Computational Linguistics_, 12:157–173, 2024. doi: 10.1162/tacl a 00638. URL
`[https://aclanthology.org/2024.tacl-1.9/](https://aclanthology.org/2024.tacl-1.9/)` .


[62] Xingyu Chen, Jiahao Xu, Tian Liang, Zhiwei He, Jianhui Pang, Dian Yu, Linfeng Song, Qiuzhi

Liu, Mengfei Zhou, Zhuosheng Zhang, Rui Wang, Zhaopeng Tu, Haitao Mi, and Dong
Yu. Do not think that much for 2+3=? on the overthinking of o1-like LLMs, 2025. URL
`[https://arxiv.org/abs/2412.21187](https://arxiv.org/abs/2412.21187)` .


39

[63] Paul Rottger, Hannah Kirk, Bertie Vidgen, Giuseppe Attanasio, Federico Bianchi, and Dirk¨

Hovy. XSTest: A test suite for identifying exaggerated safety behaviours in large language
models. In Kevin Duh, Helena Gomez, and Steven Bethard, editors, _Proceedings of the 2024_
_Conference of the North American Chapter of the Association for Computational Linguistics:_ _Human_
_Language Technologies (Volume 1:_ _Long Papers)_, pages 5377–5400, Mexico City, Mexico, June
2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.naacl-long.301. URL
`[https://aclanthology.org/2024.naacl-long.301/](https://aclanthology.org/2024.naacl-long.301/)` .


[64] R. Thomas McCoy, Shunyu Yao, Dan Friedman, Matthew Hardy, and Thomas L. Griffiths.

Embers of autoregression: Understanding large language models through the problem they
are trained to solve, 2023. URL `[https://arxiv.org/abs/2309.13638](https://arxiv.org/abs/2309.13638)` .


[65] Jer´ emy Scheurer, Mikita Balesni, and Marius Hobbhahn.´ Large language models can strategi
cally deceive their users when put under pressure, 2024. URL `[https://arxiv.org/abs/2311](https://arxiv.org/abs/2311.07590)`
`[.07590](https://arxiv.org/abs/2311.07590)` .


[66] Guiming Hardy Chen, Shunian Chen, Ziche Liu, Feng Jiang, and Benyou Wang. Humans

or LLMs as the judge? a study on judgement bias. In Yaser Al-Onaizan, Mohit Bansal, and
Yun-Nung Chen, editors, _Proceedings of the 2024 Conference on Empirical Methods in Natural_
_Language_ _Processing_, pages 8301–8327, Miami, Florida, USA, November 2024. Association
for Computational Linguistics. doi: 10.18653/v1/2024.emnlp-main.474. URL `[https:](https://aclanthology.org/2024.emnlp-main.474/)`
`[//aclanthology.org/2024.emnlp-main.474/](https://aclanthology.org/2024.emnlp-main.474/)` .


[67] Qiusi Zhan, Zhixiang Liang, Zifan Ying, and Daniel Kang. InjecAgent: Benchmarking
indirect prompt injections in tool-integrated large language model agents. In Lun-Wei Ku,
Andre Martins, and Vivek Srikumar, editors, _Findings_ _of_ _the_ _Association_ _for_ _Computational_
_Linguistics:_ _ACL_ _2024_, pages 10471–10506, Bangkok, Thailand, August 2024. Association
for Computational Linguistics. doi: 10.18653/v1/2024.findings-acl.624. URL `[https:](https://aclanthology.org/2024.findings-acl.624/)`
`[//aclanthology.org/2024.findings-acl.624/](https://aclanthology.org/2024.findings-acl.624/)` .


[68] Victoria R Li, Yida Chen, and Naomi Saphra. ChatGPT doesn’t trust chargers fans: Guardrail

sensitivity in context. In Yaser Al-Onaizan, Mohit Bansal, and Yun-Nung Chen, editors,
_Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing_, pages
6327–6345, Miami, Florida, USA, November 2024. Association for Computational Linguistics.
doi: 10.18653/v1/2024.emnlp-main.363. URL `[https://aclanthology.org/2024.emnlp-m](https://aclanthology.org/2024.emnlp-main.363/)`
`[ain.363/](https://aclanthology.org/2024.emnlp-main.363/)` .


[69] Shan Chen, Mingye Gao, Kuleen Sasse, Thomas Hartvigsen, Brian Anthony, Lizhou Fan,

Hugo Aerts, Jack Gallifant, and Danielle Bitterman. Wait, but tylenol is acetaminophen...
investigating and improving language models’ ability to resist requests for misinformation,
2024. URL `[https://arxiv.org/abs/2409.20385](https://arxiv.org/abs/2409.20385)` .


[70] Rui Ye, Xianghe Pang, Jingyi Chai, Jiaao Chen, Zhenfei Yin, Zhen Xiang, Xiaowen Dong, Jing

Shao, and Siheng Chen. Are we there yet? revealing the risks of utilizing large language
models in scholarly peer review, 2024. URL `[https://arxiv.org/abs/2412.01708](https://arxiv.org/abs/2412.01708)` .


[71] Richard Ren, Arunim Agarwal, Mantas Mazeika, Cristina Menghini, Robert Vacareanu, Brad

Kenstler, Mick Yang, Isabelle Barrass, Alice Gatti, Xuwang Yin, Eduardo Trevino, Matias
Geralnik, Adam Khoja, Dean Lee, Summer Yue, and Dan Hendrycks. The mask benchmark:
Disentangling honesty from accuracy in AI systems, 2026. URL `[https://arxiv.org/abs/25](https://arxiv.org/abs/2503.03750)`
`[03.03750](https://arxiv.org/abs/2503.03750)` .


[72] Philippe Laban, Hiroaki Hayashi, Yingbo Zhou, and Jennifer Neville. LLMs get lost in multi
turn conversation. In _The Fourteenth International Conference on Learning Representations_, 2026.
URL `[https://openreview.net/forum?id=VKGTGGcwl6](https://openreview.net/forum?id=VKGTGGcwl6)` .


40

[73] Myra Cheng, Sunny Yu, Cinoo Lee, Pranav Khadpe, Lujain Ibrahim, and Dan Jurafsky.

ELEPHANT: Measuring and understanding social sycophancy in LLMs. In _The Fourteenth_
_International Conference on Learning Representations_, 2026. URL `[https://openreview.net/for](https://openreview.net/forum?id=igbRHKEiAs)`
`[um?id=igbRHKEiAs](https://openreview.net/forum?id=igbRHKEiAs)` .


[74] Niloofar Mireshghallah, Hyunwoo Kim, Xuhui Zhou, Yulia Tsvetkov, Maarten Sap, Reza

Shokri, and Yejin Choi. Can LLMs keep a secret? testing privacy implications of language
models via contextual integrity theory. In _The_ _Twelfth_ _International_ _Conference_ _on_ _Learning_
_Representations_, 2024. URL `[https://openreview.net/forum?id=gmg7t8b4s0](https://openreview.net/forum?id=gmg7t8b4s0)` .


[75] GrokCode. Qwen3.7-Flash score evidence, 2026. URL `[https://grokcode.cn/en/ladde](https://grokcode.cn/en/ladder/score/token_usage/qwen/qwen3.7-flash)`

`[r/score/token_usage/qwen/qwen3.7-flash](https://grokcode.cn/en/ladder/score/token_usage/qwen/qwen3.7-flash)` . Search-indexed secondary report consulted
November 9, 2026; attributed to an August 3 snapshot. Original AA record, index version
and reasoning configuration unverified.


41

