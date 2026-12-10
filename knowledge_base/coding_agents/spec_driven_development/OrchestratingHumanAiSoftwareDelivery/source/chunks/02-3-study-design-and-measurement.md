# **3 Study Design and Measurement**

## **3 Study Design and Measurement**


**3.1** **Design** **and** **unit** **of** **analysis**


This is a _retrospective_ _longitudinal_ _field_ _study_ . The observational unit is a project-version cell ( _p, v_ ),
where _p_ indexes one of the three modernization programs and _v_ _∈{_ Traditional _,_ V1 _,_ V2 _,_ V3 _,_ V4 _}_
indexes a delivery configuration. The complete dataset therefore comprises fifteen project-version
cells.


The versions are not independent replications. They represent successive delivery configurations of
the same platform family. For that reason, we report descriptive effect sizes and sensitivity analyses
rather than null-hypothesis significance tests.


**3.2** **Data** **sources** **and** **provenance**


The benchmark was compiled retrospectively from engineering records and practitioner recall. The
source manuscript did not contain a cell-level provenance matrix distinguishing which values were
recovered entirely from durable records and which required reconstruction from memory. We therefore
adopt the most conservative interpretation of the evidence: the paper should be read as a retrospective
industrial field study, not as an instrumented benchmark with uniformly contemporaneous telemetry.


The available source material supports project-version measurements for:


 - stage durations for analysis, planning, implementation, and validation;


 - backlog task counts;


 - issues reaching downstream validation;


 - first-release requirement coverage; and


 - team composition assumptions used for staffing-normalized effort scenarios.


For V4 only, the benchmark also records approximate counts of issues observed before downstream
validation, allowing a limited analysis of review-stage containment.


5

**3.3** **Delivery** **configurations** **and** **staffing** **scenarios**


To preserve cross-version comparability, the study measures four stages:


_S_ = _{_ Analysis _,_ Planning _,_ Implementation _,_ Validation _}._


For project _p_, version _v_, and stage _s_, let _τp,v,s_ denote measured duration in weeks. Total measured
duration is



_Tp,v_ =






_s∈S_



_τp,v,s._



Deployment is excluded from the quantitative core because that stage was not represented consistently
across all versions. Its effects may still appear indirectly through validation duration, downstream
issue load, and first-release coverage.


The paper uses two staffing scenarios. The traditional scenario fixes staffing at six people:


Traditional team = _{_ 1 architect _,_ 2 backend _,_ 1 frontend _,_ 2 QA _}._


The agentic scenario fixes staffing at five people:


Agentic team = _{_ 1 senior architect _,_ 2 junior AI operators _,_ 2 junior QA _}._


These scenarios are used only for modeled effort calculations. They are not direct labor-hour logs.


**3.4** **Observed** **outcome** **measures**


The primary observed variables are:


 - total measured duration _Tp,v_ ;


 - task count _Np,v_ ;


 - validation issues _Ip,v_, defined as issues that reached downstream validation; and


 - first-release coverage _Cp,v_ _∈_ [0 _,_ 1], defined as the fraction of first-release requirements recorded as
completed and accepted at initial handoff.


Because agentic configurations create more granular backlogs than the traditional baseline, raw
issue counts are not directly comparable across versions. We therefore use a workload-normalized
downstream quality measure:



_Lp,v_ = 100 _×_ _[I][p,v]_

_Np,v_



_,_



reported as _validation-stage_ _issue_ _load_ _per_ _100_ _tasks_ . This metric should be interpreted as a
downstream issue-escape measure, not as an intrinsic defect density. It reflects both defect creation
and defect containment before validation.


For portfolio coverage, we use task-weighted aggregation:



_C_ ¯ _v_ =




_p∈P_ _[C][p,v][N][p,v]_

 _p∈P_ _[N][p,v]_



_,_



where _P_ is the set of projects. Weighting by task volume avoids treating the 400k-LOC accounting
modernization and the 30k-LOC mortgage modernization as equal-sized workloads.


6

**3.5** **Modeled** **effort** **measures**


We report two staffing-normalized effort scenarios.


**Raw** **person-days.** Let _hv_ denote the assumed team headcount. With a five-day work week,


_Ep,v_ [raw] [= 5] _[h][v][T][p,v][,]_


where _h_ Traditional = 6 and _h_ V1–V4 = 5.


**Senior-equivalent** **effort.** Let _σv_ denote senior-equivalent staffing. Under the benchmark’s
baseline weighting, each junior team member counts as 0 _._ 5 senior equivalents, so the agentic team is
modeled as 3 SEE:

_Ep,v_ [SEE] = 5 _σvTp,v,_


where _σ_ Traditional = 6 and _σ_ V1–V4 = 3.

These modeled effort values are useful for staffing scenarios and executive planning, but they are not
direct empirical observations. To make that dependence explicit, Section 4.6 reports sensitivity to
alternative junior-to-senior weights.


**3.6** **Analysis** **strategy**


The analysis is descriptive. We report project-level values, portfolio aggregates, and simple ratios or
percentage changes. No significance tests are used because the dataset is small, retrospective, and
serially dependent across versions. Robustness is assessed in three ways:


1. by showing project-level trajectories rather than only portfolio totals;


2. by comparing V4 not only to the traditional baseline but also to V1, which reflects individual
human use of agents without orchestration; and


3. by conducting sensitivity analyses for senior-equivalent weighting and leave-one-project-out
portfolio aggregation.
