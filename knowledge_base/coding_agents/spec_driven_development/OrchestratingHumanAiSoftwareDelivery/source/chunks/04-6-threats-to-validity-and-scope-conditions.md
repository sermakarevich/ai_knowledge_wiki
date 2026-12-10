# **6 Threats to Validity and Scope Conditions**

## **6 Threats to Validity and Scope Conditions**


The principal threats to validity are structural rather than cosmetic, and they should be taken
seriously.


**Retrospective** **reconstruction** **and** **provenance** **heterogeneity.** The benchmark was compiled
retrospectively from engineering records and practitioner recall. Because the available source material
does not provide a cell-by-cell provenance table, some measurements may be more durable than
others. This risk mainly affects interpretability and uncertainty, not the arithmetic of the reported
tables.


**Single-organization** **setting** **and** **project** **selection.** All three programs come from one organization and one platform family. The results may therefore reflect organization-specific engineering
practices, review culture, or project mix. External validity is limited.


**Longitudinal** **platform** **evolution.** The versions are successive delivery configurations, not
isolated ablations. Improvements may reflect cumulative workflow learning, improved integration,
or changes in underlying models and prompts. The study is appropriate for evaluating platform
evolution, but not for component-level attribution.


**Task-granularity** **denominator** **drift.** Agentic configurations produce more granular backlogs
than the traditional baseline. The issue-load metric addresses this partially by normalizing per 100
tasks, but a task in one configuration is not necessarily semantically equivalent to a task in another.


**Observed** **downstream** **issues** **are** **not** **total** **defects.** The main quality metric counts issues
reaching validation. V4’s repository-native review likely diverts some issues out of that channel,


13

which is valuable operationally but means the metric captures defect escape to validation rather
than total defect generation.


**Coverage** **is** **a** **release-readiness** **metric.** First-release coverage captures what ships at initial
handoff. It does not measure post-release convergence, maintainability, or total lifecycle cost.


**Modeled** **effort** **is** **scenario-dependent.** Raw person-days and SEE-days are derived from
staffing assumptions rather than direct labor-hour logs. The sensitivity analysis reduces, but does
not eliminate, that limitation.





## **7 Conflict of Interest and Author Positionality**


Both authors hold executive roles at Taller Technologies, the company that developed Chiron. This
creates clear incentives toward favorable interpretation. To mitigate that risk, the paper reports all
project-version tables available in the source material, separates observed from modeled metrics,
avoids causal language, and includes sensitivity analyses. No independent external audit or blinded
adjudication was performed in the present study. Readers should interpret the paper as an industrial
field report with explicit conflict-of-interest disclosure.





## **8 Conclusion**


This paper reported a retrospective longitudinal field study of an industrial human-AI software
delivery platform across three real modernization programs and five delivery configurations. The
core result is not merely that AI can accelerate local coding tasks. Rather, the data suggest that the
largest gains appear when agents are embedded in a structured delivery workflow that combines
decomposition, acceptance-criteria validation, repository-native review, and hybrid human-agent
execution.


Within the observed portfolio, the mature V4 configuration is associated with shorter measured

delivery time, lower downstream validation-stage issue load, higher first-release coverage, and
lower modeled staffing burden than both the traditional baseline and the early tool-centric agentic
configuration V1. Those effect sizes are large enough to be practically important even under a
conservative descriptive interpretation.


The paper’s limitations are real: retrospective provenance, single-organization scope, changing task
granularity, and the absence of post-release defect data all constrain what can be claimed. But those
limitations do not erase the central empirical signal. If replicated with stronger instrumentation
and broader project coverage, the findings would support a shift in how the field evaluates AI for
software engineering: from isolated code-generation events toward the design and measurement of
orchestrated delivery systems.


14





## **A Complete Benchmark Tables**

**Table** **6:** Bank application benchmark across delivery configurations.


Version Analysis Planning Impl. Val. Total Tasks Issues Coverage


Traditional 2.0 2.0 4.0 2.0 10.0 400 35 80%

V1 1.0 0.4 3.0 3.0 7.4 800 80 55%

V2 0.8 0.4 2.5 3.0 6.7 800 76 60%

V3 0.6 0.3 1.5 1.5 3.9 800 40 85%

V4 0.2 0.2 1.0 1.0 2.4 800 20 90%


**Table** **7:** ACAS accounting benchmark across delivery configurations.


Version Analysis Planning Impl. Val. Total Tasks Issues Coverage


Traditional 5.0 3.0 8.0 4.0 20.0 2500 200 75%

V1 2.5 1.0 6.0 7.0 16.5 4500 380 50%

V2 2.2 0.9 5.2 7.0 15.3 4500 360 55%

