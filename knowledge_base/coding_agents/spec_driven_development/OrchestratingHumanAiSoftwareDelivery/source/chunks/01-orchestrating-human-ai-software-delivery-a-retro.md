# **Orchestrating Human-AI Software Delivery:** **A Retrospective Longitudinal Field Study of Three Software** **Modernization Programs**

## **Orchestrating Human-AI Software Delivery:** **A Retrospective Longitudinal Field Study of Three Software** **Modernization Programs**

Maximiliano Armesto


Christophe Kolb


Taller Technologies

```
maximiliano.armesto@tallertechnologies.com christophe.kolb@tallertechnologies.com

```

March 17, 2026


**Abstract**


Evidence on AI in software engineering still leans heavily toward individual task completion
and repository-level issue solving, while evidence on _team-level_ _delivery_ remains comparatively
scarce. We report a retrospective longitudinal field study of an industrial platform, Chiron, that
coordinates humans and AI agents across four measured delivery stages: analysis, planning,
implementation, and validation. The study covers three real software modernization programs

 - a COBOL banking migration (approximately 30k LOC), a large accounting modernization

(approximately 400k LOC), and a .NET/Angular mortgage modernization (approximately 30k

LOC) - observed across five delivery configurations: a traditional baseline and four successive
platform versions (V1–V4).

The benchmark was assembled retrospectively from engineering records and practitioner
recall. We therefore separate _observed_ outcomes (stage durations, task volumes, validation-stage
issues, and first-release coverage) from _modeled_ outcomes (raw person-days and senior-equivalent
effort under explicit staffing scenarios). Under the benchmark’s baseline staffing assumptions,
portfolio totals move from 36.0 to 9.3 summed project-weeks between the traditional baseline
and V4; modeled raw effort falls from 1080.0 to 232.5 person-days; modeled senior-equivalent
effort falls from 1080.0 to 139.5 SEE-days; validation-stage issue load falls from 8.03 to 2.09
issues per 100 recorded tasks; and task-weighted first-release coverage rises from 77.0% to 90.5%.

The longitudinal trajectory is informative. V1 and V2 compress analysis and planning
before downstream quality recovers. V3 and V4 add acceptance-criteria validation, repositorynative review, and hybrid human-agent execution, and those later configurations simultaneously
improve delivery speed, coverage, and downstream issue load. Because the study is observational,
retrospective, and confined to a single organization, the results should be interpreted descriptively
rather than causally. Even under that conservative reading, the evidence is consistent with a
central thesis: the largest gains from agentic software delivery appear when AI is embedded in
an orchestrated workflow rather than deployed only as an isolated coding assistant.


1

![](../images/source-p2-1.png)

**Figure** **1:** Orchestrated agentic software delivery across analysis, planning, implementation, and validation
stages, showing hybrid human–AI coordination.





## **1 Introduction**


Large language models have clearly changed the economics of _local_ programming work. Controlled
and field studies have reported faster completion of programming tasks, measurable changes in
throughput, and heterogeneous gains across experience levels and work settings [2–4]. At the same
time, the measurement literature has repeatedly cautioned that software productivity is inherently
multidimensional and should not be collapsed into a single proxy [1].


That tension matters for AI evaluation. A modern software program is not delivered by isolated code
generation alone. It moves through technical understanding, planning, decomposition, implementation, verification, review, and release coordination. Yet much of the present empirical evidence still
focuses either on individual task assistance [2–4, 6] or on repository-level issue resolution benchmarks
such as SWE-bench and SWE-agent [7–9]. Those evaluations are important, but they do not by
themselves answer the managerial and scientific question of interest here: _what_ _happens_ _when_ _agents_
_are_ _embedded_ _in_ _an_ _end-to-end_ _delivery_ _workflow_ _used_ _by_ _a_ _hybrid_ _human-AI_ _team?_


This paper examines that question in an industrial setting. We study Chiron, a team-level software
delivery platform that evolved from tool-centric agent use (V1) toward increasingly integrated
orchestration across documentation, backlog generation, acceptance-criteria validation, repositorynative review, and hybrid execution. The dataset covers three real modernization programs and five


2

delivery configurations. Unlike a controlled trial, the study does not isolate a single component or
model; instead, it characterizes the behavior of an evolving delivery system deployed in practice.


The literature gives good reason to study orchestration directly. Project-level open-source evidence
suggests that AI assistance can improve output while also increasing integration time, highlighting
that team-level coordination costs need not move in lockstep with individual productivity gains

