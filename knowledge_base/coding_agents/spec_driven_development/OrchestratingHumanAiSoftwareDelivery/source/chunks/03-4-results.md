# **4 Results**

## **4 Results**


**4.1** **Portfolio** **evolution** **across** **delivery** **configurations**


Table 3 summarizes the portfolio across all five delivery configurations. The “weeks” column is the
_sum_ _of_ _project_ _durations_ rather than a literal concurrent portfolio makespan.


7

**Table** **3:** Portfolio evolution across delivery configurations. Coverage values are recalculated directly from
the project tables and task weights.


Version Weeks Raw person-days SEE-days Issue load / 100 tasks Task-weighted coverage


Traditional 36.0 1080.0 1080.0 8.03 77.0%

V1 28.6 715.0 429.0 8.63 52.6%

V2 26.4 660.0 396.0 8.17 57.6%

V3 13.8 345.0 207.0 4.19 83.4%

V4 9.3 232.5 139.5 2.09 90.5%


Relative to the traditional baseline, V4 reduces summed project duration from 36.0 to 9.3 weeks, a
3.87 _×_ speedup and a 74.2% reduction in measured elapsed time. Under the benchmark’s staffing
scenarios, modeled raw effort falls by 78.5% and modeled senior-equivalent effort falls by 87.1%.
At the same time, validation-stage issue load falls from 8.03 to 2.09 issues per 100 tasks, and
task-weighted first-release coverage rises from 77.0% to 90.5%.


The full trajectory is as important as the endpoint. V1 and V2 improve speed early, especially in
analysis and planning, but they worsen downstream issue load and coverage relative to the traditional
baseline. V3 and V4 reverse that pattern. By V3, the portfolio is already faster than the baseline
and better on both normalized downstream quality and coverage; V4 extends that improvement
further.


**Table** **4:** Two informative comparisons for the mature V4 configuration. The V1-to-V4 contrast is especially
useful because both configurations share the same nominal agentic staffing scenario.


Contrast Speedup Time red. Raw-effort red. SEE red. Issue-load red. Coverage change


Traditional _→_ V4 3.87 _×_ 74.2% 78.5% 87.1% 74.0% +13.4 pp
V1 _→_ V4 3.08 _×_ 67.5% 67.5% 67.5% 75.8% +37.9 pp


The V1-to-V4 comparison strengthens the orchestration interpretation. Because V1 through V4 use
the same nominal five-person, three-SEE staffing scenario, the V1-to-V4 reduction is not driven by a
staffing-composition change. From V1 to V4, the portfolio becomes 3.08 _×_ faster, validation-stage
issue load falls by 75.8%, and task-weighted first-release coverage rises by 37.9 percentage points. In
other words, later gains do not merely reflect “having agents”; they appear only once the agents are
embedded in a more structured delivery workflow.


**4.2** **Time** **compression**


Figure 2 shows the project-level duration trajectory normalized to each project’s traditional baseline.
Every project follows the same high-level pattern. The earliest improvements arrive in V1 and V2,
and the sharpest additional gains arrive in V3 and V4.


8

1.0


0.8


0.6


0.4


0.2


0.0



![](../images/source-p9-1.png)

Traditional V1 V2 V3 V4
Delivery configuration



**Figure** **2:** Total measured duration normalized to each project’s traditional baseline. Values below 1 indicate
faster delivery.


This pattern matters substantively. If the principal effect of AI were merely faster local code
generation, one might expect V1 already to dominate the later versions. It does not. The data
instead suggest a two-step curve: first, understanding and planning compress; later, the system
becomes stable enough for faster implementation to _coexist_ with lower downstream issue load.


**4.3** **Quality** **and** **first-release** **outcomes**


Figure 3 reports the two observed quality-adjacent outcomes used in the study: first-release requirement coverage and validation-stage issue load. The early versions are best described as speed-first
systems. They reduce stage durations before the workflow has adequate downstream controls.


9

Validation-stage issue load


10


8


6


4


2


0

Traditional V1 V2 V3 V4
Delivery configuration



100


90


80


70


60


50



First-release requirement coverage



![](../images/source-p10-1.png)

40

Traditional V1 V2 V3 V4
Delivery configuration



![](../images/source-p10-2.png)

**Figure** **3:** First-release coverage and validation-stage issue load across delivery configurations. The issue
metric should be interpreted as a workload-normalized downstream escape measure rather than intrinsic
defect density.


By V4, every project exceeds its traditional baseline on both measures. Bank improves from 8.75
to 2.50 issues per 100 tasks while coverage rises from 80% to 90%. ACAS moves from 8.00 to 2.00
while coverage rises from 75% to 90%. Mortgage moves from 7.33 to 2.18 while coverage rises from
90% to 95%.


These improvements should nonetheless be interpreted carefully. The quality metric counts issues
that _reach_ _validation_ . A lower value can arise because fewer issues are created, because more are
caught earlier, or both. Section 4.5 shows direct evidence that review-stage containment increases in
V4.


**4.4** **Stage-specific** **behavior**


Figure 4 compares V4 against the traditional baseline at the stage level. Each cell is the ratio
_τp,_ V4 _,s/τp,_ Traditional _,s_ . Lower values indicate stronger compression of the measured stage.


10

Bank


ACAS


Mortgage



V4 stage durations as fractions of traditional baseline

|Col1|0.10 0.10 0.25 0.50<br>0.16 0.20 0.25 0.38<br>0.13 0.20 0.40 0.53|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
|||||||
|||||||



Analysis Planning Implementation Validation



0.6


0.5


0.4


0.3


0.2