V3 1.5 0.6 3.2 2.0 7.3 4500 180 82%

V4 0.8 0.6 2.0 1.5 4.9 4500 90 90%


**Table** **8:** Mortgage application benchmark across delivery configurations.


Version Analysis Planning Impl. Val. Total Tasks Issues Coverage


Traditional 1.5 1.0 2.0 1.5 6.0 300 22 90%

V1 0.8 0.4 1.5 2.0 4.7 550 45 70%

V2 0.7 0.4 1.3 2.0 4.4 550 42 75%

V3 0.4 0.2 1.0 1.0 2.6 550 25 92%

V4 0.2 0.2 0.8 0.8 2.0 550 12 95%


15

**Table** **9:** Modeled effort and observed validation-stage issue load by project and version.


Project Version Raw person-days SEE-days Issue load / 100 tasks


Bank Traditional 300.0 300.0 8.75

Bank V1 185.0 111.0 10.00

Bank V2 167.5 100.5 9.50

Bank V3 97.5 58.5 5.00

Bank V4 60.0 36.0 2.50

ACAS Traditional 600.0 600.0 8.00

ACAS V1 412.5 247.5 8.44

ACAS V2 382.5 229.5 8.00

ACAS V3 182.5 109.5 4.00

ACAS V4 122.5 73.5 2.00

Mortgage Traditional 180.0 180.0 7.33

Mortgage V1 117.5 70.5 8.18

Mortgage V2 110.0 66.0 7.64

Mortgage V3 65.0 39.0 4.55

Mortgage V4 50.0 30.0 2.18





## **B Additional Robustness and Interpretation Tables**


**Table** **10:** Metric taxonomy used in the paper.


Metric Type Definition Interpretation caveat



Total duration
_Tp,v_



Total duration Observed Sum of measured analysis, plan- Excludes deployment because that
_Tp,v_ ning, implementation, and valida- stage was not represented consis
tion durations. tently across versions.


Task count _Np,v_ Observed Number of recorded work items in Task granularity changes materially
the project backlog for the project- across delivery configurations.
version cell.



Observed Sum of measured analysis, planning, implementation, and validation durations.



Task granularity changes materially
across delivery configurations.



Validation issues
_Ip,v_



Validation issues Observed Issues reaching downstream vali- Captures defect escape to valida_Ip,v_ dation. tion, not total defects created any
where in the pipeline.
Validation-stage is- Derived from 100 _×_ _Ip,v/Np,v_, reported as issues A workload-normalized escape metsue load _Lp,v_ observed per 100 tasks. ric; not equivalent to intrinsic de


Observed Issues reaching downstream validation.



Validation-stage is- Derived from 100 _×_ _Ip,v/Np,v_, reported as issues A workload-normalized escape metsue load _Lp,v_ observed per 100 tasks. ric; not equivalent to intrinsic de
measures fect density because the denomina
tor is intervention-sensitive.

First-release cover- Observed Fraction of first-release require- Sensitive to requirement scoping
age _Cp,v_ ments recorded as completed and and adjudication practices.



Derived from
observed
measures



100 _×_ _Ip,v/Np,v_, reported as issues
per 100 tasks.



Sensitive to requirement scoping
and adjudication practices.



A scenario-based effort estimate,
not directly logged labor-hours.


Useful for staffing scenarios, but
dependent on the chosen junior-tosenior weighting.



Raw person-days
_Ep,v_ [raw]



Observed Fraction of first-release requirements recorded as completed and
accepted at initial handoff.


Modeled 5 _hvTp,v_ under full-time staffing
with _h_ Traditional = 6 and
_h_ Agentic = 5.



SEE-days _Ep,v_ [SEE] Modeled 5 _σvTp,v_ with _σ_ Traditional = 6 and

_σ_ Agentic = 3 under the benchmark’s baseline weighting.


16

**Table** **11:** Leave-one-project-out sensitivity for the V4 versus traditional portfolio comparison. Duration
ratio is V4 divided by traditional, and issue-load ratio is the same ratio for validation-stage issue load.


Subset Duration ratio Issue-load ratio Coverage change


All projects 0.258 0.260 +13.4 pp

Exclude Bank 0.265 0.255 +13.9 pp

Exclude ACAS 0.275 0.291 +7.8 pp

Exclude Mortgage 0.243 0.256 +14.3 pp


**Table** **12:** Approximate V4 review containment. Pre-review issues are the benchmark’s recorded issues
observed before downstream validation.


Project Pre-review issues Validation issues Containment rate


Bank 40 20 50.0%

ACAS 188 90 52.1%

Mortgage 23 12 47.8%