[5]. Repository-level agent research likewise points toward the importance of scaffolding, interfaces,
context management, and verification loops rather than raw model capability alone [7, 8, 10–12].
Long-horizon agentic systems outside software engineering exhibit a similar pattern: decomposition
and local error correction become increasingly important as workflow length grows [13].


The contribution of this paper is therefore descriptive and systems-oriented rather than causal.
Specifically, we:


1. define a measurement framework that cleanly separates _observed_ _delivery_ _outcomes_ from _modeled_
_staffing_ _scenarios_ ;


2. report a retrospective longitudinal field study covering three real modernization programs and
five delivery configurations; and


3. show that the largest improvements appear only after orchestration, acceptance-criteria validation,
and repository-native review are added to the delivery system.


To prevent overclaiming, the paper is explicit about what the evidence does _not_ show. It does not
provide a randomized causal estimate. It does not identify the contribution of any single foundation
model, prompt, tool, or workflow feature. It does not measure post-release reliability or total lifecycle
cost. What it does provide is a carefully reconstructed industrial record showing that progressively
more orchestrated human-AI delivery configurations were associated with markedly shorter delivery
times, lower downstream issue load, higher first-release coverage, and lower modeled staffing burden
within one organization.





## **2 Study Context and Research Questions**


**2.1** **System** **under** **study**


Chiron is a team-level software delivery platform rather than a standalone coding assistant. The
system supports repository ingestion, technology-stack and business-logic analysis, documentation
synthesis, backlog generation, agent- and human-assigned execution, acceptance-criteria-based
validation, pull-request generation, and repository-native review. The unit of interest in this paper
is therefore not an isolated model completion. It is a delivery program that moves from technical
understanding to validated first release.


**2.2** **Platform** **evolution**


Table 1 summarizes the four agentic configurations benchmarked in the study. The versions should
be read as successive delivery configurations, not as independent experimental treatments. The
practical importance of this distinction is that later versions combine architectural maturation,
workflow redesign, and organizational learning.


3

**Table** **1:** Versioned delivery configurations.


Version Dominant capabilities Practical interpretation



V1 Tool-centric agent usage for repository analysis,
migration documentation, backlog generation,
and autonomous task execution, with limited
integrated validation or repository-native
review.



Earliest gains appear in analysis and planning,
but downstream quality weakens.



V2 CLI-orchestrated delivery pipelines for context
preparation, implementation, and validation.



V2 CLI-orchestrated delivery pipelines for context Architectural normalization yields only modest
preparation, implementation, and validation. improvement over V1.


V3 Shared web workspace, brainstorming interface, Implementation and validation improve sharply
task board, automatic task pickup, and once orchestration becomes task-centric.
first-generation validation against task
acceptance criteria.



Implementation and validation improve sharply
once orchestration becomes task-centric.



V4 Repository authentication, branch and PR
workflows, code review, document ingestion,
process monitoring, and hybrid human-agent
execution.



Best observed balance of speed, first-release
coverage, and downstream issue load.



The most conservative reading of V1 is that it approximates a _tool-centric_ mode of AI use: engineers
interact with agents for local analysis, documentation, and task execution, but without a unified
lifecycle workflow. V2 through V4 add progressively more coordination and repository integration.
This makes the V1-to-V4 comparison particularly important because those versions share the same
nominal staffing scenario while differing substantially in orchestration maturity.


**2.3** **Benchmark** **programs**


The portfolio contains three modernization programs chosen because they differ in scale, technology
mix, and legacy burden. Table 2 summarizes the programs.


**Table** **2:** Benchmark portfolio.


Project Approx. size Modernization summary Traditional baseline



Bank application _∼_ 30k LOC COBOL backend to Python, terminal
frontend to Next.js, and database
migration to PostgreSQL.



10.0 weeks



ACAS accounting platform _∼_ 400k LOC Large legacy accounting modernization. 20.0 weeks

Mortgage application _∼_ 30k LOC .NET 3 to .NET 8, Angular to React, 6.0 weeks
and REST to GraphQL.


These cases span both classic legacy migration and modern-stack modernization, reducing the
risk that the observed pattern is unique to COBOL translation alone. They do _not_ constitute a
representative sample of all software projects, and the external validity of the study should be
interpreted accordingly.


4

**2.4** **Research** **questions**


The analysis is organized around four descriptive research questions.


**RQ1.**

How do measured delivery durations change across platform evolution and relative to the
traditional baseline?


**RQ2.**

How do downstream validation outcomes and first-release coverage change across versions?


**RQ3.**

Under explicit staffing scenarios, how large are the implied reductions in raw and senior-equivalent
effort?


**RQ4.**

Which parts of platform evolution are most plausibly associated with the largest observed gains?
