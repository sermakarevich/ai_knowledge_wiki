# **F Reduced Experimental Designs**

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
