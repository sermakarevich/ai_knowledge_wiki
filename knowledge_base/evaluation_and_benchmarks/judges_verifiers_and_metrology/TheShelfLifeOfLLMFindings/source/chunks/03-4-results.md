# **4 Results**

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