0.1


0.0



![](../images/source-p11-1.png)

**Figure** **4:** V4 stage durations as fractions of the traditional baseline. Lower values indicate shorter duration
in the measured stage.


The largest and most consistent reductions occur in analysis and planning. For the Bank program,
analysis drops from 2.0 weeks to 0.2 and planning drops from 2.0 weeks to 0.2. ACAS falls from
5.0 to 0.8 weeks in analysis and from 3.0 to 0.6 in planning. Mortgage falls from 1.5 to 0.2
weeks in analysis and from 1.0 to 0.2 in planning. The interpretation is that the system reduces
time-to-engineering-readiness, not only time-to-code.


Implementation and validation also shorten, but less uniformly. That difference is plausible: later
stages remain closer to the codebase, test harness, and defect surface, where reliability limits tend to
bind harder than in analysis and planning.


**4.5** **Defect** **containment** **through** **review**


The V4 configuration introduces repository-native review and PR workflows, making it possible
to estimate how many issues are caught before downstream validation. The benchmark records
approximate pre-validation issue counts of 40 for Bank, 188 for ACAS, and 23 for Mortgage, of which
20, 90, and 12 respectively reach downstream validation. That implies review-stage containment
rates of 50.0%, 52.1%, and 47.8%, with a portfolio-weighted containment rate of approximately
51.4%.


This finding is important for interpretation. The main downstream quality metric is not a pure
measure of defect generation; it is partly a measure of _where_ defects are detected. V4 improves
delivery not only by producing better outputs, but also by moving part of defect discovery from
late-stage validation to earlier review, where rework is usually cheaper.


**4.6** **Sensitivity** **of** **modeled** **senior-equivalent** **effort**


Because senior-equivalent effort depends on the assumed junior-to-senior weighting, Table 5 reports
a simple sensitivity analysis. Let each junior team member count as _w_ senior equivalents, with the
agentic team therefore modeled as 1 + 4 _w_ SEE.


11

**Table** **5:** Sensitivity of modeled V4 senior-equivalent effort to alternative junior weights. The traditional
baseline remains fixed at 6 SEE.


Junior weight _w_ Agentic SEE staffing V4 SEE-days Reduction vs. traditional


0.25 2.0 93.0 91.4%

0.50 3.0 139.5 87.1%

0.75 4.0 186.0 82.8%

1.00 5.0 232.5 78.5%


The modeled reduction is large across all reasonable weights. Even if each junior team member is
counted as a full senior equivalent ( _w_ = 1 _._ 00), V4 still reduces portfolio SEE-days by 78.5% relative
to the traditional baseline because elapsed time falls so sharply. This does not eliminate the need for
better utilization data, but it shows that the staffing conclusion is not uniquely dependent on the
baseline _w_ = 0 _._ 50 assumption.





## **5 Discussion**


**5.1** **What** **the** **evidence** **supports**


The strongest claim supported by the study is descriptive: within one organization, across three
modernization programs, progressively more orchestrated human-AI delivery configurations were
associated with much shorter delivery times, lower downstream validation-stage issue load, higher
first-release coverage, and lower modeled staffing burden.


That claim is substantively meaningful. The effect sizes are large, they point in the same direction
across all three projects, and the later versions improve both speed and downstream outcomes rather
than merely trading one for the other. They also align with a systems-level view of software delivery:
value is created not only by code generation, but by structuring information flow, decomposing work,
validating against explicit acceptance criteria, and reviewing changes before errors cascade [10–13].


At the same time, the evidence does _not_ justify a stronger causal claim such as “orchestration alone
causes the gains.” Across V1 through V4, multiple things can change at once: model capability,
prompts, context-construction procedures, workflow maturity, review habits, and operator skill. The
correct interpretation is therefore system-level rather than component-level.


**5.2** **Why** **the** **V1-to-V4** **contrast** **matters**


Among the comparisons in the paper, the V1-to-V4 contrast is the least confounded by staffing
assumptions because both configurations share the same nominal five-person, three-SEE staffing
scenario. Under that comparison, time and modeled effort both fall by 67.5%, while downstream
issue load falls by 75.8% and coverage rises by 37.9 percentage points.


This matters because it distinguishes _agent_ _availability_ from _agent_ _orchestration_ . V1 already includes
local agent use for analysis, documentation, backlog creation, and autonomous task execution. Yet
V1 is not the best configuration. The strongest results arrive only after the workflow becomes
acceptance-criteria-aware, repository-native, and review-aware. That pattern is more consistent with
an orchestration thesis than with a simple “better autocomplete” thesis.


12

**5.3** **Implications** **for** **AI** **evaluation** **in** **software** **engineering**


The study also highlights a methodological point for the broader literature. Much current evaluation
still focuses on repository-level issue solving, coding benchmarks, or developer-local assistance

[7–9]. Those evaluations remain essential, but they do not fully characterize organizational delivery
performance. The empirical literature already suggests that project-level coordination can attenuate,
amplify, or even reverse local productivity gains depending on the work context [5, 6].


For industrial deployment, that implies at least three measurement rules.


First, observed and modeled metrics should be separated. Elapsed time, issue counts, and coverage
are empirical outcomes; person-days and senior-equivalent days are scenario-based interpretations of
those outcomes.


Second, downstream quality should be staged. A mature delivery evaluation should report defects
found in review, in validation, and after release rather than collapsing them into a single count.


Third, denominators should be chosen carefully. When an intervention changes task granularity,
metrics normalized “per task” become useful but imperfect. The paper therefore treats validationstage issue load as a pragmatic normalization rather than a definitive quality measure.
